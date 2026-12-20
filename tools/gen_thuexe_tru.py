"""Bài TRỤ (pillar) cho cụm 'thuê xe Đà Lạt' – nối tới mọi bài con."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_MAY, O_TO, XE_DAP
SLUG = 'thue-xe-da-lat'; DATE = '2026-12-12'
H1 = 'Thuê xe Đà Lạt 2026 – xe máy, ô tô tự lái, xe có tài xế, xe đạp: giá, cách chọn và nơi thuê uy tín'
TITLE = 'Thuê xe Đà Lạt 2026: xe máy, ô tô tự lái, có tài xế – giá, nơi thuê | LaDo'
DESC = ('Tổng hợp thuê xe Đà Lạt 2026: xe máy khoảng 80.000–150.000 đ/ngày, ô tô tự lái 600.000–1.200.000 đ/ngày, xe 7 chỗ có tài xế khoảng 1,2 triệu/ngày, '
        'xe đi Nha Trang, Mũi Né, thuê xe không cần bằng lái, và danh sách nơi thuê kèm số điện thoại.')
LEDE = ('Đến Đà Lạt, chọn đúng loại xe giúp chuyến đi nhẹ hơn hẳn. Bài này so sánh mọi cách thuê xe – <strong>xe máy, ô tô tự lái, xe có tài xế, xe điện, xe đạp, xe jeep</strong> – '
        'kèm giá tham khảo 2026, giấy tờ cần có và danh sách nơi thuê có nhiều đánh giá tốt để bạn gọi thẳng.')
TOC = [('t1','So sánh nhanh các loại xe'),('t2','Nên thuê xe gì?'),('t3','Giấy tờ và bằng lái'),('t4','Thuê xe đi Nha Trang, Mũi Né, sân bay'),
       ('t5','Mẹo thuê xe uy tín'),('t6','Nơi thuê xe ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">So sánh nhanh các loại xe</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Giá tham khảo 2026</th><th>Hợp với</th><th>Xem chi tiết</th></tr></thead><tbody>
<tr><td>Xe số</td><td>Khoảng 80.000–110.000 đ/ngày</td><td>1–2 người, quen chạy dốc, tiết kiệm</td><td><a href="../thue-xe-may-da-lat/index.html">Thuê xe máy Đà Lạt</a></td></tr>
<tr><td>Xe ga</td><td>Khoảng 100.000–150.000 đ/ngày</td><td>Đa số khách, đi phố và đường nhựa</td><td><a href="../thue-xe-may-da-lat/index.html">Thuê xe máy Đà Lạt</a></td></tr>
<tr><td>Ô tô tự lái 4 chỗ</td><td>Khoảng 600.000–900.000 đ/ngày</td><td>Có bằng lái ô tô, nhóm nhỏ, gia đình</td><td><a href="../thue-xe-tu-lai-da-lat/index.html">Thuê xe tự lái Đà Lạt</a></td></tr>
<tr><td>Ô tô tự lái 7 chỗ</td><td>Khoảng 800.000–1.200.000 đ/ngày</td><td>Gia đình, nhóm 5–7 người</td><td><a href="../thue-xe-tu-lai-da-lat/index.html">Thuê xe tự lái Đà Lạt</a></td></tr>
<tr><td>Xe 7 chỗ có tài xế</td><td>Khoảng 1.200.000 đ/ngày city tour (chưa VAT)</td><td>Không có bằng, có người lớn tuổi, trẻ nhỏ</td><td><a href="../thue-xe-o-to-da-lat/index.html">Thuê ô tô Đà Lạt</a></td></tr>
<tr><td>Xe 16 chỗ có tài xế</td><td>Khoảng 1.300.000–1.800.000 đ/ngày</td><td>Đoàn 10–15 người</td><td><a href="../thue-xe-16-cho-da-lat/index.html">Thuê xe 16 chỗ Đà Lạt (cả 29, 45 chỗ)</a></td></tr>
<tr><td>Ô tô điện tự lái (VF3…)</td><td>VF3 khoảng 500.000–650.000 đ/ngày</td><td>Đi phố, đường ngắn, muốn êm và sạch</td><td><a href="../thue-xe-dien-da-lat/index.html">Thuê xe điện Đà Lạt</a></td></tr>
<tr><td>Xe đạp</td><td>Khoảng 30.000–50.000 đ/giờ quanh hồ; xe đôi khoảng 60.000–80.000 đ/giờ; xe thể thao khoảng 150.000 đ/ngày</td><td>Dạo quanh hồ Xuân Hương, người khỏe</td><td><a href="../thue-xe-dap-da-lat/index.html">Thuê xe đạp Đà Lạt</a></td></tr>
<tr><td>Xe jeep</td><td>Jeep lên Radar Langbiang khoảng 120.000 đ/người hoặc 720.000 đ/xe 6 chỗ; Làng Cù Lần khoảng 150.000 đ/người</td><td>Lên đỉnh Radar Langbiang, đường đất băng suối, Mộng Đào Nguyên</td><td><a href="../xe-jeep-da-lat/index.html">Xe jeep Đà Lạt</a></td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ các trang cho thuê xe và cẩm nang cập nhật năm 2026, chỉ để tham khảo. Lễ, Tết giá thường cao hơn 20–50% – hỏi giá trọn gói trước khi nhận xe.</p>

<h2 id="t2">Nên thuê xe gì?</h2>
<ul><li><strong>Đi 1–2 người, có bằng A1:</strong> thuê xe máy là rẻ và tự do nhất – xe số hợp đèo dốc, xe ga hợp đi phố.</li>
<li><strong>Gia đình 3–7 người:</strong> ô tô 7 chỗ – tự lái nếu có người quen lái đèo, không thì thuê kèm tài xế.</li>
<li><strong>Nhóm 8–15 người:</strong> xe 16 chỗ có tài xế, chia theo đầu người thường rẻ hơn đi taxi nhiều lượt.</li>
<li><strong>Không muốn tự lên lịch:</strong> đi <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</li>
<li><strong>Chỉ đi quanh trung tâm, buổi tối, trời mưa:</strong> taxi hoặc xe công nghệ tiện hơn thuê xe cả ngày.</li></ul>

<h2 id="t3">Giấy tờ và bằng lái</h2>
<ul><li><strong>Xe máy đến 125 cm³:</strong> bằng A1 (cấp từ 1/1/2025 chỉ lái xe đến 125 cm³; bằng A1 cũ cấp trước ngày đó vẫn lái được xe dưới 175 cm³).</li>
<li><strong>Xe trên 125 cm³:</strong> người thi bằng mới cần bằng hạng A.</li>
<li><strong>Thuê xe không cần bằng lái:</strong> chỉ hợp pháp với xe gắn máy dưới 50 cm³ (một số tiệm có xe Cub 50), người lái phải đủ 16 tuổi. Lái xe máy lớn hơn mà không có bằng có thể bị phạt khoảng 2–4 triệu đồng (xe đến 125 cm³) theo Nghị định 168/2024. Xem chi tiết: <a href="../thue-xe-khong-can-bang-lai-da-lat/index.html">thuê xe Đà Lạt không cần bằng lái</a>.</li>
<li><strong>Ô tô:</strong> bằng hạng B (bằng B1, B2 cấp trước 2025 vẫn dùng theo quy định chuyển tiếp), căn cước/hộ chiếu, đặt cọc theo yêu cầu.</li>
<li><strong>Khách nước ngoài:</strong> cần giấy phép lái xe quốc tế theo Công ước Viên 1968 kèm bằng gốc; nếu không, nên thuê xe có tài xế.</li></ul>

<h2 id="t4">Thuê xe đi Nha Trang, Mũi Né, sân bay</h2>
<div class="tblwrap"><table><thead><tr><th>Tuyến (1 chiều, xe 7 chỗ có tài xế)</th><th>Giá tham khảo 2026 (chưa VAT)</th></tr></thead><tbody>
<tr><td><a href="../san-bay-lien-khuong-ve-da-lat/index.html">Sân bay Liên Khương – trung tâm Đà Lạt</a></td><td>Khoảng 400.000–450.000 đ</td></tr>
<tr><td>Đà Lạt – Nha Trang</td><td>Khoảng 2.000.000–2.200.000 đ</td></tr>
<tr><td>Đà Lạt – Mũi Né</td><td>Khoảng 2.100.000–2.300.000 đ</td></tr>
<tr><td>Đà Lạt – TP.HCM</td><td>Khoảng 3.700.000–4.200.000 đ</td></tr>
</tbody></table></div>
<p>Chi tiết giá xe riêng, limousine ghép, tình trạng đèo Khánh Lê và đường đi Mũi Né: <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</p>
<p>Muốn đi tiếp xuống biển, xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a> và <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</p>

<h2 id="t5">Mẹo thuê xe uy tín</h2>
<ol><li>Chọn nơi có nhiều đánh giá gần đây trên Google Maps, đọc cả đánh giá thấp.</li>
<li>Hỏi rõ <strong>giá trọn gói</strong>: tính ngày thế nào, phí giao xe, phụ phí quá giờ, lễ Tết.</li>
<li>Chụp ảnh, quay video xe khi nhận; ghi mức xăng và số km.</li>
<li>Hỏi chính sách khi xe hỏng giữa đường và bảo hiểm khi va quẹt.</li>
<li>Đặt trước vào cuối tuần, lễ, Tết, mùa mai anh đào.</li></ol>

<h2 id="t6">Nơi thuê xe ở Đà Lạt</h2>
<p>Danh sách rút gọn – xem đầy đủ trong từng bài: <a href="../thue-xe-may-da-lat/index.html#t9">14 nơi thuê xe máy, xe đạp</a>, <a href="../thue-xe-o-to-da-lat/index.html#t8">đơn vị cho thuê ô tô</a>, <a href="../thue-xe-tu-lai-da-lat/index.html#t8">nơi thuê xe tự lái</a>, <a href="../thue-xe-dien-da-lat/index.html#t8">nơi thuê ô tô điện</a>, <a href="../thue-xe-dap-da-lat/index.html#t8">nơi thuê xe đạp</a>.</p>
<h3>Xe máy</h3>
''' + table(XE_MAY[:5], note=False) + '''
<h3>Ô tô tự lái, có tài xế, xe điện</h3>
''' + table(O_TO, note=False) + '''
<h3>Xe đạp</h3>
''' + table(XE_DAP[:2]) + '''
'''
FAQ = [
 ('Thuê xe ở Đà Lạt giá bao nhiêu?','Giá tham khảo 2026: xe số khoảng 80.000–110.000 đồng/ngày, xe ga khoảng 100.000–150.000 đồng/ngày; ô tô tự lái 4 chỗ khoảng 600.000–900.000 đồng/ngày, 7 chỗ khoảng 800.000–1.200.000 đồng/ngày; xe 7 chỗ có tài xế đi city tour khoảng 1,2 triệu đồng/ngày (chưa VAT).'),
 ('Thuê xe ở Đà Lạt có cần bằng lái không?','Có, trừ xe gắn máy dưới 50 cm³ (như Cub 50) – loại này không cần bằng nhưng người lái phải đủ 16 tuổi. Xe máy đến 125 cm³ cần bằng A1; ô tô cần bằng hạng B (hoặc B1, B2 cũ). Không có bằng có thể bị phạt khoảng 2–4 triệu đồng với xe máy đến 125 cm³.'),
 ('Thuê xe Đà Lạt đi Nha Trang giá bao nhiêu?','Giá tham khảo tháng 5/2026 với xe 7 chỗ có tài xế khoảng 2,0–2,2 triệu đồng một chiều, xe 16 chỗ khoảng 2,5–2,8 triệu đồng, chưa gồm VAT.'),
 ('Thuê xe trong ngày ở Đà Lạt nên chọn loại nào?','Đi 1–2 người thì thuê xe máy theo ngày; gia đình, nhóm thì thuê xe 7 chỗ có tài xế đi city tour trọn ngày (khoảng 1,2 triệu đồng); không muốn tự lên lịch thì đi tour 1 ngày.'),
 ('Làm sao tìm nơi thuê xe uy tín ở Đà Lạt?','Chọn nơi có nhiều đánh giá tốt gần đây trên Google Maps, hỏi rõ giá trọn gói và phụ phí, chụp ảnh xe khi nhận, hỏi chính sách khi xe hỏng. Bài viết có danh sách nơi thuê kèm số điện thoại để liên hệ trực tiếp.'),
]
READ = [('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('thue-xe-tu-lai-da-lat','Thuê xe tự lái Đà Lạt: giá từng dòng xe, thủ tục, cọc'),('thue-xe-dien-da-lat','Thuê xe điện Đà Lạt: VF3, trạm sạc'),('thue-xe-khong-can-bang-lai-da-lat','Thuê xe Đà Lạt không cần bằng lái: xe 50cc, xe đạp, mức phạt'),('thue-xe-dap-da-lat','Thuê xe đạp Đà Lạt: giá, xe đạp đôi, tour xe đạp'),('xe-jeep-da-lat','Xe jeep Đà Lạt: giá jeep Langbiang, Cù Lần, tour jeep'),('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né: giá, đèo Khánh Lê'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),
        ('thue-do-chup-anh-da-lat','Thuê đồ chụp ảnh Đà Lạt'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm')]
SRC = [('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát 10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('LocalVietnam – Thuê xe có tài xế Đà Lạt (5/2026)','https://localvietnam.com/?p=129087'),
       ('Muaban.net – Thuê xe tự lái Đà Lạt','https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong'),
       ('MIA.vn – Địa điểm thuê xe máy Đà Lạt 2026','https://mia.vn/cam-nang-du-lich/top-dia-diem-thue-xe-may-da-lat-19448'),
       ('LuatVietnam – Bằng A1 và xe trên 125cc từ 1/1/2025','https://luatvietnam.vn/giao-thong/co-dung-tu-01-01-2025-di-xe-tren-125cm3-phai-thi-lai-bang-lai-863-98608-article.html'),
       ('MoMo – Mức phạt không có giấy phép lái xe (Nghị định 168/2024)','https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'So sánh xe máy, ô tô tự lái, xe có tài xế, xe điện, xe đạp, xe jeep: giá 2026, bằng lái, thuê xe đi Nha Trang, Mũi Né và nơi thuê kèm số điện thoại.',
            link_from=['thue-xe-may-da-lat','thue-xe-o-to-da-lat','tour-da-lat-1-ngay','di-da-lat-bang-gi','thue-do-chup-anh-da-lat'])
print('broken:', check_links())
