import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'lang-cu-lan-da-lat'; DATE = '2026-12-12'
H1 = 'Làng Cù Lần Đà Lạt – giá vé, xe jeep, nhà sàn giữa rừng dưới chân Langbiang'
TITLE = 'Làng Cù Lần Đà Lạt: giá vé 2026, xe jeep, nhà sàn, đường đi | LaDo'
DESC = ('Làng Cù Lần là khu du lịch sinh thái giữa rừng thông và rừng già dưới chân núi Langbiang, cách trung tâm Đà Lạt khoảng 20–25 km. '
        'Giá vé tham khảo 2026, xe jeep, nhà sàn, chèo bè, đường đi qua Suối Vàng – Đankia và lưu ý an toàn.')
LEDE = ('<strong>Làng Cù Lần</strong> là một thung lũng nhỏ nằm giữa rừng thông và rừng già dưới chân núi Langbiang, có suối chảy qua, có hồ nước và những ngôi nhà sàn gỗ. '
        'Từ trung tâm Đà Lạt đi khoảng 20–25 km, ngang qua Thung Lũng Vàng và hồ Đankia. Vé vào cổng khoảng 100.000 đồng (tham khảo 2026); '
        'nhiều người còn đi xe jeep băng suối, chèo bè hoặc ngủ lại một đêm trong nhà sàn.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Vì sao gọi là “Cù Lần”?'),('t3','Làng Cù Lần có gì?'),('t4','Đường đi'),
       ('t5','Lịch trình gợi ý'),('t6','Bảng giá tham khảo'),('t7','Mùa nào đẹp?'),('t8','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Đường ĐT722, phường Lang Biang – Đà Lạt (trước đây là thôn Suối Cạn, xã Lát, huyện Lạc Dương)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 20–25 km (40–50 phút đi xe; các nguồn ghi từ 20 đến 30 km)</td></tr>
<tr><td>Giờ mở cửa</td><td>Khoảng 7:30 – 17:00 hằng ngày</td></tr>
<tr><td>Vé vào cổng</td><td>Khoảng 100.000 đồng/người (bảng giá tham khảo 7/2026); trẻ dưới 1 m miễn vé</td></tr>
<tr><td>Nên dành</td><td>Nửa ngày; một đêm nếu muốn ngủ nhà sàn và đốt lửa trại</td></tr>
<tr><td>Hợp với</td><td>Nhóm bạn, gia đình thích rừng, đi jeep, cắm trại, team building</td></tr>
</tbody></table></div>
<p>Làng Cù Lần là <strong>khu du lịch có cổng, có dịch vụ</strong>, không phải một buôn làng tự nhiên. Điểm hay nhất ở đây vẫn là thiên nhiên: rừng thông, rừng già, con suối trong và hồ nước giữa thung lũng. Vì có nhà sàn, nhà hàng và các khu dịch vụ xây thêm, LaDo Travel xếp nơi này sau Thung Lũng Vàng, Bidoup và hồ Tuyền Lâm về độ hoang sơ, nhưng đây vẫn là một trong những chỗ gần rừng nhất mà gia đình có thể đi dễ dàng.</p>
<p>Giá vé và dịch vụ trong bài lấy từ các trang du lịch, chỉ để tham khảo. Các nguồn cũ ghi vé 60.000 đồng, nguồn mới hơn ghi 100.000 đồng, nên hãy xem bảng giá tại cổng.</p>
<h2 id="t2">Vì sao gọi là “Cù Lần”?</h2><p>Tên làng gắn với một chuyện tình của người K'Ho: có chàng trai một mình vào rừng, dựng cả một khu vườn, căn nhà làm nơi chung sống với người con gái mình thương. Dân làng thấy anh cặm cụi giữa rừng thì gọi đùa là “thằng Cù Lần”, và cái tên ở lại với vùng đất. Một cách giải thích khác cho rằng ngày xưa nơi đây hoang vắng, hay có con cù lần (cu li), loài thú nhỏ mắt to, hiền lành, tìm đến.</p><p>Khu du lịch chính thức đón khách từ khoảng giữa năm 2011.</p>
<h2 id="t3">Làng Cù Lần có gì?</h2>
<h3>Rừng và suối</h3><p>Làng nằm trong một thung lũng có rừng bao quanh. Các trang du lịch ghi khu rừng ở đây rộng khoảng 30 ha. Một con suối trong chảy qua làng, nước lạnh, len giữa các phiến đá. Đây là phần đáng đến nhất: đi bộ chậm dưới tán rừng, nghe suối chảy và ngắm hoa dại ven bờ.</p>
<h3>Đi xe jeep băng rừng, lội suối</h3><p>Trải nghiệm nổi tiếng nhất của làng là ngồi xe jeep chạy theo đường đất qua rừng, vượt dốc và băng qua suối. Giá tham khảo khoảng 150.000 đồng/người, đi đông có thể được bớt. Ai không thích xóc thì đi bộ cũng được, đường vào làng không quá xa nhưng có dốc.</p>
<h3>Hồ nước và chèo bè</h3><p>Giữa làng có một hồ nước màu xanh ngọc. Khách có thể chèo bè tre dạo quanh hồ, câu cá hoặc ngồi bên bờ ngắm rừng soi bóng nước.</p>
<h3>Nhà sàn, văn hóa K'Ho và Lạch</h3><p>Nhà ở trong làng làm theo kiểu nhà sàn gỗ. Khách có thể nghe cồng chiêng, thử rượu men rừng, ăn món nướng và chơi trò dân gian như bắn cung. Đoàn đông thường đặt thêm đốt lửa trại vào buổi tối. Muốn tìm hiểu kỹ hơn về cồng chiêng, xem <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">cồng chiêng Tây Nguyên ở Lâm Đồng</a>.</p>
<h3>Ngủ lại một đêm</h3><p>Làng có nhà sàn cho nhóm đông, bungalow và villa. Đêm ở đây lạnh và rất yên, sáng ra có sương trên mặt hồ. Cuối tuần và dịp lễ nên đặt trước.</p>
<h2 id="t4">Đường đi</h2><p>Từ trung tâm Đà Lạt, đi về phía bắc theo đường Xô Viết Nghệ Tĩnh, rẽ vào đường Ankroet rồi nối vào <strong>đường ĐT722</strong>. Đường đi ngang qua Thung Lũng Vàng, hồ Suối Vàng và hồ Đankia, hai bên là rừng thông, dọc đường có bảng chỉ dẫn vào làng. Tổng cộng khoảng 40–50 phút đi xe.</p><ul><li><strong>Xe máy:</strong> tiện để dừng ngắm hồ dọc đường. Đường đèo dốc, vắng, nên đổ đầy xăng trước khi đi và không về quá khuya.</li><li><strong>Ô tô, taxi:</strong> đi được tới cổng. Chiều về khó gọi xe công nghệ, nên hẹn tài xế chờ.</li><li><strong>Tour ghép:</strong> hợp nếu bạn không muốn tự lái đường đèo.</li></ul><p>Trên đường có thể ghé <a href="../thung-lung-vang-ho-suoi-vang/index.html">Thung Lũng Vàng và hồ Suối Vàng</a>. Chưa biết lên Đà Lạt bằng gì thì xem <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</p>
<h2 id="t5">Lịch trình gợi ý</h2><h3>Một ngày phía bắc Đà Lạt</h3><ul><li><strong>6:00</strong> – ngắm sương ở hồ Suối Vàng – Đankia.</li><li><strong>8:00 – 9:30</strong> – Thung Lũng Vàng.</li><li><strong>10:00 – 14:00</strong> – Làng Cù Lần: đi jeep, dạo suối, chèo bè, ăn trưa món nướng.</li><li><strong>15:00</strong> – về hướng <a href="../nui-langbiang-da-lat/index.html">núi Langbiang</a> nếu còn thời gian, hoặc về trung tâm.</li></ul><h3>Hai ngày một đêm cho nhóm bạn</h3><ul><li><strong>Ngày 1:</strong> chiều vào làng, nhận nhà sàn, dạo rừng; tối đốt lửa trại, nghe cồng chiêng.</li><li><strong>Ngày 2:</strong> sáng ngắm sương trên hồ, đi jeep; trưa về trung tâm hoặc ghé <a href="../mong-dao-nguyen-da-lat/index.html">Mộng Đào Nguyên</a> nếu đang mùa mai anh đào.</li></ul><p>Muốn ghép vào chuyến dài hơn, xem <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">lịch trình Đà Lạt 3 ngày 2 đêm</a>.</p>
<h2 id="t6">Bảng giá tham khảo</h2><div class="tblwrap"><table><thead><tr><th>Dịch vụ</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>Vé vào cổng</td><td>Khoảng 100.000 đồng/người; trẻ dưới 1 m miễn vé (bài cũ ghi 60.000 đồng)</td></tr>
<tr><td>Xe jeep</td><td>Khoảng 150.000 đồng/người</td></tr>
<tr><td>Nhà sàn</td><td>Khoảng 2.000.000 đồng/đêm, tối đa 10 người</td></tr>
<tr><td>Bungalow</td><td>Khoảng 1.500.000 đồng/đêm, 4 người</td></tr>
<tr><td>Villa</td><td>Khoảng 2.500.000 đồng/đêm, 8 người</td></tr>
<tr><td>Lửa trại</td><td>Khoảng 120.000 đồng/người (củi tính riêng)</td></tr>
<tr><td>Team building</td><td>Khoảng 120.000 đồng/người, chỉ nhận đoàn từ 30 khách</td></tr>
</tbody></table></div><p>Một người tự đi xe máy, mua vé và đi jeep thường tốn khoảng 300.000–400.000 đồng chưa gồm ăn uống. Giá có thể thay đổi theo mùa và dịp lễ, Tết.</p>
<h2 id="t7">Mùa nào đẹp?</h2><ul><li><strong>Mùa khô (khoảng tháng 11 – 4):</strong> đường đất khô, đi jeep và lội suối dễ chịu; đêm rất lạnh.</li><li><strong>Tháng 11:</strong> mùa cỏ hồng trên các đồi quanh Langbiang. Năm 2026, phường Lang Biang tổ chức Mùa hội cỏ hồng từ ngày 21/11. Xem <a href="../doi-co-hong-da-lat/index.html">đồi cỏ hồng Đà Lạt</a>.</li><li><strong>Cuối tháng 12 – Tết:</strong> trời đẹp, có thể ghép thêm mai anh đào ở Mộng Đào Nguyên. Cuối tuần đông, nên đặt chỗ sớm.</li><li><strong>Mùa mưa (khoảng tháng 5 – 10):</strong> rừng xanh, suối nhiều nước nhưng đường trơn, chiều hay mưa. Nên đi buổi sáng.</li></ul>
<h2 id="t8">Lưu ý an toàn</h2><ul><li>Trong khu có <strong>hồ, ao và hố sâu</strong>: luôn giữ trẻ nhỏ bên cạnh.</li><li>Mặc áo phao khi chèo bè; không tắm hồ, không lội suối lúc nước lên sau mưa.</li><li>Đi jeep thì ngồi chắc, bám tay vịn; người đau lưng, phụ nữ mang thai nên đi bộ.</li><li>Đường ĐT722 vắng và dốc: đổ đầy xăng, đi khi trời còn sáng, chạy chậm khi có sương.</li><li>Mang áo ấm dày nếu ngủ lại; không đốt lửa ngoài khu cho phép, mang rác về.</li></ul>
'''
FAQ = [
 ('Giá vé Làng Cù Lần bao nhiêu?','Bảng giá tham khảo năm 2026 ghi vé vào cổng khoảng 100.000 đồng một người, trẻ dưới 1 m miễn vé. Một số bài cũ ghi 60.000 đồng, nên hãy xem bảng giá tại cổng. Xe jeep tính riêng, khoảng 150.000 đồng một người.'),
 ('Làng Cù Lần cách trung tâm Đà Lạt bao xa?','Khoảng 20–25 km về phía bắc, theo đường ĐT722 qua Thung Lũng Vàng và hồ Đankia, đi xe khoảng 40–50 phút.'),
 ('Làng Cù Lần mở cửa mấy giờ?','Khoảng 7:30 đến 17:00 hằng ngày. Nếu muốn ở lại buổi tối để đốt lửa trại, bạn cần đặt phòng nhà sàn hoặc bungalow trong khu.'),
 ('Có nên ngủ lại Làng Cù Lần không?','Nên, nếu đi nhóm đông và thích yên tĩnh. Nhà sàn cho tối đa 10 người khoảng 2.000.000 đồng một đêm. Đêm trong rừng rất lạnh, cần mang áo ấm dày.'),
 ('Làng Cù Lần có hợp với trẻ nhỏ không?','Hợp, nhưng cần trông kỹ vì trong khu có hồ, ao và hố sâu. Đi jeep khá xóc, trẻ nhỏ nên ngồi trong lòng người lớn hoặc cả nhà đi bộ.'),
 ('Làng Cù Lần có phải là buôn làng thật của người K\'Ho không?','Không hẳn. Đây là khu du lịch sinh thái có cổng, xây theo phong cách nhà sàn và giới thiệu văn hóa K\'Ho, Lạch như cồng chiêng, rượu men rừng. Phần tự nhiên là rừng, suối và hồ trong thung lũng.'),
]
READ = [('thung-lung-vang-ho-suoi-vang','Thung Lũng Vàng và hồ Suối Vàng Đà Lạt'),('nui-langbiang-da-lat','Núi Langbiang Đà Lạt: giá vé, xe jeep, trekking'),
        ('mong-dao-nguyen-da-lat','Mộng Đào Nguyên – rừng mai anh đào trên triền Langbiang'),('doi-co-hong-da-lat','Đồi cỏ hồng Đà Lạt'),
        ('vuon-quoc-gia-bidoup-nui-ba','Vườn quốc gia Bidoup – Núi Bà'),('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),
        ('cong-chieng-tay-nguyen-lam-dong','Cồng chiêng Tây Nguyên ở Lâm Đồng'),('da-lat-co-gi-choi','Đà Lạt có gì chơi? 20 điểm đến')]
SRC = [('MIA.vn – Làng Cù Lần Đà Lạt, bảng giá dịch vụ (7/2026)','https://mia.vn/cam-nang-du-lich/lang-cu-lan-da-lat-khu-du-lich-sinh-thai-nam-yen-binh-duoi-dinh-langbiang-hung-vi-1373'),
       ('VinWonders – Làng Cù Lần Đà Lạt','https://vinwonders.com/vi/wonderpedia/news/lang-cu-lan-da-lat/'),
       ('Vinpearl – Làng Cù Lần Đà Lạt','https://vinpearl.com/vi/lang-cu-lan-da-lat'),
       ('MoMo – Khám phá Làng Cù Lần Đà Lạt','https://www.momo.vn/blog/lang-cu-lan-da-lat-c101dt828'),
       ('VOH – Ngôi làng nhỏ mang tên Làng Cù Lần','https://voh.com.vn/du-lich/tan-huong-thien-nhien-tuoi-dep-o-ngoi-lang-nho-mang-ten-lang-cu-lan-330803.html'),
       ('Mytour – Bí mật ẩn sau Làng Cù Lần (lưu ý an toàn)','https://mytour.vn/vi/blog/bai-viet/kham-pha-bi-mat-an-sau-lang-cu-lan.html'),
       ('Báo Văn Hóa – Khai mạc Mùa hội cỏ hồng Lang Biang 2026','https://baovanhoa.vn/khai-mac-mua-hoi-co-hong-lang-biang-nam-2026.html')]
ABOUT = {"@type":"TouristAttraction","name":"Khu du lịch Làng Cù Lần","address":"Đường ĐT722, phường Lang Biang – Đà Lạt, Lâm Đồng"}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Thung lũng rừng thông, suối và hồ dưới chân Langbiang, cách trung tâm khoảng 20–25 km: vé tham khảo 2026, xe jeep băng suối, chèo bè, nhà sàn ngủ đêm và đường đi qua hồ Đankia.',
  link_from=['thung-lung-vang-ho-suoi-vang','nui-langbiang-da-lat','mong-dao-nguyen-da-lat','ho-tuyen-lam-da-lat'],
  plan_old='4. [ ] Khu du lịch Làng Cù Lần (rừng nguyên sinh dưới chân Langbiang)',
  plan_new='4. [x] Khu du lịch Làng Cù Lần (rừng nguyên sinh dưới chân Langbiang) – /blog/lang-cu-lan-da-lat/ (đăng 12/12/2026)')
print('broken:', check_links())
