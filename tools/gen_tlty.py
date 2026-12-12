import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'thung-lung-tinh-yeu-doi-mong-mo'; DATE = '2026-12-12'
H1 = 'Thung lũng Tình Yêu và Đồi Mộng Mơ Đà Lạt – giá vé 2026, có gì, nên đi bao lâu'
TITLE = 'Thung lũng Tình Yêu – Đồi Mộng Mơ Đà Lạt: giá vé 2026, có gì | LaDo'
DESC = ('Thung lũng Tình Yêu (gồm Đồi Mộng Mơ) trên đường Mai Anh Đào, cách trung tâm Đà Lạt khoảng 5–6 km. Giá vé 2026 khoảng 250.000 đồng người lớn, '
        'vé gồm những gì, hồ Đa Thiện, rừng thông, cồng chiêng, combo cầu kính và mẹo đi cho gia đình.')
LEDE = ('<strong>Thung lũng Tình Yêu</strong> là khu du lịch lâu đời nhất của Đà Lạt, nằm trên đường Mai Anh Đào, quanh hồ Đa Thiện và những đồi thông phía bắc thành phố. '
        '<strong>Đồi Mộng Mơ</strong> ở ngay sát bên và hiện nằm chung trong vé. Vé tham quan năm 2026 khoảng 250.000 đồng người lớn, đã gồm xe điện, đạp vịt và xem cồng chiêng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Từ Vallée d\'Amour đến Thung lũng Tình Yêu'),('t3','Vé gồm những gì?'),('t4','Có gì trong khu?'),
       ('t5','Đường đi'),('t6','Nên đi lúc nào, bao lâu?'),('t7','Mẹo và lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>3-5-7 đường Mai Anh Đào, phường Lâm Viên – Đà Lạt (Đồi Mộng Mơ: số 5 Mai Anh Đào)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 5–6 km về phía bắc (15 phút đi xe)</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 7:00 – 17:00 (Google Maps, xem 12/12/2026)</td></tr>
<tr><td>Vé</td><td>Khoảng 250.000 đồng người lớn (từ 1,4 m); trẻ 1–1,39 m khoảng 125.000–150.000 đồng; dưới 1 m miễn vé</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,4 sao trên Google Maps (hơn 20.000 lượt)</td></tr>
<tr><td>Nên dành</td><td>3–4 giờ</td></tr>
</tbody></table></div>
<p>Cần nói rõ: Thung lũng Tình Yêu ngày nay là <strong>một khu vui chơi lớn</strong> hơn là một thắng cảnh hoang sơ – có xe điện, mô hình 30 kỳ quan thế giới, tượng sáp, trò chơi, cầu kính. Phần thiên nhiên còn lại là hồ Đa Thiện và các đồi thông bao quanh. LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong>, nhưng đây là lựa chọn dễ chịu cho gia đình có trẻ nhỏ, người lớn tuổi hoặc ai muốn có một buổi chơi trọn gói, không phải tự lái xe đường đèo.</p>
<h2 id="t2">Từ Vallée d'Amour đến Thung lũng Tình Yêu</h2><p>Thời Pháp, thung lũng này được gọi là <strong>Vallée d'Amour</strong> – nơi hẹn hò của giới thượng lưu. Năm 1953, ông Nguyễn Vỹ, Chủ tịch Hội đồng thị xã Đà Lạt (người cũng đặt tên hồ Xuân Hương), đặt tên Việt là <strong>Thung lũng Tình Yêu</strong>.</p><p>Hiện khu do TTC World quản lý, đã được mở rộng thành quần thể vui chơi gồm cả khu Đồi Mộng Mơ bên cạnh.</p>
<h2 id="t3">Vé gồm những gì?</h2><div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Giá tham khảo 2026</th></tr></thead><tbody>
<tr><td>Người lớn (từ 1,4 m)</td><td>Khoảng 250.000 đồng</td></tr>
<tr><td>Trẻ em 1 m – 1,39 m</td><td>Khoảng 125.000 – 150.000 đồng</td></tr>
<tr><td>Người trên 60 tuổi</td><td>Có giá ưu đãi, khoảng 125.000 đồng (theo kênh bán vé)</td></tr>
<tr><td>Trẻ dưới 1 m</td><td>Miễn vé</td></tr>
<tr><td>Combo kèm cầu kính, buffet, trò chơi</td><td>Khoảng 280.000 – 500.000 đồng trở lên, tùy gói</td></tr>
</tbody></table></div><p>Vé tham quan cơ bản thường gồm: vào cổng, xe điện trung chuyển giữa các trạm, đạp vịt trên hồ Đa Thiện, khu 30 kỳ quan, khu Đồi Mộng Mơ và chương trình giao lưu cồng chiêng theo khung giờ (buổi sáng khoảng 9:00 – 11:00 và buổi chiều). Giá trên tổng hợp từ các kênh bán vé và bài khảo sát năm 2026; có thể đổi dịp lễ, Tết. Bài cũ ghi 100.000 đồng là giá nhiều năm trước.</p><p class="tip">Mẹo: không cần mua combo cho cả nhà. Ai không đi cầu kính hay không ăn buffet thì chỉ mua vé cơ bản.</p>
<h2 id="t4">Có gì trong khu?</h2>
<h3>Hồ Đa Thiện và đồi thông – phần thiên nhiên</h3><p>Hồ nằm dài giữa thung lũng, hai bên là đồi thông. Đạp vịt hình thiên nga trên hồ (có trong vé), đi bộ dọc bờ hoặc ngồi trên đồi nhìn xuống là cách ngắm phong cảnh nhẹ nhàng nhất. Sáng sớm mùa khô, mặt hồ có sương.</p>
<h3>Đồi Mộng Mơ</h3><p>Khu đồi sát bên, nhiều vườn hoa, tiểu cảnh và lối đi bộ. Đây là chỗ nhiều người chụp ảnh nhất; tùy giờ có thể rất đông – Google Maps sáng thứ Bảy ghi “bận rộn hết mức”.</p>
<h3>Cồng chiêng Tây Nguyên</h3><p>Chương trình giao lưu cồng chiêng do nghệ nhân biểu diễn, nhiều khách gần đây chấm điểm rất cao. Hãy xem giờ diễn ở cổng để sắp xếp. Đọc thêm <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">cồng chiêng Tây Nguyên ở Lâm Đồng</a>.</p>
<h3>30 kỳ quan, tượng sáp, cầu kính</h3><p>Mô hình các công trình nổi tiếng thế giới, nhà tượng sáp, khu trò chơi và cầu kính Ngàn Thông (thường tính thêm tiền). Hợp với trẻ em và nhóm bạn thích chụp ảnh.</p>
<h2 id="t5">Đường đi</h2><p>Từ trung tâm, đi theo đường Phù Đổng Thiên Vương rồi Mai Anh Đào về phía bắc, khoảng 15 phút. Đường bằng phẳng, nhiều xe, dễ đi bằng xe máy, taxi hay xe công nghệ. Cổng có bãi gửi xe.</p><p>Có thể ghép với các điểm phía bắc như <a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng – hồ Suối Vàng</a>, <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a> hay <a href="../lang-cu-lan-da-lat/index.html">Làng Cù Lần</a> trên cùng một hướng.</p>
<h2 id="t6">Nên đi lúc nào, bao lâu?</h2><ul><li><strong>Giờ đẹp:</strong> 8:00 – 10:00 hoặc 15:00 – 17:00, tránh nắng giữa trưa và tránh đông.</li><li><strong>Thời gian:</strong> 3–4 giờ là đủ đi hết khu chính; cả ngày nếu ăn buffet và chơi thêm trò.</li><li><strong>Mùa:</strong> mùa khô (tháng 11 – 4) trời đẹp; cuối tháng 12 – Tết có mai anh đào trên đường Mai Anh Đào và quanh khu. Mùa mưa nên đi buổi sáng.</li><li><strong>Cuối tuần, lễ Tết:</strong> rất đông – mua vé trước qua kênh chính thức nếu có, đến sớm.</li></ul>
<h2 id="t7">Mẹo và lưu ý</h2><ul><li>Đo chiều cao trẻ trước: quầy vé tính theo mốc dưới 1 m, 1–1,39 m và từ 1,4 m.</li><li>Đi giày mềm, gót thấp – khu rộng, nhiều bậc thang và dốc cỏ.</li><li>Mặc áo phao khi đạp vịt; không cho trẻ chơi gần mép hồ.</li><li>Giữ rác, không bẻ hoa ở Đồi Mộng Mơ.</li><li>Nếu bạn muốn cảnh rừng hồ hoang sơ hơn, hãy chọn <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> hoặc <a href="../thung-lung-vang-ho-suoi-vang/index.html">hồ Suối Vàng</a>.</li></ul>
'''
FAQ = [
 ('Giá vé Thung lũng Tình Yêu 2026 bao nhiêu?','Khoảng 250.000 đồng người lớn (từ 1,4 m), trẻ 1–1,39 m khoảng 125.000–150.000 đồng, trẻ dưới 1 m miễn vé. Combo kèm cầu kính, buffet có giá cao hơn, khoảng 280.000–500.000 đồng tùy gói.'),
 ('Vé Thung lũng Tình Yêu có gồm Đồi Mộng Mơ không?','Có. Vé tham quan cơ bản hiện gồm cả khu Đồi Mộng Mơ, xe điện trung chuyển, đạp vịt hồ Đa Thiện, khu 30 kỳ quan và chương trình cồng chiêng theo khung giờ.'),
 ('Thung lũng Tình Yêu mở cửa mấy giờ?','Khoảng 7:00 đến 17:00 hằng ngày. Đồi Mộng Mơ trên Google Maps ghi đóng cửa lúc 17:30.'),
 ('Thung lũng Tình Yêu cách trung tâm Đà Lạt bao xa?','Khoảng 5–6 km về phía bắc, trên đường Mai Anh Đào, đi xe khoảng 15 phút.'),
 ('Đi Thung lũng Tình Yêu mất bao lâu?','Khoảng 3–4 giờ để đi các khu chính. Nếu ăn buffet và chơi thêm cầu kính, trò chơi thì có thể ở cả ngày.'),
 ('Thung lũng Tình Yêu có đáng đi không?','Đáng đi nếu bạn đi cùng gia đình, trẻ nhỏ hoặc người lớn tuổi và muốn một buổi chơi trọn gói, dễ đi. Nếu bạn tìm cảnh thiên nhiên hoang sơ, hồ Tuyền Lâm hay hồ Suối Vàng sẽ hợp hơn.'),
]
READ = [('ho-xuan-huong-da-lat','Hồ Xuân Hương Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng'),
        ('lang-cu-lan-da-lat','Làng Cù Lần Đà Lạt'),('mai-anh-dao-da-lat','Mai anh đào Đà Lạt'),('cong-chieng-tay-nguyen-lam-dong','Cồng chiêng Tây Nguyên ở Lâm Đồng'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('Vietravel – Thung lũng Tình Yêu Đà Lạt: địa chỉ, giá vé 2026 (9/2026)','https://travel.com.vn/tin-tuc-du-lich/thung-lung-tinh-yeu-v18491.aspx'),
       ('Vietnam Airlines – Thung lũng Tình Yêu (vé gồm xe điện, các khu)','https://www.vietnamairlines.com/ca/vi/plan-book/travel/travel-guide/thung-lung-tinh-yeu'),
       ('Vietnam Booking – Thung lũng Tình Yêu, lịch sử tên gọi','https://www.vietnambooking.com/du-lich/blog-du-lich/thung-lung-tinh-yeu-da-lat.html'),
       ('VinWonders – Thung lũng Tình Yêu: vé gồm pedalo hồ Đa Thiện, cồng chiêng','https://vinwonders.com/vi/bai-viet-du-lich/thung-lung-tinh-yeu-da-lat/'),
       ('Google Maps – Thung lũng Tình Yêu và Đồi Mộng Mơ (xem 12/12/2026)','https://www.google.com/maps/search/Thung+L%C5%A9ng+T%C3%ACnh+Y%C3%AAu+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Thung lũng Tình Yêu","address":"3-5-7 Mai Anh Đào, phường Lâm Viên – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Khu du lịch lâu đời quanh hồ Đa Thiện, cách trung tâm khoảng 5–6 km: giá vé 2026 khoảng 250.000 đồng gồm cả Đồi Mộng Mơ, xe điện, đạp vịt, cồng chiêng – và khi nào nên chọn nơi khác.',
  link_from=['ho-xuan-huong-da-lat','thung-lung-vang-ho-suoi-vang'],
  plan_old='10. [ ] Thung lũng Tình Yêu – Đồi Mộng Mơ',
  plan_new='10. [x] Thung lũng Tình Yêu – Đồi Mộng Mơ – /blog/thung-lung-tinh-yeu-doi-mong-mo/ (đăng 12/12/2026)')
print('broken:', check_links())
