import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'doi-che-tam-chau-bao-loc'; DATE = '2026-12-13'
H1 = 'Đồi chè Tâm Châu Bảo Lộc – đồi chè xanh, xưởng trà ô long và Tâm Châu Farm'
TITLE = 'Đồi chè Tâm Châu Bảo Lộc: đường đi, giờ mở cửa, giá dịch vụ | LaDo'
DESC = ('Đồi chè Tâm Châu ở Phường 2 Bảo Lộc, trên đường đi thác Đambri: đồi chè rộng, xưởng trà ô long, Tâm Châu Farm có hồ, chèo SUP, '
        'cắm trại. Đường đi, giờ mở cửa, giá dịch vụ tham khảo, mùa đẹp và lưu ý.')
LEDE = ('<strong>Đồi chè Tâm Châu</strong> là nông trường chè của thương hiệu trà Tâm Châu ở Bảo Lộc, nằm trên đường từ trung tâm đi '
        '<a href="../thac-dambri-bao-loc/index.html">thác Đambri</a>. Ở đây có những triền chè xanh trải dài, xưởng chế biến trà ô long, '
        'và khu sinh thái <strong>Tâm Châu Farm</strong> với hồ nước, chèo SUP, cắm trại. Từ Đà Lạt đi khoảng 120 km, hợp để ghé trên đường '
        'Đà Lạt – Bảo Lộc – TP.HCM.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Đồi chè Tâm Châu có gì?'),('t3','Tâm Châu Farm: giờ mở cửa, giá dịch vụ'),('t4','Đường đi'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Ghép lịch trình Bảo Lộc'),('t7','Lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Nông trường trà Tâm Châu, tổ 41, Phường 2 Bảo Lộc, Lâm Đồng (theo web Tâm Châu Farm; địa chỉ cũ ghi thôn 4, xã Lộc Tân, huyện Bảo Lâm)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 120 km</td></tr>
<tr><td>Vé vào đồi chè</td><td>Các bài giới thiệu 2024–2025 ghi miễn phí; dịch vụ vui chơi ở Tâm Châu Farm tính tiền riêng</td></tr>
<tr><td>Giờ mở cửa Tâm Châu Farm</td><td>Thứ 2 – thứ 7, 8:30 – 17:30 (theo web chính thức; nên gọi trước)</td></tr>
<tr><td>Liên hệ</td><td>Hotline Tâm Châu Farm 0828 91 38 38 (theo tamchaufarm.com)</td></tr>
<tr><td>Đẹp nhất</td><td>Sáng sớm mùa khô, khoảng tháng 12 – 4</td></tr>
</tbody></table></div>
<p>Đồi chè Tâm Châu là cảnh quan nông nghiệp: chè trồng thành hàng trên các triền đồi, xen hồ nước và rừng cây. LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong> (cảnh đẹp nhưng do người trồng), cùng nhóm với <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a> ở Đà Lạt.</p>
<h2 id="t2">Đồi chè Tâm Châu có gì?</h2><ul>
<li><strong>Triền chè xanh:</strong> đường đất đỏ chạy giữa các hàng chè, có đoạn hoa dại mọc ven đường – góc chụp ảnh quen thuộc nhất. Gặp ngày thu hái có thể thấy người dân hái chè trên đồi.</li>
<li><strong>Xưởng chế biến trà:</strong> khu nhà máy rộng khoảng 5 ha, nơi làm ra các dòng trà ô long, tứ quý của Tâm Châu; khách có thể tìm hiểu cách làm trà và mua trà làm quà.</li>
<li><strong>Tâm Châu Farm:</strong> khu sinh thái trong nông trường (web chính thức ghi khoảng 75 ha đồi chè và hồ), có hồ nước trong, chèo SUP, thuyền, ca nô, bắn cung, đạp xe, cắm trại, glamping và nướng BBQ ngoài trời. Dịp Tết có hội xuân với trò chơi dân gian và gian hàng ẩm thực.</li>
<li><strong>Bình minh trên đồi chè:</strong> sáng sớm sương còn đọng trên lá chè, nắng lên từ phía sau các triền đồi.</li>
</ul>
<h2 id="t3">Tâm Châu Farm: giờ mở cửa, giá dịch vụ</h2>
<p>Bảng giá dưới đây lấy từ trang chính thức tamchaufarm.com (bài đăng dịp Tết 2025, đã gồm VAT). Giá có thể đã thay đổi – xem là <strong>tham khảo</strong>.</p>
<div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Thuyền Bobo nước</td><td>100.000 đ/vòng</td></tr>
<tr><td>Chèo SUP, thuyền đôi</td><td>50.000 đ/30 phút</td></tr>
<tr><td>Ca nô lớn (tối đa 4 người)</td><td>200.000 đ/vòng</td></tr>
<tr><td>Bắn cung, đạp xe</td><td>Miễn phí khi mua combo nước</td></tr>
</tbody></table></div>
<ul><li><strong>Giờ mở cửa:</strong> web ghi thứ 2 – thứ 7, 8:30 – 17:30; không ghi chủ nhật. Đi cuối tuần nên gọi hotline trước.</li>
<li><strong>Ăn uống:</strong> nhiều bài giới thiệu nói trên đồi chè gần như không có hàng quán; nên mang nước, đồ ăn nhẹ, hoặc ăn trưa ở trung tâm Bảo Lộc.</li></ul>
<h2 id="t4">Đường đi</h2>
<p>Từ trung tâm Bảo Lộc, đi theo đường lên <strong>khu du lịch thác Đambri</strong>. Tới <strong>ngã năm</strong>, tìm bảng <strong>“Thôn văn hóa 4”</strong> rồi rẽ vào, đi thêm khoảng 900 m là tới đồi chè. Đoạn cuối đường nhỏ, quanh co – đi chậm. Lần đầu nên mở Google Maps (điểm “Tâm Châu Farm” hoặc “Đồi chè Tâm Châu”).</p>
<ul><li><strong>Từ Đà Lạt:</strong> khoảng 120 km theo hướng đi Bảo Lộc; tự lái thì xem <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a>.</li>
<li><strong>Từ TP.HCM:</strong> xe khách lên Bảo Lộc khoảng 4 giờ (Phương Trang, Thành Bưởi… theo các bài 2023–2024), rồi đi taxi hoặc thuê xe máy ra đồi chè.</li></ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa khô (khoảng tháng 12 – 4):</strong> ít mưa, trời trong, đường đất khô dễ đi – các bài giới thiệu đều khuyên đi mùa này.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 11):</strong> chè xanh đậm hơn nhưng đường đất đỏ trơn; nên đi buổi sáng, trước cơn mưa chiều.</li>
<li><strong>Giờ đẹp:</strong> sáng sớm để có sương và nắng xiên; trưa nắng gắt, ảnh dễ bị chói.</li>
<li>Bảo Lộc mát quanh năm, khoảng 16 – 27°C; buổi sáng nên mang áo khoác mỏng.</li></ul>
<h2 id="t6">Ghép lịch trình Bảo Lộc</h2>
<p>Đồi chè Tâm Châu nằm cùng hướng với thác Đambri, nên dễ ghép trong một ngày:</p>
<ul><li><strong>Sáng:</strong> đồi chè Tâm Châu lúc sớm, xem xưởng trà, mua trà ô long.</li>
<li><strong>Trưa:</strong> <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a>.</li>
<li><strong>Chiều:</strong> Tu viện Bát Nhã, hồ tảo hồng, tối dạo hồ Nam Phương.</li></ul>
<p>Đi tiếp thì có <a href="../thac-bobla-di-linh/index.html">thác Bobla (Di Linh)</a> trên đường lên Đà Lạt, hoặc <a href="../khu-du-lich-rung-madagui/index.html">rừng Madagui</a> trên đường về TP.HCM. Các điểm khác xem <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a>.</p>
<h2 id="t7">Lưu ý</h2><ul>
<li>Đồi chè là đất sản xuất: đi trên lối có sẵn, không giẫm lên luống chè, không hái chè khi chưa được phép.</li>
<li>Đường đất trơn khi mưa – mang giày đế bám.</li>
<li>Mang kem chống nắng, mũ; trên đồi ít bóng mát.</li>
<li>Chèo SUP, đi thuyền: mặc áo phao, nghe hướng dẫn của nhân viên.</li>
<li>Mang rác về, không xả rác xuống hồ.</li></ul>
'''
FAQ = [
 ('Đồi chè Tâm Châu có mất vé không?','Các bài giới thiệu 2024–2025 ghi vào đồi chè miễn phí. Dịch vụ ở Tâm Châu Farm như thuyền, SUP, ca nô tính tiền riêng (ví dụ SUP 50.000 đ/30 phút theo bảng giá dịp Tết 2025).'),
 ('Đồi chè Tâm Châu ở đâu?','Ở nông trường trà Tâm Châu, tổ 41, Phường 2 Bảo Lộc, Lâm Đồng, trên đường từ trung tâm đi thác Đambri: tới ngã năm, rẽ theo bảng “Thôn văn hóa 4” khoảng 900 m.'),
 ('Tâm Châu Farm mở cửa mấy giờ?','Theo web chính thức: thứ 2 đến thứ 7, 8:30–17:30. Đi chủ nhật hoặc ngày lễ nên gọi hotline 0828 91 38 38 trước.'),
 ('Từ Đà Lạt đi đồi chè Tâm Châu bao xa?','Khoảng 120 km. Có thể ghé khi đi Đà Lạt – Bảo Lộc – TP.HCM, ghép với thác Đambri cùng hướng.'),
 ('Đồi chè Tâm Châu hay đồi chè Cầu Đất đẹp hơn?','Đồi chè Cầu Đất gần Đà Lạt hơn (khoảng 25 km), cao hơn và có săn mây. Đồi chè Tâm Châu ở Bảo Lộc, hợp ghé trên đường đi TP.HCM, có thêm hồ và chèo SUP ở Tâm Châu Farm.'),
]
READ = [('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('doi-che-cau-dat','Đồi chè Cầu Đất'),
        ('thac-bobla-di-linh','Thác Bobla Di Linh'),('khu-du-lich-rung-madagui','Khu du lịch rừng Madagui'),('bao-loc-thuoc-tinh-nao','Bảo Lộc thuộc tỉnh nào')]
SRC = [('Tâm Châu Farm – trang chính thức (địa chỉ, giờ mở cửa, hotline)','https://tamchaufarm.com/'),
       ('Tâm Châu Farm – Bảng giá dịch vụ giải trí (Tết 2025)','https://tamchaufarm.com/bang-gia-dich-vu-giai-tri-tai-tam-chau-farm'),
       ('Tâm Châu Farm – Khám phá khu du lịch sinh thái','https://tamchaufarm.com/kham-pha-khu-du-lich-sinh-thai-tam-chau-farm'),
       ('VinWonders – Khám phá đồi chè Tâm Châu Bảo Lộc (7/2025)','https://vinwonders.com/vi/wonderpedia/news/kham-pha-doi-che-tam-chau-bao-loc/'),
       ('Báo Hải Phòng – Khám phá đồi chè Tâm Châu xanh bát ngát (6/2024)','https://baohaiphong.vn/kham-pha-doi-che-tam-chau-xanh-bat-ngat-386025.html'),
       ('Traveloka – Đồi chè Tâm Châu Bảo Lộc (6/2025)','https://www.traveloka.com/vi-vn/explore/destination/doi-che-tam-chau-acc/288184'),
       ('Du Lịch Bảo Lộc – Tâm Châu Farm (2/2025)','https://baoloctravel.vn/tam-chau-farm-chon-binh-yen-giua-doi-che-bao-loc/')]
ABOUT = {"@type":"TouristAttraction","name":"Đồi chè Tâm Châu – Tâm Châu Farm","address":"Tổ 41, Phường 2 Bảo Lộc, Lâm Đồng","telephone":"0828913838"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Nông trường chè trên đường đi thác Đambri, Phường 2 Bảo Lộc: triền chè xanh, xưởng trà ô long, Tâm Châu Farm có hồ, chèo SUP, cắm trại – đường đi, giờ mở cửa, giá dịch vụ tham khảo.',
  link_from=['thac-dambri-bao-loc','bao-loc-co-gi-choi','doi-che-cau-dat'],
  plan_old='26. [ ] Đồi chè Tâm Châu (Bảo Lộc)',
  plan_new='26. [x] Đồi chè Tâm Châu (Bảo Lộc) – /blog/doi-che-tam-chau-bao-loc/ (đăng 13/12/2026; Phường 2 Bảo Lộc theo web Tâm Châu Farm, Lộc Tân cũ; vào đồi miễn phí theo bài 2024–2025; giá dịch vụ theo bảng Tết 2025, ghi tham khảo; TN 3)')
print('broken:', check_links())
