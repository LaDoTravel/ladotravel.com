# Cụm "DU LỊCH LÂM ĐỒNG" – từ khóa: du lịch Lâm Đồng tự túc. Link về trang chủ (du lịch Lâm Đồng) + bài trụ.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG='du-lich-lam-dong-tu-tuc'; DATE='2026-12-25'
H1='Du lịch Lâm Đồng tự túc: chi phí theo số ngày, đặt gì trước, đi lại'
TITLE='Du lịch Lâm Đồng tự túc 2027: chi phí, đi lại, mẫu ngân sách'
DESC='Du lịch Lâm Đồng tự túc: chi phí 2, 3, 5 ngày cho Bảo Lộc, Đà Lạt, Mũi Né; giá xe, phòng, ăn uống, vé có nguồn; việc cần đặt trước và cách đi lại giữa các vùng.'
def L(s,n): return f'<a href="../{s}/index.html">{n}</a>'
LEDE=('<strong>Du lịch Lâm Đồng tự túc</strong> không khó, chỉ cần chọn đúng vùng và tính trước tiền xe, tiền phòng. '
 'Bài này gom các mức giá có nguồn (xe khách, phòng, ăn uống, thuê xe máy, vé tham quan) thành 3 mẫu ngân sách: Bảo Lộc 2 ngày 1 đêm, Đà Lạt 3 ngày 2 đêm và Đà Lạt – Mũi Né 5 ngày 4 đêm, kèm danh sách việc nên đặt trước.')
TOC=[('tom-tat','Tóm tắt nhanh'),('chon-vung','Chọn vùng và số ngày'),('dat-truoc','Đặt gì trước?'),('di-lai','Đi lại: tới Lâm Đồng và giữa các vùng'),('chi-phi','Giá từng khoản'),('mau-ngan-sach','Mẫu ngân sách theo số ngày'),('tiet-kiem','Mẹo tiết kiệm'),('tour-hay-tu-tuc','Tự túc hay đi tour?'),('hoi-dap','Hỏi đáp')]
B=f'''<h2 id="tom-tat">Tóm tắt nhanh</h2>
<div class="tblwrap"><table><thead><tr><th>Chuyến đi (từ TP.HCM)</th><th>Chi phí ước tính/người</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Bảo Lộc 2 ngày 1 đêm</td><td>Khoảng 1,6 triệu đồng</td><td>Xe khách, phòng bình dân ở ghép 2 người, thuê xe máy</td></tr>
<tr><td>Đà Lạt 3 ngày 2 đêm</td><td>Khoảng 2–4,5 triệu đồng</td><td>Tùy xe giường nằm hay limousine, phòng bình dân hay tầm trung</td></tr>
<tr><td>Đà Lạt – Mũi Né 5 ngày 4 đêm</td><td>Khoảng 3,6–6,9 triệu đồng</td><td>3 ngày núi, 2 ngày biển, về TP.HCM từ Mũi Né</td></tr></tbody></table></div>
<p>Giá tính cho ngày thường, 2 người ở chung một phòng, chưa gồm tiền xăng, cà phê, quà mang về. Lễ, Tết giá xe và phòng có thể cao hơn nhiều. Cách tính từng dòng nằm ở mục <a href="#mau-ngan-sach">Mẫu ngân sách</a>.</p>
<h2 id="chon-vung">Chọn vùng và số ngày</h2>
<p>Từ 1/7/2025, Lâm Đồng gồm cả Bình Thuận và Đắk Nông cũ, nên một chuyến tự túc nên chọn một vùng làm gốc, thừa ngày mới nối vùng kế bên. Danh sách điểm theo từng vùng có ở bài {L("dia-diem-du-lich-lam-dong","30 địa điểm du lịch Lâm Đồng")}.</p>
<ul><li><strong>Cuối tuần 2 ngày:</strong> Bảo Lộc (thác Đambri, đồi chè Tâm Châu, săn mây ở chùa Linh Quy Pháp Ấn) hoặc Phan Thiết – Mũi Né. Xem {L("bao-loc-co-gi-choi","Bảo Lộc có gì chơi")}.</li>
<li><strong>3 ngày 2 đêm:</strong> trọn trong Đà Lạt – {L("lich-trinh-da-lat-3-ngay-2-dem","lịch trình từng buổi")}.</li>
<li><strong>5 ngày 4 đêm:</strong> 3 ngày Đà Lạt, 2 ngày biển – {L("lich-trinh-da-lat-mui-ne-5-ngay","lịch trình Đà Lạt – Mũi Né")}.</li>
<li><strong>6–7 ngày:</strong> thêm {L("dao-phu-quy","đảo Phú Quý")} (đi tàu từ Phan Thiết) hoặc {L("ho-ta-dung","hồ Tà Đùng")} ở vùng Đắk Nông.</li></ul>
<h2 id="dat-truoc">Đặt gì trước?</h2>
<div class="tblwrap"><table><thead><tr><th>Việc</th><th>Khi nào cần đặt trước</th><th>Lý do</th></tr></thead><tbody>
<tr><td>Vé xe khách, vé máy bay</td><td>Cuối tuần, lễ, Tết</td><td>Xe tuyến TP.HCM – Đà Lạt chạy gần như cả ngày đêm, nhưng dịp đông dễ hết chỗ đẹp; vé máy bay lễ Tết có thể gấp 2–3 lần ngày thường (Mia).</td></tr>
<tr><td>Phòng</td><td>Lễ, Tết, cuối tuần mùa hoa</td><td>Báo Lâm Đồng ghi dịp Tết 2026 giá phòng Đà Lạt tăng khoảng 1,5–3 lần, khu trung tâm gần như kín phòng từ mùng 2 đến mùng 5. Xem {L("o-dau-khi-di-da-lat","nên ở khu nào")}.</td></tr>
<tr><td>Xe đón ở sân bay Liên Khương</td><td>Khi đến tối</td><td>Xe buýt gần sân bay chỉ chạy ban ngày, đến khoảng 18:00. Xem {L("san-bay-lien-khuong-ve-da-lat","xe từ sân bay về Đà Lạt")}.</td></tr>
<tr><td>Vé tàu ra Phú Quý</td><td>Cuối tuần, dịp 30/4</td><td>Tàu hay kín vé mùa biển êm, có thể hoãn khi biển động – nên chừa 1 ngày dự phòng.</td></tr>
<tr><td>Tour đi rừng có hướng dẫn</td><td>Trước 1–2 ngày</td><td>Đi rừng ở {L("vuon-quoc-gia-bidoup-nui-ba","Bidoup – Núi Bà")} hay trekking nên đi cùng hướng dẫn viên, không tự đi đường mòn lạ.</td></tr>
<tr><td>Xe máy thuê</td><td>Lễ, Tết</td><td>Giá thường tăng khoảng 20–50%. Xem {L("thue-xe-may-da-lat","thuê xe máy Đà Lạt")}.</td></tr></tbody></table></div>
<p>Ngày thường thì phòng, xe máy, vé tham quan đều có thể đặt khi đến nơi.</p>
<h2 id="di-lai">Đi lại: tới Lâm Đồng và giữa các vùng</h2>
<div class="tblwrap"><table><thead><tr><th>Chặng</th><th>Giá tham khảo/người, 1 chiều</th><th>Thời gian</th></tr></thead><tbody>
<tr><td>TP.HCM – Bảo Lộc (xe khách)</td><td>Khoảng 200.000 đ (Mia, 9/2023)</td><td>Khoảng 180–190 km theo quốc lộ 20</td></tr>
<tr><td>TP.HCM – Đà Lạt (xe khách)</td><td>Giường nằm khoảng 200.000–320.000 đ; limousine khoảng 270.000–450.000 đ</td><td>Khoảng 6 giờ 30 – 8 giờ. Xem {L("xe-khach-sai-gon-da-lat","xe khách Sài Gòn – Đà Lạt")}</td></tr>
<tr><td>TP.HCM – Mũi Né (xe khách)</td><td>Từ khoảng 200.000 đ (giường nằm), limousine từ khoảng 270.000 đ (Vietnamtourism, 12/2026)</td><td>Khoảng 3–4 giờ 30, khoảng 220 km</td></tr>
<tr><td>Đà Lạt – Mũi Né (xe khách, xe ghép)</td><td>Khoảng 150.000–250.000 đ</td><td>Khoảng 4–5 giờ qua đèo Đại Ninh (quốc lộ 28B)</td></tr>
<tr><td>Sân bay Liên Khương – Đà Lạt</td><td>Xe đặt trước 4 chỗ khoảng 250.000–330.000 đ/xe; xe buýt khoảng 20.000 đ</td><td>Khoảng 28–30 km, ô tô 35–50 phút</td></tr></tbody></table></div>
<ul><li><strong>Trong Đà Lạt:</strong> thuê xe máy là rẻ và tiện nhất; không đi xe máy thì dùng {L("taxi-da-lat","taxi, xe công nghệ")} hoặc {L("xe-buyt-da-lat","xe buýt")} (khoảng 20.000 đ/lượt ra Langbiang, Đức Trọng, chỉ chạy ban ngày).</li>
<li><strong>Bằng lái:</strong> bằng A1 cấp từ 1/1/2025 lái được xe đến 125 cm³. Không có bằng thì đừng thuê xe máy – xem {L("thue-xe-khong-can-bang-lai-da-lat","các cách đi khi không có bằng lái")}.</li>
<li><strong>Cao tốc Liên Khương – Prenn cấm xe máy</strong>; đi đèo ban ngày, nhất là đèo Đại Ninh và đèo Bảo Lộc khi trời mưa. Xem {L("di-deo-doc-da-lat-an-toan","đi đèo dốc an toàn")}.</li>
<li>Các cách lên Đà Lạt khác (máy bay, tự lái): {L("di-da-lat-bang-gi","đi Đà Lạt bằng gì")}.</li></ul>
<h2 id="chi-phi">Giá từng khoản</h2>
<div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Giá tham khảo</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Phòng Đà Lạt (phòng đôi/đêm)</td><td>Bình dân quanh chợ khoảng 250.000–350.000 đ; tầm trung khoảng 900.000–1.400.000 đ</td><td>{L("o-dau-khi-di-da-lat","Ở đâu khi đi Đà Lạt")}</td></tr>
<tr><td>Phòng Bảo Lộc (đêm)</td><td>Khách sạn, homestay bình dân khoảng 250.000–350.000 đ; dorm khoảng 80.000 đ/người</td><td>Mia (9/2023)</td></tr>
<tr><td>Phòng Mũi Né (đêm)</td><td>Homestay dưới khoảng 1 triệu đ; resort 4–5 sao khoảng 1–5 triệu đ</td><td>Mia (1/2026)</td></tr>
<tr><td>Ăn uống ở Đà Lạt</td><td>Mỗi phần khoảng 30.000–60.000 đ; cả chuyến 3 ngày 2 đêm khoảng 1–1,5 triệu đ/người</td><td>Mia (2/2025)</td></tr>
<tr><td>Thuê xe máy Đà Lạt</td><td>Xe số khoảng 80.000–110.000 đ/ngày; xe ga khoảng 100.000–150.000 đ/ngày</td><td>{L("thue-xe-may-da-lat","Thuê xe máy Đà Lạt")}</td></tr>
<tr><td>Vé một số điểm</td><td>Vườn hoa thành phố 100.000 đ; cổng thác Datanla khoảng 80.000 đ; cáp treo Robin khứ hồi 150.000 đ; thác Đambri trọn gói khoảng 250.000 đ; hồ Xuân Hương, hồ Tuyền Lâm, đồi cát bay miễn phí</td><td>{L("dia-diem-du-lich-lam-dong","30 địa điểm du lịch Lâm Đồng")}</td></tr>
<tr><td>Xe jeep đồi cát Mũi Né</td><td>Khoảng 550.000 đ/xe 6 chỗ</td><td>{L("lich-trinh-da-lat-mui-ne-5-ngay","Lịch trình Đà Lạt – Mũi Né")}</td></tr></tbody></table></div>
<p>Món nên thử và giá quán: {L("an-gi-o-da-lat","ăn gì ở Đà Lạt")}, {L("cho-dem-da-lat","chợ đêm Đà Lạt")}.</p>
<h2 id="mau-ngan-sach">Mẫu ngân sách theo số ngày</h2>
<p>Các mẫu dưới đây LaDo cộng từ bảng giá ở trên, tính cho <strong>một người</strong>, đi từ TP.HCM, 2 người ở chung phòng và chung xe máy. Đây là ước tính để bạn dự trù, không phải giá trọn gói.</p>
<h3>Bảo Lộc 2 ngày 1 đêm – khoảng 1,6 triệu đồng</h3>
<div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Tính</th><th>Thành tiền</th></tr></thead><tbody>
<tr><td>Xe khách khứ hồi</td><td>200.000 đ × 2 chiều</td><td>400.000 đ</td></tr>
<tr><td>Phòng 1 đêm</td><td>250.000–350.000 đ, chia 2</td><td>125.000–175.000 đ</td></tr>
<tr><td>Xe máy 2 ngày + xăng</td><td>Khoảng 300.000 đ + 100.000 đ, chia 2 (Mia)</td><td>200.000 đ</td></tr>
<tr><td>Ăn uống 2 ngày</td><td>Quán bình dân (Mia)</td><td>600.000 đ</td></tr>
<tr><td>Vé</td><td>Thác Đambri trọn gói; đồi chè, chùa Linh Quy Pháp Ấn không mất vé</td><td>250.000 đ</td></tr>
<tr><td><strong>Tổng</strong></td><td></td><td><strong>Khoảng 1.575.000–1.625.000 đ</strong></td></tr></tbody></table></div>
<h3>Đà Lạt 3 ngày 2 đêm – khoảng 2–4,5 triệu đồng</h3>
<div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Tiết kiệm</th><th>Thoải mái</th></tr></thead><tbody>
<tr><td>Xe khách khứ hồi</td><td>Giường nằm 200.000 đ × 2 = 400.000 đ</td><td>Limousine 450.000 đ × 2 = 900.000 đ</td></tr>
<tr><td>Phòng 2 đêm (chia 2)</td><td>Bình dân: 250.000–350.000 đ</td><td>Tầm trung: 900.000–1.400.000 đ</td></tr>
<tr><td>Ăn uống</td><td>1.000.000 đ</td><td>1.500.000 đ</td></tr>
<tr><td>Xe máy 3 ngày (chia 2)</td><td>Xe ga 100.000 đ/ngày: 150.000 đ</td><td>Xe ga 150.000 đ/ngày: 225.000 đ</td></tr>
<tr><td>Vé</td><td>Vườn hoa + Datanla; hồ Xuân Hương, Tuyền Lâm, Thiền viện miễn phí: 180.000 đ</td><td>Thêm cáp treo 150.000 đ, máng trượt Datanla khoảng 130.000 đ, Bidoup 40.000 đ: 500.000 đ</td></tr>
<tr><td><strong>Tổng</strong></td><td><strong>Khoảng 2–2,1 triệu đ</strong></td><td><strong>Khoảng 4–4,5 triệu đ</strong></td></tr></tbody></table></div>
<p>Đi máy bay thay xe khách thì cộng thêm tiền vé (Mia ghi khoảng 1 triệu đồng một chiều từ TP.HCM ngày thường) và xe từ sân bay vào thành phố.</p>
<h3>Đà Lạt – Mũi Né 5 ngày 4 đêm – khoảng 3,6–6,9 triệu đồng</h3>
<div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Tiết kiệm</th><th>Thoải mái</th></tr></thead><tbody>
<tr><td>TP.HCM → Đà Lạt</td><td>200.000 đ</td><td>450.000 đ</td></tr>
<tr><td>3 ngày Đà Lạt (phòng 2 đêm, ăn, xe máy, vé – như mẫu trên)</td><td>1.580.000–1.680.000 đ</td><td>3.125.000–3.625.000 đ</td></tr>
<tr><td>Đà Lạt → Mũi Né</td><td>150.000 đ</td><td>250.000 đ</td></tr>
<tr><td>Phòng Mũi Né 2 đêm (chia 2)</td><td>Nếu khoảng 500.000 đ/đêm: 500.000 đ</td><td>Nếu khoảng 1.000.000 đ/đêm: 1.000.000 đ</td></tr>
<tr><td>Ăn uống 2 ngày ở biển</td><td>Ước theo mức ăn ở Đà Lạt: khoảng 670.000 đ</td><td>Khoảng 1.000.000 đ</td></tr>
<tr><td>Xe jeep đồi cát (2 người 1 xe)</td><td>550.000 đ chia 2: 275.000 đ</td><td>275.000 đ</td></tr>
<tr><td>Mũi Né → TP.HCM</td><td>200.000 đ</td><td>270.000 đ</td></tr>
<tr><td><strong>Tổng</strong></td><td><strong>Khoảng 3,6–3,7 triệu đ</strong></td><td><strong>Khoảng 6,4–6,9 triệu đ</strong></td></tr></tbody></table></div>
<p>Giá phòng Mũi Né chưa có mức bình dân cụ thể trong nguồn LaDo đọc được (Mia chỉ ghi homestay dưới khoảng 1 triệu đồng/đêm), nên dòng này là giả định – bạn xem giá thật trên ứng dụng đặt phòng rồi thay vào. Đi nhóm 4–6 người chung xe jeep thì phần này rẻ hơn nhiều.</p>
<h2 id="tiet-kiem">Mẹo tiết kiệm</h2>
<ul><li>Đi giữa tuần, tránh lễ, Tết và cuối tuần mùa hoa: phòng và xe đều rẻ hơn, dễ chọn.</li>
<li>Xe giường nằm chuyến đêm lên Đà Lạt: tiết kiệm một đêm phòng và có trọn ngày đầu để chơi.</li>
<li>Chọn nhiều điểm miễn phí: hồ Xuân Hương, hồ Tuyền Lâm, Thiền viện Trúc Lâm, {L("san-may-da-lat","săn mây")} ở các đồi không thu vé, đồi cát bay Mũi Né.</li>
<li>Gộp điểm gần nhau trong cùng một buổi để đỡ tiền xăng, ví dụ Thiền viện – hồ Tuyền Lâm – Datanla, hoặc thác Đambri – đồi chè Tâm Châu.</li>
<li>Ăn quán địa phương, chợ Đà Lạt; hỏi giá trước khi gọi món ở khu đông khách.</li>
<li>Kiểm tra xe máy, chụp ảnh tình trạng xe khi nhận để khỏi tranh cãi lúc trả.</li></ul>
<h2 id="tour-hay-tu-tuc">Tự túc hay đi tour?</h2>
<p>Tour Đà Lạt 3 ngày 2 đêm đi xe từ TP.HCM có giá khoảng 2,39–3,99 triệu đồng/người tùy khách sạn 2–4 sao (giá LaDo xem trên trang các đơn vị, 12/2026), gần bằng mẫu tự túc ở trên. Đi tour đỡ phải lo xe và chỗ ở; tự túc thì chọn được điểm, giờ đi (săn mây sáng sớm, ở lâu nơi mình thích). Muốn so kỹ: {L("tour-da-lat-3-ngay-2-dem","tour Đà Lạt 3 ngày 2 đêm")}, {L("tour-da-lat-tu-tphcm","tour Đà Lạt từ TP.HCM")}.</p>
<p>Giá trong bài là giá tham khảo, có thể đổi theo mùa và theo ngày. Xem thêm tổng quan các vùng, món ăn, mùa đẹp ở trang <a href="../../index.html">du lịch Lâm Đồng</a>.</p>'''
FAQ=[('Du lịch Lâm Đồng tự túc hết bao nhiêu tiền?','Từ TP.HCM, ở ghép 2 người một phòng, ngày thường: Bảo Lộc 2 ngày 1 đêm khoảng 1,6 triệu đồng/người; Đà Lạt 3 ngày 2 đêm khoảng 2–4,5 triệu đồng; Đà Lạt – Mũi Né 5 ngày 4 đêm khoảng 3,6–6,9 triệu đồng. Lễ, Tết cao hơn.'),
('Đi Đà Lạt tự túc 3 ngày 2 đêm cần bao nhiêu tiền?','Khoảng 2 triệu đồng/người nếu đi xe giường nằm, ở phòng bình dân, thuê xe ga; khoảng 4–4,5 triệu nếu đi limousine và ở khách sạn tầm trung.'),
('Du lịch Lâm Đồng tự túc cần đặt gì trước?','Ngày thường chỉ cần vé xe hoặc vé máy bay. Lễ, Tết nên đặt trước cả phòng và xe máy. Đến sân bay Liên Khương buổi tối thì đặt xe đón trước; đi Phú Quý cuối tuần thì đặt vé tàu sớm.'),
('Đi lại giữa Đà Lạt, Bảo Lộc và Mũi Né thế nào?','TP.HCM – Bảo Lộc – Đà Lạt theo quốc lộ 20; Đà Lạt – Mũi Né theo quốc lộ 28B qua đèo Đại Ninh, khoảng 4–5 giờ, xe khách hoặc xe ghép khoảng 150.000–250.000 đồng/người; Bảo Lộc – Phan Thiết theo quốc lộ 55.'),
('Không có bằng lái xe máy thì du lịch Đà Lạt tự túc thế nào?','Dùng taxi, xe công nghệ, xe buýt ra các điểm ngoại ô (khoảng 20.000 đồng/lượt, chạy ban ngày) hoặc thuê ô tô có tài xế theo ngày. Không nên thuê xe máy khi không có bằng.'),
('Nên du lịch Lâm Đồng tự túc vào mùa nào?','Tháng 12 đến tháng 4 là mùa khô, hợp cả săn mây ở Đà Lạt, Bảo Lộc và tắm biển Mũi Né.')]
READ=[('dia-diem-du-lich-lam-dong','30 địa điểm du lịch Lâm Đồng theo 5 vùng'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm tự túc'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày 4 đêm'),('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?')]
SRC=[('Mia.vn – Lịch trình và chi phí đi Đà Lạt 3 ngày 2 đêm tự túc (2/2025)','https://mia.vn/cam-nang-du-lich/lich-trinh-va-chi-phi-di-da-lat-3-ngay-2-dem-tu-tuc-1736'),
('Mia.vn – Chi phí đi Bảo Lộc 2N1Đ từ TP.HCM (9/2023)','https://mia.vn/cam-nang-du-lich/chi-phi-di-bao-loc-2n1d-tu-tphcm-sieu-tiet-kiem-6315'),
('Mia.vn – Kinh nghiệm du lịch Mũi Né (1/2026)','https://mia.vn/cam-nang-du-lich/bo-tui-kinh-nghiem-du-lich-mui-ne-tu-a-den-z-7395'),
('Vietnamtourism – Xe TP.HCM đi Mũi Né (cập nhật 12/2026)','https://www.vietnamtourism.com/vi/transport/ho-chi-minh-city-mui-ne'),
('VinWonders – Kinh nghiệm du lịch Phan Thiết tự túc (12/2025)','https://vinwonders.com/vi/bai-viet-du-lich/du-lich-phan-thiet-tu-tuc/')]
if __name__=='__main__':
    build(SLUG,DATE,TITLE,H1,DESC,LEDE,TOC,B,FAQ,READ,SRC,{"@type":"AdministrativeArea","name":"Lâm Đồng"})
    publish(SLUG,DATE,H1,'Chi phí du lịch Lâm Đồng tự túc theo số ngày: mẫu ngân sách Bảo Lộc, Đà Lạt, Mũi Né; giá xe, phòng, ăn uống có nguồn và việc cần đặt trước.',
      link_from=['dia-diem-du-lich-lam-dong','lich-trinh-da-lat-3-ngay-2-dem','lich-trinh-da-lat-mui-ne-5-ngay','bao-loc-co-gi-choi','o-dau-khi-di-da-lat','tour-da-lat-3-ngay-2-dem'],
      plan_old='- [ ] du lịch Lâm Đồng tự túc – chi phí theo số ngày, đặt gì trước, đi lại, mẫu ngân sách (giá phải có nguồn)',
      plan_new='- [x] du lịch Lâm Đồng tự túc – /blog/du-lich-lam-dong-tu-tuc/ (25/12/2026; 3 mẫu ngân sách; giá phòng Mũi Né bình dân chưa có nguồn cụ thể → ghi là giả định)')
    print('broken:',check_links())
