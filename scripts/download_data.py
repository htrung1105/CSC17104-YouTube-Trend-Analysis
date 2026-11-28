"""Fetch and verify the raw CSV used by this project."""

import hashlib
import io
import zipfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data/raw/youtube_data.csv"
SOURCE = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "cyberevil545/youtube-videos-data-for-ml-and-trend-analysis"
)
SHA256 = "5680fb6aaf09af28c08d424d5e922bff5635d9e10bf7492f8d8ecda146b073ef"


def main() -> None:
    exists = RAW.is_file()
    if exists:
        data = RAW.read_bytes()
    else:
        with urlopen(SOURCE, timeout=60) as response:
            archive = response.read()
        with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
            data = bundle.read(RAW.name)

    if hashlib.sha256(data).hexdigest() != SHA256:
        raise SystemExit(f"Unexpected checksum for {RAW.name}. See data/raw/README.md.")
    if not exists:
        RAW.parent.mkdir(parents=True, exist_ok=True)
        RAW.write_bytes(data)
    print(f"Verified {RAW.relative_to(ROOT)} (SHA-256).")


if __name__ == "__main__":
    main()
