import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links, ROOT
SLUG = 'thac-pongour'; DATE = '2026-12-12'
H1 = 'Thác Pongour – “Nam thiên đệ nhất thác” 7 tầng đá, cách Đà Lạt khoảng 50 km'
TITLE = 'Thác Pongour 2026: giá vé, đường đi từ Đà Lạt, mùa đẹp | LaDo'
DESC = ('Thác Pongour (thác 7 tầng) ở xã Tân Hội, Lâm Đồng, cách Đà Lạt khoảng 45–50 km: vé khoảng 20.000 đồng, '
        'đường đi qua quốc lộ 20, mùa nước đẹp, lễ hội rằm tháng Giêng, truyền thuyết nàng Kanai và lưu ý an toàn.')
LEDE = ('<strong>Thác Pongour</strong> là ngọn thác rộng nhất quanh Đà Lạt: nước đổ từ độ cao gần 40 m qua <strong>7 tầng đá</strong> '
        'trải dài hơn 100 m giữa rừng. Thác nằm ở xã Tân Hội (xã Tân Thành cũ, huyện Đức Trọng cũ), cách trung tâm Đà Lạt khoảng 45–50 km, '
        'đi xe chừng 1 giờ. Vé vào cổng chỉ khoảng 20.000 đồng – một trong những điểm thiên nhiên rẻ và hoang sơ nhất tỉnh Lâm Đồng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thác Pongour có gì đẹp?'),('t3','Đường đi từ Đà Lạt'),('t4','Giá vé, giờ mở cửa, dịch vụ'),
       ('t5','Mùa nào đẹp?'),('t6','Lễ hội thác Pongour'),('t7','Truyền thuyết và tên gọi'),('t8','Ghép lịch trình'),('t9','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Xã Tân Hội, tỉnh Lâm Đồng (trước sáp nhập 2025: xã Tân Thành, huyện Đức Trọng; nhiều trang du lịch ghi “thôn Tân Nghĩa, xã Ninh Gia”)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 45–50 km, chừng 1 giờ đi ô tô hoặc xe máy</td></tr>
<tr><td>Vé vào cổng</td><td>Khoảng 20.000 đồng người lớn, 10.000 đồng trẻ em (tham khảo)</td></tr>
<tr><td>Giờ mở cửa</td><td>Hằng ngày, khoảng 7:00 – 17:00 (các nguồn ghi lệch nhau đến 18:00)</td></tr>
<tr><td>Danh hiệu</td><td>Thắng cảnh cấp quốc gia, công nhận năm 2000</td></tr>
<tr><td>Lễ hội</td><td>Rằm tháng Giêng âm lịch hằng năm</td></tr>
</tbody></table></div>
<p>Pongour là thác tự nhiên, không có công viên hay tiểu cảnh lớn bao quanh. LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên</strong>. Đổi lại, đường xa hơn Datanla và Prenn, nên cần dành ít nhất nửa ngày.</p>
<h2 id="t2">Thác Pongour có gì đẹp?</h2><ul>
<li><strong>Bảy tầng đá rộng:</strong> thác không cao vút mà trải ngang, nước chia thành nhiều dải trắng đổ qua từng bậc đá xếp lớp – vì thế còn gọi là “thác bảy tầng”.</li>
<li><strong>Hồ và bãi đá dưới chân thác:</strong> mùa khô nước hiền, lộ ra những phiến đá rộng để ngồi nghỉ và chụp ảnh toàn cảnh thác.</li>
<li><strong>Rừng xung quanh:</strong> đường xuống thác đi giữa rừng cây, mát và yên tĩnh hơn hẳn các thác gần thành phố.</li>
<li><strong>Không gian dã ngoại:</strong> có chỗ trống cạnh thác để picnic; nhiều nhóm tổ chức cắm trại, nướng BBQ (hỏi ban quản lý về chỗ được phép).</li>
</ul>
<p>Một trang du lịch ghi nhận thác <strong>ít nước hơn trước do hoạt động thủy điện</strong> ở thượng nguồn – nên đừng kỳ vọng cảnh nước tung bọt quanh năm như ảnh cũ.</p>
<h2 id="t3">Đường đi từ Đà Lạt</h2>
<p>Từ trung tâm Đà Lạt, đi cao tốc Liên Khương – Prenn hoặc đèo Prenn xuống Liên Khương, rồi theo <strong>quốc lộ 20</strong> hướng về Bảo Lộc – TP.HCM. Tới khoảng <strong>Km 260</strong> thì rẽ phải vào đường nhựa nhỏ, đi thêm khoảng 6–7 km là tới cổng khu du lịch. Đi từ TP.HCM lên thì rẽ trái ở cùng ngã rẽ này. Lần đầu đi nên mở Google Maps điểm “Thác Pongour”.</p>
<ul>
<li><strong>Xe máy:</strong> tiện nhất cho người quen chạy đường dài; quốc lộ 20 nhiều xe tải, đoạn đường vào thác có cua. Xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>.</li>
<li><strong>Ô tô có tài xế / taxi:</strong> hợp với gia đình, nhóm 3–4 người; nên hỏi giá trọn gói đi – chờ – về. Xem <a href="../thue-xe-o-to-da-lat/index.html">thuê xe ô tô Đà Lạt</a>.</li>
<li><strong>Tour ghép:</strong> nhiều tour “thác” trong ngày ghép Pongour với Datanla, chùa Linh Ẩn… Xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a>.</li>
</ul>
<p>Thác nằm khá gần sân bay Liên Khương, nên có thể ghé trên đường ra sân bay hoặc trên đường lên Đà Lạt từ hướng Bảo Lộc.</p>
<h2 id="t4">Giá vé, giờ mở cửa, dịch vụ</h2><div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Mức tham khảo</th></tr></thead><tbody>
<tr><td>Vé người lớn</td><td>Khoảng 20.000 đồng</td></tr>
<tr><td>Vé trẻ em</td><td>Khoảng 10.000 đồng</td></tr>
<tr><td>Gửi xe máy</td><td>Khoảng 5.000 – 10.000 đồng</td></tr>
<tr><td>Xe đưa đón từ bãi xe xuống thác</td><td>Khoảng 15.000 đồng/người/lượt (theo Vinpearl, 12/2025)</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 7:00 – 17:00 hằng ngày</td></tr>
</tbody></table></div>
<p>Giá trên tổng hợp từ các trang du lịch 2023–2025; chưa thấy bảng giá chính thức năm 2026 nên hãy xem lại tại quầy vé. Từ bãi xe đi bộ xuống thác khoảng 15 phút: có đường chính dốc thoải và một lối tắt nhiều bậc thang (ngắn hơn nhưng mệt hơn khi leo lên). Trong khu có quán ăn với các món kiểu núi rừng như cơm lam, gà nướng.</p>
<h2 id="t5">Mùa nào đẹp?</h2><ul>
<li><strong>Mùa mưa (khoảng tháng 5 – 10, nhiều nước nhất tháng 7 – 9):</strong> thác đổ trắng xóa, mạnh và hùng vĩ. Đường trơn, đá ướt – đi buổi sáng, tránh chiều mưa.</li>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> nước hiền, chảy qua các tầng đá như những dải lụa, dễ đi lại, dễ chụp ảnh – hợp với gia đình có trẻ nhỏ.</li>
<li><strong>Tháng 12:</strong> đầu mùa khô, trời trong; đi được nhưng đừng mong thác cuồn cuộn. Xem thêm <a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>.</li>
</ul>
<h2 id="t6">Lễ hội thác Pongour</h2>
<p>Lễ hội thác Pongour diễn ra vào <strong>rằm tháng Giêng âm lịch</strong> hằng năm (năm 2027 rơi vào cuối tháng 2), với cồng chiêng, múa của đồng bào K'Ho và các trò chơi dân gian như nhảy sạp, ném còn. Theo báo Lâm Đồng và Thương hiệu &amp; Công luận, lễ hội tháng 3/2026 thu hút hơn 2.800 lượt khách dù rơi vào giữa tuần. Ngày lễ hội rất đông, nên đến sớm. Đọc thêm <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">cồng chiêng Tây Nguyên ở Lâm Đồng</a>.</p>
<h2 id="t7">Truyền thuyết và tên gọi</h2>
<p>Truyện kể của người K'Ho nói về nữ tù trưởng <strong>Kanai</strong> thuần dưỡng được bốn con tê giác để cùng bảo vệ buôn làng. Khi nàng mất, mái tóc hóa thành dòng thác, còn sừng tê giác hóa thành những tầng đá. Tên “Pongour” thường được giải thích là “bốn sừng tê giác” trong tiếng K'Ho. Người Pháp từng gọi đây là thác đẹp bậc nhất Đông Dương; tên “Nam thiên đệ nhất thác” được nhiều bài viết gắn với vua Bảo Đại. Năm 2000, thác được công nhận là thắng cảnh cấp quốc gia.</p>
<h2 id="t8">Ghép lịch trình</h2><ul>
<li><strong>Một ngày đi thác:</strong> Datanla buổi sáng → Prenn (tùy chọn) → ăn trưa dọc đường → Pongour buổi chiều → về Đà Lạt trước khi tối. Chi tiết ở <a href="../thac-da-lat/index.html">thác Đà Lạt</a>.</li>
<li><strong>Trên đường xuống phía nam:</strong> Pongour → thác Đambri (Bảo Lộc) – xem <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a> và <a href="../thac-bobla-di-linh/index.html">thác Bobla</a> nếu đi theo quốc lộ 20.</li>
<li><strong>Ngày bay về:</strong> trả phòng sớm, ghé Pongour rồi ra sân bay Liên Khương.</li>
</ul>
<h2 id="t9">Lưu ý an toàn</h2><ul>
<li>Đi giày đế bám; đá quanh thác có rêu, rất trơn, nhất là mùa mưa.</li>
<li>Không tắm, không leo lên mép các tầng đá ngoài lối đi; nước thác mùa mưa có thể dâng nhanh.</li>
<li>Theo dõi trời: mưa lớn ở thượng nguồn thì rời xa lòng thác.</li>
<li>Chạy xe cẩn thận trên quốc lộ 20 (nhiều xe tải) và đường vào thác có cua gấp.</li>
<li>Mang rác về hoặc bỏ đúng chỗ, không khắc tên lên đá.</li>
</ul>
'''
FAQ = [
 ('Thác Pongour ở đâu, thuộc xã nào?','Thác Pongour thuộc xã Tân Hội, tỉnh Lâm Đồng (trước tháng 7/2025 là xã Tân Thành, huyện Đức Trọng; nhiều trang du lịch ghi xã Ninh Gia). Thác cách trung tâm Đà Lạt khoảng 45–50 km.'),
 ('Giá vé thác Pongour bao nhiêu?','Khoảng 20.000 đồng người lớn và 10.000 đồng trẻ em, gửi xe máy khoảng 5.000–10.000 đồng; xe đưa đón xuống thác khoảng 15.000 đồng/lượt. Đây là giá tham khảo từ các trang du lịch, nên xem lại tại quầy.'),
 ('Từ Đà Lạt đi thác Pongour mất bao lâu?','Khoảng 1 giờ. Đi xuống Liên Khương rồi theo quốc lộ 20 hướng Bảo Lộc, tới khoảng Km 260 rẽ phải, đi thêm khoảng 6–7 km.'),
 ('Thác Pongour mùa nào đẹp nhất?','Mùa mưa (tháng 7–9) thác nhiều nước và hùng vĩ nhất; mùa khô (tháng 11–4) nước hiền, dễ đi lại và chụp ảnh các tầng đá.'),
 ('Lễ hội thác Pongour tổ chức khi nào?',"Vào rằm tháng Giêng âm lịch hằng năm, có cồng chiêng, múa và trò chơi dân gian của đồng bào K'Ho."),
 ('Có được tắm ở thác Pongour không?','Không nên. Đá trơn, nước có thể dâng nhanh vào mùa mưa; chỉ nên đi trên lối đi và chụp ảnh từ bãi đá an toàn.'),
]
READ = [('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('thac-bobla-di-linh','Thác Bobla Di Linh'),
        ('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('cong-chieng-tay-nguyen-lam-dong','Cồng chiêng Tây Nguyên ở Lâm Đồng')]
SRC = [('Báo Lâm Đồng – Pongour, khúc tự tình của “Nam thiên đệ nhất thác” (3/2026, xã Tân Hội)','https://baolamdong.vn/pongour-khuc-tu-tinh-cua-nam-thien-de-nhat-thac-giua-dai-ngan-tay-nguyen-428324.html'),
       ('Thương hiệu & Công luận – Hơn 2.800 du khách trẩy hội thác Pongour (3/2026)','https://thuonghieucongluan.com.vn/lam-dong-hon-2-800-du-khach-tray-hoi-thac-pongour-ngay-ram-thang-gieng-a307461.html'),
       ('Vinpearl – Thác Pongour (12/2025: vé, giờ, đường đi Km 260, xe đưa đón)','https://vinpearl.com/vi/thac-pongour-da-lat'),
       ('VinWonders – Thác Pongour Đà Lạt (7/2025)','https://vinwonders.com/vi/wonderpedia/news/thac-pongour-da-lat/'),
       ('MIA.vn – Thác Pongour (hai lối xuống thác, ít nước do thủy điện)','https://mia.vn/cam-nang-du-lich/thac-pongour-da-lat-voi-ve-dep-mo-mang-xung-danh-nam-thien-de-nhat-thac-1360'),
       ('Báo Pháp Luật Việt Nam – Truyền thuyết Pongour (thắng cảnh quốc gia năm 2000)','https://baophapluat.vn/truyen-thuyet-pongour-va-ve-dep-hung-vi-o-nam-thien-de-nhat-thac-post337234.html')]
ABOUT = {"@type":"TouristAttraction","name":"Thác Pongour","address":"Xã Tân Hội, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)

# Sửa địa chỉ cũ trong bài thác Đà Lạt (vi) + thêm link sang bài riêng
p = f'{ROOT}/blog/thac-da-lat/index.html'; s = open(p).read()
s = s.replace('Khoảng 45–50 km (xã Ninh Gia)', 'Khoảng 45–50 km (xã Tân Hội)')
s = s.replace('<p>Pongour ở xã Ninh Gia (vùng Đức Trọng cũ),', '<p>Pongour ở xã Tân Hội (xã Tân Thành, huyện Đức Trọng cũ),')
s = s.replace('hoặc đi tour ghép “thác” mà nhiều khách sạn ở Đà Lạt bán.</p>',
              'hoặc đi tour ghép “thác” mà nhiều khách sạn ở Đà Lạt bán. Xem bài riêng: <a href="../thac-pongour/index.html">thác Pongour – giá vé, đường đi, lễ hội</a>.</p>', 1)
assert 'Ninh Gia' not in s and '../thac-pongour/' in s
open(p,'w').write(s)

publish(SLUG, DATE, H1,
  'Thác 7 tầng đá rộng hơn 100 m ở xã Tân Hội, cách Đà Lạt khoảng 50 km, vé khoảng 20.000 đồng: đường đi qua quốc lộ 20, mùa nước đẹp, lễ hội rằm tháng Giêng và lưu ý an toàn.',
  link_from=['thac-dambri-bao-loc','thac-bobla-di-linh','tour-da-lat-1-ngay'],
  plan_old='- [ ] Thác Pongour (bài riêng)',
  plan_new='- [x] Thác Pongour (bài riêng) – /blog/thac-pongour/ (đăng 12/12/2026; xã Tân Hội theo báo Lâm Đồng 3/2026, Tân Thành cũ; vé 20k tham khảo; giờ nguồn lệch 7–17/8–18; sửa "Ninh Gia" trong bài thác Đà Lạt)')
print('broken:', check_links())
