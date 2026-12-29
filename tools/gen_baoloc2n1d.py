# Cụm "DU LỊCH LÂM ĐỒNG" – từ khóa: du lịch Bảo Lộc 2 ngày 1 đêm (lịch trình từng buổi). Link về trang chủ (du lịch Lâm Đồng) + bài trụ.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'du-lich-bao-loc-2-ngay-1-dem'; DATE = '2026-12-29'
H1 = 'Du lịch Bảo Lộc 2 ngày 1 đêm: lịch trình từng buổi, chi phí, đi từ TP.HCM hoặc Đà Lạt'
TITLE = 'Du lịch Bảo Lộc 2 ngày 1 đêm: lịch trình từng buổi, chi phí'
DESC = ('Du lịch Bảo Lộc 2 ngày 1 đêm: lịch trình từng buổi từ TP.HCM hoặc Đà Lạt – đồi chè Tâm Châu, Tu viện Bát Nhã, hồ Nam Phương, '
        'săn mây chùa Linh Quy Pháp Ấn, thác Đambri; giờ mở cửa, giá vé, chi phí tham khảo và lưu ý.')
def L(s, n): return f'<a href="../{s}/index.html">{n}</a>'
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Bảo Lộc Lâm Đồng')
LEDE = ('<strong>Du lịch Bảo Lộc 2 ngày 1 đêm</strong> là chuyến cuối tuần vừa vặn nhất ở phía nam Lâm Đồng: một buổi chiều đồi chè và tu viện, '
        'một đêm ngủ ở trung tâm, sáng hôm sau dậy sớm săn mây ở cổng trời Linh Quy Pháp Ấn rồi xuống thác Đambri. '
        'Bài này chia lịch trình theo từng buổi, có hai hướng đi (từ TP.HCM và từ Đà Lạt), kèm giờ mở cửa, giá vé và chi phí tham khảo đã đối chiếu nguồn.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Trước khi đi: chọn hướng, đặt gì'),('t3','Ngày 1: tới Bảo Lộc, đồi chè, tu viện'),
       ('t4','Ngày 2: săn mây, thác Đambri, về'),('t5','Đi từ Đà Lạt: đổi lịch thế nào'),('t6','Chi phí tham khảo'),
       ('t7','Ngủ ở đâu, ăn gì, mua gì'),('t8','Mùa mưa, đi đông người: đổi gì'),('t9','Có thêm ngày thứ 3'),('t10','Lưu ý'),('hoi-dap','Hỏi đáp')]
BODY = f'''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Bảo Lộc ở đâu</td><td>Phía nam tỉnh Lâm Đồng, trên quốc lộ 20 (đường TP.HCM – Đà Lạt). Từ 1/7/2025, thành phố Bảo Lộc cũ chia thành Phường 1, 2, 3 Bảo Lộc và phường B'Lao</td></tr>
<tr><td>Quãng đường</td><td>Từ TP.HCM khoảng 180–190 km; từ Đà Lạt khoảng 110 km qua Di Linh</td></tr>
<tr><td>Điểm chính</td><td>Đồi chè Tâm Châu, Tu viện Bát Nhã, hồ Nam Phương (ngày 1); chùa Linh Quy Pháp Ấn, thác Đambri (ngày 2)</td></tr>
<tr><td>Vé</td><td>Chỉ thác Đambri bán vé (khoảng 250.000 đ người lớn, tham khảo 2026); đồi chè, tu viện, chùa, hồ không bán vé</td></tr>
<tr><td>Chi phí</td><td>Khoảng 1,6 triệu đồng/người từ TP.HCM (xe khách, phòng bình dân ở ghép 2 người, thuê xe máy) – cách tính ở bài {L("du-lich-lam-dong-tu-tuc","du lịch Lâm Đồng tự túc")}</td></tr>
<tr><td>Đi lại trong Bảo Lộc</td><td>Xe máy thuê hoặc taxi; các điểm cách trung tâm khoảng 2–25 km, hai hướng khác nhau</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô, khoảng tháng 11 – tháng 4: dễ săn mây, đường khô. Mùa mưa thác nhiều nước hơn</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Mở bản đồ Bảo Lộc trên Google Maps</a></p>
<p>Bảo Lộc là một trong năm vùng của bài {L("dia-diem-du-lich-lam-dong","30 địa điểm du lịch Lâm Đồng")}. Lịch trình dưới đây gom các điểm LaDo Travel đã viết riêng từng bài – bấm vào tên điểm để xem chi tiết đường đi, giá vé.</p>

<h2 id="t2">Trước khi đi: chọn hướng, đặt gì</h2><ul>
<li><strong>Từ TP.HCM:</strong> xe khách, limousine lên Bảo Lộc khoảng 200.000–350.000 đ/chiều (VnExpress, 1/2025); đi mất khoảng 4–6 giờ tùy giờ đi và kẹt xe đoạn Dầu Giây – Bảo Lộc. Có chuyến đêm (khoảng 0–1 giờ sáng) nếu muốn có trọn ngày 1.</li>
<li><strong>Từ Đà Lạt:</strong> khoảng 110 km theo quốc lộ 20 qua Di Linh. Xem phần <a href="#t5">đi từ Đà Lạt</a> bên dưới.</li>
<li><strong>Xe máy:</strong> thuê ở Bảo Lộc khoảng 80.000–100.000 đ/ngày (VnExpress, 1/2025). Cần bằng lái; không có bằng thì dùng taxi, xe công nghệ.</li>
<li><strong>Phòng:</strong> ngày thường đặt khi đến cũng được; cuối tuần, lễ Tết nên đặt trước. Chọn chỗ gần trung tâm để sáng ngày 2 đi săn mây sớm.</li>
<li><strong>Ngày đi:</strong> Tâm Châu Farm ghi giờ mở thứ 2 – thứ 7 (không ghi chủ nhật). Nếu ngày 1 rơi vào chủ nhật, vẫn ngắm được đồi chè nhưng nên gọi hỏi trước nếu muốn chơi dịch vụ trong farm.</li>
</ul>

<h2 id="t3">Ngày 1: tới Bảo Lộc, đồi chè, tu viện</h2>
<div class="tblwrap"><table><thead><tr><th>Giờ</th><th>Làm gì</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>5:30–6:00</td><td>Rời TP.HCM theo quốc lộ 1 → ngã ba Dầu Giây → quốc lộ 20</td><td>Đi sớm để tránh kẹt xe cuối tuần</td></tr>
<tr><td>9:00–10:30 (tùy chọn)</td><td>Ghé {L("khu-du-lich-rung-madagui","khu du lịch rừng Madagui")} (Km 152, xã Đạ Huoai)</td><td>Vé cổng tham khảo 30.000 đ ngày thường, 50.000 đ ngày lễ; đi bộ rừng 1–1,5 giờ là đủ</td></tr>
<tr><td>11:30–13:00</td><td>Tới Bảo Lộc, ăn trưa, gửi đồ/nhận phòng</td><td>VnExpress (1/2025) gợi ý cơm niêu khoảng 60.000–100.000 đ/món</td></tr>
<tr><td>13:30–15:00</td><td>{L("doi-che-tam-chau-bao-loc","Đồi chè Tâm Châu")} – đi dạo triền chè, xưởng trà, Tâm Châu Farm</td><td>Đồi chè không bán vé; Tâm Châu Farm mở thứ 2 – thứ 7, 8:30–17:30 (web chính thức), dịch vụ tính riêng</td></tr>
<tr><td>15:15–16:30</td><td>Tu viện Bát Nhã (511 Lý Thái Tổ) – tu viện trên đồi giữa chè và thông</td><td>Cùng hướng đường Lý Thái Tổ, cách trung tâm gần 17 km. VinWonders (7/2025) ghi mở 9:00–17:00, miễn phí. Mặc kín đáo</td></tr>
<tr><td>17:00–18:30</td><td>Về {L("ho-nam-phuong-bao-loc","hồ Nam Phương")} ngắm hoàng hôn, đi dạo</td><td>Hồ giữa Phường 1 Bảo Lộc, cách trung tâm khoảng 2 km, không có cổng vé</td></tr>
<tr><td>Tối</td><td>Ăn tối ở trung tâm, ngủ sớm</td><td>Sáng mai dậy khoảng 4:00</td></tr>
</tbody></table></div>
<p>Muốn đỡ đi xa buổi chiều? Thay Tu viện Bát Nhã bằng chùa Trà (345 Lý Thường Kiệt, cách trung tâm khoảng 2 km; VnExpress 1/2025 ghi mở 7:00–17:00, miễn phí). Tu viện Bát Nhã và đồi chè Tâm Châu cùng nằm trên hướng đi thác Đambri, nên cũng có thể dời cả hai sang sáng ngày 2 nếu tới Bảo Lộc muộn.</p>

<h2 id="t4">Ngày 2: săn mây, thác Đambri, về</h2>
<div class="tblwrap"><table><thead><tr><th>Giờ</th><th>Làm gì</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>4:30</td><td>Rời trung tâm theo quốc lộ 20 → ngã ba Đại Bình → quốc lộ 55 hướng Lộc Thành</td><td>Khoảng 20–25 km; đi chậm, bật đèn, sáng sớm sương dày</td></tr>
<tr><td>5:00–7:00</td><td>Săn mây ở {L("chua-linh-quy-phap-an-bao-loc","chùa Linh Quy Pháp Ấn")} (cổng trời, xã Bảo Lâm 3)</td><td>Không bán vé. Ô tô gửi dưới chân đồi; bỏ dép khi vào khu cổng trời, nói nhỏ, mặc kín đáo</td></tr>
<tr><td>7:30–8:30</td><td>Về trung tâm ăn sáng, cà phê, trả phòng</td><td>VnExpress (1/2025): bữa sáng khoảng 20.000–55.000 đ, cà phê 30.000–50.000 đ/ly</td></tr>
<tr><td>9:00–12:30</td><td>{L("thac-dambri-bao-loc","Thác Đambri")} – chân thác, thang máy kính, máng trượt 1.650 m</td><td>Cách trung tâm khoảng 18 km theo đường Lý Thái Tổ. Vé trọn gói khoảng 250.000 đ người lớn, 150.000 đ trẻ 1–1,4 m (tham khảo 2026); dành 3–4 giờ</td></tr>
<tr><td>12:30–13:30</td><td>Ăn trưa trong khu hoặc về trung tâm</td><td>Mua trà, cà phê làm quà trước khi rời Bảo Lộc</td></tr>
<tr><td>14:00</td><td>Về TP.HCM (khoảng 180–190 km) hoặc đi tiếp lên Đà Lạt (khoảng 110 km)</td><td>Qua đèo Bảo Lộc khi trời còn sáng</td></tr>
</tbody></table></div>
<p>Thích chỗ vắng hơn Đambri? Thay bằng {L("thac-tam-hop-bao-loc","thác Tam Hợp")} sau chùa Di Đà (Phường 2 Bảo Lộc, không thấy nguồn nào nhắc bán vé), nhưng đường vào có đoạn đất đỏ khoảng 2–7 km tùy hướng, trơn vào mùa mưa. Muốn ngắm mây từ núi thay vì chùa thì có {L("nui-dai-binh-bao-loc","núi Đại Bình")} – đường mòn chưa có lối leo chính thức, nên đi cùng người địa phương.</p>

<h2 id="t5">Đi từ Đà Lạt: đổi lịch thế nào</h2><ul>
<li><strong>Ngày 1:</strong> rời Đà Lạt khoảng 7:00 theo quốc lộ 20. Ghé {L("thac-bobla-di-linh","thác Bobla")} ở Di Linh (sát quốc lộ 20, cách Đà Lạt khoảng 75–80 km; vé tham khảo khoảng 220.000 đ người lớn, đã gồm xe điện). Trưa tới Bảo Lộc, chiều đi đồi chè Tâm Châu – Tu viện Bát Nhã, tối hồ Nam Phương như lịch trên.</li>
<li><strong>Ngày 2:</strong> giữ nguyên săn mây và thác Đambri; chiều xuống TP.HCM (ghé Madagui nếu còn sức) hoặc quay lại Đà Lạt.</li>
<li><strong>Tự lái:</strong> đoạn Đà Lạt – Di Linh – Bảo Lộc có đèo, nên đi ban ngày. Xem {L("thue-xe-da-lat","thuê xe Đà Lạt")} và {L("di-deo-doc-da-lat-an-toan","đi đèo dốc an toàn")}.</li>
</ul>

<h2 id="t6">Chi phí tham khảo</h2>
<div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Giá tham khảo</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Xe khách TP.HCM – Bảo Lộc</td><td>200.000–350.000 đ/chiều</td><td>VnExpress, 1/2025</td></tr>
<tr><td>Thuê xe máy</td><td>80.000–100.000 đ/ngày</td><td>VnExpress, 1/2025</td></tr>
<tr><td>Phòng</td><td>Khoảng 350.000 – 2.000.000 đ/đêm tùy loại</td><td>VnExpress, 1/2025</td></tr>
<tr><td>Thác Đambri</td><td>Khoảng 250.000 đ người lớn (vé trọn gói)</td><td>Bài {L("thac-dambri-bao-loc","thác Đambri")}, tham khảo 2026</td></tr>
<tr><td>Madagui (nếu ghé)</td><td>Vé cổng 30.000 đ ngày thường, 50.000 đ ngày lễ</td><td>Bài {L("khu-du-lich-rung-madagui","Madagui")}</td></tr>
<tr><td>Đồi chè Tâm Châu, Tu viện Bát Nhã, chùa Linh Quy Pháp Ấn, hồ Nam Phương</td><td>Không bán vé (dịch vụ ở Tâm Châu Farm tính riêng)</td><td>Các bài riêng từng điểm</td></tr>
<tr><td>Ăn uống</td><td>Bữa sáng 20.000–55.000 đ; món cơm niêu 60.000–100.000 đ; cà phê 30.000–50.000 đ</td><td>VnExpress, 1/2025</td></tr>
</tbody></table></div>
<p>Cộng lại, một người đi xe khách, ở ghép phòng bình dân, thuê xe máy tốn khoảng 1,6 triệu đồng cho 2 ngày (cách tính chi tiết ở bài {L("du-lich-lam-dong-tu-tuc","du lịch Lâm Đồng tự túc")}). Giá trên lấy từ các bài 2025–2026 và có thể đã thay đổi; lễ Tết xe và phòng thường đắt hơn.</p>

<h2 id="t7">Ngủ ở đâu, ăn gì, mua gì</h2><ul>
<li><strong>Ngủ:</strong> gần trung tâm hoặc quanh hồ Nam Phương – đi săn mây (hướng nam) và thác Đambri (hướng tây bắc) đều tiện. Muốn trải nghiệm cắm trại thì Tâm Châu Farm có glamping, nhưng sáng hôm sau đi săn mây xa hơn.</li>
<li><strong>Cà phê ngắm bình minh:</strong> VnExpress (1/2025) nhắc các quán trên hẻm 963 Trần Phú và đường Trần Quốc Toản – hợp nếu không đi săn mây ở chùa.</li>
<li><strong>Quà:</strong> trà Bảo Lộc (ô long, chè xanh), cà phê vùng Bảo Lộc – Di Linh, lụa tơ tằm. Xem thêm {L("bao-loc-co-gi-choi","Bảo Lộc có gì chơi")}.</li>
</ul>

<h2 id="t8">Mùa mưa, đi đông người: đổi gì</h2><ul>
<li><strong>Mùa mưa (khoảng tháng 5 – 10/11):</strong> thác Đambri, Tam Hợp nhiều nước và đẹp hơn; mây buổi sáng vẫn có nhưng dễ gặp mưa, đường dốc lên chùa trơn. Nên đi chơi buổi sáng, chiều mưa thì ngồi cà phê, mua trà.</li>
<li><strong>Gia đình có trẻ nhỏ, người lớn tuổi:</strong> bỏ săn mây lúc 4:30, thay bằng ngủ dậy muộn rồi dành cả buổi sáng cho Đambri (có thang máy xuống chân thác) và chiều đồi chè.</li>
<li><strong>Nhóm đông, đi ô tô:</strong> đoạn cuối lên chùa Linh Quy Pháp Ấn ô tô không lên được, phải gửi dưới chân đồi rồi đi bộ (khoảng 30 phút) hoặc xe ôm của người dân.</li>
</ul>

<h2 id="t9">Có thêm ngày thứ 3</h2><ul>
<li><strong>Đi tiếp lên Đà Lạt:</strong> khoảng 110 km; xem {L("lich-trinh-da-lat-3-ngay-2-dem","lịch trình Đà Lạt 3 ngày 2 đêm")}.</li>
<li><strong>Ở lại Bảo Lộc:</strong> thác Tam Hợp – chùa Di Đà, núi Đại Bình, hoặc thác Bobla ở Di Linh.</li>
<li><strong>Cả tỉnh:</strong> các vùng khác, mùa đẹp, món ăn ở trang <a href="../../index.html">du lịch Lâm Đồng</a>.</li>
</ul>

<h2 id="t10">Lưu ý</h2><ul>
<li>Bảo Lộc mát quanh năm, sáng sớm trên đồi lạnh và ẩm: mang áo khoác, giày đế bám.</li>
<li>Chùa, tu viện là nơi tu tập: mặc kín đáo, nói nhỏ, không vào khu có biển cấm.</li>
<li>Mây là hiện tượng tự nhiên, không hôm nào chắc chắn có.</li>
<li>Giá vé, giờ mở cửa trong bài là tham khảo; nên xem bảng giá tại quầy hoặc gọi trước.</li>
</ul>
'''
FAQ = [
 ('Du lịch Bảo Lộc 2 ngày 1 đêm đi những đâu?','Ngày 1: đồi chè Tâm Châu, Tu viện Bát Nhã, chiều tối hồ Nam Phương (từ TP.HCM có thể ghé Madagui trên đường). Ngày 2: 5 giờ sáng săn mây ở chùa Linh Quy Pháp Ấn, sau đó thác Đambri rồi về.'),
 ('Đi Bảo Lộc 2 ngày 1 đêm hết bao nhiêu tiền?','Khoảng 1,6 triệu đồng/người từ TP.HCM nếu đi xe khách, ở ghép phòng bình dân 2 người và thuê xe máy. Xe khách khoảng 200.000–350.000 đ/chiều, vé thác Đambri khoảng 250.000 đ; các điểm còn lại không bán vé.'),
 ('Từ TP.HCM đi Bảo Lộc mất bao lâu?','Khoảng 180–190 km theo quốc lộ 20, mất khoảng 4–6 giờ tùy giờ đi và kẹt xe đoạn Dầu Giây – Bảo Lộc.'),
 ('Lịch trình Bảo Lộc 2 ngày 1 đêm có kịp săn mây không?','Kịp, nếu ngủ lại trung tâm Bảo Lộc và xuất phát khoảng 4:30 sáng ngày 2 để có mặt ở chùa Linh Quy Pháp Ấn lúc 5:00–6:00. Mùa khô (khoảng tháng 11 – 4) dễ có mây hơn.'),
 ('Đi Bảo Lộc có cần thuê xe máy không?','Nên thuê vì các điểm cách trung tâm 2–25 km theo hai hướng khác nhau; giá khoảng 80.000–100.000 đ/ngày. Không có bằng lái thì dùng taxi hoặc xe công nghệ.'),
 ('Từ Đà Lạt đi Bảo Lộc 2 ngày 1 đêm được không?','Được. Bảo Lộc cách Đà Lạt khoảng 110 km; ngày 1 ghé thác Bobla ở Di Linh trên đường, ngày 2 săn mây và đi thác Đambri rồi quay về hoặc xuống TP.HCM.'),
 ('Tháng mấy đi Bảo Lộc đẹp nhất?','Mùa khô, khoảng tháng 11 – tháng 4, trời trong, dễ săn mây. Mùa mưa thác nhiều nước hơn nhưng đường dốc trơn, nên đi chơi buổi sáng.'),
]
READ = [('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('chua-linh-quy-phap-an-bao-loc','Chùa Linh Quy Pháp Ấn – cổng trời Bảo Lộc'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),
        ('doi-che-tam-chau-bao-loc','Đồi chè Tâm Châu'),('du-lich-lam-dong-tu-tuc','Du lịch Lâm Đồng tự túc'),('dia-diem-du-lich-lam-dong','30 địa điểm du lịch Lâm Đồng')]
SRC = [('VnExpress – 48 giờ du xuân ở Bảo Lộc (24/1/2025: giá xe khách, thuê xe máy, phòng, ăn uống; chùa Trà 7:00–17:00 miễn phí; Tu viện Bát Nhã hướng thác Đambri)','https://vnexpress.net/48-gio-du-xuan-o-bao-loc-4842638.html'),
       ('VinWonders – Tu viện Bát Nhã Bảo Lộc (24/7/2025: 511 Lý Thái Tổ, mở 9:00–17:00, miễn phí, cách trung tâm khoảng 17 km)','https://vinwonders.com/vi/bai-viet-du-lich/tu-vien-bat-nha-bao-loc/'),
       ('Tâm Châu Farm – trang chính thức (giờ mở thứ 2 – thứ 7, 8:30–17:30)','https://tamchaufarm.com/'),
       ('MIA.vn – Gợi ý lịch trình Bảo Lộc 2N1Đ','https://mia.vn/cam-nang-du-lich/goi-y-lich-trinh-bao-loc-2n1d-cuc-chi-tiet-va-hap-dan-6410'),
       ('Vinpearl – Du lịch Bảo Lộc Lâm Đồng','https://vinpearl.com/vi/du-lich-bao-loc-lam-dong'),
       ('Giá vé, giờ mở cửa từng điểm: xem nguồn trong các bài thác Đambri, chùa Linh Quy Pháp Ấn, đồi chè Tâm Châu, hồ Nam Phương, Madagui, thác Bobla của LaDo Travel','https://ladotravel.com/blog/dia-diem-du-lich-lam-dong/')]
ABOUT = {"@type":"TouristDestination","name":"Bảo Lộc","address":"Bảo Lộc, Lâm Đồng"}
if __name__ == '__main__':
    build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
    publish(SLUG, DATE, H1,
      'Lịch trình du lịch Bảo Lộc 2 ngày 1 đêm từng buổi: đồi chè Tâm Châu, Tu viện Bát Nhã, hồ Nam Phương, săn mây chùa Linh Quy Pháp Ấn, thác Đambri – đi từ TP.HCM hoặc Đà Lạt, chi phí khoảng 1,6 triệu đồng/người.',
      link_from=['bao-loc-co-gi-choi','chua-linh-quy-phap-an-bao-loc','thac-dambri-bao-loc','doi-che-tam-chau-bao-loc','ho-nam-phuong-bao-loc','du-lich-lam-dong-tu-tuc'],
      plan_old='- [ ] du lịch Bảo Lộc 2 ngày 1 đêm – lịch trình từng buổi (khác bài "Bảo Lộc có gì chơi")',
      plan_new='- [x] du lịch Bảo Lộc 2 ngày 1 đêm – /blog/du-lich-bao-loc-2-ngay-1-dem/ (29/12/2026; giá xe/phòng/xe máy/ăn theo VnExpress 1/2025; Bát Nhã 9–17h miễn phí theo VinWonders 7/2025; vé Đambri lấy từ bài riêng)')
    print('broken:', check_links())
