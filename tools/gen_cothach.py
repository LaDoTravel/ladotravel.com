import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'bai-da-bay-mau-co-thach'; DATE = '2026-12-20'
H1 = 'Bãi đá bảy màu Cổ Thạch – bãi đá cuội nhiều màu và mùa rêu xanh ở Liên Hương: mùa đẹp, giờ đẹp, đường đi và lưu ý'
TITLE = 'Bãi đá bảy màu Cổ Thạch 2026: mùa rêu, giờ đẹp, đường đi | LaDo'
DESC = ('Bãi đá bảy màu Cổ Thạch (bãi đá Cà Dược), xã Liên Hương, Lâm Đồng (Tuy Phong, Bình Thuận cũ): bãi đá cuội nhiều màu, mùa rêu xanh sau Tết đến tháng 4, '
        'giờ nước ròng, chùa Cổ Thạch, đường đi, lưu ý trơn trượt, rác và điểm đi kèm.')
LEDE = ('<strong>Bãi đá bảy màu Cổ Thạch</strong> – người địa phương gọi là <strong>bãi đá Cà Dược</strong> – nằm trên bãi biển Cổ Thạch, '
        '<strong>xã Liên Hương, tỉnh Lâm Đồng</strong> (huyện Tuy Phong, Bình Thuận cũ), cách Phan Thiết khoảng 100 km về phía bắc theo quốc lộ 1. '
        'Dọc bờ là hàng vạn viên đá cuội tròn nhẵn đủ sắc nâu, vàng, tím, xanh lục, được sóng gió mài qua hàng nghìn năm; sau Tết, rêu xanh phủ lên các bãi đá '
        'khi nước ròng tạo nên cảnh rất riêng. Phía trên là chùa Cổ Thạch (chùa Hang) hơn 170 năm tuổi. Bãi đá được Báo Lâm Đồng nhắc là danh thắng cấp quốc gia, '
        'thuộc quần thể du lịch Bình Thạnh. Hợp ghép trong chuyến <a href="../mui-ne-co-gi-choi/index.html">Phan Thiết – Mũi Né</a> hoặc đi tiếp ra Cù Lao Câu.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Bãi đá bảy màu Cổ Thạch Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Bãi đá Cổ Thạch có gì?'),('t3','Mùa rêu xanh, giờ đẹp'),('t4','Vé, giờ mở cửa'),
       ('t5','Đường đi'),('t6','Lưu ý khi đi'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Bãi đá Cà Dược, bãi biển Cổ Thạch, xã Liên Hương, tỉnh Lâm Đồng (xã Bình Thạnh, huyện Tuy Phong, Bình Thuận cũ)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 100 km về phía bắc Phan Thiết (Báo Lâm Đồng, Nhân Dân); khoảng 300 km từ TP.HCM (Vietnam Tourism)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – nên ghép trong chuyến Đà Lạt – Phan Thiết – Mũi Né nhiều ngày</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – các bài báo 2025–2026 không nhắc vé vào bãi; có thể mất phí gửi xe</td></tr>
<tr><td>Giờ mở cửa</td><td>Bãi biển ngoài trời, chưa có giờ chính thức; nên đi lúc bình minh hoặc chiều muộn khi nước ròng</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1,5 – 2 tiếng cho bãi đá và chùa Cổ Thạch; nửa ngày nếu đi thêm Cù Lao Câu là cả ngày</td></tr>
<tr><td>Mùa đẹp</td><td>Rêu xanh: sau Tết đến khoảng tháng 4, đẹp nhất giữa tháng 3 (Vietnam Tourism); tránh tháng 7 – 8 mưa nhiều, biển động (Mia.vn)</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên</strong>: bãi đá cuội, rêu biển và sóng là cảnh tự nhiên nguyên bản; hạ tầng du lịch còn đơn giản (Báo Lâm Đồng 4/2026 nhận xét dịch vụ còn tự phát).</p>
<h2 id="t2">Bãi đá Cổ Thạch có gì?</h2><ul>
<li><strong>Bãi đá cuội “bảy màu”:</strong> những viên đá tròn nhẵn với vô số sắc độ từ nâu, vàng, tím đến xanh lục (Nhân Dân 6/2026) trải dài trên bãi biển khoảng 1 km (Vietnam Tourism). Nắng sớm chiếu vào, đá ướt nước lấp lánh rõ màu nhất.</li>
<li><strong>Rêu xanh trên đá:</strong> theo mùa, rêu phủ các tảng đá và vũng nước khi triều rút – góc chụp nổi tiếng nhất của Cổ Thạch.</li>
<li><strong>Chùa Cổ Thạch (chùa Hang):</strong> xây năm 1835 bởi Thiền sư Bửu Tạng (Vietnam Tourism), nằm trên sườn núi cao khoảng 64 m so với mực nước biển, trong quần thể hang đá hơn 2.000 m²; còn lưu giữ hoành phi, câu đối, đại hồng chung từ đầu thế kỷ XIX (Báo Lâm Đồng 4/2026). Từ bãi đá có thể đi lên chùa, lăng Ông Nam Hải, đình Bình An.</li>
<li><strong>Làng chài ven biển:</strong> thuyền thúng, hải sản tươi; chợ Cổ Thạch và quán ăn gần đó.</li>
</ul>
<h2 id="t3">Mùa rêu xanh, giờ đẹp</h2><ul>
<li><strong>Sau Tết – tháng 4:</strong> rêu bám nhiều trên đá; <strong>giữa tháng 3</strong> thường là đỉnh mùa (Vietnam Tourism, Mia.vn). Ngoài mùa rêu vẫn ngắm được bãi đá nhiều màu.</li>
<li><strong>Canh nước ròng:</strong> rêu và đá chỉ lộ rõ khi thủy triều rút; bình minh hoặc hoàng hôn lúc nước ròng có ánh sáng đẹp nhất, màu phản chiếu trong vũng nước (Vietnam Tourism, Nhân Dân). Xem lịch thủy triều khu vực Phan Rí – Liên Hương trước khi đi.</li>
<li><strong>Tránh tháng 7 – 8:</strong> mưa nhiều, biển động (Mia.vn).</li>
<li><strong>Cuối tuần đông:</strong> Nhân Dân (6/2026) ghi cuối tuần có hàng nghìn người đến – đi ngày thường hoặc rất sớm để có bãi vắng.</li>
</ul>
<h2 id="t4">Vé, giờ mở cửa</h2><ul>
<li><strong>Vé:</strong> chưa có thông tin chính thức. Các bài của Báo Lâm Đồng, VOV, Nhân Dân năm 2025–2026 đều không nhắc vé vào bãi đá; khu vực do Tổ quản lý bãi đá Cà Dược thuộc Ban Quản lý du lịch Bình Thạnh khu vực Tuy Phong trông coi (VOV 7/2026). Mang ít tiền lẻ phòng khi gửi xe.</li>
<li><strong>Giờ:</strong> bãi biển ngoài trời, không có giờ chính thức; chùa Cổ Thạch là nơi thờ tự – ăn mặc kín đáo, giữ yên lặng.</li>
</ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ Phan Thiết:</strong> theo quốc lộ 1 về phía bắc khoảng 100 km tới khu vực Liên Hương – Bình Thạnh, rẽ ra biển Cổ Thạch.</li>
<li><strong>Từ TP.HCM:</strong> khoảng 300 km, có thể đi xe khách, tàu hỏa hoặc xe máy (Vietnam Tourism); Mia.vn ghi đi đường bộ mất khoảng 6 – 7 tiếng.</li>
<li><strong>Chỗ ở:</strong> Mia.vn gợi ý ở thị trấn gần đó, cách khoảng 20 phút chạy xe.</li>
<li><strong>Từ Đà Lạt:</strong> chưa có số km chính thức; xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a>. Cần xe đưa đón thì xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>.</li>
</ul>
<h2 id="t6">Lưu ý khi đi</h2><ul>
<li><strong>Đá rêu rất trơn:</strong> mang giày đế bám hoặc dép quai hậu, bước chậm, không chạy nhảy trên đá; trông kỹ trẻ nhỏ và người lớn tuổi (Mia.vn nhắc cẩn thận trượt ngã).</li>
<li><strong>Không đứng sát mép nước khi có sóng</strong>, theo dõi thủy triều lên để không bị kẹt ngoài bãi đá.</li>
<li><strong>Không nhặt đá mang về, không cạo rêu:</strong> bãi đá là danh thắng, cần giữ nguyên cho người đến sau.</li>
<li><strong>Mang rác về:</strong> VOV (7/2026) phản ánh rác biển và rác nhựa du khách bỏ lại vẫn tồn đọng ở bãi đá Cà Dược – xin đừng để thêm rác.</li>
<li><strong>Đồ cần mang:</strong> mũ, kem chống nắng, nước uống – bãi đá gần như không có bóng râm; túi chống nước cho điện thoại.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Chùa Cổ Thạch</strong> – ngay trên sườn núi sát bãi đá, đi bộ lên được (Báo Lâm Đồng).</li>
<li><strong>Cù Lao Câu (Hòn Cau)</strong> – đảo trong Khu bảo tồn biển Hòn Cau, xã Liên Hương, cách đất liền khoảng 10 km; tàu từ cảng Liên Hương mất khoảng 15 phút (Việt Nam News). Mùa rùa biển đẻ trứng khoảng tháng 4 – 10: không xả rác, theo hướng dẫn bảo tồn.</li>
<li><strong>Gành Son</strong> – gành đá đỏ ven biển xã Chí Công cũ (Tuy Phong), cách Phan Thiết khoảng 80 km (Mia.vn) – cùng trục quốc lộ 1, ước lượng khoảng 20 km phía nam Cổ Thạch (chưa có số chính thức).</li>
<li><strong>Đồi cát bay Mũi Né</strong> – trên đường về Phan Thiết; ước lượng khoảng 80 – 90 km. Xem <a href="../doi-cat-bay-mui-ne/index.html">đồi cát bay Mũi Né</a> và <a href="../bau-trang-doi-cat-trang/index.html">đồi cát Bàu Trắng</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Bãi đá bảy màu Cổ Thạch ở đâu, thuộc xã nào?','Bãi đá (bãi đá Cà Dược) nằm trên bãi biển Cổ Thạch, xã Liên Hương, tỉnh Lâm Đồng – trước 7/2025 là xã Bình Thạnh, huyện Tuy Phong, Bình Thuận; cách Phan Thiết khoảng 100 km về phía bắc.'),
 ('Mùa rêu xanh ở Cổ Thạch là tháng mấy?','Rêu thường xuất hiện từ sau Tết đến khoảng tháng 4, đẹp nhất giữa tháng 3 (Vietnam Tourism). Phải canh lúc nước ròng mới thấy rõ rêu trên đá.'),
 ('Đi bãi đá Cổ Thạch có mất vé không?','Chưa có thông tin chính thức. Các bài báo 2025–2026 không nhắc vé vào bãi đá; có thể mất phí gửi xe. Mang theo ít tiền lẻ.'),
 ('Mấy giờ đi Cổ Thạch đẹp nhất?','Bình minh hoặc chiều muộn khi thủy triều rút: đá và rêu lộ rõ, ánh sáng dịu, màu phản chiếu trong vũng nước. Trưa nắng gắt, bãi đá không có bóng râm.'),
 ('Bãi đá Cổ Thạch cách Đà Lạt bao xa?','Chưa có số km chính thức. Nên ghép trong chuyến Đà Lạt – Phan Thiết – Mũi Né nhiều ngày; từ Phan Thiết đi thêm khoảng 100 km về phía bắc.'),
 ('Có được nhặt đá ở Cổ Thạch mang về không?','Không nên. Bãi đá là danh thắng thiên nhiên, cần giữ nguyên; cũng đừng cạo rêu và nhớ mang rác về vì bãi đá đang bị rác tồn đọng (VOV 7/2026).'),
 ('Gần Cổ Thạch có gì chơi?','Chùa Cổ Thạch ngay trên núi sát bãi; Cù Lao Câu đi tàu khoảng 15 phút từ cảng Liên Hương; Gành Son ở Chí Công cũ; trên đường về có đồi cát Mũi Né, Bàu Trắng.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('bau-trang-doi-cat-trang','Đồi cát Bàu Trắng'),('doi-cat-bay-mui-ne','Đồi cát bay Mũi Né'),
        ('hai-dang-ke-ga','Hải đăng Kê Gà'),('phan-thiet-thuoc-tinh-nao','Phan Thiết thuộc tỉnh nào'),
        ('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày')]
SRC = [('Báo Lâm Đồng – Liên Hương: hành trình chạm vào thiên nhiên và tâm linh (7/4/2026: chùa Cổ Thạch hơn 170 năm, cao 64 m, hang đá hơn 2.000 m², khu du lịch Bình Thạnh, xã Liên Hương; bãi đá 7 màu danh thắng cấp quốc gia)','https://baolamdong.vn/lien-huong-hanh-trinh-cham-vao-thien-nhien-va-tam-linh-434732.html'),
       ('VOV – Cần xử lý dứt điểm lượng rác thu gom tại bãi đá 7 màu ở Lâm Đồng (14/7/2026: bãi đá Cà Dược, xã Liên Hương; Tổ quản lý thuộc BQL du lịch Bình Thạnh)','https://vov.vn/xa-hoi/can-xu-ly-dut-diem-luong-rac-thu-gom-tai-bai-da-7-mau-o-lam-dong-post1315088.vov'),
       ('Nhân Dân – Bãi biển Cổ Thạch với bờ biển trải đá 7 màu tự nhiên (17/6/2026: cách Phan Thiết khoảng 100 km, đẹp lúc bình minh/hoàng hôn khi nước rút, cuối tuần hàng nghìn người)','https://nhandan.vn/anh-kham-pha-bai-bien-co-kien-tao-dia-chat-doc-dao-bac-nhat-mien-trung-post969663.html'),
       ('Báo Lâm Đồng – Bãi đá Cà Dược, sắc màu của biển (28/9/2025)','https://baolamdong.vn/bai-da-ca-duoc-sac-mau-cua-bien-393538.html'),
       ('Báo Lâm Đồng – Huyền ảo đá bảy màu Cổ Thạch (13/2/2025)','https://baolamdong.vn/huyen-ao-da-bay-mau-co-thach-380439.html'),
       ('Vietnam Tourism – Cổ Thạch: bãi biển đá 7 màu (mùa rêu sau Tết – tháng 4, đẹp nhất giữa tháng 3; chùa xây 1835; cách TP.HCM 300 km; bãi dài khoảng 1 km)','https://vietnam.travel/vi/node/1519'),
       ('Mia.vn – Khám phá biển Cổ Thạch (7/2024: tháng 3 lý tưởng, tránh tháng 7–8, cẩn thận trơn trượt)','https://mia.vn/cam-nang-du-lich/kham-pha-bien-co-thach-dep-tua-tien-canh-tai-binh-thuan-12115'),
       ('Việt Nam News – Hòn Cau offers an unspoiled coastal escape in Lâm Đồng (cách bờ khoảng 10 km, tàu 15 phút từ cảng Liên Hương)','https://vietnamnews.vn/life-style/1783725/hon-cau-offers-an-unspoiled-coastal-escape-in-lam-dong.html'),
       ('Mia.vn – Gành Son (7/2025: xã Chí Công, cách Phan Thiết khoảng 80 km)','https://mia.vn/cam-nang-du-lich/ganh-son-binh-thuan-18876')]
ABOUT = {"@type":"TouristAttraction","name":"Bãi đá bảy màu Cổ Thạch","address":"Bãi biển Cổ Thạch, xã Liên Hương, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Bãi đá cuội nhiều màu và mùa rêu xanh trên biển Cổ Thạch, xã Liên Hương (Tuy Phong cũ): mùa rêu sau Tết – tháng 4, giờ nước ròng, chùa Cổ Thạch, đường đi, lưu ý và điểm đi kèm.',
  link_from=['mui-ne-co-gi-choi','bau-trang-doi-cat-trang','hai-dang-ke-ga','phan-thiet-thuoc-tinh-nao'],
  plan_old='34b. [ ] Bãi đá bảy màu Cổ Thạch (bãi đá Cà Dược)',
  plan_new='34b. [x] Bãi đá bảy màu Cổ Thạch (bãi đá Cà Dược) – /blog/bai-da-bay-mau-co-thach/ (đăng 20/12/2026; xã Liên Hương theo Báo Lâm Đồng 4/2026 + VOV 7/2026 – Bình Thạnh, Tuy Phong cũ; không nguồn nào nêu vé → ghi chưa chính thức; mùa rêu sau Tết–tháng 4 theo Vietnam Tourism; cách Phan Thiết 100 km; Gành Son/Mũi Né khoảng cách ước lượng; TN 5. Ghi chú: danh sách Đà Lạt gần cạn – Bích Câu, Minh Tâm chưa có nguồn)')
print('broken:', check_links())
