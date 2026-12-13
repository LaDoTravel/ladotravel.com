import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'taxi-da-lat'; DATE = '2026-12-13'
H1 = 'Taxi Đà Lạt 2026 – số tổng đài các hãng, giá cước mỗi km, taxi điện, Grab, taxi sân bay Liên Khương và đi Nha Trang'
TITLE = 'Taxi Đà Lạt 2026: tổng đài các hãng, giá cước, taxi sân bay | LaDo'
DESC = ('Taxi Đà Lạt 2026: Lado (taxi điện VinFast) 1900 1111, Mai Linh 1055, Green SM (Xanh SM) 1555, Quốc Tế, Sao Đỏ; giá mở cửa 5.000–15.000 đ, '
        'cước khoảng 11.500–18.700 đ/km; taxi sân bay Liên Khương, đi Nha Trang, gọi xe ban đêm và cách tránh xe dù.')
LEDE = ('<strong>Taxi Đà Lạt</strong> năm 2026 chủ yếu là taxi điện: hãng Lado đã chuyển đội xe ở Lâm Đồng sang ô tô điện VinFast, Green SM (trước gọi là Xanh SM) cũng chạy taxi điện, '
        'bên cạnh các hãng quen như Mai Linh, Quốc Tế, Sao Đỏ. Bài này gom số tổng đài đã đối chiếu nhiều nguồn, bảng giá cước mỗi km, '
        'giá taxi sân bay Liên Khương, taxi đi Nha Trang, gọi xe ban đêm, và vài mẹo để không gặp xe dù chặt chém.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Số tổng đài taxi Đà Lạt'),('t3','Giá cước taxi Đà Lạt 2026'),('t4','Taxi sân bay Liên Khương'),
       ('t5','Grab, Green SM: gọi xe qua ứng dụng'),('t6','Taxi Đà Lạt đi Nha Trang, đi xa'),('t7','Taxi giá rẻ, taxi 24h và mẹo tránh xe dù'),
       ('t8','Khi nào nên thuê xe thay vì gọi taxi'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì? – máy bay, xe khách, tự lái</a>. Xem thêm: <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt có tài xế</a>, <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Hãng lớn</td><td>Lado (taxi điện VinFast), Green SM (Xanh SM – taxi điện), Mai Linh, Quốc Tế, Sao Đỏ, Hợp tác xã Taxi Đà Lạt</td></tr>
<tr><td>Giá mở cửa</td><td>Khoảng 5.000–15.000 đ tùy hãng (Green SM tính 30.500 đ cho 2 km đầu)</td></tr>
<tr><td>Cước mỗi km (xe 4 chỗ)</td><td>Khoảng 11.500–15.500 đ/km chặng đầu, rẻ dần khi đi xa; xe 7 chỗ khoảng 13.500–18.700 đ/km</td></tr>
<tr><td>Chuyến ngắn trong trung tâm</td><td>Khoảng 5 km thường khoảng 70.000–80.000 đ (tính theo bảng giá các hãng)</td></tr>
<tr><td>Sân bay Liên Khương – trung tâm</td><td>Khoảng 30 km; taxi khoảng 250.000–450.000 đ tùy nguồn và giờ</td></tr>
<tr><td>Ban đêm, lễ Tết</td><td>Có thể cao hơn ban ngày khoảng 10–30%; nên gọi trước 10–15 phút</td></tr>
<tr><td>Ứng dụng</td><td>Lado (ứng dụng riêng), Green SM, Grab (GrabCar tuyến sân bay; GrabBike trong tỉnh)</td></tr>
</tbody></table></div>
<p class="note">Giá trong bài là giá tham khảo tổng hợp từ các nguồn ghi ở cuối bài (chủ yếu Lâm Đồng Tours cập nhật 24/11/2026). Hãng có thể đổi giá bất cứ lúc nào – hỏi tổng đài hoặc xem ứng dụng trước khi đi.</p>

<h2 id="t2">Số tổng đài taxi Đà Lạt</h2>
<p>Trên mạng có rất nhiều danh sách “15 hãng taxi Đà Lạt” nhưng số điện thoại mỗi trang một kiểu. LaDo chỉ giữ lại các số <strong>trùng khớp ở ít nhất hai nguồn độc lập</strong>; hãng nào các nguồn ghi khác nhau thì không đưa số vào bảng.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Hãng</th><th>Loại xe</th><th>Tổng đài</th><th>Nguồn đối chiếu</th></tr></thead><tbody>
<tr><td><strong>Taxi Lado</strong><br><small>Hãng taxi gốc Lâm Đồng; có ứng dụng gọi xe riêng</small></td><td>Ô tô điện VinFast (chuyển đổi ở Lâm Đồng từ 8/2/2025), 4 và 7 chỗ</td><td><a href="tel:19001111">1900 1111</a> · chi nhánh <a href="tel:02633666777">0263 3666 777</a></td><td>Lâm Đồng Tours (11/2026), Green SM (2/2025), Mia (2/2025), Vexere (4/2025)</td></tr>
<tr><td><strong>Green SM (Xanh SM)</strong><br><small>Taxi điện, đặt qua ứng dụng hoặc tổng đài</small></td><td>Ô tô điện VinFast</td><td><a href="tel:1555">1555</a> (từ 14/4/2026, thay số 1900 2088)</td><td>Lâm Đồng Tours (11/2026), Green SM</td></tr>
<tr><td><strong>Taxi Mai Linh</strong></td><td>Xe xăng 4 và 7 chỗ</td><td><a href="tel:1055">1055</a> · Đà Lạt <a href="tel:02633511511">0263 3511 511</a></td><td>Lâm Đồng Tours (11/2026), Vexere (4/2025), Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Taxi Quốc Tế</strong></td><td>4 và 7 chỗ</td><td><a href="tel:02633525252">0263 3525 252</a></td><td>Lâm Đồng Tours (11/2026), Green SM (2/2025), Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Taxi Sao Đỏ (Red Star)</strong><br><small>Giá mở cửa thấp</small></td><td>4 và 7 chỗ</td><td><a href="tel:02633959595">0263 3959 595</a></td><td>Lâm Đồng Tours (11/2026), Vexere (4/2025), Vinpearl (12/2024)</td></tr>
<tr><td><strong>Hợp tác xã Taxi Đà Lạt</strong></td><td>4 và 7 chỗ</td><td><a href="tel:02633556655">0263 3556 655</a></td><td>Lâm Đồng Tours (11/2026), Vinpearl (12/2024)</td></tr>
</tbody></table></div>
<p class="note">Các hãng Thắng Lợi, Hòa Bình, Phương Trang, Vina Gold cũng được nhắc tới ở Đà Lạt nhưng mỗi nguồn ghi một số khác nhau, nên LaDo chưa đưa vào. Muốn gọi các hãng này, mở Google Maps gõ tên hãng + “Đà Lạt”, chọn trang có nhiều đánh giá gần đây. Thấy số sai, anh chị nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a> để LaDo sửa.</p>

<h2 id="t3">Giá cước taxi Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Hãng</th><th>Mở cửa (4 / 7 chỗ)</th><th>Xe 4 chỗ</th><th>Xe 7 chỗ</th></tr></thead><tbody>
<tr><td>Lado</td><td>15.000 / 15.000 đ</td><td>11.800 đ/km; sau 26 km 10.500 đ/km</td><td>18.700 đ/km; sau 26 km 13.500 đ/km</td></tr>
<tr><td>Green SM</td><td>30.500 đ cho 2 km đầu</td><td colspan="2">15.500 đ/km (km 3–12) · 14.500 đ/km (km 13–25) · 12.500 đ/km (từ km 26)</td></tr>
<tr><td>Mai Linh</td><td>10.000 / 11.000 đ</td><td>13.900 đ/km dưới 30 km; 10.300 đ/km trên 30 km</td><td>15.800 đ/km dưới 30 km; 13.600 đ/km trên 30 km</td></tr>
<tr><td>Quốc Tế</td><td>10.000 / 10.000 đ</td><td>15.000 đ/km dưới 30 km; 11.500 đ/km trên 30 km</td><td>18.500 đ/km dưới 30 km; 13.500 đ/km trên 30 km</td></tr>
<tr><td>Sao Đỏ</td><td>5.000 / 5.000 đ</td><td>12.000 đ/km; từ khoảng km 21: 9.000 đ/km</td><td>13.500 đ/km; từ khoảng km 21: 10.000 đ/km</td></tr>
<tr><td>HTX Taxi Đà Lạt</td><td>11.500 / 12.500 đ</td><td>12.500 đ/km; chặng dài 9.000 đ/km</td><td>13.500 đ/km; chặng dài 10.000 đ/km</td></tr>
</tbody></table></div>
<p class="note">Nguồn: Lâm Đồng Tours (cập nhật 24/11/2026). Giá mở cửa mỗi hãng tính cho một quãng ngắn khác nhau (vài trăm mét đến 2 km), nên đừng chỉ so giá mở cửa – hãy so <strong>tổng tiền cả chuyến</strong>.</p>
<ul><li><strong>Ví dụ:</strong> chuyến khoảng 5 km trong trung tâm (từ chợ Đà Lạt đi một khách sạn ven thành phố chẳng hạn) tính theo bảng trên rơi vào khoảng <strong>70.000–80.000 đ</strong> với xe 4 chỗ; xe 7 chỗ đắt hơn khoảng 20–30%.</li>
<li><strong>Đi điểm ngoại ô</strong> như hồ Tuyền Lâm, Cầu Đất, Tà Nung: hỏi trước tài xế có chờ hoặc quay lại đón không, vì gọi xe chiều về ở nơi vắng có thể khó. Đi nhiều điểm trong ngày thì <a href="#t8">thuê xe theo giờ</a> thường lợi hơn.</li>
<li><strong>Taxi điện</strong> (Lado, Green SM) chạy êm, không mùi xăng – dễ chịu với người hay say xe khi lên xuống dốc.</li></ul>

<h2 id="t4">Taxi sân bay Liên Khương</h2>
<p>Sân bay Liên Khương (xã Đức Trọng) cách trung tâm Đà Lạt khoảng <strong>30 km</strong>, đi theo cao tốc Liên Khương – Prenn khoảng 35–50 phút. Giá taxi một chiều xe 4 chỗ được các nguồn ghi khác nhau: khoảng <strong>250.000–350.000 đ</strong> (Vexere, 4/2025), <strong>250.000–400.000 đ</strong> (LocalVietnam, 5/2026), taxi đồng hồ khoảng <strong>350.000–450.000 đ</strong> (Lâm Đồng Tours, 11/2026) – có thể cộng phí trạm thu phí, phí vào sân bay.</p>
<ul><li>Ra hàng taxi chính thức ở cửa sảnh đến, không đi theo người mời chào trong nhà ga. Hỏi giá trọn gói hoặc yêu cầu bật đồng hồ trước khi đi.</li>
<li>Năm 2022, Lâm Đồng đã phạt một số người <strong>mạo danh hãng taxi</strong> quảng cáo trên Google, Zalo, Facebook để chở khách từ sân bay Liên Khương; khách đi những xe này thường trả gấp 2–2,5 lần giá xe chính hãng (Báo Nhân Dân, 11/2022). Hãy gọi đúng số tổng đài của hãng hoặc đặt qua ứng dụng.</li>
<li>Đi nhóm 3–4 người, nhiều hành lý hoặc đến đêm muộn: xe đưa đón đặt trước (khoảng 250.000–330.000 đ xe 4 chỗ) thường rẻ hơn hoặc bằng taxi, lại có người chờ sẵn. So sánh đầy đủ taxi, Grab, xe đưa đón, xe buýt: <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</li>
<li><strong>Taxi Đà Lạt đi sân bay:</strong> gọi tổng đài hoặc đặt xe từ tối hôm trước nếu bay sớm; tính khoảng 50 phút đường đi cộng thời gian làm thủ tục.</li></ul>

<h2 id="t5">Grab, Green SM: gọi xe qua ứng dụng</h2>
<ul><li><strong>Green SM (Xanh SM):</strong> taxi điện, đặt trên ứng dụng Green SM hoặc tổng đài 1555. Từ 8/2025, Lado và Green SM đưa thêm xe VinFast VF 3 vào chở khách du lịch ở Đà Lạt và Đức Trọng, đặt được qua ứng dụng Lado, Green SM hoặc tổng đài 1900 1111 (Green SM, 21/8/2025).</li>
<li><strong>Grab:</strong> có GrabCar tuyến cố định sân bay Liên Khương – Đà Lạt và khu xếp hàng nhận cuốc tại sân bay từ 8/1/2026 (Grab). Trong tỉnh Lâm Đồng có GrabBike (xe ôm công nghệ) (Grab, cập nhật 12/2025). Gọi ô tô Grab trong nội thành có thể phải chờ lâu hơn taxi điện – cứ mở ứng dụng xem trước.</li>
<li><strong>Ứng dụng Lado:</strong> gọi taxi Lado, xem giá dự kiến trước khi đặt.</li>
<li>Lợi ích của ứng dụng: biết giá trước, lưu biển số và tên tài xế, dễ tìm lại đồ để quên. Cài ứng dụng và liên kết thẻ trước chuyến đi, vì sóng điện thoại ở vài điểm ngoại ô khá yếu.</li></ul>

<h2 id="t6">Taxi Đà Lạt đi Nha Trang, đi xa</h2>
<p>Đà Lạt – Nha Trang khoảng 135–140 km qua đèo Khánh Lê. Đi taxi đồng hồ chặng dài thường không lợi; nên gọi tổng đài hỏi <strong>giá hợp đồng trọn gói</strong> hoặc thuê xe riêng có tài xế – xe 7 chỗ một chiều khoảng 2.000.000–2.200.000 đ (giá tham khảo 2026). Đi một mình hoặc hai người thì limousine ghép rẻ hơn nhiều.</p>
<ul><li>Chi tiết giá xe riêng, limousine ghép, tình trạng đèo và chỗ dừng chụp ảnh: <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</li>
<li>Đi các điểm xa trong ngày (thác Pongour, Đambri, Tà Nung…): <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a> hoặc <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</li>
<li>Đường đèo mùa mưa có thể sạt lở, sương mù: xem thêm <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a>.</li></ul>

<h2 id="t7">Taxi giá rẻ, taxi 24h và mẹo tránh xe dù</h2>
<ol><li><strong>Muốn rẻ:</strong> so tổng tiền chứ không chỉ giá mở cửa. Chuyến ngắn, các hãng chênh nhau không nhiều; chuyến dài trên 20–30 km thì hãng có cước giảm sớm (Sao Đỏ, HTX Taxi Đà Lạt từ khoảng km 21) rẻ hơn. Đi 3–4 người, taxi 4 chỗ thường rẻ hơn mỗi người một xe ôm.</li>
<li><strong>Taxi 24h:</strong> các hãng lớn nhận cuốc qua tổng đài cả ngày đêm. Ban đêm, lễ Tết giá có thể cao hơn khoảng 10–30% và xe ít hơn – gọi trước 10–15 phút (Vexere, 4/2025).</li>
<li><strong>Tránh xe dù:</strong> chỉ đi xe có logo hãng, có đồng hồ tính tiền; không lên xe người lạ mời ở bến xe, chợ đêm. Kiểm tra biển số khớp với tin nhắn hoặc ứng dụng.</li>
<li><strong>Hỏi rõ trước khi đi:</strong> phí sân bay, phí cầu đường, phí chờ; với chuyến đi điểm xa thì hỏi giá trọn gói hai chiều.</li>
<li><strong>Chụp biển số</strong>, gửi người nhà khi đi một mình buổi tối; giữ hóa đơn hoặc lịch sử chuyến để tìm lại đồ để quên.</li></ol>

<h2 id="t8">Khi nào nên thuê xe thay vì gọi taxi</h2>
<div class="tblwrap"><table><thead><tr><th>Bạn định…</th><th>Nên chọn</th></tr></thead><tbody>
<tr><td>Đi vài chặng ngắn trong trung tâm, buổi tối đi chợ đêm</td><td>Taxi, taxi điện, GrabBike</td></tr>
<tr><td>Đi nhiều điểm trong ngày, có điểm ngoại ô</td><td>Thuê xe theo giờ hoặc cả ngày: khoảng 200.000–350.000 đ/giờ, cả ngày 6–8 tiếng khoảng 1.200.000–1.800.000 đ (Vexere, 4/2025) – xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a></td></tr>
<tr><td>Tự do, đi cả nhóm bạn trẻ, quen lái xe</td><td><a href="../thue-xe-may-da-lat/index.html">Thuê xe máy</a> hoặc <a href="../thue-xe-tu-lai-da-lat/index.html">thuê ô tô tự lái</a>, <a href="../thue-xe-dien-da-lat/index.html">ô tô điện VF3</a></td></tr>
<tr><td>Không có bằng lái</td><td>Taxi, xe có tài xế, hoặc <a href="../thue-xe-khong-can-bang-lai-da-lat/index.html">các loại xe không cần bằng</a></td></tr>
</tbody></table></div>
<p>So sánh mọi loại xe ở Đà Lạt trong một bài: <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>.</p>
'''
FAQ = [
 ('Số taxi Đà Lạt là bao nhiêu?','Một số tổng đài trùng khớp ở nhiều nguồn: Lado 1900 1111 (chi nhánh 0263 3666 777), Green SM (Xanh SM) 1555, Mai Linh 1055 hoặc 0263 3511 511, Quốc Tế 0263 3525 252, Sao Đỏ 0263 3959 595, Hợp tác xã Taxi Đà Lạt 0263 3556 655.'),
 ('Giá taxi Đà Lạt bao nhiêu 1 km?','Xe 4 chỗ khoảng 11.500–15.500 đồng/km ở chặng đầu và rẻ dần khi đi xa; xe 7 chỗ khoảng 13.500–18.700 đồng/km. Giá mở cửa khoảng 5.000–15.000 đồng, Green SM tính 30.500 đồng cho 2 km đầu (Lâm Đồng Tours, 11/2026).'),
 ('Taxi sân bay Liên Khương về Đà Lạt giá bao nhiêu?','Khoảng 250.000–450.000 đồng một chiều xe 4 chỗ tùy hãng, giờ và nguồn, có thể cộng phí trạm thu phí, phí sân bay. Đi taxi ở hàng taxi chính thức, hoặc đặt xe đưa đón trước khoảng 250.000–330.000 đồng.'),
 ('Taxi Đà Lạt đi sân bay Liên Khương mất bao lâu?','Khoảng 35–50 phút cho 30 km theo cao tốc Liên Khương – Prenn. Nên gọi xe trước, nhất là chuyến bay sáng sớm.'),
 ('Taxi Đà Lạt nào giá rẻ?','Các hãng chênh nhau không nhiều ở chuyến ngắn. Sao Đỏ có giá mở cửa thấp (5.000 đồng); chuyến dài, Sao Đỏ và Hợp tác xã Taxi Đà Lạt giảm cước từ khoảng km 21. Hãy so tổng tiền cả chuyến và hỏi giá trọn gói khi đi xa.'),
 ('Ở Đà Lạt có taxi 24h không?','Có. Các hãng lớn như Lado, Mai Linh, Green SM nhận cuốc qua tổng đài và ứng dụng cả ngày đêm; ban đêm, lễ Tết giá có thể cao hơn khoảng 10–30% và nên gọi trước 10–15 phút.'),
 ('Đi taxi từ Đà Lạt đi Nha Trang được không?','Được, nhưng chặng khoảng 135–140 km nên hỏi giá hợp đồng trọn gói thay vì chạy đồng hồ. Thuê xe riêng 7 chỗ có tài xế khoảng 2.000.000–2.200.000 đồng một chiều; đi ít người thì limousine ghép rẻ hơn.'),
 ('Đà Lạt có Grab, Xanh SM không?','Có. Green SM (Xanh SM) chạy taxi điện ở Đà Lạt, đặt qua ứng dụng hoặc tổng đài 1555. Grab có GrabCar tuyến sân bay Liên Khương – Đà Lạt và GrabBike trong tỉnh; gọi ô tô Grab trong nội thành có thể phải chờ lâu hơn taxi.'),
]
READ = [('di-da-lat-bang-gi','Đi Đà Lạt bằng gì? Máy bay, xe khách, tự lái'),('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt: taxi, Grab, xe đưa đón, xe buýt'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né'),
        ('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe'),('thue-xe-khong-can-bang-lai-da-lat','Thuê xe Đà Lạt không cần bằng lái'),
        ('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Lâm Đồng Tours – Taxi Đà Lạt: giá cước, số điện thoại các hãng (cập nhật 24/11/2026)','https://lamdongtours.com/phuong-tien-di-da-lat/taxi-da-lat/'),
       ('Vexere – Taxi Đà Lạt: 10 hãng taxi (22/4/2025)','https://blog.vexere.com/taxi-da-lat/'),
       ('Green SM – Taxi Đà Lạt (17/2/2025)','https://www.greensm.com/vn-vi/news/taxi-da-lat'),
       ('Green SM – Lado Taxi và Xanh SM đưa VinFast VF 3 thành phương tiện du lịch tại Đà Lạt (21/8/2025)','https://www.greensm.com/vn-vi/news/lado-taxi-va-xanh-sm-dua-vinfast-vf-3-thanh-phuong-tien-du-lich-dac-biet-tai-da-lat'),
       ('Mia – Thông tin taxi Lado (12/2/2025)','https://mia.vn/cam-nang-du-lich/thong-tin-taxi-lado-17812'),
       ('Mia – Tổng hợp các hãng taxi Đà Lạt (8/11/2025)','https://mia.vn/cam-nang-du-lich/tong-hop-cac-hang-taxi-da-lat-19582'),
       ('Vinpearl – Taxi Đà Lạt (18/12/2024)','https://vinpearl.com/vi/taxi-da-lat'),
       ('Grab – GrabCar theo tuyến Liên Khương – Đà Lạt','https://www.grab.com/vn/blog/lienkhuong-dalat/'),
       ('Grab – Grab 2 bánh tại Lâm Đồng (cập nhật 11/12/2025)','https://www.grab.com/vn/blog/driver/lamdong/'),
       ('LocalVietnam – From Airport to Dalat (28/5/2026)','https://localvietnam.com/lam-dong/dalat/from-airport-to-dalat/'),
       ('Báo Nhân Dân – Xử phạt quảng cáo kinh doanh taxi trái phép tại Lâm Đồng (22/11/2022)','https://nhandan.vn/ocop/xu-phat-nhieu-truong-hop-quang-cao-kinh-doanh-taxi-trai-phep-tai-lam-dong-post726280.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Lado (taxi điện) 1900 1111, Mai Linh 1055, Green SM 1555, Quốc Tế, Sao Đỏ; cước khoảng 11.500–18.700 đ/km, taxi sân bay Liên Khương 250.000–450.000 đ, đi Nha Trang, gọi xe ban đêm, tránh xe dù.',
            link_from=['di-da-lat-bang-gi','san-bay-lien-khuong-ve-da-lat','thue-xe-o-to-da-lat','thue-xe-da-lat-di-nha-trang','o-dau-khi-di-da-lat'],
            plan_old='- [ ] taxi-da-lat – "taxi đà lạt" (phụ: liên khương, đi sân bay, giá rẻ, 24h, đi nha trang): các hãng, giá cước, xe công nghệ',
            plan_new='- [x] taxi-da-lat – "taxi đà lạt" (phụ: liên khương, đi sân bay, giá rẻ, 24h, đi nha trang, grab, xanh sm) (13/12/2026) – số tổng đài lấy từ ≥2 nguồn trùng khớp (chưa kiểm Google Maps); Thắng Lợi, Hòa Bình, Phương Trang, Vina Gold mỗi nguồn một số nên chưa đưa vào: vòng Chrome nên kiểm trên Google Maps')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Taxi Đà Lạt</a></h3><p>Tổng đài các hãng, giá cước/km, taxi điện, Grab, taxi sân bay.</p></div>' + tab)
    open(p, 'w').write(s)
    # bài trụ cụm B: thêm link xuống bài con
    p = os.path.join(root, 'blog', 'di-da-lat-bang-gi', 'index.html'); s = open(p).read()
    a = '<a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.'
    assert s.count(a) == 1
    s = s.replace(a, a[:-1] + '; số tổng đài, giá cước các hãng: <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>.')
    open(p, 'w').write(s)
print('broken:', check_links())
