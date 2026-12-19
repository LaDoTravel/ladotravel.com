import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, TOUR
SLUG = 'tour-da-lat-3-ngay-2-dem'; DATE = '2026-12-19'
H1 = 'Tour Đà Lạt 3 ngày 2 đêm 2026 – giá tour từ TP.HCM bằng xe, bằng máy bay, tour đón tại Đà Lạt, lịch trình mẫu và so với tự túc'
TITLE = 'Tour Đà Lạt 3 ngày 2 đêm 2026: giá, lịch trình, từ TP.HCM | LaDo'
DESC = ('Tour Đà Lạt 3 ngày 2 đêm 2026: tour ghép từ TP.HCM bằng xe khoảng 2.390.000–3.990.000 đ/người tùy hạng khách sạn; tour đón tại Đà Lạt (sân bay, bến xe) khoảng 2.680.000 đ; '
        'tour bay chưa gồm vé máy bay khoảng 2.150.000–2.650.000 đ; lịch trình mẫu, giá trẻ em, phụ thu, điều kiện hủy và so với đi tự túc.')
LEDE = ('<strong>Tour Đà Lạt 3 ngày 2 đêm</strong> có ba kiểu chính: đi xe từ TP.HCM (mất gần trọn ngày 1 và ngày 3 trên đường), bay ra sân bay Liên Khương rồi đi tour, '
        'hoặc tự đến Đà Lạt và mua tour “đón tại Đà Lạt”. Giá LaDo xem được trên trang của 6 đơn vị tổ chức (12/2026): tour ghép đi xe từ TP.HCM khoảng '
        '<strong>2.390.000–3.990.000 đồng/người</strong> tùy khách sạn 2–4 sao, tour đón tại Đà Lạt khoảng <strong>2.680.000 đồng</strong>, tour bay khoảng '
        '<strong>2.150.000–2.650.000 đồng</strong> nhưng <em>chưa gồm vé máy bay</em>. Bài này so sánh giá, lịch trình mẫu, giá đã gồm gì, giá trẻ em, điều kiện hủy và khi nào nên tự túc.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt 3 ngày 2 đêm 2026'),('t3','Tour Đà Lạt 3 ngày 2 đêm từ TP.HCM bằng xe'),('t4','Tour bằng máy bay và tour đón tại Đà Lạt'),
       ('t5','Lịch trình mẫu 3 ngày 2 đêm'),('t6','Giá đã gồm gì, chưa gồm gì'),('t7','Giá trẻ em, phụ thu, điều kiện hủy'),('t8','Đi tour hay tự túc?'),
       ('t9','Cách chọn tour 3 ngày 2 đêm'),('t10','Đơn vị xe riêng, tour ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+du+l%E1%BB%8Bch+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình 3 ngày 2 đêm tự túc</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a>. 📞 Cần liên hệ ngay? Xem <a href="#t10">đơn vị xe riêng, tour kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Tour ghép đi xe từ TP.HCM</td><td>Khoảng 2.390.000–2.490.000 đ (khách sạn 2 sao), 2.890.000–2.990.000 đ (3 sao), 3.890.000–3.990.000 đ (4 sao)/người lớn – một đơn vị, khởi hành thứ 3 và thứ 6</td></tr>
<tr><td>Tour đoàn (từ 20–45 khách)</td><td>Khoảng 2.390.000–2.750.000 đ/người với khách sạn 2–3 sao, giá theo số khách</td></tr>
<tr><td>Tour đón tại Đà Lạt</td><td>Khoảng 2.680.000 đ/người lớn, khách sạn 3 sao, đón ở sân bay Liên Khương, bến xe liên tỉnh hoặc trung tâm (chưa gồm đi lại tới Đà Lạt, VAT)</td></tr>
<tr><td>Tour bay (chưa gồm vé máy bay)</td><td>Khoảng 2.150.000–2.650.000 đ/người phần dịch vụ ở Đà Lạt; vé máy bay báo riêng theo ngày</td></tr>
<tr><td>Thời gian trên đường (đi xe)</td><td>Đón khoảng 5:00–6:00 sáng ngày 1, về TP.HCM khoảng 17:00–19:00 ngày 3</td></tr>
<tr><td>Thường đã gồm</td><td>Xe, 2 đêm khách sạn, các bữa ăn theo chương trình, vé tham quan, hướng dẫn viên, bảo hiểm du lịch</td></tr>
<tr><td>Hay phải trả thêm</td><td>Xe jeep lên Langbiang, máng trượt Datanla, phụ thu phòng đơn, VAT (tùy đơn vị), đồ uống, thuê trang phục</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour du lịch Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá trong bài lấy từ trang của các đơn vị tổ chức tour (ghi ở Nguồn tham khảo), xem tháng 12/2026, chỉ để so sánh. Giá đổi theo mùa, lễ Tết, số khách và hạng khách sạn – hỏi lại khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt 3 ngày 2 đêm 2026</h2>
<p>Sáu gói LaDo xem được, chia theo cách đi:</p>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá người lớn</th><th>Cách đi, khách sạn</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Tour ghép từ TP.HCM (Saigon Star Travel)</td><td>2.390.000–3.990.000 đ</td><td>Xe du lịch máy lạnh; khách sạn 2, 3 hoặc 4 sao</td><td>Khởi hành thứ 3, thứ 6; giá thứ 6 cao hơn 100.000 đ; đã gồm VAT 8%</td></tr>
<tr><td>Tour từ TP.HCM (Du lịch Cảnh Việt)</td><td>2.750.000 đ</td><td>Xe 29 chỗ; khách sạn 2 sao</td><td>Giá cho đoàn 20 khách; chưa gồm VAT; phụ thu lễ 400.000 đ</td></tr>
<tr><td>Tour đoàn từ TP.HCM (Việt Thắng Travel)</td><td>2.390.000–3.720.000 đ</td><td>Xe 45 chỗ; khách sạn, resort 3–5 sao</td><td>Giá cho đoàn 30–45 khách; chưa gồm VAT 10%</td></tr>
<tr><td>Tour đón tại Đà Lạt (AGO Tourist)</td><td>2.680.000 đ</td><td>Đón ở sân bay Liên Khương, bến xe hoặc trung tâm; khách sạn 3 sao</td><td>Chưa gồm đi lại tới Đà Lạt, bữa tối ngày 2, VAT</td></tr>
<tr><td>Tour bay từ TP.HCM (Lâm Đồng Tours)</td><td>2.650.000 đ</td><td>Bay đến Liên Khương; khách sạn 3 sao</td><td>Chưa gồm vé máy bay, VAT</td></tr>
<tr><td>Tour bay đoàn (Đất Việt Tour)</td><td>2.150.000–2.450.000 đ</td><td>Bay; khách sạn 3–4 sao</td><td>Giá cho đoàn 40 khách; chưa gồm vé máy bay, VAT 10%, xe đưa rước sân bay</td></tr>
</tbody></table></div>
<p><strong>Vì sao chênh nhau?</strong> Chủ yếu do hạng khách sạn (2 sao và 4 sao chênh khoảng 1,5 triệu đồng/người ở cùng một đơn vị), số khách trong đoàn, giá đã gồm VAT chưa và có gồm vé máy bay hay không. So giá thì so <em>cùng hạng khách sạn, cùng số bữa ăn</em>.</p>

<h2 id="t3">Tour Đà Lạt 3 ngày 2 đêm từ TP.HCM bằng xe</h2>
<p>Đây là kiểu tour phổ biến nhất cho khách miền Nam. Ví dụ một tour ghép khởi hành thứ 3 và thứ 6:</p>
<ul><li><strong>Điểm đón:</strong> từ 5:00 sáng, lần lượt ở quận 12, Tân Phú, quận 1, Thủ Đức, Biên Hòa (một số điểm có chỗ gửi xe máy).</li>
<li><strong>Đường đi:</strong> ăn trưa dọc đường (Di Linh hoặc Bảo Lộc), đến Đà Lạt buổi chiều ngày 1.</li>
<li><strong>Ngày 3:</strong> rời Đà Lạt khoảng 10:00–11:00, về TP.HCM khoảng 17:00–19:00.</li></ul>
<p>Nghĩa là thời gian chơi thật ở Đà Lạt chỉ khoảng 1,5 ngày. Muốn chơi nhiều hơn, có thể đi <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách giường nằm chuyến đêm</a> lên Đà Lạt rồi mua tour đón tại Đà Lạt (mục dưới), hoặc chọn tour 3 ngày 3 đêm có đêm ngủ trên xe.</p>

<h2 id="t4">Tour bằng máy bay và tour đón tại Đà Lạt</h2>
<ul><li><strong>Tour đón tại Đà Lạt (land tour):</strong> bạn tự lo đi lại tới Đà Lạt; xe đón khoảng 6:00–8:30 ngày 1 ở sân bay Liên Khương, bến xe liên tỉnh hoặc trung tâm, ngày 3 đưa ra lại sân bay hoặc bến xe. Hợp với khách từ Hà Nội, miền Trung hoặc đi chung chuyến xe đêm.</li>
<li><strong>Tour bay:</strong> giá trên trang thường <strong>chỉ là phần dịch vụ ở Đà Lạt</strong>, vé máy bay báo riêng theo ngày bay. Một đơn vị ghi vé khứ hồi tham khảo khoảng 2.150.000 đ (Vietjet) đến 2.750.000 đ (Vietnam Airlines) – giá vé đổi theo ngày, nên hỏi tổng tiền cả gói.</li>
<li>Có gói tour bay <em>không gồm xe đưa đón sân bay</em> – hỏi rõ. Sân bay cách trung tâm khoảng 30 km, xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">từ sân bay Liên Khương về Đà Lạt</a>.</li></ul>

<h2 id="t5">Lịch trình mẫu 3 ngày 2 đêm</h2>
<p>Tổng hợp từ các gói trên (mỗi đơn vị chọn điểm khác nhau, thứ tự đổi theo ngày):</p>
<div class="tblwrap"><table><thead><tr><th>Ngày</th><th>Tour đi xe từ TP.HCM</th><th>Tour đón tại Đà Lạt</th></tr></thead><tbody>
<tr><td>Ngày 1</td><td>Sáng đi đường; chiều 1–2 điểm (ví dụ chùa ở Đại Ninh, núi Langbiang hoặc Thiền viện Trúc Lâm); tối tự do chợ đêm</td><td>Một vườn hoa, trang trại cún, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> và Thiền viện Trúc Lâm; tối lẩu</td></tr>
<tr><td>Ngày 2</td><td>Trọn ngày ở Đà Lạt: vườn hoa, khu vui chơi, <a href="../nui-langbiang-da-lat/index.html">Langbiang</a>, quảng trường Lâm Viên; tối có gói xem cồng chiêng</td><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a>, vườn hồng, chùa Linh Phước, nhà thờ Domaine de Marie</td></tr>
<tr><td>Ngày 3</td><td>Sáng <a href="../thac-da-lat/index.html">thác Datanla</a> hoặc nhà thờ Con Gà; khoảng 10:00–11:00 về TP.HCM</td><td>Quảng trường Lâm Viên, hồ Xuân Hương, chợ Đà Lạt; trưa ra sân bay, bến xe</td></tr>
</tbody></table></div>
<p>Nhiều lịch trình có <strong>khu check-in nhân tạo</strong> và điểm bán đặc sản. Nếu bạn thích thiên nhiên (thác, đồi, rừng thông), hỏi đơn vị có đổi điểm được không, hoặc tự đi theo <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình 3 ngày 2 đêm tự túc</a>. Nếu lịch trình còn ghi thác Voi, hỏi điểm thay thế – theo báo Văn Hóa (7/2026) khu này đã ngừng hoạt động từ năm 2021 (xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>).</p>

<h2 id="t6">Giá đã gồm gì, chưa gồm gì</h2>
<ul><li><strong>Thường đã gồm:</strong> xe đời mới có máy lạnh (đón tiễn và tham quan), 2 đêm khách sạn (2–4 khách/phòng), 2–3 bữa sáng và 4–5 bữa chính theo chương trình, vé vào cổng các điểm trong lịch, hướng dẫn viên tiếng Việt, nước suối, bảo hiểm du lịch (các gói ghi mức tối đa 40–60 triệu đồng/người/vụ).</li>
<li><strong>Thường chưa gồm:</strong> xe jeep lên đỉnh Langbiang, máng trượt Datanla, vé một số khu tham quan tính phí riêng, thuê trang phục, đồ uống ở quán cà phê, chương trình cồng chiêng (tùy gói), phụ thu phòng đơn, tiền tip, chi phí cá nhân. Nhiều đơn vị <strong>chưa gồm VAT 8–10%</strong>.</li>
<li>Có gói <strong>không gồm một bữa tối</strong> (để khách tự đi ăn) – xem kỹ số bữa.</li></ul>

<h2 id="t7">Giá trẻ em, phụ thu, điều kiện hủy</h2>
<ul><li><strong>Trẻ em (ví dụ):</strong> một đơn vị miễn phí bé 1–4 tuổi, tính 75% bé 5–10 tuổi, từ 11 tuổi như người lớn; đơn vị khác tính 70% bé 5–10 tuổi; đơn vị đón tại Đà Lạt tính 1.340.000 đ cho bé cao 1 m đến dưới 1,2 m (ngủ chung bố mẹ), bé dưới 1 m miễn phí. Tour bay: vé máy bay của bé tính theo hãng.</li>
<li><strong>Phụ thu phòng đơn:</strong> một đơn vị ghi 500.000 đ cho cả chương trình; nhiều đơn vị chỉ ghi “có phụ thu”, hỏi khi đặt.</li>
<li><strong>Lễ, Tết:</strong> có phụ thu (một đơn vị ghi 400.000 đ/khách) và chính sách hủy riêng. Đi dịp Tết xem thêm <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Hủy tour (ví dụ Cảnh Việt):</strong> sau khi đăng ký mất 30%; trước 6–10 ngày mất 50%; trước 3–5 ngày mất 70%; trong 24 giờ trước khởi hành mất 100%. Đơn vị khác đăng chính sách ở trang riêng – đọc trước khi chuyển tiền.</li></ul>

<h2 id="t8">Đi tour hay tự túc?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Tour 3 ngày 2 đêm</th><th>Tự túc</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Khoảng 2,4–4 triệu đồng/người đã gồm xe khứ hồi (tour đi xe), khách sạn, phần lớn bữa ăn, vé</td><td>Tự cộng: vé xe khách giường nằm khoảng 250.000–450.000 đ/chiều, khách sạn, ăn uống, vé, thuê xe máy</td></tr>
<tr><td>Ưu điểm</td><td>Không phải lên lịch, đặt phòng, lái xe; hợp người lớn tuổi, nhóm đông, người đi lần đầu</td><td>Chọn điểm thiên nhiên, ở lâu chỗ thích, không ghé điểm bán hàng</td></tr>
<tr><td>Nhược điểm</td><td>Mất nhiều giờ trên xe; lịch cố định; hay có khu check-in nhân tạo</td><td>Phải tự lo đường đèo, chỗ ở mùa cao điểm</td></tr>
</tbody></table></div>
<p>Một cách ở giữa: tự đi xe khách lên Đà Lạt, đặt khách sạn, rồi mua <a href="../tour-da-lat-1-ngay/index.html">tour 1 ngày</a> hoặc <a href="../tour-san-may-da-lat/index.html">tour săn mây</a> cho ngày muốn có người dẫn, ngày còn lại tự thuê xe máy. Nhóm 4–7 người có thể thuê <a href="../thue-xe-o-to-da-lat/index.html">ô tô có tài xế</a> theo ngày.</p>

<h2 id="t9">Cách chọn tour 3 ngày 2 đêm</h2>
<ol><li><strong>Hỏi tên khách sạn</strong> (hoặc danh sách khách sạn tương đương) và có ở trung tâm không.</li>
<li><strong>Đếm số bữa ăn, xem đã gồm VAT</strong>, vé máy bay, xe sân bay chưa.</li>
<li><strong>Tour ghép hay chỉ đi khi đủ đoàn</strong>: giá đoàn 30–45 khách thường không áp dụng cho 2 người.</li>
<li><strong>Điểm đón ở đâu, mấy giờ</strong>, có chỗ gửi xe máy không.</li>
<li><strong>Điểm nào là khu check-in nhân tạo, điểm nào tính thêm tiền</strong> (jeep, máng trượt, trang phục).</li>
<li><strong>Điều kiện hủy, đổi ngày</strong>, nhất là dịp lễ Tết, mùa mưa.</li>
<li><strong>Xem đánh giá mới nhất</strong> trên Google Maps; không chuyển trước toàn bộ tiền cho tài khoản cá nhân lạ.</li></ol>

<h2 id="t10">Đơn vị xe riêng, tour ở Đà Lạt</h2>
<p>LaDo chưa kiểm tra được trang Google Maps của các công ty bán tour 3 ngày 2 đêm ở TP.HCM nên không đưa vào danh bạ. Nếu bạn tự đến Đà Lạt và muốn có xe, người dẫn trong 2–3 ngày, các đơn vị địa phương dưới đây có trang trên Google Maps với nhiều đánh giá tốt – gọi hỏi lịch trình nhiều ngày và giá:</p>
''' + table(TOUR[:3]) + '''
<p>Muốn tìm công ty tour trọn gói từ thành phố của bạn: mở Google Maps gõ “tour Đà Lạt 3 ngày 2 đêm” hoặc “công ty du lịch” kèm tên quận, chọn nơi có văn phòng thật, nhiều đánh giá gần đây, và đọc kỹ nhận xét mới nhất.</p>
'''
FAQ = [
 ('Tour Đà Lạt 3 ngày 2 đêm giá bao nhiêu?','Theo trang các đơn vị tổ chức (12/2026): tour ghép đi xe từ TP.HCM khoảng 2.390.000–3.990.000 đồng/người tùy khách sạn 2–4 sao; tour đoàn 20–45 khách khoảng 2.390.000–2.750.000 đồng với khách sạn 2–3 sao; tour đón tại Đà Lạt khoảng 2.680.000 đồng; tour bay khoảng 2.150.000–2.650.000 đồng nhưng chưa gồm vé máy bay.'),
 ('Tour Đà Lạt 3 ngày 2 đêm từ TP.HCM đi những đâu?','Ngày 1 đi xe từ sáng sớm, chiều tham quan 1–2 điểm; ngày 2 trọn ngày ở Đà Lạt (vườn hoa, khu vui chơi, Langbiang, quảng trường Lâm Viên); ngày 3 tham quan buổi sáng (thác Datanla, nhà thờ) rồi về TP.HCM khoảng 17:00–19:00. Mỗi đơn vị chọn điểm khác nhau.'),
 ('Tour Đà Lạt 3 ngày 2 đêm bằng máy bay có gồm vé máy bay không?','Thường là không: giá đăng trên trang chỉ là phần dịch vụ ở Đà Lạt, vé máy bay báo riêng theo ngày bay. Một số gói còn không gồm xe đưa đón sân bay Liên Khương – hỏi tổng tiền cả gói trước khi đặt.'),
 ('Đi tour Đà Lạt 3 ngày 2 đêm hay tự túc rẻ hơn?','Đi 1–2 người mà chịu khó tự lên lịch, đi xe khách và ở khách sạn bình dân thì tự túc thường rẻ hơn và chủ động hơn. Tour hợp với người lớn tuổi, nhóm đông, người đi lần đầu không muốn lo đặt phòng, lái xe đèo.'),
 ('Trẻ em đi tour Đà Lạt 3 ngày 2 đêm tính giá thế nào?','Ví dụ: một đơn vị miễn phí bé 1–4 tuổi, tính 75% bé 5–10 tuổi, từ 11 tuổi tính như người lớn; đơn vị khác tính 70% bé 5–10 tuổi; tour đón tại Đà Lạt tính 1.340.000 đồng cho bé cao 1 m đến dưới 1,2 m. Vé máy bay của bé tính theo hãng.'),
 ('Tour Đà Lạt 3 ngày 2 đêm chưa gồm những gì?','Thường chưa gồm xe jeep lên đỉnh Langbiang, máng trượt Datanla, thuê trang phục, đồ uống, phụ thu phòng đơn, tiền tip và chi phí cá nhân; nhiều đơn vị chưa gồm VAT 8–10%; có gói không gồm một bữa tối.'),
 ('Hủy tour Đà Lạt 3 ngày 2 đêm mất bao nhiêu tiền?','Tùy đơn vị. Ví dụ một đơn vị: sau khi đăng ký mất 30%, trước 6–10 ngày mất 50%, trước 3–5 ngày mất 70%, trong 24 giờ trước khởi hành mất 100%. Dịp lễ Tết thường có chính sách riêng khắt khe hơn.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm tự túc'),
        ('tour-san-may-da-lat','Tour săn mây Đà Lạt'),('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn – Đà Lạt'),('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Saigon Star Travel – Tour Đà Lạt 3 ngày 2 đêm trọn gói từ TP.HCM (giá theo hạng khách sạn, điểm đón, trẻ em)','https://saigonstartravel.com/tour-da-lat-3-ngay-2-dem'),
       ('Du lịch Cảnh Việt – Tour Đà Lạt 3 ngày 2 đêm (giá đoàn, phụ thu, điều kiện hủy)','https://dulichcanhviet.com.vn/du-lich-noi-dia/tour-ghep-le-tet/tour-da-lat-3-ngay-2-dem.htm'),
       ('Việt Thắng Travel – Tour Đà Lạt 3 ngày 2 đêm (giá theo số khách)','https://vietthangtravel.com/tour-da-lat-3-ngay-2-dem'),
       ('AGO Tourist – Tour Đà Lạt 3 ngày 2 đêm đón tại Đà Lạt','https://agotourist.com/tours/tour-da-lat-3-ngay-2-dem/'),
       ('Lâm Đồng Tours – Tour Sài Gòn Đà Lạt 3 ngày 2 đêm bằng máy bay','https://lamdongtours.com/tour-da-lat/tour-sai-gon-da-lat-3-ngay-2-dem-bang-may-bay/'),
       ('Đất Việt Tour – Đà Lạt 3 ngày 2 đêm đi về bằng máy bay','https://datviettour.com.vn/tour-du-lich-da-lat-3-ngay-2-dem-di-ve-bang-may-bay-688')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Tour ghép từ TP.HCM khoảng 2.390.000–3.990.000 đ/người tùy khách sạn, tour đón tại Đà Lạt, tour bay chưa gồm vé máy bay; lịch trình mẫu, giá đã gồm gì, trẻ em, hủy tour, so với tự túc.',
            link_from=['lich-trinh-da-lat-3-ngay-2-dem','tour-da-lat-1-ngay','tour-san-may-da-lat'],
            plan_old='- [ ] tour-da-lat-3-ngay-2-dem – "tour đà lạt 3 ngày 2 đêm" (phụ: từ tp hcm, so với tự túc – link lich-trinh-da-lat-3-ngay-2-dem)',
            plan_new='- [x] tour-da-lat-3-ngay-2-dem – "tour đà lạt 3 ngày 2 đêm" (phụ: từ tp hcm, so với tự túc – link lich-trinh-da-lat-3-ngay-2-dem) (19/12/2026) – giá lấy từ trang 6 đơn vị (12/2026); danh bạ dùng 3 đơn vị TOUR địa phương đã có (chưa kiểm Google Maps các công ty tour 3N2Đ ở TP.HCM): vòng Chrome nên tìm “tour Đà Lạt 3 ngày 2 đêm” trên Google Maps và thêm vào danh bạ')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-san-may-da-lat/index.html">Tour săn mây Đà Lạt</a></h3><p>Tour ghép khoảng 200.000–450.000 đ/người, đón 4 giờ sáng đi Cầu Đất; xe riêng, cắm trại săn mây.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3><p>Tour từ TP.HCM khoảng 2,39–3,99 triệu đ/người, tour đón tại Đà Lạt, tour bay; so với tự túc.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm C
    a = '<p>Muốn tự đi, xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>'
    b = '<p>Đi nhiều ngày: so sánh giá, lịch trình ở bài <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>\n' + a
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # bài lịch trình tự túc: thêm câu trỏ sang bài tour
    f = os.path.join(root, 'blog', 'lich-trinh-da-lat-3-ngay-2-dem', 'index.html'); s = open(f).read()
    a = '<h2 id="kinh-nghiem">'
    if '../tour-da-lat-3-ngay-2-dem/' not in s.split('id="doc-them"')[0]:
        assert s.count(a) == 1
        s = s.replace(a, '<p class="tip">Không muốn tự lên lịch? So sánh giá tour trọn gói ở bài <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>\n' + a)
        open(f, 'w').write(s)
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-san-may-da-lat/index.html">Tour săn mây Đà Lạt</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3><p>Tour ghép từ TP.HCM khoảng 2.390.000–3.990.000 đ/người, tour đón tại Đà Lạt, tour bay chưa gồm vé máy bay; so với tự túc.</p></div>\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
