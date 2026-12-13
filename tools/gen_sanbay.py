import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, O_TO
SLUG = 'san-bay-lien-khuong-ve-da-lat'; DATE = '2026-12-13'
H1 = 'Sân bay Liên Khương về Đà Lạt 2026 – bao nhiêu km, mất bao lâu, đi đường nào; taxi, Grab, xe đưa đón, xe buýt giá bao nhiêu'
TITLE = 'Sân bay Liên Khương về Đà Lạt 2026: bao xa, taxi, Grab, xe buýt | LaDo'
DESC = ('Sân bay Liên Khương về Đà Lạt 2026: khoảng 30 km, 35–50 phút qua cao tốc Liên Khương – Prenn; xe đưa đón 4 chỗ khoảng 250.000–330.000 đ, '
        'taxi khoảng 250.000–400.000 đ, Grab có khu nhận cuốc tại sân bay, xe buýt rẻ nhưng ít chuyến – cách chọn và nơi đặt xe.')
LEDE = ('<strong>Sân bay Liên Khương về Đà Lạt</strong> khoảng <strong>30 km</strong>, đi ô tô mất chừng <strong>35–50 phút</strong> theo cao tốc Liên Khương – Prenn. '
        'Sân bay nằm ở xã Đức Trọng (Lâm Đồng) và đã đón khách trở lại từ <strong>19/8/2026</strong> sau hơn 5 tháng sửa đường băng. Bài này so sánh xe đưa đón đặt trước, '
        'taxi, Grab và xe buýt: giá 2026, đón ở đâu, đi đường nào, và chiều ngược lại từ Đà Lạt ra sân bay nên đi lúc mấy giờ.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Sân bay Liên Khương về Đà Lạt bằng gì? Giá từng loại xe'),('t3','Bao nhiêu km, mất bao lâu, đi đường nào?'),
       ('t4','Xe buýt sân bay: còn chạy không?'),('t5','Từ Đà Lạt ra sân bay Liên Khương'),('t6','Kinh nghiệm khi xuống máy bay'),
       ('t7','Nơi liên hệ xe đưa đón sân bay'),('t8','Ghé trên đường từ sân bay'),('hoi-dap','Hỏi đáp')]
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=S%C3%A2n+bay+Li%C3%AAn+Kh%C6%B0%C6%A1ng+L%C3%A2m+%C4%90%E1%BB%93ng'
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../di-da-lat-bang-gi/index.html">Đi Đà Lạt bằng gì? – máy bay, xe khách, tự lái</a>. Xem thêm: <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt có tài xế</a>, <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt – so sánh mọi loại xe</a>, <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Cảng hàng không quốc tế Liên Khương, xã Đức Trọng, Lâm Đồng (thị trấn Liên Nghĩa, huyện Đức Trọng cũ)</td></tr>
<tr><td>Tình trạng</td><td>Khai thác trở lại từ 19/8/2026 sau đợt sửa đường băng, đường lăn (đóng từ 4/3/2026); vẫn dùng nhà ga cũ</td></tr>
<tr><td>Cách trung tâm Đà Lạt</td><td>Khoảng 28–30 km, ô tô khoảng 35–50 phút</td></tr>
<tr><td>Đường về</td><td>Cao tốc Liên Khương – Prenn rồi đèo Prenn vào thành phố (cao tốc cấm xe máy)</td></tr>
<tr><td>Giá tham khảo (1 chiều)</td><td>Xe đưa đón đặt trước 4 chỗ khoảng 250.000–330.000 đ · taxi khoảng 250.000–400.000 đ · Grab, Xanh SM khoảng 250.000–450.000 đ · xe buýt khoảng 20.000–40.000 đ</td></tr>
<tr><td>Giờ chạy xe</td><td>Xe đặt trước, taxi: theo giờ chuyến bay; xe buýt: chỉ ban ngày (các nguồn ghi khác nhau, khoảng đến 18:00–19:00)</td></tr>
</tbody></table></div>
<p><a href="''' + MAPS + '''" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>

<h2 id="t2">Sân bay Liên Khương về Đà Lạt bằng gì? Giá từng loại xe</h2>
<div class="tblwrap"><table><thead><tr><th>Cách đi (1 chiều)</th><th>Giá tham khảo 2026</th><th>Hợp với ai</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Xe đưa đón đặt trước (đón tận sảnh, trả tận khách sạn)</td><td>4 chỗ khoảng 250.000–330.000 đ; 7 chỗ khoảng 300.000–390.000 đ; 16 chỗ khoảng 700.000–900.000 đ – thường đã gồm phí đường, phí sân bay</td><td>Gia đình, nhóm, đến tối muộn, nhiều hành lý</td><td>Lâm Đồng Tours (8/2026), LocalVietnam (5/2026)</td></tr>
<tr><td>Xe khách sạn sắp xếp</td><td>Khoảng 400.000–600.000 đ</td><td>Muốn đỡ phải tự tìm xe</td><td>Vietnamtourism (10/2026)</td></tr>
<tr><td>Taxi tại quầy sân bay</td><td>Khoảng 250.000–400.000 đ (xe 4 chỗ), có thể cộng phí trạm thu phí</td><td>Không đặt xe trước</td><td>LocalVietnam (5/2026), Let's Fly Travel (8/2026)</td></tr>
<tr><td>Grab, Xanh SM (đặt qua ứng dụng)</td><td>Khoảng 250.000–290.000 đ + phí đường (LocalVietnam); khoảng 350.000–450.000 đ (Vietnamtourism)</td><td>Quen dùng ứng dụng, muốn biết giá trước</td><td>LocalVietnam (5/2026), Vietnamtourism (10/2026)</td></tr>
<tr><td>Xe ôm</td><td>Khoảng 150.000–200.000 đ</td><td>Đi một mình, ít đồ, trời khô</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Xe buýt</td><td>Khoảng 20.000–40.000 đ/người</td><td>Đi một mình ban ngày, ít hành lý</td><td>LocalVietnam (5/2026), Let's Fly Travel (8/2026)</td></tr>
</tbody></table></div>
<p class="note">Giá chỉ để tham khảo, tổng hợp từ các nguồn trong bảng; các nguồn ghi chênh nhau khá nhiều, giờ cao điểm, lễ Tết, đêm muộn thường cao hơn. Hỏi rõ giá đã gồm phí cầu đường, phí vào sân bay chưa trước khi lên xe.</p>
<ul><li><strong>Xe đưa đón đặt trước</strong> là cách nhẹ đầu nhất: tài xế cầm bảng tên chờ ở sảnh đến, chở thẳng về khách sạn. Một số nơi cho chờ miễn phí khoảng 60 phút tính từ giờ hạ cánh thực tế (Lâm Đồng Tours, 8/2026) – hỏi rõ khi đặt, phòng chuyến bay trễ.</li>
<li><strong>Taxi:</strong> dùng quầy hoặc hàng taxi chính thức gần cửa ra sảnh đến, không đi theo người chào mời bên trong nhà ga (LocalVietnam, 5/2026). Hỏi giá trọn gói hoặc yêu cầu bật đồng hồ trước khi đi.</li>
<li><strong>Grab:</strong> từ ngày 8/1/2026, Grab có khu xếp hàng nhận cuốc tại sân bay Liên Khương; tài xế đón khách ở vị trí quy định theo hướng dẫn của nhân viên điều phối (Grab, 1/2026). Giá tuyến sân bay – Đà Lạt là giá cố định một chiều, chưa gồm phí cầu đường và phí sân bay (Grab, 5/2025). Cài ứng dụng, liên kết thẻ trước khi bay.</li></ul>

<h2 id="t3">Bao nhiêu km, mất bao lâu, đi đường nào?</h2>
<p>Sân bay cách trung tâm Đà Lạt khoảng <strong>28–30 km</strong>. Ô tô thường đi <strong>cao tốc Liên Khương – Prenn</strong>, hết cao tốc thì qua <strong>đèo Prenn</strong> ngắn vào thành phố; mất khoảng 35–50 phút, xe buýt khoảng 60–70 phút vì dừng dọc đường.</p>
<ul><li><strong>Đèo Prenn</strong> là đèo cửa ngõ, dễ đi so với các đèo khác quanh Đà Lạt, đã thông xe sau đợt mở rộng, sửa chữa. Vào mùa mưa, sương mù chiều tối vẫn nên đi chậm.</li>
<li><strong>Xe máy không được đi cao tốc</strong> Liên Khương – Prenn (MoMo); nếu tự chạy xe máy từ sân bay, đi theo quốc lộ 20 và đọc kỹ <a href="../di-deo-doc-da-lat-an-toan/index.html">cách đi đèo dốc an toàn</a>.</li>
<li>Muốn tự lái ô tô từ sân bay: nhiều nơi <a href="../thue-xe-tu-lai-da-lat/index.html">cho thuê xe tự lái</a> giao xe tại sân bay – hỏi phí giao nhận khi đặt.</li></ul>

<h2 id="t4">Xe buýt sân bay: còn chạy không?</h2>
<p>Đây là điểm nhiều bài viết cũ ghi sai. Trước đây có xe buýt sân bay của Phương Trang (FUTA) chở khách từ sảnh đến về trung tâm; theo LocalVietnam (cập nhật 5/2026), xe này <strong>đã ngưng từ năm 2023</strong> và chưa chạy lại. Một vài trang khác vẫn ghi có “xe trung chuyển” khoảng 60.000–80.000 đ/người, nhưng không nêu tên đơn vị – nên hỏi quầy thông tin ở sảnh đến hoặc khách sạn trước, đừng trông vào xe này.</p>
<ul><li><strong>Xe buýt thường:</strong> xe tuyến Đức Trọng – Đà Lạt dừng trên quốc lộ 20, trước quán cà phê La 1988, cách nhà ga khoảng <strong>1,2 km đi bộ</strong>; giá khoảng 20.000 đ, chạy đến khoảng 18:00 (LocalVietnam, 5/2026). Ở chiều Đà Lạt đi, Vexere ghi tuyến xuất phát từ số 1 Lê Thị Hồng Gấm, khoảng 5:30–19:00, 15–30 phút/chuyến (1/2026).</li>
<li>Hợp với người đi một mình, ít đồ, đến ban ngày. Kéo vali 1,2 km dọc quốc lộ thì không nên – lúc đó taxi hoặc Grab đáng tiền hơn.</li>
<li>Sau khi sân bay mở lại, ngành giao thông Lâm Đồng cho biết sẽ rà soát việc kết nối sân bay – trung tâm Đà Lạt, nâng chất lượng các tuyến buýt, taxi, xe hợp đồng (Dân Trí, 8/2026). Có tuyến mới, LaDo sẽ cập nhật.</li></ul>

<h2 id="t5">Từ Đà Lạt ra sân bay Liên Khương</h2>
<ol><li><strong>Đi lúc nào:</strong> tính khoảng 50 phút đường đi, cộng thời gian làm thủ tục mà hãng bay yêu cầu (chuyến nội địa thường nên có mặt sớm khoảng 1,5–2 giờ). Sáng sớm có sương mù, ngày lễ Tết đèo Prenn đông – đi sớm hơn một chút.</li>
<li><strong>Đặt xe từ tối hôm trước</strong> nếu bay sớm; nhiều xe đưa đón nhận chở cả chiều ra sân bay với giá tương tự chiều về.</li>
<li><strong>Trả phòng sớm, còn dư giờ:</strong> có thể ghé thác Datanla, Thiền viện Trúc Lâm hoặc thác Pongour trên đường (xem mục dưới) – báo trước với tài xế vì xe riêng tính theo tuyến và thời gian.</li>
<li>Mua đặc sản mang về: xem <a href="../dac-san-da-lat-lam-qua/index.html">đặc sản Đà Lạt làm quà</a> – nhớ quy định hành lý xách tay của hãng bay với đồ lỏng như mứt ướt, rượu vang.</li></ol>

<h2 id="t6">Kinh nghiệm khi xuống máy bay</h2>
<ul><li><strong>Đà Lạt lạnh hơn TP.HCM, Hà Nội mùa hè nhiều:</strong> để sẵn áo khoác trong hành lý xách tay, nhất là chuyến tối hoặc tháng 12 – 2. Xem <a href="../da-lat-thang-12/index.html">thời tiết Đà Lạt tháng 12</a>.</li>
<li><strong>Đến tối muộn:</strong> nên đặt xe trước, vì sau 18:00 không còn xe buýt và số taxi chờ ít hơn.</li>
<li><strong>Chụp biển số xe</strong>, gửi cho người nhà nếu đi một mình buổi tối.</li>
<li><strong>Ở xa trung tâm</strong> (Tuyền Lâm, Lang Biang, Cầu Đất…): báo địa chỉ khi đặt, vì giá trọn gói thường chỉ tính đến khu trung tâm. Chọn chỗ ở: <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>.</li></ul>

<h2 id="t7">Nơi liên hệ xe đưa đón sân bay</h2>
<p>Một số đơn vị xe có tài xế ở Đà Lạt có nhận đưa đón sân bay, nhiều đánh giá tốt trên Google Maps. Gọi hoặc nhắn Zalo hỏi giá theo giờ bay của bạn:</p>
''' + table([r for r in O_TO if 'tài xế' in r[1] or 'sân bay' in r[1]]) + '''
<p><strong>Taxi:</strong> LaDo chưa có danh sách hãng taxi đã kiểm tra số tổng đài trên Google Maps. Tại sân bay, đi theo biển chỉ dẫn ra hàng taxi chính thức; hoặc mở Google Maps, gõ “taxi sân bay Liên Khương”, chọn hãng còn hoạt động, nhiều đánh giá gần đây.</p>

<h2 id="t8">Ghé trên đường từ sân bay</h2>
<ul><li><a href="../thac-pongour/index.html">Thác Pongour</a> – thác bậc thang lớn nhất vùng, nằm khá gần sân bay: từ Liên Khương theo quốc lộ 20 hướng Bảo Lộc, tới khoảng Km 260 rẽ phải đi thêm khoảng 6–7 km. Hợp ghé ngày bay về hoặc ngày đến sớm.</li>
<li><a href="../thac-da-lat/index.html">Thác Datanla</a> – ngay cạnh đèo Prenn, trên đường vào thành phố; có máng trượt, cáp treo.</li>
<li><a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Thiền viện Trúc Lâm, cáp treo</a> và <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a> – gần cuối cao tốc, rẽ vào khoảng vài km.</li>
<li>Lên kế hoạch ngày đầu: <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</li></ul>
'''
FAQ = [
 ('Sân bay Liên Khương về Đà Lạt bao nhiêu km?','Khoảng 28–30 km. Ô tô đi theo cao tốc Liên Khương – Prenn rồi qua đèo Prenn vào trung tâm thành phố.'),
 ('Sân bay Liên Khương về Đà Lạt mất bao lâu?','Đi ô tô, taxi, Grab khoảng 35–50 phút; xe buýt khoảng 60–70 phút vì dừng dọc đường.'),
 ('Sân bay Liên Khương về Đà Lạt đi đèo nào?','Ô tô đi cao tốc Liên Khương – Prenn, cuối cao tốc qua đèo Prenn ngắn để vào thành phố. Đèo Prenn là đèo cửa ngõ, dễ đi. Xe máy không được đi cao tốc, phải theo quốc lộ 20.'),
 ('Sân bay Liên Khương cách Đà Lạt bao xa, có gần không?','Khá gần: khoảng 30 km, dưới 1 giờ đi xe. Sân bay nằm ở xã Đức Trọng, Lâm Đồng.'),
 ('Có xe bus sân bay Liên Khương về Đà Lạt không?','Xe buýt sân bay của Phương Trang đã ngưng từ năm 2023 theo LocalVietnam (5/2026). Hiện có xe buýt tuyến Đức Trọng – Đà Lạt dừng trên quốc lộ 20, cách nhà ga khoảng 1,2 km đi bộ, giá khoảng 20.000 đồng, chạy đến khoảng 18:00. Nên hỏi quầy thông tin ở sân bay vì lịch có thể thay đổi.'),
 ('Taxi sân bay Liên Khương về Đà Lạt giá bao nhiêu?','Khoảng 250.000–400.000 đồng xe 4 chỗ, có thể cộng phí trạm thu phí. Dùng hàng taxi chính thức gần cửa ra sảnh đến, hỏi giá hoặc bật đồng hồ trước khi đi.'),
 ('Xe sân bay Liên Khương đặt trước giá bao nhiêu?','Xe đưa đón 4 chỗ khoảng 250.000–330.000 đồng, 7 chỗ khoảng 300.000–390.000 đồng, 16 chỗ khoảng 700.000–900.000 đồng một chiều, thường đã gồm phí đường và phí sân bay (Lâm Đồng Tours 8/2026, LocalVietnam 5/2026).'),
 ('Đặt Grab ở sân bay Liên Khương được không?','Được. Từ 8/1/2026 Grab có khu xếp hàng nhận cuốc tại sân bay Liên Khương; tài xế đón ở vị trí quy định. Giá tuyến sân bay – Đà Lạt là giá cố định, chưa gồm phí cầu đường và phí sân bay.'),
]
READ = [('di-da-lat-bang-gi','Đi Đà Lạt bằng gì? Máy bay, xe khách, tự lái'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),
        ('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-tu-lai-da-lat','Thuê xe tự lái Đà Lạt'),
        ('thac-pongour','Thác Pongour'),('o-dau-khi-di-da-lat','Ở đâu khi đi Đà Lạt?'),
        ('lich-trinh-da-lat-3-ngay-2-dem','Lịch trình Đà Lạt 3 ngày 2 đêm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('LocalVietnam – From Airport to Dalat (cập nhật 28/5/2026)','https://localvietnam.com/lam-dong/dalat/from-airport-to-dalat/'),
       ('Vietnamtourism – Di chuyển đến Đà Lạt (cập nhật 1/10/2026)','https://www.vietnamtourism.com/vi/di-chuyen-en-a-lat-may-bay-xe-khach-va-cac-tuyen-xe-giuong-n'),
       ('Lâm Đồng Tours – Sân bay Liên Khương 2026 (giá xe đưa đón kiểm tra 22/8/2026)','https://lamdongtours.com/dia-diem-du-lich-da-lat/cong-trinh-kien-truc/san-bay-lien-khuong-da-lat/'),
       ("Let's Fly Travel – Máy bay đi Đà Lạt (22/8/2026)",'https://letsflytravel.vn/may-bay-di-da-lat'),
       ('Grab – Xếp thứ tự nhận cuốc tại sân bay Liên Khương (8/1/2026)','https://www.grab.com/vn/blog/driver/grabcar-sanbaylienkhuong/'),
       ('Grab – GrabCar theo tuyến Liên Khương – Đà Lạt (cập nhật 29/5/2025)','https://www.grab.com/vn/blog/lienkhuong-dalat/'),
       ('Vexere – Xe buýt Đà Lạt 2026 (1/2026)','https://blog.vexere.com/xe-buyt-da-lat/'),
       ('Báo Lâm Đồng – Sân bay Liên Khương đón chuyến bay đầu tiên trở lại (19/8/2026)','https://baolamdong.vn/san-bay-lien-khuong-don-chuyen-bay-dau-tien-tro-lai-lam-dong-460234.html'),
       ('Dân Trí – Sửa xong đường băng, sân bay Liên Khương hút khách đến Đà Lạt ra sao? (20/8/2026)','https://dantri.com.vn/thoi-su/sua-xong-duong-bang-san-bay-lien-khuong-hut-khach-den-da-lat-ra-sao-20260820173837427.htm'),
       ('MoMo – Thông tin về sân bay Liên Khương','https://www.momo.vn/blog/san-bay-lien-khuong-da-lat-c101dt908')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Khoảng 30 km, 35–50 phút qua cao tốc Liên Khương – Prenn; xe đưa đón 4 chỗ khoảng 250.000–330.000 đ, taxi 250.000–400.000 đ, Grab có khu nhận cuốc, xe buýt sân bay đã ngưng – cách chọn xe.',
            link_from=['di-da-lat-bang-gi','thue-xe-o-to-da-lat','thac-pongour','o-dau-khi-di-da-lat'],
            plan_old='- [ ] san-bay-lien-khuong-ve-da-lat – "sân bay liên khương về đà lạt" (phụ: bao nhiêu km, bao lâu, đi đèo nào, bao xa, xe bus sân bay, taxi, xe sân bay)',
            plan_new='- [x] san-bay-lien-khuong-ve-da-lat – "sân bay liên khương về đà lạt" (phụ: bao nhiêu km, bao lâu, đi đèo nào, bao xa, xe bus sân bay, taxi, xe sân bay, Grab) (13/12/2026) – chưa có danh bạ hãng taxi đã kiểm Google Maps; nguồn mâu thuẫn về xe trung chuyển sân bay: vòng Chrome nên kiểm trên Google Maps (“taxi sân bay Liên Khương”, “xe buýt sân bay Liên Khương”)')
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Sân bay Liên Khương về Đà Lạt</a></h3><p>30 km, 35–50 phút; giá xe đưa đón, taxi, Grab, xe buýt.</p></div>' + tab)
    open(p, 'w').write(s)
print('broken:', check_links())
