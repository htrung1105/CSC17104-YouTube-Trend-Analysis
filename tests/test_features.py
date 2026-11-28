"""Unit tests for reusable feature engineering and ML leakage-prevention guards."""

from __future__ import annotations

import unittest

import numpy as np
import pandas as pd

from src.features import (
    ENGINEERED_ML_COLS,
    EXCLUDED_ML_COLS,
    PREPUBLISH_RAW_COLS,
    PrepublishFeatureExtractor,
    add_technical_features,
    add_text_features,
    validate_prepublish_frame,
)


def _make_sample_raw_frame() -> pd.DataFrame:
    """Create a small DataFrame covering technical anomalies, text sentinels, and non-ASCII."""
    return pd.DataFrame(
        {
            "category": ["Music", "Gaming", "Education", "People & Blogs", "Science & Technology"],
            "duration": [30, 120, 420, 1200, 2400],
            "bitrate": [800, 1500, 2400, 4000, 6000],
            "height": [1920, 480, 1280, 360, 1080],  # mix of swapped and normal ordering
            "width": [1080, 854, 720, 640, 1920],
            "frame rate": [29.97, 25.0, 30.0, 24.0, 59.94],
            "title": [
                "",
                "ABC def",
                "مرحبا بالعالم",  # non-ASCII cased/uncased script
                "How does this work?!",
                "Normal Title!",
            ],
            "description": [
                "",
                "Visit https://example.com for details",
                "Plain description without URL",
                "Check www.example.org today",
                "   ",
            ],
            "hashtags": [
                "None",
                "music, pop music, , live",
                "",
                "tutorial",
                "tech, python, data science",
            ],
        }
    )


class TestFeatures(unittest.TestCase):
    """Tests for src.features helpers and PrepublishFeatureExtractor."""

    def test_add_technical_features_normalizes_dimensions_and_bins(self) -> None:
        raw = _make_sample_raw_frame()
        out = add_technical_features(raw)

        self.assertTrue((out["dim_long"] >= out["dim_short"]).all())
        self.assertEqual(out["dim_short"].tolist(), [1080.0, 480.0, 720.0, 360.0, 1080.0])
        self.assertEqual(out["dim_long"].tolist(), [1920.0, 854.0, 1280.0, 640.0, 1920.0])
        self.assertEqual(out["is_hd"].tolist(), [1, 0, 1, 0, 1])
        self.assertEqual(
            out["resolution_group"].astype(str).tolist(),
            [">900p", "361-600p", "601-900p", "<=360p", ">900p"],
        )
        self.assertEqual(
            out["duration_group"].astype(str).tolist(),
            ["<1m", "1-3m", "3-10m", "10-30m", ">=30m"],
        )
        expected_bpp_row0 = (800.0 * 1000.0) / (1920.0 * 1080.0)
        self.assertAlmostEqual(float(out.loc[0, "bitrate_per_pixel"]), expected_bpp_row0)

    def test_add_text_features_handles_sentinels_links_and_non_ascii(self) -> None:
        raw = _make_sample_raw_frame()
        out = add_text_features(raw)

        self.assertEqual(out["title_len"].tolist(), [0, 7, 13, 20, 13])
        self.assertEqual(out["title_word_count"].tolist(), [0, 2, 2, 4, 2])
        self.assertAlmostEqual(float(out.loc[0, "title_upper_ratio"]), 0.0)
        self.assertAlmostEqual(float(out.loc[1, "title_upper_ratio"]), 0.5)
        self.assertAlmostEqual(float(out.loc[2, "title_upper_ratio"]), 0.0)

        self.assertEqual(out["title_has_question"].tolist(), [0, 0, 0, 1, 0])
        self.assertEqual(out["title_has_exclam"].tolist(), [0, 0, 0, 1, 1])

        self.assertEqual(out["has_description"].tolist(), [0, 1, 1, 1, 0])
        self.assertEqual(out["desc_has_link"].tolist(), [0, 1, 0, 1, 0])

        self.assertEqual(out["hashtags_clean"].tolist()[0], "")
        self.assertEqual(out["hashtags_clean"].tolist()[2], "")
        self.assertEqual(out["hashtag_count"].tolist(), [0, 3, 0, 1, 3])
        self.assertEqual(out["has_hashtags"].tolist(), [0, 1, 0, 1, 1])

    def test_prepublish_extractor_rejects_every_excluded_column(self) -> None:
        base = _make_sample_raw_frame()
        for col in EXCLUDED_ML_COLS:
            with self.subTest(excluded_col=col):
                leaky = base.copy()
                leaky[col] = 1
                with self.assertRaises(ValueError):
                    validate_prepublish_frame(leaky)
                with self.assertRaises(ValueError):
                    PrepublishFeatureExtractor().fit(leaky)

    def test_prepublish_extractor_rejects_missing_required_column(self) -> None:
        base = _make_sample_raw_frame().drop(columns=[PREPUBLISH_RAW_COLS[-1]])
        with self.assertRaises(ValueError):
            validate_prepublish_frame(base)

    def test_prepublish_extractor_outputs_expected_schema(self) -> None:
        raw = _make_sample_raw_frame()
        raw["category"] = raw["category"].astype("category")
        extractor = PrepublishFeatureExtractor()
        transformed = extractor.fit_transform(raw)

        self.assertEqual(tuple(transformed.columns), ENGINEERED_ML_COLS)
        self.assertEqual(tuple(extractor.get_feature_names_out()), ENGINEERED_ML_COLS)
        self.assertEqual(int(transformed.isna().sum().sum()), 0)
        self.assertEqual(transformed["category"].dtype, np.dtype("O"))


if __name__ == "__main__":
    unittest.main()
