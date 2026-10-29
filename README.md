# CSC17104-YouTube-Trend-Analysis

## Project Overview
This repository contains the final project for **CSC17104 - Programming for Data Science (HCMUS)**, focused on analyzing YouTube video trends. The project aims to perform exploratory data analysis, derive statistical insights, and build machine learning models to better understand engagement patterns.

## Dataset Information
The project uses a **Kaggle YouTube trending videos dataset**. Typical fields include video metadata, publishing information, channel details, category labels, and engagement metrics such as views, likes, comments, and trend timing.

## Project Structure
```
CSC17104-YouTube-Trend-Analysis/
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   └── processed/
│       └── .gitkeep
├── notebooks/
│   └── .gitkeep
├── src/
│   └── .gitkeep
├── docs/
│   └── .gitkeep
├── scripts/            # CI helpers (requirements audit, sample data, notebook conflict tools)
├── tests/fixtures/     # small sample CSV used when data/raw/ is missing in CI
├── .github/workflows/ci.yml
├── pyproject.toml      # ruff, pytest, requirements-audit config
├── requirements.txt    # runtime deps, strictly pinned (==)
├── requirements-dev.txt
└── README.md
```

## Setup & Installation
1. Clone the repository.
2. (Optional but recommended) Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Developer setup (ruff, nbdime merge driver, pre-commit hooks): `scripts/setup_dev.sh`
5. Place original datasets in `data/raw/` and cleaned/feature-engineered outputs in `data/processed/`.

## Research Questions
- Which features are most associated with high view counts and engagement?
- How do category and publish timing affect trending behavior?
- Can we predict engagement metrics using video metadata?
- What statistical differences exist across categories/channels/regions?

## Continuous Integration
`.github/workflows/ci.yml` runs one job on PRs/pushes to `main` and `develop`:
`pip check` (kiểm tra tính tương thích thư viện) → conflict-marker scan (`check_notebook_conflicts.py`) → `ruff check` trên `src/` và `notebooks/` → chạy kiểm thử toàn bộ notebook từ trên xuống dưới (`pytest --nbmake`, timeout 900s).

Notebooks may be committed **with outputs**. Read data via `Path.cwd().parent / "data" / "raw"` (nbmake runs from `notebooks/`); add any new third-party import to `requirements.txt` with an exact pin. Notebook merge conflicts: `nbdime mergetool` (after `scripts/setup_dev.sh`).
