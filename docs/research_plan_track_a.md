# Kế hoạch Nghiên cứu Độc lập — Track A (Q1 & Q2)

- **Học phần:** CSC17104 — Lập trình cho Khoa học Dữ liệu (FIT - HCMUS)
- **Người thực hiện:** Lê Công Anh Khoa ([@AnhKhoaaaa](https://github.com/AnhKhoaaaa))
- **Notebook thực thi:** `notebooks/01_analysis_q1_q2.ipynb`
- **Tập dữ liệu sử dụng:** `data/processed/cleaned_youtube_data.csv` (17,415 dòng, 17 cột)
- **Tài liệu tham chiếu:** Khung đánh giá đồ án HCMUS (Tiêu chí D1 đến D6)

---

## 🎯 1. Danh sách Câu hỏi Nghiên cứu (Research Questions)

### **Câu hỏi 1 (Q1)**
> **Một thể loại có số lượng video lớn nhất có thực sự đạt hiệu suất lượt xem cao nhất, hay những thể loại có ít video hơn lại sở hữu lượt xem trung bình trên mỗi video cao hơn?**

- **Ý nghĩa & Động lực:** Kiểm chứng nghịch lý quy mô xuất bản (Volume) so với hiệu suất thực tế (Performance). Trong môi trường sáng tạo nội dung YouTube, các thể loại phổ biến nhất (ví dụ: *People & Blogs*, *Entertainment*) thường có số lượng video áp đảo nhưng có thể đang rơi vào tình trạng "đất chật người đông" (bão hòa cạnh tranh), khiến lượt xem trung bình/trung vị trên mỗi video bị kéo giảm. Ngược lại, các thể loại ngách (Niche) ít video hơn có thể lại sở hữu tệp khán giả trung thành và đạt hiệu suất lượt xem trên từng video cao hơn.
- **Biến phân tích chính:** `category` (16 thể loại), `views` (lượt xem tích lũy).

---

### **Câu hỏi 2 (Q2)**
> **Mối quan hệ giữa thời lượng video và lượt xem thay đổi như thế nào giữa các thể loại YouTube, và khoảng thời lượng nào gắn liền với mức lượt xem điển hình cao hơn trong từng thể loại?**

- **Ý nghĩa & Động lực:** Thời lượng (Duration) là một trong những quyết định kỹ thuật quan trọng nhất của người sản xuất nội dung. Tuy nhiên, quy luật "ngắn hay dài tối ưu hơn" không đồng nhất trên toàn sàn mà phụ thuộc chặt chẽ vào tính chất thể loại (ví dụ: Video âm nhạc thường tối ưu ở 3–5 phút; trong khi video Gaming, Giáo dục hay Phim tài liệu có thể yêu cầu thời lượng dài hơn để thu hút lượt xem sâu). Việc tìm ra "vùng thời lượng tối ưu" (Sweet Spot) cho từng thể loại sẽ mang lại giá trị thực tiễn cao cho các nhà sáng tạo nội dung.
- **Biến phân tích chính:** `duration` (giây), `views`, `category`, `height`/`width` (độ phân giải dùng để phân tầng).

---

## 📊 2. Phương pháp & Kế hoạch Kỹ thuật chi tiết

### 2.1. Kế hoạch nghiên cứu cho Q1 (Quy mô thể loại vs. Hiệu suất lượt xem)

#### A. Chỉ số thống kê & Đo lường (D3):
1. **Chỉ số quy mô (Volume metrics):**
   - Số lượng video theo từng thể loại: $N_c$.
   - Tỷ trọng video trên toàn bộ dữ liệu: $P_{\text{video}} = \frac{N_c}{N_{\text{total}}} \times 100\%$.
2. **Chỉ số tổng hợp (Aggregate views):**
   - Tổng lượt xem của thể loại: $V_{\text{total}}(c) = \sum v_i$.
   - Tỷ trọng tổng lượt xem: $P_{\text{views}} = \frac{V_{\text{total}}(c)}{V_{\text{total}}} \times 100\%$.
   - **Chỉ số Hiệu suất Tương đối (Relative Performance Index - RPI):**
     $$\text{RPI} = \frac{P_{\text{views}}}{P_{\text{video}}}$$
     *(RPI > 1: Thể loại tạo ra tỷ trọng lượt xem vượt trội so với số lượng video phát hành; RPI < 1: Thể loại kém hiệu quả về lượt xem so với lượng nội dung sản xuất).*
3. **Chỉ số đại diện điển hình (Central tendency under heavy skew):**
   - Do dữ liệu lượt xem bị lệch phải cực đoan (Skewness cao), **Median (Trung vị)** và **IQR (Khoảng tứ phân vị)** là thước đo trung tâm đáng tin cậy nhất.
   - Tính toán bổ sung: Mean, Trimmed Mean 5%, và tỷ số $\text{Mean} / \text{Median}$ để phản ánh mức độ lệch do các video ngoại lệ (outliers) gây ra.
4. **Mức độ bất bình đẳng lượt xem nội bộ (Inequality metrics):**
   - Tính **Hệ số Gini** (Gini Coefficient) cho từng thể loại.
   - Tính tỷ lệ phần trăm lượt xem tập trung trong **Top 1%** và **Top 10%** video có view cao nhất của từng thể loại.

#### B. Thao tác biến đổi dữ liệu (D2):
- Sử dụng `pd.cut()` phân chia lượt xem thành các nhóm quy mô: `<100`, `100–1k`, `1k–10k`, `10k–100k`, `≥100k`.
- Sử dụng kết hợp `pd.melt()` và `pd.pivot_table()` để tái cấu trúc bảng chéo: Thể loại $\times$ Nhóm quy mô lượt xem (tính tỷ lệ % video rơi vào từng nhóm).

#### C. Trực quan hóa (D3):
- **Biểu đồ 1.1 (So sánh quy mô vs. Lượt xem):** Grouped Horizontal Bar Chart so sánh trực tiếp $P_{\text{video}}$ vs. $P_{\text{views}}$ cho 16 thể loại, làm nổi bật các thể loại có RPI cao/thấp.
- **Biểu đồ 1.2 (Phân phối lượt xem theo thể loại):** Boxplot / Violin plot phân phối lượt xem trên thang đo $\log_{10}(\text{views})$ được sắp xếp theo Median views từ cao xuống thấp.
- **Biểu đồ 1.3 (Mức độ tập trung & Đường cong Lorenz):** Trực quan hóa Lorenz Curve của Top thể loại có Gini cao nhất vs. thấp nhất để chứng minh mức độ "ngôi sao thâu tóm view" (winner-takes-all).

#### D. Suy diễn thống kê & Kiểm định giả thuyết (D5):
- **Giả thuyết nghiên cứu:**
  - $H_0$: Phân phối lượt xem giữa các thể loại nội dung là như nhau.
  - $H_1$: Có sự khác biệt có ý nghĩa thống kê về phân phối lượt xem giữa các thể loại.
- **Kiểm định phi tham số:** Thực hiện kiểm định **Kruskal-Wallis $H$-test** (thay vì ANOVA một chiều do vi phạm giả định chuẩn tắc).
- **Độ lớn ảnh hưởng (Effect Size):** Tính toán hệ số $\epsilon^2$ (Epsilon-squared):
  $$\epsilon^2 = \frac{H - k + 1}{n - k}$$
- **Khoảng tin cậy Bootstrap:** Ước lượng khoảng tin cậy 95% CI (1,000 resamples) cho Median views và Gini coefficient của từng thể loại để đánh giá độ ổn định.

#### E. Phân tích độ nhạy (Sensitivity Analysis - D6):
- Chạy lại toàn bộ thống kê và so sánh thứ hạng Median / RPI khi:
  1. Loại bỏ Top 1% video có lượt xem cao nhất toàn sàn (loại trừ tác động của các video siêu viral).
  2. Áp dụng ngưỡng lọc cỡ mẫu: Chỉ xét các thể loại có $N \ge 50$ video (gộp hoặc tách riêng thể loại *Shows* có 18 video kèm cảnh báo).
- Đánh giá xem kết luận chính có bị thay đổi khi đổi điều kiện hay không.

---

### 2.2. Kế hoạch nghiên cứu cho Q2 (Thời lượng vs. Lượt xem theo Thể loại)

#### A. Phân đoạn thời lượng (D3):
Chia biến `duration` (giây) thành 5 khoảng thời lượng chuẩn phản ánh hành vi xem thực tế:
- `< 1 phút` (0–60s): Short-form / Shorts.
- `1 – 3 phút` (60–180s): Very Short (video ngắn truyền thống).
- `3 – 10 phút` (180–600s): Standard / Medium (độ dài tiêu chuẩn của video YouTube).
- `10 – 30 phút` (600–1800s): Long-form (nội dung phân tích, vlog dài, video bật nhiều mid-roll ads).
- `> 30 phút` (>1800s): Extended / Stream VOD / Podcast.

#### B. Thao tác dữ liệu & Phân tầng (D2 & D4):
- **D2:** Xây dựng ma trận tổng hợp `pivot_table` với chỉ số Median Views trên hai chiều: `category` $\times$ `duration_bracket`.
- **D4 (Phân tầng hai cấp):**
  - Cấp 1: Phân tầng theo Thể loại (`category`).
  - Cấp 2: Phân tầng theo Chất lượng video: Nhóm video độ nét cao (HD: $\text{height} \ge 720p$ hoặc $\text{width} \ge 1280p$) vs. Nhóm video chuẩn thông thường (SD: $< 720p$). Điều này giúp kiểm soát yếu tố gây nhiễu (confounding factor) rằng video dài thường được đầu tư thiết bị tốt hơn.

#### C. Trực quan hóa (D3):
- **Biểu đồ 2.1 (Vùng thời lượng tối ưu):** Heatmap màu thể hiện Median Views trên ma trận `category` $\times$ `duration_bracket`, giúp nhận diện ngay "điểm ngọt" (Sweet Spot) của từng dòng nội dung.
- **Biểu đồ 2.2 (Xu hướng tương quan phi tuyến):** Scatter plot kết hợp đường làm mịn cục bộ (LOWESS curve) giữa $\log_{10}(\text{duration})$ và $\log_{10}(\text{views})$ cho các thể loại đại diện (Music, Gaming, Entertainment, People & Blogs, Science & Tech).
- **Biểu đồ 2.3 (So sánh phân tầng chất lượng):** Grouped Bar Chart so sánh Median Views giữa các khoảng thời lượng khi phân tách theo nhóm HD vs. SD.

#### D. Suy diễn thống kê (D5):
- Tính hệ số tương quan thứ hạng **Spearman $\rho$** giữa `duration` và `views` trong từng thể loại (kèm $p$-value).
- Ước lượng khoảng tin cậy Bootstrap 95% CI cho hệ số $\rho$ ở từng thể loại để xác định thể loại nào có mối quan hệ đồng biến hoặc nghịch biến rõ ràng với thời lượng.

#### E. Phân tích độ nhạy (Sensitivity Analysis - D6):
- Chạy lại phân tích sau khi loại bỏ các video cực đoan:
  1. Video cực ngắn: `< 15 giây` (thường là video test, lỗi trích xuất hoặc clip vô nghĩa).
  2. Video cực dài: `> 1 giờ` (chiếm tỷ lệ rất nhỏ nhưng có thể làm méo mó tương quan).
- Kiểm tra tính bền vững của các hệ số Spearman và khoảng thời lượng đạt median view cao nhất.

---

## 🛠️ 3. Lộ trình triển khai cụ thể (Execution Roadmap)

```text
Giai đoạn 1: Chuẩn bị & Hàm bổ trợ
├── Tải cleaned_youtube_data.csv
└── Viết module tính toán: bootstrap_ci(), calculate_gini(), rpi_index()
         │
         ▼
Giai đoạn 2: Triển khai Câu hỏi Q1
├── D2: Pivot table & Melt phân phối quy mô
├── D3: Vẽ 3 biểu đồ (RPI bar, Boxplot log-view, Lorenz/Gini)
├── D5: Kruskal-Wallis test, Epsilon-squared, Bootstrap CI
└── D6: Phân tích độ nhạy (bỏ Top 1% view, lọc N >= 50)
         │
         ▼
Giai đoạn 3: Triển khai Câu hỏi Q2
├── D3: Binning thời lượng thành 5 khoảng chuẩn
├── D2 & D4: Pivot table phân tầng theo Category & Resolution (HD/SD)
├── D3: Vẽ 3 biểu đồ (Heatmap sweet-spot, LOWESS scatter, Stratified bar)
├── D5: Spearman rho correlation + Bootstrap CI
└── D6: Phân tích độ nhạy (bỏ video <15s và >1h)
         │
         ▼
Giai đoạn 4: Tổng hợp Nhận định & Kết luận
├── Trả lời dứt khoát Q1 (Nghịch lý quy mô vs. Hiệu suất)
├── Trả lời dứt khoát Q2 (Vùng thời lượng tối ưu theo thể loại)
└── Đưa ra các khuyến nghị thực tế (Actionable Business Takeaways)
         │
         ▼
Giai đoạn 5: Kiểm thử chất lượng (Quality Assurance)
├── Chạy pytest --nbmake kiểm thử toàn bộ notebook
├── Kiểm tra linting bằng ruff
└── Tạo Pull Request vào develop
```

---

## 📌 4. Tiêu chí Nghiệm thu (Acceptance Criteria)

- [ ] **Mã nguồn sạch & Tái lập:** Toàn bộ code chạy mượt mà từ đầu đến cuối không phát sinh warning/error; tuân thủ PEP8.
- [ ] **Đầy đủ tiêu chuẩn D1–D6:** Đáp ứng toàn diện các tiêu chí đánh giá khắt khe của học phần CSC17104.
- [ ] **Đồ họa trực quan:** Mọi biểu đồ đều có tiêu đề rõ ràng, nhãn trục kèm đơn vị, bảng màu đồng bộ và chú thích đầy đủ.
- [ ] **Kết luận dứt khoát:** Không dừng lại ở việc mô tả số liệu, mà phải rút ra kết luận logic, sâu sắc và có ý nghĩa ứng dụng thực tế.
