import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'hai-dang-ke-ga'; DATE = '2026-12-19'
H1 = 'Hải đăng Kê Gà – mũi đá và ngọn hải đăng cổ hơn 125 năm: ca nô, vé, mùa đẹp, đường đi và lưu ý'
TITLE = 'Hải đăng Kê Gà 2026: ca nô ra đảo, vé, mùa đẹp, đường đi | LaDo'
DESC = ('Hải đăng Kê Gà trên đảo đá ngoài mũi Kê Gà, xã Tân Thành, Lâm Đồng (Hàm Thuận Nam, Bình Thuận cũ): ngọn hải đăng đá xây 1897–1899, '
        'ca nô chạy lại từ 8/2026, vé tham khảo, mùa biển êm, đường đi, lưu ý an toàn và điểm đi kèm.')
LEDE = ('<strong>Hải đăng Kê Gà</strong> đứng trên một đảo đá nhỏ ngoài mũi Kê Gà, xã Tân Thành, tỉnh Lâm Đồng (huyện Hàm Thuận Nam, Bình Thuận cũ), '
        'cách bờ hơn 200 m. Ngọn tháp xây bằng đá hoa cương từ năm 1897, sáng đèn năm 1899, đã được xếp hạng di tích; xung quanh là bãi đá xếp lớp nhấp nhô '
        'mà người ta ví như những chiếc đầu gà nhìn ra biển – nguồn gốc cái tên Kê Gà. Khách ra đảo bằng ca nô: dịch vụ này từng tạm dừng từ 17/7/2026 '
        'và được UBND xã Tân Thành cho chạy lại từ giữa tháng 8/2026 với điều kiện an toàn chặt hơn (Dân trí). Nên ghép trong chuyến '
        '<a href="../mui-ne-co-gi-choi/index.html">Phan Thiết – Mũi Né</a>, cùng hướng với <a href="../nui-ta-cu-phan-thiet/index.html">núi Tà Cú</a>.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Hải đăng Kê Gà có gì?'),('t3','Ca nô ra đảo: chạy lại từ 8/2026'),('t4','Vé, giờ mở cửa'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Đường đi'),('t7','Lưu ý an toàn'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Đảo đá ngoài mũi Kê Gà, xã Tân Thành, tỉnh Lâm Đồng (xã Tân Thành, huyện Hàm Thuận Nam, Bình Thuận cũ)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 29 – 30 km về phía nam trung tâm Phan Thiết cũ (MoMo, nguồn du lịch 2025); từ bờ ra đảo hơn 200 m</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – nên ghép trong chuyến Đà Lạt – Phan Thiết – Mũi Né nhiều ngày</td></tr>
<tr><td>Ra đảo</td><td>Ca nô của các hộ đã đăng ký (5 ca nô, 3 hộ – Dân trí 8/2026); chở tối đa 50% sức chở thiết kế</td></tr>
<tr><td>Giá</td><td>Chưa có thông tin chính thức: ca nô hai chiều khoảng 50.000 đ/người theo MoMo; vé hải đăng nguồn lệch nhau (miễn phí – 10.000 đ – 15.000 đ trở lên)</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; VinWonders (12/2025) ghi 7:30 – 17:30, MoMo ghi chuyến ca nô cuối về sau 17:00</td></tr>
<tr><td>Nên dành</td><td>Khoảng 2 – 3 tiếng (ca nô, leo tháp, dạo bãi đá); nửa ngày nếu ăn hải sản và tắm biển gần đó</td></tr>
<tr><td>Mùa đẹp</td><td>Khoảng tháng 2 – 5: biển thường êm, nước xuống thấp lộ bãi đá; cuối năm gió mùa có thể sóng lớn</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=H%E1%BA%A3i+%C4%91%C4%83ng+K%C3%AA+G%C3%A0+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: mũi đá, bãi đá xếp lớp và biển là cảnh tự nhiên, ngọn hải đăng là di tích kiến trúc; ven bờ đã có quán ăn, khu nghỉ dưỡng.</p>
<h2 id="t2">Hải đăng Kê Gà có gì?</h2><ul>
<li><strong>Ngọn hải đăng đá cổ:</strong> khởi công năm 1897, hoạt động từ 1899, kết cấu đá hoa cương; tháp cao 42,8 m theo Dân trí (2026). Bên trong là cầu thang xoắn ốc 183 bậc (VinWonders, Vietgoing) dẫn lên đỉnh nhìn ra biển.</li>
<li><strong>Bãi đá “đầu gà”:</strong> quanh đảo là các lớp đá nhấp nhô, nhiều màu, lộ rõ nhất khi nước ròng – góc chụp ảnh đặc trưng của Kê Gà.</li>
<li><strong>Toàn cảnh mũi Kê Gà:</strong> từ đảo nhìn về bờ thấy vòng cung bãi biển, rặng đá và khu dân cư làng biển.</li>
<li><strong>Làng biển ven bờ:</strong> khoảng 6 quán ăn và một số cơ sở lưu trú quanh bến (Dân trí 7/2026) – có thể ăn hải sản sau khi về bờ.</li>
</ul>
<h2 id="t3">Ca nô ra đảo: chạy lại từ 8/2026</h2><ul>
<li><strong>Tạm dừng từ 17/7/2026:</strong> sau buổi kiểm tra liên ngành, xã Tân Thành yêu cầu dừng chở khách bằng ca nô để rà soát giấy phép, an toàn phương tiện, người lái và bến (Dân trí 27/7/2026). Thời gian này nhiều tour bị hủy.</li>
<li><strong>Chạy lại từ giữa tháng 8/2026:</strong> UBND xã Tân Thành thông báo ca nô được chở khách trở lại; phương tiện phải được kiểm tra, đăng ký, đăng kiểm; <strong>chỉ chở tối đa 50% sức chở thiết kế</strong> (ví dụ ca nô 20 chỗ chỉ chở 10 người). Đồn Biên phòng Tân Thành chủ trì giám sát cùng Công an xã và Trạm Quản lý Hải đăng Kê Gà (Dân trí 17/8/2026).</li>
<li><strong>Bến:</strong> hiện là bến tạm, địa phương đang kêu gọi đầu tư bến thủy nội địa chính thức – dịch vụ có thể thay đổi, nên hỏi lại quán/khách sạn gần bến trước khi tới.</li>
<li><strong>Đi bộ khi nước ròng?</strong> Một số bài báo nhắc khách đôi khi đi bộ ra khi thủy triều xuống, nhưng dòng chảy và sóng ở đây có thể nguy hiểm – LaDo Travel khuyên <strong>chỉ đi ca nô đã đăng ký</strong>, không lội, không bơi ra đảo.</li>
</ul>
<h2 id="t4">Vé, giờ mở cửa</h2><ul>
<li><strong>Ca nô:</strong> MoMo ghi khoảng 50.000 đ/người hai chiều (không ghi ngày cập nhật); các trang khác ghi giá thay đổi theo đi ghép hay thuê riêng, số người, thời gian chờ trên đảo. Hỏi giá và giờ quay về trước khi lên ca nô.</li>
<li><strong>Vé hải đăng:</strong> nguồn lệch nhau – VinWonders (12/2025) ghi miễn phí; INTOUR và MoMo ghi 10.000 đ/người (trẻ dưới 1,2 m miễn phí); trang điểm đến của MoMo ghi 15.000 – 35.000 đ/lượt. Chưa có bảng giá chính thức, mang theo ít tiền lẻ.</li>
<li><strong>Giờ:</strong> chưa có thông tin chính thức; VinWonders ghi 7:30 – 17:30. Nên ra đảo trước 15:00 để không vội chuyến về.</li>
</ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Tháng 2 – 5:</strong> các nguồn đều xem đây là thời gian biển êm, nước xuống thấp, bãi đá lộ rõ – đẹp và an toàn hơn cho ca nô.</li>
<li><strong>Cuối năm (mùa gió):</strong> sóng có thể lớn, ca nô có thể ngừng chạy – xem dự báo gió, sóng trước khi đi; có cảnh báo biển động thì chỉ ngắm từ bờ.</li>
<li><strong>Buổi sáng:</strong> mát, nắng dịu, dễ chụp bãi đá; tránh trưa nắng gắt trên tháp và bãi đá không có bóng râm.</li>
</ul>
<h2 id="t6">Đường đi</h2><ul>
<li><strong>Từ trung tâm Phan Thiết:</strong> đi về phía nam theo đường ven biển qua Tiến Thành, Thuận Quý tới mũi Kê Gà, khoảng 29 – 30 km.</li>
<li><strong>Phương tiện:</strong> xe máy, taxi, ô tô đều tới được làng biển gần bến; một số resort và tour nửa ngày ở Phan Thiết có ghép Kê Gà.</li>
<li><strong>Từ Đà Lạt:</strong> xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a>; cần xe đưa đón thì xem <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</li>
</ul>
<h2 id="t7">Lưu ý an toàn</h2><ul>
<li><strong>Mặc áo phao suốt chuyến ca nô</strong>, không lên ca nô đã đủ khách, không đi khi biển động.</li>
<li><strong>Thỏa thuận giờ quay về</strong> và lưu số điện thoại người chở trước khi lên đảo.</li>
<li><strong>Bãi đá trơn:</strong> mang giày đế bám, không đứng sát mép đá khi có sóng, trông kỹ trẻ nhỏ.</li>
<li><strong>Không lội, không bơi</strong> qua đoạn biển giữa bờ và đảo.</li>
<li><strong>Đồ cần mang:</strong> mũ, kem chống nắng, nước uống, túi chống nước cho điện thoại.</li>
<li>Hải đăng là <strong>di tích và công trình đang hoạt động</strong>: theo hướng dẫn của trạm quản lý, không khắc vẽ, không xả rác.</li>
</ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Vườn thanh long</strong> – cách mũi Kê Gà khoảng 2 km (MoMo); hợp chụp ảnh, mua trái cây.</li>
<li><strong>Núi Tà Cú</strong> – cáp treo lên chùa núi, tượng Phật nằm; cùng nằm ở phía nam Phan Thiết, đều cách trung tâm khoảng 30 km nên ghép được trong một ngày (chưa có số km chính thức giữa hai điểm). Xem <a href="../nui-ta-cu-phan-thiet/index.html">núi Tà Cú</a>.</li>
<li><strong>Trung tâm Phan Thiết</strong> – khoảng 29 – 30 km về phía bắc. Xem <a href="../phan-thiet-thuoc-tinh-nao/index.html">Phan Thiết thuộc tỉnh nào sau sáp nhập</a>.</li>
<li><strong>Suối Tiên Mũi Né</strong> – lội suối giữa vách cát đỏ trắng; khoảng 45 – 50 km (ước lượng: 29 – 30 km tới Phan Thiết cộng 16 – 18 km tới suối). Xem <a href="../suoi-tien-mui-ne/index.html">suối Tiên Mũi Né</a>.</li>
</ul>
'''
FAQ = [
 ('Hải đăng Kê Gà ở đâu, thuộc xã nào?','Hải đăng nằm trên đảo đá nhỏ ngoài mũi Kê Gà, xã Tân Thành, tỉnh Lâm Đồng (trước 7/2025 là xã Tân Thành, huyện Hàm Thuận Nam, Bình Thuận), cách trung tâm Phan Thiết cũ khoảng 29–30 km, cách bờ hơn 200 m.'),
 ('Hiện có ca nô ra hải đăng Kê Gà không?','Có. Ca nô tạm dừng từ 17/7/2026 và được UBND xã Tân Thành cho chở khách trở lại từ giữa tháng 8/2026, chỉ chở tối đa 50% sức chở thiết kế, có biên phòng giám sát. Biển động thì ca nô có thể ngừng chạy, nên hỏi trước khi tới.'),
 ('Đi ca nô ra hải đăng Kê Gà bao nhiêu tiền?','Chưa có bảng giá chính thức. MoMo ghi khoảng 50.000 đ/người hai chiều; giá có thể khác khi thuê riêng hoặc chờ lâu trên đảo. Hỏi giá và giờ quay về trước khi lên ca nô.'),
 ('Vé tham quan hải đăng Kê Gà bao nhiêu?','Các nguồn ghi khác nhau: miễn phí (VinWonders 12/2025), 10.000 đ/người (INTOUR, MoMo), 15.000–35.000 đ/lượt (trang điểm đến MoMo). Chưa có giá chính thức.'),
 ('Có đi bộ ra hải đăng Kê Gà được không?','Một số bài báo nhắc khách đôi khi đi bộ khi nước ròng, nhưng sóng và dòng chảy có thể nguy hiểm. Nên đi ca nô đã đăng ký, không lội hay bơi ra đảo.'),
 ('Hải đăng Kê Gà cao bao nhiêu, có leo lên được không?','Theo Dân trí (2026), tháp cao 42,8 m, xây bằng đá hoa cương từ 1897–1899. Bên trong có cầu thang xoắn ốc 183 bậc lên đỉnh; khách thường được leo lên khi trạm mở cửa đón khách.'),
 ('Nên đi hải đăng Kê Gà tháng mấy?','Khoảng tháng 2–5 biển thường êm, nước xuống thấp lộ bãi đá. Cuối năm có gió mùa, sóng có thể lớn – xem dự báo trước khi đi.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('nui-ta-cu-phan-thiet','Núi Tà Cú'),('suoi-tien-mui-ne','Suối Tiên Mũi Né'),
        ('doi-cat-bay-mui-ne','Đồi cát bay Mũi Né'),('phan-thiet-thuoc-tinh-nao','Phan Thiết thuộc tỉnh nào'),
        ('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày')]
SRC = [('Dân trí – Ca nô ra hải đăng Kê Gà được hoạt động trở lại (17/8/2026: UBND xã Tân Thành, chở tối đa 50% sức chở, 5 ca nô/3 hộ, biên phòng giám sát, tháp cao 42,8 m)','https://dantri.com.vn/thoi-su/ca-no-ra-hai-dang-ke-ga-duoc-hoat-dong-tro-lai-20260817153832127.htm'),
       ('Dân trí – Dịch vụ ca nô đưa khách ra hải đăng Kê Gà tạm dừng (27/7/2026: dừng từ 17/7, cách bờ hơn 200 m, khoảng 6 quán ăn, bến tạm)','https://dantri.com.vn/du-lich/dich-vu-ca-no-dua-khach-ra-hai-dang-ke-ga-tam-dung-nhieu-tour-bi-huy-20260727141922246.htm'),
       ('VinWonders – Hải đăng Kê Gà (12/2025: xã Tân Thành – Lâm Đồng, miễn phí, 7:30–17:30, 183 bậc)','https://vinwonders.com/vi/wonderpedia/news/hai-dang-ke-ga/'),
       ('MoMo – Check-in mũi Kê Gà (cách Phan Thiết khoảng 30 km, ca nô 50.000 đ hai chiều, vé 10.000 đ, vườn thanh long 2 km, chuyến cuối sau 17:00)','https://momo.vn/blog/mui-ke-ga-c101dt845'),
       ('MoMo – Hải đăng Kê Gà (cách trung tâm 28,9 km, vé 15.000–35.000 đ/lượt)','https://www.momo.vn/du-lich-di-lai/diem-den/phan-thiet/hai-dang-ke-ga-112'),
       ('INTOUR – Bảng giá vé tham quan Bình Thuận (hải đăng Kê Gà 10.000 đ, dưới 1,2 m miễn phí)','https://intour.vn/kinh-nghiem-du-lich/update-bang-gia-ve-cac-diem-tham-quan-tai-binh-thuan-moi-nhat-1669.html'),
       ('Vietmap Travel – Hải đăng Kê Gà (11/2026: ca nô chạy lại 8/2026, mặc áo phao, không lội/bơi, tháng 3–5 biển êm)','https://vietmaptravel.vn/hai-dang-ke-ga.html')]
ABOUT = {"@type":"TouristAttraction","name":"Hải đăng Kê Gà","address":"Mũi Kê Gà, xã Tân Thành, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Ngọn hải đăng đá xây 1897–1899 trên đảo đá ngoài mũi Kê Gà, xã Tân Thành: ca nô chạy lại từ 8/2026, vé tham khảo, mùa biển êm, đường đi, lưu ý an toàn và điểm đi kèm.',
  link_from=['mui-ne-co-gi-choi','nui-ta-cu-phan-thiet','suoi-tien-mui-ne','phan-thiet-thuoc-tinh-nao'],
  plan_old='32. [ ] Mũi Kê Gà – hải đăng Kê Gà',
  plan_new='32. [x] Mũi Kê Gà – hải đăng Kê Gà – /blog/hai-dang-ke-ga/ (đăng 19/12/2026; xã Tân Thành; ca nô dừng 17/7, chạy lại 8/2026 theo Dân trí; vé hải đăng nguồn lệch miễn phí/10k/15–35k, ca nô 50k theo MoMo → ghi chưa chính thức; tháp 42,8 m theo Dân trí; khoảng cách Tà Cú–Kê Gà chưa có số chính thức; TN 4)')
print('broken:', check_links())
