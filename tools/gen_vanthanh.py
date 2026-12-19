import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'lang-hoa-van-thanh-da-lat'; DATE = '2026-12-12'
H1 = 'Làng hoa Vạn Thành Đà Lạt – làng hoa lớn nhất thành phố, đường đi, mùa hoa và lưu ý'
TITLE = 'Làng hoa Vạn Thành Đà Lạt: đường đi, mùa hoa, vé, lưu ý | LaDo'
DESC = ('Làng hoa Vạn Thành (phường Cam Ly) cách trung tâm Đà Lạt khoảng 3 km về phía tây, hơn 200 ha hoa hồng, cúc, đồng tiền. '
        'Đường đi, mùa đẹp, chuyện vé ở các vườn đón khách và cách tham quan lịch sự với nhà vườn.')
LEDE = ('<strong>Làng hoa Vạn Thành</strong> là làng trồng hoa lớn nhất Đà Lạt, nằm trên các triền đồi phía tây thành phố, cách trung tâm khoảng 3 km. '
        'Đây là nơi người dân sống và làm hoa thật – hàng trăm nhà kính, ruộng hoa bậc thang, xe chở hoa ra chợ mỗi sáng – chứ không phải khu vui chơi. '
        'Bài này giúp bạn biết nên xem gì, đi đường nào, mùa nào đẹp và cách tham quan mà không làm phiền nhà vườn.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Làng hoa Vạn Thành có gì?'),('t3','Đường đi'),('t4','Vé và giờ tham quan'),('t5','Mùa nào đẹp?'),('t6','Lưu ý khi tham quan'),('t7','Đi kết hợp gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Phường Cam Ly – Đà Lạt (trước đây là phường 5), quanh các đường Vạn Thành, Vạn Hạnh</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 3 km về phía tây</td></tr>
<tr><td>Quy mô</td><td>Hơn 200 ha, hơn 220 hộ trồng hoa (Báo Lâm Đồng, 11/2026)</td></tr>
<tr><td>Hoa chính</td><td>Hồng, cúc, đồng tiền, ly, cẩm chướng</td></tr>
<tr><td>Vé</td><td>Đường làng là đường công cộng; một số vườn mở cho khách chụp ảnh có thu phí – xem mục Vé</td></tr>
<tr><td>Đẹp nhất</td><td>Tháng 10 – 12 và mùa hoa Tết; buổi sáng 8:00 – 9:00</td></tr>
</tbody></table></div>
<p>LaDo Travel xếp Vạn Thành <strong>3/5 về thiên nhiên</strong>: đây là cảnh quan nông nghiệp – đồi hoa và nhà kính – không phải rừng hay thác. Nơi này hợp với người thích hoa, muốn xem hoa Đà Lạt được trồng ra sao và chụp ảnh những vườn hoa thật.</p>
<h2 id="t2">Làng hoa Vạn Thành có gì?</h2>
<ul><li><strong>Làng hoa lâu năm:</strong> đất ở đây được khai hoang từ những năm 1950, nhiều gia đình gốc Hà Nam vào lập làng. Năm 2012 Vạn Thành được công nhận làng nghề truyền thống, năm 2019 thành vùng sản xuất hoa ứng dụng công nghệ cao.</li>
<li><strong>Thủ phủ hoa hồng:</strong> Vạn Thành nổi tiếng nhất với hoa hồng – hồng nhung, hồng phấn, hồng vàng… nhiều giống mới được trồng trong nhà kính. Ngoài ra có cúc lưới, đồng tiền nhiều màu, ly, cẩm chướng.</li>
<li><strong>Đồi hoa bậc thang:</strong> làng nằm trên đồi dốc, ruộng hoa xếp bậc, đứng trên cao nhìn xuống là cả thung lũng mái nhà kính trắng xen những luống hoa ngoài trời.</li>
<li><strong>Vườn đón khách:</strong> vài nhà vườn làm khu chụp ảnh riêng có lối đi giữa luống hoa, có nơi kèm vườn dâu tây, cà chua, bí ngô; khách có thể mua hoa và nông sản tại vườn.</li>
<li><strong>Không khí làng nghề:</strong> sáng sớm người dân cắt hoa, bó hoa, xe tải chở hoa đi chợ và đi các tỉnh – đặc biệt nhộn nhịp những tuần trước Tết.</li></ul>
<h2 id="t3">Đường đi</h2>
<p>Từ trung tâm Đà Lạt (hồ Xuân Hương, chợ Đà Lạt), đi về <strong>hướng tây</strong> theo đường <strong>Hoàng Văn Thụ</strong> (qua khu thác Cam Ly), rồi rẽ vào các đường <strong>Vạn Thành, Vạn Hạnh</strong> – nhà kính bắt đầu hiện ra hai bên đường. Quãng đường khoảng 3 km, đi xe máy hoặc taxi chừng 10 – 15 phút. Đây cũng là hướng đi ra <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</p>
<ul><li>Đường nhựa tới làng; trong làng có nhiều đoạn dốc, hẻm nhỏ – xe ô tô lớn khó quay đầu.</li>
<li>Lưu sẵn bản đồ; làng rộng, nhiều nhánh đường. Muốn vào vườn đón khách thì tìm tên vườn cụ thể trên Google Maps hoặc hỏi người dân.</li></ul>
<h2 id="t4">Vé và giờ tham quan</h2>
<p>Vạn Thành là một <strong>làng có người ở</strong>, không phải một khu du lịch có một cổng chung. Đi dọc đường làng ngắm đồi hoa thì không mất vé. Phần lớn nhà kính là nơi sản xuất của từng gia đình và <strong>không mở cho khách</strong>.</p>
<p>Một số vườn làm riêng khu chụp ảnh cho khách và có thu phí. Các trang du lịch ghi giá rất khác nhau (từ khoảng 40.000 đến 100.000 đồng/người lớn) và ghi giờ mở khoảng 7:00 – 17:00, nhưng LaDo Travel <strong>chưa tìm được nguồn chính thức</strong> cho từng vườn. Hãy hỏi giá ngay ở cổng vườn trước khi vào; chỉ vào nơi có biển đón khách hoặc được chủ vườn mời.</p>
<h2 id="t5">Mùa nào đẹp?</h2>
<ul><li><strong>Tháng 10 – 12:</strong> mùa khô bắt đầu, trời trong; dã quỳ nở ven đồi, hoa trong làng nhiều nhất để chuẩn bị Tết. Dịp <a href="../festival-hoa-da-lat-2026/index.html">Festival Hoa Đà Lạt</a> hoa Vạn Thành cũng góp mặt ở các tiểu cảnh trung tâm.</li>
<li><strong>Trước Tết (tháng 12 – tháng 1 dương lịch):</strong> làng nhộn nhịp nhất, ruộng cúc, ly đồng loạt ra hoa. Xem thêm <a href="../da-lat-tet-2027/index.html">Đà Lạt Tết 2027</a>.</li>
<li><strong>Mùa mưa (tháng 5 – 10):</strong> vẫn có hoa vì phần lớn trồng trong nhà kính, nhưng đường dốc trơn và trời hay mưa chiều.</li>
<li><strong>Giờ đẹp:</strong> khoảng 8:00 – 9:00 sáng, nắng nhẹ, còn sương trên lá.</li></ul>
<h2 id="t6">Lưu ý khi tham quan</h2>
<ul><li><strong>Không tự ý vào nhà kính</strong>, không mở bạt, không chạm vào hoa đang trồng: hoa là sinh kế của nhà vườn, nhà kính dễ mang mầm bệnh từ bên ngoài vào.</li>
<li>Không giẫm lên luống, không hái hoa; ở vườn dâu, nhiều nơi phạt nếu hái dâu khi chưa được phép.</li>
<li>Không dừng xe giữa đường hẹp để chụp ảnh – xe chở hoa ra vào liên tục.</li>
<li>Đường trong làng dốc, nhiều bậc thang, có thể trơn: đi giày đế bám.</li>
<li>Muốn mua hoa, hỏi trực tiếp nhà vườn – thường rẻ và tươi hơn mua ở trung tâm.</li></ul>
<h2 id="t7">Đi kết hợp gần đó</h2>
<p>Vạn Thành nằm trên trục phía tây thành phố, có thể ghép thành một buổi:</p>
<ul><li><a href="../cao-nguyen-hoa-da-lat/index.html">Cao Nguyên Hoa</a> và <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest – Hoa Trong Rừng</a> trên đèo Tà Nung: rừng thông kết hợp vườn hoa, đi tiếp khoảng 10 – 15 km.</li>
<li><a href="../doi-du-sinh-da-lat/index.html">Đồi Du Sinh</a>: đồi săn mây cũng ở phường Cam Ly, hợp đi sáng sớm trước khi ghé làng hoa.</li>
<li><a href="../vuon-dau-tay-da-lat/index.html">Vườn dâu tây Đà Lạt</a>: tổng hợp các vườn dâu cho khách hái.</li></ul>
'''
FAQ = [
 ('Làng hoa Vạn Thành ở đâu?','Ở phường Cam Ly – Đà Lạt (trước đây là phường 5), cách trung tâm khoảng 3 km về phía tây, quanh các đường Vạn Thành và Vạn Hạnh. Đi theo đường Hoàng Văn Thụ về hướng đèo Tà Nung.'),
 ('Làng hoa Vạn Thành có mất vé không?','Đi dạo đường làng thì không mất vé. Một số vườn làm khu chụp ảnh riêng có thu phí, giá mỗi nơi khác nhau; hãy hỏi tại cổng vườn. Nhà kính sản xuất của người dân không mở cho khách.'),
 ('Làng hoa Vạn Thành trồng hoa gì?','Nổi tiếng nhất là hoa hồng, ngoài ra có cúc, đồng tiền, ly, cẩm chướng. Phần lớn được trồng trong nhà kính theo hướng công nghệ cao.'),
 ('Tháng mấy đi làng hoa Vạn Thành đẹp?','Đẹp nhất từ tháng 10 đến Tết: trời khô, dã quỳ nở và làng vào vụ hoa Tết. Nên đi buổi sáng khoảng 8:00–9:00.'),
 ('Làng hoa Vạn Thành và làng hoa Thái Phiên khác nhau thế nào?','Vạn Thành ở phía tây thành phố, quy mô lớn nhất, mạnh về hoa hồng. Thái Phiên ở phía đông bắc (phường Lâm Viên), là làng hoa lâu đời. Cả hai đều là làng sản xuất, nên tham quan nhẹ nhàng, tôn trọng nhà vườn.'),
]
READ = [('cao-nguyen-hoa-da-lat','Cao Nguyên Hoa Đà Lạt'),('the-florest-hoa-trong-rung-da-lat','The Florest – Hoa Trong Rừng'),('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),
        ('festival-hoa-da-lat-2026','Festival Hoa Đà Lạt 2026'),('vuon-dau-tay-da-lat','Vườn dâu tây Đà Lạt'),('da-lat-tet-2027','Đà Lạt Tết 2027')]
SRC = [('Báo Lâm Đồng – Làng hoa Vạn Thành góp hương sắc cho ngày hội lớn (22/11/2026)','https://baolamdong.vn/lang-hoa-van-thanh-gop-huong-sac-cho-ngay-hoi-lon-475049.html'),
       ('Nhân Dân – Làng hoa hối hả vào vụ Tết (08/01/2026)','https://nhandan.vn/lang-hoa-hoi-ha-vao-vu-tet-post935849.html'),
       ('VnExpress – Ba làng hoa nổi tiếng Đà Lạt','https://vnexpress.net/ba-lang-hoa-noi-tieng-da-lat-2919943.html'),
       ('VinWonders – Làng hoa Vạn Thành (giá vé vườn tham khảo)','https://vinwonders.com/vi/wonderpedia/news/lang-hoa-van-thanh/'),
       ('MIA.vn – Làng hoa Vạn Thành (lưu ý khi tham quan)','https://mia.vn/cam-nang-du-lich/lang-hoa-van-thanh-lac-vao-vuon-dia-duong-chon-da-lat-mong-mo-1355')]
ABOUT = {"@type":"TouristAttraction","name":"Làng hoa Vạn Thành","address":"Phường Cam Ly – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Làng trồng hoa lớn nhất Đà Lạt, cách trung tâm khoảng 3 km về phía tây: hồng, cúc, đồng tiền trên đồi bậc thang; đường đi, mùa đẹp, chuyện vé ở các vườn đón khách và cách tham quan không làm phiền nhà vườn.',
  link_from=['cao-nguyen-hoa-da-lat','the-florest-hoa-trong-rung-da-lat','deo-ta-nung-da-lat','da-lat-tet-2027'],
  plan_old='13. [ ] Làng hoa Vạn Thành', plan_new='13. [x] Làng hoa Vạn Thành – /blog/lang-hoa-van-thanh-da-lat/ (đăng 12/12/2026; phường Cam Ly; vé chỉ ở vài vườn đón khách, nguồn mâu thuẫn → không ghi giá chắc)')
print('broken:', check_links())
