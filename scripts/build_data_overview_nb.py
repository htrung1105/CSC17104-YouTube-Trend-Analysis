#!/usr/bin/env python3
"""Generate notebooks/01_data_overview.ipynb conforming to Phase 2 requirements."""

from __future__ import annotations

from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = ROOT / "notebooks" / "01_data_overview.ipynb"

nb = nbf.v4.new_notebook()
cells = []

# Cell 0: Header Markdown
cells.append(nbf.v4.new_markdown_cell("""# 01 · Thu thập Dữ liệu & Khảo sát Cấu trúc Ban đầu (Data Overview)
**Học phần:** CSC17104 - Lập trình cho Khoa học Dữ liệu (FIT - HCMUS)  
**Phụ trách:** Lê Công Anh Khoa ([@AnhKhoaaaa](https://github.com/AnhKhoaaaa)) - Thành viên 1  
**GitHub Issue:** [#43 [Data] Khám phá & Xây dựng dữ liệu sạch ban đầu](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/43)  

---

## Mục lục nội dung (Table of Contents)
- [1. Thu thập dữ liệu (Collecting Data)](#1-thu-thập-dữ-liệu-collecting-data)
  - [1.1. Chủ đề dữ liệu & Nguồn gốc](#11-chủ-đề-dữ-liệu--nguồn-gốc-subject--source)
  - [1.2. Tính hợp pháp & Giấy phép sử dụng](#12-tính-hợp-pháp--giấy-phép-sử-dụng-data-license--terms-of-service)
  - [1.3. Phương pháp thu thập dữ liệu](#13-phương-pháp-thu-thập-dữ-liệu-data-collection-methodology)
  - [1.4. Tiềm năng ứng dụng & Giới hạn](#14-tiềm-năng-ứng-dụng--giới-hạn-của-bộ-dữ-liệu)
- [2. Kích thước & Ý nghĩa dữ liệu (Data Dimensionality & Semantics)](#2-kích-thước--ý-nghĩa-dữ-liệu-data-dimensionality--semantics)
  - [2.1. Đọc dữ liệu thô](#21-đọc-dữ-liệu-thô-loading-raw-dataset)
  - [2.2. Kích thước dữ liệu (Shape)](#22-kích-thước-dữ-liệu-shape)
  - [2.3. Ý nghĩa của mỗi dòng (Row Semantics)](#23-ý-nghĩa-của-mỗi-dòng-row-semantics)
  - [2.4. Từ điển dữ liệu (Data Dictionary)](#24-từ-điển-dữ-liệu-data-dictionary)
  - [2.5. Kiểm tra kiểu dữ liệu & Đánh giá tính phù hợp](#25-kiểm-tra-kiểu-dữ-liệu-dtypes--đánh-giá-tính-phù-hợp)
  - [2.6. Khảo sát mẫu dữ liệu ngẫu nhiên](#26-khảo-sát-mẫu-dữ-liệu-ngẫu-nhiên-sample-inspection)
- [3. Tổng kết Giai đoạn 2 & Định hướng Giai đoạn 3](#3-tổng-kết-giai-đoạn-2--định-hướng-giai-đoạn-3)
"""))

# Cell 1: Markdown Section 1
cells.append(nbf.v4.new_markdown_cell("""---

## 1. Thu thập dữ liệu (Collecting Data)

Mục này giải đáp các câu hỏi trong đề cương hướng dẫn đồ án (Slide 4):

### 1.1. Chủ đề dữ liệu & Nguồn gốc (Subject & Source)
- **Chủ đề nghiên cứu:** Nghiên cứu và phân tích xu hướng, đặc tính kỹ thuật stream và các chỉ số tương tác (lượt xem, lượt thích, bình luận) của các video trên nền tảng **YouTube**.
- **Nguồn dữ liệu:** Bộ dữ liệu được công bố trên nền tảng cộng đồng Khoa học dữ liệu **Kaggle**:  
  *Tiêu đề dataset:* [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis)  
  *Tác giả:* `cyberevil545`  
  *Tập tin sử dụng trong dự án:* `data/raw/youtube_data.csv`.

### 1.2. Tính hợp pháp & Giấy phép sử dụng (Data License & Terms of Service)
- **Kiểm tra bản quyền (License):** Tác giả cung cấp bộ dữ liệu dưới dạng dữ liệu mở phục vụ mục đích nghiên cứu, học thuật và phát triển mô hình Machine Learning.
- **Tuân thủ Điều khoản YouTube (YouTube API Terms of Service):** Dữ liệu được trích xuất hoàn toàn từ các endpoints công khai của **YouTube Data API v3**. Tập dữ liệu chỉ bao gồm các **metadata công khai** (tiêu đề, mô tả, chỉ số tương tác, thông số stream) và **không lưu trữ nội dung đa phương tiện có bản quyền** (không chứa tệp nhị phân audio/video), hoàn toàn tuân thủ chính sách bản quyền và quyền riêng tư của nền tảng.

### 1.3. Phương pháp thu thập dữ liệu (Data Collection Methodology)
- **Cách thức tác giả thu thập:** Tác giả sử dụng các script tự động gọi API `YouTube Data API v3` để lấy mẫu ngẫu nhiên các video đang hoạt động trên hệ sinh thái YouTube.
- **Tính đại diện của mẫu (Sampling Representativeness):** 
  - Khác với phần lớn các bộ dữ liệu YouTube phổ biến chỉ tập trung vào tab *Trending* (vốn bị chi phối mạnh bởi thuật toán đề xuất của YouTube và thiên lệch về các kênh truyền thông lớn), bộ dữ liệu này được chọn **hoàn toàn ngẫu nhiên (randomly selected)**.
  - Mẫu bao gồm đầy đủ các phân khúc: từ các video quy mô nhỏ (chỉ vài chục hoặc vài trăm lượt xem) của người dùng thông thường cho đến các video âm nhạc/giải trí đạt hàng trăm triệu lượt xem. Điều này đảm bảo tính khách quan và giảm thiểu **Selection Bias** (thiên lệch chọn mẫu).

### 1.4. Tiềm năng ứng dụng & Giới hạn của bộ dữ liệu
- **Tiềm năng ứng dụng:**
  - *Data Visualization & EDA:* Thấu hiểu hành vi tương tác của người xem theo từng danh mục nội dung (Category) và sự phân bổ tài nguyên kỹ thuật (độ phân giải, bitrate, codec).
  - *Machine Learning:* Xây dựng mô hình phân loại danh mục hoặc mô hình hồi quy dự đoán tiềm năng tương tác của video dựa trên metadata ban đầu.
- **Giới hạn (Limitations):**
  - *Dữ liệu mặt cắt ngang (Cross-sectional snapshot):* Mỗi video chỉ được ghi nhận một lần tại thời điểm thu thập dữ liệu, không có chuỗi thời gian (time-series) theo dõi tốc độ tăng trưởng lượt xem theo từng ngày.
  - *Chỉ số bị ẩn hoặc vô hiệu hóa:* Một số video có thể bị chủ kênh tắt tính năng bình luận hoặc ẩn lượt thích, dẫn tới các giá trị bằng 0 cần được xử lý phù hợp.
"""))

# Cell 2: Code setup environment & load data
cells.append(nbf.v4.new_code_cell("""from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Thiết lập hiển thị số thực gọn gàng và bảng đầy đủ cột
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:.2f}")

# Đường dẫn dữ liệu tương đối (tương thích cả khi chạy từ thư mục notebooks/ hoặc từ root)
DATA_PATH = Path.cwd().parent / "data" / "raw" / "youtube_data.csv"
if not DATA_PATH.exists():
    DATA_PATH = Path.cwd() / "data" / "raw" / "youtube_data.csv"

raw_df = pd.read_csv(DATA_PATH)
print(f"Đã tải thành công tập dữ liệu: {DATA_PATH.name}")
print(f"Dung lượng bộ nhớ ước tính: {raw_df.memory_usage(deep=True).sum() / (1024 * 1024):.2f} MB")
"""))

# Cell 3: Markdown Section 2
cells.append(nbf.v4.new_markdown_cell("""---

## 2. Kích thước & Ý nghĩa dữ liệu (Data Dimensionality & Semantics)

Mục này giải đáp các câu hỏi trong Slide 5:
- *Dữ liệu có bao nhiêu dòng và bao nhiêu cột?*
- *Ý nghĩa của mỗi dòng là gì?*
- *Ý nghĩa của mỗi cột là gì (Data Dictionary)?*
- *Kiểu dữ liệu hiện tại của từng cột là gì và có cột nào mang kiểu dữ liệu chưa phù hợp không?*

### 2.1. Đọc dữ liệu thô (Loading Raw Dataset)
Dữ liệu đã được nạp vào DataFrame `raw_df`. Tiếp theo chúng ta xác định kích thước ma trận dữ liệu.
"""))

# Cell 4: Code Shape
cells.append(nbf.v4.new_code_cell("""num_rows, num_cols = raw_df.shape
print(f"- Số lượng dòng (samples/records): {num_rows:,} dòng")
print(f"- Số lượng cột (features/attributes): {num_cols} cột")
"""))

# Cell 5: Markdown Row Semantics
cells.append(nbf.v4.new_markdown_cell("""### 2.2. Ý nghĩa của mỗi dòng (Row Semantics)
- Mỗi dòng trong bảng dữ liệu đại diện cho **thông tin metadata, thông số kỹ thuật và số liệu tương tác tích lũy của đúng một video duy nhất** trên nền tảng YouTube tại thời điểm được API thu thập.
- Đơn vị quan sát (Unit of Observation): Một video YouTube độc lập, được định danh duy nhất bởi thuộc tính `video_id`.
"""))

# Cell 6: Markdown Data Dictionary
cells.append(nbf.v4.new_markdown_cell("""### 2.3. Từ điển dữ liệu (Data Dictionary)

Bảng tổng hợp chi tiết 17 trường thông tin của bộ dữ liệu, phân loại theo 3 nhóm nghiệp vụ:
1. **Nhóm Định danh & Nội dung (Metadata & Content):** Các thuộc tính mô tả bản thân video và thông tin hiển thị.
2. **Nhóm Thông số Kỹ thuật (Technical Specs):** Các thông số mã hóa âm thanh, hình ảnh và stream.
3. **Nhóm Chỉ số Tương tác (Engagement Metrics):** Thước đo mức độ đón nhận và lan tỏa từ người xem.
"""))

# Cell 7: Code Data Dictionary DataFrame
cells.append(nbf.v4.new_code_cell("""data_dict_records = [
    {
        "Tên thuộc tính": "video_id",
        "Nhóm": "Định danh",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "String ID",
        "Mô tả chi tiết": "Mã định danh duy nhất gồm 11 ký tự của video trên YouTube (Khóa chính)"
    },
    {
        "Tên thuộc tính": "url",
        "Nhóm": "Định danh",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "URL",
        "Mô tả chi tiết": "Đường dẫn trực tiếp phát video (https://www.youtube.com/watch?v=...)"
    },
    {
        "Tên thuộc tính": "title",
        "Nhóm": "Nội dung",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "Văn bản",
        "Mô tả chi tiết": "Tiêu đề hiển thị của video do tác giả đặt (hỗ trợ Unicode đa ngôn ngữ)"
    },
    {
        "Tên thuộc tính": "description",
        "Nhóm": "Nội dung",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "Văn bản",
        "Mô tả chi tiết": "Đoạn văn bản mô tả nội dung video do kênh đăng tải (có thể để trống)"
    },
    {
        "Tên thuộc tính": "hashtags",
        "Nhóm": "Nội dung",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "Chuỗi phân cách",
        "Mô tả chi tiết": "Danh sách các hashtag/tag liên quan, ngăn cách bởi dấu phẩy"
    },
    {
        "Tên thuộc tính": "category",
        "Nhóm": "Phân loại",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "Danh mục",
        "Mô tả chi tiết": "Thể loại nội dung video do tác giả phân loại (16 danh mục unique)"
    },
    {
        "Tên thuộc tính": "codec",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "object (str)",
        "Đơn vị đo": "Chuẩn nén",
        "Mô tả chi tiết": "Chuẩn nén mã hóa video (h264, vp8, flv1, mpeg4)"
    },
    {
        "Tên thuộc tính": "duration",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Giây (s)",
        "Mô tả chi tiết": "Thời lượng phát của video tính bằng giây"
    },
    {
        "Tên thuộc tính": "bitrate",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "kbps",
        "Mô tả chi tiết": "Tốc độ truyền dữ liệu tổng thể (bao gồm luồng audio và video)"
    },
    {
        "Tên thuộc tính": "bitrate(video)",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "kbps",
        "Mô tả chi tiết": "Tốc độ truyền dữ liệu riêng biệt của luồng video"
    },
    {
        "Tên thuộc tính": "height",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Pixel (px)",
        "Mô tả chi tiết": "Chiều cao khung hình video (độ phân giải dọc, ví dụ: 240, 360, 720, 1080)"
    },
    {
        "Tên thuộc tính": "width",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Pixel (px)",
        "Mô tả chi tiết": "Chiều rộng khung hình video (độ phân giải ngang, ví dụ: 320, 640, 1280, 1920)"
    },
    {
        "Tên thuộc tính": "frame rate",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "float64",
        "Đơn vị đo": "fps",
        "Mô tả chi tiết": "Tốc độ khung hình trên giây thực tế của luồng video"
    },
    {
        "Tên thuộc tính": "frame rate(est.)",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "float64",
        "Đơn vị đo": "fps",
        "Mô tả chi tiết": "Tốc độ khung hình ước lượng từ header của tệp video"
    },
    {
        "Tên thuộc tính": "views",
        "Nhóm": "Tương tác",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Lượt",
        "Mô tả chi tiết": "Tổng số lượt xem tích lũy của video đến thời điểm thu thập"
    },
    {
        "Tên thuộc tính": "likes",
        "Nhóm": "Tương tác",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Lượt",
        "Mô tả chi tiết": "Tổng số lượt bấm thích (Thumbs up) từ người xem"
    },
    {
        "Tên thuộc tính": "comments",
        "Nhóm": "Tương tác",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Lượt",
        "Mô tả chi tiết": "Tổng số bình luận công khai xuất hiện dưới video"
    }
]

data_dict_df = pd.DataFrame(data_dict_records)
data_dict_df
"""))

# Cell 8: Markdown Data Types & Appropriateness
cells.append(nbf.v4.new_markdown_cell("""### 2.4. Kiểm tra kiểu dữ liệu (`dtypes`) & Đánh giá tính phù hợp

Phương thức `info()` cho biết thông tin tổng hợp về kiểu dữ liệu và số lượng giá trị không rỗng (non-null count).
"""))

# Cell 9: Code info()
cells.append(nbf.v4.new_code_cell("""raw_df.info()
"""))

# Cell 10: Markdown Data Types Discussion
cells.append(nbf.v4.new_markdown_cell("""**Đánh giá tính phù hợp của kiểu dữ liệu (Data Types Evaluation):**

1. **Các cột số (Numerical):**
   - Các cột `duration`, `bitrate`, `bitrate(video)`, `height`, `width`, `views`, `likes`, `comments` được nhận diện đúng kiểu số nguyên `int64`. Kiểu dữ liệu này hoàn toàn phù hợp để tính toán các đại lượng thống kê mô tả (Mean, Median, Std, IQR) và làm đầu vào cho mô hình hồi quy.
   - Các cột `frame rate` và `frame rate(est.)` mang kiểu số thực `float64`. Điều này hoàn toàn chính xác vì tốc độ khung hình chuẩn trong truyền hình và video kỹ thuật số thường có giá trị thập phân (ví dụ $23.976 \\approx 23.98$ fps hoặc $29.97$ fps).

2. **Các cột chuỗi ký tự (String/Object):**
   - Các trường `video_id`, `url`, `title`, `description`, `hashtags` mang kiểu `object` (chuỗi văn bản tự do). Đây là kiểu dữ liệu phù hợp với định dạng văn bản thô. Cột `hashtags` chứa chuỗi các từ khóa ngăn cách bằng dấu phẩy, có thể được tách thành danh sách (list of tags) trong bước feature engineering cho NLP.

3. **Các cột phân loại (Categorical):**
   - Hai cột `category` (16 thể loại) và `codec` (4 chuẩn nén) hiện đang lưu dưới dạng `object`.
   - *Khuyến nghị tối ưu:* Trong bước tiền xử lý chuẩn bị dữ liệu chung, nên chuyển đổi hai cột này sang kiểu dữ liệu `category` của pandas (`raw_df['category'].astype('category')`). Việc này vừa giúp tối ưu bộ nhớ RAM vừa hỗ trợ thuận tiện cho các bước mã hóa (One-Hot Encoding, Label Encoding) của Thành viên 2 và Thành viên 3.
"""))

# Cell 11: Markdown Sample Inspection
cells.append(nbf.v4.new_markdown_cell("""### 2.5. Khảo sát mẫu dữ liệu ngẫu nhiên (Sample Inspection)

Quan sát 5 dòng đầu tiên và 5 dòng cuối cùng của bảng dữ liệu để kiểm chứng hình thái thực tế của dữ liệu thô.
"""))

# Cell 12: Code head & tail
cells.append(nbf.v4.new_code_cell("""raw_df.head(5)
"""))

# Cell 13: Code tail
cells.append(nbf.v4.new_code_cell("""raw_df.tail(5)
"""))

# Cell 14: Markdown Summary Phase 2
cells.append(nbf.v4.new_markdown_cell("""---

## 3. Tổng kết Giai đoạn 2 & Định hướng Giai đoạn 3

### 3.1. Kết quả đạt được trong Giai đoạn 2:
- [x] **Minh bạch nguồn gốc:** Dữ liệu bắt nguồn từ Kaggle, trích xuất qua YouTube Data API v3 hợp pháp, chỉ chứa metadata công khai phi thương mại.
- [x] **Xác định cấu trúc:** Bộ dữ liệu có đúng **17,589 dòng** và **17 cột thuộc tính**.
- [x] **Xác định ngữ nghĩa:** Mỗi dòng đại diện cho một video YouTube độc lập, định danh bởi `video_id`.
- [x] **Xây dựng Data Dictionary:** Chuẩn hóa toàn bộ 17 cột theo 3 nhóm nghiệp vụ (Metadata/Nội dung, Thông số Kỹ thuật, Chỉ số Tương tác).
- [x] **Đánh giá kiểu dữ liệu:** Toàn bộ kiểu dữ liệu số học đều chính xác; hai biến rời rạc `category` và `codec` được định hướng chuyển sang `category`.

### 3.2. Định hướng triển khai Giai đoạn 3 (Khám phá chuyên sâu & Tiền xử lý cơ bản):
Trong giai đoạn tiếp theo, Thành viên 1 sẽ thực hiện:
1. **Kiểm tra trùng lặp (Duplication):** Xác minh không có `video_id` bị lặp.
2. **Phân tích dữ liệu thiếu (Missing Values):** Định lượng tỉ lệ rỗng ở `description` và `hashtags`, đề xuất phương án điền khuyết.
3. **Phân tích phân phối & Outliers:** Khảo sát 5 số thống kê, nhận diện các video có `views = 0`, thời lượng cực dài hoặc frame rate bất thường.
4. **Trực quan hóa phân phối & Ma trận tương quan:** Histogram log-scale, Boxplot, Heatmap tương quan.
5. **Xuất tập dữ liệu sạch ban đầu:** Lưu file `data/processed/cleaned_youtube_data.csv` và bàn giao cho Thành viên 2 và 3.
"""))

nb["cells"] = cells

NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print(f"Successfully generated {NOTEBOOK_PATH.relative_to(ROOT)} with {len(cells)} cells")
