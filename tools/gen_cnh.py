import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'cao-nguyen-hoa-da-lat'; DATE = '2026-12-12'
H1 = 'Cao Nguyên Hoa Đà Lạt – giá vé 2026, máng trượt, gốc si cổ thụ giữa rừng thông đèo Tà Nung'
TITLE = 'Cao Nguyên Hoa Đà Lạt: giá vé 2026, máng trượt, giờ mở cửa | LaDo'
DESC = ('Cao Nguyên Hoa là khu du lịch sinh thái giữa rừng thông ở đầu đèo Tà Nung, cách trung tâm Đà Lạt khoảng 11 km. '
        'Giá vé chính thức 2026 (150.000 đồng, combo máng trượt 250.000 đồng), giờ mở cửa, gốc si, vườn hoa, suối và mẹo đi.')
LEDE = ('<strong>Cao Nguyên Hoa</strong> nằm ở đầu đèo Tà Nung, giữa một sườn đồi thông, cách trung tâm Đà Lạt khoảng 11 km về phía tây. '
        'Vé tham quan 150.000 đồng/người lớn, combo kèm máng trượt 250.000 đồng (giá trên trang chính thức, 12/2026). '
        'Điểm hay nhất ở đây là rừng thông, cây si cổ thụ rễ lớn, vườn thực vật bên suối và góc nhìn thẳng ra thung lũng Tà Nung.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Cao Nguyên Hoa có gì?'),('t3','Giá vé 2026'),('t4','Đường đi'),
       ('t5','Lịch trình gợi ý'),('t6','Mùa nào đẹp?'),('t7','Mẹo và lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Tiểu khu 158, đèo Tà Nung (ĐT725), phường Cam Ly – Đà Lạt</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 11 km về phía tây (25–30 phút đi xe)</td></tr>
<tr><td>Giờ mở cửa</td><td>7:00 – 17:30; ngừng bán vé lúc 16:30</td></tr>
<tr><td>Vé</td><td>150.000 đồng người lớn; combo tham quan + máng trượt 250.000 đồng (khách Việt)</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,5 sao trên Google Maps (hơn 4.300 lượt, xem ngày 12/12/2026)</td></tr>
<tr><td>Nên dành</td><td>2–3 giờ</td></tr>
</tbody></table></div>
<p>Cao Nguyên Hoa là khu du lịch có đầu tư nhiều: ngoài rừng thông và vườn hoa còn có máng trượt, xích đu bay, quán cà phê, khu chụp ảnh với xe hơi. Vì vậy LaDo Travel xếp nơi này <strong>4/5 về độ tự nhiên</strong> – không hoang sơ như Thung Lũng Vàng hay hồ Tuyền Lâm, nhưng là chỗ dễ đi nhất để vừa dạo rừng thông vừa ngắm thung lũng Tà Nung, hợp với gia đình và người lớn tuổi.</p>
<h2 id="t2">Cao Nguyên Hoa có gì?</h2>
<h3>Rừng thông và góc nhìn thung lũng Tà Nung</h3><p>Khu nằm trên sườn đồi thông ở đầu đèo. Lối đi bộ len giữa những hàng thông, nhiều chỗ mở ra nhìn thẳng xuống thung lũng Tà Nung và các dãy núi phía tây. Một khách trên Google Maps ghi khu rộng hơn 100 ha và chia thành nhiều phân khu – nên đi giày thể thao.</p>
<h3>Cây si cổ thụ</h3><p>Cây si lớn nằm ngay trên đường dạo, rễ buông dày và uốn quanh gốc, là góc chụp ảnh nổi tiếng nhất của khu. Hãy đứng ngoài khu vực rễ để không làm tổn thương cây.</p>
<h3>Vườn thực vật bên suối và thác nhỏ</h3><p>Trang chính thức giới thiệu vườn thực vật nằm dọc một con suối có thác nhỏ. Đây là góc mát và yên nhất, hợp để đi chậm và nghe tiếng nước.</p>
<h3>Vườn hoa, nhà kính, vườn hồng</h3><p>Có vườn hoa hồng, nhà kính và nhiều luống hoa theo mùa. Vườn cẩm tú cầu thường nở vào khoảng tháng 2.</p>
<h3>Máng trượt Greenline Luge và xích đu bay</h3><p>Máng trượt có hai đường, mỗi đường dài khoảng 2.500 m theo trang chính thức – một trong những máng trượt dài ở Đà Lạt, chạy giữa rừng thông. Muốn chơi thì mua vé combo. Ngoài ra còn có xích đu bay và khu chụp ảnh với xe hơi, xe cổ.</p>
<h3>Seven-T Coffee và hồ vô cực</h3><p>Quán cà phê nhà gỗ nằm giữa rừng thông, trên đồi cao nhìn ra cao nguyên. Gần đó có hồ bơi vô cực (hồ nhân tạo) nhìn thẳng ra đèo Tà Nung. Khu cũng có hoạt động giới thiệu cồng chiêng Tây Nguyên.</p>
<h2 id="t3">Giá vé 2026</h2><div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Giá</th></tr></thead><tbody>
<tr><td>Người lớn – tham quan</td><td>150.000 đồng</td></tr>
<tr><td>Trẻ em cao 1 m – 1,2 m</td><td>70.000 đồng</td></tr>
<tr><td>Trẻ em dưới 1 m</td><td>Miễn phí</td></tr>
<tr><td>Combo tham quan + máng trượt (khách Việt)</td><td>250.000 đồng</td></tr>
<tr><td>Combo tham quan + máng trượt (khách nước ngoài)</td><td>300.000 đồng</td></tr>
</tbody></table></div><p>Giá lấy từ trang chính thức caonguyenhoadalat.com (xem ngày 12/12/2026). Các bài cũ trên mạng ghi 100.000 đồng là giá trước đây. Giá có thể thay đổi dịp lễ, Tết – xem bảng giá tại quầy.</p>
<h2 id="t4">Đường đi</h2><p>Từ chợ Đà Lạt, đi đường Hoàng Văn Thụ về hướng <strong>thác Cam Ly</strong>, qua làng hoa Vạn Thành rồi vào <strong>đường ĐT725</strong> (đèo Tà Nung). Cổng Cao Nguyên Hoa nằm ngay đầu đèo, bên đường, khoảng 25–30 phút đi xe.</p><ul><li><strong>Xe máy:</strong> tiện nhất, có thể đi tiếp xuống đèo Tà Nung, The Florest, Mê Linh.</li><li><strong>Taxi, xe công nghệ:</strong> khoảng 90.000–250.000 đồng một chiều tùy loại xe; chiều về nên hẹn trước vì khu nằm trên đèo.</li></ul><p>Xem thêm toàn cung đường trong bài <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</p>
<h2 id="t5">Lịch trình gợi ý</h2><h3>Nửa ngày: Cao Nguyên Hoa – đèo Tà Nung</h3><ul><li><strong>7:00</strong> – có mặt lúc mở cửa, khi rừng thông còn sương và vắng khách.</li><li><strong>7:00 – 9:30</strong> – dạo rừng thông, gốc si, vườn suối; chơi máng trượt nếu mua combo.</li><li><strong>9:30</strong> – cà phê ở Seven-T.</li><li><strong>10:30</strong> – chạy xuống đèo Tà Nung, ghé Mê Linh hoặc ăn trưa gà nướng cơm lam ở Bon Tơr Nun.</li></ul><p>Muốn ghép thêm ngày, xem <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>
<h2 id="t6">Mùa nào đẹp?</h2><ul><li><strong>Tháng 10 – 11:</strong> mùa dã quỳ trên đèo Tà Nung, đi Cao Nguyên Hoa rồi chạy đèo là đẹp nhất.</li><li><strong>Tháng 12 – Tết:</strong> trời trong, nắng nhẹ; cuối tuần đông, nên đi sớm. Xem <a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>.</li><li><strong>Khoảng tháng 2:</strong> cẩm tú cầu nở.</li><li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> rừng xanh, suối nhiều nước, nhưng chiều hay mưa và máng trượt có thể tạm dừng khi trời mưa. Đi buổi sáng.</li></ul>
<h2 id="t7">Mẹo và lưu ý</h2><ul><li>Đến trước 16:30 – sau giờ này quầy ngừng bán vé.</li><li>Khu rộng, nhiều dốc: đi giày thể thao, mang nước; người lớn tuổi nên hỏi xe đưa đón trong khu nếu có.</li><li>Máng trượt: nghe kỹ hướng dẫn, giữ khoảng cách với xe phía trước, không chơi khi đường trượt ướt.</li><li>Mùa mưa, đèo Tà Nung có thể có điểm sạt lở – xem tin giao thông trước khi đi.</li><li>Không leo lên rễ cây si, không bẻ hoa; mang rác ra ngoài.</li></ul>
'''
FAQ = [
 ('Giá vé Cao Nguyên Hoa Đà Lạt 2026 bao nhiêu?','Theo trang chính thức (xem 12/12/2026): người lớn 150.000 đồng, trẻ em cao 1–1,2 m 70.000 đồng, trẻ dưới 1 m miễn phí. Combo tham quan kèm máng trượt 250.000 đồng với khách Việt và 300.000 đồng với khách nước ngoài.'),
 ('Cao Nguyên Hoa mở cửa mấy giờ?','Từ 7:00 đến 17:30 hằng ngày, quầy ngừng bán vé lúc 16:30.'),
 ('Cao Nguyên Hoa cách trung tâm Đà Lạt bao xa?','Khoảng 11 km về phía tây, ở đầu đèo Tà Nung trên đường ĐT725, đi xe khoảng 25–30 phút qua thác Cam Ly và làng hoa Vạn Thành.'),
 ('Máng trượt ở Cao Nguyên Hoa dài bao nhiêu?','Trang chính thức ghi máng trượt Greenline Luge có hai đường, mỗi đường khoảng 2.500 m, chạy giữa rừng thông. Muốn chơi cần mua vé combo.'),
 ('Cao Nguyên Hoa có hợp với trẻ nhỏ và người lớn tuổi không?','Hợp, vì lối đi dạo khá dễ và có nhiều chỗ nghỉ. Tuy nhiên khu rộng và có dốc, nên đi chậm, mang nước; trẻ nhỏ chơi máng trượt cần có người lớn và làm theo hướng dẫn của nhân viên.'),
 ('Nên đi Cao Nguyên Hoa hay The Florest?','Cao Nguyên Hoa gần hơn, có nhiều dịch vụ và máng trượt, hợp với gia đình. The Florest xa hơn (khoảng 25 km, đường đèo dốc) nhưng vắng, hợp với người thích thung lũng hoa yên tĩnh. Cả hai đều nằm trên đèo Tà Nung, có thể đi chung trong một buổi.'),
]
READ = [('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('lang-cu-lan-da-lat','Làng Cù Lần Đà Lạt'),
        ('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng'),('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('Cao Nguyên Hoa – trang chính thức (bảng giá, giờ mở cửa)','https://caonguyenhoadalat.com/'),
       ('Vietnam Airlines – Cao Nguyên Hoa Đà Lạt','https://www.vietnamairlines.com/vn/vi/useful-information/travel-guide/cao-nguyen-hoa-da-lat'),
       ('VinWonders – Cao Nguyên Hoa Đà Lạt','https://vinwonders.com/vi/wonderpedia/news/cao-nguyen-hoa-da-lat/'),
       ('Vinpearl – Cao Nguyên Hoa Đà Lạt','https://vinpearl.com/vi/cao-nguyen-hoa-da-lat'),
       ('Google Maps – KDL Sinh Thái Cao Nguyên Hoa (xem 12/12/2026)','https://www.google.com/maps/search/KDL+Sinh+Th%C3%A1i+Cao+Nguy%C3%AAn+Hoa+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch sinh thái Cao Nguyên Hoa","address":"Tiểu khu 158, đèo Tà Nung, phường Cam Ly – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Rừng thông, cây si cổ thụ và vườn suối ở đầu đèo Tà Nung, cách trung tâm khoảng 11 km: giá vé chính thức 2026, máng trượt hai đường khoảng 2.500 m, giờ mở cửa và mẹo đi sớm.',
  link_from=['deo-ta-nung-da-lat','ho-tuyen-lam-da-lat'],
  plan_old='8. [ ] Cao Nguyên Hoa (rừng thông, gốc si) – Tà Nung',
  plan_new='8. [x] Cao Nguyên Hoa (rừng thông, gốc si) – Tà Nung – /blog/cao-nguyen-hoa-da-lat/ (đăng 12/12/2026)')
print('broken:', check_links())
