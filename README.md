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
├── requirements.txt
└── README.md
```

## Setup & Installation
1. Clone the repository.
2. (Optional but recommended) Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Place original datasets in `data/raw/` and cleaned/feature-engineered outputs in `data/processed/`.

## Research Questions
- Which features are most associated with high view counts and engagement?
- How do category and publish timing affect trending behavior?
- Can we predict engagement metrics using video metadata?
- What statistical differences exist across categories/channels/regions?
