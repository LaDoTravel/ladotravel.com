import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'tour-da-lat-tu-tphcm'; DATE = '2026-12-23'
H1 = 'Tour Đà Lạt từ TP.HCM 2026 – giá tour từ Sài Gòn 3 ngày 2 đêm, 3 ngày 3 đêm xe giường nằm, 4 ngày 3 đêm, tour bay, điểm đón và giá trẻ em'
TITLE = 'Tour Đà Lạt từ TP.HCM 2026: giá tour từ Sài Gòn, điểm đón | LaDo'
DESC = ('Tour Đà Lạt từ TP.HCM 2026: 3 ngày 2 đêm đi xe ban ngày khoảng 2.390.000–3.990.000 đ, 3 ngày 3 đêm xe giường nằm khoảng 2.290.000–3.430.000 đ, '
        '4 ngày 3 đêm khoảng 2.390.000–3.990.000 đ; điểm đón Sài Gòn, giờ về, tour bay, giá trẻ em, tour hay tự túc và danh sách đơn vị.')
LEDE = ('<strong>Tour Đà Lạt từ TP.HCM</strong> (tour từ Sài Gòn) là tour đón khách ở TP.HCM, đưa lên Đà Lạt khoảng 300 km theo quốc lộ 20 (xe đi khoảng 6,5–8 giờ) rồi đưa về. '
        'Có ba kiểu chính: <strong>đi xe ban ngày</strong> (3 ngày 2 đêm, 4 ngày 3 đêm), <strong>đi xe giường nằm chuyến đêm</strong> (3 ngày 3 đêm – ngủ trên xe đêm đầu, có thêm gần một ngày chơi) '
        'và <strong>tour bay</strong> tới sân bay Liên Khương. Theo trang các đơn vị (xem 12/2026), tour ghép 3 ngày 2 đêm khoảng <strong>2.390.000–3.990.000 đồng/người</strong> tùy khách sạn 2–4 sao, '
        '3 ngày 3 đêm xe giường nằm khoảng <strong>2.290.000–3.430.000 đồng</strong>. Bài này giúp bạn chọn kiểu tour, so giá, xem điểm đón ở Sài Gòn, giá trẻ em, '
        'khi nào nên tự đi xe khách, kèm danh sách đơn vị để liên hệ thẳng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt từ TP.HCM 2026'),('t3','Chọn kiểu tour: xe ngày, xe đêm hay máy bay?'),
       ('t4','Tour 3 ngày 3 đêm xe giường nằm từ Sài Gòn'),('t5','Điểm đón ở TP.HCM và giờ về'),('t6','Lịch trình mẫu'),
       ('t7','Giá trẻ em, phụ thu, hủy tour, Tết'),('t8','Tour hay tự đi xe khách?'),('t9','Đơn vị tổ chức tour Đà Lạt từ TP.HCM'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+%C4%90%C3%A0+L%E1%BA%A1t+t%E1%BB%AB+TP.HCM'

# (tên, mô tả, khu vực, điện thoại, nguồn) – số lấy từ trang chính thức của đơn vị (12/2026)
DV = [
    ('Saigon Star Travel', 'Tour ghép 3N2Đ đi xe ban ngày, khởi hành thứ 3 và thứ 6 (2.390.000–3.990.000 đ theo hạng khách sạn)',
     'Đón ở TP.HCM, Thủ Đức, Biên Hòa', '+84 907 422 717', 'Hotline trên trang tour của đơn vị (12/2026); tổng đài 1900 277 297'),
    ('AGO Tourist', 'Tour Sài Gòn – Đà Lạt 3N3Đ xe giường nằm limousine, khởi hành hằng ngày (3.430.000 đ, trang có chỗ ghi 3.680.000 đ)',
     'Đón ở điểm hẹn TP.HCM', '+84 965 968 151', 'Hotline tour trên trang chính thức của đơn vị (12/2026)'),
    ('Happy Tour', '3N3Đ xe giường nằm, khởi hành tối thứ 5 (2.490.000–2.690.000 đ), đón ở 4 điểm trong thành phố',
     'Đón ở TP.HCM', '+84 933 027 866', 'Số tư vấn trên trang tour của đơn vị (12/2026); tổng đài (028) 2242 9333'),
    ('Bazan Travel', 'Tour 3N3Đ giá đoàn, xe 45 chỗ đi đêm (2.290.000 đ, khách sạn 2 sao), khởi hành theo yêu cầu',
     'Đón ở điểm hẹn TP.HCM', '+84 902 107 107', 'Hotline trên trang tour của đơn vị (12/2026)'),
    ('Lâm Đồng Tours', 'Tour 3N3Đ đón tại Đà Lạt cho khách đi xe đêm hoặc bay (2.780.000 đ, chưa gồm vé xe/máy bay); tour bay 3N2Đ; công ty ở Đà Lạt',
     'Đón ở bến xe Đà Lạt, sân bay Liên Khương', '+84 395 720 085', 'Hotline (Zalo) trên trang chính thức của đơn vị (sửa 9/2026); số bàn 02633 703 789'),
]


def dv_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Đón ở đâu</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape(name.replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>, <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour Đà Lạt 4 ngày 3 đêm</a>, <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn – Đà Lạt</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">đơn vị kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Quãng đường</td><td>Khoảng 300 km theo quốc lộ 20 qua Bảo Lộc; xe đi khoảng 6,5–8 giờ mỗi chiều (gồm dừng nghỉ)</td></tr>
<tr><td>3 ngày 2 đêm (xe ban ngày)</td><td>Tour ghép khoảng 2.390.000–2.490.000 đ (khách sạn 2 sao), 2.890.000–2.990.000 đ (3 sao), 3.890.000–3.990.000 đ (4 sao)/người lớn; đón khoảng 5:00 ngày 1, về khoảng 19:00 ngày 3</td></tr>
<tr><td>3 ngày 3 đêm (xe giường nằm)</td><td>Khoảng 2.290.000–3.430.000 đ/người; xe đi khoảng 21:30–23:00 tối hôm trước, sáng sớm tới Đà Lạt, về TP.HCM khoảng 18:00–22:00 ngày 3</td></tr>
<tr><td>4 ngày 3 đêm</td><td>Tour ghép đi xe khoảng 2.390.000–3.990.000 đ tùy khách sạn (giá đoàn 30–45 khách); xuất phát khoảng 4:30, về khoảng 19:00 ngày 4</td></tr>
<tr><td>Tour bay</td><td>Phần dịch vụ ở Đà Lạt khoảng 2.150.000–2.650.000 đ, <em>chưa gồm vé máy bay</em> (báo riêng theo ngày bay)</td></tr>
<tr><td>Trẻ em</td><td>Thường dưới 5 tuổi miễn phí (ngủ chung bố mẹ), khoảng 5–10 tuổi tính 50–75%, từ 10–11 tuổi như người lớn – mỗi đơn vị một mốc</td></tr>
<tr><td>Hay chưa gồm</td><td>VAT (tùy đơn vị), phụ thu phòng đơn, trò chơi ngoài chương trình, thuê trang phục, tiền tip; giá đăng thường không áp dụng lễ Tết</td></tr>
<tr><td>Tìm đơn vị</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour Đà Lạt từ TP.HCM” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ trang các đơn vị tổ chức tour (ghi ở Nguồn tham khảo), xem tháng 12/2026; nhiều trang không ghi ngày cập nhật. Giá đổi theo mùa, ngày trong tuần, số khách và hạng khách sạn – gọi hỏi lại trước khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt từ TP.HCM 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Tour (nguồn)</th><th>Giá người lớn</th><th>Đi, về</th><th>Gồm / chưa gồm</th></tr></thead><tbody>
<tr><td>3N2Đ ghép, xe ban ngày, khởi hành thứ 3 và thứ 6 (Saigon Star Travel)</td><td>2.390.000 / 2.490.000 đ (2 sao); 2.890.000 / 2.990.000 đ (3 sao); 3.890.000 / 3.990.000 đ (4 sao) – giá thứ 3 / thứ 6</td><td>Đón 5:00–6:40 ở 5 điểm; rời Đà Lạt 11:00 ngày 3, về khoảng 19:00</td><td>Đã gồm VAT 8%; trang ghi giá “từ” không thống nhất – hỏi lại</td></tr>
<tr><td>3N3Đ xe giường nằm limousine, khởi hành hằng ngày (AGO Tourist)</td><td>3.430.000 đ (mục hỏi đáp của trang ghi 3.680.000 đ từ 4 khách – hỏi lại)</td><td>Đón 22:00–23:00 đêm trước; rời Đà Lạt 14:00 ngày 3, về khoảng 22:00</td><td>Gồm vé xe giường nằm khứ hồi, khách sạn 3 sao, 2 bữa sáng, 3 bữa trưa, 1 bữa tối, 1 bữa lẩu gà, vé, hướng dẫn viên, bảo hiểm. Chưa gồm VAT (xuất theo yêu cầu), phụ thu phòng đơn, tip</td></tr>
<tr><td>3N3Đ xe giường nằm, khởi hành tối thứ 5 (Happy Tour, đợt 24/12/2026)</td><td>2.490.000 đ (giường tầng trên), 2.690.000 đ (tầng dưới)</td><td>Xe đi 22:00, đón ở 4 điểm trong thành phố; ngày 3 ăn trưa ở Bảo Lộc rồi về</td><td>Gồm xe, khách sạn 2 sao (2–4 khách/phòng), 3 bữa sáng, 4 bữa chính, vé, hướng dẫn viên, bảo hiểm. Chưa gồm VAT, thuê trang phục. Phụ thu phòng đơn 400.000 đ</td></tr>
<tr><td>3N3Đ giá đoàn, xe 45 chỗ đi đêm (Bazan Travel)</td><td>2.290.000 đ</td><td>Đi 21:30 tại điểm hẹn; ngày 3 ghé thác Pongour, ăn trưa Bảo Lộc, về khoảng 18:00</td><td>Gồm xe, khách sạn 2 sao, 3 bữa sáng, 5 bữa chính, vé, hướng dẫn viên, bảo hiểm. Chưa gồm VAT 10%, tip</td></tr>
<tr><td>3N3Đ đón tại Đà Lạt – bạn tự đi xe đêm hoặc bay (Lâm Đồng Tours, sửa 9/2026)</td><td>2.780.000 đ</td><td>Đón ở bến xe hoặc sân bay Liên Khương khoảng 6:00–8:00 ngày 1; tiễn ngày 3 theo giờ thống nhất</td><td>Gồm xe tham quan, khách sạn 3 sao, các bữa theo chương trình, vé, hướng dẫn viên. Chưa gồm vé xe/máy bay TP.HCM – Đà Lạt, VAT</td></tr>
<tr><td>4N3Đ ghép, xe ban ngày (Intour)</td><td>2.390.000–2.590.000 đ (2 sao); 2.890.000–2.990.000 đ (3 sao); 3.790.000–3.990.000 đ (4 sao)</td><td>Điểm hẹn 4:30 ngày 1, về 19:00 ngày 4</td><td>Giá cho đoàn 30–45 khách; chưa gồm VAT. Chi tiết ở bài <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour 4 ngày 3 đêm</a></td></tr>
<tr><td>3N2Đ tour bay (Lâm Đồng Tours)</td><td>2.650.000 đ</td><td>Bay TP.HCM – Liên Khương</td><td>Chưa gồm vé máy bay, VAT. Chi tiết ở bài <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour 3 ngày 2 đêm</a></td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> so cùng số đêm khách sạn, cùng hạng sao và cùng số bữa ăn. Gói 3N3Đ rẻ thường là khách sạn 2 sao, phòng 2–4 khách; gói “đón tại Đà Lạt” và tour bay nhìn rẻ hơn nhưng <em>chưa có tiền đi lại</em> từ TP.HCM – cộng thêm vé xe khách (khoảng 250.000–450.000 đ/chiều cho giường nằm, limousine) hoặc vé máy bay rồi mới so.</p>

<h2 id="t3">Chọn kiểu tour: xe ngày, xe đêm hay máy bay?</h2>
<div class="tblwrap"><table><thead><tr><th>Kiểu tour</th><th>Thời gian chơi thật ở Đà Lạt</th><th>Hợp với</th></tr></thead><tbody>
<tr><td><strong>3 ngày 2 đêm, xe ban ngày</strong></td><td>Khoảng 1,5 ngày (ngày 1 và ngày 3 gần như trên xe)</td><td>Người không ngủ được trên xe, gia đình có người lớn tuổi muốn ngủ giường khách sạn</td></tr>
<tr><td><strong>3 ngày 3 đêm, xe giường nằm</strong></td><td>Gần 2,5 ngày (sáng ngày 1 đã ở Đà Lạt)</td><td>Người ngủ được trên xe, muốn tận dụng thời gian, đi cuối tuần (đi tối thứ 5/thứ 6)</td></tr>
<tr><td><strong>4 ngày 3 đêm</strong></td><td>Khoảng 2,5 ngày, nhịp thong thả</td><td>Gia đình, người muốn đi thêm Langbiang, Cầu Đất, ghé thác Pongour, Bảo Lộc</td></tr>
<tr><td><strong>Tour bay / tự bay rồi mua tour đón tại Đà Lạt</strong></td><td>Gần trọn 3 ngày</td><td>Người ít ngày phép, sợ đèo, có trẻ nhỏ; chịu chi thêm vé máy bay</td></tr>
</tbody></table></div>
<p>Sân bay Liên Khương cách trung tâm khoảng 30 km – xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">từ sân bay Liên Khương về Đà Lạt</a>. Có gói tour bay <em>không gồm xe đưa đón sân bay</em>, nên hỏi rõ. Chỉ có 2 ngày: tour “2 ngày” từ TP.HCM thường là 2 ngày 2 đêm (đi về bằng xe đêm) – xem <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>.</p>

<h2 id="t4">Tour 3 ngày 3 đêm xe giường nằm từ Sài Gòn</h2>
<p>Đây là kiểu được nhiều đơn vị ở TP.HCM bán nhất vì có thêm gần một ngày chơi mà không tốn thêm đêm khách sạn. Cách chạy chung:</p>
<ul><li><strong>Đêm trước ngày 1:</strong> xe giường nằm (limousine hoặc xe 45 chỗ) rời TP.HCM khoảng 21:30–23:00, ngủ trên xe.</li>
<li><strong>Ngày 1:</strong> sáng sớm tới Đà Lạt, ăn sáng, đi tham quan luôn (có gói đi <a href="../san-may-da-lat/index.html">săn mây</a> từ 5:00); chiều mới nhận phòng.</li>
<li><strong>Ngày 2:</strong> trọn ngày ở Đà Lạt.</li>
<li><strong>Ngày 3:</strong> trả phòng, tham quan buổi sáng, ăn trưa (nhiều gói ăn ở Bảo Lộc trên đường về), về TP.HCM khoảng 18:00–22:00.</li></ul>
<p><strong>Lưu ý:</strong> đêm đầu ngủ trên xe nên ngày 1 khá mệt – mang áo khoác, gối cổ, đồ cá nhân trong túi nhỏ. Giường tầng dưới thường đắt hơn tầng trên (một đơn vị chênh 200.000 đ). Hỏi xe là limousine giường đơn/đôi hay xe 45 chỗ thường.</p>

<h2 id="t5">Điểm đón ở TP.HCM và giờ về</h2>
<ul><li><strong>Tour đi xe ban ngày (ví dụ Saigon Star Travel):</strong> 5:00 Trung tâm Văn hóa Quận 12 (có chỗ gửi xe máy), 5:15 Pandora Trường Chinh – Tân Phú, 5:45 Nhà Văn hóa Thanh niên – Quận 1 (có chỗ gửi xe), 6:10 ngã tư Thủ Đức, 6:40 KCN Amata – Biên Hòa (có chỗ gửi xe). Ngày 3 trả lại đúng điểm đón, khoảng 19:00.</li>
<li><strong>Tour xe đêm (ví dụ Happy Tour):</strong> 22:10 siêu thị Co.opmart Thắng Lợi, 22:30 số 4 Phạm Ngọc Thạch, 22:50 cây xăng Comeco 917 đường 3/2, 23:10 cây xăng Thị Nghè 160 Xô Viết Nghệ Tĩnh; dọc quốc lộ 1A từ ngã tư Thủ Đức đến ngã tư Vũng Tàu thì hẹn với hướng dẫn viên. Về trước 22:00 thì trả dọc quốc lộ 1A, sau 22:00 trả tại điểm đón.</li>
<li>Nhiều đơn vị chỉ ghi “điểm hẹn ở TP.HCM” – hỏi rõ địa chỉ, có chỗ gửi xe máy không, đón tận nhà có phụ thu không.</li></ul>

<h2 id="t6">Lịch trình mẫu</h2>
<div class="tblwrap"><table><thead><tr><th>Ngày</th><th>3N3Đ xe giường nằm (AGO Tourist)</th><th>3N3Đ có ghé Pongour (Bazan Travel)</th></tr></thead><tbody>
<tr><td>Ngày 1</td><td>Que Garden, <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Thiền viện Trúc Lâm</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>, Puppy Farm, buffet lẩu rau</td><td>Quảng trường Lâm Viên, Thung Lũng Đèn, cánh đồng cẩm tú cầu, chùa Linh Phước, Que Garden</td></tr>
<tr><td>Ngày 2</td><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a>, chùa Linh Phước, <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest</a>, nhà thờ Domaine de Marie</td><td>Puppy Farm, nhà thờ Domaine de Marie, Happy Hill, buffet rau</td></tr>
<tr><td>Ngày 3</td><td>Quảng trường Lâm Viên, <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>, chợ Đà Lạt; 14:00 về TP.HCM</td><td><a href="../thac-pongour/index.html">Thác Pongour</a>, ăn trưa Bảo Lộc, về TP.HCM khoảng 18:00</td></tr>
</tbody></table></div>
<p>Gói đi xe ban ngày 3N2Đ thường chỉ có ngày 2 là trọn ngày ở Đà Lạt; lịch trình chi tiết xem <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>. Muốn tự lên lịch: <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm tự túc</a>.</p>

<h2 id="t7">Giá trẻ em, phụ thu, hủy tour, Tết</h2>
<ul><li><strong>Trẻ em (ví dụ):</strong> Saigon Star Travel – bé 1–4 tuổi không tính vé (gia đình tự trả chi phí phát sinh), 5–10 tuổi 75%, từ 11 tuổi như người lớn. AGO Tourist – dưới 5 tuổi miễn phí (ngủ chung bố mẹ), 5–9 tuổi 50%, từ 10 tuổi như người lớn. Lâm Đồng Tours – dưới 5 tuổi miễn phí, 5 đến dưới 11 tuổi 1.390.000 đ. Happy Tour – 5–9 tuổi 70%; bé dưới 5 tuổi muốn có ghế riêng trên xe phụ thu 800.000 đ.</li>
<li><strong>Phụ thu hay gặp:</strong> phòng đơn (ví dụ 400.000 đ ở một gói 3N3Đ), nâng hạng khách sạn, khởi hành thứ 6 (một đơn vị cao hơn 100.000 đ), khách nước ngoài (một đơn vị phụ thu 500.000 đ).</li>
<li><strong>Hủy tour (ví dụ Happy Tour):</strong> cọc 50%; đã đăng ký mà hủy thì mất cọc, hủy trước 10 ngày phạt 50%, trước 5 ngày hoặc ngày khởi hành phạt 100%, dịp lễ Tết mất 100%. Đọc kỹ điều kiện từng đơn vị trước khi chuyển tiền.</li>
<li><strong>Tết:</strong> giá đăng thường không áp dụng lễ Tết. Ví dụ tour 4N3Đ Tết năm 2026 từ TP.HCM của một đơn vị là 3.090.000–3.990.000 đ (xem bài <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour 4 ngày 3 đêm</a>). Đi Tết nên đặt sớm, xem <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li></ul>
<p><strong>Hỏi trước khi chốt:</strong> giá đã có VAT chưa; địa chỉ điểm đón; xe giường nằm hay ghế ngồi, bao nhiêu chỗ; phòng mấy người; vé nào chưa gồm (jeep Langbiang, máng trượt Datanla…); chính sách hủy, đổi ngày.</p>

<h2 id="t8">Tour hay tự đi xe khách?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Đi tour từ TP.HCM</th><th>Tự đi xe khách / tự bay</th></tr></thead><tbody>
<tr><td>Đi lại</td><td>Đã gồm (trừ tour bay, tour đón tại Đà Lạt)</td><td>Xe giường nằm, limousine thường khoảng 250.000–450.000 đ/chiều; chạy gần như cả ngày đêm</td></tr>
<tr><td>Tiện</td><td>Có người lo xe, phòng, ăn, vé; đón ở điểm hẹn</td><td>Tự đặt vé, phòng, tự đi lại ở Đà Lạt</td></tr>
<tr><td>Tự do</td><td>Theo lịch đoàn, nhiều điểm “check-in” có vé</td><td>Tự chọn điểm, ở lâu tùy ý</td></tr>
<tr><td>Hợp với</td><td>Gia đình, người lớn tuổi, nhóm công ty, người không đi xe máy</td><td>Nhóm trẻ, cặp đôi, người đi xe máy được</td></tr>
</tbody></table></div>
<p>Cách lai: tự đi <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn – Đà Lạt</a> chuyến đêm, lên tới nơi mua <a href="../tour-da-lat-1-ngay/index.html">tour 1 ngày đón tại Đà Lạt</a> hoặc <a href="../tour-da-lat-nua-ngay/index.html">tour nửa ngày</a>, còn lại <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> tự đi. Nhóm đông muốn xe riêng: <a href="../thue-xe-16-cho-da-lat/index.html">thuê xe 16 chỗ Đà Lạt</a>. Chọn chỗ ở: <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>.</p>

<h2 id="t9">Đơn vị tổ chức tour Đà Lạt từ TP.HCM</h2>
<p>Số điện thoại dưới đây lấy từ trang chính thức của từng đơn vị (xem 12/2026):</p>
''' + dv_table(DV) + '''
<p class="note">LaDo chưa mở trang Google Maps của các đơn vị này để kiểm số sao. Trước khi đặt, tìm tên đơn vị trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, đọc đánh giá “Mới nhất”, và chỉ chuyển cọc vào tài khoản đứng tên công ty. Muốn tìm thêm: gõ “tour Đà Lạt từ TP.HCM” hoặc “tour Đà Lạt xe giường nằm” trên Google Maps, chọn nơi nhiều đánh giá gần đây. Thấy số sai, nhắn Fanpage LaDo Travel để LaDo sửa.</p>
'''
FAQ = [
 ('Tour Đà Lạt từ TP.HCM giá bao nhiêu?','Theo trang các đơn vị (12/2026): tour ghép 3 ngày 2 đêm đi xe ban ngày khoảng 2.390.000–3.990.000 đồng/người tùy khách sạn 2–4 sao; 3 ngày 3 đêm xe giường nằm khoảng 2.290.000–3.430.000 đồng; 4 ngày 3 đêm khoảng 2.390.000–3.990.000 đồng (giá đoàn). Tour bay khoảng 2.150.000–2.650.000 đồng nhưng chưa gồm vé máy bay.'),
 ('Tour Đà Lạt 3 ngày 3 đêm từ Sài Gòn là đi thế nào?','Xe giường nằm rời TP.HCM khoảng 21:30–23:00 tối hôm trước, khách ngủ trên xe, sáng sớm tới Đà Lạt đi tham quan luôn; ở khách sạn 2 đêm; ngày 3 về TP.HCM khoảng 18:00–22:00. So với 3 ngày 2 đêm đi xe ban ngày, bạn có thêm gần một ngày ở Đà Lạt.'),
 ('Tour Đà Lạt từ TP.HCM đón ở đâu, mấy giờ?','Tour xe ban ngày thường đón khoảng 5:00–6:40 ở các điểm như Quận 12, Tân Phú, Quận 1, ngã tư Thủ Đức, Biên Hòa. Tour xe đêm đón khoảng 22:00–23:10 ở các điểm trong thành phố và dọc quốc lộ 1A. Mỗi đơn vị một điểm – hỏi rõ địa chỉ và chỗ gửi xe máy.'),
 ('Đi Đà Lạt từ TP.HCM nên chọn tour mấy ngày?','Ít nhất 3 ngày: 3 ngày 3 đêm xe giường nằm nếu bạn ngủ được trên xe, 3 ngày 2 đêm xe ban ngày nếu muốn ngủ khách sạn (nhưng chỉ chơi khoảng 1,5 ngày), 4 ngày 3 đêm nếu đi gia đình muốn thong thả. Tour 2 ngày từ TP.HCM thường là 2 ngày 2 đêm đi về bằng xe đêm.'),
 ('Tour Đà Lạt bằng máy bay từ TP.HCM có đắt không?','Giá tour bay trên trang thường chỉ là phần dịch vụ ở Đà Lạt (khoảng 2.150.000–2.650.000 đồng/người theo hai đơn vị), vé máy bay báo riêng theo ngày bay. Cộng vé máy bay thì thường đắt hơn tour đi xe, đổi lại có gần trọn 3 ngày chơi và không phải đi đèo.'),
 ('Trẻ em đi tour Đà Lạt từ TP.HCM tính giá thế nào?','Thường dưới 5 tuổi miễn phí khi ngủ chung bố mẹ (có đơn vị phụ thu nếu bé cần ghế hoặc giường riêng trên xe), khoảng 5–10 tuổi tính 50–75% giá người lớn, từ 10–11 tuổi như người lớn. Mỗi đơn vị một mốc, cần hỏi trước.'),
 ('Tour Đà Lạt từ TP.HCM dịp Tết giá thế nào?','Giá đăng thường không áp dụng lễ Tết; tour Tết thường cao hơn và điều kiện hủy chặt hơn (có đơn vị không hoàn cọc dịp lễ Tết). Ví dụ tour 4 ngày 3 đêm Tết năm 2026 từ TP.HCM của một đơn vị là 3.090.000–3.990.000 đồng. Nên đặt sớm và hỏi giá Tết 2027 trực tiếp.'),
 ('Nên đi tour hay tự đi xe khách từ Sài Gòn lên Đà Lạt?','Gia đình, người lớn tuổi, nhóm công ty nên đi tour cho đỡ lo. Nhóm trẻ, cặp đôi đi xe máy được thì tự đi xe khách giường nằm (khoảng 250.000–450.000 đồng/chiều) rồi mua tour 1 ngày hoặc thuê xe máy ở Đà Lạt sẽ tự do và thường rẻ hơn.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('tour-da-lat-3-ngay-2-dem','Tour Đà Lạt 3 ngày 2 đêm'),('tour-da-lat-4-ngay-3-dem','Tour Đà Lạt 4 ngày 3 đêm'),
        ('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn – Đà Lạt'),('tour-da-lat-tu-nha-trang','Tour Đà Lạt từ Nha Trang'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Saigon Star Travel – Tour Đà Lạt 3 ngày 2 đêm trọn gói từ TP.HCM (giá theo hạng khách sạn, điểm đón, trẻ em; xem 12/2026)','https://saigonstartravel.com/tour-da-lat-3-ngay-2-dem'),
       ('AGO Tourist – Tour Sài Gòn Đà Lạt 3 ngày 3 đêm xe giường nằm limousine','https://agotourist.com/tours/tour-sai-gon-da-lat-3-ngay-3-dem/'),
       ('Happy Tour – Tour Đà Lạt 3 ngày 3 đêm (điểm đón, giá giường tầng, điều kiện hủy)','https://happytourvn.com/du-lich/tour-da-lat-3-ngay-3-dem-9.html'),
       ('Bazan Travel – Tour du lịch Đà Lạt 3 ngày 3 đêm khách đoàn','https://bazantravel.com/tour-du-lich-da-lat-3-ngay-3-dem-gia-re-khach-doan/'),
       ('Lâm Đồng Tours – Tour Sài Gòn Đà Lạt 3 ngày 3 đêm (sửa 22/9/2026)','https://lamdongtours.com/tour-da-lat/tour-sai-gon-da-lat-3-ngay-3-dem/'),
       ('Lâm Đồng Tours – Tour Sài Gòn Đà Lạt 3 ngày 2 đêm bằng máy bay','https://lamdongtours.com/tour-da-lat/tour-sai-gon-da-lat-3-ngay-2-dem-bang-may-bay/'),
       ('Intour – Tour du lịch Đà Lạt 4 ngày 3 đêm','https://intour.vn/tour-khuyen-mai/tour-du-lich-da-lat-4-ngay-3-dem-150'),
       ('Đất Việt Tour – Đà Lạt 3 ngày 2 đêm đi về bằng máy bay','https://datviettour.com.vn/tour-du-lich-da-lat-3-ngay-2-dem-di-ve-bang-may-bay-688'),
       ('Đại Nam Travel – Đà Lạt 4 ngày 3 đêm Tết Âm lịch 2026 từ TP.HCM','https://dainamtravel.com/da-lat-4-ngay-3-dem-tour-da-lat-tet-am-lich-2026-khoi-hanh-tu-tp-ho-chi-minh')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Tour 3 ngày 2 đêm xe ban ngày khoảng 2.390.000–3.990.000 đ, 3 ngày 3 đêm xe giường nằm khoảng 2.290.000–3.430.000 đ, 4 ngày 3 đêm, tour bay; điểm đón Sài Gòn, giá trẻ em, danh sách đơn vị.'
PLAN_OLD = '- [ ] tour-da-lat-tu-tphcm – "tour đà lạt từ tphcm" / "tour đà lạt từ sài gòn" (cụm C; kiểm trùng với 3N2Đ / 4N3Đ trước – nếu đã đủ thì bổ sung thay vì viết mới)\n'
PLAN_NEW = ('- [x] tour-da-lat-tu-tphcm – "tour đà lạt từ tphcm" / "tour đà lạt từ sài gòn" (phụ: giá, 3 ngày 3 đêm xe giường nằm, đón ở đâu mấy giờ, nên đi mấy ngày, tour bay, trẻ em, Tết, tour hay tự đi) (23/12/2026) – '
            'bài 3N2Đ/4N3Đ nhắm theo số ngày; bài này nhắm nơi khởi hành, so các kiểu (xe ngày, xe đêm 3N3Đ – nội dung mới, tour bay) và link qua lại; giá từ trang Saigon Star Travel, AGO Tourist, Happy Tour (đợt 24/12/2026), Bazan Travel (không ghi ngày), Lâm Đồng Tours (9/2026), Intour; '
            'danh sách 5 đơn vị (số từ trang chính thức, chưa kiểm Google Maps): vòng Chrome nên tìm “tour Đà Lạt từ TP.HCM” trên Google Maps và thêm số sao; trang AGO ghi 2 mức giá 3N3Đ (3.430.000/3.680.000 đ), trang Bazan ghi mốc tuổi trẻ em không khớp – nên kiểm lại; chưa có giá tour Tết 2027 (vietnambooking chặn đọc tự động)\n')
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['tour-da-lat-1-ngay', 'tour-da-lat-3-ngay-2-dem', 'tour-da-lat-4-ngay-3-dem', 'tour-da-lat-2-ngay-1-dem', 'xe-khach-sai-gon-da-lat'], plan_old=PLAN_OLD, plan_new=PLAN_NEW)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-tu-nha-trang/index.html">Tour Đà Lạt từ Nha Trang</a></h3><p>Tour 1 ngày khoảng 950.000–1.150.000 đ, 2N1Đ khoảng 1.100.000–2.200.000 đ, 3N2Đ khoảng 2.950.000 đ; giờ đón, đèo Khánh Lê.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt từ TP.HCM</a></h3><p>3N2Đ xe ban ngày khoảng 2,39–3,99 triệu đ, 3N3Đ xe giường nằm khoảng 2,29–3,43 triệu đ, tour bay; điểm đón Sài Gòn.</p></div>')
    open(p, 'w').write(s)
    a = '<p>Đang ở Nha Trang: <a href="../tour-da-lat-tu-nha-trang/index.html">tour Đà Lạt từ Nha Trang – tour 1 ngày, 2 ngày 1 đêm, 3 ngày 2 đêm, giờ đón, giá trẻ em</a>.</p>'
    b = a + '\n<p>Đi từ Sài Gòn: <a href="../tour-da-lat-tu-tphcm/index.html">tour Đà Lạt từ TP.HCM – 3 ngày 2 đêm, 3 ngày 3 đêm xe giường nằm, 4 ngày 3 đêm, tour bay, điểm đón</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-da-lat-tu-nha-trang/index.html">Tour Đà Lạt từ Nha Trang</a></h3><p>Tour ghép 1 ngày khoảng 950.000–1.150.000 đ, 2 ngày 1 đêm khoảng 1.100.000–2.200.000 đ, 3 ngày 2 đêm khoảng 2.950.000 đ; giờ đón, lịch trình, đèo Khánh Lê, giá trẻ em, tour hay tự đi.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt từ TP.HCM</a></h3><p>Tour ghép 3 ngày 2 đêm xe ban ngày khoảng 2.390.000–3.990.000 đ, 3 ngày 3 đêm xe giường nằm khoảng 2.290.000–3.430.000 đ, 4 ngày 3 đêm, tour bay; điểm đón Sài Gòn, giá trẻ em, tour hay tự đi.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
