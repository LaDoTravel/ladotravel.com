import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'doi-thien-phuc-duc-da-lat'; DATE = '2026-12-12'
H1 = 'Đồi Thiên Phúc Đức Đà Lạt – săn mây, ngắm hoàng hôn đối diện núi Langbiang'
TITLE = 'Đồi Thiên Phúc Đức Đà Lạt: săn mây, hoàng hôn, đường đi | LaDo'
DESC = ('Đồi Thiên Phúc Đức là đồi cỏ thông phía bắc Đà Lạt, đối diện núi Langbiang, cách trung tâm khoảng 10 km, không bán vé. '
        'Săn mây bình minh, ngắm hoàng hôn, cây thông cô đơn, cắm trại, đường đi và lưu ý.')
LEDE = ('<strong>Đồi Thiên Phúc Đức</strong> là một ngọn đồi cỏ và thông non ở phía bắc Đà Lạt, nhìn thẳng sang núi Langbiang. '
        'Đồi không bán vé, cách trung tâm khoảng 10 km, chạy xe chừng 20 phút. Sáng sớm có thể thấy thành phố chìm trong biển mây; '
        'chiều muộn lại là một trong những chỗ ngắm hoàng hôn đẹp nhất Đà Lạt.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Đồi Thiên Phúc Đức có gì?'),('t3','Đường đi'),('t4','Giờ đẹp, mùa đẹp'),('t5','Cắm trại'),
       ('t6','So với các đồi săn mây khác'),('t7','Lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Phía bắc Đà Lạt, gần đường lên núi Langbiang (khu vực nhà thờ Thánh Mẫu, phường Lang Biang – Đà Lạt; các bài cũ ghi phường 7)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 10 km, chừng 20 phút đi xe máy</td></tr>
<tr><td>Vé</td><td>Không bán vé</td></tr>
<tr><td>Đẹp nhất</td><td>Bình minh mùa khô (săn mây) và hoàng hôn</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,3 sao trên Google Maps (hơn 1.500 lượt, xem 12/12/2026)</td></tr>
</tbody></table></div>
<p>Đồi Thiên Phúc Đức là đồi trống, nhiều cỏ và thông non, không có cổng hay tiểu cảnh. LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên</strong>. Đường lên dễ hơn đồi Đa Phú và đồi Du Sinh, nên hợp cho lần đầu đi săn mây.</p>
<h2 id="t2">Đồi Thiên Phúc Đức có gì?</h2><ul><li><strong>Biển mây trên thành phố:</strong> từ đỉnh đồi, những sáng mùa khô có thể thấy Đà Lạt nằm dưới lớp mây; mây có hôm dày, có hôm chỉ là sương mỏng – phụ thuộc độ ẩm và thời tiết.</li><li><strong>Núi Langbiang phía trước:</strong> đồi nằm đối diện Langbiang, nên bình minh có cảnh nắng chiếu lên dãy núi và các thung lũng.</li><li><strong>Hoàng hôn:</strong> nhiều người cho đây là chỗ ngắm hoàng hôn đẹp nhất thành phố.</li><li><strong>Cây thông cô đơn và thông non:</strong> góc chụp quen thuộc nhất là cây thông đứng một mình trên đồi, phía sau là thung lũng mây.</li><li><strong>Vườn dâu dưới chân đồi:</strong> xuống đồi có thể ghé các vườn dâu gần đó – xem <a href="../vuon-dau-tay-da-lat/index.html">vườn dâu tây Đà Lạt</a>.</li></ul>
<h2 id="t3">Đường đi</h2><p>Từ trung tâm, đi theo hướng lên <strong>núi Langbiang</strong> (đường Phù Đổng Thiên Vương, Xô Viết Nghệ Tĩnh). Tới khu vực <strong>nhà thờ Thánh Mẫu</strong> ở phường Lang Biang – Đà Lạt thì tìm đường lên đồi; một số bài hướng dẫn rẽ vào đường Châu Văn Liêm, tới cuối đường rẽ phải rồi men theo đường nhỏ tới chân đồi. Lần đầu đi nên mở Google Maps (điểm “Đồi Thiên Phúc Đức”) và hỏi thêm người dân.</p><ul><li>Đoạn cuối là đường nhỏ, có đất; đi chậm, nhất là lúc trời còn tối.</li><li>Có thể ghép với <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a> hoặc <a href="../lang-cu-lan-da-lat/index.html">Làng Cù Lần</a> trong cùng buổi.</li></ul>
<h2 id="t4">Giờ đẹp, mùa đẹp</h2><ul><li><strong>Săn mây:</strong> có mặt khoảng 5:00 – 5:30, trước khi mặt trời lên; mây tan nhanh khi nắng gắt.</li><li><strong>Hoàng hôn:</strong> lên khoảng 16:30 – 17:00 tùy mùa.</li><li><strong>Mùa:</strong> mùa khô (khoảng tháng 11 – 4) có nhiều sáng mây đẹp; vẫn cần chút may mắn.</li><li>Ngại lạnh thì đi buổi trưa, chiều để chụp ảnh với đồi cỏ và thông.</li></ul><p>Xem thêm <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</p>
<h2 id="t5">Cắm trại</h2><p>Nhiều nhóm cắm trại qua đêm trên đồi để sáng ra đón mây. Nếu cắm trại, nên đến khoảng 15:00 – 16:00 để dựng lều khi trời còn sáng, mang túi ngủ và áo ấm dày (đêm rất lạnh), không đốt lửa gần cỏ khô và mang hết rác xuống.</p>
<h2 id="t6">So với các đồi săn mây khác</h2><div class="tblwrap"><table><thead><tr><th></th><th>Thiên Phúc Đức</th><th>Đa Phú</th><th>Du Sinh</th></tr></thead><tbody>
<tr><td>Hướng</td><td>Bắc, đối diện Langbiang</td><td>Tây bắc</td><td>Tây</td></tr>
<tr><td>Cách trung tâm</td><td>~10 km</td><td>~10–12 km</td><td>~6 km</td></tr>
<tr><td>Đường lên</td><td>Dễ nhất (để xe ven đường, đi bộ 5–10 phút lối đất đỏ dốc, trơn khi mưa)</td><td>Đất đá, dốc</td><td>Sỏi đá, qua nghĩa trang</td></tr>
<tr><td>Độ đông</td><td>Đông nhất</td><td>Vừa</td><td>Vắng</td></tr>
</tbody></table></div><p>Đọc thêm: <a href="../doi-da-phu-da-lat/index.html">đồi Đa Phú</a> · <a href="../doi-du-sinh-da-lat/index.html">đồi Du Sinh</a>.</p>
<h2 id="t7">Lưu ý</h2><ul><li>Mang áo khoác dày, giày đế bám, đèn pin.</li><li>Đi theo nhóm khi lên đồi lúc trời tối.</li><li>Không giẫm lên thông non, không bẻ cành; mang rác xuống.</li><li>Tôn trọng đất vườn của người dân dưới chân đồi, không đi tắt qua vườn.</li></ul>
'''
FAQ = [
 ('Đồi Thiên Phúc Đức có mất vé không?','Không. Đồi không bán vé. Nếu gửi xe ở nhà dân hoặc cắm trại ở khu có người quản lý thì có thể mất phí nhỏ.'),
 ('Đồi Thiên Phúc Đức ở đâu?','Ở phía bắc Đà Lạt, gần đường lên núi Langbiang, khu vực nhà thờ Thánh Mẫu, phường Lang Biang – Đà Lạt. Cách trung tâm khoảng 10 km, đi xe khoảng 20 phút.'),
 ('Mấy giờ lên đồi Thiên Phúc Đức săn mây?','Nên có mặt khoảng 5:00–5:30. Mây đẹp trước khi nắng gắt và tan khá nhanh; mùa khô (tháng 11–4) có nhiều sáng mây đẹp.'),
 ('Đồi Thiên Phúc Đức có ngắm hoàng hôn được không?','Được, đây là một trong những điểm ngắm hoàng hôn đẹp ở Đà Lạt. Nên lên khoảng 16:30–17:00.'),
 ('Nên chọn đồi Thiên Phúc Đức hay đồi Đa Phú?','Thiên Phúc Đức có đường lên dễ hơn, hợp cho lần đầu săn mây nhưng đông hơn. Đồi Đa Phú đường đất đá khó hơn, vắng hơn một chút.'),
]
READ = [('doi-da-phu-da-lat','Đồi Đa Phú Đà Lạt'),('doi-du-sinh-da-lat','Đồi Du Sinh Đà Lạt'),('san-may-da-lat','Săn mây Đà Lạt'),
        ('nui-langbiang-da-lat','Núi Langbiang Đà Lạt'),('lang-cu-lan-da-lat','Làng Cù Lần Đà Lạt'),('vuon-dau-tay-da-lat','Vườn dâu tây Đà Lạt')]
SRC = [('VinWonders – Đồi Thiên Phúc Đức (đối diện Langbiang, đường đi)','https://vinwonders.com/vi/wonderpedia/news/doi-thien-phuc-duc/'),
       ('Vinpearl – Review đồi Thiên Phúc Đức','https://vinpearl.com/vi/doi-thien-phuc-duc'),
       ('MIA.vn – Kinh nghiệm cắm trại trên đồi Thiên Phúc Đức','https://mia.vn/cam-nang-du-lich/xem-ngay-kinh-nghiem-cam-trai-tren-doi-thien-phuc-duc-de-co-buoi-san-may-chuan-chinh-nhat-1587'),
       ('VTC News – Đi đâu để săn mây ở Đà Lạt (cây thông cô đơn)','https://vtcnews.vn/di-du-lich-dau-de-san-may-o-da-lat-ar767170.html'),
       ('Vietnam Booking – Thiên Phúc Đức Đà Lạt','https://www.vietnambooking.com/du-lich/blog-du-lich/thien-phuc-duc-da-lat.html'),
       ('Google Maps – Đồi Thiên Phúc Đức (xem 12/12/2026)','https://www.google.com/maps/search/%C4%90%E1%BB%93i+Thi%C3%AAn+Ph%C3%BAc+%C4%90%E1%BB%A9c+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Đồi Thiên Phúc Đức","address":"Phường Lang Biang – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đồi cỏ thông đối diện núi Langbiang, cách trung tâm khoảng 10 km, không bán vé: săn mây bình minh, hoàng hôn, cây thông cô đơn, cắm trại và so sánh với đồi Đa Phú, Du Sinh.',
  link_from=['doi-da-phu-da-lat','doi-du-sinh-da-lat','san-may-da-lat','nui-langbiang-da-lat'])
print('broken:', check_links())
