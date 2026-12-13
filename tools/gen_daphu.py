import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'doi-da-phu-da-lat'; DATE = '2026-12-12'
H1 = 'Đồi Đa Phú Đà Lạt – săn mây miễn phí gần trung tâm, đường đi và kinh nghiệm'
TITLE = 'Đồi Đa Phú Đà Lạt: săn mây miễn phí, đường đi, giờ đẹp | LaDo'
DESC = ('Đồi Đa Phú là đồi cỏ thông ở phía tây bắc Đà Lạt, cách trung tâm khoảng 10–12 km, không bán vé, săn mây và ngắm hoàng hôn nhìn xuống thành phố. '
        'Đường đi qua chùa Dục A Phú, giờ đẹp, mùa mây, cắm trại và lưu ý đường đất dốc.')
LEDE = ('<strong>Đồi Đa Phú</strong> là một dải đồi cỏ và thông ở phía tây bắc Đà Lạt, chưa làm du lịch chính thức nên <strong>không bán vé</strong>. '
        'Từ đỉnh đồi nhìn xuống cả thành phố; sáng sớm mùa khô, mây phủ trắng các thung lũng bên dưới. Đây là điểm săn mây gần trung tâm nhất, '
        'chỉ khoảng 10–12 km, nhưng đoạn cuối là đường đất đá dốc.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Đồi Đa Phú có gì?'),('t3','Đường đi'),('t4','Mấy giờ, mùa nào có mây?'),
       ('t5','Cắm trại trên đồi'),('t6','Chuẩn bị gì?'),('t7','Lưu ý an toàn và giữ đồi sạch'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Khu vực đường Đa Phú, gần chùa Dục A Phú (A Dục Vương), phía tây bắc trung tâm Đà Lạt (trước đây thuộc phường 7)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 10–12 km (25–35 phút đi xe máy)</td></tr>
<tr><td>Vé</td><td>Không bán vé; một số khu cắm trại, bãi xe do người dân làm có thể thu phí riêng</td></tr>
<tr><td>Đẹp nhất</td><td>Bình minh 5:00 – 6:30 mùa khô; hoàng hôn</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,5 sao trên Google Maps (gần 1.000 lượt, xem 12/12/2026)</td></tr>
<tr><td>Hợp với</td><td>Người thích săn mây, chụp ảnh, cắm trại, chạy xe máy đường đồi</td></tr>
</tbody></table></div>
<p>Đồi Đa Phú là một trong những điểm <strong>thiên nhiên nguyên bản</strong> hiếm hoi còn sát thành phố: đồi cỏ, những cây thông đứng riêng lẻ, không cổng, không tiểu cảnh. LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên</strong> – đổi lại là không có dịch vụ, không có người quản lý, nên bạn phải tự chuẩn bị và tự lo an toàn.</p>
<h2 id="t2">Đồi Đa Phú có gì?</h2><ul><li><strong>Biển mây nhìn xuống thành phố:</strong> từ đỉnh đồi có thể thấy cả Đà Lạt bên dưới; những sáng có mây, các thung lũng giữa thành phố và đồi như ngập trong biển trắng.</li><li><strong>Đồi cỏ và thông:</strong> các triền đồi trống, cây thông mọc lưa thưa – khung cảnh nhiều người ví như phim Hàn Quốc.</li><li><strong>Hoàng hôn:</strong> không muốn dậy sớm thì lên lúc chiều tà; mặt trời lặn phía các dãy đồi tây bắc.</li><li><strong>Nhiều điểm ngắm:</strong> trên Google Maps có vài điểm được đánh dấu như “Viewpoint săn mây Đồi Đa Phú”, “đồi container” – đều là các mỏm đồi trong cùng khu vực.</li></ul>
<h2 id="t3">Đường đi</h2><p>Từ trung tâm Đà Lạt, đi về phía bắc theo hướng Xô Viết Nghệ Tĩnh, rẽ trái vào <strong>đường Ankroet</strong> (hướng Thung Lũng Vàng). Đi khoảng 500 m thì gặp ngã ba với <strong>đường Đa Phú</strong>, rẽ vào, theo hẻm dẫn tới <strong>chùa Dục A Phú</strong> – đây là chân đồi. Từ chùa đi tiếp khoảng 4 km đường dốc nữa là lên tới đỉnh.</p><ul><li><strong>Đoạn cuối là đường đất, sỏi đá, dốc gắt – nhưng nhiều khách đi tháng 11–12/2026 nhận xét trên Google Maps là đường khá dễ đi khi trời khô, chỉ trơn trượt khi mưa; có thể gửi xe dưới chân đồi rồi đi bộ.</strong> Xe số hoặc xe tay ga khỏe, phanh tốt; người mới lái nên để xe ở chỗ bằng rồi đi bộ lên.</li><li><strong>Ô tô:</strong> chỉ đi được một đoạn; phần lớn mọi người đi xe máy.</li><li>Lần đầu đi nên khởi hành sớm hơn 15–20 phút để trừ hao tìm đường, và lưu sẵn bản đồ. Các nhánh đường đất khá giống nhau.</li><li>Có thể ghép với <a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng – hồ Suối Vàng</a> trên cùng đường Ankroet sau khi săn mây.</li></ul>
<h2 id="t4">Mấy giờ, mùa nào có mây?</h2><ul><li><strong>Giờ:</strong> có mặt khoảng 5:00 – 5:30, mây đẹp nhất trước 6:30 – 7:00. Mây tan rất nhanh khi nắng lên.</li><li><strong>Mùa:</strong> khoảng cuối tháng 10 đến tháng 4 là mùa săn mây chính – trời lặng gió, độ ẩm cao, nhiệt độ sáng sớm thấp. Những ngày sau một đêm mưa nhẹ và sáng trời quang thường có nhiều mây.</li><li><strong>Không phải sáng nào cũng có mây.</strong> Xem dự báo độ ẩm, sương mù trước khi đi, và chuẩn bị tinh thần có hôm chỉ ngắm bình minh.</li></ul><p>So sánh với các điểm săn mây khác trong bài <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</p>
<h2 id="t5">Cắm trại trên đồi</h2><p>Đồi Đa Phú cũng là chỗ cắm trại quen của dân phượt: Google Maps xếp loại là “khu cắm trại”. Một số điểm có người dân cho thuê chỗ, lều, trông xe. Nếu ở qua đêm:</p><ul><li>Đêm trên đồi rất lạnh và nhiều gió, nhất là tháng 12 – 2: mang túi ngủ, áo ấm dày.</li><li>Chọn điểm có người quản lý thay vì cắm lều một mình ở chỗ vắng.</li><li>Không đốt lửa gần cỏ khô và thông vào mùa khô; dập tắt hoàn toàn trước khi ngủ.</li></ul>
<h2 id="t6">Chuẩn bị gì?</h2><ul><li>Áo khoác dày, khăn, găng tay – sáng sớm trên đồi có thể xuống dưới 15°C.</li><li>Giày thể thao đế bám; đường đất, cỏ ướt sương rất trơn.</li><li>Đèn pin hoặc đèn điện thoại cho đoạn đi lúc trời còn tối.</li><li>Nước, đồ ăn sáng nhẹ; trên đồi gần như không có hàng quán.</li><li>Túi đựng rác để mang rác xuống.</li></ul>
<h2 id="t7">Lưu ý an toàn và giữ đồi sạch</h2><ul><li>Đi theo nhóm, không đi một mình lúc trời tối.</li><li>Mùa mưa (khoảng tháng 5 – 10) đường đất lầy, rất trơn – nên tránh hoặc chỉ đi khi trời khô ráo nhiều ngày.</li><li>Không đứng sát mép dốc để chụp ảnh.</li><li>Đồi không có người dọn rác: mang hết rác xuống, không bẻ cành thông, không khắc lên cây.</li></ul>
'''
FAQ = [
 ('Đồi Đa Phú có mất vé không?','Không. Đồi chưa làm du lịch chính thức nên không bán vé. Một số chỗ cắm trại hoặc trông xe do người dân làm có thể thu phí riêng.'),
 ('Đồi Đa Phú cách trung tâm Đà Lạt bao xa?','Khoảng 10–12 km về phía tây bắc, đi theo đường Ankroet rồi rẽ vào đường Đa Phú tới chùa Dục A Phú, sau đó lên dốc khoảng 4 km nữa.'),
 ('Mấy giờ lên đồi Đa Phú săn mây?','Nên có mặt khoảng 5:00–5:30. Mây đẹp nhất trước 6:30–7:00 và tan nhanh khi nắng lên.'),
 ('Tháng mấy săn mây ở đồi Đa Phú đẹp?','Khoảng cuối tháng 10 đến tháng 4, mùa khô, trời lặng gió và sáng sớm lạnh. Tuy vậy không phải sáng nào cũng có mây.'),
 ('Đường lên đồi Đa Phú có khó đi không?','Đoạn cuối là đường đất, sỏi đá và dốc gắt, mùa mưa rất trơn. Người mới lái xe máy nên để xe ở chỗ bằng rồi đi bộ lên; ô tô chỉ đi được một đoạn.'),
 ('Có cắm trại qua đêm ở đồi Đa Phú được không?','Được, nhiều nhóm cắm trại ở đây. Nên chọn điểm có người quản lý, mang túi ngủ và áo ấm dày vì đêm rất lạnh, và không đốt lửa gần cỏ khô.'),
]
READ = [('san-may-da-lat','Săn mây Đà Lạt: đi đâu, mấy giờ, mặc gì?'),('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng'),('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),
        ('nui-langbiang-da-lat','Núi Langbiang Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('da-lat-thang-12','Đà Lạt tháng 12')]
SRC = [('MIA.vn – Kinh nghiệm săn mây trên đồi Đa Phú','https://mia.vn/cam-nang-du-lich/kinh-nghiem-san-may-tren-doi-da-phu-chi-tiet-va-day-du-nhat-1584'),
       ('MIA.vn – Cắm trại trên đồi Đa Phú','https://mia.vn/cam-nang-du-lich/cam-trai-tren-doi-da-phu-trai-nghiem-cuc-chill-cung-hoi-ban-than-8898'),
       ('Vietnam Booking – Chinh phục đồi Đa Phú (đường đi)','https://www.vietnambooking.com/du-lich/blog-du-lich/doi-da-phu.html'),
       ('Báo Mới – Săn mây trên đồi Đa Phú ở Đà Lạt','https://baomoi.com/san-may-tren-doi-da-phu-o-da-lat-c38062748.epi'),
       ('Vietnam Airlines – Săn mây Đà Lạt (thời điểm, nhiệt độ)','https://www.vietnamairlines.com/vn/vi/plan-book/travel/travel-guide/san-may-da-lat'),
       ('Google Maps – Đồi Đa Phú (xem 12/12/2026)','https://www.google.com/maps/search/%C4%90%E1%BB%93i+%C4%90a+Ph%C3%BA+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Đồi Đa Phú","address":"Đường Đa Phú, Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đồi cỏ thông không bán vé, cách trung tâm khoảng 10–12 km: săn mây bình minh nhìn xuống thành phố, đường đi qua chùa Dục A Phú, mùa mây, cắm trại và lưu ý đường đất dốc.',
  link_from=['san-may-da-lat','thung-lung-vang-ho-suoi-vang'])
print('broken:', check_links())
