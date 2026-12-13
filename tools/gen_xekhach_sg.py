import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'xe-khach-sai-gon-da-lat'; DATE = '2026-12-13'
H1 = 'Xe khách Sài Gòn Đà Lạt 2026 – nhà xe giường nằm, limousine, giá vé, bến đi, giờ chạy và mẹo chọn chuyến'
TITLE = 'Xe khách Sài Gòn Đà Lạt 2026: nhà xe, giá vé, bến đi | LaDo'
DESC = ('Xe khách Sài Gòn Đà Lạt 2026: khoảng 300 km, 6,5–8 giờ; Phương Trang (FUTA) 1900 6067, Thành Bưởi, Phong Phú, An Anh, Nguyễn Kim, Tiến Oanh; '
        'giá vé giường nằm, limousine, phòng đôi khoảng 200.000–750.000 đ; bến xe Miền Đông mới, Miền Tây, xe có nhà vệ sinh, mang thú cưng.')
LEDE = ('<strong>Xe khách Sài Gòn Đà Lạt</strong> là cách đi Đà Lạt rẻ và tiện nhất từ TP.HCM: mỗi ngày có hàng trăm chuyến giường nằm, limousine, phòng đôi chạy gần như suốt 24 giờ, '
        'quãng đường khoảng 300 km mất chừng 6,5–8 giờ. Bài này gom số tổng đài các nhà xe lớn đã đối chiếu nhiều nguồn, giá vé theo loại xe, bến đi ở TP.HCM, nơi xuống xe ở Đà Lạt, '
        'xe có nhà vệ sinh, mang thú cưng – và mẹo chọn chuyến để đến nơi đúng giờ đẹp.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Các nhà xe khách Sài Gòn Đà Lạt'),('t3','Giá vé xe khách Sài Gòn Đà Lạt theo loại xe'),
       ('t4','Bến đi ở TP.HCM, nơi xuống xe ở Đà Lạt'),('t5','Nên đi chuyến mấy giờ?'),('t6','Xe có nhà vệ sinh, mang thú cưng, hành lý'),
       ('t7','Đặt vé và mẹo tránh xe dù'),('t8','Từ bến xe vào trung tâm Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì? – máy bay, xe khách, tự lái</a>. Xem thêm: <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>, <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt có tài xế</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Quãng đường</td><td>Khoảng 300 km, chủ yếu theo quốc lộ 20 qua Bảo Lộc</td></tr>
<tr><td>Thời gian</td><td>Khoảng 6 giờ 30 – 8 giờ (gồm 1–2 lần dừng nghỉ); lễ, Tết có thể lâu hơn</td></tr>
<tr><td>Nhà xe lớn</td><td>Phương Trang (FUTA), Thành Bưởi, Phong Phú, An Anh, Nguyễn Kim, Tiến Oanh… – trên MoMo có hơn 20 nhà xe chạy tuyến</td></tr>
<tr><td>Giá vé</td><td>Vé thấp nhất trên MoMo khoảng 199.000 đ; giường nằm, limousine thường khoảng 250.000–450.000 đ; phòng đôi cao cấp đến khoảng 750.000 đ</td></tr>
<tr><td>Giờ chạy</td><td>Gần như cả ngày đêm: chuyến sớm nhất khoảng 0:00, muộn nhất khoảng 23:30 (MoMo)</td></tr>
<tr><td>Bến đi TP.HCM</td><td>Bến xe Miền Đông mới, bến xe Miền Tây, bến xe An Sương và văn phòng các nhà xe ở trung tâm</td></tr>
<tr><td>Nơi xuống ở Đà Lạt</td><td>Bến xe liên tỉnh Đà Lạt (01 Tô Hiến Thành, phường Xuân Hương – Đà Lạt, cách trung tâm khoảng 2–3 km) hoặc văn phòng nhà xe trong thành phố</td></tr>
</tbody></table></div>
<p class="note">Giá trong bài là giá tham khảo tổng hợp từ các nguồn ghi cuối bài (2024–2026). Giá thay đổi theo ngày, giờ, loại giường và dịp lễ – xem giá thật trên trang đặt vé hoặc gọi tổng đài nhà xe trước khi đi.</p>

<h2 id="t2">Các nhà xe khách Sài Gòn Đà Lạt</h2>
<p>Danh sách “top nhà xe đi Đà Lạt” trên mạng rất nhiều, mỗi trang một số điện thoại. LaDo chỉ giữ các nhà xe có <strong>số tổng đài trùng khớp ở ít nhất hai nguồn độc lập</strong>. Bạn gọi thẳng nhà xe để hỏi giờ, giá và điểm đón – LaDo không nhận đặt vé, không lấy hoa hồng.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Nhà xe</th><th>Loại xe (theo nguồn)</th><th>Tổng đài</th><th>Nguồn đối chiếu</th></tr></thead><tbody>
<tr><td><strong>Phương Trang (FUTA Bus Lines)</strong><br><small>Nhiều chuyến nhất, chạy gần như mỗi 30 phút</small></td><td>Limousine giường nằm 34 chỗ</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (12/2024), MoMo (11/2024), VinWonders (7/2025), Mia (7/2026)</td></tr>
<tr><td><strong>Thành Bưởi</strong><br><small>Bến ở đường Lê Hồng Phong, quận 5 cũ</small></td><td>Giường nằm, limousine giường đôi</td><td><a href="tel:19006079">1900 6079</a></td><td>Vinpearl (12/2024), VinWonders (7/2025), Vietnamtourism (12/2026)</td></tr>
<tr><td><strong>Phong Phú</strong></td><td>Limousine phòng đôi, phòng cao cấp</td><td><a href="tel:19009222">1900 9222</a></td><td>Vinpearl (12/2024), Báo Lâm Đồng (2/2024), Mia (11/2025)</td></tr>
<tr><td><strong>An Anh Limousine</strong></td><td>Giường nằm, limousine phòng đơn và phòng đôi</td><td><a href="tel:19008678">1900 8678</a></td><td>Vinpearl (12/2024), Báo Lâm Đồng (2/2024), Mia (11/2025), VinWonders (7/2025)</td></tr>
<tr><td><strong>Nguyễn Kim</strong></td><td>Phòng nằm, giường đơn và giường đôi</td><td><a href="tel:19004699">1900 4699</a></td><td>Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Tiến Oanh</strong><br><small>Nhiều chuyến đêm, từ khoảng 23:00</small></td><td>Giường nằm 34 chỗ, limousine phòng đôi</td><td><a href="tel:19006084">1900 6084</a></td><td>Báo Lâm Đồng (2/2024), Mia (11/2025)</td></tr>
</tbody></table></div>
<p class="note">Các nhà xe Điền Linh, Long Vân, Trọng Minh, Kumho Samco, Tân Quang Dũng, Thanh Bình Xanh, Limousine Amazing, Đà Lạt Ơi… cũng chạy tuyến này nhưng các nguồn ghi số điện thoại khác nhau, nên LaDo chưa đưa số vào bảng. Muốn gọi các nhà xe này, mở Google Maps gõ tên nhà xe + “Đà Lạt”, chọn trang có nhiều đánh giá gần đây, hoặc xem trên trang đặt vé. Thấy số sai, anh chị nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a> để LaDo sửa.</p>

<h2 id="t3">Giá vé xe khách Sài Gòn Đà Lạt theo loại xe</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Giá tham khảo</th><th>Hợp với ai</th></tr></thead><tbody>
<tr><td>Giường nằm thường (34–40 chỗ, 2 tầng)</td><td>Khoảng 200.000–320.000 đ</td><td>Đi tiết kiệm, ngủ được trên xe</td></tr>
<tr><td>Limousine giường nằm (rèm che, sạc điện thoại)</td><td>Khoảng 270.000–450.000 đ</td><td>Muốn yên tĩnh hơn, chỗ nằm rộng hơn</td></tr>
<tr><td>Limousine phòng (cabin) đơn / đôi, 21–24 phòng</td><td>Phòng đơn khoảng 330.000–450.000 đ; phòng đôi khoảng 350.000–750.000 đ</td><td>Cặp đôi, gia đình có trẻ nhỏ, người khó ngủ trên xe</td></tr>
</tbody></table></div>
<p class="note">Tổng hợp từ MoMo (10/2024 và trang vé 2026: thấp nhất 199.000 đ, cao nhất 699.000 đ), Vinpearl (12/2024), VinWonders (7/2025), Mia (11/2025). Trang đặt vé quốc tế thường hiển thị giá cao hơn (Vietnamtourism ghi từ khoảng 410.000 đ, 12/2026) vì có phí dịch vụ.</p>
<ul><li><strong>Lễ, Tết, cuối tuần, tháng 12</strong>: giá có thể cao hơn và hết vé sớm – nên đặt trước vài ngày, Tết thì trước vài tuần.</li>
<li><strong>Phòng đôi</strong> tính giá theo phòng hoặc theo người tùy nhà xe – hỏi rõ trước khi chuyển khoản.</li>
<li>Đi 4–7 người, có trẻ nhỏ hoặc muốn dừng chụp ảnh dọc đường: thuê nguyên xe riêng có tài xế (Vietnamtourism ghi khoảng 2.340.000 đ/xe, 12/2026) đôi khi không chênh nhiều so với mua lẻ vé phòng đôi.</li></ul>

<h2 id="t4">Bến đi ở TP.HCM, nơi xuống xe ở Đà Lạt</h2>
<ul><li><strong>Bến xe Miền Đông mới</strong> (TP. Thủ Đức cũ, gần ga metro Bến xe Suối Tiên): nhiều nhà xe đi Đà Lạt xuất bến ở đây, trong đó có Phương Trang.</li>
<li><strong>Bến xe Miền Tây</strong> (395 Kinh Dương Vương) và <strong>bến xe An Sương</strong>: tiện cho người ở phía tây, Bình Tân, Hóc Môn, Củ Chi.</li>
<li><strong>Văn phòng nhà xe trong trung tâm</strong> (quận 1, quận 5, Tân Bình cũ…): nhiều nhà xe limousine đón ở văn phòng riêng, có xe trung chuyển đón tận nơi trong nội thành – hỏi khi đặt vé.</li>
<li><strong>Ở Đà Lạt</strong>: xe thường vào <strong>bến xe liên tỉnh Đà Lạt</strong> (01 Tô Hiến Thành, phường Xuân Hương – Đà Lạt, trước là phường 3) hoặc trả khách ở văn phòng nhà xe trong thành phố. Một số nhà xe trả khách dọc đường (Bảo Lộc, Di Linh, Đức Trọng, đèo Prenn) và trung chuyển miễn phí về khách sạn trong trung tâm – hỏi trước.</li></ul>
<p>Đường đi chủ yếu theo quốc lộ 20, qua đèo Bảo Lộc, thường dừng nghỉ ở khu Madagui hoặc Bảo Lộc. Cao tốc Tân Phú – Bảo Lộc đang thi công (khởi công 12/2025), chưa đi được. Muốn ghé dọc đường: <a href="../khu-du-lich-rung-madagui/index.html">rừng Madagui</a>, <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a>.</p>

<h2 id="t5">Nên đi chuyến mấy giờ?</h2>
<div class="tblwrap"><table><thead><tr><th>Đi lúc</th><th>Đến Đà Lạt khoảng</th><th>Ưu – nhược</th></tr></thead><tbody>
<tr><td>22:00 – 23:30 (chuyến đêm)</td><td>5:00 – 7:00 sáng</td><td>Ngủ trên xe, tiết kiệm một đêm khách sạn, kịp <a href="../san-may-da-lat/index.html">săn mây</a> buổi sáng; nhưng đến sớm khi chưa nhận phòng được</td></tr>
<tr><td>6:00 – 9:00 sáng</td><td>Chiều</td><td>Thấy cảnh đèo Bảo Lộc, nhận phòng vừa giờ; mất trọn một ngày đi đường</td></tr>
<tr><td>Trưa, chiều</td><td>Tối</td><td>Ít người, dễ có vé; nhưng qua đèo lúc trời tối, sương mù mùa mưa</td></tr>
</tbody></table></div>
<p>Đi chuyến đêm thì nên đặt trước khách sạn cho phép gửi hành lý từ sáng, hoặc trả thêm để nhận phòng sớm. Sáng sớm Đà Lạt có thể chỉ 12–15°C, mang sẵn áo khoác trong balo xách tay – xem <a href="../da-lat-thang-12/index.html">thời tiết Đà Lạt tháng 12</a>.</p>

<h2 id="t6">Xe có nhà vệ sinh, mang thú cưng, hành lý</h2>
<ul><li><strong>Xe có nhà vệ sinh:</strong> một số xe limousine phòng có WC trên xe – MoMo (10/2024) ghi Long Vân, Tân Quang Dũng, Trọng Minh, Tiến Oanh (limousine), Thanh Bình Xanh (limousine đôi) có WC. Xe giường nằm thường dừng nghỉ 1–2 lần. Mỗi xe một khác, hỏi lại nhà xe khi đặt.</li>
<li><strong>Mang thú cưng:</strong> không có quy định chung – nhiều nhà xe không cho chó mèo lên khoang khách, một số nhận nếu để trong lồng, giỏ kín và gửi khoang hành lý hoặc trả thêm phí. Gọi tổng đài hỏi trước, đừng mang tới bến mới hỏi. Đi cùng thú cưng lớn thì thuê xe riêng dễ hơn.</li>
<li><strong>Hành lý:</strong> vali gửi khoang dưới, mang lên giường chỉ túi nhỏ. Đồ có giá trị, giấy tờ, sạc dự phòng giữ bên người. Mang xe máy theo xe khách phải hỏi trước, thường tính phí riêng.</li>
<li><strong>Say xe:</strong> đoạn đèo Bảo Lộc và đèo Prenn nhiều khúc cua; người hay say nên chọn giường tầng dưới, phía trước, ăn nhẹ trước khi đi.</li></ul>

<h2 id="t7">Đặt vé và mẹo tránh xe dù</h2>
<ol><li><strong>Đặt vé</strong> qua tổng đài, ứng dụng/website nhà xe, hoặc trang bán vé (Vexere, MoMo…). Kiểm tra tên nhà xe, giờ chạy, điểm đón, loại giường trên vé điện tử.</li>
<li><strong>Không mua vé người lạ</strong> mời ở cổng bến xe hay qua các trang mạng xã hội không rõ tên; đó dễ là xe dù, xe “ghép” không đúng nhà xe, bỏ khách dọc đường.</li>
<li><strong>Có mặt trước giờ chạy 15–30 phút</strong>; nếu đặt trung chuyển, sẵn sàng sớm vì xe trung chuyển đón nhiều điểm.</li>
<li><strong>Lưu số tổng đài và biển số xe</strong>; quên đồ trên xe thì gọi ngay tổng đài, đọc giờ chạy và số ghế.</li>
<li><strong>Chiều về</strong> (Đà Lạt – Sài Gòn) cuối kỳ lễ, Chủ nhật chiều rất đông – đặt vé chiều về cùng lúc chiều đi.</li></ol>

<h2 id="t8">Từ bến xe vào trung tâm Đà Lạt</h2>
<p>Bến xe liên tỉnh cách hồ Xuân Hương khoảng 2–3 km. Hỏi trước nhà xe có <strong>trung chuyển miễn phí</strong> về khách sạn không; nếu không, gọi <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a> (taxi điện Lado, Green SM, Mai Linh…) – chuyến vài km trong trung tâm khoảng vài chục nghìn đồng. Muốn tự chạy xe khi ở Đà Lạt: <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> (nhiều tiệm giao xe tận bến) hoặc xem so sánh các loại xe trong <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>.</p>
'''
FAQ = [
 ('Xe khách Sài Gòn Đà Lạt giá bao nhiêu?','Giường nằm thường khoảng 200.000–320.000 đồng, limousine giường nằm khoảng 270.000–450.000 đồng, limousine phòng đôi khoảng 350.000–750.000 đồng (giá tham khảo 2024–2026). Lễ, Tết giá có thể cao hơn.'),
 ('Xe Phương Trang đi Đà Lạt số tổng đài bao nhiêu?','Tổng đài Phương Trang (FUTA Bus Lines) là 1900 6067. Phương Trang chạy limousine giường nằm 34 chỗ, gần như mỗi 30 phút một chuyến, xuất bến ở bến xe Miền Đông mới, Miền Tây, An Sương.'),
 ('Đi xe khách từ Sài Gòn lên Đà Lạt mất bao lâu?','Khoảng 6 giờ 30 đến 8 giờ cho quãng đường khoảng 300 km theo quốc lộ 20, gồm 1–2 lần dừng nghỉ. Dịp lễ, Tết hoặc kẹt xe đèo Bảo Lộc có thể lâu hơn.'),
 ('Xe khách Sài Gòn Đà Lạt nào có nhà vệ sinh?','Một số xe limousine phòng có WC trên xe, ví dụ theo MoMo: Long Vân, Tân Quang Dũng, Trọng Minh, Tiến Oanh (limousine), Thanh Bình Xanh (limousine đôi). Xe giường nằm thường dừng nghỉ dọc đường. Hãy hỏi lại nhà xe khi đặt vì mỗi xe một khác.'),
 ('Xe khách đi Đà Lạt có cho mang thú cưng không?','Không có quy định chung. Nhiều nhà xe không cho chó mèo lên khoang khách; một số nhận nếu để trong lồng kín, gửi khoang hành lý hoặc thu thêm phí. Gọi tổng đài nhà xe hỏi trước khi đặt.'),
 ('Xe giường nằm hay limousine đi Đà Lạt tốt hơn?','Giường nằm rẻ hơn, hợp đi tiết kiệm. Limousine, nhất là limousine phòng, rộng và yên tĩnh hơn, có rèm hoặc cửa riêng, một số xe có WC – hợp cặp đôi, gia đình có trẻ nhỏ, người khó ngủ trên xe.'),
 ('Xe khách Sài Gòn Đà Lạt đi bến nào?','Các bến chính ở TP.HCM là bến xe Miền Đông mới, bến xe Miền Tây, bến xe An Sương; nhiều nhà xe limousine đón ở văn phòng riêng trong trung tâm và có xe trung chuyển. Ở Đà Lạt, xe thường vào bến xe liên tỉnh (01 Tô Hiến Thành) hoặc văn phòng nhà xe.'),
 ('Nên đi xe khách Sài Gòn Đà Lạt chuyến đêm hay ban ngày?','Chuyến đêm (22:00–23:30) giúp ngủ trên xe, tới Đà Lạt sáng sớm, tiết kiệm một đêm khách sạn. Chuyến sáng giúp ngắm đèo Bảo Lộc và nhận phòng vừa giờ. Tránh qua đèo lúc tối trời mùa mưa nếu dễ say xe.'),
]
READ = [('di-da-lat-bang-gi','Đi Đà Lạt bằng gì? Máy bay, xe khách, tự lái'),('taxi-da-lat','Taxi Đà Lạt: tổng đài các hãng, giá cước'),
        ('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),
        ('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe'),('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?'),
        ('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('MoMo – Vé xe khách từ Hồ Chí Minh đi Đà Lạt (trang vé 2026)','https://www.momo.vn/ve-xe/ve-xe-khach-tu-ho-chi-minh-di-da-lat'),
       ('MoMo – Top 10 nhà xe limousine đi Đà Lạt (1/10/2024)','https://www.momo.vn/blog/dat-ve-xe-di-da-lat-c101dt1684'),
       ('MoMo – Xe Phương Trang đi Đà Lạt (8/11/2024)','https://www.momo.vn/blog/dat-ve-xe-phuong-trang-di-da-lat-c101dt1740'),
       ('Vinpearl – Top 16 nhà xe đi Đà Lạt (18/12/2024)','https://vinpearl.com/vi/nha-xe-di-da-lat'),
       ('VinWonders – Xe đi Đà Lạt từ Sài Gòn (30/7/2025)','https://vinwonders.com/?p=76842'),
       ('Mia – Nhà xe giường đôi đi Đà Lạt (28/11/2025)','https://mia.vn/cam-nang-du-lich/nha-xe-giuong-doi-di-da-lat-19719'),
       ('Mia – Xe Phương Trang (7/2026)','https://mia.vn/cam-nang-du-lich/xe-phuong-trang-17836'),
       ('Báo Lâm Đồng – Top 6 nhà xe limousine Sài Gòn đi Đà Lạt (2/2024)','https://baolamdong.vn/thong-tin-can-biet/202402/top-6-nha-xe-limousine-sai-gon-di-da-lat-cap-nhat-moi-nhat-dat-ve-nhanh-9be08f2/'),
       ('Vietnamtourism – TP.HCM đi Đà Lạt (cập nhật 1/12/2026)','https://www.vietnamtourism.com/vi/transport/ho-chi-minh-city-da-lat'),
       ('Green SM – Bến xe liên tỉnh Đà Lạt (25/3/2025)','https://www.greensm.com/vn-vi/news/ben-xe-lien-tinh-da-lat'),
       ('Tuổi Trẻ – Khởi công cao tốc Tân Phú – Bảo Lộc (12/2025)','https://tuoitre.vn/khoi-cong-cao-toc-tan-phu-bao-loc-vao-ngay-19-12-2025121611303771.htm')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Khoảng 300 km, 6,5–8 giờ; Phương Trang 1900 6067, Thành Bưởi, Phong Phú, An Anh, Nguyễn Kim, Tiến Oanh; giường nằm, limousine, phòng đôi khoảng 200.000–750.000 đ; bến đi, chuyến đêm, xe có WC, thú cưng.',
            link_from=['di-da-lat-bang-gi','taxi-da-lat','khu-du-lich-rung-madagui','bao-loc-co-gi-choi','o-dau-khi-di-da-lat'],
            plan_old='- [ ] xe-khach-sai-gon-da-lat – "xe khách đi đà lạt" / "xe khách sài gòn đà lạt" (phụ: phương trang, có nhà vệ sinh, cho mang thú cưng, giường nằm, limousine)',
            plan_new='- [x] xe-khach-sai-gon-da-lat – "xe khách sài gòn đà lạt" (phụ: phương trang, có nhà vệ sinh, cho mang thú cưng, giường nằm, limousine, bến nào, chuyến đêm) (13/12/2026) – số tổng đài lấy từ ≥2 nguồn trùng khớp (chưa kiểm Google Maps); Điền Linh, Long Vân, Trọng Minh, Kumho… mỗi nguồn một số nên chưa đưa vào: vòng Chrome nên kiểm trên Google Maps')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/taxi-da-lat/index.html">Taxi Đà Lạt</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Xe khách Sài Gòn Đà Lạt</a></h3><p>Nhà xe, giá vé giường nằm, limousine, bến đi, chuyến đêm.</p></div>' + tab)
    open(p, 'w').write(s)
    # bài trụ cụm B
    p = os.path.join(root, 'blog', 'di-da-lat-bang-gi', 'index.html'); s = open(p).read()
    a = 'Đi đêm để ngủ trên xe, sáng sớm tới nơi.'
    assert s.count(a) == 1
    s = s.replace(a, a + ' Số tổng đài, giá vé từng loại xe, bến đi: <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn Đà Lạt</a>.')
    open(p, 'w').write(s)
    # trang tổng dịch vụ
    g = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../taxi-da-lat/index.html">Taxi Đà Lạt</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Xe khách Sài Gòn Đà Lạt</a></h3><p>Phương Trang 1900 6067, Thành Bưởi, Phong Phú, An Anh; giường nằm, limousine khoảng 200.000–750.000 đ, 6,5–8 giờ.</p></div>\\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
