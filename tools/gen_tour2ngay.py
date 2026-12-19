import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, TOUR
SLUG = 'tour-da-lat-2-ngay-1-dem'; DATE = '2026-12-20'
H1 = 'Tour Đà Lạt 2 ngày 1 đêm 2026 – giá tour đón tại Đà Lạt, từ Nha Trang, Phan Rang, từ TP.HCM (2 ngày 2 đêm xe đêm), lịch trình mẫu và giá trẻ em'
TITLE = 'Tour Đà Lạt 2 ngày 1 đêm 2026: giá, lịch trình, trẻ em | LaDo'
DESC = ('Tour Đà Lạt 2 ngày 1 đêm 2026: tour đón tại Đà Lạt khoảng 1.650.000–2.350.000 đ/người tùy khách sạn và số bữa ăn; tour từ Phan Rang – Ninh Chữ khoảng 1.490.000 đ (đoàn 25 khách); '
        'từ TP.HCM thường là 2 ngày 2 đêm xe đêm khoảng 2.250.000 đ; lịch trình mẫu, giá trẻ em, giá đã gồm gì, điều kiện hủy.')
LEDE = ('<strong>Tour Đà Lạt 2 ngày 1 đêm</strong> hợp nhất khi bạn đã ở Đà Lạt hoặc ở gần (Nha Trang, Phan Rang, Bảo Lộc): xe đón khoảng 8:30 sáng ngày 1, ngủ một đêm khách sạn, kết thúc khoảng 15:00 ngày 2. '
        'Giá LaDo xem được trên trang của 5 đơn vị (12/2026): tour đón tại Đà Lạt khoảng <strong>1.650.000–2.350.000 đồng/người</strong> – chênh nhau chủ yếu vì hạng khách sạn (1 sao hay 3 sao) và có gồm bữa ăn hay không. '
        'Từ TP.HCM, đường xa khoảng 300 km nên tour “2 ngày” thường là <strong>2 ngày 2 đêm</strong> (đi và về bằng xe đêm). Bài này so sánh giá, lịch trình mẫu, giá trẻ em, giá đã gồm gì và cách chọn tour.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt 2 ngày 1 đêm 2026'),('t3','Tour đón tại Đà Lạt'),('t4','Tour từ Nha Trang, Phan Rang, TP.HCM, Hà Nội'),
       ('t5','Lịch trình mẫu 2 ngày 1 đêm'),('t6','Giá đã gồm gì, chưa gồm gì'),('t7','Giá trẻ em và điều kiện hủy'),('t8','2 ngày 1 đêm: đi tour hay tự túc?'),
       ('t9','Cách chọn tour 2 ngày 1 đêm'),('t10','Đơn vị xe riêng, tour ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+du+l%E1%BB%8Bch+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>, <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang – Đà Lạt</a>. 📞 Cần liên hệ ngay? Xem <a href="#t10">đơn vị xe riêng, tour kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Tour đón tại Đà Lạt, khách sạn 3 sao, gồm ăn</td><td>Khoảng 2.100.000–2.350.000 đ/người lớn (2 đơn vị), đón ở trung tâm khoảng 8:30 ngày 1, kết thúc khoảng 15:00 ngày 2</td></tr>
<tr><td>Tour ghép đón tại Đà Lạt, khách sạn 1 sao, không gồm ăn</td><td>Khoảng 1.650.000 đ/người (một đơn vị), đón ở bến xe trung tâm hoặc điểm hẹn nội ô</td></tr>
<tr><td>Tour từ Phan Rang – Ninh Chữ</td><td>Khoảng 1.490.000 đ/người lớn cho đoàn từ 25 khách, đón 6:30 ngày 1, về khoảng 18:00 ngày 2</td></tr>
<tr><td>Tour từ TP.HCM</td><td>Thường là 2 ngày 2 đêm (ngủ trên xe đêm), một đơn vị ghi khoảng 2.250.000 đ; hoặc tự đi xe khách rồi mua tour đón tại Đà Lạt</td></tr>
<tr><td>Trẻ em</td><td>Thường miễn phí bé dưới 90 cm–1 m (hoặc dưới 5 tuổi), tính 50–70% giá người lớn với bé lớn hơn – mỗi đơn vị một cách tính</td></tr>
<tr><td>Thường chưa gồm</td><td>VAT, trò chơi trong khu du lịch (máng trượt Datanla, cáp treo, jeep Langbiang), đồ uống, tiền tip</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour du lịch Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá trong bài lấy từ trang của các đơn vị tổ chức tour (ghi ở Nguồn tham khảo), xem tháng 12/2026, chỉ để so sánh. Giá đổi theo mùa, lễ Tết, số khách và hạng khách sạn – hỏi lại khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt 2 ngày 1 đêm 2026</h2>
<p>Năm gói LaDo xem được, chia theo nơi đón:</p>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá người lớn</th><th>Đón ở đâu, khách sạn</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Tour 2N1Đ đón tại Đà Lạt (Hanoi Vip Tours)</td><td>2.350.000 đ</td><td>Điểm hẹn trung tâm Đà Lạt 8:30; khách sạn 3 sao</td><td>Gồm 1 bữa sáng buffet, 3 bữa chính; chưa gồm VAT; giảm 5% nhóm từ 10 người</td></tr>
<tr><td>Tour 2N1Đ đón tại Đà Lạt (New Life Travel)</td><td>2.100.000 đ</td><td>Trung tâm Đà Lạt 8:30; khách sạn 3 sao</td><td>Gồm 3 bữa chính, 1 bữa sáng buffet; chưa gồm VAT</td></tr>
<tr><td>Tour ghép 2N1Đ (Hoa Dalat Travel)</td><td>1.650.000 đ</td><td>Bến xe trung tâm hoặc điểm hẹn nội ô; khách sạn 1 sao</td><td><strong>Không gồm ăn uống</strong>, có thể không có bữa sáng; nâng hạng khách sạn tính thêm; chưa gồm thuế phí</td></tr>
<tr><td>Tour từ Phan Rang – Ninh Chữ (Ninh Chữ Travel Life)</td><td>1.490.000 đ</td><td>Đón 6:30 ở điểm hẹn; khách sạn 3 sao</td><td>Giá cho đoàn từ 25 khách, không áp dụng lễ Tết; chưa gồm VAT</td></tr>
<tr><td>Tour 2N1Đ theo hạng khách sạn (Intour Nha Trang)</td><td>1.280.000 đ (2 sao), 1.450.000 đ (3 sao), 1.790.000 đ (4 sao)</td><td>Đón 6:00 – trang ghi khởi hành từ Sài Gòn, Bình Dương, Đồng Nai; xe 45 chỗ</td><td>Chưa gồm VAT 10%; trang không ghi rõ điểm đón cụ thể – hỏi lại trước khi đặt</td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> gói 1.650.000 đ rẻ hơn vì khách sạn 1 sao và không có bữa ăn; cộng thêm khoảng 3–4 bữa ăn và có thể là phí nâng hạng phòng thì gần bằng gói 3 sao. Hãy so <em>cùng hạng khách sạn, cùng số bữa ăn, cùng có VAT hay chưa</em>.</p>

<h2 id="t3">Tour đón tại Đà Lạt</h2>
<p>Đây là kiểu tour 2 ngày 1 đêm phổ biến nhất: bạn tự đến Đà Lạt (xe khách, máy bay), xe tour đón ở trung tâm hoặc bến xe khoảng 8:30 sáng.</p>
<ul><li><strong>Nên đến trước 8:00 ngày 1</strong> và đặt chuyến về sau 17:00 ngày 2 (một đơn vị khuyên như vậy). Đi xe đêm từ TP.HCM hoặc Nha Trang là vừa.</li>
<li><strong>Kết thúc khoảng 15:00 ngày 2</strong>, xe trả về điểm đón ban đầu – nếu bay về, hỏi đơn vị có đưa ra sân bay Liên Khương không (sân bay cách trung tâm khoảng 30 km, xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">từ sân bay Liên Khương về Đà Lạt</a>).</li>
<li>Đêm ở Đà Lạt thường <strong>tự do</strong>: dạo hồ Xuân Hương, chợ đêm. Một số gói giới thiệu xem cồng chiêng hoặc tàu hỏa buổi tối nhưng tính tiền riêng.</li></ul>

<h2 id="t4">Tour từ Nha Trang, Phan Rang, TP.HCM, Hà Nội</h2>
<ul><li><strong>Từ Phan Rang – Ninh Chữ:</strong> có gói đi về bằng xe trong 2 ngày (đón 6:30, về khoảng 18:00 ngày 2), khoảng 1.490.000 đ/người với đoàn từ 25 khách.</li>
<li><strong>Từ Nha Trang:</strong> đường khoảng 135 km qua đèo Khánh Lê, 3–4 giờ. Có thể mua tour trọn gói ở Nha Trang, hoặc tự đi <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang – Đà Lạt</a> chuyến sớm rồi mua tour đón tại Đà Lạt. Mùa mưa (khoảng tháng 9–12) nên hỏi tình hình đèo.</li>
<li><strong>Từ TP.HCM:</strong> khoảng 300 km, đi xe mất 6–8 giờ, nên 2 ngày 1 đêm đi xe ban ngày gần như hết thời gian trên đường. Các đơn vị thường bán <strong>tour 2 ngày 2 đêm</strong> (đi và về bằng xe đêm; một đơn vị ghi khoảng 2.250.000 đ) – hoặc bạn tự đi <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách giường nằm chuyến đêm</a> rồi mua tour đón tại Đà Lạt. Muốn thong thả hơn, xem <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour 3 ngày 2 đêm</a>.</li>
<li><strong>Từ Hà Nội:</strong> phải bay; giá tour trên trang thường là phần dịch vụ ở Đà Lạt – hỏi rõ đã gồm vé máy bay và xe sân bay chưa.</li></ul>

<h2 id="t5">Lịch trình mẫu 2 ngày 1 đêm</h2>
<p>Tổng hợp từ các gói trên (mỗi đơn vị chọn điểm khác nhau):</p>
<div class="tblwrap"><table><thead><tr><th>Ngày</th><th>Tour đón tại Đà Lạt (phổ biến)</th><th>Hướng khác</th></tr></thead><tbody>
<tr><td>Ngày 1</td><td>8:30 đón; trang trại cún, hầm rượu vang; trưa ăn; chiều đồi Robin – <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>, Thiền viện Trúc Lâm, <a href="../thac-da-lat/index.html">thác Datanla</a>; 17:00 nhận phòng; tối tự do</td><td>Một gói đi <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a> và cánh đồng điện gió buổi sáng, chiều quảng trường Lâm Viên</td></tr>
<tr><td>Ngày 2</td><td>Ăn sáng, trả phòng; một vườn hoa, mua đặc sản, trưa lẩu rau; cà phê ngắm đồi; khoảng 15:00 về điểm đón</td><td>Một gói cho chọn một hướng: Tà Nung, Cầu Đất hoặc <a href="../nui-langbiang-da-lat/index.html">Langbiang</a>; gói khác đi nhà thờ Domaine de Marie, <a href="../lang-hoa-van-thanh-da-lat/index.html">làng hoa Vạn Thành</a>, chợ Đà Lạt</td></tr>
</tbody></table></div>
<p>Hai ngày chỉ đủ cho khoảng 8–10 điểm. Nhiều lịch trình có <strong>khu check-in nhân tạo</strong> và điểm mua đặc sản. Thích thiên nhiên (thác, đồi chè, rừng thông, săn mây) thì hỏi đơn vị có đổi điểm được không, hoặc ghép thêm <a href="../tour-san-may-da-lat/index.html">tour săn mây</a> buổi sáng ngày 2. Nếu lịch trình còn ghi thác Voi, hỏi điểm thay thế – theo báo Văn Hóa (7/2026) khu này đã ngừng hoạt động từ năm 2021 (xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>).</p>

<h2 id="t6">Giá đã gồm gì, chưa gồm gì</h2>
<ul><li><strong>Thường đã gồm:</strong> xe đưa đón và tham quan, 1 đêm khách sạn (2–3 khách/phòng), 1 bữa sáng và 2–3 bữa chính, vé vào cổng các điểm trong lịch, hướng dẫn viên tiếng Việt, nước suối, bảo hiểm du lịch (các gói ghi mức 40–50 triệu đồng/người/vụ).</li>
<li><strong>Thường chưa gồm:</strong> VAT (8–10%), trò chơi trong khu du lịch (máng trượt Datanla, cáp treo, jeep Langbiang, lửa trại), đồ uống, chương trình buổi tối, tiền tip cho hướng dẫn viên và tài xế (không bắt buộc), chi phí cá nhân.</li>
<li><strong>Gói giá rẻ</strong> có thể không gồm bữa ăn nào và khách sạn chỉ 1 sao – đọc kỹ dòng “bao gồm”.</li></ul>

<h2 id="t7">Giá trẻ em và điều kiện hủy</h2>
<ul><li><strong>Trẻ em (ví dụ):</strong> Hanoi Vip Tours miễn phí bé dưới 90 cm, tính 1.175.000 đ bé 90 cm–1,3 m; New Life Travel miễn phí bé dưới 1 m, tính 70% (1.470.000 đ) bé 1–1,3 m; Ninh Chữ Travel Life miễn phí một bé dưới 5 tuổi ngủ chung bố mẹ, bé thứ hai tính 50%, bé 5–10 tuổi 1.040.000 đ, từ 11 tuổi như người lớn; Intour Nha Trang miễn phí bé dưới 5 tuổi, tính 50% bé 5–10 tuổi.</li>
<li><strong>Phụ thu:</strong> phòng đơn, nâng hạng khách sạn, lễ Tết (nhiều giá đăng không áp dụng dịp lễ). Đi Tết xem <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Hủy tour (ví dụ Ninh Chữ Travel Life, đoàn dưới 10 khách):</strong> trước 10–15 ngày không mất phí; trước 7–9 ngày mất 50%; trước 3–6 ngày mất 70%; ngày khởi hành mất 100%. Intour Nha Trang tính theo tiền cọc: sau khi ký mất 20%, trước từ 7 ngày mất 50%, trước 3 ngày mất 70%, ngày khởi hành mất 100%. Các đơn vị khác đăng chính sách ở trang riêng – đọc trước khi chuyển tiền.</li></ul>

<h2 id="t8">2 ngày 1 đêm: đi tour hay tự túc?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Tour 2 ngày 1 đêm</th><th>Tự túc</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Khoảng 1,65–2,35 triệu đồng/người (đón tại Đà Lạt) đã gồm khách sạn, xe, vé, phần lớn bữa ăn (trừ gói giá rẻ)</td><td>Tự cộng: khách sạn, ăn uống, vé từng điểm, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> hoặc taxi</td></tr>
<tr><td>Hợp với</td><td>Người lớn tuổi, gia đình có trẻ nhỏ, người không lái xe, đi lần đầu</td><td>Cặp đôi, nhóm bạn biết đi xe máy, thích thiên nhiên và ở lâu chỗ thích</td></tr>
<tr><td>Nhược điểm</td><td>Lịch cố định; hay ghé điểm check-in nhân tạo, điểm mua hàng</td><td>Phải tự tìm đường, tự đặt phòng mùa cao điểm</td></tr>
</tbody></table></div>
<p>Nhóm 4–7 người: thuê <a href="../thue-xe-o-to-da-lat/index.html">ô tô có tài xế</a> theo ngày và tự chọn điểm thường linh hoạt hơn tour ghép. Đi một ngày rưỡi thì <a href="../tour-da-lat-1-ngay/index.html">tour 1 ngày</a> + nửa ngày tự đi cũng là lựa chọn.</p>

<h2 id="t9">Cách chọn tour 2 ngày 1 đêm</h2>
<ol><li><strong>Hỏi hạng và tên khách sạn</strong>, có ở trung tâm không, có bữa sáng không.</li>
<li><strong>Đếm số bữa ăn, xem đã gồm VAT chưa</strong>.</li>
<li><strong>Giờ đón, nơi đón và giờ kết thúc</strong> – để đặt xe khách, vé máy bay cho khớp.</li>
<li><strong>Tour ghép hay chỉ đi khi đủ đoàn</strong>: giá đoàn 25 khách không áp dụng cho 2 người.</li>
<li><strong>Điểm nào tính thêm tiền</strong> (máng trượt, cáp treo, jeep), điểm nào là khu check-in nhân tạo.</li>
<li><strong>Điều kiện hủy, đổi ngày</strong>, nhất là dịp lễ Tết và mùa mưa.</li>
<li><strong>Xem đánh giá mới nhất</strong> trên Google Maps; không chuyển trước toàn bộ tiền vào tài khoản cá nhân lạ.</li></ol>

<h2 id="t10">Đơn vị xe riêng, tour ở Đà Lạt</h2>
<p>Nếu bạn tự đến Đà Lạt và muốn có xe, người dẫn trong 2 ngày, các đơn vị địa phương dưới đây có trang trên Google Maps với nhiều đánh giá tốt – gọi hỏi lịch trình 2 ngày và giá:</p>
''' + table(TOUR[:3]) + '''
<p>Muốn tìm công ty tour trọn gói ở thành phố của bạn: mở Google Maps gõ “tour Đà Lạt 2 ngày 1 đêm” hoặc “công ty du lịch” kèm tên thành phố, chọn nơi có văn phòng thật, nhiều đánh giá gần đây, và đọc kỹ nhận xét mới nhất.</p>
'''
FAQ = [
 ('Tour Đà Lạt 2 ngày 1 đêm giá bao nhiêu?','Theo trang các đơn vị tổ chức (12/2026): tour đón tại Đà Lạt với khách sạn 3 sao, gồm ăn khoảng 2.100.000–2.350.000 đồng/người; tour ghép khách sạn 1 sao, không gồm ăn khoảng 1.650.000 đồng; tour từ Phan Rang – Ninh Chữ khoảng 1.490.000 đồng cho đoàn từ 25 khách. Phần lớn chưa gồm VAT.'),
 ('Có tour Đà Lạt 2 ngày 1 đêm giá rẻ không?','Gói rẻ nhất LaDo thấy (khoảng 1.280.000–1.650.000 đồng) thường dùng khách sạn 1–2 sao, có gói không gồm bữa ăn, hoặc là giá cho đoàn đông. Cộng thêm tiền ăn, VAT, phụ thu thì chênh lệch với gói 3 sao không còn nhiều – so cùng hạng khách sạn và số bữa.'),
 ('Tour Đà Lạt 2 ngày 1 đêm từ TP.HCM có không?','Từ TP.HCM khoảng 300 km, đi xe 6–8 giờ, nên các đơn vị thường bán tour 2 ngày 2 đêm (đi và về bằng xe đêm, một đơn vị ghi khoảng 2.250.000 đồng). Cách khác: tự đi xe khách giường nằm chuyến đêm rồi mua tour 2 ngày 1 đêm đón tại Đà Lạt.'),
 ('Tour Đà Lạt 2 ngày 1 đêm từ Nha Trang thế nào?','Nha Trang cách Đà Lạt khoảng 135 km qua đèo Khánh Lê, 3–4 giờ xe. Có thể mua tour trọn gói ở Nha Trang hoặc tự đi xe khách chuyến sớm rồi mua tour đón tại Đà Lạt (xe đón khoảng 8:30). Mùa mưa nên hỏi tình hình đèo trước.'),
 ('Tour Đà Lạt 2 ngày 1 đêm đi những đâu?','Lịch phổ biến: ngày 1 trang trại cún, hầm rượu vang, đồi Robin, hồ Tuyền Lâm, Thiền viện Trúc Lâm, thác Datanla; ngày 2 vườn hoa, mua đặc sản, ăn lẩu rau, cà phê ngắm đồi và về khoảng 15:00. Có gói đi đồi chè Cầu Đất, Langbiang hoặc Tà Nung.'),
 ('Trẻ em đi tour Đà Lạt 2 ngày 1 đêm tính giá thế nào?','Mỗi đơn vị một cách: miễn phí bé dưới 90 cm hoặc dưới 1 m (hoặc dưới 5 tuổi); bé 90 cm–1,3 m hoặc 5–10 tuổi tính khoảng 50–70% giá người lớn; từ khoảng 1,3 m hoặc 11 tuổi tính như người lớn.'),
 ('Tour Đà Lạt 2 ngày 1 đêm chưa gồm những gì?','Thường chưa gồm VAT 8–10%, trò chơi trong khu du lịch (máng trượt Datanla, cáp treo, jeep Langbiang), đồ uống, chương trình buổi tối, tiền tip và chi phí cá nhân. Gói giá rẻ có thể không gồm bữa ăn nào.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('tour-da-lat-3-ngay-2-dem','Tour Đà Lạt 3 ngày 2 đêm'),
        ('tour-san-may-da-lat','Tour săn mây Đà Lạt'),('xe-khach-nha-trang-da-lat','Xe khách Nha Trang – Đà Lạt'),('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn – Đà Lạt'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Hanoi Vip Tours – Tour Đà Lạt 2 ngày 1 đêm (giá, trẻ em, lịch trình)','https://hanoiviptours.vn/vi/tours/da-lat-2-days-1-night-tour'),
       ('New Life Travel – Tour du lịch Đà Lạt 2 ngày 1 đêm','https://newlifetravel.vn/tour-du-lich-da-lat-2-ngay-1-dem/'),
       ('Hoa Dalat Travel – Danh sách tour Đà Lạt 2 ngày 1 đêm','https://hoadalattravel.vn/tour-da-lat/danh-sach/tour-da-lat-2-ngay-1-dem/'),
       ('Ninh Chữ Travel Life – Tour du lịch Đà Lạt 2 ngày 1 đêm (giá đoàn, trẻ em, điều kiện hủy)','https://ninhchutravellife.vn/tour-du-lich-da-lat-2-ngay-1-dem/'),
       ('Intour Nha Trang – Đà Lạt 2 ngày 1 đêm (giá theo hạng khách sạn, điều kiện hủy)','https://intournhatrang.com/tour-hang-tuan/tour-du-lich-da-lat-2-ngay-1-dem-153')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Tour đón tại Đà Lạt khoảng 1.650.000–2.350.000 đ/người tùy khách sạn và bữa ăn, tour từ Phan Rang, Nha Trang; từ TP.HCM thường là 2 ngày 2 đêm xe đêm; lịch trình mẫu, trẻ em, hủy tour.',
            link_from=['tour-da-lat-3-ngay-2-dem','tour-da-lat-1-ngay','tour-san-may-da-lat'],
            plan_old='- [ ] tour-da-lat-2-ngay-1-dem – "tour đà lạt 2 ngày 1 đêm"',
            plan_new='- [x] tour-da-lat-2-ngay-1-dem – "tour đà lạt 2 ngày 1 đêm" (phụ: giá rẻ, từ tp hcm, từ nha trang, đi những đâu, trẻ em) (20/12/2026) – giá lấy từ trang 5 đơn vị (12/2026); danh bạ dùng 3 đơn vị TOUR địa phương đã có: vòng Chrome nên tìm “tour Đà Lạt 2 ngày 1 đêm” trên Google Maps và thêm vào danh bạ; trang Intour Nha Trang ghi điểm đón Sài Gòn mâu thuẫn với lịch trình – nên kiểm lại')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-3-ngay-2-dem/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt 2 ngày 1 đêm</a></h3><p>Tour đón tại Đà Lạt khoảng 1,65–2,35 triệu đ/người, tour từ Nha Trang, Phan Rang; giá trẻ em.</p></div>' + tab)
    open(p, 'w').write(s)
    # bài trụ cụm C
    a = '<p>Đi nhiều ngày: so sánh giá, lịch trình ở bài <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>'
    b = '<p>Đi nhiều ngày: so sánh giá, lịch trình ở bài <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a> và <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-da-lat-3-ngay-2-dem/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, f'<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt 2 ngày 1 đêm</a></h3><p>Tour đón tại Đà Lạt khoảng 1.650.000–2.350.000 đ/người tùy khách sạn và bữa ăn; từ Nha Trang, Phan Rang; từ TP.HCM thường 2 ngày 2 đêm.</p></div>\n' + a)
        open(g, 'w').write(s)
print('broken:', check_links())
