import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_DIEN
SLUG = 'thue-xe-dien-da-lat'; DATE = '2026-12-13'
H1 = 'Thuê xe điện Đà Lạt 2026 – thuê ô tô điện VinFast VF3, VF5, VF8 tự lái: giá, trạm sạc, xe máy điện'
TITLE = 'Thuê xe điện Đà Lạt 2026: ô tô điện VF3 tự lái, giá, trạm sạc | LaDo'
DESC = ('Thuê ô tô điện Đà Lạt 2026: VinFast VF3 khoảng 500.000–650.000 đ/ngày, VF5 khoảng 800.000–950.000 đ, VF8 khoảng 1,2–1,6 triệu; '
        'pin đi được bao xa khi leo dốc, trạm sạc nhanh ở Dinh 3, Nam Hồ, Trần Đại Nghĩa, giá sạc, thủ tục, cọc và xe máy điện.')
LEDE = ('<strong>Thuê ô tô điện Đà Lạt</strong> đang là lựa chọn được nhiều nhóm 2–4 người hỏi: xe êm, không mùi xăng, dễ đỗ ở phố dốc chật. '
        'Mẫu phổ biến nhất là <strong>VinFast VF3</strong>, giá tham khảo khoảng <strong>500.000–650.000 đồng/ngày</strong>; xe rộng hơn như VF5, VF8, VF9 giá cao hơn. '
        'Bài này giúp bạn chọn mẫu xe, tính quãng đường với dốc đèo Đà Lạt, biết sạc ở đâu, thủ tục, tiền cọc – và nên làm gì nếu muốn thuê xe máy điện.')
TOC = [('t1','Giá thuê ô tô điện Đà Lạt theo mẫu xe'),('t2','Chọn VF3 hay xe lớn hơn?'),('t3','Pin đi được bao xa ở Đà Lạt?'),('t4','Trạm sạc ô tô điện ở Đà Lạt'),
       ('t5','Thủ tục, cọc và hợp đồng'),('t6','Thuê xe máy điện ở Đà Lạt'),('t7','Taxi điện – khi không muốn tự lái'),('t8','Nơi thuê xe điện ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Muốn xe xăng? Xem <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái (giá từng dòng xe)</a>, <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a> hoặc <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a>. 📞 Cần liên hệ ngay? Xem <a href="#t8">nơi thuê xe điện</a>.</p>
<h2 id="t1">Giá thuê ô tô điện Đà Lạt theo mẫu xe</h2>
<div class="tblwrap"><table><thead><tr><th>Mẫu xe</th><th>Số chỗ</th><th>Giá/ngày (tham khảo)</th></tr></thead><tbody>
<tr><td>VinFast VF3</td><td>4 chỗ (2 cửa)</td><td>Khoảng 500.000–650.000 đồng</td></tr>
<tr><td>VinFast VF5</td><td>5 chỗ</td><td>Khoảng 800.000–950.000 đồng</td></tr>
<tr><td>VinFast VF6, VF7</td><td>5 chỗ</td><td>Khoảng 1.100.000–1.300.000 đồng</td></tr>
<tr><td>VinFast VF8</td><td>5 chỗ</td><td>Khoảng 1.200.000–1.600.000 đồng</td></tr>
<tr><td>VinFast VF9</td><td>7 chỗ</td><td>Khoảng 1.800.000–2.500.000 đồng</td></tr>
</tbody></table></div>
<p class="note">Tổng hợp từ bảng giá công khai của một số nơi cho thuê ở Đà Lạt: LamDongTours (cập nhật 4/2026), Sigo.vn (6/2025) và trang thuevf3dalat.com (xem 12/2026). Giá cuối tuần, lễ, Tết thường cao hơn ngày thường; thuê nhiều ngày có nơi giảm khoảng 10%. Hãy hỏi giá trọn gói trước khi chốt.</p>
<p>Ba điều cần hỏi rõ: <em>giá đã gồm phí sạc chưa</em> (có nơi ghi “miễn phí sạc”, có nơi yêu cầu trả xe với mức pin như lúc nhận), <em>giới hạn bao nhiêu km mỗi ngày</em> (có nơi ghi khoảng 250–300 km/ngày) và <em>giá đi tỉnh có khác giá nội thành không</em>.</p>

<h2 id="t2">Chọn VF3 hay xe lớn hơn?</h2>
<ul><li><strong>VF3</strong> nhỏ gọn, dễ quay đầu ở hẻm dốc, dễ tìm chỗ đỗ quanh <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a> và <a href="../cho-dem-da-lat/index.html">chợ Đà Lạt</a> – hợp cặp đôi, nhóm 2–3 người đi trong phố và các điểm gần. Xe chỉ có 2 cửa, hàng ghế sau và cốp nhỏ: 4 người lớn kèm vali sẽ chật.</li>
<li><strong>VF5, VF6, VF7</strong> 5 chỗ, 4 cửa, pin lớn hơn VF3 – hợp gia đình nhỏ, đi thêm <a href="../doi-che-cau-dat/index.html">Cầu Đất</a>, <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a> trong ngày.</li>
<li><strong>VF8, VF9</strong> rộng, đi xa thoải mái hơn – hợp nhóm đông, chở người lớn tuổi hoặc đi tiếp ra ngoài Đà Lạt.</li></ul>

<h2 id="t3">Pin đi được bao xa ở Đà Lạt?</h2>
<p>Đường Đà Lạt lên dốc xuống đèo liên tục nên pin hao nhanh hơn đường bằng. Một nơi cho thuê ở Đà Lạt ghi VF3 sạc đầy đi thực tế khoảng <strong>160–180 km</strong> khi leo dốc, bật điều hòa, và leo dốc làm pin sụt nhanh hơn đường bằng khoảng 30%; cũng nguồn này ghi VF5 khoảng 260 km, VF8 khoảng 360 km, VF9 khoảng 400 km mỗi lần sạc (con số tham khảo, thực tế tùy cách lái).</p>
<ul><li>Đi trong phố và các điểm gần như <a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>, <a href="../thac-da-lat/index.html">thác Datanla</a>: VF3 thường đủ cả ngày.</li>
<li>Trước khi lên <a href="../nui-langbiang-da-lat/index.html">Langbiang</a> hay đi <a href="../san-may-da-lat/index.html">săn mây</a> Cầu Đất lúc sáng sớm, hãy sạc đầy từ tối hôm trước – đừng xuất phát khi pin dưới khoảng 20%.</li>
<li>Xuống đèo Prenn, Mimosa, Tà Nung: để chế độ phanh tái tạo năng lượng ở mức cao – vừa đỡ phanh, vừa nạp lại một ít pin.</li>
<li>Đi Nha Trang, Mũi Né: nên thuê xe pin lớn (VF5 trở lên), xem trước trạm sạc dọc đường trên ứng dụng và hỏi nơi cho thuê có cho đi tỉnh không.</li></ul>

<h2 id="t4">Trạm sạc ô tô điện ở Đà Lạt</h2>
<p>Đà Lạt có nhiều trạm sạc nhanh VinFast (V-Green) mở 24/7. Một số trạm công cộng dễ tìm, được nhiều trang du lịch địa phương liệt kê:</p>
<ul><li><strong>Bãi đỗ xe Dinh 3 Bảo Đại</strong> – số 01 Triệu Việt Vương (gần <a href="../dinh-bao-dai-da-lat/index.html">Dinh Bảo Đại</a>).</li>
<li><strong>Bãi đỗ xe Đà Lạt 79</strong> – số 234 Trần Đại Nghĩa (trên đường đi hồ Tuyền Lâm).</li>
<li><strong>Bãi đỗ xe Nam Hồ</strong> – số 03 Nam Hồ.</li>
<li><strong>Cửa hàng xăng dầu số 27 – V&amp;R</strong> – Quốc lộ 20, hướng Cầu Đất (Xuân Trường).</li></ul>
<p>Ngoài ra còn nhiều điểm sạc nhỏ trong phố. Số cổng và công suất mỗi trạm các nguồn ghi khác nhau, có trạm đang bảo trì – luôn mở <strong>ứng dụng VinFast hoặc V-GREEN</strong> để xem trạm còn trống trước khi đến. Giá sạc tham khảo khoảng <strong>3.858 đồng/kWh</strong> (đã gồm VAT); để xe ở cổng sạc quá lâu sau khi pin đầy có thể bị tính phí chiếm chỗ. Trạm sạc nhanh khoảng 30 phút là xe có thêm khá nhiều pin – tiện ghé lúc ăn sáng, uống cà phê.</p>

<h2 id="t5">Thủ tục, cọc và hợp đồng</h2>
<ul><li><strong>Bằng lái ô tô</strong> hạng B (hoặc B1, B2 cấp trước 2025) còn hạn. Khách nước ngoài cần giấy phép lái xe hợp lệ ở Việt Nam.</li>
<li><strong>Căn cước/CCCD</strong> gắn chip hoặc tài khoản VNeID mức 2, hoặc hộ chiếu.</li>
<li><strong>Đặt cọc:</strong> các nơi ghi từ khoảng 2 triệu đến 5–10 triệu đồng tùy xe, hoặc thế chấp xe máy chính chủ kèm giấy đăng ký. Lấy biên nhận ghi rõ điều kiện hoàn cọc.</li>
<li><strong>Khi nhận xe:</strong> quay video quanh xe, chụp màn hình <strong>% pin và số km</strong>, hỏi cách mở cổng sạc, cách thanh toán ở trạm (ứng dụng hay thẻ) và số cứu hộ khi hết pin giữa đường.</li></ul>
<p>Các bước kiểm tra xe, bảo hiểm và xử lý va quẹt giống thuê xe xăng – xem chi tiết trong <a href="../thue-xe-tu-lai-da-lat/index.html#t3">thuê xe tự lái Đà Lạt</a>.</p>

<h2 id="t6">Thuê xe máy điện ở Đà Lạt</h2>
<p>Phần lớn cửa hàng thuê xe máy ở Đà Lạt cho thuê xe xăng (xe số, xe ga). Xe máy điện ít nơi có sẵn – nếu muốn, hãy gọi hỏi trước các cửa hàng trong <a href="../thue-xe-may-da-lat/index.html#t9">danh sách thuê xe máy</a>, hoặc tìm “thuê xe máy điện Đà Lạt” trên Google Maps và chọn nơi có nhiều đánh giá gần đây.</p>
<ul><li><strong>Bằng lái:</strong> xe máy điện loại nhỏ (công suất đến 4 kW, tốc độ thiết kế không quá 50 km/h – được tính là xe gắn máy) không cần bằng lái nhưng người lái phải đủ 16 tuổi; xe mạnh hơn cần bằng A1.</li>
<li><strong>Dốc:</strong> Đà Lạt nhiều dốc đứng; xe điện nhỏ chở 2 người leo dốc dài sẽ yếu và hao pin nhanh. Hỏi cửa hàng xe đi được bao xa, sạc ở đâu, và đừng chọn xe điện cho cung xa như Langbiang, Cầu Đất.</li>
<li>Đi 1–2 người, cần đi xa trong ngày: <a href="../thue-xe-may-da-lat/index.html">xe ga, xe số chạy xăng</a> vẫn là lựa chọn chắc chắn hơn.</li></ul>

<h2 id="t7">Taxi điện – khi không muốn tự lái</h2>
<p>Không có bằng lái hoặc chỉ cần đi vài chặng: Đà Lạt có nhiều taxi điện. Theo báo Sài Gòn Giải Phóng (8/2025), hãng Lado Taxi hợp tác với GSM (Xanh SM) vận hành hơn 2.500 taxi điện VF5, VF e34 và đưa thêm VF3 làm xe chở khách ở Đà Lạt, Đức Trọng; đặt qua ứng dụng Lado Taxi, Xanh SM hoặc tổng đài 1900 1111. (Lado Taxi là hãng taxi, không liên quan đến LaDo Travel.) Muốn thuê xe điện kèm tài xế cả ngày, xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a> hoặc <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</p>

<h2 id="t8">Nơi thuê xe điện ở Đà Lạt</h2>
<p>Đơn vị cho thuê ô tô điện tự lái có nhiều đánh giá tốt trên Google Maps (danh bạ khảo sát Google Maps 10/2026). Gọi hỏi mẫu xe còn trống, giá trọn gói, phí sạc và tiền cọc.</p>
''' + table(XE_DIEN) + '''
<p>Muốn tìm thêm: mở Google Maps, gõ “thuê xe điện Đà Lạt” hoặc “thuê VF3 Đà Lạt”, lọc nơi có từ 4,5 sao và nhiều đánh giá gần đây, đọc cả đánh giá thấp để biết cách họ xử lý tiền cọc, pin yếu và va quẹt. Một số đơn vị xe xăng trong bài <a href="../thue-xe-tu-lai-da-lat/index.html#t8">thuê xe tự lái</a> cũng có xe điện – cứ gọi hỏi.</p>
'''
FAQ = [
 ('Thuê ô tô điện ở Đà Lạt giá bao nhiêu?','Giá tham khảo: VinFast VF3 khoảng 500.000–650.000 đồng/ngày, VF5 khoảng 800.000–950.000 đồng, VF6 và VF7 khoảng 1,1–1,3 triệu, VF8 khoảng 1,2–1,6 triệu, VF9 khoảng 1,8–2,5 triệu đồng/ngày. Cuối tuần, lễ, Tết cao hơn.'),
 ('Thuê VF3 ở Đà Lạt có đi được Langbiang, Cầu Đất không?','Được, nếu sạc đầy trước khi đi. VF3 sạc đầy đi thực tế khoảng 160–180 km khi leo dốc theo một nơi cho thuê ở Đà Lạt; đừng xuất phát lên dốc dài khi pin dưới khoảng 20%.'),
 ('Sạc ô tô điện ở Đà Lạt ở đâu?','Có nhiều trạm sạc nhanh VinFast mở 24/7, ví dụ bãi đỗ xe Dinh 3 (01 Triệu Việt Vương), bãi xe Đà Lạt 79 (234 Trần Đại Nghĩa), bãi xe Nam Hồ (03 Nam Hồ) và cây xăng số 27 trên Quốc lộ 20. Xem trạm trống trên ứng dụng VinFast hoặc V-GREEN.'),
 ('Giá sạc xe điện ở Đà Lạt bao nhiêu?','Giá sạc tham khảo ở trạm VinFast khoảng 3.858 đồng/kWh (đã gồm VAT). Có nơi cho thuê đã gồm phí sạc, có nơi yêu cầu trả xe với mức pin như lúc nhận – hỏi trước.'),
 ('Thuê xe điện tự lái ở Đà Lạt cần giấy tờ gì?','Bằng lái ô tô hạng B (hoặc B1, B2 cũ) còn hạn, căn cước gắn chip hoặc VNeID mức 2 (hoặc hộ chiếu) và tiền cọc từ khoảng 2 triệu đồng trở lên hoặc xe máy chính chủ kèm giấy đăng ký, tùy nơi.'),
 ('Có thuê xe máy điện ở Đà Lạt được không?','Có nhưng ít nơi; phần lớn cửa hàng cho thuê xe xăng. Gọi hỏi trước. Xe máy điện nhỏ (đến 4 kW, tốc độ không quá 50 km/h) không cần bằng lái, người lái từ đủ 16 tuổi; Đà Lạt nhiều dốc nên xe điện nhỏ hợp đi quanh trung tâm hơn đi xa.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-tu-lai-da-lat','Thuê xe tự lái Đà Lạt: giá từng dòng xe, thủ tục, cọc'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: xe có tài xế, đưa đón sân bay'),
        ('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?')]
SRC = [('LamDongTours – Thuê xe điện Đà Lạt, bảng giá VF3–VF9 (cập nhật 4/2026)','https://lamdongtours.com/thue-o-to-da-lat/so-cho/xe-dien/'),
       ('LamDongTours – Thuê VF3 Đà Lạt tự lái, quãng đường khi leo dốc (4/2026)','https://lamdongtours.com/thue-o-to-da-lat/xe-vf3/'),
       ('Sigo.vn – Thuê xe tự lái Đà Lạt: giá VF3, VF8, VF9, thủ tục, giới hạn km (6/2025)','https://sigo.vn/news/thue-xe-tu-lai-da-lat'),
       ('Thuevf3dalat.com – Giá thuê VF3, tiền cọc (xem 12/2026)','https://www.thuevf3dalat.com/'),
       ('TopDaLat – Các điểm sạc xe điện VinFast tại Đà Lạt, giá sạc (cập nhật 7/2026)','https://topdalat.com/cac-diem-sac-xe-dien-vinfast-da-lat/'),
       ('Lamdong360 – Địa chỉ các trạm sạc VinFast tại Đà Lạt','https://lamdong360.net/post/tram-sac-vinfast-da-lat'),
       ('SGGP – Lado Taxi và Xanh SM đưa VinFast VF 3 thành phương tiện du lịch tại Đà Lạt (8/2025)','https://www.sggp.org.vn/lado-taxi-va-xanh-sm-dua-vinfast-vf-3-thanh-phuong-tien-du-lich-dac-biet-tai-da-lat-post809576.html'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát Google Maps 21/10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'VF3 khoảng 500.000–650.000 đ/ngày, VF5, VF8, VF9; pin đi được bao xa khi leo dốc, trạm sạc nhanh và giá sạc, thủ tục, cọc, xe máy điện – kèm nơi thuê để gọi thẳng.',
            link_from=['thue-xe-tu-lai-da-lat','thue-xe-o-to-da-lat','thue-xe-may-da-lat'],
            plan_old='- [ ] thue-xe-dien-da-lat – "thuê ô tô điện đà lạt": VinFast VF3…, sạc ở đâu, giá, xe máy điện',
            plan_new='- [x] thue-xe-dien-da-lat – "thuê ô tô điện đà lạt" / "thuê xe điện đà lạt" (phụ: giá VF3, trạm sạc, giá sạc, giấy tờ, xe máy điện, đi Langbiang) (13/12/2026)')
print('broken:', check_links())
