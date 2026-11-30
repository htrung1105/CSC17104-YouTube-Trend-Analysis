"""Baseline data cleaning and path utilities for the YouTube dataset."""

from __future__ import annotations

import html
from pathlib import Path

import pandas as pd

CATEGORY_TYPO_MAP: dict[str, str] = {
    "Nonprofits & Activis": "Nonprofits & Activism",
}

CLEANED_DATA_REL_PATH = Path("data") / "processed" / "youtube_data_cleaned.csv"


def get_project_root() -> Path:
    """Return the repository root directory regardless of current working directory."""
    return Path(__file__).resolve().parent.parent


def get_cleaned_data_path() -> Path:
    """Return the default path of the shared cleaned dataset."""
    return get_project_root() / CLEANED_DATA_REL_PATH


def save_cleaned(df: pd.DataFrame, path: Path | None = None) -> Path:
    """Write the cleaned dataset to CSV, creating parent directories if needed."""
    output_path = get_cleaned_data_path() if path is None else Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8", lineterminator="\n")
    return output_path


def load_cleaned(path: Path | None = None) -> pd.DataFrame:
    """Read the shared cleaned CSV with its '' / 'None' text sentinels and category dtypes intact.

    Plain ``pd.read_csv`` turns '' and 'None' into NaN (pandas default NA strings) and drops
    the category dtype, so every notebook must load the cleaned data through this function.
    """
    if path is None:
        path = get_cleaned_data_path()
    if not Path(path).exists():
        raise FileNotFoundError(
            f"{path} not found. Run notebooks/01_collection_exploration.ipynb first."
        )
    df = pd.read_csv(path, keep_default_na=False)
    for col in ("category", "codec"):
        df[col] = df[col].astype("category")
    return df


def _unescape_html_fixed_point(text: str, max_passes: int = 5) -> str:
    """Decode HTML character references iteratively to resolve double-escaped text."""
    current = text
    for _ in range(max_passes):
        decoded = html.unescape(current)
        if decoded == current:
            break
        current = decoded
    return current


def _decode_text_column(series: pd.Series) -> tuple[pd.Series, int]:
    """Decode HTML entities on a text column and return updated series plus changed count."""
    as_text = series.fillna("").astype(str)
    decoded = as_text.map(_unescape_html_fixed_point)
    changed_count = int((as_text != decoded).sum())
    decoded = decoded.str.replace(r"\r\n?|[\u2028\u2029]", "\n", regex=True)
    return decoded, changed_count


def clean_baseline_data(df: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Apply baseline cleaning rules and return a cleaned copy of the YouTube dataset."""
    cleaned = df.copy()
    initial_rows = len(cleaned)
    if verbose:
        print(
            f"[Baseline Cleaning] Initial dataset: {initial_rows:,} rows x {cleaned.shape[1]} cols"
        )

    # a) Decode HTML entities and normalize empty/whitespace text metadata
    title_decoded, title_changed = _decode_text_column(cleaned["title"])
    desc_decoded, desc_changed = _decode_text_column(cleaned["description"])
    tags_decoded, tags_changed = _decode_text_column(cleaned["hashtags"])

    title_blank_mask = title_decoded.str.strip() == ""
    desc_blank_mask = desc_decoded.str.strip() == ""
    tags_blank_mask = tags_decoded.str.strip() == ""

    cleaned["title"] = title_decoded.where(~title_blank_mask, "")
    cleaned["description"] = desc_decoded.where(~desc_blank_mask, "")
    cleaned["hashtags"] = tags_decoded.where(~tags_blank_mask, "None")

    if verbose:
        print(
            "[Step a] HTML decode & text normalization\n"
            f"         - Decoded HTML entities: title={title_changed:,}, "
            f"description={desc_changed:,}, hashtags={tags_changed:,}\n"
            f"         - Normalized blank title: {int(title_blank_mask.sum()):,} -> ''\n"
            f"         - Normalized blank description: {int(desc_blank_mask.sum()):,} -> ''\n"
            f"         - Normalized blank hashtags: {int(tags_blank_mask.sum()):,} -> 'None'\n"
            f"         - Rows remaining: {len(cleaned):,}"
        )

    # b) Fix known category label truncation typo
    typo_mask = cleaned["category"].isin(CATEGORY_TYPO_MAP)
    typo_count = int(typo_mask.sum())
    cleaned["category"] = cleaned["category"].replace(CATEGORY_TYPO_MAP)
    if verbose:
        print(
            "[Step b] Category typo fix ('Nonprofits & Activis' -> 'Nonprofits & Activism')\n"
            f"         - Updated {typo_count:,} rows | remaining: {len(cleaned):,}"
        )

    # c) Filter invalid non-positive views (division-by-zero / log-scale issues)
    before_views = len(cleaned)
    cleaned = cleaned[cleaned["views"] > 0].copy()
    views_removed = before_views - len(cleaned)
    if verbose:
        print(
            "[Step c] Filter invalid views <= 0\n"
            f"         - Removed {views_removed:,} rows | remaining: {len(cleaned):,}"
        )

    # d) Filter invalid non-positive overall bitrate
    before_bitrate = len(cleaned)
    cleaned = cleaned[cleaned["bitrate"] > 0].copy()
    bitrate_removed = before_bitrate - len(cleaned)
    if verbose:
        print(
            "[Step d] Filter invalid bitrate <= 0\n"
            f"         - Removed {bitrate_removed:,} rows | remaining: {len(cleaned):,}"
        )

    # e) Cast discrete categorical attributes to pandas category dtype
    cleaned["category"] = cleaned["category"].astype("category")
    cleaned["codec"] = cleaned["codec"].astype("category")
    cleaned = cleaned.reset_index(drop=True)
    if verbose:
        total_removed = initial_rows - len(cleaned)
        print(
            "[Step e] Cast 'category' & 'codec' to category dtype\n"
            f"         - Final shape: {len(cleaned):,} rows x {cleaned.shape[1]} cols "
            f"(total removed: {total_removed:,})"
        )

    return cleaned


def verify_cleaned_data(
    cleaned_df: pd.DataFrame,
    reloaded_df: pd.DataFrame,
    *,
    expected_rows: int | None = None,
    expected_blank_titles: int | None = None,
    expected_blank_descriptions: int | None = None,
    expected_none_hashtags: int | None = None,
) -> None:
    """Verify integrity and CSV round-trip consistency of the cleaned dataset."""
    assert len(cleaned_df) == len(reloaded_df), "Số dòng không khớp!"
    if expected_rows is not None:
        assert len(reloaded_df) == expected_rows, "Số dòng không khớp!"

    assert cleaned_df.isna().sum().sum() == 0 and reloaded_df.isna().sum().sum() == 0, (
        "Còn giá trị NaN!"
    )
    assert str(reloaded_df["category"].dtype) == "category", "category chưa được ép kiểu category!"
    assert str(reloaded_df["codec"].dtype) == "category", "codec chưa được ép kiểu category!"
    for typo_cat in CATEGORY_TYPO_MAP:
        assert typo_cat not in reloaded_df["category"].cat.categories, "Còn lỗi chính tả category!"

    assert (reloaded_df["views"] > 0).all() and (reloaded_df["bitrate"] > 0).all(), (
        "Còn giá trị <= 0 bất hợp lệ!"
    )

    blank_titles = int((reloaded_df["title"] == "").sum())
    assert blank_titles == int((cleaned_df["title"] == "").sum()), "Chuẩn hóa title trắng sai!"
    if expected_blank_titles is not None:
        assert blank_titles == expected_blank_titles, "Chuẩn hóa title trắng sai!"

    blank_descriptions = int((reloaded_df["description"] == "").sum())
    assert blank_descriptions == int((cleaned_df["description"] == "").sum()), (
        "Chuẩn hóa description sai!"
    )
    if expected_blank_descriptions is not None:
        assert blank_descriptions == expected_blank_descriptions, "Chuẩn hóa description sai!"

    none_hashtags = int((reloaded_df["hashtags"] == "None").sum())
    assert none_hashtags == int((cleaned_df["hashtags"] == "None").sum()), (
        "Chuẩn hóa hashtags sai!"
    )
    if expected_none_hashtags is not None:
        assert none_hashtags == expected_none_hashtags, "Chuẩn hóa hashtags sai!"

    for col in ("title", "description", "hashtags"):
        assert (reloaded_df[col] == reloaded_df[col].map(html.unescape)).all(), (
            f"Còn ký tự HTML ở cột {col}!"
        )

