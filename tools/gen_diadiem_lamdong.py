# Bài trụ cụm "DU LỊCH LÂM ĐỒNG" – từ khóa: địa điểm du lịch Lâm Đồng. Trang chủ giữ từ khóa chính "du lịch Lâm Đồng".
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG='dia-diem-du-lich-lam-dong'; DATE='2026-12-24'
H1='30 địa điểm du lịch Lâm Đồng theo 5 vùng: Đà Lạt, Bảo Lộc, Mũi Né, Phú Quý, Đắk Nông'
TITLE='30 địa điểm du lịch Lâm Đồng 2026–2027: vé, đường đi'
DESC='30 địa điểm du lịch Lâm Đồng sau sáp nhập, chia theo 5 vùng: Đà Lạt, Bảo Lộc, Mũi Né, Phú Quý, Đắk Nông. Giá vé tham khảo, cách đi, mùa đẹp, gợi ý lịch trình.'
def L(s,n): return f'<a href="../{s}/index.html">{n}</a>'
LEDE=('<strong>Địa điểm du lịch Lâm Đồng</strong> nay không chỉ có Đà Lạt: từ 1/7/2025, Lâm Đồng, Bình Thuận và Đắk Nông hợp nhất, nên trong cùng một tỉnh có cả đồi thông, đồi chè, đồi cát, biển, đảo và núi lửa. '
 'Bài này chọn 30 nơi đáng đi, xếp theo 5 vùng để bạn ghép điểm gần nhau, kèm giá vé tham khảo và link tới bài chi tiết.')
TOC=[('chon-vung','Nên chọn vùng nào?'),('da-lat','Đà Lạt và vùng lân cận (13 điểm)'),('bao-loc','Bảo Lộc – Di Linh – Đạ Huoai (6 điểm)'),('bien','Phan Thiết – Mũi Né và biển (8 điểm)'),('phu-quy','Đảo Phú Quý (1 điểm)'),('dak-nong','Đắk Nông (2 điểm)'),('lich-trinh','Ghép điểm theo số ngày'),('mua','Đi mùa nào đẹp?'),('di-lai','Đi lại giữa các vùng'),('hoi-dap','Hỏi đáp')]
n=0
def P(name,slug,txt,ve):
    global n; n+=1
    return f'<h3>{n}. {name}</h3><p>{txt}</p><p><strong>Vé tham khảo:</strong> {ve} → {L(slug,"Xem chi tiết")}</p>'
B=f'''<h2 id="chon-vung">Nên chọn vùng nào?</h2>
<p>Lâm Đồng rộng khoảng 24.233 km², là tỉnh lớn nhất nước, nên đừng cố đi hết trong một chuyến. Chọn một vùng làm gốc, thừa ngày thì nối thêm vùng kế bên.</p>
<div class="tblwrap"><table><thead><tr><th>Vùng</th><th>Hợp với ai</th><th>Nên dành</th><th>Điểm không nên bỏ</th></tr></thead><tbody>
<tr><td><a href="#da-lat">Đà Lạt</a></td><td>Lần đầu đến, thích trời lạnh, hoa, săn mây</td><td>3 ngày</td><td>Hồ Tuyền Lâm, Langbiang, Cầu Đất</td></tr>
<tr><td><a href="#bao-loc">Bảo Lộc – Di Linh</a></td><td>Đi xe từ TP.HCM, thích thác và đồi chè, ít đông</td><td>1–2 ngày</td><td>Thác Đambri, đồi chè Tâm Châu</td></tr>
<tr><td><a href="#bien">Phan Thiết – Mũi Né</a></td><td>Gia đình, thích biển, đồi cát, hải sản</td><td>2–3 ngày</td><td>Bàu Trắng, Suối Tiên, Kê Gà</td></tr>
<tr><td><a href="#phu-quy">Đảo Phú Quý</a></td><td>Thích đảo, lặn ngắm san hô, chịu được đi tàu</td><td>3 ngày</td><td>Vịnh Triều Dương, Gành Hang, Dốc Phượt</td></tr>
<tr><td><a href="#dak-nong">Đắk Nông</a></td><td>Đã đi Đà Lạt nhiều lần, thích hồ và rừng</td><td>2 ngày</td><td>Hồ Tà Đùng</td></tr></tbody></table></div>
<h2 id="da-lat">Đà Lạt và vùng lân cận</h2><p>Phần lớn điểm nằm trong bán kính 25 km quanh hồ Xuân Hương, đi xe máy hay taxi đều tiện.</p>'''
B+=P('Hồ Xuân Hương','ho-xuan-huong-da-lat','Hồ rộng khoảng 25 ha ngay trung tâm. Đi bộ hoặc đạp xe một vòng lúc sáng sớm, khi mặt nước còn sương, rồi ghé quảng trường Lâm Viên bên bờ hồ.','miễn phí, mở cả ngày.')
B+=P('Vườn hoa thành phố Đà Lạt','vuon-hoa-thanh-pho-da-lat','Gần 12 ha ở bờ bắc hồ Xuân Hương, hơn 100 loài hoa thay theo mùa. Đường bằng, hợp người lớn tuổi và trẻ nhỏ.','100.000 đ người lớn, 50.000 đ trẻ em.')
B+=P('Ga Đà Lạt','ga-da-lat','Nhà ga khánh thành năm 1938 với ba mái chóp nhọn. Tàu du lịch chạy khoảng 7 km tới Trại Mát, dừng để khách ghé chùa Linh Phước rồi quay về.','tàu khứ hồi khoảng 98.000–191.000 đ tùy hạng ghế.')
B+=P('Dinh Bảo Đại (Dinh III)','dinh-bao-dai-da-lat','Dinh nghỉ mát của vua Bảo Đại giữa rừng thông, còn giữ nhiều đồ dùng cũ. Dinh I cũng đã mở cửa lại từ tháng 6/2026.','khoảng 30.000 đ (nguồn 2025).')
B+=P('Hồ Tuyền Lâm','ho-tuyen-lam-da-lat','Hồ lớn nhất quanh Đà Lạt, khoảng 350 ha giữa đồi thông, cách trung tâm 7 km. Đẹp nhất lúc bình minh, có thuyền và kayak.','vào hồ miễn phí, thuyền tính riêng.')
B+=P('Cáp treo và Thiền viện Trúc Lâm','cap-treo-da-lat-thien-vien-truc-lam','Cáp treo dài khoảng 2,3 km từ đồi Robin sang thiền viện, nhìn xuống rừng thông. Từ thiền viện đi bộ 15–20 phút là tới hồ Tuyền Lâm.','cáp khứ hồi 150.000 đ, thiền viện miễn phí.')
B+=P('Thác Datanla','thac-datanla-da-lat','Thác có khu du lịch gần trung tâm nhất, khoảng 5 km. Máng trượt xuyên rừng là lý do nhiều người ghé.','cổng khoảng 80.000 đ, máng trượt khứ hồi khoảng 130.000 đ.')
B+=P('Núi Langbiang','nui-langbiang-da-lat','Khối núi cao khoảng 2.167 m, cách trung tâm 12 km. Lên đỉnh Radar bằng xe jeep hoặc đi bộ để nhìn toàn cảnh Đà Lạt.','có vé cổng, xe jeep tính riêng; xem bảng giá trong bài.')
B+=P('Đồi chè Cầu Đất','doi-che-cau-dat','Đồi chè ở độ cao khoảng 1.650 m, cách trung tâm 23–25 km, là điểm săn mây quen thuộc. Nên có mặt trước bình minh.','miễn phí theo các nguồn gần đây; gửi xe, tour trà tính riêng.')
B+=P('Làng Cù Lần','lang-cu-lan-da-lat','Thung lũng nhỏ có suối, hồ và nhà sàn gỗ giữa rừng thông, cách trung tâm 20–25 km. Hợp nhóm bạn muốn đi jeep, đốt lửa trại.','khoảng 100.000 đ.')
B+=P('Vườn quốc gia Bidoup – Núi Bà','vuon-quoc-gia-bidoup-nui-ba','Rừng nguyên sinh, vùng lõi khu dự trữ sinh quyển thế giới Langbiang. Trung tâm du khách cách Đà Lạt khoảng 36 km; đi rừng nên đặt tour có hướng dẫn.','40.000 đ người lớn, 20.000 đ học sinh, sinh viên.')
B+=P('Samten Hills Dalat','samten-hills-da-lat','Quần thể Phật giáo Kim Cương thừa ở xã Đơn Dương, có đại bảo tháp Kinh Luân cao hơn 37 m. Cách sân bay Liên Khương khoảng 15 km, tiện ghép ngày đến hoặc ngày về.','khoảng 250.000 đ người lớn.')
B+=P('Thác Pongour','thac-pongour','Thác rộng nhất quanh Đà Lạt: nước đổ gần 40 m qua 7 tầng đá, trải hơn 100 m. Cách Đà Lạt 45–50 km, thuộc xã Tân Hội.','khoảng 20.000 đ người lớn.')
B+=f'<p>Muốn thêm gợi ý trong phố: {L("da-lat-co-gi-choi","Đà Lạt có gì chơi")} và {L("thac-da-lat","các thác ở Đà Lạt")}.</p>'
B+='<h2 id="bao-loc">Bảo Lộc – Di Linh – Đạ Huoai</h2><p>Các điểm này nằm dọc hoặc gần quốc lộ 20, đường TP.HCM – Đà Lạt. Tách riêng 1–2 ngày hoặc ghé trên đường đều được.</p>'
B+=P('Thác Đambri','thac-dambri-bao-loc','Thác cao hơn 60 m giữa rừng, cách trung tâm Bảo Lộc 18 km. Có thang máy kính xuống chân thác nên người lớn tuổi vẫn đi được.','trọn gói khoảng 250.000 đ người lớn.')
B+=P('Đồi chè Tâm Châu','doi-che-tam-chau-bao-loc','Triền chè xanh nằm trên đường đi thác Đambri, nên ghép chung một buổi. Đẹp nhất sáng sớm mùa khô.','đồi chè miễn phí theo nguồn 2024–2025; dịch vụ ở Tâm Châu Farm tính riêng.')
B+=P('Núi Đại Bình','nui-dai-binh-bao-loc','Đứng trên núi thấy Bảo Lộc giữa đồi chè; sáng mùa khô mây phủ thung lũng. Cách trung tâm 11–12 km, nên đi cùng người biết đường.','không có cổng vé.')
B+=P('Cổng trời Linh Quy Pháp Ấn','chua-linh-quy-phap-an-bao-loc','Ngôi chùa trên đồi 45, xã Bảo Lâm 3, cách trung tâm Bảo Lộc khoảng 20–25 km, với chiếc cổng gỗ nhìn ra thung lũng mây. Đến khoảng 5–6 giờ sáng mùa khô để săn mây; đây là nơi tu tập, nên mặc kín đáo và nói nhỏ.','không bán vé, tùy tâm công đức.')
B+=P('Thác Bobla','thac-bobla-di-linh','Thác lớn của Di Linh, sát quốc lộ 20, cách Đà Lạt 75–80 km. Dễ ghé khi đi xe từ TP.HCM lên.','khoảng 220.000 đ người lớn, đã gồm xe điện.')
B+=P('Khu du lịch rừng Madagui','khu-du-lich-rung-madagui','Khu rừng khoảng 1.200 ha có suối, hang động và trò chơi ngoài trời. Nằm gần giữa đường TP.HCM – Đà Lạt, tại Km 152 quốc lộ 20.','cổng 30.000 đ ngày thường, 50.000 đ ngày lễ; trò chơi tính riêng.')
B+='<h2 id="bien">Phan Thiết – Mũi Né và vùng biển</h2><p>Vùng này trước 1/7/2025 thuộc tỉnh Bình Thuận. Trời nắng, ít mưa hơn cao nguyên.</p>'
B+=P('Đồi cát trắng Bàu Trắng','bau-trang-doi-cat-trang','Đồi cát trắng bên hai hồ nước ngọt ở xã Hòa Thắng, cách Phan Thiết khoảng 48 km. Đi lúc bình minh cho mát và dễ chụp ảnh.','vé mở cổng vài chục nghìn đồng, các nguồn ghi lệch nhau; xe địa hình tính riêng.')
B+=P('Đồi cát bay Mũi Né','doi-cat-bay-mui-ne','Đồi cát vàng cam sát đường ven biển, gió làm mặt cát đổi hình liên tục. Đi 5:30–7:30 hoặc 16:00–18:00, tránh giữa trưa.','miễn phí; thuê ván trượt, gửi xe tính riêng.')
B+=P('Suối Tiên','suoi-tien-mui-ne','Dòng suối nông màu đỏ cam chảy dưới vách cát nhiều lớp màu. Nước tới mắt cá chân, trẻ em rất thích.','nguồn ghi lệch nhau: miễn phí hoặc khoảng 15.000 đ.')
B+=P('Hải đăng Kê Gà','hai-dang-ke-ga','Tháp đá hoa cương xây từ năm 1897 trên đảo nhỏ cách bờ hơn 200 m, phía nam Phan Thiết khoảng 30 km. Chỉ đi ca nô của hộ có đăng ký, mặc áo phao, không ra đảo khi biển động.','ca nô hai chiều khoảng 50.000 đ, chưa có giá chính thức.')
B+=P('Núi Tà Cú','nui-ta-cu-phan-thiet','Núi cao 649 m cạnh quốc lộ 1A, lên bằng cáp treo hoặc đi bộ khoảng 3 km xuyên rừng. Trên núi có chùa cổ và tượng Phật nằm.','trọn gói cáp treo khứ hồi khoảng 250.000 đ.')
B+=P('Bãi đá bảy màu Cổ Thạch','bai-da-bay-mau-co-thach','Hàng vạn viên cuội nhẵn nhiều màu dọc bờ biển, cách Phan Thiết khoảng 100 km về phía bắc. Ngắm và chụp ảnh thôi, đừng nhặt đá mang về.','chưa thấy nguồn nào ghi vé vào bãi.')
B+=P('Cù Lao Câu (Hòn Cau)','cu-lao-cau-hon-cau','Đảo nhỏ không có dân ở, trong khu bảo tồn biển, cách bờ khoảng 10 km. Hỏi tình hình tàu và thời tiết trước khi đi.','tàu, ghe khoảng 250.000 đ khứ hồi.')
B+=P('Hồ Đa Mi – Hàm Thuận','ho-da-mi','Hồ thủy điện có nhiều đảo nhỏ phủ vườn cây ăn trái, thuộc xã La Dạ. Nằm giữa Bảo Lộc và Phan Thiết trên quốc lộ 55, hợp làm điểm nghỉ khi nối núi với biển.','ngắm hồ không mất vé; thuyền, chỗ nghỉ tính riêng.')
B+=f'<p>Lịch chơi, chỗ ăn ở khu biển: {L("mui-ne-co-gi-choi","Mũi Né có gì chơi")}.</p>'
B+='<h2 id="phu-quy">Đảo Phú Quý</h2>'
B+=P('Đảo Phú Quý','dao-phu-quy','Đặc khu đảo cách Phan Thiết khoảng 56 hải lý, đi tàu cao tốc 2,5–3,5 giờ. Đảo hơn 18 km², thuê xe máy 2–3 ngày là đi hết: vịnh Triều Dương, Gành Hang, Dốc Phượt, Hòn Tranh. Tàu có thể hoãn khi biển động, nên chừa một ngày dự phòng.','xem giá tàu và giờ chạy trong bài.')
B+='<h2 id="dak-nong">Đắk Nông</h2><p>Vùng này có Công viên địa chất toàn cầu UNESCO Đắk Nông, nổi tiếng với hang động núi lửa.</p>'
B+=P('Hồ Tà Đùng','ho-ta-dung','Hồ giữa núi rừng với hơn 36 đảo lớn nhỏ, hay được gọi là “vịnh Hạ Long của Tây Nguyên”. Cách Gia Nghĩa khoảng 45 km theo quốc lộ 28; ngắm từ trên cao đẹp nhất.','tùy điểm ngắm và dịch vụ thuyền.')
B+=P('Thác Đắk G’Lun','thac-dak-glun','Thác rừng ở xã Tuy Đức, cách Gia Nghĩa khoảng 55 km. Vắng và nguyên sơ, hợp người thích rừng hơn thích check-in.','các nguồn ghi lệch nhau; gọi khu du lịch trước khi đi.')
assert n==30
B+=f'''<h2 id="lich-trinh">Ghép điểm theo số ngày</h2><div class="tblwrap"><table><thead><tr><th>Thời gian</th><th>Nên đi</th></tr></thead><tbody>
<tr><td>2 ngày cuối tuần từ TP.HCM</td><td>Bảo Lộc: thác Đambri, đồi chè Tâm Châu, săn mây sáng hôm sau; hoặc Phan Thiết – Mũi Né</td></tr>
<tr><td>3 ngày 2 đêm</td><td>Trọn trong Đà Lạt: {L("lich-trinh-da-lat-3-ngay-2-dem","lịch trình từng buổi")}</td></tr>
<tr><td>4 ngày</td><td>1 ngày Bảo Lộc – Di Linh trên đường lên, 3 ngày Đà Lạt</td></tr>
<tr><td>5 ngày 4 đêm</td><td>3 ngày Đà Lạt, 2 ngày biển: {L("lich-trinh-da-lat-mui-ne-5-ngay","lịch trình Đà Lạt – Mũi Né")}</td></tr>
<tr><td>6–7 ngày</td><td>Phan Thiết – Mũi Né và đảo Phú Quý, hoặc Đà Lạt nối Tà Đùng</td></tr></tbody></table></div>
<h2 id="mua">Đi mùa nào đẹp?</h2><ul><li><strong>Tháng 12–4 (mùa khô):</strong> dễ đi nhất vì cả núi lẫn biển đều ít mưa. Cuối tháng 1 – tháng 2 có mai anh đào ở Đà Lạt.</li><li><strong>Tháng 5–11 (mùa mưa trên cao nguyên):</strong> thường mưa chiều. Thác nhiều nước và đẹp, nhưng đường trơn; không xuống sát thác khi nước lớn.</li><li><strong>Tết và lễ:</strong> đông, giá phòng tăng. Xem {L("da-lat-tet-2027","Đà Lạt Tết 2027")} trước khi đặt.</li></ul><p>Chi tiết từng tháng: {L("da-lat-thang-nao-dep-nhat","Đà Lạt tháng nào đẹp nhất")}.</p>
<h2 id="di-lai">Đi lại giữa các vùng</h2><ul><li><strong>TP.HCM – Bảo Lộc – Đà Lạt:</strong> quốc lộ 20. TP.HCM tới Bảo Lộc khoảng 180–190 km, thêm khoảng 110 km nữa tới Đà Lạt. Xem {L("di-da-lat-bang-gi","đi Đà Lạt bằng gì")}.</li><li><strong>Máy bay:</strong> sân bay Liên Khương đã khai thác lại từ 19/8/2026, cách trung tâm Đà Lạt khoảng 30 km. Xem {L("san-bay-lien-khuong-ve-da-lat","xe từ sân bay về Đà Lạt")}.</li><li><strong>Đà Lạt – Mũi Né:</strong> quốc lộ 28B qua đèo Đại Ninh, khoảng 4–5 giờ. Nên đi ban ngày.</li><li><strong>Bảo Lộc – Phan Thiết:</strong> quốc lộ 55, ngang vùng hồ Hàm Thuận – Đa Mi.</li><li><strong>Phú Quý:</strong> tàu cao tốc từ cảng Phan Thiết.</li></ul>
<p>Giá trong bài là giá tham khảo, có thể đổi vào lễ, Tết. Nguồn của từng mức giá nằm ở cuối bài chi tiết của mỗi điểm. Dự trù tiền xe, phòng, ăn uống theo số ngày: xem <a href="../du-lich-lam-dong-tu-tuc/index.html">du lịch Lâm Đồng tự túc</a>. Xem tổng quan cả tỉnh ở trang <a href="../../index.html">du lịch Lâm Đồng</a>.</p>'''
FAQ=[('Du lịch Lâm Đồng nên đi đâu lần đầu?','Lần đầu nên chọn Đà Lạt 3 ngày: hồ Xuân Hương, hồ Tuyền Lâm, Langbiang, Cầu Đất và thác Datanla. Có 5 ngày thì nối thêm 2 ngày ở Mũi Né.'),
('Lâm Đồng sau sáp nhập gồm những vùng du lịch nào?','Từ 1/7/2025, Lâm Đồng gồm tỉnh Lâm Đồng, Bình Thuận và Đắk Nông cũ. Có thể chia thành 5 vùng: Đà Lạt, Bảo Lộc – Di Linh, Phan Thiết – Mũi Né, đảo Phú Quý và Đắk Nông.'),
('Lâm Đồng có biển không?','Có. Sau khi hợp nhất với Bình Thuận, Lâm Đồng có biển Phan Thiết, Mũi Né, Kê Gà, Cổ Thạch và đặc khu đảo Phú Quý.'),
('Địa điểm du lịch Lâm Đồng nào miễn phí?','Hồ Xuân Hương, hồ Tuyền Lâm, Thiền viện Trúc Lâm và đồi cát bay Mũi Né không thu vé vào cửa. Gửi xe, thuyền, cáp treo và dịch vụ tính riêng.'),
('Du lịch Lâm Đồng mùa nào đẹp nhất?','Tháng 12 đến tháng 4 là mùa khô, hợp cả săn mây ở Đà Lạt lẫn tắm biển Mũi Né.'),
('Từ Đà Lạt đi Mũi Né mất bao lâu?','Khoảng 4–5 giờ theo quốc lộ 28B qua đèo Đại Ninh. Đường nhiều cua dốc, nên đi ban ngày.')]
READ=[('da-lat-co-gi-choi','Đà Lạt có gì chơi'),('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('dao-phu-quy','Du lịch đảo Phú Quý'),('ho-ta-dung','Hồ Tà Đùng'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày')]
SRC=[('Tỉnh Lâm Đồng – Giới thiệu chung (diện tích)','https://daihoiso.lamdong.gov.vn/'),
('Thư viện Pháp luật – Đặc khu Phú Quý, Nghị quyết 1671/NQ-UBTVQH15','https://thuvienphapluat.vn/hoi-dap-phap-luat/dac-khu-phu-quy-thuoc-tinh-nao-sau-sap-nhap-138091660.html'),
('VTC News – Sân bay Liên Khương khai thác trở lại 19/8/2026','https://vtcnews.vn/dien-mao-moi-san-bay-lien-khuong-sau-5-thang-nang-cap-ar1035134.html')]
if __name__=='__main__':
    build(SLUG,DATE,TITLE,H1,DESC,LEDE,TOC,B,FAQ,READ,SRC,{"@type":"AdministrativeArea","name":"Lâm Đồng"})
    publish(SLUG,DATE,H1,'30 điểm đáng đi ở Lâm Đồng sau sáp nhập, xếp theo 5 vùng: giá vé tham khảo, cách đi, mùa đẹp và cách ghép điểm theo số ngày.',
      link_from=['da-lat-co-gi-choi','bao-loc-co-gi-choi','mui-ne-co-gi-choi','dao-phu-quy','ho-ta-dung','lich-trinh-da-lat-mui-ne-5-ngay','gia-nghia-thuoc-tinh-nao','phan-thiet-thuoc-tinh-nao','mui-ne-thuoc-tinh-nao','bao-loc-thuoc-tinh-nao'])
    print('broken:',check_links())
