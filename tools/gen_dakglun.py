import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import quote_plus
from builder import build, publish, check_links
SLUG = 'thac-dak-glun'; DATE = '2026-12-20'
H1 = "Thác Đắk G'Lun (Đắk G'Lung) – thác rừng xã Tuy Đức: khu du lịch sinh thái, đường đi từ Gia Nghĩa, mùa đẹp và lưu ý"
TITLE = "Thác Đắk G'Lun 2026: khu du lịch, đường đi, mùa đẹp | LaDo"
DESC = ("Thác Đắk G'Lun (Đắk G'Lung, thác 72) ở thôn Quảng Tâm, xã Tuy Đức, Lâm Đồng (Tuy Đức, Đắk Nông cũ), cách Gia Nghĩa khoảng 55 km: "
        "thác cao khoảng 58–68 m giữa rừng, khu du lịch sinh thái, đường đi, mùa đẹp, truyền thuyết M'nông, lưu ý và điểm đi kèm.")
LEDE = ("<strong>Thác Đắk G'Lun</strong> – khu du lịch ghi là <strong>thác Đắk G'Lung</strong>, người địa phương còn gọi thác 72 hay thác Bãi 2 – "
        "nằm ở <strong>thôn Quảng Tâm, xã Tuy Đức, tỉnh Lâm Đồng</strong> (huyện Tuy Đức, Đắk Nông cũ), cách trung tâm Gia Nghĩa khoảng 55 km. "
        "Dòng thác đổ thẳng giữa rừng già vùng thượng nguồn sông Bé, quanh thác là khu du lịch sinh thái có chỗ nghỉ, cắm trại và trò chơi ngoài trời. "
        "Đây là điểm xa Đà Lạt, hợp ghép trong chuyến <a href=\"../ho-ta-dung/index.html\">hồ Tà Đùng</a> – Gia Nghĩa nhiều ngày.")
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=' + quote_plus("Thác Đắk G'Lung Lâm Đồng")
TOC = [('t1','Tóm tắt nhanh'),('t2',"Thác Đắk G'Lun có gì?"),('t3','Vé, giờ mở cửa, dịch vụ'),('t4','Đường đi'),
       ('t5','Mùa đẹp, giờ đẹp'),('t6','Truyền thuyết thác'),('t7','Lưu ý an toàn'),('t8','Đi kèm gần đó'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Địa chỉ</td><td>Khu du lịch thác Đắk G'Lung, thôn Quảng Tâm, xã Tuy Đức, tỉnh Lâm Đồng (theo website khu du lịch; trước 7/2025 là xã Quảng Tâm, huyện Tuy Đức, Đắk Nông)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 55 km từ trung tâm Gia Nghĩa (quốc lộ 14 rồi tỉnh lộ 6)</td></tr>
<tr><td>Cách Đà Lạt</td><td>Chưa có thông tin chính thức về số km – phải đi qua Gia Nghĩa, nên tính như chuyến nhiều ngày</td></tr>
<tr><td>Giá vé</td><td>Chưa có thông tin chính thức – các trang tổng hợp ghi lệch nhau (miễn phí / khoảng 40.000 đ); hỏi hotline khu du lịch trước khi đi</td></tr>
<tr><td>Giờ mở cửa</td><td>Chưa có thông tin chính thức; nên đến buổi sáng (khoảng 8:00 – 11:00)</td></tr>
<tr><td>Nên dành</td><td>Nửa ngày để ngắm thác, đi rừng; ở lại 1 đêm nếu muốn cắm trại, ngắm hoàng hôn</td></tr>
<tr><td>Mùa đẹp</td><td>Mùa khô (khoảng tháng 11 – 4) đường dễ đi; mùa mưa (tháng 5 – 10) thác nhiều nước nhưng đường trơn</td></tr>
<tr><td>Liên hệ</td><td>Khu du lịch thác Đắk G'Lung: 0261 6299 888 (website dakglung.vn)</td></tr>
</tbody></table></div>
<p><a href="{MAP}" target="_blank" rel="noopener">📍 Chỉ đường Google Maps</a></p>
<p>LaDo Travel xếp nơi này <strong>4/5 về thiên nhiên</strong>: thác và rừng là cảnh tự nhiên, nhưng quanh thác đã có khu dịch vụ (hồ bơi, zipline, nhà nghỉ).</p>
<h2 id="t2">Thác Đắk G'Lun có gì?</h2><ul>
<li><strong>Dòng thác đổ thẳng giữa rừng:</strong> Báo Lâm Đồng ghi thác cao khoảng 58 m; website khu du lịch ghi cao hơn 68 m, rộng khoảng 15 – 20 m tùy mùa, đổ gần như thẳng đứng. Hai con số lệch nhau, nên chỉ nên hiểu là thác cao khoảng 60 m.</li>
<li><strong>Rừng quanh thác:</strong> thác nằm ở vùng thượng nguồn sông Bé, được bao quanh bởi rừng – Báo Lâm Đồng nhắc hàng trăm ha rừng đặc dụng, website khu du lịch ghi hơn 1.000 ha rừng nguyên sinh.</li>
<li><strong>Tên gọi:</strong> theo website khu du lịch, tên thác bắt nguồn từ tiếng M'nông, chỉ nơi nghỉ ngơi của thần tiên và con người.</li>
<li><strong>Khu du lịch sinh thái:</strong> website khu du lịch liệt kê hồ bơi – công viên nước, thiên nga đạp nước, kayak, bắn cung, trượt cỏ, zipline băng qua hồ Mộng Lâm; chỗ ở gồm nhà nghỉ, bungalow, nhà trên cây, nhà nấm và khu cắm trại ngắm hoàng hôn. Bài Thương hiệu &amp; Công luận (4/2026) nhắc khu du lịch có gần 100 ha rừng tự nhiên, kết hợp tìm hiểu văn hóa người M'nông.</li>
</ul>
<h2 id="t3">Vé, giờ mở cửa, dịch vụ</h2><ul>
<li><strong>Vé:</strong> chưa có thông tin chính thức. Website khu du lịch có mục “Bảng giá” nhưng không hiện giá dạng chữ; các trang tổng hợp ghi lệch nhau (có trang ghi miễn phí, có trang ghi khoảng 40.000 đ). Gọi <strong>0261 6299 888</strong> để hỏi giá vé, giá trò chơi và phòng.</li>
<li><strong>Trò chơi, lưu trú:</strong> tính phí riêng (theo chương trình tour Đất Việt Tour, phí trò chơi ở khu du lịch không gồm trong giá tour).</li>
<li><strong>Còn hoạt động:</strong> có tour từ TP.HCM ghé khu du lịch Đắk G'Lung với lịch khởi hành cuối 2026 – đầu 2027 (Đất Việt Tour).</li>
<li><strong>Ăn uống:</strong> khu du lịch có nhà hàng (theo website); nếu đi tự do ngoài khu dịch vụ nên mang theo nước và đồ ăn nhẹ, vì vùng này xa khu dân cư.</li>
</ul>
<h2 id="t4">Đường đi</h2><ul>
<li><strong>Từ Gia Nghĩa:</strong> đi quốc lộ 14 khoảng 20 km tới Kiến Đức, rẽ phải vào tỉnh lộ 6 đi khoảng 35 km tới ngã ba Bãi 2, rẽ trái khoảng 2 km là tới thác (tổng khoảng 55 – 57 km). Đoạn cuối có chỗ bê tông, chỗ đường đất; từ bãi xe đi bộ khoảng 10 – 15 phút xuống thác.</li>
<li><strong>Từ TP.HCM:</strong> đi xe khách lên Gia Nghĩa (khoảng 250 km) rồi thuê xe vào thác, hoặc đi tour ghép Đắk G'Lung – Tà Đùng 2 ngày 1 đêm.</li>
<li><strong>Từ Đà Lạt:</strong> chưa có số km chính thức; phải đi về Gia Nghĩa trước, nên chỉ hợp khi đi chuyến dài nhiều ngày. Cần xe đưa đón xem <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a> và <a href="../di-deo-doc-da-lat-an-toan/index.html">đi đèo dốc an toàn</a>.</li>
<li>Sóng điện thoại vùng này yếu – tải sẵn bản đồ ngoại tuyến, hỏi đường người dân khi cần.</li>
</ul>
<h2 id="t5">Mùa đẹp, giờ đẹp</h2><ul>
<li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> đường vào khô ráo, trời mát, dễ đi và cắm trại.</li>
<li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> thác nhiều nước, đẹp và mạnh hơn, nhưng đường đất trơn; mang giày chống trơn, áo mưa mỏng.</li>
<li><strong>Giờ:</strong> buổi sáng khoảng 8:00 – 11:00 có ánh sáng đẹp và kịp về trước những cơn mưa chiều.</li>
</ul>
<h2 id="t6">Truyền thuyết thác</h2><p>Theo Báo Đắk Lắk, người M'nông gọi thác là <strong>Leng Rlu</strong>. Chuyện kể thác từng có một “trái tim” bằng đá, tiếng đập của nó giúp dân bon Bu Nơr tìm đường về khi lạc trong rừng. Khi có kẻ lấy trộm trái tim thác, đá vỡ rơi xuống suối, từ đó tiếng đập chỉ còn nghe được vào mùa mưa; dân làng phải cúng trâu, rượu cần thì bờ thác mới thôi sụp. Báo Lâm Đồng cũng nhắc câu chuyện tình của một đôi trai gái M'nông gắn với thác.</p>
<h2 id="t7">Lưu ý an toàn</h2><ul>
<li><strong>Không tắm ở chân thác:</strong> nước sâu, đá trơn, không có cứu hộ; mùa mưa nước chảy xiết. Chỉ dùng dịch vụ nước trong khu có người quản lý (hồ bơi, kayak).</li>
<li><strong>Đi theo nhóm,</strong> không tách đoàn đi sâu vào rừng – đường rừng dễ lạc và sóng yếu.</li>
<li><strong>Giày đế bám, đồ thay:</strong> lối xuống thác và đá ven suối trơn.</li>
<li><strong>Gọi trước khi đi</strong> mùa mưa để hỏi tình hình đường (0261 6299 888).</li>
<li><strong>Giữ rừng:</strong> không đốt lửa ngoài khu cho phép, không bẻ cây, mang rác về.</li>
</ul>
<h2 id="t8">Đi kèm gần đó</h2><ul>
<li><strong>Trung tâm Gia Nghĩa</strong> – khoảng 55 km, nơi có nhiều khách sạn, xe khách đi TP.HCM. Xem <a href="../gia-nghia-thuoc-tinh-nao/index.html">Gia Nghĩa thuộc tỉnh nào</a>.</li>
<li><strong>Hồ Tà Đùng</strong> – cách Gia Nghĩa khoảng 45 km về phía đông nam, nên từ thác đi khoảng 100 km (qua Gia Nghĩa). Xem <a href="../ho-ta-dung/index.html">hồ Tà Đùng</a>.</li>
<li><strong>Hồ Đắk Búk So</strong> – hồ trong vùng Đắk Búk So (Tuy Đức cũ), cùng khu vực với thác; khoảng cách chưa có số chính thức.</li>
<li><strong>Di tích bia Henri Maitre</strong> – di tích lịch sử ở vùng Đắk Búk So (Tuy Đức cũ); khoảng cách chưa có số chính thức.</li>
</ul>
'''.replace('{MAP}', MAP)
FAQ = [
 ("Thác Đắk G'Lun ở đâu, thuộc xã nào?","Thác ở thôn Quảng Tâm, xã Tuy Đức, tỉnh Lâm Đồng (theo website khu du lịch) – trước 7/2025 là xã Quảng Tâm, huyện Tuy Đức, Đắk Nông; cách trung tâm Gia Nghĩa khoảng 55 km."),
 ("Thác Đắk G'Lun và thác Đắk G'Lung có phải là một?","Đúng. Báo chí thường viết Đắk G'Lun hoặc Đắk Glun; khu du lịch ghi Đắk G'Lung; người địa phương còn gọi thác 72 hay thác Bãi 2."),
 ("Vé vào thác Đắk G'Lun bao nhiêu?","Chưa có thông tin chính thức. Các trang tổng hợp ghi lệch nhau (miễn phí hoặc khoảng 40.000 đ); trò chơi và lưu trú tính riêng. Nên gọi khu du lịch 0261 6299 888 trước khi đi."),
 ("Thác Đắk G'Lun cao bao nhiêu?","Báo Lâm Đồng ghi khoảng 58 m, website khu du lịch ghi hơn 68 m, rộng 15 – 20 m tùy mùa. Có thể hiểu là thác cao khoảng 60 m."),
 ("Đi thác Đắk G'Lun từ Gia Nghĩa thế nào?","Đi quốc lộ 14 khoảng 20 km tới Kiến Đức, rẽ phải vào tỉnh lộ 6 khoảng 35 km tới ngã ba Bãi 2, rẽ trái khoảng 2 km là tới thác. Đoạn cuối có đường đất, đi chậm khi mưa."),
 ("Có tắm ở thác Đắk G'Lun được không?","Không nên tắm ở chân thác: nước sâu, đá trơn, không có cứu hộ, mùa mưa nước xiết. Nếu muốn chơi nước, dùng hồ bơi, kayak trong khu có người quản lý."),
 ("Thác Đắk G'Lun có chỗ ngủ, cắm trại không?","Có. Website khu du lịch liệt kê nhà nghỉ, bungalow, nhà trên cây, nhà nấm và khu cắm trại ngắm hoàng hôn; giá chưa công bố dạng chữ, cần gọi hỏi."),
]
READ = [('ho-ta-dung','Hồ Tà Đùng'),('gia-nghia-thuoc-tinh-nao','Gia Nghĩa thuộc tỉnh nào'),('thac-da-lat','Thác Đà Lạt'),
        ('thac-dambri-bao-loc','Thác Đambri Bảo Lộc'),('thac-bobla-di-linh','Thác Bobla Di Linh'),('thac-pongour','Thác Pongour')]
SRC = [("Khu du lịch thác Đắk G'Lung – website chính thức (thôn Quảng Tâm, xã Tuy Đức, Lâm Đồng; thác cao hơn 68 m, rộng 15–20 m; hơn 1.000 ha rừng; dịch vụ, lưu trú; ĐT 0261 6299 888)",'https://dakglung.vn/gioi-thieu/'),
       ("Báo Lâm Đồng – Vẻ đẹp lãng mạn thác Đắk G'lun (thác cao 58 m, thôn 5 Quảng Tâm, rừng đặc dụng, cắm trại)",'https://baolamdong.vn/ve-dep-lang-man-thac-dak-g-lun-135630.html'),
       ("Thương hiệu & Công luận – Lâm Đồng tăng tốc du lịch hè (14/4/2026: khu du lịch sinh thái Đắk G'lung, xã Tuy Đức, gần 100 ha rừng tự nhiên, văn hóa M'nông)",'https://thuonghieucongluan.com.vn/lam-dong-tang-toc-du-lich-he-khang-dinh-vi-the-diem-den-a313880.html'),
       ("HDV Local – Thác Đắk G'Lun Lâm Đồng (12/2026: thôn 5 xã Tuy Đức, cách Gia Nghĩa khoảng 55 km, đường đi, mùa nước, không tắm chân thác)",'https://hdvlocal.com/en/blogs/du-lich/thac-dak-glun-lam-dong'),
       ("52hz – Thác Đăk G'Lun (cập nhật 7/2026: thác Bãi 2, đường đi qua Kiến Đức, mùa khô tháng 11–4)",'https://52hz.vn/thac-dak-glun/'),
       ("Báo Đắk Lắk – Truyền thuyết về thác Đắk Glun (12/2022: tên M'nông Leng Rlu, trái tim thác)",'https://baodaklak.vn/du-lich/202212/truyen-thuyet-ve-thac-dak-glun-e404b18/'),
       ("Đất Việt Tour – Tour KDL Đắk G'lung – hồ Tà Đùng (lịch khởi hành 12/2026 – 3/2027; trò chơi tính phí riêng)",'https://datviettour.com.vn/tour-kdl-dak-g-lung-ho-ta-dung-3352'),
       ("Mytour – 5 điểm du lịch Tuy Đức (cập nhật 12/2026: hồ Đắk Búk So, bia Henri Maitre; vé thác khoảng 40.000 đ – chưa chính thức)",'https://mytour.vn/vi/blog/bai-viet/kham-pha-5-diem-du-lich-tuyet-voi-nhat-tai-tuy-duc-dak-nong.html')]
ABOUT = {"@type":"TouristAttraction","name":"Thác Đắk G'Lun (Khu du lịch thác Đắk G'Lung)","address":"Thôn Quảng Tâm, xã Tuy Đức, Lâm Đồng","telephone":"+842616299888","url":"https://dakglung.vn/"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  "Thác cao khoảng 60 m giữa rừng thượng nguồn sông Bé, thôn Quảng Tâm, xã Tuy Đức (Đắk Nông cũ), cách Gia Nghĩa khoảng 55 km: khu du lịch sinh thái, đường đi, mùa đẹp, truyền thuyết M'nông, lưu ý và điểm đi kèm.",
  link_from=['ho-ta-dung','gia-nghia-thuoc-tinh-nao'],
  plan_old="38. [ ] Thác Đắk G'Lun",
  plan_new="38. [x] Thác Đắk G'Lun (KDL Đắk G'Lung) – /blog/thac-dak-glun/ (đăng 20/12/2026; thôn Quảng Tâm, xã Tuy Đức theo website dakglung.vn; còn hoạt động theo tin 4/2026 + tour khởi hành 12/2026–3/2027; vé nguồn lệch miễn phí/40k → chưa chính thức; độ cao 58 m (Báo Lâm Đồng) vs 68 m (website); cách Gia Nghĩa 55 km; khoảng cách Đà Lạt chưa chính thức; thêm CONTACT 0261 6299 888; TN 4. Ghi chú: danh sách Đà Lạt đã cạn – vòng sau nên tìm thêm điểm Đà Lạt mới (vd. kiểm lại Bích Câu, Minh Tâm) để giữ tỉ lệ 70%)")
print('broken:', check_links())
