import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'the-florest-hoa-trong-rung-da-lat'; DATE = '2026-12-12'
H1 = 'The Florest – Hoa Trong Rừng Đà Lạt: thung lũng hoa giữa rừng thông Tà Nung, giá vé và đường đi'
TITLE = 'The Florest Hoa Trong Rừng Đà Lạt: giá vé, đường đi, mùa hoa | LaDo'
DESC = ('The Florest – Hoa Trong Rừng là thung lũng hoa khoảng 60 ha giữa rừng thông ở Tà Nung, phường Cam Ly – Đà Lạt. '
        'Giá vé tham khảo 2026 (kèm đồ uống), đường đi qua đèo Tà Nung, lịch hoa theo tháng, mẹo đi xe và giờ đẹp.')
LEDE = ('<strong>The Florest – Hoa Trong Rừng</strong> là một thung lũng hoa nằm lọt giữa rừng thông ở Tà Nung, phía tây Đà Lạt. '
        'Đường vào xa và dốc, nhưng bù lại nơi này rộng, vắng và giữ được không khí của rừng. Vé tham khảo năm 2026 từ khoảng 130.000 đồng, đã kèm một đồ uống; '
        'mùa nào cũng có hoa, cuối năm có tam giác mạch trắng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','The Florest có gì?'),('t3','Lịch hoa theo tháng'),('t4','Đường đi – đọc kỹ trước khi đi'),
       ('t5','Giá vé tham khảo'),('t6','Lịch trình gợi ý'),('t7','Mẹo và lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Thôn 4, khu vực Tà Nung, phường Cam Ly – Đà Lạt</td></tr>
<tr><td>Đường vào</td><td>Qua đèo Tà Nung (ĐT725), rẽ vào đường rừng thông (đã trải nhựa) thêm khoảng 3 km</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 5:00 – 18:30 (Google Maps ghi đóng cửa 18:30, xem 12/12/2026)</td></tr>
<tr><td>Vé</td><td>Khoảng 130.000 – 220.000 đồng người lớn, kèm một đồ uống (tham khảo 7/2026)</td></tr>
<tr><td>Diện tích</td><td>Khoảng 60 ha, trong đó khoảng 14–20 ha trồng hoa</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,4 sao trên Google Maps (gần 3.500 lượt)</td></tr>
</tbody></table></div>
<p>Khác với các vườn hoa trong thành phố, The Florest trồng hoa theo từng mảng trên sườn đồi, bao quanh là rừng thông. Đây vẫn là khu du lịch có trồng và chăm hoa, có quán nước và vài tiểu cảnh, nhưng cảnh rừng và thung lũng vẫn là phần chính. LaDo Travel chấm <strong>4/5 về độ tự nhiên</strong>, ngang Cao Nguyên Hoa nhưng vắng và yên hơn.</p>
<h2 id="t2">The Florest có gì?</h2>
<h3>Những đồi hoa giữa thung lũng</h3><p>Các cánh đồng hoa trải trên sườn đồi, đổi loại theo mùa, với hơn 100 loài hoa. Đứng trên cao nhìn xuống thấy cả thung lũng hoa ôm lấy chân rừng thông – cảnh này là lý do nhiều người chịu đi đường xa vào đây.</p>
<h3>Rừng thông và lối trekking ngắn</h3><p>Quanh khu là rừng thông rộng, có vài lối đi bộ ngắn xuyên rừng. Lối vào cổng là một con đường thông thẳng tắp, rất đẹp lúc sáng sớm.</p>
<h3>Bãi cỏ, ven hồ, cắm trại</h3><p>Có bãi cỏ và khu ven hồ để ngồi nghỉ, dã ngoại, cắm trại. Cuối tuần và ngày lễ có thêm các lớp nhỏ như làm đèn lồng, vẽ màu nước, làm vườn.</p>
<h3>Trang trại nhỏ và góc chụp ảnh</h3><p>Có khu nuôi cừu, thỏ, dê, chó cho trẻ nhỏ; vài góc chụp như lối gỗ, căn nhà gỗ nhỏ. Khách gần đây khen nhân viên nhiệt tình và nước uống ngon.</p>
<h2 id="t3">Lịch hoa theo tháng</h2><div class="tblwrap"><table><thead><tr><th>Thời gian</th><th>Hoa nổi bật</th></tr></thead><tbody>
<tr><td>Tháng 1 – 3</td><td>Thược dược, hướng dương, tam giác mạch trắng</td></tr>
<tr><td>Tháng 4 – 6</td><td>Sao nhái, tuyết cầu, cẩm tú cầu</td></tr>
<tr><td>Tháng 7 – 9</td><td>Cúc bách nhật tím, xác pháo đỏ, cải vàng</td></tr>
<tr><td>Tháng 10 – 12</td><td>Hồng ri, cúc bất tử, cẩm tú cầu; tam giác mạch bắt đầu nở cuối năm</td></tr>
</tbody></table></div><p>Lịch trên lấy từ một bài trải nghiệm tháng 7/2026 và chỉ để tham khảo. Giữa hai mùa, khu thường cày đất trồng lại nên có thể ít hoa – một khách đi đầu tháng 12/2026 ghi “hoa mùa này chuẩn bị thay”. Nếu đi chủ yếu để chụp hoa, hãy gọi hỏi trước qua số điện thoại trên Google Maps.</p>
<h2 id="t4">Đường đi – đọc kỹ trước khi đi</h2><p>Từ chợ Đà Lạt, đi đường Hoàng Văn Thụ qua làng hoa Vạn Thành, vào <strong>đèo Tà Nung (ĐT725)</strong>, qua Cao Nguyên Hoa và Mê Linh Coffee Garden. Đi thêm khoảng 1 km tới ngã ba có dốc xuống, rẽ trái theo biển lớn “The Florest”, rồi đi tiếp khoảng <strong>3 km đường xuyên rừng thông, nay đã làm đường nhựa/bê tông tới cổng</strong>.</p><ul><li><strong>Đi theo biển gỗ chỉ đường</strong>, đừng chỉ tin Google Maps – có người bị dẫn vào lối cụt. Sóng điện thoại trong rừng chập chờn, nên tải bản đồ ngoại tuyến.</li><li><strong>Đường vào:</strong> khách đi trong năm 2026 cho biết đường đã trải nhựa, làm bê tông từ đầu đến cuối, khá rộng – khách tháng 12/2026 kể ô tô tránh nhau thoải mái, đường dễ đi. Đường có nhiều dốc và khúc quanh qua rừng thông, nên đi chậm và kiểm tra phanh trước khi đi.</li><li><strong>Xa trung tâm khoảng 25 km:</strong> gia đình có trẻ nhỏ, người lớn tuổi có thể thuê xe có tài xế cho đỡ mệt.</li><li>Ô tô vào tận nơi. Nhiều khách khen cung đường xuyên rừng thông lên xuống dốc rất đẹp và “không khó như trên mạng review”.</li></ul><p>Xem thêm toàn cung đường trong bài <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</p>
<h2 id="t5">Giá vé tham khảo</h2><div class="tblwrap"><table><thead><tr><th>Đối tượng</th><th>Giá tham khảo (đã gồm 1 đồ uống)</th></tr></thead><tbody>
<tr><td>Người lớn</td><td>Khoảng 130.000 – 220.000 đồng</td></tr>
<tr><td>Trẻ em cao 1 m – 1,2 m</td><td>Khoảng 65.000 – 110.000 đồng</td></tr>
<tr><td>Trẻ em dưới 1 m</td><td>Miễn phí</td></tr>
</tbody></table></div><p>Giá theo bài trải nghiệm tháng 7/2026; mức vé thay đổi tùy loại đồ uống và thời điểm. Các bài cũ ghi miễn vé, chỉ thu đồ uống khoảng 79.000–98.000 đồng – đó là cách bán vé trước đây. Hãy hỏi lại tại quầy.</p>
<h2 id="t6">Lịch trình gợi ý</h2><h3>Nửa ngày: đèo Tà Nung – The Florest</h3><ul><li><strong>6:30</strong> – rời trung tâm, chạy chậm qua đèo Tà Nung ngắm sương.</li><li><strong>7:30 – 10:00</strong> – vào The Florest khi còn ánh sáng dịu, dạo đồi hoa, rừng thông.</li><li><strong>10:30</strong> – quay ra, ghé Mê Linh uống cà phê hoặc ăn trưa gà nướng cơm lam gần đèo.</li></ul><h3>Một ngày Tà Nung</h3><ul><li><strong>Sáng</strong> – <a href="../cao-nguyen-hoa-da-lat/index.html">Cao Nguyên Hoa</a> lúc mở cửa.</li><li><strong>Trưa</strong> – ăn trưa dọc đèo.</li><li><strong>Chiều</strong> – The Florest, ở lại đến khoảng 16:00 – 17:30 ngắm hoàng hôn trên thung lũng, rồi về trước khi trời tối.</li></ul>
<h2 id="t7">Mẹo và lưu ý</h2><ul><li>Giờ đẹp: 7:00 – 9:00 sáng hoặc 16:00 – 17:30 chiều.</li><li>Mang giày đế bám, nón, kem chống nắng, sạc dự phòng; khu rộng và nhiều nắng giữa trưa.</li><li>Đi theo lối có sẵn, không hái hoa, không giẫm lên luống.</li><li>Về trước khi trời tối: đường rừng không có đèn.</li><li>Mùa mưa, đèo Tà Nung có thể trơn hoặc sạt taluy – xem tin trước khi đi.</li></ul>
'''
FAQ = [
 ('Giá vé The Florest Hoa Trong Rừng bao nhiêu?','Theo một bài trải nghiệm tháng 7/2026, vé người lớn khoảng 130.000–220.000 đồng, trẻ 1–1,2 m khoảng 65.000–110.000 đồng, đã gồm một đồ uống; trẻ dưới 1 m miễn phí. Giá thay đổi theo thời điểm, nên hỏi lại tại quầy.'),
 ('The Florest có khó đi không?','Không khó như nhiều người nghĩ. Sau đèo Tà Nung còn khoảng 3 km đường xuyên rừng thông, nay đã trải nhựa, bê tông tới cổng, ô tô vào được; đường có dốc và khúc quanh nên đi chậm. Nên đi theo biển gỗ chỉ đường thay vì chỉ dùng Google Maps.'),
 ('The Florest mở cửa mấy giờ?','Khoảng 5:00 đến 18:30 hằng ngày. Google Maps ghi đóng cửa lúc 18:30 (xem ngày 12/12/2026).'),
 ('Tháng mấy The Florest nhiều hoa nhất?','Mùa nào cũng có hoa, đổi theo từng đợt: tháng 1–3 có thược dược, hướng dương, tam giác mạch; tháng 4–6 có cẩm tú cầu; tháng 7–9 có cúc bách nhật, xác pháo; tháng 10–12 có hồng ri, cúc bất tử. Giữa hai mùa có thể ít hoa vì đang trồng lại.'),
 ('The Florest với Cao Nguyên Hoa khác nhau thế nào?','Cả hai đều ở đèo Tà Nung. Cao Nguyên Hoa ngay đầu đèo, dễ đi, nhiều dịch vụ và có máng trượt. The Florest nằm sâu trong thung lũng, đường vào khó hơn nhưng rộng, vắng và nhiều đồi hoa hơn.'),
]
READ = [('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),('cao-nguyen-hoa-da-lat','Cao Nguyên Hoa Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),
        ('lang-cu-lan-da-lat','Làng Cù Lần Đà Lạt'),('mai-anh-dao-da-lat','Mai anh đào Đà Lạt'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('MIA.vn – The Florest Hoa Trong Rừng: kinh nghiệm và giá vé (7/2026)','https://mia.vn/cam-nang-du-lich/the-florest-hoa-trong-rung-da-lat-review-21089'),
       ('Google Maps – The Florest Hoa Trong Rừng (xem 12/12/2026)','https://www.google.com/maps/search/The+Florest+Hoa+Trong+R%E1%BB%ABng+T%C3%A0+Nung'),
       ('Wanderlog – The Florest Hoa Trong Rừng','https://wanderlog.com/place/details/5892497/the-florest-hoa-trong-rừng'),
       ('VinWonders – Cánh đồng cẩm tú cầu The Florest','https://vinwonders.com/vi/wonderpedia/news/canh-dong-hoa-cam-tu-cau-da-lat/')]
ABOUT = {"@type":"TouristAttraction","name":"The Florest – Hoa Trong Rừng","address":"Thôn 4, khu vực Tà Nung, phường Cam Ly – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Thung lũng hoa khoảng 60 ha giữa rừng thông Tà Nung: vé tham khảo 2026 kèm đồ uống, lịch hoa theo tháng, đường vào (nay đã trải nhựa) và mẹo đi theo biển gỗ thay vì Google Maps.',
  link_from=['deo-ta-nung-da-lat','cao-nguyen-hoa-da-lat'],
  plan_old='8b. [ ] The Florest – Hoa Trong Rừng – Tà Nung',
  plan_new='8b. [x] The Florest – Hoa Trong Rừng – Tà Nung – /blog/the-florest-hoa-trong-rung-da-lat/ (đăng 12/12/2026)')
print('broken:', check_links())
