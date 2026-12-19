import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, TOUR
SLUG = 'tour-san-may-da-lat'; DATE = '2026-12-19'
H1 = 'Tour săn mây Đà Lạt 2026 – giá tour ghép, xe riêng, lịch trình 1 buổi sáng ở Cầu Đất, cắm trại săn mây và cách chọn tour uy tín'
TITLE = 'Tour săn mây Đà Lạt 2026: giá, lịch trình, chọn tour uy tín | LaDo'
DESC = ('Tour săn mây Đà Lạt 2026: tour ghép khoảng 200.000–450.000 đ/người, đón 4:00–4:30 sáng, săn mây ở cầu gỗ Cầu Đất rồi đồi chè, vườn hồng treo gió, về khoảng 8:00–11:00; '
        'xe riêng khứ hồi khoảng 700.000–1.100.000 đ; tour cắm trại săn mây 2 ngày 1 đêm; giá trẻ em, khi không có mây và cách chọn tour uy tín.')
LEDE = ('<strong>Tour săn mây Đà Lạt</strong> là tour buổi sáng: xe đón khoảng <strong>4:00–4:30</strong>, đưa bạn lên các đồi ở vùng Cầu Đất ngắm bình minh và biển mây, '
        'rồi ghé đồi chè, vườn hồng treo gió, về lại trung tâm khoảng 8:00–11:00. Giá tour ghép LaDo xem được trên các trang của đơn vị tổ chức (11–12/2026) '
        'khoảng <strong>200.000–450.000 đồng/người</strong>, khác nhau chủ yếu ở số điểm ghé và có ăn sáng hay không. '
        'Bài này so sánh giá, lịch trình mẫu, giá trẻ em, chuyện “lỡ không có mây thì sao”, tour cắm trại săn mây và cách chọn đơn vị uy tín.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour săn mây Đà Lạt 2026'),('t3','Lịch trình tour săn mây 1 buổi sáng'),('t4','Giá đã gồm gì, giá trẻ em'),
       ('t5','Không có mây thì sao? Điều kiện hủy'),('t6','Tour ghép, xe riêng hay tự đi?'),('t7','Tour cắm trại săn mây 2 ngày 1 đêm'),
       ('t8','Cách chọn tour săn mây uy tín'),('t9','Mặc gì, mang gì khi đi tour'),('t10','Đơn vị tour, xe riêng ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=Thi%C3%AAn+%C4%91%C6%B0%E1%BB%9Dng+s%C4%83n+m%C3%A2y+C%E1%BA%A7u+%C4%90%E1%BA%A5t+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../san-may-da-lat/index.html">săn mây Đà Lạt tự túc</a>, <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a>. 📞 Cần liên hệ ngay? Xem <a href="#t10">đơn vị tour, xe riêng kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Giá tour ghép</td><td>Khoảng 200.000–450.000 đ/người lớn (giá các đơn vị đăng 11–12/2026, thường chưa gồm VAT)</td></tr>
<tr><td>Xe riêng khứ hồi</td><td>Khoảng 700.000 đ (4 chỗ) – 800.000 đ (7 chỗ) – 1.100.000 đ (16 chỗ), chưa gồm vé, hướng dẫn viên (một đơn vị, giá tháng 11/2026)</td></tr>
<tr><td>Giờ đón – giờ về</td><td>Đón khoảng 4:00–4:30 tại khách sạn hoặc điểm hẹn trung tâm; về khoảng 8:00–11:00 tùy gói</td></tr>
<tr><td>Điểm săn mây hay đến</td><td>Cầu gỗ săn mây / “thiên đường săn mây” ở vùng đồi chè Cầu Đất, phường Xuân Trường – Đà Lạt (trước 2025 là xã Trạm Hành, Xuân Trường) – <a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 23–27 km, khoảng 50 phút đi xe</td></tr>
<tr><td>Nên dành</td><td>Cả buổi sáng (4:00–11:00); chiều nghỉ hoặc đi điểm khác</td></tr>
<tr><td>Mùa dễ có mây</td><td>Có thể gặp quanh năm; dễ nhất sáng sau đêm mưa, tháng chuyển mùa và mùa lạnh tháng 11–2. Không đơn vị nào hứa chắc có mây</td></tr>
<tr><td>Thời tiết rạng sáng</td><td>Rất lạnh, thường khoảng 12–16°C</td></tr>
</tbody></table></div>
<p class="note">Giá trong bài lấy từ trang của các đơn vị tổ chức tour (ghi ở Nguồn tham khảo), chỉ để so sánh. Giá đổi theo mùa, lễ Tết và số khách – hỏi lại khi đặt.</p>

<h2 id="t2">Giá tour săn mây Đà Lạt 2026</h2>
<p>Năm gói tour săn mây buổi sáng LaDo xem được (đều đi vùng Cầu Đất):</p>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá người lớn</th><th>Đi những đâu</th><th>Về lúc</th></tr></thead><tbody>
<tr><td>Gói ngắn (Dalat Holiday)</td><td>200.000 đ; 250.000 đ nếu có ăn sáng</td><td>Săn mây Cầu Đất, đồi chè, cánh đồng điện gió, vườn hồng treo gió</td><td>Khoảng 8:00–10:00</td></tr>
<tr><td>Gói đủ buổi sáng (Latour)</td><td>400.000 đ, chưa gồm 8% VAT</td><td>Cầu gỗ săn mây, đồi chè, vườn hồng treo gió, vườn dâu (theo mùa), quán cà phê Lời Của Gió</td><td>Khoảng 11:00</td></tr>
<tr><td>Tour bình minh (Hoa Dalat Travel)</td><td>400.000 đ, gồm dịch vụ, hướng dẫn viên, vé, xe</td><td>Cầu gỗ săn mây Cầu Đất và các điểm buổi sáng</td><td>Buổi sáng</td></tr>
<tr><td>Tour ghép (AGO Tourist, giá 11/2026)</td><td>450.000 đ, không cần đặt cọc</td><td>Cầu gỗ săn mây, đồi chè và quạt gió, vườn hồng treo gió, vườn dâu, cà phê Lời Của Gió</td><td>Khoảng 11:00</td></tr>
<tr><td>Tour tiếng Anh (Vinadu, bán trên Expedia)</td><td>Khoảng 29 USD, không hoàn tiền</td><td>Thiên đường săn mây Cầu Đất, đồi chè, vườn dâu, vườn hồng, cà phê Lời Của Gió</td><td>Khoảng 10:00–11:00</td></tr>
</tbody></table></div>
<p><strong>Vì sao chênh nhau?</strong> Gói rẻ thường về sớm, ít điểm; gói đắt hơn đi thêm vườn dâu, quán cà phê, có hướng dẫn viên đi kèm cả buổi. So giá thì so <em>cùng số điểm</em> và xem đã gồm vé vào khu săn mây chưa.</p>

<h2 id="t3">Lịch trình tour săn mây 1 buổi sáng</h2>
<p>Lịch trình mẫu tổng hợp từ các gói trên (thứ tự có thể đổi theo ngày):</p>
<ul><li><strong>4:00–4:30:</strong> xe đón ở khách sạn hoặc điểm hẹn trong trung tâm.</li>
<li><strong>5:00–5:30:</strong> đến khu săn mây ở Cầu Đất, chờ bình minh. Biển mây thường chỉ kéo dài khoảng một giờ rồi tan khi nắng lên.</li>
<li><strong>6:30–7:00:</strong> đồi chè Cầu Đất, cánh đồng quạt điện gió – xem <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>.</li>
<li><strong>7:00–8:30:</strong> vườn hồng treo gió (mùa hồng khoảng cuối năm), uống trà.</li>
<li><strong>9:00:</strong> vườn dâu tây (theo mùa) – xem <a href="../vuon-dau-tay-da-lat/index.html">vườn dâu tây Đà Lạt</a>.</li>
<li><strong>10:00:</strong> quán cà phê ngắm cảnh (tự gọi đồ uống).</li>
<li><strong>11:00:</strong> về lại khách sạn.</li></ul>
<p>Muốn “tour săn mây trong ngày” kéo dài cả ngày, bạn có thể ghép buổi sáng săn mây với buổi chiều ở trung tâm – các loại tour cả ngày ở bài <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</p>

<h2 id="t4">Giá đã gồm gì, giá trẻ em</h2>
<ul><li><strong>Thường đã gồm:</strong> xe đưa đón, hướng dẫn viên (hoặc người hỗ trợ chụp ảnh), vé vào khu săn mây và các vườn trong chương trình, nước suối.</li>
<li><strong>Thường chưa gồm:</strong> ăn sáng (trừ gói có ăn sáng), đồ uống ở quán cà phê, thuê đồ chụp ảnh, mua sắm, thuế VAT.</li>
<li><strong>Giá trẻ em (ví dụ):</strong> một đơn vị miễn phí bé cao dưới 1 m, tính 50% bé cao 1 m đến dưới 1,2 m, từ 1,2 m tính như người lớn; đơn vị khác miễn phí dưới 5 tuổi (ngồi cùng bố mẹ), 150.000 đ cho bé 5–9 tuổi; một đơn vị khác ghi 200.000 đ/trẻ em. Tour tiếng Anh trên Expedia ghi em bé ngồi trong lòng người lớn.</li></ul>
<p>Trẻ nhỏ phải dậy lúc 3 giờ 30–4 giờ và chịu lạnh trên đồi – cân nhắc với bé dưới 5 tuổi, mang chăn mỏng và đồ ấm.</p>

<h2 id="t5">Không có mây thì sao? Điều kiện hủy</h2>
<p>Biển mây là hiện tượng tự nhiên, <strong>không đơn vị nào hứa chắc có mây</strong>. Các trang LaDo xem không có chính sách hoàn tiền riêng cho trường hợp “đi mà không thấy mây” – có mây là phần thưởng thêm, còn bình minh trên đồi chè vẫn đẹp.</p>
<ul><li><strong>Thời tiết xấu:</strong> một đơn vị (AGO Tourist) ghi khi mưa lớn, bão hoặc sương mù dày thì hỗ trợ dời sang sáng hôm sau miễn phí hoặc hủy, hoàn 100% tiền cọc.</li>
<li><strong>Hủy tour (ví dụ Latour):</strong> hủy trước 15 ngày trở lên không mất phí; 7–14 ngày mất 30%; 3–6 ngày mất 50%; trong vòng 48 giờ mất 100%. Bất khả kháng (bão, dịch, đường bị chặn) thì hai bên thỏa thuận ngày khác.</li>
<li>Tour bán trên trang quốc tế có thể <strong>không hoàn tiền</strong> – đọc kỹ trước khi trả.</li></ul>
<p><strong>Mẹo:</strong> xếp tour săn mây vào sáng ngày thứ 2 của chuyến đi để còn ngày dự phòng; tối hôm trước xem dự báo – đêm mưa nhẹ, sáng lặng gió là dấu hiệu tốt (chi tiết ở <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>).</p>

<h2 id="t6">Tour ghép, xe riêng hay tự đi?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Tour ghép</th><th>Thuê xe riêng có tài xế</th><th>Tự đi xe máy</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Khoảng 200.000–450.000 đ/người, thường đã gồm vé</td><td>Khoảng 700.000–1.100.000 đ/xe khứ hồi, vé tự trả</td><td>Tiền thuê xe + vé tự trả</td></tr>
<tr><td>Ưu điểm</td><td>Rẻ khi đi 1–3 người, không lo đường tối</td><td>Tự chọn điểm, ở lâu chỗ mình thích; nhóm 4–7 người chia ra không đắt</td><td>Chủ động, chọn đồi vắng</td></tr>
<tr><td>Lưu ý</td><td>Đi theo lịch đoàn, ghé quán, vườn trong chương trình</td><td>Hẹn xe từ tối hôm trước</td><td>Đường đèo tối, có sương lúc 4 giờ sáng; rất lạnh</td></tr>
</tbody></table></div>
<p>Tự đi: xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc an toàn</a>. Vé vào các khu săn mây khi tự đi, các nguồn ghi từ vài chục nghìn đến khoảng 150.000 đ/khách tùy khu – <strong>chưa có thông tin chính thức</strong>, nhiều khu tính theo đồ uống. Muốn săn mây miễn phí gần trung tâm hơn: <a href="../doi-da-phu-da-lat/index.html">đồi Đa Phú</a>, <a href="../doi-thien-phuc-duc-da-lat/index.html">đồi Thiên Phúc Đức</a>.</p>

<h2 id="t7">Tour cắm trại săn mây 2 ngày 1 đêm</h2>
<p>Ngoài tour buổi sáng, có tour ngủ lều trên đồi để ngắm hoàng hôn, sao đêm và mây buổi sáng. Ví dụ một tour bán trên Pelago: từ khoảng <strong>2.327.500 đ</strong>, cắm trại trên một ngọn đồi gần núi Langbiang và Hồ Vàng (khu Lạc Dương); gồm lều, đồ cắm trại, bữa tối nướng, đồ ăn sáng, chụp ảnh và xe máy tự lái lên đồi. Chưa gồm xe máy có người chở (khoảng 300.000 đ/người/chuyến) hoặc ô tô (khoảng 500.000 đ/người/chuyến) nếu bạn không tự lái.</p>
<ul><li>Chỉ cắm trại ở <strong>khu có dịch vụ, được phép cắm trại</strong>; không cắm trại tự phát trong rừng thông.</li>
<li>Mùa khô (khoảng tháng 12–4) là cao điểm nguy cơ cháy rừng: chỉ dùng lửa ở chỗ khu cắm trại cho phép, dập tắt hẳn; hỏi đơn vị tổ chức trước.</li>
<li>Ban đêm trên đồi có thể dưới 10°C vào mùa lạnh – hỏi đơn vị có túi ngủ, chăn dày không. Xem thêm <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a>.</li></ul>

<h2 id="t8">Cách chọn tour săn mây uy tín</h2>
<ol><li><strong>Hỏi rõ điểm săn mây nào</strong> (cầu gỗ Cầu Đất, khu săn mây có vé, hay quán cà phê) – cùng tên “thiên đường săn mây” nhưng mỗi khu một chỗ.</li>
<li><strong>Giá đã gồm vé vào cổng và VAT chưa</strong>, có ăn sáng không.</li>
<li><strong>Đón tận khách sạn hay điểm hẹn</strong>; khách sạn xa trung tâm có tính thêm không.</li>
<li><strong>Chính sách khi mưa, sương mù dày</strong>: dời ngày hay hoàn cọc.</li>
<li><strong>Xem đánh giá gần đây</strong> trên Google Maps (sắp xếp “Mới nhất”), chú ý các nhận xét về giờ đón đúng hẹn, xe, hướng dẫn viên.</li>
<li><strong>Không chuyển trước toàn bộ tiền</strong> cho trang hay tài khoản lạ; có đơn vị chỉ cọc 50% hoặc trả sau tour ghép.</li></ol>

<h2 id="t9">Mặc gì, mang gì khi đi tour</h2>
<ul><li>Áo khoác dày hoặc áo gió chống nước, mũ len, găng tay, khăn quàng.</li>
<li>Giày đế bám – lối đi trên đồi có sương, trơn.</li>
<li>Áo mưa mỏng, sạc dự phòng, ít tiền mặt cho đồ uống, ăn sáng.</li>
<li>Ngủ sớm, chuẩn bị đồ từ tối – xe ghép thường không chờ lâu.</li></ul>

<h2 id="t10">Đơn vị tour, xe riêng ở Đà Lạt</h2>
<p>Các đơn vị dưới đây có trang trên Google Maps với nhiều đánh giá tốt; đơn vị đầu có ghi nhận làm tour săn mây, hai đơn vị sau cho thuê xe có tài xế để bạn tự đi săn mây theo giờ mình chọn. Gọi hỏi lịch trình và giá trước khi đặt.</p>
''' + table(TOUR[:3]) + '''
<p>Muốn tìm thêm: mở Google Maps gõ “tour săn mây Đà Lạt”, chọn nơi có nhiều đánh giá gần đây và đọc kỹ các nhận xét mới nhất.</p>
'''
FAQ = [
 ('Tour săn mây Đà Lạt giá bao nhiêu?','Tour ghép buổi sáng khoảng 200.000–450.000 đồng/người lớn theo giá các đơn vị đăng tháng 11–12/2026, thường gồm xe, hướng dẫn viên, vé vào khu săn mây và nước suối, chưa gồm ăn sáng, đồ uống và VAT. Thuê xe riêng khứ hồi khoảng 700.000–1.100.000 đồng/xe, chưa gồm vé.'),
 ('Tour săn mây Đà Lạt 1 ngày đi những đâu, mấy giờ về?','Tour săn mây thực ra chỉ đi buổi sáng: đón khoảng 4:00–4:30, săn mây ở Cầu Đất lúc 5:00–5:30, rồi đồi chè, cánh đồng điện gió, vườn hồng treo gió, vườn dâu (theo mùa), quán cà phê; về khoảng 8:00–11:00. Muốn đi trọn ngày thì ghép thêm city tour buổi chiều.'),
 ('Tour săn mây Đà Lạt giá rẻ nhất bao nhiêu?','Gói ngắn rẻ nhất LaDo thấy khoảng 200.000 đồng/người (250.000 đồng nếu có ăn sáng), đi săn mây Cầu Đất, đồi chè, vườn hồng và về sớm. Gói rẻ thường ít điểm hơn – so cùng số điểm và xem đã gồm vé chưa.'),
 ('Làm sao chọn tour săn mây Đà Lạt uy tín?','Hỏi rõ điểm săn mây nào, giá đã gồm vé và VAT chưa, đón ở đâu, chính sách khi mưa hoặc sương mù dày; xem đánh giá mới nhất trên Google Maps; không chuyển trước toàn bộ tiền cho tài khoản lạ.'),
 ('Đi tour săn mây mà không có mây có được hoàn tiền không?','Thường là không, vì biển mây là hiện tượng tự nhiên và không đơn vị nào hứa chắc. Một số đơn vị hỗ trợ dời sang sáng hôm sau hoặc hoàn cọc khi mưa lớn, bão, sương mù dày – hỏi trước khi đặt.'),
 ('Tour cắm trại săn mây Đà Lạt giá bao nhiêu?','Ví dụ một tour 2 ngày 1 đêm bán trên Pelago từ khoảng 2.327.500 đồng, cắm trại trên đồi gần núi Langbiang, gồm lều, bữa tối nướng, đồ ăn sáng và xe máy tự lái; người không tự lái trả thêm khoảng 300.000 đồng (xe máy có người chở) hoặc 500.000 đồng (ô tô) mỗi người mỗi chuyến.'),
 ('Trẻ em đi tour săn mây có được không, tính giá thế nào?','Được, nhưng bé phải dậy rất sớm và chịu lạnh 12–16°C. Ví dụ: một đơn vị miễn phí bé dưới 1 m, tính 50% bé 1 m đến dưới 1,2 m; đơn vị khác miễn phí dưới 5 tuổi và 150.000 đồng cho bé 5–9 tuổi.'),
 ('Nên đi tour săn mây hay tự đi?','Đi 1–3 người, không quen đường đèo tối thì tour ghép rẻ và an toàn hơn. Nhóm 4–7 người nên thuê xe riêng có tài xế. Tự đi xe máy thì chủ động nhưng phải chạy đèo lúc 4 giờ sáng có sương và rất lạnh.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('san-may-da-lat','Săn mây Đà Lạt: đi đâu, mấy giờ, mặc gì'),
        ('doi-che-cau-dat','Đồi chè Cầu Đất'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('xe-jeep-da-lat','Xe jeep Đà Lạt'),
        ('doi-da-phu-da-lat','Đồi Đa Phú – săn mây gần trung tâm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Dalat Holiday – Tour săn mây Đà Lạt đón bình minh (giá, lịch trình, trẻ em)','https://www.dulichdalat.city/tour-da-lat/tour-san-may-da-lat-don-binh-minh-cuc-chill.html'),
       ('Latour – Tour săn mây đón bình minh Đà Lạt (giá, điều kiện hủy)','https://latour.vn/tour/tour-san-may-don-binh-minh-da-lat-374.html'),
       ('AGO Tourist – Tour săn mây Đà Lạt (giá tham khảo 11/2026, xe riêng, thời tiết xấu)','https://agotourist.com/tours/tour-san-may-da-lat/'),
       ('Hoa Dalat Travel – Cầu gỗ săn mây Cầu Đất (11/2026)','https://hoadalattravel.vn/dia-diem-du-lich/cau-go-san-may-da-lat/'),
       ('TGroup – Thiên đường săn mây Cầu Đất (vé, khoảng cách)','https://tgroup.vn/service/thien-duong-san-may-cau-dat-da-lat'),
       ('Expedia – Da Lat Early Morning Cloud Hunting and Sunrise Tour (Vinadu)','https://www.expedia.com/things-to-do/cloud-hunting-and-the-glow-of-dawn-in-da-lat.a50033712.activity-details'),
       ('Pelago – Đà Lạt 2 ngày 1 đêm: cắm trại và săn mây','https://www.pelago.com/vi/activity/pr7333ded-da-lat-2-days-1-night-tour-camping-chasing-the-sea-of-cloud-my-son')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Tour ghép khoảng 200.000–450.000 đ/người, đón 4:00–4:30, săn mây cầu gỗ Cầu Đất, đồi chè, vườn hồng treo gió; xe riêng khứ hồi, tour cắm trại 2 ngày 1 đêm, giá trẻ em, khi không có mây.',
            link_from=['san-may-da-lat','tour-da-lat-1-ngay','doi-che-cau-dat'],
            plan_old='- [ ] tour-san-may-da-lat – "tour săn mây đà lạt" (phụ: 1 ngày, giá rẻ, uy tín, trong ngày, review, cắm trại săn mây)',
            plan_new='- [x] tour-san-may-da-lat – "tour săn mây đà lạt" (phụ: 1 ngày, giá rẻ, uy tín, trong ngày, review, cắm trại săn mây) (19/12/2026) – giá lấy từ trang 5 đơn vị (11–12/2026); danh bạ dùng 3 đơn vị TOUR đã có (chỉ Lá Phong ghi tour săn mây): vòng Chrome nên tìm thêm đơn vị “tour săn mây Đà Lạt” trên Google Maps; vé khu săn mây Cầu Đất các nguồn mâu thuẫn (30.000–150.000 đ)')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày</a></h3><p>City tour ghép khoảng 890.000 đ/người, tour riêng, tour thác, săn mây – giá, lịch trình mẫu và 6 điều cần kiểm tra.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour săn mây Đà Lạt</a></h3><p>Tour ghép khoảng 200.000–450.000 đ/người, đón 4 giờ sáng đi Cầu Đất; xe riêng, cắm trại săn mây.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm C + bài săn mây
    tools = os.path.dirname(os.path.abspath(__file__))
    a = 'Đọc trước <a href="../san-may-da-lat/index.html">kinh nghiệm săn mây Đà Lạt</a>.'
    b = a + ' Giá, lịch trình và cách chọn tour: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>.'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1; open(f, 'w').write(s.replace(a, b))
    f = os.path.join(root, 'blog', 'san-may-da-lat', 'index.html'); s = open(f).read()
    a = 'Tour săn mây:</strong> nhiều đơn vị đón tại khách sạn, tiện nếu bạn không quen đường.'
    assert s.count(a) == 1
    open(f, 'w').write(s.replace(a, a[:-1] + ' – so sánh giá, lịch trình ở bài <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>.'))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../san-may-da-lat/index.html">Săn mây Đà Lạt</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Tour săn mây Đà Lạt</a></h3><p>Tour ghép khoảng 200.000–450.000 đ/người, đón 4:00–4:30 đi Cầu Đất; xe riêng khứ hồi, cắm trại săn mây, chọn tour uy tín.</p></div>\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
