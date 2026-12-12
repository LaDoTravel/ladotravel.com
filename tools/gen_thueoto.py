import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, XE_MAY, XE_DAP, O_TO, TOUR, THUE_DO, MAY_ANH
SLUG = 'thue-xe-o-to-da-lat'; DATE = '2026-12-12'
H1 = 'Thuê ô tô Đà Lạt 2026 – xe tự lái và xe có tài xế: giá theo ngày, đưa đón sân bay, đi Nha Trang, Mũi Né'
TITLE = 'Thuê xe ô tô Đà Lạt 2026: tự lái, có tài xế, giá theo ngày | LaDo'
DESC = ('Giá thuê ô tô Đà Lạt 2026: tự lái 4 chỗ khoảng 600.000–900.000 đ/ngày, 7 chỗ khoảng 800.000–1.200.000 đ; '
        'xe 7 chỗ có tài xế city tour khoảng 1,2 triệu/ngày, đưa đón sân bay Liên Khương, đi Nha Trang, Mũi Né, TP.HCM.')
LEDE = ('Đi Đà Lạt theo gia đình hay nhóm, ô tô là lựa chọn thoải mái nhất: không lo mưa chiều, không ngại đèo dốc, chở được người lớn tuổi và trẻ nhỏ. '
        'Bạn có thể <strong>thuê xe tự lái</strong> (4 chỗ khoảng 600.000–900.000 đồng/ngày) hoặc <strong>thuê xe kèm tài xế</strong> '
        '(xe 7 chỗ đi city tour khoảng 1,2 triệu đồng/ngày) – bài này so sánh hai cách, kèm giá đưa đón sân bay và đi tỉnh.')
TOC = [('t1','Tự lái hay có tài xế?'),('t2','Giá thuê xe tự lái'),('t3','Giá thuê xe có tài xế'),('t4','Phụ phí hay gặp'),
       ('t5','Thủ tục thuê xe tự lái'),('t6','Kinh nghiệm lái ô tô ở Đà Lạt'),('t7','Gợi ý lịch trình theo xe'),('t8','Danh sách đơn vị cho thuê ô tô'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tự lái hay có tài xế?</h2><p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. 📞 Cần liên hệ ngay? Xem <a href="#t8">danh sách đơn vị cho thuê ô tô kèm số điện thoại, Zalo</a>.</p>
<div class="tblwrap"><table><thead><tr><th></th><th>Xe tự lái</th><th>Xe có tài xế</th></tr></thead><tbody>
<tr><td>Hợp với</td><td>Người có bằng lái ô tô, quen lái đèo dốc</td><td>Gia đình, nhóm đông, người không có bằng hoặc ngại lái</td></tr>
<tr><td>Giá</td><td>Rẻ hơn, chưa gồm xăng, gửi xe</td><td>Cao hơn, thường đã gồm tài xế, xăng trong lịch trình</td></tr>
<tr><td>Tự do</td><td>Đi đâu, mấy giờ tùy ý</td><td>Theo lịch đã thỏa thuận, quá giờ tính thêm</td></tr>
<tr><td>Rủi ro</td><td>Tự chịu trách nhiệm va quẹt, phạt nguội</td><td>Tài xế quen đường, biết chỗ đỗ xe</td></tr>
</tbody></table></div>
<p class="note">Giá trong bài tổng hợp từ các trang cho thuê xe và cẩm nang cập nhật năm 2026, chỉ để tham khảo; nhiều báo giá chưa gồm VAT. Dịp lễ, Tết giá cao hơn – hỏi rõ trước khi đặt.</p>

<h2 id="t2">Giá thuê xe tự lái ở Đà Lạt</h2>
<div class="tblwrap"><table><thead><tr><th>Loại xe</th><th>Giá/ngày (tham khảo)</th></tr></thead><tbody>
<tr><td>4 chỗ (Kia Morning, Vios, Accent…)</td><td>Khoảng 600.000–900.000 đồng</td></tr>
<tr><td>7 chỗ (Innova, Xpander, Fortuner…)</td><td>Khoảng 800.000–1.200.000 đồng</td></tr>
</tbody></table></div>
<p>Giá thường tính theo ngày 24 giờ, giới hạn số km mỗi ngày (vượt thì tính thêm), chưa gồm xăng, phí gửi xe và phí cầu đường nếu đi xa. Cuối tuần và lễ Tết xe hay hết, nên đặt trước vài ngày.</p>

<h2 id="t3">Giá thuê xe có tài xế</h2>
<div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Xe 7 chỗ</th><th>Xe 16 chỗ</th></tr></thead><tbody>
<tr><td>City tour trọn ngày trong Đà Lạt</td><td>Khoảng 1.200.000 đồng</td><td>Khoảng 1.300.000–1.800.000 đồng</td></tr>
<tr><td>Đưa đón sân bay Liên Khương (1 chiều)</td><td>Khoảng 400.000–450.000 đồng</td><td>Khoảng 800.000–900.000 đồng</td></tr>
<tr><td>Đà Lạt – Nha Trang (1 chiều)</td><td>Khoảng 2.000.000–2.200.000 đồng</td><td>Khoảng 2.500.000–2.800.000 đồng</td></tr>
<tr><td>Đà Lạt – Mũi Né (1 chiều)</td><td>Khoảng 2.100.000–2.300.000 đồng</td><td>Hỏi giá</td></tr>
<tr><td>Đà Lạt – TP.HCM (1 chiều)</td><td>Khoảng 3.700.000–4.200.000 đồng</td><td>Khoảng 4.500.000–4.800.000 đồng</td></tr>
</tbody></table></div>
<p>Các mức trên theo một bảng giá tham khảo cập nhật tháng 5/2026, <strong>chưa gồm 10% VAT</strong>. Xe 45 chỗ cho đoàn đông city tour trọn ngày khoảng 3,7–4,6 triệu đồng. Nhiều nhà xe cũng có xe 4 chỗ, giá thấp hơn xe 7 chỗ.</p>

<h2 id="t4">Phụ phí hay gặp</h2>
<ul><li><strong>Quá giờ:</strong> city tour thường tính đến khoảng 17 giờ; quá giờ khoảng 100.000 đồng/giờ với xe nhỏ, 200.000 đồng/giờ với xe lớn.</li>
<li><strong>Đón ở xa trung tâm</strong> (trên khoảng 5 km): có nơi cộng thêm 100.000–200.000 đồng mỗi lượt.</li>
<li><strong>Buổi tối, lễ Tết:</strong> thường có phụ thu – hỏi rõ trước.</li>
<li>Vé tham quan, ăn uống của khách và tài xế: hỏi đã gồm hay chưa (city tour riêng thường <em>không</em> gồm vé).</li></ul>

<h2 id="t5">Thủ tục thuê xe tự lái</h2>
<ul><li><strong>Bằng lái ô tô</strong> còn hạn (theo luật mới từ 1/1/2025 là hạng B; bằng B1, B2 cấp trước đó vẫn dùng theo quy định chuyển tiếp).</li>
<li><strong>Căn cước/CCCD</strong> hoặc hộ chiếu, một số nơi cần thêm giấy tờ xác minh như sổ hộ khẩu/VNeID.</li>
<li><strong>Đặt cọc</strong> tiền mặt hoặc tài sản (xe máy, giấy tờ) – mức cọc tùy nơi, nhớ lấy biên nhận.</li>
<li>Ký hợp đồng, chụp ảnh, quay video quanh xe, ghi mức xăng và số km lúc nhận.</li>
<li>Hỏi rõ <strong>bảo hiểm</strong>: xe có bảo hiểm vật chất không, khi va quẹt khách chịu bao nhiêu.</li>
<li>Khách nước ngoài cần bằng lái hợp lệ ở Việt Nam (IDP theo Công ước Viên 1968 kèm bằng gốc); nếu không, nên thuê xe có tài xế.</li></ul>
<p>Không có bằng lái ô tô mà vẫn lái có thể bị phạt khoảng 18–20 triệu đồng theo Nghị định 168/2024.</p>

<h2 id="t6">Kinh nghiệm lái ô tô ở Đà Lạt</h2>
<ul><li><strong>Đèo:</strong> Prenn (từ sân bay Liên Khương lên) dễ đi; Mimosa, Tà Nung, Khánh Lê (đi Nha Trang) nhiều cua gắt – xuống dốc về số thấp, đừng giữ phanh liên tục.</li>
<li><strong>Sương mù sáng sớm và mưa chiều</strong>: bật đèn, chạy chậm, giữ khoảng cách.</li>
<li><strong>Đỗ xe trong trung tâm</strong> (quanh chợ Đà Lạt, hồ Xuân Hương) khá khó vào cuối tuần – hỏi khách sạn chỗ đỗ, gửi bãi có người trông.</li>
<li><strong>Đường lên đồi săn mây</strong> nhiều đoạn đất hẹp, ô tô thường phải đỗ xa rồi đi bộ hoặc chuyển xe jeep.</li>
<li>Đường nội ô nhiều dốc, nhiều đường một chiều – mở bản đồ dẫn đường và chú ý biển báo.</li></ul>

<h2 id="t7">Gợi ý lịch trình theo xe</h2>
<ul><li><strong>Ngày 1 – phía nam:</strong> <a href="../thac-da-lat/index.html">thác Datanla</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>, Thiền viện Trúc Lâm, tối dạo <a href="../cho-dem-da-lat/index.html">chợ đêm</a>.</li>
<li><strong>Ngày 2 – phía đông:</strong> <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a> buổi sáng, <a href="../ga-da-lat/index.html">ga Đà Lạt</a> và tàu Trại Mát, làng hoa.</li>
<li><strong>Ngày 3 – phía bắc:</strong> <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a>, làng Cù Lần, trên đường về ghé vườn dâu.</li></ul>
<p>Xem lịch trình chi tiết trong <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>. Đi 1–2 người thì <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> rẻ hơn nhiều.</p>
<h2 id="t8">Danh sách đơn vị cho thuê ô tô</h2>
''' + '<p>Liên hệ trực tiếp để hỏi loại xe, giá trọn gói và phụ phí.</p>' + table(O_TO) + '''
'''
FAQ = [
 ('Thuê xe tự lái ở Đà Lạt giá bao nhiêu?','Theo các trang cho thuê xe cập nhật năm 2026, xe 4 chỗ khoảng 600.000–900.000 đồng/ngày, xe 7 chỗ khoảng 800.000–1.200.000 đồng/ngày, chưa gồm xăng và phí gửi xe. Lễ, Tết giá cao hơn.'),
 ('Thuê xe 7 chỗ có tài xế đi city tour Đà Lạt bao nhiêu?','Một bảng giá tham khảo tháng 5/2026 ghi khoảng 1.200.000 đồng cho city tour trọn ngày (chưa gồm VAT), xe 16 chỗ khoảng 1.300.000–1.800.000 đồng. Quá giờ thường tính thêm khoảng 100.000 đồng/giờ với xe nhỏ.'),
 ('Đưa đón sân bay Liên Khương về Đà Lạt bằng xe riêng giá bao nhiêu?','Khoảng 400.000–450.000 đồng một chiều với xe 7 chỗ và 800.000–900.000 đồng với xe 16 chỗ (giá tham khảo 2026, chưa gồm VAT).'),
 ('Thuê xe tự lái ở Đà Lạt cần giấy tờ gì?','Bằng lái ô tô còn hạn, căn cước/CCCD hoặc hộ chiếu, và đặt cọc theo yêu cầu của nơi cho thuê. Nên ký hợp đồng, chụp ảnh xe và hỏi rõ bảo hiểm trước khi nhận.'),
 ('Thuê xe riêng đi Đà Lạt – Nha Trang hay Mũi Né giá bao nhiêu?','Giá tham khảo tháng 5/2026 với xe 7 chỗ: Đà Lạt – Nha Trang khoảng 2,0–2,2 triệu đồng, Đà Lạt – Mũi Né khoảng 2,1–2,3 triệu đồng một chiều, chưa gồm VAT.'),
]
READ = [('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('di-da-lat-bang-gi','Đi Đà Lạt bằng gì?'),('lich-trinh-da-lat-mui-ne-5-ngay','Lịch trình Đà Lạt – Mũi Né 5 ngày'),
        ('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm'),('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?')]
SRC = [('LocalVietnam – Thuê xe có tài xế Đà Lạt: giá và lựa chọn (5/2026)','https://localvietnam.com/?p=129087'),
       ('Muaban.net – Thuê xe tự lái Đà Lạt','https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong'),
       ('Vietnamtourism – Danh bạ cho thuê xe Đà Lạt (khảo sát 10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat'),
       ('MoMo – Mức phạt không có giấy phép lái xe theo Nghị định 168/2024','https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77'),
       ('Vietcetera – Người nước ngoài và giấy phép lái xe quốc tế 1968','https://vietcetera.com/en/why-many-foreigners-ride-illegally-in-vietnam-without-realizing-it')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv: publish(SLUG, DATE, H1, 'Xe tự lái 4–7 chỗ và xe có tài xế: giá theo ngày 2026, đưa đón sân bay Liên Khương, đi Nha Trang, Mũi Né, phụ phí và thủ tục.',
        link_from=['di-da-lat-bang-gi','lich-trinh-da-lat-mui-ne-5-ngay','o-dau-khi-di-da-lat'])
