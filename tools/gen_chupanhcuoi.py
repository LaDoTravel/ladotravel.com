import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'chup-anh-cuoi-da-lat'; DATE = '2026-12-20'
H1 = 'Chụp ảnh cưới Đà Lạt 2026 – giá gói trọn gói, gói gồm gì, mùa và điểm chụp đẹp, kinh nghiệm chọn studio'
TITLE = 'Chụp ảnh cưới Đà Lạt 2026: giá trọn gói, mùa đẹp, studio | LaDo'
DESC = ('Chụp ảnh cưới Đà Lạt 2026: gói ngoại cảnh phổ biến khoảng 7–15 triệu, cao cấp (concept hoa tươi, quay MV) 15–26 triệu; '
        'gói gồm gì, chi phí phát sinh, mùa và điểm chụp đẹp, lịch 2 ngày, kinh nghiệm chọn studio và danh sách studio kèm số điện thoại.')
LEDE = ('<strong>Chụp ảnh cưới Đà Lạt</strong> (ảnh cưới ngoại cảnh, pre-wedding) là lựa chọn quen thuộc của nhiều cặp đôi nhờ rừng thông, hồ, đồi cỏ, vườn hoa và khí hậu mát quanh năm. '
        'Theo bảng giá công khai của các studio ở Đà Lạt (xem 12/2026), gói chụp ngoại cảnh <strong>phổ biến khoảng 7–15 triệu đồng</strong> '
        '(thường gồm váy, vest, trang điểm, xe đưa đón, album), gói <strong>cao cấp</strong> có concept hoa tươi, xe cổ, quay MV khoảng <strong>15–26 triệu đồng</strong>; '
        'chụp couple nhẹ nhàng nửa ngày có nơi từ khoảng 3,5 triệu. Bài này giúp bạn hiểu gói gồm gì, chi phí phát sinh, chọn mùa và điểm chụp, kinh nghiệm chọn studio, kèm danh sách studio để liên hệ trực tiếp.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá chụp ảnh cưới Đà Lạt 2026'),('t3','Gói chụp ảnh cưới trọn gói gồm gì, chưa gồm gì'),('t4','Chụp ảnh cưới Đà Lạt mùa nào đẹp'),
       ('t5','Điểm chụp ảnh cưới đẹp ở Đà Lạt'),('t6','Lịch trình gợi ý và chuẩn bị'),('t7','Kinh nghiệm chọn studio, đặt cọc'),('t8','Danh sách studio chụp ảnh cưới ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=ch%E1%BB%A5p+%E1%BA%A3nh+c%C6%B0%E1%BB%9Bi+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# (tên, mô tả, địa chỉ, điện thoại, nguồn)
STUDIO = [
    ('Ngoại Cảnh Đà Lạt', 'Ảnh cưới ngoại cảnh: gói cao cấp + bình minh, concept cổng hoa, xe cổ, quay MV', '114 Bùi Thị Xuân – Đà Lạt', '+84 98 227 4493', 'Bảng giá trên trang của đơn vị (ghi 12/2026); số trùng Topaz'),
    ('High Studio (Toàn Đặng Studio)', 'Gói ngoại cảnh nửa ngày, cả ngày, 5 địa điểm; phóng sự cưới; couple; gói Đà Lạt + Nha Trang', '98/8 Thông Thiên Học – Đà Lạt', '+84 79 898 0207', 'Bảng giá trên trang của đơn vị (6/2025); số trùng Toplist, Mytour'),
    ('Ròm Studio', 'Gói Basic, Dreamer, Love Story, Dusk Till Dawn (khoảng 6,8–15 triệu theo Toplist, Mytour)', '27/3 Hai Bà Trưng – Đà Lạt', '+84 93 143 6879', 'Số và địa chỉ trùng 3 trang tổng hợp (Toplist, Topaz, Mytour 9/2026)'),
    ('MyKat Studio', 'Ảnh cưới ngoại cảnh, có website riêng (mykatstudio.com)', '49 Nguyễn Văn Cừ – Đà Lạt', '+84 91 350 9992', 'Số và địa chỉ trùng 3 trang tổng hợp (Toplist, Topaz, Mytour 9/2026)'),
    ('Nấm Wedding', 'Gói khoảng 7–12 triệu theo Toplist, Mytour', 'Đường Trần Phú – Đà Lạt (các trang ghi số nhà khác nhau)', '+84 96 788 6504', 'Số trùng 3 trang tổng hợp (Toplist, Topaz, Mytour 9/2026)'),
    ('Hiếu Photography (Hieupt Studio)', 'Chụp ảnh cưới ngoại cảnh', '06 Lương Thế Vinh – Đà Lạt', '+84 33 586 7589', 'Số và địa chỉ trùng 2 trang tổng hợp (Toplist, Topaz)'),
]


def studio_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Studio</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        q = name.split(' (')[0] + ' ' + addr.split(' (')[0]
        maps = 'https://www.google.com/maps/search/' + html.escape(q.replace(' – ', ' ').replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-do-chup-anh-da-lat/index.html">Thuê đồ chụp ảnh Đà Lạt – váy, áo dài, Việt phục, phụ kiện</a>. Xem thêm: <a href="../chup-anh-ngoai-canh-da-lat/index.html">chụp ảnh ngoại cảnh Đà Lạt (ảnh du lịch, couple)</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a> cho gia đình đi cùng. 📞 Cần liên hệ ngay? Xem <a href="#t8">danh sách studio</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Gói ngoại cảnh phổ biến</td><td>Khoảng 7–15 triệu đ (nửa ngày đến cả ngày; váy, vest, trang điểm, xe, album)</td></tr>
<tr><td>Gói cao cấp</td><td>Khoảng 15–26 triệu đ (5 địa điểm, concept hoa tươi, xe cổ, bình minh, quay MV)</td></tr>
<tr><td>Couple, pre-wedding nhẹ</td><td>Có nơi từ khoảng 3,5 triệu đ/nửa ngày (ít ảnh, không album)</td></tr>
<tr><td>Phóng sự ngày cưới tại Đà Lạt</td><td>Có nơi khoảng 7,5 triệu đ/ngày (2 thợ chụp)</td></tr>
<tr><td>Thường chưa gồm</td><td>Vé xe/máy bay, khách sạn, ăn uống của cô dâu chú rể; vé vào điểm chụp (tùy studio); thêm váy, thêm điểm, in thêm ảnh</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – tháng 4 ít mưa, nhiều hoa; mùa mưa tháng 5–10 nên chụp sáng</td></tr>
<tr><td>Nên dành</td><td>2 ngày 1 đêm ở Đà Lạt trở lên (1 ngày chụp + 1 ngày dự phòng thời tiết)</td></tr>
<tr><td>Tìm studio gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “chụp ảnh cưới Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ bảng giá công khai của các studio và trang tổng hợp (ghi ở Nguồn tham khảo), xem tháng 12/2026. Mỗi studio tính khác nhau và hay có khuyến mãi theo mùa – hỏi báo giá mới nhất, ghi rõ trong hợp đồng trước khi đặt cọc. LaDo không bán dịch vụ chụp ảnh và không nhận hoa hồng.</p>

<h2 id="t2">Giá chụp ảnh cưới Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá</th><th>Có trong gói (theo nguồn)</th></tr></thead><tbody>
<tr><td>Gold – High Studio (trang của studio, 6/2025)</td><td>7.900.000 đ</td><td>Nửa ngày (4–5 giờ); photobook 25x35 cm 30 trang, 1 ảnh ép gỗ 60x90 cm, 2 váy, 1 vest, 1 bộ tự chọn, trang điểm – làm tóc, xe trong ngày</td></tr>
<tr><td>Diamond – High Studio</td><td>11.900.000 đ</td><td>Cả ngày (6–8 giờ); photobook 40 trang, 2 ảnh lớn, 2 váy, 2 vest, 2 bộ tự chọn, trang điểm, xe</td></tr>
<tr><td>Luxury / Super VIP – High Studio</td><td>14.900.000 / 20.900.000 đ</td><td>5 địa điểm, 3 váy, 2 vest, photobook 50 trang; Super VIP tặng concept hoa tươi</td></tr>
<tr><td>Cao cấp + bình minh – Ngoại Cảnh Đà Lạt (trang của studio, ghi 12/2026)</td><td>10.900.000 đ</td><td>Trang chỉ ghi tên gói và giá – hỏi chi tiết</td></tr>
<tr><td>Thác nước và cổng hoa tươi / Concept cổng hoa hoặc xe cổ – Ngoại Cảnh Đà Lạt</td><td>15.500.000 / 15.900.000 đ</td><td>Như trên</td></tr>
<tr><td>Ngoại cảnh + quay MV concept – Ngoại Cảnh Đà Lạt</td><td>25.900.000 đ</td><td>Như trên</td></tr>
<tr><td>Các gói của Ròm Studio (theo Toplist, Mytour 9/2026)</td><td>Khoảng 6.800.000–15.000.000 đ</td><td>Basic, Dreamer, Love Story, Dusk Till Dawn</td></tr>
<tr><td>Các gói của Nấm Wedding (theo Toplist, Mytour 9/2026)</td><td>Khoảng 7.000.000–12.000.000 đ</td><td>Silver đến Prewedding VIP</td></tr>
<tr><td>Trọn gói Đà Lạt của studio ở TP.HCM (September Studios)</td><td>14.900.000 đ (giá tham khảo)</td><td>2 váy, 2 vest, 1 bộ tự do, trang điểm, hoa cầm tay, album 30x30 cm 30 trang, ảnh 60x90 cm, xe đưa đón ekip; khách tự lo đi lại, ăn ở</td></tr>
<tr><td>Couple nửa ngày – High Studio</td><td>3.500.000 đ</td><td>2 bộ tự chọn, trang điểm, 30 ảnh chỉnh, không album</td></tr>
<tr><td>Phóng sự cưới 1 ngày – High Studio</td><td>7.500.000 đ</td><td>2 thợ chụp, không giới hạn ảnh; chụp + quay + flycam 15.500.000 đ</td></tr>
</tbody></table></div>
<p>Nhìn chung, <strong>chụp ảnh cưới Đà Lạt giá rẻ</strong> (khoảng 5–8 triệu) thường là nửa ngày, 1–2 điểm, ít váy, album nhỏ; giá tăng theo số điểm chụp, số bộ váy – vest, kích thước album, giờ bình minh, concept dựng (cổng hoa tươi, xe cổ) và quay phim. Cùng mức giá, hãy so số <em>ảnh chỉnh</em>, kích thước album và số giờ chụp thay vì chỉ nhìn tên gói.</p>

<h2 id="t3">Gói chụp ảnh cưới trọn gói gồm gì, chưa gồm gì</h2>
<ul><li><strong>Thường có:</strong> ekip thợ chụp (có nơi kèm trợ lý), trang điểm – làm tóc cô dâu, váy cưới và vest (2–3 bộ), hoa cầm tay, xe đưa đón trong ngày chụp, file ảnh gốc, ảnh chỉnh, photobook và ảnh phóng lớn.</li>
<li><strong>Hay tính thêm:</strong> thêm váy, thêm địa điểm, chụp đêm, concept dựng hoa tươi, flycam, quay phim; in thêm ảnh; trang điểm thêm cho người nhà.</li>
<li><strong>Thường tự lo:</strong> đi lại từ nơi bạn ở lên Đà Lạt, khách sạn, ăn uống (xem <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>, <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>). Studio ở thành phố khác đưa ekip lên Đà Lạt thì hỏi rõ ai trả chi phí đi lại, ăn ở của ekip.</li>
<li><strong>Vé vào điểm chụp:</strong> nhiều khu du lịch, vườn hoa, quán cà phê thu vé vào cổng, có nơi thu thêm phí chụp ảnh cưới hoặc chụp chuyên nghiệp. Mức thu do từng nơi quy định – hỏi studio giá gói đã gồm khoản này chưa.</li></ul>

<h2 id="t4">Chụp ảnh cưới Đà Lạt mùa nào đẹp</h2>
<div class="tblwrap"><table><thead><tr><th>Thời gian</th><th>Điểm cộng cho ảnh cưới</th><th>Lưu ý</th></tr></thead><tbody>
<tr><td>Khoảng tháng 11 – tháng 4 (mùa khô)</td><td>Trời trong, ít mưa; nhiều mùa hoa: dã quỳ, <a href="../doi-co-hong-da-lat/index.html">cỏ hồng</a>, <a href="../mai-anh-dao-da-lat/index.html">mai anh đào</a> quanh Tết, phượng tím</td><td>Đông khách dịp Tết, lễ; đặt studio và phòng sớm</td></tr>
<tr><td>Khoảng tháng 5 – tháng 10 (mùa mưa)</td><td>Cây cỏ xanh, mây và sương đẹp, vắng khách, studio dễ trống lịch</td><td>Hay mưa chiều – chụp buổi sáng, giữ 1 ngày dự phòng</td></tr>
</tbody></table></div>
<p>Xem chi tiết từng tháng ở bài <a href="../da-lat-thang-nao-dep-nhat/index.html">Đà Lạt tháng nào đẹp nhất</a>. Sáng sớm Đà Lạt khá lạnh – cô dâu nên có áo khoác mặc giữa các lượt chụp.</p>

<h2 id="t5">Điểm chụp ảnh cưới đẹp ở Đà Lạt</h2>
<div class="tblwrap"><table><thead><tr><th>Điểm chụp</th><th>Hợp với concept</th></tr></thead><tbody>
<tr><td><a href="../ho-tuyen-lam-da-lat/index.html">Hồ Tuyền Lâm</a> và rừng thông quanh hồ</td><td>Rừng thông, mặt hồ, sương sớm, bình minh</td></tr>
<tr><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a></td><td>Đồi chè xanh, mây buổi sáng</td></tr>
<tr><td><a href="../doi-co-hong-da-lat/index.html">Đồi cỏ hồng</a>, <a href="../doi-thien-phuc-duc-da-lat/index.html">đồi Thiên Phúc Đức</a></td><td>Đồi cỏ, hoàng hôn, săn mây</td></tr>
<tr><td><a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a>, <a href="../vuon-hoa-thanh-pho-da-lat/index.html">vườn hoa thành phố</a></td><td>Hoa, cảnh lãng mạn (có vé vào cổng)</td></tr>
<tr><td><a href="../ga-da-lat/index.html">Ga Đà Lạt</a>, <a href="../dinh-bao-dai-da-lat/index.html">Dinh Bảo Đại</a>, biệt thự cổ</td><td>Cổ điển, vintage, áo dài cưới</td></tr>
<tr><td><a href="../ho-xuan-huong-da-lat/index.html">Hồ Xuân Hương</a>, phố dốc trung tâm</td><td>Ảnh phố, hoàng hôn, chụp đêm</td></tr>
<tr><td><a href="../thac-da-lat/index.html">Thác nước</a> (theo gói của studio)</td><td>Concept thác, rừng</td></tr>
</tbody></table></div>
<p>Không giẫm lên luống hoa, đồi chè; không vào khu có biển cấm, rào chắn hay mép vực để lấy góc ảnh. Các đồi cỏ, rừng thông mùa khô rất dễ cháy – không dùng pháo khói, nến, pháo sáng khi chụp.</p>

<h2 id="t6">Lịch trình gợi ý và chuẩn bị</h2>
<ol><li><strong>Trước 1–3 tháng:</strong> chọn studio, xem album, chốt gói, đặt cọc có hợp đồng; mùa Tết, mùa hoa nên đặt sớm hơn.</li>
<li><strong>Trước 1–2 tuần:</strong> chốt concept, ảnh mẫu, thử váy – vest (nhiều studio cho thử trước ở cửa hàng); đặt vé đi lại và phòng.</li>
<li><strong>Ngày 1:</strong> lên Đà Lạt, nghỉ ngơi, thử đồ lần cuối, ngủ sớm.</li>
<li><strong>Ngày 2 – ngày chụp:</strong> trang điểm từ rất sớm nếu chụp bình minh; chụp sáng đến chiều theo gói, xen giờ nghỉ ăn trưa.</li>
<li><strong>Ngày dự phòng:</strong> nếu mưa thì dời sang ngày này; nếu trời đẹp thì đi chơi nhẹ (xem <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt</a>).</li></ol>
<p><strong>Mang theo:</strong> giày đế bằng để đi giữa các điểm, áo khoác, khăn giấy, nước, ô, đồ cá nhân; nhẫn cưới, phụ kiện riêng nếu muốn có trong ảnh. Muốn có thêm váy, áo dài, Việt phục để chụp thêm bộ riêng, xem <a href="../thue-do-chup-anh-da-lat/index.html">danh sách tiệm thuê đồ chụp ảnh Đà Lạt</a>.</p>

<h2 id="t7">Kinh nghiệm chọn studio, đặt cọc</h2>
<ol><li><strong>Xem album đầy đủ</strong> của các cặp đã chụp (không chỉ vài ảnh đẹp nhất), cùng mùa và cùng điểm bạn định chụp.</li>
<li><strong>Đọc đánh giá Google Maps</strong> sắp xếp “Mới nhất”, chú ý đánh giá có ảnh, nói về thái độ ekip và thời gian trả ảnh.</li>
<li><strong>Hỏi rõ và ghi vào hợp đồng:</strong> số giờ chụp, số điểm, số bộ váy – vest (váy loại nào), số ảnh chỉnh, có giao toàn bộ file gốc không, kích thước album, thời gian trả ảnh, vé vào điểm chụp, chi phí ekip nếu studio ở xa.</li>
<li><strong>Chính sách thời tiết:</strong> mưa thì dời lịch miễn phí hay mất phí, được dời mấy lần, có hoàn cọc không.</li>
<li><strong>Đặt cọc bằng chuyển khoản</strong> ghi nội dung rõ ràng, giữ tin nhắn xác nhận; tránh trả hết trước ngày chụp.</li></ol>

<h2 id="t8">Danh sách studio chụp ảnh cưới ở Đà Lạt</h2>
<p>Các studio dưới đây có địa chỉ tại Đà Lạt, có bảng giá công khai trên trang của họ hoặc có số điện thoại trùng nhau ở nhiều trang tổng hợp. Gọi hoặc nhắn Zalo để xem album, hỏi lịch trống và báo giá mới nhất.</p>
''' + studio_table(STUDIO) + '''
<p class="note">Số điện thoại, địa chỉ lấy từ trang chính thức của studio hoặc trùng khớp ở ít nhất 2 trang tổng hợp (xem 12/2026); LaDo chưa kiểm tra từng studio trên Google Maps. Trước khi đặt, tìm tên studio trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, xem số sao và đánh giá mới nhất. Nếu thông tin chưa đúng hoặc studio muốn cập nhật, nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a>.</p>
'''
FAQ = [
 ('Chụp ảnh cưới Đà Lạt bao nhiêu tiền?','Theo bảng giá công khai của các studio (12/2026): gói ngoại cảnh phổ biến khoảng 7–15 triệu đồng (váy, vest, trang điểm, xe, album), gói cao cấp có concept hoa tươi, xe cổ, quay MV khoảng 15–26 triệu đồng. Chụp couple nửa ngày có nơi từ khoảng 3,5 triệu. Chi phí đi lại, khách sạn của cô dâu chú rể thường tự lo.'),
 ('Chụp ảnh cưới Đà Lạt giá rẻ khoảng bao nhiêu?','Gói rẻ thường khoảng 5–8 triệu đồng: nửa ngày, 1–2 điểm chụp, ít bộ váy – vest, album nhỏ. Nên so số ảnh chỉnh, số giờ chụp và kích thước album thay vì chỉ nhìn giá.'),
 ('Chụp ảnh cưới Đà Lạt trọn gói gồm những gì?','Thường gồm thợ chụp, trang điểm – làm tóc, 2–3 bộ váy cưới và vest, hoa cầm tay, xe đưa đón trong ngày chụp, ảnh gốc, ảnh chỉnh, photobook và ảnh phóng lớn. Thêm váy, thêm điểm, flycam, quay phim, vé vào điểm chụp tùy studio có thể tính riêng.'),
 ('Chụp ảnh cưới ở Đà Lạt mùa nào đẹp?','Mùa khô khoảng tháng 11 đến tháng 4 trời trong, ít mưa, nhiều mùa hoa (dã quỳ, cỏ hồng, mai anh đào quanh Tết, phượng tím). Mùa mưa tháng 5–10 vắng khách, cây cỏ xanh nhưng hay mưa chiều, nên chụp buổi sáng và giữ ngày dự phòng.'),
 ('Chụp ảnh cưới Đà Lạt ở đâu đẹp?','Hồ Tuyền Lâm và rừng thông, đồi chè Cầu Đất, đồi cỏ hồng, đồi Thiên Phúc Đức, Thung lũng Tình Yêu, vườn hoa thành phố, ga Đà Lạt, Dinh Bảo Đại, hồ Xuân Hương. Nhiều nơi có vé vào cổng, có nơi thu phí chụp ảnh cưới – hỏi studio trước.'),
 ('Đi chụp ảnh cưới Đà Lạt mất mấy ngày?','Nên dành 2 ngày 1 đêm trở lên: một ngày chụp (nửa ngày hoặc cả ngày tùy gói) và một ngày dự phòng nếu trời mưa. Chụp bình minh thì nên ở gần điểm chụp và trang điểm từ rất sớm.'),
 ('Nên thuê studio ở Đà Lạt hay đưa ekip từ TP.HCM lên?','Studio ở Đà Lạt thuộc điểm chụp, dễ dời lịch khi mưa và không tốn chi phí ekip. Studio ở TP.HCM, Hà Nội tiện thử váy và in album gần nhà, nhưng cần hỏi rõ chi phí đi lại, ăn ở của ekip đã gồm trong gói chưa.'),
]
READ = [('thue-do-chup-anh-da-lat','Thuê đồ chụp ảnh Đà Lạt: váy, áo dài, phụ kiện, danh sách tiệm'),('chup-anh-ngoai-canh-da-lat','Chụp ảnh ngoại cảnh Đà Lạt: giá gói, thợ chụp'),
        ('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('da-lat-thang-nao-dep-nhat','Đà Lạt tháng nào đẹp nhất'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm'),('doi-che-cau-dat','Đồi chè Cầu Đất')]
SRC = [('Ngoại Cảnh Đà Lạt – Bảng giá chụp hình cưới Đà Lạt (ghi 12/2026)','https://ngoaicanhdalat.com/bang-gia'),
       ('Toàn Đặng Studio / High Studio – Bảng giá (cập nhật 6/2025)','https://toandangstudio.com/bang-gia/'),
       ('September Studios – Chụp ảnh cưới Đà Lạt trọn gói','https://septemberstudios.vn/chup-hinh-cuoi-tai-da-lat/'),
       ('Mytour – Top 11 wedding photography studios in Da Lat (cập nhật 9/2026)','https://mytour.vn/en/blog/xep-hang/top-11-exceptional-wedding-photography-studios-in-da-lat-mytour.html'),
       ('Topaz – Top 10 studio chụp ảnh cưới tại Đà Lạt (cập nhật 9/2026)','https://topaz.vn/toplist/studio-chup-anh-cuoi-tai-da-lat'),
       ('Toplist – Top 15 studio chụp ảnh cưới tại Đà Lạt','https://toplist.vn/top-list/studio-chup-anh-cuoi-dep-nhat-tai-da-lat-17292.htm'),
       ('VinWonders – Kinh nghiệm chụp ảnh cưới đẹp','https://vinwonders.com/vi/bai-viet-du-lich/chup-anh-cuoi-dep/')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Gói ngoại cảnh phổ biến khoảng 7–15 triệu, cao cấp 15–26 triệu; gói gồm gì, chi phí phát sinh, mùa và điểm chụp đẹp, lịch 2 ngày, kinh nghiệm chọn studio, danh sách studio.'
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['chup-anh-ngoai-canh-da-lat', 'thue-do-chup-anh-da-lat', 'ho-tuyen-lam-da-lat'],
            plan_old='- [ ] chup-anh-cuoi-da-lat – "chụp ảnh cưới đà lạt": giá gói, mùa đẹp, điểm chụp (cạnh tranh cao, viết sau)',
            plan_new='- [x] chup-anh-cuoi-da-lat – "chụp ảnh cưới đà lạt" (phụ: bao nhiêu tiền, giá rẻ, trọn gói gồm gì, mùa nào đẹp, ở đâu đẹp, mấy ngày, studio Đà Lạt hay TP.HCM) (20/12/2026) – giá từ bảng giá công khai Ngoại Cảnh Đà Lạt, High Studio (6/2025), September Studios, Toplist/Mytour; danh sách 6 studio (2 số từ trang chính thức, 4 số trùng ≥2 trang tổng hợp), chưa kiểm Google Maps: vòng Chrome nên kiểm trên Google Maps (“chụp ảnh cưới Đà Lạt”) và thêm số sao. CỤM D đã viết hết.')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/chup-anh-ngoai-canh-da-lat/index.html">Chụp ảnh ngoại cảnh</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm theo đầu người; chọn thợ chụp, điểm và giờ đẹp.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Chụp ảnh cưới</a></h3><p>Gói ngoại cảnh phổ biến khoảng 7–15 triệu, cao cấp 15–26 triệu; gói gồm gì, mùa và điểm chụp, chọn studio.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm D
    a = '⛺ Đi cắm trại: <a href="../thue-leu-cam-trai-da-lat/index.html">thuê lều cắm trại Đà Lạt – giá, nơi được phép cắm</a>. '
    b = a + '💍 Chụp ảnh cưới: <a href="../chup-anh-cuoi-da-lat/index.html">chụp ảnh cưới Đà Lạt – giá trọn gói, studio</a>. '
    for f in [os.path.join(root, 'blog', 'thue-do-chup-anh-da-lat', 'index.html'), os.path.join(tools, 'gen_thuedo.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # bài chụp ảnh ngoại cảnh: dòng ảnh cưới
    a = '(xem bài riêng sau)'
    b = '(xem <a href="../chup-anh-cuoi-da-lat/index.html">chụp ảnh cưới Đà Lạt</a>)'
    for f in [os.path.join(root, 'blog', 'chup-anh-ngoai-canh-da-lat', 'index.html'), os.path.join(tools, 'gen_chupanh.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../chup-anh-ngoai-canh-da-lat/index.html">Chụp ảnh ngoại cảnh (thuê thợ chụp)</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, bình minh khoảng 2,5 triệu; gói gồm gì, chọn thợ chụp, điểm và giờ đẹp.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Chụp ảnh cưới (pre-wedding)</a></h3><p>Gói ngoại cảnh phổ biến khoảng 7–15 triệu, cao cấp (concept hoa tươi, quay MV) 15–26 triệu; gói gồm gì, mùa và điểm chụp đẹp, kinh nghiệm chọn studio.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
