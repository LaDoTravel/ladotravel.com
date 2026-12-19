import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'xe-khach-nha-trang-da-lat'; DATE = '2026-12-19'
H1 = 'Xe khách Nha Trang Đà Lạt 2026 – nhà xe limousine, giường nằm, giá vé, giờ chạy, bến đón và đèo Khánh Lê'
TITLE = 'Xe khách Nha Trang Đà Lạt 2026: nhà xe, giá vé, giờ chạy | LaDo'
DESC = ('Xe khách Nha Trang Đà Lạt 2026: khoảng 135 km qua đèo Khánh Lê, 3–4 giờ; Phương Trang 1900 6067, Cúc Tùng 1900 6606, Khanh Phong, Vũ Hương; '
        'vé khoảng 120.000–300.000 đ, limousine, giường nằm, chuyến từ 6–7 giờ sáng đến chiều, bến xe phía Nam Nha Trang, mang thú cưng, say xe.')
LEDE = ('<strong>Xe khách Nha Trang Đà Lạt</strong> là cách rẻ nhất để đi từ biển lên núi: quãng đường khoảng 135 km qua đèo Khánh Lê, xe chạy chừng 3–4 giờ, '
        'vé phổ biến khoảng 120.000–300.000 đồng. Bài này gom số tổng đài các nhà xe đã đối chiếu nhiều nguồn, giá vé theo loại xe, giờ chạy, nơi đón ở Nha Trang, '
        'nơi xuống ở Đà Lạt, tình trạng đèo mùa mưa – và mẹo chọn chuyến để khỏi say xe.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Các nhà xe khách Nha Trang Đà Lạt'),('t3','Giá vé xe khách Nha Trang Đà Lạt theo loại xe'),
       ('t4','Giờ chạy: nên đi chuyến nào?'),('t5','Bến đón ở Nha Trang, nơi xuống ở Đà Lạt'),('t6','Đường đi: đèo Khánh Lê và đường vòng'),
       ('t7','Hành lý, thú cưng, say xe'),('t8','Xe khách hay thuê xe riêng?'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì? – máy bay, xe khách, tự lái</a>. Xem thêm: <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn Đà Lạt</a>, <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe riêng Đà Lạt đi Nha Trang</a>, <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Quãng đường</td><td>Khoảng 134–135 km theo quốc lộ 27C qua đèo Khánh Lê; khoảng 179 km nếu đi vòng quốc lộ 1 – 27B – đèo Ngoạn Mục</td></tr>
<tr><td>Thời gian</td><td>Xe khách khoảng 3–4 giờ (đi vòng lâu hơn khoảng 1 giờ)</td></tr>
<tr><td>Nhà xe</td><td>Phương Trang (FUTA), Cúc Tùng, Khanh Phong, Vũ Hương, Lạc Hồng, The Sinh Tourist, Cát Thiên Hải, An Phú Travel… – trên MoMo có khoảng 14 nhà xe chạy tuyến Khánh Hòa – Lâm Đồng</td></tr>
<tr><td>Giá vé</td><td>Phổ biến khoảng 120.000–300.000 đ/người; limousine VIP, cabin có nơi đến khoảng 400.000–680.000 đ</td></tr>
<tr><td>Giờ chạy</td><td>Phần lớn chuyến chạy ban ngày, khoảng 6:00–17:30; một số chuyến đêm của xe tuyến dài đi qua</td></tr>
<tr><td>Đón ở Nha Trang</td><td>Bến xe phía Nam Nha Trang (đại lộ Võ Nguyên Giáp, cách trung tâm khoảng 8 km), văn phòng nhà xe trong thành phố, đón tận khách sạn (tùy nhà xe)</td></tr>
<tr><td>Xuống ở Đà Lạt</td><td>Bến xe liên tỉnh Đà Lạt (01 Tô Hiến Thành, phường Xuân Hương – Đà Lạt) hoặc văn phòng nhà xe trong trung tâm</td></tr>
</tbody></table></div>
<p class="note">Giá và giờ trong bài là thông tin tham khảo tổng hợp từ các nguồn ghi cuối bài (2024–2026). Giá thay đổi theo ngày, loại xe và dịp lễ – gọi tổng đài nhà xe hoặc xem trang đặt vé trước khi đi.</p>

<h2 id="t2">Các nhà xe khách Nha Trang Đà Lạt</h2>
<p>Mỗi trang “top nhà xe Nha Trang Đà Lạt” ghi một số điện thoại khác nhau. LaDo chỉ giữ các nhà xe có <strong>số tổng đài trùng khớp ở ít nhất hai nguồn độc lập</strong>. Bạn gọi thẳng nhà xe hỏi giờ, giá và điểm đón – LaDo không bán vé, không lấy hoa hồng.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Nhà xe</th><th>Loại xe, giờ chạy (theo nguồn)</th><th>Tổng đài</th><th>Nguồn đối chiếu</th></tr></thead><tbody>
<tr><td><strong>Phương Trang (FUTA Bus Lines)</strong><br><small>Đón, trả ở bến xe Đà Lạt – bến xe phía Nam Nha Trang</small></td><td>Giường nằm / limousine giường nằm; vé tham khảo khoảng 135.000–200.000 đ</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (8/2025), Green SM (2/2025), VinWonders (7/2025)</td></tr>
<tr><td><strong>Cúc Tùng</strong><br><small>Văn phòng Đà Lạt: 01 Tô Hiến Thành; Nha Trang: 198 Ngô Gia Tự</small></td><td>Ghế 16 chỗ, giường nằm, limousine 9–11 chỗ; khoảng 12 chuyến/ngày, từ Nha Trang khoảng 6:00–17:00, từ Đà Lạt khoảng 6:30–17:30</td><td><a href="tel:19006606">1900 6606</a></td><td>Mia (7/2026), Vinpearl (8/2025), Toplist</td></tr>
<tr><td><strong>Khanh Phong</strong><br><small>Nha Trang: số 4 Trần Phú; Đà Lạt: 37 Nguyễn Văn Cừ (theo Mia)</small></td><td>Limousine 11 chỗ; Mia (8/2025) ghi 4 chuyến/ngày mỗi chiều, vé khoảng 160.000–230.000 đ</td><td><a href="tel:02583595595">0258 3595 595</a><br><a href="tel:02583823999">0258 3823 999</a></td><td>Mia (8/2025), Vinpearl (8/2025), Green SM (2/2025)</td></tr>
<tr><td><strong>Vũ Hương</strong></td><td>Ghế ngồi 16 chỗ; Green SM ghi khoảng 2 giờ một chuyến, vé khoảng 120.000–150.000 đ</td><td><a href="tel:0913660078">0913 660 078</a></td><td>Vinpearl (8/2025), Green SM (2/2025)</td></tr>
</tbody></table></div>
<p class="note">Lạc Hồng, The Sinh Tourist (Sinh Cafe), Hạnh Cafe, Cát Thiên Hải, An Phú Travel, Dalat Open, Nam Phương, Xe Nhà… cũng chạy tuyến này nhưng các nguồn ghi số điện thoại hoặc địa chỉ khác nhau (có số còn mã vùng cũ), nên LaDo chưa đưa số vào bảng. Muốn gọi các nhà xe này, mở Google Maps gõ tên nhà xe + “Nha Trang” hoặc “Đà Lạt”, chọn trang có nhiều đánh giá gần đây, hoặc xem trên trang đặt vé (MoMo, Vexere…). Thấy số sai, anh chị nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a> để LaDo sửa.</p>

<h2 id="t3">Giá vé xe khách Nha Trang Đà Lạt theo loại xe</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Giá tham khảo</th><th>Hợp với ai</th></tr></thead><tbody>
<tr><td>Ghế ngồi 16–29 chỗ</td><td>Khoảng 120.000–180.000 đ</td><td>Đi tiết kiệm, hành lý gọn</td></tr>
<tr><td>Giường nằm (34–45 chỗ)</td><td>Khoảng 135.000–250.000 đ</td><td>Muốn nằm nghỉ, người dễ mỏi lưng</td></tr>
<tr><td>Limousine 9–11 chỗ (ghế rộng, thường đón tận nơi)</td><td>Khoảng 160.000–300.000 đ; loại VIP có nơi đến khoảng 430.000–600.000 đ</td><td>Muốn nhanh, ít điểm dừng, được đón ở khách sạn</td></tr>
<tr><td>Cabin VIP / limousine phòng</td><td>Từ khoảng 400.000 đ (Vietnamtourism, 12/2026)</td><td>Cặp đôi, người muốn riêng tư</td></tr>
</tbody></table></div>
<p class="note">Tổng hợp từ Vinpearl (8/2025: khoảng 100.000–400.000 đ tùy nhà xe), Green SM (2/2025: khoảng 135.000–240.000 đ), VinWonders (7/2025: khoảng 180.000–250.000 đ), MoMo (trang vé Khánh Hòa – Lâm Đồng: thấp nhất 180.000 đ, cao nhất 680.000 đ) và Vietnamtourism (1/12/2026: thấp nhất khoảng 250.000 đ, limousine từ 300.000 đ – trang quốc tế thường cộng phí dịch vụ). Giá các bài 2025 có thể đã tăng.</p>
<ul><li><strong>Lễ, Tết, cuối tuần, tháng 12</strong> (Noel, Tết dương lịch, <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa Đà Lạt</a>): xe hết chỗ sớm – đặt trước vài ngày.</li>
<li><strong>Xe đón tận khách sạn</strong>: hỏi rõ khu vực được đón miễn phí; ở xa trung tâm có thể phải ra điểm hẹn.</li>
<li><strong>Xe tuyến dài</strong> (từ Quy Nhơn, Đà Nẵng… đi Đà Lạt qua Nha Trang) cũng bán vé chặng Nha Trang – Đà Lạt, có cả chuyến đêm; hỏi giờ xe ghé Nha Trang thật sự vì có thể trễ.</li></ul>

<h2 id="t4">Giờ chạy: nên đi chuyến nào?</h2>
<p>Khác tuyến Sài Gòn, tuyến Nha Trang – Đà Lạt chủ yếu chạy <strong>ban ngày</strong>: VinWonders (7/2025) ghi chuyến sớm nhất khoảng 7:00, muộn nhất khoảng 17:30; Cúc Tùng có chuyến từ khoảng 6:00 (Mia, 7/2026). Trang MoMo hiển thị chuyến từ 0:00 đến 23:30 vì gồm cả xe tuyến dài đi qua.</p>
<div class="tblwrap"><table><thead><tr><th>Đi lúc</th><th>Đến nơi khoảng</th><th>Ưu – nhược</th></tr></thead><tbody>
<tr><td>6:00 – 9:00 sáng</td><td>10:00 – 13:00</td><td>Qua đèo lúc trời sáng, ít sương; tới Đà Lạt kịp ăn trưa, chiều đi chơi. Nên chọn nhất.</td></tr>
<tr><td>11:00 – 14:00</td><td>Chiều</td><td>Vừa giờ nhận phòng; mùa mưa (khoảng tháng 9–12) chiều trên đèo hay mưa, sương mù</td></tr>
<tr><td>16:00 – 17:30</td><td>Tối</td><td>Tiết kiệm được ngày tắm biển; nhưng qua đèo lúc chập tối, khi thời tiết xấu có thể bị cấm đèo theo giờ</td></tr>
</tbody></table></div>
<p>Lên tới Đà Lạt trời lạnh hơn Nha Trang nhiều (buổi tối có thể chỉ 13–16°C), mang sẵn áo khoác trong balo xách tay – xem <a href="../da-lat-thang-12/index.html">thời tiết Đà Lạt tháng 12</a>.</p>

<h2 id="t5">Bến đón ở Nha Trang, nơi xuống ở Đà Lạt</h2>
<ul><li><strong>Bến xe phía Nam Nha Trang</strong>: nằm trên đại lộ Võ Nguyên Giáp (xã Diên Toàn cũ), cách trung tâm khoảng 8 km; có xe buýt số 6 từ trung tâm, khoảng 20 phút một chuyến (Mia, 1/2025). Phương Trang và Cúc Tùng có chuyến ở đây.</li>
<li><strong>Văn phòng nhà xe trong thành phố</strong> (khu Trần Phú, Ngô Gia Tự, Hùng Vương…): nhiều nhà xe limousine và xe du lịch (The Sinh Tourist, Khanh Phong…) đón ở văn phòng hoặc đón tận khách sạn khu trung tâm.</li>
<li><strong>Ở Đà Lạt</strong>: xe thường vào <strong>bến xe liên tỉnh Đà Lạt</strong> (01 Tô Hiến Thành, cách hồ Xuân Hương khoảng 2–3 km) hoặc trả khách ở văn phòng nhà xe; xe limousine thường trả tận khách sạn trong trung tâm. Từ bến xe vào trung tâm có thể gọi <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a> hoặc nhờ tiệm <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> giao xe tại bến.</li>
<li><strong>Chiều ngược lại (Đà Lạt – Nha Trang)</strong>: cùng các nhà xe trên, đón ở bến xe liên tỉnh Đà Lạt hoặc văn phòng, giờ chạy tương tự.</li></ul>

<h2 id="t6">Đường đi: đèo Khánh Lê và đường vòng</h2>
<p>Xe khách đi đường ngắn nhất là <strong>quốc lộ 27C</strong>: từ Nha Trang qua Diên Khánh, Khánh Vĩnh, leo <strong>đèo Khánh Lê</strong> (dài khoảng 33 km, nhiều khúc cua) rồi chạy qua vùng rừng <a href="../vuon-quoc-gia-bidoup-nui-ba/index.html">Vườn quốc gia Bidoup – Núi Bà</a> để vào Đà Lạt. Cảnh đèo rất đẹp nhưng dốc dài, cua gắt.</p>
<ul><li><strong>Mùa mưa (khoảng tháng 9–12)</strong>: đèo hay sạt lở. Năm 2026, Tuổi Trẻ đưa tin đèo dừng xe từng đợt 30 phút để xử lý sạt lở (23/10), cấm người và xe qua đèo theo khung giờ khi thời tiết xấu (11/11), và một đoạn quốc lộ 27C nhiều ổ gà đang được vá (29/11). Trước khi đi, gọi nhà xe hỏi đèo hôm đó có thông không.</li>
<li><strong>Khi đèo bị chặn</strong>: xe đi vòng quốc lộ 1 – 27B (qua Cam Ranh, Ninh Thuận cũ) rồi lên đèo Ngoạn Mục, tổng khoảng 179 km, lâu hơn khoảng 1 giờ. Nhà xe có thể đổi giờ hoặc báo hủy chuyến.</li>
<li>Muốn dừng chụp ảnh trên đèo thì xe khách không dừng theo ý mình – khi đó nên <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe riêng có tài xế</a>. Tự lái thì đọc kỹ <a href="../di-deo-doc-da-lat-an-toan/index.html">cách đi đèo dốc an toàn</a>.</li></ul>

<h2 id="t7">Hành lý, thú cưng, say xe</h2>
<ul><li><strong>Say xe:</strong> đèo Khánh Lê nhiều khúc cua liên tục – người hay say nên chọn ghế phía trước (xe limousine) hoặc giường tầng dưới, ăn nhẹ trước khi đi, uống thuốc chống say trước 30 phút theo hướng dẫn trên hộp, tránh nhìn điện thoại lúc qua đèo.</li>
<li><strong>Hành lý:</strong> xe limousine 9–11 chỗ cốp nhỏ, mỗi khách thường chỉ nên mang 1 vali + 1 balo – nhiều đồ thì báo trước hoặc chọn xe giường nằm có khoang hành lý lớn.</li>
<li><strong>Mang thú cưng:</strong> không có quy định chung. VinWonders (7/2025) ghi Lạc Hồng Limousine cho mang thú cưng; nhà xe khác phải hỏi trước, thường yêu cầu để trong lồng kín. Đi cùng chó lớn thì thuê xe riêng dễ hơn.</li>
<li><strong>Quên đồ:</strong> lưu số tổng đài, biển số xe và giờ chạy; gọi ngay khi phát hiện.</li></ul>

<h2 id="t8">Xe khách hay thuê xe riêng?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Xe khách / limousine ghép</th><th>Xe riêng có tài xế</th></tr></thead><tbody>
<tr><td>Giá</td><td>Khoảng 120.000–300.000 đ/người</td><td>Vietnamtourism (12/2026) ghi khoảng 960.000 đ/xe; các bảng giá xe 7 chỗ khác khoảng 2,0–2,2 triệu đ/chiều</td></tr>
<tr><td>Thời gian</td><td>3–4 giờ, đón trả nhiều điểm</td><td>Khoảng 2,5–3,5 giờ</td></tr>
<tr><td>Dừng chụp ảnh</td><td>Không</td><td>Được, theo thỏa thuận</td></tr>
<tr><td>Hợp với</td><td>Đi 1–3 người, tiết kiệm</td><td>Nhóm 4–7 người, gia đình có trẻ nhỏ, nhiều hành lý, thú cưng</td></tr>
</tbody></table></div>
<p>Chi tiết giá xe riêng, phụ phí và cách chọn tài xế: <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang</a>. Tới Đà Lạt rồi muốn tự đi chơi: <a href="../thue-xe-da-lat/index.html">so sánh các loại xe thuê ở Đà Lạt</a>, hoặc gom điểm theo <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt</a>.</p>
'''
FAQ = [
 ('Xe khách Nha Trang Đà Lạt giá bao nhiêu?','Vé phổ biến khoảng 120.000–300.000 đồng/người: ghế ngồi 16–29 chỗ khoảng 120.000–180.000 đồng, giường nằm khoảng 135.000–250.000 đồng, limousine 9–11 chỗ khoảng 160.000–300.000 đồng (giá tham khảo 2025–2026). Xe VIP, cabin có thể 400.000 đồng trở lên.'),
 ('Xe Phương Trang Nha Trang Đà Lạt có không, tổng đài bao nhiêu?','Có. Phương Trang (FUTA Bus Lines) chạy tuyến Nha Trang – Đà Lạt, đón trả ở bến xe phía Nam Nha Trang và bến xe Đà Lạt; tổng đài 1900 6067.'),
 ('Đi xe khách từ Nha Trang lên Đà Lạt mất bao lâu?','Khoảng 3–4 giờ cho quãng đường khoảng 135 km qua đèo Khánh Lê (quốc lộ 27C). Khi đèo bị chặn, xe đi vòng qua đèo Ngoạn Mục khoảng 179 km, lâu hơn khoảng 1 giờ.'),
 ('Xe Nha Trang đi Đà Lạt chuyến sớm nhất mấy giờ?','Phần lớn nhà xe có chuyến từ khoảng 6:00–7:00 sáng (Cúc Tùng từ khoảng 6:00) và chuyến cuối khoảng 16:00–17:30. Một số xe tuyến dài đi qua Nha Trang có chuyến đêm. Hỏi nhà xe giờ chính xác trước khi đặt.'),
 ('Xe limousine Nha Trang Đà Lạt có đón tận khách sạn không?','Nhiều nhà xe limousine 9–11 chỗ đón tận khách sạn trong khu trung tâm Nha Trang và trả tận khách sạn ở trung tâm Đà Lạt. Phạm vi đón miễn phí tùy nhà xe – hỏi rõ khi đặt.'),
 ('Xe khách Nha Trang Đà Lạt đón ở bến nào?','Bến xe phía Nam Nha Trang (đại lộ Võ Nguyên Giáp, cách trung tâm khoảng 8 km) và văn phòng các nhà xe trong thành phố. Ở Đà Lạt, xe thường vào bến xe liên tỉnh (01 Tô Hiến Thành) hoặc văn phòng nhà xe.'),
 ('Đèo Khánh Lê mùa mưa xe khách có chạy không?','Thường vẫn chạy, nhưng mùa mưa (khoảng tháng 9–12) đèo có lúc dừng xe từng đợt, cấm theo khung giờ hoặc bị chặn do sạt lở; khi đó xe đi vòng qua đèo Ngoạn Mục hoặc đổi giờ. Gọi nhà xe hỏi trước khi đi.'),
 ('Xe khách Nha Trang Đà Lạt có cho mang chó mèo không?','Không có quy định chung. Theo VinWonders, Lạc Hồng Limousine cho mang thú cưng; nhà xe khác cần hỏi trước, thường yêu cầu lồng kín. Đi cùng thú cưng lớn thì thuê xe riêng tiện hơn.'),
]
READ = [('di-da-lat-bang-gi','Đi Đà Lạt bằng gì? Máy bay, xe khách, tự lái'),('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn Đà Lạt'),
        ('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né'),('taxi-da-lat','Taxi Đà Lạt: tổng đài các hãng, giá cước'),
        ('di-deo-doc-da-lat-an-toan','Đi đèo dốc Đà Lạt an toàn'),('vuon-quoc-gia-bidoup-nui-ba','Vườn quốc gia Bidoup – Núi Bà'),
        ('lich-trinh-da-lat','Lịch trình Đà Lạt theo thời gian'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Vinpearl – 17 nhà xe Đà Lạt Nha Trang (11/8/2025)','https://vinpearl.com/vi/xe-da-lat-nha-trang'),
       ('VinWonders – Review nhà xe Đà Lạt Nha Trang (13/7/2025)','https://vinwonders.com/vi/bai-viet-du-lich/review-nha-xe-da-lat-nha-trang/'),
       ('Green SM – Xe đi Nha Trang (21/2/2025)','https://www.greensm.com/vn-vi/news/xe-di-nha-trang'),
       ('Green SM – Từ Nha Trang đi Đà Lạt bao nhiêu km (21/2/2025)','https://www.greensm.com/vn-vi/news/tu-nha-trang-di-da-lat-bao-nhieu-km'),
       ('Mia – Nhà xe Khanh Phong (22/8/2025)','https://mia.vn/cam-nang-du-lich/thong-tin-nha-xe-khanh-phong-19106'),
       ('Mia – Nhà xe Cúc Tùng (7/7/2026)','https://mia.vn/cam-nang-du-lich/thong-tin-nha-xe-cuc-tung-17823'),
       ('Mia – Bến xe phía Nam Nha Trang (21/1/2025)','https://mia.vn/cam-nang-du-lich/ben-xe-phia-nam-nha-trang-17711'),
       ('Toplist – Nhà xe uy tín tuyến Nha Trang – Đà Lạt','https://toplist.vn/top-list/nha-xe-uy-tin-nhat-chay-tuyen-nha-trang-da-lat-44883.htm'),
       ('MoMo – Vé xe khách Khánh Hòa đi Lâm Đồng','https://www.momo.vn/ve-xe/ve-xe-khach-tu-khanh-hoa-di-lam-dong'),
       ('Vietnamtourism – Đà Lạt – Nha Trang (giá cập nhật 1/12/2026)','https://www.vietnamtourism.com/vi/transport/da-lat-nha-trang'),
       ('Tuổi Trẻ – Tin đèo Khánh Lê (10–11/2026)','https://tuoitre.vn/deo-khanh-le.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Khoảng 135 km qua đèo Khánh Lê, 3–4 giờ; Phương Trang 1900 6067, Cúc Tùng 1900 6606, Khanh Phong, Vũ Hương; vé khoảng 120.000–300.000 đ, limousine đón tận nơi, giờ chạy, bến xe phía Nam Nha Trang, đèo mùa mưa.',
            link_from=['di-da-lat-bang-gi','xe-khach-sai-gon-da-lat','thue-xe-da-lat-di-nha-trang','taxi-da-lat'],
            plan_old='- [ ] xe-khach-nha-trang-da-lat – "xe khách nha trang đà lạt"',
            plan_new='- [x] xe-khach-nha-trang-da-lat – "xe khách nha trang đà lạt" (phụ: giá, phương trang, mấy tiếng, chuyến sớm nhất, limousine đón tận nơi, bến nào, đèo Khánh Lê mùa mưa, thú cưng) (19/12/2026) – số tổng đài lấy từ ≥2 nguồn trùng khớp (chưa kiểm Google Maps); Lạc Hồng, Sinh Tourist, Hạnh Cafe… mỗi nguồn một số nên chưa đưa vào: vòng Chrome nên kiểm trên Google Maps')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/xe-khach-sai-gon-da-lat/index.html">Xe khách Sài Gòn Đà Lạt</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Xe khách Nha Trang Đà Lạt</a></h3><p>Nhà xe, giá vé, giờ chạy, bến đón, đèo Khánh Lê.</p></div>' + tab)
    open(p, 'w').write(s)
    # bài trụ cụm B
    p = os.path.join(root, 'blog', 'di-da-lat-bang-gi', 'index.html'); s = open(p).read()
    a = 'Từ Nha Trang hoặc Phan Rang có xe khách lên Đà Lạt qua các đèo Khánh Lê, Song Pha.'
    assert s.count(a) == 1
    s = s.replace(a, a + ' Nhà xe, giá vé, giờ chạy tuyến Nha Trang: <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang Đà Lạt</a>.')
    open(p, 'w').write(s)
    # trang tổng dịch vụ
    g = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../xe-khach-sai-gon-da-lat/index.html">Xe khách Sài Gòn Đà Lạt</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Xe khách Nha Trang Đà Lạt</a></h3><p>Phương Trang 1900 6067, Cúc Tùng 1900 6606, Khanh Phong, Vũ Hương; khoảng 120.000–300.000 đ, 3–4 giờ qua đèo Khánh Lê.</p></div>\\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
