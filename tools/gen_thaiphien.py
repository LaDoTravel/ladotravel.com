import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'lang-hoa-thai-phien-da-lat'; DATE = '2026-12-19'
H1 = 'Làng hoa Thái Phiên Đà Lạt – làng hoa lâu đời phường Lâm Viên: đường đi, mùa hoa, vé và lưu ý'
TITLE = 'Làng hoa Thái Phiên Đà Lạt: đường đi, mùa hoa, vé, lưu ý | LaDo'
DESC = ('Làng hoa Thái Phiên (phường Lâm Viên – Đà Lạt) hình thành từ 1955–1957, khoảng 150 ha hoa cúc, cát tường, ly, cẩm chướng, '
        'phần lớn trong nhà kính. Vị trí, đường đi, vé, mùa đẹp, dịp Festival Hoa 2026 và cách tham quan lịch sự.')
LEDE = ('<strong>Làng hoa Thái Phiên</strong> là một trong ba làng hoa truyền thống của Đà Lạt (cùng Hà Đông và Đa Thiện), nay thuộc '
        '<strong>phường Lâm Viên – Đà Lạt</strong>. Ấp Thái Phiên hình thành từ những năm 1955 – 1957; ngày nay làng có khoảng 150 ha, '
        'chủ yếu trồng hoa cúc (hơn 40 giống), cát tường, ly, cẩm chướng trong nhà kính. Đây là nơi người dân sống và làm hoa thật, '
        'không phải khu vui chơi – bài này giúp bạn biết đi đường nào, xem gì, mùa nào đẹp và tham quan sao cho không làm phiền nhà vườn.')
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=L%C3%A0ng+hoa+Th%C3%A1i+Phi%C3%AAn+L%C3%A2m+%C4%90%E1%BB%93ng'
TOC = [('t1','Tóm tắt nhanh'),('t2','Làng hoa Thái Phiên có gì?'),('t3','Đường đi'),('t4','Vé và giờ tham quan'),('t5','Mùa nào đẹp? Dịp Festival Hoa 2026'),
       ('t6','Lưu ý khi tham quan'),('t7','So với làng hoa Vạn Thành'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = f'''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Phường Lâm Viên – Đà Lạt, Lâm Đồng (trước 7/2025 thuộc phường 12, TP Đà Lạt)</td></tr>
<tr><td>Vé</td><td>Đường làng là đường công cộng, đi ngắm không mất vé; vào vườn của người dân thì phải được chủ vườn cho phép (xem mục Vé)</td></tr>
<tr><td>Giờ tham quan</td><td>Chưa có thông tin chính thức (làng không có cổng chung); nên đi ban ngày, khoảng 7:00 – 17:00</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Khoảng 4 – 7 km (Báo Lâm Đồng 12/2026 ghi khoảng 4 km, VnExpress ghi 7 km – tùy điểm bạn vào làng)</td></tr>
<tr><td>Quy mô</td><td>Khoảng 150 ha, phần lớn trồng trong nhà kính (Báo Lâm Đồng, 10 và 12/2026)</td></tr>
<tr><td>Nên dành</td><td>1 – 2 tiếng</td></tr>
<tr><td>Mùa đẹp</td><td>Hoa có quanh năm; đẹp và nhộn nhịp nhất từ tháng 11 đến trước Tết; dịp Festival Hoa (17/12/2026 – 3/1/2027)</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp Thái Phiên <strong>3/5 về thiên nhiên</strong>: đây là cảnh quan nông nghiệp – thung lũng nhà kính và luống hoa – không phải rừng hay thác. Nơi này hợp với người thích hoa, muốn xem hoa Đà Lạt được trồng, cắt, đóng gói ra sao.</p>
<h2 id="t2">Làng hoa Thái Phiên có gì?</h2><ul>
<li><strong>Làng hoa lâu đời:</strong> ấp Thái Phiên hình thành từ những năm 1955 – 1957. Hơn 50 năm trước làng chủ yếu trồng cúc, lay ơn, hồng, cẩm tú cầu; nay trồng thêm nhiều giống nhập từ Pháp, Nhật, Hà Lan như ly, cát tường, cẩm chướng.</li>
<li><strong>Thủ phủ hoa cúc:</strong> hơn 40 giống cúc cùng cát tường, ly, cẩm chướng – phần lớn trồng trong nhà kính theo hướng thâm canh.</li>
<li><strong>Xem làm hoa thật:</strong> khách có thể quan sát các khâu trồng, chăm, thu hoạch, đóng gói; làng nhộn nhịp nhất vào vụ hoa Tết.</li>
<li><strong>Thung lũng đèn nhà kính về đêm:</strong> nhiều nhà kính thắp đèn cho cúc, nhìn từ trên cao như một vùng ánh sáng – các quán cà phê trên đồi gần làng thường được nhắc là chỗ ngắm cảnh này.</li>
<li><strong>Suối và đất bằng:</strong> địa hình tương đối bằng, có các dòng suối chảy về hồ Than Thở – lý do đất này hợp trồng hoa.</li></ul>
<h2 id="t3">Đường đi</h2>
<p>Thái Phiên nằm ở <strong>phía đông bắc trung tâm</strong>, khu vực các dòng suối chảy về hồ Than Thở (phường 12 cũ). Từ hồ Xuân Hương, chợ Đà Lạt, đi xe máy hoặc taxi khoảng 15 – 20 phút. Vì làng rộng và nhiều nhánh đường, nên mở Google Maps (điểm “Làng hoa Thái Phiên”) thay vì đi theo một tuyến cố định; các trang du lịch mô tả đường đi khác nhau.</p>
<ul><li>Đường trong làng hẹp, có xe tải chở hoa và xe lớn ra vào; đường có thể trơn khi mưa – đi chậm.</li>
<li>Ô tô lớn khó quay đầu trong hẻm; nên để xe ở đường chính rồi đi bộ.</li></ul>
<h2 id="t4">Vé và giờ tham quan</h2>
<p>Thái Phiên là <strong>làng có người ở</strong>, không phải khu du lịch có cổng chung, nên <strong>không có vé vào làng</strong> và không có giờ mở cửa chính thức. Một số trang du lịch ghi “7:00 – 18:00, miễn phí”, nhưng đó là gợi ý chứ không phải quy định của địa phương.</p>
<p>Phần lớn nhà kính là nơi sản xuất của từng gia đình. Chỉ vào vườn khi có biển đón khách hoặc được chủ vườn mời; dịp Festival Hoa có nhà vườn mở cửa cho khách vào miễn phí (Báo Lâm Đồng, 17/12/2026). Nếu vườn có khu chụp ảnh thu phí, hãy hỏi giá trước khi vào.</p>
<h2 id="t5">Mùa nào đẹp? Dịp Festival Hoa 2026</h2><ul>
<li><strong>Quanh năm:</strong> hoa trồng trong nhà kính nên tháng nào cũng có.</li>
<li><strong>Tháng 11 – trước Tết:</strong> trời khô, làng vào vụ hoa Tết, xe chở hoa ra vào nhiều nhất. Xem thêm <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Festival Hoa Đà Lạt lần thứ XI (2026):</strong> làng hoa Thái Phiên giới thiệu sản phẩm trong festival; các không gian hoa mở từ 17/12/2026 đến 3/1/2027. Xem lịch ở bài <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa Đà Lạt 2026</a>.</li>
<li><strong>Mùa mưa (tháng 5 – 10):</strong> vẫn có hoa, nhưng hay mưa chiều, đường trơn.</li>
<li><strong>Giờ đẹp:</strong> buổi sáng nắng nhẹ để chụp hoa; chiều tối ngắm đèn nhà kính từ trên cao.</li></ul>
<h2 id="t6">Lưu ý khi tham quan</h2><ul>
<li><strong>Không ngắt hoa, bẻ cành, giẫm lên luống</strong>; không tự ý vào nhà kính hay mở bạt – hoa là sinh kế của nhà vườn và nhà kính dễ nhiễm bệnh từ bên ngoài.</li>
<li>Giữ vệ sinh, mang rác ra; hạn chế mang đồ ăn vào vườn.</li>
<li>Không dừng xe giữa đường hẹp để chụp ảnh; nhường đường cho xe chở hoa.</li>
<li>Hỏi trước khi chụp ảnh người đang làm việc.</li>
<li>Muốn mua hoa thì hỏi trực tiếp nhà vườn.</li></ul>
<h2 id="t7">So với làng hoa Vạn Thành</h2><div class="tblwrap"><table><thead><tr><th></th><th>Thái Phiên</th><th>Vạn Thành</th></tr></thead><tbody>
<tr><td>Phường</td><td>Lâm Viên (phía đông bắc)</td><td>Cam Ly (phía tây)</td></tr>
<tr><td>Quy mô</td><td>Khoảng 150 ha</td><td>Hơn 200 ha</td></tr>
<tr><td>Nổi bật</td><td>Hoa cúc, cát tường, ly, cẩm chướng</td><td>Hoa hồng, cúc, đồng tiền</td></tr>
<tr><td>Địa hình</td><td>Tương đối bằng, có suối</td><td>Đồi dốc, ruộng hoa bậc thang</td></tr>
</tbody></table></div><p>Đọc thêm: <a href="../lang-hoa-van-thanh-da-lat/index.html">làng hoa Vạn Thành Đà Lạt</a>.</p>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Ga Đà Lạt</strong> – cách chợ Đà Lạt khoảng 2–3 km, nằm giữa trung tâm và phía đông; tàu du lịch đi ga Trại Mát chạy qua vườn rau, nhà kính. Xem <a href="../ga-da-lat/index.html">ga Đà Lạt</a>.</li>
<li><strong>Vườn hoa thành phố Đà Lạt</strong> – cạnh hồ Xuân Hương, xem hoa trồng tiểu cảnh trước hoặc sau khi xem làng hoa sản xuất. Xem <a href="../vuon-hoa-thanh-pho-da-lat/index.html">vườn hoa thành phố</a>.</li>
<li><strong>Vườn cẩm tú cầu Trại Mát</strong> – cách trung tâm khoảng 10–15 km về phía đông theo quốc lộ 20. Xem <a href="../vuon-cam-tu-cau-trai-mat-da-lat/index.html">vườn cẩm tú cầu Trại Mát</a>.</li>
<li><strong>Đồi chè Cầu Đất</strong> – đi tiếp cùng hướng đông nam, cách trung tâm khoảng 23–25 km. Xem <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>.</li>
</ul>
'''
FAQ = [
 ('Làng hoa Thái Phiên ở đâu?','Ở phường Lâm Viên – Đà Lạt (trước 7/2025 là phường 12), phía đông bắc trung tâm, khu vực suối chảy về hồ Than Thở. Cách trung tâm khoảng 4–7 km tùy điểm vào làng; nên mở Google Maps điểm “Làng hoa Thái Phiên”.'),
 ('Làng hoa Thái Phiên có mất vé không?','Không có vé vào làng vì đây là làng có người ở. Vào vườn hay nhà kính của người dân thì phải được chủ vườn cho phép; vườn có khu chụp ảnh thu phí thì hỏi giá trước.'),
 ('Làng hoa Thái Phiên trồng hoa gì?','Chủ yếu hoa cúc (hơn 40 giống), cát tường, ly, cẩm chướng, phần lớn trồng trong nhà kính.'),
 ('Làng hoa Thái Phiên đẹp nhất tháng mấy?','Hoa có quanh năm; nhộn nhịp nhất từ tháng 11 đến trước Tết khi vào vụ hoa Tết, và dịp Festival Hoa Đà Lạt (17/12/2026 – 3/1/2027).'),
 ('Nên đi làng hoa Thái Phiên hay Vạn Thành?','Vạn Thành ở phía tây, lớn hơn, đồi bậc thang, mạnh về hoa hồng. Thái Phiên ở phía đông bắc, đất bằng hơn, mạnh về hoa cúc, cát tường. Đi hướng nào tiện đường thì chọn làng đó.'),
]
READ = [('lang-hoa-van-thanh-da-lat','Làng hoa Vạn Thành Đà Lạt'),('festival-hoa-da-lat-2026','Festival Hoa Đà Lạt 2026'),('vuon-hoa-thanh-pho-da-lat','Vườn hoa thành phố Đà Lạt'),
        ('ga-da-lat','Ga Đà Lạt'),('vuon-cam-tu-cau-trai-mat-da-lat','Vườn cẩm tú cầu Trại Mát'),('da-lat-tet-2027','Đà Lạt Tết 2027')]
SRC = [('Báo Lâm Đồng – Bền bỉ nối nghiệp trong hoa (17/12/2026: phường Lâm Viên, cách trung tâm khoảng 4 km, hình thành 1955–1957, khoảng 150 ha, mở vườn miễn phí dịp lễ hội)','https://baolamdong.vn/ben-bi-noi-nghiep-trong-hoa-479044.html'),
       ('Báo Lâm Đồng – Làng hoa Thái Phiên trước thềm Festival (12/10/2026: hơn 40 giống cúc, đón khách, Festival Hoa lần thứ XI)','https://baolamdong.vn/lang-hoa-thai-phien-truoc-them-festival-468966.html'),
       ('Báo Lâm Đồng – Khánh thành không gian trưng bày văn hóa các làng hoa truyền thống (12/12/2026: Hà Đông, Đa Thiện, Thái Phiên)','https://baolamdong.vn/khanh-thanh-khong-gian-trung-bay-van-hoa-cac-lang-hoa-truyen-thong-da-lat-478398.html'),
       ('VnExpress – Ba làng hoa nổi tiếng Đà Lạt (phường 12, 7 km, suối chảy về hồ Than Thở)','https://vnexpress.net/ba-lang-hoa-noi-tieng-da-lat-2919943.html'),
       ('MIA.vn – Làng hoa Thái Phiên (7/2026: lưu ý không ngắt hoa, đèn nhà kính ban đêm)','https://mia.vn/cam-nang-du-lich/lang-hoa-thai-phien-thien-duong-quy-tu-cac-loai-hoa-da-lat-1532')]
ABOUT = {"@type":"TouristAttraction","name":"Làng hoa Thái Phiên","address":"Phường Lâm Viên – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1,
      'Làng hoa truyền thống phường Lâm Viên, hình thành từ 1955–1957, khoảng 150 ha cúc, cát tường, ly, cẩm chướng: đường đi, vé, mùa đẹp, dịp Festival Hoa 2026, so với Vạn Thành và điểm đi kèm.',
      link_from=['lang-hoa-van-thanh-da-lat','festival-hoa-da-lat-2026','vuon-hoa-thanh-pho-da-lat','da-lat-tet-2027'],
      plan_old='| 30 | Làng hoa Thái Phiên | Lâm Viên | làng hoa | 3 | ? |',
      plan_new='| 30 | Làng hoa Thái Phiên [x] | Lâm Viên | làng hoa | 3 | M | – [x] /blog/lang-hoa-thai-phien-da-lat/ (19/12/2026; không có vé vào làng; khoảng cách nguồn lệch 4–7 km; giờ chưa chính thức)')
print('broken:', check_links())
