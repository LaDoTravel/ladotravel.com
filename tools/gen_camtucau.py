import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'vuon-cam-tu-cau-trai-mat-da-lat'; DATE = '2026-12-12'
H1 = 'Vườn cẩm tú cầu Trại Mát Đà Lạt – cánh đồng hoa xanh tím ở Xuân Thọ, đường đi, vé, mùa hoa'
TITLE = 'Vườn cẩm tú cầu Trại Mát Đà Lạt: đường đi, vé, mùa hoa | LaDo'
DESC = ('Cánh đồng cẩm tú cầu Trại Mát (thôn Lộc Quý, Xuân Thọ cũ – nay phường Xuân Trường – Đà Lạt) rộng khoảng 2 ha, cách trung tâm 10–15 km. '
        'Đường đi theo Quốc lộ 20, vé tham khảo, mùa hoa, cách chụp ảnh và lưu ý khi vào vườn của nhà nông.')
LEDE = ('<strong>Vườn cẩm tú cầu Trại Mát</strong> là cánh đồng cẩm tú cầu của một gia đình nhà nông ở thôn Lộc Quý (xã Xuân Thọ cũ), phía đông Đà Lạt. '
        'Khoảng 2 ha hoa xanh, tím, hồng trải trên sườn đồi, có lối đi nhỏ giữa các luống để khách chụp ảnh với một khoản phí nhỏ. '
        'Bài này cho bạn biết đường đi, vé tham khảo, mùa nào hoa đẹp và cách tham quan để không làm hỏng vườn của người trồng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Vườn có gì?'),('t3','Đường đi'),('t4','Vé và giờ mở cửa'),('t5','Mùa hoa'),('t6','Lưu ý và mẹo chụp ảnh'),('t7','Nơi khác ngắm cẩm tú cầu'),('t8','Đi kết hợp gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Tổ 1, thôn Lộc Quý, xã Xuân Thọ cũ – từ 1/7/2025 thuộc <strong>phường Xuân Trường – Đà Lạt</strong></td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 10 – 15 km về phía đông, theo Quốc lộ 20 hướng Trại Mát</td></tr>
<tr><td>Quy mô</td><td>Khoảng 2 ha cẩm tú cầu trên sườn đồi</td></tr>
<tr><td>Vé</td><td>Khoảng 15.000 – 20.000 đồng/người (tham khảo, theo các trang du lịch 2025)</td></tr>
<tr><td>Giờ</td><td>Ban ngày, các trang ghi khoảng 7:00 – 17:00 (tham khảo)</td></tr>
<tr><td>Đẹp nhất</td><td>Buổi sáng; hoa nhiều từ khoảng tháng 5 đến cuối năm và dịp quanh Tết</td></tr>
</tbody></table></div>
<p>LaDo Travel xếp nơi này <strong>3/5 về thiên nhiên</strong>: đây là cảnh quan nông nghiệp – ruộng hoa do người trồng – không phải rừng hay thác. Bù lại, đây là một trong những cánh đồng cẩm tú cầu rộng và đúng chất “vườn nhà nông” nhất quanh Đà Lạt, giá vào rẻ, không đông như các khu du lịch lớn.</p>
<h2 id="t2">Vườn có gì?</h2>
<ul><li><strong>Cánh đồng cẩm tú cầu:</strong> hàng nghìn gốc hoa xanh dương, tím, hồng nhạt, trắng trồng thành luống theo sườn đồi. Màu hoa cẩm tú cầu thay đổi theo độ chua của đất, nên cùng một vườn có nhiều sắc khác nhau.</li>
<li><strong>Lối đi giữa luống:</strong> khách đi trên lối mòn có sẵn để chụp ảnh; xung quanh là đồi núi và ruộng rau của vùng Trại Mát – Xuân Thọ.</li>
<li><strong>Vài tiểu cảnh chụp ảnh:</strong> một số trang có nhắc cổng “cung trăng”, cầu “cầu vồng” nhỏ dựng trong vườn. Đây là phần phụ, cảnh chính vẫn là ruộng hoa.</li>
<li><strong>Mua hoa tại vườn:</strong> có thể mua cành cẩm tú cầu mang về (các trang ghi khoảng 20.000 đồng/cành, tham khảo).</li></ul>
<h2 id="t3">Đường đi</h2>
<p>Từ trung tâm Đà Lạt, đi theo <strong>Quốc lộ 20</strong> về hướng Trại Mát (hướng đi Đơn Dương – Phan Rang). Đường đi ngang khu chùa Linh Phước (chùa Ve Chai). Trước và sau khu ga Trại Mát có biển chỉ dẫn rẽ vào thôn Lộc Quý; từ đó đi đường nhỏ vào vườn. Đi xe máy hoặc taxi khoảng 25 – 35 phút.</p>
<ul><li>Các trang du lịch mô tả lối rẽ hơi khác nhau, nên <strong>lưu sẵn bản đồ</strong> và tìm “cẩm tú cầu Trại Mát” trên Google Maps; khi cần thì hỏi người dân.</li>
<li>Đường vào vườn là đường làng nhỏ, có biển chỉ dẫn – khách nhận xét khá dễ đi; xe ô tô lớn nên hỏi trước chỗ đỗ.</li>
<li>Có thể đi <a href="../ga-da-lat/index.html">tàu từ ga Đà Lạt xuống ga Trại Mát</a> rồi đi xe ôm hoặc taxi một đoạn ngắn vào vườn.</li></ul>
<h2 id="t4">Vé và giờ mở cửa</h2>
<p>Vườn thu phí chụp ảnh ở lối vào. Các trang du lịch năm 2025 ghi khoảng <strong>15.000 – 20.000 đồng/người</strong>, giờ đón khách khoảng <strong>7:00 – 17:00</strong>. Đây là vườn của gia đình, không có trang chính thức, nên giá và giờ có thể thay đổi theo mùa hoa – coi số liệu trên là <strong>tham khảo</strong> và hỏi lại ở cổng.</p>
<p>Lưu ý: cẩm tú cầu ra hoa theo vụ. Có thời điểm nhà vườn cắt tỉa, hoa thưa hoặc tạm ngưng đón khách. Nếu đi riêng một chuyến chỉ để xem hoa, nên xem ảnh đánh giá mới nhất trên Google Maps trước khi đi.</p>
<h2 id="t5">Mùa hoa</h2>
<ul><li><strong>Khoảng tháng 5 đến cuối năm:</strong> nhiều trang ghi đây là lúc cẩm tú cầu ở Đà Lạt nở nhiều nhất. Mùa mưa (tháng 5 – 10) hoa tươi, màu đậm nhưng chiều hay mưa.</li>
<li><strong>Quanh Tết:</strong> trời khô, nắng đẹp, các vườn thường chăm hoa để đón khách dịp lễ – hợp ghép với chuyến <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Giờ đẹp:</strong> 7:30 – 9:30 sáng, nắng dịu, hoa còn hơi sương; tránh buổi trưa nắng gắt làm ảnh bị chói.</li></ul>
<p>Xem thêm thời tiết trước khi đi ở trang <a href="../../thoi-tiet-da-lat/index.html">thời tiết Đà Lạt 14 ngày</a>.</p>
<h2 id="t6">Lưu ý và mẹo chụp ảnh</h2>
<ul><li><strong>Chỉ đi trên lối có sẵn</strong>, không bước vào luống, không bẻ hay hái hoa. Các trang đều ghi vườn phạt nếu làm hư hoa.</li>
<li>Không đặt chân máy, ba lô lên gốc hoa; không kéo cành để tạo dáng.</li>
<li>Mang rác về hoặc bỏ đúng chỗ – đây là đất canh tác của gia đình.</li>
<li>Trang phục màu trắng, kem, xanh nhạt, pastel hợp với nền hoa xanh tím.</li>
<li>Đi giày đế bám: lối đi là đất, sau mưa trơn.</li></ul>
<h2 id="t7">Nơi khác ngắm cẩm tú cầu</h2>
<ul><li><a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest – Hoa Trong Rừng</a> (đèo Tà Nung, phường Cam Ly): thung lũng hoa giữa rừng thông, có khu cẩm tú cầu; cảnh rừng đẹp hơn, nhưng xa trung tâm hơn và phải mua nước.</li>
<li><a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a>: có vườn cẩm tú cầu trong khu du lịch, tiện nếu đã mua vé vào đây.</li>
<li><a href="../vuon-hoa-thanh-pho-da-lat/index.html">Vườn hoa thành phố Đà Lạt</a>: ngay trung tâm, nhiều loài hoa, không riêng cẩm tú cầu.</li></ul>
<h2 id="t8">Đi kết hợp gần đó</h2>
<p>Vườn nằm trên trục phía đông Đà Lạt, có thể ghép thành một buổi sáng:</p>
<ul><li><a href="../ga-da-lat/index.html">Ga Đà Lạt – tàu Trại Mát</a>: nhà ga cổ và tuyến tàu ngắn qua đồi rau.</li>
<li><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a>: cũng thuộc phường Xuân Trường – Đà Lạt, đi tiếp về hướng Trạm Hành.</li>
<li><a href="../san-may-da-lat/index.html">Các điểm săn mây Đà Lạt</a>: săn mây lúc bình minh rồi ghé vườn hoa khi nắng lên.</li></ul>
'''
FAQ = [
 ('Vườn cẩm tú cầu Trại Mát ở đâu?','Ở tổ 1, thôn Lộc Quý, xã Xuân Thọ cũ – từ 1/7/2025 thuộc phường Xuân Trường – Đà Lạt. Cách trung tâm khoảng 10–15 km theo Quốc lộ 20 hướng Trại Mát; có biển chỉ dẫn gần khu ga Trại Mát.'),
 ('Vào vườn cẩm tú cầu Trại Mát mất bao nhiêu tiền?','Các trang du lịch năm 2025 ghi khoảng 15.000–20.000 đồng/người, mua cành hoa khoảng 20.000 đồng. Đây là vườn gia đình nên giá có thể đổi – hỏi lại ở cổng.'),
 ('Tháng mấy cẩm tú cầu Đà Lạt nở đẹp?','Nhiều trang ghi cẩm tú cầu nở nhiều từ khoảng tháng 5 đến cuối năm, và vườn thường đẹp dịp quanh Tết. Hoa ra theo vụ nên nên xem ảnh đánh giá mới nhất trước khi đi.'),
 ('Có thể đi tàu đến vườn cẩm tú cầu Trại Mát không?','Có thể đi tàu từ ga Đà Lạt xuống ga Trại Mát, rồi đi xe ôm hoặc taxi một đoạn ngắn vào thôn Lộc Quý. Tàu dừng ở Trại Mát một khoảng ngắn rồi quay về, nên kiểm tra giờ chuyến về.'),
 ('Vườn cẩm tú cầu Trại Mát có phải điểm thiên nhiên không?','Đây là cảnh quan nông nghiệp – ruộng hoa do nhà nông trồng – chứ không phải rừng hay thác. LaDo Travel chấm 3/5 về thiên nhiên.'),
]
READ = [('the-florest-hoa-trong-rung-da-lat','The Florest – Hoa Trong Rừng'),('ga-da-lat','Ga Đà Lạt – tàu Trại Mát'),('doi-che-cau-dat','Đồi chè Cầu Đất'),
        ('vuon-hoa-thanh-pho-da-lat','Vườn hoa thành phố Đà Lạt'),('lang-hoa-van-thanh-da-lat','Làng hoa Vạn Thành'),('da-lat-tet-2027','Đà Lạt Tết 2027')]
SRC = [('Báo Lâm Đồng – Phường Xuân Trường – Đà Lạt (sáp nhập phường 11, Xuân Thọ, Xuân Trường, Trạm Hành)','https://baolamdong.vn/phuong-xuan-truong-a-lat-phat-trien-du-lich-so-hien-dai-395894.html'),
       ('VinWonders – Cánh đồng hoa cẩm tú cầu Đà Lạt (07/2025; vé, giờ tham khảo)','https://vinwonders.com/vi/wonderpedia/news/canh-dong-hoa-cam-tu-cau-da-lat/'),
       ('Dulich9 – Địa chỉ vườn hoa cẩm tú cầu ở Đà Lạt (02/2025; địa chỉ thôn Lộc Quý, giá vé, giá hoa)','https://dulich9.com/dia-chi-vuon-hoa-cam-tu-cau-o-da-lat-kem-gia-ve-mua-no.html'),
       ('Saigon Star Travel – Vườn hoa cẩm tú cầu Đà Lạt (01/2025; quy mô 2 ha, lưu ý)','https://saigonstartravel.com/vuon-hoa-cam-tu-cau-da-lat'),
       ('Newlife Travel – Vườn hoa cẩm tú cầu Đà Lạt (11/2025)','https://newlifetravel.vn/vuon-hoa-cam-tu-cau-da-lat/')]
ABOUT = {"@type":"TouristAttraction","name":"Vườn cẩm tú cầu Trại Mát","address":"Thôn Lộc Quý, phường Xuân Trường – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Cánh đồng cẩm tú cầu khoảng 2 ha của nhà nông ở thôn Lộc Quý (Xuân Thọ cũ), cách trung tâm 10–15 km theo Quốc lộ 20: đường đi, vé tham khảo, mùa hoa và cách chụp ảnh không làm hỏng vườn.',
  link_from=['the-florest-hoa-trong-rung-da-lat','ga-da-lat','doi-che-cau-dat','vuon-hoa-thanh-pho-da-lat'],
  plan_old='15. [ ] The Florest + vườn cẩm tú cầu (Trại Mát, Xuân Thọ)', plan_new='15. [x] Vườn cẩm tú cầu Trại Mát (Xuân Thọ cũ, nay phường Xuân Trường – Đà Lạt) – /blog/vuon-cam-tu-cau-trai-mat-da-lat/ (đăng 12/12/2026; vé 15–20k theo trang du lịch 2025, ghi tham khảo; The Florest đã có bài riêng)')
print('broken:', check_links())
