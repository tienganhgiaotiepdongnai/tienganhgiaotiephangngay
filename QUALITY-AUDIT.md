# Báo cáo kiểm định nội dung – bản cập nhật

## 1. Phạm vi bản cập nhật

Bản này bổ sung một **bản đồ chương trình** ngay trên trang chủ, để người học/giáo viên kiểm kê phạm vi kiến thức từ A1 đến C2. Bản đồ gồm:

| Hạng mục | Số đơn vị được liệt kê |
|---|---:|
| Nhóm chủ đề từ vựng | 40 |
| Ngữ pháp | 24 |
| Phát âm và IPA | 22 |
| Listening | 30 |
| Speaking | 30 |
| Reading | 30 |
| Writing | 30 |
| Tình huống giao tiếp thực tế | 40 |

Đây là **danh mục chương trình và mục tiêu học tập**, không phải tuyên bố rằng mọi đơn vị đã có bài giảng dài, audio người thật, bài chấm tự động hoặc rubric đánh giá hoàn chỉnh.

## 2. Ngân hàng dữ liệu hiện có

Mỗi cấp độ hiện giữ 500 bản ghi từ vựng và 500 hội thoại. Số bản ghi không đồng nghĩa số lượng từ gốc độc lập. Một phần từ/cụm từ được gắn nhãn ngữ cảnh; ví dụ và IPA tự động cần biên tập. Các số liệu này được giữ nguyên để không làm mất dữ liệu cũ, nhưng giao diện đã đổi cách gọi từ “từ vựng” sang “bản ghi từ vựng” và hiển thị cảnh báo chất lượng rõ ràng.

| Cấp độ | Bản ghi từ vựng | Từ gốc sau khi bỏ nhãn ngữ cảnh | Hội thoại |
|---|---:|---:|---:|
| A1–A2 | 500 | 150 | 500 |
| B1–B2 | 500 | 146 | 500 |
| C1–C2 | 500 | 146 | 500 |

## 3. Cải tiến trong bản này

- Bổ sung danh mục chi tiết cho 40 nhóm từ vựng, 24 mảng ngữ pháp và 22 mảng phát âm.
- Bổ sung 30 đơn vị mục tiêu cho từng kỹ năng nghe, nói, đọc, viết.
- Bổ sung 40 tình huống giao tiếp thực tế làm khung mở rộng hội thoại và đóng vai.
- Bổ sung hướng dẫn thực hành theo nhóm tình huống vào từng thẻ hội thoại: đổi vai, thay thông tin, thêm vấn đề phát sinh và tự tạo lượt lời.
- Làm rõ giới hạn của ngân hàng từ vựng/IPA trên giao diện; không tiếp thị 1.500 bản ghi như 1.500 từ gốc độc lập.
- Bổ sung kiểm định tự động cho số lượng đơn vị trong bản đồ chương trình, dữ liệu JSON, liên kết và cú pháp JavaScript.

## 4. Hạn chế chưa thể xác nhận bằng kiểm thử tự động

- Các ví dụ trong ngân hàng từ vựng vẫn còn mẫu câu tái sử dụng; không được xem là đã biên tập tự nhiên từng mục.
- Hội thoại vẫn có các đoạn lặp theo nhóm tình huống. Hướng dẫn luyện tập đã đa dạng hơn, nhưng nội dung từng lượt thoại chưa được viết lại toàn bộ.
- IPA hiện là dữ liệu tham khảo được tạo tự động, chưa được đối chiếu thủ công từng mục với Cambridge/Oxford hoặc từ điển tương đương.
- Speech Synthesis dùng giọng có sẵn trên thiết bị, không phải audio người nói thật.
- Speaking và Writing hiện chưa có hệ thống nhận diện/chấm điểm phát âm, ngữ pháp, độ trôi chảy hoặc rubric đánh giá tự động đáng tin cậy.
- Phân cấp A1–C2 mang tính tham chiếu CEFR, không phải chứng nhận hoặc bài thi CEFR chính thức.

## 5. Kiểm thử kỹ thuật

Chạy tại thư mục gốc:

```bash
python build.py
python validate_learning_data.py
node --check app.js
```

Các kiểm tra tự động xác nhận cấu trúc dữ liệu, số lượng bản ghi, số đơn vị bản đồ chương trình, liên kết nội bộ và cú pháp JavaScript. Kiểm tra tự động không thay thế vòng biên tập ngôn ngữ bởi giáo viên có chuyên môn.

## 6. Công việc biên tập ưu tiên tiếp theo

1. Thay thế các biến thể nhãn ngữ cảnh bằng từ/cụm từ độc lập có ích; đặt mục tiêu 500 headwords thật cho mỗi cấp.
2. Viết lại ví dụ song ngữ theo ngữ cảnh tự nhiên cho từng mục; bổ sung collocations, từ loại, từ đồng/trái nghĩa.
3. Đối chiếu IPA thủ công và chọn nhất quán Anh-Anh, Anh-Mỹ hoặc hiển thị cả hai biến thể.
4. Viết lại 1.500 hội thoại theo từng tình huống, đảm bảo mỗi đoạn có mục đích giao tiếp và phản hồi tự nhiên, hạn chế câu thoại lặp.
5. Bổ sung audio thu âm người thật, công cụ ghi âm nói, rubric đánh giá và phản hồi viết.
6. Kiểm thử trực tiếp trên Chrome, Firefox, Safari và thiết bị di động sau khi deploy.
