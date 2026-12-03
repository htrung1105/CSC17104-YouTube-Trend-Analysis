# CSC17104-YouTube-Trend-Analysis

Đồ án cuối kỳ môn **CSC17104 - Lập trình cho Khoa học Dữ liệu**, thực hiện quy trình Khoa học Dữ liệu hoàn chỉnh trên tập dữ liệu metadata video YouTube: từ thu thập, khám phá, làm sạch, phân tích thống kê chuyên sâu đến xây dựng pipeline học máy đánh giá trên tập video giữ riêng.

---

## 1. Thành viên nhóm & MSSV

| STT | Họ và tên | MSSV | GitHub | Vai trò chính |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Lê Công Anh Khoa | 24120072 | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | Thu thập, EDA & Làm sạch dữ liệu; Track A — Q1 & Q2 |
| 2 | Nguyễn Lê Hoàng Trung | 23122004 | [@htrung1105](https://github.com/htrung1105) | Track B — Q3 & Q4; ML Phần 1 — Pipeline & Features Engineering; Tổng hợp & Điều phối |
| 3 | Nguyễn Hữu Hoàng Long | 24120372 | [@HoangLongNha](https://github.com/HoangLongNha) | ML Phần 2 — Huấn luyện, Đánh giá & Nhận xét |

---

## 2. Phân công công việc

### 2.1. Bảng phân công

| Issue | Hạng mục công việc | Phụ trách | Sản phẩm chính |
| :---: | :--- | :--- | :--- |
| [#43](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/43) | Khám phá dữ liệu & Xây dựng dữ liệu sạch ban đầu | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | `notebooks/01_collection_exploration.ipynb`, `src/preprocessing.py`, `data/processed/youtube_data_cleaned.csv` |
| [#44](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/44) | Research Track A: Phân tích chuyên sâu Q1 & Q2 | [@AnhKhoaaaa](https://github.com/AnhKhoaaaa) | `notebooks/02a_analysis_q1_q2.ipynb` |
| [#45](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/45) | Research Track B: Phân tích chuyên sâu Q3 & Q4 | [@htrung1105](https://github.com/htrung1105) | `notebooks/02b_analysis_q3_q4.ipynb` |
| [#46](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/46) | Machine Learning Track: Pipeline, Modeling & Đánh giá Q5, Q6 | Owner: [@HoangLongNha](https://github.com/HoangLongNha)<br>Phối hợp Pipeline & Feature: [@htrung1105](https://github.com/htrung1105) | `notebooks/03_ml_q5_q6.ipynb` |
| [#47](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/47) | Tổng hợp kết quả, Kết luận, Tài liệu & Báo cáo | Lead: [@htrung1105](https://github.com/htrung1105)<br>Phối hợp: Cả 3 thành viên | `notebooks/04_summary.ipynb`, `README.md`, `LLM_USAGE.md`, `slides.pdf` |

### 2.2. Danh sách 6 câu hỏi nghiên cứu (Q1–Q6)

| Câu hỏi | Phụ trách | Nội dung và quyết định cần hỗ trợ |
| --- | --- | --- |
| Q1 | Khoa | Lượt xem tập trung thế nào theo thể loại? Người làm nội dung chọn mốc tham khảo theo trung vị và nhóm dẫn đầu. |
| Q2 | Khoa | Liên hệ thời lượng và lượt xem thay đổi ra sao giữa các thể loại? Người làm nội dung chọn vài dải thời lượng đáng thử. |
| Q3 | Trung | Video HD và SD có khác lượt xem khi lần lượt so trong cùng thể loại và cùng nhóm thời lượng? Người sản xuất cân nhắc ưu tiên nguồn lực cho chất lượng hình ảnh. |
| Q4 | Trung | Mô tả, hashtag và dấu câu trong tiêu đề liên hệ thế nào với tỷ lệ like/comment? Người đăng chọn yếu tố để kiểm tra thêm trên kênh của mình. |
| Q5 | Long | Metadata dự đoán lượt xem log10 tốt hơn trung vị theo thể loại bao nhiêu? Người lập kế hoạch ước lượng quy mô lượt xem và nhận biết trường hợp sai số cao. |
| Q6 | Long | Mô hình nhận diện video đạt ngưỡng lượt xem cao đến đâu? Người quản lý chọn video cần theo dõi trước và nhận biết nhóm dễ bị bỏ sót. |

---

## 3. Thông tin Bộ dữ liệu

- **Tên bộ dữ liệu:** [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis) (Kaggle)

- **Tác giả:** `cyberevil545`

- **Quy mô:**
  - Dữ liệu thô (`data/raw/youtube_data.csv`): **17,589 dòng × 17 cột** (~6.3 MB), mỗi dòng tương ứng một video YouTube duy nhất.
  - Dữ liệu sạch dùng chung (`data/processed/youtube_data_cleaned.csv`): **17,415 dòng × 17 cột** , sau khi lọc `views <= 0` và `bitrate <= 0`.

- **Thời điểm công bố:** Kaggle không ghi ngày cụ thể, cập nhật lần cuối 13-08-2025 (truy cập 11/2026).

- **Giấy phép (License):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- **Phương pháp thu thập:** Tác giả Kaggle mô tả đây là mẫu ngẫu nhiên từ YouTube Data API v3. Tác giả chưa công bố khung lấy mẫu, thời gian thu thập hoặc cách thu thông số stream. Mẫu bao gồm cả video ít lượt xem, với trung vị thô 152.

- **Hạn chế:** Dữ liệu dạng cross-sectional snapshot không có ngày đăng tải, dẫn đến yếu tố nhiễu *tuổi video*; Chủ kênh có thể tắt bình luận hoặc ẩn lượt thích khiến `likes/comments == 0`; Các lỗi chiếm đa số như cột `height > width` và `frame rate(est.) == 0`.

- **Khai báo công trình công khai hiện có:**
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

  - **Điểm khác biệt:** Notebook dự đoán views của Navjot Kaushal ở bảng trên tạo X bằng cách bỏ views và category, nên bước này vẫn giữ likes và comments. Nhóm loại các chỉ số tương tác khỏi X, so sánh với baseline bằng CV trên Train và dùng chung một phép chia 80/20 theo thể loại (seed 42) cho Q5–Q6. Q1–Q4 dùng tỷ trọng, phân tầng, cỡ tác động và kiểm tra độ vững theo từng câu.

---

## 4. Kết quả chính

1. **Q1.** People & Blogs chiếm 22,31% số video nhưng khoảng 2% lượt xem của mẫu. Trung vị là 69 lượt xem.
2. **Q2.** Thời lượng và lượt xem có tương quan hạng dương trên toàn mẫu (Spearman 0,252). Trung vị theo dải thay đổi giữa các thể loại, và nhóm video dài có ít quan sát.
3. **Q3.** Trung vị của HD là 175 lượt xem và SD là 151, với Cliff’s delta 0,037. Các so sánh theo thể loại và thời lượng được thực hiện riêng.
4. **Q4.** Tỷ lệ thích trên lượt xem ở tập `likes > 0` giảm từ 2,99% (nhóm dưới 100 views) xuống 0,33% (nhóm từ 100.000 views). Nhóm 0 hashtag đứng đầu về trung vị tỷ lệ like trong tập like dương (1,209%), nhưng khi giữ các video có 0 like thì trung vị nhóm này về 0%, còn nhóm trên 15 hashtag đứng đầu (0,500%).
5. **Q5–Q6.** Kết quả thực nghiệm cho thấy mô hình dùng metadata giảm RMSE `log10(views)` từ 1,041 xuống 0,891 và tăng Average Precision từ 0,262 lên 0,534. Tuy nhiên ở ngưỡng hiện tại, Q5 dự đoán thấp cả 63 video từ 100.000 views, còn Q6 bỏ sót 689/913 video đạt ngưỡng (recall 24,5%).

**Hướng tiếp theo.** Thu thập metadata trước đăng và lượt xem ở mốc cố định sau đăng, kèm ngày và mã kênh. Dùng các trường đó để kiểm tra tổng quát hóa theo thời gian/kênh và đo độ nhạy của Q4 khi phân biệt tương tác bằng 0 với tính năng bị tắt.

### Reflection cá nhân

- **Lê Công Anh Khoa (`24120072`):** Gặp khó khi một vài video rất nhiều lượt xem kéo trung bình của cả thể loại lên cao; khắc phục bằng cách dùng thêm trung vị, phân vị 90 và bootstrap để đọc kết quả cùng cỡ mẫu. Học được cách phân biệt lượt xem điển hình với mức của nhóm dẫn đầu, cũng như tự cài đặt công thức Gini trên NumPy và bootstrap sau khi hỏi **Gemini**.

- **Nguyễn Lê Hoàng Trung (`23122004`):** Gặp thử thách khi chênh lệch HD–SD thay đổi theo thể loại và khi mô hình boosting nhận ma trận thưa từ bộ mã hóa. Đã so sánh phân tầng theo nhóm, đọc Cliff’s delta cùng khoảng tin cậy và tự kiểm tra đầu ra từng bước để xác minh cách ghép pipeline; dùng **Claude** để tra cứu cách xử lý lỗi ma trận thưa và tổ chức pipeline rồi tự kiểm chứng trên dữ liệu phân tầng.

- **Nguyễn Hữu Hoàng Long (`24120372`):** Gặp khó khi chọn thước đo cho lớp video lượt xem cao chiếm tỷ lệ nhỏ (~25%). Đã dùng Average Precision để đánh giá khả năng xếp hạng, giữ riêng tập Test và phân tích ma trận nhầm lẫn cùng tỷ lệ bỏ sót theo nhóm; nhờ **Gemini** giải đáp về đường precision–recall, cấu hình `GridSearchCV` và `permutation_importance` rồi đối chiếu trực tiếp qua bảng sai số và biểu đồ.

---

## 5. Cấu trúc đồ án

```text
CSC17104-YouTube-Trend-Analysis/
├── data/
│   ├── raw/
│   │   └── youtube_data.csv               # Tải tự động khi chạy notebook 01
│   └── processed/
│       └── youtube_data_cleaned.csv       # Tạo bởi notebook 01
├── notebooks/
│   ├── 01_collection_exploration.ipynb    # Phase 1–2: Tải dữ liệu, Thu thập, EDA và Xuất dữ liệu sạch
│   ├── 02a_analysis_q1_q2.ipynb           # Phase 3–4: Track A — Đặt câu hỏi & Phân tích Q1–Q2
│   ├── 02b_analysis_q3_q4.ipynb           # Phase 3–4: Track B — Đặt câu hỏi & Phân tích Q3–Q4
│   ├── 03_ml_q5_q6.ipynb                  # Phase 3–4: Track C — Pipeline, ML & Đặt câu hỏi Q5–Q6
│   └── 04_summary.ipynb                   # Phase 5: Tổng kết, Hạn chế, Hướng phát triển & Reflection
├── src/
│   ├── __init__.py
│   ├── download_data.py                   # tải Kaggle + kiểm SHA-256
│   ├── features.py                        # Features Engineering
│   ├── ml_pipeline.py                     # Chia tập train/test, baseline Q5
│   ├── preprocessing.py                   # làm sạch, tải, lưu data
│   └── visualize.py                       # hàm vẽ biểu đồ dùng chung
├── LLM_USAGE.md                           # Nhật ký sử dụng công cụ LLM
├── Team_Plan_and_Work_Distribution.pdf    # Kế hoạch & phân công công việc nhóm
├── environment.yml                        # Cấu hình môi trường Conda
├── README.md
└── slides.pdf
```

---

## 6. Cài đặt và chạy notebook

Clone repository rồi tạo môi trường từ thư mục gốc:

```bash
git clone https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis.git
cd CSC17104-YouTube-Trend-Analysis
conda env create -f environment.yml
conda activate youtube-trend-env
jupyter lab
```

Trong JupyterLab, chọn kernel `youtube-trend-env`, sau đó chạy tất cả cell theo thứ tự notebook sau:

1. `notebooks/01_collection_exploration.ipynb`: tự động tải dataset và xác minh SHA-256 hoặc tải thủ công dataset từ [Kaggle](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis) và lưu vào `data/raw/`
2. `notebooks/02a_analysis_q1_q2.ipynb`
3. `notebooks/02b_analysis_q3_q4.ipynb`
4. `notebooks/03_ml_q5_q6.ipynb`
5. `notebooks/04_summary.ipynb`
