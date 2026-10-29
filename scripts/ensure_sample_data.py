#!/usr/bin/env python3
"""Make sure notebooks can find their dataset in data/raw/.

Default: copy tests/fixtures/youtube_data_sample.csv to data/raw/youtube_data.csv
only when that file is missing or empty (e.g. dataset is git-ignored / LFS).
--force: always replace it with the small sample (fast CI runs; never use locally,
it overwrites the real dataset).
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "tests" / "fixtures" / "youtube_data_sample.csv"
TARGET = ROOT / "data" / "raw" / "youtube_data.csv"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="overwrite even if the dataset exists")
    args = ap.parse_args()

    present = TARGET.exists() and TARGET.stat().st_size > 0
    if present and not args.force:
        print(f"Dataset found: {TARGET.relative_to(ROOT)} ({TARGET.stat().st_size:,} bytes)")
        return 0
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SAMPLE, TARGET)
    print(f"::notice::Using sample dataset -> {TARGET.relative_to(ROOT)} "
          f"({'forced' if present else 'real data missing'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
