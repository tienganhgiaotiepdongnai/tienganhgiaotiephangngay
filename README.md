# Tiếng Anh Giao Tiếp Hàng Ngày — bản GitHub Pages phẳng

## Tất cả tệp nằm ngay thư mục gốc

Gói này được làm phẳng hoàn toàn: **không có thư mục con**. Mở ZIP ra sẽ thấy `index.html`, các trang `.html`, CSS, JavaScript, JSON, hình ảnh, sitemap, robots và các script Python nằm cùng một cấp.

Các URL bài học cũng được đổi sang tên tệp HTML phẳng, ví dụ:

- `tu-vung.html`
- `tu-vung-gia-dinh.html`
- `ngu-phap.html`
- `ngu-phap-cau-dieu-kien.html`
- `hoi-thoai-mua-sam.html`

Tên tệp dùng slug không dấu, mỗi trang vẫn có title, meta description, canonical, Open Graph, JSON-LD, H1, hashtags và liên kết nội bộ riêng.

## Đưa lên GitHub Pages — không cần thư mục `.github`

Vì yêu cầu không có bất kỳ thư mục con nào, gói này **không dùng GitHub Actions** (GitHub Actions bắt buộc phải có `.github/workflows/`, tức là một thư mục con). Thay vào đó, dùng tính năng GitHub Pages triển khai trực tiếp từ nhánh:

1. Tạo repository GitHub.
2. Giải nén ZIP và upload toàn bộ tệp ở bên trong trực tiếp vào root repository. `index.html` phải nằm ngay tại root.
3. Vào **Settings → Pages**.
4. Chọn **Deploy from a branch**.
5. Chọn branch `main`, folder `/(root)`, nhấn **Save**.
6. Mỗi lần commit/push tệp mới lên `main`, GitHub Pages tự động xuất bản phiên bản mới.

## Cập nhật nội dung và build lại

Khi sửa dữ liệu nguồn, chạy tại máy tính có Python 3:

```bash
python build.py
python seo_expansion.py
python validate_learning_data.py
python validate_seo.py
```

Sau đó commit/push các tệp đã sinh lên GitHub. Toàn bộ đầu ra được ghi thẳng vào root; script SEO không tạo thư mục bài học.

## Lưu ý về URL và tên miền

Các canonical và sitemap đang dùng tên miền gốc `https://tienganhgiaotiephangngay.pages.dev`. Sau khi GitHub cấp URL mới, cập nhật biến `SITE_URL` trong `seo_expansion.py` và cấu hình URL trong `site.json`, chạy build lại rồi upload. Nếu dùng GitHub Pages dạng `username.github.io/repository/`, cần đặt `SITE_URL` đúng URL có cả tên repository.

## Giới hạn nền tảng

GitHub Pages chỉ host website tĩnh. Tìm kiếm, bài tập, trò chơi và lưu tiến độ cục bộ có thể chạy trong trình duyệt; đăng nhập, CMS và đồng bộ nhiều thiết bị cần backend/database riêng.

Một số trang được để `noindex,follow` khi nội dung hiện là bản đồ chương trình/hướng dẫn khái quát, nhằm tránh đưa trang mỏng vào sitemap. Hãy bổ sung nội dung thực chất rồi mới bật index.
