"""Download and verify the raw YouTube dataset with manual fallback instructions."""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from src.preprocessing import get_project_root

RAW_DATA_REL_PATH = Path("data") / "raw" / "youtube_data.csv"
KAGGLE_DATASET_PAGE = (
    "https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis"
)
KAGGLE_DOWNLOAD_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "cyberevil545/youtube-videos-data-for-ml-and-trend-analysis"
)
RAW_SHA256 = "5680fb6aaf09af28c08d424d5e922bff5635d9e10bf7492f8d8ecda146b073ef"


def get_raw_data_path() -> Path:
    """Return the default path of the raw CSV dataset."""
    return get_project_root() / RAW_DATA_REL_PATH


def _manual_download_message(target_path: Path, reason: str) -> str:
    """Build a clear error message with manual download and placement instructions."""
    return (
        f"Không thể tự động chuẩn bị dữ liệu gốc tại '{target_path}'.\n"
        f"Error: {reason}\n\n"
        "Hướng dẫn tải thủ công:\n"
        f"1. Mở trang Kaggle: {KAGGLE_DATASET_PAGE}\n"
        "2. Tải file nén ZIP của bộ dữ liệu về máy.\n"
        "3. Giải nén và đặt đúng tệp 'youtube_data.csv' vào thư mục:\n"
        f"   {target_path} (relative path: data/raw/youtube_data.csv)\n"
        f"4. (Tùy chọn kiểm tra) Mã SHA-256 chuẩn của tệp gốc là:\n   {RAW_SHA256}\n"
        "5. Sau khi lưu đúng vị trí, chạy lại cell này (hoặc `python -m src.download_data`)."
    )


def _extract_csv_from_zip(archive_bytes: bytes, preferred_name: str) -> bytes:
    """Extract CSV bytes from a downloaded Kaggle ZIP archive."""
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as bundle:
        names = bundle.namelist()
        if preferred_name in names:
            return bundle.read(preferred_name)
        if "youtube_data.csv" in names:
            return bundle.read("youtube_data.csv")
        csv_members = [name for name in names if name.lower().endswith(".csv")]
        if len(csv_members) == 1:
            return bundle.read(csv_members[0])
        raise KeyError(f"Expected '{preferred_name}' in archive, found: {names}")


def ensure_raw_data(
    path: Path | None = None,
    *,
    verify_checksum: bool = True,
    timeout: int = 60,
    expected_sha256: str = RAW_SHA256,
) -> Path:
    """Ensure ``youtube_data.csv`` exists locally (downloading if missing) and verify SHA-256."""
    target_path = get_raw_data_path() if path is None else Path(path)

    if target_path.is_file():
        data = target_path.read_bytes()
        if verify_checksum:
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected_sha256:
                msg = _manual_download_message(
                    target_path,
                    f"SHA-256 không khớp (nhận được {actual}, kỳ vọng {expected_sha256}).",
                )
                print(msg)
                raise RuntimeError(msg)
        print(f"Đã xác minh dữ liệu gốc: {target_path.name} (SHA-256 hợp lệ).")
        return target_path

    print(f"Chưa thấy {target_path}. Đang tải bộ dữ liệu từ Kaggle...")
    try:
        with urlopen(KAGGLE_DOWNLOAD_URL, timeout=timeout) as response:
            archive_bytes = response.read()
        data = _extract_csv_from_zip(archive_bytes, target_path.name)
        if verify_checksum:
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected_sha256:
                msg = _manual_download_message(
                    target_path,
                    f"Tệp tải về bị sai SHA-256 ({actual} != {expected_sha256}).",
                )
                print(msg)
                raise RuntimeError(msg)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_bytes(data)
    except RuntimeError:
        raise
    except (URLError, HTTPError, TimeoutError, OSError, zipfile.BadZipFile, KeyError) as exc:
        msg = _manual_download_message(target_path, f"{type(exc).__name__}: {exc}")
        print(msg)
        raise RuntimeError(msg) from exc

    print(f"Tải thành công và lưu tại: {target_path} (SHA-256 hợp lệ).")
    return target_path


def main() -> None:
    """CLI entry point to download and verify the raw dataset."""
    ensure_raw_data()


if __name__ == "__main__":
    main()
