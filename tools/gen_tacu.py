import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'nui-ta-cu-phan-thiet'; DATE = '2026-12-13'
H1 = 'Núi Tà Cú – cáp treo lên chùa, tượng Phật nằm 49 m và đường trekking giữa rừng gần Phan Thiết'
TITLE = 'Núi Tà Cú: giá vé cáp treo, giờ mở cửa, trekking, đường đi | LaDo'
DESC = ('Núi Tà Cú cao 649 m ở xã Hàm Thuận Nam, Lâm Đồng (Bình Thuận cũ), cách Phan Thiết khoảng 30 km: cáp treo khứ hồi 250.000 đ, '
        'tượng Phật nằm dài 49 m, chùa Long Đoàn, Linh Sơn Trường Thọ, đường trekking 3 km và lưu ý.')
LEDE = ('<strong>Núi Tà Cú</strong> là ngọn núi rừng cao 649 m nằm sát quốc lộ 1A ở xã Hàm Thuận Nam, tỉnh Lâm Đồng (huyện Hàm Thuận Nam, '
        'Bình Thuận cũ), cách trung tâm Phan Thiết khoảng 30 km. Khách lên núi bằng cáp treo hoặc đi bộ khoảng 3 km xuyên rừng để tới quần thể '
        'chùa cổ và <strong>tượng Phật nằm dài 49 m</strong>. Đây là điểm dễ ghép nhất khi đi Phan Thiết – Mũi Né từ TP.HCM hoặc từ Đà Lạt xuống biển.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Núi Tà Cú có gì?'),('t3','Giá vé cáp treo, giờ mở cửa'),('t4','Trekking lên Tà Cú'),
       ('t5','Đường đi'),('t6','Mùa đẹp, giờ đẹp'),('t7','Lưu ý'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Thôn Nam Thành, xã Hàm Thuận Nam, Lâm Đồng (thị trấn Thuận Nam, huyện Hàm Thuận Nam, Bình Thuận cũ), cạnh quốc lộ 1A</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 30 km từ trung tâm Phan Thiết; khoảng 170 km từ TP.HCM</td></tr>
<tr><td>Vé cáp treo</td><td>Tham quan + xe điện + cáp treo khứ hồi: người lớn 250.000 đ, trẻ em (cao 1 m – dưới 1,3 m) 150.000 đ, dưới 1 m miễn phí (tham khảo, nguồn 2025–2026)</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; các trang du lịch ghi cáp treo chạy khoảng 8:00 – 17:00, quầy vé đóng khoảng 16:00</td></tr>
<tr><td>Nên dành</td><td>Khoảng 2 – 3 tiếng nếu đi cáp treo; gần trọn ngày nếu đi bộ lên</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô, khoảng tháng 11 – 4 (đường rừng khô, ít trơn)</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Khu+du+l%E1%BB%8Bch+n%C3%BAi+T%C3%A0+C%C3%BA+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>Tà Cú vừa là thắng cảnh tâm linh vừa là một vùng rừng còn khá nguyên: tháng 8/2026, ngành chức năng đề xuất lập <strong>Khu dự trữ thiên nhiên Tà Kóu</strong> rộng khoảng 8.408 ha trên địa bàn xã Hàm Thuận Nam và xã Tân Thành để bảo tồn rừng và động vật hoang dã. LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong> (núi rừng tự nhiên, có chùa và cáp treo xây thêm).</p>
<h2 id="t2">Núi Tà Cú có gì?</h2><ul>
<li><strong>Tượng Phật nằm (Phật Thích Ca nhập niết bàn):</strong> dài 49 m, đặt trên sườn núi, được xây từ những năm 1960. Đây là hình ảnh quen thuộc nhất của Tà Cú.</li>
<li><strong>Chùa Long Đoàn (chùa Dưới):</strong> ngôi chùa cổ có từ cuối thế kỷ 19, có tháp mộ các vị tổ khai sơn.</li>
<li><strong>Chùa Linh Sơn Trường Thọ (chùa Trên):</strong> tên chùa gắn với sắc phong thời vua Tự Đức.</li>
<li><strong>Khối đá khắc kinh Phật:</strong> các khối đá tự nhiên được khắc trọn bài Bát Nhã Tâm Kinh (260 chữ) và Chú Đại Bi (415 chữ), chữ khắc sâu 3–5 cm, thếp vàng – báo Lâm Đồng giới thiệu đầu năm 2026.</li>
<li><strong>Cáp treo qua rừng:</strong> tuyến dài khoảng 1,6 km, đi khoảng 10–15 phút một chiều; từ cabin nhìn xuống rừng núi và những vườn thanh long xanh dưới chân núi.</li>
<li><strong>Đỉnh Nọc Trù:</strong> điểm cao nhất của núi (649 m), dành cho người đi bộ khỏe; trên đường lên có biển báo bảo vệ động vật hoang dã.</li>
</ul><p>Tà Cú khá đông dịp lễ: theo Sở Văn hóa, Thể thao và Du lịch Lâm Đồng, 7 ngày Tết Bính Ngọ 2026 nơi đây đón gần 35.000 lượt khách, khoảng 30% là khách quốc tế.</p>
<h2 id="t3">Giá vé cáp treo, giờ mở cửa</h2>
<p>Khu du lịch không công bố bảng giá trên một trang chính thức mà LaDo Travel kiểm tra được; các trang du lịch cập nhật 2025–2026 ghi khá thống nhất mức dưới đây. Xem là <strong>tham khảo</strong>.</p>
<div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Tham quan + xe điện + cáp treo khứ hồi – người lớn</td><td>250.000 đ</td></tr>
<tr><td>Như trên – trẻ em cao 1 m đến dưới 1,3 m</td><td>150.000 đ</td></tr>
<tr><td>Trẻ em dưới 1 m</td><td>Miễn phí</td></tr>
</tbody></table></div>
<ul><li>Một số trang có ghi giá vé một chiều (khoảng 100.000 đ người lớn) cho người muốn đi bộ lên rồi đi cáp treo xuống, nhưng mức này chưa thống nhất – hỏi lại ở quầy.</li>
<li><strong>Giờ:</strong> nguồn ghi cáp treo chạy khoảng 8:00 – 17:00, quầy vé đóng khoảng 16:00; nguồn khác ghi khu mở từ 6:00. Nên có mặt trước 15:00 để kịp tham quan.</li>
<li>Đi bộ lên núi theo đường mòn thì các bài trekking không nhắc tới vé.</li></ul>
<h2 id="t4">Trekking lên Tà Cú</h2>
<p>Đường bộ từ chân núi lên khu chùa dài khoảng <strong>3 km</strong>, đi chừng <strong>2 tiếng</strong>, độ dốc vừa phải, có bậc đá xen đường mòn dưới tán rừng. Vì phần lớn khách đi cáp treo nên đường bộ khá vắng.</p>
<ul><li><strong>Từ chùa lên đỉnh Nọc Trù:</strong> thêm khoảng 1 tiếng, ngắn nhưng dốc và cây rậm hơn – chỉ nên đi khi khỏe và có bạn đi cùng.</li>
<li>Xuất phát buổi sáng để xuống núi trước chiều; mang đủ nước vì Tà Cú nắng và khô hơn Đà Lạt nhiều.</li>
<li>Mùa mưa đường đá trơn, cần giày đế bám và đi chậm.</li>
<li>Không rời đường mòn, không bẻ cây, không mang lửa vào rừng – đây là vùng rừng đang được đề xuất bảo tồn.</li></ul>
<h2 id="t5">Đường đi</h2>
<p>Tà Cú nằm ngay cạnh <strong>quốc lộ 1A</strong>, đoạn qua xã Hàm Thuận Nam, nên rất dễ tìm.</p><ul>
<li><strong>Từ Phan Thiết:</strong> khoảng 30 km về phía tây nam, đi xe máy, taxi hoặc xe công nghệ.</li>
<li><strong>Từ TP.HCM:</strong> khoảng 170 km; xe khách từ bến xe Miền Đông đi Phan Thiết hoặc Hàm Thuận Nam (giá khoảng 200.000 – 250.000 đ theo bài 2025), xuống ở quốc lộ 1A rồi đi taxi, xe ôm vào chân núi.</li>
<li><strong>Từ Đà Lạt:</strong> nên ghép trong chuyến xuống biển Phan Thiết – Mũi Né; xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a> và <a href="../thue-xe-o-to-da-lat/index.html">thuê xe ô tô Đà Lạt</a>.</li>
</ul>
<h2 id="t6">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> trời trong, đường rừng khô, hợp trekking. Mùa mưa cảnh xanh hơn nhưng đường trơn.</li>
<li><strong>Buổi sáng:</strong> mát hơn, ánh sáng đẹp khi nhìn từ cabin xuống rừng và đồng thanh long.</li>
<li><strong>Tránh trưa nắng</strong> nếu đi bộ; tránh ngày lễ, Tết nếu ngại đông.</li></ul>
<h2 id="t7">Lưu ý</h2><ul>
<li>Đây là nơi thờ tự: mặc quần áo kín đáo, giữ yên lặng trong chùa.</li>
<li>Mang mũ, kem chống nắng, nước uống; Tà Cú nóng hơn Đà Lạt rất nhiều, đừng mặc đồ ấm từ Đà Lạt xuống.</li>
<li>Giá vé, giờ chạy cáp treo có thể đổi theo mùa, lễ Tết hoặc lịch bảo trì – hỏi tại quầy trước khi đi.</li>
<li>Mang rác xuống núi, không cho động vật hoang dã ăn.</li></ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Trung tâm Phan Thiết</strong> – khoảng 30 km về phía đông bắc; xem <a href="../phan-thiet-thuoc-tinh-nao/index.html">Phan Thiết thuộc tỉnh nào sau sáp nhập</a>.</li>
<li><strong>Mũi Né</strong> – đồi cát, làng chài, lướt ván diều; cách trung tâm Phan Thiết khoảng 20 km nữa. Xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>.</li>
<li><strong>Hải đăng Kê Gà</strong> – ngọn hải đăng cổ trên mũi đá ven biển ở xã Tân Thành (giáp xã Hàm Thuận Nam), cách trung tâm Phan Thiết khoảng 30 km về phía nam. Xem <a href="../hai-dang-ke-ga/index.html">hải đăng Kê Gà</a>.</li>
<li><strong>Đà Lạt – Mũi Né trong một chuyến</strong>: <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình 5 ngày</a> gom núi, rừng thông và biển.</li>
</ul>
'''
FAQ = [
 ('Giá vé cáp treo Tà Cú bao nhiêu?','Theo các trang du lịch cập nhật 2025–2026: vé tham quan + xe điện + cáp treo khứ hồi người lớn 250.000 đ, trẻ em cao 1 m đến dưới 1,3 m 150.000 đ, dưới 1 m miễn phí. Giá tham khảo, có thể thay đổi.'),
 ('Núi Tà Cú ở đâu, thuộc tỉnh nào?','Núi Tà Cú ở thôn Nam Thành, xã Hàm Thuận Nam, tỉnh Lâm Đồng (trước 7/2025 là thị trấn Thuận Nam, huyện Hàm Thuận Nam, Bình Thuận), cạnh quốc lộ 1A, cách Phan Thiết khoảng 30 km.'),
 ('Cáp treo Tà Cú mở cửa mấy giờ?','Chưa có thông tin chính thức. Các trang du lịch ghi cáp treo chạy khoảng 8:00–17:00, quầy vé đóng khoảng 16:00. Nên đến trước 15:00.'),
 ('Đi bộ lên núi Tà Cú mất bao lâu?','Đường bộ lên khu chùa dài khoảng 3 km, đi chừng 2 tiếng, dốc vừa phải. Lên tiếp đỉnh Nọc Trù thêm khoảng 1 tiếng, dốc và cây rậm hơn.'),
 ('Tượng Phật nằm Tà Cú dài bao nhiêu?','Tượng Phật nằm trên núi Tà Cú dài 49 m, xây từ những năm 1960, là hình ảnh nổi tiếng nhất của khu du lịch.'),
 ('Từ Phan Thiết đi Tà Cú bao xa?','Khoảng 30 km về phía tây nam theo quốc lộ 1A. Có thể đi xe máy, taxi hoặc xe công nghệ.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('phan-thiet-thuoc-tinh-nao','Phan Thiết thuộc tỉnh nào'),
        ('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),('mui-ne-thuoc-tinh-nao','Mũi Né thuộc tỉnh nào'),
        ('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo Đà Lạt – Thiền viện Trúc Lâm'),('khu-du-lich-rung-madagui','Khu du lịch rừng Madagui')]
SRC = [('VnExpress – Trekking ngắm cảnh Tà Cú (5/2025: độ cao, đường bộ 3 km, cáp treo, tượng Phật 49 m)','https://vnexpress.net/trekking-ngam-canh-ta-cu-4881109.html'),
       ('Báo Lâm Đồng – Độc đáo công trình đá khắc kinh Phật tại núi Tà Cú (2/2026)','https://baolamdong.vn/doc-dao-cong-trinh-da-khac-kinh-phat-tai-nui-ta-cu-426077.html'),
       ('VietnamPlus – Đề xuất thành lập Khu dự trữ thiên nhiên Tà Kóu rộng 8.408 ha (8/2026)','https://www.vietnamplus.vn/de-xuat-thanh-lap-khu-du-tru-thien-nhien-ta-kou-rong-8408-ha-post1131124.vnp'),
       ('ThankTrip – Cáp treo Tà Cú 2026 (địa chỉ xã Hàm Thuận Nam, giá vé, tuyến cáp 1,6 km)','https://thanktrip.com/vi/cam-nang-du-lich/cap-treo-ta-cu'),
       ('Dulich.pro.vn – Giá vé cáp treo Tà Cú cập nhật 2026 (giờ chạy cáp treo, giá trẻ em)','https://dulich.pro.vn/cap-treo-ta-cu'),
       ('VinWonders – Chùa núi Tà Cú Bình Thuận (7/2025: chùa Long Đoàn, Linh Sơn Trường Thọ)','https://vinwonders.com/vi/wonderpedia/news/chua-nui-ta-cu-binh-thuan/'),
       ('Thư viện Pháp luật – Xã Hàm Thuận Nam hình thành từ thị trấn Thuận Nam và xã Hàm Minh (NQ 1671/NQ-UBTVQH15)','https://thuvienphapluat.vn/hoi-dap-phap-luat/xa-ham-thuan-nam-tinh-lam-dong-gom-nhung-xa-nao-hinh-thanh-tu-172025-138071587.html')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch núi Tà Cú","address":"Thôn Nam Thành, xã Hàm Thuận Nam, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Núi rừng cao 649 m cạnh quốc lộ 1A, cách Phan Thiết khoảng 30 km: cáp treo khứ hồi 250.000 đ (tham khảo), tượng Phật nằm 49 m, chùa cổ, đường trekking 3 km và các điểm đi kèm.',
  link_from=['mui-ne-co-gi-choi','phan-thiet-thuoc-tinh-nao','lich-trinh-da-lat-mui-ne-5-ngay'],
  plan_old='28. [ ] Khu du lịch núi Tà Cú (cáp treo)',
  plan_new='28. [x] Khu du lịch núi Tà Cú (cáp treo) – /blog/nui-ta-cu-phan-thiet/ (đăng 13/12/2026; xã Hàm Thuận Nam – thị trấn Thuận Nam cũ; combo cáp treo khứ hồi 250k/150k theo nguồn 2025–2026, ghi tham khảo; giờ chưa chính thức; SĐT nguồn mâu thuẫn → chưa thêm CONTACT; TN 4)')
print('broken:', check_links())
