import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'ho-xuan-huong-da-lat'; DATE = '2026-12-12'
H1 = 'Hồ Xuân Hương Đà Lạt – lịch sử, đi dạo quanh hồ, ngắm bình minh và những điểm sát bên'
TITLE = 'Hồ Xuân Hương Đà Lạt: lịch sử, đi dạo, giờ đẹp, điểm gần hồ | LaDo'
DESC = ('Hồ Xuân Hương rộng khoảng 25 ha ngay trung tâm Đà Lạt, miễn phí, mở cả ngày. Lịch sử từ năm 1919, cung đi bộ quanh hồ, giờ ngắm sương và hoàng hôn, '
        'các điểm sát bên (quảng trường Lâm Viên, vườn hoa, chợ Đà Lạt) và lưu ý an toàn.')
LEDE = ('<strong>Hồ Xuân Hương</strong> là hồ nước rộng khoảng 25 ha nằm ngay giữa trung tâm Đà Lạt, bao quanh là đồi thông, biệt thự cũ và những con đường dốc. '
        'Hồ mở cả ngày, không mất vé. Cách chơi hay nhất là đi bộ hoặc đạp xe một vòng hồ lúc sáng sớm, khi mặt nước còn phủ sương.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Hồ Xuân Hương có từ bao giờ?'),('t3','Làm gì ở hồ Xuân Hương?'),('t4','Những điểm sát bên hồ'),
       ('t5','Giờ đẹp và mùa đẹp'),('t6','Hồ đang được làm sạch thế nào?'),('t7','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Trung tâm Đà Lạt, phường Xuân Hương – Đà Lạt; đường Trần Quốc Toản, Yersin, Hồ Tùng Mậu bao quanh</td></tr>
<tr><td>Vé, giờ</td><td>Miễn phí, mở cả ngày</td></tr>
<tr><td>Kích thước</td><td>Mặt hồ khoảng 25 ha, dài khoảng 2 km theo hình trăng lưỡi liềm</td></tr>
<tr><td>Nên dành</td><td>1–2 giờ đi dạo; ghép thêm quảng trường Lâm Viên, vườn hoa thành phố, chợ Đà Lạt</td></tr>
<tr><td>Đẹp nhất</td><td>Sáng sớm (sương trên mặt hồ) và lúc hoàng hôn</td></tr>
</tbody></table></div>
<p>Hồ Xuân Hương là hồ nhân tạo giữa thành phố, nên không hoang sơ như hồ Tuyền Lâm hay hồ Suối Vàng. Nhưng chính sự gần gũi làm nên cái hay: bước ra khỏi khách sạn là có hồ, có thông, có sương. LaDo Travel xếp hồ <strong>4/5 về thiên nhiên</strong> – một mặt nước lớn và những đồi thông xanh còn giữ được ngay trong lòng phố.</p>
<h2 id="t2">Hồ Xuân Hương có từ bao giờ?</h2><p>Trước năm 1919, nơi đây là một đoạn của <strong>suối Cam Ly</strong>. Năm 1919, kỹ sư người Pháp Labbé cho đắp đập chắn suối, tạo thành hồ giữa thị trấn mới. Người Pháp gọi hồ là <strong>Grand Lac</strong> (Hồ Lớn). Đập được làm lại vào giữa những năm 1930, và năm 1953 hồ được đổi tên thành <strong>Xuân Hương</strong> theo đề nghị của ông Nguyễn Vỹ, Chủ tịch Hội đồng thị xã khi ấy.</p><p>Tên hồ đến nay vẫn có hai cách hiểu: có người cho rằng đặt theo nữ sĩ Hồ Xuân Hương, có người nói chỉ là “hương xuân” của hoa cỏ quanh hồ. Hồ là di tích danh lam thắng cảnh cấp quốc gia và từ lâu đã là không gian công cộng quan trọng nhất của Đà Lạt.</p>
<h2 id="t3">Làm gì ở hồ Xuân Hương?</h2>
<h3>Đi bộ một vòng hồ</h3><p>Lối đi bộ chạy gần như trọn quanh hồ. Một vòng mất khoảng 1,5–2 giờ nếu đi chậm và dừng chụp ảnh. Đoạn đẹp nhất là bờ phía đồi Cù và vườn hoa thành phố, nơi thông mọc sát mép nước. Đường có vài đoạn dốc nhẹ và băng qua đường xe chạy – đi giày thể thao, nhìn kỹ khi qua đường.</p>
<h3>Đạp xe quanh hồ</h3><p>Đạp xe – nhất là xe đạp đôi – vào buổi sáng hoặc chiều tối là cách nhiều cặp đôi chọn để vừa ngắm hồ vừa đỡ mỏi chân. Xe đạp cho thuê thường có ở các điểm ven hồ; hỏi giá và thời gian thuê trước khi nhận xe.</p>
<h3>Ngắm sương sớm và hoàng hôn</h3><p>Khoảng 5:30 – 7:00 sáng mùa khô, sương mỏng phủ mặt hồ, người dân đi tập thể dục quanh bờ – đây là lúc hồ đẹp và “Đà Lạt” nhất. Chiều muộn, mặt trời lặn phía đồi Cù nhuộm hồ màu cam.</p>
<h3>Ngồi cà phê, picnic bên hồ</h3><p>Ven hồ có nhiều quán cà phê nhìn ra mặt nước và những bãi cỏ dưới tán thông để ngồi nghỉ. Mang rác về, không cho cá ăn đồ ăn vặt.</p>
<h2 id="t4">Những điểm sát bên hồ</h2><ul><li><strong>Quảng trường Lâm Viên:</strong> nằm ngay bờ hồ, có hai khối kính hình bông hoa dã quỳ và nụ atiso – nơi tổ chức nhiều sự kiện, lễ hội.</li><li><strong>Vườn hoa thành phố Đà Lạt:</strong> ở đầu hồ phía bắc, nhiều loài hoa; vé khoảng 40.000 đồng người lớn (tham khảo 2026).</li><li><strong>Đồi Cù:</strong> đồi cỏ thoai thoải và sân golf ở bờ tây hồ.</li><li><strong>Chợ Đà Lạt:</strong> đi bộ vài phút từ cầu Ông Đạo; tối có <a href="../cho-dem-da-lat/index.html">chợ đêm</a>.</li><li><strong>Ga Đà Lạt:</strong> cách hồ khoảng 1 km về phía đông – xem bài <a href="../ga-da-lat/index.html">ga Đà Lạt</a>.</li></ul><p>Muốn ở gần hồ, xem mục ven hồ Xuân Hương trong bài <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>.</p>
<h2 id="t5">Giờ đẹp và mùa đẹp</h2><ul><li><strong>Sáng sớm mùa khô (tháng 11 – 4):</strong> trời trong, sương trên mặt hồ, lạnh – mang áo ấm.</li><li><strong>Cuối tháng 12 – đầu tháng 2:</strong> mai anh đào nở quanh hồ và các con đường gần đó. Xem <a href="../mai-anh-dao-da-lat/index.html">mai anh đào Đà Lạt</a>.</li><li><strong>Dịp Festival Hoa và Tết:</strong> quanh hồ trang trí nhiều, có sự kiện ở quảng trường; đông và kẹt xe – đi bộ thay vì chạy xe. Xem <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa Đà Lạt</a>.</li><li><strong>Mùa mưa (tháng 5 – 10):</strong> chiều hay mưa; nên đi buổi sáng.</li></ul>
<h2 id="t6">Hồ đang được làm sạch thế nào?</h2><p>Hồ nhận nước từ một lưu vực lớn phía thượng nguồn, có nhiều vườn rau hoa và khu dân cư, nên mùa khô các hồ lắng quanh hồ thường bị ô nhiễm, có mùi. Năm 2026, tỉnh Lâm Đồng triển khai dự án khoảng 48 tỷ đồng nạo vét và xây kè <strong>hồ lắng số 2</strong> – hồ nhỏ chặn rác và bùn trước khi chảy vào hồ Xuân Hương. Vì vậy ở vài đoạn phía thượng lưu bạn có thể gặp công trường. Mặt hồ vẫn được vớt rác định kỳ.</p><p>Du khách có thể góp phần bằng việc nhỏ: không xả rác, không đổ thức ăn thừa xuống hồ.</p>
<h2 id="t7">Lưu ý an toàn</h2><ul><li><strong>Tuyệt đối không bơi, không thách nhau bơi qua hồ.</strong> Hồ sâu, nước lạnh, đáy bùn; đã có người chết đuối khi thách nhau bơi qua hồ.</li><li>Cẩn thận khi băng qua đường quanh hồ – xe chạy khá nhanh ở các đoạn dốc.</li><li>Buổi tối nên đi ở đoạn có đèn, gần quảng trường và các quán.</li><li>Giữ trẻ nhỏ tránh xa mép kè.</li></ul>
'''
FAQ = [
 ('Hồ Xuân Hương có mất vé không?','Không. Hồ nằm giữa trung tâm Đà Lạt, mở cả ngày và không thu vé. Chỉ các điểm sát bên như vườn hoa thành phố mới bán vé.'),
 ('Đi bộ một vòng hồ Xuân Hương mất bao lâu?','Khoảng 1,5–2 giờ nếu đi chậm và dừng chụp ảnh. Lối đi có vài đoạn dốc nhẹ và băng qua đường xe chạy, nên đi giày thể thao.'),
 ('Hồ Xuân Hương có từ khi nào?','Năm 1919, kỹ sư Labbé cho đắp đập chắn suối Cam Ly tạo thành hồ, người Pháp gọi là Grand Lac. Năm 1953 hồ được đổi tên thành Xuân Hương.'),
 ('Tên hồ Xuân Hương có phải đặt theo nữ sĩ Hồ Xuân Hương?','Hiện có hai cách hiểu: một là tưởng nhớ nữ sĩ Hồ Xuân Hương, hai là chỉ “hương xuân” của hoa cỏ quanh hồ. Chưa có kết luận chắc chắn.'),
 ('Có được bơi ở hồ Xuân Hương không?','Không. Hồ sâu, nước lạnh và đáy bùn, không có khu bơi. Đã có người chết đuối khi thách nhau bơi qua hồ.'),
 ('Giờ nào ngắm hồ Xuân Hương đẹp nhất?','Sáng sớm khoảng 5:30–7:00 vào mùa khô, khi sương còn trên mặt hồ, và lúc hoàng hôn khi mặt trời lặn phía đồi Cù.'),
]
READ = [('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng'),('cho-dem-da-lat','Chợ đêm Đà Lạt'),
        ('ga-da-lat','Ga Đà Lạt'),('mai-anh-dao-da-lat','Mai anh đào Đà Lạt'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến'),('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?')]
SRC = [('Wikipedia – Xuân Hương Lake','https://en.wikipedia.org/wiki/Xu%C3%A2n_H%C6%B0%C6%A1ng_Lake'),
       ('Sài Gòn Giải Phóng – 48 tỷ đồng nạo vét, xây kè hồ lắng giữa Đà Lạt (2026)','https://sggp.org.vn/48-ty-dong-nao-vet-xay-ke-ho-lang-o-nhiem-giua-da-lat-post864397.html'),
       ('Vietnam Tourism – Quảng trường Lâm Viên và hồ Xuân Hương','https://www.vietnamtourism.com/vi/quang-truong-lam-vien-va-ho-xuan-huong-o-a-lat-huong-dan-ay'),
       ('VietnamPlus – Chấn chỉnh xả thải gây ô nhiễm hồ Xuân Hương','https://www.vietnamplus.vn/lam-dong-chan-chinh-tinh-trang-xa-thai-gay-o-nhiem-ho-xuan-huong-post934260.vnp'),
       ('VTC News – Thách nhau bơi qua hồ Xuân Hương, nam thanh niên chết đuối','https://www.vtcnews.vn/tieu-diem/boi-qua-ho-xuan-huong.html'),
       ('VinWonders – Vườn hoa thành phố Đà Lạt (giá vé 2026)','https://vinwonders.com/vi/bai-viet-du-lich/vuon-hoa-thanh-pho-da-lat/'),
       ('VinWonders – Hồ Xuân Hương Đà Lạt','https://vinwonders.com/vi/bai-viet-du-lich/ho-xuan-huong-da-lat/')]
ABOUT = {"@type":"TouristAttraction","name":"Hồ Xuân Hương","address":"Trung tâm Đà Lạt, phường Xuân Hương – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Hồ rộng khoảng 25 ha giữa trung tâm, miễn phí: lịch sử từ năm 1919, đi bộ một vòng hồ, giờ ngắm sương và hoàng hôn, các điểm sát bên và dự án làm sạch hồ năm 2026.',
  link_from=['ho-tuyen-lam-da-lat','cho-dem-da-lat','ga-da-lat'],
  plan_old='9. [ ] Hồ Xuân Hương',
  plan_new='9. [x] Hồ Xuân Hương – /blog/ho-xuan-huong-da-lat/ (đăng 12/12/2026)')
print('broken:', check_links())
