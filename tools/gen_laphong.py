import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'khu-du-lich-la-phong-da-lat'; DATE = '2026-12-12'
H1 = 'Khu du lịch Lá Phong Đà Lạt – vườn phong kiểu Nhật giữa thành phố'
TITLE = 'Khu du lịch Lá Phong Đà Lạt: vườn phong, giá vé, đường đi | LaDo'
DESC = ('Khu du lịch Lá Phong ở 45 Đặng Thái Thân, phường Xuân Hương – Đà Lạt: khoảng 2.000 cây phong trồng trên sườn đồi, '
        'nhà 132 mái, hồ cá Koi, cà phê kiểu Nhật. Giá vé tham khảo, mùa lá đổi màu, đường đi và lưu ý.')
LEDE = ('<strong>Khu du lịch Lá Phong</strong> là một khu vườn kiểu Nhật rộng khoảng 4,5 ha ở 45 Đặng Thái Thân, '
        'phường Xuân Hương – Đà Lạt, cách chợ Đà Lạt chừng 3 km. Điểm chính là khoảng 2.000 cây phong trồng trên sườn đồi, '
        'xen anh đào, tùng bút, hồ cá Koi và vài ngôi nhà kiến trúc lạ. Đây là vườn trồng chứ không phải rừng tự nhiên, '
        'hợp đi dạo, chụp ảnh trong một buổi.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Lá Phong có gì?'),('t3','Lá phong đổi màu khi nào?'),('t4','Giá vé, giờ mở cửa'),
       ('t5','Đường đi'),('t6','Ghép lịch trình'),('t7','Lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>45 Đặng Thái Thân, phường Xuân Hương – Đà Lạt (các bài cũ ghi phường 3), Lâm Đồng</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 3 km từ chợ Đà Lạt, chừng 10 phút đi xe</td></tr>
<tr><td>Diện tích</td><td>Khoảng 4,5 ha, mở cửa từ năm 2017</td></tr>
<tr><td>Vé</td><td>Có bán vé; các nguồn 2026 ghi khác nhau, khoảng 50.000–80.000 đồng người lớn (tham khảo)</td></tr>
<tr><td>Giờ</td><td>Ban ngày, khoảng 8:00 – 17:00 (tham khảo)</td></tr>
<tr><td>Nên dành</td><td>1 – 2 giờ</td></tr>
</tbody></table></div>
<p>LaDo Travel xếp Lá Phong <strong>3/5 về thiên nhiên</strong>: cây xanh là chính, nhưng là vườn được trồng và chăm, có nhà, tiểu cảnh và quán cà phê. Ai muốn rừng hồ nguyên bản nên đi <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> hoặc <a href="../vuon-quoc-gia-bidoup-nui-ba/index.html">Bidoup – Núi Bà</a>; ai thích một khu vườn yên, gọn gàng, gần trung tâm thì Lá Phong là lựa chọn dễ đi.</p>
<h2 id="t2">Lá Phong có gì?</h2><ul>
<li><strong>Vườn phong trên sườn đồi:</strong> khoảng 2.000 cây phong (giống phong Nhật) trồng theo lối đi quanh đồi. Cây trồng từ khoảng 2017 nên giờ đã cao, tán dày hơn nhiều so với ảnh những năm đầu.</li>
<li><strong>Anh đào, tùng bút, bonsai:</strong> các nguồn ghi khoảng 500 cây anh đào và hàng chục nghìn cây tùng bút, cùng một vườn bonsai.</li>
<li><strong>Nhà 132 mái:</strong> ngôi nhà rộng khoảng 300 m² với rất nhiều mái nhỏ, bên trong treo tranh lá phong.</li>
<li><strong>Nhà Trống:</strong> công trình hình chiếc trống có khoảng 20 mặt kính.</li>
<li><strong>Hồ cá Koi và cà phê Kokoro:</strong> hồ có khoảng 230 con cá Koi, quán cà phê bên hồ phục vụ trà, cà phê.</li>
<li><strong>Gói trang phục Nhật:</strong> một số nguồn 2026 nhắc gói vé có kèm nước uống hoặc thuê trang phục kiểu Nhật để chụp ảnh.</li>
</ul>
<p>Một trang du lịch (cập nhật 11/2026) có nhắc khu vườn mới tên Shofuku Garden đang hoàn thiện; LaDo chưa xác nhận được khu này đã mở hay chưa, nên hỏi tại quầy vé.</p>
<h2 id="t3">Lá phong đổi màu khi nào?</h2><p>Đừng mong một rừng đỏ rực đồng loạt như Nhật Bản hay Hàn Quốc. Đà Lạt không có mùa thu lạnh rõ rệt, nên lá phong ở đây chuyển vàng, đỏ <strong>rải rác theo từng đợt</strong>; phần lớn thời gian vườn vẫn xanh. Các nguồn ghi thời điểm khác nhau – có bài nói tháng 9 – 11, có bài nói tháng 11 – đầu năm sau. Nhiều người kể khoảng cuối năm, khi trời hanh khô, là lúc dễ gặp lá đỏ, lá vàng nhất. Nếu đi chỉ để xem lá đỏ, nên gọi hỏi khu trước.</p>
<p>Giờ chụp ảnh đẹp: buổi sáng khoảng 8:00 – 10:00 và chiều khoảng 14:00 – 16:00, nắng xiên qua tán lá.</p>
<h2 id="t4">Giá vé, giờ mở cửa</h2><p>Giá vé ở Lá Phong <strong>ghi khác nhau giữa các nguồn</strong>, nên LaDo chỉ ghi khoảng tham khảo:</p><ul>
<li>Vé vào cổng người lớn: khoảng 50.000 – 80.000 đồng (các trang du lịch năm 2026).</li>
<li>Trẻ em: khoảng 35.000 – 40.000 đồng; một nguồn ghi trẻ dưới 1 m miễn vé.</li>
<li>Gói có nước uống hoặc thuê trang phục Nhật: cao hơn vé thường.</li>
<li>Giờ mở cửa: khoảng 8:00 – 17:00 mỗi ngày (có nguồn ghi 7:30 – 17:30).</li>
</ul><p>Xem bảng giá tại cổng trước khi mua.</p>
<h2 id="t5">Đường đi</h2><p>Từ chợ Đà Lạt đi khoảng 3 km. Một lộ trình hay được hướng dẫn: theo đường Lê Thị Hồng Gấm, rẽ phải vào Trần Quốc Toản (ven hồ Xuân Hương), qua vòng xoay đi tiếp Hồ Tùng Mậu, rẽ vào đường 3 Tháng 4 rồi rẽ trái vào Đặng Thái Thân; khu nằm bên trái. Đơn giản nhất là mở Google Maps tìm “Khu du lịch Lá Phong”.</p><ul><li>Đường có đoạn dốc, cua; đi xe máy nên kiểm tra phanh.</li><li>Đi taxi, xe công nghệ từ trung tâm khá nhanh.</li></ul>
<h2 id="t6">Ghép lịch trình</h2><p>Lá Phong nằm phía đông nam trung tâm, nên dễ ghép trong một buổi với:</p><ul>
<li><a href="../ho-xuan-huong-da-lat/index.html">Hồ Xuân Hương</a> và <a href="../vuon-hoa-thanh-pho-da-lat/index.html">Vườn hoa thành phố</a> – đi dạo buổi sáng.</li>
<li><a href="../ga-da-lat/index.html">Ga Đà Lạt</a> – gần đường 3 Tháng 4.</li>
<li><a href="../thac-da-lat/index.html">Thác Datanla</a>, <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo – Thiền viện Trúc Lâm</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> – đi tiếp theo đèo Prenn về phía nam.</li>
</ul><p>Lưu ý: rừng phong ven hồ Tuyền Lâm là một chỗ khác, phải đi kayak hoặc thuyền mới tới; xem bài <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</p>
<h2 id="t7">Lưu ý</h2><ul><li>Không bẻ cành, hái lá phong hay hoa anh đào để chụp ảnh.</li><li>Đi giày đế bám, lối đi trên đồi có đoạn dốc và trơn sau mưa.</li><li>Mang áo khoác mỏng; sáng sớm và chiều muộn trời lạnh.</li><li>Không cho cá Koi ăn đồ ăn mang từ ngoài vào nếu khu không cho phép.</li><li>Ngày lễ, cuối tuần đông; muốn chụp ảnh vắng nên đến lúc mở cửa.</li></ul>
'''
FAQ = [
 ('Khu du lịch Lá Phong Đà Lạt ở đâu?','Ở 45 Đặng Thái Thân, phường Xuân Hương – Đà Lạt (trước là phường 3), cách chợ Đà Lạt khoảng 3 km.'),
 ('Vé vào Lá Phong bao nhiêu tiền?','Các nguồn năm 2026 ghi khác nhau, khoảng 50.000–80.000 đồng người lớn và 35.000–40.000 đồng trẻ em; gói có nước hoặc trang phục Nhật cao hơn. Giá chỉ để tham khảo, xem bảng giá tại cổng.'),
 ('Lá phong ở Đà Lạt có đỏ không?','Có, nhưng đỏ, vàng rải rác theo từng đợt chứ không đỏ đồng loạt như Nhật, Hàn. Phần lớn thời gian vườn vẫn xanh; nhiều người gặp lá đỏ nhiều hơn vào khoảng cuối năm.'),
 ('Lá Phong có phải rừng tự nhiên không?','Không. Đây là vườn phong được trồng từ khoảng năm 2017, kết hợp nhà kiểu Nhật, hồ cá Koi và quán cà phê.'),
 ('Lá Phong khác rừng phong hồ Tuyền Lâm thế nào?','Lá Phong là khu du lịch có cổng, bán vé, gần trung tâm. Rừng phong hồ Tuyền Lâm nằm ven hồ, phía nam thành phố, thường đi kayak hoặc thuyền mới tới.'),
]
READ = [('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('ho-xuan-huong-da-lat','Hồ Xuân Hương Đà Lạt'),('vuon-hoa-thanh-pho-da-lat','Vườn hoa thành phố Đà Lạt'),
        ('mong-dao-nguyen-da-lat','Mộng Đào Nguyên Đà Lạt'),('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo – Thiền viện Trúc Lâm'),('thac-da-lat','Thác Đà Lạt')]
SRC = [('MIA.vn – Khu du lịch Lá Phong (địa chỉ, giờ, diện tích; đăng 24/07/2026)','https://mia.vn/cam-nang-du-lich/khu-du-lich-la-phong-kham-pha-mot-nhat-ban-dep-ngo-ngang-giua-long-da-lat-1469'),
       ('New Life Travel – Lá Phong: giá vé, review 2026 (sửa 09/11/2026)','https://newlifetravel.vn/khu-du-lich-la-phong-da-lat/'),
       ('Amazing Vietnam – Rừng phong giữa lòng Đà Lạt (07/2026)','https://www.amazingvietnam.vn/2026/07/rung-phong-giua-long-lat.html'),
       ('Vinpearl – Rừng lá phong Đà Lạt','https://vinpearl.com/vi/rung-la-phong-da-lat'),
       ('Vietnam Booking – Khu du lịch Lá Phong Đà Lạt','https://www.vietnambooking.com/du-lich/blog-du-lich/khu-du-lich-la-phong-da-lat.html'),
       ('VietAir – Kinh nghiệm khám phá Lá Phong Đà Lạt','https://vietair.com.vn/du-lich-trong-nuoc/la-phong-da-lat.html')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch Lá Phong","address":"45 Đặng Thái Thân, phường Xuân Hương – Đà Lạt, Lâm Đồng","isAccessibleForFree":False}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Vườn phong kiểu Nhật rộng khoảng 4,5 ha ở 45 Đặng Thái Thân, cách chợ Đà Lạt 3 km: khoảng 2.000 cây phong, nhà 132 mái, hồ cá Koi, mùa lá đổi màu, giá vé tham khảo và đường đi.',
  link_from=['ho-tuyen-lam-da-lat','vuon-hoa-thanh-pho-da-lat','ho-xuan-huong-da-lat'],
  plan_old='17. [ ] Khu du lịch La Phong (rừng phong)',
  plan_new='17. [x] Khu du lịch Lá Phong (vườn phong) – /blog/khu-du-lich-la-phong-da-lat/ (đăng 12/12/2026; 45 Đặng Thái Thân, phường Xuân Hương; vé nguồn 2026 mâu thuẫn 50–80k → ghi khoảng tham khảo; TN 3)')
print('broken:', check_links())
