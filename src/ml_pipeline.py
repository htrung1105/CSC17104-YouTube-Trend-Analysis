"""Train/test splitting, leak-free targets, baselines, and sklearn Pipelines for Q5 & Q6."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, RegressorMixin
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import KFold, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted

from src.features import (
    BINARY_FEATURES,
    CATEGORICAL_FEATURES,
    LINEAR_NUMERIC_FEATURES,
    PREPUBLISH_RAW_COLS,
    SKEWED_NUMERIC_FEATURES,
    TEXT_HASHTAGS_COL,
    TEXT_TITLE_COL,
    PrepublishFeatureExtractor,
)


@dataclass(frozen=True)
class MLDatasetSplit:
    """Container holding shared train/test raw features and leak-free Q5/Q6 targets."""

    X_train_raw: pd.DataFrame
    X_test_raw: pd.DataFrame
    y_train_reg: pd.Series
    y_test_reg: pd.Series
    y_train_cls: pd.Series
    y_test_cls: pd.Series
    q75_threshold: float
    train_idx: pd.Index
    test_idx: pd.Index
    test_size: float
    random_state: int


def _safe_log1p(values: np.ndarray) -> np.ndarray:
    """Apply element-wise log1p safely (module-level for Windows multiprocessing)."""
    arr = np.asarray(values, dtype=float)
    return np.log1p(np.clip(arr, 0.0, None))


def split_train_test(
    frame: pd.DataFrame,
    *,
    test_size: float = 0.2,
    random_state: int = 42,
    stratify_col: str = "category",
) -> tuple[pd.Index, pd.Index]:
    """Perform reproducible stratified train/test split and return index pairs."""
    if stratify_col not in frame.columns:
        raise ValueError(f"Stratification column '{stratify_col}' not found in dataset.")

    train_idx, test_idx = train_test_split(
        frame.index,
        test_size=test_size,
        random_state=random_state,
        stratify=frame[stratify_col],
    )
    return pd.Index(train_idx), pd.Index(test_idx)


def _manifest_indices(
    frame: pd.DataFrame, manifest: pd.DataFrame, test_size: float
) -> tuple[pd.Index, pd.Index]:
    """Resolve each frozen video ID to its index in the current frame."""
    if not frame.index.is_unique:
        raise ValueError("The dataset index must be unique.")
    for source in (frame, manifest):
        if "video_id" not in source or source["video_id"].isna().any():
            raise ValueError("The dataset and manifest must contain non-null video_id values.")
        if not source["video_id"].is_unique or source["video_id"].eq("").any():
            raise ValueError("The dataset and manifest require unique, non-empty video_id values.")
    if set(frame["video_id"]) != set(manifest["video_id"]):
        raise ValueError("The dataset and manifest must contain exactly the same video_id values.")
    if "split" not in manifest or set(manifest["split"]) != {"train", "test"}:
        raise ValueError("The split manifest must assign each video to train or test.")

    index_by_id = pd.Series(frame.index, index=frame["video_id"])
    train_ids = manifest.loc[manifest["split"].eq("train"), "video_id"]
    test_ids = manifest.loc[manifest["split"].eq("test"), "video_id"]
    if len(test_ids) != np.ceil(len(frame) * test_size):
        raise ValueError("The frozen Test size does not match the requested test_size.")
    return pd.Index(index_by_id.loc[train_ids]), pd.Index(index_by_id.loc[test_ids])


def q6_targets(
    fit_views: np.ndarray,
    evaluation_views: np.ndarray,
    top_quantile: float = 0.75,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Apply one cutoff estimated only from the views in the fit partition."""
    cutoff = float(np.quantile(fit_views, top_quantile))
    return (
        (fit_views >= cutoff).astype("int8"),
        (evaluation_views >= cutoff).astype("int8"),
        cutoff,
    )


def prepare_ml_dataset(
    frame: pd.DataFrame,
    *,
    test_size: float = 0.2,
    random_state: int = 42,
    top_quantile: float = 0.75,
    manifest: pd.DataFrame | None = None,
) -> MLDatasetSplit:
    """Build Q5/Q6 targets on shared train/test sets, optionally frozen by video ID."""
    if "views" not in frame.columns:
        raise ValueError("Column 'views' is required to construct Q5/Q6 targets.")
    if not (frame["views"] > 0).all():
        raise ValueError("All rows must have views > 0 before computing log10(views).")
    if not 0.0 < top_quantile < 1.0:
        raise ValueError("top_quantile must lie strictly between 0 and 1.")

    if manifest is None:
        train_idx, test_idx = split_train_test(
            frame,
            test_size=test_size,
            random_state=random_state,
            stratify_col="category",
        )
    else:
        train_idx, test_idx = _manifest_indices(frame, manifest, test_size)

    X_train_raw = frame.loc[train_idx, list(PREPUBLISH_RAW_COLS)].copy()
    X_test_raw = frame.loc[test_idx, list(PREPUBLISH_RAW_COLS)].copy()

    train_views = frame.loc[train_idx, "views"].to_numpy(dtype=float)
    test_views = frame.loc[test_idx, "views"].to_numpy(dtype=float)

    y_train_reg = pd.Series(np.log10(train_views), index=train_idx, name="log10_views")
    y_test_reg = pd.Series(np.log10(test_views), index=test_idx, name="log10_views")

    train_labels, test_labels, q75_threshold = q6_targets(train_views, test_views, top_quantile)
    y_train_cls = pd.Series(train_labels, index=train_idx, name="is_top25_views")
    y_test_cls = pd.Series(test_labels, index=test_idx, name="is_top25_views")

    return MLDatasetSplit(
        X_train_raw=X_train_raw,
        X_test_raw=X_test_raw,
        y_train_reg=y_train_reg,
        y_test_reg=y_test_reg,
        y_train_cls=y_train_cls,
        y_test_cls=y_test_cls,
        q75_threshold=q75_threshold,
        train_idx=train_idx,
        test_idx=test_idx,
        test_size=test_size,
        random_state=random_state,
    )


def _normalize_categories(series: pd.Series) -> pd.Series:
    """Convert a category Series to string labels, mapping nulls to a sentinel token."""
    cleaned = series.astype(object).where(series.notna(), "__MISSING__")
    return pd.Series(cleaned.astype(str).to_numpy(), name="cat")


class CategoryMedianRegressor(RegressorMixin, BaseEstimator):
    """Baseline regressor predicting per-category training median with global median fallback."""

    def __init__(self, category_col: str = "category") -> None:
        self.category_col = category_col

    def fit(self, X: pd.DataFrame, y: pd.Series | np.ndarray) -> CategoryMedianRegressor:
        """Fit per-category medians from training features and target values."""
        if not isinstance(X, pd.DataFrame):
            raise TypeError("CategoryMedianRegressor expects a pandas DataFrame for X.")
        if self.category_col not in X.columns:
            raise ValueError(f"Column '{self.category_col}' not found in X.")

        y_arr = np.asarray(y, dtype=float)
        cat_keys = _normalize_categories(X[self.category_col])
        grouped = pd.Series(y_arr).groupby(cat_keys).median()

        self.global_median_: float = float(np.median(y_arr))
        self.category_medians_: dict[str, float] = {str(k): float(v) for k, v in grouped.items()}
        self.feature_names_in_ = np.asarray(list(X.columns), dtype=object)
        self.n_features_in_ = X.shape[1]
        return self

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Predict category median on known categories or global median on unseen ones."""
        check_is_fitted(self, ["category_medians_", "global_median_"])
        if not isinstance(X, pd.DataFrame):
            raise TypeError("CategoryMedianRegressor expects a pandas DataFrame for X.")
        if self.category_col not in X.columns:
            raise ValueError(f"Column '{self.category_col}' not found in X.")

        cats = _normalize_categories(X[self.category_col])
        preds = [self.category_medians_.get(cat, self.global_median_) for cat in cats]
        return np.asarray(preds, dtype=float)


def build_preprocessor(
    *,
    title_svd_components: int = 20,
    tags_svd_components: int = 20,
    max_tfidf_features: int = 3000,
    min_df: int = 5,
    random_state: int = 42,
) -> ColumnTransformer:
    """Build dense-output ColumnTransformer for engineered pre-publish features."""
    skewed_numeric_pipe = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("log1p", FunctionTransformer(_safe_log1p, feature_names_out="one-to-one")),
            ("scaler", StandardScaler()),
        ]
    )
    linear_numeric_pipe = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    binary_pipe = SimpleImputer(strategy="most_frequent")
    categorical_pipe = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    title_text_pipe = Pipeline(
        [
            (
                "tfidf",
                TfidfVectorizer(
                    max_features=max_tfidf_features,
                    min_df=min_df,
                    sublinear_tf=True,
                ),
            ),
            (
                "svd",
                TruncatedSVD(
                    n_components=title_svd_components,
                    random_state=random_state,
                ),
            ),
        ]
    )
    tags_text_pipe = Pipeline(
        [
            (
                "tfidf",
                TfidfVectorizer(
                    max_features=max_tfidf_features,
                    min_df=min_df,
                    sublinear_tf=True,
                ),
            ),
            (
                "svd",
                TruncatedSVD(
                    n_components=tags_svd_components,
                    random_state=random_state,
                ),
            ),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num_skewed", skewed_numeric_pipe, list(SKEWED_NUMERIC_FEATURES)),
            ("num_linear", linear_numeric_pipe, list(LINEAR_NUMERIC_FEATURES)),
            ("binary", binary_pipe, list(BINARY_FEATURES)),
            ("cat", categorical_pipe, list(CATEGORICAL_FEATURES)),
            ("title_tfidf", title_text_pipe, TEXT_TITLE_COL),
            ("tags_tfidf", tags_text_pipe, TEXT_HASHTAGS_COL),
        ],
        remainder="drop",
        sparse_threshold=0.0,
        verbose_feature_names_out=True,
    )


def build_model_pipeline(
    estimator: Any,
    *,
    title_svd_components: int = 20,
    tags_svd_components: int = 20,
    max_tfidf_features: int = 3000,
    min_df: int = 5,
    random_state: int = 42,
) -> Pipeline:
    """Wrap feature extraction, dense preprocessing, and an estimator into one Pipeline."""
    preprocessor = build_preprocessor(
        title_svd_components=title_svd_components,
        tags_svd_components=tags_svd_components,
        max_tfidf_features=max_tfidf_features,
        min_df=min_df,
        random_state=random_state,
    )
    return Pipeline(
        [
            ("features", PrepublishFeatureExtractor()),
            ("preprocess", preprocessor),
            ("model", estimator),
        ]
    )


def make_cv_splitters(
    *,
    n_splits: int = 5,
    random_state: int = 42,
) -> tuple[KFold, StratifiedKFold]:
    """Return consistent KFold (Q5) and StratifiedKFold (Q6) cross-validation splitters."""
    cv_reg = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    cv_cls = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    return cv_reg, cv_cls
