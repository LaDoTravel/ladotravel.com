import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'ho-da-mi'; DATE = '2026-12-20'
H1 = 'Hồ Đa Mi – “vịnh Hạ Long” giữa núi rừng xã La Dạ: hồ Hàm Thuận, đảo Tề Thiên, thác Chín Tầng, mùa trái cây và đường đi'
TITLE = 'Hồ Đa Mi 2026: đảo Tề Thiên, thác, mùa trái cây, đường đi | LaDo'
DESC = ('Hồ Đa Mi và hồ Hàm Thuận ở xã La Dạ, Lâm Đồng (Hàm Thuận Bắc, Bình Thuận cũ): cách Phan Thiết khoảng 60 km, du thuyền ra đảo Tề Thiên, '
        'thác Chín Tầng, Sương Mù, mùa sầu riêng, măng cụt, đường đi, lưu ý chọn đơn vị có phép.')
LEDE = ('<strong>Hồ Đa Mi</strong> là hồ thủy điện trên sông La Ngà, nằm cạnh hồ Hàm Thuận lớn hơn, thuộc <strong>xã La Dạ, tỉnh Lâm Đồng</strong> '
        '(trước 7/2025 là xã Đa Mi và xã La Dạ, huyện Hàm Thuận Bắc, Bình Thuận). Lòng hồ có hàng chục hòn đảo nhỏ phủ vườn sầu riêng, bơ, măng cụt, '
        'xung quanh là núi rừng và các thác như Chín Tầng, Sương Mù – vì vậy báo chí hay gọi đây là “tiểu vịnh Hạ Long” giữa đại ngàn. '
        'Nơi này cách trung tâm Phan Thiết khoảng 60 km, hợp với khách muốn đổi gió khỏi biển Mũi Né một ngày, hoặc đi vào đúng mùa trái cây chín.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Hồ Đa Mi có gì?'),('t3','Mùa trái cây và lễ hội'),('t4','Giá vé, dịch vụ'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Đường đi'),('t7','Lưu ý an toàn'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Vùng hồ Hàm Thuận – Đa Mi, xã La Dạ, tỉnh Lâm Đồng (xã Đa Mi + xã La Dạ, huyện Hàm Thuận Bắc, Bình Thuận cũ – Nghị quyết 1671/NQ-UBTVQH15)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 60 km về phía tây bắc trung tâm Phan Thiết cũ (Tạp chí Công Thương 2024, MIA.vn); khoảng 170 km từ TP.HCM (Tạp chí Công Thương)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – vùng hồ nằm giữa cung Bảo Lộc và Phan Thiết theo quốc lộ 55</td></tr>
<tr><td>Diện tích hồ</td><td>Hồ Đa Mi khoảng 700 ha, hồ Hàm Thuận khoảng 2.520 ha (Tạp chí Công Thương 2024); riêng hồ Hàm Thuận có khoảng 50 đảo nhỏ và 9 đảo lớn (Báo Lâm Đồng)</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – vùng hồ không có cổng vé chung; giá du thuyền, cắm trại do từng đơn vị báo</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức (tùy đơn vị tổ chức tour, nhà vườn)</td></tr>
<tr><td>Nên dành</td><td>Một ngày nếu đi từ Phan Thiết; một đêm cắm trại hoặc ngủ lại nếu muốn ngắm bình minh trên hồ</td></tr>
<tr><td>Mùa đẹp</td><td>Tháng 11 – 2 mùa khô, ít mưa (MIA.vn); khoảng tháng 4 – 7 là mùa sầu riêng, măng cụt, chôm chôm chín (Tạp chí Công Thương 4/2026, 7/2026)</td></tr>
</tbody></table></div>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=H%E1%BB%93+%C4%90a+Mi+L%C3%A2m+%C4%90%E1%BB%93ng" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: hồ là hồ nhân tạo của thủy điện, nhưng núi rừng, đảo, thác và vườn cây xung quanh giữ được vẻ hoang sơ; dịch vụ du lịch còn ít và đơn giản.</p>
<h2 id="t2">Hồ Đa Mi có gì?</h2><ul>
<li><strong>Lòng hồ nhiều đảo:</strong> hồ Hàm Thuận có khoảng 50 đảo nhỏ và 9 đảo lớn; mùa mưa nước dâng, nhiều đảo nhỏ ngập hơn 3/4 diện tích (Báo Lâm Đồng). Các đảo lớn trồng sầu riêng, bơ, măng cụt, mắc-ca, xoài, chuối.</li>
<li><strong>Đảo Tề Thiên:</strong> đảo được giới thiệu nhiều nhất, rộng hơn 4 ha, có thể cắm trại qua đêm, câu cá, nướng cá; ngoài ra còn các đảo Đôi, Xương Rắn, Bàn Tay Phật (Báo Lâm Đồng).</li>
<li><strong>Du thuyền, SUP, câu cá:</strong> báo chí 2024–2026 nhắc du thuyền ngắm lòng hồ, chèo SUP, câu cá, ca nô; Khu du lịch Đa Mi (Công ty CP Phát triển du lịch Đa Mi) giới thiệu thêm camping, trekking, vượt thác, tiệc nướng trên đảo Tề Thiên (Tạp chí Công Thương 2024).</li>
<li><strong>Thác trong rừng:</strong> thác Sương Mù (cao gần 100 m theo Tạp chí Công Thương), thác Chín Tầng, thác Mây Bay và nhiều thác nhỏ. Đường vào thác là đường rừng – nên đi cùng người địa phương hoặc tour, không tự vào sâu.</li>
<li><strong>Bình minh và sương sớm:</strong> buổi sáng mặt hồ thường có sương, là lúc săn ảnh đẹp nhất (Báo Lâm Đồng).</li>
<li><strong>Ẩm thực bản địa:</strong> lẩu cá tầm, gà nướng cơm lam, rượu cần (Báo Lâm Đồng 8/2026).</li>
</ul>
<h2 id="t3">Mùa trái cây và lễ hội</h2><ul>
<li><strong>Vườn cây ăn trái:</strong> xã La Dạ có nhiều vườn sầu riêng, bơ, măng cụt, vú sữa, chôm chôm; khách có thể vào vườn hái và ăn tại chỗ (Báo Lâm Đồng 8/2026, Tạp chí Công Thương 4/2026).</li>
<li><strong>Mùa chín:</strong> dịp nghỉ lễ cuối tháng 4 là mùa vú sữa, chôm chôm, sầu riêng; đầu tháng 7 sầu riêng, măng cụt vẫn chín rộ (Tạp chí Công Thương 2026). Năm khác có thể sớm hoặc muộn – hỏi nhà vườn trước khi đi.</li>
<li><strong>Lễ hội trái cây:</strong> năm 2026 xã tổ chức Lễ hội trái cây xã La Dạ lần thứ I (Báo Lâm Đồng). Chưa có lịch chính thức cho năm 2027.</li>
<li>Giá trái cây ăn tại vườn, mua mang về do từng nhà vườn báo; chưa có bảng giá chung.</li>
</ul>
<h2 id="t4">Giá vé, dịch vụ</h2><ul>
<li><strong>Không có vé chung:</strong> vùng hồ không phải một khu có cổng; chi phí là tiền thuyền, cắm trại, ăn uống, vào vườn – do từng đơn vị báo. Các bài báo 2024–2026 LaDo Travel tìm được <strong>không nêu giá</strong>, nên bài này không ghi con số.</li>
<li><strong>Tour ghép:</strong> một số công ty lữ hành ở TP.HCM, Phan Thiết có tour hồ Đa Mi 2 ngày 1 đêm (thường ghép chùa, vườn trái cây) – hỏi rõ đã gồm thuyền, áo phao, ăn uống, chỗ ngủ chưa.</li>
<li><strong>Chọn đơn vị có phép:</strong> năm 2023 báo Thanh Niên đưa tin một khu du lịch tự phát trên hồ thủy điện Đa Mi (thôn Đaguri) xây nhà nổi, chạy ca nô thu tiền mà không có giấy phép, ca nô thiếu điều kiện an toàn. Trước khi đặt, hỏi đơn vị về giấy phép kinh doanh, phương tiện có đăng kiểm và áo phao.</li>
</ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Tháng 11 – 2 (mùa khô):</strong> ít mưa, đường đèo dễ đi, trời trong – hợp cắm trại, săn bình minh (MIA.vn).</li>
<li><strong>Tháng 4 – 7 (mùa trái cây):</strong> vườn chín rộ, nhiều khách tìm về dịp nghỉ lễ; trời có thể có mưa chiều.</li>
<li><strong>Mùa mưa:</strong> mực nước hồ dâng, nhiều đảo nhỏ bị ngập, đường đất trơn – thác đẹp nhưng đi lại khó hơn.</li>
<li><strong>Giờ đẹp:</strong> sáng sớm có sương trên mặt hồ; chiều muộn nắng dịu cho ảnh đảo và núi.</li>
</ul>
<h2 id="t6">Đường đi</h2><ul>
<li><strong>Từ Phan Thiết:</strong> đi theo ĐT22 (tên gọi theo nguồn trước sáp nhập) qua quốc lộ 55 rồi đi tiếp tới vùng hồ, khoảng 60 km; có đoạn đèo quanh co, nên chạy chậm (MIA.vn).</li>
<li><strong>Từ Bảo Lộc, Đà Lạt:</strong> đi quốc lộ 55 từ Bảo Lộc xuống hướng Phan Thiết; Báo Lâm Đồng cho biết đảo Tề Thiên có thể đi đường bộ từ phía Bảo Lộc. Chưa có số km chính thức – xem đường trên Google Maps trước khi đi. Đi từ Đà Lạt nên kết hợp chuyến <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc</a> hoặc <a href="../lich-trinh-da-lat-mui-ne-5-ngay/index.html">Đà Lạt – Mũi Né</a>.</li>
<li><strong>Phương tiện:</strong> xe máy, ô tô riêng thuận nhất; cần xe có tài xế thì xem <a href="../thue-xe-o-to-da-lat/index.html">thuê xe ô tô Đà Lạt</a>.</li>
</ul>
<h2 id="t7">Lưu ý an toàn</h2><ul>
<li><strong>Mặc áo phao</strong> suốt thời gian trên thuyền, ca nô, SUP; không bơi tự do giữa hồ thủy điện – nước sâu và mực nước thay đổi.</li>
<li><strong>Không vào sâu rừng một mình</strong>, nhất là đường lên thác; đi cùng người địa phương hoặc tour (MIA.vn).</li>
<li><strong>Đèo quanh co:</strong> chạy chậm, đi ban ngày; xem thêm <a href="../di-deo-doc-da-lat-an-toan/index.html">cách đi đèo dốc an toàn</a>.</li>
<li><strong>Cắm trại:</strong> chỉ cắm ở nơi đơn vị hoặc chủ đảo cho phép; mang đèn pin, sạc dự phòng, thuốc chống côn trùng, kem chống nắng; dọn sạch rác trước khi về.</li>
<li><strong>Mùa mưa:</strong> xem thời tiết, tránh lên thác khi mưa lớn vì đá trơn, nước lên nhanh.</li>
</ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Đảo Tề Thiên, thác Chín Tầng, thác Sương Mù</strong> – ngay trong vùng hồ, đi bằng thuyền hoặc đường rừng theo tour; chưa có số km chính thức.</li>
<li><strong>Trung tâm Phan Thiết</strong> – khoảng 60 km về phía đông nam. Xem <a href="../phan-thiet-thuoc-tinh-nao/index.html">Phan Thiết thuộc tỉnh nào sau sáp nhập</a>.</li>
<li><strong>Suối Tiên Mũi Né</strong> – lội suối giữa vách cát; khoảng 76 – 78 km (ước lượng: 60 km tới Phan Thiết cộng 16 – 18 km tới suối). Xem <a href="../suoi-tien-mui-ne/index.html">suối Tiên Mũi Né</a>.</li>
<li><strong>Bảo Lộc</strong> – đồi chè, thác Đambri; nối với vùng hồ bằng quốc lộ 55 (chưa có số km chính thức). Xem <a href="../bao-loc-co-gi-choi/index.html">Bảo Lộc có gì chơi</a> và <a href="../thac-dambri-bao-loc/index.html">thác Đambri</a>.</li>
</ul>
'''
FAQ = [
 ('Hồ Đa Mi ở đâu, thuộc xã nào sau sáp nhập?','Hồ Đa Mi và hồ Hàm Thuận thuộc xã La Dạ, tỉnh Lâm Đồng. Từ 1/7/2025, xã Đa Mi và xã La Dạ (huyện Hàm Thuận Bắc, Bình Thuận) được nhập thành xã La Dạ theo Nghị quyết 1671/NQ-UBTVQH15; Bình Thuận nay thuộc Lâm Đồng.'),
 ('Hồ Đa Mi cách Phan Thiết bao xa?','Khoảng 60 km về phía tây bắc trung tâm Phan Thiết cũ, đi theo hướng quốc lộ 55 với một đoạn đèo quanh co. Từ TP.HCM khoảng 170 km.'),
 ('Đi hồ Đa Mi có mất vé không?','Vùng hồ không có cổng vé chung. Chi phí là tiền thuyền, cắm trại, ăn uống, vào vườn trái cây do từng đơn vị báo; chưa có bảng giá chính thức.'),
 ('Hồ Đa Mi có gì chơi?','Du thuyền ngắm lòng hồ nhiều đảo, cắm trại và câu cá trên đảo Tề Thiên, chèo SUP, ngắm bình minh, lên thác Chín Tầng, Sương Mù cùng người địa phương, hái sầu riêng, măng cụt tại vườn.'),
 ('Nên đi hồ Đa Mi tháng mấy?','Tháng 11–2 là mùa khô, dễ đi và cắm trại. Khoảng tháng 4–7 là mùa sầu riêng, măng cụt, chôm chôm chín. Mùa mưa nước dâng, nhiều đảo nhỏ bị ngập.'),
 ('Thác Đa Mi có còn không, thác nào đáng đi?','Các bài báo 2024–2026 giới thiệu thác Sương Mù (cao gần 100 m), thác Chín Tầng, thác Mây Bay trong vùng rừng quanh hồ. Đường vào là đường rừng, nên đi cùng người địa phương hoặc tour.'),
 ('Từ Đà Lạt đi hồ Đa Mi được không?','Được, đi qua Bảo Lộc rồi theo quốc lộ 55 xuống hướng Phan Thiết; chưa có số km chính thức. Nên ghép vào chuyến Bảo Lộc hoặc Đà Lạt – Mũi Né nhiều ngày thay vì đi về trong ngày.'),
]
READ = [('mui-ne-co-gi-choi','Mũi Né có gì chơi'),('phan-thiet-thuoc-tinh-nao','Phan Thiết thuộc tỉnh nào'),('suoi-tien-mui-ne','Suối Tiên Mũi Né'),
        ('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('ho-ta-dung','Hồ Tà Đùng'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày')]
SRC = [('Thư viện Pháp luật – Xã La Dạ sau sáp nhập (NQ 1671/NQ-UBTVQH15: nhập xã Đa Mi và xã La Dạ thành xã La Dạ, từ 1/7/2025)','https://thuvienphapluat.vn/phap-luat/xa-la-da-huyen-ham-thuan-bac-binh-thuan-cu-sau-sap-nhap-doi-thanh-gi-ten-moi-cua-xa-la-da-tu-017202-250332.html'),
       ('Báo Lâm Đồng – Đánh thức tiềm năng du lịch sinh thái ở La Dạ (8/2026: hồ Hàm Thuận – Đa Mi, thác Chín Tầng, Sương Mù, vườn trái cây, lễ hội trái cây lần I năm 2026, ẩm thực)','https://baolamdong.vn/danh-thuc-tiem-nang-du-lich-sinh-thai-o-la-da-461088.html'),
       ('Báo Lâm Đồng – Mùa hè chiêm ngưỡng vẻ đẹp trên hồ Hàm Thuận – Đa Mi (6/2023: khoảng 50 đảo nhỏ, 9 đảo lớn, đảo Tề Thiên hơn 4 ha, cắm trại, câu cá)','https://baolamdong.vn/mua-he-chiem-nguong-ve-dep-tren-ho-ham-thuan-da-mi-365497.html'),
       ('Tạp chí Công Thương – Khu du lịch Đa Mi: “Viên ngọc xanh” giữa vùng đất cát (4/2024: cách Phan Thiết 60 km, TP.HCM 170 km, hồ Đa Mi 700 ha, Hàm Thuận 2.520 ha, các thác)','https://tapchicongthuong.vn/khu-du-lich-da-mi---vien-ngoc-xanh--giua-vung-dat-cat-120129.htm'),
       ('Tạp chí Công Thương – Đa Mi (La Dạ) đón cơ hội từ kỳ nghỉ dài (7/2026: sầu riêng, măng cụt chín rộ, du thuyền, SUP)','https://tapchicongthuong.vn/da-mi--la-da--don-co-hoi-tu-ky-nghi-dai--mua-sau-rieng--mang-cut-chin-hut-khach-ve-mien-xanh-530786.htm'),
       ('Tạp chí Công Thương – Khách đổ về Đa Mi (La Dạ) dịp nghỉ lễ (4/2026: vú sữa, chôm chôm, sầu riêng)','https://tapchicongthuong.vn/khach-do-ve-da-mi--la-da--dip-nghi-le-7-ngay-508981.htm'),
       ('MIA.vn – Vẻ đẹp hồ Đa Mi (2024: cách Phan Thiết khoảng 60 km, đường đi, mùa khô tháng 11–2, lưu ý)','https://mia.vn/cam-nang-du-lich/ve-dep-ho-da-mi-binh-thuan-16786'),
       ('Thanh Niên – Khu du lịch không phép “mọc” trên hồ thủy điện Đa Mi (7/2023)','https://thanhnien.vn/binh-thuan-khu-du-lich-khong-phep-moc-tren-ho-thuy-dien-da-mi-185230714150055651.htm')]
ABOUT = {"@type":"TouristAttraction","name":"Hồ Đa Mi – hồ Hàm Thuận","address":"Xã La Dạ, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Hồ thủy điện nhiều đảo ở xã La Dạ (Hàm Thuận Bắc cũ), cách Phan Thiết khoảng 60 km: đảo Tề Thiên, thác Chín Tầng, Sương Mù, mùa sầu riêng – măng cụt, đường đi, lưu ý chọn đơn vị có phép.',
  link_from=['mui-ne-co-gi-choi','phan-thiet-thuoc-tinh-nao','bao-loc-co-gi-choi'],
  plan_old='34. [ ] Thác Đa Mi',
  plan_new='34. [x] Hồ Đa Mi – hồ Hàm Thuận (thay cho "Thác Đa Mi") – /blog/ho-da-mi/ (đăng 20/12/2026; xã La Dạ theo NQ 1671 – Đa Mi + La Dạ cũ; không có vé chung, báo chí 2024–2026 không nêu giá → không ghi số; cách Phan Thiết 60 km theo 2 nguồn; khoảng cách Đà Lạt/Bảo Lộc chưa chính thức; nhắc tin khu du lịch không phép 2023; TN 4)')
print('broken:', check_links())
