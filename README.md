# CSC17104-YouTube-Trend-Analysis

Đồ án cuối kỳ môn **CSC17104 - Lập trình cho Khoa học Dữ liệu (Khoa CNTT - Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM)**. Dự án thực hiện quy trình Khoa học Dữ liệu hoàn chỉnh trên tập dữ liệu metadata video YouTube: từ thu thập, khám phá, làm sạch, phân tích thống kê chuyên sâu đến xây dựng pipeline Machine Learning không rò rỉ dữ liệu.

---

## 1. Thành viên nhóm & MSSV (Team Members)

| STT | Họ và tên | MSSV | GitHub | Vai trò chính |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Lê Công Anh Khoa |   | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | Thu thập, EDA & Làm sạch dữ liệu (`#43`); Track A — Q1 & Q2 (`#44`) |
| 2 | Nguyễn Lê Hoàng Trung |   | [@htrung1105](https://github.com/htrung1105) | Track B — Q3 & Q4 (`#45`); ML Phần 1 — Pipeline & Features (`#46`); Tổng hợp & Điều phối (`#47`) |
| 3 | Nguyễn Hữu Hoàng Long |   | [@HoangLongNha](https://github.com/HoangLongNha) | ML Phần 2 — Huấn luyện, Tuning, Đánh giá & Diễn giải (`#46`); Phối hợp tổng kết (`#47`) |

---

## 2. Phân công công việc & Câu hỏi nghiên cứu (Task Breakdown & Research Questions)

### 2.1. Bảng phân công theo GitHub Issues (#43–#47)

| Issue | Hạng mục công việc | Phụ trách | Sản phẩm chính |
| :---: | :--- | :--- | :--- |
| [#43](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/43) | Khám phá dữ liệu & Xây dựng dữ liệu sạch ban đầu | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | `notebooks/01_collection_exploration.ipynb`, `src/preprocessing.py`, `docs/data_overview.md`, `data/processed/youtube_data_cleaned.csv` |
| [#44](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/44) | Research Track A: Phân tích chuyên sâu Q1 & Q2 | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | `notebooks/02a_analysis_q1_q2.ipynb` |
| [#45](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/45) | Research Track B: Phân tích chuyên sâu Q3 & Q4 | [@htrung1105](https://github.com/htrung1105) | `notebooks/02b_analysis_q3_q4.ipynb` |
| [#46](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/46) | Machine Learning Track: Pipeline, Modeling & Đánh giá Q5, Q6 | Owner: [@HoangLongNha](https://github.com/HoangLongNha)<br>Phối hợp Pipeline & Feature: [@htrung1105](https://github.com/htrung1105) | `notebooks/03_ml_question.ipynb` |
| [#47](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/47) | Tổng hợp kết quả, Kết luận, Tài liệu & Báo cáo | Lead: [@htrung1105](https://github.com/htrung1105)<br>Phối hợp: Cả 3 thành viên | `README.md`, `LLM_USAGE.md`, `slides.pdf` |

### 2.2. Danh sách 6 câu hỏi nghiên cứu (Q1–Q6)

- **Q1 (Non-ML — [@AnhKhoaaaa](https://github.com/AnhKhoaaaa)):** Mức độ tập trung lượt xem (`views`) phân bố như thế nào giữa các thể loại video (`category`)?
- **Q2 (Non-ML — [@AnhKhoaaaa](https://github.com/AnhKhoaaaa)):** Mối quan hệ giữa thời lượng video (`duration`) và lượt xem (`views`) khác nhau ra sao theo từng thể loại?
- **Q3 (Non-ML — [@htrung1105](https://github.com/htrung1105)):** Các thông số kỹ thuật video (độ phân giải, `bitrate`, `frame rate`) có tương quan như thế nào với lượt xem sau khi kiểm soát các yếu tố nhiễu?
- **Q4 (Non-ML — [@htrung1105](https://github.com/htrung1105)):** Video có mô tả, hashtag và kiểu tiêu đề khác nhau thì tỉ lệ tương tác trên mỗi lượt xem (`likes / views`, `comments / views`) khác nhau ra sao?
- **Q5 & Q6 (ML Track — Owner: [@HoangLongNha](https://github.com/HoangLongNha), phối hợp: [@htrung1105](https://github.com/htrung1105)):** Có thể dự đoán mức độ phổ biến / nhóm tương tác của video chỉ từ các đặc trưng sẵn có trước khi xuất bản (không rò rỉ dữ liệu từ `likes`/`comments`/`views`) hay không, và những đặc trưng nào đóng góp quan trọng nhất?

---

## 3. Thông tin Bộ dữ liệu & Công trình liên quan (Dataset & Related Work)

- **Tên bộ dữ liệu:** [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis) (Kaggle)
- **Tác giả:** `cyberevil545`
- **Quy mô:**
  - Dữ liệu thô (`data/raw/youtube_data.csv`): **17,589 dòng × 17 cột** (~6.3 MB), mỗi dòng tương ứng một video YouTube duy nhất (`video_id`).
  - Dữ liệu sạch dùng chung (`data/processed/youtube_data_cleaned.csv`): **17,415 dòng × 17 cột** (`0` null), được tạo bởi `clean_baseline_data()` trong [`src/preprocessing.py`](src/preprocessing.py) (`17,589` → `17,418` sau khi lọc `views <= 0` → `17,415` sau khi lọc `bitrate <= 0`).
- **Thời điểm công bố:** Kaggle không ghi ngày cụ thể; ảnh bìa dataset có timestamp `2025-08-13`, trang hiển thị *"Updated a year ago"* (truy cập 11/2026).
- **Giấy phép (License):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (theo trang Kaggle). Dataset gốc thuộc tác giả `cyberevil545`; `data/processed/youtube_data_cleaned.csv` là bản đã chỉnh sửa bởi nhóm (các bước ở [`docs/data_overview.md`](docs/data_overview.md)). Dữ liệu chỉ chứa **metadata công khai** từ **YouTube Data API v3**, không chứa nội dung audio/video.
- **Phương pháp thu thập & Giới hạn / Thiên lệch:**
  - Được lấy mẫu **ngẫu nhiên (Random API Sampling)** trên YouTube (bao quát cả video nhỏ vài chục lượt xem lẫn video hàng trăm triệu lượt xem, giảm thiên lệch chọn mẫu so với các tập chỉ thu thập tab *Trending*).
  - **Giới hạn chính:** (1) Dữ liệu dạng *mặt cắt ngang (cross-sectional snapshot)* không có ngày đăng tải (`published_at`), dẫn đến yếu tố nhiễu *tuổi video*; (2) Chủ kênh có thể tắt bình luận hoặc ẩn lượt thích khiến `likes == 0` (`7,918` dòng thô) và `comments == 0` (`12,899` dòng thô); (3) Cột `height > width` ở `96.17%` bản ghi (`16,916 / 17,589` dòng thô) và `frame rate(est.) == 0` ở `11,404` dòng thô.
  - Xem từ điển dữ liệu đầy đủ và báo cáo chất lượng tại [`docs/data_overview.md`](docs/data_overview.md).
- **Khai báo công trình công khai hiện có (Declaration of Existing Public Work):**
  - Tab [Code](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis/code) của dataset có 12 notebook công khai (truy cập 11/2026):

    | Notebook | Tác giả | Hướng (theo tiêu đề) |
    | :--- | :--- | :--- |
    | [YouTube Videos Dataset Analysis](https://www.kaggle.com/code/cyberevil545/youtube-videos-dataset-analysis) | Imran Shah (tác giả dataset) | EDA |
    | [Exploring YouTube Trends with Data Visualization](https://www.kaggle.com/code/xurshidtoliev/exploring-youtube-trends-with-data-visualization) | xurshid toliev | EDA / trực quan hóa |
    | [Youtube Videos Data-EDA](https://www.kaggle.com/code/nabihazahid/youtube-videos-data-eda) | nabiha zahid | EDA |
    | [▶️Youtube Trend Analysis](https://www.kaggle.com/code/muneebmm007/youtube-trend-analysis) | Muneeb_MM | Phân tích xu hướng |
    | [YouTube Videos Trend Analysis 2025](https://www.kaggle.com/code/lokendra12345/youtube-videos-trend-analysis-2025) | Lokendra Singh | Phân tích xu hướng |
    | [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/code/gauripatil2299/youtube-videos-data-for-ml-and-trend-analysis) | Gauri Patil | Chưa rõ |
    | [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/code/mahmoudredagamail/youtube-videos-data-for-ml-and-trend-analysis) | Mahmoud Gamil | Chưa rõ |
    | [Youtube Video View Prediction](https://www.kaggle.com/code/navjotkaushal/youtube-video-view-prediction) | Navjot Kaushal | Dự đoán `views` |
    | [YouTube Videos Analysis and Likes Prediction](https://www.kaggle.com/code/devraai/youtube-videos-analysis-and-likes-prediction) | Brian Risk | Dự đoán `likes` |
    | [YouTobe Likes With WeirdNN](https://www.kaggle.com/code/fanxiaomeng1991/youtobe-likes-with-weirdnn) | Fan_Xiao_Meng1991 | Dự đoán `likes` (neural net) |
    | [notebookd8e4fdbb6e](https://www.kaggle.com/code/raghavsharma22/notebookd8e4fdbb6e) | Raghav Sharma | Chưa rõ |
    | [notebook77fda27d06](https://www.kaggle.com/code/retagramyramdan/notebook77fda27d06) | Retag Ramy | Chưa rõ |

  - **Điểm khác biệt:** nhóm không tái sử dụng câu hỏi hay code từ các notebook trên. Q1–Q4 so sánh *theo thể loại* có kiểm soát biến nhiễu, bootstrap CI và kiểm tra độ vững (tiêu chí D2–D6). Q5–Q6 chỉ dùng đặc trưng có trước khi đăng, loại `likes`/`comments` khỏi tập đặc trưng, và đánh giá trong `sklearn.pipeline.Pipeline` với CV trên tập train.

---

## 4. Kết quả chính (Key Findings)

<!-- TODO: Bổ sung sau khi hoàn thành Track A (Q1–Q2), Track B (Q3–Q4) và Track C (Q5–Q6). -->
> *Đang cập nhật — sẽ tổng hợp đầy đủ các phát hiện định lượng từ Q1–Q6 sau khi hoàn thành phân tích và mô hình hóa trong Issue #47.*

---

## 5. Cấu trúc dự án (Project Structure)

```text
CSC17104-YouTube-Trend-Analysis/
├── .github/workflows/
│   └── ci.yml                             # Pipeline CI (pip check, conflict scan, ruff, nbmake)
├── data/
│   ├── raw/
│   │   ├── README.md
│   │   └── youtube_data.csv               # Dữ liệu thô (17,589 dòng × 17 cột)
│   └── processed/
│       └── youtube_data_cleaned.csv       # Dữ liệu sạch chuẩn hóa (17,415 dòng × 17 cột)
├── docs/
│   ├── CSC17104_2026_Final_Project.md     # Đề bài & tiêu chuẩn đánh giá đồ án
│   └── data_overview.md                   # Nguồn dữ liệu, từ điển 17 cột & quy tắc làm sạch
├── notebooks/
│   ├── 00_smoke_test.ipynb                # Kiểm tra môi trường & đường dẫn dữ liệu
│   ├── 01_collection_exploration.ipynb    # Phase 1–2: Thu thập, EDA sâu & Xuất dữ liệu sạch dùng chung
│   ├── 02a_analysis_q1_q2.ipynb           # Phase 3–4: Track A — Đặt câu hỏi & Phân tích chuyên sâu Q1–Q2
│   ├── 02b_analysis_q3_q4.ipynb           # Phase 3–4: Track B — Đặt câu hỏi & Phân tích chuyên sâu Q3–Q4
│   └── 03_ml_question.ipynb              # Phase 3–4: Track C — Đặt câu hỏi & Pipeline Machine Learning Q5–Q6
├── scripts/
│   ├── audit_requirements.py              # Kiểm tra pin phiên bản & import trong requirements.txt
│   ├── check_notebook_conflicts.py        # Phát hiện conflict markers / nbdime-conflicts trong .ipynb
│   └── setup_dev.sh                       # Cài đặt nhanh pre-commit & nbdime git driver
├── src/
│   ├── __init__.py
│   ├── features.py                        # Đặc trưng kỹ thuật/văn bản dùng chung & chặn rò rỉ dữ liệu ML
│   ├── ml_pipeline.py                     # Chia tập train/test, targets, baseline Q5 & ColumnTransformer
│   └── preprocessing.py                   # clean_baseline_data(), load_cleaned(), save_cleaned()
├── tests/
│   ├── test_features.py                   # Unit tests kiểm tra feature engineering & guard chống leakage
│   └── test_ml_pipeline.py                # Unit tests kiểm tra split, ngưỡng Q6 & tương thích pipeline
├── LLM_USAGE.md                           # Nhật ký sử dụng công cụ LLM theo quy định học phần
├── environment.yml                        # Cấu hình môi trường Conda chuẩn của đồ án
├── pyproject.toml                         # Cấu hình ruff, pytest, requirements-audit
├── requirements.txt                       # Runtime dependencies (strict == pins)
├── requirements-dev.txt                   # Công cụ phát triển & CI (ruff, nbdime, nbmake, pytest)
└── README.md
```

---

## 6. Cài đặt môi trường & Hướng dẫn chạy Notebook (Setup & How to Run)

### 6.1. Cài đặt môi trường
1. Clone repository:
   ```bash
   git clone https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis.git
   cd CSC17104-YouTube-Trend-Analysis
   ```
2. Tạo và kích hoạt môi trường bằng Conda (khuyến nghị theo chuẩn đề bài môn học):
   ```bash
   conda env create -f environment.yml
   conda activate youtube-trend-env
   ```
   *Hoặc nếu sử dụng pip / venv Python `>=3.12`:*
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Trên Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. (Tùy chọn cho contributor) Cài công cụ kiểm tra và merge driver cho notebook (`ruff`, `nbdime`, `nbmake`, `pre-commit`):
   ```bash
   pip install -r requirements-dev.txt
   bash scripts/setup_dev.sh
   ```

### 6.2. Hướng dẫn chạy các Notebook (How to Run Notebooks)

<!-- TODO: Bổ sung sau khi hoàn thiện toàn bộ notebook Q1–Q6 và kiểm thử đầu-cuối. -->
> *Đang cập nhật — thứ tự chạy chuẩn của dự án là:*
> 1. `notebooks/00_smoke_test.ipynb` (kiểm tra môi trường và dữ liệu thô)
> 2. `notebooks/01_collection_exploration.ipynb` (khám phá dữ liệu và xuất `data/processed/youtube_data_cleaned.csv` qua `src.preprocessing`)
> 3. `notebooks/02a_analysis_q1_q2.ipynb` (phân tích Track A: Q1–Q2) và `notebooks/02b_analysis_q3_q4.ipynb` (phân tích Track B: Q3–Q4)
> 4. `notebooks/03_ml_question.ipynb` (pipeline và mô hình ML cho Q5–Q6)

---

## 7. Tích hợp liên tục (Continuous Integration)

Workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) chạy tự động trên mọi Pull Request và Push vào `main` / `develop` (cũng như `workflow_dispatch`):
1. `pip check` — kiểm tra tính nhất quán giữa các gói đã cài.
2. Quét conflict markers (`git grep` + `python scripts/check_notebook_conflicts.py`).
3. Lint mã nguồn và notebook (`ruff check --output-format=github src notebooks`).
4. Chạy toàn bộ notebook theo thứ tự từ trên xuống dưới (`pytest --nbmake -n auto --nbmake-timeout=900 notebooks`).

**Lưu ý cho thành viên nhóm:**
- Notebook được phép commit kèm output. Nạp dữ liệu sạch bằng `from src.preprocessing import load_cleaned; df = load_cleaned()` (không dùng `pd.read_csv` trực tiếp: pandas đọc `""` và `"None"` thành `NaN` và làm mất dtype `category`).
- Mọi thư viện bên thứ ba mới sử dụng trong `src/` hoặc `notebooks/` đều phải được pin chính xác (`==`) trong `requirements.txt`.
- Nếu xảy ra xung đột merge ở file `.ipynb`, xử lý bằng `nbdime mergetool` (không sửa tay file JSON).
