"""Trang tổng 'Dịch vụ du lịch Đà Lạt': gom các cụm thuê xe, thuê đồ – chụp ảnh, tour, đi lại. Menu trỏ vào đây."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_MAY, O_TO, THUE_DO, TOUR
SLUG = 'dich-vu-da-lat'; DATE = '2026-12-12'
H1 = 'Dịch vụ du lịch Đà Lạt 2026 – thuê xe, thuê đồ chụp ảnh, tour, đi lại: giá và nơi liên hệ'
TITLE = 'Dịch vụ du lịch Đà Lạt 2026: thuê xe, thuê đồ, tour – giá, liên hệ | LaDo'
DESC = ('Tổng hợp dịch vụ du lịch Đà Lạt 2026: thuê xe máy, ô tô, xe có tài xế; thuê váy, áo dài, phụ kiện, máy ảnh chụp check-in; tour 1 ngày; '
        'giá tham khảo và danh sách đơn vị kèm số điện thoại để liên hệ trực tiếp.')
LEDE = ('Trang này gom mọi dịch vụ bạn hay cần khi đến Đà Lạt: <strong>thuê xe</strong>, <strong>thuê đồ chụp ảnh</strong>, <strong>tour</strong> và <strong>đi lại</strong>. '
        'Mỗi mục có giá tham khảo 2026 và bài chi tiết kèm danh sách đơn vị có nhiều đánh giá tốt trên Google Maps để bạn gọi, nhắn Zalo trực tiếp.')
TOC = [('t1','Thuê xe'),('t2','Thuê đồ, máy ảnh chụp check-in'),('t3','Tour Đà Lạt'),('t4','Đi lại, đến Đà Lạt'),('t5','Liên hệ nhanh'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="note">Giá chỉ để tham khảo – hỏi lại trước khi đặt.</p>
<h2 id="t1">Thuê xe</h2>
<div class="go">
<div><h3><a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – tổng hợp</a></h3><p>So sánh xe máy, ô tô tự lái, xe có tài xế, xe điện, xe đạp, xe jeep; bằng lái; thuê xe đi Nha Trang, Mũi Né.</p></div>
<div><h3><a href="../thue-xe-may-da-lat/index.html">Thuê xe máy</a></h3><p>Xe số khoảng 80.000–110.000 đ/ngày, xe ga khoảng 100.000–150.000 đ/ngày; 14 nơi thuê xe máy, xe đạp.</p></div>
<div><h3><a href="../thue-xe-o-to-da-lat/index.html">Thuê ô tô tự lái, có tài xế</a></h3><p>Tự lái 4 chỗ khoảng 600.000–900.000 đ/ngày; xe 7 chỗ có tài xế khoảng 1,2 triệu/ngày; đưa đón sân bay.</p></div>
<div><h3><a href="../thue-xe-tu-lai-da-lat/index.html">Thuê xe tự lái</a></h3><p>Giá từng dòng xe: Morning khoảng 600.000 đ/ngày, Vios, Innova khoảng 800.000 đ, Fortuner khoảng 1 triệu; giấy tờ, cọc, bảo hiểm, lái đèo.</p></div>
<div><h3><a href="../thue-xe-dien-da-lat/index.html">Thuê xe điện (ô tô điện VF3…)</a></h3><p>VF3 khoảng 500.000–650.000 đ/ngày, VF5, VF8; pin khi leo dốc, trạm sạc nhanh, giá sạc, xe máy điện.</p></div>
<div><h3><a href="../thue-xe-khong-can-bang-lai-da-lat/index.html">Thuê xe không cần bằng lái</a></h3><p>Xe 50cc, xe máy điện nhỏ, xe đạp – loại nào hợp pháp, mức phạt, xe 50cc leo dốc thế nào, và đi bằng gì khi không có bằng.</p></div>
<div><h3><a href="../thue-xe-dap-da-lat/index.html">Thuê xe đạp</a></h3><p>Xe đạp đơn quanh hồ Xuân Hương khoảng 30.000–50.000 đ/giờ, xe đạp đôi khoảng 60.000–80.000 đ/giờ; xe đạp điện, tour xe đạp địa hình, nơi thuê.</p></div>
<div><h3><a href="../xe-jeep-da-lat/index.html">Xe jeep Đà Lạt</a></h3><p>Jeep lên đỉnh Radar Langbiang khoảng 120.000 đ/người hoặc 720.000 đ/xe 6 chỗ, jeep Làng Cù Lần, Mộng Đào Nguyên; tour jeep địa hình.</p></div>
<div><h3><a href="../thue-xe-da-lat-di-nha-trang/index.html">Thuê xe đi Nha Trang, Mũi Né</a></h3><p>Xe 7 chỗ có tài xế khoảng 2,0–2,2 triệu đ/chiều đi Nha Trang, 2,1–2,3 triệu đi Mũi Né; limousine ghép từ khoảng 300.000 đ/chỗ; đèo Khánh Lê.</p></div>
<div><h3><a href="../thue-xe-16-cho-da-lat/index.html">Thuê xe 16, 29, 45 chỗ cho đoàn</a></h3><p>Xe 16 chỗ có tài xế city tour khoảng 1,5–1,6 triệu đ/ngày, đón sân bay Liên Khương 700.000–800.000 đ/chiều; xe 29 chỗ khoảng 2,45–2,7 triệu, 45 chỗ khoảng 3,5–4,25 triệu/ngày; quy định xe trên 29 chỗ.</p></div>
</div>
<h2 id="t2">Thuê đồ, máy ảnh chụp check-in</h2>
<div class="go">
<div><h3><a href="../thue-do-chup-anh-da-lat/index.html">Thuê váy, áo dài, phụ kiện</a></h3><p>Đồ du lịch khoảng 50.000–120.000 đ/ngày; đồ cổ trang, Việt phục; gợi ý đồ theo điểm chụp; 14 tiệm thuê đồ.</p></div>
<div><h3><a href="../thue-do-chup-anh-da-lat/index.html#t8">Thuê máy ảnh</a></h3><p>Thuê máy ảnh theo ngày để tự chụp – danh sách tiệm kèm số điện thoại.</p></div>
<div><h3><a href="../chup-anh-ngoai-canh-da-lat/index.html">Chụp ảnh ngoại cảnh (thuê thợ chụp)</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, bình minh khoảng 2,5 triệu; gói gồm gì, chọn thợ chụp, điểm và giờ đẹp.</p></div>
<div><h3><a href="../chup-anh-cuoi-da-lat/index.html">Chụp ảnh cưới (pre-wedding)</a></h3><p>Gói ngoại cảnh phổ biến khoảng 7–15 triệu, cao cấp (concept hoa tươi, quay MV) 15–26 triệu; gói gồm gì, mùa và điểm chụp đẹp, kinh nghiệm chọn studio.</p></div>
<div><h3><a href="../thue-leu-cam-trai-da-lat/index.html">Thuê lều, đồ cắm trại</a></h3><p>Lều 2 người khoảng 150.000 đ/ngày kèm túi ngủ, đèn; lều 4–6 người, bếp nướng, đặt cọc, nơi được phép cắm trại, quy định và danh sách tiệm.</p></div>
</div>
<h2 id="t3">Tour Đà Lạt</h2>
<div class="go">
<div><h3><a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày</a></h3><p>City tour ghép khoảng 890.000 đ/người, tour riêng, tour thác, săn mây – lịch trình mẫu, giá trẻ em, điều kiện hủy.</p></div>
<div><h3><a href="../tour-da-lat-2-ngay-1-dem/index.html">Tour Đà Lạt 2 ngày 1 đêm</a></h3><p>Tour đón tại Đà Lạt khoảng 1.650.000–2.350.000 đ/người tùy khách sạn và bữa ăn; từ Nha Trang, Phan Rang; từ TP.HCM thường 2 ngày 2 đêm.</p></div>
<div><h3><a href="../tour-da-lat-3-ngay-2-dem/index.html">Tour Đà Lạt 3 ngày 2 đêm</a></h3><p>Tour ghép từ TP.HCM khoảng 2.390.000–3.990.000 đ/người, tour đón tại Đà Lạt, tour bay chưa gồm vé máy bay; so với tự túc.</p></div>
<div><h3><a href="../tour-da-lat-4-ngay-3-dem/index.html">Tour Đà Lạt 4 ngày 3 đêm</a></h3><p>Tour ghép từ TP.HCM đi xe khoảng 2.390.000–3.990.000 đ/người tùy khách sạn; tour đón tại Đà Lạt hoặc sân bay khoảng 2.250.000–6.090.000 đ; lịch trình mẫu, trẻ em.</p></div>
<div><h3><a href="../tour-mao-hiem-da-lat/index.html">Tour mạo hiểm Đà Lạt</a></h3><p>Canyoning vượt thác Datanla khoảng 1.590.000–2.850.000 đ/người, trekking Langbiang – Bidoup khoảng 1,05–1,25 triệu, SUP – kayak hồ Tuyền Lâm, độ tuổi, an toàn.</p></div>
<div><h3><a href="../food-tour-da-lat/index.html">Food tour Đà Lạt</a></h3><p>Tour ẩm thực đêm đi bộ khoảng 25–36 USD/người (≈650.000–940.000 đ), xe máy khoảng 32 USD, gói cả ngày từ 400.000 đ; món ăn, tự đi food tour 1 ngày, ăn chay.</p></div>
<div><h3><a href="../tour-da-lat-nua-ngay/index.html">Tour Đà Lạt nửa ngày</a></h3><p>Tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đ, buổi chiều Mongo Land khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng; vé chưa gồm, tour hay tự đi.</p></div>
<div><h3><a href="../tour-da-lat-tu-nha-trang/index.html">Tour Đà Lạt từ Nha Trang</a></h3><p>Tour ghép 1 ngày khoảng 950.000–1.150.000 đ, 2 ngày 1 đêm khoảng 1.100.000–2.200.000 đ, 3 ngày 2 đêm khoảng 2.950.000 đ; giờ đón, lịch trình, đèo Khánh Lê, giá trẻ em, tour hay tự đi.</p></div>
<div><h3><a href="../tour-da-lat-tu-tphcm/index.html">Tour Đà Lạt từ TP.HCM</a></h3><p>Tour ghép 3 ngày 2 đêm xe ban ngày khoảng 2.390.000–3.990.000 đ, 3 ngày 3 đêm xe giường nằm khoảng 2.290.000–3.430.000 đ, 4 ngày 3 đêm, tour bay; điểm đón Sài Gòn, giá trẻ em, tour hay tự đi.</p></div>
<div><h3><a href="../tour-san-may-da-lat/index.html">Tour săn mây Đà Lạt</a></h3><p>Tour ghép khoảng 200.000–450.000 đ/người, đón 4:00–4:30 đi Cầu Đất; xe riêng khứ hồi, cắm trại săn mây, chọn tour uy tín.</p></div>
<div><h3><a href="../san-may-da-lat/index.html">Săn mây Đà Lạt</a></h3><p>Đi đâu, mấy giờ, mặc gì – tự đi hay đi tour.</p></div>
</div>
<h2 id="t4">Đi lại, đến Đà Lạt</h2>
<div class="go">
<div><h3><a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì?</a></h3><p>Máy bay, xe giường nằm, ô tô tự lái – thời gian, chi phí.</p></div>
<div><h3><a href="../san-bay-lien-khuong-ve-da-lat/index.html">Sân bay Liên Khương về Đà Lạt</a></h3><p>30 km, 35–50 phút; xe đưa đón 4 chỗ khoảng 250.000–330.000 đ, taxi, Grab, xe buýt – nên chọn gì.</p></div>
<div><h3><a href="../xe-buyt-da-lat/index.html">Xe buýt Đà Lạt</a></h3><p>Các tuyến đi Đức Trọng, Lạc Dương (Langbiang), Đơn Dương, Bảo Lộc; khoảng 20.000–50.000 đ, chạy ban ngày.</p></div>\n<div><h3><a href="../xe-khach-nha-trang-da-lat/index.html">Xe khách Nha Trang Đà Lạt</a></h3><p>Phương Trang 1900 6067, Cúc Tùng 1900 6606, Khanh Phong, Vũ Hương; khoảng 120.000–300.000 đ, 3–4 giờ qua đèo Khánh Lê.</p></div>\n<div><h3><a href="../xe-khach-sai-gon-da-lat/index.html">Xe khách Sài Gòn Đà Lạt</a></h3><p>Phương Trang 1900 6067, Thành Bưởi, Phong Phú, An Anh; giường nằm, limousine khoảng 200.000–750.000 đ, 6,5–8 giờ.</p></div>\n<div><h3><a href="../taxi-da-lat/index.html">Taxi Đà Lạt</a></h3><p>Tổng đài Lado, Green SM, Mai Linh, Quốc Tế, Sao Đỏ; cước khoảng 11.500–18.700 đ/km, taxi sân bay, đi Nha Trang.</p></div>
<div><h3><a href="../thue-xe-o-to-da-lat/index.html#t3">Đưa đón sân bay Liên Khương</a></h3><p>Xe riêng 7 chỗ khoảng 400.000–450.000 đ/chiều (giá tham khảo 2026).</p></div>
</div>
<h2 id="t5">Liên hệ nhanh</h2>
<p>Một vài đơn vị có nhiều đánh giá tốt – xem danh sách đầy đủ trong từng bài.</p>
<h3>Thuê xe máy</h3>
''' + table(XE_MAY[:3], note=False) + '''
<h3>Ô tô, xe có tài xế, tour</h3>
''' + table(O_TO[:3], note=False) + '''
<h3>Thuê đồ chụp ảnh</h3>
''' + table(THUE_DO[:4]) + '''
'''
FAQ = [
 ('Ở Đà Lạt thuê xe máy giá bao nhiêu?','Giá tham khảo 2026: xe số khoảng 80.000–110.000 đồng/ngày, xe ga khoảng 100.000–150.000 đồng/ngày; lễ, Tết thường cao hơn.'),
 ('Thuê đồ chụp ảnh ở Đà Lạt ở đâu?','Nhiều tiệm tập trung quanh đường Yersin, Hai Bà Trưng, Nguyễn Văn Trỗi; đồ du lịch khoảng 50.000–120.000 đồng/ngày. Bài thuê đồ chụp ảnh có danh sách 14 tiệm kèm số điện thoại.'),
 ('Đi tour Đà Lạt 1 ngày giá bao nhiêu?','Ví dụ một city tour ghép năm 2026 khoảng 890.000 đồng/người lớn, gồm xe, hướng dẫn viên, ăn trưa, vé vào cổng lần đầu (chưa VAT); thuê riêng xe 7 chỗ có tài xế khoảng 1,2 triệu đồng/ngày.'),
 ('LaDo Travel có nhận đặt dịch vụ không?','Hiện chưa. LaDo Travel tổng hợp thông tin và danh sách đơn vị kèm số điện thoại, Zalo để bạn liên hệ và đặt trực tiếp.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt'),('thue-xe-tu-lai-da-lat','Thuê xe tự lái Đà Lạt'),('thue-do-chup-anh-da-lat','Thuê đồ chụp ảnh Đà Lạt'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),
        ('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm')]
SRC = [('Google Maps – trang doanh nghiệp các đơn vị (xem 10–12/2026)','https://www.google.com/maps/@11.9404,108.4383,14z'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát 10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('LocalVietnam – Thuê xe có tài xế Đà Lạt (5/2026)','https://localvietnam.com/?p=129087'),
       ('Vietnam Booking – Tour City Đà Lạt 1 ngày','https://www.vietnambooking.com/du-lich/tour-city-da-lat-1-ngay.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Gom mọi dịch vụ khi đến Đà Lạt: thuê xe, thuê váy và máy ảnh chụp check-in, tour 1 ngày, đưa đón sân bay – giá tham khảo và nơi liên hệ trực tiếp.',
            link_from=['thue-xe-da-lat','thue-do-chup-anh-da-lat','tour-da-lat-1-ngay'])
print('broken:', check_links())
