import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'suoi-tien-mui-ne'; DATE = '2026-12-19'
H1 = 'Suối Tiên Mũi Né – lội suối chân trần giữa vách cát đỏ trắng: vé, giờ đẹp, đường đi và lưu ý'
TITLE = 'Suối Tiên Mũi Né: vé, giờ đẹp, đường đi, lội suối chân trần | LaDo'
DESC = ('Suối Tiên Mũi Né ở đường Huỳnh Thúc Kháng, phường Mũi Né, Lâm Đồng: dòng suối nông đỏ cam chảy giữa vách sa thạch đỏ trắng, '
        'đi chân trần hơn 1 km. Vé tham khảo, giờ đẹp, đường đi, lưu ý và điểm đi kèm gần đó.')
LEDE = ('<strong>Suối Tiên Mũi Né</strong> là dòng suối nông, nước đỏ cam, chảy dưới những vách đất cát nhiều lớp màu đỏ, cam, trắng ở đường Huỳnh Thúc Kháng, '
        'phường Mũi Né, tỉnh Lâm Đồng (phường Hàm Tiến, Phan Thiết, Bình Thuận cũ). Nước chỉ tới mắt cá chân, khách tháo giày dép đi chân trần ngược dòng '
        'chừng hơn 1 km giữa “hẻm núi” cát – Báo Lâm Đồng (11/2025) gọi đây là một “bảo tàng địa chất ngoài trời”. Đây là điểm dễ đi, hợp cả trẻ em lẫn người lớn tuổi, '
        'thường ghép cùng <a href="../doi-cat-bay-mui-ne/index.html">đồi cát bay</a> và làng chài trong một buổi.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Suối Tiên có gì?'),('t3','Vé, giờ mở cửa, gửi xe'),('t4','Giờ đẹp, mùa đẹp'),
       ('t5','Đường đi'),('t6','Lưu ý'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Đường Huỳnh Thúc Kháng, phường Mũi Né, tỉnh Lâm Đồng (phường Hàm Tiến, TP Phan Thiết, Bình Thuận cũ – từ 7/2025 Hàm Tiến, Mũi Né, Thiện Nghiệp nhập thành phường Mũi Né)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 16 – 18 km từ trung tâm Phan Thiết cũ (MoMo, VinWonders); vài km trước làng chài và đồi cát bay Mũi Né</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – nên ghép trong chuyến Đà Lạt – Mũi Né nhiều ngày</td></tr>
<tr><td>Vé</td><td>Nguồn lệch nhau: có trang ghi miễn phí (11/2026), có trang ghi vé mở cổng khoảng 15.000 đ người lớn, 6.000 đ trẻ em (2025) – chưa có thông tin chính thức</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; một hướng dẫn 11/2026 ghi khoảng 6:30 – 17:30, nên đi trong giờ sáng</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1 – 2 tiếng nếu đi tới thác nhỏ cuối suối và lên gờ cát; 30 – 45 phút nếu chỉ đi đoạn hẻm cát đầu</td></tr>
<tr><td>Giờ đẹp</td><td>Sáng sớm đến trước 10:00, ít khách, nắng dịu</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – 3 trời quang, nước trong và nông</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Su%E1%BB%91i+Ti%C3%AAn+M%C5%A9i+N%C3%A9+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: dòng suối và vách sa thạch là cảnh tự nhiên độc đáo, nhưng lối xuống suối nằm giữa khu dân cư, có quán nước và dịch vụ ven đường.</p>
<h2 id="t2">Suối Tiên có gì?</h2><ul>
<li><strong>Lội suối chân trần:</strong> lòng suối là cát mịn, nước nông tới mắt cá chân, đường phẳng, không phải leo dốc – điểm “đi bộ dưới nước” dễ nhất vùng Mũi Né.</li>
<li><strong>Vách cát nhiều lớp màu:</strong> hai bên suối là vách đất cát đỏ, cam, trắng bị nước và gió bào thành rãnh, khe, hình thù lạ – góc ảnh đặc trưng nhất ở đây.</li>
<li><strong>“Hẻm núi” cát và gờ cát đỏ:</strong> có đoạn suối len giữa hai vách cao như hẻm núi nhỏ; dọc suối có lối lên gờ cát để nhìn bao quát.</li>
<li><strong>Thác nhỏ cuối suối:</strong> đi ngược dòng khoảng 1 – 1,5 km sẽ tới một thác nước nhỏ, điểm quay đầu quen thuộc của khách.</li>
</ul>
<h2 id="t3">Vé, giờ mở cửa, gửi xe</h2><ul>
<li><strong>Vé:</strong> các nguồn ghi khác nhau – VinWonders (7/2025) và MoMo ghi khoảng 15.000 đ người lớn, 6.000 đ trẻ em; hướng dẫn của Vietnamtourism (cập nhật 11/2026) ghi miễn phí. Chưa có bảng giá chính thức, cứ chuẩn bị ít tiền lẻ.</li>
<li><strong>Giờ mở cửa:</strong> chưa có thông tin chính thức. Một hướng dẫn 11/2026 ghi khoảng 6:30 – 17:30; MoMo ghi “tự do”. Nên đi ban ngày, về trước khi trời tối vì trong suối không có đèn.</li>
<li><strong>Gửi xe:</strong> gần lối xuống suối có bãi gửi xe (VinWonders); chưa có giá chính thức – hỏi giá trước khi gửi.</li>
<li><strong>Giày dép:</strong> tháo ra cầm tay hoặc cho vào túi mang theo.</li>
</ul>
<h2 id="t4">Giờ đẹp, mùa đẹp</h2><ul>
<li><strong>Sáng sớm đến trước 10:00:</strong> nắng dịu, ánh sáng xiên làm vách cát lên màu đẹp, ít khách – ghép được ngay sau khi xem làng chài buổi sáng.</li>
<li><strong>Tránh giữa trưa:</strong> nước suối mát nhưng gờ cát và vách cát rất nóng, nắng gắt.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 3):</strong> trời quang, nước trong, đẹp nhất. Mùa mưa nước có thể đục, dâng cao hơn sau mưa lớn.</li>
<li><strong>Ngày thường</strong> vắng hơn cuối tuần, lễ Tết.</li>
</ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ trung tâm Phan Thiết:</strong> đi đường ven biển Võ Nguyên Giáp – Nguyễn Đình Chiểu về phía Mũi Né, tới đường Huỳnh Thúc Kháng; khoảng 16 – 18 km.</li>
<li><strong>Từ đồi cát bay, làng chài:</strong> đi ngược về phía Phan Thiết vài km theo cùng con đường ven biển.</li>
<li><strong>Phương tiện:</strong> xe máy, taxi, xe ô tô đều tới sát lối xuống suối; nhiều tour jeep nửa ngày ở Mũi Né ghép suối Tiên – làng chài – đồi cát.</li>
<li><strong>Từ Đà Lạt:</strong> xem <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a>; cần xe đưa đón thì xem <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>.</li>
</ul>
<h2 id="t6">Lưu ý</h2><ul>
<li><strong>Không leo, cào, khắc lên vách cát:</strong> vách sa thạch dễ sạt, dễ vỡ; Báo Lâm Đồng (11/2025) nhắc lượng khách tăng đang gây áp lực lên cảnh quan – đi dưới lòng suối, chỉ lên gờ cát theo lối mòn sẵn có.</li>
<li><strong>Không xả rác xuống suối</strong>, mang rác ra ngoài.</li>
<li><strong>Sau mưa lớn:</strong> nước dâng, chảy xiết hơn – không xuống suối khi nước đục, chảy mạnh; trông kỹ trẻ nhỏ.</li>
<li><strong>Đồ cần mang:</strong> mũ, kem chống nắng, nước uống, túi đựng giày dép, túi chống nước cho điện thoại; mặc quần ngắn hoặc xắn được.</li>
<li><strong>Lên gờ cát:</strong> mang lại giày dép vì cát nóng, đi chậm ở chỗ dốc.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Làng chài Mũi Né</strong> – thuyền thúng, chợ cá buổi sáng; khoảng 2 – 3 km về phía đông (ước lượng theo khoảng cách từ trung tâm của MoMo). Xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>.</li>
<li><strong>Đồi cát bay Mũi Né (đồi cát đỏ)</strong> – trượt cát, ngắm hoàng hôn; khoảng 4 – 5 km (ước lượng). Xem <a href="../doi-cat-bay-mui-ne/index.html">đồi cát bay Mũi Né</a>.</li>
<li><strong>Bãi biển Hòn Rơm</strong> – bãi tắm sóng êm sau đồi cát bay, khoảng 30 km từ trung tâm Phan Thiết theo Vietnam Airlines, tức khoảng 12 km từ suối Tiên (ước lượng).</li>
<li><strong>Bàu Trắng (đồi cát trắng)</strong> – đồi cát hoang sơ quanh hai hồ nước ngọt, xe jeep, ATV; khoảng 20 km từ suối Tiên (ước lượng theo khoảng cách từ trung tâm của MoMo). Xem <a href="../bau-trang-doi-cat-trang/index.html">Bàu Trắng</a>.</li>
</ul>
'''
FAQ = [
 ('Suối Tiên Mũi Né ở đâu, thuộc phường nào?','Suối Tiên ở đường Huỳnh Thúc Kháng, phường Mũi Né, tỉnh Lâm Đồng (trước 7/2025 là phường Hàm Tiến, TP Phan Thiết, Bình Thuận), cách trung tâm Phan Thiết cũ khoảng 16–18 km.'),
 ('Đi suối Tiên Mũi Né có mất vé không?','Các nguồn ghi khác nhau: có trang ghi miễn phí (11/2026), có trang ghi vé mở cổng khoảng 15.000 đ người lớn, 6.000 đ trẻ em (2025). Chưa có bảng giá chính thức; gửi xe tính riêng.'),
 ('Suối Tiên dài bao nhiêu, đi bộ mất bao lâu?','Đoạn khách thường đi dài chừng hơn 1 km (khoảng 1–1,5 km tới thác nhỏ). Đi chậm chụp ảnh và quay lại mất khoảng 1–2 tiếng.'),
 ('Suối Tiên có hợp với trẻ em, người lớn tuổi không?','Có. Nước nông tới mắt cá chân, lòng suối cát mịn, đường phẳng. Chỉ cần trông trẻ kỹ, không cho leo vách cát và tránh xuống suối sau mưa lớn khi nước chảy mạnh.'),
 ('Nên đi suối Tiên lúc mấy giờ?','Sáng sớm đến trước 10:00 là đẹp và mát nhất, ít khách. Có thể ghép sau khi xem làng chài Mũi Né buổi sáng.'),
 ('Đi suối Tiên có cần mang giày không?','Đi dưới suối thì đi chân trần, giày dép cầm tay hoặc cho vào túi. Nếu leo gờ cát đỏ thì nên mang lại giày dép vì cát rất nóng.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('doi-cat-bay-mui-ne','Đồi cát bay Mũi Né'),('bau-trang-doi-cat-trang','Bàu Trắng – đồi cát trắng'),
        ('mui-ne-thuoc-tinh-nao','Mũi Né thuộc tỉnh nào'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),
        ('nui-ta-cu-phan-thiet','Núi Tà Cú')]
SRC = [('Báo Lâm Đồng – Suối Tiên Mũi Né, “bảo tàng” địa chất ngoài trời (30/11/2025: suối dài chừng hơn 1 km, nước tới mắt cá chân, không leo vách, không xả rác)','https://baolamdong.vn/print/406299.html'),
       ('Vietnamtourism – Suối Tiên ở Mũi Né: hướng dẫn đi bộ chân trần (cập nhật 28/11/2026: đường Huỳnh Thúc Kháng, miễn phí, 6:30–17:30, 1–1,5 km tới thác nhỏ, thời gian nên dành)','https://www.vietnamtourism.com/vi/suoi-tien-o-mui-ne-huong-dan-day-du-ve-chuyen-di-bo-chan'),
       ('VinWonders – Suối Tiên Mũi Né (7/2025: phường Mũi Né, vé khoảng 15.000/6.000 đ, cách trung tâm Phan Thiết khoảng 18 km, bãi gửi xe)','https://vinwonders.com/vi/wonderpedia/news/suoi-tien-mui-ne/'),
       ('MoMo – Suối Tiên Mũi Né (vé mở cổng 6.000–15.000 đ; khoảng cách từ trung tâm tới suối Tiên, làng chài, đồi cát bay, Bàu Trắng)','https://www.momo.vn/du-lich-di-lai/diem-den/phan-thiet/suoi-tien-mui-ne-108'),
       ('Thư viện Nhà đất – Danh sách xã phường Phan Thiết sau sáp nhập (phường Mũi Né gồm Hàm Tiến, Mũi Né, Thiện Nghiệp)','https://thuviennhadat.vn/phap-ly-nha-dat/tp-phan-thiet-doi-ten-thanh-gi-sau-sap-nhap-danh-sach-xa-phuong-tp-phan-thiet-sau-sap-nhap-690119.html'),
       ('Vietnam Airlines – Bãi tắm Hòn Rơm (cách trung tâm Phan Thiết khoảng 30 km)','https://www.vietnamairlines.com/go/vi/plan-book/travel/travel-guide/bai-tam-hon-rom')]
ABOUT = {"@type":"TouristAttraction","name":"Suối Tiên Mũi Né","address":"Đường Huỳnh Thúc Kháng, phường Mũi Né, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Dòng suối nông đỏ cam chảy giữa vách cát đỏ trắng ở phường Mũi Né: đi chân trần hơn 1 km tới thác nhỏ, vé tham khảo, giờ đẹp, đường đi, lưu ý và điểm đi kèm.',
  link_from=['mui-ne-co-gi-choi','doi-cat-bay-mui-ne','bau-trang-doi-cat-trang','mui-ne-thuoc-tinh-nao'],
  plan_old='31. [ ] Hòn Rơm – Suối Tiên Mũi Né',
  plan_new='31. [x] Suối Tiên Mũi Né – /blog/suoi-tien-mui-ne/ (đăng 19/12/2026; đường Huỳnh Thúc Kháng, phường Mũi Né – Hàm Tiến cũ; vé nguồn lệch miễn phí/15k → ghi chưa chính thức; giờ chưa chính thức; Hòn Rơm nhắc trong "Đi kèm", không viết riêng; TN 4)')
print('broken:', check_links())
