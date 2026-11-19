# Tổng quan & Từ điển Dữ liệu (Data Overview & Dictionary) - YouTube Dataset

**Học phần:** CSC17104 - Lập trình cho Khoa học Dữ liệu (FIT - HCMUS)  
**Phụ trách:** Lê Công Anh Khoa ([@AnhKhoaaaa](https://github.com/AnhKhoaaaa)) - Thành viên 1  
**GitHub Issue:** [#43 [Data] Khám phá & Xây dựng dữ liệu sạch ban đầu](https://github.com/htrung1105/CSC17104-YouTube-Trend-Analysis/issues/43)  
**Tập dữ liệu nguồn:** `data/raw/youtube_data.csv`  
**Tập dữ liệu sạch dùng chung:** `data/processed/youtube_data_cleaned.csv`  
**Notebook & Module liên quan:** `notebooks/01_collection_exploration.ipynb`, `src/preprocessing.py`

---

## 1. Thu thập Dữ liệu, Nguồn gốc & Giấy phép (Collection & Provenance)

### 1.1. Chủ đề & Nguồn dữ liệu
- **Chủ đề:** Nghiên cứu và phân tích xu hướng, thông số kỹ thuật video stream và các chỉ số tương tác (`views`, `likes`, `comments`) của các video công khai trên nền tảng **YouTube**.
- **Nền tảng & Đường dẫn:** [YouTube Videos Data for ML and Trend Analysis (Kaggle)](https://www.kaggle.com/datasets/cyberevil545/youtube-videos-data-for-ml-and-trend-analysis)
- **Tác giả tập dữ liệu:** `cyberevil545`
- **Quy mô tập dữ liệu thô:** **17,589 dòng** × **17 cột** (`data/raw/youtube_data.csv`, ~6.3 MB), đáp ứng yêu cầu quy mô tối thiểu (~3,000 dòng × ~10 cột) và là dữ liệu thực tế (real-world, non-synthetic).

Các thuộc tính được chia thành 3 nhóm chính:
1. **Nhóm Định danh & Nội dung (Metadata & Content):** 6 cột (`video_id`, `url`, `title`, `description`, `hashtags`, `category`).
2. **Nhóm Thông số Kỹ thuật Video (Technical Specifications):** 8 cột (`codec`, `duration`, `bitrate`, `bitrate(video)`, `height`, `width`, `frame rate`, `frame rate(est.)`).
3. **Nhóm Chỉ số Tương tác & Hiệu suất (Engagement Metrics):** 3 cột (`views`, `likes`, `comments`).

### 1.2. Giấy phép sử dụng & Tuân thủ Điều khoản (License & ToS)
- **Giấy phép (License):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (theo trang Kaggle). Bắt buộc ghi công tác giả `cyberevil545`, dẫn link giấy phép và nêu rõ thay đổi; tập `data/processed/` là bản đã chỉnh sửa theo các bước ở mục làm sạch bên dưới.
- **Tuân thủ YouTube Data API v3:** Dữ liệu chỉ chứa **metadata công khai** thu thập qua các endpoint hợp lệ của **YouTube Data API v3**, không lưu trữ tệp nhị phân âm thanh/hình ảnh có bản quyền và không chứa thông tin định danh cá nhân (PII) của người dùng.

### 1.3. Phương pháp thu thập, Giới hạn & Thiên lệch (Collection Method, Limitations & Biases)
- **Phương pháp thu thập:** Tác giả lấy mẫu **ngẫu nhiên (Random API Sampling)** các video công khai trên YouTube thông qua YouTube Data API v3, bao phủ dải rộng từ video ít người xem (`views` = 0 hoặc vài chục) đến video phổ biến hàng trăm triệu lượt xem (`max views = 410,384,910`).
- **Giới hạn & Thiên lệch (Limitations & Biases):**
  1. **Dữ liệu mặt cắt ngang (Cross-sectional snapshot):** Mỗi video chỉ được chụp một lần tại thời điểm thu thập và **không có trường ngày đăng (`published_at`)** hay chuỗi thời gian theo ngày. Do đó, *tuổi của video (video age)* là biến nhiễu tiềm ẩn (confounder) ảnh hưởng đến tổng lượt xem tích lũy.
  2. **Chỉ số tương tác bị ẩn hoặc tắt (`likes == 0`, `comments == 0`):** Chủ kênh có thể tắt bình luận hoặc ẩn số lượt thích; API trả về `0` khiến không thể phân biệt trực tiếp giữa "không có tương tác" và "tính năng tương tác bị vô hiệu hóa".
  3. **Đảo ngược chiều khung hình (`height` và `width`):** Trong **16,916 / 17,589 dòng (96.17%)**, cột `height` mang giá trị lớn hơn `width` (ví dụ `1920` ở `height` và `1080` ở `width`). Ngược lại, **653 dòng (3.71%)** có `height < width` (ví dụ `272x480`, `720x1280`) thực chất là video ngang được ghi đúng thứ tự chiều, không phải video dọc dạng Shorts. Cần chuẩn hóa theo cặp `(dim_long, dim_short)` = `(max, min)` khi tính toán độ phân giải thực tế.
  4. **Dấu vết thời kỳ dữ liệu (Temporal Footprint & Historical Context):** Các năm xuất hiện trong tiêu đề video tập trung chủ yếu ở giai đoạn **2008–2013** (năm 2012: 467 lần, 2011: 448 lần, 2013: 351 lần) và giảm mạnh từ 2014 (năm 2014: 6 lần). Tỷ lệ video chuẩn SD (≤480p) chiếm tới **73.4%**, chuẩn nén gần như tuyệt đối là `h264` (99.67%), không có chuẩn nén mới (`vp9`, `av1`), và chỉ có **20 video (0.11%)** có `frame rate >= 50 fps`. Do đó, tập dữ liệu phản ánh hệ sinh thái YouTube giai đoạn ~2005–2013, không đại diện cho xu hướng video hiện đại (Shorts, 4K, 60fps).
  5. **Tính đa ngôn ngữ của nội dung:** Có **19.34%** tiêu đề chứa ký tự non-ASCII (tiếng Ả Rập, tiếng Nga, tiếng Nhật, tiếng Trung, tiếng Việt...), cho thấy dữ liệu bao phủ toàn cầu chứ không chỉ video tiếng Anh.
  6. **Nhiễu kỹ thuật ở luồng video (`frame rate(est.) == 0`, `bitrate(video) <= 0`):** Một tỷ lệ lớn bản ghi có `frame rate(est.) == 0` (**11,404** dòng) hoặc `bitrate(video) <= 0` (**122** dòng) do thiếu thông tin ước lượng từ stream header.

### 1.4. Khai báo Công trình Công khai Hiện có (Declaration of Existing Public Work)
- Trên Kaggle và cộng đồng Khoa học Dữ liệu có nhiều notebook công khai phân tích các tập *YouTube Trending Videos* (thường chỉ giới hạn ở top video thịnh hành theo quốc gia và gắn với ngày đăng/kênh) cũng như các EDA cơ bản trên chính bộ dataset `cyberevil545/youtube-videos-data-for-ml-and-trend-analysis` (chủ yếu dừng ở biểu đồ phân phối đơn biến hoặc hồi quy đơn giản có nguy cơ rò rỉ dữ liệu nếu dùng `likes`/`comments` để dự đoán `views`).
- **Điểm khác biệt của nhóm:**
  - Phân tích chuyên sâu các câu hỏi phi-ML (Q1–Q4) đáp ứng các tiêu chí độ sâu **D2–D6** (biến dẫn xuất có cơ sở, kiểm soát biến nhiễu, định lượng độ bất định bằng khoảng tin cậy/kiểm định thống kê và kiểm tra độ vững Robustness Checks).
  - Xây dựng câu hỏi ML (Q5–Q6) với quy tắc **No Data Leakage** nghiêm ngặt (tách bạch đặc trưng có trước khi xuất bản với chỉ số tương tác phát sinh sau khi đăng), đóng gói toàn bộ tiền xử lý trong `sklearn.pipeline.Pipeline`, tuning bằng Cross-Validation trên tập train, phân tích lỗi và diễn giải mô hình.

---

## 2. Bảng mô tả chi tiết các thuộc tính (Data Dictionary)

| STT | Tên cột (Column Name) | Nhóm thuộc tính | Kiểu dữ liệu gốc | Đơn vị đo lường | Mô tả chi tiết & Ghi chú |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `video_id` | Định danh | `object` (`str`) | Mã ID | Mã định danh duy nhất gồm 11 ký tự của video trên YouTube (Khóa chính — 0 giá trị trùng lặp). |
| 2 | `url` | Định danh | `object` (`str`) | URL | Đường dẫn trực tiếp đến video: `https://www.youtube.com/watch?v={video_id}`. |
| 3 | `title` | Nội dung | `object` (`str`) | Văn bản | Tiêu đề hiển thị của video do tác giả đặt (đa ngôn ngữ Unicode; có `2` dòng chứa HTML entities dạng `&...;` cần decode). |
| 4 | `description` | Nội dung | `object` (`str`) | Văn bản | Văn bản mô tả video (`1,112` giá trị `NaN` và `3,144` chuỗi chỉ chứa khoảng trắng). |
| 5 | `hashtags` | Nội dung | `object` (`str`) | Danh sách từ khóa | Danh sách các hashtag/tag phân cách bởi dấu phẩy (`1,576` giá trị `NaN`; `5` dòng chứa HTML entities dạng `&...;`). |
| 6 | `category` | Phân loại | `object` (`str`) | Thể loại | Thể loại nội dung của video (**16** danh mục sau chuẩn hóa; dữ liệu thô có lỗi chính tả `'Nonprofits & Activis'` ở `227` dòng). |
| 7 | `codec` | Kỹ thuật | `object` (`str`) | Chuẩn nén | Chuẩn nén mã hóa hình ảnh video (**4** giá trị: `h264` = 17,531, `vp8` = 47, `flv1` = 9, `mpeg4` = 2). |
| 8 | `duration` | Kỹ thuật | `int64` | Giây (seconds) | Thời lượng phát của video (từ `1` giây đến `25,845` giây; trung vị `135` giây). |
| 9 | `bitrate` | Kỹ thuật | `int64` | kbps | Tốc độ truyền tải dữ liệu tổng thể (Audio + Video stream); có `3` dòng `<= 0`. |
| 10 | `bitrate(video)` | Kỹ thuật | `int64` | kbps | Tốc độ truyền tải riêng của luồng hình ảnh video; có `122` dòng `<= 0`. |
| 11 | `height` | Kỹ thuật | `int64` | Pixels (px) | Giá trị độ phân giải cột `height` (bị đảo với `width` ở 96.17% bản ghi; cần lưu ý khi tính chiều ngang/dọc thực tế). |
| 12 | `width` | Kỹ thuật | `int64` | Pixels (px) | Giá trị độ phân giải cột `width` (xem ghi chú ở `height`). |
| 13 | `frame rate` | Kỹ thuật | `float64` | fps | Tốc độ khung hình trên giây của luồng video (ví dụ: 23.98, 25.0, 29.97, 30.0, 59.94). |
| 14 | `frame rate(est.)` | Kỹ thuật | `float64` | fps | Tốc độ khung hình ước lượng từ header stream; có `11,404` dòng bằng `0`. |
| 15 | `views` | Tương tác | `int64` | Lượt xem | Tổng lượt xem tích lũy đến thời điểm thu thập (min = `0`, median = `152`, max = `410,384,910`; có `171` dòng `<= 0`). |
| 16 | `likes` | Tương tác | `int64` | Lượt thích | Tổng số lượt bấm thích (min = `0`, median = `1`, max = `836,981`; có `7,918` dòng bằng `0`). |
| 17 | `comments` | Tương tác | `int64` | Lượt bình luận | Tổng số bình luận công khai (min = `0`, median = `0`, max = `16,634`; có `12,899` dòng bằng `0`). |

---

## 3. Kiểm tra Chất lượng Dữ liệu Thô (Verified Raw Data Audit)

Kiểm tra trực tiếp trên `data/raw/youtube_data.csv` (**17,589 dòng × 17 cột**) ghi nhận các kết quả định lượng sau:

- **Tính duy nhất & Trùng lặp:** `0` dòng trùng hoàn toàn, `0` `video_id` trùng lặp, `0` `url` trùng lặp.
- **Khuyết thiếu, Khoảng trắng & HTML Entities:**
  - `title` là chuỗi chỉ chứa khoảng trắng: **1** dòng (`0.01%`, `video_id = CgD0-oVSOWE`).
  - `description` là `NaN`: **1,112** dòng (`6.32%`).
  - `description` là chuỗi chỉ chứa khoảng trắng (whitespace-only): **3,144** dòng (`17.87%`).
  - `hashtags` là `NaN`: **1,576** dòng (`8.96%`).
  - Khuyết thiếu đồng thời (`description` và `hashtags` cùng `NaN`): **500** dòng (`2.84%`).
  - Chứa HTML entities dạng `&...;`: **2** dòng ở `title` (có 1 dòng bị mã hóa kép), **3** dòng ở `description`, **6** dòng ở `hashtags`.
- **Giá trị bằng 0 / Bất hợp lệ & Dị thường kỹ thuật:**
  - `views <= 0`: **171** dòng (`0.97%`), `max views` = **410,384,910**.
  - `bitrate <= 0`: **3** dòng (`0.02%`).
  - `bitrate(video) <= 0`: **122** dòng (`0.69%`) — **giữ lại** ở bước baseline vì `bitrate` tổng vẫn hợp lệ, các phân tích kỹ thuật phía sau sẽ xử lý theo ngữ cảnh từng câu hỏi.
  - `frame rate(est.) == 0`: **11,404** dòng (`64.84%`) — **giữ lại** ở baseline để tránh loại bỏ gần 2/3 tập dữ liệu.
  - `likes == 0`: **7,918** dòng (`45.02%`); `comments == 0`: **12,899** dòng (`73.34%`) — **giữ lại** ở baseline do phản ánh thực tế video ít tương tác hoặc kênh tắt/ẩn chỉ số (có **22** video `views >= 10,000` có `likes == 0` và **146** video `views >= 10,000` có `comments == 0`, trong đó video Top 1 `views` là `Phonics Song` đạt 410M views nhưng `comments == 0`).
  - `likes > views`: **4** dòng ở dữ liệu thô (sau khi loại 171 dòng `views <= 0` thì chỉ còn lại **2** dòng).
  - `height > width`: **16,916** dòng (**96.17%**), `height < width`: **653** dòng (`3.71%`), `height == width`: **20** dòng (`0.11%`) — giữ nguyên ở baseline và xử lý bằng chuẩn hóa `dim_long`/`dim_short` ở tầng phân tích/feature engineering.
  - Lỗi chính tả danh mục: `'Nonprofits & Activis'` xuất hiện ở **227** dòng (`1.29%`).

---

## 4. Quy tắc Làm sạch Ban đầu & Theo dõi Số dòng (Baseline Cleaning & Row-Count Tracking)

Quy trình làm sạch chuẩn hóa được đóng gói trong hàm `clean_baseline_data()` của [`src/preprocessing.py`](../src/preprocessing.py) và chạy thực nghiệm tại [`notebooks/01_collection_exploration.ipynb`](../notebooks/01_collection_exploration.ipynb):

| Bước | Thao tác chuẩn hóa | Thay đổi số dòng | Số dòng còn lại | Ghi chú |
| :---: | :--- | :---: | :---: | :--- |
| 0 | Đọc dữ liệu thô `data/raw/youtube_data.csv` | — | **17,589** | 17 cột, 0 bản ghi trùng |
| 1 | Giải mã HTML entities (`html.unescape`) cho `title`, `description`, `hashtags`; chuẩn hóa `title` trắng → `""`, `NaN` và khoảng trắng ở `description` → `""`, `hashtags` → `"None"` | `0` | **17,589** | Loại bỏ hoàn toàn `NaN` và ký tự escape HTML |
| 2 | Sửa lỗi chính tả danh mục `'Nonprofits & Activis'` → `'Nonprofits & Activism'` | `0` (`227` dòng được sửa) | **17,589** | Duy trì đủ `16` danh mục chuẩn |
| 3 | Lọc bỏ bản ghi không hợp lệ có `views <= 0` | **-171** | **17,418** | Tránh lỗi chia cho 0 khi tính tỷ lệ tương tác và lỗi `log(0)` |
| 4 | Lọc bỏ bản ghi có `bitrate <= 0` | **-3** | **17,415** | Loại các video lỗi thông số stream tổng |
| 5 | Ép kiểu `category` và `codec` sang `category` dtype và xuất `data/processed/youtube_data_cleaned.csv` | `0` | **17,415** | **17,415 dòng × 17 cột**, `0` null |

> **Lưu ý khi nạp lại CSV:** Dùng `src.preprocessing.load_cleaned()` thay cho `pd.read_csv()`. Gọi `pd.read_csv()` mặc định sẽ biến `""` (`description`) và `"None"` (`hashtags`) thành `NaN` (4,180 và 1,557 dòng) và làm mất dtype `category` của `category`/`codec`.

> **Lưu ý khi nạp lại CSV:** Dùng `src.preprocessing.load_cleaned()` thay cho `pd.read_csv()`. Gọi `pd.read_csv()` mặc định sẽ biến `""` (`description`) và `"None"` (`hashtags`) thành `NaN` (4,180 và 1,557 dòng) và làm mất dtype `category` của `category`/`codec`.
