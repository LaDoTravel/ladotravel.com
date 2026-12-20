import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'thac-datanla-da-lat'; DATE = '2026-12-20'
H1 = 'Thác Datanla Đà Lạt – giá vé máng trượt 2026, giờ mở cửa, trò chơi và kinh nghiệm'
TITLE = 'Thác Datanla Đà Lạt: giá vé máng trượt 2026, giờ mở cửa | LaDo'
DESC = ('Thác Datanla ở đèo Prenn, phường Xuân Hương – Đà Lạt, cách trung tâm khoảng 5 km: giá vé cổng, máng trượt thác 1 và thác 3, '
        'zipline, canyoning theo các trang cập nhật cuối 2026, giờ mở cửa, mùa đẹp, lưu ý an toàn và điểm đi kèm.')
LEDE = ('<strong>Thác Datanla</strong> là thác gần trung tâm Đà Lạt nhất trong nhóm thác có khu du lịch: nằm bên quốc lộ 20, '
        'đèo Prenn, nay thuộc <strong>phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng</strong> (địa chỉ cũ: Phường 3, TP Đà Lạt), cách chợ Đà Lạt khoảng 5 km. '
        'Thác nằm giữa rừng thông, nổi tiếng nhờ <strong>máng trượt</strong> chạy xuyên rừng xuống chân thác, cùng zipline và vượt thác (canyoning) cho người thích mạo hiểm. '
        'Bài này đi sâu vào riêng Datanla; muốn so sánh với Prenn, Pongour xem <a href="../thac-da-lat/index.html">các thác đẹp ở Đà Lạt</a>.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Khu du lịch thác Datanla Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thác Datanla có gì?'),('t3','Giá vé 2026'),('t4','Giờ mở cửa, nên đi lúc nào'),
       ('t5','Đường đi'),('t6','Lưu ý an toàn'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Quốc lộ 20, đèo Prenn, phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng (địa chỉ cũ: Phường 3, TP Đà Lạt)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 5 km (chợ Đà Lạt), đi xe máy hoặc taxi chừng 15 phút</td></tr>
<tr><td>Vé cổng (thác 1)</td><td>Tham khảo 80.000 đồng người lớn, 50.000 đồng trẻ em (các trang cập nhật 10–12/2026; trang cũ hơn ghi 50.000/25.000)</td></tr>
<tr><td>Máng trượt thác 1</td><td>Tham khảo 110.000 đồng một chiều, 130.000 đồng khứ hồi người lớn; khứ hồi trẻ em 90.000 đồng</td></tr>
<tr><td>Máng trượt thác 3</td><td>Tham khảo 250.000 đồng người lớn, 150.000 đồng trẻ em (khứ hồi, gồm tham quan thác 3)</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 7:15/7:30 – 17:00; ngừng bán vé vào cửa sau khoảng 16:30 (chưa có thông tin chính thức từ đơn vị quản lý)</td></tr>
<tr><td>Nên dành</td><td>1,5 – 2 giờ nếu chỉ đi thác 1 và máng trượt; nửa ngày nếu đi thêm thác 3 hoặc zipline</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô (khoảng tháng 11 – 4) lối đi khô, trời trong; mùa mưa (tháng 5 – 10) thác nhiều nước hơn nhưng trơn</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp Datanla <strong>4/5 về thiên nhiên</strong>: thác và rừng thông là cảnh thật, nhưng khu du lịch đã xây nhiều bậc thang, máng trượt, quầy dịch vụ – không còn hoang sơ như <a href="../thac-pongour/index.html">thác Pongour</a>.</p>
<p class="tip">Giá trong bài lấy từ các trang du lịch cập nhật cuối năm 2026 (Merperle 12/2026, Hoa Dalat Travel 10–11/2026); hai trang này khớp nhau, còn nhiều trang cũ vẫn ghi giá thấp hơn. Chưa rõ vé máng trượt thác 1 đã gồm vé cổng hay chưa – hãy xem bảng giá tại quầy trước khi mua.</p>
<h2 id="t2">Thác Datanla có gì?</h2><ul>
<li><strong>Tên gọi:</strong> theo VinWonders, người dân tộc bản địa gọi thác là “Đạ Tam N’ha”, nghĩa là “nước dưới lá” – vì dòng suối chảy khuất dưới tán rừng.</li>
<li><strong>Thác 1:</strong> thác cao khoảng 20 m (theo Merperle), gần cổng nhất. Đi bộ theo bậc thang xuyên rừng thông hoặc đi <strong>máng trượt dài khoảng 1.200 m</strong> xuống chân thác.</li>
<li><strong>Thác 3:</strong> nằm sâu hơn, có <strong>máng trượt dài khoảng 2.400 m</strong>; vé máng trượt thác 3 đã gồm tham quan thác 3. Trẻ em đi thác 3 bắt buộc có người lớn đi kèm.</li>
<li><strong>Zipline (khoảng 1.500 m) và hành trình trên cao:</strong> đu dây băng qua rừng, có giờ tiếp nhận riêng (zipline khoảng 8:00 – 15:30, hành trình trên cao khoảng 8:00 – 14:00).</li>
<li><strong>Canyoning – vượt thác:</strong> đu dây, leo, trượt theo dòng thác cùng hướng dẫn viên, tour khoảng 5 – 6 tiếng, xuất phát buổi sáng (khoảng 8:00 – 11:00). Xem thêm <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt</a>.</li>
<li><strong>Rừng thông và lối đi bộ:</strong> nếu không chơi trò gì, chỉ đi dạo bậc thang xuống thác 1 và ngồi nghe nước chảy cũng đáng ghé – nhất là buổi sáng sớm, trước khi đoàn khách tới.</li>
</ul>
<h2 id="t3">Giá vé 2026 (tham khảo)</h2><div class="tblwrap"><table><thead><tr><th>Hạng mục</th><th>Người lớn</th><th>Trẻ em</th></tr></thead><tbody>
<tr><td>Vé tham quan thác 1</td><td>80.000 đồng</td><td>50.000 đồng</td></tr>
<tr><td>Máng trượt thác 1 – một chiều (chiều về đi bộ)</td><td>110.000 đồng</td><td>chưa có thông tin</td></tr>
<tr><td>Máng trượt thác 1 – khứ hồi</td><td>130.000 đồng</td><td>90.000 đồng</td></tr>
<tr><td>Máng trượt thác 3 – khứ hồi (gồm tham quan thác 3)</td><td>250.000 đồng</td><td>150.000 đồng</td></tr>
<tr><td>Zipline 1.500 m (gồm tham quan thác 3)</td><td colspan="2">1.000.000 đồng/khách</td></tr>
<tr><td>Canyoning (5 – 6 tiếng)</td><td colspan="2">1.886.000 đồng/khách</td></tr>
</tbody></table></div>
<ul>
<li><strong>Trẻ em đi máng trượt:</strong> từ 3 tuổi, cao từ 90 cm (theo Merperle).</li>
<li><strong>Nguồn giá:</strong> Merperle (cập nhật 13/12/2026, kiểm tra giá 10/2026) và Hoa Dalat Travel (10–11/2026) ghi giống nhau. Một số trang khác (kể cả bài cập nhật năm 2026) vẫn ghi vé cổng 30.000 – 50.000 đồng, máng trượt 170.000 đồng khứ hồi – nhiều khả năng là bảng giá cũ.</li>
<li><strong>Mua vé ở quầy chính thức</strong> trong khu du lịch, không mua qua người mời chào ngoài đường.</li>
</ul>
<h2 id="t4">Giờ mở cửa, nên đi lúc nào</h2><ul>
<li><strong>Giờ:</strong> các trang 2026 ghi đón khách khoảng 7:15 (hoặc 7:30) đến 17:00 và ngừng bán vé vào cửa sau 16:30. Đây chưa phải thông tin chính thức – gọi hotline trước nếu đến sát giờ đóng.</li>
<li><strong>Đến sớm (trước 9:00):</strong> cuối tuần, dịp lễ và Tết hàng chờ máng trượt khá dài; đi sớm vừa vắng vừa mát.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> VinWonders khuyên đi mùa này – trời trong, bậc thang khô, hợp gia đình có trẻ nhỏ. Tháng 12 và Tết 2027 đẹp trời nhưng đông, xem thêm <a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> thác đổ mạnh, đẹp hơn, nhưng chiều hay mưa – nên đi buổi sáng; trò ngoài trời có thể tạm dừng khi mưa lớn.</li>
</ul>
<h2 id="t5">Đường đi</h2><ul>
<li><strong>Từ trung tâm:</strong> đi theo đường 3 Tháng 4 ra đèo Prenn (quốc lộ 20, hướng đi Liên Khương), cổng khu du lịch nằm bên tay phải, khoảng 5 km.</li>
<li><strong>Xe máy:</strong> tiện nhất, có bãi gửi xe ở cổng. Đèo Prenn là đường bốn làn, xe tải và xe khách nhiều – đi chậm, đúng làn. Xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>.</li>
<li><strong>Taxi, xe công nghệ:</strong> khoảng 15 phút từ trung tâm. Xem <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>.</li>
<li><strong>Đi tour:</strong> nhiều tour Đà Lạt 1 ngày ghép Datanla với Thiền viện Trúc Lâm, hồ Tuyền Lâm – xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</li>
<li><strong>Trên đường ra sân bay:</strong> Datanla nằm ngay trên quốc lộ 20 hướng Liên Khương, có thể ghé khi trả phòng – xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>.</li>
</ul>
<h2 id="t6">Lưu ý an toàn</h2><ul>
<li><strong>Máng trượt:</strong> làm đúng hướng dẫn của nhân viên, giữ khoảng cách với xe phía trước, không dừng giữa máng. Theo Merperle, máng mới có cảm biến giữ khoảng cách và phanh chủ động – nhưng người điều khiển vẫn phải chú ý.</li>
<li><strong>Zipline:</strong> không nhận người cao tuổi, phụ nữ mang thai, người có bệnh tim mạch, huyết áp cao, động kinh; không cầm điện thoại, đồ vật trên tay khi trượt.</li>
<li><strong>Canyoning:</strong> chỉ đi với đơn vị có hướng dẫn viên và thiết bị đạt chuẩn; đã từng có sự cố với tour tự phát và người nhảy từ vách thác.</li>
<li><strong>Không tắm suối, không nhảy từ vách đá,</strong> không trèo ra ngoài lối đi; đá quanh thác luôn ướt và rêu.</li>
<li><strong>Giày đế bám,</strong> áo mưa mỏng, nước uống; người lớn tuổi nên đi máng trượt khứ hồi thay vì leo bậc thang lên dốc.</li>
<li><strong>Mang rác về,</strong> không khắc tên lên cây, đá.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Thiền viện Trúc Lâm</strong> – khoảng 1,7 – 2,6 km (các nguồn ghi lệch nhau). Xem <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo Đà Lạt – Thiền viện Trúc Lâm</a>.</li>
<li><strong>Hồ Tuyền Lâm</strong> – khoảng 2,2 – 4,2 km tùy điểm đến bên hồ; hợp ghép buổi sáng. Xem <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>Ga cáp treo Đồi Robin</strong> – khoảng 2,8 km (theo Merperle); đi cáp treo sang Thiền viện Trúc Lâm.</li>
<li><strong>Thác Prenn</strong> – xa hơn về phía nam trên cùng đèo Prenn, cách trung tâm khoảng 10–15 km; xem so sánh trong <a href="../thac-da-lat/index.html">thác Đà Lạt</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Thác Datanla ở đâu, thuộc phường nào?','Thác nằm bên quốc lộ 20, đèo Prenn, nay thuộc phường Xuân Hương – Đà Lạt, tỉnh Lâm Đồng (địa chỉ cũ là Phường 3, TP Đà Lạt), cách chợ Đà Lạt khoảng 5 km.'),
 ('Giá vé thác Datanla 2026 bao nhiêu?','Theo các trang cập nhật cuối năm 2026: vé tham quan thác 1 khoảng 80.000 đồng người lớn, 50.000 đồng trẻ em. Đây là giá tham khảo, nên xem bảng giá tại quầy.'),
 ('Giá vé máng trượt Datanla bao nhiêu?','Tham khảo: máng trượt thác 1 khoảng 110.000 đồng một chiều, 130.000 đồng khứ hồi người lớn (trẻ em khứ hồi 90.000 đồng); máng trượt thác 3 khứ hồi khoảng 250.000 đồng người lớn, 150.000 đồng trẻ em, đã gồm tham quan thác 3.'),
 ('Thác Datanla mở cửa mấy giờ?','Các trang 2026 ghi khoảng 7:15 hoặc 7:30 đến 17:00, ngừng bán vé vào cửa sau 16:30. Chưa có thông tin chính thức từ đơn vị quản lý.'),
 ('Trẻ em có được đi máng trượt Datanla không?','Được, theo Merperle trẻ từ 3 tuổi và cao từ 90 cm. Máng trượt thác 3 bắt buộc trẻ đi kèm người lớn.'),
 ('Máng trượt thác 1 và thác 3 khác gì nhau?','Máng thác 1 dài khoảng 1.200 m, xuống thác gần cổng; máng thác 3 dài khoảng 2.400 m, đi sâu hơn vào rừng và vé đã gồm tham quan thác 3.'),
 ('Đi thác Datanla mất bao lâu?','Khoảng 1,5 – 2 giờ nếu chỉ đi thác 1 bằng máng trượt; nửa ngày nếu đi thêm thác 3, zipline. Canyoning mất khoảng 5 – 6 tiếng.'),
]
READ = [('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('thac-pongour','Thác Pongour'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),
        ('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo – Thiền viện Trúc Lâm'),('tour-mao-hiem-da-lat','Tour mạo hiểm Đà Lạt'),('da-lat-co-gi-choi','Đà Lạt có gì chơi')]
SRC = [('Merperle – Khu du lịch thác Datanla: giá vé 2026, xe trượt, giờ mở cửa (cập nhật 13/12/2026, giá kiểm tra 10/2026)','https://merperle.vn/vi/properties/merperle-dalat-hotel/articles/thac-datanla-da-lat'),
       ('Hoa Dalat Travel – Thác Datanla Đà Lạt 2026 (đăng 23/10/2026, sửa 18/11/2026: phường Xuân Hương, giá máng trượt thác 1, thác 3)','https://hoadalattravel.vn/dia-diem-du-lich/thac-datanla-da-lat/'),
       ('VinWonders – Datanla Waterfalls (tên gọi Đạ Tam N’ha, khoảng cách Thiền viện Trúc Lâm, hồ Tuyền Lâm, mùa khô tháng 11 – 4)','https://vinwonders.com/en/wonderpedia/news/datanla-waterfalls-dalat/'),
       ('MIA.vn – Thác Datanla Đà Lạt (QL20 đèo Prenn, phường Xuân Hương; bảng giá cũ hơn)','https://mia.vn/cam-nang-du-lich/kham-pha-su-hap-dan-ben-trong-thac-datanla-giua-long-da-lat-mong-mo-1367')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch thác Datanla","address":"Quốc lộ 20, đèo Prenn, phường Xuân Hương – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Thác gần trung tâm nhất trên đèo Prenn, phường Xuân Hương: giá vé cổng, máng trượt thác 1 – thác 3, zipline, canyoning theo các trang cập nhật cuối 2026, giờ mở cửa, lưu ý an toàn và điểm đi kèm.',
  link_from=['thac-da-lat','ho-tuyen-lam-da-lat','cap-treo-da-lat-thien-vien-truc-lam','tour-mao-hiem-da-lat'],
  plan_old='18. [x] Làng hoa Thái Phiên',
  plan_new='18c. [x] Thác Datanla (bài riêng, như Pongour) – /blog/thac-datanla-da-lat/ (đăng 20/12/2026; QL20 đèo Prenn, phường Xuân Hương theo MIA/Merperle/Hoa Dalat Travel; vé cổng 80k/50k, máng trượt thác 1 110k một chiều – 130k/90k khứ hồi, thác 3 250k/150k theo 2 nguồn 10–12/2026 khớp nhau; giờ 7:15–17:00 chưa chính thức; sửa giá cũ trong /blog/thac-da-lat/; TN 4. Gợi ý bài riêng Đà Lạt tiếp: thác Prenn)\n18. [x] Làng hoa Thái Phiên')
print('broken:', check_links())
