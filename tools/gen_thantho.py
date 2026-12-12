import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'ho-than-tho-delight-park-da-lat'; DATE = '2026-12-12'
H1 = 'Hồ Than Thở – Delight Park Đà Lạt: giá vé 2026, tour đêm ánh sáng và chuyện thật về truyền thuyết'
TITLE = 'Hồ Than Thở – Delight Park Đà Lạt: giá vé 2026, giờ mở cửa | LaDo'
DESC = ('Hồ Than Thở nay nằm trong Delight Park – công viên hoa và ánh sáng khoảng 39 ha, cách trung tâm Đà Lạt 6–7 km, mở 9:00–22:00. '
        'Giá vé chính thức 12/2026 (150.000 đồng), tour đêm, show nhạc nước, đồi thông Hai Mộ và sự thật về truyền thuyết Hoàng Tùng – Mai Nương.')
LEDE = ('<strong>Hồ Than Thở</strong> là hồ nhỏ giữa đồi thông phía đông bắc Đà Lạt, di tích danh thắng cấp quốc gia từ năm 1999. '
        'Từ năm 2025, hồ và rừng thông quanh hồ được cải tạo thành <strong>Delight Park</strong> – công viên hoa và ánh sáng khoảng 39 ha, mở đến 22:00. '
        'Vé vào cửa trên trang bán vé chính thức hiện là 150.000 đồng người lớn (áp dụng đến 20/12/2026), tour đêm và show nhạc nước tính thêm.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Từ hồ bị lãng quên đến Delight Park'),('t3','Truyền thuyết Hoàng Tùng – Mai Nương: có thật không?'),
       ('t4','Giá vé 2026'),('t5','Có gì ban ngày, có gì ban đêm?'),('t6','Đường đi'),('t7','Nên đi thế nào?'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Đường Hồ Xuân Hương (Google Maps ghi số 113, trang bán vé ghi số 80), phường Lâm Viên – Đà Lạt</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 6–7 km về phía đông bắc (15 phút đi xe)</td></tr>
<tr><td>Giờ mở cửa</td><td>9:00 – 22:00; tour đêm khoảng 18:00 – 22:00</td></tr>
<tr><td>Vé vào cửa</td><td>150.000 đồng người lớn; 110.000 đồng trẻ em và người cao tuổi; tặng voucher ăn uống (giá chính thức, áp dụng đến 20/12/2026, trừ lễ Tết)</td></tr>
<tr><td>Diện tích</td><td>Khu công viên khoảng 39 ha; mặt hồ khoảng 5 ha</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,4 sao trên Google Maps (xem 12/12/2026)</td></tr>
</tbody></table></div>
<p>Hồ Than Thở ngày nay không còn là hồ hoang vắng như trong thơ ca. Nó đã thành một công viên có vé, có đèn, có show diễn. Phần thiên nhiên còn lại là mặt hồ nhỏ và rừng thông bao quanh. LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong>; điểm mạnh nhất của Delight Park là <strong>chơi buổi tối</strong> – điều mà Đà Lạt vốn thiếu.</p>
<h2 id="t2">Từ hồ bị lãng quên đến Delight Park</h2><p>Hồ Than Thở nằm trên đồi cao khoảng 1.500 m. Sau năm 1975 hồ từng được đổi tên thành hồ Sương Mai, nhưng người dân vẫn quen gọi là Than Thở. Hồ được công nhận là danh thắng cấp quốc gia năm 1999.</p><p>Nhiều năm liền, khu vực này xuống cấp: theo báo Diễn đàn Doanh nghiệp, hồ bị ô nhiễm từ đầu nguồn, đất hồ lắng bị lấn chiếm, xung quanh là ki-ốt và chợ tự phát. Cuối năm 2023, thành phố Đà Lạt duyệt quy hoạch nâng cấp khu du lịch hồ Than Thở rộng 39 ha; doanh nghiệp đầu tư cải tạo thành <strong>Delight Park</strong> – công viên hoa và ánh sáng nghệ thuật giữa rừng thông, giữ lại hồ và đồi thông Hai Mộ.</p>
<h2 id="t3">Truyền thuyết Hoàng Tùng – Mai Nương: có thật không?</h2><p>Hầu hết bài viết đều kể chuyện tướng quân Hoàng Tùng thời Tây Sơn và người yêu Mai Nương: nàng nghe tin chàng tử trận nên tự vẫn bên hồ, chàng trở về thì đau buồn chết theo. Tuy vậy, cả <strong>Báo Lâm Đồng</strong> lẫn <strong>Báo Nhân Dân</strong> đã có bài phân tích cho rằng đây là câu chuyện <strong>được dựng lên, không có căn cứ lịch sử</strong>: người Việt chỉ đến cao nguyên Lang Biang muộn hơn thời Tây Sơn khoảng hai thế kỷ.</p><p>Vì vậy, hãy nghe chuyện Hoàng Tùng – Mai Nương như một câu chuyện dân gian đẹp, không phải sử thật. <strong>Đồi thông Hai Mộ</strong> bên hồ gắn với một câu chuyện tình khác, gần đây hơn, của một đôi trai gái Đà Lạt.</p>
<h2 id="t4">Giá vé 2026</h2><div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Người lớn</th><th>Trẻ em (1–1,4 m) và người từ 60 tuổi</th></tr></thead><tbody>
<tr><td>Vé vào cửa ngày và đêm (chính thức)</td><td>150.000 đồng + voucher ăn uống 50.000 đồng</td><td>110.000 đồng + voucher 30.000 đồng</td></tr>
<tr><td>Vé + tour đêm “Bồng Lai Tiên Cảnh”</td><td>Khoảng 333.000 – 360.000 đồng</td><td>Khoảng 270.000 đồng</td></tr>
<tr><td>Vé + show nhạc nước “Sử Thi Âu Lạc”</td><td>Khoảng 370.000 – 400.000 đồng</td><td>Khoảng 300.000 đồng</td></tr>
<tr><td>Combo vé + tour đêm + show</td><td>Khoảng 640.000 đồng</td><td>Khoảng 480.000 đồng</td></tr>
</tbody></table></div><p>Giá vé vào cửa lấy từ bảng giá trên trang bán vé chính thức (xem ngày 12/12/2026, áp dụng đến 20/12/2026, không áp dụng lễ Tết). Giá các combo tổng hợp từ các kênh bán vé năm 2026, có thể khác tùy kênh và thời điểm. Trẻ dưới 1 m miễn vé. Bài cũ ghi vé hồ Than Thở 20.000 đồng là giá trước khi cải tạo.</p>
<h2 id="t5">Có gì ban ngày, có gì ban đêm?</h2>
<h3>Ban ngày: hồ, rừng thông, vườn hoa</h3><p>Dạo quanh hồ, đi trong rừng thông, xem các vườn hoa (theo giới thiệu của khu, khoảng 30 ha hoa) và tượng, tiểu cảnh. Sáng sớm mùa khô, mặt hồ có sương – nhưng lưu ý khu mở cửa lúc 9:00.</p>
<h3>Đồi thông Hai Mộ và vườn tình yêu</h3><p>Hai ngôi mộ nằm trên triền đồi thông cạnh hồ, nay được gìn giữ trong không gian công viên. Hãy giữ yên lặng và tôn trọng khi ghé thăm.</p>
<h3>Ban đêm: rừng thông ánh sáng</h3><p>Từ khoảng 18:00, rừng thông được chiếu sáng với nhiều không gian ánh sáng, âm thanh theo cảm hứng truyện cổ. Đây là trải nghiệm đáng tiền nhất của Delight Park, hợp với gia đình và cặp đôi.</p>
<h3>Show nhạc nước Sử Thi Âu Lạc</h3><p>Chương trình nhạc nước, ánh sáng và trình chiếu 3D trên hồ, thường diễn ra khoảng 19:30 – 20:45 tùy mùa. Mua vé có kèm show nếu muốn xem.</p>
<h2 id="t6">Đường đi</h2><p>Từ trung tâm Đà Lạt, đi đường Phan Chu Trinh hoặc Quang Trung về phía đông bắc, rồi theo đường Hồ Xuân Hương (con đường này chạy ra hồ Than Thở, khác với hồ Xuân Hương ở trung tâm). Khoảng 15 phút đi xe máy hoặc taxi. Buổi tối về khuya nên đặt xe trước.</p><p>Gần đó có <a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a> (cùng phía bắc – đông bắc) và các vườn dâu – xem <a href="../vuon-dau-tay-da-lat/index.html">vườn dâu tây Đà Lạt</a>.</p>
<h2 id="t7">Nên đi thế nào?</h2><ul><li><strong>Muốn xem cả ngày lẫn đêm:</strong> đến khoảng 16:00, dạo hồ và rừng thông lúc trời còn sáng, ăn tối bằng voucher, rồi đi tour đêm và xem show.</li><li><strong>Chỉ muốn ngắm hồ, rừng thông:</strong> mua vé vào cửa, đi buổi sáng sau 9:00 – nhưng nếu bạn tìm cảnh hồ rừng tự nhiên, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> hay <a href="../thung-lung-vang-ho-suoi-vang/index.html">hồ Suối Vàng</a> sẽ hợp hơn.</li><li><strong>Mang áo ấm dày:</strong> tối ở đồi thông rất lạnh, nhất là tháng 12 – 2.</li><li><strong>Mùa mưa (tháng 5 – 10):</strong> chiều tối hay mưa, show ngoài trời có thể thay đổi; xem thông báo của khu trước khi đi.</li><li>Không bơi, không lội xuống hồ; giữ trẻ nhỏ bên cạnh khi đi trong rừng tối.</li></ul>
'''
FAQ = [
 ('Giá vé Delight Park – hồ Than Thở 2026 bao nhiêu?','Trang bán vé chính thức ghi vé vào cửa 150.000 đồng người lớn, 110.000 đồng trẻ em và người cao tuổi, kèm voucher ăn uống 50.000/30.000 đồng (áp dụng đến 20/12/2026, không áp dụng lễ Tết). Tour đêm và show nhạc nước tính thêm, combo đầy đủ khoảng 640.000 đồng người lớn.'),
 ('Delight Park mở cửa mấy giờ?','Từ 9:00 đến 22:00 hằng ngày. Tour đêm trong rừng thông bắt đầu khoảng 18:00; show nhạc nước thường diễn ra khoảng 19:30–20:45 tùy mùa.'),
 ('Hồ Than Thở còn vào xem miễn phí được không?','Không. Từ khi cải tạo, hồ và rừng thông quanh hồ nằm trong Delight Park, phải mua vé vào cửa.'),
 ('Chuyện tình Hoàng Tùng – Mai Nương có thật không?','Báo Lâm Đồng và Báo Nhân Dân đều có bài cho rằng đây là câu chuyện được dựng lên, không có căn cứ lịch sử, vì người Việt đến cao nguyên Lang Biang muộn hơn thời Tây Sơn khoảng hai thế kỷ. Nên xem đây là truyền thuyết dân gian.'),
 ('Hồ Than Thở cách trung tâm Đà Lạt bao xa?','Khoảng 6–7 km về phía đông bắc, đi xe khoảng 15 phút theo đường Hồ Xuân Hương (con đường dẫn ra hồ Than Thở).'),
 ('Delight Park có hợp với trẻ nhỏ không?','Hợp, nhất là buổi tối với rừng thông ánh sáng và show nhạc nước. Trẻ dưới 1 m miễn vé. Nhớ mang áo ấm và giữ trẻ bên cạnh khi đi trong khu rừng tối.'),
]
READ = [('thung-lung-tinh-yeu-doi-mong-mo','Thung lũng Tình Yêu và Đồi Mộng Mơ'),('ho-xuan-huong-da-lat','Hồ Xuân Hương Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),
        ('cho-dem-da-lat','Chợ đêm Đà Lạt'),('vuon-dau-tay-da-lat','Vườn dâu tây Đà Lạt'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('Delight Park – trang bán vé chính thức (bảng giá đến 20/12/2026)','https://ticketing.delightparkdalat.com/'),
       ('Diễn đàn Doanh nghiệp – Delight Park: thiên đường âm thanh, ánh sáng giữa lòng Đà Lạt (6/2025)','https://diendandoanhnghiep.vn/delight-park-thien-duong-am-thanh-anh-sang-giua-long-da-lat-10155381.html'),
       ('Znews – Khung cảnh như cổ tích tại rừng ánh sáng Đà Lạt','https://znews.vn/khung-canh-nhu-co-tich-tai-rung-anh-sang-da-lat-post1655170.html'),
       ('Báo Lâm Đồng – “Huyền thoại hồ Than Thở”, một câu chuyện bịa đặt vô căn cứ','https://baolamdong.vn/huyen-thoai-ho-than-tho-mot-cau-chuyen-bia-dat-vo-can-cu-382300.html'),
       ('Báo Nhân Dân – Tôn vinh nhưng xin đừng ngụy tạo','https://nhandan.vn/ton-vinh-nhung-xin-dung-nguy-tao-post893116.html'),
       ('MIA.vn – Hồ Than Thở (tên Sương Mai sau 1975)','https://mia.vn/cam-nang-du-lich/ho-than-tho-buc-tranh-thien-nhien-day-huyen-bi-1351'),
       ('Google Maps – Delight Park Dalat (xem 12/12/2026)','https://www.google.com/maps/search/Delight+Park+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Hồ Than Thở – Delight Park Đà Lạt","address":"Đường Hồ Xuân Hương, phường Lâm Viên – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Hồ Than Thở nay nằm trong công viên hoa và ánh sáng Delight Park, mở đến 22:00: giá vé chính thức 12/2026, tour đêm, show nhạc nước và sự thật về truyền thuyết Hoàng Tùng – Mai Nương.',
  link_from=['thung-lung-tinh-yeu-doi-mong-mo','ho-xuan-huong-da-lat'],
  plan_old='12. [ ] Hồ Than Thở – Delight Park',
  plan_new='12. [x] Hồ Than Thở – Delight Park – /blog/ho-than-tho-delight-park-da-lat/ (đăng 12/12/2026)')
print('broken:', check_links())
