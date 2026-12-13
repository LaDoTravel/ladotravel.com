import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'doi-du-sinh-da-lat'; DATE = '2026-12-12'
H1 = 'Đồi Du Sinh Đà Lạt – điểm săn mây hoang sơ phía tây thành phố, đường đi và lưu ý'
TITLE = 'Đồi Du Sinh Đà Lạt: săn mây hoang sơ, đường đi, lưu ý an toàn | LaDo'
DESC = ('Đồi Du Sinh là đồi thông hoang sơ phía tây Đà Lạt (phường Cam Ly), cách trung tâm khoảng 6 km, không bán vé. Săn mây tháng 11–2, '
        'đường đi qua nghĩa trang Du Sinh, đường đất dốc, nên đi theo nhóm – kinh nghiệm và lưu ý an toàn.')
LEDE = ('<strong>Đồi Du Sinh</strong> là một ngọn đồi thông còn hoang sơ ở phía tây Đà Lạt, cách trung tâm khoảng 6 km, không bán vé và không có dịch vụ. '
        'Sáng sớm mùa khô, từ đỉnh đồi có thể thấy thành phố hiện ra sau lớp mây. Đổi lại, đường lên dốc, nhiều sỏi đá và phải đi qua nghĩa trang Du Sinh – '
        'nơi này hợp với người quen chạy xe đường đồi và đi theo nhóm. Các đánh giá về đường trên Google Maps phần lớn đã 2–3 năm, chưa thấy thông tin làm đường mới – nên hỏi người dân địa phương trước khi lên.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Đồi Du Sinh có gì?'),('t3','Đường đi'),('t4','Mùa và giờ săn mây'),('t5','So với đồi Đa Phú'),('t6','Lưu ý an toàn'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Vị trí</td><td>Sau nghĩa trang Du Sinh, phía tây trung tâm; Google Maps ghi thuộc phường Cam Ly – Đà Lạt (các bài cũ ghi phường 4 hoặc phường 5)</td></tr>
<tr><td>Cách trung tâm</td><td>Khoảng 6 km</td></tr>
<tr><td>Vé, giờ</td><td>Không bán vé, mở tự do</td></tr>
<tr><td>Đẹp nhất</td><td>Tháng 11 – 2, sáng sớm</td></tr>
<tr><td>Trên Google Maps</td><td>Ghi là “khu vực đi bộ”, khoảng 3,6 sao, mới có ít lượt đánh giá (xem 12/12/2026)</td></tr>
</tbody></table></div>
<p>Đồi Du Sinh ít người biết hơn đồi Đa Phú, gần như không có người quản lý hay hàng quán. LaDo Travel xếp nơi này <strong>5/5 về thiên nhiên nguyên bản</strong>, nhưng cũng khuyên thẳng: <strong>chỉ nên đi khi trời khô, đi theo nhóm và có người lái xe vững</strong>.</p>
<h2 id="t2">Đồi Du Sinh có gì?</h2><ul><li><strong>Biển mây trên thành phố:</strong> từ đỉnh đồi, cả Đà Lạt hiện ra sau lớp sương mỏng; những sáng mây dày, thung lũng phía dưới như phủ một tấm chăn trắng.</li><li><strong>Bình minh và hoàng hôn:</strong> đồi trống, tầm nhìn rộng, ngắm được cả lúc mặt trời mọc lẫn lặn.</li><li><strong>Rừng thông và lối mòn:</strong> quanh đồi có các lối đi bộ, chạy trail xuyên rừng thông – dân chạy bộ Đà Lạt có hẳn những vòng chạy quanh khu Du Sinh.</li><li><strong>Yên tĩnh:</strong> không tiểu cảnh, không nhạc, chỉ có gió và tiếng côn trùng.</li></ul>
<h2 id="t3">Đường đi</h2><p>Từ trung tâm Đà Lạt, đi theo đường <strong>Huyền Trân Công Chúa</strong> về phía tây, qua khu <strong>nghĩa trang Du Sinh</strong>, rồi đi tiếp khoảng 3 km đường dốc lên đồi.</p><ul><li><strong>Đường dốc cao, sỏi đá gập ghềnh</strong>, trơn trượt vào ngày mưa. Xe số hoặc tay ga khỏe, phanh tốt; người mới lái nên dừng ở chỗ bằng rồi đi bộ.</li><li>Đoạn đi qua nghĩa trang vắng, không đèn – đi lúc tờ mờ sáng nên đi cùng người khác.</li><li>Lưu sẵn vị trí “Đồi Du Sinh” trên Google Maps và bản đồ ngoại tuyến; có nhiều nhánh đường đất.</li></ul>
<h2 id="t4">Mùa và giờ săn mây</h2><ul><li><strong>Tháng 11 – 2:</strong> mùa khô, sương giăng các triền đồi, mây dày nhất.</li><li><strong>Giờ:</strong> có mặt khoảng 5:00 – 5:30, mây đẹp trước 6:30 – 7:00.</li><li>Tháng 3 – 4 vẫn có thể có mây những sáng lặng gió; mùa mưa (tháng 5 – 10) không nên đi vì đường rất trơn.</li></ul><p>Xem thêm các điểm khác trong bài <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</p>
<h2 id="t5">So với đồi Đa Phú</h2><div class="tblwrap"><table><thead><tr><th></th><th>Đồi Du Sinh</th><th>Đồi Đa Phú</th></tr></thead><tbody>
<tr><td>Hướng</td><td>Phía tây, khoảng 6 km</td><td>Phía tây bắc, khoảng 10–12 km</td></tr>
<tr><td>Đường</td><td>Dốc, sỏi đá, qua nghĩa trang</td><td>Dốc, đất đá, qua chùa Dục A Phú</td></tr>
<tr><td>Độ đông</td><td>Vắng, ít người biết</td><td>Đông hơn, nhiều nhóm cắm trại</td></tr>
<tr><td>Dịch vụ</td><td>Gần như không có</td><td>Có vài khu cắm trại của người dân</td></tr>
</tbody></table></div><p>Lần đầu săn mây ở Đà Lạt, <a href="../doi-da-phu-da-lat/index.html">đồi Đa Phú</a> dễ hơn vì đông người. Đồi Du Sinh hợp khi bạn muốn chỗ vắng và đã quen đường.</p>
<h2 id="t6">Lưu ý an toàn</h2><ul><li><strong>Đi theo nhóm</strong>, không đi một mình lúc trời tối; báo cho người thân biết bạn đi đâu.</li><li>Nhiều bài viết khuyên <strong>không cắm trại qua đêm</strong> vì khu vực rất vắng – nên ở homestay rồi lên đồi lúc sáng sớm.</li><li>Mang áo ấm, đèn pin, giày đế bám, nước; trên đồi không có hàng quán.</li><li>Đi qua nghĩa trang thì giữ trật tự, tôn trọng.</li><li>Không đốt lửa vào mùa khô; mang hết rác xuống.</li></ul>
'''
FAQ = [
 ('Đồi Du Sinh ở đâu?','Ở phía tây trung tâm Đà Lạt, sau nghĩa trang Du Sinh. Google Maps ghi thuộc phường Cam Ly – Đà Lạt. Đi theo đường Huyền Trân Công Chúa, qua nghĩa trang rồi lên dốc khoảng 3 km.'),
 ('Đồi Du Sinh có mất vé không?','Không. Đồi không bán vé và không có người quản lý hay dịch vụ.'),
 ('Tháng mấy săn mây ở đồi Du Sinh đẹp?','Đẹp nhất từ tháng 11 đến tháng 2, mùa khô, sương và mây dày. Nên có mặt khoảng 5:00–5:30.'),
 ('Đường lên đồi Du Sinh có nguy hiểm không?','Đường dốc cao, sỏi đá, trơn khi mưa và phải qua khu nghĩa trang vắng. Nên đi khi trời khô, đi theo nhóm và chạy chậm; người mới lái xe máy nên đi bộ đoạn dốc cuối.'),
 ('Có nên cắm trại qua đêm ở đồi Du Sinh?','Không khuyến khích, vì khu vực rất vắng và không có người quản lý. Nếu muốn cắm trại săn mây, đồi Đa Phú có nhiều nhóm và vài khu cắm trại hơn.'),
]
READ = [('doi-da-phu-da-lat','Đồi Đa Phú Đà Lạt – săn mây miễn phí'),('san-may-da-lat','Săn mây Đà Lạt: đi đâu, mấy giờ, mặc gì?'),('deo-ta-nung-da-lat','Đèo Tà Nung Đà Lạt'),
        ('ho-tuyen-lam-da-lat','Hồ Tuyền Lâm Đà Lạt'),('da-lat-thang-12','Đà Lạt tháng 12')]
SRC = [('Vietnam Airlines – Săn mây Đà Lạt (đồi Du Sinh, đường đi)','https://www.vietnamairlines.com/go/vi/plan-book/travel/travel-guide/san-may-da-lat'),
       ('MIA.vn – Đồi Du Sinh Đà Lạt','https://mia.vn/cam-nang-du-lich/doi-du-sinh-da-lat-18978'),
       ('VTC News – Đi đâu để săn mây ở Đà Lạt','https://vtcnews.vn/di-du-lich-dau-de-san-may-o-da-lat-ar767170.html'),
       ('Mytour – 12 địa điểm săn mây Đà Lạt (lưu ý không cắm trại qua đêm ở Du Sinh)','https://mytour.vn/vi/blog/bai-viet/chinh-phuc-dinh-cao-voi-12-dia-diem-san-may-da-lat-noi-tieng-nam-2023.html'),
       ('Dalat Travel Map – Du Sinh loop (lối chạy trail)','https://dalat.travelmap.net/du-sinh-back-loop'),
       ('Google Maps – Đồi Du Sinh (xem 12/12/2026)','https://www.google.com/maps/search/%C4%90%E1%BB%93i+Du+Sinh+%C4%90%C3%A0+L%E1%BA%A1t')]
ABOUT = {"@type":"TouristAttraction","name":"Đồi Du Sinh","address":"Phường Cam Ly – Đà Lạt, Lâm Đồng","isAccessibleForFree":True}
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, ABOUT)
publish(SLUG, DATE, H1,
  'Đồi thông hoang sơ phía tây thành phố, cách trung tâm khoảng 6 km, không bán vé: săn mây tháng 11–2, đường dốc qua nghĩa trang Du Sinh, so sánh với đồi Đa Phú và lưu ý đi theo nhóm.',
  link_from=['doi-da-phu-da-lat','san-may-da-lat'])
print('broken:', check_links())
