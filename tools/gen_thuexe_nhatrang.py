import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, O_TO
SLUG = 'thue-xe-da-lat-di-nha-trang'; DATE = '2026-12-13'
H1 = 'Thuê xe Đà Lạt đi Nha Trang 2026 – giá xe riêng, xe ghép limousine, đèo Khánh Lê và thuê xe đi Mũi Né, Phan Thiết'
TITLE = 'Thuê xe Đà Lạt đi Nha Trang 2026: giá xe riêng, xe ghép, đi Mũi Né | LaDo'
DESC = ('Thuê xe Đà Lạt đi Nha Trang 2026: xe 7 chỗ có tài xế khoảng 2,0–2,2 triệu đ/chiều, 16 chỗ khoảng 2,5–2,8 triệu, limousine ghép từ khoảng 300.000 đ/chỗ; '
        'khoảng 135 km qua đèo Khánh Lê, tình trạng đèo, phụ phí, và thuê xe đi Mũi Né, Phan Thiết.')
LEDE = ('<strong>Thuê xe Đà Lạt đi Nha Trang</strong> là cách nhiều gia đình, nhóm bạn nối chuyến từ cao nguyên xuống biển: xe đón tận khách sạn, đi khoảng <strong>135 km</strong> '
        'qua <strong>đèo Khánh Lê</strong>, mất khoảng 2,5–3,5 giờ. Bài này gom giá 2026 của xe riêng có tài xế và xe ghép limousine, tình trạng đèo gần đây, phụ phí hay gặp, '
        'kinh nghiệm chọn xe – và cả tuyến <strong>Đà Lạt – Mũi Né, Phan Thiết</strong> cho ai muốn ra biển phía nam.')
TOC = [('t1','Thuê xe Đà Lạt đi Nha Trang giá bao nhiêu?'),('t2','Xe riêng hay xe ghép limousine?'),('t3','Đường Đà Lạt – Nha Trang: đèo Khánh Lê'),
       ('t4','Thuê xe Đà Lạt đi Mũi Né, Phan Thiết'),('t5','Phụ phí và kinh nghiệm đặt xe'),('t6','Nơi liên hệ thuê xe, nhà xe'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Xem thêm: <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt có tài xế</a>, <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a>, <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</p>
<h2 id="t1">Thuê xe Đà Lạt đi Nha Trang giá bao nhiêu?</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe (1 chiều)</th><th>Giá tham khảo 2026</th><th>Ghi chú</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Xe riêng 7 chỗ có tài xế</td><td>Khoảng 2.000.000–2.200.000 đ/xe</td><td>Chưa gồm VAT 10%; đã gồm tài xế, xăng, phí cầu đường, gửi xe</td><td>LocalVietnam (5/2026)</td></tr>
<tr><td>Xe riêng 16 chỗ có tài xế</td><td>Khoảng 2.500.000–2.800.000 đ/xe</td><td>Hợp đoàn 8–15 người</td><td>LocalVietnam (5/2026)</td></tr>
<tr><td>Xe riêng đặt qua trang đặt vé</td><td>Từ khoảng 960.000 đ/xe</td><td>Giá thấp nhất trong ngày khảo sát; trang không ghi rõ số chỗ – hỏi kỹ loại xe, hành lý</td><td>Vietnamtourism tổng hợp từ 12Go (12/2026)</td></tr>
<tr><td>Limousine ghép (9–28 chỗ)</td><td>Từ khoảng 300.000 đ/chỗ</td><td>Khoảng 140 chuyến/ngày, đi 3–4 giờ</td><td>Vietnamtourism (12/2026)</td></tr>
<tr><td>Xe khách ghế ngồi</td><td>Từ khoảng 320.000 đ/chỗ</td><td>Đi khoảng 2 giờ 50 phút – 4 giờ</td><td>Vietnamtourism (12/2026)</td></tr>
<tr><td>Xe cabin (VIP)</td><td>Từ khoảng 400.000 đ/chỗ</td><td>Đi khoảng 3–3,5 giờ</td><td>Vietnamtourism (12/2026)</td></tr>
</tbody></table></div>
<p class="note">Giá chỉ để tham khảo, tổng hợp từ các nguồn trong bảng; mỗi nhà xe, mỗi ngày một giá. Lễ, Tết giá cao hơn. Hỏi rõ giá đã gồm VAT, phí đón trả ngoài trung tâm chưa trước khi chốt.</p>

<h2 id="t2">Xe riêng hay xe ghép limousine?</h2>
<ul><li><strong>Xe riêng có tài xế</strong> – hợp gia đình có trẻ nhỏ, người lớn tuổi, nhiều hành lý hoặc nhóm từ 4 người trở lên: đón đúng giờ tại khách sạn, trả tận nơi ở Nha Trang, dừng nghỉ khi cần. Chia theo đầu người, nhóm 5–7 người đi xe 7 chỗ khoảng 300.000–440.000 đ/người – gần bằng vé limousine.</li>
<li><strong>Limousine, xe ghép</strong> – hợp người đi 1–2 người, muốn tiết kiệm. Nhiều nhà xe đón ở khách sạn hoặc điểm hẹn trung tâm Đà Lạt, trả khách ở trung tâm và dọc biển Nha Trang; một số dừng ở văn phòng nhà xe (Vietnamtourism, 12/2026). Nhược điểm: theo giờ cố định, đón trả nhiều điểm nên có thể lâu hơn.</li>
<li><strong>Tự lái</strong> – cần bằng lái, quen đường đèo nhiều khúc cua; nhiều nơi thuê xe tự lái tính thêm phí khi trả xe ở thành phố khác, nên hỏi trước. Xem <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a>.</li></ul>

<h2 id="t3">Đường Đà Lạt – Nha Trang: đèo Khánh Lê</h2>
<p>Đường ngắn nhất là <strong>quốc lộ 27C qua đèo Khánh Lê</strong>, khoảng <strong>135 km</strong>; xe riêng đi khoảng 2 giờ 25 phút – 3,5 giờ, xe khách khoảng 3–4 giờ (Vietnamtourism, 12/2026). Đèo nhiều khúc cua, đổ dốc dài từ cao nguyên xuống đồng bằng ven biển.</p>
<ul><li><strong>Mùa mưa hay sạt lở:</strong> khoảng tháng 10–12 đèo có lúc bị chặn sau mưa lớn. Khi đó xe đi vòng qua Phan Rang, khoảng 180 km, lâu hơn khoảng 1 giờ (Vietnamtourism, 12/2026).</li>
<li><strong>Tình trạng gần đây:</strong> ngày 23/10/2026 đèo dừng xe từng đợt 30 phút để xử lý điểm sạt lở; ngày 29/11/2026 báo Tuổi Trẻ phản ánh một đoạn dài QL27C nhiều ổ gà, Sở Xây dựng Khánh Hòa yêu cầu đơn vị thi công cắm biển cảnh báo và vá mặt đường. Trước khi đi, hỏi tài xế hoặc nhà xe tình trạng đèo hôm đó.</li>
<li><strong>Nên đi ban ngày</strong>, tránh chiều tối mùa mưa. Người dễ say xe: ăn nhẹ, ngồi hàng ghế trước, uống thuốc chống say trước giờ đi.</li>
<li>Đi xe riêng có thể nhờ tài xế dừng ở chỗ rộng, an toàn để nghỉ và chụp ảnh – đừng dừng ở khúc cua. Tự lái xe máy, ô tô: đọc kỹ <a href="../di-deo-doc-da-lat-an-toan/index.html">cách đi đèo dốc an toàn</a>.</li></ul>

<h2 id="t4">Thuê xe Đà Lạt đi Mũi Né, Phan Thiết</h2>
<p>Mũi Né, Phan Thiết (vùng Bình Thuận cũ, nay cũng thuộc tỉnh Lâm Đồng) cách Đà Lạt khoảng 150–160 km. Xe riêng 7 chỗ có tài xế khoảng <strong>2.100.000–2.300.000 đ/chiều</strong>, chưa VAT, đi khoảng 3–3,5 giờ (LocalVietnam, 5/2026) – nhiều người dừng nghỉ ở Mũi Né trước khi về TP.HCM.</p>
<ul><li><strong>Đường đi:</strong> nhà xe Phương Trang chạy theo lộ trình QL20 – Đức Trọng – Tà Hine – <strong>QL28B</strong> (đèo Đại Ninh) – QL1A về Phan Thiết, Mũi Né (MIA.vn, 1/2026). QL28B dài khoảng 68 km, đang được nâng cấp; cuối tháng 6/2026 vẫn còn vài đoạn đang hoàn thiện mặt đường (Tiền Phong, 1/7/2026) – hỏi tài xế đi đường nào cho êm.</li>
<li><strong>Xe khách:</strong> mất khoảng 4 giờ 15 phút – 4 giờ 30 phút; giá tham khảo Phương Trang từ 180.000 đ, An Phú 150.000–200.000 đ, The Sinh Tourist từ 180.000 đ, Tâm Hạnh 140.000 đ (MIA.vn, 1/2026).</li>
<li>Ra biển chơi gì: xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a> và <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a>.</li></ul>

<h2 id="t5">Phụ phí và kinh nghiệm đặt xe</h2>
<ol><li><strong>VAT:</strong> nhiều bảng giá chưa gồm VAT 10% (LocalVietnam, 5/2026) – hỏi giá cuối cùng.</li>
<li><strong>Phụ phí hay gặp:</strong> quá giờ sau 17:00 khoảng 100.000 đ/giờ (xe nhỏ) hoặc 200.000 đ/giờ (xe lớn); đón ở khách sạn cách trung tâm hơn 5 km cộng thêm khoảng 100.000–200.000 đ; Lễ, Tết tính giá cao hơn (LocalVietnam, 5/2026).</li>
<li><strong>Muốn ghé điểm trên đường</strong> (dừng ăn trưa, chụp ảnh lâu): báo trước khi chốt giá, vì xe riêng tính theo tuyến và thời gian.</li>
<li><strong>Đặt trước</strong> 1–2 ngày, sớm hơn vào cuối tuần, lễ, Tết; xác nhận lại giờ đón, số điện thoại tài xế, biển số xe qua Zalo.</li>
<li><strong>Hành lý:</strong> xe 7 chỗ chở đủ 7 người thì cốp còn ít chỗ – nhóm 6–7 người nhiều vali nên cân nhắc xe 16 chỗ.</li></ol>

<h2 id="t6">Nơi liên hệ thuê xe, nhà xe</h2>
<p>Một số đơn vị xe có tài xế ở Đà Lạt có nhiều đánh giá tốt trên Google Maps. Gọi hỏi giá xe riêng đi Nha Trang, Mũi Né theo ngày bạn đi:</p>
''' + table([r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1] or 'sân bay' in r[1]]) + '''
<p><strong>Xe khách Đà Lạt – Phan Thiết, Mũi Né</strong> (hotline theo MIA.vn, 1/2026): Phương Trang 1900 6067 · An Phú 1900 272 791 · The Sinh Tourist 028 3838 9597 · Thanh Lịch 1900 888 684 · Tâm Hạnh 1900 088 832. Lịch chạy thay đổi theo mùa – gọi xác nhận trước.</p>
<p><strong>Limousine Đà Lạt – Nha Trang:</strong> LaDo chưa có danh sách nhà xe đã kiểm tra số điện thoại trên Google Maps. Tự tìm: mở Google Maps, gõ “limousine Đà Lạt Nha Trang”, chọn nhà xe còn hoạt động, nhiều đánh giá gần đây, đọc cả đánh giá 1–2 sao; hoặc đặt qua ứng dụng đặt vé xe có ghi rõ giờ chạy, điểm đón trả.</p>
'''
FAQ = [
 ('Thuê xe Đà Lạt đi Nha Trang giá bao nhiêu?','Tham khảo 2026: xe riêng 7 chỗ có tài xế khoảng 2,0–2,2 triệu đồng một chiều, xe 16 chỗ khoảng 2,5–2,8 triệu đồng, chưa gồm VAT 10% (LocalVietnam, 5/2026). Limousine ghép từ khoảng 300.000 đồng/chỗ.'),
 ('Đà Lạt đi Nha Trang bao nhiêu km, mất bao lâu?','Khoảng 135 km qua đèo Khánh Lê (QL27C). Xe riêng đi khoảng 2 giờ 25 phút đến 3,5 giờ, xe khách và limousine khoảng 3–4 giờ. Khi đèo bị chặn, xe đi vòng Phan Rang khoảng 180 km, lâu hơn khoảng 1 giờ.'),
 ('Đà Lạt đi Nha Trang đi đèo nào?','Đường ngắn nhất là đèo Khánh Lê trên quốc lộ 27C. Đèo nhiều khúc cua, mùa mưa (khoảng tháng 10–12) có lúc sạt lở – hỏi tài xế tình trạng đèo trước khi đi.'),
 ('Xe ghép Đà Lạt đi Nha Trang giá bao nhiêu?','Limousine ghép từ khoảng 300.000 đồng/chỗ, xe khách ghế ngồi từ khoảng 320.000 đồng, xe cabin từ khoảng 400.000 đồng (Vietnamtourism tổng hợp, 12/2026). Nhiều xe đón tại khách sạn trung tâm Đà Lạt.'),
 ('Thuê xe Đà Lạt đi Mũi Né giá bao nhiêu?','Xe riêng 7 chỗ có tài xế khoảng 2,1–2,3 triệu đồng một chiều, chưa VAT, đi khoảng 3–3,5 giờ (LocalVietnam, 5/2026). Xe khách khoảng 140.000–200.000 đồng/vé, đi khoảng 4 giờ 15 phút – 4 giờ 30 phút.'),
 ('Đi xe riêng từ Đà Lạt xuống Nha Trang có dừng chụp ảnh được không?','Được, hãy báo trước khi chốt giá nếu muốn dừng lâu hoặc ghé điểm. Nhờ tài xế dừng ở chỗ rộng, an toàn, không dừng ở khúc cua đèo.'),
 ('Đèo Khánh Lê có đi được vào mùa mưa không?','Thường vẫn đi được nhưng có lúc dừng xe từng đợt để xử lý sạt lở (như ngày 23/10/2026) hoặc bị chặn sau mưa lớn. Nên đi ban ngày và hỏi nhà xe tình trạng đèo trong ngày.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),
        ('thue-xe-tu-lai-da-lat','Thuê xe tự lái Đà Lạt: giá từng dòng xe, thủ tục, cọc'),('di-deo-doc-da-lat-an-toan','Đi đèo dốc Đà Lạt an toàn'),
        ('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),
        ('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Vietnamtourism – Xe Đà Lạt đi Nha Trang (giá kiểm tra 1/12/2026)','https://www.vietnamtourism.com/vi/transport/da-lat-nha-trang'),
       ('LocalVietnam – Dalat car rental with driver (cập nhật 25/5/2026)','https://localvietnam.com/lam-dong/dalat/dalat-car-rental/'),
       ('MIA.vn – Top nhà xe Đà Lạt Phan Thiết (1/2026)','https://mia.vn/cam-nang-du-lich/top-nha-xe-da-lat-phan-thiet-17453'),
       ('Tuổi Trẻ – Tin quốc lộ 27C, đèo Khánh Lê (10–11/2026)','https://tuoitre.vn/quoc-lo-27c.html'),
       ('Tiền Phong – Quốc lộ 28B ở Lâm Đồng (1/7/2026)','https://tienphong.vn/quoc-lo-28b-o-lam-dong-van-ngon-ngang-cu-dan-ven-duong-kho-vi-bui-post1855611.tpo')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Xe 7 chỗ có tài xế khoảng 2,0–2,2 triệu đ/chiều, 16 chỗ khoảng 2,5–2,8 triệu, limousine ghép từ khoảng 300.000 đ/chỗ; 135 km qua đèo Khánh Lê, tình trạng đèo, phụ phí, thuê xe đi Mũi Né.',
            link_from=['thue-xe-o-to-da-lat','mui-ne-co-gi-choi','lich-trinh-da-lat-mui-ne-5-ngay'],
            plan_old='- [ ] thue-xe-da-lat-di-nha-trang – "thuê xe đà lạt đi nha trang" (+ Mũi Né, Phan Thiết): giá xe riêng, xe ghép, đèo Khánh Lê, thời gian',
            plan_new='- [x] thue-xe-da-lat-di-nha-trang – "thuê xe đà lạt đi nha trang" (+ Mũi Né, Phan Thiết; phụ: giá, bao nhiêu km, đèo nào, xe ghép, đi Mũi Né, dừng chụp ảnh, mùa mưa) (13/12/2026) – chưa có danh bạ nhà xe limousine Đà Lạt – Nha Trang: vòng Chrome nên tìm trên Google Maps và thêm vào danh bạ')
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Thuê xe đi Nha Trang, Mũi Né</a></h3><p>Giá xe riêng, limousine ghép, đèo Khánh Lê, đường đi Mũi Né – Phan Thiết.</p></div>' + tab)
    open(p, 'w').write(s)
print('broken:', check_links())
