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

### Track A: Category Dynamics & Duration Patterns
*Phụ trách: Lê Công Anh Khoa ([@AnhKhoaaaa](https://github.com/AnhKhoaaaa)) — `notebooks/01_analysis_q1_q2.ipynb`*
- **Q1:** Một thể loại có số lượng video lớn nhất có thực sự đạt hiệu suất lượt xem cao nhất, hay những thể loại có ít video hơn lại sở hữu lượt xem trung bình trên mỗi video cao hơn?
- **Q2:** Mối quan hệ giữa thời lượng video và lượt xem thay đổi như thế nào giữa các thể loại YouTube, và khoảng thời lượng nào gắn liền với mức lượt xem điển hình cao hơn trong từng thể loại?

### Track B: Technical Stream Specs & Text Metadata
*Phụ trách: Nguyễn Lê Hoàng Trung ([@htrung1105](https://github.com/htrung1105)) — `notebooks/02_analysis_q3_q4.ipynb`*
- **Q3:** Thông số kỹ thuật (độ phân giải, bitrate, codec) có liên hệ với lượt xem khi đã kiểm soát thể loại và thời lượng không?
- **Q4:** Đặc điểm tiêu đề, mô tả và hashtag tác động đến tỷ lệ tương tác (like_rate, comment_rate) trên mỗi lượt xem như thế nào?

### Track C: Predictive Modeling & Machine Learning
*Phụ trách: Nguyễn Lê Hoàng Trung ([@htrung1105](https://github.com/htrung1105)) & Nguyễn Hữu Hoàng Long ([@HoangLongNha](https://github.com/HoangLongNha)) — `notebooks/03_ml_modeling.ipynb`*
- **Q5 & Q6:** Xây dựng pipeline học máy dự đoán tiềm năng tương tác và phân tích mức độ quan trọng của các đặc trưng (feature importance).

## Continuous Integration
`.github/workflows/ci.yml` runs one job on PRs/pushes to `main` and `develop`:
`pip check` (kiểm tra tính tương thích thư viện) → conflict-marker scan (`check_notebook_conflicts.py`) → `ruff check` trên `src/` và `notebooks/` → chạy kiểm thử toàn bộ notebook từ trên xuống dưới (`pytest --nbmake`, timeout 900s).

Notebooks may be committed **with outputs**. Read data via `Path.cwd().parent / "data" / "raw"` (nbmake runs from `notebooks/`); add any new third-party import to `requirements.txt` with an exact pin. Notebook merge conflicts: `nbdime mergetool` (after `scripts/setup_dev.sh`).
