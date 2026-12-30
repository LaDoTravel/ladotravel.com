# Công cụ cho ladotravel.com

## Viết bài (tools/builder.py)
- `build(slug, date, title, h1, desc, lede, toc, body_html, faq, readmore, sources, about)` tạo `site/blog/<slug>/index.html` theo khuôn bài Thung Lũng Vàng (giữ head, menu, footer, JSON-LD).
- `publish(slug, date, h1, card_text, link_from=[...], plan_old=..., plan_new=...)` thêm thẻ trang chủ (trước thẻ Mộng Đào Nguyên), sitemap, link "Đọc thêm" từ bài khác, cập nhật kế hoạch.
- `check_links()` trả về danh sách link nội bộ hỏng (phải rỗng trước khi push).
- Ví dụ cụ thể: các file tools/gen_*.py (mỗi file là một bài). Sửa ROOT trong builder.py nếu clone ở chỗ khác.
- Kế hoạch bài thiên nhiên: ke-hoach/thien-nhien-da-lat.md (đánh dấu [x] khi xong, [-] khi gác lại).

## Video Shorts (tools/video)
- `video_template.py`: Short dọc 1080x1920, 30 fps, ~28 giây, 6 cảnh (tiêu đề, 4 ý 1/4–4/4, bài đầy đủ). Sửa danh sách SC rồi chạy `python3 video_template.py 2` để xem thử khung, chạy không tham số để dựng; ghép bằng ffmpeg concat + `pad.wav` (nhạc nền tự tạo, không bản quyền).
- Cần `pip install --break-system-packages cairocffi`. Font DejaVu Sans (có dấu tiếng Việt).
- Đổi tên file đầu ra (s{i}.mp4, list.txt, p{i}.png) cho mỗi video để khỏi ghi đè.
- Video đã đăng lưu ở site/media/. Đăng YouTube Studio (kênh LaDo Travel) và TikTok Studio (@ladotravel) bằng Chrome trên máy anh Tuấn; file < 3,8 MB để tải lên qua công cụ file_upload.

## Giao diện (12/12/2026)
- `tools/build_hub.py`: tạo trang `/blog/` (Tất cả bài viết: tìm kiếm + lọc chủ đề/khu vực), `site/search.json`, xếp bài mới lên đầu mục #blog trang chủ. `builder.publish()` tự gọi.
- `tools/ui_home.py`: ô tìm kiếm + chủ đề nhanh + ô thời tiết Đà Lạt (Open-Meteo, gọi từ trình duyệt) ở hero; trang chủ chỉ hiện 12 bài + nút "Xem tất cả"; nav tiếng Việt có "Tất cả bài" và "Tìm bài". Chạy lại an toàn.
- `tools/build_weather.py`: trang /thoi-tiet-da-lat/ (hiện tại, 24 giờ, 14 ngày – Open-Meteo, gọi từ trình duyệt) + nút "Xem 24 giờ & 14 ngày tới" trong khung thời tiết trang chủ.
- Trang chủ: tự cuộn chậm (40px/giây) sau 15 giây không thao tác; dừng khi khách cuộn/chạm/bấm/gõ hoặc bấm nút "Dừng tự cuộn"; mỗi phiên chạy 1 lần; tắt khi máy bật giảm chuyển động. Đoạn mã: tools/autoscroll_snippet.html
- `tools/ui_regions.py` (đã chạy 12/12): gộp Điểm đến / Ăn gì / Lịch trình / Mùa đẹp / Đi lại vào khung "5 vùng" dạng tab; link #diem-den, #am-thuc… tự mở đúng tab.

## Thẻ SEO (tools/seo_tags.py)
Tự chạy cuối ui_ux.run(): ảnh chia sẻ og.png riêng cho từng bài (vẽ từ og:title), meta description cắt ≤158 ký tự (bản đầy đủ giữ ở og:description), tiêu đề >65 ký tự bỏ đuôi " | LaDo", thêm article:published_time/modified_time. Không cần làm tay.

- Nút "📍 Chỉ đường Google Maps": thêm slug + tên tìm vào MAPQ trong tools/seo_tags.py (bài mới có link Google Maps trong bài thì không cần).

- Khung "📞 Liên hệ trực tiếp" (hotline, website chính thức từ Google Maps): thêm vào CONTACT trong tools/seo_tags.py; chỉ ghi website chính thức (không ghi link bán vé, Shopee).

- Lưu ý (20/12/2026): KHÔNG chạy lại tools/gen_thuedo.py (bài trụ đã có bản en/ko – chạy lại sẽ mất thẻ hreflang en/ko và đổi ngày). Muốn thêm link bài con vào bài trụ thì sửa thẳng site/blog/thue-do-chup-anh-da-lat/index.html (và cả gen_thuedo.py cho đồng bộ). Sau khi chạy lại gen_dichvu_hub.py thì chạy python3 tools/ui_ux.py.

## Link nội bộ (từ 30/12/2026)
Trên web, link nội bộ KHÔNG có đuôi index.html: `href="../abc/"`. `tools/links.py` tự lo: công cụ nào chạy cũng tạm đổi về dạng cũ rồi làm sạch khi thoát.
Sửa HTML bằng tay thì viết dạng sạch; tìm chuỗi trong tệp HTML cũng phải tìm dạng sạch. Trước khi commit chạy `python3 tools/links.py`.
