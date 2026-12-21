import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'deo-prenn-da-lat'; DATE = '2026-12-21'
H1 = 'Đèo Prenn Đà Lạt – ngắm gì dọc đèo: rừng thông, thác, hoa và tranh 3D mùa Festival 2026, tình trạng đường và lưu ý'
TITLE = 'Đèo Prenn Đà Lạt: ngắm gì, hoa, tranh 3D, tình trạng đường | LaDo'
DESC = ('Đèo Prenn là cửa ngõ phía nam Đà Lạt trên quốc lộ 20, phường Xuân Hương: đoạn đèo khoảng 7,4 km, 4 làn xe, rừng thông hai bên, '
        'thác Datanla, thác Prenn, đồi Robin, lối vào hồ Tuyền Lâm; hoa và tranh 3D mùa Festival Hoa 2026, tình trạng sạt lở, cấm xe tải và lưu ý an toàn.')
LEDE = ('<strong>Đèo Prenn</strong> là con đèo cửa ngõ phía nam của Đà Lạt trên <strong>quốc lộ 20</strong>, thuộc <strong>phường Xuân Hương – Đà Lạt</strong> '
        '(trước 7/2025 là Phường 3, TP Đà Lạt). Ai đi từ sân bay Liên Khương, từ TP.HCM hay Bảo Lộc lên bằng đường cao tốc Liên Khương – Prenn đều qua đây. '
        'Đèo không bán vé: bạn đi qua giữa rừng thông, và dọc đường là cả một cụm điểm tham quan – <a href="../thac-prenn-da-lat/index.html">thác Prenn</a> ở chân đèo, '
        '<a href="../thac-datanla-da-lat/index.html">thác Datanla</a> giữa đèo, lối rẽ vào <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> và '
        '<a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">đồi Robin – cáp treo</a> ở đầu đèo. Cuối năm 2026, đèo còn được trồng thêm hoa và vẽ tranh 3D đón Festival Hoa Đà Lạt. '
        'Bài này tóm lại đèo có gì để ngắm, đi thế nào cho an toàn và tình trạng đường mới nhất.')
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Đèo Prenn Lâm Đồng')
TOC = [('t1','Tóm tắt nhanh'),('t2','Dọc đèo Prenn có gì?'),('t3','Hoa và tranh 3D mùa Festival 2026'),('t4','Tình trạng đường (cập nhật 12/2026)'),
       ('t5','Đường đi, đèo Prenn và đèo Mimosa'),('t6','Giờ đẹp, mùa đẹp'),('t7','Lưu ý an toàn'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Quốc lộ 20, phường Xuân Hương – Đà Lạt, Lâm Đồng; chân đèo nối cuối cao tốc Liên Khương – Prenn, đầu đèo nối đường 3 Tháng 4 vào trung tâm</td></tr>
<tr><td>Chiều dài</td><td>Đoạn đèo được nâng cấp dài khoảng 7,4 km, mở rộng thành 4 làn xe (VietNamNet, 11/2025)</td></tr>
<tr><td>Giá vé</td><td>Không có – đường công cộng. Các điểm dọc đèo (thác Datanla, thác Prenn, cáp treo) thu vé riêng</td></tr>
<tr><td>Giờ</td><td>Đường thông xe cả ngày, nhưng nên tránh đi ban đêm, lúc mưa lớn hoặc sương mù dày</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Đầu đèo (đồi Robin) cách hồ Xuân Hương khoảng 3 km; thác Datanla khoảng 5 km; chân đèo (thác Prenn) khoảng 10–12 km</td></tr>
<tr><td>Nên dành</td><td>Chạy qua đèo khoảng 15–20 phút; nửa ngày nếu ghé thác và cáp treo</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – 4; tháng 11 – 12 có dã quỳ hai bên cao tốc trước chân đèo và hoa trang trí mùa Festival</td></tr>
<tr><td>Phương tiện</td><td>Ô tô con, xe khách, xe máy; <strong>ô tô tải bị cấm</strong> từ khi mở lại đèo sau sạt lở 11/2025 (xem mục tình trạng đường)</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp đèo Prenn <strong>3/5 về thiên nhiên</strong>: rừng thông hai bên và các thác dọc đường rất đẹp, nhưng đây là quốc lộ 4 làn đông xe, không phải một khu rừng yên tĩnh để dạo bộ. Hãy coi đèo là “đường dẫn” tới các điểm, và dừng chân ở bãi xe của các điểm đó.</p>
<h2 id="t2">Dọc đèo Prenn có gì?</h2><ul>
<li><strong>Rừng thông hai bên đường:</strong> đoạn đèo đi giữa rừng thông, sáng sớm hay có sương. Đây là cảnh đầu tiên khách thấy khi lên Đà Lạt từ sân bay.</li>
<li><strong>Thác Prenn (chân đèo):</strong> thác cửa ngõ, nay nằm trong khu du lịch có đền Âu Lạc, gói tham quan khoảng 220.000 đ (tham khảo). Xem <a href="../thac-prenn-da-lat/index.html">thác Prenn Đà Lạt</a>.</li>
<li><strong>Thác Datanla (giữa đèo):</strong> thác gần trung tâm nhất, nổi tiếng với máng trượt xuyên rừng. Xem <a href="../thac-datanla-da-lat/index.html">thác Datanla Đà Lạt</a>.</li>
<li><strong>Lối rẽ vào hồ Tuyền Lâm và Thiền viện Trúc Lâm:</strong> gần thác Datanla có đường rẽ vào khu du lịch quốc gia hồ Tuyền Lâm. Xem <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>Đồi Robin – ga cáp treo (đầu đèo):</strong> ngắm toàn cảnh đèo và rừng thông từ trên cao, đi cáp treo xuống Thiền viện Trúc Lâm. Xem <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo Đà Lạt</a>.</li>
</ul>
<h2 id="t3">Hoa và tranh 3D mùa Festival 2026</h2>
<p>Để đón Festival Hoa Đà Lạt lần thứ XI (cuối năm 2026), phường Xuân Hương trang trí lại tuyến đèo. Theo Báo Văn hóa (13/11/2026) và SGGP (16/11/2026):</p><ul>
<li><strong>100 cây mai anh đào trưởng thành</strong> đã được trồng dọc đèo; mai anh đào ở Đà Lạt thường nở khoảng cuối tháng 12 đến tháng 2, tùy thời tiết – xem <a href="../mai-anh-dao-da-lat/index.html">mai anh đào Đà Lạt</a>.</li>
<li><strong>Khoảng 23.000 chậu, cây hoa các loại</strong> trồng hai bên đường, quanh cầu Prenn và các hạng mục dọc đèo.</li>
<li><strong>Cầu Datanla:</strong> hai bên thành cầu dài khoảng 130 m treo khoảng 200 chậu hoa phong lữ thảo.</li>
<li><strong>Tranh tường 3D:</strong> vẽ trên một bờ taluy (vách đất phía núi) của đèo, cao khoảng 5 m, dài hơn 100–120 m, tái hiện cảnh đẹp, công trình kiến trúc và văn hóa của Lâm Đồng sau sáp nhập – từ vùng phía tây, Đà Lạt đến vùng biển phía đông, trong đó có cảnh hồ Xuân Hương.</li>
</ul>
<p>SGGP cho biết các hạng mục này sẽ được chăm sóc lâu dài sau festival. Tranh nằm sát đường xe chạy, nên <strong>đừng dừng xe hay đứng giữa đường để chụp</strong> – ngắm từ ghế phụ khi xe chạy chậm, hoặc chỉ dừng ở chỗ có lề rộng, không phải khúc cua.</p>
<h2 id="t4">Tình trạng đường (cập nhật 12/2026)</h2><ul>
<li><strong>Đèo đang thông xe.</strong> Đèo Prenn đã được nâng cấp lên 4 làn; sau trận sạt lở nghiêm trọng ngày 17/11/2025, đèo mở lại chiều 25/11/2025 nhưng <strong>vẫn cấm xe tải</strong> (VietNamNet). Tháng 1/2026 có đợt cấm lưu thông đoạn từ chân đèo đến thác Datanla (9–15/1) để sửa chữa (Tuổi Trẻ).</li>
<li><strong>Mùa mưa 2026 sạt lở nhiều lần:</strong> từ tháng 6/2026 đèo sạt lở nhiều lần (Thanh Niên ghi 8 lần). Ngày 22/9/2026 tỉnh Lâm Đồng công bố tình huống khẩn cấp về thiên tai tại mái taluy từ Km224+900 đến Km225+250 (Báo Lâm Đồng) và bố trí gần 16 tỷ đồng để gia cố (VOV). Một trang du lịch cập nhật 12/2026 ghi đèo vẫn thông xe hai chiều trong lúc thi công.</li>
<li><strong>Trước khi đi:</strong> xem tin của Sở Xây dựng Lâm Đồng hoặc báo địa phương, nhất là sau mưa lớn – khi có sạt lở đột xuất, đèo có thể bị cấm trong ngày. Lúc đó đi đường tránh (mục dưới).</li>
</ul>
<h2 id="t5">Đường đi, đèo Prenn và đèo Mimosa</h2><ul>
<li><strong>Từ trung tâm Đà Lạt:</strong> đi về phía nam theo đường 3 Tháng 4 (qua khu đồi Robin) là vào đầu đèo; xuống hết đèo là nối vào cao tốc Liên Khương – Prenn đi sân bay, Đức Trọng, Bảo Lộc.</li>
<li><strong>Từ sân bay Liên Khương:</strong> theo cao tốc Liên Khương – Prenn rồi lên đèo – xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">từ sân bay Liên Khương về Đà Lạt</a>.</li>
<li><strong>Đèo Mimosa:</strong> tuyến song song, dài khoảng 11 km, cho mọi loại xe kể cả xe tải – là đường tránh chính khi Prenn đóng. Ngoài ra có đường Sacom – Tuyền Lâm (rẽ từ cao tốc vào hồ Tuyền Lâm, cấm xe tải) và đèo Tà Nung (ĐT725, dốc, sương mù chiều tối) – xem <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</li>
<li><strong>Không tự lái:</strong> taxi, xe công nghệ hoặc thuê xe có tài xế – xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a> và <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>.</li>
</ul>
<h2 id="t6">Giờ đẹp, mùa đẹp</h2><ul>
<li><strong>Sáng sớm (khoảng 7:00 – 9:00):</strong> rừng thông còn sương, nắng xiên đẹp; đường vắng hơn chiều tối cuối tuần.</li>
<li><strong>Tháng 11 – 12:</strong> dã quỳ vàng hai bên cao tốc Liên Khương – Prenn trước chân đèo; năm 2026 có thêm hoa và tranh 3D mùa Festival.</li>
<li><strong>Khoảng cuối tháng 12 – tháng 2:</strong> mai anh đào nở (tùy năm), trời khô, đường đẹp nhất.</li>
<li><strong>Mùa mưa (khoảng cuối tháng 4 – đầu tháng 11):</strong> chiều hay mưa, có nguy cơ sạt lở – đi buổi sáng, tránh lúc mưa to.</li>
</ul>
<h2 id="t7">Lưu ý an toàn</h2><ul>
<li><strong>Không đi ban đêm, lúc mưa lớn hay sương mù dày</strong> nếu không bắt buộc – đây cũng là khuyến cáo của Sở Xây dựng Lâm Đồng (theo trang du lịch cập nhật 12/2026).</li>
<li><strong>Xuống đèo bằng số thấp</strong>, phanh nhẹ từng nhịp, không bóp phanh liên tục – xem <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc Đà Lạt an toàn</a>.</li>
<li><strong>Xe máy đi làn sát lề</strong>, không vượt ẩu, không chạy sát xe khách lớn.</li>
<li><strong>Không dừng đỗ ở khúc cua, điểm mù hay đoạn đang thi công taluy</strong>; muốn chụp ảnh thì vào bãi xe của thác Datanla, thác Prenn hoặc đồi Robin.</li>
<li>Cuối tuần, ngày lễ và mùa Festival đèo hay ùn xe sáng và chiều tối – tính thêm thời gian nếu đi sân bay.</li>
</ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Thác Datanla</strong> – ngay trên đèo, cách trung tâm khoảng 5 km. Xem <a href="../thac-datanla-da-lat/index.html">thác Datanla</a>.</li>
<li><strong>Thác Prenn</strong> – ở chân đèo, cách trung tâm khoảng 10–12 km. Xem <a href="../thac-prenn-da-lat/index.html">thác Prenn</a>.</li>
<li><strong>Hồ Tuyền Lâm – Thiền viện Trúc Lâm</strong> – rẽ gần thác Datanla, hồ cách trung tâm khoảng 7 km, cách Datanla khoảng 4 km. Xem <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>Đồi Robin – cáp treo</strong> – ở đầu đèo, cách hồ Xuân Hương khoảng 3 km. Xem <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo Đà Lạt</a>.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ('Đèo Prenn ở đâu?','Trên quốc lộ 20, phía nam trung tâm Đà Lạt, thuộc phường Xuân Hương – Đà Lạt, Lâm Đồng. Chân đèo nối cao tốc Liên Khương – Prenn, đầu đèo nối đường 3 Tháng 4 vào trung tâm.'),
 ('Đèo Prenn dài bao nhiêu km?','Đoạn đèo được nâng cấp dài khoảng 7,4 km, 4 làn xe (VietNamNet, 11/2025). Một số trang du lịch cũ ghi khoảng 10–11 km vì tính cả đoạn đường dẫn.'),
 ('Đi đèo Prenn có mất phí không?','Không. Đèo là đường công cộng. Chỉ các điểm tham quan dọc đèo như thác Datanla, thác Prenn, cáp treo Robin thu vé riêng.'),
 ('Đèo Prenn hiện có đi được không?','Theo các nguồn đến 12/2026, đèo vẫn thông xe nhưng cấm ô tô tải; mái taluy Km224+900 – Km225+250 đang được gia cố sau đợt sạt lở mùa mưa 2026. Sau mưa lớn có thể bị cấm đột xuất – nên xem tin địa phương trước khi đi.'),
 ('Đèo Prenn và đèo Mimosa khác nhau thế nào?','Là hai tuyến song song cùng nối Đà Lạt với cao tốc Liên Khương – Prenn. Đèo Prenn rộng 4 làn, đi qua thác Datanla, thác Prenn nhưng cấm xe tải; đèo Mimosa dài khoảng 11 km, cho mọi loại xe kể cả xe tải, là đường tránh khi Prenn đóng.'),
 ('Tranh 3D trên đèo Prenn ở đâu?','Trên một bờ taluy phía núi dọc đèo Prenn, cao khoảng 5 m, dài hơn 100–120 m, vẽ cuối năm 2026 đón Festival Hoa Đà Lạt. Đừng dừng xe giữa đường để chụp; chỉ dừng ở chỗ có lề rộng, không phải khúc cua.'),
 ('Ngắm hoa trên đèo Prenn khi nào?','Tháng 11 – 12 có dã quỳ hai bên cao tốc trước chân đèo và hoa trang trí mùa Festival; mai anh đào thường nở khoảng cuối tháng 12 đến tháng 2, tùy năm.'),
]
READ = [('thac-datanla-da-lat','Thác Datanla Đà Lạt'),('thac-prenn-da-lat','Thác Prenn Đà Lạt'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),
        ('cap-treo-da-lat-thien-vien-truc-lam','Cáp treo Đà Lạt – Thiền viện Trúc Lâm'),('di-deo-doc-da-lat-an-toan','Đi đèo dốc Đà Lạt an toàn'),('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt')]
SRC = [('SGGP – Đèo Prenn rực rỡ sắc màu trước Festival Hoa Đà Lạt (16/11/2026: cầu Datanla 130 m, 200 chậu phong lữ thảo, khoảng 23.000 cây hoa, tranh 3D cao 5 m dài hơn 120 m)','https://sggp.org.vn/deo-prenn-ruc-ro-sac-mau-truoc-festival-hoa-da-lat-post882078.html'),
       ('Báo Văn hóa – Đèo Prenn thêm điểm nhấn nghệ thuật hướng đến Festival Hoa Đà Lạt 2026 (13/11/2026: tranh khoảng 100 m, 600 m², 100 cây mai anh đào, 23.000 chậu hoa)','https://baovanhoa.vn/deo-prenn-them-diem-nhan-nghe-thuat-huong-den-festival-hoa-da-lat-2026.html'),
       ('VietNamNet – Prenn Pass reopens to traffic but trucks still banned (25/11/2025: đoạn nâng cấp 7,4 km, 4 làn, cấm xe tải)','https://vietnamnet.vn/en/prenn-pass-reopens-to-traffic-but-trucks-still-banned-2466414.html'),
       ('Tuổi Trẻ News – Prenn Pass to partially close for landslide repair (8/1/2026: cấm đoạn chân đèo – Datanla 9–15/1/2026, đường tránh Mimosa, Sacom – Tuyền Lâm)','https://news.tuoitre.vn/major-mountain-pass-to-vietnams-da-lat-to-partially-close-for-landslide-damage-repair-103260108094116486.htm'),
       ('Báo Lâm Đồng – Công bố tình huống khẩn cấp về thiên tai trên đèo Prenn (22/9/2026: taluy Km224+900 – Km225+250, phường Xuân Hương)','https://baolamdong.vn/lam-dong-cong-bo-tinh-huong-khan-cap-ve-thien-tai-tren-deo-prenn-466042.html'),
       ('Thanh Niên – Đèo Prenn 8 lần sạt lở (21/9/2026)','https://thanhnien.vn/deo-prenn-8-lan-sat-lo-vi-sao-cac-cua-ngo-da-lat-ngay-cang-bat-an-18526092114564236.htm'),
       ('VOV – Lâm Đồng: Gần 16 tỷ đồng gia cố điểm sạt lở đèo Prenn','http://vov.vn/xa-hoi/lam-dong-gan-16-ty-dong-gia-co-diem-sat-lo-deo-prenn-post1336768.vov'),
       ('Merperle Dalat – Đèo Prenn Đà Lạt (cập nhật 13/12/2026: thông xe hai chiều khi gia cố, cấm ô tô tải, đèo Mimosa ~11 km, đường tránh, dã quỳ từ tháng 11)','https://merperle.vn/vi/properties/merperle-dalat-hotel/articles/deo-prenn-da-lat')]
ABOUT = {"@type":"TouristAttraction","name":"Đèo Prenn","address":"Quốc lộ 20, phường Xuân Hương – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Cửa ngõ phía nam Đà Lạt trên quốc lộ 20 (phường Xuân Hương), khoảng 7,4 km, 4 làn: rừng thông, thác Datanla, thác Prenn, đồi Robin, hoa và tranh 3D mùa Festival 2026, tình trạng sạt lở, cấm xe tải, lưu ý an toàn.',
  link_from=['thac-datanla-da-lat','thac-prenn-da-lat','cap-treo-da-lat-thien-vien-truc-lam','di-deo-doc-da-lat-an-toan'],
  plan_old='18. [x] Làng hoa Thái Phiên',
  plan_new='18f. [x] Đèo Prenn (cửa ngõ phía nam, rừng thông, cụm thác) – /blog/deo-prenn-da-lat/ (đăng 21/12/2026; QL20, phường Xuân Hương; đoạn nâng cấp 7,4 km 4 làn, cấm xe tải từ 25/11/2025 theo VietNamNet; tình huống khẩn cấp taluy Km224+900–Km225+250 ngày 22/9/2026 (Báo Lâm Đồng), gần 16 tỷ gia cố (VOV); Merperle 12/2026: vẫn thông xe hai chiều, Mimosa ~11 km; hoa + tranh 3D Festival theo SGGP 16/11 + Báo Văn hóa 13/11/2026 (tranh 100–120 m, 100 mai anh đào, 23.000 chậu hoa); không vé; TN 3; giống đèo Tà Nung – đường công cộng nối cụm điểm. Gợi ý tiếp: đèo Mimosa hoặc tìm điểm Đà Lạt mới)\n18. [x] Làng hoa Thái Phiên')
print('broken:', check_links())
