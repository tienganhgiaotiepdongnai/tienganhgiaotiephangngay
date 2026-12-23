# Website Tiếng Anh Giao Tiếp Hàng Ngày
- Sửa SEO, nội dung, số điện thoại: `site.json` (tệp duy nhất). Không sửa trực tiếp các tệp .html.
- Thêm tab: thêm một mục vào `trang`, có `menu`. Thêm bài: thêm mục có `"loai":"bai"`, không có `menu`.
- Mỗi mục cần slug, h1, title (tối đa 60), desc (120–158), kw, tags, body.
- Chạy thử: `python build.py`
- Chuyên mục: `"loai":"chuyenmuc"`; bài viết trỏ tới bằng `"cm":"slug-chuyên-mục"`.
- Khóa học: `"loai":"khoahoc"`, đủ các trường như một trang, không có `menu`. Chỉ ghi thông tin thật.
- FAQ: thêm `"faq":[["câu hỏi","trả lời"]]` vào trang.
- Link #neo cũ: `"neo_cu":{"#ten-neo":"/slug"}` (chuyển bằng JS, không phải 301).
