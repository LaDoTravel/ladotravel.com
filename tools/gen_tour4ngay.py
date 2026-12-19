import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, TOUR
SLUG = 'tour-da-lat-4-ngay-3-dem'; DATE = '2026-12-20'
H1 = 'Tour Đà Lạt 4 ngày 3 đêm 2026 – giá tour từ TP.HCM, tour đón tại Đà Lạt và sân bay Liên Khương, lịch trình mẫu, giá trẻ em và so với tự túc'
TITLE = 'Tour Đà Lạt 4 ngày 3 đêm 2026: giá, lịch trình, tự túc | LaDo'
DESC = ('Tour Đà Lạt 4 ngày 3 đêm 2026: tour ghép đoàn từ TP.HCM bằng xe khoảng 2.390.000–3.990.000 đ/người tùy hạng khách sạn; tour đón tại Đà Lạt hoặc sân bay Liên Khương khoảng 2.250.000–6.090.000 đ; '
        'lịch trình mẫu, giá trẻ em, giá đã gồm gì, điều kiện hủy và so với tự túc.')
LEDE = ('<strong>Tour Đà Lạt 4 ngày 3 đêm</strong> là độ dài thong thả nhất để đi cả trung tâm, hồ Tuyền Lâm, đồi chè Cầu Đất, Langbiang mà không phải chạy vội. '
        'Giá LaDo xem được trên trang của 6 đơn vị (12/2026) chia hai kiểu: <strong>tour ghép từ TP.HCM đi xe</strong> khoảng <strong>2.390.000–3.990.000 đồng/người</strong> (tùy khách sạn 2–4 sao, giá cho đoàn đông), '
        'và <strong>tour đón tại Đà Lạt hoặc sân bay Liên Khương</strong> khoảng <strong>2.250.000–6.090.000 đồng/người</strong> – chênh nhau vì hạng khách sạn, số bữa ăn, số khách trong đoàn và đã gồm VAT hay chưa. '
        'Bài này so sánh giá, lịch trình mẫu, giá trẻ em, giá đã gồm gì và khi nào nên tự túc.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt 4 ngày 3 đêm 2026'),('t3','Tour từ TP.HCM đi xe'),('t4','Tour đón tại Đà Lạt, sân bay Liên Khương'),
       ('t5','Lịch trình mẫu 4 ngày 3 đêm'),('t6','Giá đã gồm gì, chưa gồm gì'),('t7','Giá trẻ em và điều kiện hủy'),('t8','Tour Đà Lạt 4 ngày 3 đêm hay tự túc?'),
       ('t9','Cách chọn tour 4 ngày 3 đêm'),('t10','Đơn vị xe riêng, tour ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+du+l%E1%BB%8Bch+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>, <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>, <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>. 📞 Cần liên hệ ngay? Xem <a href="#t10">đơn vị xe riêng, tour kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Tour ghép từ TP.HCM đi xe</td><td>Khoảng 2.390.000 đ (2 sao) – 2.990.000 đ (3 sao) – 3.990.000 đ (4 sao)/người, giá cho đoàn 30–45 khách; xuất phát khoảng 4:30 ngày 1, về khoảng 19:00 ngày 4</td></tr>
<tr><td>Tour đón tại Đà Lạt hoặc sân bay Liên Khương</td><td>Khoảng 2.250.000–6.090.000 đ/người tùy khách sạn (3–4 sao), số bữa ăn, số khách; đón buổi sáng hoặc trưa ngày 1, tiễn trưa ngày 4</td></tr>
<tr><td>Trẻ em</td><td>Thường miễn phí bé dưới 5–6 tuổi ngủ chung bố mẹ; bé khoảng 5–10 tuổi tính 50–80%; từ khoảng 10–12 tuổi tính như người lớn</td></tr>
<tr><td>Thường chưa gồm</td><td>VAT (trừ một số gói), vé máy bay, xe jeep Langbiang, máng trượt Datanla, cáp treo, show cồng chiêng, nhiều gói không gồm bữa tối</td></tr>
<tr><td>Phụ thu hay gặp</td><td>Phòng đơn khoảng 800.000–1.500.000 đ; cuối tuần, lễ Tết</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour du lịch Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá trong bài lấy từ trang của các đơn vị tổ chức tour (ghi ở Nguồn tham khảo), xem tháng 12/2026, chỉ để so sánh. Giá đổi theo mùa, lễ Tết, số khách và hạng khách sạn – hỏi lại khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt 4 ngày 3 đêm 2026</h2>
<p>Sáu gói LaDo xem được, chia theo nơi đón:</p>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá người lớn</th><th>Đón ở đâu, khách sạn</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Tour ghép từ TP.HCM (Intour)</td><td>2.390.000–2.590.000 đ (2 sao); 2.890.000–2.990.000 đ (3 sao); 3.790.000–3.990.000 đ (4 sao)</td><td>Điểm hẹn ở TP.HCM 4:30 ngày 1, về 19:00 ngày 4</td><td>Giá cho đoàn 30–45 khách; 7 bữa chính (1 bữa buffet rau) và bữa sáng; chưa gồm VAT</td></tr>
<tr><td>Tour Tết Âm lịch từ TP.HCM (Đại Nam Travel)</td><td>3.090.000 đ (2 sao); 3.990.000 đ (3 sao)</td><td>Điểm hẹn 5:30 ngày 1, về dự kiến 19:00 ngày 4</td><td>Giá dịp Tết năm 2026, để tham khảo mức giá Tết; khởi hành mùng 2–4 Tết; bữa tối ngày 3 tự túc</td></tr>
<tr><td>Tour đón tại Đà Lạt (Hương Tiên Tourist)</td><td>3.990.000 đ (đoàn trên 30 khách) đến 5.490.000 đ (đoàn 4 khách, xe 7 chỗ)</td><td>Điểm hẹn hoặc sân bay Liên Khương; khách sạn 3 sao</td><td>6 bữa chính, 3 bữa sáng buffet; thứ 6–Chủ nhật phụ thu 300.000 đ; chưa gồm VAT 10%</td></tr>
<tr><td>Tour ghép đón tại bến xe Đà Lạt (Nụ Cười Mê Kông)</td><td>4.790.000 đ (3 sao); 6.090.000 đ (4 sao)</td><td>Bến xe liên tỉnh Đà Lạt 8:00–11:00 ngày 1, nhóm từ 4 khách</td><td><strong>Đã gồm VAT</strong>; 3 bữa sáng, 3 bữa trưa, không gồm bữa tối</td></tr>
<tr><td>Tour đón tại Đà Lạt (ilaca)</td><td>3.800.000 đ</td><td>Khách sạn 3–4 sao; trang ghi đón nội thành Đà Lạt nhưng lịch trình ghi đón sân bay Liên Khương 8:00–11:00 – hỏi lại</td><td>3 bữa sáng, 3 bữa trưa, không gồm bữa tối; chưa gồm VAT</td></tr>
<tr><td>Tour đón sân bay Liên Khương (Latour Đà Lạt)</td><td>2.250.000 đ</td><td>Đón trưa ngày 1 ở sân bay, ra sân bay khoảng 11:00 ngày 4; khách sạn gần chợ Đà Lạt (không ghi số sao)</td><td>7 bữa theo chương trình; trang có chỗ còn ghi “3 ngày 2 đêm” – hỏi lại chi tiết trước khi đặt</td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> giá thấp nhất thường là giá cho đoàn 30–45 khách hoặc khách sạn 2 sao; đi 2–4 người, giá thường cao hơn rõ (một đơn vị ghi 5.490.000 đ cho đoàn 4 khách so với 3.990.000 đ cho đoàn trên 30 khách). Hãy so <em>cùng hạng khách sạn, cùng số bữa ăn (có bữa tối không), cùng có VAT hay chưa, cùng số khách</em>.</p>

<h2 id="t3">Tour từ TP.HCM đi xe</h2>
<ul><li><strong>Giờ giấc:</strong> các gói xem được đều xuất phát rất sớm (4:30–5:30) và về TP.HCM khoảng 19:00 ngày 4. Ngày 1 và ngày 4 phần lớn là đường xe (khoảng 300 km mỗi chiều), thường ghé Bảo Lộc ăn trưa và <a href="../thac-pongour/index.html">thác Pongour</a> trên đường.</li>
<li><strong>Thực chất ở Đà Lạt khoảng 2,5 ngày</strong> – tương đương tour 3 ngày 2 đêm đón tại Đà Lạt cộng hai ngày đi xe.</li>
<li><strong>Giá đoàn:</strong> mức 2,39–3,99 triệu đồng là cho đoàn đông; hỏi giá khách lẻ ghép đoàn và ngày khởi hành cố định.</li>
<li>Muốn bớt mệt: tự đi <a href="../xe-khach-sai-gon-da-lat/index.html">xe khách giường nằm chuyến đêm</a>, đến Đà Lạt sáng sớm rồi mua tour đón tại Đà Lạt; hoặc bay đến <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương</a>.</li></ul>

<h2 id="t4">Tour đón tại Đà Lạt, sân bay Liên Khương</h2>
<ul><li>Hợp với khách bay từ Hà Nội, Đà Nẵng hoặc đi xe đêm: xe đón ở bến xe, điểm hẹn trung tâm hoặc sân bay buổi sáng – trưa ngày 1, tiễn trưa ngày 4.</li>
<li><strong>Hầu hết chưa gồm vé máy bay và vé xe</strong>; có đơn vị tính thêm tiền đón tiễn sân bay hoặc bến xe – hỏi rõ. Sân bay cách trung tâm khoảng 30 km.</li>
<li>Đi từ Nha Trang: xem <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang – Đà Lạt</a> chuyến sớm để kịp giờ đón.</li>
<li>Nhiều gói chỉ gồm bữa sáng và bữa trưa – tối tự đi ăn ở trung tâm, xem <a href="../an-gi-o-da-lat/index.html">ăn gì ở Đà Lạt</a>. Có gói tính thêm 900.000–1.100.000 đ/ngày nếu muốn xe đưa đi ăn tối.</li></ul>

<h2 id="t5">Lịch trình mẫu 4 ngày 3 đêm</h2>
<p>Tổng hợp từ các gói trên (mỗi đơn vị chọn điểm khác nhau):</p>
<div class="tblwrap"><table><thead><tr><th>Ngày</th><th>Tour từ TP.HCM đi xe</th><th>Tour đón tại Đà Lạt / sân bay</th></tr></thead><tbody>
<tr><td>Ngày 1</td><td>4:30 xuất phát, trưa ở Bảo Lộc, khoảng 15:30 đến Đà Lạt; <a href="../thac-da-lat/index.html">thác Datanla</a> hoặc Pongour; tối dạo <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>, <a href="../cho-dem-da-lat/index.html">chợ đêm</a></td><td>Đón sáng – trưa; thác Datanla, Thiền viện Trúc Lâm, quảng trường Lâm Viên hoặc <a href="../lang-hoa-van-thanh-da-lat/index.html">làng hoa Vạn Thành</a>; có gói lên <a href="../nui-langbiang-da-lat/index.html">Langbiang</a> ngay chiều đầu</td></tr>
<tr><td>Ngày 2</td><td>Đường hầm đất sét, vườn dâu, nhà thờ Domaine de Marie, chùa Linh Phước, Langbiang (jeep tự túc); tối chợ đêm</td><td>Các khu vườn, trang trại check-in, nhà thờ Domaine de Marie; một gói đi Dinh III, đồi Robin, <a href="../vuon-hoa-thanh-pho-da-lat/index.html">vườn hoa thành phố</a></td></tr>
<tr><td>Ngày 3</td><td>Thiền viện Trúc Lâm, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>, <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo đồi Robin</a>, buffet rau; chiều tự do</td><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a>, <a href="../vuon-cam-tu-cau-trai-mat-da-lat/index.html">vườn cẩm tú cầu</a>, chùa Linh Phước, Crazy House; gói khác đi thác Datanla, Langbiang</td></tr>
<tr><td>Ngày 4</td><td>6:30 trả phòng, thác Pongour, trưa Bảo Lộc, 19:00 về TP.HCM</td><td>Ăn sáng, <a href="../ga-da-lat/index.html">ga Đà Lạt</a> hoặc chợ Đà Lạt, tiễn ra bến xe / sân bay khoảng trưa</td></tr>
</tbody></table></div>
<p>Bốn ngày đủ thời gian cho cả trung tâm lẫn vùng ven, nhưng nhiều lịch trình dành gần một ngày cho <strong>khu check-in nhân tạo</strong> và điểm mua đặc sản. Thích thiên nhiên thì hỏi đổi sang <a href="../san-may-da-lat/index.html">săn mây</a> sáng sớm, <a href="../vuon-quoc-gia-bidoup-nui-ba/index.html">Vườn quốc gia Bidoup – Núi Bà</a> hoặc <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>. Nếu lịch trình còn ghi <strong>thác Voi</strong>, hỏi điểm thay thế – theo báo Văn Hóa (7/2026) khu này đã ngừng hoạt động từ năm 2021 (xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>).</p>

<h2 id="t6">Giá đã gồm gì, chưa gồm gì</h2>
<ul><li><strong>Thường đã gồm:</strong> xe đưa đón và tham quan, 3 đêm khách sạn (2–3 khách/phòng), bữa sáng, các bữa chính ghi trong chương trình, vé vào cổng các điểm trong lịch, hướng dẫn viên tiếng Việt, nước suối, bảo hiểm du lịch (các gói ghi mức 20–40 triệu đồng/người/vụ).</li>
<li><strong>Thường chưa gồm:</strong> VAT 10% (trừ gói ghi đã gồm), vé máy bay, vé xe, xe jeep Langbiang, máng trượt Datanla, cáp treo, show cồng chiêng hoặc ca nhạc buổi tối, đồ uống, tiền tip (không bắt buộc), chi phí cá nhân.</li>
<li><strong>Bữa tối:</strong> nhiều gói đón tại Đà Lạt chỉ có 3 bữa sáng + 3 bữa trưa. Cộng thêm 3 bữa tối khi so với gói có 6–7 bữa chính.</li></ul>

<h2 id="t7">Giá trẻ em và điều kiện hủy</h2>
<ul><li><strong>Trẻ em (ví dụ):</strong> Intour miễn phí bé dưới 5 tuổi, tính 70% bé 5 đến dưới 10 tuổi, từ 10 tuổi như người lớn; Đại Nam Travel miễn phí bé dưới 2 tuổi, 400.000 đ bé 2–4 tuổi, 70% bé 5–9 tuổi; Hương Tiên Tourist không tính bé từ 6 tuổi trở xuống, 80% bé 6–10 tuổi, từ 11 tuổi như người lớn; Nụ Cười Mê Kông miễn phí bé dưới 5 tuổi (không có ghế riêng), 3.590.000 đ (3 sao) bé 5–10 tuổi; Latour Đà Lạt miễn phí bé dưới 5 tuổi hoặc dưới 1 m, tính nửa giá bé 5–8 tuổi.</li>
<li><strong>Phụ thu:</strong> phòng đơn khoảng 800.000–1.500.000 đ (tùy gói, có gói tính theo đêm), cuối tuần, lễ Tết. Đi Tết xem <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Hủy tour (ví dụ):</strong> Intour (khách lẻ ghép đoàn, tính trên tiền cọc) mất 20% sau khi đăng ký, 50% khi hủy trước 7 ngày, 80% trước 3 ngày, 100% ngày khởi hành. Hương Tiên Tourist: hủy trước hơn 10 ngày mất 50%, trước 5–10 ngày mất 75%, trong vòng 5 ngày mất 100%. Một số đơn vị tính theo ngày làm việc (không tính thứ 7, Chủ nhật, lễ) – đọc kỹ trước khi chuyển tiền.</li></ul>

<h2 id="t8">Tour Đà Lạt 4 ngày 3 đêm hay tự túc?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Tour 4 ngày 3 đêm</th><th>Tự túc</th></tr></thead><tbody>
<tr><td>Chi phí</td><td>Khoảng 2,4–4 triệu đồng/người (từ TP.HCM, đoàn đông) hoặc 2,25–6,1 triệu (đón tại Đà Lạt) đã gồm khách sạn, xe, vé, phần lớn bữa ăn</td><td>Tự cộng: xe khách hoặc vé máy bay, khách sạn, ăn uống, vé từng điểm, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> hoặc <a href="../taxi-da-lat/index.html">taxi</a></td></tr>
<tr><td>Hợp với</td><td>Người lớn tuổi, gia đình có trẻ nhỏ, người không lái xe, đi lần đầu</td><td>Cặp đôi, nhóm bạn biết đi xe máy, thích thiên nhiên và ở lâu chỗ thích</td></tr>
<tr><td>Nhược điểm</td><td>Lịch cố định, dậy sớm; hay ghé khu check-in nhân tạo, điểm mua hàng; tour từ TP.HCM mất gần 2 ngày trên xe</td><td>Phải tự tìm đường, tự đặt phòng mùa cao điểm, tự lo đường đèo</td></tr>
</tbody></table></div>
<p>Ở 4 ngày, tự túc rất dễ: xem <a href="../lich-trinh-da-lat/index.html">các lịch trình Đà Lạt</a> và <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình 3 ngày 2 đêm</a> rồi thêm một ngày ngoại thành. Nhóm 4–7 người có thể thuê <a href="../thue-xe-o-to-da-lat/index.html">ô tô có tài xế</a> theo ngày và tự chọn điểm; muốn có hướng dẫn một buổi thì ghép <a href="../tour-da-lat-1-ngay/index.html">tour 1 ngày</a> hoặc <a href="../tour-san-may-da-lat/index.html">tour săn mây</a>.</p>

<h2 id="t9">Cách chọn tour 4 ngày 3 đêm</h2>
<ol><li><strong>Hỏi hạng và tên khách sạn</strong>, có ở trung tâm không, có bữa sáng không.</li>
<li><strong>Đếm số bữa chính</strong> (có bữa tối không), xem đã gồm VAT chưa.</li>
<li><strong>Giá cho bao nhiêu khách</strong>: giá đoàn 30–45 khách không áp dụng cho nhóm 2–4 người.</li>
<li><strong>Giờ đón, nơi đón và giờ kết thúc</strong> – để đặt xe khách, vé máy bay cho khớp; có tính thêm tiền đón sân bay không.</li>
<li><strong>Điểm nào tính thêm tiền</strong> (jeep, máng trượt, cáp treo, show), điểm nào là khu check-in nhân tạo.</li>
<li><strong>Điều kiện hủy, đổi ngày</strong>, nhất là dịp lễ Tết và mùa mưa.</li>
<li><strong>Xem đánh giá mới nhất</strong> trên Google Maps; không chuyển trước toàn bộ tiền vào tài khoản cá nhân lạ.</li></ol>

<h2 id="t10">Đơn vị xe riêng, tour ở Đà Lạt</h2>
<p>Nếu bạn tự đến Đà Lạt và muốn có xe, người dẫn trong vài ngày, các đơn vị địa phương dưới đây có trang trên Google Maps với nhiều đánh giá tốt – gọi hỏi lịch trình 4 ngày và giá:</p>
''' + table(TOUR[:3]) + '''
<p>Muốn tìm công ty tour trọn gói ở thành phố của bạn: mở Google Maps gõ “tour Đà Lạt 4 ngày 3 đêm” hoặc “công ty du lịch” kèm tên thành phố, chọn nơi có văn phòng thật, nhiều đánh giá gần đây, và đọc kỹ nhận xét mới nhất.</p>
'''
FAQ = [
 ('Tour Đà Lạt 4 ngày 3 đêm giá bao nhiêu?','Theo trang các đơn vị tổ chức (12/2026): tour ghép từ TP.HCM đi xe khoảng 2.390.000–3.990.000 đồng/người tùy khách sạn 2–4 sao (giá cho đoàn 30–45 khách); tour đón tại Đà Lạt hoặc sân bay Liên Khương khoảng 2.250.000–6.090.000 đồng/người tùy khách sạn, số bữa ăn và số khách. Phần lớn chưa gồm VAT.'),
 ('Tour Đà Lạt 4 ngày 3 đêm từ TP.HCM đi thế nào?','Các gói đi xe thường xuất phát 4:30–5:30 sáng ngày 1 từ điểm hẹn ở TP.HCM, đến Đà Lạt khoảng chiều, về TP.HCM khoảng 19:00 ngày 4, thường ghé Bảo Lộc và thác Pongour. Thời gian thực ở Đà Lạt khoảng 2,5 ngày.'),
 ('Tour Đà Lạt 4 ngày 3 đêm từ Hà Nội có gồm vé máy bay không?','Các gói đón tại sân bay Liên Khương LaDo xem được đều chưa gồm vé máy bay; giá trên trang là phần dịch vụ ở Đà Lạt. Hỏi rõ có tính thêm tiền đón tiễn sân bay không.'),
 ('Tour Đà Lạt 4 ngày 3 đêm đi những đâu?','Thường gồm thác Datanla, Thiền viện Trúc Lâm và hồ Tuyền Lâm, cáp treo đồi Robin, quảng trường Lâm Viên, nhà thờ Domaine de Marie, chùa Linh Phước, đồi chè Cầu Đất, Langbiang, chợ đêm; tour từ TP.HCM ghé thác Pongour. Nhiều gói có thêm khu check-in và điểm mua đặc sản.'),
 ('Trẻ em đi tour Đà Lạt 4 ngày 3 đêm tính giá thế nào?','Mỗi đơn vị một cách: thường miễn phí bé dưới 5–6 tuổi ngủ chung bố mẹ; bé khoảng 5–10 tuổi tính 50–80% giá người lớn; từ khoảng 10–12 tuổi tính như người lớn.'),
 ('Tour Đà Lạt 4 ngày 3 đêm chưa gồm những gì?','Thường chưa gồm VAT 10%, vé máy bay hoặc vé xe, xe jeep Langbiang, máng trượt Datanla, cáp treo, show cồng chiêng, đồ uống, tiền tip và chi phí cá nhân. Nhiều gói đón tại Đà Lạt không gồm bữa tối.'),
 ('Đi Đà Lạt 4 ngày 3 đêm nên đi tour hay tự túc?','Tour hợp người lớn tuổi, gia đình có trẻ nhỏ, người không lái xe. Cặp đôi, nhóm bạn biết đi xe máy thì tự túc linh hoạt hơn và có thời gian cho thiên nhiên; nhóm 4–7 người có thể thuê ô tô có tài xế theo ngày.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('tour-da-lat-3-ngay-2-dem','Tour Đà Lạt 3 ngày 2 đêm'),('tour-da-lat-2-ngay-1-dem','Tour Đà Lạt 2 ngày 1 đêm'),
        ('lich-trinh-da-lat','Lịch trình Đà Lạt tự túc'),('xe-khach-sai-gon-da-lat','Xe khách Sài Gòn – Đà Lạt'),('san-bay-lien-khuong-ve-da-lat','Từ sân bay Liên Khương về Đà Lạt'),
        ('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Intour – Tour du lịch Đà Lạt 4 ngày 3 đêm (giá theo hạng khách sạn, trẻ em, điều kiện hủy)','https://intour.vn/tour-khuyen-mai/tour-du-lich-da-lat-4-ngay-3-dem-150'),
       ('Đại Nam Travel – Đà Lạt 4 ngày 3 đêm Tết Âm lịch 2026 từ TP.HCM','https://dainamtravel.com/da-lat-4-ngay-3-dem-tour-da-lat-tet-am-lich-2026-khoi-hanh-tu-tp-ho-chi-minh'),
       ('Hương Tiên Tourist – Tour Đà Lạt 4 ngày 3 đêm (giá theo số khách, điều kiện hủy)','https://huongtientourist.com/tour-da-lat-2024-4-ngay-3-dem-moi-nhat-ct-1/'),
       ('Nụ Cười Mê Kông – Tour Đà Lạt 4 ngày 3 đêm trọn gói','https://nucuoimekong.com/tour/tour-da-lat-4-ngay-3-dem'),
       ('ilaca – Tour ghép Đà Lạt 4 ngày 3 đêm','https://ilaca.vn/san-pham/tour-ghep-ghep-da-lat-4-ngay-3-dem/'),
       ('Latour Đà Lạt – Tour du lịch Đà Lạt 4 ngày 3 đêm','https://latourdalat.com/tour/tour-du-lich-da-lat-4-ngay-3-dem-339.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Tour ghép từ TP.HCM đi xe khoảng 2,39–3,99 triệu đ/người, tour đón tại Đà Lạt hoặc sân bay Liên Khương khoảng 2,25–6,09 triệu; lịch trình mẫu, trẻ em, hủy tour, so với tự túc.',
            link_from=['tour-da-lat-3-ngay-2-dem','tour-da-lat-2-ngay-1-dem','tour-da-lat-1-ngay'],
            plan_old='- [ ] tour-da-lat-4-ngay-3-dem – "tour đà lạt 4 ngày 3 đêm" (+ tự túc)',
            plan_new='- [x] tour-da-lat-4-ngay-3-dem – "tour đà lạt 4 ngày 3 đêm" (phụ: giá, từ tp hcm, từ hà nội, đi những đâu, trẻ em, chưa gồm gì, tour hay tự túc) (20/12/2026) – giá lấy từ trang 6 đơn vị (12/2026; trang vietnambooking chặn đọc tự động); danh bạ dùng 3 đơn vị TOUR địa phương đã có: vòng Chrome nên tìm “tour Đà Lạt 4 ngày 3 đêm” trên Google Maps và thêm vào danh bạ; trang ilaca và Latour Đà Lạt có chỗ ghi mâu thuẫn (điểm đón, “3 ngày 2 đêm”) – nên kiểm lại')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-3-ngay-2-dem/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3><p>Tour từ TP.HCM khoảng 2,39–3,99 triệu đ/người, tour đón tại Đà Lạt, tour bay; so với tự túc.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt 4 ngày 3 đêm</a></h3><p>Tour ghép từ TP.HCM khoảng 2,39–3,99 triệu đ/người, tour đón tại Đà Lạt, sân bay; so với tự túc.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm C
    a = 'và <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>'
    b = ', <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a> và <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour Đà Lạt 4 ngày 3 đêm</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-da-lat-3-ngay-2-dem/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3><p>Tour ghép từ TP.HCM khoảng 2.390.000–3.990.000 đ/người, tour đón tại Đà Lạt, tour bay chưa gồm vé máy bay; so với tự túc.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt 4 ngày 3 đêm</a></h3><p>Tour ghép từ TP.HCM đi xe khoảng 2.390.000–3.990.000 đ/người tùy khách sạn; tour đón tại Đà Lạt hoặc sân bay khoảng 2.250.000–6.090.000 đ; lịch trình mẫu, trẻ em.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
