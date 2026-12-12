import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_MAY, XE_DAP, O_TO, TOUR, THUE_DO, MAY_ANH
SLUG = 'thue-xe-may-da-lat'; DATE = '2026-12-12'
H1 = 'Thuê xe máy Đà Lạt 2026 – giá thuê, thủ tục, bằng lái và kinh nghiệm chạy đèo an toàn'
TITLE = 'Thuê xe máy Đà Lạt 2026: giá, thủ tục, bằng lái, kinh nghiệm | LaDo'
DESC = ('Giá thuê xe máy Đà Lạt 2026: xe số khoảng 80.000–110.000 đ/ngày, xe ga khoảng 100.000–150.000 đ/ngày. '
        'Thủ tục, đặt cọc, bằng lái theo luật mới, mức phạt, cách kiểm tra xe và kinh nghiệm chạy dốc, sương mù.')
LEDE = ('Xe máy là cách tự do và rẻ nhất để đi Đà Lạt: thuê xe số khoảng <strong>80.000–110.000 đồng/ngày</strong>, '
        'xe ga khoảng <strong>100.000–150.000 đồng/ngày</strong>, nhiều nơi giao xe tận khách sạn. Nhưng Đà Lạt nhiều dốc, đèo, sương mù '
        'và mưa chiều – bài này gom đủ giá, thủ tục, bằng lái theo luật mới và những điều cần biết để chạy an toàn.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Bảng giá thuê xe máy'),('t3','Thủ tục và đặt cọc'),('t4','Bằng lái: luật mới từ 2025'),
       ('t5','Chọn xe số hay xe ga?'),('t6','Kiểm tra xe trước khi nhận'),('t7','Kinh nghiệm chạy xe ở Đà Lạt'),
       ('t8','Thuê xe máy hay đi taxi, tour?'),('t9','Danh sách chỗ thuê xe máy, xe đạp'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">danh sách 14 cửa hàng thuê xe máy, xe đạp kèm số điện thoại, Zalo</a>.</p><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Xe số (Wave, Sirius…)</td><td>Khoảng 80.000–110.000 đồng/ngày</td></tr>
<tr><td>Xe ga (Vision, Lead, Air Blade…)</td><td>Khoảng 100.000–150.000 đồng/ngày; xe đời mới, xe lớn có nơi đến 200.000 đồng</td></tr>
<tr><td>Lễ, Tết</td><td>Thường tăng khoảng 20–50%, nên đặt trước</td></tr>
<tr><td>Giấy tờ</td><td>Căn cước/CCCD hoặc hộ chiếu; bằng lái phù hợp loại xe</td></tr>
<tr><td>Đặt cọc</td><td>Tùy nơi: giữ giấy tờ, hoặc cọc tiền mặt</td></tr>
<tr><td>Giao xe</td><td>Nhiều cửa hàng giao, nhận xe tại khách sạn, có nơi tặng áo mưa</td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ các cẩm nang và danh bạ cho thuê xe cập nhật năm 2026, chỉ để tham khảo. Hỏi rõ giá, tiền cọc và giờ trả xe trước khi nhận.</p>

<h2 id="t2">Bảng giá thuê xe máy Đà Lạt</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Giá/ngày (tham khảo)</th><th>Hợp với</th></tr></thead><tbody>
<tr><td>Xe số 110cc</td><td>Khoảng 80.000–110.000 đồng</td><td>Người quen chạy xe số, đi dốc, muốn tiết kiệm</td></tr>
<tr><td>Xe ga phổ thông 110–125cc</td><td>Khoảng 100.000–150.000 đồng</td><td>Đa số khách, đi trong thành phố và đường nhựa</td></tr>
<tr><td>Xe ga 150–160cc, xe đời mới</td><td>Cao hơn, có nơi khoảng 150.000–200.000 đồng</td><td>Người có bằng phù hợp (xem mục bằng lái)</td></tr>
<tr><td>Xe Cub 50 kiểu cổ</td><td>Khoảng 120.000–130.000 đồng (một số cửa hàng)</td><td>Chụp ảnh, dạo phố gần trung tâm</td></tr>
</tbody></table></div>
<ul><li><strong>Thuê nhiều ngày:</strong> nhiều nơi giảm giá khi thuê cả tuần hoặc thuê nhiều xe.</li>
<li><strong>Thuê qua khách sạn:</strong> tiện nhưng thường đắt hơn thuê trực tiếp một ít.</li>
<li><strong>Xăng:</strong> xe giao thường chỉ đủ chạy tới cây xăng gần nhất; trả xe với mức xăng như lúc nhận hoặc theo thỏa thuận.</li>
<li><strong>Mũ bảo hiểm:</strong> thường được tặng kèm; nên xin mũ vừa đầu, có kính chắn gió vì sáng sớm Đà Lạt lạnh.</li></ul>

<h2 id="t3">Thủ tục và đặt cọc</h2>
<p>Thủ tục thường rất nhanh: xuất trình giấy tờ tùy thân, ký giấy nhận xe (hoặc nhắn tin xác nhận), chụp ảnh tình trạng xe, rồi nhận chìa khóa. Các hình thức đặt cọc hay gặp:</p>
<ul><li><strong>Giữ căn cước/CCCD hoặc hộ chiếu</strong> – phổ biến nhất với khách trong nước.</li>
<li><strong>Đặt cọc tiền mặt</strong> thay cho giấy tờ – mức cọc tùy loại xe, hỏi rõ và lấy biên nhận.</li>
<li><strong>Một số nơi không cần cọc</strong>, chỉ cần căn cước và bằng lái, hoặc yêu cầu thông tin phòng khách sạn ở Đà Lạt.</li></ul>
<p>Hỏi trước các khoản: giờ tính ngày (24 giờ hay theo ngày lịch), phí giao xe ngoài trung tâm, phí trả muộn, và ai chịu chi phí nếu xe hỏng giữa đường.</p>

<h2 id="t4">Bằng lái: luật mới từ 2025</h2>
<p>Luật Trật tự, an toàn giao thông đường bộ 2024 có hiệu lực từ <strong>1/1/2025</strong> đổi lại các hạng bằng xe máy:</p>
<ul><li><strong>Bằng A1 cấp từ 1/1/2025</strong>: lái xe mô tô hai bánh <strong>đến 125 cm³</strong> (hoặc xe điện đến 11 kW) – đủ cho hầu hết xe số, xe ga phổ thông.</li>
<li><strong>Bằng A1 cấp trước 1/1/2025</strong>: vẫn được lái xe từ 50 cm³ đến dưới 175 cm³ như trước, không cần đổi.</li>
<li><strong>Xe trên 125 cm³</strong> (ví dụ một số xe ga 150–160cc) với người thi bằng mới: cần <strong>bằng hạng A</strong>.</li>
<li>Xe gắn máy dưới 50 cm³ (Cub 50…) không cần bằng lái, nhưng vẫn phải đủ 16 tuổi.</li></ul>
<p><strong>Mức phạt không có bằng lái</strong> theo Nghị định 168/2024: khoảng <strong>2–4 triệu đồng</strong> với xe đến 125 cm³ và <strong>6–8 triệu đồng</strong> với xe trên 125 cm³. Ngoài tiền phạt, nếu xảy ra tai nạn khi không có bằng hợp lệ, bảo hiểm gần như chắc chắn không chi trả.</p>
<p><strong>Khách nước ngoài:</strong> Việt Nam chỉ công nhận <strong>giấy phép lái xe quốc tế (IDP) theo Công ước Viên 1968</strong>, mang kèm bằng lái gốc. IDP theo Công ước Geneva 1949 (Mỹ, Canada, Úc… cấp) không có giá trị ở Việt Nam. Nếu không có giấy tờ hợp lệ, nên chọn xe có tài xế, taxi hoặc tour.</p>

<h2 id="t5">Chọn xe số hay xe ga?</h2>
<ul><li><strong>Xe ga:</strong> dễ chạy, hợp người ít kinh nghiệm và đi trong thành phố. Khi xuống dốc dài phải phanh nhiều – rà phanh đều, đừng bóp chặt liên tục.</li>
<li><strong>Xe số:</strong> rẻ hơn, xuống dốc dùng số thấp để <strong>ghìm máy</strong> nên đỡ mòn phanh – hợp các cung đèo như Prenn, Tà Nung, đường lên Langbiang hay đồi chè Cầu Đất.</li>
<li>Đi hai người lên dốc cao thì chọn xe 125cc trở lên (trong giới hạn bằng lái của bạn) cho đỡ đuối.</li></ul>

<h2 id="t6">Kiểm tra xe trước khi nhận</h2>
<ol><li><strong>Phanh:</strong> bóp thử cả hai phanh, chạy chậm vài mét trong sân.</li>
<li><strong>Lốp:</strong> nhìn gai lốp, vết nứt, độ căng.</li>
<li><strong>Đèn, còi, xi-nhan, gương</strong> – rất cần khi sương mù.</li>
<li><strong>Xăng</strong> còn bao nhiêu, đồng hồ có chạy không.</li>
<li><strong>Chụp ảnh, quay video</strong> quanh xe (vết trầy, bể nhựa) và số km, có mặt chủ cửa hàng càng tốt.</li>
<li>Lưu số điện thoại cửa hàng, hỏi họ có hỗ trợ khi xe hỏng giữa đường không.</li></ol>

<h2 id="t7">Kinh nghiệm chạy xe ở Đà Lạt</h2>
<ul><li><strong>Dốc và đèo:</strong> xuống dốc dài thì giảm tốc từ sớm, xe số về số thấp; không tắt máy thả dốc.</li>
<li><strong>Sương mù</strong> (nhiều nhất các sáng mùa khô, đường đèo và đồi săn mây): bật đèn, chạy chậm, giữ khoảng cách; sương quá dày thì tấp vào chỗ an toàn chờ.</li>
<li><strong>Mưa chiều mùa mưa</strong> (khoảng tháng 5–10): đường trơn rất nhanh, nhất là đoạn có lá thông. Mang áo mưa, trú mưa 20–30 phút thường sẽ tạnh.</li>
<li><strong>Đường đất lên đồi săn mây</strong> (Đa Phú, Du Sinh…): chỉ đi khi trời khô, đi theo nhóm; đoạn quá dốc thì gửi xe và đi bộ.</li>
<li><strong>Đi săn mây lúc 4–5 giờ sáng:</strong> trời tối và lạnh khoảng 10–15°C – mặc áo ấm, găng tay, đeo khẩu trang.</li>
<li><strong>Đỗ xe:</strong> gửi ở bãi có người trông, nhớ hỏi giá trước ở các điểm đông khách.</li>
<li>Không chở quá 2 người, luôn cài quai mũ bảo hiểm, không dùng rượu bia khi lái.</li></ul>

<h2 id="t8">Thuê xe máy hay đi taxi, tour?</h2>
<div class="tblwrap"><table><thead><tr><th>Cách đi</th><th>Nên chọn khi</th></tr></thead><tbody>
<tr><td>Thuê xe máy</td><td>Đi 1–2 người, có bằng lái, quen chạy dốc, muốn tự do ghé đồi, hồ, quán xa</td></tr>
<tr><td>Taxi, xe công nghệ</td><td>Đi trong trung tâm, buổi tối, trời mưa, hoặc không có bằng lái</td></tr>
<tr><td>Thuê ô tô có tài xế</td><td>Gia đình, nhóm 4–7 người, có người lớn tuổi, trẻ nhỏ – xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a></td></tr>
<tr><td>Tour 1 ngày</td><td>Không muốn tự lên lịch, muốn có người dẫn – xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a></td></tr>
</tbody></table></div>
<h2 id="t9">Danh sách chỗ thuê xe máy, xe đạp</h2>
''' + '<p>Các cửa hàng dưới đây có nhiều đánh giá tốt trên Google Maps. Gọi hoặc nhắn Zalo trực tiếp để hỏi xe, giá và giao xe.</p><h3>Xe máy, xe ga</h3>' + table(XE_MAY, note=False) + '<h3>Xe đạp</h3>' + table(XE_DAP) + '''
'''
FAQ = [
 ('Giá thuê xe máy ở Đà Lạt bao nhiêu một ngày?','Theo các cẩm nang cập nhật năm 2026, xe số khoảng 80.000–110.000 đồng/ngày, xe ga phổ thông khoảng 100.000–150.000 đồng/ngày; xe đời mới hoặc xe lớn có nơi đến khoảng 200.000 đồng. Dịp lễ, Tết giá thường tăng khoảng 20–50%.'),
 ('Thuê xe máy Đà Lạt cần giấy tờ gì?','Thường cần căn cước/CCCD hoặc hộ chiếu và bằng lái phù hợp loại xe. Nhiều nơi giữ giấy tờ làm cọc hoặc nhận cọc tiền mặt; một số nơi không cần cọc.'),
 ('Bằng A1 được lái xe bao nhiêu phân khối?','Bằng A1 cấp từ 1/1/2025 lái được xe mô tô hai bánh đến 125 cm³ (hoặc xe điện đến 11 kW). Bằng A1 cấp trước ngày đó vẫn được lái xe từ 50 đến dưới 175 cm³. Xe trên 125 cm³ với người thi bằng mới cần bằng hạng A.'),
 ('Không có bằng lái xe máy bị phạt bao nhiêu?','Theo Nghị định 168/2024, khoảng 2–4 triệu đồng với xe đến 125 cm³ và 6–8 triệu đồng với xe trên 125 cm³. Không có bằng hợp lệ thì bảo hiểm cũng thường không chi trả khi có tai nạn.'),
 ('Người nước ngoài thuê xe máy ở Đà Lạt cần gì?','Việt Nam chỉ công nhận giấy phép lái xe quốc tế theo Công ước Viên 1968, mang kèm bằng lái gốc. IDP theo Công ước Geneva 1949 không có giá trị ở Việt Nam.'),
 ('Nên thuê xe số hay xe ga để đi Đà Lạt?','Xe ga dễ chạy trong thành phố; xe số rẻ hơn và xuống dốc dùng số thấp để ghìm máy, đỡ mòn phanh – hợp các cung đèo và đường lên đồi.'),
]
READ = [('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),
        ('san-may-da-lat','Săn mây Đà Lạt'),('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm')]
SRC = [('Vietnamtourism – Thuê xe máy Đà Lạt 2026','https://www.vietnamtourism.com/vi/thue-xe-may-a-lat-huong-dan-toan-dien-cho-du-khach'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát 10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('MIA.vn – Địa điểm thuê xe máy Đà Lạt 2026','https://mia.vn/cam-nang-du-lich/top-dia-diem-thue-xe-may-da-lat-19448'),
       ('Mytour – Giá thuê xe máy Đà Lạt 2026','https://mytour.vn/vi/blog/cong-nghe/gia-thue-xe-may-da-lat-2026-cap-nhat-moi-nhat-va-thu-tuc-chi-tiet-tu-a-z-mytour.html'),
       ('Muaban.net – Bảng giá thuê xe máy Đà Lạt','https://muaban.net/xe-may/cho-thue-xe-may-tp-da-lat-lam-dong'),
       ('LuatVietnam – Bằng A1 và xe trên 125cc từ 1/1/2025','https://luatvietnam.vn/giao-thong/co-dung-tu-01-01-2025-di-xe-tren-125cm3-phai-thi-lai-bang-lai-863-98608-article.html'),
       ('MoMo – Mức phạt không có giấy phép lái xe theo Nghị định 168/2024','https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77'),
       ('Vietcetera – Người nước ngoài và giấy phép lái xe quốc tế 1968','https://vietcetera.com/en/why-many-foreigners-ride-illegally-in-vietnam-without-realizing-it')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv: publish(SLUG, DATE, H1, 'Giá thuê xe số, xe ga 2026, thủ tục, đặt cọc, bằng lái theo luật mới, mức phạt và kinh nghiệm chạy dốc, sương mù ở Đà Lạt.',
        link_from=['di-da-lat-bang-gi','lich-trinh-da-lat-3-ngay-2-dem','san-may-da-lat'])
print('broken:', check_links())
