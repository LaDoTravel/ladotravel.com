import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'nui-dai-binh-bao-loc'; DATE = '2026-12-21'
H1 = 'Núi Đại Bình Bảo Lộc – săn mây, trekking, cắm trại: đường đi, mùa đẹp và lưu ý an toàn'
TITLE = 'Núi Đại Bình Bảo Lộc: săn mây, trekking, đường đi | LaDo'
DESC = ('Núi Đại Bình ở xã Bảo Lâm 3, Lâm Đồng (Lộc Thành, Lộc Nam cũ), cao khoảng 1.000–1.200 m, cách trung tâm Bảo Lộc khoảng 11–12 km: '
        'săn mây bình minh, trekking, cắm trại; không có cổng vé, đường mòn tự mở – nên đi cùng người địa phương. Mùa đẹp, lưu ý, điểm đi kèm.')
LEDE = ('<strong>Núi Đại Bình</strong> là dãy núi nằm phía nam Bảo Lộc, nay thuộc <strong>xã Bảo Lâm 3, tỉnh Lâm Đồng</strong> '
        '(xã mới sáp nhập từ Lộc Nam và Lộc Thành cũ). Đứng trên núi nhìn xuống thấy toàn cảnh Bảo Lộc giữa đồi chè, rẫy cà phê và rừng thông; '
        'sáng sớm mùa khô, mây phủ kín thung lũng bên dưới – vì vậy đây là một trong những điểm săn mây, trekking và cắm trại được người Bảo Lộc nhắc nhiều nhất. '
        'Khác với <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a>, Đại Bình <strong>không phải khu du lịch có cổng vé</strong>: '
        'đường lên là đường mòn do dân trekking tự mở, nên chuẩn bị kỹ và tốt nhất đi cùng người địa phương.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Núi Đại Bình Bảo Lộc Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Núi Đại Bình có gì?'),('t3','Vé, giờ đi'),('t4','Đường đi'),
       ('t5','Cắm trại, ở lại qua đêm'),('t6','Mùa đẹp, giờ đẹp'),('t7','Chuẩn bị gì, lưu ý an toàn'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Xã Bảo Lâm 3, tỉnh Lâm Đồng (Báo Lâm Đồng 7/2026 nhắc dãy núi Đại Bình, núi Sa Pung trong địa danh của xã; xã sáp nhập từ Lộc Nam và Lộc Thành, huyện Bảo Lâm cũ). Lối lên phổ biến đi từ phía thành phố Bảo Lộc.</td></tr>
<tr><td>Độ cao</td><td>Khoảng 1.000 – 1.200 m (các nguồn ghi lệch nhau: VinWonders ghi 1.200 m và “hơn 1.000 m”, Vinpearl ghi hơn 1.000 m)</td></tr>
<tr><td>Cách trung tâm Bảo Lộc</td><td>Khoảng 11 – 12 km (MIA.vn ghi 11 km về hướng nam, VinWonders 12/2025 ghi khoảng 12 km)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 100 – 110 km – hợp ghép chuyến Bảo Lộc, ngủ lại 1 đêm, không hợp đi về trong ngày từ Đà Lạt</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – không phải khu du lịch có cổng; các nguồn không nhắc vé. Có thể mất phí gửi xe ở nhà dân, phí cắm trại ở các khu camping tư nhân.</td></tr>
<tr><td>Giờ mở cửa</td><td>Không có giờ mở cửa; săn mây đẹp nhất khoảng 5:00 – 6:00 sáng</td></tr>
<tr><td>Nên dành</td><td>Nửa ngày nếu leo săn mây rồi về; 1 đêm nếu cắm trại. Thời gian leo chưa có thông tin chính thức, tùy tuyến đường mòn.</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 10 (hoặc 11) – tháng 4 năm sau</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: núi thật, rừng thông, biển mây và tầm nhìn rộng; trừ 1 điểm vì chân núi xen rẫy cà phê, nhà dân và chưa có lối đi được quản lý chính thức.</p>
<h2 id="t2">Núi Đại Bình có gì?</h2><ul>
<li><strong>Biển mây buổi sáng:</strong> mùa khô, khoảng 5–6 giờ sáng mây phủ thung lũng Bảo Lộc bên dưới – lý do chính người ta leo Đại Bình. Xem thêm kinh nghiệm chung ở bài <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</li>
<li><strong>Toàn cảnh Bảo Lộc:</strong> từ trên cao nhìn được thành phố, đồi chè, rẫy cà phê; phía dưới núi có sông Đại Bình (VinWonders).</li>
<li><strong>Trekking nhẹ – vừa:</strong> nhiều tuyến đường mòn xuyên rẫy và rừng thông. VinWonders (12/2025) ghi hiện chưa có đường leo chính thức, các tuyến do các nhóm trekking tự mở; đoạn cuối dốc, nhiều đá (MIA.vn).</li>
<li><strong>Núi Sa Pung:</strong> Báo Lâm Đồng gọi đây là núi nhỏ thuộc dãy Đại Bình; VinWonders cũng gọi núi Đại Bình là “Spung”.</li>
<li><strong>Hoàng hôn, cà phê:</strong> quanh chân núi có vài quán cà phê kiêm khu cắm trại, ngồi ngắm thành phố lên đèn mà không cần leo đỉnh.</li>
</ul>
<h2 id="t3">Vé, giờ đi</h2><ul>
<li><strong>Vé:</strong> chưa có thông tin chính thức – núi không có cổng, ban quản lý hay quầy vé. Chi phí thường gặp là gửi xe ở nhà dân và tiền thuê lều/chỗ ở tại khu cắm trại (giá do từng nơi tự đặt, hỏi trước).</li>
<li><strong>Giờ:</strong> muốn săn mây phải có mặt trên điểm ngắm trước khoảng 5:00 – 6:00, tức là leo trong bóng tối hoặc ngủ lại trên núi từ tối hôm trước. Người chưa quen đường không nên tự leo đêm.</li>
<li><strong>Không có quán trên đường leo:</strong> các nguồn đều nhắc mang đủ nước và đồ ăn.</li>
</ul>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ trung tâm Bảo Lộc:</strong> khoảng 11–12 km. Các bài hướng dẫn đều đi theo đường Lam Sơn rồi rẽ vào đường Chi Lăng, qua đoạn đường bê tông, đường đá rồi đường đất; VinWonders tả thêm hướng Nguyễn Văn Cừ – Lam Sơn – Chi Lăng – đường tránh Quốc lộ 20. Đường mòn chia nhiều ngả, dễ lạc giữa rẫy cà phê – nên mở Google Maps và hỏi người dân, hoặc đi cùng người dẫn đường.</li>
<li><strong>Phương tiện:</strong> nên đi xe máy đến chân núi, gửi xe ở nhà dân hoặc bãi gần đó rồi đi bộ (VinWonders). Vinpearl ghi có đoạn lối mòn rất hẹp, khá khó đi.</li>
<li><strong>Từ TP.HCM:</strong> Bảo Lộc cách khoảng 180–200 km theo Quốc lộ 20; xe khách, limousine khoảng 4 giờ.</li>
<li><strong>Từ Đà Lạt:</strong> khoảng 100–110 km qua Di Linh; nên lên Bảo Lộc từ chiều, ngủ lại, sáng hôm sau leo. Cần xe xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc an toàn</a>.</li>
</ul>
<h2 id="t5">Cắm trại, ở lại qua đêm</h2><ul>
<li><strong>Khu cắm trại, homestay quanh núi:</strong> VinWonders (12/2025) nêu một số tên như Sơn Gia Trang – Coffee &amp; Camping, Chân Mây Coffee Glamping, Cafe núi Đại Bình; Vinpearl (2024) nêu UP Base Camp Bảo Lộc Panorama, Đại Bình Mountain Lodge. LaDo Travel chưa kiểm được giá và tình trạng hoạt động hiện tại của từng nơi – gọi hỏi trước khi đi.</li>
<li><strong>Điện:</strong> VinWonders ghi một số nơi trên núi chưa có điện lưới, chỉ chạy máy phát khoảng 18:00 – 21:00 – mang pin dự phòng, đèn pin.</li>
<li><strong>Không có thời gian leo đêm?</strong> Ngủ khách sạn, homestay trong trung tâm Bảo Lộc rồi chọn quán cà phê view núi gần thành phố để ngắm bình minh.</li>
<li><strong>Tự dựng lều:</strong> nên ở trong khu cắm trại có chủ, không dựng lều, đốt lửa trên đất rừng hay rẫy của người khác khi chưa xin phép. Thuê lều xem <a href="../thue-leu-cam-trai-da-lat/index.html">thuê lều cắm trại Đà Lạt</a>.</li>
</ul>
<h2 id="t6">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa khô (khoảng tháng 10/11 – tháng 4):</strong> trời trong, đường mòn khô, nhiều sáng có mây – thời điểm hợp lý nhất. MIA.vn ghi tháng 11 – 4 là đẹp nhất.</li>
<li><strong>Bình minh 5:00 – 6:00:</strong> săn mây; <strong>chiều tối:</strong> ngắm hoàng hôn và thành phố lên đèn.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 9):</strong> đường đất, đá trơn, dễ trượt – không nên leo, nhất là sau mưa.</li>
</ul>
<h2 id="t7">Chuẩn bị gì, lưu ý an toàn</h2><ul>
<li><strong>Đi cùng người biết đường:</strong> MIA.vn và VinWonders đều khuyên thuê người dân địa phương dẫn đường vì đường mòn tự mở, nhiều ngả, dễ lạc.</li>
<li><strong>Đồ mang theo:</strong> giày bám tốt (không đi dép), áo khoác (sáng sớm và đêm lạnh), đèn pin, pin dự phòng, nước, đồ ăn nhẹ, kem chống nắng, thuốc xịt côn trùng, túi đựng rác.</li>
<li><strong>Xem thời tiết trước</strong>, có mưa hoặc sương mù dày thì hoãn – đường đá dốc rất trơn.</li>
<li><strong>Lửa trong rừng thông:</strong> rừng thông trên núi Đại Bình từng xảy ra cháy lớn vào mùa khô (Báo Mới, 2/2020). Không đốt lửa, không vứt tàn thuốc; chỉ nấu nướng ở chỗ khu cắm trại cho phép.</li>
<li><strong>Tôn trọng đất của dân:</strong> đường lên đi qua rẫy cà phê, vườn nhà – đi đúng lối, không hái quả, không vào vườn khi chưa xin phép, gửi xe đúng chỗ.</li>
<li><strong>Không đi một mình</strong>, báo người thân lộ trình; sóng điện thoại trên núi có thể chập chờn.</li>
</ul>
<h2 id="t8">Đi kèm gần đó</h2>
<p>Khoảng cách dưới đây tính từ trung tâm Bảo Lộc (núi cách trung tâm khoảng 11–12 km):</p><ul>
<li><strong>Hồ Nam Phương</strong> – hồ khoảng 100 ha giữa Phường 1, cách trung tâm khoảng 2 km; đi dạo chiều hôm đến. Xem <a href="../ho-nam-phuong-bao-loc/index.html">hồ Nam Phương Bảo Lộc</a>.</li>
<li><strong>Thác Đambri</strong> – cách trung tâm khoảng 18 km theo đường Lý Thái Tổ; thác cao hơn 60 m. Xem <a href="../thac-dambri-bao-loc/index.html">thác Đambri Bảo Lộc</a>.</li>
<li><strong>Chùa Linh Quy Pháp Ấn</strong> – điểm săn mây khác, cách trung tâm khoảng 20 km về phía nam; xem <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a>.</li>
<li><strong>Đồi chè Tâm Châu</strong> – đồi chè ở Phường 2 Bảo Lộc, ghép buổi chiều sau khi leo núi. Xem <a href="../doi-che-tam-chau-bao-loc/index.html">đồi chè Tâm Châu</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Núi Đại Bình ở đâu, thuộc xã nào?','Núi Đại Bình nằm phía nam Bảo Lộc, nay thuộc xã Bảo Lâm 3, tỉnh Lâm Đồng – xã mới sáp nhập từ Lộc Nam và Lộc Thành của huyện Bảo Lâm cũ. Núi cách trung tâm Bảo Lộc khoảng 11–12 km.'),
 ('Núi Đại Bình cao bao nhiêu mét?','Khoảng 1.000 – 1.200 m; các nguồn giới thiệu ghi lệch nhau.'),
 ('Leo núi Đại Bình có mất vé không?','Chưa có thông tin chính thức. Núi không có cổng hay quầy vé; chi phí thường là gửi xe ở nhà dân và tiền thuê lều, chỗ ở tại khu cắm trại tư nhân.'),
 ('Săn mây núi Đại Bình mấy giờ?','Nên có mặt ở điểm ngắm khoảng 5:00 – 6:00 sáng trong mùa khô (khoảng tháng 10/11 – 4). Muốn vậy thường phải ngủ lại trên núi hoặc leo từ lúc trời còn tối cùng người biết đường.'),
 ('Tự leo núi Đại Bình có được không?','Đường lên là đường mòn do các nhóm trekking tự mở, nhiều ngả, đoạn cuối dốc và nhiều đá. Người chưa quen nên đi cùng người dân địa phương hoặc đơn vị tổ chức, không leo một mình, không leo khi mưa.'),
 ('Cắm trại ở núi Đại Bình ở đâu?','Quanh núi có một số khu cà phê kiêm cắm trại, homestay; nên ở trong khu có chủ, hỏi giá trước, không tự đốt lửa trong rừng thông.'),
 ('Từ Đà Lạt đi núi Đại Bình bao xa?','Khoảng 100 – 110 km lên Bảo Lộc qua Di Linh. Nên ngủ lại Bảo Lộc một đêm rồi leo sáng hôm sau.'),
]
READ = [('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('ho-nam-phuong-bao-loc','Hồ Nam Phương Bảo Lộc'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),
        ('san-may-da-lat','Săn mây Đà Lạt'),('doi-che-tam-chau-bao-loc','Đồi chè Tâm Châu Bảo Lộc'),('thue-leu-cam-trai-da-lat','Thuê lều cắm trại Đà Lạt')]
SRC = [('Báo Lâm Đồng – Tên thôn mới, ý nghĩa của xã Bảo Lâm 3 (3/7/2026: xã sáp nhập từ Lộc Nam và Lộc Thành; nhắc dãy núi Đại Bình, núi Sa Pung)','https://baolamdong.vn/ten-thon-moi-y-nghia-cua-xa-bao-lam-3-451458.html'),
       ('VinWonders – Núi Đại Bình (12/2025: xã Bảo Lâm 3, khoảng 12 km từ trung tâm, chưa có đường leo chính thức, khu cắm trại, điện máy phát 18–21h, mùa tháng 10–4)','https://vinwonders.com/vi/bai-viet-du-lich/nui-dai-binh/'),
       ('VinWonders – Săn mây Bảo Lộc (7/2025: núi Đại Bình khoảng 1.000 m, ngắm toàn cảnh Bảo Lộc, sông Đại Bình)','https://vinwonders.com/vi/bai-viet-du-lich/san-may-bao-loc/'),
       ('Vinpearl – Núi Đại Bình Bảo Lộc (7/2024: hơn 1.000 m, đường Lam Sơn – Chi Lăng, lối mòn hẹp, khu cắm trại)','https://vinpearl.com/vi/nui-dai-binh-bao-loc-lam-dong'),
       ('MIA.vn – Trải nghiệm leo núi Đại Bình Bảo Lộc (9/2023: khoảng 11 km hướng nam, đoạn cuối dốc nhiều đá, nên có người địa phương dẫn đường)','https://mia.vn/cam-nang-du-lich/trai-nghiem-leo-nui-dai-binh-bao-loc-cuc-chill-6362'),
       ('Báo Mới – Rừng thông trên núi Đại Bình cháy dữ dội (23/2/2020)','https://baomoi.com/rung-thong-tren-nui-dai-binh-chay-du-doi-c34063856.epi')]
ABOUT = {"@type":"Mountain","name":"Núi Đại Bình","address":"Xã Bảo Lâm 3, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Dãy núi phía nam Bảo Lộc (xã Bảo Lâm 3), cách trung tâm khoảng 11–12 km: săn mây 5–6 giờ sáng mùa khô, trekking đường mòn, cắm trại; không có cổng vé – nên đi cùng người địa phương, lưu ý lửa rừng thông.',
  link_from=['bao-loc-co-gi-choi','ho-nam-phuong-bao-loc','san-may-da-lat'],
  plan_old='27. [-] Vườn quốc gia Cát Tiên',
  plan_new='27d. [x] Núi Đại Bình – /blog/nui-dai-binh-bao-loc/ (đăng 21/12/2026; xã Bảo Lâm 3 (Lộc Nam + Lộc Thành cũ) theo Báo Lâm Đồng 7/2026 + VinWonders 12/2025; cao 1.000–1.200 m nguồn lệch; cách trung tâm Bảo Lộc 11–12 km; không có cổng/vé → ghi chưa chính thức; đường mòn tự mở, khuyên đi cùng người địa phương; tên khu cắm trại chỉ trích theo VinWonders/Vinpearl, chưa kiểm giá; thêm vào FOREST_SLUGS; TN 4. Ghi chú: danh sách Đà Lạt vẫn cạn – vòng sau nên tìm điểm Đà Lạt mới để giữ tỉ lệ 70%)\n27. [-] Vườn quốc gia Cát Tiên')
print('broken:', check_links())
