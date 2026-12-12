import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'khu-du-lich-rung-madagui'; DATE = '2026-12-12'
H1 = 'Khu du lịch rừng Madagui – rừng nguyên sinh, hang động, kayak trên đường TP.HCM – Đà Lạt'
TITLE = 'Khu du lịch Madagui: giá vé, hang động, kayak, cắm trại | LaDo'
DESC = ('Khu du lịch rừng Madagui ở Km 152 quốc lộ 20, xã Đạ Huoai, Lâm Đồng: khoảng 1.200 ha rừng, hang động, hồ, kayak, zipline, '
        'cắm trại. Giá vé tham khảo, đường đi từ TP.HCM và Đà Lạt, lưu trú, lưu ý.')
LEDE = ('<strong>Khu du lịch rừng Madagui</strong> nằm sát quốc lộ 20, ở Km 152 tính từ TP.HCM, thuộc xã Đạ Huoai – Lâm Đồng. '
        'Đây là một khu rừng rộng khoảng 1.200 ha với hang động, hồ, suối và cả trò chơi ngoài trời. '
        'Từ TP.HCM đi chừng 150–160 km, từ Đà Lạt khoảng 145–150 km, nên rất hợp làm điểm dừng nửa ngày hoặc ngủ lại một đêm giữa đường.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Madagui có gì?'),('t3','Giá vé tham khảo'),('t4','Đường đi'),('t5','Lưu trú, cắm trại'),
       ('t6','Lịch trình gợi ý'),('t7','Lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Km 152, quốc lộ 20, thôn 1, xã Đạ Huoai, tỉnh Lâm Đồng (trước đây là thị trấn Madaguôi, huyện Đạ Huoai)</td></tr>
<tr><td>Diện tích</td><td>Khoảng 1.200 ha rừng, giáp vùng rừng Nam Cát Tiên</td></tr>
<tr><td>Cách TP.HCM / Đà Lạt</td><td>Khoảng 150–160 km / khoảng 145–150 km</td></tr>
<tr><td>Vé cổng</td><td>Tham khảo 30.000 đ ngày thường, 50.000 đ ngày lễ; trò chơi tính riêng (xem bên dưới)</td></tr>
<tr><td>Liên hệ</td><td>Hotline (0263) 3709 444 – website madagui.com.vn</td></tr>
<tr><td>Đẹp nhất</td><td>Mùa khô, khoảng tháng 11 – 4</td></tr>
</tbody></table></div>
<p>Madagui là rừng thật, cây lớn, có hang và suối, nhưng trong khu cũng có nhiều trò chơi, khu bắn súng sơn và resort. LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: thiên nhiên là chính, có xây dựng thêm để phục vụ khách đoàn, teambuilding.</p>
<h2 id="t2">Madagui có gì?</h2><ul>
<li><strong>Rừng và đường đi bộ:</strong> lối mòn xuyên rừng dài vài km, nhiều cây cổ thụ, dây leo; buổi sáng mát và nhiều tiếng chim.</li>
<li><strong>Hang động:</strong> khu rừng có một hệ thống hang đá; khu <strong>Thiên Phúc Sơn Động</strong> có đường đi bộ trên không và bộ sưu tập tre. Lối vào hang hẹp, tối, nên đi theo hướng dẫn của khu.</li>
<li><strong>Hồ Thạch Lâm và sông suối:</strong> khu hồ để chèo kayak, đạp vịt; một số bài viết nhắc cầu treo bắc qua sông Đạ Huoai và các tuyến lội suối.</li>
<li><strong>Trò chơi ngoài trời:</strong> khu liên hợp thể thao có trượt cỏ, bóng lăn, zipline, hồ bơi; khu bắn súng sơn và súng thể thao quốc phòng.</li>
<li><strong>Đảo thú:</strong> khu nuôi thú nhỏ, hợp cho trẻ em.</li>
</ul><p>Muốn thấy rừng nguyên sinh rộng hơn, xa hơn chút có <strong>Vườn quốc gia Cát Tiên</strong>; muốn thác nước lớn thì lên <a href="../thac-dambri-bao-loc/index.html">thác Đambri ở Bảo Lộc</a>.</p>
<h2 id="t3">Giá vé tham khảo</h2><div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Vé cổng ngày thường</td><td>30.000 đ/người</td></tr>
<tr><td>Vé cổng ngày lễ</td><td>50.000 đ/người</td></tr>
<tr><td>Zipline</td><td>Khoảng 100.000 đ/lượt</td></tr>
<tr><td>Kayak</td><td>Khoảng 150.000 đ/giờ</td></tr>
<tr><td>Thuê lều cắm trại</td><td>Từ khoảng 80.000 đ/người</td></tr>
</tbody></table></div>
<p>Giá trên tổng hợp từ các bài viết 2025–2026, mỗi nguồn ghi hơi khác nhau và có thể đã thay đổi. Khu du lịch thường có gói ưu đãi (phòng villa, bữa ăn, trò chơi, có gói miễn vé cổng) vào mùa thấp điểm. Nên gọi <strong>(0263) 3709 444</strong> để hỏi giá và giờ mở cửa trước khi đi.</p>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ TP.HCM:</strong> đi quốc lộ 1 tới ngã ba Dầu Giây, rẽ quốc lộ 20 hướng Đà Lạt, qua khu vực Madagui là tới cổng ở Km 152. Xe khách tuyến TP.HCM – Bảo Lộc/Đà Lạt chạy ngang qua, có thể xin xuống tại cổng.</li>
<li><strong>Từ Đà Lạt:</strong> theo quốc lộ 20 xuống Bảo Lộc, qua đèo Bảo Lộc rồi đi tiếp về phía TP.HCM; khoảng 145–150 km. Đi một chiều mất khoảng nửa ngày nên thường ghép vào chuyến về TP.HCM.</li>
<li>Đoạn Dầu Giây – Bảo Lộc hay kẹt xe dịp lễ, cuối tuần; nên xuất phát sớm. Xem thêm <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</li>
</ul>
<h2 id="t5">Lưu trú, cắm trại</h2><p>Trong khu có resort với phòng khách sạn, villa nhìn ra rừng, bungalow, phòng tập thể cho đoàn đông và khu cắm trại gần hồ có chỗ nướng BBQ. Mùa cao điểm, lễ Tết nên đặt trước 1–2 tuần. Nếu chỉ ghé chơi trong ngày, có thể ăn trưa tại nhà hàng trong khu rồi đi tiếp.</p>
<h2 id="t6">Lịch trình gợi ý</h2><ol>
<li><strong>Ghé nửa ngày trên đường lên Đà Lạt:</strong> rời TP.HCM sáng sớm, tới Madagui khoảng 9–10 giờ, đi bộ rừng, xem hang, chèo kayak; ăn trưa rồi đi tiếp lên <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc</a> (đồi chè, thác Đambri) hoặc thẳng lên Đà Lạt.</li>
<li><strong>2 ngày 1 đêm:</strong> ngày đầu trò chơi, cắm trại, BBQ bên hồ; sáng hôm sau đi bộ rừng lúc còn mát rồi về.</li>
</ol>
<h2 id="t7">Lưu ý</h2><ul>
<li>Mang giày đế bám, thuốc chống côn trùng, áo mỏng dài tay; rừng ở độ cao thấp nên nóng và ẩm hơn Đà Lạt nhiều.</li>
<li>Mùa mưa (khoảng tháng 5 – 10) đường mòn trơn, suối lên nhanh – không lội suối khi trời mưa to.</li>
<li>Chỉ vào hang và đi các tuyến mà khu du lịch mở cho khách; không tự ý đi sâu vào rừng.</li>
<li>Không hái hoa, bẻ cành, bắt thú hay mang sinh vật rừng ra ngoài; mang rác ra khỏi rừng.</li>
<li>Hạn chế đi xe máy trên quốc lộ 20 sau khi trời tối.</li>
</ul>
'''
FAQ = [
 ('Khu du lịch Madagui ở đâu?','Ở Km 152 quốc lộ 20, thôn 1, xã Đạ Huoai, tỉnh Lâm Đồng (trước đây thuộc huyện Đạ Huoai). Cách TP.HCM khoảng 150–160 km, cách Đà Lạt khoảng 145–150 km.'),
 ('Vé vào Madagui bao nhiêu tiền?','Theo các bài viết 2025–2026, vé cổng khoảng 30.000 đ/người ngày thường và 50.000 đ/người ngày lễ; zipline, kayak, cắm trại tính riêng. Giá có thể thay đổi, nên gọi hotline (0263) 3709 444 để hỏi trước.'),
 ('Madagui có gì chơi?','Đi bộ trong rừng, xem hang động (khu Thiên Phúc Sơn Động), chèo kayak trên hồ Thạch Lâm, trượt cỏ, zipline, bắn súng sơn, cắm trại và BBQ.'),
 ('Có ngủ lại Madagui được không?','Được. Trong khu có resort, villa, bungalow, phòng tập thể và khu cắm trại gần hồ. Mùa cao điểm nên đặt trước.'),
 ('Đi Madagui mùa nào đẹp?','Mùa khô, khoảng tháng 11 – 4, đường mòn khô ráo, dễ đi bộ. Mùa mưa rừng xanh hơn nhưng đường trơn và suối lên nhanh.'),
]
READ = [('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì'),
        ('vuon-quoc-gia-bidoup-nui-ba','Vườn quốc gia Bidoup – Núi Bà'),('du-lich-sinh-thai-ben-vung-lam-dong','Du lịch sinh thái bền vững Lâm Đồng')]
SRC = [('Madagui – trang chính thức (địa chỉ Km 152 QL20, thôn 1, xã Đạ Huoai; hotline; gói ưu đãi 2025)','https://madagui.com.vn/khuay-dong-pho-rung-tung-bung-kham-pha-khong-lo-ve-gia/'),
       ('Madagui – Tour tham quan (hồ Thạch Lâm, Thiên Phúc Sơn Động, khu thể thao, đảo thú)','https://madagui.com.vn/tour-tham-quan/'),
       ('Harper\'s Bazaar Việt Nam – 3 giờ rời Sài Gòn, chạm thiên nhiên nguyên sơ ở Madagui (11/2025, cập nhật 2/2026)','https://bazaarvietnam.vn/khu-du-lich-madagui/'),
       ('Hoa Dalat Travel – Khu du lịch Madagui Lâm Đồng (1/2026)','https://hoadalattravel.vn/khu-du-lich-madagui/'),
       ('Tín Việt Travel – Kinh nghiệm chinh phục Madagui Forest City','https://tinviettravel.com.vn/cam-nang-du-lich/kham-pha/thu-thai-tam-hon-tai-thanh-pho-rung-madagui-111.html')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch rừng Madagui","address":"Km 152 Quốc lộ 20, thôn 1, xã Đạ Huoai, Lâm Đồng","telephone":"+842633709444"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Khoảng 1.200 ha rừng ở Km 152 quốc lộ 20 (xã Đạ Huoai): hang động, hồ Thạch Lâm, kayak, zipline, cắm trại. Giá vé tham khảo, đường đi từ TP.HCM và Đà Lạt, lưu trú.',
  link_from=['bao-loc-co-gi-choi','thac-dambri-bao-loc','di-da-lat-bang-gi'],
  plan_old='23. [ ] Khu du lịch sinh thái rừng Madagui',
  plan_new='23. [x] Khu du lịch sinh thái rừng Madagui – /blog/khu-du-lich-rung-madagui/ (đăng 12/12/2026; xã Đạ Huoai theo web chính thức; TN 4)')
print('broken:', check_links())
