import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_DAP, O_TO
SLUG = 'thue-xe-khong-can-bang-lai-da-lat'; DATE = '2026-12-13'
H1 = 'Thuê xe Đà Lạt không cần bằng lái 2026 – xe 50cc, xe đạp, xe điện, xe có tài xế: loại nào hợp pháp, mức phạt'
TITLE = 'Thuê xe Đà Lạt không cần bằng lái 2026: xe 50cc, xe đạp, mức phạt | LaDo'
DESC = ('Thuê xe Đà Lạt không cần bằng lái 2026: chỉ xe gắn máy 50cc (Cub 50), xe máy điện nhỏ đến 4 kW, xe đạp, xe đạp điện là hợp pháp; người lái đủ 16 tuổi. '
        'Mức phạt khi lái xe máy không bằng, chủ xe giao xe bị phạt, và các cách đi Đà Lạt khi không có bằng: taxi, xe có tài xế, jeep, tour.')
LEDE = ('<strong>Thuê xe Đà Lạt không cần bằng lái</strong> được không? Được, nhưng chỉ với vài loại xe: <strong>xe gắn máy 50cc</strong> (như Cub 50), '
        '<strong>xe máy điện loại nhỏ</strong>, <strong>xe đạp</strong> và <strong>xe đạp điện</strong>. Xe ga, xe số 110–125cc mà nhiều tiệm cho thuê đều cần bằng A1 – '
        'cửa hàng không hỏi bằng không có nghĩa là bạn được lái. Bài này giải thích loại nào hợp pháp, mức phạt, xe 50cc có leo nổi dốc Đà Lạt không '
        'và những cách đi chơi thoải mái khi không có bằng.')
TOC = [('t1','Loại xe nào thuê không cần bằng lái?'),('t2','Thuê xe 50cc ở Đà Lạt'),('t3','Xe 50cc có leo nổi dốc Đà Lạt không?'),
       ('t4','Không có bằng lái bị phạt bao nhiêu?'),('t5','Thuê xe đạp, xe đạp điện'),('t6','Không có bằng thì đi Đà Lạt bằng gì?'),
       ('t7','Khách nước ngoài không có bằng'),('t8','Nơi thuê xe đạp, xe có tài xế'),('hoi-dap','Hỏi đáp')]
DRIVER = [r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1]]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Có bằng A1? Xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt (giá, thủ tục)</a>. Muốn có người lái? Xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a> hoặc <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</p>
<h2 id="t1">Loại xe nào thuê không cần bằng lái?</h2>
<p>Theo Luật Trật tự, an toàn giao thông đường bộ 2024 (hiệu lực từ 1/1/2025), bằng A1 dành cho xe mô tô hai bánh đến 125 cm³ (hoặc động cơ điện đến 11 kW). Những xe nhỏ hơn mức “mô tô” thì không cần bằng:</p>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Cần bằng lái?</th><th>Điều kiện người lái</th></tr></thead><tbody>
<tr><td>Xe gắn máy dưới 50 cm³ (Cub 50, xe ga 50cc)</td><td>Không</td><td>Đủ 16 tuổi, đội mũ bảo hiểm; xe phải có đăng ký, biển số</td></tr>
<tr><td>Xe máy điện nhỏ (đến 4 kW, tốc độ thiết kế không quá 50 km/h)</td><td>Không</td><td>Đủ 16 tuổi</td></tr>
<tr><td>Xe đạp, xe đạp điện</td><td>Không</td><td>Đội mũ bảo hiểm khi đi xe đạp điện</td></tr>
<tr><td>Xe số, xe ga 110–125cc (Wave, Vision, Air Blade…)</td><td><strong>Có – bằng A1</strong></td><td>Đủ 18 tuổi</td></tr>
<tr><td>Xe trên 125 cm³</td><td><strong>Có – bằng A</strong> (bằng A1 cũ cấp trước 2025 lái được dưới 175 cm³)</td><td>Đủ 18 tuổi</td></tr>
<tr><td>Ô tô tự lái, kể cả ô tô điện VF3</td><td><strong>Có – bằng B</strong> (hoặc B1, B2 cũ)</td><td>Đủ 18 tuổi</td></tr>
</tbody></table></div>
<p class="note">Tóm tắt theo Luật Trật tự, an toàn giao thông đường bộ 2024 và các bài giải đáp của LuatVietnam, Thư viện Pháp luật, báo Tiền Phong (7/2026). Chi tiết hạng bằng xe máy xem thêm mục <a href="../thue-xe-may-da-lat/index.html#t4">bằng lái theo luật mới</a>.</p>
<p>Điều quan trọng: <strong>đa số xe cho thuê ở Đà Lạt là xe số, xe ga 110–125cc</strong> – loại này cần bằng A1. Một số tiệm có thể không hỏi bằng, nhưng khi bị kiểm tra thì người lái chịu phạt, và nếu có va chạm, bảo hiểm thường không chi trả.</p>

<h2 id="t2">Thuê xe 50cc ở Đà Lạt</h2>
<p>Xe 50cc ít hơn hẳn xe 110–125cc ở các tiệm Đà Lạt. Phần lớn danh bạ và cẩm nang thuê xe năm 2026 chỉ liệt kê xe từ 110cc trở lên. Cẩm nang thuê xe máy Đà Lạt của VinWonders có nhắc một nơi cho thuê <strong>Cub 50</strong> ở số 340 Phan Đình Phùng (phường Xuân Hương – Đà Lạt), giá tham khảo khoảng <strong>120.000–130.000 đồng/ngày</strong> – LaDo chưa kiểm tra được nơi này trên Google Maps, bạn nên gọi xác nhận còn xe và đúng xe dưới 50 cm³ trước khi đến.</p>
<ul><li><strong>Cách tìm:</strong> gọi các tiệm trong <a href="../thue-xe-may-da-lat/index.html#t9">danh sách thuê xe máy</a> và hỏi thẳng “có xe 50cc không cần bằng không?”. Tìm thêm trên Google Maps với từ khóa “thuê xe 50cc Đà Lạt”, “thuê Cub 50 Đà Lạt”.</li>
<li><strong>Kiểm tra giấy tờ xe:</strong> nhìn giấy đăng ký (hoặc bản sao chủ tiệm đưa) để chắc xe ghi dung tích dưới 50 cm³. Một số xe “dáng Cub” thực ra là 110cc – vẫn cần bằng A1.</li>
<li><strong>Đặt trước</strong> cuối tuần, lễ, Tết vì mỗi tiệm thường chỉ có vài chiếc.</li>
<li>Các bước kiểm tra phanh, lốp, đèn khi nhận xe giống xe thường – xem <a href="../thue-xe-may-da-lat/index.html#t6">kiểm tra xe trước khi nhận</a>.</li></ul>

<h2 id="t3">Xe 50cc có leo nổi dốc Đà Lạt không?</h2>
<p>Đà Lạt nhiều dốc dài và đèo. Xe 50cc máy nhỏ, chạy một người trong trung tâm thì ổn, nhưng <strong>chở hai người leo dốc dài sẽ rất đuối</strong>. Theo Thông tư 38/2024 của Bộ Giao thông vận tải, xe gắn máy chỉ được chạy tối đa <strong>40 km/h</strong>.</p>
<ul><li><strong>Hợp:</strong> dạo quanh <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>, <a href="../cho-dem-da-lat/index.html">chợ Đà Lạt</a>, <a href="../ga-da-lat/index.html">ga Đà Lạt</a>, quán cà phê trong phố.</li>
<li><strong>Không nên:</strong> đi xa và dốc như <a href="../nui-langbiang-da-lat/index.html">Langbiang</a>, đồi chè Cầu Đất, đèo Prenn, đèo Mimosa, hoặc <a href="../san-may-da-lat/index.html">săn mây</a> lúc tối trời, sương dày – nên chọn xe có tài xế, xe jeep hoặc tour.</li>
<li>Xuống dốc: giảm tốc sớm, rà đều cả hai phanh, không tắt máy thả dốc.</li></ul>

<h2 id="t4">Không có bằng lái bị phạt bao nhiêu?</h2>
<ul><li><strong>Người lái</strong> xe mô tô đến 125 cm³ không có bằng: khoảng <strong>2–4 triệu đồng</strong>; xe trên 125 cm³: khoảng <strong>6–8 triệu đồng</strong> (Nghị định 168/2024).</li>
<li><strong>Chủ xe</strong> giao xe cho người không đủ điều kiện (không có bằng phù hợp, chưa đủ tuổi): khoảng <strong>8–10 triệu đồng</strong> với cá nhân, 16–20 triệu đồng với tổ chức (khoản 10 Điều 32 Nghị định 168/2024). Vì vậy tiệm làm ăn đàng hoàng sẽ hỏi bằng lái – đó là dấu hiệu tốt, không phải phiền phức.</li>
<li><strong>Dưới 16 tuổi</strong> không được lái cả xe 50cc. Người 16–dưới 18 tuổi chỉ được lái xe gắn máy, không được lái xe 110–125cc.</li></ul>
<p class="note">Mức phạt tóm tắt từ LuatVietnam và Ví MoMo (tra cứu 12/2026). Quy định có thể được sửa đổi (ví dụ Nghị định 238/2026 sửa mức phạt với người 16–dưới 18 tuổi lái mô tô, hiệu lực 15/8/2026) – hỏi cảnh sát giao thông hoặc xem văn bản gốc nếu cần chắc chắn.</p>

<h2 id="t5">Thuê xe đạp, xe đạp điện</h2>
<p>Xe đạp không cần bằng lái và rất hợp buổi sáng, chiều tối quanh <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a> – đường ven hồ khá bằng phẳng so với phần còn lại của thành phố, nhiều cặp đôi chọn xe đạp đôi. Một số nơi cho thuê theo giờ, ngày, tuần và có tour xe đạp có người dẫn (xem <a href="#t8">danh sách</a>).</p>
<ul><li>Ra khỏi khu hồ là dốc: người ít tập thể dục nên chỉ đi quanh hồ, <a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a> hay <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> nên đi xe khác hoặc chọn tour xe đạp có xe hỗ trợ.</li>
<li><strong>Xe đạp điện, xe máy điện:</strong> ít tiệm có sẵn – gọi hỏi trước. Xe điện nhỏ chở hai người leo dốc dài sẽ yếu và hao pin nhanh; thông tin thêm ở mục <a href="../thue-xe-dien-da-lat/index.html#t6">thuê xe máy điện</a>.</li>
<li>Muốn có ô tô điện tự lái (VF3…) thì <strong>vẫn cần bằng B</strong>.</li></ul>

<h2 id="t6">Không có bằng thì đi Đà Lạt bằng gì?</h2>
<div class="tblwrap"><table><thead><tr><th>Cách đi</th><th>Hợp với</th><th>Xem chi tiết</th></tr></thead><tbody>
<tr><td>Taxi, taxi điện</td><td>Vài chặng trong ngày, buổi tối, trời mưa</td><td><a href="../thue-xe-dien-da-lat/index.html#t7">Taxi điện ở Đà Lạt</a></td></tr>
<tr><td>Xe 4–7 chỗ có tài xế theo ngày</td><td>Gia đình, nhóm, có người lớn tuổi, trẻ nhỏ; city tour khoảng 1,2 triệu đồng/ngày xe 7 chỗ</td><td><a href="../thue-xe-o-to-da-lat/index.html">Thuê ô tô Đà Lạt</a></td></tr>
<tr><td>Tour ghép, tour riêng 1 ngày</td><td>Không muốn tự lên lịch, đi 1–2 người</td><td><a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày</a></td></tr>
<tr><td>Xe jeep lên đỉnh Radar</td><td>Lên Langbiang không phải tự lái đường dốc</td><td><a href="../nui-langbiang-da-lat/index.html#m3">Giá xe jeep Langbiang</a></td></tr>
<tr><td>Đi bộ + xe đạp</td><td>Ở trung tâm, khu hồ Xuân Hương – chợ Đà Lạt</td><td><a href="../o-dau-khi-di-da-lat/index.html">Nên ở đâu khi đi Đà Lạt</a></td></tr>
</tbody></table></div>
<p>Mẹo: nếu ở gần trung tâm, ngày đầu đi bộ quanh hồ – chợ, ngày thứ hai thuê xe có tài xế hoặc đi tour cho các điểm xa (thác, đồi chè, săn mây) thường rẻ và đỡ mệt hơn tự xoay xở. Gợi ý cụ thể trong <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>

<h2 id="t7">Khách nước ngoài không có bằng</h2>
<p>Việt Nam chỉ công nhận giấy phép lái xe quốc tế (IDP) theo Công ước Viên 1968, mang kèm bằng gốc; IDP theo Công ước Geneva 1949 không dùng được. Khách không có giấy tờ hợp lệ cũng chỉ được lái xe gắn máy dưới 50 cm³, xe máy điện nhỏ hoặc xe đạp như người Việt – còn lại nên đi taxi, xe có tài xế hoặc tour.</p>

<h2 id="t8">Nơi thuê xe đạp, xe có tài xế</h2>
<p>Đơn vị có nhiều đánh giá tốt trên Google Maps (danh bạ khảo sát Google Maps 10–12/2026). Gọi hỏi giá và lịch trống trước. Với xe 50cc, xem cách tìm ở <a href="#t2">mục thuê xe 50cc</a>.</p>
<h3>Xe đạp, tour xe đạp</h3>
''' + table(XE_DAP, note=False) + '''
<h3>Xe có tài xế, tour</h3>
''' + table(DRIVER) + '''
'''
FAQ = [
 ('Thuê xe ở Đà Lạt không cần bằng lái được không?','Được với xe gắn máy dưới 50 cm³ (như Cub 50), xe máy điện nhỏ (đến 4 kW, tốc độ thiết kế không quá 50 km/h), xe đạp và xe đạp điện; người lái xe gắn máy phải đủ 16 tuổi. Xe số, xe ga 110–125cc cần bằng A1, ô tô cần bằng B.'),
 ('Xe 50cc có cần bằng lái không?','Không. Xe gắn máy dưới 50 cm³ không cần bằng lái nhưng người lái phải đủ 16 tuổi, đội mũ bảo hiểm và xe phải có đăng ký, biển số. Tốc độ tối đa của xe gắn máy là 40 km/h.'),
 ('Ở Đà Lạt có chỗ thuê xe 50cc không?','Có nhưng ít; đa số tiệm cho thuê xe 110–125cc. Cẩm nang VinWonders nhắc một nơi cho thuê Cub 50 ở 340 Phan Đình Phùng, giá tham khảo khoảng 120.000–130.000 đồng/ngày. Nên gọi hỏi trước và xem giấy đăng ký để chắc xe dưới 50 cm³.'),
 ('Lái xe máy không có bằng lái ở Đà Lạt bị phạt bao nhiêu?','Theo Nghị định 168/2024, khoảng 2–4 triệu đồng với xe đến 125 cm³ và 6–8 triệu đồng với xe trên 125 cm³. Chủ xe giao xe cho người không có bằng phù hợp cũng có thể bị phạt khoảng 8–10 triệu đồng (cá nhân).'),
 ('Xe 50cc có đi Langbiang, Cầu Đất được không?','Không nên. Xe 50cc chở hai người leo dốc dài rất yếu và chỉ được chạy tối đa 40 km/h. Lên Langbiang nên đi xe jeep, đi Cầu Đất, săn mây nên thuê xe có tài xế hoặc đi tour.'),
 ('Không có bằng lái thì đi chơi Đà Lạt bằng gì?','Đi bộ và xe đạp quanh hồ Xuân Hương, taxi hoặc taxi điện cho chặng ngắn, thuê xe có tài xế theo ngày (xe 7 chỗ city tour khoảng 1,2 triệu đồng) hoặc đi tour 1 ngày; lên Langbiang dùng xe jeep.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt: giá, thủ tục, bằng lái'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: xe có tài xế, đưa đón sân bay'),('thue-xe-dien-da-lat','Thuê xe điện Đà Lạt: VF3, trạm sạc, xe máy điện'),
        ('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?')]
SRC = [('Tiền Phong – Từ 15/8, người đủ 16 tuổi có còn được điều khiển xe máy 50cc không? (7/2026)','https://tienphong.vn/tu-ngay-158-nguoi-du-16-tuoi-co-con-duoc-dieu-khien-xe-may-50cc-khong-post1857645.tpo'),
       ('LuatVietnam – Giao xe máy cho người không đủ điều kiện, phạt đến 10 triệu đồng (Nghị định 168/2024)','https://luatvietnam.vn/tin-van-ban-moi/giao-xe-may-cho-con-chua-du-tuoi-dieu-khien-phat-den-10-trieu-dong-186-100561-article.html'),
       ('Ví MoMo – Lỗi giao xe cho người không đủ điều kiện theo Nghị định 168/2024','https://www.momo.vn/phat-nguoi/blog/loi-giao-xe-cho-nguoi-khong-du-dieu-kien-84'),
       ('Thư viện Pháp luật – Tốc độ tối đa của xe gắn máy (Thông tư 38/2024)','https://thuvienphapluat.vn/phap-luat/duong-hai-chieu-la-gi-toc-do-khai-thac-toi-da-doi-voi-xe-gan-may-tren-duong-hai-chieu-la-bao-nhieu--189436-199838.html'),
       ('Người Quan Sát – Trường hợp nào đi xe máy điện bắt buộc có bằng lái (từ 1/1/2025)','https://nguoiquansat.vn/tu-1-1-2025-truong-hop-nao-di-xe-may-dien-bat-buoc-co-bang-lai-xe-156849.html'),
       ('VinWonders – Top địa chỉ cho thuê xe máy Đà Lạt (có nơi cho thuê Cub 50)','https://vinwonders.com/vi/bai-viet-du-lich/thue-xe-may-da-lat/'),
       ('Vietnamtourism – Thuê xe máy Đà Lạt: hướng dẫn cho du khách (cập nhật 10/2026)','https://www.vietnamtourism.com/vi/thue-xe-may-a-lat-huong-dan-toan-dien-cho-du-khach'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát Google Maps 21/10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Chỉ xe 50cc, xe máy điện nhỏ, xe đạp là không cần bằng; người lái đủ 16 tuổi. Mức phạt, xe 50cc có leo nổi dốc không, và cách đi Đà Lạt khi không có bằng – kèm nơi thuê xe đạp, xe có tài xế.',
            link_from=['thue-xe-may-da-lat','thue-xe-dien-da-lat','thue-xe-o-to-da-lat'],
            plan_old='- [ ] thue-xe-khong-can-bang-lai-da-lat – "thuê xe đà lạt không cần bằng lái": xe 50cc, Cub 50, xe đạp, xe điện, mức phạt, lựa chọn thay thế',
            plan_new='- [x] thue-xe-khong-can-bang-lai-da-lat – "thuê xe đà lạt không cần bằng lái" (phụ: xe 50cc, Cub 50, mức phạt, xe đạp, khách nước ngoài, đi bằng gì) (13/12/2026) – mục 50cc chỉ có 1 nơi theo VinWonders, chưa kiểm Google Maps: vòng Chrome nên kiểm và thêm vào danh bạ')
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Thuê xe không cần bằng lái</a></h3><p>Xe 50cc, xe máy điện nhỏ, xe đạp – loại nào hợp pháp, mức phạt, và đi Đà Lạt bằng gì khi không có bằng.</p></div>' + tab)
    open(p, 'w').write(s)
print('broken:', check_links())
