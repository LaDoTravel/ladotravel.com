import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_MAY, XE_DAP, O_TO, TOUR, THUE_DO, MAY_ANH
SLUG = 'tour-da-lat-1-ngay'; DATE = '2026-12-12'
H1 = 'Tour Đà Lạt 1 ngày 2026 – city tour, tour ngoại thành, săn mây: giá, lịch trình và cách chọn tour'
TITLE = 'Tour Đà Lạt 1 ngày 2026: city tour, săn mây, giá, cách chọn | LaDo'
DESC = ('Tour Đà Lạt 1 ngày 2026: city tour ghép khoảng 890.000 đ/người (gồm xe, HDV, ăn trưa, vé), tour riêng bằng xe 7 chỗ khoảng 1,2 triệu/xe. '
        'Các loại tour, lịch trình mẫu, giá trẻ em, điều kiện hủy và những điểm cần kiểm tra trước khi đặt.')
LEDE = ('Không muốn tự lên lịch hay chạy xe đèo, một <strong>tour Đà Lạt 1 ngày</strong> là cách nhẹ nhàng nhất: xe đón tận khách sạn, có hướng dẫn viên, '
        'đi 5–7 điểm trong ngày. City tour ghép thường khoảng <strong>890.000 đồng/người</strong> đã gồm xe, bữa trưa và vé vào cổng; '
        'thuê xe riêng có tài xế đi theo ý mình khoảng <strong>1,2 triệu đồng/xe 7 chỗ</strong>. Bài này giúp bạn chọn đúng loại tour và tránh những bẫy hay gặp.')
TOC = [('t1','Các loại tour Đà Lạt 1 ngày'),('t2','City tour ghép: giá và lịch trình mẫu'),('t3','Tour riêng bằng xe có tài xế'),
       ('t4','Tour ngoại thành, thác và săn mây'),('t5','Giá trẻ em, điều kiện hủy'),('t6','6 điều cần kiểm tra trước khi đặt'),
       ('t7','Đi tour hay tự đi?'),('t8','Đơn vị tour, xe riêng ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Các loại tour Đà Lạt 1 ngày</h2><p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. 📞 Cần liên hệ ngay? Xem <a href="#t8">danh sách đơn vị tour, xe riêng ở Đà Lạt kèm số điện thoại</a>.</p>
<div class="tblwrap"><table><thead><tr><th>Loại tour</th><th>Đặc điểm</th><th>Hợp với</th></tr></thead><tbody>
<tr><td>City tour ghép</td><td>Đi chung đoàn, xe 16–45 chỗ, lịch cố định, giá rẻ nhất tính theo người</td><td>Đi 1–3 người, lần đầu đến Đà Lạt</td></tr>
<tr><td>Tour riêng (xe + tài xế)</td><td>Chọn điểm và giờ theo ý mình, có hoặc không có hướng dẫn viên</td><td>Gia đình, nhóm 4–7 người, có người lớn tuổi, trẻ nhỏ</td></tr>
<tr><td>Tour ngoại thành, thác</td><td>Thác Pongour, Datanla, làng hoa, đồi chè, chùa Linh Ẩn…</td><td>Người thích thiên nhiên, đã xem trung tâm</td></tr>
<tr><td>Tour săn mây</td><td>Xuất phát rất sớm (khoảng 4–5 giờ sáng), có đoạn đi xe jeep</td><td>Người dậy sớm được, đi mùa khô</td></tr>
<tr><td>Tour mạo hiểm</td><td>Vượt thác (canyoning), trekking, chèo kayak hồ Tuyền Lâm</td><td>Người trẻ, thích vận động</td></tr>
</tbody></table></div>
<p class="note">Giá trong bài lấy từ các trang bán tour và cho thuê xe cập nhật năm 2026, chỉ để tham khảo. Giá thay đổi theo mùa, số khách và dịp lễ, Tết.</p>

<h2 id="t2">City tour ghép: giá và lịch trình mẫu</h2>
<p>Ví dụ một city tour ghép đang bán năm 2026 có giá <strong>890.000 đồng/người lớn</strong>, đã gồm: xe du lịch, hướng dẫn viên, bữa trưa (tiêu chuẩn từ khoảng 140.000 đồng/suất), vé vào cổng lần đầu các điểm trong chương trình, bảo hiểm du lịch và nước uống. <strong>Chưa gồm</strong>: 8% VAT, máng trượt và đi bộ xuống thác Datanla, chi phí cá nhân, điểm ngoài chương trình.</p>
<p><strong>Lịch trình mẫu:</strong></p>
<ul><li><strong>Sáng:</strong> <a href="../dinh-bao-dai-da-lat/index.html">Dinh Bảo Đại</a> – Thiền viện Trúc Lâm – <a href="../thac-da-lat/index.html">thác Datanla</a>.</li>
<li><strong>Trưa:</strong> ăn tại nhà hàng.</li>
<li><strong>Chiều:</strong> một khu check-in, <a href="../vuon-hoa-thanh-pho-da-lat/index.html">vườn hoa thành phố</a> hoặc <a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a> (có tour tính thêm phí), vườn cẩm tú cầu, Đồi Mộng Mơ.</li></ul>
<p>City tour ghép thường đón tại khách sạn trong trung tâm; khách nên có mặt ở điểm đón sớm 15 phút. Thứ tự các điểm có thể đổi tùy ngày.</p>

<h2 id="t3">Tour riêng bằng xe có tài xế</h2>
<p>Nếu đi 4 người trở lên, thuê riêng một xe có tài xế nhiều khi <strong>không đắt hơn</strong> mua tour ghép, lại chủ động hơn. Giá tham khảo năm 2026 (chưa gồm VAT):</p>
<ul><li>Xe 7 chỗ city tour trọn ngày: khoảng <strong>1.200.000 đồng</strong>.</li>
<li>Xe 16 chỗ: khoảng <strong>1.300.000–1.800.000 đồng</strong>.</li>
<li>Quá giờ (sau khoảng 17 giờ): khoảng 100.000 đồng/giờ với xe nhỏ.</li></ul>
<p>Giá xe riêng thường <em>chưa gồm</em> vé tham quan và ăn uống. Tự chọn điểm theo sở thích: thiên nhiên (hồ, đồi, thác), cà phê view đẹp, hay chỗ cho trẻ con. Xem thêm bảng giá và phụ phí trong bài <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>.</p>

<h2 id="t4">Tour ngoại thành, thác và săn mây</h2>
<ul><li><strong>Tour thác:</strong> thường ghép <a href="../thac-da-lat/index.html">Datanla, Prenn, Pongour</a> với làng hoa, đồi chè, chùa Linh Ẩn, trại nuôi dế, cà phê chồn.</li>
<li><strong>Tour săn mây:</strong> xuất phát lúc trời còn tối, đến đồi săn mây, thường có đoạn đi xe jeep; đẹp nhất mùa khô (khoảng tháng 11–4). Đọc trước <a href="../san-may-da-lat/index.html">kinh nghiệm săn mây Đà Lạt</a>. Giá, lịch trình và cách chọn tour: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>.</li>
<li><strong>Tour Langbiang:</strong> nhiều tour <em>không gồm</em> vé xe jeep lên đỉnh Radar (một tour ghi khoảng 120.000 đồng/khách) – hỏi trước. Xem <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a>.</li></ul>
<p><strong>⚠️ Cẩn thận với tour có thác Voi:</strong> nhiều trang bán tour (kể cả trang quốc tế) vẫn ghi “Elephant Waterfall / thác Voi” trong lịch trình, nhưng theo báo Văn Hóa (7/2026) khu danh thắng này <strong>đã ngừng hoạt động từ năm 2021</strong>. Hỏi rõ đơn vị tour sẽ thay bằng điểm nào trước khi trả tiền.</p>

<h2 id="t5">Giá trẻ em, điều kiện hủy</h2>
<p>Ví dụ quy định của một city tour ghép năm 2026:</p>
<ul><li>Dưới 4 tuổi (hoặc dưới 1 m): miễn phí, bố mẹ tự trả các khoản tính phí riêng; mỗi người lớn kèm một bé miễn phí.</li>
<li>Từ 4–9 tuổi (1 m đến dưới 1,3 m): <strong>75% giá người lớn</strong>, gồm suất ăn, chỗ ngồi và vé.</li>
<li>Từ 10 tuổi (hoặc từ 1,3 m): giá người lớn.</li>
<li><strong>Hủy tour:</strong> mất phí từ 30% đến 100% tùy thời điểm hủy; dịp Tết và lễ thường <strong>không hoàn, không hủy, không đổi</strong>.</li></ul>
<p>Mỗi đơn vị có quy định khác nhau – đọc kỹ điều kiện hủy, nhất là khi đi dịp Tết.</p>

<h2 id="t6">6 điều cần kiểm tra trước khi đặt</h2>
<ol><li><strong>Giá đã gồm gì:</strong> vé tham quan, ăn trưa, VAT, xe jeep, máng trượt?</li>
<li><strong>Điểm đến còn mở cửa không</strong> (ví dụ thác Voi đã đóng) và có phải khu check-in nhân tạo không.</li>
<li><strong>Số khách mỗi đoàn, loại xe</strong>: xe 45 chỗ đi chậm, chờ nhau lâu hơn xe 16 chỗ.</li>
<li><strong>Giờ đón, trả</strong> và đón ở đâu nếu khách sạn xa trung tâm.</li>
<li><strong>Điều kiện hủy, đổi ngày</strong>, nhất là khi trời mưa.</li>
<li><strong>Đánh giá gần đây</strong> của đơn vị tổ chức (Google Maps, trang đặt tour).</li></ol>

<h2 id="t7">Đi tour hay tự đi?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Đi tour</th><th>Tự đi (xe máy/ô tô)</th></tr></thead><tbody>
<tr><td>Ưu điểm</td><td>Không lo đường, có người dẫn, đi được nhiều điểm trong ngày</td><td>Tự do giờ giấc, ở lâu chỗ mình thích, rẻ hơn khi đi ít người</td></tr>
<tr><td>Nhược điểm</td><td>Lịch cố định, hay ghé điểm bán hàng, khu check-in</td><td>Phải tự lên lịch, chạy dốc, đèo, sương mù</td></tr>
<tr><td>Nên chọn khi</td><td>Đi ngắn ngày, có người lớn tuổi, không có bằng lái</td><td>Có bằng lái, thích thiên nhiên, đi 2–3 ngày trở lên</td></tr>
</tbody></table></div>
<p>Đi nhiều ngày: so sánh giá, lịch trình ở bài <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a> , <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a> và <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour Đà Lạt 4 ngày 3 đêm</a>.</p>
<p>Thích vận động: <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt – canyoning vượt thác Datanla, trekking, chèo SUP, kayak</a>.</p>
<p>Mê ăn uống: <a href="../food-tour-da-lat/index.html">food tour Đà Lạt – tour ẩm thực đêm đi bộ, đi xe máy, tự đi ăn 1 ngày</a>.</p>
<p>Chỉ có một buổi: <a href="../tour-da-lat-nua-ngay/index.html">tour Đà Lạt nửa ngày – tour sáng, chiều, tour đêm, xe riêng 4 tiếng</a>.</p>
<p>Đang ở Nha Trang: <a href="../tour-da-lat-tu-nha-trang/index.html">tour Đà Lạt từ Nha Trang – tour 1 ngày, 2 ngày 1 đêm, 3 ngày 2 đêm, giờ đón, giá trẻ em</a>.</p>
<p>Đi từ Sài Gòn: <a href="../tour-da-lat-tu-tphcm/index.html">tour Đà Lạt từ TP.HCM – 3 ngày 2 đêm, 3 ngày 3 đêm xe giường nằm, 4 ngày 3 đêm, tour bay, điểm đón</a>.</p>
<p>Muốn tự đi, xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a> và <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình 3 ngày 2 đêm</a>.</p>
<h2 id="t8">Đơn vị tour, xe riêng ở Đà Lạt</h2>
''' + '<p>Ngoài các trang đặt tour trực tuyến, bạn có thể liên hệ trực tiếp các đơn vị địa phương dưới đây để hỏi lịch trình và giá.</p>' + table(TOUR) + '''
'''
FAQ = [
 ('Tour Đà Lạt 1 ngày giá bao nhiêu?','Ví dụ một city tour ghép năm 2026 có giá 890.000 đồng/người lớn, gồm xe, hướng dẫn viên, ăn trưa, vé vào cổng lần đầu các điểm, bảo hiểm và nước uống, chưa gồm 8% VAT. Thuê riêng xe 7 chỗ có tài xế đi city tour trọn ngày khoảng 1,2 triệu đồng/xe (chưa gồm vé, ăn uống, VAT).'),
 ('City tour Đà Lạt đi những đâu?','Lịch trình mẫu: sáng Dinh Bảo Đại, Thiền viện Trúc Lâm, thác Datanla; trưa ăn nhà hàng; chiều một khu check-in, vườn hoa thành phố hoặc Thung lũng Tình Yêu, vườn cẩm tú cầu, Đồi Mộng Mơ. Thứ tự có thể đổi tùy ngày.'),
 ('Trẻ em đi tour Đà Lạt tính giá thế nào?','Ví dụ một tour năm 2026: dưới 4 tuổi (dưới 1 m) miễn phí; 4–9 tuổi (1 m đến dưới 1,3 m) tính 75% giá người lớn; từ 10 tuổi hoặc cao từ 1,3 m tính giá người lớn. Mỗi đơn vị có quy định riêng.'),
 ('Tour Đà Lạt có thác Voi còn đi được không?','Theo báo Văn Hóa (7/2026), khu danh thắng thác Voi đã ngừng hoạt động từ năm 2021, nhưng nhiều trang bán tour vẫn ghi trong lịch trình. Hãy hỏi đơn vị tour sẽ thay bằng điểm nào trước khi đặt.'),
 ('Nên đi tour ghép hay thuê xe riêng ở Đà Lạt?','Đi 1–3 người thì tour ghép rẻ hơn. Từ 4 người trở lên, thuê riêng xe 7 chỗ có tài xế (khoảng 1,2 triệu đồng/ngày) thường không đắt hơn nhiều mà chủ động giờ giấc và điểm đến.'),
]
READ = [('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('san-may-da-lat','Săn mây Đà Lạt'),
        ('da-lat-co-gi-choi','Đà Lạt có gì chơi?'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm')]
SRC = [('Vietnam Booking – Tour City Đà Lạt 1 ngày (giá, bao gồm, điều kiện hủy)','https://www.vietnambooking.com/du-lich/tour-city-da-lat-1-ngay.html'),
       ('Vietnam Booking – Tour Đà Lạt 1 ngày (giá trẻ em)','https://www.vietnambooking.com/du-lich/tour-da-lat-1-ngay.html'),
       ('Vietnam Booking – Tour Langbiang 1 ngày (vé xe jeep chưa gồm)','https://www.vietnambooking.com/du-lich/tour-langbiang-1-ngay.html'),
       ('LocalVietnam – Thuê xe có tài xế Đà Lạt (5/2026)','https://localvietnam.com/?p=129087'),
       ('Klook – Tour trong ngày ở Đà Lạt','https://www.klook.com/en-AU/destination/c207-da-lat/1002-day-trips/'),
       ('Báo Văn Hóa – Dừng bán vé tham quan trái phép tại thác Voi (7/2026)','https://baovanhoa.vn/du-lich/lam-dong-yeu-cau-dung-ban-ve-tham-quan-trai-phep-tai-thac-voi-247939.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv: publish(SLUG, DATE, H1, 'City tour ghép, tour riêng bằng xe có tài xế, tour thác và săn mây: giá 2026, lịch trình mẫu, giá trẻ em, điều kiện hủy và 6 điều cần kiểm tra.',
        link_from=['da-lat-co-gi-choi','lich-trinh-da-lat-3-ngay-2-dem','thac-da-lat'])
