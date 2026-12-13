import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'deo-ta-nung-da-lat'; DATE = '2026-12-12'
H1 = 'Đèo Tà Nung Đà Lạt – mùa dã quỳ, săn mây và những điểm nên ghé dọc đường'
TITLE = 'Đèo Tà Nung Đà Lạt: mùa dã quỳ, săn mây, đường đi, điểm ghé | LaDo'
DESC = ('Đèo Tà Nung trên đường ĐT725, phía tây nam Đà Lạt: rừng thông, hoa dã quỳ tháng 10–11, mây sáng sớm, bon K\'Ho Srê Tơr Nun. '
        'Đường đi, mùa đẹp, các điểm ghé đang mở cửa (kiểm tra 12/2026) và lưu ý an toàn mùa mưa.')
LEDE = ('<strong>Đèo Tà Nung</strong> là đoạn đường đèo trên tỉnh lộ ĐT725, chạy từ phía tây nam Đà Lạt (gần thác Cam Ly) xuống Nam Ban. '
        'Hai bên đường là rừng thông, thung lũng và đồi cà phê; cuối thu hoa dã quỳ nở vàng dọc đèo, sáng sớm mây phủ kín thung lũng. '
        'Đi đèo không mất vé, và trên đường có vài điểm đáng ghé như Cao Nguyên Hoa, The Florest hay bon Tơr Nun của người K\'Ho Srê.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Tên Tà Nung từ đâu?'),('t3','Đường đi'),('t4','Đèo Tà Nung đẹp nhất lúc nào?'),
       ('t5','Điểm nên ghé dọc đèo'),('t6','Lịch trình nửa ngày'),('t7','Điểm KHÔNG nên tìm đến'),('t8','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Tỉnh lộ ĐT725, khu vực Tà Nung, phường Cam Ly – Đà Lạt (trước 7/2025 là xã Tà Nung)</td></tr>
<tr><td>Cách trung tâm</td><td>Đầu đèo cách chợ Đà Lạt khoảng 10–15 km; cả cung đèo dài khoảng 30 km xuống Nam Ban</td></tr>
<tr><td>Vé</td><td>Đi đèo miễn phí; các khu du lịch dọc đường bán vé riêng</td></tr>
<tr><td>Đẹp nhất</td><td>Tháng 10–11 (dã quỳ), sáng sớm mùa khô (mây), tháng 11–4 (trời trong)</td></tr>
<tr><td>Nên dành</td><td>Nửa ngày, ghé 1–2 điểm</td></tr>
<tr><td>Hợp với</td><td>Người thích chạy xe ngắm cảnh, chụp hoa dã quỳ, săn mây, tìm hiểu văn hóa K'Ho</td></tr>
</tbody></table></div>
<p>Khác với hồ Tuyền Lâm hay Thung Lũng Vàng, vẻ đẹp của Tà Nung nằm ở <strong>chính con đường</strong>: những khúc cua ôm sườn núi, một bên là vách, một bên là thung lũng rừng thông. Vì vậy cách chơi Tà Nung hay nhất là chạy chậm, dừng ở những chỗ an toàn để ngắm, rồi ghé một hai điểm dọc đường.</p>
<p>Trước khi viết bài, LaDo Travel đã kiểm tra trên Google Maps (ngày 12/12/2026) từng điểm hay được nhắc ở Tà Nung. Một số điểm trên mạng hiện không còn hoặc không tìm thấy – xem mục <a href="#t7">điểm không nên tìm đến</a>.</p>
<h2 id="t2">Tên Tà Nung từ đâu?</h2><p>Theo Báo Lâm Đồng, “Tà Nung” là cách gọi trại từ tên <strong>bon Tơr Nun</strong> – ngôi làng của người <strong>K'Ho Srê</strong> định cư sớm nhất dưới chân đèo. “Srê” nghĩa là ruộng nước: người K'Ho Srê trồng lúa nước, và đến nay bon vẫn còn ruộng lúa bên cạnh vườn cà phê, rau hoa. Bon hiện là thôn 3 của phường Cam Ly, vẫn giữ cồng chiêng, dân ca và nghề dệt thổ cẩm.</p><p>Con đường xưa đi qua vùng có người làm nghề ươm tơ, nên dân phượt còn gọi đèo Tà Nung là “con đường tơ lụa”.</p>
<h2 id="t3">Đường đi</h2><p>Từ chợ Đà Lạt, đi đường Hoàng Văn Thụ về hướng <strong>thác Cam Ly</strong>, qua làng hoa Vạn Thành rồi theo biển chỉ dẫn vào <strong>ĐT725</strong>. Đầu đèo là khu Cao Nguyên Hoa, sau đó đường đổ dần xuống thung lũng Tà Nung và đi tiếp khoảng 25 km nữa là tới Nam Ban (xã Nam Ban Lâm Hà).</p><ul><li><strong>Xe máy:</strong> cách đi phổ biến nhất. Đường nhựa nhưng nhiều khúc cua gắt, dốc dài – xe số hoặc tay ga phanh tốt, đi chậm.</li><li><strong>Ô tô:</strong> đi được; khi các đèo khác có sự cố, ĐT725 thường được dùng làm đường vòng nên có lúc đông xe.</li><li><strong>Nối tour:</strong> có thể đi một vòng Đà Lạt – Tà Nung – Nam Ban rồi về qua quốc lộ 27 và đèo Prenn hoặc Mimosa.</li></ul><p>Chưa biết lên Đà Lạt bằng gì thì xem <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</p>
<p class="tip">🛣️ Đường mới: tuyến <strong>Cam Ly – Phước Thành</strong> dài 8,9 km đã thảm nhựa và thông xe (7/2026), nối khu Cam Ly (phía tây, hướng đèo Tà Nung) với khu Lang Biang (phía bắc) mà không phải đi vòng qua trung tâm – tiện khi đi từ Tà Nung sang Langbiang, Thung Lũng Vàng.</p>
<h2 id="t4">Đèo Tà Nung đẹp nhất lúc nào?</h2><ul><li><strong>Tháng 10 – 11: mùa dã quỳ.</strong> Hoa dã quỳ nở vàng hai bên đường, nhiều người gọi Tà Nung là “thủ phủ hoa dã quỳ” của Đà Lạt. Hoa đẹp nhất buổi sáng có nắng.</li><li><strong>Sáng sớm mùa khô: săn mây.</strong> Thung lũng dưới đèo thường còn mây đến khoảng 7–8 giờ sáng. Đi từ 5:30 – 6:00 để kịp. Xem thêm <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</li><li><strong>Tháng 11 – 12: tam giác mạch.</strong> Một số khu như The Florest trồng hoa tam giác mạch, nở vào cuối năm.</li><li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> rừng xanh nhất nhưng đường đèo dễ sạt lở sau mưa lớn – xem mục lưu ý.</li></ul>
<h2 id="t5">Điểm nên ghé dọc đèo (kiểm tra 12/12/2026)</h2><p>Các điểm dưới đây đều đang mở cửa theo Google Maps vào ngày viết bài. Điểm đánh giá trong ngoặc là số sao trên Google Maps, chỉ để tham khảo.</p>
<h3>Cao Nguyên Hoa – rừng thông ở đầu đèo</h3><p>Khu du lịch sinh thái nằm ngay đầu đèo, giữa rừng thông, nổi tiếng với cây si cổ thụ lớn, vườn hồng và chỗ ngắm thẳng ra thung lũng Tà Nung. Khách đánh giá khoảng 4,5 sao. Theo các đánh giá gần đây, vé khoảng 150.000 đồng nếu chỉ tham quan, khoảng 250.000 đồng nếu chơi thêm trò; khu đóng cửa khoảng 16:30. Đây là điểm có cảnh rừng tự nhiên nhất dọc đèo.</p>
<h3>The Florest – Hoa Trong Rừng</h3><p>Một thung lũng hoa nằm lọt giữa rừng thông ở thôn 4, đường vào xa và nhiều dốc nhưng bù lại rộng, vắng, ít phải chờ chụp ảnh. Cuối năm có hoa tam giác mạch. Đánh giá khoảng 4,4 sao, mở đến khoảng 18:30.</p>
<h3>Bon Tơr Nun và làng K'Ho Cil – văn hóa K'Ho</h3><p>Dưới chân đèo có bon Tơr Nun của người K'Ho Srê. Gần đường đèo có nhà hàng Bon Tơr Nun (gà nướng cơm lam, cồng chiêng; khoảng 4,8 sao, giá khoảng 100.000–200.000 đồng/người) và điểm du lịch cộng đồng Làng K'Ho Cil do một người con của buôn làng làm chủ, có biểu diễn cồng chiêng. Một số khách phàn nàn giá món ăn cao, nên xem thực đơn trước khi gọi. Muốn biết thêm về cồng chiêng, xem <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">cồng chiêng Tây Nguyên ở Lâm Đồng</a>.</p>
<h3>Mê Linh Coffee Garden – nông trại cà phê</h3><p>Nông trại cà phê có chỗ ngắm thung lũng và khu nuôi chồn, mua đồ uống (khoảng từ 90.000 đồng) là vào được khu tham quan. Đánh giá khoảng 4,1 sao, đóng cửa khoảng 17:00. Hợp nếu bạn muốn xem cà phê được trồng và chế biến thế nào.</p>
<p>Dọc đèo còn nhiều khu tiểu cảnh chụp ảnh và quán cà phê như Mongo Land, Dapa Hill, Hồ Trên Mây. LaDo Travel không viết riêng về các điểm này vì chủ yếu là cảnh nhân tạo.</p>
<h2 id="t6">Lịch trình nửa ngày</h2><ul><li><strong>5:30</strong> – xuất phát từ trung tâm, mang áo ấm.</li><li><strong>6:15 – 7:30</strong> – dừng ở các đoạn đèo có chỗ đỗ an toàn để ngắm mây và dã quỳ (vào mùa).</li><li><strong>8:00 – 10:00</strong> – Cao Nguyên Hoa hoặc The Florest khi còn vắng.</li><li><strong>10:30</strong> – cà phê ở Mê Linh.</li><li><strong>11:30</strong> – ăn trưa gà nướng cơm lam ở Bon Tơr Nun hoặc Làng K'Ho Cil, rồi về trung tâm.</li></ul><p>Muốn ghép vào chuyến dài hơn, xem <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>
<h2 id="t7">Điểm KHÔNG nên tìm đến</h2><p>Nhiều bài viết cũ trên mạng vẫn giới thiệu những điểm sau. Khi LaDo Travel kiểm tra ngày 12/12/2026:</p><ul><li><strong>Thung lũng hoa Tà Nung</strong> (tổ 13, thôn 1): Google Maps ghi <strong>đã đóng cửa vĩnh viễn</strong>.</li><li><strong>Thác Cửa Thần / thác Vọng / thác Ba Tầng</strong> và <strong>Hang Dơi đèo Tà Nung</strong>: không tìm thấy trên Google Maps, chỉ có trong các bài cũ chép lại của nhau. Đường vào (nếu còn) không có biển, không có người quản lý – không nên tự tìm, nhất là mùa mưa.</li><li><strong>Thác Voi</strong>: nằm ở Nam Ban (không thuộc Tà Nung) và đã đóng cửa từ năm 2021.</li><li><strong>Thác Bảo Đại</strong>: hay bị ghi nhầm là ở Tà Nung, thực ra thuộc xã Tà Hine (Đức Trọng cũ), cách Đà Lạt khoảng 60 km.</li></ul>
<h2 id="t8">Lưu ý an toàn</h2><ul><li><strong>Sạt lở mùa mưa:</strong> sau đợt mưa lớn cuối tháng 11/2025, tỉnh Lâm Đồng từng tạm cấm ô tô tải trên 3,5 tấn đi qua đèo Tà Nung để phòng sạt lở. Mùa mưa nên xem tin giao thông trước khi đi, không dừng dưới taluy đất.</li><li>Đi chậm ở khúc cua, bật đèn khi có sương, không vượt ở đoạn khuất.</li><li>Chỉ dừng xe chụp ảnh ở chỗ có lề rộng; không đứng giữa đường hay sát mép vực.</li><li>Không bẻ hoa dã quỳ, không vào vườn cà phê, ruộng của người dân khi chưa xin phép.</li><li>Đổ xăng trước khi đi; đoạn giữa đèo ít trạm xăng.</li></ul>
'''
FAQ = [
 ('Đèo Tà Nung ở đâu, cách Đà Lạt bao xa?','Đèo nằm trên tỉnh lộ ĐT725, khu vực Tà Nung thuộc phường Cam Ly – Đà Lạt. Đầu đèo cách chợ Đà Lạt khoảng 10–15 km theo hướng thác Cam Ly; cả cung đèo dài khoảng 30 km xuống Nam Ban.'),
 ('Đi đèo Tà Nung có mất phí không?','Không. Đèo là đường tỉnh, đi miễn phí. Chỉ các khu du lịch dọc đường như Cao Nguyên Hoa, The Florest mới bán vé.'),
 ('Hoa dã quỳ ở đèo Tà Nung nở tháng mấy?','Thường vào tháng 10 và tháng 11, khi mùa mưa vừa dứt. Hoa đẹp nhất buổi sáng có nắng. Thời điểm có thể sớm hay muộn vài tuần tùy năm.'),
 ('Có săn mây ở đèo Tà Nung được không?','Được. Vào mùa khô, sáng sớm thung lũng dưới đèo thường có mây đến khoảng 7–8 giờ. Nên có mặt từ khoảng 6 giờ và chỉ dừng ở chỗ có lề rộng, an toàn.'),
 ('Ở Tà Nung có thác nào đi được không?','Hiện chưa có thác nào ở Tà Nung đón khách có quản lý. Các thác hay được nhắc như Cửa Thần, Ba Tầng không có trên Google Maps (kiểm tra 12/2026). Muốn xem thác gần Đà Lạt, bạn có thể đi Datanla, Prenn hoặc Pongour.'),
 ('Tà Nung có phải là Tà Nùng hay Tà Đùng không?','Không. Tà Nung ở phía tây nam Đà Lạt (phường Cam Ly). Tà Nùng là tên một khu du lịch ở phía bắc (Lạc Dương), còn Tà Đùng là hồ và vườn quốc gia ở vùng Đắk Nông cũ.'),
]
READ = [('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('lang-cu-lan-da-lat','Làng Cù Lần Đà Lạt'),('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng'),
        ('san-may-da-lat','Săn mây Đà Lạt: đi đâu, mấy giờ, mặc gì?'),('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),
        ('cong-chieng-tay-nguyen-lam-dong','Cồng chiêng Tây Nguyên ở Lâm Đồng'),('ho-ta-dung','Hồ Tà Đùng'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('SGGP – Thông tuyến đường Cam Ly – Phước Thành (7/2026)','https://www.sggp.org.vn/thong-tuyen-duong-cam-ly-phuoc-thanh-ket-noi-cac-diem-du-lich-da-lat-post860972.html'),('Báo Lâm Đồng – Bon Tơr Nun giữ gìn văn hóa truyền thống (11/2025)','https://baolamdong.vn/print/401412.html'),
       ('Báo Lâm Đồng – Tạo sức hút du lịch từ bản sắc văn hóa (Làng K\'Ho Cil)','https://baolamdong.vn/tao-suc-hut-du-lich-tu-ban-sac-van-hoa-418952.html'),
       ('Báo Lâm Đồng – Khắc phục sạt lở đèo Mimosa, cấm xe tải qua đèo Tà Nung (11/2025)','https://baolamdong.vn/lam-dong-khan-truong-khac-phuc-sat-lo-deo-mimosa-404075.html'),
       ('Travel.com.vn – Tà Nung (2026)','https://travel.com.vn/tin-tuc-du-lich/ta-nung-v18544.aspx'),
       ('VinWonders – Đèo Tà Nung Đà Lạt','https://vinwonders.com/vi/wonderpedia/news/deo-ta-nung-da-lat/'),
       ('Vinpearl – Đèo Tà Nung','https://vinpearl.com/vi/deo-ta-nung-da-lat'),
       ('MIA.vn – Đèo Tà Nung, thủ phủ hoa dã quỳ','https://mia.vn/cam-nang-du-lich/deo-ta-nung-da-lat-19328'),
       ('Google Maps – trạng thái các điểm ở Tà Nung (kiểm tra 12/12/2026)','https://www.google.com/maps/search/T%C3%A0+Nung+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Đèo Tà Nung","address":"Tỉnh lộ ĐT725, phường Cam Ly – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Cung đèo ĐT725 phía tây nam Đà Lạt: rừng thông, hoa dã quỳ tháng 10–11, mây sáng sớm, bon K\'Ho Srê Tơr Nun và các điểm ghé đang mở cửa – kèm danh sách điểm đã đóng hoặc không có thật.',
  link_from=['san-may-da-lat','lang-cu-lan-da-lat','ho-tuyen-lam-da-lat','thac-da-lat'],
  plan_old="5. [ ] Đèo Tà Nung (dã quỳ, săn mây, rừng thông; nhắc Bon Tơr Nun, Làng K'Ho Cil, Mê Linh)",
  plan_new="5. [x] Đèo Tà Nung (dã quỳ, săn mây, rừng thông; nhắc Bon Tơr Nun, Làng K'Ho Cil, Mê Linh) – /blog/deo-ta-nung-da-lat/ (đăng 12/12/2026)")
print('broken:', check_links())
