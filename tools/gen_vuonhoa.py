import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'vuon-hoa-thanh-pho-da-lat'; DATE = '2026-12-12'
H1 = 'Vườn hoa thành phố Đà Lạt – giá vé 2026, giờ mở cửa, có gì và mùa hoa đẹp'
TITLE = 'Vườn hoa thành phố Đà Lạt: giá vé 2026, giờ mở cửa, kinh nghiệm | LaDo'
DESC = ('Vườn hoa thành phố Đà Lạt (số 2 Trần Nhân Tông, phường Lâm Viên) rộng gần 12 ha bên bờ bắc hồ Xuân Hương. '
        'Giá vé chính thức 100.000 đồng người lớn, 50.000 đồng trẻ em, mở 6:30 – 18:00; có gì xem, mùa hoa và lưu ý.')
LEDE = ('<strong>Vườn hoa thành phố Đà Lạt</strong> là vườn hoa công cộng lớn nhất trung tâm thành phố, nằm ngay bờ bắc <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>. '
        'Gần 12 ha với hơn 100 loài hoa được chăm theo mùa, đây là nơi dễ đi nhất để xem hoa Đà Lạt trong một buổi, hợp cả gia đình có trẻ nhỏ và người lớn tuổi. '
        'Bài này tổng hợp giá vé, giờ mở cửa theo trang chính thức, nên xem gì và đi mùa nào.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Vườn hoa có gì?'),('t3','Giá vé và giờ mở cửa'),('t4','Đường đi'),('t5','Mùa nào đẹp?'),('t6','Kinh nghiệm và lưu ý'),('t7','Đi kết hợp gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Số 2 Trần Nhân Tông, phường Lâm Viên – Đà Lạt (trước đây ghi phường 8), bờ bắc hồ Xuân Hương</td></tr>
<tr><td>Quy mô</td><td>Gần 12 ha, hơn 100 loài hoa (Báo Lâm Đồng, 10/2026)</td></tr>
<tr><td>Giá vé</td><td>Người lớn 100.000 đồng, trẻ em 50.000 đồng (đã gồm thuế – trang chính thức của vườn)</td></tr>
<tr><td>Giờ mở cửa</td><td>6:30 – 18:00 tất cả các ngày trong tuần</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1,5 – 2 giờ</td></tr>
<tr><td>Đơn vị quản lý</td><td>Công ty Cổ phần Dịch vụ Đô thị Đà Lạt</td></tr>
</tbody></table></div>
<p>LaDo Travel xếp vườn hoa thành phố <strong>3/5 về thiên nhiên</strong>: đây là vườn hoa được trồng và chăm sóc, có tiểu cảnh, không phải rừng hay thác. Bù lại, cây thông lâu năm, hồ nước và mặt hồ Xuân Hương ngay bên cạnh khiến khu vườn dễ chịu hơn nhiều so với các điểm check-in nhân tạo.</p>
<h2 id="t2">Vườn hoa có gì?</h2>
<ul><li><strong>Lịch sử lâu năm:</strong> vườn được khởi công từ năm 1966, xây lại và mở cửa năm 1985 với tên <em>vườn hoa Bích Câu</em>, sau đổi thành Công viên hoa rồi Vườn hoa Đà Lạt. Từ năm 2004 vườn do công ty dịch vụ đô thị của thành phố quản lý.</li>
<li><strong>Hoa theo mùa:</strong> hồng, cúc, lan, cẩm tú cầu, đỗ quyên, đồng tiền, dạ yến thảo… và các loài hoa xưa của Đà Lạt như lưu ly (forget-me-not), pensée, mãn đình hồng. Luống hoa được thay theo mùa nên mỗi lần đi lại thấy khác.</li>
<li><strong>Nhà hoa lan và nhà hoa hồng:</strong> khu nhà kính trưng bày lan và hồng nhiều giống.</li>
<li><strong>Quảng trường đài phun nước, hồ nước, vườn cây cảnh – bonsai, khu xương rồng – sen đá</strong> và nhiều tiểu cảnh chụp ảnh.</li>
<li><strong>Vườn ươm:</strong> vườn có khu sản xuất cây giống; khách có thể xem mô hình ươm trồng và mua cây, hoa giống mang về.</li></ul>
<h2 id="t3">Giá vé và giờ mở cửa</h2>
<p>Theo <strong>trang chính thức của Vườn hoa thành phố Đà Lạt</strong> (kiểm tra ngày 12/12/2026):</p>
<div class="tblwrap"><table><thead><tr><th>Loại vé</th><th>Giá</th></tr></thead><tbody>
<tr><td>Người lớn</td><td>100.000 đồng/vé</td></tr>
<tr><td>Trẻ em</td><td>50.000 đồng/vé</td></tr>
</tbody></table></div>
<ul><li><strong>Giờ mở cửa:</strong> 6:30 – 18:00 mỗi ngày. Một số trang du lịch ghi có mở buổi tối cuối tuần, nhưng trang chính thức không ghi – đừng dựa vào giờ tối nếu chưa hỏi trước.</li>
<li>Trang chính thức không nói rõ chiều cao/tuổi tính vé trẻ em và đối tượng miễn vé; hãy hỏi tại quầy.</li>
<li>Nhiều trang cũ còn ghi giá 40.000 – 50.000 đồng: đó là giá trước đây, không còn đúng.</li>
<li>Các dịch vụ trong vườn (chụp ảnh với xe ngựa, thuê trang phục, đạp vịt…) tính tiền riêng; hỏi giá trước khi dùng.</li></ul>
<h2 id="t4">Đường đi</h2>
<p>Từ chợ Đà Lạt, đi vòng hồ Xuân Hương theo đường <strong>Trần Quốc Toản</strong> về phía bờ bắc (hướng đồi Cù, sân golf) rồi vào <strong>Trần Nhân Tông</strong>; quãng đường khoảng 2 – 2,5 km, đi xe máy hay taxi chừng 5 – 10 phút. Ở khách sạn quanh hồ thì đi bộ ven hồ khá dễ chịu, mất khoảng 25 – 30 phút từ chợ.</p>
<ul><li>Trước cổng có bãi gửi xe máy và ô tô.</li>
<li>Khi tìm trên bản đồ, gõ đủ tên “Vườn hoa thành phố Đà Lạt” để khỏi nhầm với các vườn hoa tư nhân.</li></ul>
<h2 id="t5">Mùa nào đẹp?</h2>
<ul><li><strong>Tháng 11 – 1:</strong> mùa khô, trời trong, hoa được trồng mới cho Tết và lễ hội. Dịp <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa Đà Lạt lần thứ XI</a> (không gian hoa mở từ 17/12/2026 đến 3/1/2027), vườn có trưng bày hoa, cây cảnh, bonsai, cắm hoa nghệ thuật và trưng bày lan – Ban Quản lý cho biết trồng khoảng 142.000 chậu, bầu hoa, nở rộ từ giữa tháng 12.</li>
<li><strong>Tháng 1 – 2:</strong> <a href="../mai-anh-dao-da-lat/index.html">mai anh đào</a> nở quanh hồ Xuân Hương, dã quỳ cuối mùa.</li>
<li><strong>Tháng 3 – 5:</strong> phượng tím, cẩm tú cầu; ít khách hơn.</li>
<li><strong>Mùa mưa (tháng 5 – 10):</strong> vẫn đi được vì nhiều khu có mái che, nhưng chiều hay mưa – đi buổi sáng.</li>
<li><strong>Giờ đẹp:</strong> 7:00 – 9:00 sáng hoặc sau 15:00, nắng dịu, ít người. Dịp lễ hội và Tết vườn rất đông; năm 2025 vườn đón khoảng 250.000 lượt khách.</li></ul>
<h2 id="t6">Kinh nghiệm và lưu ý</h2>
<ul><li>Không bước vào luống hoa, không hái hoa, không bẻ cành để chụp ảnh.</li>
<li>Vé dùng cho một lượt vào; ra ngoài rồi vào lại thường phải mua vé mới.</li>
<li>Đường đi trong vườn bằng phẳng, hợp xe đẩy trẻ em và người lớn tuổi; vẫn nên đi giày êm.</li>
<li>Mang áo khoác mỏng và ô: Đà Lạt đổi thời tiết nhanh. Xem <a href="../../thoi-tiet-da-lat/index.html">thời tiết Đà Lạt</a> trước khi đi.</li>
<li>Muốn mua cây giống, hỏi khả năng mang đi xa (máy bay, xe khách) trước khi mua.</li></ul>
<h2 id="t7">Đi kết hợp gần đó</h2>
<p>Vườn hoa nằm trong khu trung tâm, dễ ghép thành nửa ngày đi bộ hoặc xe máy:</p>
<ul><li><a href="../ho-xuan-huong-da-lat/index.html">Hồ Xuân Hương</a>: đi bộ hoặc đạp xe vòng hồ ngay sau khi ra cổng.</li>
<li><a href="../thung-lung-tinh-yeu-doi-mong-mo/index.html">Thung lũng Tình Yêu</a>: khoảng 5 km về phía bắc.</li>
<li><a href="../cho-dem-da-lat/index.html">Chợ đêm Đà Lạt</a>: buổi tối, cách vườn khoảng 2 km.</li>
<li><a href="../lang-hoa-van-thanh-da-lat/index.html">Làng hoa Vạn Thành</a>: muốn xem hoa được trồng thật ngoài đồng, nhà kính của nông dân.</li></ul>
'''
FAQ = [
 ('Vườn hoa thành phố Đà Lạt ở đâu?','Ở số 2 Trần Nhân Tông, phường Lâm Viên – Đà Lạt (trước đây ghi phường 8), bờ bắc hồ Xuân Hương, cách chợ Đà Lạt khoảng 2–2,5 km.'),
 ('Giá vé vườn hoa thành phố Đà Lạt bao nhiêu?','Theo trang chính thức của vườn: người lớn 100.000 đồng, trẻ em 50.000 đồng, đã gồm thuế (kiểm tra 12/12/2026). Các dịch vụ chụp ảnh, thuê trang phục tính riêng.'),
 ('Vườn hoa thành phố Đà Lạt mở cửa mấy giờ?','Từ 6:30 đến 18:00 tất cả các ngày trong tuần, theo trang chính thức của vườn.'),
 ('Tham quan vườn hoa Đà Lạt mất bao lâu?','Khoảng 1,5 đến 2 giờ. Dịp Festival Hoa nhiều khu trưng bày hơn, có thể cần lâu hơn.'),
 ('Vườn hoa thành phố Đà Lạt có hợp với trẻ em không?','Hợp: đường đi bằng phẳng, nhiều hoa, có hồ nước và tiểu cảnh. Nên đi buổi sáng cho mát và vắng.'),
]
READ = [('ho-xuan-huong-da-lat','Hồ Xuân Hương Đà Lạt'),('festival-hoa-da-lat-2026','Festival Hoa Đà Lạt 2026'),('lang-hoa-van-thanh-da-lat','Làng hoa Vạn Thành Đà Lạt'),
        ('mai-anh-dao-da-lat','Mai anh đào Đà Lạt'),('thung-lung-tinh-yeu-doi-mong-mo','Thung lũng Tình Yêu – Đồi Mộng Mơ'),('da-lat-co-gi-choi','Đà Lạt có gì chơi')]
SRC = [('Vườn hoa thành phố Đà Lạt – trang chính thức (giá vé, giờ mở cửa, lịch sử)','https://vuonhoathanhphodalat.com.vn/lich-su-hinh-thanh/'),
       ('Báo Lâm Đồng – Vườn hoa Đà Lạt làm mới trải nghiệm mùa Festival (27/10/2026)','https://baolamdong.vn/vuon-hoa-da-lat-lam-moi-trai-nghiem-mua-festival-471468.html'),
       ('Du lịch Việt – Vườn hoa thành phố Đà Lạt: giá vé, giờ mở cửa, kinh nghiệm','https://travel.com.vn/tin-tuc-du-lich/vuon-hoa-thanh-pho-da-lat-v18571.aspx')]
ABOUT = {"@type":"TouristAttraction","name":"Vườn hoa thành phố Đà Lạt","address":"Số 2 Trần Nhân Tông, phường Lâm Viên – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Vườn hoa gần 12 ha bên bờ bắc hồ Xuân Hương: giá vé chính thức 100.000 đồng người lớn, 50.000 đồng trẻ em, mở 6:30 – 18:00; có gì xem, mùa hoa, dịp Festival Hoa và lưu ý.',
  link_from=['ho-xuan-huong-da-lat','festival-hoa-da-lat-2026','lang-hoa-van-thanh-da-lat','da-lat-co-gi-choi'],
  plan_old='14. [ ] Vườn hoa thành phố Đà Lạt', plan_new='14. [x] Vườn hoa thành phố Đà Lạt – /blog/vuon-hoa-thanh-pho-da-lat/ (đăng 12/12/2026; phường Lâm Viên; vé 100k/50k, 6:30–18:00 theo trang chính thức; sửa giá cũ 40k trong bài hồ Xuân Hương)')
# Sửa giá vé cũ trong bài hồ Xuân Hương
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site/blog/ho-xuan-huong-da-lat/index.html')
s = open(p).read(); old = 'vé khoảng 40.000 đồng người lớn (tham khảo 2026).'
if old in s:
    open(p,'w').write(s.replace(old, 'vé 100.000 đồng người lớn, 50.000 đồng trẻ em (trang chính thức, 12/2026) – xem <a href="../vuon-hoa-thanh-pho-da-lat/index.html">bài riêng</a>.'))
print('broken:', check_links())
