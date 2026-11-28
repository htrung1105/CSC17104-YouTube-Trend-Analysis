# Ôn bảo vệ CSC17104

## Trình bày trong 15 phút

| Phút | Người trình bày | Nội dung |
| --- | --- | --- |
| 0–2 | Khoa | Mục tiêu, nguồn Kaggle, 17.589 video thô và 17.415 video sạch |
| 2–6 | Khoa | Q1 tập trung lượt xem, Q2 thời lượng và cỡ mẫu theo thể loại |
| 6–10 | Trung | Q3 HD/SD và cỡ tác động, Q4 kiểm tra độ nhạy với số 0 |
| 10–14 | Long | Q5 dự báo log10 lượt xem, Q6 nhận diện video đạt ngưỡng |
| 14–15 | Cả nhóm | Phát hiện bất ngờ, giới hạn và dữ liệu cần thu thêm |

## Hỏi đáp trong 10 phút

1. **Vì sao dùng trung vị cùng với RPI?** RPI là tỷ trọng views chia tỷ trọng video. Giá trị này cũng bằng trung bình views của thể loại chia trung bình toàn mẫu. Một video chiếm khoảng 96% views của Education, nên cần trung vị để thấy mức điển hình. Mở bảng Q1 trong notebook 02a.
2. **Mốc đúng 60 giây nằm ở đâu? Trung vị cao có nghĩa là nên tối ưu vào dải đó không?** Dải 1–3 phút chứa 60 giây và loại 180 giây. Đọc số video cùng trung vị. Thiếu tuổi video và thông tin kênh nên chưa xác định được thời lượng tối ưu. Mở bảng cỡ mẫu Q2.
3. **Vì sao p nhỏ nhưng kết luận về HD vẫn dè dặt?** Mann–Whitney U đo bằng chứng khác biệt thứ hạng. Cliff’s delta 0,037 diễn tả cỡ chênh giữa các cặp HD/SD. Bootstrap CI trong hình đo chênh trung vị log10. Phân tầng theo thể loại và thời lượng được thực hiện riêng.
4. **Vì sao bỏ số 0 ở Q4?** Số 0 có thể phản ánh video không có tương tác hoặc tính năng bị tắt. Nhóm báo cả hai kịch bản. Nhóm 0 hashtag đi từ trung vị 1,209% trong tập like dương xuống 0% khi giữ số 0. Các tỷ lệ đều tính trên lượt xem và có thể đổi khi điều kiện chọn mẫu đổi.
5. **Pipeline chặn rò rỉ như thế nào?** Video được chia theo manifest. Views tạo nhãn, còn likes/comments và ID nằm ngoài X. Mỗi fold chỉ fit TF-IDF, SVD, scaler và mô hình trên phần fit. Q6 cũng lấy P75 từ phần fit của chính fold. Sau khi khóa cấu hình, dùng P75 toàn Train làm ngưỡng đánh giá Test.
6. **AP, recall và permutation importance nói gì cho người dùng?** AP đo thứ hạng lớp dương qua nhiều ngưỡng. Recall ở nhãn dự đoán hiện hành cho biết còn bỏ sót nhiều video đạt ngưỡng. Xáo trộn một cột rồi chấm lại đo mức mô hình phụ thuộc cột đó, và các đặc trưng tương quan cần được đọc cùng nhau.
7. **Đây có phải dự báo cho video ở ngày đăng hay kênh mới?** Test đánh giá video giữ riêng trong cùng snapshot. Nguồn thiếu ngày đăng, mã kênh, thời gian đo và lịch sử thay đổi metadata. Muốn đánh giá theo kênh hoặc tương lai cần các trường này và phép chia phù hợp.

Khi diễn tập, đổi người trả lời ở mỗi câu. Mỗi câu trả lời dùng một số từ notebook và một giới hạn thiết kế.
