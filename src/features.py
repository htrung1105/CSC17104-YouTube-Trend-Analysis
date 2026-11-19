"""Reusable feature engineering and leakage-prevention guards for Q3, Q4, and ML (Q5-Q6)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

LEAKAGE_COLS: tuple[str, ...] = ("views", "likes", "comments")
IDENTIFIER_COLS: tuple[str, ...] = ("video_id", "url")
EXCLUDED_TECHNICAL_COLS: tuple[str, ...] = ("frame rate(est.)", "bitrate(video)", "codec")
EXCLUDED_ML_COLS: tuple[str, ...] = (
    LEAKAGE_COLS + IDENTIFIER_COLS + EXCLUDED_TECHNICAL_COLS
)

PREPUBLISH_RAW_COLS: tuple[str, ...] = (
    "category",
    "duration",
    "bitrate",
    "height",
    "width",
    "frame rate",
    "title",
    "description",
    "hashtags",
)

DURATION_BIN_EDGES: tuple[float, ...] = (0.0, 60.0, 180.0, 600.0, 1800.0, float("inf"))
DURATION_BIN_LABELS: tuple[str, ...] = ("<1m", "1-3m", "3-10m", "10-30m", ">30m")

VIEWS_BIN_EDGES: tuple[float, ...] = (0.0, 100.0, 1000.0, 100000.0, float("inf"))
VIEWS_BIN_LABELS: tuple[str, ...] = ("<100", "100-1k", "1k-100k", ">=100k")

RESOLUTION_BIN_EDGES: tuple[float, ...] = (0.0, 360.0, 600.0, 900.0, float("inf"))
RESOLUTION_BIN_LABELS: tuple[str, ...] = ("<=360p", "480p", "720p", ">=1080p")

SKEWED_NUMERIC_FEATURES: tuple[str, ...] = (
    "duration",
    "bitrate",
    "bitrate_per_pixel",
    "desc_len",
    "hashtag_count",
)
LINEAR_NUMERIC_FEATURES: tuple[str, ...] = (
    "dim_long",
    "dim_short",
    "frame rate",
    "title_len",
    "title_word_count",
    "title_upper_ratio",
)
BINARY_FEATURES: tuple[str, ...] = (
    "is_hd",
    "title_has_question",
    "title_has_exclam",
    "has_description",
    "desc_has_link",
    "has_hashtags",
)
CATEGORICAL_FEATURES: tuple[str, ...] = ("category",)
TEXT_TITLE_COL: str = "title"
TEXT_HASHTAGS_COL: str = "hashtags_clean"

ENGINEERED_ML_COLS: tuple[str, ...] = (
    SKEWED_NUMERIC_FEATURES
    + LINEAR_NUMERIC_FEATURES
    + BINARY_FEATURES
    + CATEGORICAL_FEATURES
    + (TEXT_TITLE_COL, TEXT_HASHTAGS_COL)
)

EXCLUSION_REASONS: dict[str, str] = {
    "views": "Biến mục tiêu (target) — chỉ phát sinh sau khi xuất bản.",
    "likes": "Rò rỉ dữ liệu (post-publish engagement, Spearman rho=0.74 với views).",
    "comments": "Rò rỉ dữ liệu (post-publish engagement, Spearman rho=0.56 với views).",
    "video_id": "Định danh duy nhất cho từng video (không có giá trị tổng quát hóa).",
    "url": "Đường dẫn suy trực tiếp từ video_id (định danh).",
    "frame rate(est.)": "Nhiễu stream header nghiêm trọng (64.84% bản ghi bằng 0).",
    "bitrate(video)": (
        "Đa cộng tuyến gần hoàn toàn với bitrate tổng (rho=0.98) và có lỗi <=0 / >bitrate "
        "(giữ trong dataset sạch để kiểm định D6 cho Q3, loại khỏi ML)."
    ),
    "codec": (
        "Gần như hằng số (99.67% h264; 3 nhóm còn lại rất hiếm) — giữ cho D6 của Q3, loại khỏi ML."
    ),
}


def _compute_upper_ratio(text: str) -> float:
    """Return uppercase ratio over cased characters so non-ASCII scripts do not dilute it."""
    if not text:
        return 0.0
    upper_count = 0
    cased_count = 0
    for ch in text:
        if ch.isupper():
            upper_count += 1
            cased_count += 1
        elif ch.islower():
            cased_count += 1
    if cased_count == 0:
        return 0.0
    return float(upper_count / cased_count)


def _count_hashtags(cleaned_tags: str) -> int:
    """Count non-empty comma-separated tags from cleaned hashtags text."""
    if not cleaned_tags:
        return 0
    return sum(1 for tag in cleaned_tags.split(",") if tag.strip())


def add_technical_features(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of ``frame`` enriched with normalized resolution and bitrate features."""
    result = frame.copy()
    height_vals = pd.to_numeric(result["height"], errors="coerce").to_numpy(dtype=float)
    width_vals = pd.to_numeric(result["width"], errors="coerce").to_numpy(dtype=float)

    dim_long = np.maximum(height_vals, width_vals)
    dim_short = np.minimum(height_vals, width_vals)
    pixel_area = np.maximum(dim_long * dim_short, 1.0)
    bitrate_vals = pd.to_numeric(result["bitrate"], errors="coerce").to_numpy(dtype=float)
    duration_vals = pd.to_numeric(result["duration"], errors="coerce")

    result["dim_long"] = dim_long
    result["dim_short"] = dim_short
    result["aspect_ratio"] = dim_long / np.maximum(dim_short, 1.0)
    result["resolution_group"] = pd.cut(
        pd.Series(dim_short, index=result.index),
        bins=list(RESOLUTION_BIN_EDGES),
        labels=list(RESOLUTION_BIN_LABELS),
        right=True,
        ordered=True,
    )
    result["is_hd"] = (dim_short >= 720.0).astype("int8")
    result["bitrate_per_pixel"] = (bitrate_vals * 1000.0) / pixel_area
    result["duration_group"] = pd.cut(
        duration_vals,
        bins=list(DURATION_BIN_EDGES),
        labels=list(DURATION_BIN_LABELS),
        right=False,
        ordered=True,
    )
    return result


def add_text_features(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of ``frame`` enriched with pre-publish text metadata features."""
    result = frame.copy()

    title_str = result["title"].fillna("").astype(str)
    desc_str = result["description"].fillna("").astype(str)
    tags_str = result["hashtags"].fillna("None").astype(str)

    title_stripped = title_str.str.strip()
    desc_stripped = desc_str.str.strip()
    tags_stripped = tags_str.str.strip()

    hashtags_clean = tags_stripped.where(~tags_stripped.isin({"", "None"}), "")
    hashtag_count = hashtags_clean.map(_count_hashtags).astype("int64")

    result["title"] = title_str
    result["title_len"] = title_stripped.str.len().astype("int64")
    result["title_word_count"] = title_stripped.str.split().str.len().astype("int64")
    result["title_upper_ratio"] = title_str.map(_compute_upper_ratio).astype("float64")
    result["title_has_question"] = title_str.str.contains("?", regex=False).astype("int8")
    result["title_has_exclam"] = title_str.str.contains("!", regex=False).astype("int8")

    result["desc_len"] = desc_stripped.str.len().astype("int64")
    result["has_description"] = (desc_stripped != "").astype("int8")
    result["desc_has_link"] = desc_str.str.contains(
        r"https?://|www\.", case=False, regex=True
    ).astype("int8")

    result["hashtags_clean"] = hashtags_clean
    result["hashtag_count"] = hashtag_count
    result["has_hashtags"] = (hashtag_count > 0).astype("int8")
    return result


def validate_prepublish_frame(frame: pd.DataFrame) -> None:
    """Ensure ``frame`` contains only allowed pre-publish columns and no leakage columns."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("Expected input X to be a pandas DataFrame.")

    forbidden_present = [col for col in EXCLUDED_ML_COLS if col in frame.columns]
    if forbidden_present:
        raise ValueError(
            "Data leakage / excluded columns detected in ML input: "
            f"{forbidden_present}. Remove them before passing data to the ML pipeline."
        )

    missing_required = [col for col in PREPUBLISH_RAW_COLS if col not in frame.columns]
    if missing_required:
        raise ValueError(
            f"Missing required pre-publish columns for ML feature extraction: {missing_required}."
        )


def extract_prepublish_features(frame: pd.DataFrame) -> pd.DataFrame:
    """Validate pre-publish columns and return engineered ML feature matrix."""
    validate_prepublish_frame(frame)
    enriched = add_text_features(add_technical_features(frame))
    features = enriched.loc[:, list(ENGINEERED_ML_COLS)].copy()
    # Keep object dtype (preserving NaN) so sklearn imputers/OHE handle unseen categories.
    features["category"] = features["category"].astype(object)
    return features


class PrepublishFeatureExtractor(TransformerMixin, BaseEstimator):
    """Stateless scikit-learn transformer extracting pre-publish features with leakage checks."""

    def fit(self, X: pd.DataFrame, y: Any = None) -> PrepublishFeatureExtractor:
        """Validate input schema and record fitted input/output feature metadata."""
        validate_prepublish_frame(X)
        self.feature_names_in_ = np.asarray(list(X.columns), dtype=object)
        self.n_features_in_ = X.shape[1]
        self.feature_names_out_ = np.asarray(ENGINEERED_ML_COLS, dtype=object)
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Transform raw pre-publish columns into engineered ML features."""
        return extract_prepublish_features(X)

    def get_feature_names_out(self, input_features: Any = None) -> np.ndarray:
        """Return output column names in fixed deterministic order."""
        return np.asarray(ENGINEERED_ML_COLS, dtype=object)
