import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_DAP
SLUG = 'thue-xe-dap-da-lat'; DATE = '2026-12-13'
H1 = 'Thuê xe đạp Đà Lạt 2026 – giá theo giờ, xe đạp đôi quanh hồ Xuân Hương, xe đạp điện, tour xe đạp và nơi thuê'
TITLE = 'Thuê xe đạp Đà Lạt 2026: giá, xe đạp đôi hồ Xuân Hương, nơi thuê | LaDo'
DESC = ('Thuê xe đạp Đà Lạt 2026: xe đạp đơn quanh hồ Xuân Hương khoảng 30.000–50.000 đ/giờ, xe đạp đôi khoảng 60.000–80.000 đ/giờ, '
        'xe thể thao khoảng 120.000–150.000 đ/ngày; cung đường bằng phẳng, xe đạp điện, tour xe đạp địa hình, cọc và giấy tờ – kèm nơi thuê để gọi thẳng.')
LEDE = ('<strong>Thuê xe đạp Đà Lạt</strong> là cách nhẹ nhàng nhất để dạo quanh <strong>hồ Xuân Hương</strong> buổi sáng sớm hay chiều tối – không cần bằng lái, '
        'không tốn xăng, giá chỉ vài chục nghìn đồng mỗi giờ. Nhưng Đà Lạt là thành phố đồi dốc: ra khỏi khu hồ là gặp dốc dài. '
        'Bài này tổng hợp giá thuê 2026 theo giờ và theo ngày, xe đạp đôi, xe đạp điện, những cung đường hợp sức, tour xe đạp địa hình và danh sách nơi thuê để bạn gọi trực tiếp.')
TOC = [('t1','Giá thuê xe đạp Đà Lạt 2026'),('t2','Thuê xe đạp đôi quanh hồ Xuân Hương'),('t3','Cung đường đạp xe hợp sức'),
       ('t4','Thuê xe đạp điện'),('t5','Tour xe đạp địa hình'),('t6','Giấy tờ, cọc và kiểm tra xe'),('t7','Kinh nghiệm đạp xe ở Đà Lạt'),
       ('t8','Nơi thuê xe đạp ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Xem thêm: <a href="../thue-xe-khong-can-bang-lai-da-lat/index.html">thuê xe không cần bằng lái</a>, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>, <a href="../thue-xe-dien-da-lat/index.html">thuê xe điện Đà Lạt</a>.</p>
<h2 id="t1">Giá thuê xe đạp Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe / nơi thuê</th><th>Giá tham khảo</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Xe đạp đơn ở các quầy quanh hồ Xuân Hương</td><td>Khoảng 30.000–50.000 đ/giờ</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Xe đạp đôi quanh hồ Xuân Hương</td><td>Khoảng 60.000–80.000 đ/giờ</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Xe đạp thể thao – C9bikes</td><td>50.000 đ/2 giờ · 70.000 đ/4 giờ · 120.000 đ/6 giờ · 150.000 đ/ngày</td><td>Decathlon (cập nhật 1/2026)</td></tr>
<tr><td>Xe đạp leo núi – Dalat Mountain Bike Rental</td><td>60.000 đ/2 giờ · 120.000 đ/ngày (giá khách Việt)</td><td>Decathlon (cập nhật 1/2026)</td></tr>
<tr><td>Xe đạp phố thường, thuê theo ngày</td><td>Khoảng 70.000–90.000 đ/ngày mùa thấp điểm, 100.000–150.000 đ/ngày mùa cao điểm</td><td>Bikesbooking</td></tr>
<tr><td>Xe đạp trợ lực điện, xe leo núi giảm xóc toàn phần</td><td>Khoảng 150.000–250.000 đ/ngày</td><td>Bikesbooking</td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ các nguồn ghi trong bảng, chỉ để tham khảo – hỏi lại cửa hàng trước khi thuê. Mùa cao điểm (khoảng tháng 11 đến tháng 4, nhất là cuối tháng 12, tháng 1 và Tết) giá thường cao hơn và xe tốt hay hết sớm.</p>
<ul><li><strong>Đi dạo 1–2 giờ quanh hồ:</strong> thuê ngay ở quầy ven hồ là tiện nhất, trả tiền theo giờ.</li>
<li><strong>Đi nửa ngày đến cả ngày:</strong> thuê ở cửa hàng xe đạp (danh sách ở <a href="#t8">cuối bài</a>) – xe thể thao có nhiều số, phanh tốt, leo dốc nhẹ hơn hẳn xe phố.</li>
<li><strong>Thuê nhiều ngày:</strong> một số nơi cho thuê theo tuần – gọi hỏi giá riêng.</li></ul>

<h2 id="t2">Thuê xe đạp đôi quanh hồ Xuân Hương</h2>
<p>Xe đạp đôi (hai yên, hai bàn đạp) là lựa chọn quen thuộc của các cặp đôi ở <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>. Các quầy quanh hồ cho thuê xe đơn và xe đôi theo giờ. Một vòng hồ dài khoảng <strong>5 km</strong>, đạp thong thả mất khoảng <strong>25–30 phút</strong> (đi bộ khoảng 1 giờ 15 phút) – thuê 1 giờ là đủ một vòng có dừng chụp ảnh.</p>
<ul><li><strong>Giờ đẹp:</strong> sáng sớm, khi mặt hồ còn sương và đường vắng; hoặc chiều tối trước khi lên <a href="../cho-dem-da-lat/index.html">chợ đêm Đà Lạt</a>.</li>
<li><strong>Đoạn đường:</strong> đường ven hồ tương đối bằng phẳng so với phần còn lại của thành phố nhưng vẫn có xe máy, ô tô – đi sát lề phải, không đạp hàng hai, hàng ba.</li>
<li><strong>Xe đôi khó phanh và khó quay đầu hơn xe đơn:</strong> người ngồi trước điều khiển và phanh, người sau chỉ đạp; thử một đoạn ngắn trước khi ra đường lớn.</li>
<li>Muốn đạp xe giữa rừng thông, hoa mà không lẫn với xe máy: <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest – Hoa Trong Rừng</a> ở Tà Nung có dịch vụ xe đạp dạo trong khu, khoảng 20.000 đ/15 phút (theo Decathlon, 1/2026).</li></ul>

<h2 id="t3">Cung đường đạp xe hợp sức</h2>
<div class="tblwrap"><table><thead><tr><th>Cung đường</th><th>Độ khó</th><th>Gợi ý</th></tr></thead><tbody>
<tr><td>Vòng hồ Xuân Hương (khoảng 5 km)</td><td>Dễ – tương đối bằng phẳng</td><td>Ai cũng đi được, kể cả xe đôi; qua quảng trường Lâm Viên, <a href="../vuon-hoa-thanh-pho-da-lat/index.html">Vườn hoa thành phố</a></td></tr>
<tr><td>Hồ – đường Trần Phú, Lê Đại Hành – khu chợ Đà Lạt</td><td>Dễ đến vừa, vài đoạn dốc ngắn</td><td>Kết hợp ăn sáng, cà phê trong phố; dắt bộ đoạn dốc nếu mệt</td></tr>
<tr><td>Hồ Xuân Hương – <a href="../ga-da-lat/index.html">ga Đà Lạt</a> (khoảng 1 km)</td><td>Vừa – có dốc</td><td>Ghé ga cổ rồi quay về hồ</td></tr>
<tr><td>Ra <a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a></td><td>Khó – dốc dài, đường chung với ô tô</td><td>Chỉ dành cho người quen đạp đường đèo, xe thể thao nhiều số; người mới nên đi tour có xe hỗ trợ</td></tr>
<tr><td>Đường đất, rừng thông ngoại ô (tuyến tour)</td><td>Khó – địa hình, đường mòn</td><td>Đi tour có người dẫn (xem <a href="#t5">tour xe đạp</a>)</td></tr>
</tbody></table></div>
<p class="note">Các đoạn bằng phẳng được gợi ý: quanh hồ, đường Trần Phú, Lê Đại Hành và khu chợ Đêm (Let's Fly Travel, 8/2026). Khoảng cách vòng hồ và thời gian đạp theo Vietnamtourism (cập nhật 11/2026).</p>

<h2 id="t4">Thuê xe đạp điện</h2>
<p>Xe đạp điện, xe đạp trợ lực điện giúp đỡ mệt hơn nhiều khi gặp dốc. Ít cửa hàng có sẵn nên nên gọi hỏi trước. Theo Decathlon (1/2026), một nơi cho thuê xe điện ở đường Nguyên Tử Lực có giá từ khoảng 35.000 đ/giờ; xe trợ lực điện thuê theo ngày khoảng 150.000–250.000 đ (Bikesbooking).</p>
<ul><li><strong>Đội mũ bảo hiểm</strong> khi đi xe đạp điện – đây là quy định bắt buộc.</li>
<li>Pin hao nhanh khi leo dốc dài và khi chở nặng; sạc đầy và hỏi xe đi được bao xa trước khi đi xa.</li>
<li>Xe đạp điện không cần bằng lái. Muốn xe máy điện hoặc ô tô điện VF3, xem <a href="../thue-xe-dien-da-lat/index.html">thuê xe điện Đà Lạt</a> (ô tô điện vẫn cần bằng B).</li></ul>

<h2 id="t5">Tour xe đạp địa hình</h2>
<p>Đà Lạt có nhiều tour xe đạp leo núi (mountain bike) đi rừng thông, đường đất và làng quanh thành phố. Tour thường gồm xe, mũ bảo hiểm, người dẫn đường, nước uống và đưa đón khách sạn. Ví dụ:</p>
<ul><li><strong>Tuyến “Crazy 8”</strong> của Phat Tire Ventures: khoảng 37 km, 4–5 giờ, có đường đất và đường mòn hẹp, leo từ khoảng 1.500 m lên khoảng 1.650 m; gồm hướng dẫn viên, xe, mũ, găng tay, ăn trưa dã ngoại, giấy phép vào rừng, đưa đón khách sạn (theo trang đặt tour Magpie).</li>
<li><strong>Bắc Đà Lạt</strong> khoảng 22 km có leo dốc, nhìn về dãy Langbiang; tuyến xuyên rừng thông khoảng 33 km; và tour nhiều ngày đạp xe từ Đà Lạt xuống Mũi Né hoặc Nha Trang (Decathlon, 1/2026).</li>
<li>C9bikes cũng có tour xe đạp quanh Đà Lạt (xem <a href="#t8">danh sách</a>).</li></ul>
<p>Giá tour khác nhau theo tuyến, số người và loại xe – hỏi trực tiếp đơn vị. Tuyến địa hình đòi hỏi sức khỏe tốt và đã quen đạp xe; người mới nên chọn tuyến ngắn hoặc tour có xe hỗ trợ đi kèm. Muốn trải nghiệm nhẹ hơn, xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</p>

<h2 id="t6">Giấy tờ, cọc và kiểm tra xe</h2>
<ul><li><strong>Giấy tờ:</strong> thuê theo giờ ở quầy ven hồ thường đơn giản; thuê theo ngày ở cửa hàng có thể yêu cầu căn cước công dân. Theo Decathlon (1/2026), C9bikes yêu cầu căn cước và đặt cọc 1.500.000 đ – hỏi rõ mức cọc và cách hoàn cọc khi gọi.</li>
<li><strong>Kiểm tra trước khi đi:</strong> phanh trước – sau, lốp, xích, đèn (nếu đi tối), chiều cao yên vừa người. Chụp ảnh xe lúc nhận để tránh tranh cãi trầy xước.</li>
<li><strong>Hỏi rõ:</strong> giờ trả xe, điểm trả, có kèm khóa xe, mũ bảo hiểm, áo mưa không.</li></ul>

<h2 id="t7">Kinh nghiệm đạp xe ở Đà Lạt</h2>
<ul><li><strong>Đừng ước lượng theo bản đồ:</strong> 3 km ở Đà Lạt có thể là 3 km dốc. Gặp dốc dài, xuống dắt bộ là bình thường.</li>
<li><strong>Xuống dốc:</strong> rà đều cả hai phanh từ sớm, không thả trôi; trời mưa đường trơn – giảm tốc nhiều hơn.</li>
<li><strong>Thời tiết:</strong> mùa mưa (khoảng tháng 5–10) chiều hay mưa – đạp buổi sáng. Sáng sớm lạnh, nên mặc áo khoác mỏng, găng tay. Xem <a href="../../thoi-tiet-da-lat/index.html">thời tiết Đà Lạt 14 ngày tới</a>.</li>
<li><strong>Đi tối:</strong> phải có đèn trước, đèn sau hoặc áo phản quang; nhiều đoạn quanh hồ khá tối.</li>
<li><strong>Trẻ nhỏ, người lớn tuổi:</strong> chỉ nên đi vòng hồ. Các điểm xa (thác, đồi chè, <a href="../san-may-da-lat/index.html">săn mây</a>) nên đi <a href="../thue-xe-o-to-da-lat/index.html">ô tô có tài xế</a> hoặc tour.</li></ul>

<h2 id="t8">Nơi thuê xe đạp ở Đà Lạt</h2>
<p>Các cửa hàng xe đạp có trên Google Maps (khảo sát 10/2026). Gọi hỏi giá, loại xe và lịch trống trước – nhất là cuối tuần, lễ, Tết. Thuê xe đạp đôi theo giờ thì ra thẳng các quầy ven hồ Xuân Hương.</p>
''' + table(XE_DAP) + '''
<p>Ngoài ra, theo Decathlon (1/2026), các đơn vị tour xe đạp địa hình gồm <strong>Phat Tire Ventures</strong> (109 Nguyễn Văn Trỗi, 0927 798 937) và <strong>Dalat Adventure Tours</strong> (224/1 Yersin, 0984 837 128) – LaDo chưa kiểm tra số sao trên Google Maps của hai đơn vị này. Tìm thêm trên Google Maps với từ khóa “thuê xe đạp Đà Lạt”, “xe đạp đôi hồ Xuân Hương”, “Dalat bike tour”.</p>
'''
FAQ = [
 ('Thuê xe đạp ở Đà Lạt giá bao nhiêu?','Giá tham khảo 2026: xe đạp đơn ở các quầy quanh hồ Xuân Hương khoảng 30.000–50.000 đồng/giờ; xe thể thao ở cửa hàng khoảng 120.000–150.000 đồng/ngày (ví dụ C9bikes 50.000 đồng/2 giờ, 150.000 đồng/ngày theo Decathlon 1/2026); xe trợ lực điện khoảng 150.000–250.000 đồng/ngày.'),
 ('Thuê xe đạp đôi ở hồ Xuân Hương giá bao nhiêu?','Khoảng 60.000–80.000 đồng/giờ (Let\'s Fly Travel, 8/2026), thuê ở các quầy ven hồ. Một vòng hồ khoảng 5 km, đạp thong thả mất khoảng 25–30 phút.'),
 ('Thuê xe đạp ở Đà Lạt ở đâu?','Thuê theo giờ ở các quầy quanh hồ Xuân Hương; thuê theo ngày hoặc tuần ở cửa hàng xe đạp như C9bikes, Lá Station, Thuê xe đạp Đà Lạt (đường Hồ Tùng Mậu), Dalat Mountain Bike Rental – bài có bảng số điện thoại và số sao Google Maps.'),
 ('Đạp xe ở Đà Lạt có mệt không?','Quanh hồ Xuân Hương và vài đường trong phố (Trần Phú, Lê Đại Hành) khá dễ. Ra khỏi khu trung tâm là dốc dài, chỉ hợp người quen đạp và xe thể thao nhiều số; người mới nên thuê xe đạp điện hoặc đi tour có xe hỗ trợ.'),
 ('Thuê xe đạp có cần đặt cọc không?','Tùy nơi. Thuê theo giờ ở quầy ven hồ thường đơn giản; thuê theo ngày ở cửa hàng có thể cần căn cước công dân và tiền cọc – ví dụ C9bikes yêu cầu cọc 1.500.000 đồng theo Decathlon (1/2026).'),
 ('Ở Đà Lạt có tour xe đạp không?','Có. Một số đơn vị tổ chức tour xe đạp địa hình qua rừng thông, đường đất, ví dụ tuyến khoảng 37 km trong 4–5 giờ, gồm xe, mũ, người dẫn và đưa đón khách sạn; có cả tour nhiều ngày đạp xe từ Đà Lạt xuống Mũi Né, Nha Trang. Giá tùy tuyến, hỏi trực tiếp đơn vị.'),
 ('Đi xe đạp điện ở Đà Lạt có cần bằng lái không?','Không cần bằng lái, nhưng phải đội mũ bảo hiểm. Xe máy điện loại lớn và ô tô điện thì cần bằng – xem bài thuê xe không cần bằng lái.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-khong-can-bang-lai-da-lat','Thuê xe Đà Lạt không cần bằng lái'),
        ('thue-xe-may-da-lat','Thuê xe máy Đà Lạt: giá, thủ tục, bằng lái'),('thue-xe-dien-da-lat','Thuê xe điện Đà Lạt'),
        ('ho-xuan-huong-da-lat','Hồ Xuân Hương Đà Lạt'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Decathlon – Điểm thuê xe đạp Đà Lạt (đăng 8/2025, cập nhật 1/2026)','https://www.decathlon.vn/blog/thue-xe-dap-da-lat/'),
       ("Let's Fly Travel – Di chuyển nội thành Đà Lạt: thuê xe máy, taxi, xe đạp (8/2026)",'https://letsflytravel.vn/di-chuyen-noi-thanh-da-lat'),
       ('Vietnamtourism – Quảng trường Lâm Viên và hồ Xuân Hương (cập nhật 11/2026)','https://www.vietnamtourism.com/vi/quang-truong-lam-vien-va-ho-xuan-huong-o-a-lat-huong-dan-ay'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát Google Maps 21/10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('Bikesbooking – Rent a bicycle in Da Lat (giá theo mùa)','https://bikesbooking.com/en/rent-a-bicycle-in-Da-Lat'),
       ('Magpie – Crazy 8 Mountain Bike Tour from Dalat (Phat Tire Ventures)','https://magpie.travel/things-to-do/crazy-8-mountain-bike-tour-from-dalat/111530a7-bd53-438b-969b-c09924cbc941')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Xe đạp đơn quanh hồ Xuân Hương khoảng 30.000–50.000 đ/giờ, xe đạp đôi khoảng 60.000–80.000 đ/giờ, xe thể thao khoảng 150.000 đ/ngày; cung đường bằng phẳng, xe đạp điện, tour địa hình – kèm nơi thuê để gọi thẳng.',
            link_from=['thue-xe-khong-can-bang-lai-da-lat','ho-xuan-huong-da-lat','thue-xe-may-da-lat'],
            plan_old='- [ ] thue-xe-dap-da-lat – "thuê xe đạp đà lạt": cung đường quanh hồ Xuân Hương, giá, nơi thuê, tour xe đạp',
            plan_new='- [x] thue-xe-dap-da-lat – "thuê xe đạp đà lạt" (phụ: giá, xe đạp đôi hồ Xuân Hương, ở đâu, có mệt không, cọc, tour xe đạp, xe đạp điện) (13/12/2026) – Phat Tire Ventures, Dalat Adventure Tours lấy từ Decathlon, chưa kiểm Google Maps: vòng Chrome nên kiểm và thêm vào danh bạ')
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Thuê xe đạp</a></h3><p>Xe đạp đôi quanh hồ Xuân Hương, giá theo giờ và ngày, xe đạp điện, tour xe đạp địa hình.</p></div>' + tab)
    open(p, 'w').write(s)
print('broken:', check_links())
