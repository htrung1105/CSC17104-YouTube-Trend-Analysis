#!/usr/bin/env python3
"""Fail if any given notebook (default: all tracked) still holds an unresolved merge.

Three states a bad notebook merge leaves behind, all detected here:
  * plain git markers at line start (git's text merge broke the JSON),
  * nbdime inline markers inside cell sources ("<<<<<<< local" ... ">>>>>>> remote"),
  * nbdime "nbdime-conflicts" metadata entries.
Also usable as a pre-commit hook (receives changed .ipynb paths).
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

MARKER = re.compile(r"^(<{7}|>{7}) ", re.MULTILINE)  # '=======' alone is too common in prose


def tracked_notebooks() -> list[str]:
    out = subprocess.run(["git", "ls-files", "*.ipynb"], capture_output=True, text=True, check=True)
    return [f for f in out.stdout.split() if Path(f).exists()]


def main(argv: list[str]) -> int:
    bad = 0
    for name in argv or tracked_notebooks():
        text = Path(name).read_text(encoding="utf-8")
        if MARKER.search(text):
            print(f"::error file={name}::unresolved git conflict markers. "
                  f"Fix with: nbdime mergetool")
            bad += 1
            continue
        try:
            nb = json.loads(text)
        except json.JSONDecodeError as exc:
            print(f"::error file={name}::invalid notebook JSON ({exc}). "
                  f"Run: nbdime mergetool")
            bad += 1
            continue
        in_cells = any(
            MARKER.search("".join(c.get("source", [])))
            for c in nb.get("cells", [])
        )
        if in_cells or "nbdime-conflicts" in text:
            print(f"::error file={name}::unresolved nbdime merge conflict in cells/metadata. "
                  f"Fix with: nbdime mergetool")
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
