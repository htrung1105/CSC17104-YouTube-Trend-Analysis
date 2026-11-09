# ruff: noqa: E501, W291, W293, I001
#!/usr/bin/env python3
"""Generate notebooks/01_data_overview.ipynb conforming to Phase 2 & 3 requirements."""

from __future__ import annotations

from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = ROOT / "notebooks" / "01_data_overview.ipynb"

nb = nbf.v4.new_notebook()
cells = []

# Cell 0: Markdown
cells.append(nbf.v4.new_markdown_cell("""# 01 · Thu thập Dữ liệu & Khám phá Dữ liệu Ban đầu (Data Overview & Exploration)
**Học phần:** CSC17104 - Lập trình cho Khoa học Dữ liệu (FIT - HCMUS)  
**Phụ trách:** Lê Công Anh Khoa ([@AnhKhoaaaa](https://github.com/AnhKhoaaaa)) - Thành viên 1  
**GitHub Issue:** [#43 [Data] Khám phá & Xây dựng dữ liệu sạch ban đầu](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/43)  

---

## Mục lục nội dung (Table of Contents)
- [1. Thu thập dữ liệu (Collecting Data)](#1-thu-thập-dữ-liệu-collecting-data)
  - [1.1. Chủ đề dữ liệu & Nguồn gốc](#11-chủ-đề-dữ-liệu--nguồn-gốc)
  - [1.2. Tính hợp pháp & Giấy phép sử dụng](#12-tính-hợp-pháp--giấy-phép-sử-dụng-data-license--terms-of-service)
  - [1.3. Phương pháp thu thập dữ liệu](#13-phương-pháp-thu-thập-dữ-liệu)
  - [1.4. Tiềm năng ứng dụng & Giới hạn của bộ dữ liệu](#14-tiềm-năng-ứng-dụng--giới-hạn-của-bộ-dữ-liệu)
- [2. Khám phá dữ liệu (Exploring Data)](#2-khám-phá-dữ-liệu-exploring-data)
  - [2.1. Đọc dữ liệu thô](#21-đọc-dữ-liệu-thô)
  - [2.2. Kích thước dữ liệu (Shape)](#22-kích-thước-dữ-liệu)
  - [2.3. Ý nghĩa của mỗi dòng](#23-ý-nghĩa-của-mỗi-dòng)
  - [2.4. Từ điển dữ liệu (Data Dictionary)](#24-từ-điển-dữ-liệu-data-dictionary)
  - [2.5. Kiểm tra kiểu dữ liệu (`dtypes`) & Đánh giá tính phù hợp](#25-kiểm-tra-kiểu-dữ-liệu-dtypes--đánh-giá-tính-phù-hợp)
  - [2.6. Khảo sát mẫu dữ liệu ngẫu nhiên](#26-khảo-sát-mẫu-dữ-liệu-ngẫu-nhiên)
  - [2.7. Kiểm tra tính toàn vẹn & Dữ liệu trùng lặp (Duplication Check)](#27-kiểm-tra-tính-toàn-vẹn--dữ-liệu-trùng-lặp-duplication-check)
  - [2.8. Phân tích dữ liệu thiếu (Missing Values Analysis)](#28-phân-tích-dữ-liệu-thiếu-missing-values-analysis)
  - [2.9. Phân tích thuộc tính định lượng & Giá trị bất thường (Numerical Stats & Outliers)](#29-phân-tích-thuộc-tính-định-lượng--giá-trị-bất-thường-numerical-stats--outliers)
  - [2.10. Phân tích thuộc tính định tính (Categorical Distribution: Category & Codec)](#210-phân-tích-thuộc-tính-định-tính-categorical-distribution-category--codec)
  - [2.11. Phân tích tương quan ban đầu (Correlation Analysis)](#211-phân-tích-tương-quan-ban-đầu-correlation-analysis)
  - [2.12. Thống nhất quy tắc làm sạch & Xuất tập dữ liệu sạch dùng chung (Cleaned Dataset Export)](#212-thống-nhất-quy-tắc-làm-sạch--xuất-tập-dữ-liệu-sạch-dùng-chung-cleaned-dataset-export)
"""))

# Cell 1: Markdown
cells.append(nbf.v4.new_markdown_cell("""---

## 1. Thu thập dữ liệu (Collecting Data)

Mục này giải đáp các câu hỏi trong đề cương hướng dẫn đồ án (Slide 4):

### 1.1. Chủ đề dữ liệu & Nguồn gốc
- **Chủ đề nghiên cứu:** Nghiên cứu và phân tích xu hướng, đặc tính kỹ thuật stream và các chỉ số tương tác (lượt xem, lượt thích, bình luận) của các video trên nền tảng **YouTube**.
- **Nguồn dữ liệu:** Bộ dữ liệu được công bố trên nền tảng cộng đồng Khoa học dữ liệu **Kaggle**:  
  *Tiêu đề dataset:* [YouTube Videos Data for ML and Trend Analysis](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis)  
  *Tác giả:* `cyberevil545`  
  *Tập tin sử dụng trong dự án:* `data/raw/youtube_data.csv`.

### 1.2. Tính hợp pháp & Giấy phép sử dụng (Data License & Terms of Service)
- **Kiểm tra bản quyền (License):** Tác giả cung cấp bộ dữ liệu dưới dạng dữ liệu mở phục vụ mục đích nghiên cứu, học thuật và phát triển mô hình Machine Learning.
- **Tuân thủ Điều khoản YouTube (YouTube API Terms of Service):** Dữ liệu được trích xuất hoàn toàn từ các endpoints công khai của **YouTube Data API v3**. Tập dữ liệu chỉ bao gồm các **metadata công khai** (tiêu đề, mô tả, chỉ số tương tác, thông số stream) và **không lưu trữ nội dung đa phương tiện có bản quyền** (không chứa tệp nhị phân audio/video), hoàn toàn tuân thủ chính sách bản quyền và quyền riêng tư của nền tảng.

### 1.3. Phương pháp thu thập dữ liệu
- **Cách thức tác giả thu thập:** Tác giả sử dụng các script tự động gọi API `YouTube Data API v3` để lấy mẫu ngẫu nhiên các video đang hoạt động trên hệ sinh thái YouTube.
- **Tính đại diện của mẫu:** 
  - Khác với phần lớn các bộ dữ liệu YouTube phổ biến chỉ tập trung vào tab *Trending* vốn bị chi phối mạnh bởi thuật toán đề xuất của YouTube và thiên lệch về các kênh truyền thông lớn, bộ dữ liệu này được chọn **hoàn toàn ngẫu nhiên**.
  - Mẫu bao gồm đầy đủ các phân khúc: từ các video quy mô nhỏ chỉ vài chục hoặc vài trăm lượt xem của người dùng thông thường cho đến các video âm nhạc/giải trí đạt hàng trăm triệu lượt xem. Điều này đảm bảo tính khách quan và giảm thiểu **Selection Bias**.

### 1.4. Tiềm năng ứng dụng & Giới hạn của bộ dữ liệu
- **Tiềm năng ứng dụng:**
  - *Data Visualization & EDA:* Thấu hiểu hành vi tương tác của người xem theo từng danh mục nội dung và sự phân bổ tài nguyên kỹ thuật (độ phân giải, bitrate, codec).
  - *Machine Learning:* Xây dựng mô hình phân loại danh mục hoặc mô hình hồi quy dự đoán tiềm năng tương tác của video dựa trên metadata ban đầu.
- **Giới hạn của bộ dữ liệu:**
  - *Dữ liệu mặt cắt ngang (Cross-sectional snapshot):* Mỗi video chỉ được ghi nhận một lần tại thời điểm thu thập dữ liệu, không có chuỗi thời gian (time-series) theo dõi tốc độ tăng trưởng lượt xem theo từng ngày.
  - *Chỉ số bị ẩn hoặc vô hiệu hóa:* Một số video có thể bị chủ kênh tắt tính năng bình luận hoặc ẩn lượt thích, dẫn tới các giá trị bằng 0 cần được xử lý phù hợp.
"""))

# Cell 2: Code
cells.append(nbf.v4.new_code_cell("""from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Cấu hình hiển thị và định dạng biểu đồ
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["font.size"] = 10
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:.2f}")

# Đường dẫn tương đối hỗ trợ cả khi chạy từ notebooks/ lẫn từ root
DATA_PATH = Path.cwd().parent / "data" / "raw" / "youtube_data.csv"
if not DATA_PATH.exists():
    DATA_PATH = Path.cwd() / "data" / "raw" / "youtube_data.csv"

raw_df = pd.read_csv(DATA_PATH)
print(f"Đã tải thành công: {DATA_PATH.name}")
print(f"Bộ nhớ sử dụng: {raw_df.memory_usage(deep=True).sum() / (1024 * 1024):.2f} MB")
"""))

# Cell 3: Markdown
cells.append(nbf.v4.new_markdown_cell("""---

## 2. Khám phá dữ liệu (Exploring Data)

Mục này triển khai toàn bộ các yêu cầu trong Slide 5 (CDIO 4.0):
- *Dữ liệu có bao nhiêu dòng và bao nhiêu cột?*
- *Ý nghĩa của mỗi dòng là gì?*
- *Ý nghĩa của mỗi cột là gì?*
- *Kiểu dữ liệu hiện tại của từng cột là gì và có cột nào mang kiểu dữ liệu chưa phù hợp không?*
- *Có dòng nào bị trùng lặp không?*
- *Tỉ lệ dữ liệu thiếu (missing values) và giá trị bất thường (outliers/zero values)?*
- *Phân phối của từng thuộc tính định lượng và định tính?*

### 2.1. Đọc dữ liệu thô
Dữ liệu đã được nạp vào DataFrame `raw_df`. Tiếp theo chúng ta xác định kích thước ma trận dữ liệu.
"""))

# Cell 4: Code
cells.append(nbf.v4.new_code_cell("""num_rows, num_cols = raw_df.shape
print(f"- Số lượng dòng (samples/records): {num_rows:,} dòng")
print(f"- Số lượng cột (features/attributes): {num_cols} cột")
"""))

# Cell 5: Markdown
cells.append(nbf.v4.new_markdown_cell("""### 2.2. Ý nghĩa của mỗi dòng
- Mỗi dòng trong bảng dữ liệu đại diện cho **thông tin metadata, thông số kỹ thuật và số liệu tương tác tích lũy của đúng một video duy nhất** trên nền tảng YouTube tại thời điểm được API thu thập.
- Đơn vị quan sát: Một video YouTube độc lập, được định danh duy nhất bởi thuộc tính `video_id`.
"""))

# Cell 6: Markdown
cells.append(nbf.v4.new_markdown_cell("""### 2.3. Từ điển dữ liệu (Data Dictionary)

Bảng tổng hợp chi tiết 17 trường thông tin của bộ dữ liệu, phân loại theo 3 nhóm nghiệp vụ:
1. **Nhóm Định danh & Nội dung (Metadata & Content):** Các thuộc tính mô tả bản thân video và thông tin hiển thị.
2. **Nhóm Thông số Kỹ thuật (Technical Specs):** Các thông số mã hóa âm thanh, hình ảnh và stream.
3. **Nhóm Chỉ số Tương tác (Engagement Metrics):** Thước đo mức độ đón nhận và lan tỏa từ người xem.
"""))

# Cell 7: Code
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
        "Mô tả chi tiết": "Kích thước khung hình lớn hơn (trong bộ dữ liệu này bị hoán đổi với width)"
    },
    {
        "Tên thuộc tính": "width",
        "Nhóm": "Kỹ thuật",
        "Kiểu dữ liệu gốc": "int64",
        "Đơn vị đo": "Pixel (px)",
        "Mô tả chi tiết": "Kích thước khung hình nhỏ hơn (trong bộ dữ liệu này bị hoán đổi với height)"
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

# Cell 8: Markdown
cells.append(nbf.v4.new_markdown_cell("""### 2.4. Kiểm tra kiểu dữ liệu (`dtypes`) & Đánh giá tính phù hợp

Phương thức `info()` cho biết thông tin tổng hợp về kiểu dữ liệu và số lượng giá trị không rỗng (non-null count).
"""))

# Cell 9: Code
cells.append(nbf.v4.new_code_cell("""raw_df.info()
"""))

# Cell 10: Markdown
cells.append(nbf.v4.new_markdown_cell("""**Đánh giá tính phù hợp của kiểu dữ liệu:**

1. **Các cột số (Numerical):**
   - Các cột `duration`, `bitrate`, `bitrate(video)`, `height`, `width`, `views`, `likes`, `comments` được nhận diện đúng kiểu số nguyên `int64`. Kiểu dữ liệu này hoàn toàn phù hợp để tính toán các đại lượng thống kê mô tả (Mean, Median, Std, IQR) và làm đầu vào cho mô hình hồi quy.
   - Các cột `frame rate` và `frame rate(est.)` mang kiểu số thực `float64`. Điều này hoàn toàn chính xác vì tốc độ khung hình chuẩn trong truyền hình và video kỹ thuật số thường có giá trị thập phân (ví dụ $23.976 \approx 23.98$ fps hoặc $29.97$ fps).

2. **Các cột chuỗi ký tự (String/Object):**
   - Các trường `video_id`, `url`, `title`, `description`, `hashtags` mang kiểu `object` (chuỗi văn bản tự do). Đây là kiểu dữ liệu phù hợp với định dạng văn bản thô. Cột `hashtags` chứa chuỗi các từ khóa ngăn cách bằng dấu phẩy, có thể được tách thành danh sách (list of tags) trong bước feature engineering cho NLP.

3. **Các cột phân loại (Categorical):**
   - Hai cột `category` (16 thể loại) và `codec` (4 chuẩn nén) hiện đang lưu dưới dạng `object`.
   - Khuyến nghị: Trong bước tiền xử lý chuẩn bị dữ liệu chung, nên chuyển đổi hai cột này sang kiểu dữ liệu `category` của pandas. Việc này vừa giúp tối ưu bộ nhớ RAM vừa hỗ trợ thuận tiện cho các bước mã hóa (One-Hot Encoding, Label Encoding) tiếp theo của dự án.
"""))

# Cell 11: Markdown
cells.append(nbf.v4.new_markdown_cell("""### 2.5. Khảo sát mẫu dữ liệu ngẫu nhiên

Quan sát 5 dòng đầu tiên và 5 dòng cuối cùng của bảng dữ liệu để kiểm chứng hình thái thực tế của dữ liệu thô.
"""))

# Cell 12: Code
cells.append(nbf.v4.new_code_cell("""raw_df.head(5)
"""))

# Cell 13: Code
cells.append(nbf.v4.new_code_cell("""raw_df.tail(5)
"""))

# Cell 14: Markdown
cells.append(nbf.v4.new_markdown_cell("""### 2.6. Kiểm tra tính toàn vẹn & Dữ liệu trùng lặp

Để trả lời câu hỏi: **"Are there duplicated rows?"**  
Chúng ta cần kiểm tra ở hai cấp độ:
1. Trùng lặp hoàn toàn trên toàn bộ các cột (`raw_df.duplicated()`).
2. Trùng lặp mã định danh duy nhất `video_id` (`raw_df['video_id'].duplicated()`)."""))

# Cell 15: Code
cells.append(nbf.v4.new_code_cell("""full_dups = raw_df.duplicated().sum()
id_dups = raw_df["video_id"].duplicated().sum()

print(f"- Số dòng bị trùng lặp hoàn toàn trên mọi cột: {full_dups}")
print(f"- Số dòng bị trùng lặp mã video_id: {id_dups}")"""))

# Cell 16: Markdown
cells.append(nbf.v4.new_markdown_cell("""**Nhận xét về trùng lặp:**  
Bộ dữ liệu hoàn toàn không tồn tại dòng dữ liệu trùng lặp và mỗi `video_id` xuất hiện duy nhất đúng một lần. Điều này chứng minh quá trình lấy mẫu ngẫu nhiên từ YouTube API của tác giả đã lọc trùng khóa chính thành công.

---

### 2.7. Phân tích dữ liệu thiếu (Missing Values)

Để trả lời câu hỏi: **"What is the percentage of missing values?"**  
Chúng ta thống kê số lượng giá trị rỗng (`NaN`/`None`) và tính tỷ lệ phần trăm khuyết thiếu trên từng thuộc tính.
"""))

# Cell 17: Code
cells.append(nbf.v4.new_code_cell("""missing_counts = raw_df.isna().sum()
missing_ratios = (missing_counts / len(raw_df)) * 100

missing_summary = pd.DataFrame({
    "Số lượng thiếu": missing_counts,
    "Tỉ lệ thiếu (%)": missing_ratios
})
missing_summary = missing_summary.sort_values(by="Tỉ lệ thiếu (%)", ascending=False)
missing_summary[missing_summary["Số lượng thiếu"] > 0]"""))

# Cell 18: Code
cells.append(nbf.v4.new_code_cell("""# Trực quan hóa tỉ lệ thiếu dữ liệu
fig, ax = plt.subplots(figsize=(8, 4))
missing_cols = missing_summary[missing_summary["Số lượng thiếu"] > 0]

sns.barplot(
    x=missing_cols["Tỉ lệ thiếu (%)"],
    y=missing_cols.index,
    palette="Blues_r",
    hue=missing_cols.index,
    legend=False,
    ax=ax
)

for idx, val in enumerate(missing_cols["Tỉ lệ thiếu (%)"]):
    ax.text(val + 0.2, idx, f"{val:.2f}% ({missing_cols.iloc[idx, 0]:,} dòng)", va="center", fontweight="bold")

ax.set_title("Tỉ lệ khuyết thiếu dữ liệu theo thuộc tính (Missing Value Rate)", fontsize=13, pad=15)
ax.set_xlabel("Tỉ lệ phần trăm (%)")
ax.set_xlim(0, 15)
plt.tight_layout()
plt.show()"""))

# Cell 19: Markdown
cells.append(nbf.v4.new_markdown_cell("""**Nhận xét về dữ liệu thiếu:**
1. Trong 17 thuộc tính, có **15 thuộc tính hoàn chỉnh 100%** (không có bất kỳ giá trị null nào).
2. Chỉ có 2 thuộc tính dạng văn bản bị khuyết thiếu:
   - `hashtags`: Thiếu 1,576 giá trị (**8.96%**).
   - `description`: Thiếu 1,112 giá trị (**6.32%**).
3. **Bản chất của dữ liệu thiếu:** Đây là hiện tượng thiếu hoàn toàn tự nhiên (Missing completely at random / User optional inputs). Người tải video lên YouTube không bắt buộc phải viết mô tả hay gắn thẻ hashtags. Do đó, ta **không nên xóa dòng** vì sẽ làm mất thông tin tương tác và kỹ thuật quý giá của hơn 1,500 video, mà giải pháp tối ưu là điền chuỗi rỗng `""` cho mô tả và `"None"` cho hashtags.

---

### 2.8. Phân tích thuộc tính định lượng & Giá trị bất thường

Câu hỏi cần trả lời:
- *Với mỗi thuộc tính số: Min? Max? Có giá trị bất thường không?*
- *Các giá trị phân phối như thế nào?*
"""))

# Cell 20: Code
cells.append(nbf.v4.new_code_cell("""num_cols = [
    "duration", "bitrate", "bitrate(video)", "height", "width",
    "frame rate", "frame rate(est.)", "views", "likes", "comments"
]

num_stats = raw_df[num_cols].describe().T[["min", "25%", "50%", "75%", "max", "mean", "std"]]
num_stats["skewness"] = raw_df[num_cols].skew()
num_stats"""))

# Cell 21: Markdown
cells.append(nbf.v4.new_markdown_cell("""### Rà soát các giá trị bất thường:
1. **Lượt xem bằng 0 (`views == 0`):**
   - Có **171 video** (chiếm 0.97%) có lượt xem bằng 0. Khi tính toán các tỷ lệ tương tác (ví dụ: Likes/Views hay Comments/Views) hoặc áp dụng thang đo log, các dòng này sẽ phát sinh lỗi chia cho 0 hoặc giá trị âm vô cùng. Vì vậy, nhóm cần loại bỏ các dòng `views == 0` trong bước làm sạch dữ liệu chung.
2. **Lượt thích và bình luận bằng 0:**
   - `likes == 0`: **7,918 video** (45.02%).
   - `comments == 0`: **12,899 video** (73.34%).
   - *Nguyên nhân:* Ngoài việc video mới/ít người xem, YouTube có tính năng cho phép tác giả chủ động tắt khu vực bình luận hoặc ẩn bộ đếm thích. Đây là hiện tượng đặc thù của dữ liệu mạng xã hội.
3. **Độ lệch phân phối lớn:**
   - Chỉ số `views` có độ lệch chuẩn $\approx 3.53$ triệu và Skewness $= 97.62$ (lệch phải cực đoan). Trong khi 50% video (Median) chỉ đạt tối đa **152 lượt xem**, thì video cao nhất đạt tới **410,384,862 lượt xem**.
   - Tương tự, `likes` có Median là 1, nhưng Max lên tới 836,981.
   - *Kết luận phương pháp:* **Bắt buộc phải áp dụng thang đo Logarit $\\log_{10}(x+1)$** khi trực quan hóa hoặc đưa vào mô hình học máy.
4. **Phát hiện thú vị về `height` và `width`:**
   - Trong video chuẩn Full HD 1080p, thông số đúng chuẩn là chiều ngang (width) 1920 và chiều dọc (height) 1080. Tuy nhiên, trong bộ dữ liệu này, ở hơn 96% bản ghi, cột `height` mang giá trị lớn hơn cột `width` (ví dụ 1920x1080, 1280x720). Điều này cho thấy tác giả của bộ dữ liệu đã bị hoán đổi hai trường này khi ghi file.
"""))

# Cell 22: Code
cells.append(nbf.v4.new_code_cell("""# Trực quan hóa phân phối tương tác
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

metrics = [("views", "Lượt xem (Views)"), ("likes", "Lượt thích (Likes)"), ("comments", "Bình luận (Comments)")]
colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

for idx, (col, label) in enumerate(metrics):
    log_vals = np.log10(raw_df[col] + 1)
    sns.histplot(log_vals, bins=35, kde=True, color=colors[idx], ax=axes[idx])
    axes[idx].set_title(f"Phân phối {label} (Log10 scale)", fontsize=11, fontweight="bold")
    axes[idx].set_xlabel(f"log10({col} + 1)")
    axes[idx].set_ylabel("Số lượng video")
    
    # Hiển thị vạch trung vị (Median)
    med_log = np.log10(raw_df[col].median() + 1)
    axes[idx].axvline(med_log, color="red", linestyle="--", label=f"Median: {raw_df[col].median():,.0f}")
    axes[idx].legend()

plt.suptitle("Phân phối các chỉ số tương tác chính trên YouTube (Biến đổi Log10)", fontsize=14, y=1.02)
plt.tight_layout()
plt.show()"""))

# Cell 23: Markdown
cells.append(nbf.v4.new_markdown_cell("""---

### 2.9. Phân tích thuộc tính định tính

Để trả lời câu hỏi:
- *Với mỗi thuộc tính phân loại: Có bao nhiêu giá trị khác nhau? Liệt kê một số giá trị.*
- *Các giá trị phân phối như thế nào? Có giá trị bất thường không?*
"""))

# Cell 24: Code
cells.append(nbf.v4.new_code_cell("""cat_counts = raw_df["category"].value_counts()
codec_counts = raw_df["codec"].value_counts()

print(f"- Số lượng danh mục nội dung (Category): {raw_df['category'].nunique()} danh mục")
print(f"- Số lượng chuẩn nén video (Codec): {raw_df['codec'].nunique()} chuẩn")"""))

# Cell 25: Code
cells.append(nbf.v4.new_code_cell("""fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6), gridspec_kw={"width_ratios": [2.5, 1]})

# Biểu đồ 1: Thể loại nội dung (Category)
sns.barplot(
    x=cat_counts.values,
    y=cat_counts.index,
    palette="crest",
    hue=cat_counts.index,
    legend=False,
    ax=ax1
)
ax1.set_title("Phân phối số lượng video theo Thể loại (Category)", fontsize=12, fontweight="bold")
ax1.set_xlabel("Số lượng video")
for idx, val in enumerate(cat_counts.values):
    pct = (val / len(raw_df)) * 100
    ax1.text(val + 50, idx, f"{val:,} ({pct:.1f}%)", va="center", fontsize=9)
ax1.set_xlim(0, max(cat_counts.values) * 1.15)

# Biểu đồ 2: Chuẩn nén (Codec)
sns.barplot(
    x=codec_counts.index,
    y=codec_counts.values,
    palette="flare",
    hue=codec_counts.index,
    legend=False,
    ax=ax2
)
ax2.set_title("Phân phối Chuẩn nén (Codec)", fontsize=12, fontweight="bold")
ax2.set_ylabel("Số lượng video")
ax2.set_yscale("log")
for idx, val in enumerate(codec_counts.values):
    pct = (val / len(raw_df)) * 100
    ax2.text(idx, val * 1.1, f"{val:,}\\n({pct:.2f}%)", ha="center", fontsize=9)

plt.tight_layout()
plt.show()"""))

# Cell 26: Markdown
cells.append(nbf.v4.new_markdown_cell("""**Nhận xét về các thuộc tính phân loại:**
1. **Thể loại (`category`):**
   - Có 16 thể loại khác nhau. Nhóm chiếm số lượng lớn nhất là:
     - `People & Blogs`: 3,946 video (22.4%)
     - `Music`: 2,966 video (16.9%)
     - `Entertainment`: 2,252 video (12.8%)
   - Nhóm ít nhất là `Shows` chỉ có 18 video (0.1%).
   - *Phát hiện lỗi chuỗi ký tự:* Tồn tại danh mục `'Nonprofits & Activis'` (227 video), đây là lỗi bị cắt ngắn chuỗi từ tên chuẩn `'Nonprofits & Activism'`. Cần sửa lại tên chuẩn trong bước làm sạch.
2. **Chuẩn nén (`codec`):**
   - Chuẩn `h264` chiếm vị thế độc tôn với **17,531 video** (**99.67%**).
   - Các chuẩn nén còn lại (`vp8`, `flv1`, `mpeg4`) chỉ chiếm số lượng không đáng kể (0.33%).

---

### 2.10. Phân tích tương quan ban đầu

Kiểm tra mối quan hệ tuyến tính và quan hệ thứ hạng phi tuyến giữa các chỉ số tương tác và các thông số kỹ thuật.
"""))

# Cell 27: Code
cells.append(nbf.v4.new_code_cell("""analysis_num_cols = ["views", "likes", "comments", "duration", "bitrate", "height", "width", "frame rate"]

corr_pearson = raw_df[analysis_num_cols].corr()
corr_spearman = raw_df[analysis_num_cols].corr(method="spearman")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

sns.heatmap(corr_pearson, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax1, cbar=False)
ax1.set_title("Ma trận tương quan Pearson (Tuyến tính)", fontsize=12, fontweight="bold")

sns.heatmap(corr_spearman, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax2)
ax2.set_title("Ma trận tương quan Spearman (Thứ hạng phi tuyến)", fontsize=12, fontweight="bold")

plt.tight_layout()
plt.show()"""))

# Cell 28: Markdown
cells.append(nbf.v4.new_markdown_cell("""**Nhận xét ma trận tương quan:**
1. **Tương tác nội bộ rất chặt chẽ:** Lượt xem (`views`) có tương quan đồng biến mạnh mẽ với Lượt thích (`likes`, Pearson $r = 0.78$, Spearman $\rho = 0.74$) và Bình luận (`comments`, Spearman $\rho = 0.56$). Điều này hoàn toàn hợp lý: video có sức lan tỏa càng lớn thì càng thu hút nhiều tương tác.
2. **Thông số kỹ thuật ít tương quan với lượt xem:** Hệ số tương quan giữa `views` với `bitrate`, `height`, `width`, `frame rate` đều xấp xỉ bằng 0. Điều này cho thấy trên nền tảng YouTube, nội dung và danh mục đóng vai trò quyết định lượt xem, chứ không đơn thuần chỉ là độ phân giải hay chất lượng stream kỹ thuật.

---

### 2.11. Thống nhất quy tắc làm sạch & Xuất tập dữ liệu sạch dùng chung

Dựa trên toàn bộ kết quả khám phá ở trên, Thành viên 1 xây dựng quy trình Baseline Preprocessing cho cả nhóm:

1. **Xử lý giá trị thiếu (Missing Values):**
   - Điền chuỗi rỗng `""` cho `description`.
   - Điền chuỗi `"None"` cho `hashtags`.
2. **Sửa lỗi chính tả danh mục (Typo Correction):**
   - Thay thế `'Nonprofits & Activis'` thành `'Nonprofits & Activism'`.
3. **Lọc bỏ dữ liệu không hợp lệ:**
   - Loại bỏ các video có `views <= 0` (171 dòng) và `bitrate <= 0` (3 dòng) để tránh lỗi tính toán tỷ lệ tương tác và lỗi chia cho 0.
4. **Chuẩn hóa kiểu dữ liệu:**
   - Chuyển `category` và `codec` sang kiểu `category`.
5. **Xuất bản dữ liệu sạch:**
   - Lưu vào `data/processed/cleaned_youtube_data.csv` để Thành viên 2 và Thành viên 3 sử dụng đồng bộ.
"""))

# Cell 29: Code
cells.append(nbf.v4.new_code_cell("""def clean_baseline_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    
    # 1. Điền giá trị thiếu ở các trường văn bản
    cleaned["description"] = cleaned["description"].fillna("")
    cleaned["hashtags"] = cleaned["hashtags"].fillna("None")
    
    # 2. Sửa lỗi chính tả danh mục
    cleaned["category"] = cleaned["category"].replace({"Nonprofits & Activis": "Nonprofits & Activism"})
    
    # 3. Lọc bỏ các dòng ngoại lệ / không hợp lệ
    cleaned = cleaned[(cleaned["views"] > 0) & (cleaned["bitrate"] > 0)].copy()
    
    # 4. Ép kiểu dữ liệu danh mục tối ưu
    cleaned["category"] = cleaned["category"].astype("category")
    cleaned["codec"] = cleaned["codec"].astype("category")
    
    return cleaned

cleaned_df = clean_baseline_data(raw_df)

# Xuất tệp dữ liệu sạch dùng chung
PROCESSED_DIR = Path.cwd().parent / "data" / "processed"
if not PROCESSED_DIR.exists():
    PROCESSED_DIR = Path.cwd() / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "cleaned_youtube_data.csv"
cleaned_df.to_csv(OUTPUT_FILE, index=False)

print(f"- Số dòng ban đầu: {raw_df.shape[0]:,} dòng")
print(f"- Số dòng sau làm sạch: {cleaned_df.shape[0]:,} dòng (loại bỏ {raw_df.shape[0] - cleaned_df.shape[0]:,} dòng không hợp lệ)")
print(f"- Số cột: {cleaned_df.shape[1]} cột")
print(f"- Số lượng giá trị null còn lại: {cleaned_df.isna().sum().sum()}")
print(f"- Đã lưu tập dữ liệu sạch dùng chung vào: {OUTPUT_FILE.name}")"""))

# Cell 30: Code
cells.append(nbf.v4.new_code_cell("""# Kiểm tra nhanh thông tin bộ dữ liệu sạch
cleaned_df.info()"""))

nb["cells"] = cells

NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print(f"Successfully generated {NOTEBOOK_PATH.relative_to(ROOT)} with {len(cells)} cells")
