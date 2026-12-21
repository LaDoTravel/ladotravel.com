import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'tour-da-lat-tu-nha-trang'; DATE = '2026-12-21'
H1 = 'Tour Đà Lạt từ Nha Trang 2026 – giá tour 1 ngày, 2 ngày 1 đêm, 3 ngày 2 đêm, giờ đón, lịch trình, giá trẻ em và danh sách đơn vị'
TITLE = 'Tour Đà Lạt từ Nha Trang 2026: giá tour 1 ngày, 2N1Đ, 3N2Đ | LaDo'
DESC = ('Tour Đà Lạt từ Nha Trang 2026: tour 1 ngày khoảng 950.000–1.150.000 đ, 2 ngày 1 đêm khoảng 1.100.000–2.200.000 đ, 3 ngày 2 đêm khoảng 2.950.000 đ; '
        'giờ đón, lịch trình, đường đèo Khánh Lê, giá trẻ em, tour hay tự đi và danh sách đơn vị.')
LEDE = ('<strong>Tour Đà Lạt từ Nha Trang</strong> là tour đón khách ở Nha Trang, đưa lên Đà Lạt qua quốc lộ 27C (đèo Khánh Lê, khoảng 135 km, xe đi khoảng 3–4 giờ mỗi chiều) rồi đưa về. '
        'Theo trang các đơn vị tổ chức (xem 12/2026), tour ghép <strong>1 ngày</strong> khoảng <strong>950.000–1.150.000 đồng/người</strong>, '
        '<strong>2 ngày 1 đêm</strong> khoảng <strong>2.150.000–2.200.000 đồng</strong> (trọn gói ăn, vé, khách sạn 3 sao) hoặc từ <strong>1.100.000 đồng</strong> (chỉ xe limousine + khách sạn), '
        '<strong>3 ngày 2 đêm</strong> khoảng <strong>2.950.000 đồng</strong>. Bài này so giá, giờ đón, lịch trình mẫu, giá trẻ em, '
        'chỉ ra khi nào nên đi tour và khi nào nên tự đi xe khách, kèm danh sách đơn vị để bạn liên hệ thẳng.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá tour Đà Lạt từ Nha Trang 2026'),('t3','Tour Đà Lạt 1 ngày từ Nha Trang: có nên đi?'),
       ('t4','Tour 2 ngày 1 đêm từ Nha Trang'),('t5','Tour 3 ngày 2 đêm và xe riêng'),('t6','Đường đi: đèo Khánh Lê, mùa mưa'),
       ('t7','Giá trẻ em và điều kiện hay gặp'),('t8','Đi tour hay tự đi xe khách?'),('t9','Đơn vị tổ chức tour Đà Lạt từ Nha Trang'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=tour+%C4%90%C3%A0+L%E1%BA%A1t+t%E1%BB%AB+Nha+Trang'

# (tên, mô tả, địa chỉ, điện thoại, nguồn) – số lấy từ trang chính thức của đơn vị (12/2026)
DV = [
    ('Agotourist', 'Tour Nha Trang – Đà Lạt 1 ngày (1.150.000 đ), 2N1Đ thứ Bảy hằng tuần (2.150.000 đ), 3N2Đ (2.950.000 đ)',
     'Nha Trang', '+84 965 968 151', 'Hotline tour trên trang chính thức của đơn vị (12/2026)'),
    ('Go365 Vietnam', 'Tour Nha Trang – Đà Lạt 1 ngày từ 950.000 đ (gồm ăn trưa, vé, hướng dẫn viên)',
     'Nha Trang', '+84 789 900 055', 'Hotline (Zalo/WhatsApp) trên trang tour của đơn vị (12/2026)'),
    ('Nha Trang Tourist', 'Gói 2N1Đ limousine ghép + khách sạn (từ 1.100.000 đ, khách sạn 3 sao), tự do tham quan',
     'Nha Trang', '+84 918 772 082', 'Hotline trên trang tour của đơn vị (sửa 3/2026)'),
    ('Lâm Đồng Tours', 'Tour Nha Trang – Đà Lạt 2N1Đ xe riêng cho gia đình (2.200.000 đ, khách sạn 3 sao); công ty ở Đà Lạt',
     'Đà Lạt', '+84 395 720 085', 'Hotline (Zalo) trên trang chính thức của đơn vị (sửa 7/2026); số bàn 02633 703 789'),
]


def dv_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Khu vực</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name + ' ' + addr).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../tour-da-lat-1-ngay/index.html">Tour Đà Lạt 1 ngày – city tour, tour ngoại thành, săn mây</a>. Xem thêm: <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>, <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>, <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang – Đà Lạt</a>. 📞 Cần liên hệ ngay? Xem <a href="#t9">đơn vị kèm số điện thoại</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Quãng đường</td><td>Khoảng 135 km theo quốc lộ 27C qua đèo Khánh Lê; xe đi khoảng 3–4 giờ mỗi chiều</td></tr>
<tr><td>Tour 1 ngày (ghép)</td><td>Khoảng 950.000–1.150.000 đ/người, đón 6:00–7:00, về Nha Trang khoảng 16:00–19:00; ở Đà Lạt chỉ khoảng 5–6 giờ</td></tr>
<tr><td>Tour 2 ngày 1 đêm</td><td>Trọn gói (xe, ăn, vé, khách sạn 3 sao, hướng dẫn viên) khoảng 2.150.000–2.200.000 đ; gói chỉ xe limousine ghép + khách sạn từ 1.100.000 đ</td></tr>
<tr><td>Tour 3 ngày 2 đêm</td><td>Khoảng 2.950.000 đ/người (limousine khứ hồi, khách sạn 3 sao, vé, phần lớn bữa ăn)</td></tr>
<tr><td>Tour quốc tế (tiếng Anh)</td><td>Tour ghép 1 ngày khoảng 53 USD; tour riêng 1 ngày từ khoảng 160 USD/người (nhóm 2)</td></tr>
<tr><td>Trẻ em</td><td>Thường tính theo chiều cao: dưới 0,9–1 m miễn phí (thường 1 bé/gia đình), khoảng 1–1,3 m bằng 50% giá</td></tr>
<tr><td>Hay chưa gồm</td><td>VAT (8–10% nếu lấy hóa đơn), đồ uống, trò chơi ngoài chương trình, phụ thu phòng đơn, tiền tip</td></tr>
<tr><td>Tìm đơn vị</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “tour Đà Lạt từ Nha Trang” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá lấy từ trang các đơn vị và trang đặt tour (ghi ở Nguồn tham khảo), xem tháng 12/2026; nhiều trang không ghi ngày cập nhật. Lễ, Tết, cuối tuần giá có thể cao hơn – gọi hỏi lại trước khi đặt. LaDo không bán tour và không nhận hoa hồng.</p>

<h2 id="t2">Giá tour Đà Lạt từ Nha Trang 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Tour (nguồn)</th><th>Giá người lớn</th><th>Giờ</th><th>Gồm / chưa gồm</th></tr></thead><tbody>
<tr><td>1 ngày: Quảng trường Lâm Viên – Dinh Bảo Đại – Thiền viện Trúc Lâm – chợ Đà Lạt (Go365)</td><td>Từ 950.000 đ</td><td>Đón 7:00, đến Đà Lạt khoảng 10:30; về điểm đón khoảng 16:00–19:00</td><td>Gồm xe, ăn trưa, vé các điểm, hướng dẫn viên, bảo hiểm. Chưa gồm VAT 8%, tip</td></tr>
<tr><td>1 ngày: Lâm Viên – Trúc Lâm – hồ Tuyền Lâm – Puppy Farm – The Florest (Agotourist)</td><td>1.150.000 đ</td><td>Đón 6:00, rời Đà Lạt 16:00, về khoảng 19:00</td><td>Gồm xe máy lạnh, buffet lẩu rau trưa, vé, hướng dẫn viên, bảo hiểm. Chưa gồm VAT 8–10% (nếu lấy hóa đơn). Trang ghi lịch “hằng ngày” ở một chỗ, “thứ Bảy, Chủ nhật” ở chỗ khác – hỏi lại</td></tr>
<tr><td>1 ngày tiếng Anh: Datanla – Trúc Lâm – hồ Tuyền Lâm – ga Đà Lạt – nhà thờ Domaine de Marie (Klook)</td><td>Khoảng 53 USD</td><td>Đón 7:00 ở tháp Trầm Hương, về khoảng 18:30</td><td>Gồm hướng dẫn viên tiếng Anh, ăn trưa, vé, máng trượt Datanla 1 chiều. Lễ phụ thu 380.000 đ. 4/5 (3 đánh giá)</td></tr>
<tr><td>2N1Đ trọn gói, khởi hành thứ Bảy (Agotourist)</td><td>2.150.000 đ</td><td>Đón 5:00–6:00, rời Đà Lạt 16:30 ngày 2, về khoảng 20:30</td><td>Gồm xe, khách sạn 3 sao, 1 bữa sáng + 3 bữa chính, vé, hướng dẫn viên. Chưa gồm VAT 10% (nếu lấy hóa đơn)</td></tr>
<tr><td>2N1Đ xe riêng cho gia đình: Langbiang – Fresh Garden – Lâm Viên – Trúc Lâm – Tuyền Lâm (Lâm Đồng Tours, sửa 7/2026)</td><td>2.200.000 đ</td><td>Đón 5:30–6:00, rời Đà Lạt 12:30 ngày 2, về khoảng 16:30–17:30</td><td>Gồm xe riêng, khách sạn 3 sao, 1 bữa sáng + 3 bữa chính, vé Langbiang, Fresh Garden. Chưa gồm VAT, Go-Kart, cáp treo Robin Hill, phụ thu phòng đơn</td></tr>
<tr><td>2N1Đ limousine ghép + khách sạn, tự do tham quan (Nha Trang Tourist, sửa 3/2026)</td><td>1.100.000 đ (3 sao), 1.400.000 đ (4 sao), 2.000.000 đ (5 sao)</td><td>Từ Nha Trang 9:00, 13:30 hoặc 14:45; từ Đà Lạt 8:30, 10:00 hoặc 14:00</td><td>Gồm xe limousine khứ hồi, khách sạn gần chợ đêm, bữa sáng. Chưa gồm bữa chính, vé tham quan, VAT; cồng chiêng, săn mây là dịch vụ chọn thêm</td></tr>
<tr><td>3N2Đ (Agotourist)</td><td>2.950.000 đ</td><td>Đón 7:00–8:00, rời Đà Lạt khoảng 14:00 ngày 3, về khoảng 17:00–18:00</td><td>Gồm limousine 9/12 chỗ khứ hồi, 2 đêm khách sạn 3 sao, 2 bữa sáng, 3 bữa trưa, 1 bữa tối lẩu, vé, hướng dẫn viên. Chưa gồm bữa tối ngày 2, VAT</td></tr>
<tr><td>1 ngày riêng có hướng dẫn viên (BestPrice Travel)</td><td>Từ 160 USD/người (nhóm 2, ví dụ 320 USD/2 người)</td><td>Đón 6:30, về khoảng 17:00</td><td>Xe riêng, hướng dẫn viên tiếng Anh/Việt, ăn trưa, vé. Trang có chỗ ghi “từ 129 USD” – hỏi lại</td></tr>
</tbody></table></div>
<p><strong>So giá cho đúng:</strong> tour 2N1Đ 1.100.000 đ chỉ là xe + phòng, còn tour 2.150.000–2.200.000 đ đã gồm 4 bữa và vé tham quan. Cộng vé, ăn uống tự trả vào gói rẻ thì hai mức thường không chênh nhiều – chọn theo việc bạn muốn tự do hay muốn có người lo hết.</p>

<h2 id="t3">Tour Đà Lạt 1 ngày từ Nha Trang: có nên đi?</h2>
<p>Đi về trong ngày nghĩa là khoảng <strong>6–8 giờ ngồi xe</strong> qua đèo, chỉ còn khoảng 5–6 giờ ở Đà Lạt. Lịch trình mẫu (Agotourist):</p>
<ol><li><strong>6:00</strong> đón ở trung tâm Nha Trang, ăn sáng dọc đường.</li>
<li><strong>Khoảng 9:00</strong> Quảng trường Lâm Viên (cạnh <a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>), <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Thiền viện Trúc Lâm</a>, <a href="../ho-tuyen-lam-da-lat/index.html">hồ Tuyền Lâm</a>.</li>
<li><strong>11:00</strong> nông trại cún Puppy Farm; <strong>12:00</strong> ăn trưa buffet lẩu rau.</li>
<li><strong>13:30</strong> <a href="../the-florest-hoa-trong-rung-da-lat/index.html">The Florest – Hoa Trong Rừng</a>.</li>
<li><strong>16:00</strong> rời Đà Lạt, về Nha Trang khoảng 19:00.</li></ol>
<p><strong>Nên đi 1 ngày khi:</strong> chỉ có đúng một ngày trống trong chuyến Nha Trang, không say xe, muốn “ghé cho biết”. <strong>Không nên khi:</strong> có trẻ nhỏ, người lớn tuổi, người dễ say xe, hoặc đi mùa mưa (đèo có thể bị chặn). Có thêm một ngày thì 2N1Đ đáng hơn nhiều: thêm buổi tối <a href="../cho-dem-da-lat/index.html">chợ đêm</a>, sáng sớm có thể <a href="../san-may-da-lat/index.html">săn mây</a>.</p>

<h2 id="t4">Tour 2 ngày 1 đêm từ Nha Trang</h2>
<p>Đây là lựa chọn phổ biến nhất. Ví dụ lịch trình trọn gói (Agotourist, khởi hành thứ Bảy):</p>
<ul><li><strong>Ngày 1:</strong> đến Đà Lạt khoảng 9:00 – Thiền viện Trúc Lâm, hồ Tuyền Lâm, ăn trưa, nhận phòng nghỉ; 15:00 Puppy Farm; 17:30 ăn tối buffet; tối tự do dạo chợ đêm.</li>
<li><strong>Ngày 2:</strong> ăn sáng, trả phòng 8:00 – Quảng trường Lâm Viên, chợ Đà Lạt, <a href="../me-linh-coffee-garden-da-lat/index.html">Mê Linh Coffee Garden</a>, ăn trưa, 13:00 The Florest; 16:30 rời Đà Lạt, về Nha Trang khoảng 20:30.</li></ul>
<p>Lâm Đồng Tours có tuyến khác cho gia đình: ngày 1 <a href="../nui-langbiang-da-lat/index.html">khu du lịch Langbiang</a> và Fresh Garden, ngày 2 Lâm Viên – Trúc Lâm – Tuyền Lâm, về Nha Trang chiều sớm (khoảng 16:30–17:30).</p>
<p>Muốn tự chọn điểm: mua gói xe limousine + khách sạn (từ 1.100.000 đ), lên tới Đà Lạt thì đi <a href="../tour-da-lat-1-ngay/index.html">city tour đón tại Đà Lạt</a>, <a href="../tour-da-lat-nua-ngay/index.html">tour nửa ngày</a> hoặc <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a>. So thêm các tour 2N1Đ đón tại Đà Lạt ở bài <a href="../tour-da-lat-2-ngay-1-dem/index.html">tour Đà Lạt 2 ngày 1 đêm</a>.</p>

<h2 id="t5">Tour 3 ngày 2 đêm và xe riêng</h2>
<p><strong>3N2Đ</strong> (Agotourist, 2.950.000 đ): đi limousine 9/12 chỗ, thêm được <a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>, vườn hồng, chùa Linh Phước, nhà thờ Domaine de Marie, The Florest – nhịp chậm hơn, hợp gia đình. Xem thêm các tour 3N2Đ khác ở bài <a href="../tour-da-lat-3-ngay-2-dem/index.html">tour Đà Lạt 3 ngày 2 đêm</a>.</p>
<p><strong>Xe riêng:</strong> nhóm 4–7 người có thể thuê xe riêng có tài xế Nha Trang – Đà Lạt rồi tự đi. Bài <a href="../thue-xe-da-lat-di-nha-trang/index.html">thuê xe Đà Lạt đi Nha Trang</a> ghi giá tham khảo xe 7 chỗ khoảng 2.000.000–2.200.000 đ/xe một chiều, 16 chỗ khoảng 2.500.000–2.800.000 đ/xe. Đoàn đông: xem <a href="../thue-xe-16-cho-da-lat/index.html">thuê xe 16 chỗ Đà Lạt</a>. Tour riêng có hướng dẫn viên tiếng Anh trên các trang quốc tế từ khoảng 160 USD/người (nhóm 2).</p>

<h2 id="t6">Đường đi: đèo Khánh Lê, mùa mưa</h2>
<ul><li><strong>Tuyến chính:</strong> quốc lộ 27C qua đèo Khánh Lê, khoảng 135 km, nhiều khúc cua, đổ dốc dài. Đường vòng qua Phan Rang khoảng 180 km, lâu hơn khoảng 1 giờ.</li>
<li><strong>Mùa mưa (khoảng tháng 10–12):</strong> đèo có lúc bị chặn hoặc dừng xe từng đợt sau mưa lớn, xe phải đi vòng. Trước ngày đi hỏi đơn vị tour tình trạng đèo và phương án nếu đèo đóng (đổi ngày, đi vòng, hoàn tiền). Chi tiết: <a href="../xe-khach-nha-trang-da-lat/index.html">xe khách Nha Trang – Đà Lạt</a>.</li>
<li><strong>Say xe:</strong> ăn nhẹ, ngồi hàng ghế trước, uống thuốc chống say trước khi lên xe; tour 1 ngày nhớ có túi nilon và nước.</li>
<li><strong>Thời tiết:</strong> Nha Trang nóng, Đà Lạt mát lạnh – sáng sớm và tối nhiều khi dưới 15°C, nhất là tháng 12 – 2. Mang áo khoác dù đi 1 ngày. Xem <a href="../../thoi-tiet-da-lat/index.html">thời tiết Đà Lạt 14 ngày tới</a>.</li></ul>

<h2 id="t7">Giá trẻ em và điều kiện hay gặp</h2>
<ul><li><strong>Agotourist (1 ngày):</strong> trẻ dưới 1 m miễn phí (2 người lớn kèm 1 bé), bé thứ hai tính 50%; 1–1,3 m bằng 50% (575.000 đ); trên 1,3 m tính như người lớn.</li>
<li><strong>Agotourist (2N1Đ):</strong> trẻ 5–10 tuổi 1.075.000 đ; dưới 5 tuổi miễn phí (1 bé/gia đình), bé thứ hai 70%; từ 11 tuổi như người lớn.</li>
<li><strong>Lâm Đồng Tours (2N1Đ):</strong> trẻ 0,9–1,2 m 1.100.000 đ; dưới 0,9 m miễn phí.</li>
<li><strong>Go365 (1 ngày):</strong> dưới 1 m miễn phí; 1–1,39 m giá trẻ em; từ 1,4 m như người lớn.</li></ul>
<p><strong>Hỏi trước khi chốt:</strong> giá đã có VAT chưa; nơi đón (thường miễn phí trong trung tâm Nha Trang, xa hơn có thể phụ thu); xe ghép hay xe riêng, bao nhiêu chỗ; phòng mấy người (khách đi một mình có thể bị ghép phòng hoặc phụ thu phòng đơn); vé nào chưa gồm; chính sách hủy và đổi ngày khi đèo đóng.</p>

<h2 id="t8">Đi tour hay tự đi xe khách?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Đi tour từ Nha Trang</th><th>Tự đi xe khách / limousine</th></tr></thead><tbody>
<tr><td>Chi phí đi lại</td><td>Đã gồm trong giá tour</td><td>Vé phổ biến khoảng 120.000–300.000 đ/người/chiều</td></tr>
<tr><td>Tiện</td><td>Đón tận nơi, có người lo vé, ăn, phòng</td><td>Tự đặt vé, phòng, tự đi lại ở Đà Lạt</td></tr>
<tr><td>Tự do</td><td>Theo lịch đoàn, ít thời gian ở mỗi điểm</td><td>Tự chọn điểm, ở lâu tùy ý</td></tr>
<tr><td>Hợp với</td><td>Gia đình, người lớn tuổi, khách ít thời gian, không đi xe máy</td><td>Nhóm trẻ, người đi xe máy được, muốn ở 2–3 ngày trở lên</td></tr>
</tbody></table></div>
<p>Tự đi: xem <a href="../xe-khach-nha-trang-da-lat/index.html">nhà xe, giờ chạy Nha Trang – Đà Lạt</a>, chọn chỗ ở trong <a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a> và lên lịch theo <a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt theo thời gian</a>.</p>

<h2 id="t9">Đơn vị tổ chức tour Đà Lạt từ Nha Trang</h2>
<p>Số điện thoại dưới đây lấy từ trang chính thức của từng đơn vị (xem 12/2026):</p>
''' + dv_table(DV) + '''
<p class="note">LaDo chưa mở trang Google Maps của các đơn vị này để kiểm số sao. Trước khi đặt, tìm tên đơn vị trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, đọc đánh giá “Mới nhất”, và chỉ chuyển cọc vào tài khoản đứng tên công ty. Muốn tìm thêm: gõ “tour Đà Lạt từ Nha Trang” hoặc “Nha Trang Dalat tour” trên Google Maps, chọn nơi nhiều đánh giá gần đây. Thấy số sai, nhắn Fanpage LaDo Travel để LaDo sửa.</p>
'''
FAQ = [
 ('Tour Đà Lạt từ Nha Trang giá bao nhiêu?','Theo trang các đơn vị (12/2026): tour ghép 1 ngày khoảng 950.000–1.150.000 đồng/người; 2 ngày 1 đêm trọn gói khoảng 2.150.000–2.200.000 đồng, gói chỉ xe limousine + khách sạn từ 1.100.000 đồng; 3 ngày 2 đêm khoảng 2.950.000 đồng. Giá thường chưa gồm VAT.'),
 ('Tour Đà Lạt 1 ngày từ Nha Trang có nên đi không?','Đi được nếu chỉ có một ngày trống và không say xe, nhưng mất khoảng 6–8 giờ ngồi xe qua đèo, chỉ còn khoảng 5–6 giờ ở Đà Lạt. Có trẻ nhỏ, người lớn tuổi hoặc đi mùa mưa thì nên chọn 2 ngày 1 đêm.'),
 ('Tour Đà Lạt từ Nha Trang đón mấy giờ?','Tour 1 ngày và 2 ngày 1 đêm trọn gói thường đón khoảng 5:00–7:00 ở trung tâm Nha Trang; gói limousine + khách sạn có chuyến 9:00, 13:30, 14:45. Tour 1 ngày về Nha Trang khoảng 16:00–19:00.'),
 ('Nha Trang đi Đà Lạt bao nhiêu km, mất bao lâu?','Khoảng 135 km theo quốc lộ 27C qua đèo Khánh Lê, xe đi khoảng 3–4 giờ. Khi đèo bị chặn, xe đi vòng qua Phan Rang khoảng 180 km, lâu hơn khoảng 1 giờ.'),
 ('Tour Đà Lạt từ Nha Trang 2 ngày 1 đêm đi những đâu?','Thường gồm Thiền viện Trúc Lâm, hồ Tuyền Lâm, Quảng trường Lâm Viên, chợ Đà Lạt, chợ đêm, cùng một số khu như Puppy Farm, The Florest, Mê Linh Coffee Garden hoặc Langbiang, Fresh Garden – tùy đơn vị.'),
 ('Trẻ em đi tour Đà Lạt từ Nha Trang tính giá thế nào?','Thường theo chiều cao hoặc tuổi: dưới khoảng 0,9–1 m (hoặc dưới 5 tuổi) miễn phí, thường chỉ 1 bé mỗi gia đình; khoảng 1–1,3 m (hoặc 5–10 tuổi) bằng 50%; lớn hơn tính như người lớn. Mỗi đơn vị một mốc, cần hỏi trước.'),
 ('Mùa mưa có nên đi tour Đà Lạt từ Nha Trang không?','Khoảng tháng 10–12 đèo Khánh Lê có lúc bị chặn hoặc dừng xe từng đợt sau mưa lớn. Vẫn đi được nhưng nên hỏi đơn vị tình trạng đèo, phương án đi vòng và chính sách đổi ngày, hoàn tiền trước khi đặt.'),
 ('Nên đi tour hay tự đi xe khách từ Nha Trang lên Đà Lạt?','Gia đình, người lớn tuổi, khách ít thời gian nên đi tour cho đỡ lo. Nhóm trẻ đi xe máy được, ở 2–3 ngày trở lên thì tự đi xe khách (vé khoảng 120.000–300.000 đồng/chiều) rồi tự lên lịch sẽ tự do và thường rẻ hơn.'),
]
READ = [('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày: city tour, tour riêng, săn mây'),('tour-da-lat-2-ngay-1-dem','Tour Đà Lạt 2 ngày 1 đêm'),('xe-khach-nha-trang-da-lat','Xe khách Nha Trang – Đà Lạt'),
        ('thue-xe-da-lat-di-nha-trang','Thuê xe Đà Lạt đi Nha Trang'),('tour-da-lat-3-ngay-2-dem','Tour Đà Lạt 3 ngày 2 đêm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Go365 – Tour Nha Trang – Đà Lạt 1 ngày (giá, giờ, gồm gì, hotline; xem 12/2026)','https://go365.vn/en/tour/tour-nha-trang-da-lat-1-ngay'),
       ('Agotourist – Tour Nha Trang – Đà Lạt 1 ngày','https://agotourist.com/tours/chuong-trinh-tour-du-lich-nha-trang-da-lat-1-ngay/'),
       ('Agotourist – Tour Nha Trang – Đà Lạt 2 ngày 1 đêm','https://agotourist.com/tours/tour-nha-trang-da-lat-2-ngay-1-dem/'),
       ('Agotourist – Tour Nha Trang – Đà Lạt (3 ngày 2 đêm)','https://agotourist.com/tour-nha-trang-da-lat/'),
       ('Lâm Đồng Tours – Tour Nha Trang Đà Lạt 2 ngày 1 đêm cho gia đình (sửa 18/7/2026)','https://lamdongtours.com/tour-da-lat/tour-nha-trang-da-lat-2-ngay-1-dem/'),
       ('Nha Trang Tourist – Tour Nha Trang Đà Lạt 2 ngày 1 đêm trọn gói (sửa 3/2026)','https://nhatrang-tourist.com/tour-nha-trang-da-lat-2-ngay-1-dem-tron-goi.html'),
       ('Klook – Da Lat Day Tour from Nha Trang','https://www.klook.com/activity/101752-da-lat-day-tour-from-nha-trang/'),
       ('Klook – Nha Trang 2-Day Private Dalat City Discovery Tour','https://www.klook.com/en-US/activity/226339-nha-trang-2-day-private-dalat-city-discovery-tour/'),
       ('BestPrice Travel – Nha Trang – Da Lat Full Day (tour riêng)','https://www.bestpricetravel.com/da-lat-tours/nha-trang-da-lat-full-day.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Tour 1 ngày khoảng 950.000–1.150.000 đ, 2 ngày 1 đêm khoảng 1.100.000–2.200.000 đ, 3 ngày 2 đêm khoảng 2.950.000 đ; giờ đón, lịch trình, đèo Khánh Lê, giá trẻ em, danh sách đơn vị.'
PLAN_OLD = '- [ ] tour-da-lat-tu-nha-trang – "tour đà lạt từ nha trang" (cụm C; kiểm trùng với tour 1 ngày / 2N1Đ trước)\n'
PLAN_NEW = ('- [x] tour-da-lat-tu-nha-trang – "tour đà lạt từ nha trang" (phụ: giá, 1 ngày có nên đi, đón mấy giờ, bao nhiêu km, 2N1Đ đi đâu, trẻ em, mùa mưa, tour hay tự đi) (21/12/2026) – '
            'bài 2N1Đ chỉ nhắc Nha Trang 1 đoạn nên viết bài riêng và link qua lại; giá từ trang Go365, Agotourist (không ghi ngày), Lâm Đồng Tours (7/2026), Nha Trang Tourist (3/2026), Klook, BestPrice Travel; '
            'danh sách 4 đơn vị (số từ trang chính thức, chưa kiểm Google Maps): vòng Chrome nên tìm “tour Đà Lạt từ Nha Trang” trên Google Maps và thêm số sao; trang Agotourist ghi lịch tour 1 ngày mâu thuẫn (hằng ngày / thứ Bảy, Chủ nhật)\n'
            '- [ ] tour-da-lat-tu-tphcm – "tour đà lạt từ tphcm" / "tour đà lạt từ sài gòn" (cụm C; kiểm trùng với 3N2Đ / 4N3Đ trước – nếu đã đủ thì bổ sung thay vì viết mới)\n')
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['tour-da-lat-1-ngay', 'tour-da-lat-2-ngay-1-dem', 'xe-khach-nha-trang-da-lat', 'thue-xe-da-lat-di-nha-trang'], plan_old=PLAN_OLD, plan_new=PLAN_NEW)
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/tour-da-lat-nua-ngay/index.html">Tour Đà Lạt nửa ngày</a></h3><p>Tour ghép sáng khoảng 450.000–482.000 đ, chiều khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Tour Đà Lạt từ Nha Trang</a></h3><p>Tour 1 ngày khoảng 950.000–1.150.000 đ, 2N1Đ khoảng 1.100.000–2.200.000 đ, 3N2Đ khoảng 2.950.000 đ; giờ đón, đèo Khánh Lê.</p></div>')
    open(p, 'w').write(s)
    a = '<p>Chỉ có một buổi: <a href="../tour-da-lat-nua-ngay/index.html">tour Đà Lạt nửa ngày – tour sáng, chiều, tour đêm, xe riêng 4 tiếng</a>.</p>'
    b = a + '\n<p>Đang ở Nha Trang: <a href="../tour-da-lat-tu-nha-trang/index.html">tour Đà Lạt từ Nha Trang – tour 1 ngày, 2 ngày 1 đêm, 3 ngày 2 đêm, giờ đón, giá trẻ em</a>.</p>'
    for f in [os.path.join(root, 'blog', 'tour-da-lat-1-ngay', 'index.html'), os.path.join(tools, 'gen_tour1ngay.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../tour-da-lat-nua-ngay/index.html">Tour Đà Lạt nửa ngày</a></h3><p>Tour ghép buổi sáng Datanla – Đường hầm đất sét – Crazy House khoảng 450.000–482.000 đ, buổi chiều Mongo Land khoảng 499.000–535.000 đ, tối cồng chiêng 300.000 đ, xe riêng 4 tiếng; vé chưa gồm, tour hay tự đi.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Tour Đà Lạt từ Nha Trang</a></h3><p>Tour ghép 1 ngày khoảng 950.000–1.150.000 đ, 2 ngày 1 đêm khoảng 1.100.000–2.200.000 đ, 3 ngày 2 đêm khoảng 2.950.000 đ; giờ đón, lịch trình, đèo Khánh Lê, giá trẻ em, tour hay tự đi.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
