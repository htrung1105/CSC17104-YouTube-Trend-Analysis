# Từ điển Dữ liệu (Data Dictionary) - YouTube Dataset
**Học phần:** CSC17104 - Lập trình cho Khoa học Dữ liệu (FIT - HCMUS)  
**Phụ trách:** Lê Công Anh Khoa (@AnhKhoaaaa) - Thành viên 1  
**Tập dữ liệu nguồn:** `data/raw/youtube_data.csv`  

---

## 1. Tổng quan
Bộ dữ liệu gồm **17,589 dòng** (mỗi dòng tương ứng với một video YouTube duy nhất được lấy mẫu ngẫu nhiên qua YouTube Data API v3) và **17 cột thuộc tính**.

Dữ liệu được chia thành 3 nhóm thuộc tính chính:
1. **Nhóm Định danh & Nội dung (Metadata & Content):** 6 cột.
2. **Nhóm Thông số Kỹ thuật Video (Technical Specifications):** 8 cột.
3. **Nhóm Chỉ số Tương tác & Hiệu suất (Engagement Metrics):** 3 cột.

---

## 2. Bảng mô tả chi tiết các thuộc tính

| STT | Tên cột (Column Name) | Nhóm thuộc tính | Kiểu dữ liệu gốc | Đơn vị đo lường | Mô tả chi tiết & Ghi chú |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `video_id` | Định danh | `object` (str) | Mã ID | Mã định danh duy nhất gồm 11 ký tự của video trên YouTube (Khóa chính - Unique Key). |
| 2 | `url` | Định danh | `object` (str) | URL | Đường dẫn trực tiếp đến video: `https://www.youtube.com/watch?v={video_id}`. |
| 3 | `title` | Nội dung | `object` (str) | Văn bản | Tiêu đề hiển thị của video do tác giả đặt (hỗ trợ đa ngôn ngữ, ký tự Unicode). |
| 4 | `description` | Nội dung | `object` (str) | Văn bản | Đoạn văn bản mô tả nội dung video do tác giả viết (có 1,112 giá trị khuyết thiếu do tác giả không điền). |
| 5 | `hashtags` | Nội dung | `object` (str) | Danh sách từ khóa | Danh sách các hashtag hoặc tag liên quan được phân cách bởi dấu phẩy (có 1,576 giá trị khuyết thiếu). |
| 6 | `category` | Phân loại | `object` (str) | Thể loại | Thể loại nội dung của video (16 danh mục: Music, Gaming, News & Politics, Entertainment,...). |
| 7 | `codec` | Kỹ thuật | `object` (str) | Chuẩn nén | Chuẩn nén mã hóa hình ảnh của luồng video (`h264`, `vp8`, `flv1`, `mpeg4`). |
| 8 | `duration` | Kỹ thuật | `int64` | Giây (seconds) | Tổng thời lượng phát của video (từ 1 giây đến hơn 7 giờ). |
| 9 | `bitrate` | Kỹ thuật | `int64` | kbps | Tốc độ truyền tải dữ liệu tổng thể (Audio + Video stream). |
| 10 | `bitrate(video)` | Kỹ thuật | `int64` | kbps | Tốc độ truyền tải dữ liệu riêng của luồng hình ảnh video. |
| 11 | `height` | Kỹ thuật | `int64` | Pixels (px) | Chiều cao khung hình video (độ phân giải dọc, ví dụ: 240, 360, 480, 720, 1080). |
| 12 | `width` | Kỹ thuật | `int64` | Pixels (px) | Chiều rộng khung hình video (độ phân giải ngang, ví dụ: 320, 640, 1280, 1920). |
| 13 | `frame rate` | Kỹ thuật | `float64` | fps | Tốc độ khung hình trên giây của luồng video (ví dụ: 23.98, 25.0, 29.97, 30.0, 59.94). |
| 14 | `frame rate(est.)` | Kỹ thuật | `float64` | fps | Tốc độ khung hình ước lượng từ header video stream. |
| 15 | `views` | Tương tác | `int64` | Lượt xem | Tổng số lượt người dùng đã xem video tích lũy đến thời điểm thu thập dữ liệu. |
| 16 | `likes` | Tương tác | `int64` | Lượt thích | Tổng số lượt bấm thích (Thumbs up) từ người xem. |
| 17 | `comments` | Tương tác | `int64` | Lượt bình luận | Tổng số bình luận công khai xuất hiện dưới video. |

---

## 3. Quy tắc làm sạch ban đầu đã thực hiện (Baseline Cleaning Policy)
Tệp dữ liệu sạch ban đầu đã được xuất tại: `data/processed/cleaned_youtube_data.csv` (17,415 dòng, 17 cột, 0 null).

Các bước làm sạch chuẩn hoá được áp dụng cho cả nhóm:
1. **Xử lý thiếu (Missing Values):**
   - Cột `description`: Điền chuỗi rỗng `""` cho 1,112 bản ghi bị thiếu.
   - Cột `hashtags`: Điền chuỗi `"None"` cho 1,576 bản ghi bị thiếu.
2. **Sửa lỗi chính tả danh mục (Typo Correction):**
   - Thay thế `'Nonprofits & Activis'` thành danh mục chuẩn `'Nonprofits & Activism'` (227 bản ghi).
3. **Lọc bỏ bản ghi ngoại lệ / không hợp lệ (Invalid Filtering):**
   - Loại bỏ các dòng có `views <= 0` (171 dòng) và `bitrate <= 0` (3 dòng) để tránh lỗi chia cho 0 khi tính tỷ lệ tương tác (engagement rate) và lỗi âm vô cùng khi lấy log scale.
4. **Chuẩn hóa kiểu dữ liệu (Type Casting):**
   - Ép kiểu hai thuộc tính rời rạc `category` và `codec` sang kiểu `category` trong pandas.
5. **Lưu ý quan trọng về `height` và `width`:**
   - Trong hơn 96% bản ghi, cột `height` mang giá trị lớn hơn `width` (ví dụ: 1920x1080). Thành viên 2 và 3 khi trực quan hóa hoặc trích xuất tỉ lệ khung hình (aspect ratio) cần lưu ý điểm này.

