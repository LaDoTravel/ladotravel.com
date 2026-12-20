import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'chup-anh-ngoai-canh-da-lat'; DATE = '2026-12-20'
H1 = 'Chụp ảnh ngoại cảnh Đà Lạt 2026 – giá gói chụp, thuê thợ chụp ảnh, điểm chụp đẹp, giờ đẹp và danh sách studio'
TITLE = 'Chụp ảnh ngoại cảnh Đà Lạt 2026: giá gói, thợ chụp, điểm đẹp | LaDo'
DESC = ('Chụp ảnh ngoại cảnh Đà Lạt 2026: gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, '
        'bình minh khoảng 2,5 triệu; gói gồm gì, chưa gồm gì, chọn thợ chụp, điểm chụp, giờ đẹp và danh sách studio kèm số điện thoại.')
LEDE = ('<strong>Chụp ảnh ngoại cảnh Đà Lạt</strong> là thuê thợ chụp (thường kèm trang điểm, làm tóc, có nơi kèm đồ) đưa bạn đến đồi thông, hồ, đồi cỏ, vườn hoa để có bộ ảnh du lịch đẹp. '
        'Theo bảng giá công khai của một số studio (xem 12/2026), gói chụp <strong>1 người</strong> khoảng <strong>960.000–1.700.000 đồng</strong>, '
        '<strong>cặp đôi</strong> khoảng <strong>1.200.000–1.800.000 đồng</strong>, chụp <strong>nhóm</strong> khoảng <strong>360.000–800.000 đồng/người</strong>; '
        'gói bình minh, cả ngày hoặc ảnh cưới cao hơn nhiều. Bài này giúp bạn hiểu gói chụp gồm gì, chi phí phát sinh, cách chọn thợ chụp ảnh Đà Lạt, điểm và giờ chụp đẹp, kèm danh sách studio để liên hệ trực tiếp.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá chụp ảnh ngoại cảnh Đà Lạt 2026'),('t3','Gói chụp thường gồm gì, chưa gồm gì'),('t4','Chọn thợ chụp ảnh Đà Lạt thế nào'),
       ('t5','Điểm chụp ngoại cảnh đẹp và giờ đẹp'),('t6','Một buổi chụp diễn ra thế nào'),('t7','Muốn tiết kiệm: tự chụp'),('t8','Danh sách studio, thợ chụp ảnh ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=ch%E1%BB%A5p+%E1%BA%A3nh+ngo%E1%BA%A1i+c%E1%BA%A3nh+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# Đơn vị: (tên, mô tả, địa chỉ, điện thoại, nguồn)
STUDIO = [
    ('GreenEco Đà Lạt – gói chụp ảnh', 'Gói 1 người, cặp đôi, gia đình, nhóm, Mông Cổ, chụp đêm; ảnh gốc giao trong ngày', '9A Triệu Việt Vương, phường Xuân Hương – Đà Lạt', '+84 86 652 2772', 'Bảng giá trên trang của đơn vị (cập nhật 7/2026)'),
    ('Ngoại Cảnh Đà Lạt', 'Chủ yếu ảnh cưới ngoại cảnh; có gói cặp đôi, gia đình', '114 Bùi Thị Xuân – Đà Lạt', '+84 98 227 4493', 'Bảng giá trên trang của đơn vị'),
    ('Tiệm Pampam – Cho thuê đồ và chụp hình ngoại cảnh', 'Thuê đồ kèm chụp ảnh ngoại cảnh', '1/1A Trần Quý Cáp – Đà Lạt', '', 'Google Maps: 4,9★ (276 đánh giá, xem 12/2026)'),
]


def studio_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name.split(' – ')[0] + ' ' + addr).replace(' ', '+'), quote=True)
        if ph:
            contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        else:
            contact = '<a href="%s" rel="noopener nofollow" target="_blank">xem trên Maps</a>' % maps
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-do-chup-anh-da-lat/index.html">Thuê đồ chụp ảnh Đà Lạt – váy, áo dài, Việt phục, phụ kiện</a>. Xem thêm: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a> để tự đi điểm chụp. 📞 Cần liên hệ ngay? Xem <a href="#t8">danh sách studio</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Gói 1 người</td><td>Khoảng 960.000–1.700.000 đ (1–2 điểm chụp, thường kèm trang điểm, làm tóc, khoảng 20 ảnh chỉnh)</td></tr>
<tr><td>Cặp đôi</td><td>Khoảng 1.200.000–1.800.000 đ</td></tr>
<tr><td>Nhóm bạn, gia đình</td><td>Khoảng 360.000–800.000 đ/người tùy gói</td></tr>
<tr><td>Bình minh, hoàng hôn</td><td>Có nơi khoảng 2.500.000 đ/gói</td></tr>
<tr><td>Cả ngày (nhiều điểm, nhiều bộ đồ)</td><td>Khoảng 3.000.000–3.500.000 đ</td></tr>
<tr><td>Ảnh cưới ngoại cảnh</td><td>Khoảng 10,9–25,9 triệu đ/gói (xem <a href="../chup-anh-cuoi-da-lat/index.html">chụp ảnh cưới Đà Lạt</a>)</td></tr>
<tr><td>Thường chưa gồm</td><td>Vé vào cổng điểm chụp, xe đi lại, đồ thuê thêm (có nơi 200.000 đ/bộ), thêm điểm chụp, chỉnh thêm ảnh</td></tr>
<tr><td>Giờ đẹp</td><td>Khoảng 6:00–9:00 sáng và 15:00–17:00 chiều; mùa khô tháng 11 – tháng 4 ít mưa</td></tr>
<tr><td>Tìm studio gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “chụp ảnh ngoại cảnh Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ bảng giá công khai của các studio và trang du lịch (ghi ở Nguồn tham khảo), xem tháng 12/2026. Mỗi nơi tính khác nhau, hỏi lại giá và những gì có trong gói trước khi đặt cọc. LaDo không bán dịch vụ chụp ảnh và không nhận hoa hồng.</p>

<h2 id="t2">Giá chụp ảnh ngoại cảnh Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá</th><th>Có trong gói (theo trang đơn vị)</th></tr></thead><tbody>
<tr><td>1 người – GreenEco Đà Lạt</td><td>960.000 đ</td><td>1 điểm chụp tự chọn, trang điểm và làm tóc tại chỗ, đạo cụ; 200–400 ảnh gốc giao trong ngày, 20 ảnh chỉnh (2–5 ngày); thêm điểm +500.000 đ</td></tr>
<tr><td>Cặp đôi – GreenEco Đà Lạt</td><td>1.200.000 đ</td><td>Như trên; thêm điểm +500.000 đ</td></tr>
<tr><td>Chụp đêm, cặp đôi đồ Mông Cổ – GreenEco Đà Lạt</td><td>1.400.000 đ</td><td>1 điểm chụp; đồ Mông Cổ chụp ở khu Mông Cổ hoặc điểm tự chọn</td></tr>
<tr><td>Gia đình – GreenEco Đà Lạt</td><td>480.000 đ/người</td><td>500–1.000 ảnh gốc; trang điểm 300.000 đ/người, đồ 200.000 đ/bộ tính riêng</td></tr>
<tr><td>Nhóm – GreenEco Đà Lạt</td><td>360.000–480.000 đ/người</td><td>2 thợ chụp, 500–1.000 ảnh gốc; trang điểm, đồ tính riêng</td></tr>
<tr><td>Ngoại cảnh 1 người – TopHomestay (thợ Hoàng Xù)</td><td>1.700.000 đ</td><td>Trang điểm, làm tóc trong trung tâm, 20 ảnh chỉnh, toàn bộ file gốc chỉnh màu, 2 bộ đồ khách tự mang, 2 điểm, nửa ngày</td></tr>
<tr><td>Cặp đôi / gia đình – TopHomestay</td><td>1.800.000 / 1.900.000 đ</td><td>Gia đình: 20 ảnh chỉnh, 1 điểm, nửa ngày</td></tr>
<tr><td>Nhóm – TopHomestay</td><td>800.000 đ/người</td><td>10 ảnh chỉnh/người, 2 bộ đồ, 2 điểm, nửa ngày</td></tr>
<tr><td>Bình minh / hoàng hôn – TopHomestay</td><td>2.500.000 đ</td><td>Bình minh: 25 ảnh chỉnh, 1 bộ đồ, 1 điểm</td></tr>
<tr><td>Check-in cả ngày – TopHomestay</td><td>3.500.000 đ</td><td>50 ảnh chỉnh, 5 bộ đồ, 5 điểm, 7:00–17:00; thêm điểm 600.000 đ</td></tr>
<tr><td>Gói cơ bản / cả ngày (studios.vn, 6/2025)</td><td>Từ 1.500.000 / từ 3.000.000 đ</td><td>Cơ bản: 2–3 giờ, 10–15 ảnh chỉnh; cả ngày: có trang điểm, stylist, 2–3 điểm</td></tr>
<tr><td>Tour chụp ảnh bình minh hồ và rừng thông cho khách nước ngoài (GetYourGuide)</td><td>Từ 48 USD/người</td><td>Khoảng 3 giờ, đón tại khách sạn, đi bộ rừng thông, ngắm bình minh trên hồ, cà phê sáng, ảnh gửi qua email</td></tr>
</tbody></table></div>
<p>Trang TopHomestay không ghi ngày cập nhật bảng giá (đánh giá mới nhất trên trang từ 2022), nên xem như mức tham khảo và hỏi lại. Nhìn chung, <strong>thợ chụp ảnh Đà Lạt giá rẻ</strong> thường là gói 1 điểm, ít ảnh chỉnh, khách tự lo đồ và xe; gói đắt hơn thêm điểm chụp, bộ đồ, ảnh chỉnh và giờ bình minh.</p>

<h2 id="t3">Gói chụp thường gồm gì, chưa gồm gì</h2>
<ul><li><strong>Thường có:</strong> thợ chụp, trang điểm – làm tóc (nhiều gói miễn phí trong trung tâm), một số đạo cụ, file ảnh gốc, một số ảnh chỉnh sửa kỹ (khoảng 10–50 ảnh tùy gói).</li>
<li><strong>Thường tính thêm:</strong> vé vào cổng khu du lịch, vườn hoa, quán cà phê; xe đi lại giữa các điểm; thuê đồ (ví dụ 200.000 đ/bộ ở GreenEco); thêm điểm chụp (500.000–700.000 đ); chỉnh thêm ảnh (ví dụ 20.000 đ/ảnh hoặc 400.000 đ/10 ảnh); quay flycam (400.000–1.000.000 đ ở GreenEco); trang điểm khi ở xa trung tâm.</li>
<li><strong>Thời gian trả ảnh:</strong> ảnh gốc có nơi giao ngay trong ngày, ảnh chỉnh thường vài ngày.</li></ul>
<p>Muốn tự chọn đồ đẹp hơn đồ có sẵn của studio, xem <a href="../thue-do-chup-anh-da-lat/index.html">danh sách 14 tiệm thuê đồ chụp ảnh Đà Lạt</a> và gợi ý đồ theo từng điểm chụp.</p>

<h2 id="t4">Chọn thợ chụp ảnh Đà Lạt thế nào</h2>
<ol><li><strong>Xem album thật</strong> trên Facebook, Instagram, TikTok của thợ – nhất là ảnh chụp người thường (không phải mẫu), cùng điểm và cùng giờ bạn định chụp.</li>
<li><strong>Đọc đánh giá trên Google Maps</strong>, ưu tiên đánh giá gần đây, có ảnh của khách.</li>
<li><strong>Hỏi rõ bằng tin nhắn:</strong> số ảnh chỉnh, có giao toàn bộ file gốc không, bao lâu trả ảnh, mấy điểm, mấy bộ đồ, ai lo xe, giá đã gồm vé vào cổng chưa.</li>
<li><strong>Đặt cọc có biên nhận</strong> (tin nhắn Zalo, chuyển khoản ghi nội dung) và hỏi chính sách khi trời mưa: dời lịch hay hoàn cọc.</li>
<li><strong>Đặt trước</strong> vài ngày; dịp Tết, mùa <a href="../mai-anh-dao-da-lat/index.html">mai anh đào</a>, cuối tuần nên đặt sớm hơn.</li></ol>

<h2 id="t5">Điểm chụp ngoại cảnh đẹp và giờ đẹp</h2>
<div class="tblwrap"><table><thead><tr><th>Điểm chụp</th><th>Hợp với</th><th>Giờ đẹp</th></tr></thead><tbody>
<tr><td><a href="../doi-thien-phuc-duc-da-lat/index.html">Đồi Thiên Phúc Đức</a>, <a href="../doi-da-phu-da-lat/index.html">đồi Đa Phú</a>, <a href="../san-may-da-lat/index.html">đồi săn mây</a></td><td>Ảnh mây, bình minh</td><td>Rất sớm, khoảng 5:00–7:00</td></tr>
<tr><td><a href="../ho-tuyen-lam-da-lat/index.html">Hồ Tuyền Lâm</a>, rừng thông</td><td>Váy maxi, đồ boho, ảnh thuyền, sương sớm</td><td>Sáng sớm hoặc chiều</td></tr>
<tr><td><a href="../doi-co-hong-da-lat/index.html">Đồi cỏ hồng</a></td><td>Ảnh đồi cỏ (mùa cỏ hồng khoảng tháng 10–12)</td><td>Sáng hoặc chiều nắng xiên</td></tr>
<tr><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a></td><td>Ảnh đồi chè, sương</td><td>Sáng sớm</td></tr>
<tr><td><a href="../ga-da-lat/index.html">Ga Đà Lạt</a>, <a href="../dinh-bao-dai-da-lat/index.html">Dinh Bảo Đại</a>, biệt thự cổ</td><td>Áo dài, đồ vintage</td><td>Sáng hoặc chiều (theo giờ mở cửa)</td></tr>
<tr><td><a href="../ho-xuan-huong-da-lat/index.html">Hồ Xuân Hương</a>, các con dốc trung tâm</td><td>Ảnh phố, hoàng hôn</td><td>Chiều muộn</td></tr>
<tr><td><a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest</a>, <a href="../vuon-hoa-thanh-pho-da-lat/index.html">vườn hoa thành phố</a>, <a href="../vuon-cam-tu-cau-trai-mat-da-lat/index.html">vườn cẩm tú cầu</a></td><td>Ảnh hoa</td><td>Sáng</td></tr>
</tbody></table></div>
<p>Nhiều khu du lịch, vườn hoa, quán cà phê thu vé vào cổng, có nơi thu thêm phí khi chụp chuyên nghiệp hoặc chụp ảnh cưới – hỏi thợ chụp hoặc nơi chụp trước. Không giẫm lên luống hoa, đồi chè; không vào khu có biển cấm, rào chắn để lấy góc ảnh.</p>

<h2 id="t6">Một buổi chụp diễn ra thế nào</h2>
<ol><li><strong>Hẹn trước 1–2 ngày:</strong> chốt điểm, giờ, số bộ đồ; gửi ảnh mẫu (concept) bạn thích.</li>
<li><strong>Trang điểm, làm tóc</strong> khoảng 45–60 phút trước giờ chụp (chụp bình minh thì phải dậy rất sớm).</li>
<li><strong>Di chuyển và chụp:</strong> mỗi điểm thường 1–2 tiếng; mang theo giày dễ đi để đổi, áo khoác vì sáng sớm Đà Lạt lạnh.</li>
<li><strong>Nhận ảnh gốc, chọn ảnh chỉnh:</strong> chọn đúng số ảnh trong gói; ảnh chỉnh gửi sau vài ngày.</li></ol>
<p>Trời Đà Lạt đổi nhanh, mùa mưa (khoảng tháng 5–10) thường mưa chiều – nên chụp buổi sáng và giữ một buổi dự phòng trong lịch trình. Xem <a href="../da-lat-thang-nao-dep-nhat/index.html">Đà Lạt tháng nào đẹp nhất</a>.</p>

<h2 id="t7">Muốn tiết kiệm: tự chụp</h2>
<p>Đi nhóm bạn, có người chụp khá, bạn có thể tự làm: thuê đồ (khoảng 50.000–120.000 đ/ngày), thuê máy ảnh theo ngày, thuê xe máy tự đi các điểm. Danh sách tiệm thuê đồ và <a href="../thue-do-chup-anh-da-lat/index.html#t8">tiệm thuê máy ảnh</a> có trong bài <a href="../thue-do-chup-anh-da-lat/index.html">thuê đồ chụp ảnh Đà Lạt</a>; xe máy xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>. Muốn có người đưa đi săn mây lúc bình minh mà không cần thợ chụp riêng, xem <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>.</p>

<h2 id="t8">Danh sách studio, thợ chụp ảnh ở Đà Lạt</h2>
<p>Các đơn vị dưới đây có bảng giá công khai trên trang của họ hoặc có nhiều đánh giá tốt trên Google Maps. Gọi hoặc nhắn Zalo để xem album, hỏi lịch trống và giá mới nhất.</p>
''' + studio_table(STUDIO) + '''
<p class="note">Số điện thoại, địa chỉ lấy từ trang chính thức của đơn vị hoặc Google Maps (xem 12/2026). Ngoài ra còn rất nhiều thợ chụp tự do nhận khách qua Facebook, TikTok – tìm “chụp ảnh ngoại cảnh Đà Lạt” trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, xem số sao và đánh giá mới nhất trước khi đặt. Nếu thông tin chưa đúng hoặc đơn vị muốn cập nhật, nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a>.</p>
'''
FAQ = [
 ('Chụp ảnh ngoại cảnh Đà Lạt giá bao nhiêu?','Theo bảng giá công khai của một số studio (12/2026): gói 1 người khoảng 960.000–1.700.000 đồng, cặp đôi khoảng 1.200.000–1.800.000 đồng, nhóm khoảng 360.000–800.000 đồng/người, gói bình minh khoảng 2.500.000 đồng, cả ngày khoảng 3–3,5 triệu đồng. Vé vào cổng, xe đi lại, thuê đồ thường tính riêng.'),
 ('Thuê thợ chụp ảnh Đà Lạt giá rẻ ở đâu?','Gói rẻ thường là 1 điểm chụp, ít ảnh chỉnh, khách tự lo đồ và xe; chụp theo nhóm cũng rẻ hơn tính theo đầu người (có nơi từ khoảng 360.000 đồng/người). Bài viết có danh sách studio kèm số điện thoại; ngoài ra tìm “chụp ảnh ngoại cảnh Đà Lạt” trên Google Maps và xem đánh giá mới nhất.'),
 ('Chụp ảnh Đà Lạt đẹp ở đâu?','Đồi Thiên Phúc Đức, đồi Đa Phú (mây, bình minh), hồ Tuyền Lâm và rừng thông, đồi cỏ hồng (khoảng tháng 10–12), đồi chè Cầu Đất, ga Đà Lạt, Dinh Bảo Đại (áo dài, vintage), hồ Xuân Hương (hoàng hôn), các vườn hoa.'),
 ('Gói chụp ảnh ngoại cảnh Đà Lạt đã gồm trang điểm và đồ chưa?','Nhiều gói đã gồm trang điểm, làm tóc trong trung tâm; đồ thì tùy nơi – có gói khách tự mang, có nơi cho thuê thêm khoảng 200.000 đồng/bộ. Vé vào cổng điểm chụp và xe đi lại thường chưa gồm.'),
 ('Chụp ảnh ngoại cảnh Đà Lạt giờ nào đẹp?','Khoảng 6:00–9:00 sáng và 15:00–17:00 chiều, nắng xiên và mềm. Chụp mây phải có mặt ở đồi từ khoảng 5:00–5:30. Mùa mưa nên chụp buổi sáng.'),
 ('Có cần đặt thợ chụp ảnh Đà Lạt trước không?','Nên đặt trước vài ngày, dịp Tết, mùa mai anh đào và cuối tuần nên đặt sớm hơn. Đặt cọc có biên nhận và hỏi trước chính sách dời lịch khi trời mưa.'),
]
READ = [('thue-do-chup-anh-da-lat','Thuê đồ chụp ảnh Đà Lạt: váy, áo dài, phụ kiện, danh sách tiệm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),
        ('tour-san-may-da-lat','Tour săn mây Đà Lạt'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('doi-co-hong-da-lat','Đồi cỏ hồng Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm')]
SRC = [('GreenEco Đà Lạt – Các gói chụp ảnh Đà Lạt (bảng giá, cập nhật 7/2026)','https://greenecodalat.com.vn/goi-chup-anh/'),
       ('TopHomestay – Dịch vụ chụp ảnh ngoại cảnh tại Đà Lạt (bảng giá)','https://tophomestay.vn/dich-vu/dich-vu-thue-tho-chup-anh-ngoai-canh-dep-tai-da-lat-364.html'),
       ('Ngoại Cảnh Đà Lạt – Bảng giá chụp hình','https://ngoaicanhdalat.com/bang-gia'),
       ('Studios.vn – Chụp beauty Đà Lạt (giá gói cơ bản, cả ngày, 6/2025)','https://studios.vn/chup-beauty-da-lat-uy-tin/'),
       ('Vietnam Discoveries – Da Lat: Sunrise Lake and Forest Photography Tour (6/2026)','https://vietnamdiscoveries.com/da-lat-sunrise-lake-and-forest-photography-tour/'),
       ('Cao Nguyên Tourist – Kinh nghiệm chọn dịch vụ chụp ảnh ở Đà Lạt (6/2026)','https://caonguyentourist.com/danh-gia-dich-vu-chup-anh-chuyen-nghiep-chat-luong-tai-da-lat'),
       ('Google Maps – Tiệm Pampam, Đà Lạt (xem 12/2026)','https://www.google.com/maps/search/Ti%E1%BB%87m+Pampam+1/1A+Tr%E1%BA%A7n+Qu%C3%BD+C%C3%A1p+%C4%90%C3%A0+L%E1%BA%A1t')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, bình minh khoảng 2,5 triệu; gói gồm gì, chọn thợ chụp, điểm và giờ đẹp, danh sách studio.'
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['thue-do-chup-anh-da-lat', 'doi-co-hong-da-lat', 'tour-san-may-da-lat'],
            plan_old='- [ ] chup-anh-ngoai-canh-da-lat – "chụp ảnh đà lạt ngoại cảnh" (phụ: thợ chụp ảnh đà lạt, giá rẻ, đẹp): giá gói chụp, studio, điểm chụp',
            plan_new='- [x] chup-anh-ngoai-canh-da-lat – "chụp ảnh ngoại cảnh đà lạt" (phụ: thợ chụp ảnh đà lạt, giá rẻ, đẹp ở đâu, gồm gì, giờ đẹp, đặt trước) (20/12/2026) – giá từ bảng giá công khai GreenEco, TopHomestay (không ghi ngày), Ngoại Cảnh Đà Lạt, studios.vn, GetYourGuide; danh sách 3 đơn vị (2 lấy số từ trang chính thức, chưa kiểm Google Maps; Pampam theo Google Maps): vòng Chrome nên tìm “chụp ảnh ngoại cảnh Đà Lạt” trên Google Maps, thêm studio nhiều đánh giá vào danh bạ')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3><p>Váy maxi, áo dài, Việt phục, phụ kiện check-in khoảng 50.000–120.000 đ/ngày, gợi ý đồ theo điểm chụp, danh sách 14 tiệm.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Chụp ảnh ngoại cảnh</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm theo đầu người; chọn thợ chụp, điểm và giờ đẹp.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm D
    a = '📞 Cần liên hệ ngay? Xem <a href="#t7">danh sách 14 tiệm thuê đồ</a>'
    b = '📸 Muốn thuê thợ chụp: <a href="../chup-anh-ngoai-canh-da-lat/index.html">chụp ảnh ngoại cảnh Đà Lạt – giá gói, studio</a>. ' + a
    for f in [os.path.join(root, 'blog', 'thue-do-chup-anh-da-lat', 'index.html'), os.path.join(tools, 'gen_thuedo.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../thue-do-chup-anh-da-lat/index.html#t8">Thuê máy ảnh</a></h3><p>Thuê máy ảnh theo ngày để tự chụp – danh sách tiệm kèm số điện thoại.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Chụp ảnh ngoại cảnh (thuê thợ chụp)</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, bình minh khoảng 2,5 triệu; gói gồm gì, chọn thợ chụp, điểm và giờ đẹp.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
