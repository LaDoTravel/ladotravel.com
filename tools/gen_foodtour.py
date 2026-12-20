import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'food-tour-da-lat'; DATE = '2026-12-20'
H1 = 'Food tour Đà Lạt 2026 – giá tour ẩm thực đêm đi bộ, đi xe máy, ăn những món gì, tự đi food tour 1 ngày và danh sách đơn vị'
TITLE = 'Food tour Đà Lạt 2026: giá tour ẩm thực đêm, món ăn, tự đi | LaDo'
DESC = ('Food tour Đà Lạt 2026: tour ẩm thực đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đ), đi xe máy khoảng 32 USD, tour cả ngày từ 400.000 đ; '
        'ăn những món gì, đi bộ hay xe máy, tự đi food tour 1 ngày khoảng 300.000–500.000 đ, ăn chay, mẹo và danh sách đơn vị.')
LEDE = ('<strong>Food tour Đà Lạt</strong> (tour ẩm thực Đà Lạt) là một buổi đi ăn có người địa phương dẫn: thường bắt đầu lúc chiều tối, đi bộ hoặc ngồi sau xe máy qua 5–7 quán nhỏ, '
        'nếm bánh tráng nướng, bánh căn, bánh mì xíu mại, kem bơ, sữa đậu nành nóng… và nghe kể chuyện từng món. '
        'Theo trang các đơn vị và trang đặt tour (xem 11–12/2026), tour đêm đi bộ khoảng <strong>25–36 USD/người</strong> (≈650.000–940.000 đồng), tour xe máy khoảng <strong>32 USD</strong>; '
        'tự đi ăn theo lịch gợi ý tốn khoảng <strong>300.000–500.000 đồng/người/ngày</strong>. Bài này so giá, kể một buổi food tour diễn ra thế nào, gợi ý lịch tự đi và danh sách đơn vị để bạn liên hệ thẳng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá food tour Đà Lạt 2026'),('t3','Một buổi food tour đêm diễn ra thế nào'),('t4','Food tour Đà Lạt ăn những món gì'),
       ('t5','Đi bộ hay đi xe máy'),('t6','Tự đi food tour Đà Lạt 1 ngày'),('t7','Ăn chay, dị ứng, trẻ em'),('t8','Mẹo đi food tour Đà Lạt'),
       ('t9','Đơn vị tổ chức food tour ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=food+tour+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# (tên, mô tả, khu vực/địa chỉ, điện thoại, nguồn)
FOOD = [
    ('Dalat Food Tour Adventure – Taste of Dalat', 'Food tour đi bộ buổi tối (bán trên Viator/Tripadvisor từ khoảng 34–36 USD); hướng dẫn viên nói tiếng Anh',
     'Hẻm 1 Trần Phú, phường Xuân Hương – Đà Lạt', '+84 987 639 053', 'Google Maps 4,9★ (18 đánh giá), xem qua Wanderlog 12/2026'),
    ('Rew Rew Adventures (Công ty TNHH Du Lịch Rew Rew)', 'Evening Walking Food Tour 25 USD/người, 18:00–22:00 hằng tối; nhận tour riêng, nhóm nhỏ',
     'C32 Hoàng Văn Thụ – Đà Lạt', '+84 387 374 373', 'Hotline trên trang chính thức của đơn vị (12/2026)'),
    ('Hoa Đà Lạt Travel – food tour “Ăn Hết Đà Lạt”', 'Food tour cả ngày 06:00–22:00, đón khách sạn trong trung tâm; có gói thiết kế riêng',
     'Hẻm 503 Nguyên Tử Lực, phường Lâm Viên – Đà Lạt', '+84 961 246 379', 'Số đặt dịch vụ trên trang chính thức của đơn vị (12/2026)'),
]


def food_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name.split(' (')[0].split(' – ')[0] + ' ' + addr).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt</a>, <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>. Chỉ muốn biết nên ăn gì: <a href="../an-gi-o-da-lat/index.html">Ăn gì ở Đà Lạt</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">đơn vị tổ chức kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Food tour đêm đi bộ</td><td>Khoảng 25–36 USD/người (≈650.000–940.000 đ); 3–4 tiếng, bắt đầu khoảng 17:30–18:00; đi bộ khoảng 2–4 km</td></tr>
<tr><td>Food tour đêm bằng xe máy</td><td>Khoảng 32 USD/người (≈820.000 đ) trên một trang đặt tour; 3,5–4 tiếng, thường đón tại khách sạn, có ghé chỗ ngắm thành phố về đêm</td></tr>
<tr><td>Food tour cả ngày (tiếng Việt)</td><td>Một đơn vị địa phương niêm yết gói thiết kế riêng 400.000 đ, gói trọn ngày ghi 750.000–950.000 đ/khách (trang ghi hai mức – hỏi lại khi đặt)</td></tr>
<tr><td>Tự đi food tour 1 ngày</td><td>Khoảng 300.000–500.000 đ/người tùy số món (theo Đất Việt Tour, 3/2026)</td></tr>
<tr><td>Món hay có</td><td>Bánh tráng nướng, bánh căn, bánh mì xíu mại, bánh ướt lòng gà, nem nướng, kem bơ, chè, sữa đậu nành nóng</td></tr>
<tr><td>Nên đặt trước</td><td>1–2 ngày (cuối tuần, lễ Tết nên sớm hơn); khách đi một mình có nơi phụ thu</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “food tour Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ trang các đơn vị và trang đặt tour (ghi ở Nguồn tham khảo), xem tháng 11–12/2026. Giá USD quy đổi khoảng 26.000 đ/USD để dễ so – hỏi lại giá đồng khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá food tour Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Tour (nguồn)</th><th>Giá người lớn</th><th>Thời lượng, giờ</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Evening Walking Food Tour – Rew Rew (trang đơn vị)</td><td>25 USD (≈650.000 đ)</td><td>Khoảng 4 tiếng, 18:00 – 22:00, hằng tối</td><td>Đi bộ 2–4 km; gồm hướng dẫn viên tiếng Anh, các món trong lịch trình, nước suối; chưa gồm đồ gọi thêm, tiền tip</td></tr>
<tr><td>Dalat Street Food Tour – Taste of Dalat (bán trên Viator)</td><td>Từ 36 USD (≈940.000 đ); trang khác ghi 34 USD</td><td>Khoảng 3 tiếng, từ 17:30</td><td>Đi bộ, gặp ở khu trung tâm; đồ uống, bia tính thêm; 257 đánh giá 5,0 trên Viator (trang tổng hợp, 10/2025)</td></tr>
<tr><td>Night Food Tasting &amp; Sightseeing by Scooter (Klook)</td><td>31,65 USD (≈820.000 đ)</td><td>4 tiếng</td><td>Ngồi sau xe tay ga, hơn 5 món kèm đồ uống, ghé đồi ngắm thành phố về đêm; 32 đánh giá 5,0</td></tr>
<tr><td>Street Food Tasting by Motorbike – Hoi An Express (Musement)</td><td>Trang không hiện giá</td><td>3,5 tiếng</td><td>Đón trả khách sạn trung tâm, có bảo hiểm, nước suối; tối thiểu 2 người lớn; hủy miễn phí trước 24 giờ</td></tr>
<tr><td>“Ăn Hết Đà Lạt” – Hoa Đà Lạt Travel (trang đơn vị)</td><td>Gói thiết kế riêng 400.000 đ; gói trọn ngày ghi 750.000 đ và 950.000 đ/khách</td><td>06:00 – khoảng 22:00</td><td>Ăn sáng, trưa, chiều, tối và chợ đêm; đón khách sạn nội thành (sân bay, bến xe phụ phí); chưa gồm thuế phí – hỏi rõ gồm xe hay không</td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> tour đi bộ rẻ hơn tour xe máy vì không tốn xe và tài xế. Khi so, hỏi: bao nhiêu món (thường 5–7), đã gồm nước uống chưa, có đón khách sạn không, nhóm bao nhiêu người, có phụ thu khách đi một mình không (một trang ghi phụ thu 10 USD). Tour bán trên trang quốc tế thường đắt hơn đặt thẳng với đơn vị.</p>

<h2 id="t3">Một buổi food tour đêm diễn ra thế nào</h2>
<ol><li><strong>Khoảng 17:30–18:00</strong> gặp hướng dẫn viên ở khu trung tâm (hoặc được đón ở khách sạn nếu đi xe máy).</li>
<li><strong>5–7 điểm dừng</strong>, mỗi điểm 15–30 phút: quán gia đình, xe đẩy ven dốc, hẻm nhỏ khách lạ khó tự tìm. Hướng dẫn viên gọi món, chỉ cách ăn và kể nguồn gốc món.</li>
<li><strong>Đi bộ giữa các quán</strong> qua phố dốc – Đà Lạt nhiều dốc nên tour đi bộ khá “tiêu cơm”; tour xe máy thường ghé thêm một đồi nhìn thành phố lên đèn.</li>
<li><strong>Kết thúc khoảng 21:00–22:00</strong> bằng món ngọt hoặc ly sữa đậu nành nóng, gần <a href="../cho-dem-da-lat/index.html">chợ đêm Đà Lạt</a> để bạn đi dạo tiếp.</li></ol>
<p>Thực đơn và quán thay đổi theo ngày, theo hướng dẫn viên – đây là điều các đơn vị đều ghi rõ, không phải lịch cố định.</p>

<h2 id="t4">Food tour Đà Lạt ăn những món gì</h2>
<p>Các món xuất hiện nhiều nhất trong mô tả tour và nhận xét của khách:</p>
<ul><li><strong>Bánh tráng nướng</strong> – “pizza Đà Lạt”, gần như tour nào cũng có.</li>
<li><strong>Bánh căn</strong> chấm nước xíu mại hoặc nước mắm.</li>
<li><strong>Bánh mì xíu mại</strong> – chén xíu mại nóng chấm bánh mì, món ăn sáng nhưng tour đêm vẫn hay ghé.</li>
<li><strong>Bánh ướt lòng gà</strong>, <strong>nem nướng</strong>, <strong>bánh bèo</strong>, có tour thêm cà ri vịt, xôi.</li>
<li><strong>Kem bơ</strong>, <strong>chè</strong>, <strong>sữa đậu nành nóng</strong> (vị đậu xanh, đậu phộng, bắp, mè) kèm bánh ngọt.</li>
<li>Tour xe máy hoặc tour “thử thách” có nơi cho nếm trứng vịt lộn, cà phê muối.</li></ul>
<p>Muốn đọc kỹ từng món và giờ ăn hợp lý: <a href="../an-gi-o-da-lat/index.html">Ăn gì ở Đà Lạt – món nên thử</a>; mua làm quà: <a href="../dac-san-da-lat-lam-qua/index.html">đặc sản Đà Lạt làm quà</a>.</p>

<h2 id="t5">Đi bộ hay đi xe máy</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Food tour đi bộ</th><th>Food tour xe máy</th></tr></thead><tbody>
<tr><td>Giá</td><td>Rẻ hơn (khoảng 25–36 USD)</td><td>Cao hơn chút (khoảng 32 USD trở lên), thường gồm đón khách sạn</td></tr>
<tr><td>Phạm vi</td><td>Trung tâm, quanh chợ Đà Lạt, hẻm gần đó</td><td>Rộng hơn, thêm điểm ngắm thành phố về đêm</td></tr>
<tr><td>Hợp với</td><td>Người thích dạo phố, nhóm có trẻ lớn</td><td>Người ngại leo dốc, muốn xem nhiều khu hơn</td></tr>
<tr><td>Lưu ý</td><td>Mang giày êm, phố dốc</td><td>Mặc ấm, đội mũ bảo hiểm đơn vị phát; Đà Lạt đêm lạnh, có thể mưa</td></tr>
</tbody></table></div>

<h2 id="t6">Tự đi food tour Đà Lạt 1 ngày</h2>
<p>Không cần đi tour vẫn ăn ngon được – chỉ cần biết món nào ăn giờ nào. Lịch dưới đây dựa trên các quán Đất Việt Tour giới thiệu (3/2026, ghi địa chỉ); giờ mở cửa mỗi quán khác nhau, hãy xem trên Google Maps trước khi đi:</p>
<ul><li><strong>Sáng:</strong> bánh căn (Bánh căn Nhà Chung – 1 đường Nhà Chung), bánh canh bột lọc (Xuân An – 15b Nhà Chung), mì Quảng (Mì Quảng Cô Ba – 4/2 Hoàng Văn Thụ) hoặc bánh mì xíu mại.</li>
<li><strong>Trưa:</strong> bún bò Huế, bánh bèo, bánh lọc (Ẩm thực Huế Chú Hồ – 60 Lý Tự Trọng) hoặc lẩu bò (Lẩu bò Phan Rang – 1B Hoàng Văn Thụ).</li>
<li><strong>Chiều:</strong> bánh tráng nướng, xắp xắp, yaourt, kem bơ, donut (Donut Quấn Quýt – 172/3 Nguyễn Văn Trỗi).</li>
<li><strong>Tối:</strong> lẩu gà lá é, lẩu cá tầm, nem nướng hoặc đồ nướng; ăn chay có Chay Station (hẻm 15 Lương Thế Vinh).</li>
<li><strong>Khuya:</strong> dạo <a href="../cho-dem-da-lat/index.html">chợ đêm</a>, ly sữa đậu nành nóng.</li></ul>
<p>Chi phí cả ngày khoảng <strong>300.000–500.000 đồng/người</strong> tùy số món. Đi xa trung tâm thì <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> hoặc gọi <a href="../taxi-da-lat/index.html">taxi</a>; đậu xe gọn, không chiếm lề đường quanh chợ.</p>

<h2 id="t7">Ăn chay, dị ứng, trẻ em</h2>
<ul><li><strong>Ăn chay, dị ứng:</strong> các món tour thường có thịt heo, hải sản, trứng và được nướng chung bếp – một đơn vị ghi rõ điều này. Báo trước khi đặt để đơn vị đổi món hoặc từ chối nếu không đáp ứng được.</li>
<li><strong>Trẻ em:</strong> chính sách mỗi nơi một khác, nhiều trang không ghi. Tour đi bộ thường hợp trẻ lớn đi được 2–4 km dốc; tour xe máy hỏi kỹ về chỗ ngồi, mũ bảo hiểm cho trẻ.</li>
<li><strong>Dạ dày yếu:</strong> nói với hướng dẫn viên để bỏ món lạ (lòng, trứng vịt lộn), xin phần nhỏ.</li></ul>

<h2 id="t8">Mẹo đi food tour Đà Lạt</h2>
<ul><li><strong>Đừng ăn tối trước</strong> – 5–7 món cộng lại là một bữa no.</li>
<li><strong>Mặc ấm:</strong> tối Đà Lạt lạnh, nhất là <a href="../da-lat-thang-12/index.html">tháng 12</a> – <a href="../da-lat-thang-2/index.html">tháng 2</a>; mang áo mưa mỏng mùa mưa (khoảng tháng 5 – 10).</li>
<li><strong>Giày êm, bám tốt:</strong> phố dốc, có đoạn bậc thang.</li>
<li><strong>Mang tiền mặt lẻ</strong> cho đồ gọi thêm, tiền tip (không bắt buộc).</li>
<li><strong>Chọn đơn vị</strong> có nhiều đánh giá gần đây trên Google Maps, đọc nhận xét “Mới nhất”; hỏi rõ giá đã gồm gì trước khi chuyển cọc.</li>
<li><strong>Khách nước ngoài:</strong> các tour đêm trong bảng trên có hướng dẫn viên nói tiếng Anh.</li></ul>

<h2 id="t9">Đơn vị tổ chức food tour ở Đà Lạt</h2>
<p>Danh sách dưới đây lấy từ trang chính thức của đơn vị hoặc trang Google Maps (qua Wanderlog) – gọi hỏi lịch, giá và món trước khi đặt:</p>
''' + food_table(FOOD) + '''
<p class="note">LaDo chưa mở từng đơn vị trên Google Maps để kiểm số sao (trừ Taste of Dalat, số liệu Google qua Wanderlog). Trước khi đặt, tìm tên đơn vị trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, xem đánh giá mới nhất. Nếu thông tin chưa đúng hoặc đơn vị muốn cập nhật, nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a>.</p>
<p>Muốn tìm thêm: mở Google Maps gõ “food tour Đà Lạt” hoặc “street food tour Dalat”, chọn nơi có nhiều đánh giá gần đây.</p>
'''
FAQ = [
 ('Food tour Đà Lạt giá bao nhiêu?','Theo trang các đơn vị và trang đặt tour (11–12/2026): food tour đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đồng), tour bằng xe máy khoảng 32 USD (≈820.000 đồng); một đơn vị địa phương có gói cả ngày thiết kế riêng 400.000 đồng, gói trọn ngày ghi 750.000–950.000 đồng/khách.'),
 ('Food tour Đà Lạt ăn những món gì?','Thường có bánh tráng nướng, bánh căn, bánh mì xíu mại, bánh ướt lòng gà, nem nướng, bánh bèo, kem bơ, chè và sữa đậu nành nóng; có tour thêm cà ri vịt, xôi, trứng vịt lộn, cà phê muối. Thực đơn đổi theo ngày.'),
 ('Tự đi food tour Đà Lạt 1 ngày hết bao nhiêu tiền?','Khoảng 300.000–500.000 đồng/người tùy số món (theo Đất Việt Tour, 3/2026), chưa tính tiền đi lại.'),
 ('Food tour Đà Lạt đi bộ hay đi xe máy tốt hơn?','Đi bộ rẻ hơn, hợp người thích dạo phố trung tâm (2–4 km, nhiều dốc). Xe máy đi được xa hơn, có ghé chỗ ngắm thành phố về đêm, thường đón tại khách sạn, giá cao hơn chút.'),
 ('Food tour Đà Lạt mấy giờ bắt đầu?','Tour đêm thường bắt đầu khoảng 17:30–18:00 và kết thúc khoảng 21:00–22:00; tour ẩm thực cả ngày bắt đầu từ 6:00 sáng.'),
 ('Ăn chay có đi food tour Đà Lạt được không?','Được nếu báo trước: món tour thường có thịt heo, hải sản, trứng và nướng chung bếp, nên cần đơn vị đổi món. Tự đi thì Đà Lạt có nhiều quán chay, ví dụ Chay Station (hẻm 15 Lương Thế Vinh).'),
 ('Food tour Đà Lạt có cần đặt trước không?','Nên đặt trước 1–2 ngày, cuối tuần và lễ Tết đặt sớm hơn. Có tour yêu cầu tối thiểu 2 người lớn; khách đi một mình có nơi phụ thu.'),
 ('Có food tour Đà Lạt cho khách nước ngoài không?','Có. Các tour đêm đi bộ và xe máy trong bài có hướng dẫn viên nói tiếng Anh, đặt được qua trang đơn vị hoặc các trang như Viator, Klook.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('an-gi-o-da-lat','Ăn gì ở Đà Lạt'),('cho-dem-da-lat','Chợ đêm Đà Lạt'),
        ('tour-mao-hiem-da-lat','Tour mạo hiểm Đà Lạt'),('dac-san-da-lat-lam-qua','Đặc sản Đà Lạt làm quà'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Rew Rew Adventures – Da Lat Evening Walking Food Tour (giá, giờ, gồm gì, hotline)','https://rewrew.vn/food-tour-dalat/'),
       ('Hoa Đà Lạt Travel – Food tour Đà Lạt “Ăn Hết Đà Lạt” (giá, lịch, hotline)','https://hoadalattravel.vn/food-tour-da-lat/'),
       ('Klook – Da Lat Night Food Tasting & Sightseeing Tour by Scooter','https://www.klook.com/activity/170012-da-lat-night-local-food-tour-by-scooter/'),
       ('Musement – Street Food Tasting Experience in Da Lat by Motorbike','https://www.musement.com/uk/da-lat/street-food-tasting-experience-in-da-lat-by-motorbike-442025'),
       ('Travelers Universe – Dalat Street Food Tour (giá Viator, giờ, số đánh giá; 10/2025)','https://www.travelersuniverse.com/dalat-street-food-tour/'),
       ('Wanderlog – Dalat Food Tour Adventure – Taste of Dalat (dữ liệu Google Maps)','https://wanderlog.com/place/details/1804820/dalat-food-tour-adventure-taste-of-dalat'),
       ('Đất Việt Tour – Food tour Đà Lạt 2026 (quán, địa chỉ, chi phí; 19/3/2026)','https://datviettour.com.vn/tin-tuc/food-tour-da-lat-2026-bi-kip-an-ngon-tai-da-lat'),
       ('Grantourismo – Dalat Street Food Tour (món, điểm dừng)','https://grantourismotravels.com/dalat-street-food-tour/')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đ), xe máy khoảng 32 USD; ăn những món gì, đi bộ hay xe máy, tự đi food tour 1 ngày, ăn chay, danh sách đơn vị.'
if 'publish' in sys.argv:
    PLAN_ANCHOR = '\n\nCỤM D – THUÊ ĐỒ, CHỤP ẢNH'
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ke-hoach', 'thien-nhien-da-lat.md')
    s = open(p).read(); assert s.count(PLAN_ANCHOR) == 1
    s = s.replace(PLAN_ANCHOR, '\n- [ ] food-tour-da-lat – tạm' + PLAN_ANCHOR, 1); open(p, 'w').write(s)
    publish(SLUG, DATE, H1, CARD, link_from=['tour-da-lat-1-ngay', 'an-gi-o-da-lat', 'cho-dem-da-lat'],
            plan_old='- [ ] food-tour-da-lat – tạm\n',
            plan_new='- [x] food-tour-da-lat – "food tour đà lạt" / "tour ẩm thực đà lạt" (phụ: giá, ăn những món gì, tự đi 1 ngày bao nhiêu tiền, đi bộ hay xe máy, mấy giờ, ăn chay, đặt trước, khách nước ngoài) (20/12/2026) – thêm mới khi cụm A–D đã viết hết; giá từ trang Rew Rew, Hoa Đà Lạt Travel, Klook, Viator (qua Travelers Universe 10/2025), Musement; danh sách 3 đơn vị (2 số từ trang chính thức, Taste of Dalat theo Google qua Wanderlog): vòng Chrome nên kiểm trên Google Maps (“food tour Đà Lạt”) và thêm số sao; trang Hoa Đà Lạt ghi 2 mức giá 750k/950k – nên kiểm lại\n')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-mao-hiem-da-lat/index.html">Tour mạo hiểm Đà Lạt</a></h3><p>Canyoning vượt thác Datanla khoảng 1,59–2,85 triệu đ/người, trekking Langbiang – Bidoup, SUP hồ Tuyền Lâm.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Food tour Đà Lạt</a></h3><p>Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người, xe máy khoảng 32 USD; món ăn, tự đi food tour 1 ngày.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm C
    a = 'Thích vận động: <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt – canyoning vượt thác Datanla, trekking, chèo SUP, kayak</a>.</p>'
    b = a + '\n<p>Mê ăn uống: <a href="../food-tour-da-lat/index.html">food tour Đà Lạt – tour ẩm thực đêm đi bộ, đi xe máy, tự đi ăn 1 ngày</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-mao-hiem-da-lat/index.html">Tour mạo hiểm Đà Lạt</a></h3><p>Canyoning vượt thác Datanla khoảng 1.590.000–2.850.000 đ/người, trekking Langbiang – Bidoup khoảng 1,05–1,25 triệu, SUP – kayak hồ Tuyền Lâm, độ tuổi, an toàn.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Food tour Đà Lạt</a></h3><p>Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đ), xe máy khoảng 32 USD, gói cả ngày từ 400.000 đ; món ăn, tự đi food tour 1 ngày, ăn chay.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
