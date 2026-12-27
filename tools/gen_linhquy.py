# Cụm "DU LỊCH LÂM ĐỒNG" – từ khóa: chùa Linh Quy Pháp Ấn (cổng trời Bảo Lộc). Link về trang chủ (du lịch Lâm Đồng) + bài trụ.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'chua-linh-quy-phap-an-bao-loc'; DATE = '2026-12-27'
H1 = 'Chùa Linh Quy Pháp Ấn – cổng trời Bảo Lộc: đường đi, giờ săn mây, lưu ý khi đến'
TITLE = 'Chùa Linh Quy Pháp Ấn: cổng trời Bảo Lộc, đường đi, giờ săn mây'
DESC = ('Chùa Linh Quy Pháp Ấn trên đồi 45, xã Bảo Lâm 3, Lâm Đồng (Lộc Thành cũ), cách trung tâm Bảo Lộc khoảng 20–25 km: '
        'cổng trời nhìn ra biển mây, không bán vé, đường đi theo quốc lộ 55, giờ săn mây, mùa đẹp và lưu ý khi vào chùa.')
def L(s, n): return f'<a href="../{s}/index.html">{n}</a>'
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus('Chùa Linh Quy Pháp Ấn Lâm Đồng')
LEDE = ('<strong>Chùa Linh Quy Pháp Ấn</strong> là ngôi chùa trên đỉnh đồi 45 (núi Quy Ô), nay thuộc <strong>xã Bảo Lâm 3, tỉnh Lâm Đồng</strong> '
        '(trước 7/2025 là thôn 4, xã Lộc Thành, huyện Bảo Lâm). Nơi đây nổi tiếng với <strong>“cổng trời”</strong> bằng gỗ nhìn ra thung lũng – '
        'sáng sớm mùa khô, mây phủ kín bên dưới, nên được xem là điểm săn mây đẹp nhất quanh Bảo Lộc. '
        'Chùa không bán vé; bài này gom đường đi, giờ nên đến và những điều cần giữ khi vào nơi tu tập.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Chùa Linh Quy Pháp Ấn có gì?'),('t3','Vé, giờ đến'),('t4','Đường đi'),
       ('t5','Giờ săn mây, mùa đẹp'),('t6','Lưu ý khi đến'),('t7','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = f'''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Đồi 45 (núi Quy Ô), xã Bảo Lâm 3, tỉnh Lâm Đồng (địa chỉ cũ: thôn 4, xã Lộc Thành, huyện Bảo Lâm; theo Nghị quyết 1671/NQ-UBTVQH15, xã Lộc Thành và xã Lộc Nam nhập thành xã Bảo Lâm 3)</td></tr>
<tr><td>Cách trung tâm Bảo Lộc</td><td>Khoảng 20–25 km theo quốc lộ 55 (VietNamNet ghi khoảng 20 km, Viet Nam News ghi khoảng 25 km)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Khoảng 113–123 km (Vinpearl, MIA.vn), hơn 2–3 giờ xe – nên ngủ lại Bảo Lộc, không hợp đi về trong ngày</td></tr>
<tr><td>Giá vé</td><td>Không bán vé (Vinpearl ghi miễn phí, khách có thể tùy tâm công đức)</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức – các bài giới thiệu chỉ ghi chùa đón khách từ sáng sớm</td></tr>
<tr><td>Nên dành</td><td>Khoảng 1,5–2 giờ (lên dốc, ngắm mây, đi quanh khuôn viên)</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô, khoảng tháng 11 – tháng 6 năm sau (các nguồn ghi lệch nhau đôi chút); giờ đẹp nhất là bình minh</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>Chùa nằm trong cụm điểm Bảo Lộc của bài {L("dia-diem-du-lich-lam-dong","30 địa điểm du lịch Lâm Đồng")}. LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: cảnh chính là đồi núi và biển mây tự nhiên, khuôn viên là công trình chùa.</p>
<h2 id="t2">Chùa Linh Quy Pháp Ấn có gì?</h2><ul>
<li><strong>Cổng trời:</strong> cổng gỗ kiểu cổng torii Nhật Bản đứng ở mép đồi, nhìn thẳng ra núi rừng. Vinpearl mô tả có 3 cánh cổng hướng về 3 phía; đây là chỗ đông người chụp ảnh nhất, nhất là lúc mặt trời lên sau biển mây.</li>
<li><strong>Biển mây và hoàng hôn:</strong> sáng sớm mùa khô, mây đọng dưới thung lũng nên chùa như nổi trên mây; chiều tối nhìn hoàng hôn từ khu Quán Chiếu Đường (Viet Nam News).</li>
<li><strong>Khuôn viên chùa:</strong> chính điện, tượng Phật Thích Ca Mâu Ni, giảng đường am Pháp Ấn, Quán Chiếu Đường, thư viện, Tam giải thoát môn và các tịnh thất trên sườn núi (VinWonders, MIA.vn). Kiến trúc pha nét chùa Việt xưa với phong cách Nhật, nhiều gỗ và hàng rào gỗ cũ.</li>
<li><strong>Bãi đá trắng:</strong> khu sỏi đá trắng trong khuôn viên là nơi không được bước vào – chỉ đứng ngoài ngắm.</li>
<li><strong>Lịch sử ngắn:</strong> theo Vinpearl và MIA.vn, khoảng 15 năm trước ngọn núi còn hoang sơ; một vị sư lên đây lập chùa và mất hơn một thập kỷ xây dựng mới hoàn thiện như bây giờ.</li>
</ul>
<h2 id="t3">Vé, giờ đến</h2><ul>
<li><strong>Vé:</strong> không bán vé. Muốn góp thì bỏ vào hòm công đức, tùy tâm.</li>
<li><strong>Giờ:</strong> chưa có giờ mở cửa chính thức. Nên đến từ sáng sớm để săn mây và về trước khi trời tối – đây là nơi tu tập, không phải khu du lịch.</li>
<li><strong>Ăn uống:</strong> VinWonders ghi chùa có món chay nhưng ngày đông khách có thể không kịp phục vụ; nên ăn sáng hoặc mua đồ ăn, nước uống ở chợ Lộc Thành trên đường đi.</li>
<li><strong>Gửi xe:</strong> ô tô không lên được đoạn cuối, phải gửi ở khu vực dưới chân đồi (MIA.vn). Chưa có thông tin chính thức về phí gửi xe.</li>
</ul>
<h2 id="t4">Đường đi</h2><p>Hướng dẫn dưới đây theo MIA.vn và VinWonders; nên mở Google Maps điểm “Chùa Linh Quy Pháp Ấn” để đi cho chắc.</p><ul>
<li><strong>Từ trung tâm Bảo Lộc:</strong> theo đường Trần Phú (quốc lộ 20) tới ngã ba Đại Bình, rẽ vào quốc lộ 55 hướng Lộc Thành. Qua chợ Lộc Thành, đi thẳng qua cầu Đa Trăng; tới ngã ba gần chùa Niết Bàn thì rẽ phải, rồi theo đường nhỏ lên đồi.</li>
<li><strong>Đoạn cuối dốc và hẹp:</strong> nên đi xe số, tay lái vững. Ngại thì gửi xe dưới chân đồi rồi đi xe ôm của người dân (MIA.vn 2023 ghi khoảng 20.000 đ, VinWonders 2025 ghi khoảng 30.000 đ/người) hoặc đi bộ – một phóng viên VietNamNet đi bộ từ chân đồi lên mất khoảng 30 phút.</li>
<li><strong>Từ Đà Lạt:</strong> khoảng 113–123 km theo quốc lộ 20 qua Di Linh xuống Bảo Lộc rồi rẽ quốc lộ 55. Tự đi thì xem {L("thue-xe-da-lat","thuê xe Đà Lạt")} và {L("di-deo-doc-da-lat-an-toan","đi đèo dốc an toàn")}.</li>
<li><strong>Từ TP.HCM:</strong> lên Bảo Lộc khoảng 180–190 km theo quốc lộ 20, ngủ một đêm ở Bảo Lộc rồi đi săn mây sáng hôm sau. Chi phí chuyến Bảo Lộc 2 ngày 1 đêm có ở bài {L("du-lich-lam-dong-tu-tuc","du lịch Lâm Đồng tự túc")}.</li>
<li><strong>Đi tối, đi sớm:</strong> xuất phát lúc trời còn tối thì đi chậm, bật đèn, mang áo ấm; đường đồi vùng Lộc Thành sương mù dày vào sáng sớm.</li>
</ul>
<h2 id="t5">Giờ săn mây, mùa đẹp</h2><ul>
<li><strong>Giờ:</strong> có mặt trước bình minh, khoảng 5:00–6:00, là lúc mây còn dày và nắng đầu ngày chiếu qua cổng trời. Từ trung tâm Bảo Lộc nên đi khoảng 4:30. Chiều muộn thì ngắm hoàng hôn, ít mây hơn.</li>
<li><strong>Mùa:</strong> mùa khô, khoảng tháng 11 – tháng 6 năm sau (Vinpearl), MIA.vn ghi tháng 12 – tháng 6. Sáng sau một đêm trời quang, ít gió thường dễ có mây hơn.</li>
<li><strong>Mùa mưa:</strong> mây vẫn có nhưng dễ gặp mưa, đường dốc trơn; nên mang áo mưa và hỏi thời tiết trước. Xem thêm các điểm khác ở bài {L("san-may-da-lat","săn mây Đà Lạt")}.</li>
<li>Mây là hiện tượng tự nhiên, không hôm nào chắc chắn có – nên chừa thêm một buổi sáng dự phòng nếu đi xa tới đây chủ yếu để săn mây.</li>
</ul>
<h2 id="t6">Lưu ý khi đến</h2><ul>
<li><strong>Đây là nơi tu tập:</strong> mặc kín đáo (không váy ngắn, áo hở), nói nhỏ, không nói tục, giữ yên lặng ở khu chính điện.</li>
<li><strong>Bỏ dép khi vào khu cổng trời</strong> theo quy định của chùa (VinWonders); không bước vào bãi đá trắng và các khu có biển cấm.</li>
<li><strong>Chụp ảnh nhẹ nhàng:</strong> không chen lấn ở cổng trời, không bật loa, không dùng chân máy chắn lối đi; hỏi trước khi chụp các thầy hay khu thờ tự.</li>
<li><strong>Giữ vệ sinh:</strong> mang rác xuống, không bẻ cây, không khắc tên.</li>
<li><strong>Mang áo khoác, giày đế bám:</strong> sáng sớm trên đồi lạnh và ẩm, lối đi trơn sau mưa.</li>
<li><strong>Ngày lễ, cuối tuần</strong> khách khá đông; muốn yên tĩnh thì đi ngày thường.</li>
</ul>
<h2 id="t7">Đi kèm gần đó</h2><ul>
<li><strong>Núi Đại Bình</strong> – cùng xã Bảo Lâm 3, nằm phía nam Bảo Lộc, cách trung tâm khoảng 11–12 km; ngã ba Đại Bình là chỗ rẽ vào quốc lộ 55 trên đường lên chùa. Xem {L("nui-dai-binh-bao-loc","núi Đại Bình Bảo Lộc")}.</li>
<li><strong>Hồ Nam Phương</strong> – hồ lớn giữa Phường 1 Bảo Lộc, cách trung tâm khoảng 2 km; tiện đi dạo khi về lại thành phố sau buổi săn mây. Xem {L("ho-nam-phuong-bao-loc","hồ Nam Phương Bảo Lộc")}.</li>
<li><strong>Thác Đambri</strong> – cách trung tâm Bảo Lộc khoảng 18 km theo đường Lý Thái Tổ (khác hướng với chùa); hợp đi buổi trưa sau khi săn mây. Xem {L("thac-dambri-bao-loc","thác Đambri Bảo Lộc")}.</li>
<li><strong>Đồi chè Tâm Châu</strong> – trên đường từ trung tâm đi thác Đambri, ghép chung một buổi. Xem {L("doi-che-tam-chau-bao-loc","đồi chè Tâm Châu")}.</li>
</ul>
<p>Gợi ý một ngày: 5:00 săn mây ở chùa → ăn sáng ở Bảo Lộc → trưa thác Đambri, đồi chè Tâm Châu → chiều hồ Nam Phương. Thêm điểm khác ở bài {L("bao-loc-co-gi-choi","Bảo Lộc có gì chơi")}; tổng quan các vùng, món ăn, mùa đẹp ở trang <a href="../../index.html">du lịch Lâm Đồng</a>.</p>
'''
FAQ = [
 ('Chùa Linh Quy Pháp Ấn ở đâu, thuộc xã nào?','Chùa ở đồi 45 (núi Quy Ô), nay thuộc xã Bảo Lâm 3, tỉnh Lâm Đồng. Địa chỉ cũ là thôn 4, xã Lộc Thành, huyện Bảo Lâm; xã Lộc Thành và Lộc Nam đã nhập thành xã Bảo Lâm 3 từ 1/7/2025.'),
 ('Chùa Linh Quy Pháp Ấn cách Bảo Lộc bao xa?','Khoảng 20–25 km từ trung tâm Bảo Lộc theo quốc lộ 55, qua chợ Lộc Thành và cầu Đa Trăng.'),
 ('Vào chùa Linh Quy Pháp Ấn có mất vé không?','Không bán vé. Khách có thể tùy tâm công đức. Chưa có thông tin chính thức về phí gửi xe hay xe ôm lên dốc.'),
 ('Mấy giờ nên đến cổng trời Linh Quy Pháp Ấn để săn mây?','Khoảng 5:00–6:00 sáng, trước bình minh; từ trung tâm Bảo Lộc nên xuất phát khoảng 4:30. Mùa khô (khoảng tháng 11 – tháng 6) dễ có mây hơn.'),
 ('Ô tô có lên tận chùa được không?','Không. Đoạn cuối dốc và hẹp, ô tô phải gửi dưới chân đồi; từ đó đi bộ (khoảng 30 phút) hoặc đi xe ôm của người dân.'),
 ('Đi chùa Linh Quy Pháp Ấn cần lưu ý gì?','Mặc kín đáo, nói nhỏ, bỏ dép khi vào khu cổng trời, không bước vào bãi đá trắng hay khu có biển cấm, mang rác xuống và mang áo ấm vì sáng sớm lạnh.'),
 ('Từ Đà Lạt đi chùa Linh Quy Pháp Ấn được không?','Được nhưng xa, khoảng 113–123 km. Muốn săn mây lúc bình minh thì nên ngủ lại Bảo Lộc một đêm.'),
]
READ = [('bao-loc-co-gi-choi','Bảo Lộc có gì chơi'),('nui-dai-binh-bao-loc','Núi Đại Bình Bảo Lộc'),('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),
        ('san-may-da-lat','Săn mây Đà Lạt'),('dia-diem-du-lich-lam-dong','30 địa điểm du lịch Lâm Đồng'),('du-lich-lam-dong-tu-tuc','Du lịch Lâm Đồng tự túc')]
SRC = [('VinWonders – Chùa Linh Quy Pháp Ấn (17/7/2025: đồi 45, xã Bảo Lâm 3; các công trình; đường đi qua chợ Lộc Thành, cầu Đa Trăng, chùa Niết Bàn; xe ôm khoảng 30.000 đ/người; lưu ý trang phục, món chay)','https://vinwonders.com/vi/bai-viet-du-lich/chua-linh-quy-phap-an/'),
       ('VinWonders – Cổng trời chùa Linh Quy Pháp Ấn (30/7/2025: bỏ dép khi vào khu cổng trời, bình minh và hoàng hôn)','https://vinwonders.com/vi/wonderpedia/news/cong-troi-chua-linh-quy-phap-an/'),
       ('Vinpearl – Chùa Linh Quy Pháp Ấn (18/12/2024: núi Quy Ô, miễn phí, 3 cánh cổng kiểu torii, mùa tháng 11 – 6, cách Đà Lạt khoảng 113 km)','https://vinpearl.com/vi/chua-linh-quy-phap-an'),
       ('MIA.vn – Linh Quy Pháp Ấn (7/11/2025: thôn 4, Lộc Thành, Bảo Lâm; mùa tháng 12 – 6; không vào bãi đá trắng)','https://mia.vn/cam-nang-du-lich/chua-linh-quy-phap-an-19576'),
       ('MIA.vn – Đường đi đến chùa Linh Quy Pháp Ấn (26/9/2023: đường đi từ Bảo Lộc, ô tô gửi dưới chân đồi, xe ôm khoảng 20.000 đ, cách Đà Lạt khoảng 123 km)','https://mia.vn/cam-nang-du-lich/tim-duong-di-den-chua-linh-quy-phap-an-check-in-cong-troi-ao-dieu-6281'),
       ('VietNamNet – Finding the heaven gate (1/2017: xã Lộc Thành, khoảng 20 km từ Bảo Lộc, đi bộ lên khoảng 30 phút)','https://vietnamnet.vn/en/finding-the-heaven-gate-E170785.html'),
       ('Viet Nam News – A pagoda in the clouds, a sunset for the soul (5/2017: khoảng 25 km từ Bảo Lộc, cổng gỗ kiểu Nhật, hoàng hôn)','https://vietnamnews.vn/life-style/376178/a-pagoda-in-the-clouds-a-sunset-for-the-soul.html'),
       ('Thư viện Pháp luật – Xã Bảo Lâm 3 hình thành từ xã Lộc Thành và Lộc Nam (Nghị quyết 1671/NQ-UBTVQH15, khoản 30)','https://thuvienphapluat.vn/hoi-dap-phap-luat/xa-bao-lam-3-tinh-lam-dong-gom-nhung-xa-phuong-nao-hinh-thanh-tu-172025-138074355.html')]
ABOUT = {"@type":"TouristAttraction","name":"Chùa Linh Quy Pháp Ấn","address":"Xã Bảo Lâm 3, Lâm Đồng"}
if __name__ == '__main__':
    build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
    publish(SLUG, DATE, H1,
      'Chùa Linh Quy Pháp Ấn – cổng trời Bảo Lộc trên đồi 45, xã Bảo Lâm 3 (Lộc Thành cũ), cách trung tâm Bảo Lộc khoảng 20–25 km: không bán vé, đường đi theo quốc lộ 55, giờ săn mây, mùa đẹp và lưu ý khi vào chùa.',
      link_from=['bao-loc-co-gi-choi','nui-dai-binh-bao-loc','thac-dambri-bao-loc','du-lich-lam-dong-tu-tuc'],
      plan_old='- [ ] chùa Linh Quy Pháp Ấn (cổng trời Bảo Lộc) – bài một địa điểm',
      plan_new='- [x] chùa Linh Quy Pháp Ấn – /blog/chua-linh-quy-phap-an-bao-loc/ (27/12/2026; xã Bảo Lâm 3 = Lộc Thành + Lộc Nam theo NQ 1671 khoản 30; không bán vé theo Vinpearl; giờ mở cửa chưa chính thức; cách Bảo Lộc 20–25 km nguồn lệch; TN 4)')
    print('broken:', check_links())
