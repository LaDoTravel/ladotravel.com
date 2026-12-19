import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'xe-buyt-da-lat'; DATE = '2026-12-19'
H1 = 'Xe buýt Đà Lạt 2026 – các tuyến, giá vé, giờ chạy, bến xe Mai Anh Đào, đi Langbiang, sân bay và xe buýt 2 tầng'
TITLE = 'Xe buýt Đà Lạt 2026: các tuyến, giá vé, giờ chạy | LaDo'
DESC = ('Xe buýt Đà Lạt 2026: các tuyến từ bến xe Mai Anh Đào đi Đức Trọng, Lạc Dương (Langbiang), Đơn Dương, Bảo Lộc, Xuân Trường; vé khoảng 20.000–50.000 đ, '
        'chạy khoảng 5:30–18:00/19:00, 15–30 phút một chuyến; xe buýt sân bay Liên Khương, xe buýt 2 tầng ngắm phố và mẹo đi cho khách du lịch.')
LEDE = ('<strong>Xe buýt Đà Lạt</strong> rẻ nhất trong các cách đi lại: vé phổ biến khoảng 20.000 đồng một lượt cho các tuyến ra Đức Trọng, Lạc Dương (núi Langbiang), Đơn Dương, '
        'xe chạy ban ngày khoảng 5:30 đến 18:00–19:00. Nhưng Đà Lạt chưa có mạng buýt nội đô dày như TP.HCM – các tuyến chủ yếu chạy từ thành phố ra các xã và đi ngang vài đường trung tâm. '
        'Bài này gom các tuyến đang được nhiều nguồn ghi nhận, giá vé, giờ chạy, nơi đón, tuyến nào hợp với khách du lịch – và chỗ nào các nguồn còn ghi khác nhau để bạn hỏi lại trước khi đi.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Các tuyến xe buýt Đà Lạt'),('t3','Giá vé và giờ chạy xe buýt Đà Lạt'),('t4','Bến xe buýt Đà Lạt ở đâu, đón ở đâu?'),
       ('t5','Tuyến nào hợp với khách du lịch?'),('t6','Xe buýt sân bay Liên Khương'),('t7','Xe buýt 2 tầng ngắm phố'),('t8','Mẹo đi xe buýt ở Đà Lạt'),
       ('t9','Xe buýt hay taxi, thuê xe máy?'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì? – máy bay, xe khách, tự lái</a>. Xem thêm: <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>, <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>, <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn Đà Lạt</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Loại tuyến</td><td>Xe buýt nối Đà Lạt với các xã, phường lân cận (Đức Trọng, Lạc Dương, Đơn Dương, Xuân Trường, Bảo Lộc…); chưa có mạng buýt nội đô riêng</td></tr>
<tr><td>Bến chính</td><td>Bến xe buýt (bến xe nội tỉnh) trên đường Mai Anh Đào, phường Lâm Viên – Đà Lạt (trước đây ghi phường 8); xe đi qua nhiều đường trung tâm và đón dọc đường</td></tr>
<tr><td>Giá vé</td><td>Khoảng 20.000 đ/lượt các tuyến gần (Đức Trọng, Lạc Dương, Đơn Dương, Xuân Trường); khoảng 30.000 đ đi Phú Sơn, khoảng 50.000 đ đi Bảo Lộc (Vexere, 1/2026)</td></tr>
<tr><td>Giờ chạy</td><td>Khoảng 5:30 đến 18:00–19:00 (các nguồn ghi khác nhau); không có chuyến đêm</td></tr>
<tr><td>Tần suất</td><td>Khoảng 15–30 phút một chuyến trên các tuyến chính</td></tr>
<tr><td>Đi sân bay Liên Khương</td><td>Không có xe buýt vào tận nhà ga; xe tuyến Đức Trọng dừng trên quốc lộ 20, cách nhà ga khoảng 1,2 km – chi tiết ở mục dưới</td></tr>
<tr><td>Trả tiền</td><td>Thường trả tiền mặt cho phụ xe khi lên xe – chuẩn bị tiền lẻ</td></tr>
</tbody></table></div>
<p class="note">Số tuyến, giá và giờ chạy trong bài là thông tin tham khảo tổng hợp từ các nguồn ghi cuối bài (2024–2026). Các nguồn chưa thống nhất về số hiệu tuyến và giờ chuyến cuối – hỏi phụ xe hoặc người ở bến trước khi lên xe. Thấy thông tin sai, nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a> để LaDo sửa.</p>

<h2 id="t2">Các tuyến xe buýt Đà Lạt</h2>
<p>Danh sách dưới đây là các tuyến xuất hiện trùng nhau ở nhiều trang tổng hợp (Vexere 1/2026, Green SM 3/2025, Samten Hills 12/2024). Số hiệu tuyến chỉ một vài nguồn ghi nên LaDo để trong ngoặc cho bạn đối chiếu với bảng trên đầu xe.</p>
<div class="tblwrap"><table><thead><tr><th>Tuyến</th><th>Điểm cuối</th><th>Quãng đường, giá (Vexere 1/2026)</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td><strong>Đà Lạt – Đức Trọng</strong> (số 70 theo Green SM)</td><td>Bến xe Đức Trọng (khu Liên Nghĩa)</td><td>Khoảng 35 km, khoảng 20.000 đ</td><td>Chạy quốc lộ 20, đi ngang khu sân bay Liên Khương; tuyến đông khách nhất</td></tr>
<tr><td><strong>Đà Lạt – Lạc Dương</strong> (số 48 theo Samten Hills)</td><td>Khu chân núi Langbiang, xã Lạc Dương</td><td>Khoảng 20.000 đ</td><td>Tuyến hợp nhất với khách du lịch – xem mục “Tuyến nào hợp với khách du lịch”</td></tr>
<tr><td><strong>Đà Lạt – Đơn Dương</strong></td><td>Bến xe D’Ran</td><td>Khoảng 59 km, khoảng 20.000 đ</td><td>Chạy quốc lộ 27 xuống đèo D’Ran; Green SM ghi khoảng 15 phút một chuyến</td></tr>
<tr><td><strong>Đà Lạt – Xuân Trường</strong> (số 40 theo Samten Hills)</td><td>Thôn Trạm Hành</td><td>Khoảng 40 km, khoảng 20.000 đ</td><td>Hướng Trại Mát, Cầu Đất</td></tr>
<tr><td><strong>Đà Lạt – Phú Sơn</strong></td><td>Phú Sơn (hướng Lâm Hà)</td><td>Khoảng 65 km, khoảng 30.000 đ</td><td>Theo nguồn, đi qua tỉnh lộ 725, Tà Nung, Nam Ban</td></tr>
<tr><td><strong>Đà Lạt – Bảo Lộc</strong> (số 60 theo Samten Hills)</td><td>458 Trần Phú, Bảo Lộc</td><td>Khoảng 120 km, khoảng 50.000 đ</td><td>Chặng dài; muốn ngồi êm hơn có thể đi xe khách</td></tr>
<tr><td><strong>Đà Lạt – Đam Rông</strong></td><td>Thôn 1, xã Rô Men cũ</td><td>Khoảng 120 km; giá dự kiến 90.000 đ khi khai trương</td><td>Do Công ty CP vận tải ô tô Lâm Đồng khai thác từ 1/8/2024, khoảng 40 phút một chuyến, từ Đà Lạt khoảng 5:30–16:30 (báo Gia Lai, 8/2024)</td></tr>
</tbody></table></div>
<p class="note">Green SM (3/2025) và Samten Hills (12/2024) còn ghi tuyến số 47 Đà Lạt – Đại Lào (khoảng 4:20–20:00) và số 36 Đà Lạt – Thái Phiên, nhưng Vexere (1/2026) không liệt kê, LaDo chưa kiểm chứng được nên chỉ ghi để bạn tham khảo. Muốn đến <a href="../lang-hoa-thai-phien-da-lat/index.html">làng hoa Thái Phiên</a> (cách trung tâm vài km), đi taxi hoặc xe công nghệ đơn giản hơn.</p>

<h2 id="t3">Giá vé và giờ chạy xe buýt Đà Lạt</h2>
<ul><li><strong>Giá vé:</strong> các tuyến gần khoảng <strong>20.000 đ/lượt</strong>, xa hơn khoảng 30.000–50.000 đ (Vexere, 1/2026). Trên xe thường có phụ xe thu tiền mặt; đi chặng ngắn trong tuyến có thể được tính giá thấp hơn – hỏi phụ xe.</li>
<li><strong>Giờ chạy:</strong> Vexere (1/2026), Green SM (3/2025) ghi khoảng 5:30–19:00; một bài khác về tuyến Đức Trọng (6/2026) ghi khoảng 5:30–18:00 và “có nguồn ghi đến 19:00”. Để chắc chắn, coi <strong>khoảng 17:00 là giờ nên bắt chuyến về</strong>.</li>
<li><strong>Tần suất:</strong> khoảng 15–30 phút một chuyến; ngoài giờ cao điểm có thể chờ lâu hơn.</li>
<li><strong>Không có chuyến đêm</strong> – đi ăn tối, chợ đêm thì về bằng <a href="../taxi-da-lat/index.html">taxi</a> hoặc xe công nghệ.</li></ul>

<h2 id="t4">Bến xe buýt Đà Lạt ở đâu, đón ở đâu?</h2>
<ul><li><strong>Bến xe buýt (bến xe nội tỉnh) đường Mai Anh Đào</strong> – phường Lâm Viên – Đà Lạt, phía bắc hồ Xuân Hương: điểm đầu của phần lớn các tuyến trên. Báo Gia Lai (8/2024) gọi là “Bến xe Mai Anh Đào, phường 8”.</li>
<li><strong>Đón dọc đường:</strong> theo lộ trình Vexere ghi, các tuyến chạy qua nhiều đường trung tâm như Phù Đổng Thiên Vương, Đinh Tiên Hoàng, khu Hòa Bình, đường 3/2, Trần Phú… Bạn có thể đứng ở trạm có biển xe buýt trên các đường này và vẫy xe – hỏi người bán hàng gần đó xe nào đi hướng nào.</li>
<li><strong>Không nhầm với bến xe liên tỉnh</strong> (01 Tô Hiến Thành, phường Xuân Hương – Đà Lạt): bến này chủ yếu cho xe khách đi TP.HCM, Nha Trang… – xem <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách Sài Gòn Đà Lạt</a> và <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang Đà Lạt</a>.</li>
<li><strong>Tìm đúng chỗ:</strong> mở Google Maps gõ “bến xe buýt Đà Lạt” hoặc “bến xe Mai Anh Đào”, chọn điểm có nhiều đánh giá gần đây và xem ảnh khách chụp bảng lộ trình.</li></ul>

<h2 id="t5">Tuyến nào hợp với khách du lịch?</h2>
<div class="tblwrap"><table><thead><tr><th>Muốn đến</th><th>Đi tuyến</th><th>Lưu ý</th></tr></thead><tbody>
<tr><td><a href="../nui-langbiang-da-lat/index.html">Núi Langbiang</a>, làng Cù Lần hướng Lạc Dương</td><td>Đà Lạt – Lạc Dương</td><td>Xuống chân núi Langbiang rồi mua vé, đi bộ hoặc đi <a href="../xe-jeep-da-lat/index.html">xe jeep</a> lên đỉnh. Về trước chuyến cuối.</td></tr>
<tr><td>Sân bay Liên Khương, thác Pongour, khu Đức Trọng</td><td>Đà Lạt – Đức Trọng</td><td>Xe dừng trên quốc lộ 20; điểm du lịch xa đường lớn thì phải đi tiếp bằng xe ôm, taxi.</td></tr>
<tr><td>Khu Trại Mát, Cầu Đất</td><td>Đà Lạt – Xuân Trường</td><td>Hỏi phụ xe điểm xuống gần nhất; đồi chè, điểm săn mây thường cách đường xa – đi sớm thì nên <a href="../thue-xe-da-lat/index.html">thuê xe</a>.</td></tr>
<tr><td>Đèo Tà Nung, Nam Ban</td><td>Đà Lạt – Phú Sơn</td><td>Cảnh đẹp ngồi trên xe ngắm được – xem <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>. Muốn dừng chụp ảnh thì xe máy, ô tô tiện hơn.</td></tr>
<tr><td>Trong trung tâm (chợ, hồ Xuân Hương, ga Đà Lạt)</td><td>Ít tuyến tiện</td><td>Trung tâm nhỏ, đi bộ hoặc taxi, xe công nghệ nhanh hơn chờ buýt.</td></tr>
</tbody></table></div>

<h2 id="t6">Xe buýt sân bay Liên Khương</h2>
<p>Nhiều bài cũ vẫn ghi “xe buýt sân bay Phương Trang”, nhưng theo LocalVietnam (cập nhật 5/2026) xe này đã ngưng từ năm 2023. Hiện có hai cách đi bằng xe giá rẻ:</p>
<ul><li><strong>Xe buýt tuyến Đức Trọng</strong>: dừng trên quốc lộ 20, trước quán cà phê La 1988, cách nhà ga khoảng 1,2 km đi bộ; giá khoảng 20.000 đ, chạy đến khoảng 18:00 (LocalVietnam, 5/2026). Kéo vali đi bộ 1,2 km khá vất vả – chỉ hợp khi đi nhẹ.</li>
<li><strong>Tuyến từ số 1 Lê Thị Hồng Gấm</strong> (gần khu trung tâm) đi sân bay: Vexere (1/2026) và Samten Hills có liệt kê, giá các nguồn ghi khoảng 30.000–50.000 đ; LaDo chưa xác nhận được giờ chạy thực tế, nên gọi hỏi trước khi đi.</li>
<li>Năm 2025, có đề xuất mở tuyến xe điện Đà Lạt – sân bay (khoảng 50 phút, giá dự kiến 20.000–30.000 đ, theo báo Lâm Đồng 5/2025). Đến lúc viết bài LaDo chưa thấy tin khai trương.</li></ul>
<p>Đến sân bay tối muộn hoặc đi gia đình, nhiều hành lý: đặt xe đưa đón hoặc taxi – giá, cách đặt ở bài <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</p>

<h2 id="t7">Xe buýt 2 tầng ngắm phố</h2>
<p>Ngoài xe buýt tuyến, Đà Lạt có <strong>xe buýt 2 tầng mui trần chở khách tham quan</strong> (bán trên các trang đặt vé dưới tên City Sightseeing Đà Lạt, dạng lên xuống nhiều lần – hop-on hop-off). Theo các trang này, xe chạy một vòng khoảng 60 phút quanh trung tâm, ghé các điểm như chợ Đà Lạt, ga Đà Lạt, Vườn hoa thành phố, Dinh Bảo Đại, nhà thờ Con Gà, biệt thự Hằng Nga (Crazy House); chuyến đầu khoảng 9:00.</p>
<ul><li>Giá vé, giờ chuyến cuối và điểm xuất phát các trang ghi khác nhau, có trang báo hết vé (12/2026) – <strong>chưa có thông tin chính thức</strong>, hỏi lễ tân khách sạn hoặc xem trang đặt vé trước khi đi.</li>
<li>Ngồi tầng trên mui trần buổi sáng, chiều tối khá lạnh và có thể mưa – mang áo khoác, áo mưa mỏng.</li></ul>

<h2 id="t8">Mẹo đi xe buýt ở Đà Lạt</h2>
<ul><li>Chuẩn bị <strong>tiền lẻ</strong> (10.000–20.000 đ); nói rõ điểm muốn xuống để phụ xe nhắc.</li>
<li>Chụp ảnh bảng lộ trình ở bến hoặc trên xe; hỏi luôn <strong>giờ chuyến cuối chiều về</strong>.</li>
<li>Đường Đà Lạt nhiều dốc, xe phanh gấp – giữ tay vịn, người hay say xe ngồi phía trước.</li>
<li>Xe buýt không cấm theo quy định hạn chế xe trên 29 chỗ vào trung tâm Đà Lạt từ 1/8/2026 (quy định này trừ xe buýt), nhưng giờ cao điểm, cuối tuần, lễ Tết xe có thể chậm.</li>
<li>Mùa lễ (Noel, Tết, <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa</a>) xe đông, có lúc phải đứng.</li></ul>

<h2 id="t9">Xe buýt hay taxi, thuê xe máy?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Xe buýt</th><th>Taxi, xe công nghệ</th><th>Thuê xe máy</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Khoảng 20.000–50.000 đ/lượt</td><td>Tính theo km – xem <a href="../taxi-da-lat/index.html">giá cước taxi</a></td><td>Theo ngày – xem <a href="../thue-xe-may-da-lat/index.html">giá thuê xe máy</a></td></tr>
<tr><td>Linh hoạt</td><td>Theo tuyến, chỉ ban ngày</td><td>Đi đâu cũng được, cả tối</td><td>Tự do, dừng chụp ảnh tùy ý</td></tr>
<tr><td>Hợp với</td><td>Đi một mình, ít đồ, đi các xã gần như Lạc Dương, Đức Trọng</td><td>Gia đình, đi tối, trời mưa</td><td>Người quen chạy đường dốc</td></tr>
</tbody></table></div>
<p>Muốn đi nhiều điểm trong một ngày mà không lái xe: xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a> hoặc so sánh các loại xe ở <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>. Gom điểm theo thời gian: <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt</a>.</p>
'''
FAQ = [
 ('Đà Lạt có xe buýt nội thành không?','Đà Lạt chưa có mạng xe buýt nội đô dày như TP.HCM. Các tuyến hiện có chủ yếu chạy từ bến xe buýt đường Mai Anh Đào ra Đức Trọng, Lạc Dương, Đơn Dương, Xuân Trường, Bảo Lộc… và đi qua một số đường trung tâm, nên vẫn đón khách trong thành phố.'),
 ('Giá vé xe buýt Đà Lạt bao nhiêu?','Các tuyến gần như Đà Lạt – Đức Trọng, Lạc Dương, Đơn Dương, Xuân Trường khoảng 20.000 đồng/lượt; Đà Lạt – Phú Sơn khoảng 30.000 đồng; Đà Lạt – Bảo Lộc khoảng 50.000 đồng (Vexere, 1/2026). Thường trả tiền mặt trên xe.'),
 ('Xe buýt Đà Lạt chạy từ mấy giờ đến mấy giờ?','Khoảng 5:30 sáng đến 18:00–19:00 tùy tuyến và tùy nguồn; không có chuyến đêm. Nên bắt chuyến về trước khoảng 17:00 và hỏi phụ xe giờ chuyến cuối.'),
 ('Bến xe buýt Đà Lạt ở đâu?','Bến xe buýt (bến xe nội tỉnh) nằm trên đường Mai Anh Đào, phường Lâm Viên – Đà Lạt (trước đây phường 8), phía bắc hồ Xuân Hương. Bến xe liên tỉnh ở 01 Tô Hiến Thành chủ yếu cho xe khách đi các tỉnh.'),
 ('Đi xe buýt từ Đà Lạt lên núi Langbiang được không?','Được. Đi tuyến Đà Lạt – Lạc Dương, xuống ở khu chân núi Langbiang, vé khoảng 20.000 đồng. Từ chân núi mua vé khu du lịch rồi đi bộ hoặc đi xe jeep lên đỉnh; nhớ về trước chuyến cuối buổi chiều.'),
 ('Có xe buýt từ sân bay Liên Khương về Đà Lạt không?','Không có xe buýt vào tận nhà ga. Xe buýt tuyến Đức Trọng – Đà Lạt dừng trên quốc lộ 20, cách nhà ga khoảng 1,2 km, giá khoảng 20.000 đồng, chạy đến khoảng 18:00 (LocalVietnam, 5/2026). Xe buýt sân bay Phương Trang đã ngưng từ năm 2023.'),
 ('Xe buýt 2 tầng Đà Lạt giá bao nhiêu, đi những đâu?','Xe buýt 2 tầng mui trần (City Sightseeing) chạy vòng khoảng 60 phút quanh trung tâm, ghé chợ Đà Lạt, ga Đà Lạt, Vườn hoa thành phố, Dinh Bảo Đại, nhà thờ Con Gà, Crazy House. Giá vé chưa có thông tin chính thức – xem trên trang đặt vé hoặc hỏi khách sạn.'),
 ('Đi xe buýt ở Đà Lạt có tiện cho khách du lịch không?','Tiện nếu đi một mình, ít đồ và đến các điểm gần đường lớn như Langbiang, Đức Trọng. Trong trung tâm, đi tối hoặc đi nhóm, gia đình thì taxi, xe công nghệ hoặc thuê xe máy tiện hơn.'),
]
READ = [('di-da-lat-bang-gi','Đi Đà Lạt bằng gì? Máy bay, xe khách, tự lái'),('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),
        ('taxi-da-lat','Taxi Đà Lạt: tổng đài các hãng, giá cước'),('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn Đà Lạt'),
        ('xe-khach-nha-trang-da-lat','Xe khách Nha Trang Đà Lạt'),('nui-langbiang-da-lat','Núi Langbiang'),
        ('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Vexere – Xe buýt Đà Lạt: tuyến xe, giá vé, lịch trình 2026 (1/2026)','https://blog.vexere.com/xe-buyt-da-lat/'),
       ('Green SM – Bến xe liên tỉnh Đà Lạt, các tuyến xe buýt (3/2025)','https://www.greensm.com/vn-vi/news/ben-xe-lien-tinh-da-lat'),
       ('Samten Hills – Lộ trình các chuyến xe bus Đà Lạt (12/2024)','https://samtenhills.vn/lo-trinh-cac-chuyen-xe-bus-da-lat/'),
       ('Khải Nam Transport – Xe buýt Đà Lạt – Đức Trọng (6/2026)','https://khainamtransport.com/xe-buyt-da-lat-tuyen-da-lat-duc-trong-lo-trinh-gio-chay-gia-ve/'),
       ('Báo Gia Lai – Khai trương tuyến xe buýt Đà Lạt – Đam Rông (1/8/2024)','https://baogialai.com.vn/khai-truong-tuyen-xe-buyt-da-lat-dam-rong-post287509.html'),
       ('Báo Lâm Đồng – Đề xuất tuyến xe điện Đà Lạt, Bảo Lộc – sân bay Liên Khương (5/2025)','https://baolamdong.vn/de-xuat-khai-thac-tuyen-xe-dien-ket-noi-da-lat-bao-loc-voi-san-bay-lien-khuong-286292.html'),
       ('CafeF – Từ 1/8 Đà Lạt hạn chế xe trên 29 chỗ, trừ xe buýt (31/7/2026)','https://cafef.vn/tu-1-8-da-lat-co-thay-doi-moi-du-khach-va-nguoi-dan-can-nam-ro-188260731150444589.chn'),
       ('Hop-on-hop-off-tickets – City Sightseeing Đà Lạt','https://www.hop-on-hop-off-tickets.com/da-lat-bus-tours/'),
       ('Traveloka – Đà Lạt double decker bus','https://traveloka.com/en-en/activities/vietnam/product/da-lat-double-decker-bus-by-city-sightseeing-4632235382017')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Các tuyến từ bến Mai Anh Đào đi Đức Trọng, Lạc Dương (Langbiang), Đơn Dương, Bảo Lộc; vé khoảng 20.000–50.000 đ, chạy khoảng 5:30–18:00/19:00; xe buýt sân bay Liên Khương, xe buýt 2 tầng ngắm phố.',
            link_from=['di-da-lat-bang-gi','san-bay-lien-khuong-ve-da-lat','taxi-da-lat','nui-langbiang-da-lat'],
            plan_old='- [ ] xe-buyt-da-lat – xe buýt nội thành, buýt sân bay',
            plan_new='- [x] xe-buyt-da-lat – "xe buýt đà lạt" (phụ: nội thành, giá vé, giờ chạy, bến ở đâu, đi Langbiang, sân bay Liên Khương, xe buýt 2 tầng, có tiện không) (19/12/2026) – không có danh bạ: chưa tìm được số điện thoại nhà khai thác/bến xe buýt đã kiểm chứng; giá xe buýt 2 tầng, tuyến 47/36 và tuyến Lê Thị Hồng Gấm – sân bay chưa xác nhận: vòng Chrome nên kiểm trên Google Maps (“bến xe buýt Đà Lạt”, “City Sightseeing Đà Lạt”)')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/xe-khach-nha-trang-da-lat/index.html">Xe khách Nha Trang Đà Lạt</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Xe buýt Đà Lạt</a></h3><p>Các tuyến, giá vé, giờ chạy, đi Langbiang, sân bay.</p></div>' + tab)
    open(p, 'w').write(s)
    # bài trụ cụm B
    p = os.path.join(root, 'blog', 'di-da-lat-bang-gi', 'index.html'); s = open(p).read()
    a = 'Từ sân bay về trung tâm có xe buýt sân bay, taxi, xe công nghệ;'
    assert s.count(a) == 1
    s = s.replace(a, 'Từ sân bay về trung tâm có taxi, xe công nghệ, xe đưa đón đặt trước; xe buýt tuyến Đức Trọng chỉ dừng trên quốc lộ 20, cách nhà ga khoảng 1,2 km;')
    a = '<li><b>Xe công nghệ, taxi:</b> tiện cho trung tâm và đi ăn tối.</li>'
    assert s.count(a) == 1
    s = s.replace(a, a + '<li><b>Xe buýt:</b> rẻ (khoảng 20.000 đ/lượt), chạy ban ngày ra Lạc Dương (Langbiang), Đức Trọng, Đơn Dương – xem <a href="../xe-buyt-da-lat/index.html">xe buýt Đà Lạt</a>.</li>')
    open(p, 'w').write(s)
    # trang tổng dịch vụ
    g = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../xe-khach-nha-trang-da-lat/index.html">Xe khách Nha Trang Đà Lạt</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Xe buýt Đà Lạt</a></h3><p>Các tuyến đi Đức Trọng, Lạc Dương (Langbiang), Đơn Dương, Bảo Lộc; khoảng 20.000–50.000 đ, chạy ban ngày.</p></div>\\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
