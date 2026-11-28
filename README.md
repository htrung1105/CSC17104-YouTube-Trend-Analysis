# CSC17104-YouTube-Trend-Analysis

Đồ án cuối kỳ môn **CSC17104 - Lập trình cho Khoa học Dữ liệu (Khoa CNTT - Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM)**. Dự án thực hiện quy trình Khoa học Dữ liệu hoàn chỉnh trên tập dữ liệu metadata video YouTube: từ thu thập, khám phá, làm sạch, phân tích thống kê chuyên sâu đến xây dựng pipeline học máy đánh giá trên tập video giữ riêng.

---

## 1. Thành viên nhóm & MSSV (Team Members)

| STT | Họ và tên | MSSV | GitHub | Vai trò chính |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Lê Công Anh Khoa | *Nhóm bổ sung* | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | Thu thập, EDA & Làm sạch dữ liệu (`#43`); Track A — Q1 & Q2 (`#44`) |
| 2 | Nguyễn Lê Hoàng Trung | *Nhóm bổ sung* | [@htrung1105](https://github.com/htrung1105) | Track B — Q3 & Q4 (`#45`); ML Phần 1 — Pipeline & Features (`#46`); Tổng hợp & Điều phối (`#47`) |
| 3 | Nguyễn Hữu Hoàng Long | *Nhóm bổ sung* | [@HoangLongNha](https://github.com/HoangLongNha) | ML Phần 2 — Huấn luyện, Tuning, Đánh giá & Diễn giải (`#46`); Phối hợp tổng kết (`#47`) |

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

| Câu hỏi | Phụ trách | Nội dung và quyết định cần hỗ trợ |
| --- | --- | --- |
| Q1 | Khoa | Lượt xem tập trung thế nào theo thể loại? Người làm nội dung chọn mốc tham khảo theo trung vị và nhóm dẫn đầu. |
| Q2 | Khoa | Liên hệ thời lượng và lượt xem thay đổi ra sao giữa các thể loại? Người làm nội dung chọn vài dải thời lượng đáng thử. |
| Q3 | Trung | Video HD và SD có khác lượt xem khi lần lượt so trong cùng thể loại và cùng nhóm thời lượng? Người sản xuất cân nhắc ưu tiên nguồn lực cho chất lượng hình ảnh. |
| Q4 | Trung | Mô tả, hashtag và dấu câu trong tiêu đề liên hệ thế nào với tỷ lệ like/comment? Người đăng chọn yếu tố để kiểm tra thêm trên kênh của mình. |
| Q5 | Long | Metadata dự đoán lượt xem log10 tốt hơn trung vị theo thể loại bao nhiêu? Người lập kế hoạch ước lượng quy mô lượt xem và nhận biết trường hợp sai số cao. |
| Q6 | Long | Mô hình nhận diện video đạt ngưỡng lượt xem cao đến đâu? Người quản lý chọn video cần theo dõi trước và nhận biết nhóm dễ bị bỏ sót. |

Độ sâu của Q1–Q4 lần lượt là **D2 + D3**, **D2–D5**, **D3–D6** và **D2–D6**, phủ **5/6** tiêu chí.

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
  - Tác giả Kaggle mô tả đây là mẫu ngẫu nhiên từ YouTube Data API v3. Tác giả chưa công bố khung lấy mẫu, thời gian thu thập hoặc cách thu thông số stream. Mẫu bao gồm cả video ít lượt xem, với trung vị thô 152.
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

  - **Điểm khác biệt:** Notebook dự đoán views của Navjot Kaushal ở bảng trên tạo X bằng cách bỏ views và category, nên bước này vẫn giữ likes và comments. Nhóm loại các chỉ số tương tác khỏi X, so sánh với baseline bằng CV trên Train và dùng manifest để giữ nguyên Test. Q1–Q4 dùng tỷ trọng, phân tầng, cỡ tác động và kiểm tra độ vững theo từng câu.

---

## 4. Kết quả chính (Key Findings)

1. **Q1.** People & Blogs chiếm 22,31% số video nhưng khoảng 2% lượt xem của mẫu. Trung vị là 69 lượt xem.
2. **Q2.** Thời lượng và lượt xem có tương quan hạng dương trên toàn mẫu (Spearman 0,252). Trung vị theo dải thay đổi giữa các thể loại, và nhóm video dài có ít quan sát.
3. **Q3.** Trung vị của HD là 175 lượt xem và SD là 151, với Cliff’s delta 0,037. Các so sánh theo thể loại và thời lượng được thực hiện riêng.
4. **Q4 — Phát hiện bất ngờ.** Nhóm 0 hashtag đứng đầu về trung vị tỷ lệ like trong tập like dương (1,209%). Khi giữ các video có 0 like, trung vị nhóm này về 0%, còn nhóm trên 15 hashtag đứng đầu (0,500%).
5. **Q5–Q6.** [Kết quả ML](notebooks/03_ml_question.ipynb) cho thấy mô hình dùng siêu dữ liệu giảm RMSE log10 từ 1,041 xuống 0,891 và tăng AP từ 0,262 lên 0,534. Q5 dự đoán thấp cả 63 video từ 100.000 views, còn Q6 bỏ sót 689/913 video đạt ngưỡng.

**Giới hạn.** Dữ liệu cắt ngang, thiếu ngày đăng, mã kênh và mốc đo tương tác. Số 0 có nhiều cách diễn giải và metadata có thể được sửa sau khi video đã đăng. Các kết quả mô tả mối liên hệ trong mẫu và hiệu năng holdout theo video.

**Hướng tiếp theo.** Thu thập metadata trước đăng và lượt xem ở mốc cố định sau đăng, kèm ngày và mã kênh. Dùng các trường đó để kiểm tra tổng quát hóa theo thời gian/kênh và đo độ nhạy của Q4 khi phân biệt tương tác bằng 0 với tính năng bị tắt.

**Reflection cá nhân.** Khoa, Trung và Long bổ sung phần của mình trước khi nộp, gồm khó khăn, cách xử lý, điều học được và cách dùng LLM. Xem [nhật ký LLM](LLM_USAGE.md).

---

## 5. Cấu trúc dự án (Project Structure)

```text
CSC17104-YouTube-Trend-Analysis/
├── .github/workflows/
│   └── ci.yml                             # Pipeline CI (pip check, conflict scan, ruff, nbmake)
├── data/
│   ├── raw/
│   │   ├── README.md
│   │   └── youtube_data.csv               # Tải và kiểm checksum theo §6
│   ├── processed/
│   │   └── youtube_data_cleaned.csv       # Sinh bởi notebook 01
│   └── splits/
│       └── ml_split.csv                   # Manifest train/test theo video_id
├── docs/
│   ├── CSC17104_2026_Final_Project.md     # Đề bài & tiêu chuẩn đánh giá đồ án
│   ├── defense_qa.md                     # Lịch bảo vệ và câu hỏi ôn
│   └── data_overview.md                   # Nguồn dữ liệu, từ điển 17 cột & quy tắc làm sạch
├── notebooks/
│   ├── 00_smoke_test.ipynb                # Kiểm tra môi trường & đường dẫn dữ liệu
│   ├── 01_collection_exploration.ipynb    # Phase 1–2: Thu thập, EDA sâu & Xuất dữ liệu sạch dùng chung
│   ├── 02a_analysis_q1_q2.ipynb           # Phase 3–4: Track A — Đặt câu hỏi & Phân tích chuyên sâu Q1–Q2
│   ├── 02b_analysis_q3_q4.ipynb           # Phase 3–4: Track B — Đặt câu hỏi & Phân tích chuyên sâu Q3–Q4
│   └── 03_ml_question.ipynb              # Phase 3–4: Track C — Đặt câu hỏi & Pipeline Machine Learning Q5–Q6
├── scripts/
│   ├── download_data.py                   # Tải và kiểm SHA-256 của CSV nguồn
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
├── README.md
└── slides.pdf
```

---

## 6. Cài đặt và chạy notebook

Clone repository rồi chạy từ thư mục gốc.

```bash
git clone https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis.git
cd CSC17104-YouTube-Trend-Analysis
conda env create -f environment.yml
conda activate youtube-trend-env
python scripts/download_data.py
jupyter lab
```

Nếu dùng venv, tạo môi trường với Python 3.12 và cài bằng `pip install -r requirements.txt`. Xem [hướng dẫn tải thủ công](data/raw/README.md) nếu Kaggle yêu cầu đăng nhập hoặc mạng chặn lượt tải.

Trong JupyterLab, chọn kernel của môi trường vừa tạo, sau đó chạy tất cả cell theo thứ tự sau.

1. `00_smoke_test.ipynb` kiểm tra môi trường và CSV gốc.
2. `01_collection_exploration.ipynb` khám phá dữ liệu và tạo `data/processed/youtube_data_cleaned.csv`.
3. `02a_analysis_q1_q2.ipynb` và `02b_analysis_q3_q4.ipynb` đọc CSV sạch để phân tích.
4. `03_ml_question.ipynb` đọc CSV sạch và `data/splits/ml_split.csv`. Manifest được track và giữ cố định theo `video_id`.

Để chạy kiểm tra giống CI, cài `requirements-dev.txt`. Chạy notebook 01 trước các notebook phụ thuộc.

```bash
python scripts/audit_requirements.py
python scripts/check_notebook_conflicts.py
ruff check src notebooks tests
pytest --nbmake --nbmake-timeout=900 notebooks/01_collection_exploration.ipynb
python -m unittest discover -s tests -v
pytest --nbmake --nbmake-timeout=900 notebooks/00_smoke_test.ipynb notebooks/02a_analysis_q1_q2.ipynb notebooks/02b_analysis_q3_q4.ipynb notebooks/03_ml_question.ipynb
```

Thành viên dùng Bash có thể chạy `bash scripts/setup_dev.sh` để cài công cụ phát triển và nbdime.

---

Xem [slide thuyết trình](slides.pdf) và [lịch 15 phút, câu hỏi ôn 10 phút](docs/defense_qa.md).

## 7. Tích hợp liên tục (Continuous Integration)

Workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) chạy tự động trên mọi Pull Request và Push vào `main` / `develop` (cũng như `workflow_dispatch`):
CI kiểm tra gói đã cài, dấu xung đột, Ruff và requirements. Sau đó CI tải CSV gốc, chạy notebook 01, chạy unit test và thực thi bốn notebook còn lại.

**Lưu ý cho thành viên nhóm:**
- Notebook được phép commit kèm output. Nạp dữ liệu sạch bằng `from src.preprocessing import load_cleaned; df = load_cleaned()` (không dùng `pd.read_csv` trực tiếp: pandas đọc `""` và `"None"` thành `NaN` và làm mất dtype `category`).
- Mọi thư viện bên thứ ba mới sử dụng trong `src/` hoặc `notebooks/` đều phải được pin chính xác (`==`) trong `requirements.txt`.
- Nếu xảy ra xung đột merge ở file `.ipynb`, xử lý bằng `nbdime mergetool` (không sửa tay file JSON).
