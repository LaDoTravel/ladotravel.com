import sys, os, html; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import local, pretty
SLUG = 'thue-leu-cam-trai-da-lat'; DATE = '2026-12-20'
H1 = 'Thuê lều cắm trại Đà Lạt 2026 – giá thuê lều, túi ngủ, bếp nướng, đặt cọc, nơi được phép cắm trại và danh sách tiệm'
TITLE = 'Thuê lều cắm trại Đà Lạt 2026: giá lều, đồ cắm trại, nơi cắm | LaDo'
DESC = ('Thuê lều cắm trại Đà Lạt 2026: lều 2 người khoảng 150.000 đ/ngày (kèm túi ngủ, tấm cách nhiệt, đèn), lều 4 người 200.000–300.000 đ, '
        'lều 6 người 250.000–500.000 đ; túi ngủ, bếp nướng, cọc CCCD, nơi được phép cắm trại, quy định và danh sách tiệm kèm số điện thoại.')
LEDE = ('<strong>Thuê lều cắm trại Đà Lạt</strong> khá dễ: nhiều tiệm và công ty du lịch cho thuê lều theo ngày, thường đã kèm túi ngủ, tấm cách nhiệt và đèn. '
        'Theo bảng giá trên trang của một số đơn vị (xem 12/2026), combo <strong>lều 2 người khoảng 150.000 đồng/ngày</strong>, '
        '<strong>lều 4 người khoảng 200.000–300.000 đồng</strong>, <strong>lều 6 người khoảng 250.000–500.000 đồng</strong>; túi ngủ lẻ khoảng 30.000 đồng, bếp nướng 30.000–50.000 đồng. '
        'Điều quan trọng không kém giá thuê là <strong>cắm ở đâu</strong>: Lâm Đồng không cho cắm trại tự phát ở nơi công cộng, rừng thông, nơi nguy hiểm – chỉ nên cắm ở khu du lịch, khu cắm trại có người quản lý. '
        'Bài này gom giá thuê, thủ tục đặt cọc, danh sách đồ cần mang, nơi được phép cắm trại và danh sách đơn vị cho thuê để bạn liên hệ trực tiếp.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Giá thuê lều cắm trại Đà Lạt 2026'),('t3','Thủ tục thuê, đặt cọc, giao lều'),('t4','Cắm trại ở đâu được phép'),
       ('t5','Quy định cắm trại ở Lâm Đồng'),('t6','Cần mang gì khi cắm trại Đà Lạt'),('t7','Thuê lều tự cắm hay đi tour, glamping'),('t8','Danh sách đơn vị cho thuê lều ở Đà Lạt'),('hoi-dap','Hỏi đáp')]
MAP = 'https://www.google.com/maps/search/?api=1&query=thu%C3%AA+l%E1%BB%81u+c%E1%BA%AFm+tr%E1%BA%A1i+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'

# Đơn vị: (tên, mô tả, địa chỉ, điện thoại, nguồn)
LEU = [
    ('Tour Đà Lạt Travel – thuê lều', 'Combo lều 2/4/6 người kèm đồ ngủ; giao miễn phí khách sạn Phường 1, 2 cũ; bảo lưu khi bão', '90 Nguyễn Hữu Cầu, phường Lâm Viên – Đà Lạt', '+84 398 181 831', 'Bảng giá trên trang của đơn vị (cập nhật 7/2026)'),
    ('Viet Action Tours – cho thuê lều trại', 'Lều 2/4/6 người kèm túi ngủ, tấm cách nhiệt, đèn; bếp nướng, bàn ghế, bạt che mưa', '32 Phan Đình Giót – Đà Lạt', '+84 918 924 302', 'Bảng giá và số hotline trên trang của đơn vị'),
    ('Thuê lều Đà Lạt – Jungle Camping Events', 'Cho thuê lều, đồ cắm trại; giảm 10% cho khách quen, sinh viên (từ lần thuê thứ 3)', '70 Phạm Ngọc Thạch – Đà Lạt (một nguồn cũ ghi 73 Ngô Thì Sỹ)', '+84 976 823 677', 'Số điện thoại trùng ở 2 trang tổng hợp (Toplist, Mia.vn) – hỏi lại địa chỉ'),
]


def leu_table(rows):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>Địa chỉ</th><th>Liên hệ</th><th>Nguồn</th></tr></thead><tbody>']
    for name, desc, addr, ph, src in rows:
        maps = 'https://www.google.com/maps/search/' + html.escape((name.split(' – ')[0] + ' ' + addr.split(' (')[0]).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


BODY = '''
<p class="tip">🧭 Thuộc cụm <a href="../thue-do-chup-anh-da-lat/index.html">Thuê đồ Đà Lạt – váy, áo dài, máy ảnh, đồ du lịch</a>. Xem thêm: <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt (có gói cắm trại)</a>, <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a> để chở đồ ra bãi cắm, <a href="../chup-anh-ngoai-canh-da-lat/index.html">chụp ảnh ngoại cảnh</a>. 📞 Cần liên hệ ngay? Xem <a href="#t8">danh sách đơn vị cho thuê lều</a>.</p>
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Lều 2 người (combo)</td><td>Khoảng 150.000 đ/ngày – thường kèm 2 túi ngủ, tấm cách nhiệt, đèn</td></tr>
<tr><td>Lều 4 người (combo)</td><td>Khoảng 200.000–300.000 đ/ngày</td></tr>
<tr><td>Lều 6 người</td><td>Khoảng 250.000–500.000 đ/ngày (lều lớn kiểu glamping đắt hơn)</td></tr>
<tr><td>Đồ lẻ</td><td>Túi ngủ khoảng 30.000 đ, đèn lều 15.000–20.000 đ, bếp nướng 30.000–50.000 đ, bàn hoặc ghế xếp khoảng 50.000 đ, bạt che mưa khoảng 100.000 đ/bộ</td></tr>
<tr><td>Đặt cọc</td><td>Thường để lại CCCD/hộ chiếu bản gốc, hoặc cọc tiền mặt khoảng 1–2 triệu đ/bộ</td></tr>
<tr><td>Nơi nên cắm</td><td>Khu du lịch, khu cắm trại có người quản lý (Thung Lũng Vàng, các khu dịch vụ quanh hồ Tuyền Lâm, Langbiang, khu cắm trại trên đồi Đa Phú…)</td></tr>
<tr><td>Không được</td><td>Cắm trại tự phát ở nơi công cộng, rừng thông, ven suối, vùng sạt lở; đốt lửa ngoài chỗ cho phép</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô khoảng tháng 11 – tháng 4 ít mưa nhưng đêm lạnh và là mùa nguy cơ cháy rừng cao</td></tr>
<tr><td>Tìm tiệm gần bạn</td><td><a href="''' + MAP + '''" target="_blank" rel="noopener">📍 Tìm “thuê lều cắm trại Đà Lạt” trên Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ bảng giá trên trang các đơn vị cho thuê (ghi ở Nguồn tham khảo), xem tháng 12/2026; dịp lễ, Tết có thể cao hơn. Hỏi lại giá, những gì có trong combo và tiền cọc trước khi thuê. LaDo không cho thuê lều và không nhận hoa hồng.</p>

<h2 id="t2">Giá thuê lều cắm trại Đà Lạt 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Món (nguồn)</th><th>Giá</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Combo lều 2 người – Tour Đà Lạt Travel</td><td>150.000 đ/ngày</td><td>Trang ghi giá tham khảo, có thể tăng mùa cao điểm, lễ, Tết (cập nhật 7/2026)</td></tr>
<tr><td>Combo lều 4 người – Tour Đà Lạt Travel</td><td>300.000 đ/ngày</td><td></td></tr>
<tr><td>Combo lều 6 người (glamping) – Tour Đà Lạt Travel</td><td>500.000 đ/ngày</td><td></td></tr>
<tr><td>Lều 2 người – Viet Action Tours</td><td>150.000 đ/ngày</td><td>Lều 2 lớp, 2 túi ngủ, 1 tấm cách nhiệt, 1 đèn</td></tr>
<tr><td>Lều 4 người – Viet Action Tours</td><td>300.000 đ/ngày</td><td>4 túi ngủ, 2 tấm cách nhiệt, 1 đèn</td></tr>
<tr><td>Lều 6 người – Viet Action Tours</td><td>450.000 đ/ngày</td><td>6 túi ngủ, 3 tấm cách nhiệt, 1 đèn</td></tr>
<tr><td>Túi ngủ / đèn lều – Viet Action Tours</td><td>30.000 đ / 20.000 đ mỗi cái</td><td></td></tr>
<tr><td>Bộ bếp nướng / bàn xếp / ghế xếp – Viet Action Tours</td><td>50.000 đ mỗi món</td><td></td></tr>
<tr><td>Bạt trải 3×3 m / bộ bạt che mưa 3×6 m – Viet Action Tours</td><td>30.000 đ / 100.000 đ</td><td></td></tr>
<tr><td>Bộ đèn trang trí lều – Viet Action Tours</td><td>200.000 đ/bộ</td><td>Dây đèn, đèn chính, pin</td></tr>
<tr><td>Lều 2 / 4 / 5 / 6 người – Mia.vn (9/2023)</td><td>150.000 / 200.000 / 220.000 / 250.000 đ/ngày</td><td>Mức cũ hơn, tham khảo; bếp than hoa khoảng 30.000 đ, đèn 15.000 đ</td></tr>
</tbody></table></div>
<p>Trang Viet Action Tours không ghi ngày cập nhật bảng giá, nên xem như mức tham khảo. Nhìn chung, <strong>thuê lều cắm trại Đà Lạt giá rẻ</strong> nhất là combo lều 2 người khoảng 150.000 đồng – chia cho 2 người thì khoảng 75.000 đồng/người/đêm, chưa tính phí vào khu cắm trại, củi, đồ ăn.</p>

<h2 id="t3">Thủ tục thuê, đặt cọc, giao lều</h2>
<ul><li><strong>Giấy tờ, cọc:</strong> thường trả trước tiền thuê và để lại CCCD hoặc hộ chiếu bản gốc; không có giấy tờ thì cọc tiền mặt, một đơn vị ghi khoảng 1.000.000–2.000.000 đồng mỗi bộ, hoàn lại khi trả lều nguyên vẹn.</li>
<li><strong>Kiểm tra khi nhận:</strong> dựng thử hoặc đếm đủ cọc, dây, khóa kéo, lớp chống mưa (lều 2 lớp); chụp ảnh tình trạng lều để tránh tranh cãi khi trả.</li>
<li><strong>Giao lều:</strong> một đơn vị giao miễn phí đến khách sạn khu trung tâm (Phường 1, 2 cũ), giao ra bãi cắm ngoại ô như hồ Tuyền Lâm, Thung Lũng Vàng thì tính khoảng 50.000–100.000 đồng tiền xe.</li>
<li><strong>Trời xấu:</strong> hỏi trước chính sách dời ngày – có nơi cho bảo lưu tiền khi bão, áp thấp không cắm được.</li>
<li><strong>Đền bù:</strong> hỏi rõ mức đền khi lều rách, cháy (tàn lửa than nướng rất dễ làm thủng vải lều).</li></ul>

<h2 id="t4">Cắm trại ở đâu được phép</h2>
<p>Sở Văn hóa, Thể thao và Du lịch Lâm Đồng cho biết cắm trại được phép tại các khu, điểm du lịch có tổ chức dịch vụ cắm trại; nơi công cộng như bãi đất ven hồ, đồi cỏ, rừng thông thì không thuộc diện được cắm tự do. Một số nơi có khu cắm trại có quản lý:</p>
<div class="tblwrap"><table><thead><tr><th>Nơi</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td><a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng (hồ Suối Vàng)</a></td><td>Khu du lịch có khu cắm trại qua đêm; một trang du lịch ghi khoảng 120.000 đồng/người lớn – gọi hỏi trước, nhất là cuối tuần</td></tr>
<tr><td><a href="../ho-tuyen-lam-da-lat/index.html">Hồ Tuyền Lâm</a></td><td>Có nhiều khu cắm trại, glamping do doanh nghiệp quản lý ven hồ; chọn khu có dịch vụ, nơi được phép dùng lửa</td></tr>
<tr><td><a href="../nui-langbiang-da-lat/index.html">Khu du lịch Langbiang</a></td><td>Có dịch vụ cắm trại, cồng chiêng buổi tối tính riêng; đêm trên núi rất lạnh</td></tr>
<tr><td><a href="../doi-da-phu-da-lat/index.html">Đồi Đa Phú</a></td><td>Có vài khu cắm trại do người dân làm, có thể thu phí riêng; đường đất dốc</td></tr>
<tr><td>Glamping (lều dựng sẵn có giường)</td><td>Rải rác ở Langbiang, Xuân Hương, Xuân Trường – Cầu Đất; một trang du lịch ghi khoảng 800.000–1.000.000 đồng/người trở lên</td></tr>
</tbody></table></div>
<p>Khu cắm trại có quản lý thường có nhà vệ sinh, nước, chỗ đốt lửa an toàn và người trực đêm – an toàn hơn nhiều so với tự dựng lều giữa đồi. Nhiều khu cho thuê lều luôn tại chỗ, nên hỏi trước: có khi không cần thuê lều mang theo.</p>

<h2 id="t5">Quy định cắm trại ở Lâm Đồng</h2>
<ul><li><strong>Không cắm trại tự phát:</strong> năm 2021 và 2022 Sở Văn hóa, Thể thao và Du lịch Lâm Đồng đã có văn bản yêu cầu không để du khách, công ty lữ hành tự ý cắm trại ở khu vực công cộng, khu vực nguy hiểm (lũ quét, sạt lở mùa mưa), vì ảnh hưởng an ninh trật tự, phòng chống cháy nổ, vệ sinh môi trường.</li>
<li><strong>Vào rừng phải có phép của chủ rừng:</strong> theo Nghị định 146/2026/NĐ-CP (hiệu lực từ 25/6/2026), tổ chức tham quan, du lịch trong rừng mà không được chủ rừng cho phép có thể bị phạt 4–6 triệu đồng; kinh doanh dịch vụ du lịch trong rừng không phép bị phạt cao hơn.</li>
<li><strong>Lửa trong rừng thông:</strong> mùa khô (khoảng tháng 12 – 4) là cao điểm nguy cơ cháy rừng ở Đà Lạt; lá thông khô có nhựa rất dễ bắt lửa. Chỉ nướng, đốt lửa ở chỗ khu cắm trại cho phép, dập tắt hẳn bằng nước trước khi ngủ và khi rời đi.</li>
<li><strong>Mang rác về,</strong> không xả rác, không chặt cây, bẻ cành làm củi – nhiều khu bán củi khô.</li></ul>
<p>Không cắm trại trong khu có biển cấm, rào chắn, khu bảo vệ nghiêm ngặt của vườn quốc gia, ven suối và lòng hồ thủy điện (nước có thể lên nhanh khi mưa hoặc xả lũ).</p>

<h2 id="t6">Cần mang gì khi cắm trại Đà Lạt</h2>
<ul><li><strong>Đồ ấm thật kỹ:</strong> đêm Đà Lạt lạnh, trên đồi, núi còn lạnh hơn và có sương – áo khoác dày, mũ len, tất, găng tay; túi ngủ nên hỏi loại chịu lạnh.</li>
<li><strong>Tấm cách nhiệt hoặc đệm hơi:</strong> mặt đất ban đêm rất lạnh và ẩm, nên lót thêm.</li>
<li><strong>Đèn pin, sạc dự phòng,</strong> áo mưa, túi nilon bọc đồ, khăn giấy ướt.</li>
<li><strong>Thuốc chống côn trùng,</strong> thuốc cá nhân, nước uống đủ dùng.</li>
<li><strong>Túi đựng rác</strong> để mang rác về.</li></ul>
<p>Xem thêm <a href="../da-lat-thang-nao-dep-nhat/index.html">Đà Lạt tháng nào đẹp nhất</a> để chọn thời điểm và <a href="../../thoi-tiet-da-lat/index.html">dự báo thời tiết Đà Lạt 14 ngày</a> trước khi đi.</p>

<h2 id="t7">Thuê lều tự cắm hay đi tour, glamping</h2>
<div class="tblwrap"><table><thead><tr><th>Cách</th><th>Hợp với</th><th>Chi phí tham khảo</th></tr></thead><tbody>
<tr><td>Thuê lều, tự cắm ở khu có quản lý</td><td>Nhóm bạn quen đi phượt, muốn tiết kiệm</td><td>Lều khoảng 150.000–300.000 đ/đêm + phí vào khu + đồ ăn, xe</td></tr>
<tr><td>Tour cắm trại (có người dẫn, lo lều, bữa BBQ, xe đưa đón)</td><td>Lần đầu cắm trại, không muốn tự chở đồ</td><td>Một đơn vị ghi tour cắm trại hồ Tuyền Lâm khoảng 750.000 đ/khách (trang ghi nhiều mức khác nhau, hỏi lại)</td></tr>
<tr><td>Glamping (lều dựng sẵn có giường, nệm)</td><td>Cặp đôi, gia đình có trẻ nhỏ, muốn tiện nghi</td><td>Khoảng 800.000–1.000.000 đ/người trở lên</td></tr>
</tbody></table></div>
<p>Muốn cắm trại để sáng ra ngắm mây, xem thêm gói cắm trại săn mây trong bài <a href="../tour-san-may-da-lat/index.html">tour săn mây Đà Lạt</a>. Chở lều, bếp ra bãi cắm thì <a href="../thue-xe-may-da-lat/index.html">thuê xe máy</a> hoặc <a href="../thue-xe-o-to-da-lat/index.html">thuê ô tô Đà Lạt</a>.</p>

<h2 id="t8">Danh sách đơn vị cho thuê lều ở Đà Lạt</h2>
<p>Các đơn vị dưới đây có bảng giá trên trang của họ hoặc số điện thoại trùng khớp ở ít nhất 2 nguồn. Gọi hoặc nhắn Zalo để hỏi lều còn trống, giá mới nhất và cách nhận – trả.</p>
''' + leu_table(LEU) + '''
<p class="note">Số điện thoại, địa chỉ lấy từ trang chính thức của đơn vị hoặc trang tổng hợp (xem 12/2026), chưa kiểm trên Google Maps. Còn nhiều tiệm nhỏ khác – tìm “thuê lều cắm trại Đà Lạt” trên <a href="''' + MAP + '''" target="_blank" rel="noopener">Google Maps</a>, xem số sao và đánh giá mới nhất trước khi thuê. Nếu thông tin chưa đúng hoặc đơn vị muốn cập nhật, nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a>.</p>
'''
FAQ = [
 ('Thuê lều cắm trại Đà Lạt giá bao nhiêu?','Theo bảng giá trên trang một số đơn vị (12/2026): combo lều 2 người khoảng 150.000 đồng/ngày (kèm túi ngủ, tấm cách nhiệt, đèn), lều 4 người khoảng 200.000–300.000 đồng, lều 6 người khoảng 250.000–500.000 đồng. Túi ngủ lẻ khoảng 30.000 đồng, bếp nướng 30.000–50.000 đồng. Lễ, Tết có thể cao hơn.'),
 ('Thuê lều ở Đà Lạt cần giấy tờ gì, đặt cọc bao nhiêu?','Thường trả trước tiền thuê và để lại CCCD hoặc hộ chiếu bản gốc; không có giấy tờ thì cọc tiền mặt, một đơn vị ghi khoảng 1–2 triệu đồng mỗi bộ, hoàn lại khi trả lều nguyên vẹn.'),
 ('Cắm trại ở Đà Lạt ở đâu được phép?','Ở các khu, điểm du lịch có tổ chức dịch vụ cắm trại như Thung Lũng Vàng, các khu cắm trại có quản lý quanh hồ Tuyền Lâm, khu du lịch Langbiang, các khu cắm trại trên đồi Đa Phú, các điểm glamping. Lâm Đồng không cho cắm trại tự phát ở nơi công cộng, rừng thông, khu vực nguy hiểm.'),
 ('Tự cắm trại trong rừng thông Đà Lạt có bị phạt không?','Lâm Đồng không cho cắm trại tự phát ở nơi công cộng và khu vực nguy hiểm. Theo Nghị định 146/2026/NĐ-CP (từ 25/6/2026), tổ chức tham quan, du lịch trong rừng mà không được chủ rừng cho phép có thể bị phạt 4–6 triệu đồng. Gây cháy rừng còn bị xử lý nặng hơn. Nên cắm ở khu có quản lý.'),
 ('Thuê lều có giao tận nơi không?','Có đơn vị giao miễn phí đến khách sạn khu trung tâm; giao ra bãi cắm ngoại ô như hồ Tuyền Lâm, Thung Lũng Vàng thì tính thêm khoảng 50.000–100.000 đồng tiền xe. Hỏi trước khi đặt.'),
 ('Cắm trại Đà Lạt mùa nào đẹp, cần mang gì?','Mùa khô khoảng tháng 11 – tháng 4 ít mưa, trời trong, nhưng đêm rất lạnh và là mùa nguy cơ cháy rừng cao. Mang áo khoác dày, mũ len, tất, tấm cách nhiệt, đèn pin, sạc dự phòng, áo mưa, thuốc chống côn trùng và túi đựng rác.'),
]
READ = [('thue-do-chup-anh-da-lat','Thuê đồ Đà Lạt: váy, áo dài, máy ảnh, danh sách tiệm'),('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),
        ('tour-san-may-da-lat','Tour săn mây Đà Lạt'),('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng – hồ Suối Vàng'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm'),('doi-da-phu-da-lat','Đồi Đa Phú')]
SRC = [('Tour Đà Lạt Travel – Combo cho thuê lều Đà Lạt (bảng giá, cập nhật 7/2026)','https://tourdalattravel.com/thue-leu-da-lat/'),
       ('Viet Action Tours – Cho thuê lều trại tại Đà Lạt (bảng giá)','https://vietaction.com/leu-trai-vi'),
       ('Mia.vn – Tất tần tật về cắm trại ở Đà Lạt (9/2023)','https://mia.vn/cam-nang-du-lich/tat-tan-tat-ve-cam-trai-o-da-lat-danh-cho-hoi-nghien-xe-dich-1879'),
       ('Toplist – Top 6 địa chỉ thuê lều cắm trại ở Đà Lạt','https://toplist.vn/top-list/dia-chi-thue-leu-cam-trai-gia-re-uy-tin-nhat-tai-da-lat-55677.htm'),
       ('Thanh Niên – Du khách không được cắm trại dã ngoại “chui” trong rừng ở Lâm Đồng (5/2021)','https://thanhnien.vn/du-khach-khong-duoc-cam-trai-da-ngoai-chui-trong-rung-o-lam-dong-1851064572.htm'),
       ('Zing News – Lâm Đồng cấm cắm trại tự phát (9/2022)','https://lifestyle.zingnews.vn/lam-dong-cam-cam-trai-tu-phat-post1352689.html'),
       ('Bộ Nông nghiệp và Môi trường – Mức phạt hành vi lấn chiếm và sử dụng môi trường rừng trái quy định (Nghị định 146/2026/NĐ-CP)','https://mae.gov.vn/muc-phat-hanh-vi-lan-chiem-va-su-dung-moi-truong-rung-trai-quy-dinh-21689.htm'),
       ('Hoa Đà Lạt Travel – Glamping Đà Lạt (giá tham khảo)','https://hoadalattravel.vn/dia-diem-du-lich/glamping-da-lat/'),
       ('Intour – Tour cắm trại trong rừng ở hồ Tuyền Lâm','https://intour.vn/tour-camping-cam-trai/tour-cam-trai-trong-rung-o-ho-tuyen-lam-da-lat-951')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
CARD = 'Lều 2 người khoảng 150.000 đ/ngày (kèm túi ngủ, đèn), lều 4 người 200.000–300.000 đ, 6 người 250.000–500.000 đ; đặt cọc, nơi được phép cắm trại, quy định, danh sách tiệm.'
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, CARD, link_from=['thue-do-chup-anh-da-lat', 'thung-lung-vang-ho-suoi-vang', 'tour-san-may-da-lat'],
            plan_old='- [ ] thue-leu-cam-trai-da-lat – thuê lều, đồ cắm trại + nơi được phép cắm trại (Nghị định 146/2026 về môi trường rừng)',
            plan_new='- [x] thue-leu-cam-trai-da-lat – "thuê lều cắm trại đà lạt" (phụ: giá, giấy tờ đặt cọc, cắm trại ở đâu được phép, có bị phạt không, giao tận nơi, mùa nào, mang gì) (20/12/2026) – giá từ trang Tour Đà Lạt Travel (7/2026), Viet Action Tours (không ghi ngày), Mia.vn (2023); danh sách 3 đơn vị (2 lấy số từ trang chính thức, 1 số trùng 2 trang tổng hợp; số Viet Action trên Toplist khác trang chính thức – dùng số trang chính thức), chưa kiểm Google Maps: vòng Chrome nên tìm “thuê lều cắm trại Đà Lạt” trên Google Maps và thêm vào danh bạ')
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
    tools = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(root, 'index.html'); s = open(p).read()
    a = f'<article><small>Khám phá</small><h3><a href="blog/{SLUG}/index.html">'
    assert s.count(a) == 1; s = s.replace(a, a.replace('Khám phá', 'Thuê xe &amp; tour'))
    tab = '<div><h3><a href="blog/chup-anh-ngoai-canh-da-lat/index.html">Chụp ảnh ngoại cảnh</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm theo đầu người; chọn thợ chụp, điểm và giờ đẹp.</p></div>'
    assert s.count(tab) == 1
    s = s.replace(tab, tab + f'<div><h3><a href="blog/{SLUG}/index.html">Thuê lều cắm trại</a></h3><p>Lều 2 người khoảng 150.000 đ/ngày kèm túi ngủ, đèn; đặt cọc, nơi được phép cắm trại, danh sách tiệm.</p></div>')
    open(p, 'w').write(s)
    # bài trụ cụm D
    a = '📸 Muốn thuê thợ chụp: <a href="../chup-anh-ngoai-canh-da-lat/index.html">chụp ảnh ngoại cảnh Đà Lạt – giá gói, studio</a>. '
    b = a + '⛺ Đi cắm trại: <a href="../thue-leu-cam-trai-da-lat/index.html">thuê lều cắm trại Đà Lạt – giá, nơi được phép cắm</a>. '
    for f in [os.path.join(root, 'blog', 'thue-do-chup-anh-da-lat', 'index.html'), os.path.join(tools, 'gen_thuedo.py')]:
        s = open(f).read(); assert s.count(a) == 1, f; open(f, 'w').write(s.replace(a, b))
    # trang tổng dịch vụ
    g = os.path.join(tools, 'gen_dichvu_hub.py'); s = open(g).read()
    a = '<div><h3><a href="../chup-anh-ngoai-canh-da-lat/index.html">Chụp ảnh ngoại cảnh (thuê thợ chụp)</a></h3><p>Gói 1 người khoảng 960.000–1.700.000 đ, cặp đôi 1,2–1,8 triệu, nhóm 360.000–800.000 đ/người, bình minh khoảng 2,5 triệu; gói gồm gì, chọn thợ chụp, điểm và giờ đẹp.</p></div>'
    if f'../{SLUG}/' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + f'\n<div><h3><a href="../{SLUG}/index.html">Thuê lều, đồ cắm trại</a></h3><p>Lều 2 người khoảng 150.000 đ/ngày kèm túi ngủ, đèn; lều 4–6 người, bếp nướng, đặt cọc, nơi được phép cắm trại, quy định và danh sách tiệm.</p></div>')
        open(g, 'w').write(s)
print('broken:', check_links())
