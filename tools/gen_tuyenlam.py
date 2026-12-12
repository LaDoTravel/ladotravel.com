import json, re, html, os
ROOT = '/home/claude/ladotravel.com/site'
SLUG = 'ho-tuyen-lam-da-lat'
URL = f'https://ladotravel.com/blog/{SLUG}/'
DATE = '2026-12-12'
TITLE = 'Hồ Tuyền Lâm Đà Lạt: đi thuyền, kayak, rừng phong, đập tràn | LaDo'
H1 = 'Hồ Tuyền Lâm Đà Lạt – đi thuyền, kayak, rừng phong, đập tràn và đỉnh Pinhatt'
DESC = ('Hồ Tuyền Lâm rộng khoảng 350 ha giữa rừng thông, cách trung tâm Đà Lạt khoảng 7 km, vào cửa miễn phí. '
        'Giá thuyền, tour kayak tham khảo 2026, rừng phong, đập tràn, suối Tía, đỉnh Pinhatt, lịch trình và lưu ý an toàn.')

FAQ = [
 ('Hồ Tuyền Lâm có mất vé không?',
  'Không. Khu vực ven hồ Tuyền Lâm mở cả ngày và không bán vé tham quan. Bạn chỉ trả tiền gửi xe, thuê thuyền, kayak hoặc vé vào các khu du lịch tư nhân quanh hồ.'),
 ('Hồ Tuyền Lâm cách trung tâm Đà Lạt bao xa?',
  'Khoảng 7 km về phía nam, đi theo hướng đèo Prenn, xe máy hoặc ô tô mất chừng 15–20 phút. Hồ nằm ngay dưới chân Thiền viện Trúc Lâm và gần thác Datanla.'),
 ('Thuê thuyền dạo hồ Tuyền Lâm giá bao nhiêu?',
  'Thuyền máy tính theo chuyến và số khách. Các trang du lịch ghi khoảng 400.000 đồng cho 1–2 khách, 500.000 đồng cho 3–5 khách và tăng dần với nhóm đông hơn. Hỏi giá và áo phao trước khi lên thuyền.'),
 ('Chèo kayak hồ Tuyền Lâm giá bao nhiêu, đi giờ nào đẹp?',
  'Tour kayak hoặc SUP có hướng dẫn viên kéo dài khoảng 3 giờ, giá tham khảo năm 2026 từ khoảng 410.000–430.000 đồng một người. Khung bình minh (khoảng 5:00–8:30) đẹp nhất vì có sương trên mặt hồ; khung chiều ngắm hoàng hôn cũng rất được ưa thích.'),
 ('Rừng phong hồ Tuyền Lâm ở đâu, có đỏ lá không?',
  'Rừng phong nằm ven hồ, được trồng thử nghiệm khoảng hơn 10 năm trước. Cách dễ nhất để đến là chèo kayak hoặc đi thuyền. Lá chuyển vàng, đỏ rải rác theo từng đợt chứ không đỏ đồng loạt như xứ lạnh. Rừng phong ở hồ khác với khu du lịch La Phong trong thành phố.'),
 ('Có được tắm hoặc bơi ở hồ Tuyền Lâm không?',
  'Không nên. Hồ sâu, nước lạnh và không có khu bơi có cứu hộ. Lâm Đồng nhiều lần cảnh báo về đuối nước ở ao, hồ, suối. Khi chèo kayak, SUP hay đi thuyền luôn mặc áo phao.'),
]

def faq_ld():
    return [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]

ld = {"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":"https://ladotravel.com/#org"},
 {"@type":"BlogPosting","@id":URL+"#article","headline":H1,"description":DESC,"inLanguage":"vi","url":URL,
  "mainEntityOfPage":URL,"datePublished":DATE,"dateModified":DATE,"image":"https://ladotravel.com/og.png",
  "author":{"@id":"https://ladotravel.com/#org"},"publisher":{"@id":"https://ladotravel.com/#org"},
  "isPartOf":{"@id":"https://ladotravel.com/#website"},
  "about":{"@type":"TouristAttraction","name":"Hồ Tuyền Lâm","address":"Phường Xuân Hương – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Trang chủ","item":"https://ladotravel.com/"},{"@type":"ListItem","position":2,"name":H1,"item":URL}]},
 {"@type":"FAQPage","inLanguage":"vi","mainEntity":faq_ld()}]}

details = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in FAQ)

BODY = f'''<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../../index.html">Trang chủ</a><span>›</span><span>Bài viết</span></div><h1>{H1}</h1><p class="lede"><strong>Hồ Tuyền Lâm</strong> là hồ nước lớn nhất quanh Đà Lạt, rộng khoảng 350 ha, nằm giữa những đồi thông ở phía nam thành phố. Vào hồ <strong>không mất vé</strong>. Ở đây bạn có thể đi thuyền, chèo kayak lúc bình minh, len vào rừng phong, tìm đập tràn ẩn trong lau sậy, rồi leo đỉnh Pinhatt để nhìn toàn cảnh hồ từ trên cao.</p><p class="meta">Cập nhật: <time datetime="{DATE}">{DATE}</time> · Biên tập: LaDo Travel</p></div></header><main class="prose" id="noidung"><div class="toc"><b>Nội dung bài</b><ol><li><a href="#t1">Tóm tắt nhanh</a></li><li><a href="#t2">Hồ Tuyền Lâm từ đâu mà có?</a></li><li><a href="#t3">7 trải nghiệm thiên nhiên ở hồ</a></li><li><a href="#t4">Đường đi</a></li><li><a href="#t5">Lịch trình gợi ý</a></li><li><a href="#t6">Chi phí tham khảo</a></li><li><a href="#t7">Mùa nào đẹp?</a></li><li><a href="#t8">Lưu ý an toàn và giữ gìn hồ</a></li><li><a href="#t9">Hỏi đáp</a></li></ol></div>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Khu du lịch quốc gia hồ Tuyền Lâm, phường Xuân Hương – Đà Lạt, gần đèo Prenn</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 7 km (15–20 phút đi xe)</td></tr>
<tr><td>Vé vào</td><td>Miễn phí, mở cả ngày</td></tr>
<tr><td>Diện tích mặt hồ</td><td>Khoảng 350–360 ha (các nguồn ghi khác nhau)</td></tr>
<tr><td>Nên dành</td><td>2–3 giờ dạo hồ và đi thuyền; nửa ngày nếu chèo kayak; cả ngày nếu leo Pinhatt hoặc cắm trại</td></tr>
<tr><td>Hợp với</td><td>Người thích hồ, rừng thông, chèo thuyền, chụp sương sớm, trekking nhẹ</td></tr>
</tbody></table></div>
<p>Năm 2017, hồ Tuyền Lâm trở thành <strong>khu du lịch quốc gia đầu tiên của Việt Nam</strong> được Thủ tướng công nhận. Toàn khu được quy hoạch rộng hơn 2.900 ha, gồm cả hồ, rừng thông và nhiều khu nghỉ dưỡng. Bài này tập trung vào phần <strong>thiên nhiên</strong> của hồ: mặt nước, rừng, suối và núi. Các khu check-in nhân tạo quanh hồ chỉ được nhắc qua.</p>
<p>Giá thuyền và giá tour trong bài lấy từ các trang du lịch, trang đặt tour cập nhật năm 2025–2026, chỉ để tham khảo. Hãy hỏi lại giá tại bến trước khi đi.</p>
<h2 id="t2">Hồ Tuyền Lâm từ đâu mà có?</h2><p>Hồ được tạo ra bằng cách chặn <strong>suối Tía</strong>, người K'Ho gọi là Đạ Trịa. Con suối này bắt nguồn từ dãy núi Voi ở phía nam Đà Lạt. Năm 1987, tỉnh xây con đập dài khoảng 235 m chắn suối để lấy nước tưới cho vùng nông nghiệp phía hạ lưu (huyện Đức Trọng cũ). Hồ khi đó được gọi là hồ Quang Trung, theo tên căn cứ kháng chiến Khu Quang Trung – Suối Tía ở vùng này.</p><p>Tên <strong>Tuyền Lâm</strong> là chữ Hán: “tuyền” là suối, “lâm” là rừng. Cái tên rất đúng với cảnh ở đây: nước suối gặp rừng thông, mặt hồ có nhiều nhánh, nhiều đảo nhỏ phủ thông. Vì vậy, dù là hồ nhân tạo, nơi này vẫn mang dáng một hồ tự nhiên giữa rừng.</p>
<h2 id="t3">7 trải nghiệm thiên nhiên ở hồ Tuyền Lâm</h2>
<h3>1. Đi thuyền dạo hồ</h3><p>Từ bến thuyền dưới chân Thiền viện Trúc Lâm, thuyền máy chở khách đi vòng các nhánh hồ, qua những đảo thông nhỏ. Thuyền tính theo chuyến: các trang du lịch ghi khoảng 400.000 đồng cho 1–2 khách, 500.000 đồng cho 3–5 khách, nhóm đông hơn thì cao hơn. Đây là cách nhẹ nhàng nhất để thấy hết độ rộng của hồ, hợp với gia đình có người lớn tuổi và trẻ nhỏ.</p>
<h3>2. Chèo kayak, SUP lúc bình minh</h3><p>Đây là cách hay nhất để ngắm hồ. Sáng sớm, sương phủ kín mặt nước, những cây chò mọc giữa hồ hiện ra mờ mờ như tranh thủy mặc. Các đơn vị tổ chức thường có ba khung: <strong>bình minh</strong> (khoảng 5:00–8:30), <strong>buổi sáng</strong> (khoảng 8:00–12:00) và <strong>hoàng hôn</strong> (khoảng 14:00–17:30). Mỗi tour dài khoảng 3 giờ, có hướng dẫn viên dạy cách chèo, áo phao và cà phê nghỉ giữa chừng. Giá tham khảo từ khoảng 410.000–430.000 đồng một người.</p><p class="tip">Mẹo: chọn khung bình minh vào mùa khô (tháng 11 – 4) để có sương đẹp nhất. Trẻ dưới 3 tuổi thường không được nhận, và nhiều đơn vị tính trẻ từ 5 tuổi bằng giá người lớn.</p>
<h3>3. Rừng phong ven hồ</h3><p>Ven hồ có một khu rừng phong được trồng thử nghiệm khoảng hơn 10 năm trước. Giờ cây đã lớn, tán xanh soi bóng xuống mặt nước. Đây là điểm dừng được dân chèo kayak thích nhất, vì phải đi thuyền hoặc đi bộ theo lối mòn mới vào được, nên vẫn còn yên tĩnh. Đừng mong một rừng đỏ rực như Hàn Quốc hay Nhật Bản: ở Đà Lạt, lá phong chuyển vàng, đỏ rải rác theo từng đợt, phần lớn thời gian rừng vẫn xanh.</p>
<h3>4. Đập tràn hồ Tuyền Lâm</h3><p>Đập tràn nằm khuất sau rừng thông và bãi lau sậy, nên nhiều người đến hồ mà không biết. Mùa nước nhiều, nước tràn qua các bậc đá trắng xóa, có người ví như “thác bảy tầng” của hồ. Mùa khô, nước ít, các bậc đá lộ ra, hợp để chụp ảnh. <strong>Không leo xuống lòng đập khi đang xả nước</strong> và tránh đứng trên bậc đá rêu trơn.</p>
<h3>5. Suối Tía – thượng nguồn của hồ</h3><p>Ngược lên phía thượng nguồn là suối Tía, nằm trong một lòng chảo có núi bao quanh, cách trung tâm khoảng 15 km. Điểm đặc biệt là <strong>rừng chò ngập nước</strong>, rất hiếm ở vùng cao nguyên Lâm Viên. Xe máy chạy được đến gần, sau đó đi bộ thêm khoảng 300 m. Đường đất vào suối lầy vào mùa mưa, nên chỉ đi khi trời khô.</p>
<h3>6. Leo đỉnh Pinhatt nhìn toàn cảnh hồ</h3><p>Pinhatt là đỉnh cao nhất của dãy núi Voi, sát khu hồ Tuyền Lâm. Các nguồn ghi độ cao khác nhau, khoảng 1.600–1.750 m. Lối lên bắt đầu gần nhà hàng Đá Tiên, cách trung tâm khoảng 12 km. Đường còn hoang sơ, dốc và ít dịch vụ, tour trekking thường đi tổng cộng 8–10 km. Từ đỉnh, bạn nhìn thấy cả hồ Tuyền Lâm, Thiền viện Trúc Lâm và thành phố phía xa. <strong>Không leo một mình</strong>, nên đi theo nhóm hoặc thuê hướng dẫn viên. Nhiều tour ghép trekking Pinhatt buổi sáng với chèo kayak buổi chiều.</p>
<h3>7. Cắm trại, câu cá và ngắm hoàng hôn</h3><p>Nhiều nhóm cắm trại qua đêm ven hồ để sáng ra thức dậy giữa sương và tiếng chim. Một số nơi có dịch vụ nấu tại chỗ cá câu được. Chiều muộn, mặt trời lặn sau các rặng thông, mặt hồ ngả màu vàng cam, rất đẹp để chụp ảnh. Nên cắm trại ở khu có người quản lý và hỏi trước quy định câu cá ở từng khu.</p>
<p>Gần hồ còn có <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo Robin và Thiền viện Trúc Lâm</a> (đi bộ từ Thiền viện xuống bến thuyền khoảng 15–20 phút), <a href="../thac-da-lat/index.html">thác Datanla</a> cách vài km, và một số khu check-in như Happy Hill, Mongo Land.</p>
<h2 id="t4">Đường đi</h2><p>Từ trung tâm Đà Lạt, đi theo hướng đèo Prenn (quốc lộ 20). Qua khỏi thác Datanla, rẽ trái vào đường Trúc Lâm Yên Tử hoặc các đường dẫn vào khu du lịch, đi thêm vài km qua rừng thông là tới hồ. Đường trải nhựa, dễ đi, tổng cộng chừng 15–20 phút.</p><ul><li><strong>Xe máy:</strong> tiện nhất để vòng quanh các nhánh hồ, đập tràn và suối Tía.</li><li><strong>Taxi, xe công nghệ:</strong> đi dễ, nhưng giờ cao điểm gọi xe từ bến thuyền về có thể phải chờ. Nên hẹn trước với tài xế.</li><li><strong>Cáp treo:</strong> đi cáp treo từ đồi Robin xuống Thiền viện Trúc Lâm, rồi đi bộ xuống hồ.</li><li><strong>Tour kayak, trekking:</strong> nhiều đơn vị có xe đón tận khách sạn.</li></ul><p>Chưa biết lên Đà Lạt bằng gì thì xem <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>. Muốn ở ngay cạnh hồ, xem mục hồ Tuyền Lâm trong bài <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>.</p>
<h2 id="t5">Lịch trình gợi ý</h2><h3>Nửa ngày: kayak bình minh – đập tràn</h3><ul><li><strong>5:00</strong> – có mặt ở điểm hẹn kayak, mặc áo ấm.</li><li><strong>5:30 – 8:30</strong> – chèo kayak trong sương, ghé rừng phong, nghỉ uống cà phê ven hồ.</li><li><strong>9:00</strong> – ăn sáng gần hồ.</li><li><strong>9:45 – 10:30</strong> – tìm đến đập tràn chụp ảnh.</li><li><strong>11:00</strong> – về trung tâm, hoặc lên Thiền viện Trúc Lâm.</li></ul><h3>Một ngày phía nam: Pinhatt – hồ Tuyền Lâm – Datanla</h3><ul><li><strong>Sáng</strong> – trekking đỉnh Pinhatt theo nhóm hoặc tour (khoảng 4–5 giờ).</li><li><strong>Trưa</strong> – ăn trưa ở nhà hàng ven hồ.</li><li><strong>Chiều</strong> – đi thuyền hoặc chèo kayak khung hoàng hôn; nếu còn sức, ghé <a href="../thac-da-lat/index.html">thác Datanla</a>.</li><li><strong>Tối</strong> – về trung tâm, dạo <a href="../cho-dem-da-lat/index.html">chợ đêm Đà Lạt</a>.</li></ul><p>Muốn ghép vào chuyến dài hơn, xem <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>
<h2 id="t6">Chi phí tham khảo</h2><div class="tblwrap"><table><thead><tr><th>Khoản</th><th>Mức tham khảo</th></tr></thead><tbody>
<tr><td>Vào hồ Tuyền Lâm</td><td>Miễn phí</td></tr>
<tr><td>Thuyền máy dạo hồ</td><td>Khoảng 400.000 đồng (1–2 khách), 500.000 đồng (3–5 khách), 600.000–800.000 đồng (6–11 khách)</td></tr>
<tr><td>Tour kayak / SUP khoảng 3 giờ</td><td>Từ khoảng 410.000–430.000 đồng/người</td></tr>
<tr><td>Tour trekking Pinhatt + kayak cả ngày</td><td>Khoảng 900.000 đồng trở lên/người, tùy đơn vị và số người</td></tr>
<tr><td>Cáp treo Robin một chiều</td><td>Khoảng 100.000–120.000 đồng/người lớn</td></tr>
<tr><td>Thuê xe máy ở Đà Lạt</td><td>Khoảng 80.000–120.000 đồng/ngày</td></tr>
</tbody></table></div><p>Một người tự đi xe máy, dạo hồ và ghép thuyền với nhóm thường tốn khoảng 200.000–300.000 đồng cho nửa ngày. Giá có thể tăng dịp lễ, Tết.</p>
<h2 id="t7">Mùa nào đẹp?</h2><ul><li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> trời trong, sáng sớm lạnh và nhiều sương trên mặt hồ – đẹp nhất để chèo kayak bình minh và leo Pinhatt.</li><li><strong>Cuối tháng 12 – tháng 1:</strong> mai anh đào bắt đầu nở quanh hồ và trên các con đèo. Xem thêm <a href="../mai-anh-dao-da-lat/index.html">mai anh đào Đà Lạt</a> và <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li><li><strong>Tháng 12:</strong> thời tiết đẹp, cuối tuần đông khách – đi ngày thường hoặc thật sớm. Xem <a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>.</li><li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> rừng xanh mướt, đập tràn nhiều nước, nhưng chiều hay mưa giông. Nên đi buổi sáng, tránh ra giữa hồ khi trời sắp mưa.</li></ul>
<h2 id="t8">Lưu ý an toàn và giữ gìn hồ</h2><ul><li><strong>Không tắm, không bơi trong hồ.</strong> Hồ sâu, nước lạnh, không có khu bơi có cứu hộ. Lâm Đồng đã nhiều lần cảnh báo về đuối nước ở ao, hồ, suối.</li><li>Luôn mặc áo phao khi đi thuyền, kayak, SUP; chỉ đi với đơn vị có hướng dẫn viên.</li><li>Không đứng trên bậc đá đập tràn khi đang xả nước.</li><li>Leo Pinhatt theo nhóm, mang đủ nước, giày bám tốt; đường sau mưa rất trơn.</li><li>Không đốt lửa gần rừng thông khô vào mùa khô; mang hết rác về.</li><li>Không bẻ cành phong, cành thông để chụp ảnh.</li></ul><p>Khu du lịch quốc gia hồ Tuyền Lâm đang được quy hoạch để đón khoảng 5 triệu lượt khách mỗi năm vào năm 2050, với nhiều khu nghỉ dưỡng mới. Khách du lịch có thể góp phần giữ cho hồ còn đẹp bằng những việc nhỏ: chọn đơn vị tour có trách nhiệm và không xả rác. Đọc thêm <a href="../du-lich-sinh-thai-ben-vung-lam-dong/index.html">du lịch sinh thái bền vững Lâm Đồng</a>.</p>
<h2 id="t9">Hỏi đáp</h2>{details}
<h2>Đọc thêm</h2><ul><li><a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Cáp treo Đà Lạt – Thiền viện Trúc Lâm – hồ Tuyền Lâm</a></li><li><a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng và hồ Suối Vàng Đà Lạt</a></li><li><a href="../vuon-quoc-gia-bidoup-nui-ba/index.html">Vườn quốc gia Bidoup – Núi Bà</a></li><li><a href="../thac-da-lat/index.html">Thác Đà Lạt: Datanla, Prenn, Pongour</a></li><li><a href="../san-may-da-lat/index.html">Săn mây Đà Lạt: đi đâu, mấy giờ, mặc gì?</a></li><li><a href="../mai-anh-dao-da-lat/index.html">Mai anh đào Đà Lạt</a></li><li><a href="../da-lat-co-gi-choi/index.html">Đà Lạt có gì chơi? 20 điểm đến</a></li></ul>
<h2>Nguồn tham khảo</h2><ul class="src"><li><a href="https://baolamdong.vn/dinh-vi-ho-tuyen-lam-thanh-khu-du-lich-quoc-gia-cao-cap-391990.html" rel="noopener">Báo Lâm Đồng – Định vị hồ Tuyền Lâm thành khu du lịch quốc gia cao cấp (9/2025)</a></li><li><a href="https://doanhnhan.baophapluat.vn/lam-dong-quy-hoach-ho-tuyen-lam-thanh-trung-tam-du-lich-nghi-duong-sinh-thai.html" rel="noopener">Báo Pháp luật – Quy hoạch chung khu du lịch quốc gia hồ Tuyền Lâm đến 2050</a></li><li><a href="https://nguoiquansat.vn/ho-nuoc-nhan-tao-rong-360ha-la-khu-du-lich-quoc-gia-dau-tien-cua-viet-nam-duoc-de-xuat-them-ben-thuyen-san-bay-truc-thang-297126.html" rel="noopener">Người Quan Sát – Hồ nước nhân tạo rộng 360 ha</a></li><li><a href="https://baolamdong.vn/print/277345.html" rel="noopener">Báo Lâm Đồng – Suối Tía (Đạ Trịa) và tên gọi Tuyền Lâm</a></li><li><a href="https://nguoiquansat.vn/dong-suoi-tua-tien-canh-noi-thuong-nguon-ho-tuyen-lam-khien-gioi-tre-phat-cuong-104080.html" rel="noopener">Người Quan Sát – Suối Tía, thượng nguồn hồ Tuyền Lâm</a></li><li><a href="https://momo.vn/blog/du-lich-ho-tuyen-lam-c101dt827" rel="noopener">MoMo – Giá thuyền và rừng phong hồ Tuyền Lâm</a></li><li><a href="https://vinpearl.com/vi/ho-tuyen-lam-da-lat" rel="noopener">Vinpearl – Hồ Tuyền Lâm Đà Lạt</a></li><li><a href="https://pelago.com/vi/activity/pzumz-tuyen-lam-lake-sunrise-sunset-kayaking-da-lat" rel="noopener">Pelago – Tour kayak hồ Tuyền Lâm</a></li><li><a href="https://mia.vn/cam-nang-du-lich/dinh-pinhatt-hanh-trinh-chinh-phuc-nhung-con-doc-hiem-tro-1430" rel="noopener">MIA.vn – Đỉnh Pinhatt</a></li><li><a href="https://nongnghiepmoitruong.vn/lam-dong-siet-chat-cac-giai-phap-truoc-hiem-hoa-duoi-nuoc-d821110.html" rel="noopener">Nông nghiệp &amp; Môi trường – Lâm Đồng siết chặt giải pháp chống đuối nước (7/2026)</a></li></ul></main>'''

# build from template
t = open(f'{ROOT}/blog/thung-lung-vang-ho-suoi-vang/index.html').read()
head_end = t.find('</head>')
head = t[:head_end]
old = 'thung-lung-vang-ho-suoi-vang'
head = head.replace(old, SLUG)
head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(TITLE)}</title>', head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1)+html.escape(DESC), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1)+html.escape(DESC), head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1)+html.escape(H1), head)
head = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1)+html.escape(H1), head)
# replace JSON-LD: keep org & website nodes from template
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, flags=re.S)
old_ld = json.loads(m.group(1))
keep = [n for n in old_ld['@graph'] if n['@type'] in ('Organization','WebSite')]
ld['@graph'] = keep + ld['@graph'][1:]
head = head[:m.start(1)] + json.dumps(ld, ensure_ascii=False, separators=(',',':')) + head[m.end(1):]
a = t.find('<header class="ahead"'); b = t.find('<footer>')
mid = t[head_end:a]  # </head><body> nav
tail = t[b:]
out = head + mid + BODY + tail
assert old not in head
os.makedirs(f'{ROOT}/blog/{SLUG}', exist_ok=True)
open(f'{ROOT}/blog/{SLUG}/index.html','w').write(out)
print(len(out))
