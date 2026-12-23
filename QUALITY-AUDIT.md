# Báo cáo kiểm định nội dung và hoạt động học

## 1. Số lượng được kiểm tra

| Cấp độ | Bản ghi từ vựng | Từ gốc khác nhau* | Biến thể nhãn ngữ cảnh | Hội thoại | Dòng thoại khác nhau |
|---|---:|---:|---:|---:|---:|
| Sơ cấp (A1–A2) | 500 | 150 | 350 | 500 | 336 |
| Trung cấp (B1–B2) | 500 | 146 | 354 | 500 | 191 |
| Cao cấp (C1–C2) | 500 | 146 | 354 | 500 | 130 |

\* Từ gốc được tính sau khi bỏ các hậu tố được tạo tự động như “in everyday conversation”, “at work”, “at home”. Vì vậy **500 bản ghi không đồng nghĩa 500 từ/cụm từ độc lập**. Đây là hạn chế có sẵn của ngân hàng nội dung và cần được biên tập mở rộng.

## 2. Sáu hoạt động tương tác

Mỗi cấp độ có 6 chế độ, mỗi chế độ duyệt 500 bản ghi hiện có: 

1. Flashcards – lật thẻ, xem nghĩa, IPA, ví dụ và nghe phát âm.
2. Nghe và chọn nghĩa – nghe bằng giọng đọc trình duyệt rồi chọn nghĩa.
3. Đoán từ bí mật – nhập từ theo nghĩa và số chữ cái.
4. Điền chữ còn thiếu – khôi phục chính tả của từ.
5. Điền từ vào chỗ trống – hoàn thành từ bị ẩn trong câu ví dụ.
6. Trắc nghiệm nhanh – chọn nghĩa trong bốn lựa chọn.

Tổng cộng: **3.000 bản ghi hoạt động/cấp độ; 9.000 bản ghi hoạt động trên ba cấp độ**. Các hoạt động được tạo tại trình duyệt, không cần backend hay API trả phí. Một số từ gốc được luyện lặp lại do cấu trúc dữ liệu ban đầu có các biến thể nhãn ngữ cảnh.

## 3. Phát âm và chuẩn tham chiếu

- Phiên âm IPA được tái tạo bằng giọng `en-us` của eSpeak. Đây là phiên âm tham khảo do máy tạo, **chưa được đối chiếu thủ công với từ điển IPA chuẩn**.
- Phân cấp A1–A2, B1–B2, C1–C2 tham chiếu CEFR. Website không phải bài thi CEFR chính thức và không được tổ chức nào chứng nhận.
- Cách thiết kế hoạt động tham khảo CEFR, British Council LearnEnglish và Cambridge English; không sao chép nguyên bài tập có bản quyền.

## 4. Các vấn đề chất lượng đã phát hiện

| Cấp độ | Ví dụ theo khuôn mẫu | Lượt dòng thoại bị lặp |
|---|---:|---:|
| Sơ cấp | 150 | 2.664 |
| Trung cấp | 146 | 2.809 |
| Cao cấp | 146 | 2.870 |

Đã sửa một số lỗi văn bản xác định được như lặp “the the” và chia sai “I have 1 years”. Tuy nhiên, mức lặp hội thoại và ví dụ khuôn mẫu cho thấy cần có vòng biên tập bởi giáo viên/biên tập viên tiếng Anh, ưu tiên người bản ngữ hoặc người có năng lực tương đương, trước khi công bố là học liệu đạt chuẩn quốc tế.

## 5. Kiểm tra kỹ thuật đã chạy

- `python build.py` – đạt.
- `python validate_learning_data.py` – đạt các kiểm tra cấu trúc, số lượng bản ghi, trường dữ liệu, liên kết nội bộ, cấu trúc hội thoại và các lỗi văn bản đã biết; đồng thời in cảnh báo về số từ gốc.
- `node --check app.js` – đạt.
- Máy chủ tĩnh trả HTTP 200 cho trang chủ và `app.js`.
- Đã kiểm tra ZIP không lỗi cấu trúc.

Kiểm thử tương tác bằng trình duyệt tự động không thực hiện được trong môi trường đóng gói này. Cần kiểm tra thêm sau khi triển khai lên GitHub Pages trên Chrome, Firefox, Safari và điện thoại thực tế.

## 6. Việc cần làm để đạt chất lượng biên tập cao

1. Mở rộng mỗi cấp thành 500 từ/cụm từ gốc thực sự khác nhau.
2. Viết lại ví dụ theo ngữ cảnh tự nhiên cho từng mục, kèm bản dịch chính xác.
3. Đối chiếu IPA với Cambridge/Oxford hoặc từ điển uy tín và xác định rõ Anh-Anh/Anh-Mỹ.
4. Biên tập lại 1.500 hội thoại để giảm lặp, kiểm tra tính tự nhiên, mục tiêu giao tiếp và độ khó CEFR.
5. Thêm bài nghe có bản thu âm người nói thật và bài nói có rubric chấm theo tiêu chí rõ ràng nếu muốn đánh giá đầy đủ bốn kỹ năng.
