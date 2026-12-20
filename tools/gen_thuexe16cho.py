import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty, table, O_TO
SLUG = 'thue-xe-16-cho-da-lat'; DATE = '2026-12-21'
H1 = 'Thuê xe 16 chỗ Đà Lạt 2026 – bảng giá city tour, đón sân bay, đi Nha Trang, giá xe 29, 45 chỗ cho đoàn và danh sách nhà xe'
TITLE = 'Thuê xe 16 chỗ Đà Lạt 2026: bảng giá, xe 29, 45 chỗ | LaDo'
DESC = ('Thuê xe 16 chỗ Đà Lạt 2026: city tour nội thành khoảng 1,5–1,6 triệu đ/ngày, đón sân bay Liên Khương 700.000–800.000 đ/chiều, đi Nha Trang khoảng 1,8 triệu; '
        'giá xe 29 chỗ, 45 chỗ cho đoàn, phụ phí, quy định xe trên 29 chỗ vào trung tâm và danh sách nhà xe.')
LEDE = ('<strong>Thuê xe 16 chỗ Đà Lạt</strong> là cách đi gọn nhất cho đoàn khoảng 10–15 người: một xe, một tài xế quen đèo dốc, chia đầu người thường rẻ hơn gọi nhiều taxi. '
        'Theo bảng giá công khai của các nhà xe địa phương (xem 12/2026), xe 16 chỗ có tài xế đi city tour nội thành khoảng <strong>1.500.000–1.600.000 đồng/ngày</strong>, '
        'đón hoặc tiễn sân bay Liên Khương khoảng <strong>700.000–800.000 đồng/chiều</strong>. Đoàn đông hơn có xe <strong>29 chỗ</strong> (khoảng 2,45–2,7 triệu/ngày) và '
        '<strong>45 chỗ</strong> (khoảng 3,5–4,25 triệu/ngày). Bài này gom bảng giá, phụ phí hay gặp, quy định mới cho xe trên 29 chỗ ở trung tâm Đà Lạt và danh sách nhà xe để bạn gọi thẳng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Bảng giá thuê xe 16 chỗ Đà Lạt 2026'),('t3','Giá thuê xe 29 chỗ, 45 chỗ Đà Lạt'),('t4','Đoàn bao nhiêu người thì thuê xe mấy chỗ'),
       ('t5','Giá đã gồm gì, phụ phí hay gặp'),('t6','Xe trên 29 chỗ vào trung tâm Đà Lạt'),('t7','Thuê xe 16 chỗ tự lái được không'),('t8','Mẹo đặt xe đoàn'),
       ('t9','Nhà xe cho thuê xe 16, 29, 45 chỗ ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=thu%C3%AA+xe+16+ch%E1%BB%97+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# (tên, mô tả, địa chỉ, điện thoại, nguồn) – số lấy từ trang chính thức của đơn vị
DV = [
    ('Lâm Đồng Tours', 'Bảng giá công khai xe 16, 29, 45 chỗ có tài xế (city tour, sân bay, tour nhiều ngày, đi tỉnh); có xe 16 chỗ tự lái',
     'Đà Lạt', '+84 395 720 085', 'Hotline (Zalo) trên trang chính thức của đơn vị, xem 12/2026; số bàn 02633 703 789'),
    ('Hoa Đà Lạt Travel', 'Bảng giá công khai xe 16, 29, 45 chỗ; hỗ trợ 7:00–21:00',
     'Hẻm 503 Nguyên Tử Lực, phường Lâm Viên – Đà Lạt', '+84 961 246 379', 'Số đặt xe trên trang chính thức của đơn vị (12/2026)'),
]


def dv_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name + ' ' + addr).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – xe máy, ô tô, xe điện, xe đạp</a>. Xem thêm: <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt (4, 7 chỗ)</a>, <a href="../san-bay-lien-khuong-ve-da-lat/index.html">sân bay Liên Khương về Đà Lạt</a>, <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang, Mũi Né</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">nhà xe kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo, có tài xế)</th></tr></thead><tbody>
<tr><td>Xe 16 chỗ city tour nội thành</td><td>Khoảng 1.500.000–1.600.000 đ/ngày (khoảng 8–10 tiếng, 7:30–17:30)</td></tr>
<tr><td>Xe 16 chỗ ngoại thành (Langbiang, Cầu Đất…)</td><td>Khoảng 1.900.000 đ/ngày</td></tr>
<tr><td>Xe 16 chỗ đón/tiễn sân bay Liên Khương</td><td>Khoảng 700.000–800.000 đ/chiều</td></tr>
<tr><td>Xe 29 chỗ city tour nội thành</td><td>Khoảng 2.450.000–2.700.000 đ/ngày</td></tr>
<tr><td>Xe 45 chỗ city tour nội thành</td><td>Khoảng 3.500.000–4.250.000 đ/ngày</td></tr>
<tr><td>Quá giờ</td><td>Khoảng 150.000 đ/giờ (16 chỗ), 200.000–300.000 đ/giờ (29, 45 chỗ)</td></tr>
<tr><td>Hay chưa gồm</td><td>VAT 8–10% nếu lấy hóa đơn, ăn ở tài xế khi đi tỉnh qua đêm, vé tham quan, tiền tip</td></tr>
<tr><td>Tìm nhà xe gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “thuê xe 16 chỗ Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ bảng giá công khai trên trang Lâm Đồng Tours, Hoa Đà Lạt Travel, New Life Travel và Go365 (xem 12/2026; vài trang không ghi ngày cập nhật bảng giá). Giá lễ Tết và cuối tuần cao điểm thường khác – hỏi lại khi đặt. LaDo không cho thuê xe và không nhận hoa hồng.</p>

<h2 id="t2">Bảng giá thuê xe 16 chỗ Đà Lạt 2026</h2>
<p>Xe 16 chỗ ở Đà Lạt thường là Ford Transit, Hyundai Solati, Mercedes Sprinter hoặc Toyota Hiace. Các nhà xe tính giá theo hành trình, không tách giá theo dòng xe khi có tài xế.</p>
<div class="tblwrap"><table><thead><tr><th>Hành trình (xe 16 chỗ có tài xế)</th><th>Giá tham khảo</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>City tour nội thành Đà Lạt (8 tiếng)</td><td>1.600.000 đ</td><td>Lâm Đồng Tours, Hoa Đà Lạt Travel; Go365 ghi 1.500.000 đ/ngày (10 tiếng, 100 km)</td></tr>
<tr><td>City tour ngoại thành (Langbiang, Cầu Đất…)</td><td>1.900.000 đ</td><td>Lâm Đồng Tours, Hoa Đà Lạt Travel</td></tr>
<tr><td>Săn mây Cầu Đất (2 chiều, sáng sớm)</td><td>950.000 đ</td><td>Xem thêm <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a></td></tr>
<tr><td>Đón hoặc tiễn sân bay Liên Khương (1 chiều)</td><td>700.000–800.000 đ</td><td>Một bảng giá khác (5/2026) ghi 800.000–900.000 đ</td></tr>
<tr><td>Samten Hills (1 lượt)</td><td>900.000 đ</td><td>Hoa Đà Lạt Travel</td></tr>
<tr><td>Đà Lạt – Bảo Lộc (1 chiều)</td><td>1.600.000 đ</td><td>Đi trong ngày khứ hồi khoảng 2.200.000 đ (Hoa Đà Lạt)</td></tr>
<tr><td>Đà Lạt – Nha Trang (1 chiều)</td><td>1.800.000 đ</td><td>Go365 ghi từ 1.900.000 đ; một bảng giá khác ghi 2.500.000–2.800.000 đ – hỏi kỹ</td></tr>
<tr><td>Đà Lạt – Phan Thiết (1 chiều)</td><td>3.750.000 đ</td><td>Hoa Đà Lạt Travel</td></tr>
<tr><td>Đà Lạt – TP.HCM (1 chiều)</td><td>3.950.000 đ</td><td>Hoa Đà Lạt; bảng giá khác ghi 4.500.000–4.800.000 đ</td></tr>
<tr><td>Bao xe tour Đà Lạt 2 ngày 1 đêm / 3 ngày 2 đêm</td><td>3.650.000 đ / 5.350.000 đ</td><td>Cả hai trang ghi cùng mức; chưa gồm ăn ở tài xế</td></tr>
</tbody></table></div>
<p><strong>Chia đầu người:</strong> xe 16 chỗ city tour 1.600.000 đ, đi 12 người thì khoảng 135.000 đ/người/ngày – rẻ hơn nhiều so với gọi 3–4 taxi chạy nhiều lượt (xem cước ở bài <a href="../taxi-da-lat/index.html">taxi Đà Lạt</a>). Chênh lệch giữa các bảng giá khá lớn ở chặng đi tỉnh, nên gửi lịch trình cụ thể cho 2–3 nhà xe để so.</p>

<h2 id="t3">Giá thuê xe 29 chỗ, 45 chỗ Đà Lạt</h2>
<div class="tblwrap"><table><thead><tr><th>Hành trình</th><th>Xe 29 chỗ</th><th>Xe 45 chỗ</th></tr></thead><tbody>
<tr><td>City tour nội thành (1 ngày)</td><td>2.450.000–2.700.000 đ</td><td>3.600.000–4.250.000 đ (Go365: 3.500.000 đ)</td></tr>
<tr><td>City tour ngoại thành (1 ngày)</td><td>2.800.000–3.000.000 đ</td><td>3.800.000–4.950.000 đ</td></tr>
<tr><td>Đón/tiễn sân bay Liên Khương (1 chiều)</td><td>1.500.000–1.550.000 đ</td><td>2.400.000–2.550.000 đ</td></tr>
<tr><td>Săn mây Cầu Đất (2 chiều)</td><td>1.600.000–2.000.000 đ</td><td>2.350.000 đ</td></tr>
<tr><td>Bao xe 2 ngày 1 đêm</td><td>5.200.000–5.250.000 đ</td><td>7.550.000–9.700.000 đ</td></tr>
<tr><td>Bao xe 3 ngày 2 đêm</td><td>7.800.000–8.150.000 đ</td><td>11.250.000–13.800.000 đ</td></tr>
<tr><td>Đà Lạt – Nha Trang (1 chiều)</td><td>3.750.000–5.500.000 đ</td><td>5.800.000–6.100.000 đ</td></tr>
<tr><td>Đà Lạt – Phan Thiết, Mũi Né (1 chiều)</td><td>4.150.000–5.700.000 đ</td><td>5.750.000–6.500.000 đ</td></tr>
<tr><td>Đà Lạt – TP.HCM (1 chiều)</td><td>7.400.000–8.350.000 đ</td><td>10.000.000–11.250.000 đ</td></tr>
</tbody></table></div>
<p>Nguồn: bảng giá xe 29 chỗ của Lâm Đồng Tours, Hoa Đà Lạt Travel, New Life Travel (trang sửa 11/2026); xe 45 chỗ của Lâm Đồng Tours (cập nhật 17/12/2025) và Hoa Đà Lạt Travel. Xe 45 chỗ hay gặp là dòng Hyundai Universe, Thaco Universe, Samco. Lâm Đồng Tours còn có giá xe 45 chỗ đưa đón cồng chiêng Langbiang khoảng 1.950.000 đ/2 chiều.</p>

<h2 id="t4">Đoàn bao nhiêu người thì thuê xe mấy chỗ</h2>
<ul><li><strong>Dưới 7 người:</strong> xe 7 chỗ là đủ, rẻ hơn – xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>.</li>
<li><strong>Khoảng 8–15 người:</strong> xe 16 chỗ. Lâm Đồng Tours ghi xe hợp đoàn khoảng 10–15 khách. Đi kèm nhiều vali (đón sân bay, đi tỉnh) thì nên chừa vài ghế hoặc hỏi khoang hành lý.</li>
<li><strong>Khoảng 16–28 người:</strong> xe 29 chỗ, hoặc 2 xe 16 chỗ nếu đoàn muốn chia nhóm đi điểm khác nhau.</li>
<li><strong>Từ khoảng 30 người:</strong> xe 35 hoặc 45 chỗ. Lưu ý quy định xe trên 29 chỗ ở trung tâm (mục dưới) và nhiều điểm có đường nhỏ, dốc – hỏi nhà xe xe lớn có vào tận nơi được không.</li></ul>
<p>Mẹo: so <strong>giá chia đầu người</strong>. Ví dụ city tour nội thành: xe 16 chỗ 1,6 triệu chia 12 người ≈ 135.000 đ; xe 29 chỗ 2,6 triệu chia 25 người ≈ 105.000 đ; xe 45 chỗ 3,6 triệu chia 40 người ≈ 90.000 đ.</p>

<h2 id="t5">Giá đã gồm gì, phụ phí hay gặp</h2>
<p><strong>Thường đã gồm</strong> (theo các bảng giá): xe, lương tài xế, xăng dầu theo lịch trình, phí cầu đường, bến bãi, vé vào sân bay nếu nằm trên lộ trình, bảo hiểm.</p>
<p><strong>Thường chưa gồm và phụ phí:</strong></p>
<ul><li><strong>VAT</strong> 8–10% nếu cần xuất hóa đơn (đoàn công ty nhớ báo trước).</li>
<li><strong>Quá giờ:</strong> khung giờ ngày thường khoảng 7:30–17:30. Xe 16 chỗ khoảng 150.000 đ/giờ; xe 29 chỗ khoảng 200.000 đ/giờ; xe 45 chỗ 200.000–300.000 đ/giờ tùy nơi. Tour trọn gói nhiều ngày thường cho dùng xe đến khoảng 22:00.</li>
<li><strong>Vượt km:</strong> giá ngày thường tính khoảng 80–100 km; xe 29, 45 chỗ một nơi ghi khoảng 50.000 đ/km vượt.</li>
<li><strong>Đón ngoài trung tâm</strong> (hồ Tuyền Lâm, Cầu Đất…): khoảng 100.000–300.000 đ tùy xa gần.</li>
<li><strong>Ăn ở tài xế</strong> khi đi tỉnh hoặc tour qua đêm: một nơi ghi khoảng 100.000–150.000 đ/bữa, 200.000–300.000 đ/đêm nghỉ.</li>
<li><strong>Thuê đêm</strong> cao hơn khoảng 20–30%; <strong>lễ Tết</strong> giá riêng (Go365 ghi phụ thu cao điểm khoảng 20–40%).</li>
<li>Vé tham quan, nước uống, tiền tip tài xế (tùy ý).</li></ul>

<h2 id="t6">Xe trên 29 chỗ vào trung tâm Đà Lạt</h2>
<p>Từ ngày <strong>1/8/2026</strong>, Sở Xây dựng Lâm Đồng hạn chế xe khách <strong>trên 29 chỗ</strong> (trừ xe buýt) ở một số tuyến trung tâm Đà Lạt để giảm ùn tắc (Báo Lâm Đồng, 24/7/2026):</p>
<ul><li>Không đi qua đường Hai Bà Trưng (đoạn gần La Sơn Phu Tử).</li>
<li>Nút Phan Đình Phùng – Tản Đà: cấm đi thẳng, quay đầu; cấm rẽ phải từ Tản Đà vào Phan Đình Phùng.</li>
<li>Nút Việt Anh: cấm rẽ trái vào Nguyễn Văn Cừ, đi thẳng ra cầu Ba Tháng Hai.</li>
<li>Bùi Thị Xuân (từ sau ngã ba Lý Tự Trọng đến ngã tư Đại học Đà Lạt): cấm 19:00–21:00 hằng ngày.</li>
<li>Cấm dừng, đỗ trên Nguyễn Văn Cừ, Ba Tháng Hai, Phạm Ngũ Lão, Bà Triệu, Nguyễn Chí Thanh.</li></ul>
<p><strong>Ảnh hưởng tới đoàn:</strong> xe 45 chỗ có thể không đỗ sát khách sạn hay quán ăn ở khu chợ Đà Lạt, phải đón trả ở điểm khác và đi bộ một đoạn. Xe 16 chỗ và 29 chỗ không thuộc diện này. Hỏi nhà xe điểm đón trả cụ thể khi đặt, nhất là dịp lễ Tết khi thành phố thường phân luồng thêm.</p>

<h2 id="t7">Thuê xe 16 chỗ tự lái được không</h2>
<p>Có nơi cho thuê xe 16 chỗ tự lái – ví dụ Lâm Đồng Tours niêm yết khoảng 1.300.000–1.800.000 đ/ngày tùy dòng (Hiace, Transit, Solati, Sprinter), kèm cọc và nhiều phụ phí (vệ sinh, xăng, vi phạm giao thông). Nhưng <strong>người lái phải có bằng hạng D1</strong> trở lên: theo Luật Trật tự, an toàn giao thông đường bộ 2024 (hiệu lực 1/1/2025), bằng B chỉ lái xe chở đến 8 chỗ (không kể chỗ lái), D1 cho xe trên 8 đến 16 chỗ, D2 cho xe trên 16 đến 29 chỗ, D cho xe trên 29 chỗ.</p>
<p>Đường Đà Lạt nhiều đèo dốc, cua gấp (Prenn, Mimosa, đường lên Langbiang) – xe 16 chỗ chở đầy khách nên để tài xế địa phương lái. Đọc thêm: <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a> và <a href="/blog/di-deo-doc-da-lat-an-toan/">đi đèo dốc Đà Lạt an toàn</a>.</p>

<h2 id="t8">Mẹo đặt xe đoàn</h2>
<ul><li><strong>Gửi lịch trình trước</strong> (điểm đón, các điểm đi, giờ về) để nhà xe báo giá trọn gói – tránh cãi nhau về km, giờ.</li>
<li><strong>Đặt sớm:</strong> một nơi yêu cầu đặt trước ít nhất 3 ngày, nơi khác khuyên 1–2 tuần mùa cao điểm; mùa cao điểm thường cọc khoảng 50%.</li>
<li><strong>Hỏi đời xe</strong> và xin ảnh xe, biển số; hỏi xe có điều hòa, sưởi, cổng sạc.</li>
<li><strong>Ghi rõ trong tin nhắn/hợp đồng:</strong> giá đã gồm xăng, phí cầu đường, bến bãi chưa; quá giờ, quá km tính bao nhiêu; ăn ở tài xế ai lo.</li>
<li><strong>Sân bay:</strong> báo số hiệu chuyến bay để tài xế theo dõi giờ hạ cánh; xe sân bay Liên Khương về trung tâm khoảng 30 km (xem <a href="../san-bay-lien-khuong-ve-da-lat/index.html">bài sân bay Liên Khương</a>).</li>
<li><strong>Đoàn có người lớn tuổi, trẻ nhỏ:</strong> ưu tiên lịch trình ít điểm, nghỉ trưa – gợi ý ở <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>; muốn trọn gói có hướng dẫn viên thì xem <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</li></ul>

<h2 id="t9">Nhà xe cho thuê xe 16, 29, 45 chỗ ở Đà Lạt</h2>
<p><strong>Có bảng giá xe 16, 29, 45 chỗ công khai</strong> (số điện thoại lấy từ trang chính thức của đơn vị):</p>
''' + dv_table(DV) + '''
<p><strong>Xe có tài xế 4, 7, 16 chỗ</strong> (dữ liệu từ trang doanh nghiệp trên Google Maps):</p>
''' + table([O_TO[1]]) + '''
<p class="note">LaDo chưa mở trang Google Maps của Lâm Đồng Tours và Hoa Đà Lạt Travel để kiểm số sao; hai trang này ghi bảng giá xe 16 chỗ giống hệt nhau. Trước khi đặt, tìm tên đơn vị trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, đọc đánh giá “Mới nhất”. Muốn tìm thêm: gõ “thuê xe 16 chỗ Đà Lạt”, “thuê xe 29 chỗ Đà Lạt” hoặc “xe du lịch Đà Lạt” trên Google Maps, chọn nơi nhiều đánh giá gần đây.</p>
'''
FAQ = [
 ('Thuê xe 16 chỗ Đà Lạt giá bao nhiêu?','Theo bảng giá công khai của các nhà xe (xem 12/2026), xe 16 chỗ có tài xế đi city tour nội thành khoảng 1.500.000–1.600.000 đồng/ngày, ngoại thành khoảng 1.900.000 đồng, săn mây Cầu Đất khoảng 950.000 đồng 2 chiều. Giá chưa gồm VAT nếu lấy hóa đơn và đổi theo mùa, lễ Tết.'),
 ('Thuê xe 16 chỗ đón sân bay Liên Khương về Đà Lạt bao nhiêu tiền?','Khoảng 700.000–800.000 đồng/chiều theo bảng giá của các nhà xe địa phương; một bảng giá khác ghi 800.000–900.000 đồng. Xe 29 chỗ khoảng 1,5 triệu, xe 45 chỗ khoảng 2,4–2,55 triệu đồng/chiều.'),
 ('Thuê xe 16 chỗ từ Đà Lạt đi Nha Trang bao nhiêu?','Hai nhà xe ở Đà Lạt ghi khoảng 1.800.000 đồng/chiều, Go365 ghi từ 1.900.000 đồng, nhưng một bảng giá khác ghi 2.500.000–2.800.000 đồng. Chênh lệch lớn nên gửi lịch trình cho vài nơi để so.'),
 ('Giá thuê xe 29 chỗ, 45 chỗ ở Đà Lạt bao nhiêu?','City tour nội thành: xe 29 chỗ khoảng 2.450.000–2.700.000 đồng/ngày, xe 45 chỗ khoảng 3.500.000–4.250.000 đồng/ngày. Đón sân bay Liên Khương: 29 chỗ khoảng 1,5 triệu, 45 chỗ khoảng 2,4–2,55 triệu đồng/chiều.'),
 ('Xe 16 chỗ chở được bao nhiêu người, có đủ chỗ vali không?','Xe 16 chỗ chở tối đa 15 khách cộng tài xế. Nhà xe ghi hợp đoàn khoảng 10–15 người; nếu đón sân bay hay đi tỉnh với nhiều vali nên chừa vài ghế hoặc hỏi khoang hành lý.'),
 ('Thuê xe 16 chỗ tự lái ở Đà Lạt cần bằng gì?','Cần bằng lái hạng D1 trở lên. Theo luật giao thông đường bộ áp dụng từ 1/1/2025, bằng B chỉ lái xe chở đến 8 chỗ (không kể chỗ lái); D1 cho xe trên 8 đến 16 chỗ. Đường đèo Đà Lạt dốc, nên thuê kèm tài xế địa phương.'),
 ('Xe 45 chỗ có vào trung tâm Đà Lạt được không?','Được nhưng bị hạn chế: từ 1/8/2026 xe khách trên 29 chỗ (trừ xe buýt) không đi qua một số tuyến như Hai Bà Trưng (gần La Sơn Phu Tử), cấm dừng đỗ trên Nguyễn Văn Cừ, Ba Tháng Hai, Phạm Ngũ Lão, Bà Triệu, Nguyễn Chí Thanh và cấm Bùi Thị Xuân 19:00–21:00. Hỏi nhà xe điểm đón trả cụ thể.'),
 ('Thuê xe đoàn ở Đà Lạt nên đặt trước bao lâu?','Ít nhất vài ngày; một nhà xe yêu cầu đặt trước tối thiểu 3 ngày, nơi khác khuyên 1–2 tuần vào mùa cao điểm, thường cọc khoảng 50%. Lễ Tết nên đặt sớm hơn và hỏi giá riêng.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: xe máy, ô tô, xe điện, xe đạp'),('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('san-bay-lien-khuong-ve-da-lat','Sân bay Liên Khương về Đà Lạt'),
        ('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang, Mũi Né'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Lâm Đồng Tours – Thuê xe 16 chỗ Đà Lạt (giá có tài xế, tự lái, gồm gì, phụ phí)','https://lamdongtours.com/thue-o-to-da-lat/so-cho/16-cho/'),
       ('Lâm Đồng Tours – Thuê xe 29 chỗ Đà Lạt','https://lamdongtours.com/thue-o-to-da-lat/so-cho/29-cho/'),
       ('Lâm Đồng Tours – Thuê xe 45 chỗ Đà Lạt (cập nhật 17/12/2025)','https://lamdongtours.com/thue-o-to-da-lat/so-cho/45-cho/'),
       ('Hoa Đà Lạt Travel – Thuê xe 16 chỗ Đà Lạt','https://hoadalattravel.vn/thue-o-to-da-lat/so-cho/thue-xe-16-cho-da-lat/'),
       ('Hoa Đà Lạt Travel – Thuê xe 29 chỗ Đà Lạt 2026','https://hoadalattravel.vn/san-pham/thue-xe-29-cho-da-lat/'),
       ('Hoa Đà Lạt Travel – Thuê xe 45 chỗ Đà Lạt','https://hoadalattravel.vn/thue-o-to-da-lat/so-cho/thue-xe-45-cho-da-lat/'),
       ('New Life Travel – Bảng giá thuê xe 29 chỗ Đà Lạt (sửa 9/11/2026)','https://newlifetravel.vn/thue-xe-29-cho-da-lat/'),
       ('Go365 – Thuê xe du lịch Đà Lạt (giá 16, 29, 45 chỗ theo ngày)','https://go365.vn/en/blog/thue-xe-du-lich-da-lat'),
       ('Báo Lâm Đồng – Hạn chế xe trên 29 chỗ tại một số khu vực trung tâm Đà Lạt (24/7/2026)','https://baolamdong.vn/lam-dong-han-che-xe-tren-29-cho-tai-mot-so-khu-vuc-trung-tam-da-lat-455480.html'),
       ('Tiền Phong – Xe trên 29 chỗ và xe tải lưu ý gì khi vào trung tâm Đà Lạt từ ngày 1/8','https://tienphong.vn/xe-tren-29-cho-va-xe-tai-luu-y-gi-khi-vao-trung-tam-da-lat-tu-ngay-18-post1862210.tpo'),
       ('Luật sư Việt Nam – Chi tiết 15 hạng giấy phép lái xe theo quy định mới','https://lsvn.vn/chi-tiet-15-hang-giay-phep-lai-xe-theo-quy-dinh-moi-nhat-1720927301-a145359.html'),
       ('Vietnamtourism – Thuê xe Đà Lạt (danh bạ khảo sát Google Maps 21/10/2026)','https://www.vietnamtourism.com/vi/rent/da-lat')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Xe 16 chỗ có tài xế city tour khoảng 1,5–1,6 triệu đ/ngày, đón sân bay Liên Khương 700.000–800.000 đ/chiều; giá xe 29, 45 chỗ, phụ phí, quy định xe trên 29 chỗ vào trung tâm, danh sách nhà xe.'
PLAN_OLD = '- [ ] thue-xe-16-cho-da-lat – "thuê xe 16 chỗ đà lạt" / 29, 45 chỗ cho đoàn (cụm A; bài thuê ô tô mới chỉ có 1 dòng giá 16 chỗ)\n'
PLAN_NEW = ('- [x] thue-xe-16-cho-da-lat – "thuê xe 16 chỗ đà lạt" (phụ: giá, đón sân bay, đi nha trang, 29 chỗ, 45 chỗ, bao nhiêu người, tự lái cần bằng gì, xe 45 chỗ vào trung tâm, đặt trước) (21/12/2026) – '
            'giá từ bảng giá Lâm Đồng Tours, Hoa Đà Lạt Travel (hai trang ghi giá 16 chỗ giống hệt, không ghi ngày), New Life Travel (11/2026), Go365; quy định xe >29 chỗ từ Báo Lâm Đồng 24/7/2026; '
            'danh sách: 2 đơn vị (số từ trang chính thức, chưa kiểm Google Maps) + Sang A Còng (Google Maps): vòng Chrome nên tìm “thuê xe 16 chỗ / 29 chỗ Đà Lạt” trên Google Maps và thêm nhà xe nhiều đánh giá vào danh bạ\n')
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['thue-xe-o-to-da-lat', 'san-bay-lien-khuong-ve-da-lat', 'thue-xe-da-lat-di-nha-trang'], plan_old=PLAN_OLD, plan_new=PLAN_NEW)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-xe-da-lat-di-nha-trang/index.html">Thuê xe đi Nha Trang, Mũi Né</a></h3><p>Giá xe riêng, limousine ghép, đèo Khánh Lê, đường đi Mũi Né – Phan Thiết.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Thuê xe 16, 29, 45 chỗ</a></h3><p>Xe 16 chỗ city tour khoảng 1,5–1,6 triệu/ngày, đón sân bay 700.000–800.000 đ; giá xe đoàn 29, 45 chỗ.</p></div>')
    open(p, 'w').write(s)
    # bài trụ (đã có bản en/ko – sửa thẳng HTML, không chạy lại gen_thuexe_tru.py)
    a = '<td>Đoàn 10–15 người</td><td><a href="../thue-xe-o-to-da-lat/index.html">Thuê ô tô Đà Lạt</a></td>'
    b = f'<td>Đoàn 10–15 người</td><td><a href="../{SLUG}/index.html">Thuê xe 16 chỗ Đà Lạt (cả 29, 45 chỗ)</a></td>'
    for f in [os.path.join(root, 'blog', 'thue-xe-da-lat', 'index.html'), os.path.join(tools, 'gen_thuexe_tru.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    a = 'Xe 45 chỗ cho đoàn đông city tour trọn ngày khoảng 3,7–4,6 triệu đồng.'
    b = a + f' Bảng giá đầy đủ xe 16, 29, 45 chỗ: <a href="../{SLUG}/index.html">thuê xe 16 chỗ Đà Lạt</a>.'
    for f in [os.path.join(root, 'blog', 'thue-xe-o-to-da-lat', 'index.html'), os.path.join(tools, 'gen_thueoto.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../thue-xe-da-lat-di-nha-trang/index.html">Thuê xe đi Nha Trang, Mũi Né</a></h3>'
    if f'../{SLUG}/' not in s:
        i = s.index(a); j = s.index('</div>', i) + 6
        s = s[:j] + f'\n<div><h3><a href="../{SLUG}/index.html">Thuê xe 16, 29, 45 chỗ cho đoàn</a></h3><p>Xe 16 chỗ có tài xế city tour khoảng 1,5–1,6 triệu đ/ngày, đón sân bay Liên Khương 700.000–800.000 đ/chiều; xe 29 chỗ khoảng 2,45–2,7 triệu, 45 chỗ khoảng 3,5–4,25 triệu/ngày; quy định xe trên 29 chỗ.</p></div>' + s[j:]
        open(g, 'w').write(s)
print('broken:', check_links())
