# SEO và kiến trúc nhiều trang trên GitHub Pages

## URL và nội dung

`seo_expansion.py` tạo URL thư mục riêng cho từng chủ đề/bài học:

- `/tu-vung/<chu-de>/`
- `/ngu-phap/<chu-diem>/`
- `/phat-am/<don-vi>/`
- `/nghe/<don-vi>/`, `/noi/<don-vi>/`, `/doc/<don-vi>/`, `/viet/<don-vi>/`
- `/tinh-huong/<tinh-huong>/`
- `/hoi-thoai/<chu-de>/`
- Trang danh mục tương ứng và `/kham-pha/`.

Mỗi trang có title, meta description, canonical, Open Graph, Twitter Card, H1, JSON-LD, breadcrumbs, liên kết nội bộ và hashtag hiển thị. Slug được tạo từ tiếng Việt không dấu. Các trang HTML được dựng sẵn để công cụ tìm kiếm đọc nội dung mà không cần chạy JavaScript.

## Triển khai GitHub Pages

Workflow `.github/workflows/pages.yml` chạy khi push lên `main`. GitHub Actions lấy URL triển khai từ `actions/configure-pages`, chạy build và kiểm tra, sau đó tạo artifact `_site/`.

`prepare_github_pages.py` tự thêm base path vào liên kết nội bộ, canonical URL, sitemap và robots khi repository có URL dạng `https://username.github.io/repository/`. Nếu dùng domain gốc hoặc custom domain, đường dẫn vẫn hoạt động ở root.

## Chỉ mục Google

Không phải URL nào cũng nên đưa vào sitemap ngay lập tức. Những trang kỹ năng hiện là đơn vị chương trình/đề cương, chưa có đủ học liệu riêng, nên đang dùng `noindex,follow`. Các chủ đề từ vựng hoặc tình huống chưa có dữ liệu ví dụ/hội thoại tương ứng cũng được giữ `noindex,follow`. Khi biên tập xong bài học thực chất, đổi `indexable=True` tại lời gọi `add_page` tương ứng trong `seo_expansion.py`, build lại, rồi URL sẽ được đưa vào sitemap.

Hashtag dùng cho phân loại và chia sẻ; không có cam kết rằng hashtag sẽ tăng thứ hạng Google. Tránh tạo hàng loạt trang mỏng chỉ để nhắm từ khóa. Mỗi trang nên có giải thích riêng, ví dụ tự nhiên, bài tập, đáp án và liên kết đến nội dung liên quan trước khi yêu cầu Google index.

## Giới hạn GitHub Pages

GitHub Pages là hosting tĩnh. Tìm kiếm được thực hiện phía trình duyệt dựa trên `_data/seo-content.json`; các hoạt động học và tiến độ localStorage cũng chạy trên trình duyệt. GitHub Pages không thực thi thư mục Functions, API server, backend, CMS, đăng nhập hoặc database. Nếu cần các chức năng này, phải kết nối một backend riêng.

## Kiểm tra sau triển khai

1. Mở URL GitHub Pages `/sitemap.xml` và `/robots.txt`.
2. Mở một URL chi tiết, xem nguồn HTML để xác nhận title, description, canonical và H1.
3. Thử tìm kiếm trong `/kham-pha/` và các hoạt động học trên trang chủ.
4. Trong Google Search Console, xác minh domain/URL prefix và gửi sitemap URL của bản GitHub Pages đang chạy. Việc có URL trong sitemap không bảo đảm Google sẽ lập chỉ mục hoặc xếp hạng.
5. Dùng URL Inspection cho các trang quan trọng; không yêu cầu index hàng loạt trang chưa hoàn thiện.
