import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, O_TO
SLUG = 'xe-jeep-da-lat'; DATE = '2026-12-13'
H1 = 'Xe jeep Đà Lạt 2026 – giá đi jeep lên Langbiang, Làng Cù Lần, Mộng Đào Nguyên và tour jeep địa hình'
TITLE = 'Xe jeep Đà Lạt 2026: giá jeep Langbiang, Cù Lần, tour jeep | LaDo'
DESC = ('Xe jeep Đà Lạt 2026: jeep lên đỉnh Radar Langbiang khoảng 120.000 đ/người khứ hồi hoặc 720.000 đ/xe 6 chỗ, jeep Làng Cù Lần khoảng 150.000 đ/người, '
        'jeep Mộng Đào Nguyên khoảng 100.000 đ/người; tour jeep địa hình, có nên đi, trẻ em, an toàn.')
LEDE = ('<strong>Xe jeep Đà Lạt</strong> là những chiếc jeep mui trần chở khách lên các con dốc mà xe thường khó đi: đỉnh Radar trên <strong>núi Langbiang</strong>, '
        'đường đất băng suối ở <strong>Làng Cù Lần</strong>, đoạn dốc sỏi lên rừng mai anh đào <strong>Mộng Đào Nguyên</strong>. Ở Đà Lạt, bạn thường không “thuê xe jeep” '
        'mang đi tự lái, mà mua vé jeep ngay tại điểm tham quan – ngồi ghép theo người hoặc bao nguyên xe. Bài này gom giá jeep 2026 theo từng tuyến, '
        'tour jeep địa hình cả ngày, có nên đi jeep hay đi bộ và những lưu ý an toàn.')
TOC = [('t1','Xe jeep Đà Lạt chạy ở đâu?'),('t2','Bảng giá xe jeep Đà Lạt 2026 theo tuyến'),('t3','Xe jeep lên đỉnh Radar Langbiang'),
       ('t4','Xe jeep Làng Cù Lần'),('t5','Xe jeep Mộng Đào Nguyên mùa mai anh đào'),('t6','Tour xe jeep địa hình cả ngày'),
       ('t7','Có nên đi xe jeep? Trẻ em, người lớn tuổi'),('t8','Đến các điểm đi jeep bằng gì, liên hệ ở đâu'),('hoi-dap','Hỏi đáp')]
BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. Xem thêm: <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô có tài xế</a>, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>, <a href="../thue-xe-dien-da-lat/index.html">thuê xe điện Đà Lạt</a>.</p>
<h2 id="t1">Xe jeep Đà Lạt chạy ở đâu?</h2>
<p>Các tuyến jeep quen thuộc đều nằm ở <strong>phía bắc Đà Lạt</strong>, quanh khối núi Langbiang (phường Lang Biang – Đà Lạt), nên có thể gom vào một buổi:</p>
<ul><li><strong><a href="../nui-langbiang-da-lat/index.html">Núi Langbiang</a></strong> – jeep chạy đường nhựa dốc từ khu du lịch lên <strong>đỉnh Radar</strong> (khoảng 1.900 m), cách trung tâm khoảng 12 km. Đây là tuyến jeep phổ biến nhất.</li>
<li><strong><a href="../lang-cu-lan-da-lat/index.html">Làng Cù Lần</a></strong> – jeep chạy đường đất qua rừng, vượt dốc, băng suối; cách trung tâm khoảng 20–25 km theo đường ĐT722.</li>
<li><strong><a href="../mong-dao-nguyen-da-lat/index.html">Mộng Đào Nguyên</a></strong> – jeep của người dân địa phương chở khách đoạn khoảng 3 km đường đất dốc cuối cùng lên rừng mai anh đào, đông nhất vào mùa hoa quanh Tết.</li>
<li><strong>Tour jeep địa hình</strong> – một số đơn vị tour chạy jeep cả ngày qua rừng thông, làng, đồi chè, thác (xem <a href="#t6">mục tour</a>).</li></ul>
<p>Không thấy nguồn đáng tin nào nói về dịch vụ cho thuê xe jeep để khách <em>tự lái</em> ở Đà Lạt. Muốn tự lái xe gầm cao, xem các dòng SUV như Fortuner trong bài <a href="../thue-xe-tu-lai-da-lat/index.html">thuê xe tự lái Đà Lạt</a>.</p>

<h2 id="t2">Bảng giá xe jeep Đà Lạt 2026 theo tuyến</h2>
<div class="tblwrap"><table><thead><tr><th>Tuyến</th><th>Giá tham khảo</th><th>Ghi chú</th><th>Nguồn</th></tr></thead><tbody>
<tr><td>Langbiang: khu du lịch – đỉnh Radar</td><td>Khoảng 120.000 đ/người khứ hồi (ghép), hoặc khoảng 720.000 đ/xe riêng tối đa 6 người</td><td>Khoảng 15 phút mỗi chiều; chưa gồm vé cổng khoảng 50.000 đ/người lớn</td><td>Vietnamtourism (11/2026), Agotourist (11/2026)</td></tr>
<tr><td>Làng Cù Lần: jeep băng rừng, lội suối</td><td>Khoảng 150.000 đ/người</td><td>Đi đông có thể được bớt; chưa gồm vé cổng (khoảng 100.000–150.000 đ/người tùy nguồn)</td><td>Newlifetravel (11/2026), bài Làng Cù Lần của LaDo</td></tr>
<tr><td>Mộng Đào Nguyên: chân núi – rừng mai anh đào</td><td>Khoảng 100.000 đ/người khứ hồi</td><td>Mỗi xe khoảng 5–7 người; chủ yếu mùa hoa</td><td>VnExpress, Báo Lâm Đồng (1/2026)</td></tr>
<tr><td>Tour jeep địa hình cả ngày (Dalat Loop)</td><td>Từ khoảng 54 USD/người (giá niêm yết trên trang đặt tour quốc tế)</td><td>Khoảng 8 giờ; giá tùy số người, gồm gì – hỏi kỹ</td><td>GetYourGuide (12/2026)</td></tr>
</tbody></table></div>
<p class="note">Giá chỉ để tham khảo, tổng hợp từ các nguồn ghi trong bảng. Mỗi trang ghi một kiểu (có trang ghi jeep Langbiang chỉ khoảng 60.000 đ/người, có trang ghi 100.000–150.000 đ/người), nên hãy xem bảng giá tại quầy và hỏi rõ giá đã gồm chiều về chưa. Lễ, Tết, mùa hoa giá có thể cao hơn.</p>

<h2 id="t3">Xe jeep lên đỉnh Radar Langbiang</h2>
<p>Từ cổng khu du lịch Langbiang, jeep chạy đường nhựa dốc lên <strong>đỉnh Radar</strong> – điểm ngắm cảnh cao khoảng 1.900 m, nhìn xuống thung lũng và hồ Đankia – Suối Vàng. Lưu ý Radar <strong>không phải đỉnh cao nhất</strong> của Langbiang (khoảng 2.167 m); muốn lên đỉnh núi Bà phải trekking, thường đi cùng hướng dẫn viên.</p>
<ul><li><strong>Giá:</strong> khoảng 120.000 đ/người khứ hồi nếu ngồi ghép; bao riêng xe 6 chỗ khoảng 720.000 đ (Vietnamtourism, 11/2026). Xe ghép thường chạy khi đủ 5–6 khách.</li>
<li><strong>Trẻ em:</strong> một số trang ghi trẻ dưới 6 tuổi đi cùng người lớn được miễn vé jeep (Nam Thiên Travel, 9/2026) – hỏi lại tại quầy.</li>
<li><strong>Thời gian:</strong> khoảng 15 phút mỗi chiều. Khu du lịch mở khoảng 7:00–17:00, nên jeep không chạy lên kịp lúc mặt trời mọc.</li>
<li><strong>Đi bộ thay jeep:</strong> đi bộ theo đường nhựa lên Radar mất khoảng 1,5–2 giờ – hợp người khỏe, thích vận động. Chi tiết ở bài <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a>.</li></ul>

<h2 id="t4">Xe jeep Làng Cù Lần</h2>
<p>Đây là tuyến “jeep đúng chất” nhất: xe chạy đường đất qua rừng thông, rừng già, leo dốc và băng qua suối. Giá tham khảo khoảng <strong>150.000 đ/người</strong>, đi đông có thể được bớt; có nguồn ghi giá bao xe khoảng 300.000 đ/xe 4 người (BestPrice, không ghi ngày cập nhật). Không thích xóc thì đi bộ cũng được.</p>
<ul><li>Mùa khô (khoảng tháng 11–4) đường khô, đi jeep, lội suối dễ chịu hơn.</li>
<li>Không lội suối khi nước lên sau mưa; ngồi chắc, bám tay vịn suốt chuyến.</li>
<li>Kết hợp: sáng <a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng – hồ Suối Vàng</a>, trưa Cù Lần đi jeep, chiều Langbiang. Xem bài <a href="../lang-cu-lan-da-lat/index.html">Làng Cù Lần</a>.</li></ul>

<h2 id="t5">Xe jeep Mộng Đào Nguyên mùa mai anh đào</h2>
<p>Đoạn cuối khoảng 3 km lên rừng mai anh đào là đường đất dốc, nhiều sỏi đá. Người dân địa phương chạy jeep trung chuyển từ chân núi, mỗi xe khoảng 5–7 người, giá khoảng <strong>100.000 đ/người khứ hồi</strong> (VnExpress, Báo Lâm Đồng, 1/2026). Cả hai báo đều khuyên đi jeep cho an toàn thay vì tự chạy xe tay ga lên dốc sỏi.</p>
<p>Năm 2026 hoa nở rộ từ đầu tháng 1 đến khoảng đầu tháng 2; ngoài mùa hoa ít xe đón. Xem bài <a href="../mong-dao-nguyen-da-lat/index.html">Mộng Đào Nguyên</a> và <a href="../mai-anh-dao-da-lat/index.html">mai anh đào Đà Lạt</a>.</p>

<h2 id="t6">Tour xe jeep địa hình cả ngày</h2>
<p>Ngoài jeep tại điểm, có các tour jeep cả ngày đi vòng ngoại ô (khách nước ngoài hay gọi là “Dalat Loop”). Ví dụ trên trang đặt tour GetYourGuide (xem 12/2026): tour off-road khoảng <strong>8 giờ</strong>, giá từ khoảng <strong>54 USD/người</strong>, đi jeep qua rừng thông, làng dân tộc, đồi ngắm cảnh, trang trại cà phê, hồ, đồi chè, thác Voi. Cũng có tour từ Đà Lạt xuống Mũi Né bằng xe riêng kèm jeep đồi cát – phần jeep đó chạy ở Mũi Né, không phải Đà Lạt (xem <a href="../mui-ne-co-gi-choi/index.html">Mũi Né có gì chơi</a>).</p>
<ul><li>Hỏi rõ: giá theo người hay theo xe, đã gồm vé tham quan, ăn trưa, nước, đưa đón khách sạn, bảo hiểm chưa.</li>
<li>Jeep mui trần: mang áo khoác, khăn che bụi, kính; mùa mưa chiều hay mưa – chọn tour buổi sáng.</li>
<li>Muốn đi các điểm thoải mái hơn, xem <a href="../tour-da-lat-1-ngay/index.html">tour Đà Lạt 1 ngày</a> hoặc thuê xe có tài xế.</li></ul>
<p>Xe jeep thường không dùng để <a href="../san-may-da-lat/index.html">săn mây</a> lúc bình minh: các khu có jeep mở cửa khoảng 7:00 trở đi. Săn mây nên đi ô tô có tài xế hoặc xe máy từ trước lúc mặt trời mọc.</p>

<h2 id="t7">Có nên đi xe jeep? Trẻ em, người lớn tuổi</h2>
<ul><li><strong>Nên đi jeep:</strong> gia đình có trẻ nhỏ, người lớn tuổi lên Radar Langbiang (đường nhựa, êm hơn); người ít thời gian; người muốn trải nghiệm băng suối ở Cù Lần.</li>
<li><strong>Cân nhắc:</strong> tuyến đất ở Cù Lần và Mộng Đào Nguyên khá xóc – người đau lưng, phụ nữ mang thai nên đi bộ chậm hoặc bỏ qua đoạn jeep. Trẻ nhỏ ngồi trong lòng người lớn, giữ chặt.</li>
<li><strong>An toàn:</strong> ngồi chắc, bám tay vịn, không đứng hay thò người ra khỏi xe khi chạy; giữ chặt điện thoại, máy ảnh khi qua đoạn xóc; nhờ tài xế dừng hẳn rồi mới chụp ảnh.</li>
<li><strong>Thời tiết:</strong> trên Radar gió và lạnh hơn trong phố – mang áo ấm. Xem <a href="../../thoi-tiet-da-lat/index.html">thời tiết Đà Lạt 14 ngày tới</a>.</li></ul>

<h2 id="t8">Đến các điểm đi jeep bằng gì, liên hệ ở đâu</h2>
<p>Jeep ở Langbiang, Cù Lần, Mộng Đào Nguyên được bán <strong>tại quầy hoặc tại chân núi</strong>, không cần đặt trước – đến nơi, mua vé, ngồi ghép hoặc bao xe. Việc cần lo là đi từ trung tâm lên phía bắc:</p>
<ul><li><strong>Xe máy:</strong> đường ĐT722 vắng và dốc – đổ đầy xăng, đi khi trời sáng. Xem <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>.</li>
<li><strong>Ô tô có tài xế</strong> gom Langbiang – Cù Lần – Thung Lũng Vàng trong một ngày: xe 7 chỗ city tour trọn ngày khoảng 1,2 triệu đ (xem <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>). Một số đơn vị có nhiều đánh giá tốt trên Google Maps:</li></ul>
''' + table([r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1]]) + '''
<p>LaDo chưa có danh sách đơn vị <em>tour jeep</em> đã kiểm tra trên Google Maps. Muốn tự tìm: mở Google Maps, gõ “Dalat jeep tour” hoặc “tour xe jeep Đà Lạt”, chọn nơi còn hoạt động, có nhiều đánh giá gần đây, đọc kỹ đánh giá 1–2 sao, rồi gọi hỏi giá trọn gói trước khi đặt.</p>
'''
FAQ = [
 ('Xe jeep Langbiang giá bao nhiêu?','Tham khảo 2026: khoảng 120.000 đồng/người khứ hồi nếu ngồi ghép, hoặc khoảng 720.000 đồng nếu bao riêng xe tối đa 6 người (Vietnamtourism, 11/2026). Chưa gồm vé cổng khoảng 50.000 đồng/người lớn. Hãy xem bảng giá tại quầy vì mỗi nguồn ghi một kiểu.'),
 ('Đi xe jeep lên đỉnh Langbiang mất bao lâu?','Khoảng 15 phút mỗi chiều từ khu du lịch lên đỉnh Radar (khoảng 1.900 m). Đi bộ đường nhựa mất khoảng 1,5–2 giờ.'),
 ('Xe jeep Làng Cù Lần giá bao nhiêu?','Khoảng 150.000 đồng/người (tham khảo 2026), đi đông có thể được bớt; vé cổng tính riêng.'),
 ('Thuê xe jeep ở Đà Lạt ở đâu?','Ở Đà Lạt, jeep chủ yếu mua vé tại điểm: quầy khu du lịch Langbiang, Làng Cù Lần, chân núi Mộng Đào Nguyên mùa hoa. Muốn đi cả ngày bằng jeep thì đặt tour jeep địa hình; tìm trên Google Maps với từ khóa “Dalat jeep tour”.'),
 ('Trẻ em đi xe jeep Langbiang có mất tiền không?','Một số trang ghi trẻ dưới 6 tuổi đi cùng người lớn được miễn vé jeep. Hãy hỏi lại tại quầy vì quy định có thể thay đổi.'),
 ('Có nên đi xe jeep hay đi bộ lên Langbiang?','Gia đình có trẻ nhỏ, người lớn tuổi hoặc ít thời gian nên đi jeep. Người khỏe, thích vận động có thể đi bộ đường nhựa khoảng 1,5–2 giờ hoặc trekking núi Bà cùng hướng dẫn viên.'),
 ('Tour xe jeep Đà Lạt cả ngày giá bao nhiêu?','Ví dụ trên GetYourGuide (12/2026), tour jeep địa hình khoảng 8 giờ có giá từ khoảng 54 USD/người. Hỏi rõ giá đã gồm vé tham quan, ăn trưa, đưa đón chưa.'),
]
READ = [('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('nui-langbiang-da-lat','Núi Langbiang: giá vé, xe jeep, trekking'),
        ('lang-cu-lan-da-lat','Làng Cù Lần: giá vé, xe jeep, nhà sàn'),('mong-dao-nguyen-da-lat','Mộng Đào Nguyên: mùa mai anh đào, xe jeep'),
        ('thue-xe-o-to-da-lat','Thuê ô tô Đà Lạt: tự lái và có tài xế'),('tour-da-lat-1-ngay','Tour Đà Lạt 1 ngày'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour')]
SRC = [('Vietnamtourism – Núi Lang Biang: đi bộ hay đi jeep (cập nhật 7/11/2026)','https://www.vietnamtourism.com/vi/nui-lang-biang-gan-da-lat-truyen-thuyet-di-bo-hay-di-jeep'),
       ('Agotourist – Review khu du lịch LangBiang (cập nhật 18/11/2026)','https://agotourist.com/langbiang-da-lat/'),
       ('Nam Thiên Travel – Review khu du lịch LangBiang 2026: giá vé xe jeep (sửa 9/2026)','https://namthientravel.com.vn/review-khu-du-lich-langbiang-da-lat/'),
       ('Newlifetravel – Review Làng Cù Lần Đà Lạt (sửa 11/2026)','https://newlifetravel.vn/lang-cu-lan-da-lat/'),
       ('BestPrice – Kinh nghiệm du lịch Làng Cù Lần','https://www.bestprice.vn/blog/diem-den-8/lang-cu-lan-916.html'),
       ('GetYourGuide – Dalat Jeep & 4WD tours (xem 12/2026)','https://www.getyourguide.com/dalat-l976/jeep-4wd-tours-tc39/'),
       ('TripHunter – Xe jeep ở núi Lang Biang','https://triphunter.vn/places/nui-lang-biang/items/xe-jeep-18638')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Jeep lên đỉnh Radar Langbiang khoảng 120.000 đ/người hoặc 720.000 đ/xe 6 chỗ, jeep Làng Cù Lần khoảng 150.000 đ/người, Mộng Đào Nguyên khoảng 100.000 đ/người; tour jeep địa hình, trẻ em, an toàn.',
            link_from=['nui-langbiang-da-lat','lang-cu-lan-da-lat','mong-dao-nguyen-da-lat'],
            plan_old='- [ ] xe-jeep-da-lat – "xe jeep đà lạt" / "thuê xe jeep đà lạt": Langbiang, đồi săn mây, Cù Lần – giá theo tuyến',
            plan_new='- [x] xe-jeep-da-lat – "xe jeep đà lạt" / "thuê xe jeep đà lạt" (phụ: giá jeep Langbiang, bao lâu, Cù Lần, ở đâu, trẻ em, đi bộ hay jeep, tour jeep) (13/12/2026) – chưa có danh bạ đơn vị tour jeep: vòng Chrome nên tìm trên Google Maps (“Dalat jeep tour”) và thêm vào danh bạ')
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/thue-do-chup-anh-da-lat/index.html">Thuê váy, đồ chụp ảnh</a></h3>'
    assert s.count(tab) == 1
    s = s.replace(tab, f'<div><h3><a href="blog/{SLUG}/index.html">Xe jeep Đà Lạt</a></h3><p>Giá jeep lên Radar Langbiang, Làng Cù Lần, Mộng Đào Nguyên và tour jeep địa hình.</p></div>' + tab)
    open(p, 'w').write(s)
print('broken:', check_links())
