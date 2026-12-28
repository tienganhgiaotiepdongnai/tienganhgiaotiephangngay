# Tiếng Anh Giao Tiếp Hàng Ngày

Build: `pip install beautifulsoup4 && python build.py` (GitHub Actions tự chạy khi đẩy lên nhánh `main`).

- **Sửa SEO:** `seo.json`. `trang` = trang thông tin và bài viết; `tabs` = các tab học; `override` = ghi đè bất kỳ trang bài học nào, ví dụ `"ngu-phap-cau-dieu-kien": {"title": "…", "desc": "…"}`.
- **Thêm bài viết:** thêm một mục vào `trang` với `"loai": "bai"` và `"cm"` là slug chuyên mục.
- **Thêm tab:** thêm vào `tabs` (`section` là id khối trong `app-index.html`).
- **Thêm bài ngữ pháp, phát âm, kỹ năng:** sửa `curriculum.py`.
- Không sửa tay các tệp `.html` sinh ra (trừ `app-index.html`, là khuôn giao diện).
- Trang gắn `noindex` là bài còn mỏng; bổ sung nội dung rồi mới cho index.
- Cloudflare Pages: Framework = None, Build command để trống, Output directory = `/`.
