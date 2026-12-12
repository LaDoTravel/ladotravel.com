import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, TU_LAI
SLUG = 'thue-xe-tu-lai-da-lat'; DATE = '2026-12-12'
H1 = 'Thuê xe tự lái Đà Lạt 2026 – giá từng dòng xe, thủ tục, đặt cọc, bảo hiểm và kinh nghiệm lái đèo'
TITLE = 'Thuê xe tự lái Đà Lạt 2026: giá theo dòng xe, thủ tục, cọc | LaDo'
DESC = ('Thuê xe tự lái Đà Lạt 2026: Kia Morning khoảng 600.000 đ/ngày, Vios khoảng 800.000 đ, Innova khoảng 800.000 đ, Fortuner khoảng 1 triệu; '
        'giấy tờ, đặt cọc, bảo hiểm, giờ nhận trả xe, giá Tết, đỗ xe, lái đèo và nơi thuê có nhiều đánh giá tốt.')
LEDE = ('<strong>Thuê xe tự lái Đà Lạt</strong> hợp với gia đình, nhóm bạn có người quen lái ô tô: tự do giờ giấc, chở được người lớn tuổi, trẻ nhỏ, không ngại mưa chiều. '
        'Giá tham khảo khoảng <strong>600.000–900.000 đồng/ngày</strong> với xe 4 chỗ và <strong>800.000–1.200.000 đồng/ngày</strong> với xe 7 chỗ, chưa gồm xăng. '
        'Bài này đi từng bước: chọn xe, giấy tờ, đặt cọc, kiểm tra xe khi nhận, bảo hiểm, lái đèo, đỗ xe và danh sách nơi thuê để gọi thẳng.')
TOC = [('t1','Giá thuê xe tự lái Đà Lạt theo dòng xe'),('t2','Giá dịp Tết, lễ'),('t3','Thủ tục và đặt cọc'),('t4','Kiểm tra xe khi nhận'),
       ('t5','Bảo hiểm và khi có va quẹt'),('t6','Kinh nghiệm lái đèo, đỗ xe ở Đà Lạt'),('t7','Tự lái hay thuê xe có tài xế?'),('t8','Nơi thuê xe tự lái ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Không có bằng lái ô tô? Xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a> hoặc <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a>. 📞 Cần liên hệ ngay? Xem <a href="#t8">nơi thuê xe tự lái</a>.</p>
<h2 id="t1">Giá thuê xe tự lái Đà Lạt theo dòng xe</h2>
<div class="tblwrap"><table><thead><tr><th>Dòng xe</th><th>Số chỗ</th><th>Giá/ngày (tham khảo)</th></tr></thead><tbody>
<tr><td>Kia Morning</td><td>4–5 chỗ</td><td>Khoảng 600.000 đồng</td></tr>
<tr><td>Toyota Altis</td><td>4–5 chỗ</td><td>Khoảng 700.000 đồng</td></tr>
<tr><td>Toyota Vios</td><td>4–5 chỗ</td><td>Khoảng 800.000 đồng</td></tr>
<tr><td>Ford Ranger (bán tải)</td><td>5 chỗ</td><td>Khoảng 900.000 đồng</td></tr>
<tr><td>Toyota Innova</td><td>7 chỗ</td><td>Khoảng 800.000 đồng</td></tr>
<tr><td>Toyota Fortuner</td><td>7 chỗ</td><td>Khoảng 1.000.000 đồng</td></tr>
<tr><td>Hyundai Santa Fe</td><td>7 chỗ</td><td>Khoảng 1.200.000 đồng</td></tr>
</tbody></table></div>
<p class="note">Giá theo bảng tham khảo trên trang rao vặt Muaban.net (mục cho thuê ô tô Đà Lạt, xem tháng 12/2026). Mỗi nơi tính khác nhau theo đời xe, số tự động hay số sàn, giao xe tận nơi hay không – hãy hỏi giá trọn gói.</p>
<p>Giá thường <strong>chưa gồm xăng</strong>, phí gửi xe, phí cầu đường khi đi xa. Một số nơi tính ngày thuê theo khung giờ (ví dụ khoảng 8:00–20:00) chứ không phải đủ 24 giờ, trả xe muộn bị phụ thu; có nơi tính theo số km. Hỏi rõ ba điều này trước khi chốt: <em>một ngày tính thế nào, có giới hạn km không, trả trễ tính bao nhiêu</em>.</p>
<p>Muốn xe êm, chạy phố: một số nơi có <strong>ô tô điện tự lái</strong> như VinFast VF3 – xem đơn vị ở <a href="#t8">danh sách bên dưới</a> và hỏi trước chỗ sạc gần nơi bạn ở.</p>

<h2 id="t2">Giá dịp Tết, lễ</h2>
<p>Dịp Tết giá xe tự lái tăng mạnh. Khảo sát của báo Tuổi Trẻ trước Tết 2026 (chung cả nước, không riêng Đà Lạt) cho thấy xe 4–5 chỗ như Vios, i10 từ khoảng 600.000–700.000 đồng/ngày lên <strong>1,2–1,5 triệu đồng/ngày</strong>; SUV, xe 7 chỗ như Fortuner, Santa Fe từ khoảng 800.000–1 triệu lên khoảng <strong>1,8–gần 2 triệu đồng/ngày</strong>. Đà Lạt là điểm đến đông khách dịp Tết, nên đặt sớm và hỏi rõ số ngày thuê tối thiểu. Xem thêm <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</p>

<h2 id="t3">Thủ tục và đặt cọc</h2>
<ul><li><strong>Bằng lái ô tô</strong> còn hạn: hạng B theo luật mới từ 1/1/2025; bằng B1, B2 cấp trước đó vẫn dùng theo quy định chuyển tiếp.</li>
<li><strong>Căn cước/CCCD</strong> chính chủ hoặc hộ chiếu. Nhiều nơi yêu cầu thêm giấy tờ xác minh nơi ở như sổ hộ khẩu, KT3 bản gốc hoặc tài khoản định danh VNeID.</li>
<li><strong>Đặt cọc:</strong> tiền mặt hoặc tài sản thế chấp – có nơi giữ xe máy của khách. Mức cọc tùy giá trị xe; luôn lấy biên nhận ghi rõ số tiền và điều kiện hoàn cọc.</li>
<li><strong>Hợp đồng:</strong> đọc kỹ phần giờ nhận trả, giới hạn km, phí trễ hạn, xăng (nhận đầy trả đầy hay trả bằng mức lúc nhận), và trách nhiệm khi xe bị phạt nguội trong thời gian thuê.</li>
<li><strong>Khách nước ngoài:</strong> cần giấy phép lái xe hợp lệ ở Việt Nam (IDP theo Công ước Viên 1968 kèm bằng gốc); nếu không, nên <a href="../thue-xe-o-to-da-lat/index.html">thuê xe có tài xế</a>.</li></ul>
<p>Lái ô tô mà không có bằng có thể bị phạt khoảng 18–20 triệu đồng theo Nghị định 168/2024 – và bảo hiểm thường không chi trả khi người lái không có bằng hợp lệ.</p>

<h2 id="t4">Kiểm tra xe khi nhận</h2>
<ol><li><strong>Quay video một vòng quanh xe</strong> (có tiếng nói ngày giờ), chụp cận các vết xước, móp có sẵn – gửi ngay cho chủ xe qua Zalo để lưu dấu thời gian.</li>
<li>Ghi <strong>mức xăng và số km</strong> trên đồng hồ.</li>
<li>Thử <strong>phanh, phanh tay, đèn pha, đèn sương mù, gạt mưa</strong> – rất cần ở Đà Lạt vì sương sáng sớm và mưa chiều.</li>
<li>Xem lốp (gai còn sâu, không phồng), có lốp dự phòng và đồ nghề.</li>
<li>Kiểm tra giấy tờ xe trong xe: đăng ký (hoặc bản sao có xác nhận theo quy định), đăng kiểm còn hạn, bảo hiểm bắt buộc.</li>
<li>Hỏi số điện thoại cứu hộ khi xe hỏng giữa đường.</li></ol>

<h2 id="t5">Bảo hiểm và khi có va quẹt</h2>
<ul><li><strong>Bảo hiểm bắt buộc</strong> (trách nhiệm dân sự) chỉ trả cho thiệt hại của người thứ ba, <em>không</em> trả cho chính chiếc xe bạn thuê.</li>
<li>Hỏi xe có <strong>bảo hiểm vật chất (thân vỏ)</strong> không và <strong>mức khấu trừ</strong> – khi va quẹt, khách thường phải chịu phần khấu trừ, phí sửa chữa nhỏ và tiền xe nằm xưởng (ngày xe không cho thuê được), tùy hợp đồng.</li>
<li>Khi có va chạm: dừng xe an toàn, chụp ảnh hiện trường, gọi ngay cho chủ xe trước khi tự thỏa thuận hay đưa xe đi sửa.</li></ul>

<h2 id="t6">Kinh nghiệm lái đèo, đỗ xe ở Đà Lạt</h2>
<ul><li><strong>Đèo Prenn</strong> (từ sân bay Liên Khương lên) đường rộng, dễ đi; <strong>đèo Mimosa</strong>, <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a> và <strong>đèo Khánh Lê</strong> (đi Nha Trang) nhiều cua gắt. Xuống dốc dài về số thấp (số L, B hoặc chế độ phanh động cơ), đừng đạp phanh liên tục kẻo nóng phanh.</li>
<li><strong>Sương mù sáng sớm:</strong> bật đèn sương mù hoặc đèn cốt, chạy chậm, không vượt ở khúc cua.</li>
<li><strong>Dốc trong phố:</strong> Đà Lạt có nhiều dốc đứng và đường một chiều; khi dừng giữa dốc nhớ kéo phanh tay, xe số sàn nên tập khởi hành ngang dốc trước.</li>
<li><strong>Đỗ xe:</strong> quanh <a href="../cho-dem-da-lat/index.html">chợ Đà Lạt</a> và <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a> rất khó tìm chỗ vào cuối tuần, buổi tối – gửi bãi có người trông, hỏi khách sạn có chỗ đỗ trước khi đặt phòng (xem <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>).</li>
<li><strong>Đường lên đồi săn mây</strong> như <a href="../doi-da-phu-da-lat/index.html">đồi Đa Phú</a> nhiều đoạn đất hẹp, dốc – ô tô thường đỗ dưới chân đồi rồi đi bộ; lên đỉnh Langbiang thì chuyển xe jeep.</li>
<li>Uống rượu bia thì không lái: mức phạt nồng độ cồn với ô tô rất nặng, có thể bị tước bằng.</li></ul>

<h2 id="t7">Tự lái hay thuê xe có tài xế?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Thuê xe tự lái</th><th>Xe có tài xế</th></tr></thead><tbody>
<tr><td>Giá</td><td>4 chỗ khoảng 600.000–900.000 đ/ngày, chưa xăng</td><td>7 chỗ city tour khoảng 1,2 triệu đ/ngày (chưa VAT)</td></tr>
<tr><td>Hợp với</td><td>Có bằng B, quen lái đèo, muốn đi đâu tùy ý</td><td>Không có bằng, ngại đèo, có người lớn tuổi</td></tr>
<tr><td>Rủi ro</td><td>Tự chịu va quẹt, phạt nguội, tìm chỗ đỗ</td><td>Tài xế quen đường và chỗ đỗ</td></tr>
</tbody></table></div>
<p>Xem bảng giá xe có tài xế, đưa đón sân bay, đi Nha Trang, Mũi Né trong bài <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>; gợi ý lịch trình 3 ngày bằng ô tô trong <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>

<h2 id="t8">Nơi thuê xe tự lái ở Đà Lạt</h2>
<p>Các đơn vị có nhiều đánh giá tốt trên Google Maps. Gọi hỏi dòng xe còn trống, giá trọn gói, tiền cọc và phí giao xe.</p>
''' + table(TU_LAI) + '''
<p>Muốn tìm thêm: mở Google Maps, gõ “thuê xe tự lái Đà Lạt”, lọc nơi có từ 4,5 sao và nhiều đánh giá gần đây, đọc cả đánh giá thấp để biết cách họ xử lý tiền cọc và va quẹt.</p>
'''
FAQ = [
 ('Thuê xe tự lái ở Đà Lạt giá bao nhiêu một ngày?','Giá tham khảo tháng 12/2026: Kia Morning khoảng 600.000 đồng, Toyota Vios khoảng 800.000 đồng, Toyota Innova khoảng 800.000 đồng, Fortuner khoảng 1 triệu đồng, Santa Fe khoảng 1,2 triệu đồng mỗi ngày, chưa gồm xăng và phí gửi xe.'),
 ('Thuê ô tô tự lái ở Đà Lạt cần giấy tờ gì?','Bằng lái ô tô hạng B (hoặc B1, B2 cũ) còn hạn, căn cước/CCCD hoặc hộ chiếu, nhiều nơi cần thêm giấy tờ xác minh nơi ở như hộ khẩu, KT3 hoặc VNeID, và tiền cọc hoặc tài sản thế chấp.'),
 ('Thuê xe tự lái Đà Lạt có phải đặt cọc không?','Có. Hầu hết nơi cho thuê yêu cầu đặt cọc tiền mặt hoặc tài sản (có nơi giữ xe máy của khách); mức cọc tùy giá trị xe. Nhớ lấy biên nhận ghi rõ điều kiện hoàn cọc.'),
 ('Thuê xe tự lái Đà Lạt dịp Tết giá bao nhiêu?','Khảo sát chung cả nước của báo Tuổi Trẻ trước Tết 2026: xe 4–5 chỗ khoảng 1,2–1,5 triệu đồng/ngày, SUV và xe 7 chỗ khoảng 1,8–gần 2 triệu đồng/ngày, cao hơn ngày thường khoảng 80%. Nên đặt sớm.'),
 ('Có thuê ô tô điện tự lái ở Đà Lạt được không?','Có. Một số đơn vị cho thuê ô tô điện tự lái như VinFast VF3; hỏi giá trực tiếp và hỏi trước chỗ sạc gần nơi ở.'),
 ('Lái ô tô ở Đà Lạt có khó không?','Đường phố nhiều dốc, đường một chiều, sương mù sáng sớm và mưa chiều; các đèo Mimosa, Tà Nung, Khánh Lê nhiều cua gắt. Nếu ít kinh nghiệm lái đèo, nên thuê xe có tài xế.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: xe có tài xế, đưa đón sân bay'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),
        ('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm')]
SRC = [('Muaban.net – Cho thuê ô tô Đà Lạt, bảng giá tham khảo (xem 12/2026)','https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong'),
       ('Tuổi Trẻ – Thuê xe tự lái dịp Tết không còn “sốt” (1/2026)','https://tuoitre.vn/thue-xe-tu-lai-dip-tet-khong-con-sot-gia-cao-khach-chan-chu-20260125231452888.htm'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát Google Maps 21/10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('MIA.vn – Thuê xe ô tô tự lái tại Đà Lạt: thủ tục, đặt cọc','https://mia.vn/cam-nang-du-lich/thue-xe-o-to-tu-lai-tai-da-lat-o-dau-uy-tin-1417'),
       ('MoMo – Mức phạt không có giấy phép lái xe theo Nghị định 168/2024','https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Giá từng dòng xe 2026 (Morning, Vios, Innova, Fortuner…), giấy tờ, đặt cọc, kiểm tra xe, bảo hiểm, giá Tết, lái đèo và đỗ xe – kèm nơi thuê để gọi thẳng.',
            link_from=['di-da-lat-bang-gi','lich-trinh-da-lat-3-ngay-2-dem'],
            plan_old='- [ ] thue-xe-tu-lai-da-lat – "thuê xe tự lái đà lạt" / "thuê ô tô đà lạt tự lái": giá từng dòng xe, thủ tục, cọc, bảo hiểm, đỗ xe, lái đèo (sau khi viết: rút gọn phần tự lái trong thue-xe-o-to-da-lat thành tóm tắt + link)',
            plan_new='- [x] thue-xe-tu-lai-da-lat – "thuê xe tự lái đà lạt" / "thuê ô tô đà lạt tự lái" (phụ: giá, giấy tờ, đặt cọc, Tết, ô tô điện, lái đèo) (12/12/2026) – đã rút gọn phần thủ tục tự lái trong thue-xe-o-to-da-lat thành tóm tắt + link')
print('broken:', check_links())
