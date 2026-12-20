import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'thac-prenn-da-lat'; DATE = '2026-12-20'
H1 = 'Thác Prenn Đà Lạt – giá vé 2026, giờ mở cửa, đền Âu Lạc và kinh nghiệm'
TITLE = 'Thác Prenn Đà Lạt: giá vé 2026, giờ mở cửa, đường đi | LaDo'
DESC = ('Thác Prenn ở chân đèo Prenn, phường Xuân Hương – Đà Lạt, cách trung tâm khoảng 10–12 km: giá vé các gói 2026 (tham quan, xe điện lên đền Âu Lạc, ăn trưa), '
        'giờ mở cửa, có gì chơi, mùa đẹp, lưu ý và điểm đi kèm.')
LEDE = ('<strong>Thác Prenn</strong> là thác “cửa ngõ” của Đà Lạt: nằm ở chân đèo Prenn, sát quốc lộ 20 hướng Liên Khương, nay thuộc '
        '<strong>phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng</strong> (địa chỉ cũ: Phường 3, TP Đà Lạt), cách trung tâm khoảng 10–12 km. '
        'Thác nằm trong khu du lịch nay mang tên <strong>Tea Resort Prenn</strong>, có màn nước đổ trước hồ, cầu treo và quần thể đền Âu Lạc trên núi Phượng Hoàng. '
        'Bài này đi sâu vào riêng Prenn; muốn so sánh với Datanla, Pongour xem <a href="../thac-da-lat/index.html">các thác đẹp ở Đà Lạt</a>.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Thác Prenn Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thác Prenn có gì?'),('t3','Giá vé 2026'),('t4','Giờ mở cửa, nên đi lúc nào'),
       ('t5','Đường đi'),('t6','Lưu ý'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Chân đèo Prenn, cạnh quốc lộ 20 (các trang ghi: số 20 đường cao tốc Liên Khương – Prenn), phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng (địa chỉ cũ: Phường 3, TP Đà Lạt)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 10–12 km (chợ Đà Lạt), đi xe khoảng 20–30 phút</td></tr>
<tr><td>Vé (gói tham quan)</td><td>Tham khảo 220.000 đồng/khách; ngày lễ cao hơn (các trang 4/2026 và 10/2026 ghi giống nhau). Giá trẻ em: chưa có thông tin chính thức</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 7:30 – 17:00 (chưa có thông tin chính thức từ đơn vị quản lý; một trang cũ hơn ghi 9:00 – 17:00)</td></tr>
<tr><td>Nên dành</td><td>1 – 2 giờ cho thác và hồ; nửa ngày nếu lên đền Âu Lạc và ăn trưa trong khu</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô (khoảng tháng 11 – 3) trời trong, lối đi khô; mùa mưa thác nhiều nước hơn nhưng chiều hay mưa</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp Prenn <strong>4/5 về thiên nhiên</strong>: thác, suối và rừng thông là cảnh thật, nhưng khu du lịch đã xây dựng nhiều (lối đi, cầu, đền, khu nghỉ dưỡng) – không hoang sơ như <a href="../thac-pongour/index.html">thác Pongour</a>.</p>
<p class="tip">Giá trong bài lấy từ bảng giá Hoa Dalat Travel ghi nhận ngày 26/4/2026 và trang Travelbui (sửa 28/10/2026) – hai nguồn khớp nhau. Nhiều trang cũ vẫn ghi vé 50.000 đồng, đó là giá trước khi khu du lịch đổi chủ đầu tư. Hãy xem bảng giá tại quầy trước khi mua.</p>
<h2 id="t2">Thác Prenn có gì?</h2><ul>
<li><strong>Tên gọi:</strong> theo MIA.vn và VinWonders, người K’Ho kể “Prenn” bắt nguồn từ “Prenh” – loại cà đắng mọc hoang ở đầu nguồn suối; một tích khác gắn tên thác với người phụ nữ dẫn dân làng chống giặc. Thác còn được gọi là thác Tiên Sa.</li>
<li><strong>Màn nước và hồ:</strong> thác rộng khoảng 20 m, đổ xuống hồ dưới chân; có lối đi vòng quanh hồ và chỗ đi ra phía sau màn nước. Độ cao các nguồn ghi lệch nhau (khoảng 10 m theo MIA.vn và báo SGGP, 30 m theo VinWonders).</li>
<li><strong>Thuyền dưới chân thác:</strong> khoảng 35.000 đồng, tính riêng ngoài vé (theo Travelbui, Vinpearl).</li>
<li><strong>Đền Âu Lạc trên núi Phượng Hoàng:</strong> quần thể đền thờ trên đỉnh đồi, có gói vé kèm xe điện lên đền. Theo báo SGGP (10/2026), khu du lịch đã làm đường nhựa và xe điện lên đền Thượng.</li>
<li><strong>Khu nghỉ dưỡng mới (Tea Resort Prenn):</strong> theo SGGP, chủ đầu tư mới đã xây thêm hồ bơi, khu công viên nước, khu lưu trú 85 phòng, nhà hội nghị và không gian “trà Việt”. Đây là phần nhân tạo – nếu chỉ thích cảnh thác thì tập trung vào khu hồ và suối.</li>
<li><strong>Dịch vụ cũ có thể đã thay đổi:</strong> nhiều bài viết trước 2024 nhắc vườn thú, vườn lan, cáp treo ngắn và xe jeep lên đồi. Các trang 2026 không xác nhận những dịch vụ này còn hoạt động – đừng dựa vào bài cũ, hỏi tại quầy.</li>
</ul>
<h2 id="t3">Giá vé 2026 (tham khảo)</h2><div class="tblwrap"><table><thead><tr><th>Gói</th><th>Ngày thường</th><th>Ngày lễ (khoảng)</th></tr></thead><tbody>
<tr><td>Tham quan (thác, hồ)</td><td>220.000 đồng</td><td>255.000 đồng</td></tr>
<tr><td>Tham quan + xe điện lên đền Âu Lạc</td><td>270.000 đồng</td><td>299.000 đồng</td></tr>
<tr><td>Tham quan + ăn trưa</td><td>440.000 đồng</td><td>490.000 đồng</td></tr>
<tr><td>Trọn gói (xe điện + ăn trưa)</td><td>490.000 đồng</td><td>560.000 đồng</td></tr>
<tr><td>Thuyền dưới chân thác</td><td colspan="2">khoảng 35.000 đồng, tính riêng</td></tr>
</tbody></table></div>
<ul>
<li><strong>Nguồn giá:</strong> bảng trên theo Travelbui (sửa 28/10/2026). Hoa Dalat Travel (26/4/2026) ghi gói “Prenn 1” 220.000 đồng, các gói cao hơn 440.000 – 990.000 đồng và phụ thu ngày lễ 20% – tên và nội dung gói có thể khác nhau theo thời điểm.</li>
<li><strong>Trẻ em:</strong> chưa có bảng giá trẻ em chính thức; các trang chỉ nói tính theo chiều cao hoặc tuổi – hỏi tại quầy.</li>
<li><strong>Mua vé ở quầy chính thức</strong> tại cổng, không mua qua người mời chào ngoài đường.</li>
</ul>
<h2 id="t4">Giờ mở cửa, nên đi lúc nào</h2><ul>
<li><strong>Giờ:</strong> các trang 2025–2026 phần lớn ghi khoảng 7:30 – 17:00 hằng ngày (Vinpearl ghi 9:00 – 17:00). Chưa có thông tin chính thức – gọi trước nếu đến sát giờ đóng.</li>
<li><strong>Buổi sáng:</strong> nắng chiếu vào màn nước, ảnh đẹp và vắng hơn trước khi các đoàn khách tới.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 3):</strong> VinWonders khuyên đi mùa này – trời trong, bậc đá khô; đây cũng là mùa đông khách. Tháng 12 và Tết 2027 xem thêm <a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>.</li>
<li><strong>Mùa mưa (khoảng tháng 4 – 10):</strong> thác đổ mạnh hơn, ít khách hơn; nên đi buổi sáng vì chiều hay mưa.</li>
</ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ trung tâm:</strong> theo đường 3 Tháng 4 ra đèo Prenn (quốc lộ 20, hướng Liên Khương), đi hết đèo xuống chân đèo là tới cổng khu du lịch, khoảng 10–12 km. Trên đường đi qua cổng thác Datanla.</li>
<li><strong>Xe máy:</strong> tiện nhất. Đèo Prenn đông xe tải, xe khách – đi chậm, đúng làn, xem <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a> và <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>.</li>
<li><strong>Taxi, xe công nghệ:</strong> khoảng 20–30 phút từ trung tâm. Xem <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>.</li>
<li><strong>Trên đường lên/xuống Đà Lạt:</strong> Prenn nằm ngay trên tuyến quốc lộ 20 nối sân bay Liên Khương – Đà Lạt, nên dễ ghé khi mới tới hoặc khi trả phòng. Xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</li>
<li><strong>Đi tour:</strong> một số tour Đà Lạt 1 ngày ghép các thác trên đèo Prenn – xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</li>
</ul>
<h2 id="t6">Lưu ý</h2><ul>
<li><strong>Không tắm, không bơi ra sát màn nước,</strong> không trèo lên đá ngoài lối đi; đá quanh thác ướt và rêu quanh năm.</li>
<li><strong>Đi ra sau màn nước:</strong> mang áo mưa mỏng, bọc điện thoại, giày đế bám.</li>
<li><strong>Đền Âu Lạc</strong> là nơi thờ tự – ăn mặc lịch sự, nói nhỏ, không leo trèo lên tượng.</li>
<li><strong>Người lớn tuổi, trẻ nhỏ</strong> nên chọn gói có xe điện lên đền thay vì đi bộ lên dốc.</li>
<li><strong>Mang rác về,</strong> không khắc tên lên cây, đá.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Thác Datanla</strong> – khoảng 5 km về phía trung tâm, cùng đèo Prenn (theo VinWonders); máng trượt, zipline. Xem <a href="../thac-datanla-da-lat/index.html">thác Datanla</a>.</li>
<li><strong>Hồ Tuyền Lâm</strong> – khoảng 8,4 km (theo VinWonders); rẽ từ đèo Prenn vào. Xem <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>Thiền viện Trúc Lâm – cáp treo Đồi Robin</strong> – cạnh hồ Tuyền Lâm, cách Datanla khoảng 2–3 km. Xem <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo Đà Lạt – Thiền viện Trúc Lâm</a>.</li>
<li><strong>Thác Pongour</strong> – xa hơn về phía nam theo quốc lộ 20, cách trung tâm Đà Lạt khoảng 45–50 km; hợp ghép nếu đang đi về hướng Liên Khương. Xem <a href="../thac-pongour/index.html">thác Pongour</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Thác Prenn ở đâu, thuộc phường nào?','Thác nằm ở chân đèo Prenn, cạnh quốc lộ 20 hướng Liên Khương, nay thuộc phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng (địa chỉ cũ là Phường 3, TP Đà Lạt), cách trung tâm khoảng 10–12 km.'),
 ('Giá vé thác Prenn 2026 bao nhiêu?','Theo các trang cập nhật 4/2026 và 10/2026, gói tham quan khoảng 220.000 đồng/khách, ngày lễ cao hơn; gói kèm xe điện lên đền khoảng 270.000 đồng, kèm ăn trưa khoảng 440.000 đồng. Đây là giá tham khảo.'),
 ('Vì sao nhiều trang ghi vé thác Prenn 50.000 đồng?','Đó là giá cũ trước khi khu du lịch được đầu tư lại thành Tea Resort Prenn. Các nguồn năm 2026 đều ghi khoảng 220.000 đồng cho gói tham quan.'),
 ('Thác Prenn mở cửa mấy giờ?','Các trang 2025–2026 phần lớn ghi khoảng 7:30 – 17:00 hằng ngày. Chưa có thông tin chính thức từ đơn vị quản lý.'),
 ('Nên đi thác Prenn hay thác Datanla?','Datanla gần trung tâm hơn, vé cổng rẻ hơn và nhiều trò chơi (máng trượt, zipline). Prenn vé cao hơn, hợp người thích cảnh hồ, màn nước và đền Âu Lạc, tiện ghé khi đi từ sân bay Liên Khương lên.'),
 ('Đi thác Prenn mất bao lâu?','Khoảng 1 – 2 giờ cho thác và hồ; nửa ngày nếu lên đền Âu Lạc và ăn trưa trong khu.'),
]
READ = [('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('thac-datanla-da-lat','Thác Datanla Đà Lạt'),('thac-pongour','Thác Pongour'),
        ('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),('da-lat-co-gi-choi','Đà Lạt có gì chơi')]
SRC = [('Báo SGGP – Đổi thay ở khu du lịch thác Prenn (8/10/2026: phường Xuân Hương, Tea Resort Prenn, xe điện lên đền, hạng mục mới)','https://www.sggp.org.vn/doi-thay-o-khu-du-lich-thac-prenn-post875448.html'),
       ('Travelbui – Thác Prenn Đà Lạt: giá vé hiện nay (sửa 28/10/2026: bảng giá các gói, giờ mở cửa, thuyền)','https://travelbui.com/thac-prenn-da-lat/'),
       ('Hoa Dalat Travel – khảo sát Tea Resort Prenn (bảng giá ghi nhận 26/4/2026)','https://hoadalattravel.vn/tin-hoa-dalat-travel/ceo-nguyen-xuan-duc-khao-sat-tea-resort-prenn-dip-gio-to-hung-vuong-2026/'),
       ('VinWonders – Prenn Falls (tên gọi, khoảng cách Datanla, hồ Tuyền Lâm, mùa khô)','https://vinwonders.com/en/wonderpedia/news/prenn-falls-dalat/'),
       ('MIA.vn – Thác Prenn Đà Lạt (tên gọi, kích thước thác; bảng giá cũ 2023)','https://mia.vn/cam-nang-du-lich/kham-pha-ve-dep-hung-vi-cua-thac-prenn-da-lat-1465')]
ABOUT = {"@type":"TouristAttraction","name":"Thác Prenn","address":"Chân đèo Prenn, quốc lộ 20, phường Xuân Hương – Đà Lạt, Lâm Đồng"}
if __name__ == '__main__':
    build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
    if 'publish' in sys.argv:
        publish(SLUG, DATE, H1,
          'Thác cửa ngõ ở chân đèo Prenn, phường Xuân Hương: giá vé các gói 2026 (tham quan, xe điện lên đền Âu Lạc, ăn trưa), giờ mở cửa, có gì chơi, lưu ý và điểm đi kèm.',
          link_from=['thac-da-lat','thac-datanla-da-lat','ho-tuyen-lam-da-lat','san-bay-lien-khuong-ve-da-lat'],
          plan_old='18. [x] Làng hoa Thái Phiên',
          plan_new='18d. [x] Thác Prenn (bài riêng) – /blog/thac-prenn-da-lat/ (đăng 20/12/2026; chân đèo Prenn, phường Xuân Hương theo SGGP 10/2026; KDL nay là Tea Resort Prenn; gói tham quan 220k theo Hoa Dalat Travel 4/2026 + Travelbui 10/2026 khớp nhau, giá trẻ em chưa có; giờ 7:30–17:00 chưa chính thức; độ cao thác nguồn lệch 10/30 m; CONTACT dùng số Prenn có sẵn; TN 4. Đà Lạt còn lại chưa có nguồn: Bích Câu, Minh Tâm)\n18. [x] Làng hoa Thái Phiên')
    print('broken:', check_links())
