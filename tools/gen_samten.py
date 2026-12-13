import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'samten-hills-da-lat'; DATE = '2026-12-13'
H1 = 'Samten Hills Dalat – quần thể Phật giáo trên đồi thông gần sân bay Liên Khương: giá vé, giờ mở cửa, đường đi, trang phục'
TITLE = 'Samten Hills Dalat 2026: giá vé, giờ mở cửa, đường đi, lưu ý | LaDo'
DESC = ('Samten Hills Dalat ở thôn Kambute, xã Đơn Dương (Tu Tra cũ), Lâm Đồng, gần sân bay Liên Khương: vé ngày khoảng 250.000 đ người lớn, '
        'mở 6:00–20:00 (quầy vé đóng 18:00), đường đi từ Đà Lạt, trang phục kín đáo, nên dành 2–3 tiếng và điểm đi kèm.')
LEDE = ('<strong>Samten Hills Dalat</strong> là quần thể văn hóa – tâm linh Phật giáo Kim Cương thừa (phong cách Tây Tạng) xây trên ba ngọn đồi '
        'ở thôn Kambute, xã Đơn Dương, tỉnh Lâm Đồng (xã Tu Tra, huyện Đơn Dương cũ), không xa sân bay Liên Khương. Điểm nổi bật là '
        'Đại bảo tháp Kinh Luân cao hơn 37 m, được Guinness ghi nhận là đại bảo tháp lớn nhất thế giới (12/2022), cùng các tượng Phật dát vàng '
        'giữa sườn đồi thông nhìn xuống thung lũng Đơn Dương. Đây không phải điểm thiên nhiên thuần túy, nhưng là chỗ dừng nửa ngày '
        'yên tĩnh, tiện ghép vào ngày đến hoặc ngày rời Đà Lạt bằng máy bay.')
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Samten+Hills+Dalat+L%C3%A2m+%C4%90%E1%BB%93ng'
TOC = [('t1','Tóm tắt nhanh'),('t2','Samten Hills có gì?'),('t3','Giá vé Samten Hills'),('t4','Giờ mở cửa, nên đi lúc nào'),
       ('t5','Đường đi từ Đà Lạt và sân bay'),('t6','Trang phục và quy định'),('t7','Có đáng đi không?'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = f'''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Thôn Kambute, xã Đơn Dương, Lâm Đồng (xã Tu Tra, huyện Đơn Dương cũ – nhập vào xã Đơn Dương từ 1/7/2025)</td></tr>
<tr><td>Vé vào cửa</td><td>Vé tham quan trong ngày khoảng 250.000 đ người lớn; 180.000 đ trẻ em cao 1 m – 1,4 m và người trên 65 tuổi; trẻ dưới 1 m miễn phí (tham khảo, nguồn 2025–2026)</td></tr>
<tr><td>Giờ mở cửa</td><td>6:00 – 20:00 hằng ngày; quầy vé đóng khoảng 18:00 (theo các trang bán vé, du lịch 2025–2026 – có thể thay đổi)</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Khoảng 35–45 km (các nguồn ghi 30–44 km), đi xe chừng 1 giờ; cách sân bay Liên Khương khoảng 15 km</td></tr>
<tr><td>Nên dành</td><td>2 – 3 tiếng; thêm khoảng 1 tiếng nếu ăn trưa chay tại khu</td></tr>
<tr><td>Mùa đẹp</td><td>Tháng 11 – 3/4 (mùa khô, trời trong); đi buổi sáng sớm cho mát và ít khách</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>2/5 về thiên nhiên</strong>: cảnh đồi thông và thung lũng Đơn Dương rất thoáng, nhưng phần chính là công trình kiến trúc tôn giáo mới xây. Hợp với người thích kiến trúc Tây Tạng, muốn nửa ngày yên tĩnh; nếu chỉ tìm rừng, thác, hồ thì xem <a href="../thac-da-lat/index.html">các thác Đà Lạt</a> hoặc <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</p>
<h2 id="t2">Samten Hills có gì?</h2><ul>
<li><strong>Đại bảo tháp Kinh Luân:</strong> bảo tháp dát vàng cao hơn 37 m, nặng khoảng 200 tấn, Guinness thế giới công nhận là đại bảo tháp lớn nhất thế giới ngày 11/12/2022. Khách đi vòng quanh tháp theo chiều kim đồng hồ.</li>
<li><strong>Hai tượng Phật dát vàng cao 10,5 m:</strong> tượng Di Lặc và Phật Trường Thọ đặt ngoài trời trên sườn đồi.</li>
<li><strong>Chánh điện, nhà trưng bày di sản Kim Cương thừa, nhà cúng đèn bơ, cổng Samten Ling, cột biểu tượng Himalaya</strong> – kiến trúc, màu sắc theo lối Tây Tạng.</li>
<li><strong>Cảnh đồi:</strong> quần thể trải trên ba ngọn đồi có thông, nhìn xuống thung lũng Đơn Dương và núi xa; quán cà phê trong khu có tầm nhìn rộng, đẹp lúc chiều.</li>
<li><strong>Xe điện nội khu:</strong> vé tham quan có kèm xe điện nối các khu và một phần nước uống (đổi ở điểm dừng cuối, không phải quán ở cổng – theo localvietnam 5/2026). Có thể hỏi mượn xe lăn.</li>
<li><strong>Nhà hàng chay:</strong> có gói vé kèm bữa ăn chay; sân ngoài nhìn ra thung lũng.</li>
</ul>
<h2 id="t3">Giá vé Samten Hills</h2>
<p>Giá dưới đây lấy từ các nguồn 2025–2026 (Green SM 2/2025, Traveloka 11/2025, các trang du lịch cập nhật 2026), khớp nhau ở mức vé ngày. Gói combo thay đổi theo đợt – xem là <strong>tham khảo</strong> và hỏi lại ở quầy hoặc trang chính thức samtenhills.vn.</p>
<div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Người lớn</th><th>Trẻ em 1–1,4 m, người trên 65 tuổi</th></tr></thead><tbody>
<tr><td>Vé tham quan trong ngày</td><td>250.000 đ</td><td>180.000 đ</td></tr>
<tr><td>Combo An (kèm bữa sáng) – theo bảng 2/2025</td><td>305.000 đ</td><td>235.000 đ</td></tr>
<tr><td>Combo Đêm An – theo bảng 2/2025</td><td>450.000 đ</td><td>350.000 đ</td></tr>
<tr><td>Gói “Năng lượng an lạc” – theo bảng 2/2025</td><td>500.000 đ</td><td>430.000 đ</td></tr>
</tbody></table></div>
<ul><li>Miễn phí: trẻ em dưới 1 m, chư Tăng Ni, người khuyết tật (theo Traveloka, newlifetravel 2025–2026).</li>
<li>Vé có thể mua tại quầy hoặc qua các trang đặt vé; LaDo Travel không bán vé và không nhận hoa hồng.</li></ul>
<h2 id="t4">Giờ mở cửa, nên đi lúc nào</h2><ul>
<li><strong>Giờ mở cửa:</strong> 6:00 – 20:00 mỗi ngày; quầy vé ngừng bán khoảng 18:00. Nhà trưng bày đóng sớm hơn (khoảng 19:00).</li>
<li><strong>Buổi sáng (7:00 – 10:00):</strong> trời mát, ánh nắng chiếu lên tháp vàng đẹp, ít đoàn khách.</li>
<li><strong>Chiều muộn:</strong> ngắm hoàng hôn trên thung lũng từ quán cà phê; nhớ vào trước 18:00.</li>
<li><strong>Mùa:</strong> tháng 11 – 3/4 khô ráo, trời xanh; mùa mưa (khoảng tháng 5 – 10) chiều hay mưa, nên đi buổi sáng.</li>
<li><strong>Tiện lịch bay:</strong> vì gần sân bay Liên Khương, nhiều người ghé ngay sau khi hạ cánh hoặc trước giờ bay về – gửi hành lý trên xe thuê.</li></ul>
<h2 id="t5">Đường đi từ Đà Lạt và sân bay</h2><ul>
<li><strong>Từ trung tâm Đà Lạt (ô tô):</strong> đi đường Ba Tháng Tư hoặc Khe Sanh – đèo Mimosa, vào cao tốc Liên Khương – Prenn, tới vòng xuyến Liên Khương ra lối thứ ba vào quốc lộ 20, đi khoảng 2 km rồi rẽ phải vào đường Bồng Lai, qua cầu rồi theo đường Đa Hoa tới cổng. Khoảng 1 giờ.</li>
<li><strong>Xe máy:</strong> cao tốc Liên Khương – Prenn không cho xe máy; đi đèo Prenn theo quốc lộ 20 xuống Liên Khương rồi rẽ như trên. Đọc thêm <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a>.</li>
<li><strong>Từ sân bay Liên Khương:</strong> khoảng 15 km, chừng 20–30 phút; đi taxi, xe công nghệ hoặc xe thuê theo chuyến. Xem <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a> và <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</li>
<li><strong>Thuê xe cả chuyến:</strong> tiện nhất là thuê xe có tài xế ghép Samten Hills với đón/tiễn sân bay – xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>.</li>
<li>Một trang du lịch (cập nhật 11/2026) có nhắc xe trung chuyển từ ngã ba Bồng Lai vào khu; LaDo Travel chưa kiểm chứng được lịch chạy, nên hỏi trước khi trông vào xe này.</li></ul>
<h2 id="t6">Trang phục và quy định</h2><ul>
<li><strong>Che vai và đầu gối:</strong> áo có tay, quần dài hoặc váy dài qua gối. Theo localvietnam (5/2026), nhân viên có thể không cho vào nếu ăn mặc không phù hợp.</li>
<li><strong>Đi giày thể thao hoặc giày bệt</strong>, mang áo khoác mỏng vì trên đồi gió mạnh.</li>
<li><strong>Giữ yên lặng</strong> trong chánh điện và khi có nghi lễ; hỏi nhân viên trước khi chụp ảnh trong nhà trưng bày, khu thờ.</li>
<li>Đi vòng quanh tháp theo chiều kim đồng hồ; không trèo lên bệ tượng, không xả rác.</li></ul>
<h2 id="t7">Có đáng đi không?</h2>
<p><strong>Nên đi</strong> nếu bạn thích kiến trúc Phật giáo Tây Tạng, muốn chụp ảnh tháp vàng giữa đồi, hoặc đang có vài tiếng trống gần sân bay. <strong>Cân nhắc</strong> nếu ngân sách eo hẹp (vé cao hơn đa số chùa ở Việt Nam), chỉ thích cảnh thiên nhiên hoang sơ, hoặc ở trung tâm Đà Lạt mà không tiện đường sân bay – đi riêng một chuyến mất khoảng 2 tiếng đi về. Khu mới xây, hướng dẫn tiếng Anh còn hạn chế (theo localvietnam 5/2026).</p>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Sân bay Liên Khương</strong> – khoảng 15 km; ghép vào ngày đến hoặc ngày về. Xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</li>
<li><strong>Thác Pongour</strong> – cùng trục quốc lộ 20 phía Liên Khương (từ Đà Lạt khoảng 45–50 km); ghép được trong một ngày đi xe riêng. Xem <a href="../thac-pongour/index.html">thác Pongour</a>.</li>
<li><strong>Đồi chè Cầu Đất – Bảo tàng Trà Long Đỉnh</strong> – khoảng 1 giờ đi xe từ Samten Hills (theo Traveloka). Xem <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>.</li>
<li><strong>Hồ Tuyền Lâm, cáp treo Robin – Thiền viện Trúc Lâm</strong> – trên đường về Đà Lạt qua đèo Prenn, khoảng 1 giờ đi xe. Xem <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> và <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo – Trúc Lâm</a>.</li>
</ul>
'''
FAQ = [
 ('Samten Hills Dalat ở đâu?','Ở thôn Kambute, xã Đơn Dương, tỉnh Lâm Đồng (trước 7/2025 là xã Tu Tra, huyện Đơn Dương), cách sân bay Liên Khương khoảng 15 km và trung tâm Đà Lạt khoảng 35–45 km, đi xe chừng 1 giờ.'),
 ('Giá vé Samten Hills bao nhiêu?','Theo các nguồn 2025–2026, vé tham quan trong ngày khoảng 250.000 đ người lớn, 180.000 đ trẻ em cao 1–1,4 m và người trên 65 tuổi; trẻ dưới 1 m miễn phí. Có thêm các gói combo kèm bữa ăn. Giá có thể thay đổi.'),
 ('Samten Hills mở cửa mấy giờ?','Khoảng 6:00 – 20:00 mỗi ngày, quầy vé đóng khoảng 18:00. Nên đi buổi sáng cho mát và ít khách.'),
 ('Đi Samten Hills mặc gì?','Áo có tay, quần dài hoặc váy dài qua gối (che vai và đầu gối), giày thể thao hoặc giày bệt, thêm áo khoác mỏng vì trên đồi gió.'),
 ('Tham quan Samten Hills mất bao lâu?','Khoảng 2–3 tiếng, thêm khoảng 1 tiếng nếu ăn trưa chay. Tính cả đường đi từ trung tâm Đà Lạt thì nên dành nửa ngày.'),
 ('Samten Hills có xe điện không?','Có. Vé tham quan kèm xe điện nối các khu trong quần thể (theo localvietnam 5/2026), nên người lớn tuổi và trẻ nhỏ vẫn đi được.'),
]
READ = [('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),('thac-pongour','Thác Pongour'),
        ('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo Đà Lạt – Thiền viện Trúc Lâm'),('da-lat-co-gi-choi','Đà Lạt có gì chơi'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt'),('lich-trinh-da-lat','Lịch trình Đà Lạt')]
SRC = [('Nghị quyết 1671/NQ-UBTVQH15 (Báo Lâm Đồng): xã Tu Tra, thị trấn Thạnh Mỹ, xã Đạ Ròn nhập thành xã Đơn Dương','https://baolamdong.vn/toan-van-nghi-quyet-so-1671-nq-ubtvqh15-sap-xep-cac-dvhc-cap-xa-cua-tinh-lam-dong-nam-2025-255777.html'),
       ('Green SM – Samten Hills Đà Lạt (2/2025: thôn Kambute, giờ 6:00–20:00, bảng giá vé và combo, công trình chính, trang phục)','https://www.greensm.com/vn-vi/news/samten-hills-da-lat'),
       ('Traveloka – Review Samten Hills Dalat (11/2025: giá vé, quầy vé đóng 18:00, đường đi qua Bồng Lai – Đa Hoa, Bảo tàng Trà Long Đỉnh khoảng 1 giờ)','https://www.traveloka.com/vi-vn/explore/destination/review-samten-hills-da-lat/420801'),
       ('Klook – Samten Hills Da Lat Ticket (giờ 6:00–20:00, vào cửa cuối 18:00, vé kèm xe điện, địa chỉ Kambute – Tu Tra)','https://www.klook.com/activity/103875-samten-hills-da-lat-ticket'),
       ('Local Vietnam – Samten Hills (cập nhật 5/2026: khoảng 15 km từ sân bay Liên Khương, 2–3 tiếng, xe điện, quy định che vai và gối)','https://localvietnam.com/lam-dong/samten-hills/'),
       ('Newlife Travel – Samten Hills Đà Lạt (cập nhật 11/2026: giá vé, đối tượng miễn phí, xe trung chuyển từ ngã ba Bồng Lai)','https://newlifetravel.vn/samten-hills-da-lat/'),
       ('Gtrip – Samten Hills Dalat (Đại bảo tháp Kinh Luân hơn 37 m, Guinness 11/12/2022)','https://gtrip.vn/vietnam-tours/attractions/samten-hills-dalat')]
ABOUT = {"@type":"TouristAttraction","name":"Samten Hills Dalat","address":"Thôn Kambute, xã Đơn Dương, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1,
      'Quần thể Phật giáo Tây Tạng trên đồi thông ở xã Đơn Dương, gần sân bay Liên Khương: đại bảo tháp Kinh Luân hơn 37 m, vé khoảng 250.000 đ, mở 6:00–20:00, trang phục, đường đi và điểm đi kèm.',
      link_from=['san-bay-lien-khuong-ve-da-lat','thac-pongour','da-lat-co-gi-choi'],
      plan_old='- [ ] Samten Hills – Đồi Thiền (Google ghi Đơn Dương)',
      plan_new='- [x] Samten Hills Dalat – /blog/samten-hills-da-lat/ (đăng 13/12/2026; thôn Kambute, xã Đơn Dương – Tu Tra cũ theo NQ 1671; vé ngày 250k/180k khớp nhiều nguồn 2025–2026, combo theo bảng 2/2025; 6:00–20:00, quầy vé đóng 18:00; khoảng cách Đà Lạt nguồn lệch 30–44 km; TN 2 – kiến trúc tôn giáo, ghi rõ trong bài; chưa thêm CONTACT vì chưa kiểm được hotline chính thức)')
print('broken:', check_links())
