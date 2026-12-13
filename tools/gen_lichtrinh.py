"""Trang lịch trình dạng thẻ theo thời lượng (học từ japan-guide): nửa ngày, 1 ngày, 2–5 ngày.
Mọi khoảng cách, giờ mở cửa lấy từ các bài chi tiết đã kiểm chứng trên LaDo (mỗi bài có nguồn riêng)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'lich-trinh-da-lat'; DATE = '2026-12-13'
H1 = 'Lịch trình Đà Lạt theo thời gian: nửa ngày, 1 ngày, 2 ngày, 3 ngày – 9 tuyến gom điểm gần nhau'
TITLE = 'Lịch trình Đà Lạt: nửa ngày, 1 ngày, 2–3 ngày – 9 tuyến gợi ý'
DESC = ('Lịch trình Đà Lạt chọn theo thời gian bạn có: nửa ngày dạo trung tâm hoặc săn mây, 1 ngày theo từng hướng (nam – cáp treo, Tuyền Lâm, Datanla; '
        'bắc – Thung Lũng Vàng, Langbiang; đông – Cầu Đất, Trại Mát; tây – đèo Tà Nung, The Florest), 2 ngày, 3 ngày 2 đêm và 5 ngày ra Mũi Né.')
LEDE = ('Đà Lạt có nhiều điểm đến nhưng nằm rải theo bốn hướng quanh thành phố. Cách đi đỡ mệt nhất là <strong>mỗi buổi chỉ đi một hướng</strong>. '
        'Dưới đây là 9 tuyến gợi ý, chọn theo thời gian bạn có, từ nửa ngày đến 5 ngày. Bấm vào từng điểm để xem giá vé, giờ mở cửa và đường đi chi tiết.')
TOC = [('t1', 'Chọn nhanh theo thời gian'), ('t2', 'Nửa ngày: dạo trung tâm'), ('t3', 'Nửa ngày: săn mây gần phố'),
       ('t4', '1 ngày hướng nam: cáp treo – Tuyền Lâm – Datanla'), ('t5', '1 ngày hướng bắc: Thung Lũng Vàng – Langbiang'),
       ('t6', '1 ngày hướng đông: Cầu Đất – Trại Mát'), ('t7', '1 ngày hướng tây: đèo Tà Nung'), ('t8', '1 ngày đi xa: thác Pongour'),
       ('t9', '2 ngày, 3 ngày, 5 ngày'), ('t10', 'Mẹo xếp lịch'), ('hoi-dap', 'Hỏi đáp')]


def L(slug, text):
    return '<a href="../%s/index.html">%s</a>' % (slug, text)


BODY = '''
<h2 id="t1">Chọn nhanh theo thời gian</h2>
<div class="tblwrap"><table><thead><tr><th>Thời gian</th><th>Tuyến</th><th>Hợp với</th><th>Xem</th></tr></thead><tbody>
<tr><td>Nửa ngày</td><td>Hồ Xuân Hương – chợ Đà Lạt – ga Đà Lạt – chợ đêm</td><td>Mới đến, đi bộ, buổi chiều tối</td><td><a href="#t2">Tuyến 1</a></td></tr>
<tr><td>Nửa ngày (sáng sớm)</td><td>Một đồi săn mây gần phố: Du Sinh, Đa Phú hoặc Thiên Phúc Đức</td><td>Thích chụp ảnh, dậy được 4–5 giờ</td><td><a href="#t3">Tuyến 2</a></td></tr>
<tr><td>1 ngày</td><td>Hướng nam: cáp treo – Thiền viện Trúc Lâm – hồ Tuyền Lâm – thác Datanla</td><td>Gia đình, lần đầu đến</td><td><a href="#t4">Tuyến 3</a></td></tr>
<tr><td>1 ngày</td><td>Hướng bắc: Thung Lũng Vàng – hồ Suối Vàng – núi Langbiang</td><td>Thích núi, đi xe jeep</td><td><a href="#t5">Tuyến 4</a></td></tr>
<tr><td>1 ngày</td><td>Hướng đông: săn mây Cầu Đất – đồi chè – cẩm tú cầu Trại Mát – tàu cổ</td><td>Săn mây, đồi chè, nhà ga cổ</td><td><a href="#t6">Tuyến 5</a></td></tr>
<tr><td>1 ngày</td><td>Hướng tây: làng hoa Vạn Thành – đèo Tà Nung – Cao Nguyên Hoa – The Florest</td><td>Mê hoa, mùa dã quỳ</td><td><a href="#t7">Tuyến 6</a></td></tr>
<tr><td>Nửa ngày – 1 ngày</td><td>Thác Pongour (cách khoảng 45–50 km)</td><td>Thích thác hoang sơ, có xe riêng</td><td><a href="#t8">Tuyến 7</a></td></tr>
<tr><td>2–3 ngày</td><td>Ghép 2–3 tuyến trên</td><td>Kỳ nghỉ cuối tuần</td><td><a href="#t9">Tuyến 8</a></td></tr>
<tr><td>5 ngày</td><td>Đà Lạt 2 ngày rồi xuống biển Mũi Né</td><td>Muốn cả núi lẫn biển</td><td><a href="#t9">Tuyến 9</a></td></tr>
</tbody></table></div>

<h2 id="t2">Tuyến 1 – Nửa ngày: dạo trung tâm</h2>
<p class="tip">⏱ 3–5 giờ · 🚶 đi bộ được gần hết · 💰 hầu như miễn phí</p>
<ol>
<li>''' + L('ho-xuan-huong-da-lat', 'Hồ Xuân Hương') + ''' – đi dạo 1–2 giờ, miễn phí, mở cả ngày.</li>
<li>''' + L('cho-dem-da-lat', 'Chợ Đà Lạt') + ''' – đi bộ vài phút từ cầu Ông Đạo, mua đặc sản, ăn vặt.</li>
<li>''' + L('ga-da-lat', 'Ga Đà Lạt') + ''' – cách hồ khoảng 1 km về phía đông, nhà ga mở khoảng 7:00 – 18:00. Còn thời gian thì đi tàu cổ xuống Trại Mát (khoảng 30 phút mỗi chiều).</li>
<li>Tối: ''' + L('cho-dem-da-lat', 'chợ đêm Đà Lạt') + ''' – đông nhất khoảng 18h – 22h.</li>
</ol>
<p>Thay thế: ''' + L('vuon-hoa-thanh-pho-da-lat', 'Vườn hoa thành phố') + ''' (mở 6:30 – 18:00, nên dành 1,5 – 2 giờ) ngay bờ hồ; ''' + L('dinh-bao-dai-da-lat', 'Dinh Bảo Đại') + ''' nếu thích kiến trúc cũ.</p>

<h2 id="t3">Tuyến 2 – Nửa ngày: săn mây gần phố</h2>
<p class="tip">⏱ 4:30 – 9:00 sáng · 🛵 xe máy · 💰 các đồi không bán vé</p>
<ul>
<li>''' + L('doi-du-sinh-da-lat', 'Đồi Du Sinh') + ''' – gần nhất, khoảng 6 km về phía tây, hoang sơ, không có dịch vụ.</li>
<li>''' + L('doi-thien-phuc-duc-da-lat', 'Đồi Thiên Phúc Đức') + ''' – khoảng 10 km (chừng 20 phút), đường lên dễ nhất, đối diện núi Langbiang.</li>
<li>''' + L('doi-da-phu-da-lat', 'Đồi Đa Phú') + ''' – khoảng 10–12 km, đoạn cuối đường đất đá dốc.</li>
</ul>
<p>Chọn <strong>một</strong> đồi, có mặt trước bình minh, về ăn sáng rồi nối tiếp tuyến 1 hoặc tuyến 3. So sánh kỹ các điểm trong bài ''' + L('san-may-da-lat', 'săn mây Đà Lạt') + '''.</p>

<h2 id="t4">Tuyến 3 – 1 ngày hướng nam: cáp treo – Tuyền Lâm – Datanla</h2>
<p class="tip">⏱ cả ngày · 📍 gom quanh đèo Prenn, cách trung tâm 3–7 km · 👨‍👩‍👧 hợp gia đình</p>
<ol>
<li>Sáng: ''' + L('cap-treo-da-lat-thien-vien-truc-lam', 'cáp treo đồi Robin') + ''' – ga ở đầu đèo Prenn, cách hồ Xuân Hương khoảng 3 km; cáp dài khoảng 2,3 km, mất chừng 12–15 phút.</li>
<li>''' + L('cap-treo-da-lat-thien-vien-truc-lam', 'Thiền viện Trúc Lâm') + ''' – nên dành 45–60 phút, ăn mặc kín đáo.</li>
<li>Đi bộ 15–20 phút xuống ''' + L('ho-tuyen-lam-da-lat', 'hồ Tuyền Lâm') + ''' – đi thuyền, kayak, ăn trưa ven hồ.</li>
<li>Chiều: ''' + L('thac-da-lat', 'thác Datanla') + ''' – cách trung tâm khoảng 5 km, có máng trượt xuyên rừng.</li>
</ol>
<p>Gió mạnh hoặc giông có thể khiến cáp treo tạm dừng, chiều thứ Năm cáp nghỉ bảo trì – xem lại giờ chạy trong bài cáp treo trước khi đi.</p>

<h2 id="t5">Tuyến 4 – 1 ngày hướng bắc: Thung Lũng Vàng – Langbiang</h2>
<p class="tip">⏱ cả ngày · 📍 12–16 km về phía bắc · 🚙 có xe jeep lên đỉnh Langbiang</p>
<ol>
<li>Sáng: ''' + L('thung-lung-vang-ho-suoi-vang', 'Thung Lũng Vàng và hồ Suối Vàng') + ''' – cách trung tâm khoảng 12–16 km, đi chung được trong một buổi sáng.</li>
<li>Trưa – chiều: ''' + L('nui-langbiang-da-lat', 'núi Langbiang') + ''' – cách trung tâm khoảng 12 km, lên đỉnh bằng xe jeep hoặc leo bộ.</li>
<li>Còn sức: ''' + L('lang-cu-lan-da-lat', 'Làng Cù Lần') + ''' (khoảng 20–25 km, mở khoảng 7:30 – 17:00) hoặc mùa Tết ghé ''' + L('mong-dao-nguyen-da-lat', 'Mộng Đào Nguyên') + ''' ngắm mai anh đào.</li>
</ol>

<h2 id="t6">Tuyến 5 – 1 ngày hướng đông: Cầu Đất – Trại Mát</h2>
<p class="tip">⏱ 4:00 sáng – chiều · 📍 Cầu Đất cách khoảng 23–25 km theo hướng Trại Mát · 🌫 săn mây + đồi chè</p>
<ol>
<li>Rời khách sạn khoảng 4:00 – 4:30 để săn mây ở ''' + L('doi-che-cau-dat', 'đồi chè Cầu Đất') + ''' (chạy xe chừng 40–50 phút).</li>
<li>Sau bình minh: dạo đồi chè, uống trà, xem xưởng trà.</li>
<li>Trên đường về: ''' + L('vuon-cam-tu-cau-trai-mat-da-lat', 'vườn cẩm tú cầu Trại Mát') + ''' – cách trung tâm khoảng 10–15 km, cùng hướng Quốc lộ 20.</li>
<li>Chiều: ga Trại Mát, đi ''' + L('ga-da-lat', 'tàu cổ') + ''' về ga Đà Lạt (tuyến khoảng 7 km).</li>
</ol>

<h2 id="t7">Tuyến 6 – 1 ngày hướng tây: đèo Tà Nung</h2>
<p class="tip">⏱ cả ngày · 📍 đầu đèo cách chợ Đà Lạt khoảng 10–15 km · 🌼 đẹp nhất mùa dã quỳ</p>
<ol>
<li>Đường ra: ''' + L('lang-hoa-van-thanh-da-lat', 'làng hoa Vạn Thành') + ''' – cách trung tâm khoảng 3 km về phía tây.</li>
<li>Sáng: ''' + L('deo-ta-nung-da-lat', 'đèo Tà Nung') + ''' và ''' + L('cao-nguyen-hoa-da-lat', 'Cao Nguyên Hoa') + ''' lúc vừa mở cửa (7:00 – 17:30, cách trung tâm khoảng 11 km).</li>
<li>Trưa: ăn trưa dọc đèo.</li>
<li>Chiều: ''' + L('the-florest-hoa-trong-rung-da-lat', 'The Florest – Hoa Trong Rừng') + ''', ở lại đến khoảng 16:00 – 17:30 ngắm hoàng hôn rồi về trước khi trời tối (đường rừng không có đèn).</li>
</ol>
<p>Mùa mưa đèo Tà Nung và đường đất có thể sạt, trơn – xem tin thời tiết trước khi đi.</p>
<p>Muốn nối sang hướng bắc (Langbiang, Thung Lũng Vàng) mà không vòng qua trung tâm: đi tuyến <strong>Cam Ly – Phước Thành</strong> dài 8,9 km, đã thảm nhựa và thông xe từ 7/2026.</p>

<h2 id="t8">Tuyến 7 – Đi xa: thác Pongour</h2>
<p class="tip">⏱ ít nhất nửa ngày · 📍 khoảng 45–50 km, chừng 1 giờ đi xe · 🕖 mở khoảng 7:00 – 17:00</p>
<p>''' + L('thac-pongour', 'Thác Pongour') + ''' là thác tự nhiên rộng nhất quanh Đà Lạt, 7 tầng đá, vé vào cổng khoảng 20.000 đồng. Vì xa, nên đi bằng xe riêng hoặc thuê xe có tài xế (xem ''' + L('thue-xe-da-lat', 'thuê xe Đà Lạt') + '''). Lưu ý: thác ít nước hơn trước do thủy điện ở thượng nguồn, đừng kỳ vọng cảnh nước tung bọt như ảnh cũ; mùa khô nước hiền, lộ bãi đá để ngồi nghỉ, còn mùa mưa đá rêu rất trơn và nước có thể dâng nhanh.</p>

<h2 id="t9">Tuyến 8, 9 – 2 ngày, 3 ngày, 5 ngày</h2>
<ul>
<li><strong>2 ngày 1 đêm:</strong> Ngày 1 – tuyến 3 (hướng nam), tối tuyến 1 (chợ đêm). Ngày 2 – tuyến 5 (săn mây Cầu Đất, Trại Mát) hoặc tuyến 4 (Langbiang) rồi về.</li>
<li><strong>3 ngày 2 đêm:</strong> xem lịch trình từng buổi trong bài ''' + L('lich-trinh-da-lat-3-ngay-2-dem', 'lịch trình Đà Lạt 3 ngày 2 đêm tự túc') + '''.</li>
<li><strong>5 ngày 4 đêm, núi + biển:</strong> ''' + L('lich-trinh-da-lat-mui-ne-5-ngay', 'lịch trình Đà Lạt – Mũi Né 5 ngày') + '''.</li>
<li><strong>Không muốn tự lên lịch:</strong> ''' + L('tour-da-lat-1-ngay', 'tour Đà Lạt 1 ngày') + ''' gom sẵn các điểm hướng nam.</li>
</ul>

<h2 id="t10">Mẹo xếp lịch</h2>
<ol>
<li><strong>Mỗi buổi một hướng</strong> – đi chéo từ bắc sang nam trong một buổi tốn nhiều thời gian trên xe.</li>
<li><strong>Săn mây:</strong> có mặt khoảng 5:00 – 6:30, tốt nhất sau một đêm mưa hoặc ẩm, lặng gió; biển mây thường chỉ kéo dài khoảng một giờ rồi tan khi nắng lên.</li>
<li><strong>Điểm nhiều nắng (đồi hoa, thác) đi sáng sớm hoặc chiều muộn</strong> – vừa mát vừa đẹp ảnh.</li>
<li><strong>Mùa mưa (tháng 5 – 11)</strong> thường mưa chiều: dồn điểm ngoài trời vào buổi sáng.</li>
<li><strong>Đi lại:</strong> 1–2 người thuê xe máy; gia đình thuê xe 7 chỗ có tài xế – xem ''' + L('thue-xe-da-lat', 'thuê xe Đà Lạt') + '''. Bấm nút 🔖 Lưu bài để mở lại trang này khi đang đi.</li>
</ol>
<p class="note">Khoảng cách, giờ mở cửa và giá vé trong bài lấy từ các bài chi tiết của LaDo Travel (mỗi bài ghi nguồn riêng, cập nhật 2025–2026). Giờ mở cửa có thể thay đổi theo mùa và dịp lễ – nên xem lại trước khi đi.</p>
'''
FAQ = [
    ('Đi Đà Lạt 1 ngày nên đi đâu?', 'Lần đầu đến thì đi hướng nam: cáp treo đồi Robin, Thiền viện Trúc Lâm, hồ Tuyền Lâm và thác Datanla – các điểm cách trung tâm khoảng 3–7 km, gom gọn quanh đèo Prenn. Thích săn mây thì đi hướng đông: đồi chè Cầu Đất lúc bình minh rồi ghé Trại Mát.'),
    ('Đà Lạt nửa ngày đi được những đâu?', 'Dạo trung tâm: hồ Xuân Hương, chợ Đà Lạt, ga Đà Lạt (cách hồ khoảng 1 km) và tối đi chợ đêm. Hoặc sáng sớm săn mây ở một đồi gần phố như Du Sinh (khoảng 6 km) hay Thiên Phúc Đức (khoảng 10 km).'),
    ('Đi Đà Lạt mấy ngày là đủ?', '2 ngày 1 đêm đủ cho trung tâm và một hướng (thường là hướng nam). 3 ngày 2 đêm đi được thêm săn mây và Langbiang. Muốn ra cả biển Mũi Né thì 5 ngày 4 đêm.'),
    ('Có nên đi nhiều hướng trong một ngày ở Đà Lạt không?', 'Không nên. Các điểm nằm rải theo bốn hướng quanh thành phố; mỗi buổi chỉ nên đi một hướng để đỡ mất thời gian trên xe, nhất là đường đèo dốc.'),
]
READ = [('lich-trinh-da-lat-3-ngay-2-dem', 'Lịch trình Đà Lạt 3 ngày 2 đêm tự túc'), ('lich-trinh-da-lat-mui-ne-5-ngay', 'Lịch trình Đà Lạt – Mũi Né 5 ngày 4 đêm'),
        ('da-lat-co-gi-choi', 'Đà Lạt có gì chơi? 20 điểm đến'), ('san-may-da-lat', 'Săn mây Đà Lạt: đi đâu, mấy giờ'),
        ('tour-da-lat-1-ngay', 'Tour Đà Lạt 1 ngày'), ('thue-xe-da-lat', 'Thuê xe Đà Lạt'), ('da-lat-thang-nao-dep-nhat', 'Đà Lạt tháng nào đẹp nhất?')]
SRC = [('SGGP – Thông tuyến đường Cam Ly – Phước Thành (7/2026)','https://www.sggp.org.vn/thong-tuyen-duong-cam-ly-phuoc-thanh-ket-noi-cac-diem-du-lich-da-lat-post860972.html'),('MIA.vn – Cáp treo Đà Lạt (10/2025)', 'https://mia.vn/cam-nang-du-lich/cap-treo-da-lat-co-gi-dac-sac-19550'),
       ('Travel.com.vn – Thung Lũng Vàng Đà Lạt (9/2026)', 'https://travel.com.vn/tin-tuc-du-lich/thung-lung-vang-da-lat-v18554.aspx'),
       ('VinWonders – Đồi chè Cầu Đất Đà Lạt', 'https://vinwonders.com/vi/wonderpedia/news/doi-che-cau-dat/'),
       ('CafeF – Vé tàu Đà Lạt – Trại Mát (11/2026)', 'https://cafef.vn/tin-vui-cho-toan-bo-nguoi-dan-o-tinh-rong-nhat-viet-nam-188261102111907286.chn'),
       ('Vườn hoa thành phố Đà Lạt – trang chính thức', 'https://vuonhoathanhphodalat.com.vn/lich-su-hinh-thanh/'),
       ('MIA.vn – The Florest Hoa Trong Rừng (7/2026)', 'https://mia.vn/cam-nang-du-lich/the-florest-hoa-trong-rung-da-lat-review-21089')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Chọn lịch trình theo thời gian bạn có: nửa ngày, 1 ngày theo từng hướng (nam, bắc, đông, tây), thác Pongour, 2 ngày, 3 ngày, 5 ngày ra Mũi Né.',
            home_before='doi-che-tam-chau-bao-loc',
            link_from=['lich-trinh-da-lat-3-ngay-2-dem', 'lich-trinh-da-lat-mui-ne-5-ngay', 'da-lat-co-gi-choi', 'san-may-da-lat', 'tour-da-lat-1-ngay'])
print('broken:', check_links())
