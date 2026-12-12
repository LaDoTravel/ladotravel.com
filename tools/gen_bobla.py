import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'thac-bobla-di-linh'; DATE = '2026-12-12'
H1 = 'Thác Bobla (Tea Bobla Waterfall) – ngọn thác lớn bên quốc lộ 20, giữa đồi chè Di Linh'
TITLE = 'Thác Bobla Di Linh: giá vé, xe điện, hồ bơi, đường đi | LaDo'
DESC = ('Thác Bobla (khu du lịch Tea Bobla Waterfall) ở xã Di Linh, Lâm Đồng (xã Liên Đầm cũ), sát quốc lộ 20: thác cao khoảng 40–60 m, '
        'xe điện xuống lòng khe, đồi chè, hồ bơi vô cực. Giá vé tham khảo, giờ mở cửa, đường đi từ Đà Lạt và Bảo Lộc, lưu ý.')
LEDE = ('<strong>Thác Bobla</strong> là ngọn thác lớn của vùng Di Linh, nằm ngay cạnh quốc lộ 20 – con đường nối Đà Lạt với Bảo Lộc và TP.HCM. '
        'Suối Đạ Riam đổ xuống một vách đá cao khoảng 40–60 m (mỗi nguồn ghi một số), tung bụi nước trắng cả lòng khe. '
        'Từ khoảng năm 2018, thác được đầu tư lại thành <strong>khu du lịch Tea Bobla Waterfall</strong> có xe điện, vườn chè, hồ bơi và vườn chim, '
        'nên rất hợp làm điểm dừng nửa ngày trên đường lên hoặc rời Đà Lạt.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thác Bobla có gì?'),('t3','Giá vé tham khảo'),('t4','Đường đi'),('t5','Mùa nào đẹp?'),
       ('t6','Lịch trình gợi ý'),('t7','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Thôn 8, sát quốc lộ 20, xã Di Linh, tỉnh Lâm Đồng (trước 7/2025 là xã Liên Đầm, huyện Di Linh)</td></tr>
<tr><td>Loại</td><td>Thác nước tự nhiên trong khu du lịch có quản lý (Tea Bobla Waterfall)</td></tr>
<tr><td>Chiều cao thác</td><td>Khoảng 40–60 m, chưa có số đo chính thức thống nhất</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 75–80 km theo quốc lộ 20, gần trung tâm Di Linh</td></tr>
<tr><td>Vé tham khảo</td><td>Khoảng 220.000 đ người lớn, 150.000 đ trẻ em (cao 1–1,4 m), đã gồm xe điện</td></tr>
<tr><td>Giờ mở cửa</td><td>Ban ngày; các nguồn ghi khác nhau – nên hỏi trước khi đi</td></tr>
</tbody></table></div>
<p>Thác thật, lòng khe sâu và nước rất mạnh, nhưng xung quanh có nhiều hạng mục xây thêm (hồ bơi, vườn chim, phòng trưng bày). LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: thác là chính, phần phục vụ khách khá nhiều.</p>
<h2 id="t2">Thác Bobla có gì?</h2>
<p>Khu du lịch chia theo độ sâu của lòng khe:</p><ul>
<li><strong>Khu cổng trên cao:</strong> vườn chè, quán cà phê, quầy vé, nhà vệ sinh, cửa hàng. Theo một người viết ghé tháng 11/2025, phần trước cửa soát vé có thể vào xem mà không cần mua vé.</li>
<li><strong>Xe điện xuống lòng khe:</strong> xe chở khách xuống giữa khe, dừng ở một cây cổ thụ lớn và phòng trưng bày đồ cổ (gốm, vật dụng xưa), rồi đi tiếp xuống đáy khe gần chân thác.</li>
<li><strong>Chân thác:</strong> đứng ở các điểm ngắm, bụi nước bay ướt áo, nghe tiếng thác rền vang – đây là phần đáng đến nhất.</li>
<li><strong>Hồ bơi vô cực 4 tầng</strong> nhìn ra núi rừng (theo các trang giới thiệu là đã gồm trong vé thường), <strong>vườn chim</strong> (công trắng, đại bàng, vẹt, đà điểu…), khu bonsai, vườn rau hữu cơ.</li>
<li><strong>Cắm trại, thưởng trà, cồng chiêng – cơm lam</strong> theo gói riêng, chủ yếu cho nhóm và đoàn.</li>
</ul>
<p>Đi tiếp xuống phía Bảo Lộc có <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a> – một thác lớn khác của Lâm Đồng; còn gần Đà Lạt thì xem <a href="../thac-da-lat/index.html">thác Datanla, Prenn, Pongour</a>.</p>
<h2 id="t3">Giá vé tham khảo</h2><div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Người lớn</th><th>Trẻ em 1–1,4 m</th></tr></thead><tbody>
<tr><td>Vé thường (tham quan + xe điện)</td><td>220.000 đ</td><td>150.000 đ</td></tr>
<tr><td>Vé thường + ăn trưa (nhóm trên 4 người)</td><td>360.000 đ</td><td>260.000 đ</td></tr>
<tr><td>Thưởng trà ngắm thác (nhóm trên 4 người)</td><td>340.000 đ</td><td>240.000 đ</td></tr>
<tr><td>Cắm trại 2 ngày 1 đêm</td><td>979.000 đ</td><td>699.000 đ</td></tr>
</tbody></table></div>
<p>Giá vé thường 220.000 đ được một người viết ghi lại khi ghé tháng 11/2025; bảng các gói lấy từ một trang hướng dẫn du lịch tổng hợp từ website của khu (mùa hè 2026). Giá có thể thay đổi, nhóm dưới 4 người thường giá cao hơn. <strong>Giờ mở cửa</strong> mỗi nguồn ghi một kiểu, nên gọi hoặc nhắn trang của khu du lịch trước khi đi, nhất là mùa mưa.</p>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ Đà Lạt:</strong> theo quốc lộ 20 xuống hướng Đức Trọng – Di Linh, khoảng 75–80 km, đi ô tô mất chừng 1,5–2 giờ. Thác nằm sát quốc lộ, trước khi vào trung tâm Di Linh.</li>
<li><strong>Từ Bảo Lộc:</strong> đi ngược quốc lộ 20 lên hướng Đà Lạt, qua trung tâm Di Linh là tới.</li>
<li><strong>Từ TP.HCM:</strong> đi quốc lộ 20 lên Bảo Lộc rồi Di Linh; thường ghép làm điểm dừng trước khi lên Đà Lạt. Xe khách tuyến TP.HCM – Đà Lạt đi ngang qua, nhưng xin xuống giữa đường thì phải tự lo chặng tiếp. Xem thêm <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</li>
</ul>
<h2 id="t5">Mùa nào đẹp?</h2>
<p>Mùa mưa (khoảng tháng 5 – 11) thác nhiều nước, hùng vĩ nhất nhưng nước thường đục màu đất đỏ, bụi nước làm lối đi trơn, và khu bơi có thể đóng khi nước lên cao (như dịp lũ cuối tháng 11/2025). Mùa khô (khoảng tháng 12 – 4) nước trong hơn, đi lại dễ hơn, thác nhỏ hơn. Cuối năm còn có thể ghép ngắm <a href="../mai-anh-dao-da-lat/index.html">mai anh đào</a> và dã quỳ dọc đường lên Đà Lạt.</p>
<h2 id="t6">Lịch trình gợi ý</h2><ol>
<li><strong>Trên đường TP.HCM → Đà Lạt:</strong> sáng ghé <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc</a> (đồi chè, thác Đambri), trưa ăn ở Di Linh, chiều vào thác Bobla khoảng 2 giờ rồi đi tiếp lên Đà Lạt.</li>
<li><strong>Từ Đà Lạt đi trong ngày:</strong> sáng xuất phát, tham quan thác Bobla và ăn trưa trong khu, chiều về lại Đà Lạt; có thể ghé thêm <a href="../thac-da-lat/index.html">thác Pongour</a> ở Đức Trọng trên đường.</li>
</ol>
<h2 id="t7">Lưu ý an toàn</h2><ul>
<li>Lối đi gần chân thác luôn ướt và trơn: mang giày đế bám, áo mưa mỏng, túi chống nước cho điện thoại.</li>
<li>Chỉ đứng ở các điểm ngắm và lối đi khu du lịch mở; không leo qua lan can, không xuống tắm ở hồ dưới chân thác khi khu chưa cho phép.</li>
<li>Khi mưa lớn hoặc nước lên nhanh, rời xa mép suối và làm theo hướng dẫn của nhân viên.</li>
<li>Đi xe máy trên quốc lộ 20 nên tránh đi tối; đoạn này nhiều xe tải, xe khách.</li>
</ul>
'''
FAQ = [
 ('Thác Bobla ở đâu?','Ở thôn 8, sát quốc lộ 20, xã Di Linh, tỉnh Lâm Đồng. Trước tháng 7/2025, nơi này thuộc xã Liên Đầm, huyện Di Linh; sau sáp nhập, xã Liên Đầm nhập vào xã Di Linh.'),
 ('Vé vào thác Bobla bao nhiêu?','Theo các nguồn 2025–2026, vé thường khoảng 220.000 đ người lớn và 150.000 đ trẻ em (cao 1–1,4 m), đã gồm xe điện; các gói có ăn trưa, thưởng trà, cắm trại giá cao hơn. Giá có thể thay đổi, nên hỏi trước.'),
 ('Thác Bobla cách Đà Lạt bao xa?','Khoảng 75–80 km theo quốc lộ 20, đi ô tô chừng 1,5–2 giờ.'),
 ('Có tắm ở thác Bobla được không?','Khu du lịch có hồ bơi vô cực nhìn ra núi rừng. Khi nước suối lên cao, khu bơi có thể đóng. Không tự ý xuống tắm ở hồ dưới chân thác.'),
 ('Thác Bobla còn mở cửa không?','Thác đang được khai thác trong khu du lịch Tea Bobla Waterfall; có bài viết của khách ghé tháng 11/2025 và các bài giới thiệu năm 2026. Mùa mưa lũ một số khu có thể tạm đóng, nên hỏi trước khi đi.'),
]
READ = [('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('thac-da-lat','Thác Datanla, Prenn, Pongour'),('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),
        ('khu-du-lich-rung-madagui','Khu du lịch rừng Madagui'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì')]
SRC = [('World of Waterfalls – Bobla Waterfall (khách ghé cuối tháng 11/2025: vé 220k gồm xe điện, các khu, suối Đạ Riam)','https://www.world-of-waterfalls.com/waterfalls/asia-bobla-waterfall/'),
       ('Explore Dalat – Bobla Waterfall (địa chỉ thôn 8 xã Liên Đầm; bảng giá các gói theo teabobla.com, mùa hè 2026)','https://explore-dalat.com/en/places/bobla-waterfall/'),
       ('Văn hóa và Phát triển – Thác Bobla cùng Tea Bobla Waterfall (21/5/2026: hồ bơi vô cực 4 tầng, vườn chim, cây cổ thụ)','https://vanhoavaphattrien.vn/lam-dong-thac-bobla-cung-tea-bobla-waterfall-tuyet-tac-thien-nhien-giua-dai-ngan-di-linh-diem-hen-nhat-dinh-phai-mot-lan-ghe-den-a33316.html'),
       ('Báo Lâm Đồng – Toàn văn Nghị quyết 1671/NQ-UBTVQH15 (xã Liên Đầm nhập vào xã Di Linh)','https://baolamdong.vn/toan-van-nghi-quyet-so-1671-nq-ubtvqh15-sap-xep-cac-dvhc-cap-xa-cua-tinh-lam-dong-nam-2025-255777.html'),
       ('VinWonders – Di Linh có gì chơi (7/2025)','https://vinwonders.com/vi/wonderpedia/news/di-linh-co-gi-choi/')]
ABOUT = {"@type":"TouristAttraction","name":"Thác Bobla – Tea Bobla Waterfall","address":"Thôn 8, quốc lộ 20, xã Di Linh, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Thác cao khoảng 40–60 m sát quốc lộ 20 (xã Di Linh): xe điện xuống lòng khe, đồi chè, hồ bơi vô cực. Giá vé tham khảo, đường đi từ Đà Lạt và Bảo Lộc, lưu ý an toàn.',
  link_from=['thac-dambri-bao-loc','bao-loc-co-gi-choi','thac-da-lat'],
  plan_old='24. [ ] Khu du lịch thác Bobla (Di Linh)',
  plan_new='24. [x] Khu du lịch thác Bobla (Di Linh) – /blog/thac-bobla-di-linh/ (đăng 12/12/2026; xã Di Linh, Liên Đầm cũ; vé 220k gồm xe điện theo nguồn 11/2025 + 2026; giờ mở cửa nguồn mâu thuẫn → không ghi)')
print('broken:', check_links())
