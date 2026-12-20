import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'cu-lao-cau-hon-cau'; DATE = '2026-12-20'
H1 = 'Cù Lao Câu (Hòn Cau) – đảo hoang sơ trong khu bảo tồn biển ở Liên Hương: tàu ra đảo, mùa đẹp, lặn san hô và lưu ý'
TITLE = 'Cù Lao Câu (Hòn Cau) 2026: tàu ra đảo, mùa đẹp, lặn san hô | LaDo'
DESC = ('Cù Lao Câu (Hòn Cau), xã Liên Hương, Lâm Đồng (Tuy Phong, Bình Thuận cũ): đảo không người ở cách bờ khoảng 10 km trong khu bảo tồn biển, '
        'bãi đá, san hô, rùa biển. Cảng xuất phát, giá tàu, tour, mùa biển êm, quy định và điểm đi kèm.')
LEDE = ('<strong>Cù Lao Câu</strong> – trên giấy tờ là <strong>Hòn Cau</strong> – là hòn đảo nhỏ không có dân ở, cách đất liền khoảng 10 km, '
        'thuộc <strong>xã Liên Hương, tỉnh Lâm Đồng</strong> (xã Phước Thể, huyện Tuy Phong, Bình Thuận cũ), cách Phan Thiết khoảng 110 km về phía bắc. '
        'Đảo nằm trong khu bảo tồn biển Hòn Cau: quanh đảo là những khối đá nguyên sinh đủ hình thù, dưới nước có rạn san hô nông, '
        'và hằng năm rùa biển vẫn lên bãi đẻ trứng. Đảo chưa có điện lưới, chưa có dịch vụ lưu trú – đi về trong ngày bằng tàu từ cảng Liên Hương (Phước Thể) '
        'hoặc Cà Ná. Đây là điểm thiên nhiên còn rất hoang sơ, hợp ghép với <a href="../bai-da-bay-mau-co-thach/index.html">bãi đá bảy màu Cổ Thạch</a> ngay trên bờ.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Cù Lao Câu Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Cù Lao Câu có gì?'),('t3','Cách ra đảo và giá tàu'),('t4','Mùa nào đi được?'),
       ('t5','Một ngày trên đảo'),('t6','Quy định và lưu ý'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = f'''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Hòn Cau, xã Liên Hương, tỉnh Lâm Đồng (xã Phước Thể, huyện Tuy Phong, Bình Thuận cũ); một vài trang du lịch ghi xã Vĩnh Hảo – đa số nguồn ghi Liên Hương</td></tr>
<tr><td>Cách bờ</td><td>Khoảng 10 km; tàu cao tốc khoảng 15 – 20 phút, ghe máy khoảng 30 – 60 phút (Nhân Dân, Việt Nam News, Mia.vn)</td></tr>
<tr><td>Vé tham quan đảo</td><td>Chưa có thông tin chính thức (các bài 2025 – 2026 không nêu phí vào đảo)</td></tr>
<tr><td>Giá tàu (tham khảo)</td><td>Ghe/ca nô từ cảng Phước Thể – Liên Hương khoảng 250.000 đ/người khứ hồi; tàu từ Cà Ná khoảng 200.000 – 300.000 đ/người/lượt (VinWonders 7/2025, Mia.vn 8/2026)</td></tr>
<tr><td>Giờ</td><td>Chưa có giờ mở cửa chính thức; tàu thường đi từ sáng sớm và về trong ngày</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Chưa có số km chính thức; nên ghép trong chuyến Đà Lạt – Phan Thiết – Mũi Né (từ Phan Thiết đi thêm khoảng 110 km)</td></tr>
<tr><td>Nên dành</td><td>Cả ngày (đi từ sáng, về chiều)</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa biển êm: khoảng tháng 4 – 8 âm lịch (Nhân Dân); nhiều trang du lịch khuyên tháng 3 – 6 dương lịch</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp Cù Lao Câu <strong>5/5 về thiên nhiên</strong>: đảo đá, rạn san hô và bãi rùa đẻ gần như nguyên bản, hầu như không có công trình du lịch. Đổi lại, dịch vụ rất ít – phải đi theo tàu/tour và tự chuẩn bị nước, đồ ăn.</p>
<h2 id="t2">Cù Lao Câu có gì?</h2><ul>
<li><strong>Bãi đá nguyên sinh:</strong> những khối đá đủ hình thù, kích cỡ nằm ken dày quanh đảo; có tảng trông như con thuyền vươn ra biển, có cụm xếp tầng như tượng điêu khắc tự nhiên (SGGP 5/2026).</li>
<li><strong>Rạn san hô nông:</strong> rạn san hô ở độ sâu khoảng 1 – 5 m, lặn ống thở là thấy (Mia.vn). Bãi San Hô là chỗ các tàu hay dừng cho khách lặn.</li>
<li><strong>Rùa biển:</strong> đảo là nơi rùa biển (chủ yếu vích) lên đẻ trứng khoảng tháng 4 – 10; hằng năm có tình nguyện viên ra đảo bảo vệ rùa (SGGP, Nhân Dân).</li>
<li><strong>Các bãi và hang:</strong> Bãi Tiên (đón bình minh), Hang Yến, Hang Ba Hòn, Giếng Tiên, Hang Tình Yêu – theo Nhân Dân (5/2026).</li>
<li><strong>Không người ở:</strong> trên đảo chỉ có bộ đội và lực lượng bảo tồn; chưa có điện lưới, dùng điện mặt trời (Nhân Dân, VinWonders).</li>
</ul>
<p>Khu bảo tồn biển Hòn Cau có tổng diện tích khoảng 12.500 ha, gồm đảo, vùng đệm và vùng phục hồi sinh thái (Nhân Dân 21/5/2026).</p>
<h2 id="t3">Cách ra đảo và giá tàu</h2>
<p>Trước hết phải tới <strong>Liên Hương</strong> (Tuy Phong cũ) trên quốc lộ 1 – từ Phan Thiết khoảng 110 km về phía bắc. Từ Đà Lạt chưa có tuyến thẳng; phổ biến là đi qua Phan Thiết – Mũi Né rồi theo quốc lộ 1 ra bắc. Gợi ý ghép chuyến: <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">lịch trình Đà Lạt – Mũi Né 5 ngày</a> và <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>.</p>
<div class="tblwrap"><table><thead><tr><th>Cách đi</th><th>Thời gian</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Ghe/ca nô từ cảng Phước Thể – Liên Hương</td><td>Khoảng 15 – 45 phút tùy loại tàu, biển</td><td>Khoảng 250.000 đ/người khứ hồi</td></tr>
<tr><td>Tàu từ cảng cá Cà Ná (có bãi giữ xe rộng)</td><td>Hơn 1 tiếng</td><td>Khoảng 200.000 – 300.000 đ/người/lượt</td></tr>
<tr><td>Tour 1 ngày (tàu, hướng dẫn, ăn trưa, đồ lặn)</td><td>Cả ngày</td><td>Khoảng 650.000 đ/người (Mia.vn 8/2026)</td></tr>
</tbody></table></div>
<p>Giá trên lấy từ các trang du lịch 2025 – 2026, thay đổi theo mùa và số khách; hỏi rõ giá đã gồm những gì trước khi xuống tàu. Đi từ Mũi Né có tour đón tại khách sạn, khoảng 12 tiếng cả đi lẫn về. Mùa đông khách nên đặt trước vài ngày.</p>
<h2 id="t4">Mùa nào đi được?</h2><ul>
<li><strong>Mùa gió nam, biển êm:</strong> khoảng tháng 4 – 8 âm lịch theo Nhân Dân; các trang du lịch khuyên tháng 3 – 6 dương lịch là đẹp nhất.</li>
<li><strong>Mùa gió bắc (khoảng tháng 7 – 12 âm lịch):</strong> biển động, có ngày tàu không ra đảo. Tháng 12 – 1 dương lịch (lúc bài này viết) nên gọi hỏi nhà tàu trước, đừng đi chỉ để ra đảo.</li>
<li><strong>Mùa rùa đẻ trứng:</strong> khoảng tháng 4 – 10.</li>
<li>Luôn xem dự báo thời tiết – mưa bão là tàu nghỉ.</li>
</ul>
<h2 id="t5">Một ngày trên đảo</h2><ol>
<li>Sáng sớm có mặt ở cảng Liên Hương/Phước Thể, mua vé tàu hoặc gặp đơn vị tour.</li>
<li>Ra đảo, đi bộ theo lối mòn ngắm bãi đá, chụp ảnh.</li>
<li>Tắm biển, lặn ống thở ngắm san hô ở chỗ tàu/tour chỉ định.</li>
<li>Ăn trưa hải sản (thường do tour lo), nghỉ trưa dưới bóng đá.</li>
<li>Đầu giờ chiều lên tàu về bờ, ghé <a href="../bai-da-bay-mau-co-thach/index.html">bãi đá Cổ Thạch</a> lúc chiều muộn.</li>
</ol>
<h2 id="t6">Quy định và lưu ý</h2><ul>
<li><strong>Không bẻ san hô, không bắt sinh vật biển:</strong> rạn san hô nằm trong khu bảo tồn (Mia.vn).</li>
<li><strong>Không làm phiền rùa:</strong> không soi đèn, không chạm trứng, giữ khoảng cách; làm theo hướng dẫn của lực lượng bảo tồn.</li>
<li><strong>Tránh khu vực quân sự</strong> trên đảo; đi theo lối mòn (đảo có rắn).</li>
<li><strong>Ở lại qua đêm:</strong> đảo không có dịch vụ lưu trú; chỉ có ít phòng cho khách bị kẹt do thời tiết xấu (Nhân Dân, SGGP). Muốn ở lại phải xin phép đồn biên phòng, mang đủ giấy tờ tùy thân (VinWonders) – tốt nhất đi theo tour 2 ngày 1 đêm có đăng ký.</li>
<li><strong>Mang nước ngọt:</strong> đảo không có nước máy; mang 2 – 4 lít nước/người, kem chống nắng, mũ, giày đi đá.</li>
<li><strong>Mặc áo phao</strong> khi đi tàu; người say sóng uống thuốc trước.</li>
<li>Mang hết rác về bờ.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong><a href="../bai-da-bay-mau-co-thach/index.html">Bãi đá bảy màu Cổ Thạch</a></strong> và chùa Cổ Thạch – cùng xã Liên Hương, ngay trên bờ (ước lượng khoảng 10 km từ khu cảng, chưa có số chính thức). Chiều muộn lúc nước ròng là đẹp nhất.</li>
<li><strong>Gành Son</strong> – gành đá đỏ ven biển xã Chí Công cũ, cách Phan Thiết khoảng 80 km (Mia.vn), tức trên đường về, ước lượng khoảng 20 – 30 km phía nam Liên Hương.</li>
<li><strong><a href="../doi-cat-bay-mui-ne/index.html">Đồi cát bay Mũi Né</a></strong> – trên đường về Phan Thiết, ước lượng khoảng 90 – 100 km. Gần đó có <a href="../bau-trang-doi-cat-trang/index.html">đồi cát Bàu Trắng</a>.</li>
<li><strong><a href="../suoi-tien-mui-ne/index.html">Suối Tiên Mũi Né</a></strong> – nếu nghỉ đêm ở Mũi Né (từ Mũi Né đi Cà Ná khoảng 110 km theo Vietnam Coracle).</li>
</ul>
'''
FAQ = [
 ('Cù Lao Câu ở đâu, thuộc xã nào?','Cù Lao Câu (Hòn Cau) là đảo cách bờ khoảng 10 km, thuộc xã Liên Hương, tỉnh Lâm Đồng – trước 7/2025 là xã Phước Thể, huyện Tuy Phong, Bình Thuận. Cách Phan Thiết khoảng 110 km về phía bắc.'),
 ('Đi Cù Lao Câu bằng gì, giá tàu bao nhiêu?','Đi ghe/ca nô từ cảng Phước Thể – Liên Hương (khoảng 250.000 đ/người khứ hồi, tham khảo) hoặc tàu từ cảng Cà Ná (khoảng 200.000–300.000 đ/người/lượt). Tour 1 ngày gồm tàu, ăn trưa, đồ lặn khoảng 650.000 đ/người theo Mia.vn 8/2026.'),
 ('Cù Lao Câu có mất vé tham quan không?','Chưa có thông tin chính thức về phí vào đảo; các bài 2025–2026 chỉ nêu giá tàu và tour. Hỏi nhà tàu hoặc đơn vị tour giá đã gồm những gì.'),
 ('Tháng mấy đi Cù Lao Câu đẹp nhất?','Mùa biển êm khoảng tháng 4–8 âm lịch (Nhân Dân); nhiều trang khuyên tháng 3–6 dương lịch. Mùa gió bắc cuối năm biển động, có ngày tàu không chạy.'),
 ('Có được ngủ đêm trên Cù Lao Câu không?','Đảo không có dịch vụ lưu trú, chỉ có ít phòng cho khách kẹt do thời tiết. Muốn ở lại phải xin phép đồn biên phòng và mang giấy tờ tùy thân; nên đi tour 2 ngày 1 đêm có đăng ký.'),
 ('Lặn ngắm san hô ở Cù Lao Câu có khó không?','Không khó: rạn san hô nông khoảng 1–5 m, lặn ống thở là thấy. Mặc áo phao, không giẫm hay bẻ san hô vì đây là khu bảo tồn biển.'),
 ('Từ Đà Lạt đi Cù Lao Câu được không?','Được nhưng xa; chưa có số km chính thức và không có tuyến thẳng. Nên ghép trong chuyến Đà Lạt – Phan Thiết – Mũi Né nhiều ngày, nghỉ đêm ở Mũi Né hoặc Liên Hương rồi ra đảo từ sáng sớm.'),
]
READ = [('bai-da-bay-mau-co-thach','Bãi đá bảy màu Cổ Thạch'),('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('doi-cat-bay-mui-ne','Đồi cát bay Mũi Né'),
        ('bau-trang-doi-cat-trang','Đồi cát Bàu Trắng'),('hai-dang-ke-ga','Hải đăng Kê Gà'),('dao-phu-quy','Đảo Phú Quý')]
SRC = [('Nhân Dân – Hòn Cau, điểm đến du lịch trải nghiệm thiên nhiên (21/5/2026: cách đất liền 10 km, đảo 140 ha, khu bảo tồn 12.500 ha, mùa biển êm tháng 4–8 âm lịch, không lưu trú)','https://nhandan.vn/hon-cau-diem-den-du-lich-trai-nghiem-thien-nhien-post963787.html'),
       ('SGGP – Mê mẩn Cù Lao Câu (16/5/2026: tàu từ cảng Liên Hương, bãi đá, rùa biển tháng 4–10, phòng cho khách kẹt do thời tiết)','https://www.sggp.org.vn/me-man-cu-lao-cau-post852535.html'),
       ('VinWonders – Cù Lao Câu Bình Thuận (7/2025: xã Phước Thể cũ nay xã Liên Hương, cách Phan Thiết 110 km, giá tàu, xin phép biên phòng khi ở lại)','https://vinwonders.com/vi/wonderpedia/news/cu-lao-cau-binh-thuan/'),
       ('Mia.vn – Khám phá Cù Lao Câu (8/2026: giá tàu, tour 1 ngày, san hô 1–5 m, cấm bẻ san hô, tránh khu quân sự)','https://mia.vn/cam-nang-du-lich/kham-pha-cu-lao-cau-voi-net-dep-thien-nhien-hoang-so-day-thu-vi-7316'),
       ('Việt Nam News – Hòn Cau offers an unspoiled coastal escape in Lâm Đồng (cách bờ khoảng 10 km, tàu 15 phút từ cảng Liên Hương)','https://vietnamnews.vn/life-style/1783725/hon-cau-offers-an-unspoiled-coastal-escape-in-lam-dong.html'),
       ('Bản đồ hành chính mới Tuy Phong (xã Liên Hương = TT Liên Hương + Bình Thạnh + Phước Thể + Phú Lạc)','https://bietthunovaworldphanthiet.com.vn/tin-tuc/ban-do-hanh-chinh-moi-tuy-phong-la-gi-2026-diem-du-lich-nao-thuoc-xa-nao/'),
       ('Vietnam Coracle – Beyond Mui Ne: the road to Liên Hương (Mũi Né – Cà Ná 110 km)','https://www.vietnamcoracle.com/beyond-mui-ne-the-road-to-lien-hương')]
ABOUT = {"@type":"TouristAttraction","name":"Cù Lao Câu (Hòn Cau)","address":"Xã Liên Hương, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1,
      'Đảo không người ở trong khu bảo tồn biển Hòn Cau, xã Liên Hương (Tuy Phong cũ), cách bờ khoảng 10 km: bãi đá, san hô nông, rùa biển, cảng xuất phát, giá tàu, mùa biển êm, quy định và điểm đi kèm.',
      link_from=['bai-da-bay-mau-co-thach','mui-ne-co-gi-choi','doi-cat-bay-mui-ne','dao-phu-quy'],
      plan_old='\n\n## F. Vùng Đắk Nông cũ',
      plan_new='\n34c. [x] Cù Lao Câu (Hòn Cau) – /blog/cu-lao-cau-hon-cau/ (đăng 20/12/2026; xã Liên Hương – Phước Thể cũ theo VinWonders + bảng hành chính mới; Mia ghi Vĩnh Hảo → ghi chú; cách bờ 10 km, khu bảo tồn 12.500 ha theo Nhân Dân 5/2026; tàu 250k khứ hồi tham khảo; phí vào đảo chưa chính thức; khoảng cách Đà Lạt chưa chính thức; TN 5)\n34d. [-] Thác Bà (Tánh Linh) – bỏ (kiểm tra 20/12/2026): Báo Lâm Đồng 12/2026: KDL sinh thái thác Bà gần 10 năm hoạt động không phép trong khu bảo tồn Núi Ông, sở ngành thống nhất phương án chấm dứt hoạt động\n- Ghi chú 20/12/2026: thác Cam Ly đã có mục trong /blog/thac-da-lat/ (Báo Lâm Đồng 9/4/2026: còn đón khách nhưng nước ô nhiễm, có mùi) → không viết riêng; Rừng Hoa Đà Lạt (hoa khô) và hồ Vô Cực (trong KDL Đà Lạt Star) không phải thiên nhiên → không viết\n\n## F. Vùng Đắk Nông cũ')
print('broken:', check_links())
