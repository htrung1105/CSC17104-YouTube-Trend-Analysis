#!/usr/bin/env bash
# One-time local setup: tools + notebook-aware git diff/merge + pre-commit hooks.
set -euo pipefail
pip install -r requirements-dev.txt
nbdime config-git --enable   # nbdime diff + merge drivers for *.ipynb
pre-commit install
echo "On a notebook merge conflict run: nbdime mergetool"
