# Bổ sung Bảo tàng Trà Long Đỉnh vào bài /blog/doi-che-cau-dat/ (12/12/2026)
import os, json, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'blog', 'doi-che-cau-dat', 'index.html')
s = open(P, encoding='utf-8').read()
assert 'id="m5b"' not in s, 'đã vá rồi'

def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)

rep('<li><a href="#m5">Ở Cầu Đất chơi gì?</a></li>',
    '<li><a href="#m5">Ở Cầu Đất chơi gì?</a></li><li><a href="#m5b">Bảo tàng Trà Long Đỉnh và đồi chè Long Đỉnh</a></li>')

SEC = '''<h2 id="m5b">Bảo tàng Trà Long Đỉnh và đồi chè Long Đỉnh</h2>
<p>Ở Cầu Đất có <strong>hai</strong> bảo tàng trà khác nhau, nhiều người hay nhầm: bảo tàng trong <strong>Cầu Đất Farm</strong> (nhà máy chè cũ từ năm 1927, kể ở trên) và <strong>Bảo tàng Trà Long Đỉnh</strong> do Công ty Long Đỉnh – một nhà làm trà ô long lâu năm ở vùng Cầu Đất – xây dựng. Bảo tàng Long Đỉnh nằm bên Quốc lộ 20, khu vực thôn Phát Chi, nay thuộc <strong>phường Xuân Trường – Đà Lạt</strong> (trước là xã Trạm Hành), cách trung tâm khoảng 20 km, sát rừng thông và các đồi chè của vùng.</p>
<div class="tblwrap"><table><thead><tr><th>Mục</th><th>Bảo tàng Trà Long Đỉnh</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Quốc lộ 20, khu vực Phát Chi, phường Xuân Trường – Đà Lạt (tìm “Bảo tàng Trà Long Đỉnh” trên bản đồ)</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 8:00 – 16:30 hằng ngày, vào cửa trước khoảng 16:00 (theo trang bán vé, xem 12/12/2026)</td></tr>
<tr><td>Vé tham khảo</td><td>Khoảng 100.000đ/người gói cơ bản (tham quan + thử trà); khoảng 150.000đ gói đầy đủ có thuyết minh, trứng trà, đồ uống. Giá có thể đổi, nên hỏi lại tại quầy</td></tr>
<tr><td>Thời gian nên dành</td><td>Khoảng 1 – 2 giờ</td></tr>
</tbody></table></div>
<p><strong>Có gì xem:</strong></p>
<ul>
<li><strong>Phòng trưng bày lịch sử trà:</strong> hàng trăm hiện vật, tranh ảnh, bản đồ cổ về trà thế giới và trà Việt; tượng Thần Nông đặt ở cửa chính. Báo Lâm Đồng ghi khuôn viên bảo tàng rộng chừng 3.500 m².</li>
<li><strong>Khu nông cụ của phu trà:</strong> gùi hái trà, nón lá, áo tơi và máy móc chế biến trà xưa.</li>
<li><strong>Cây chè cổ gần trăm năm tuổi</strong> do người Pháp mang đến, cùng vườn chè nhỏ trong khuôn viên.</li>
<li><strong>Thưởng trà và món ăn từ trà:</strong> thử trà ô long, trà xanh; quán có các món như cơm trà, trứng nấu trà, mì bò hồng trà, kem matcha (quán ăn có hôm đóng cửa, nên hỏi trước nếu định ăn trưa).</li>
</ul>
<p><strong>Nên chọn nơi nào?</strong> Muốn ngắm <strong>đồi chè trải rộng, săn mây, ngồi cà phê</strong> thì vào Cầu Đất Farm. Muốn <strong>tìm hiểu kỹ về trà</strong>, có người thuyết minh và thử nhiều loại trà thì ghé Long Đỉnh. Hai nơi cùng vùng Cầu Đất, đi xe chừng 10–15 phút, nên có thể ghép trong một buổi sáng: săn mây và dạo đồi chè trước, khoảng 9:00 – 10:00 sang Long Đỉnh khi bảo tàng đã mở.</p>
<p>Đồi chè quanh bảo tàng và dọc đường Cầu Đất phần lớn là đất sản xuất của doanh nghiệp và người dân: chỉ chụp ảnh ở lối đi, khu được mở cho khách, không tự ý vào luống chè hay hái búp.</p>

<h2 id="m6">Săn mây ở đồi chè: mấy giờ, mùa nào?</h2>'''
rep('\n<h2 id="m6">Săn mây ở đồi chè: mấy giờ, mùa nào?</h2>', '\n' + SEC)

QA = ('Bảo tàng Trà Long Đỉnh khác bảo tàng trà Cầu Đất Farm thế nào?',
      'Đây là hai nơi khác nhau. Bảo tàng ở Cầu Đất Farm nằm trong nhà máy chè cũ từ năm 1927, giữa đồi chè rộng. Bảo tàng Trà Long Đỉnh do Công ty Long Đỉnh xây dựng bên Quốc lộ 20 (khu Phát Chi, phường Xuân Trường – Đà Lạt), thiên về trưng bày lịch sử trà và thưởng trà; vé tham khảo khoảng 100.000 – 150.000đ, mở khoảng 8:00 – 16:30.')
rep('<details><summary>Đi Cầu Đất nên mua gì về làm quà?</summary>',
    f'<details><summary>{QA[0]}</summary><p>{QA[1]}</p></details>\n<details><summary>Đi Cầu Đất nên mua gì về làm quà?</summary>')
q = {"@type": "Question", "name": QA[0], "acceptedAnswer": {"@type": "Answer", "text": QA[1]}}
rep('{"@type":"Question","name":"Đi Cầu Đất nên mua gì về làm quà?"',
    json.dumps(q, ensure_ascii=False, separators=(',', ':')) + ',{"@type":"Question","name":"Đi Cầu Đất nên mua gì về làm quà?"')

rep('"dateModified":"2026-12-11"', '"dateModified":"2026-12-12"')
rep('Cập nhật: <time datetime="2026-12-11">2026-12-11</time>', 'Cập nhật: <time datetime="2026-12-12">2026-12-12</time>')

SRC = ('<li><a href="https://baolamdong.vn/doc-dao-khong-gian-van-hoa-am-thuc-tra-382999.html" rel="noopener">Báo Lâm Đồng – Độc đáo không gian văn hóa, ẩm thực trà (Bảo tàng Trà Long Đỉnh)</a></li>'
       '<li><a href="https://localvietnam.com/lam-dong/dalat/long-dinh-tea-museum/" rel="noopener">Local Vietnam – Long Dinh Tea Museum (vé, giờ mở cửa)</a></li>'
       '<li><a href="https://www.klook.com/activity/114867-da-lat-long-dinh-tea-museum-ticket" rel="noopener">Klook – Vé Bảo tàng Trà Long Đỉnh (xem 12/12/2026)</a></li></ul></main>')
rep('</ul></main>', SRC)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
