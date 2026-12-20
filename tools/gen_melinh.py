import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'me-linh-coffee-garden-da-lat'; DATE = '2026-12-21'
H1 = 'Mê Linh Coffee Garden Đà Lạt – nông trại cà phê ngắm thung lũng Tà Nung: giá nước, giờ mở cửa, đường đi'
TITLE = 'Mê Linh Coffee Garden Đà Lạt: giá nước, giờ, đường đi | LaDo'
DESC = ('Mê Linh Coffee Garden ở khu Tà Nung, phường Cam Ly – Đà Lạt, cách trung tâm khoảng 20 km: nông trại cà phê nhìn ra thung lũng, '
        'không bán vé riêng, giá nước khoảng 80.000–120.000 đ đã gồm tham quan khu chế biến cà phê chồn, đóng cửa khoảng 17:00, lưu ý và điểm đi kèm.')
LEDE = ('<strong>Mê Linh Coffee Garden</strong> là một nông trại cà phê nằm trên sườn đồi ở khu <strong>Tà Nung, phường Cam Ly – Đà Lạt</strong> '
        '(trước 7/2025 là xã Tà Nung), cách trung tâm khoảng 20 km theo hướng đèo Tà Nung. Khách đến đây để ngồi uống cà phê giữa vườn, '
        'nhìn xuống thung lũng, hồ nước và những triền đồi trồng cà phê, xem cách làm cà phê chồn và mua cà phê về làm quà. '
        'Không có vé cổng riêng: giá đồ uống đã gồm phần tham quan. Nơi này hợp ghép với <a href="../cao-nguyen-hoa-da-lat/index.html">Cao Nguyên Hoa</a> '
        'và <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest</a> trong một buổi đi <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Mê Linh Coffee Garden Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Mê Linh Coffee Garden có gì?'),('t3','Giá nước, giờ mở cửa'),('t4','Đường đi'),
       ('t5','Giờ đẹp, mùa đẹp'),('t6','Lưu ý'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Tổ 20, thôn 4, khu Tà Nung, phường Cam Ly – Đà Lạt, Lâm Đồng (các bài cũ ghi “xã Tà Nung, TP Đà Lạt”)</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Khoảng 20 km về phía tây, theo hướng đèo Tà Nung (MIA.vn, 7/2026); đi xe khoảng 40–50 phút</td></tr>
<tr><td>Giá vé</td><td>Không bán vé cổng; gọi đồ uống là vào khu tham quan. Giá nước khoảng 80.000 – 120.000 đ/ly (xem mục dưới)</td></tr>
<tr><td>Giờ mở cửa</td><td>Đóng cửa khoảng 17:00; giờ mở nguồn lệch nhau (6:00 hoặc 8:00) – chưa có thông tin chính thức</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1 – 1,5 giờ</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – 4 (trời trong, nhìn thung lũng rõ); cuối năm có hoa dã quỳ dọc đèo Tà Nung</td></tr>
<tr><td>Liên hệ</td><td>0919 619 888 · melinhcoffeegarden.com (theo bài giới thiệu 3/2026)</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong>: cảnh thung lũng Tà Nung, đồi cà phê và hồ nước bên dưới rất đẹp, nhưng đây là một quán – nông trại có nhà cửa, khu bán hàng, không phải rừng hay thác hoang sơ.</p>
<h2 id="t2">Mê Linh Coffee Garden có gì?</h2><ul>
<li><strong>Chỗ ngồi nhìn thung lũng:</strong> khu uống cà phê trên cao nhìn quanh ra núi, hồ và các triền đồi cà phê của vùng Tà Nung – đây là lý do chính để ghé.</li>
<li><strong>Vườn cà phê:</strong> khu đất rộng khoảng 9 ha (MIA.vn) trồng cà phê xen nhiều hoa; có thể đi dạo giữa vườn, xem cây cà phê ra hoa, ra trái tùy mùa.</li>
<li><strong>Khu làm cà phê chồn:</strong> quán nuôi chồn ở tầng dưới, trong chuồng nửa lộ thiên (theo bài viết 3/2026 của Gilles Pudlowski); khách xem cách thu hạt, rang và nếm thử. VnExpress (8/2025) ghi quán dùng hạt arabica cà phê chồn giá khoảng 4,8 triệu đồng/kg.</li>
<li><strong>Cửa hàng:</strong> bán các loại cà phê hạt, cà phê chồn và đồ lưu niệm để mua làm quà.</li>
<li><strong>Đồ ăn:</strong> MIA.vn nhắc có khu ăn uống với cơm lam, thịt xiên nướng; LaDo chưa thấy bảng giá món ăn.</li>
<li><strong>Nhạc sống:</strong> VnExpress (8/2025) ghi quán có nhạc sống của nghệ sĩ địa phương mỗi ngày.</li>
</ul>
<h2 id="t3">Giá nước, giờ mở cửa</h2><ul>
<li><strong>Không có vé cổng:</strong> giá đồ uống đã gồm phần tham quan khu chế biến cà phê chồn (VnExpress, 8/2025).</li>
<li><strong>Giá nước (tham khảo):</strong> VnExpress (8/2025) ghi một ly Americano 110.000 đ, trà sữa, trà trái cây, trà atiso 120.000 đ/ly. MIA.vn (7/2026) ghi khoảng 80.000 – 110.000 đ. Một số trang khác ghi giá thấp hơn nhiều (15.000 – 50.000 đ) – nhiều khả năng đã cũ. Giá có thể đã đổi, nên xem menu trước khi gọi.</li>
<li><strong>Cà phê chồn:</strong> đắt hơn hẳn các món khác; chưa thấy nguồn mới nêu giá cụ thể – hỏi rõ giá trước khi gọi hoặc mua hạt.</li>
<li><strong>Giờ:</strong> các nguồn cùng ghi đóng cửa khoảng 17:00; giờ mở ghi 6:00 (VinWonders 7/2025) hoặc 8:00 (MIA.vn 7/2026). Nên đến trong khoảng 8:00 – 16:00.</li>
</ul>
<p>Giá ở đây cao hơn quán cà phê trong phố; năm 2025 đã có khách phàn nàn trên báo vì không được giải thích giá (VnExpress). Bạn trả tiền cho cảnh và phần tham quan, không phải cho ly cà phê rẻ.</p>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ chợ Đà Lạt:</strong> theo đường 3/2, rẽ Hoàng Văn Thụ, qua thác Cam Ly và làng hoa Vạn Thành rồi lên hướng đèo Tà Nung (ĐT725). Qua khu dân cư Tà Nung đi thêm khoảng 5 km, quán nằm bên tay phải (MIA.vn). Mở Google Maps điểm “Mê Linh Coffee Garden”.</li>
<li><strong>Đường:</strong> chủ yếu là đường nhựa nhưng có nhiều khúc cua gấp, dốc trên đèo. Xe máy đi chậm, về số thấp khi xuống dốc – xem <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a>.</li>
<li><strong>Không tự lái:</strong> đi taxi, xe công nghệ hoặc thuê xe có tài xế theo buổi – xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>. Một số tour nửa ngày cũng ghé Mê Linh – xem <a href="../tour-da-lat-nua-ngay/index.html">tour Đà Lạt nửa ngày</a>.</li>
</ul>
<h2 id="t5">Giờ đẹp, mùa đẹp</h2><ul>
<li><strong>Buổi sáng (8:00 – 10:00):</strong> nắng nhẹ, thung lũng có thể còn sương; ít đoàn khách hơn.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> trời trong, nhìn xa rõ. Cuối năm (khoảng tháng 10 – 12) hoa dã quỳ nở vàng dọc đèo Tà Nung – xem <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> chiều hay mưa, đèo trơn; nên đi buổi sáng và về trước khi trời tối.</li>
</ul>
<h2 id="t6">Lưu ý</h2><ul>
<li><strong>Hỏi giá trước khi gọi</strong>, nhất là cà phê chồn và cà phê hạt mua về.</li>
<li><strong>Về chồn nuôi:</strong> cà phê chồn ở đây làm từ chồn nuôi nhốt. Nếu bạn quan tâm đến phúc lợi động vật, có thể chỉ ngồi ngắm cảnh, gọi món khác và không mua cà phê chồn.</li>
<li><strong>Không cho chồn ăn, không thò tay vào chuồng.</strong></li>
<li>Mang áo khoác: trên đèo có gió, chiều xuống lạnh nhanh.</li>
<li>Đi đèo trong ngày, về trước khi tối; không chạy nhanh ở các khúc cua.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>The Florest – Hoa Trong Rừng</strong> – từ Mê Linh đi thêm khoảng 1 km tới ngã ba rồi khoảng 3 km đường rừng thông (ước lượng khoảng 4 km). Xem <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest Đà Lạt</a>.</li>
<li><strong>Cao Nguyên Hoa</strong> – ở đầu đèo Tà Nung, cách trung tâm khoảng 11 km, tức khoảng 9 km trước Mê Linh trên đường từ Đà Lạt ra (ước lượng). Xem <a href="../cao-nguyen-hoa-da-lat/index.html">Cao Nguyên Hoa Đà Lạt</a>.</li>
<li><strong>Đèo Tà Nung và Bon Tơr Nun</strong> – cùng khu Tà Nung; ngắm dã quỳ, rừng thông, ăn gà nướng cơm lam. Xem <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung Đà Lạt</a>.</li>
<li><strong>Làng hoa Vạn Thành</strong> – trên đường về, cách trung tâm khoảng 3 km, tức khoảng 17 km từ Mê Linh (ước lượng). Xem <a href="../lang-hoa-van-thanh-da-lat/index.html">làng hoa Vạn Thành</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Mê Linh Coffee Garden ở đâu?','Ở tổ 20, thôn 4, khu Tà Nung, nay thuộc phường Cam Ly – Đà Lạt, Lâm Đồng, cách trung tâm Đà Lạt khoảng 20 km theo hướng đèo Tà Nung.'),
 ('Vào Mê Linh Coffee Garden có mất vé không?','Không có vé cổng riêng. Bạn gọi đồ uống, giá đã gồm phần tham quan khu làm cà phê chồn.'),
 ('Giá nước ở Mê Linh Coffee Garden bao nhiêu?','Tham khảo: VnExpress (8/2025) ghi Americano 110.000 đ, các loại trà 120.000 đ/ly; MIA.vn (7/2026) ghi khoảng 80.000 – 110.000 đ. Nên xem menu trước khi gọi.'),
 ('Mê Linh Coffee Garden mở cửa mấy giờ?','Các nguồn cùng ghi đóng cửa khoảng 17:00; giờ mở ghi 6:00 hoặc 8:00, chưa có thông tin chính thức. Nên đến trong khoảng 8:00 – 16:00.'),
 ('Từ Đà Lạt đi Mê Linh Coffee Garden mất bao lâu?','Khoảng 20 km, đi xe khoảng 40–50 phút qua thác Cam Ly, làng hoa Vạn Thành rồi theo đèo Tà Nung (ĐT725); đường nhựa nhưng nhiều khúc cua.'),
 ('Gần Mê Linh Coffee Garden có gì chơi?','The Florest (khoảng 4 km), Cao Nguyên Hoa ở đầu đèo Tà Nung, Bon Tơr Nun và làng hoa Vạn Thành trên đường về.'),
]
READ = [('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),('cao-nguyen-hoa-da-lat','Cao Nguyên Hoa Đà Lạt'),('the-florest-hoa-trong-rung-da-lat','The Florest Đà Lạt'),
        ('lang-hoa-van-thanh-da-lat','Làng hoa Vạn Thành'),('trai-nghiem-hai-ca-phe-da-lat','Trải nghiệm hái cà phê Đà Lạt'),('tour-da-lat-nua-ngay','Tour Đà Lạt nửa ngày')]
SRC = [('MIA.vn – Mê Linh Coffee Garden (1/7/2026: địa chỉ tổ 20 thôn 4 Tà Nung, 8:00–17:00, giá 80.000–110.000 đ, cách trung tâm ~20 km, 9 ha, đường đi)','https://mia.vn/cam-nang-du-lich/me-linh-coffee-garden-thien-duong-song-ao-sieu-hot-tai-da-lat-1529'),
       ('VnExpress International – Tourist’s complaint over $4 coffee in Da Lat (4/8/2025: Americano 110.000 đ, trà 120.000 đ, giá gồm tham quan khu cà phê chồn, nhạc sống)','https://e.vnexpress.net/news/travel/food-recipes/tourist-s-complaint-over-4-coffee-in-da-lat-sparks-online-debate-4922799.html'),
       ('Gilles Pudlowski – Da Lat : un café d’exception chez les civettes (2/3/2026: địa chỉ, điện thoại, website, chuồng chồn nửa lộ thiên)','https://www.gillespudlowski.com/419770/produits/da-lat-un-cafe-dexception-chez-les-civettes'),
       ('VinWonders – quán cà phê Đà Lạt (30/7/2025: Mê Linh Coffee Garden, phường Cam Ly – Đà Lạt, 6:00–17:00)','https://vinwonders.com/?p=76927')]
ABOUT = {"@type":"TouristAttraction","name":"Mê Linh Coffee Garden","address":"Tổ 20, thôn 4, Tà Nung, phường Cam Ly – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Nông trại cà phê trên sườn đồi Tà Nung (phường Cam Ly), cách trung tâm khoảng 20 km: không vé cổng, nước khoảng 80.000–120.000 đ gồm tham quan khu cà phê chồn, đóng cửa khoảng 17:00, đường đi và điểm đi kèm.',
  link_from=['deo-ta-nung-da-lat','cao-nguyen-hoa-da-lat','the-florest-hoa-trong-rung-da-lat'],
  plan_old='18. [x] Làng hoa Thái Phiên',
  plan_new='18e. [x] Mê Linh Coffee Garden (nông trại cà phê, Tà Nung) – /blog/me-linh-coffee-garden-da-lat/ (đăng 21/12/2026; tổ 20 thôn 4 Tà Nung, phường Cam Ly theo VinWonders 7/2025 + MIA 7/2026; không vé cổng, nước gồm tham quan theo VnExpress 8/2025 (Americano 110k, trà 120k), MIA 7/2026 ghi 80–110k; đóng ~17:00, giờ mở lệch 6:00/8:00 → chưa chính thức; ~20 km; CONTACT 0919 619 888 theo bài 3/2026; ghi chú chồn nuôi nhốt; TN 3. Gợi ý điểm Đà Lạt tiếp: nông trại/vườn có cảnh thung lũng khác ở Tà Nung, Cầu Đất)\n18. [x] Làng hoa Thái Phiên')
print('broken:', check_links())
