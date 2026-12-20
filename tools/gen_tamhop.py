import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'thac-tam-hop-bao-loc'; DATE = '2026-12-20'
H1 = 'Thác Tam Hợp Bảo Lộc – thác rừng sau chùa Di Đà: đường đi, mùa nước đẹp, lưu ý khi đến'
TITLE = 'Thác Tam Hợp Bảo Lộc: đường đi, mùa đẹp, lưu ý | LaDo'
DESC = ('Thác Tam Hợp nằm sau chùa Di Đà, Phường 2 Bảo Lộc, Lâm Đồng (thôn 6 xã Lộc Tân, Bảo Lâm cũ), cách trung tâm Bảo Lộc khoảng 23–35 km: '
        'thác cao khoảng 70 m do ba dòng suối hợp lại, không thấy nguồn nào ghi bán vé. Đường đi, mùa nước, lưu ý và điểm đi kèm.')
LEDE = ('<strong>Thác Tam Hợp</strong> là ngọn thác giữa rừng nằm ngay phía sau <strong>chùa Di Đà</strong>, '
        'nay thuộc <strong>Phường 2 Bảo Lộc, tỉnh Lâm Đồng</strong> (trước 7/2025 là thôn 6, xã Lộc Tân, huyện Bảo Lâm). '
        'Ba dòng suối hợp lại rồi đổ xuống từ độ cao khoảng 70 m – vì thế có tên “Tam Hợp”. Từ sân chùa đi bộ chừng 15–20 phút theo bậc đá là tới chân thác. '
        'Nơi này vắng hơn nhiều so với <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a> và hợp ghép trong cùng một buổi.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Thác Tam Hợp chùa Di Đà Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thác Tam Hợp có gì?'),('t3','Vé, giờ đến'),('t4','Đường đi'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Lưu ý khi đến'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Phía sau chùa Di Đà, Phường 2 Bảo Lộc, tỉnh Lâm Đồng (địa chỉ cũ: thôn 6, xã Lộc Tân, huyện Bảo Lâm; theo Nghị quyết 1671/NQ-UBTVQH15, xã Lộc Tân nhập vào Phường 2 Bảo Lộc)</td></tr>
<tr><td>Cách trung tâm Bảo Lộc</td><td>Khoảng 23–35 km tùy đường (các nguồn ghi lệch nhau: 23 km, “chưa đến 30 km”, 35 km)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 110 km lên Bảo Lộc, cộng thêm quãng vào chùa – hợp ghép chuyến Bảo Lộc, không hợp đi về trong ngày từ Đà Lạt</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – các bài giới thiệu ghi miễn phí, không thấy nguồn nào nhắc bán vé</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; bài hướng dẫn gợi ý đến trong khoảng 7:00 – 17:00</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1,5 – 2 giờ cho chùa và thác (đi bộ xuống thác 15–20 phút mỗi chiều)</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa mưa (khoảng tháng 5 – 10) thác nhiều nước nhất; mùa khô đường vào dễ đi hơn</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: thác và rừng là cảnh tự nhiên, lối xuống đã có bậc đá và cầu nhỏ; điểm đến gắn với khuôn viên chùa nên không có khu dịch vụ như Đambri.</p>
<h2 id="t2">Thác Tam Hợp có gì?</h2><ul>
<li><strong>Thác cao khoảng 70 m:</strong> theo VinWonders, VnExpress và MIA.vn, thác do ba dòng suối hợp lại rồi đổ xuống dòng suối bên dưới. Lượng nước thay đổi rõ theo mùa.</li>
<li><strong>Lối đi trong rừng:</strong> từ phía sau chùa có lối mòn và lối bậc bê tông, bậc đá, qua hai cây cầu nhỏ bắc ngang suối. VnExpress mô tả đường xuống dễ, có bóng cây, hợp nhiều lứa tuổi.</li>
<li><strong>Chùa Di Đà:</strong> chùa có kiến trúc lấy cảm hứng từ nhà rông Tây Nguyên, sân lát đá tròn đồng tâm, hồ cá koi, vườn trà và tượng Phật dưới cội bồ đề; bên trái sân có quầy lưu niệm, nước uống (theo VnExpress, 1/2025).</li>
<li><strong>Vắng, yên tĩnh:</strong> thác nằm sâu trong vùng rừng – chè, ít khách hơn hẳn các khu du lịch lớn quanh Bảo Lộc.</li>
</ul>
<h2 id="t3">Vé, giờ đến</h2><ul>
<li><strong>Vé:</strong> chưa có thông tin chính thức. VinWonders (12/2025) ghi miễn phí; VnExpress (1/2025) không nhắc phí vào chùa. Có thể mất phí gửi xe nhỏ nếu có người trông.</li>
<li><strong>Giờ:</strong> chưa có giờ mở cửa chính thức. MIA.vn gợi ý đến trong khoảng 7:00 – 17:00; đây là khuôn viên chùa nên đến ban ngày và về trước khi trời tối.</li>
<li><strong>Ăn uống:</strong> gần thác không có hàng quán; mang theo nước, đồ ăn nhẹ. Quầy nước ở sân chùa có thể không mở mọi lúc.</li>
</ul>
<h2 id="t4">Đường đi</h2><p>Chùa Di Đà nằm ở vùng giáp ranh giữa Bảo Lộc và Bảo Lâm cũ. MIA.vn hướng dẫn hai hướng:</p><ul>
<li><strong>Hướng qua thác Đambri (gần hơn):</strong> từ trung tâm Bảo Lộc đi đường Lý Thái Tổ về phía thác Đambri; tới gần cổng sau khu Đambri, theo biển chỉ dẫn “Chùa Di Đà”, qua hoa viên Địa Tạng Vương rồi đi khoảng 7 km đường đất đỏ. Đoạn đất này trơn và lầy vào mùa mưa.</li>
<li><strong>Hướng qua khu bauxite Bảo Lâm (xa hơn, dễ đi khi mưa):</strong> đi về phía Lộc Thắng – Bảo Lâm, chỉ có khoảng 2 km đường đất, sau đó đi thẳng khoảng 5 km tới ngã ba rẽ phải vào chùa.</li>
<li><strong>Phương tiện:</strong> nên đi xe máy hoặc ô tô gầm cao; mở Google Maps điểm “Chùa Di Đà” và hỏi thêm người dân. Ở Bảo Lộc chưa có xe buýt vào chùa.</li>
<li><strong>Từ Đà Lạt:</strong> Bảo Lộc cách Đà Lạt khoảng 110 km qua Di Linh; nên ngủ lại Bảo Lộc 1 đêm rồi ghép thác Tam Hợp với thác Đambri. Cần xe xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc an toàn</a>.</li>
</ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> ba dòng suối nhiều nước, thác trắng xóa và đẹp nhất; MIA.vn gợi ý khoảng cuối tháng 7. Đổi lại đường đất vào chùa lầy, nên chọn hướng qua Bảo Lâm.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> đường dễ đi, trời mát, nhưng thác ít nước hơn.</li>
<li><strong>Giờ:</strong> buổi sáng (khoảng 8:00 – 11:00) ánh sáng xuyên rừng đẹp và tránh được những cơn mưa chiều thường gặp ở Bảo Lộc mùa mưa.</li>
</ul>
<h2 id="t6">Lưu ý khi đến</h2><ul>
<li><strong>Đây là khuôn viên chùa:</strong> ăn mặc kín đáo, nói nhỏ, không mang đồ ăn mặn vào khu chánh điện; hỏi nhà chùa nếu muốn chụp ảnh ở khu thờ tự.</li>
<li><strong>Không tắm ở chân thác:</strong> không thấy nguồn nào nhắc cứu hộ; đá ven suối rất trơn, mùa mưa nước lên nhanh.</li>
<li><strong>Giày đế bám:</strong> bậc đá và lối mòn trơn, nhất là sáng sớm sau đêm mưa.</li>
<li><strong>Không ở lại khi trời tối:</strong> VinWonders khuyên không ở muộn hay qua đêm trong rừng; một số bài cũ gợi ý cắm trại bên suối, nhưng đây là đất chùa – muốn ở lại phải hỏi nhà chùa trước.</li>
<li><strong>Mang rác về,</strong> không bẻ cây, không khắc tên lên đá.</li>
<li><strong>Kiểm tra thời tiết</strong> trước khi đi; hôm mưa to, giông thì hoãn.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Thác Đambri</strong> – cùng Phường 2 Bảo Lộc, trên hướng đi vào chùa (từ khu cổng sau Đambri còn khoảng 7 km đường đất, theo chỉ dẫn của MIA.vn). Thác cao hơn 60 m, có máng trượt, cáp treo. Xem <a href="../thac-dambri-bao-loc/index.html">thác Đambri Bảo Lộc</a>.</li>
<li><strong>Tu viện Bát Nhã</strong> – 511 Lý Thái Tổ, cách trung tâm Bảo Lộc gần 17 km, nằm trên đường từ thành phố đi về phía Đambri – chùa Di Đà. Xem <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a>.</li>
<li><strong>Đồi chè Tâm Châu</strong> – cũng thuộc xã Lộc Tân cũ (nay Phường 2 Bảo Lộc); khoảng cách tới chùa Di Đà chưa có số chính thức. Xem <a href="../doi-che-tam-chau-bao-loc/index.html">đồi chè Tâm Châu</a>.</li>
<li><strong>Chùa Linh Quy Pháp Ấn</strong> – điểm săn mây cách trung tâm Bảo Lộc khoảng 20 km về phía nam (khác hướng với chùa Di Đà); hợp đi buổi sáng sớm hôm trước hoặc hôm sau.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Thác Tam Hợp ở đâu, thuộc phường nào?','Thác nằm phía sau chùa Di Đà, nay thuộc Phường 2 Bảo Lộc, tỉnh Lâm Đồng. Địa chỉ cũ là thôn 6, xã Lộc Tân, huyện Bảo Lâm – xã Lộc Tân đã nhập vào Phường 2 Bảo Lộc từ 1/7/2025.'),
 ('Thác Tam Hợp cách Bảo Lộc bao xa?','Khoảng 23–35 km từ trung tâm Bảo Lộc tùy đường đi; các nguồn ghi lệch nhau. Đoạn cuối có đường đất.'),
 ('Vào thác Tam Hợp có mất vé không?','Chưa có thông tin chính thức. Các bài giới thiệu ghi miễn phí và không thấy nguồn nào nhắc bán vé; có thể mất phí gửi xe nhỏ.'),
 ('Thác Tam Hợp cao bao nhiêu?','Khoảng 70 m theo VinWonders, VnExpress và MIA.vn. Thác do ba dòng suối hợp lại nên có tên Tam Hợp.'),
 ('Đi bộ từ chùa Di Đà xuống thác bao lâu?','Khoảng 15–20 phút theo lối bậc đá, bậc bê tông phía sau chùa, qua hai cây cầu nhỏ.'),
 ('Mùa nào đi thác Tam Hợp đẹp?','Mùa mưa (khoảng tháng 5 – 10) thác nhiều nước nhất nhưng đường đất lầy; mùa khô đường dễ đi hơn, thác ít nước hơn.'),
 ('Có tắm hay cắm trại ở thác Tam Hợp được không?','Không nên tắm vì đá trơn, không thấy nguồn nào nhắc cứu hộ. Thác nằm trong đất chùa, nên muốn ở lại qua đêm phải hỏi nhà chùa trước; tốt nhất về trước khi trời tối.'),
]
READ = [('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('doi-che-tam-chau-bao-loc','Đồi chè Tâm Châu Bảo Lộc'),('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),
        ('thac-bobla-di-linh','Thác Bobla Di Linh'),('thac-pongour','Thác Pongour'),('thac-da-lat','Thác Đà Lạt')]
SRC = [('VinWonders – Kinh nghiệm tham quan thác Tam Hợp (12/12/2025: sau chùa Di Đà, thác cao 70 m, ba dòng suối, miễn phí, giờ tự do, lưu ý an toàn)','https://vinwonders.com/vi/bai-viet-du-lich/kinh-nghiem-tham-quan-thac-tam-hop/'),
       ('VnExpress – 48 giờ du xuân ở Bảo Lộc (24/1/2025: chùa Di Đà khoảng 30 km từ Bảo Lộc, thác Tam Hợp 70 m, đường xuống dễ)','https://vnexpress.net/48-gio-du-xuan-o-bao-loc-4842638.html'),
       ('MIA.vn – Đường đi vào thác Tam Hợp Bảo Lộc (9/2023: hai hướng đi, 7 km đường đất qua hoa viên Địa Tạng Vương, đi bộ 15–20 phút, cách Bảo Lộc khoảng 23 km)','https://mia.vn/cam-nang-du-lich/xem-ngay-duong-di-vao-thac-tam-hop-bao-loc-sieu-nhanh-lai-an-toan-6313'),
       ('MIA.vn – Thác Tam Hợp Bảo Lộc (9/2023: thôn 6 xã Lộc Tân, Bảo Lâm; thác 70 m; gợi ý 7:00–17:00; mùa mưa nhiều nước)','https://mia.vn/cam-nang-du-lich/thac-tam-hop-bao-loc-chinh-phuc-chon-tien-canh-6060'),
       ('MIA.vn – Chùa Di Đà Bảo Lộc (12/2024: thôn 6, xã Lộc Tân, huyện Bảo Lâm; cách Bảo Lộc chưa đến 30 km)','https://mia.vn/cam-nang-du-lich/kham-pha-chua-di-da-bao-loc-lon-nhat-xu-suong-mu-6207'),
       ('Báo Lâm Đồng – Lãnh đạo huyện Bảo Lâm thăm cơ sở Phật giáo dịp Phật đản 2025 (chùa Di Đà, xã Lộc Tân)','https://baolamdong.vn/lanh-dao-huyen-bao-lam-tham-tang-qua-cac-co-so-phat-giao-nhan-dip-le-phat-dan-nam-2025-270380.html'),
       ('Nghị quyết 1671/NQ-UBTVQH15 (khoản 105: Phường 2, xã Lộc Tân và xã ĐamBri thành Phường 2 Bảo Lộc)','https://luatvietnam.vn/hanh-chinh/nghi-quyet-1671-nq-ubtvqh15-2025-sap-xep-don-vi-hanh-chinh-cap-xa-tinh-lam-dong-403031-d1.html')]
ABOUT = {"@type":"TouristAttraction","name":"Thác Tam Hợp (chùa Di Đà)","address":"Phường 2 Bảo Lộc, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Thác cao khoảng 70 m do ba dòng suối hợp lại, nằm sau chùa Di Đà, Phường 2 Bảo Lộc (Lộc Tân cũ), cách trung tâm Bảo Lộc khoảng 23–35 km: đường đi qua Đambri hoặc Bảo Lâm, mùa nước, lưu ý khi vào đất chùa và điểm đi kèm.',
  link_from=['thac-dambri-bao-loc','doi-che-tam-chau-bao-loc','bao-loc-co-gi-choi'],
  plan_old='27. [-] Vườn quốc gia Cát Tiên',
  plan_new='27b. [x] Thác Tam Hợp (sau chùa Di Đà) – /blog/thac-tam-hop-bao-loc/ (đăng 20/12/2026; Phường 2 Bảo Lộc – thôn 6 xã Lộc Tân, Bảo Lâm cũ theo MIA + Báo Lâm Đồng 2025 + NQ 1671 khoản 105; thác 70 m theo VinWonders/VnExpress/MIA; vé ghi miễn phí nhưng chưa chính thức; giờ chưa chính thức; cách Bảo Lộc nguồn lệch 23–35 km; TN 4. Ghi chú: tìm lại điểm Đà Lạt 20/12 – Ankroet chỉ là khu thủy điện, Hang Cọp vẫn đóng chính thức (localvietnam 5/2026), Bích Câu/Minh Tâm/vườn lavender Tuyền Lâm/Hoa Sơn Điền Trang không có nguồn 2025–2026 → danh sách Đà Lạt đã cạn thật; cần anh gợi ý điểm Đà Lạt mới)\n27. [-] Vườn quốc gia Cát Tiên')
print('broken:', check_links())
