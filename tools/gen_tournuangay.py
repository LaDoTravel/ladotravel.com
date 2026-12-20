import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty, table, TOUR
SLUG = 'tour-da-lat-nua-ngay'; DATE = '2026-12-21'
H1 = 'Tour Đà Lạt nửa ngày 2026 – giá tour buổi sáng, buổi chiều, tour đêm, xe riêng 4 tiếng, lịch trình và danh sách đơn vị'
TITLE = 'Tour Đà Lạt nửa ngày 2026: giá tour sáng, chiều, đêm | LaDo'
DESC = ('Tour Đà Lạt nửa ngày 2026: tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đ, buổi chiều Mongo Land khoảng 499.000–535.000 đ, '
        'tour đêm cồng chiêng khoảng 300.000 đ, xe riêng 4 tiếng; lịch trình, vé chưa gồm, mẹo và danh sách đơn vị.')
LEDE = ('<strong>Tour Đà Lạt nửa ngày</strong> là chuyến tham quan khoảng 4–5 tiếng: buổi sáng (đón khoảng 8:00, về trưa), buổi chiều (đón khoảng 12:00, về chiều tối) '
        'hoặc buổi tối (khoảng 18:00–21:00). Hợp với người chỉ có một buổi rảnh, vừa xuống xe đêm, hay muốn để nửa ngày còn lại tự dạo. '
        'Theo trang các đơn vị và trang đặt tour (xem 7–12/2026), tour ghép buổi sáng khoảng <strong>450.000–482.000 đồng/người</strong>, buổi chiều khoảng <strong>499.000–535.000 đồng</strong>, '
        'tour đêm cồng chiêng khoảng <strong>300.000 đồng</strong>; thuê xe riêng có tài xế 4 tiếng từ khoảng <strong>26–43 USD/xe</strong> trên các trang quốc tế. '
        'Bài này so giá, ghi rõ vé nào chưa gồm, gợi ý chọn buổi và danh sách đơn vị để bạn liên hệ thẳng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt nửa ngày 2026'),('t3','Tour nửa ngày buổi sáng'),('t4','Tour nửa ngày buổi chiều'),
       ('t5','Tour đêm và tour sáng sớm'),('t6','Xe riêng có tài xế nửa ngày'),('t7','Tự đi nửa ngày thay vì đi tour'),('t8','Mẹo chọn tour nửa ngày'),
       ('t9','Đơn vị tổ chức tour nửa ngày ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# (tên, mô tả, địa chỉ, điện thoại, nguồn) – số lấy từ trang chính thức của đơn vị
DV = [
    ('Lâm Đồng Tours', 'Tour ghép nửa ngày buổi sáng (450.000 đ), buổi chiều (499.000 đ), tối giao lưu cồng chiêng (300.000 đ); city tour 1 ngày',
     'Đà Lạt', '+84 395 720 085', 'Hotline (Zalo) trên trang chính thức của đơn vị, xem 12/2026; số bàn 02633 703 789'),
    ('Hoa Đà Lạt Travel', 'Có mục tour nửa ngày, tour 1 ngày, food tour; hỗ trợ 7:00–21:00',
     'Hẻm 503 Nguyên Tử Lực, phường Lâm Viên – Đà Lạt', '+84 961 246 379', 'Số đặt dịch vụ trên trang chính thức của đơn vị (12/2026)'),
]


def dv_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name + ' ' + addr).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../food-tour-da-lat/index.html">food tour Đà Lạt</a>, <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt</a>. Muốn tự đi: <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt nửa ngày, 1 ngày</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">đơn vị kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Tour ghép buổi sáng</td><td>Datanla – Đường hầm đất sét – Crazy House: khoảng 450.000–482.000 đ/người; đón 8:00–8:30, về khoảng 12:30–13:00</td></tr>
<tr><td>Tour ghép buổi chiều</td><td>Mongo Land – Mario Kart – vườn cà phê Mê Linh: khoảng 499.000–535.000 đ/người; đón khoảng 11:30–12:00, về khoảng 17:00</td></tr>
<tr><td>Tour buổi tối</td><td>Giao lưu cồng chiêng: khoảng 300.000 đ/người, khoảng 3 tiếng (18:00–21:00); <a href="../food-tour-da-lat/index.html">food tour đêm</a> khoảng 25–36 USD</td></tr>
<tr><td>Tour sáng sớm</td><td><a href="../tour-san-may-da-lat/index.html">Săn mây</a> 4–4,5 tiếng khoảng 30–44 USD; chèo SUP/kayak hồ Tuyền Lâm lúc bình minh hoặc hoàng hôn khoảng 20 USD (3 tiếng)</td></tr>
<tr><td>Xe riêng có tài xế 4 tiếng</td><td>Từ khoảng 26–43 USD/xe trên các trang quốc tế; chưa gồm vé tham quan, ăn uống</td></tr>
<tr><td>Hay chưa gồm</td><td>Vé thác Datanla, máng trượt, vé Đường hầm đất sét, Mario Kart, bữa trưa, tiền tip</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ trang các đơn vị và trang đặt tour (ghi ở Nguồn tham khảo), xem tháng 7–12/2026. Giá USD quy đổi khoảng 26.000 đ/USD để dễ so – hỏi lại giá đồng khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt nửa ngày 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Tour (nguồn)</th><th>Giá người lớn</th><th>Giờ</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Nửa ngày buổi sáng Datanla – Đường hầm đất sét – Crazy House (Lâm Đồng Tours, trang sửa 7/2026)</td><td>450.000 đ; trẻ 0,9–1,2 m 225.000 đ, dưới 0,9 m miễn phí</td><td>Đón 8:00–8:30, về 12:30–13:00</td><td>Gồm xe, hướng dẫn viên, vé Crazy House, nước suối, bảo hiểm. Chưa gồm vé Datanla, máng trượt, vé Đường hầm đất sét, ăn trưa, VAT</td></tr>
<tr><td>Cùng tuyến buổi sáng (iVIVU, 11/2026)</td><td>Từ 482.000 đ</td><td>Đón 8:00–8:30, về khoảng trưa</td><td>Đã gồm VAT, vé Crazy House; chưa gồm vé Đường hầm đất sét, máng trượt Datanla, ăn trưa</td></tr>
<tr><td>Half-day City Highlights: Alpine Coaster Datanla, Đường hầm đất sét, Crazy House (Klook)</td><td>Từ 22,29 USD (≈580.000 đ)</td><td>8:00 – 13:30</td><td>Hướng dẫn viên tiếng Anh; gồm vé Crazy House, bảo hiểm; 4,8/5 (44 đánh giá) – vài khách thấy hơi vội</td></tr>
<tr><td>Nửa ngày buổi chiều Mongo Land – Mario Kart – cà phê Mê Linh (iVIVU, 11/2026)</td><td>Từ 535.000 đ</td><td>Đón 11:30–12:00, về khoảng 17:00</td><td>Gồm VAT, vé theo điều kiện tour; chưa gồm Mario Kart, vé Fresh Garden / Dalat Flower Highland, ăn trưa</td></tr>
<tr><td>Nửa ngày buổi chiều (Lâm Đồng Tours, bảng giá 10/2026)</td><td>499.000 đ</td><td>Buổi chiều</td><td>Bảng giá chỉ ghi “tham quan và chụp ảnh một buổi chiều” – hỏi lịch trình cụ thể</td></tr>
<tr><td>Half-day Mongo Land &amp; Luge Kart (GetYourGuide, 12/2026)</td><td>Từ khoảng 15–16 USD (≈390.000–420.000 đ)</td><td>3–4 tiếng, sáng hoặc chiều</td><td>Nhiều đánh giá 4,9–5/5; trên Viator một tour tương tự từ 24 USD, đua xe khoảng 300.000 đ trả thêm</td></tr>
<tr><td>Giao lưu cồng chiêng buổi tối (Lâm Đồng Tours, Traveloka)</td><td>300.000 đ</td><td>Khoảng 3 tiếng, đón khoảng 18:00</td><td>Mức có xe đưa đón; một trang mô tả có rượu cần, thịt nướng, múa quanh lửa</td></tr>
</tbody></table></div>
<p><strong>Đọc kỹ dòng “chưa gồm”:</strong> giá tour nửa ngày rẻ vì nhiều vé tính riêng. Ví dụ tuyến buổi sáng: vé cổng Datanla tham khảo 80.000 đ, máng trượt thác 1 khứ hồi 130.000 đ, thác 3 khoảng 250.000 đ (xem <a href="../thac-datanla-da-lat/index.html">bài thác Datanla</a>), cộng vé Đường hầm đất sét. Tổng thực trả có thể gần gấp đôi giá tour nếu chơi máng trượt.</p>

<h2 id="t3">Tour nửa ngày buổi sáng</h2>
<p>Tuyến phổ biến nhất gom ba điểm gần nhau ở phía nam thành phố, quanh đèo Prenn và hồ Tuyền Lâm:</p>
<ol><li><strong>8:00–8:30</strong> đón tại khách sạn trung tâm.</li>
<li><strong>Khoảng 8:30–9:45</strong> <a href="../thac-datanla-da-lat/index.html">thác Datanla</a>: đi bộ xuống thác hoặc mua vé máng trượt.</li>
<li><strong>Khoảng 10:00–11:15</strong> Đường hầm đất sét – công trình điêu khắc bằng đất đỏ gần <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>Khoảng 11:15–12:30</strong> Crazy House (biệt thự Hằng Nga) trong thành phố, rồi trả khách.</li></ol>
<p>Hợp với người thích vận động nhẹ, có trẻ lớn thích máng trượt. Muốn yên tĩnh hơn thì thay bằng tự đi <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo – Thiền viện Trúc Lâm</a> và dạo hồ Tuyền Lâm.</p>

<h2 id="t4">Tour nửa ngày buổi chiều</h2>
<p>Tour ghép buổi chiều hiện nay chủ yếu đi hướng ngoại ô với khu vui chơi: <strong>Mongo Land</strong> (đồi cỏ, đua xe Mario Kart / luge kart), <strong>vườn cà phê Mê Linh</strong> (xem rang xay, ngắm thung lũng) và một khu vườn hoa như Fresh Garden hoặc Dalat Flower Highland. Đón khoảng 11:30–12:00, về khoảng 17:00.</p>
<ul><li><strong>Hợp với:</strong> nhóm bạn trẻ, gia đình có trẻ thích trò chơi.</li>
<li><strong>Lưu ý:</strong> đây là khu vui chơi và vườn cảnh có bán vé, không phải điểm thiên nhiên hoang sơ. iVIVU ghi tour khuyến nghị người đủ sức khỏe, không bị hen suyễn (do đua xe).</li>
<li><strong>Thay thế nhẹ nhàng hơn:</strong> buổi chiều đi <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a> ngắm hoàng hôn bằng xe riêng, hoặc dạo <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>, <a href="../ga-da-lat/index.html">ga Đà Lạt</a> rồi tối ra <a href="../cho-dem-da-lat/index.html">chợ đêm</a>.</li></ul>

<h2 id="t5">Tour đêm và tour sáng sớm</h2>
<p><strong>Buổi tối:</strong></p>
<ul><li><strong>Giao lưu văn hóa cồng chiêng</strong> – khoảng 300.000 đ có xe đưa đón, đón khoảng 18:00, về khoảng 21:00: xem biểu diễn, uống rượu cần, ăn thịt nướng, múa xoang quanh lửa. Đọc thêm về ý nghĩa và cách tham dự tôn trọng: <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">cồng chiêng Tây Nguyên ở Lâm Đồng</a>. Trên Klook, một chương trình cồng chiêng chỉ được 3,2/5 (26 đánh giá, có khách phàn nàn đón trễ) – nên hỏi rõ giờ đón và nơi biểu diễn.</li>
<li><strong><a href="../food-tour-da-lat/index.html">Food tour đêm</a></strong> – đi bộ hoặc xe máy qua 5–7 quán, khoảng 25–36 USD.</li></ul>
<p><strong>Sáng sớm:</strong></p>
<ul><li><strong><a href="../tour-san-may-da-lat/index.html">Tour săn mây</a></strong> – đón khoảng 4:00–5:00, ngắm bình minh, ăn sáng, về trước trưa; trên GetYourGuide các tour 4–4,5 tiếng khoảng 30–44 USD.</li>
<li><strong>Chèo SUP/kayak hồ Tuyền Lâm</strong> lúc bình minh hoặc hoàng hôn – khoảng 20 USD, 3 tiếng (xem <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt</a>).</li></ul>

<h2 id="t6">Xe riêng có tài xế nửa ngày</h2>
<p>Đi nhóm 3–6 người, thuê xe riêng 4 tiếng thường đáng hơn tour ghép: tự chọn điểm, không chờ đoàn.</p>
<div class="tblwrap"><table><thead><tr><th>Dịch vụ (nguồn)</th><th>Giá</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Xe 4 chỗ có tài xế, nửa ngày 4 tiếng (Hoi An Express, bán trên Expedia 12/2026)</td><td>43 USD/xe (≈1.100.000 đ)</td><td>Có xe 7 chỗ, 16 chỗ; gồm phí đường; tài xế nói tiếng Việt, tiếng Anh cơ bản; chưa gồm vé, ăn trưa, hướng dẫn viên</td></tr>
<tr><td>Da Lat City Car Service 4 tiếng (Klook)</td><td>Từ khoảng 26 USD (giá “từ”, trang không tách theo loại xe)</td><td>4,9/5 (600 đánh giá); quá giờ tài xế tính 120.000 đ/giờ</td></tr>
<tr><td>Xe riêng + hướng dẫn viên tiếng Anh, 5 tiếng (Mui Ne Explorer)</td><td>78 USD/nhóm 1–2 người, 83 USD nhóm 3–5</td><td>Lịch: Robin Hill – Trúc Lâm – Tuyền Lâm – Dinh Bảo Đại – vườn hoa; chưa gồm vé</td></tr>
</tbody></table></div>
<p>Gọi thẳng nhà xe địa phương (bảng ở <a href="#t9">cuối bài</a>) thường có giá đồng rõ ràng hơn; so thêm giá ở bài <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>. Nhớ hỏi: giá đã gồm xăng, phí đậu xe chưa, quá giờ tính bao nhiêu.</p>

<h2 id="t7">Tự đi nửa ngày thay vì đi tour</h2>
<p>Đà Lạt nhỏ, nhiều điểm gần nhau – tự đi nửa ngày khá dễ nếu có xe máy hoặc gọi taxi:</p>
<ul><li><strong>Trung tâm (đi bộ được):</strong> hồ Xuân Hương → chợ Đà Lạt → ga Đà Lạt (cách hồ khoảng 1 km), tối chợ đêm.</li>
<li><strong>Phía nam:</strong> cáp treo Robin Hill → Thiền viện Trúc Lâm → hồ Tuyền Lâm → thác Datanla, gom quanh đèo Prenn.</li>
<li><strong>Phía đông, sáng sớm:</strong> đồi chè Cầu Đất lúc bình minh.</li></ul>
<p>Chi tiết từng tuyến, khoảng cách và giờ: <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt theo thời gian</a>. Phương tiện: <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a>, <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>, hoặc xe buýt 2 tầng ngắm phố (Traveloka ghi vé từ 130.000 đ – xem <a href="../xe-buyt-da-lat/index.html">xe buýt Đà Lạt</a>).</p>
<p><strong>Nên đi tour khi:</strong> không đi xe máy được, muốn có người dẫn nói tiếng Anh, hoặc tour gồm hoạt động khó tự đặt (cồng chiêng, đua xe). <strong>Nên tự đi khi:</strong> đi 2–4 người có xe, muốn chậm rãi chụp ảnh.</p>

<h2 id="t8">Mẹo chọn tour nửa ngày</h2>
<ul><li><strong>Hỏi rõ giá đã gồm vé nào</strong> – đây là chỗ chênh lệch lớn nhất giữa các tour.</li>
<li><strong>Hỏi nơi đón:</strong> hầu hết chỉ đón miễn phí trong trung tâm; ngoài trung tâm có phụ phí.</li>
<li><strong>Buổi chiều mùa mưa</strong> (khoảng tháng 5 – 10) hay mưa sau trưa – ưu tiên tour buổi sáng, mang áo mưa.</li>
<li><strong>Đêm Đà Lạt lạnh</strong>, nhất là tháng 12 – 2: tour cồng chiêng, food tour nhớ mặc ấm.</li>
<li><strong>Trẻ em:</strong> các trang thường tính theo chiều cao (ví dụ 0,9–1,2 m nửa giá, dưới 0,9 m miễn phí) – mỗi nơi một mốc, hỏi trước.</li>
<li><strong>Đặt trước 1 ngày</strong>, cuối tuần và lễ Tết sớm hơn; đọc điều kiện hủy (trang quốc tế thường cho hủy miễn phí trước 24 giờ).</li></ul>

<h2 id="t9">Đơn vị tổ chức tour nửa ngày ở Đà Lạt</h2>
<p><strong>Công ty tour có tour ghép nửa ngày</strong> (số điện thoại lấy từ trang chính thức của đơn vị):</p>
''' + dv_table(DV) + '''
<p><strong>Xe riêng có tài xế đi tour theo ý khách</strong> (dữ liệu từ trang doanh nghiệp trên Google Maps):</p>
''' + table(TOUR) + '''
<p class="note">LaDo chưa mở trang Google Maps của Lâm Đồng Tours và Hoa Đà Lạt Travel để kiểm số sao. Trước khi đặt, tìm tên đơn vị trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, đọc đánh giá “Mới nhất”. Muốn tìm thêm: gõ “tour Đà Lạt nửa ngày” hoặc “Dalat half day tour” trên Google Maps, chọn nơi nhiều đánh giá gần đây.</p>
'''
FAQ = [
 ('Tour Đà Lạt nửa ngày giá bao nhiêu?','Theo trang các đơn vị và trang đặt tour (7–12/2026): tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đồng/người, buổi chiều Mongo Land – Mario Kart khoảng 499.000–535.000 đồng, tour tối giao lưu cồng chiêng khoảng 300.000 đồng. Giá thường chưa gồm nhiều vé tham quan và máng trượt.'),
 ('Tour Đà Lạt nửa ngày buổi sáng đi những đâu?','Tuyến phổ biến: thác Datanla, Đường hầm đất sét và Crazy House; đón khoảng 8:00–8:30, về khoảng 12:30–13:00.'),
 ('Tour Đà Lạt nửa ngày buổi chiều đi những đâu?','Thường là Mongo Land (đua xe Mario Kart / luge kart), vườn cà phê Mê Linh và một khu vườn hoa như Fresh Garden; đón khoảng 11:30–12:00, về khoảng 17:00.'),
 ('Đà Lạt có tour buổi tối không?','Có: giao lưu văn hóa cồng chiêng (khoảng 300.000 đồng, khoảng 18:00–21:00, có xe đưa đón) và food tour đêm đi bộ hoặc xe máy (khoảng 25–36 USD).'),
 ('Thuê xe riêng đi Đà Lạt nửa ngày bao nhiêu tiền?','Trên các trang quốc tế, xe có tài xế 4 tiếng từ khoảng 26–43 USD/xe, chưa gồm vé và ăn uống. Gọi thẳng nhà xe địa phương để có giá đồng, hỏi rõ quá giờ tính bao nhiêu.'),
 ('Giá tour nửa ngày Đà Lạt đã gồm vé tham quan chưa?','Thường chỉ gồm một phần. Ví dụ tour buổi sáng gồm vé Crazy House nhưng chưa gồm vé Datanla, máng trượt và Đường hầm đất sét; tour chiều chưa gồm Mario Kart. Hỏi rõ trước khi đặt.'),
 ('Nên đi tour nửa ngày hay tự đi?','Không đi xe máy được hoặc cần người dẫn nói tiếng Anh thì đi tour. Nhóm 2–4 người có xe thì tự đi theo lịch trình gom điểm gần nhau sẽ thoải mái và thường rẻ hơn.'),
 ('Trẻ em đi tour nửa ngày Đà Lạt tính giá thế nào?','Thường tính theo chiều cao: một đơn vị ghi trẻ 0,9–1,2 m bằng 50% giá, dưới 0,9 m miễn phí; Klook ghi trẻ từ 1,1 m trả giá người lớn. Mỗi nơi một mốc, cần hỏi trước.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('lich-trinh-da-lat','Lịch trình Đà Lạt theo thời gian'),('food-tour-da-lat','Food tour Đà Lạt'),
        ('tour-san-may-da-lat','Tour săn mây Đà Lạt'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Lâm Đồng Tours – Tour nửa ngày buổi sáng Datanla – Đường hầm đất sét – Crazy House (giá, giờ, gồm gì; sửa 16/7/2026)','https://lamdongtours.com/tour-da-lat/tour-datanla-duong-ham-dat-set-crazy-house/'),
       ('Lâm Đồng Tours – Bảng giá tour Đà Lạt (nửa ngày sáng, chiều, cồng chiêng; 26/10/2026)','https://lamdongtours.com/kinh-nghiem-du-lich-da-lat/bang-gia-tour-du-lich-da-lat/'),
       ('iVIVU – Tour Đà Lạt dưới 1 triệu đồng (tour nửa ngày sáng, chiều; 11/2026)','https://www.ivivu.com/blog/2026/11/tour-da-lat-duoi-1-trieu-dong-thu-kham-pha-thanh-pho-ngan-hoa-theo-cach-moi/'),
       ('Klook – Datanla Alpine Coaster & Clay Tunnel Half-day City Highlights Tour','https://www.klook.com/activity/170587-da-lat-half-day-city-tour-datanla-alpine-coaster-crazy-house-clay-tunnel'),
       ('GetYourGuide – Dalat tours (tour nửa ngày Mongo Land, săn mây, SUP; 12/2026)','https://www.getyourguide.com/dalat-l976/'),
       ('Viator – Dalat Half-Day Morning / Afternoon – Rainbow Slide & Go kart','https://www.viator.com/en-SG/tours/Da-Lat/Dalat-Countryside-Tours/d60461-191527P6'),
       ('Traveloka – Tour Đà Lạt nửa ngày (cồng chiêng, xe buýt 2 tầng)','https://www.traveloka.com/vi-vn/activities/find/tour-da-lat-nua-ngay'),
       ('Pelago – Gong Culture in The Highland of Da Lat, Night Tour (giờ, nội dung)','https://www.pelago.com/vi/activity/pqyxodxh2-gong-culture-in-the-highland-of-da-lat-night-tour-da-lat'),
       ('Klook – Gongs Show half day tour Da Lat (đánh giá)','https://www.klook.com/activity/12588-gongs-show-cong-chieng-show-half-day-tour-da-lat/'),
       ('Expedia – Car Hire & Driver: Half Day Da Lat City Tour (Hoi An Express)','https://www.expedia.com/things-to-do/car-hire-driver-half-day-da-lat-city-tour.a2274007.activity-details'),
       ('Klook – Private Car Charter in Da Lat City','https://www.klook.com/activity/70215-pivate-city-transfer-dalat/?aid=312'),
       ('Mui Ne Explorer – Dalat Half Day City Tour (xe riêng + hướng dẫn viên)','https://muine-explorer.com/en/tour/tours-from-dalat/dalat-half-day-city-tour.html'),
       ('Hoa Đà Lạt Travel – Tour Đà Lạt (hotline)','https://hoadalattravel.vn/tour-da-lat/')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đ, buổi chiều Mongo Land khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng; vé chưa gồm, danh sách đơn vị.'
PLAN_OLD = '- [ ] tour-da-lat-nua-ngay – "tour đà lạt nửa ngày" (cụm C; city tour buổi sáng/chiều, tour đêm)\n'
PLAN_NEW = ('- [x] tour-da-lat-nua-ngay – "tour đà lạt nửa ngày" (phụ: giá, buổi sáng đi đâu, buổi chiều đi đâu, tour buổi tối, xe riêng nửa ngày, gồm vé chưa, tour hay tự đi, trẻ em) (21/12/2026) – '
            'giá từ Lâm Đồng Tours (7 và 10/2026), iVIVU (11/2026), Klook, GetYourGuide, Viator, Traveloka, Expedia, Mui Ne Explorer; danh sách: 2 công ty tour (số từ trang chính thức, chưa kiểm Google Maps) + bảng TOUR xe riêng đã có: '
            'vòng Chrome nên tìm “tour Đà Lạt nửa ngày” trên Google Maps và thêm số sao; chưa có chi tiết lịch trình tour chiều 499.000 đ của Lâm Đồng Tours\n')
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['tour-da-lat-1-ngay', 'lich-trinh-da-lat', 'food-tour-da-lat'], plan_old=PLAN_OLD, plan_new=PLAN_NEW)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/food-tour-da-lat/index.html">Food tour Đà Lạt</a></h3><p>Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người, xe máy khoảng 32 USD; món ăn, tự đi food tour 1 ngày.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt nửa ngày</a></h3><p>Tour ghép sáng khoảng 450.000–482.000 đ, chiều khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng.</p></div>')
    open(p, 'w').write(s)
    a = 'Mê ăn uống: <a href="../food-tour-da-lat/index.html">food tour Đà Lạt – tour ẩm thực đêm đi bộ, đi xe máy, tự đi ăn 1 ngày</a>.</p>'
    b = a + '\n<p>Chỉ có một buổi: <a href="../tour-da-lat-nua-ngay/index.html">tour Đà Lạt nửa ngày – tour sáng, chiều, tour đêm, xe riêng 4 tiếng</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../food-tour-da-lat/index.html">Food tour Đà Lạt</a></h3><p>Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đ), xe máy khoảng 32 USD, gói cả ngày từ 400.000 đ; món ăn, tự đi food tour 1 ngày, ăn chay.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt nửa ngày</a></h3><p>Tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đ, buổi chiều Mongo Land khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng; vé chưa gồm, tour hay tự đi.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
