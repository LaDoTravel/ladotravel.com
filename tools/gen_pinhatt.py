import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'dinh-pinhatt-da-lat'; DATE = '2026-12-12'
H1 = 'Đỉnh Pinhatt Đà Lạt – nhìn toàn cảnh hồ Tuyền Lâm từ đỉnh cao nhất phía nam, tình trạng lối lên 12/2026'
TITLE = 'Đỉnh Pinhatt Đà Lạt: trekking, lối lên bị rào 12/2026, đi tour | LaDo'
DESC = ('Đỉnh Pinhatt (Samson) là đỉnh cao nhất dãy núi Voi, sát hồ Tuyền Lâm, nhìn thấy cả hồ và Đà Lạt. Cập nhật 12/2026: lối lên chính bị rào, có biển cấm – '
        'nên đi tour trekking có tổ chức. Độ cao, thời gian leo, mùa đẹp, chuẩn bị và lưu ý.')
LEDE = ('<strong>Đỉnh Pinhatt</strong>, còn gọi là Samson, là đỉnh cao nhất của dãy núi Voi phía nam Đà Lạt, nằm sát hồ Tuyền Lâm. '
        'Từ đỉnh nhìn thấy cả hồ Tuyền Lâm, Thiền viện Trúc Lâm và thành phố phía xa. '
        '<strong>Lưu ý quan trọng (12/2026):</strong> nhiều khách cho biết lối lên chính đang bị rào, có biển cấm và bảo vệ không cho qua. LaDo Travel khuyên đi theo tour trekking có tổ chức thay vì tự tìm đường.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Tình trạng lối lên (12/2026)'),('t3','Đỉnh Pinhatt có gì?'),('t4','Đi tour thế nào?'),
       ('t5','Mùa và giờ đẹp'),('t6','Chuẩn bị và an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Dãy núi Voi, rìa khu du lịch quốc gia hồ Tuyền Lâm, phía nam Đà Lạt (Google Maps ghi thuộc phường Xuân Hương – Đà Lạt)</td></tr>
<tr><td>Độ cao</td><td>Khoảng 1.600 – 1.750 m (các nguồn ghi khác nhau; Báo Lâm Đồng ghi 1.756 m)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 12 km</td></tr>
<tr><td>Thời gian leo</td><td>Khoảng 45 phút – 1 giờ lên đỉnh theo lối ngắn; tour trekking thường đi tổng 8–10 km</td></tr>
<tr><td>Lối lên</td><td><strong>Lối chính đang bị rào, có biển cấm</strong> (theo đánh giá của khách 2026)</td></tr>
<tr><td>Đánh giá</td><td>Khoảng 4,3 sao trên Google Maps (xem 12/12/2026)</td></tr>
</tbody></table></div>
<h2 id="t2">Tình trạng lối lên (12/2026)</h2><p>Trước đây, Pinhatt là điểm leo núi tự do, không thu vé. Nhưng các đánh giá trên Google Maps trong năm 2026 cho thấy tình hình đã khác:</p><ul><li>Một khách viết rằng <strong>điểm xuất phát bị rào lại và đặt biển cấm</strong>.</li><li>Một khách khác cho biết <strong>bảo vệ ở cổng không cho lên</strong>.</li><li>Một trang hướng dẫn trekking (cập nhật 5/2026) ghi nhận đường theo Google Maps dẫn tới cổng có bảo vệ, có khách từng bị nhân viên khu nghỉ dưỡng gần đó đe dọa báo công an, và có người phải trả tiền ở cổng.</li></ul><p>Phần lớn đất quanh hồ Tuyền Lâm đã giao cho các dự án du lịch, nên lối lên có thể đi qua đất có chủ. LaDo Travel <strong>không hướng dẫn lối lách rào</strong>: vừa có thể vi phạm quy định về rừng và đất có chủ, vừa không an toàn nếu bị lạc hoặc gặp sự cố mà không ai biết. Cách đúng là <strong>đi theo tour trekking</strong> của đơn vị có giấy phép – họ biết lối được phép đi và lo việc đưa đón.</p><p>Nếu bạn biết thông tin mới hơn về việc mở lại lối lên, hãy nhắn cho LaDo Travel qua <a href="https://www.facebook.com/ladotravel" rel="noopener">Facebook</a> để chúng tôi cập nhật.</p>
<h2 id="t3">Đỉnh Pinhatt có gì?</h2><ul><li><strong>Toàn cảnh hồ Tuyền Lâm:</strong> từ đỉnh nhìn xuống thấy mặt hồ với các nhánh và đảo thông, Thiền viện Trúc Lâm và thành phố phía xa.</li><li><strong>Rừng trên núi:</strong> càng lên cao, thảm thực vật càng thay đổi; dọc đường có rừng thông và rừng hỗn giao.</li><li><strong>Mây và hoàng hôn:</strong> những buổi sáng mùa khô, mây phủ quanh chân núi; chiều muộn ngắm mặt trời lặn trên hồ – nhưng chiều thường có mây kéo đến che mất tầm nhìn.</li></ul><p>Muốn ngắm hồ từ dưới thấp, xem bài <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> – đi thuyền, chèo kayak, rừng phong, đập tràn.</p>
<h2 id="t4">Đi tour thế nào?</h2><p>Nhiều đơn vị ở Đà Lạt có tour ghép <strong>trekking Pinhatt buổi sáng và chèo kayak hoặc SUP trên hồ Tuyền Lâm buổi chiều</strong>, kéo dài khoảng 6–8 giờ, có xe đón tại khách sạn, hướng dẫn viên, gậy leo núi và nước uống. Giá trên các trang đặt tour (xem 12/2026) khoảng <strong>900.000 – 2.000.000 đồng/người</strong>, tùy đơn vị, số người trong nhóm và có ăn trưa hay không.</p><ul><li>Hỏi rõ tour đi lối nào và có được phép không.</li><li>Hỏi tour có bảo hiểm, hướng dẫn viên biết sơ cứu không.</li><li>Đọc đánh giá gần đây của tour trước khi đặt.</li></ul>
<h2 id="t5">Mùa và giờ đẹp</h2><ul><li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> đường khô, trời trong, đẹp nhất để leo.</li><li><strong>Buổi sáng:</strong> nên bắt đầu trước 9:00. Buổi chiều mây và mưa kéo đến nhanh, nhất là tháng 5 – 10, tầm nhìn giảm hẳn.</li><li><strong>Mùa mưa:</strong> đường trơn, có vắt sau những trận mưa lớn – không nên leo.</li></ul>
<h2 id="t6">Chuẩn bị và an toàn</h2><ul><li><strong>Không leo một mình</strong>; báo cho người thân lịch trình của bạn.</li><li>Giày trekking đế bám; đoạn gần đỉnh dốc nhất và có chỗ cỏ mọc kín lối.</li><li>Mang đủ nước và đồ ăn nhẹ – trên đường không có hàng quán.</li><li>Áo khoác mỏng chống gió, kem chống côn trùng; mùa mưa mang thêm tất chống vắt.</li><li>Hẹn trước xe đón: gọi xe công nghệ ở khu vực này không dễ.</li><li>Mang rác xuống, không đốt lửa trong rừng.</li></ul>
'''
FAQ = [
 ('Đỉnh Pinhatt có leo tự do được không?','Theo các đánh giá của khách trong năm 2026, lối lên chính đang bị rào, có biển cấm và bảo vệ không cho qua. LaDo Travel khuyên đi theo tour trekking có tổ chức thay vì tự tìm đường.'),
 ('Đỉnh Pinhatt cao bao nhiêu?','Các nguồn ghi khác nhau, khoảng 1.600–1.750 m; Báo Lâm Đồng ghi đỉnh Pin Hatt cao 1.756 m. Đây là đỉnh cao nhất của dãy núi Voi phía nam Đà Lạt.'),
 ('Leo đỉnh Pinhatt mất bao lâu?','Lối ngắn mất khoảng 45 phút đến 1 giờ để lên đỉnh. Các tour trekking thường đi tổng cộng 8–10 km, kéo dài nửa ngày.'),
 ('Tour trekking Pinhatt giá bao nhiêu?','Trên các trang đặt tour (12/2026), tour ghép trekking Pinhatt và chèo kayak hồ Tuyền Lâm khoảng 900.000–2.000.000 đồng một người, tùy đơn vị, số người và dịch vụ kèm theo.'),
 ('Đi Pinhatt mùa nào đẹp?','Mùa khô, khoảng tháng 11 đến tháng 4, nên leo buổi sáng trước 9:00. Mùa mưa đường trơn, có vắt và chiều thường mưa.'),
]
READ = [('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt – thuyền, kayak, rừng phong'),('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo Đà Lạt – Thiền viện Trúc Lâm'),
        ('san-may-da-lat','Săn mây Đà Lạt'),('vuon-quoc-gia-bidoup-nui-ba','Vườn quốc gia Bidoup – Núi Bà (trekking có hướng dẫn)'),('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour')]
SRC = [('Google Maps – Đỉnh Pinhatt (Samson Mountain), đánh giá của khách 2026','https://www.google.com/maps/search/%C4%90%E1%BB%89nh+Pinhatt+%C4%90%C3%A0+L%E1%BA%A1t'),
       ('Local Vietnam – Pinhatt Viewpoint trail guide (cập nhật 5/2026)','https://localvietnam.com/lam-dong/dalat/pinhatt-viewpoint/'),
       ('MIA.vn – Đỉnh Pinhatt, hành trình chinh phục','https://mia.vn/cam-nang-du-lich/dinh-pinhatt-hanh-trinh-chinh-phuc-nhung-con-doc-hiem-tro-1430'),
       ('Báo Lâm Đồng – suối Tía phát nguyên từ núi Voi, đỉnh Pin Hatt 1.756 m','https://baolamdong.vn/print/277345.html'),
       ('Pelago – Tour trekking Pinhatt và SUP/kayak hồ Tuyền Lâm','https://www.pelago.com/vi/activity/puxwyqh55-one-day-trekking-to-samson-peak-pinhatt-and-kayaks-sup-in-dalat-my-son')]
ABOUT = {"@type":"TouristAttraction","name":"Đỉnh Pinhatt (Samson)","address":"Dãy núi Voi, khu vực hồ Tuyền Lâm, Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đỉnh cao nhất dãy núi Voi, nhìn toàn cảnh hồ Tuyền Lâm. Cập nhật 12/2026: lối lên chính bị rào, có biển cấm – nên đi tour trekking có tổ chức; độ cao, thời gian leo, mùa đẹp và chuẩn bị.',
  link_from=['ho-tuyen-lam-da-lat','san-may-da-lat'])
print('broken:', check_links())
