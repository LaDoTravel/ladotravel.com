import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'bau-trang-doi-cat-trang'; DATE = '2026-12-19'
H1 = 'Bàu Trắng (đồi cát trắng) – “tiểu sa mạc” xã Hòa Thắng: vé, giá xe jeep, ATV, hồ sen, giờ đẹp và đường đi'
TITLE = 'Bàu Trắng – đồi cát trắng: vé, giá xe jeep, ATV, giờ đẹp, đường đi | LaDo'
DESC = ('Bàu Trắng (đồi cát trắng) ở thôn Hồng Lâm, xã Hòa Thắng, Lâm Đồng, cách trung tâm Phan Thiết khoảng 48 km: hai hồ Bàu Ông – Bàu Bà, '
        'vé vào khu đồi cát, giá xe jeep, ATV tham khảo 2026, giờ đẹp bình minh, mùa sen, đường đi và điểm đi kèm.')
LEDE = ('<strong>Bàu Trắng</strong> – hay <strong>đồi cát trắng</strong>, được gọi vui là “tiểu sa mạc Sahara” – là vùng đồi cát trắng mênh mông bao quanh '
        'hai hồ nước ngọt ở thôn Hồng Lâm, xã Hòa Thắng, tỉnh Lâm Đồng (huyện Bắc Bình, Bình Thuận cũ). Theo Báo Lâm Đồng (11/2025), từ trung tâm '
        'phường Phan Thiết đi khoảng 48 km; từ quốc lộ 1A ở Lương Sơn rẽ xuống khoảng 20 km. Khác với <a href="../doi-cat-bay-mui-ne/index.html">đồi cát bay Mũi Né</a> '
        'nằm sát đường, Bàu Trắng rộng và hoang sơ hơn: người ta đến từ lúc trời còn tối để ngắm bình minh trên đồi cát, đi xe jeep, ATV và dạo hồ sen.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Bàu Trắng có gì?'),('t3','Giá vé, giá xe jeep, ATV'),('t4','Giờ đẹp, mùa đẹp'),
       ('t5','Đường đi'),('t6','Lưu ý'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Thôn Hồng Lâm, xã Hòa Thắng, tỉnh Lâm Đồng (huyện Bắc Bình, Bình Thuận cũ) – đường ĐT716B</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 48 km từ trung tâm phường Phan Thiết (theo ĐT706); khoảng 20 – 25 km từ đồi cát bay Mũi Né; khoảng 20 km từ quốc lộ 1A ở Lương Sơn</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – đi theo QL28B xuống Lương Sơn rồi rẽ ĐT716, mất gần nửa ngày lái xe; nên ghép trong chuyến Đà Lạt – Mũi Né</td></tr>
<tr><td>Vé vào khu đồi cát</td><td>Có thu vé mở cổng vài chục nghìn đồng/người; các nguồn ghi lệch nhau (khoảng 15.000 – 50.000 đ), chưa có thông tin chính thức. Một số khu du lịch trong vùng miễn vé đồi cát khi đặt xe jeep/ATV trực tuyến</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; khách thường đến từ khoảng 5:00 sáng để ngắm bình minh, dịch vụ xe chạy đến chiều tối</td></tr>
<tr><td>Nên dành</td><td>Khoảng 2 – 3 tiếng tại chỗ; nửa ngày nếu tính cả đường đi từ Mũi Né</td></tr>
<tr><td>Giờ đẹp</td><td>Khoảng 5:30 – 7:00 sáng và 16:00 – 18:00 chiều; tránh 10:00 – 15:00 vì cát rất nóng</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – 4 trời quang, hợp đi xe và chụp ảnh; sen nở khoảng tháng 4 – 8 (các nguồn ghi lệch nhau)</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=B%C3%A0u+Tr%E1%BA%AFng+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên</strong>: đồi cát tự nhiên rộng lớn bao quanh hồ nước ngọt, cảnh hoang sơ hiếm có ở Việt Nam. Dịch vụ (xe jeep, ATV, quán nước) tập trung ở cổng và vài khu du lịch ven đường.</p>
<h2 id="t2">Bàu Trắng có gì?</h2><ul>
<li><strong>Hai hồ nước ngọt Bàu Ông – Bàu Bà:</strong> theo Báo Lâm Đồng, Bàu Trắng gồm 2 hồ nước ngọt lớn được ngăn đôi bởi một dải cát tự nhiên – Tiểu Hồ (Bàu Ông) và Đại Hồ (Bàu Bà). Nước hồ xanh giữa nền cát trắng là cảnh đặc trưng nhất ở đây.</li>
<li><strong>Đồi cát trắng:</strong> những triền cát trắng chạy dài, gió làm mặt cát gợn sóng và đổi hình liên tục. Đứng trên đỉnh đồi lúc bình minh nhìn xuống hồ là góc ảnh nổi tiếng nhất.</li>
<li><strong>Hồ sen:</strong> mùa sen (khoảng tháng 4 – 8) mặt hồ phủ lá sen, hoa hồng và trắng; có dịch vụ đi thuyền trên hồ sen.</li>
<li><strong>Xe jeep, ATV:</strong> đường lên đồi cát xa và dốc, phần lớn khách chọn đi xe jeep có tài xế hoặc ngồi sau xe ATV do tài xế lái.</li>
<li><strong>Trượt cát, cưỡi lạc đà, đà điểu:</strong> vài khu du lịch ven đường có thêm trò cưỡi lạc đà, đà điểu, trượt cát cho trẻ em.</li>
<li><strong>Đồi cát Trinh Nữ, đền Thiên Y A Na:</strong> đồi cát Trinh Nữ nằm về phía đông bắc Bàu Bà; đền Thiên Y A Na cách Bàu Bà khoảng 180 m về phía tây nam (theo Báo Lâm Đồng).</li>
</ul>
<h2 id="t3">Giá vé, giá xe jeep, ATV</h2>
<p>Giá do từng khu du lịch, hộ kinh doanh trong vùng tự đặt và thay đổi theo mùa. Bảng dưới đây lấy từ bảng giá công khai của các đơn vị và trang du lịch 2025–2026 – xem là <strong>tham khảo</strong>, luôn hỏi rõ giá tính theo xe hay theo người, chạy bao lâu, đi những điểm nào trước khi lên xe.</p>
<div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Vé mở cổng khu đồi cát</td><td>Khoảng 15.000 – 50.000 đ/người (nguồn lệch nhau); trẻ em thấp dưới 1,2 m thường miễn phí</td></tr>
<tr><td>Xe jeep có tài xế (6 – 8 khách)</td><td>Khoảng 500.000 – 800.000 đ/xe tùy lộ trình và số người</td></tr>
<tr><td>Xe ATV có tài xế (1 – 2 khách)</td><td>Khoảng 600.000 – 800.000 đ/xe một lượt ngắn; tour ATV dài hơn có nơi niêm yết 1.400.000 – 1.600.000 đ</td></tr>
<tr><td>Thuyền hồ sen</td><td>Khoảng 100.000 đ/người (nguồn 2025)</td></tr>
<tr><td>Cưỡi lạc đà</td><td>Khoảng 200.000 đ/người 15 phút (bảng giá một khu du lịch 2026)</td></tr>
<tr><td>Trượt cát</td><td>Khoảng 20.000 đ (nguồn 2025)</td></tr>
</tbody></table></div>
<ul><li>Giá xe jeep, ATV chênh khá nhiều giữa các nơi – so 2–3 chỗ trước khi chọn, ưu tiên nơi có bảng giá rõ ràng.</li>
<li>Đường ven biển từ Mũi Né có nhiều người mời chào tour jeep “ghép” giá rẻ đi cả đồi cát trắng, đồi cát đỏ, suối Tiên, làng chài; hỏi kỹ thời gian dừng ở Bàu Trắng.</li>
<li>Quanh khu đồi hầu như không có quán ăn, chủ yếu người bán nước rong – nên ăn sáng trước hoặc mang theo đồ ăn nhẹ.</li></ul>
<h2 id="t4">Giờ đẹp, mùa đẹp</h2><ul>
<li><strong>Bình minh (khoảng 5:30 – 7:00):</strong> cát mát, ánh sáng xiên làm nổi gợn cát, ít khách – đẹp nhất. Muốn kịp phải rời Mũi Né từ khoảng 4:30 – 5:00.</li>
<li><strong>Chiều (khoảng 16:00 – 18:00):</strong> nắng dịu, ngắm hoàng hôn trên đồi cát.</li>
<li><strong>Tránh 10:00 – 15:00:</strong> cát trắng phản chiếu nắng rất gắt và nóng, dễ say nắng, bỏng chân.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> trời quang, ít mưa, hợp đi xe địa hình và chụp ảnh; gió mạnh, cát bay nhiều.</li>
<li><strong>Mùa sen (khoảng tháng 4 – 8):</strong> hồ sen đẹp nhất; trời nóng, nên đi thật sớm.</li></ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ Mũi Né:</strong> đi theo đường ven biển ĐT716 về hướng đông bắc, qua đồi cát bay, Hòn Rơm; khoảng 20 – 25 km từ đồi cát bay.</li>
<li><strong>Từ trung tâm Phan Thiết:</strong> khoảng 48 km theo ĐT706 về hướng bắc (Báo Lâm Đồng).</li>
<li><strong>Từ quốc lộ 1A:</strong> tới Lương Sơn rẽ ĐT716 về hướng nam khoảng 20 km – tiện cho ai đi từ Nha Trang hoặc từ Đà Lạt xuống theo QL28B.</li>
<li><strong>Từ Đà Lạt:</strong> nên đi trong chuyến “núi – biển” nhiều ngày, xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a>; cần xe đưa đón thì xem <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</li>
<li><strong>Phương tiện:</strong> xe máy, ô tô tự lái hoặc taxi đều tới được cổng; vào sâu trong đồi cát thì đi xe jeep, ATV của các đơn vị dịch vụ hoặc đi bộ.</li>
</ul>
<h2 id="t6">Lưu ý</h2><ul>
<li><strong>Không tắm, bơi ở hồ:</strong> hồ Bàu Bà sâu, không có cứu hộ.</li>
<li><strong>Nắng và cát nóng:</strong> mang mũ rộng vành, kính râm, khăn che mặt, kem chống nắng, nhiều nước; đi giày thể thao hoặc dép bản rộng.</li>
<li><strong>Cát bay:</strong> cất điện thoại, máy ảnh trong túi kín, không thay ống kính trên đồi.</li>
<li><strong>Xe jeep, ATV:</strong> ngồi chắc, bám tay vịn, đội mũ bảo hiểm nếu được cấp; không cho trẻ nhỏ tự lái; nghe theo tài xế, không đòi chạy vào khu vực họ không đi.</li>
<li><strong>Đi đúng lối:</strong> đi theo đường mòn và khu vực khách tham quan, không leo những đồi quá cao, dốc đứng, không vào khu đất có rào.</li>
<li><strong>Giữ sạch đồi cát:</strong> mang rác về, không viết, khắc lên cát gần hồ.</li></ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Đền Thiên Y A Na</strong> – ngôi đền nhỏ cách Bàu Bà khoảng 180 m về phía tây nam (Báo Lâm Đồng); ghé ngay khi dạo hồ.</li>
<li><strong>Đồi cát Trinh Nữ</strong> – đồi cát nằm về phía đông bắc Bàu Bà, cảnh hoang sơ, ít người hơn.</li>
<li><strong>Đồi cát bay Mũi Né (đồi cát đỏ)</strong> – cát vàng cam, trượt cát, ngắm hoàng hôn; khoảng 20 – 25 km về phía tây nam. Xem <a href="../doi-cat-bay-mui-ne/index.html">đồi cát bay Mũi Né</a>.</li>
<li><strong>Làng chài, suối Tiên Mũi Né</strong> – trên đường ven biển về Phan Thiết, ghép được trong cùng buổi. Xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>.</li>
</ul>
'''
FAQ = [
 ('Bàu Trắng ở đâu, thuộc xã nào?','Bàu Trắng ở thôn Hồng Lâm, xã Hòa Thắng, tỉnh Lâm Đồng (trước 7/2025 thuộc huyện Bắc Bình, Bình Thuận), cách trung tâm Phan Thiết khoảng 48 km và cách đồi cát bay Mũi Né khoảng 20–25 km.'),
 ('Đi Bàu Trắng có mất vé không?','Có thu vé mở cổng vào khu đồi cát, khoảng vài chục nghìn đồng/người; các nguồn ghi lệch nhau (15.000–50.000 đ) và chưa có bảng giá chính thức. Xe jeep, ATV, thuyền hồ sen tính riêng.'),
 ('Thuê xe jeep ở Bàu Trắng bao nhiêu tiền?','Theo bảng giá các đơn vị 2025–2026, xe jeep có tài xế khoảng 500.000–800.000 đ/xe (6–8 khách); xe ATV có tài xế khoảng 600.000–800.000 đ/xe một lượt ngắn. Hỏi rõ thời gian, lộ trình trước khi đi.'),
 ('Bàu Trắng cách Mũi Né bao xa?','Khoảng 20–25 km từ đồi cát bay Mũi Né theo đường ven biển ĐT716 về hướng đông bắc, khoảng 30–45 phút đi xe tùy điểm xuất phát.'),
 ('Đi Bàu Trắng lúc mấy giờ đẹp nhất?','Sáng sớm khoảng 5:30–7:00 để ngắm bình minh hoặc chiều 16:00–18:00. Tránh 10:00–15:00 vì cát trắng phản nắng rất nóng.'),
 ('Bàu Trắng có được tắm hồ không?','Không nên. Hồ Bàu Bà sâu, không có cứu hộ. Chỉ nên ngắm cảnh, đi thuyền hồ sen của đơn vị dịch vụ.'),
 ('Nên đi Bàu Trắng hay đồi cát bay?','Đồi cát bay gần, tiện ghé nhanh để trượt cát. Bàu Trắng xa hơn nhưng rộng, hoang sơ, có hồ nước và hồ sen, hợp đi xe jeep, ATV và ngắm bình minh. Có thời gian nên đi cả hai.'),
]
READ = [('doi-cat-bay-mui-ne','Đồi cát bay Mũi Né'),('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('mui-ne-thuoc-tinh-nao','Mũi Né thuộc tỉnh nào'),
        ('nui-ta-cu-phan-thiet','Núi Tà Cú'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),
        ('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né')]
SRC = [('Báo Lâm Đồng – Ghé thăm “tiểu sa mạc Sahara” của tỉnh Lâm Đồng (23/11/2025: thôn Hồng Lâm, xã Hòa Thắng; cách Phan Thiết 48 km, Lương Sơn 20 km; Bàu Ông, Bàu Bà, đồi cát Trinh Nữ, đền Thiên Y A Na)','https://baolamdong.vn/ghe-tham-tieu-sa-mac-sahara-cua-tinh-lam-dong-404587.html'),
       ('Bàu Trắng U&amp;Me – Bảng giá (2026: ô tô địa hình, ATV, lạc đà; địa chỉ ĐT716B, xã Hòa Thắng)','https://www.bautrangyoume.vn/bang-gia/'),
       ('Vietnam Airlines – Đồi cát trắng (khoảng cách tới đồi cát đỏ 20–25 km, giá jeep, ATV tham khảo, giờ đẹp, lưu ý)','https://www.vietnamairlines.com/gr/vi/plan-book/travel/travel-guide/doi-cat-trang'),
       ('VinWonders – Bàu Trắng Mũi Né (7/2025: trượt cát, thuyền hồ sen, jeep tham khảo, giờ đẹp)','https://vinwonders.com/vi/wonderpedia/news/bau-trang-mui-ne/'),
       ('MoMo – Bàu Trắng Mũi Né (vé mở cổng từ 15.000 đ)','https://www.momo.vn/du-lich-di-lai/diem-den/phan-thiet/bau-trang-mui-ne-113')]
ABOUT = {"@type":"TouristAttraction","name":"Bàu Trắng (đồi cát trắng)","address":"Thôn Hồng Lâm, xã Hòa Thắng, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đồi cát trắng bao quanh hai hồ Bàu Ông – Bàu Bà ở xã Hòa Thắng, cách Phan Thiết khoảng 48 km: vé mở cổng, giá xe jeep, ATV tham khảo 2026, giờ đẹp bình minh, mùa sen, đường đi và điểm đi kèm.',
  link_from=['doi-cat-bay-mui-ne','mui-ne-co-gi-choi','mui-ne-thuoc-tinh-nao','lich-trinh-da-lat-mui-ne-5-ngay'],
  plan_old='30. [ ] Đồi cát Bàu Trắng',
  plan_new='30. [x] Đồi cát Bàu Trắng – /blog/bau-trang-doi-cat-trang/ (đăng 19/12/2026; thôn Hồng Lâm, xã Hòa Thắng theo Báo Lâm Đồng 11/2025; vé mở cổng nguồn lệch 15–50k → ghi khoảng, chưa chính thức; jeep/ATV theo bảng giá U&Me 2026 + VNA; khoảng cách Đà Lạt chưa có số chính thức; TN 5)')
print('broken:', check_links())
