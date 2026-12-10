# ladotravel.com

Mã nguồn web tĩnh LaDo Travel (Việt / Anh / Hàn).

- Thư mục `site/` là toàn bộ web, đưa thẳng lên Cloudflare Pages (không cần build).
- Cloudflare Pages: Build command để trống, Build output directory = `site`.
- Mỗi lần thêm bài: thêm thư mục `site/blog/<ten-bai>/index.html`, cập nhật `site/sitemap.xml` và link trên trang chủ, rồi push lên `main`.
- Giữ nguyên `site/_redirects` (chuyển hướng đường dẫn cũ) và `site/404.html` mỗi lần sửa web.
