"""Unit tests for train/test splitting, leak-free targets, and ML pipelines."""

from __future__ import annotations

import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.model_selection import cross_validate

from src.features import EXCLUDED_ML_COLS, PREPUBLISH_RAW_COLS
from src.ml_pipeline import (
    CategoryMedianRegressor,
    build_model_pipeline,
    make_cv_splitters,
    prepare_ml_dataset,
    q6_targets,
)
from src.preprocessing import load_cleaned


class TestMLPipeline(unittest.TestCase):
    """Integration and contract tests for src.ml_pipeline on the cleaned dataset."""

    cleaned: pd.DataFrame

    @classmethod
    def setUpClass(cls) -> None:
        cls.cleaned = load_cleaned()

    def test_frozen_split_preserves_original_video_ids_after_reordering(self) -> None:
        original = prepare_ml_dataset(self.cleaned)
        manifest_path = Path(__file__).resolve().parents[1] / "data/splits/ml_split.csv"
        manifest = pd.read_csv(manifest_path, dtype={"video_id": str})
        reordered = self.cleaned.iloc[::-1].reset_index(drop=True)
        frozen = prepare_ml_dataset(reordered, manifest=manifest)

        for original_indices, frozen_indices in (
            (original.train_idx, frozen.train_idx),
            (original.test_idx, frozen.test_idx),
        ):
            self.assertEqual(
                self.cleaned.loc[original_indices, "video_id"].tolist(),
                reordered.loc[frozen_indices, "video_id"].tolist(),
            )
        self.assertEqual(frozen.q75_threshold, original.q75_threshold)

        with self.assertRaisesRegex(ValueError, "video_id"):
            prepare_ml_dataset(reordered.iloc[1:], manifest=manifest)
        dupe = pd.concat([manifest, manifest.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "video_id"):
            prepare_ml_dataset(reordered, manifest=dupe)

    def test_prepare_ml_dataset_reproducible_and_leak_free(self) -> None:
        split_a = prepare_ml_dataset(self.cleaned, test_size=0.2, random_state=42)
        split_b = prepare_ml_dataset(self.cleaned, test_size=0.2, random_state=42)

        self.assertEqual(len(split_a.X_train_raw), 13_932)
        self.assertEqual(len(split_a.X_test_raw), 3_483)
        self.assertTrue(split_a.train_idx.equals(split_b.train_idx))
        self.assertTrue(split_a.test_idx.equals(split_b.test_idx))
        self.assertEqual(split_a.q75_threshold, split_b.q75_threshold)
        self.assertTrue(set(split_a.train_idx).isdisjoint(set(split_a.test_idx)))

        for col in EXCLUDED_ML_COLS:
            self.assertNotIn(col, split_a.X_train_raw.columns)
            self.assertNotIn(col, split_a.X_test_raw.columns)
        self.assertEqual(tuple(split_a.X_train_raw.columns), PREPUBLISH_RAW_COLS)

        # Mutating test-set views must NEVER alter the train-derived Q6 cutoff or train labels.
        mutated = self.cleaned.copy()
        mutated.loc[split_a.test_idx, "views"] = 999_999_999
        split_mut = prepare_ml_dataset(mutated, test_size=0.2, random_state=42)
        self.assertEqual(split_mut.q75_threshold, split_a.q75_threshold)
        self.assertTrue(split_mut.y_train_cls.equals(split_a.y_train_cls))

    def test_q6_cutoff_uses_only_fit_views(self) -> None:
        fit_views = np.array([1, 2, 3, 7, 7])
        fit_labels, eval_labels, cutoff = q6_targets(fit_views, np.array([6, 7, 9]))
        self.assertEqual(cutoff, 7)
        np.testing.assert_array_equal(fit_labels, [0, 0, 0, 1, 1])
        np.testing.assert_array_equal(eval_labels, [0, 1, 1])

        fit_again, _, cutoff_again = q6_targets(fit_views, np.array([9999, 10000]))
        self.assertEqual(cutoff_again, cutoff)
        np.testing.assert_array_equal(fit_again, fit_labels)

    def test_category_median_regressor_learns_and_falls_back(self) -> None:
        split = prepare_ml_dataset(self.cleaned, test_size=0.2, random_state=42)
        baseline = CategoryMedianRegressor()
        baseline.fit(split.X_train_raw, split.y_train_reg)

        sample = split.X_train_raw.iloc[:3].copy()
        sample["category"] = sample["category"].astype(object)
        sample.iloc[2, sample.columns.get_loc("category")] = "UnseenCategoryXYZ"
        preds = baseline.predict(sample)
        self.assertEqual(preds.shape, (3,))
        self.assertAlmostEqual(float(preds[2]), baseline.global_median_)

        cv_reg, cv_cls = make_cv_splitters(n_splits=5, random_state=42)
        self.assertEqual(cv_reg.get_n_splits(), 5)
        self.assertEqual(cv_cls.get_n_splits(), 5)
        cv_res = cross_validate(
            CategoryMedianRegressor(),
            split.X_train_raw.iloc[:500],
            split.y_train_reg.iloc[:500],
            cv=cv_reg,
            scoring="neg_root_mean_squared_error",
        )
        self.assertEqual(len(cv_res["test_score"]), 5)

    def test_build_model_pipeline_supports_all_estimators_and_unseen_category(self) -> None:
        split = prepare_ml_dataset(self.cleaned, test_size=0.2, random_state=42)
        X_tr = split.X_train_raw.iloc[:1500].copy()
        y_tr_reg = split.y_train_reg.iloc[:1500]
        y_tr_cls = split.y_train_cls.iloc[:1500]

        X_te = split.X_test_raw.iloc[:100].copy()
        X_te["category"] = X_te["category"].astype(object)
        X_te.iloc[0, X_te.columns.get_loc("category")] = "UnseenCategoryXYZ"

        reg_estimators = [
            ("ridge", Ridge()),
            ("hgb_reg", HistGradientBoostingRegressor(max_iter=10, random_state=42)),
        ]
        for name, est in reg_estimators:
            with self.subTest(estimator=name):
                pipe = build_model_pipeline(
                    est,
                    title_svd_components=8,
                    tags_svd_components=8,
                    min_df=2,
                )
                pipe.fit(X_tr, y_tr_reg)
                preds = pipe.predict(X_te)
                self.assertEqual(preds.shape, (len(X_te),))
                self.assertTrue(np.isfinite(preds).all())

        cls_estimators = [
            ("dummy", DummyClassifier(strategy="most_frequent")),
            ("logreg", LogisticRegression(class_weight="balanced", max_iter=300)),
            ("hgb_cls", HistGradientBoostingClassifier(max_iter=10, random_state=42)),
        ]
        for name, est in cls_estimators:
            with self.subTest(estimator=name):
                pipe = build_model_pipeline(
                    est,
                    title_svd_components=8,
                    tags_svd_components=8,
                    min_df=2,
                )
                pipe.fit(X_tr, y_tr_cls)
                preds = pipe.predict(X_te)
                probs = pipe.predict_proba(X_te)
                self.assertEqual(preds.shape, (len(X_te),))
                self.assertEqual(probs.shape, (len(X_te), 2))
                self.assertTrue(np.isfinite(probs).all())

    def test_two_level_permutation_importance_compatibility(self) -> None:
        split = prepare_ml_dataset(self.cleaned, test_size=0.2, random_state=42)
        X_tr = split.X_train_raw.iloc[:1200]
        y_tr = split.y_train_reg.iloc[:1200]
        X_val = split.X_test_raw.iloc[:200]
        y_val = split.y_test_reg.iloc[:200]

        pipe = build_model_pipeline(
            Ridge(),
            title_svd_components=8,
            tags_svd_components=8,
            min_df=2,
        )
        pipe.fit(X_tr, y_tr)

        pi_raw = permutation_importance(pipe, X_val, y_val, n_repeats=2, random_state=42)
        X_val_fe = pipe.named_steps["features"].transform(X_val)
        pi_eng = permutation_importance(pipe[1:], X_val_fe, y_val, n_repeats=2, random_state=42)

        self.assertEqual(pi_raw.importances_mean.shape, (len(PREPUBLISH_RAW_COLS),))
        self.assertEqual(pi_eng.importances_mean.shape, (X_val_fe.shape[1],))


if __name__ == "__main__":
    unittest.main()
