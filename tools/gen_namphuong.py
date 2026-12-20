import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'ho-nam-phuong-bao-loc'; DATE = '2026-12-21'
H1 = 'Hồ Nam Phương Bảo Lộc – hồ nước giữa phố: có mất vé không, mùa kèn hồng, đi dạo, lưu ý'
TITLE = 'Hồ Nam Phương Bảo Lộc: vé, mùa kèn hồng, lưu ý | LaDo'
DESC = ('Hồ Nam Phương ở Phường 1 Bảo Lộc, Lâm Đồng, rộng khoảng 100 ha, cách trung tâm khoảng 2 km: không thấy nguồn nào ghi bán vé, '
        'mùa kèn hồng tháng 3–4, đi dạo bình minh – hoàng hôn, hồ cấp nước sinh hoạt nên không tắm, điểm đi kèm.')
LEDE = ('<strong>Hồ Nam Phương</strong> là hồ nước lớn nhất ở Bảo Lộc, nằm ngay trong <strong>Phường 1 Bảo Lộc, tỉnh Lâm Đồng</strong>, '
        'mang tên Nam Phương hoàng hậu – vợ vua Bảo Đại. Mặt hồ rộng khoảng 100 ha, một con đập dài chừng 150 m chia hồ thành Nam Phương 1 và Nam Phương 2; '
        'quanh hồ là đồi cây, nhà dân và những hàng hoa kèn hồng nở vào khoảng tháng 3. Đây không phải khu du lịch có cổng vé – '
        'người Bảo Lộc ra đây đi dạo, ngắm bình minh, hoàng hôn. Hợp ghép với <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a> '
        'và <a href="../doi-che-tam-chau-bao-loc/index.html">đồi chè Tâm Châu</a> trong chuyến Bảo Lộc.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Hồ Nam Phương Bảo Lộc Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Hồ Nam Phương có gì?'),('t3','Vé, giờ đến'),('t4','Đường đi'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Lưu ý khi đến'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Phường 1 Bảo Lộc, tỉnh Lâm Đồng (Báo Lâm Đồng, 7/2025: “hồ nước nằm tại trung tâm Phường 1 Bảo Lộc”)</td></tr>
<tr><td>Cách trung tâm Bảo Lộc</td><td>Khoảng 2 km về phía bắc (theo VinWonders, MIA.vn)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 110 km lên Bảo Lộc – hợp ghép chuyến Bảo Lộc, không cần đi riêng</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – hồ nằm giữa khu dân cư, không thấy nguồn nào nhắc cổng hay bán vé</td></tr>
<tr><td>Giờ mở cửa</td><td>Không có giờ mở cửa (không phải khu du lịch có cổng); nên đến ban ngày, sáng sớm hoặc chiều</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1 – 2 giờ đi dạo, chụp ảnh, uống cà phê ven hồ</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – 4; hoa kèn hồng (hồng phấn) nở khoảng giữa tháng 3 – tháng 4</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong>: mặt hồ rộng, đồi cây và trời mây rất đẹp, nhưng đây là hồ chứa nước giữa phố, xung quanh có nhà dân và đường sá – không phải rừng hay thác hoang sơ.</p>
<h2 id="t2">Hồ Nam Phương có gì?</h2><ul>
<li><strong>Mặt hồ rộng giữa phố:</strong> khoảng 100 ha, lớn nhất trong các hồ nước ngọt ở Bảo Lộc (VinWonders). Con đập khoảng 150 m chia hồ làm hai: Nam Phương 1 và Nam Phương 2.</li>
<li><strong>Mùa kèn hồng:</strong> Báo Lâm Đồng (3/2025) ghi khu vực hồ Nam Phương có hàng chục cây hồng phấn (kèn hồng) nở, in bóng xuống mặt hồ, từ khoảng giữa tháng 3. VinWonders ghi hoa tập trung nhiều ở bờ đông nam hồ.</li>
<li><strong>Bình minh, hoàng hôn:</strong> mặt hồ phẳng, hướng nhìn rộng – lúc sáng sớm có sương, chiều có nắng vàng trên đồi.</li>
<li><strong>Mùa khô lộ bãi đất:</strong> khi mực nước rút, lòng hồ lộ ra mảng đất phù sa nứt nẻ mà nhiều người gọi là “đất socola” để chụp ảnh (MIA.vn, VinWonders).</li>
<li><strong>Đạp vịt, cắm trại:</strong> một số bài giới thiệu cũ (2023–2025) có nhắc đạp vịt và cắm trại ven hồ; LaDo Travel chưa tìm được nguồn mới xác nhận dịch vụ còn hoạt động hay giá cả, nên hỏi người dân tại chỗ.</li>
</ul>
<h2 id="t3">Vé, giờ đến</h2><ul>
<li><strong>Vé:</strong> chưa có thông tin chính thức. Hồ nằm giữa khu dân cư, các bài giới thiệu không nhắc vé; có thể mất phí gửi xe nếu ngồi ở quán ven hồ.</li>
<li><strong>Giờ:</strong> không có giờ mở cửa. Đẹp nhất là sáng sớm (khoảng 5:30 – 8:00) và chiều (khoảng 16:00 – 18:00); VinWonders khuyên tránh ở lại tối muộn.</li>
<li><strong>Ăn uống:</strong> quanh hồ và trung tâm Bảo Lộc có nhiều quán cà phê, quán ăn; đi dạo dã ngoại thì mang nước, đồ ăn nhẹ và mang rác về.</li>
</ul>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ trung tâm Bảo Lộc:</strong> khoảng 2 km, đi xe máy, taxi hoặc xe công nghệ chừng 5–10 phút. Mở Google Maps điểm “Hồ Nam Phương”.</li>
<li><strong>Từ TP.HCM:</strong> Bảo Lộc cách khoảng 180–190 km theo Quốc lộ 20; xe khách, limousine khoảng 4 giờ, xuống bến Bảo Lộc rồi đi tiếp ra hồ.</li>
<li><strong>Từ Đà Lạt:</strong> khoảng 110 km qua Di Linh. Nên ngủ lại Bảo Lộc 1 đêm, dạo hồ buổi chiều tối hôm đến và săn mây hôm sau. Cần xe xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc an toàn</a>.</li>
</ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> trời trong, ít mưa, hợp đi dạo và chụp ảnh; cuối mùa khô nước rút để lộ bãi đất.</li>
<li><strong>Giữa tháng 3 – tháng 4:</strong> mùa kèn hồng – đông người chụp ảnh nhất. Cây thường rụng lá vào đầu tháng 3 rồi mới ra hoa (Báo Lâm Đồng), nên năm nào cũng có thể lệch vài tuần.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> hồ đầy nước, cây xanh, nhưng chiều hay có mưa – đi buổi sáng.</li>
</ul>
<h2 id="t6">Lưu ý khi đến</h2><ul>
<li><strong>Hồ cấp nước sinh hoạt:</strong> VinWonders ghi hồ là nguồn nước sinh hoạt cho người dân Bảo Lộc – không tắm, không xả rác, không rửa đồ xuống hồ.</li>
<li><strong>Cẩn thận mép nước:</strong> bãi đất lộ ra mùa khô có chỗ lún, mép hồ trơn; trông kỹ trẻ nhỏ, không bước xa ra lòng hồ.</li>
<li><strong>Cắm trại, đốt lửa:</strong> chưa thấy quy định chính thức công bố cho khu vực này; muốn ở lại phải hỏi chính quyền hoặc người dân địa phương trước, không đốt lửa sát bờ.</li>
<li><strong>Tôn trọng nhà dân</strong> quanh hồ: không vào vườn, đất tư để chụp ảnh khi chưa xin phép.</li>
<li><strong>Không bẻ cành kèn hồng</strong> khi chụp ảnh mùa hoa.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Chùa Trà</strong> – ngôi chùa trên đồi, cách hồ khoảng 1,7 km (theo Vinpearl); ghép đi dạo trong cùng buổi.</li>
<li><strong>Tu viện Bát Nhã</strong> – 511 Lý Thái Tổ, cách trung tâm Bảo Lộc gần 17 km, trên đường đi thác Đambri. Xem <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a>.</li>
<li><strong>Thác Đambri</strong> – cách trung tâm Bảo Lộc khoảng 18 km theo đường Lý Thái Tổ; thác cao hơn 60 m, có máng trượt, cáp treo. Xem <a href="../thac-dambri-bao-loc/index.html">thác Đambri Bảo Lộc</a>; đi xa hơn có <a href="../thac-tam-hop-bao-loc/index.html">thác Tam Hợp</a>.</li>
<li><strong>Chùa Linh Quy Pháp Ấn</strong> – điểm săn mây cách trung tâm Bảo Lộc khoảng 20 km về phía nam; đi lúc 5–6 giờ sáng.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Hồ Nam Phương ở đâu, thuộc phường nào?','Hồ nằm ở Phường 1 Bảo Lộc, tỉnh Lâm Đồng, cách trung tâm Bảo Lộc khoảng 2 km về phía bắc.'),
 ('Đi hồ Nam Phương có mất vé không?','Chưa có thông tin chính thức. Hồ nằm giữa khu dân cư, các bài giới thiệu không nhắc cổng hay vé; có thể mất phí gửi xe ở quán ven hồ.'),
 ('Hồ Nam Phương rộng bao nhiêu?','Khoảng 100 ha, được một con đập dài khoảng 150 m chia thành hồ Nam Phương 1 và Nam Phương 2.'),
 ('Hồ Nam Phương tên từ đâu ra?','Hồ mang tên Nam Phương hoàng hậu, vợ vua Bảo Đại.'),
 ('Mùa kèn hồng ở hồ Nam Phương là tháng mấy?','Khoảng giữa tháng 3 đến tháng 4. Cây rụng lá đầu tháng 3 rồi ra hoa, nên mỗi năm có thể lệch vài tuần.'),
 ('Có tắm ở hồ Nam Phương được không?','Không nên. Hồ là nguồn nước sinh hoạt của Bảo Lộc, mép hồ trơn và có chỗ lún khi nước rút.'),
 ('Có cắm trại ở hồ Nam Phương được không?','Một số bài cũ có nhắc cắm trại ven hồ, nhưng chưa thấy quy định chính thức; muốn ở lại hãy hỏi chính quyền hoặc người dân địa phương trước và không đốt lửa sát bờ.'),
]
READ = [('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('doi-che-tam-chau-bao-loc','Đồi chè Tâm Châu Bảo Lộc'),
        ('thac-tam-hop-bao-loc','Thác Tam Hợp Bảo Lộc'),('bao-loc-thuoc-tinh-nao','Bảo Lộc thuộc tỉnh nào'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt')]
SRC = [('Báo Lâm Đồng – bờ hồ Nam Phương, Phường 1 Bảo Lộc (7/7/2025: “hồ nước nằm tại trung tâm Phường 1 Bảo Lộc”)','https://baolamdong.vn/phat-hien-nhieu-bang-dan-tai-bo-ho-nam-phuong-phuong-1-bao-loc-381468.html'),
       ('Báo Lâm Đồng – Miên man mùa hồng phấn B’Lao (23/3/2025: hồng phấn nở từ giữa tháng 3, hàng chục cây ở khu vực hồ Nam Phương)','https://baolamdong.vn/mien-man-mua-hong-phan-b-lao-281534.html'),
       ('VinWonders – Hồ Nam Phương Bảo Lộc (12/2025: khoảng 100 ha, cách trung tâm khoảng 2 km, tên Nam Phương hoàng hậu, mùa kèn hồng)','https://vinwonders.com/vi/wonderpedia/news/ho-nam-phuong-bao-loc/'),
       ('Vinpearl – Hồ Nam Phương Bảo Lộc (7/2024: đập 150 m, nguồn nước sinh hoạt, kèn hồng bờ đông nam, Chùa Trà 1,7 km)','https://vinpearl.com/vi/ho-nam-phuong-bao-loc-lam-dong'),
       ('MIA.vn – Hồ Nam Phương Bảo Lộc (9/2023: hồ Nam Phương 1 và 2, đất nứt mùa khô, đạp vịt, cắm trại)','https://mia.vn/cam-nang-du-lich/ho-nam-phuong-bao-loc-kham-pha-ve-dep-yen-binh-cua-thien-nhien-1458')]
ABOUT = {"@type":"TouristAttraction","name":"Hồ Nam Phương","address":"Phường 1 Bảo Lộc, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Hồ nước khoảng 100 ha giữa Phường 1 Bảo Lộc, cách trung tâm khoảng 2 km: không thấy nguồn nào ghi vé, mùa kèn hồng tháng 3–4, giờ đẹp, hồ cấp nước sinh hoạt nên không tắm, và điểm đi kèm.',
  link_from=['bao-loc-co-gi-choi','thac-dambri-bao-loc','doi-che-tam-chau-bao-loc'],
  plan_old='27. [-] Vườn quốc gia Cát Tiên',
  plan_new='27c. [x] Hồ Nam Phương – /blog/ho-nam-phuong-bao-loc/ (đăng 21/12/2026; Phường 1 Bảo Lộc theo Báo Lâm Đồng 7/2025; ~100 ha, cách trung tâm ~2 km theo VinWonders/MIA; không có cổng/vé → ghi chưa chính thức; kèn hồng giữa tháng 3–4 theo Báo Lâm Đồng 3/2025; đạp vịt/cắm trại chỉ có nguồn cũ → ghi chưa xác nhận; TN 3. Ghi chú: danh sách Đà Lạt vẫn cạn – cần anh gợi ý điểm Đà Lạt mới)\n27. [-] Vườn quốc gia Cát Tiên')
print('broken:', check_links())
