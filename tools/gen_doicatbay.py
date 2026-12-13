import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'doi-cat-bay-mui-ne'; DATE = '2026-12-13'
H1 = 'Đồi cát bay Mũi Né (đồi cát đỏ) – trượt cát, ngắm bình minh, giá thuê ván, xe jeep và giờ đẹp'
TITLE = 'Đồi cát bay Mũi Né: vé, giá thuê ván trượt, xe jeep, giờ đẹp | LaDo'
DESC = ('Đồi cát bay (đồi cát đỏ, đồi Hồng) ở phường Mũi Né, Lâm Đồng, cách trung tâm Phan Thiết khoảng 23–25 km: vào cửa miễn phí, '
        'giá thuê ván trượt, xe jeep, ATV tham khảo, giờ đẹp sáng sớm – chiều tà, lưu ý nắng nóng và điểm đi kèm.')
LEDE = ('<strong>Đồi cát bay Mũi Né</strong> – còn gọi là đồi cát đỏ, đồi cát vàng hay đồi Hồng – là dải đồi cát màu vàng cam nằm sát đường ven biển '
        'ở phường Mũi Né, tỉnh Lâm Đồng (TP Phan Thiết, Bình Thuận cũ), cách trung tâm Phan Thiết khoảng 23–25 km. Gió biển thổi liên tục làm '
        'mặt cát gợn sóng và đổi hình theo mùa, nên người ta gọi là “cát bay”. Vào cửa miễn phí; khách đến để trượt cát, chụp ảnh lúc bình minh '
        'hoặc hoàng hôn, và ghép với suối Tiên, làng chài trong nửa ngày.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Đồi cát bay có gì?'),('t3','Giá vé, giá thuê ván trượt, xe jeep'),('t4','Giờ đẹp, mùa đẹp'),
       ('t5','Đường đi'),('t6','Đồi cát bay hay Bàu Trắng?'),('t7','Lưu ý'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Ven đường ven biển ĐT716, phường Mũi Né, Lâm Đồng (TP Phan Thiết, Bình Thuận cũ)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 23–25 km từ trung tâm Phan Thiết (35–45 phút đi xe); khoảng 200 km từ TP.HCM</td></tr>
<tr><td>Vé vào cửa</td><td>Miễn phí (chỉ trả tiền gửi xe và dịch vụ thuê nếu dùng)</td></tr>
<tr><td>Giờ mở cửa</td><td>Bãi cát công cộng, không có cổng – chưa có thông tin chính thức về giờ; dịch vụ thuê ván, xe jeep hoạt động chủ yếu từ sáng sớm đến chiều tối</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1 – 1,5 tiếng</td></tr>
<tr><td>Giờ đẹp</td><td>Khoảng 5:30 – 7:30 sáng và 16:00 – 18:00 chiều; tránh 10:00 – 15:00 vì cát rất nóng</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=%C4%90%E1%BB%93i+c%C3%A1t+%C4%91%E1%BB%8F+M%C5%A9i+N%C3%A9+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: đồi cát tự nhiên do gió biển tạo thành, nhưng khu chân đồi khá đông hàng quán, xe dịch vụ. Muốn cảnh vắng và “sa mạc” hơn, hãy xem thêm mục <a href="#t6">so sánh với Bàu Trắng</a>.</p>
<h2 id="t2">Đồi cát bay có gì?</h2><ul>
<li><strong>Đồi cát vàng cam:</strong> màu cát ngả đỏ cam do có nhiều oxit sắt, đẹp nhất khi nắng xiên buổi sáng sớm hoặc chiều muộn. Gió liên tục thổi nên vết chân, vết trượt chỉ một lúc là bị xóa.</li>
<li><strong>Trượt cát:</strong> thuê tấm ván nhựa (mica) ngay chân đồi, leo lên sườn dốc rồi ngồi trượt xuống – trò chơi chính ở đây, trẻ em rất thích.</li>
<li><strong>Xe jeep, xe địa hình (ATV):</strong> có dịch vụ chở khách chạy lên đỉnh và quanh các đồi cát.</li>
<li><strong>Ngắm biển:</strong> từ đỉnh đồi nhìn ra biển Mũi Né và những rặng dừa ven đường.</li>
<li><strong>Chụp ảnh:</strong> nhiều người mang áo dài, váy màu sáng để chụp trên nền cát cam; có chỗ thuê trang phục và khu thay đồ đơn giản ở chân đồi.</li>
</ul>
<h2 id="t3">Giá vé, giá thuê ván trượt, xe jeep</h2>
<p>Đồi cát bay là nơi công cộng, <strong>không bán vé vào cửa</strong>. Giá dịch vụ do người dân và hộ kinh doanh tự đặt, các nguồn 2025–2026 ghi khá lệch nhau – xem là <strong>tham khảo</strong> và luôn hỏi giá trước khi dùng.</p>
<div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Giá tham khảo (nguồn 2025–2026)</th></tr></thead><tbody>
<tr><td>Vào cửa</td><td>Miễn phí</td></tr>
<tr><td>Thuê ván trượt cát</td><td>Khoảng 20.000 – 50.000 đ/tấm hoặc lượt</td></tr>
<tr><td>Xe ATV (địa hình)</td><td>Từ khoảng 300.000 đ/lượt cho 2 người</td></tr>
<tr><td>Xe jeep có tài xế</td><td>Khoảng 200.000 – 800.000 đ/xe tùy lộ trình và số người (2–6 người)</td></tr>
<tr><td>Thuê trang phục chụp ảnh</td><td>Khoảng 150.000 – 200.000 đ/bộ</td></tr>
</tbody></table></div>
<ul><li>Có nguồn ghi người cho thuê ván báo giá 100.000 – 150.000 đ với khách lạ – hỏi giá rõ, thỏa thuận trước khi nhận ván.</li>
<li>Gửi xe máy, ô tô ở bãi chân đồi có thu phí; nên chuẩn bị tiền lẻ.</li>
<li>Đi xe jeep, ATV: hỏi rõ thời gian chạy, lộ trình, giá tính theo xe hay theo người trước khi lên xe.</li></ul>
<h2 id="t4">Giờ đẹp, mùa đẹp</h2><ul>
<li><strong>Bình minh (khoảng 5:30 – 7:30):</strong> cát còn mát, ít người, ánh sáng xiên làm nổi gợn cát – đẹp nhất để chụp ảnh.</li>
<li><strong>Chiều tà (khoảng 16:00 – 18:00):</strong> ngắm hoàng hôn, nhưng đông khách hơn.</li>
<li><strong>Tránh 10:00 – 15:00:</strong> cát giữa trưa có thể nóng tới 50–60°C, đi chân trần rất dễ bỏng.</li>
<li><strong>Mùa:</strong> tháng 4 – 8 trời quang, nắng vàng, hợp trượt cát và chụp ảnh (tháng 4 – 5 nóng nhất năm); tháng 12 – 2 trời mát, ít nắng gắt, dễ chịu; khoảng tháng 9 – 12 hay có mưa nhưng vẫn đi được.</li></ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ trung tâm Phan Thiết:</strong> đi theo đường ven biển qua Hàm Tiến – làng chài Mũi Né, khoảng 23–25 km, 35–45 phút bằng xe máy, taxi hoặc xe công nghệ.</li>
<li><strong>Từ khu resort Mũi Né (Hàm Tiến):</strong> khoảng 15 phút đi xe.</li>
<li><strong>Từ TP.HCM:</strong> khoảng 200 km theo cao tốc; xem thêm <a href="../mui-ne-thuoc-tinh-nao/index.html">Mũi Né thuộc tỉnh nào và cách đi</a>.</li>
<li><strong>Từ Đà Lạt:</strong> ghép trong chuyến “núi – biển”, xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a> và <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</li>
</ul>
<h2 id="t6">Đồi cát bay hay Bàu Trắng?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Đồi cát bay (đồi cát đỏ)</th><th>Bàu Trắng (đồi cát trắng)</th></tr></thead><tbody>
<tr><td>Màu cát</td><td>Vàng cam, đỏ</td><td>Trắng, có hồ nước và hồ sen</td></tr>
<tr><td>Vị trí</td><td>Sát đường, gần khu resort Mũi Né</td><td>Xa hơn về phía đông bắc, ngoài khu Mũi Né</td></tr>
<tr><td>Hợp với</td><td>Ghé nhanh, trượt cát, trẻ em, ngắm hoàng hôn</td><td>Cảnh rộng như sa mạc, đi xe jeep/ATV, chụp ảnh</td></tr>
<tr><td>Thời gian</td><td>Khoảng 1 – 1,5 tiếng</td><td>Nửa buổi, tính cả đường đi</td></tr>
</tbody></table></div>
<p>Nếu chỉ có một buổi ở Mũi Né, đồi cát bay tiện hơn vì nằm ngay trên đường đi các điểm khác. Có thời gian, nên dậy sớm đi Bàu Trắng ngắm bình minh rồi về đồi cát bay buổi chiều.</p>
<h2 id="t7">Lưu ý</h2><ul>
<li><strong>Nắng và cát nóng:</strong> mang mũ, kính râm, khăn che mặt, kem chống nắng, nước uống; đi dép bản rộng hoặc giày dễ tháo.</li>
<li><strong>Cát bay:</strong> cất điện thoại, máy ảnh trong túi kín; không thay ống kính giữa đồi.</li>
<li><strong>Quần áo:</strong> cát đỏ dễ bám vào đồ màu sáng – nếu không chụp ảnh thì mặc đồ tối màu.</li>
<li><strong>Trượt cát:</strong> trượt ở sườn thoải, không trượt chồng người, trông trẻ nhỏ; ngồi vững, không lao đầu xuống trước.</li>
<li><strong>Xe jeep, ATV:</strong> bám chắc, đội mũ bảo hiểm nếu được cấp; không cho trẻ nhỏ tự lái.</li>
<li><strong>Giữ sạch đồi cát:</strong> mang rác về, không viết, khắc lên cát gần cây xanh, không đi vào khu đất tư có rào.</li></ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Làng chài Mũi Né</strong> – xem thuyền thúng, chợ cá buổi sáng; khoảng 2–3 km về phía Phan Thiết (ước lượng). Xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>.</li>
<li><strong>Suối Tiên</strong> – dòng suối nông giữa vách cát đỏ trắng, lội bộ được; khoảng 4–5 km về phía Phan Thiết (ước lượng).</li>
<li><strong>Hòn Rơm</strong> – bãi biển và khu nghỉ phía sau đồi cát; khoảng 5 phút đi xe.</li>
<li><strong>Núi Tà Cú</strong> – cáp treo, tượng Phật nằm 49 m; cách trung tâm Phan Thiết khoảng 30 km về phía tây nam, nên đi trong ngày khác. Xem <a href="../nui-ta-cu-phan-thiet/index.html">núi Tà Cú</a>.</li>
</ul>
'''
FAQ = [
 ('Đồi cát bay Mũi Né có mất vé không?','Không. Đồi cát bay là nơi công cộng, vào cửa miễn phí. Bạn chỉ trả tiền gửi xe và các dịch vụ thuê như ván trượt cát, xe jeep, ATV, trang phục chụp ảnh.'),
 ('Đồi cát bay Mũi Né ở đâu?','Ven đường ven biển ĐT716, phường Mũi Né, tỉnh Lâm Đồng (trước 7/2025 thuộc TP Phan Thiết, Bình Thuận), cách trung tâm Phan Thiết khoảng 23–25 km, cách khu resort Hàm Tiến khoảng 15 phút đi xe.'),
 ('Thuê ván trượt cát ở đồi cát bay bao nhiêu tiền?','Theo các nguồn 2025–2026, khoảng 20.000–50.000 đ mỗi tấm hoặc lượt. Có nơi báo giá cao hơn với khách lạ, nên hỏi giá và thỏa thuận trước.'),
 ('Đi đồi cát bay lúc mấy giờ đẹp nhất?','Sáng sớm khoảng 5:30–7:30 hoặc chiều 16:00–18:00. Tránh 10:00–15:00 vì cát rất nóng, có thể lên 50–60°C.'),
 ('Đồi cát bay và đồi cát đỏ có phải là một không?','Phải. Đồi cát bay ở Mũi Né còn được gọi là đồi cát đỏ, đồi cát vàng hay đồi Hồng. Đồi cát trắng là Bàu Trắng, nằm xa hơn về phía đông bắc.'),
 ('Nên đi đồi cát bay hay Bàu Trắng?','Đồi cát bay gần, tiện ghé nhanh để trượt cát và ngắm hoàng hôn. Bàu Trắng xa hơn nhưng rộng như sa mạc, có hồ nước, hợp đi xe jeep/ATV. Có thời gian thì đi cả hai.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('mui-ne-thuoc-tinh-nao','Mũi Né thuộc tỉnh nào'),
        ('nui-ta-cu-phan-thiet','Núi Tà Cú'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),
        ('phan-thiet-thuoc-tinh-nao','Phan Thiết thuộc tỉnh nào'),('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né')]
SRC = [('VinWonders – Đồi cát Mũi Né (7/2025: tên gọi khác, phường Mũi Né, cách Phan Thiết khoảng 23 km, vào cửa miễn phí, mùa đẹp)','https://vinwonders.com/vi/wonderpedia/news/doi-cat-mui-ne/'),
       ('Vietnam Airlines – Đồi cát Mũi Né (ĐT716, cách Phan Thiết 25 km, giá ván trượt, ATV, jeep, trang phục tham khảo, lưu ý)','https://www.vietnamairlines.com/ca/vi/plan-book/travel/travel-guide/doi-cat-mui-ne'),
       ('Mia.vn – Đồi cát đỏ Mũi Né (6/2026: 35–45 phút từ Phan Thiết, ván 50.000 đ, jeep 200.000–300.000 đ, giờ đẹp, cát 50–60°C)','https://mia.vn/cam-nang-du-lich/doi-cat-do-mui-ne-20793'),
       ('Radisson Resort Mũi Né – Điểm tham quan lân cận (khoảng cách đồi cát đỏ, làng chài, suối Tiên – dùng để ước lượng)','https://www.radissonhotels.com/vi-vn/hotels/radisson-resort-mui-ne/nearby-attractions')]
ABOUT = {"@type":"TouristAttraction","name":"Đồi cát bay Mũi Né (đồi cát đỏ)","address":"Phường Mũi Né, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đồi cát vàng cam ven biển ở phường Mũi Né, cách Phan Thiết khoảng 23–25 km: vào cửa miễn phí, giá thuê ván trượt, xe jeep, ATV tham khảo, giờ đẹp và so sánh với Bàu Trắng.',
  link_from=['mui-ne-co-gi-choi','mui-ne-thuoc-tinh-nao','nui-ta-cu-phan-thiet','lich-trinh-da-lat-mui-ne-5-ngay'],
  plan_old='29. [ ] Đồi cát bay Mũi Né',
  plan_new='29. [x] Đồi cát bay Mũi Né – /blog/doi-cat-bay-mui-ne/ (đăng 13/12/2026; phường Mũi Né; vào cửa miễn phí; giá ván/jeep/ATV nguồn 2025–2026 lệch nhau → ghi khoảng tham khảo; khoảng cách đi kèm ước lượng; TN 4)')
print('broken:', check_links())
