import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, MAO_HIEM
SLUG = 'tour-mao-hiem-da-lat'; DATE = '2026-12-20'
H1 = 'Tour mạo hiểm Đà Lạt 2026 – giá canyoning vượt thác Datanla, trekking Langbiang – Bidoup, chèo SUP, kayak hồ Tuyền Lâm, độ tuổi, mùa đi và an toàn'
TITLE = 'Tour mạo hiểm Đà Lạt 2026: giá canyoning, trekking, kayak | LaDo'
DESC = ('Tour mạo hiểm Đà Lạt 2026: canyoning vượt thác Datanla khoảng 1.590.000–2.850.000 đ/người (cả ngày, có bữa trưa); trekking Langbiang, Bidoup khoảng 1,05–1,25 triệu; '
        'SUP, kayak hồ Tuyền Lâm từ khoảng 550.000 đ; độ tuổi, không biết bơi, mùa đi, an toàn và danh sách đơn vị.')
LEDE = ('<strong>Tour mạo hiểm Đà Lạt</strong> gồm ba nhóm chính: <strong>canyoning</strong> (vượt thác – đu dây xuống vách đá, trượt và nhảy theo dòng thác Datanla), '
        '<strong>trekking</strong> (đi bộ đường rừng Langbiang, Bidoup) và <strong>chèo SUP, kayak</strong> trên hồ Tuyền Lâm, có gói kèm cắm trại. '
        'Theo trang của các đơn vị tổ chức (xem 12/2026), canyoning cả ngày khoảng <strong>1.590.000–2.850.000 đồng/người</strong>, trekking một ngày khoảng <strong>1.050.000–1.250.000 đồng</strong>, '
        'chèo SUP nửa ngày từ khoảng <strong>550.000 đồng</strong>. Bài này so giá, giải thích một ngày canyoning diễn ra thế nào, ai chơi được, mùa nào nên đi và cách chọn đơn vị an toàn.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour mạo hiểm Đà Lạt 2026'),('t3','Canyoning vượt thác Datanla: một ngày thế nào'),('t4','Trekking Langbiang, Bidoup'),
       ('t5','Chèo SUP, kayak hồ Tuyền Lâm, cắm trại'),('t6','Ai chơi được: tuổi, sức khỏe, biết bơi'),('t7','Mùa nào nên đi'),('t8','An toàn: chọn đơn vị thế nào'),
       ('t9','Mang gì, mặc gì'),('t10','Đơn vị tổ chức tour mạo hiểm ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=canyoning+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>, <a href="../xe-jeep-da-lat/index.html">xe jeep Langbiang</a>, <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>. 📞 Cần liên hệ ngay? Xem <a href="#t10">đơn vị tổ chức kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Canyoning (vượt thác) Datanla</td><td>Khoảng 1.590.000–2.850.000 đ/người; 5–8 tiếng, đón tại khách sạn khoảng 8:00, có bữa trưa, đồ bảo hộ, hướng dẫn viên</td></tr>
<tr><td>Trekking 1 ngày</td><td>Langbiang khoảng 40 USD (≈1.050.000 đ); đường rừng Bidoup – Núi Bà 1.150.000 đ; cung Tuyết Tinh Cốc – Lomburr 1.250.000 đ/người</td></tr>
<tr><td>Chèo SUP, kayak hồ Tuyền Lâm</td><td>SUP nửa ngày khoảng 21 USD (≈550.000 đ); SUP + trekking cả ngày khoảng 36 USD (≈950.000 đ)</td></tr>
<tr><td>Gói kèm cắm trại</td><td>1 ngày 1 đêm khoảng 75–85 USD; 2 ngày 1 đêm (trekking, SUP/kayak, cắm trại, canyoning) từ khoảng 110 USD/người (nhóm trên 6 người)</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô tháng 11 – tháng 4; mùa mưa nước thác lớn, tour canyoning có thể hủy hoặc dời</td></tr>
<tr><td>Độ tuổi</td><td>Tùy đơn vị và gói: thường từ 12 tuổi, có nơi nhận trẻ từ 7 tuổi đi cùng người lớn, có nơi chỉ nhận từ 16 tuổi – hỏi trước</td></tr>
<tr><td>Tìm đơn vị gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “canyoning Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ trang các đơn vị tổ chức và trang du lịch (ghi ở Nguồn tham khảo), xem tháng 12/2026. Giá ghi bằng USD được quy đổi khoảng 26.000 đ/USD để dễ so – hỏi lại giá đồng khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour mạo hiểm Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Gói (nguồn)</th><th>Giá người lớn</th><th>Thời lượng</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Canyoning – Vietchallenge (theo Vinpearl)</td><td>Từ 1.590.000 đ; gói kèm đu dây băng rừng 1.500 m từ 2.490.000 đ</td><td>6–7 tiếng</td><td>Hai mức độ khó</td></tr>
<tr><td>Canyoning – Highland Adventure Travel (theo Vinpearl)</td><td>Từ 1.590.000 đ; kèm máng trượt (Alpine Coaster) từ 1.890.000 đ</td><td>7–8 tiếng</td><td></td></tr>
<tr><td>Canyoning – Highland Sport Travel (trang đơn vị)</td><td>Từ 52–73 USD (≈1,35–1,9 triệu đ) tùy bản; Vinpearl ghi từ 1.650.000 đ</td><td>1 ngày, đón 8:00–8:15</td><td>Đu dây xuống vách 18 m và 25 m, trượt nước tự nhiên, “máy giặt”; ăn trưa trong rừng; vé máng trượt tính thêm</td></tr>
<tr><td>Canyoning – Viet Action (theo Vinpearl)</td><td>Từ 2.850.000 đ</td><td>7–8 tiếng</td><td>Chỉ bán theo gói kết hợp với city tour hoặc xe đạp địa hình</td></tr>
<tr><td>Canyoning + đu dây 1.500 m (Vietnam Booking Center)</td><td>Từ 102 USD (≈2,65 triệu đ); trẻ 3–9 tuổi 75%</td><td>8:00 – khoảng 15:00</td><td>Khoảng 8 km đường rừng, vách khô 18 m, thác 25 m; hủy miễn phí trước 17:00 hôm trước</td></tr>
<tr><td>Trekking núi Langbiang (Highland Sport Travel)</td><td>40 USD (≈1.050.000 đ)</td><td>1 ngày</td><td></td></tr>
<tr><td>Đường rừng Bidoup – Núi Bà (Highland Sport Travel)</td><td>1.150.000 đ</td><td>1 ngày</td><td>Đã gồm xe từ Đà Lạt và bữa trưa</td></tr>
<tr><td>Tuyết Tinh Cốc – Lomburr, 24–28 km (Highland Sport Travel)</td><td>1.250.000 đ</td><td>1 ngày</td><td>Tự lo xe đưa đón; cung dài, cho người quen đi bộ</td></tr>
<tr><td>SUP nửa ngày hồ Tuyền Lâm (Highland Sport Travel)</td><td>21 USD (≈550.000 đ)</td><td>Nửa ngày</td><td>Đã gồm đồ chèo và đồ ăn nhẹ</td></tr>
<tr><td>Canyoning + SUP hoàng hôn + cắm trại (Highland Sport Travel)</td><td>Từ 85 USD</td><td>1 ngày 1 đêm</td><td>Có BBQ bên hồ, bữa sáng hôm sau</td></tr>
<tr><td>Trekking – SUP/kayak – cắm trại – canyoning (Highland Sport Travel)</td><td>Từ 110 USD (nhóm trên 6 người)</td><td>2 ngày 1 đêm</td><td></td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> trang du lịch quốc tế thường cao hơn giá đặt thẳng với đơn vị (một trang ghi canyoning từ 86 USD, một trang từ 102 USD). Khi so, hỏi rõ: có đón trả khách sạn không, có bữa trưa, ảnh chụp, bảo hiểm không, và có đủ các chặng (đu dây 25 m, “máy giặt”) hay bản rút gọn. Một trang hướng dẫn của Vietnamtourism nhắc: tour rẻ bất thường cần xem có chạy đủ chương trình và có giấy phép không.</p>

<h2 id="t3">Canyoning vượt thác Datanla: một ngày thế nào</h2>
<p>Canyoning ở Đà Lạt chủ yếu diễn ra ở khe suối, thác trong khu rừng quanh <a href="../thac-da-lat/index.html">thác Datanla</a> (đèo Prenn, cách chợ Đà Lạt khoảng 5 km). Đây là hoạt động có người hướng dẫn và dây bảo hộ – <strong>không tự đi</strong>. Lịch trình các đơn vị khá giống nhau:</p>
<ol><li><strong>Khoảng 8:00</strong> xe đón tại khách sạn; phát đồ (đai, mũ, áo phao, giày nếu có).</li>
<li><strong>Tập trên vách khô:</strong> học cách thả dây, giữ tư thế trước khi xuống thác.</li>
<li><strong>Các chặng chính:</strong> đu dây xuống vách và thác cao khoảng 13–25 m, trượt máng đá tự nhiên, nhảy xuống vũng nước (có nơi ghi 3–11 m, thường có đường đi vòng nếu không muốn nhảy), có gói thêm đu dây băng rừng.</li>
<li><strong>Ăn trưa trong rừng</strong>, chiều làm chặng cuối – thác “máy giặt” (washing machine), chặng mạnh nhất và phụ thuộc mực nước nhiều nhất.</li>
<li><strong>Khoảng 15:00–16:00</strong> về khách sạn.</li></ol>
<p class="tip">Muốn nhẹ hơn: xem thác Datanla và đi máng trượt (vé riêng tại khu du lịch) – không cần kỹ năng, hợp trẻ nhỏ và người lớn tuổi. Chi tiết ở bài <a href="../thac-da-lat/index.html">thác Đà Lạt</a>.</p>

<h2 id="t4">Trekking Langbiang, Bidoup</h2>
<ul><li><strong><a href="../nui-langbiang-da-lat/index.html">Núi Langbiang</a></strong> (cách trung tâm khoảng 12 km): đi bộ lên đỉnh qua rừng thông; tự đi được theo đường chính trong khu du lịch, đi tour có người dẫn đường mòn khác và lo bữa trưa. Không muốn leo thì đi <a href="../xe-jeep-da-lat/index.html">xe jeep</a>.</li>
<li><strong><a href="../vuon-quoc-gia-bidoup-nui-ba/index.html">Vườn quốc gia Bidoup – Núi Bà</a></strong>: rừng nguyên sinh, rêu, cây cổ thụ; đi theo tuyến vườn cho phép, có người dẫn. Gói 2 ngày 1 đêm lên đỉnh Bidoup và cắm trại từ khoảng 2.650.000 đ/người (tùy số người).</li>
<li><strong>Tuyết Tinh Cốc – Lomburr:</strong> cung 24–28 km trong ngày, dành cho người đã quen đi bộ đường dài.</li></ul>
<p>Rừng Đà Lạt có tuyến bị cấm vào hoặc cấm đốt lửa, nhất là mùa khô – chỉ đi tuyến đơn vị có phép dẫn, không tự cắm trại, đốt lửa trong rừng thông.</p>

<h2 id="t5">Chèo SUP, kayak hồ Tuyền Lâm, cắm trại</h2>
<p><a href="../ho-tuyen-lam-da-lat/index.html">Hồ Tuyền Lâm</a> (cách trung tâm khoảng 7 km) là nơi các đơn vị tổ chức chèo SUP (ván đứng), kayak buổi sáng sương hoặc hoàng hôn, thường kết hợp đi bộ ven hồ và cắm trại ở bãi có phép. Đây là lựa chọn “mạo hiểm nhẹ” – hợp người không muốn đu dây. Luôn mặc áo phao; buổi sáng sớm nước lạnh và có gió.</p>

<h2 id="t6">Ai chơi được: tuổi, sức khỏe, biết bơi</h2>
<ul><li><strong>Tuổi:</strong> mỗi nơi một quy định – trang Vietnamtourism ghi thường từ 12 tuổi; Vinpearl ghi có đơn vị nhận trẻ từ 7 tuổi đi cùng người lớn; một trang đặt tour ghi chỉ nhận từ 16 tuổi. Hỏi đúng gói bạn đặt.</li>
<li><strong>Cân nặng:</strong> giới hạn theo đai an toàn, Vietnamtourism ghi khoảng 100–110 kg.</li>
<li><strong>Biết bơi:</strong> không phải nơi nào cũng bắt buộc (có áo phao, nhiều vũng nước nông), nhưng biết bơi cơ bản giúp bạn tự tin hơn nhiều. Không biết bơi: nói trước với hướng dẫn viên.</li>
<li><strong>Sức khỏe:</strong> cần thể lực vừa phải, đi bộ đường dốc vài km. Người sợ độ cao, sợ nước nặng, bệnh tim mạch, đang mang thai không nên chơi canyoning – chọn SUP hoặc trekking nhẹ.</li></ul>

<h2 id="t7">Mùa nào nên đi</h2>
<p>Mùa khô <strong>tháng 11 – tháng 4</strong> trời trong, nước thác vừa phải – đẹp nhất cho canyoning. <strong>Tháng 5 – tháng 10</strong> mưa nhiều, dòng thác mạnh: mưa nhỏ thường vẫn chạy, nhưng mưa lớn, nước dâng thì tour bị hủy hoặc dời – hỏi chính sách hoàn tiền khi hủy do thời tiết trước khi đặt cọc.</p>

<h2 id="t8">An toàn: chọn đơn vị thế nào</h2>
<ul><li>Chọn đơn vị có văn phòng ở Đà Lạt, trang Google Maps nhiều đánh giá gần đây; đọc nhận xét mới nhất (sắp xếp “Mới nhất”).</li>
<li>Hỏi: số khách mỗi hướng dẫn viên, hướng dẫn viên có chứng chỉ sơ cứu không, đồ bảo hộ có kiểm tra trước mỗi chặng không, có bảo hiểm cho khách không.</li>
<li>Kiểm tra bảo hiểm du lịch của bạn có chi trả hoạt động mạo hiểm không.</li>
<li>Không ngại bỏ qua chặng mình thấy sợ – hướng dẫn viên thường có đường đi vòng.</li>
<li>Hủy khi mưa lớn là dấu hiệu đơn vị cẩn thận, không phải phiền phức.</li></ul>

<h2 id="t9">Mang gì, mặc gì</h2>
<p>Đồ bơi hoặc quần áo mau khô mặc bên trong, áo thun, giày bám tốt chịu nước (hoặc giày đơn vị cho mượn), khăn, bộ đồ khô để thay, kem chống nắng, thuốc chống côn trùng, túi chống nước cho điện thoại. Không mang trang sức, kính không có dây đeo. Đà Lạt sáng và chiều lạnh – mang thêm áo khoác cho lúc về.</p>

<h2 id="t10">Đơn vị tổ chức tour mạo hiểm ở Đà Lạt</h2>
<p>Các đơn vị dưới đây có trang trên Google Maps với nhiều đánh giá tốt (số liệu Google hiển thị qua Wanderlog, xem 11–12/2026) – gọi hỏi lịch khởi hành, giá và độ tuổi:</p>
''' + table(MAO_HIEM) + '''
<p>Muốn tìm thêm: mở Google Maps gõ “canyoning Đà Lạt” hoặc “trekking Đà Lạt”, chọn nơi có văn phòng thật, nhiều đánh giá gần đây và đọc kỹ nhận xét mới nhất.</p>
'''
FAQ = [
 ('Tour mạo hiểm Đà Lạt giá bao nhiêu?','Theo trang các đơn vị (12/2026): canyoning vượt thác Datanla cả ngày khoảng 1.590.000–2.850.000 đồng/người, gói kèm đu dây băng rừng 1.500 m từ khoảng 2.490.000 đồng; trekking Langbiang, Bidoup một ngày khoảng 1.050.000–1.250.000 đồng; chèo SUP hồ Tuyền Lâm nửa ngày khoảng 21 USD (≈550.000 đồng); gói 2 ngày 1 đêm có cắm trại từ khoảng 110 USD.'),
 ('Canyoning Đà Lạt giá bao nhiêu?','Đặt thẳng với đơn vị ở Đà Lạt thường từ khoảng 1.590.000–1.650.000 đồng/người (có nơi ghi 52–73 USD), gồm đón trả khách sạn, đồ bảo hộ, hướng dẫn viên, bữa trưa. Trang đặt tour quốc tế ghi cao hơn, khoảng 86–102 USD.'),
 ('Vượt thác Datanla có nguy hiểm không?','Đây là hoạt động mạo hiểm có rủi ro, nhưng các đơn vị uy tín có tập luyện trước, dây và đồ bảo hộ, hướng dẫn viên đi kèm từng chặng. Chặng “máy giặt” phụ thuộc mực nước nhiều nhất. Chọn đơn vị nhiều đánh giá tốt, nghe hướng dẫn và tránh ngày mưa lớn.'),
 ('Trẻ em bao nhiêu tuổi chơi canyoning Đà Lạt được?','Tùy đơn vị: thường từ 12 tuổi; có nơi nhận trẻ từ 7 tuổi đi cùng người lớn; có gói chỉ nhận từ 16 tuổi. Hỏi đúng gói trước khi đặt. Trẻ nhỏ hợp hơn với máng trượt Datanla hoặc chèo SUP.'),
 ('Không biết bơi có chơi canyoning được không?','Nhiều đơn vị vẫn nhận vì có áo phao và phần lớn vũng nước nông, nhưng nên báo trước với hướng dẫn viên; biết bơi cơ bản sẽ thoải mái hơn. Người sợ nước nặng nên chọn trekking hoặc SUP.'),
 ('Đi canyoning Đà Lạt mùa nào đẹp?','Mùa khô tháng 11 – tháng 4. Tháng 5 – tháng 10 mưa nhiều, nước thác mạnh, tour có thể bị hủy hoặc dời khi mưa lớn.'),
 ('Đi canyoning mặc gì?','Đồ bơi hoặc quần áo mau khô, áo thun, giày bám tốt chịu nước, mang theo khăn và bộ đồ khô để thay, kem chống nắng, túi chống nước cho điện thoại.'),
 ('Tour trekking Đà Lạt đi đâu?','Phổ biến nhất là núi Langbiang (khoảng 40 USD/ngày theo một đơn vị), đường rừng Bidoup – Núi Bà (1.150.000 đồng, gồm xe và bữa trưa), cung Tuyết Tinh Cốc – Lomburr 24–28 km, và gói 2 ngày 1 đêm lên đỉnh Bidoup cắm trại từ khoảng 2.650.000 đồng.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('thac-da-lat','Thác Đà Lạt: Datanla, Prenn, Pongour'),('nui-langbiang-da-lat','Núi Langbiang'),
        ('vuon-quoc-gia-bidoup-nui-ba','Vườn quốc gia Bidoup – Núi Bà'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm'),('tour-san-may-da-lat','Tour săn mây Đà Lạt'),
        ('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Vinpearl – Da Lat canyoning (giá, thời lượng, hotline 4 đơn vị)','https://vinpearl.com/en/da-lat-canyoning'),
       ('Vietnamtourism – Canyoning ở Đà Lạt: thác Datanla, giá cả, đơn vị tổ chức và an toàn (cập nhật 17/11/2026)','https://www.vietnamtourism.com/vi/canyoning-o-da-lat-thac-datanla-gia-ca-don-vi-to-chuc'),
       ('Highland Sport Travel – danh sách tour phiêu lưu và giá','https://www.highlandsporttravel.com/tour/adventure'),
       ('Highland Sport Travel – tour canyoning','https://highlandsporttravel.com/tour/canyoning'),
       ('Vietnam Booking Center – Da Lat Canyoning & 1500M Zipline at Datanla Falls','https://www.vietnambookingcenter.com/tour/tnk-2026-da-lat-canyoning-1500m-zipline-at-datanla-falls-ttv21'),
       ('Civitatis – Canyoning in Da Lat','https://www.civitatis.com/en/da-lat/canyoning'),
       ('Local Vietnam – Canyoning in Dalat','https://localvietnam.com/blog/canyoning-dalat/'),
       ('Wanderlog – trang địa điểm (dữ liệu Google) của các đơn vị trong danh sách','https://wanderlog.com/place/details/423546')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Canyoning vượt thác Datanla khoảng 1,59–2,85 triệu đ/người, trekking Langbiang – Bidoup khoảng 1,05–1,25 triệu, SUP hồ Tuyền Lâm từ khoảng 550.000 đ; độ tuổi, mùa đi, an toàn, đơn vị.',
            link_from=['tour-da-lat-1-ngay','thac-da-lat','tour-san-may-da-lat'],
            plan_old='- [ ] tour-mao-hiem-da-lat – canyoning Datanla, trekking, kayak: giá, an toàn',
            plan_new='- [x] tour-mao-hiem-da-lat – "tour mạo hiểm đà lạt" (phụ: canyoning đà lạt giá, vượt thác datanla có nguy hiểm không, trẻ em mấy tuổi, không biết bơi, mùa nào, mặc gì, trekking đi đâu) (20/12/2026) – giá từ trang Highland Sport Travel, Vinpearl, Vietnam Booking Center, Civitatis (12/2026); danh bạ 5 đơn vị lấy số liệu Google qua Wanderlog (chưa mở Google Maps trực tiếp): vòng Chrome nên kiểm lại; đã sửa giá canyoning sai trong bài thac-da-lat (vi + en)')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-4-ngay-3-dem/index.html">Tour Đà Lạt 4 ngày 3 đêm</a></h3><p>Tour ghép từ TP.HCM khoảng 2,39–3,99 triệu đ/người, tour đón tại Đà Lạt, sân bay; so với tự túc.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour mạo hiểm Đà Lạt</a></h3><p>Canyoning vượt thác Datanla khoảng 1,59–2,85 triệu đ/người, trekking Langbiang – Bidoup, SUP hồ Tuyền Lâm.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm C
    a = ' và <a href="../tour-da-lat-4-ngay-3-dem/index.html">tour Đà Lạt 4 ngày 3 đêm</a>.</p>'
    b = a + '\n<p>Thích vận động: <a href="../tour-mao-hiem-da-lat/index.html">tour mạo hiểm Đà Lạt – canyoning vượt thác Datanla, trekking, chèo SUP, kayak</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-da-lat-4-ngay-3-dem/index.html">Tour Đà Lạt 4 ngày 3 đêm</a></h3><p>Tour ghép từ TP.HCM đi xe khoảng 2.390.000–3.990.000 đ/người tùy khách sạn; tour đón tại Đà Lạt hoặc sân bay khoảng 2.250.000–6.090.000 đ; lịch trình mẫu, trẻ em.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Tour mạo hiểm Đà Lạt</a></h3><p>Canyoning vượt thác Datanla khoảng 1.590.000–2.850.000 đ/người, trekking Langbiang – Bidoup khoảng 1,05–1,25 triệu, SUP – kayak hồ Tuyền Lâm, độ tuổi, an toàn.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
