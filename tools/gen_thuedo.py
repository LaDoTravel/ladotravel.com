import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
from danhba_dalat import table, THUE_DO, MAY_ANH
SLUG = 'thue-do-chup-anh-da-lat'; DATE = '2026-12-12'
H1 = 'Thuê đồ chụp ảnh Đà Lạt – váy, áo dài, Việt phục, phụ kiện check-in: giá, cách thuê và danh sách tiệm'
TITLE = 'Thuê đồ chụp ảnh Đà Lạt: váy, áo dài, phụ kiện, giá, tiệm | LaDo'
DESC = ('Thuê váy, đầm maxi, áo dài, Việt phục, đồ cổ trang và phụ kiện chụp ảnh check-in ở Đà Lạt: giá tham khảo từ khoảng 50.000–120.000 đ/ngày, '
        'cách thuê, đặt cọc, gợi ý đồ theo điểm chụp và danh sách 14 tiệm kèm địa chỉ, số điện thoại.')
LEDE = ('Không muốn xách cả vali váy áo lên Đà Lạt? Thành phố có rất nhiều <strong>tiệm cho thuê đồ chụp ảnh</strong>: đầm maxi, váy tiểu thư, set boho, '
        'áo dài, Việt phục, đồ cổ trang, kèm mũ, giỏ, khăn, trang sức. Đồ du lịch thường chỉ khoảng <strong>50.000–120.000 đồng/ngày</strong>. '
        'Bài này giúp bạn chọn đồ hợp từng điểm chụp, nắm cách thuê, và có sẵn danh sách tiệm để liên hệ trực tiếp.')
TOC = [('t1','Tóm tắt nhanh'),('t2','Thuê được những gì?'),('t3','Giá thuê tham khảo'),('t4','Cách thuê và đặt cọc'),
       ('t5','Gợi ý đồ theo điểm chụp'),('t6','Mẹo để có ảnh đẹp'),('t7','Danh sách tiệm thuê đồ'),('t8','Thuê máy ảnh'),('hoi-dap','Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2><p class="tip">🧭 Thuộc cụm <a href="../thue-xe-da-lat/index.html">Thuê xe Đà Lạt – so sánh mọi loại xe</a>. 📸 Muốn thuê thợ chụp: <a href="../chup-anh-ngoai-canh-da-lat/index.html">chụp ảnh ngoại cảnh Đà Lạt – giá gói, studio</a>. ⛺ Đi cắm trại: <a href="../thue-leu-cam-trai-da-lat/index.html">thuê lều cắm trại Đà Lạt – giá, nơi được phép cắm</a>. 💍 Chụp ảnh cưới: <a href="../chup-anh-cuoi-da-lat/index.html">chụp ảnh cưới Đà Lạt – giá trọn gói, studio</a>. 📞 Cần liên hệ ngay? Xem <a href="#t7">danh sách 14 tiệm thuê đồ</a> và <a href="#t8">chỗ thuê máy ảnh</a> kèm số điện thoại, Zalo.</p>
<div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin (tham khảo)</th></tr></thead><tbody>
<tr><td>Đồ du lịch, váy maxi, váy thời trang</td><td>Khoảng 50.000–120.000 đồng/ngày, có tiệm kèm 1 phụ kiện</td></tr>
<tr><td>Đồ cổ trang, Việt phục</td><td>Khoảng 100.000–200.000 đồng/bộ ở các quán, studio chụp theo chủ đề</td></tr>
<tr><td>Váy dự tiệc cao cấp</td><td>Cao hơn, có nơi khoảng 200.000–500.000 đồng</td></tr>
<tr><td>Phụ kiện thêm</td><td>Khoảng 10.000–30.000 đồng/món (mũ, giỏ, khăn, trang sức…)</td></tr>
<tr><td>Gói thuê đồ + chụp ảnh + trang điểm</td><td>Có studio từ khoảng 850.000 đồng/gói</td></tr>
<tr><td>Khu tiệm tập trung</td><td>Quanh đường Yersin, Hai Bà Trưng, Nguyễn Văn Trỗi, gần trung tâm</td></tr>
</tbody></table></div>
<p class="note">Giá tổng hợp từ các cẩm nang và trang giới thiệu tiệm, chỉ để tham khảo; mỗi tiệm, mỗi mẫu đồ một giá. Hỏi giá, tiền cọc và giờ trả trước khi thuê.</p>

<h2 id="t2">Thuê được những gì?</h2>
<ul><li><strong>Váy, đầm du lịch:</strong> maxi dài, váy hoa nhí, váy tiểu thư, set boho, đồ vintage, đồ đôi (couple).</li>
<li><strong>Áo dài, Việt phục:</strong> áo dài truyền thống, áo dài cách tân, Việt phục (nhật bình, áo tấc…) – hợp chụp ở biệt thự cổ, Dinh Bảo Đại, dịp Tết.</li>
<li><strong>Đồ cổ trang, sườn xám:</strong> nhiều quán, phim trường theo chủ đề có sẵn đồ cho thuê ngay tại chỗ.</li>
<li><strong>Đồ Mông Cổ, đồ nông trại:</strong> hợp đồi cỏ, đồng hoa, vườn dâu; một số tiệm cho thuê kèm đủ phụ kiện.</li>
<li><strong>Đồ dự tiệc, váy dạ hội:</strong> cho tiệc cưới, kỷ niệm, chụp ảnh sang.</li>
<li><strong>Phụ kiện:</strong> mũ cói, mũ nồi, giỏ mây, khăn boho, kẹp tóc, khuyên tai, vòng cổ, giày; có tiệm cho mượn quạt giấy, ô, vali cũ khi thuê đồ cổ trang.</li></ul>

<h2 id="t3">Giá thuê tham khảo</h2>
<div class="tblwrap"><table><thead><tr><th>Loại đồ</th><th>Giá tham khảo</th><th>Ghi chú</th></tr></thead><tbody>
<tr><td>Váy maxi, đồ du lịch</td><td>Khoảng 50.000–120.000 đ/ngày</td><td>Một số tiệm kèm 1 phụ kiện</td></tr>
<tr><td>Đồ Mông Cổ, đồ chủ đề</td><td>Nhỉnh hơn đồ du lịch</td><td>Thường kèm đủ phụ kiện</td></tr>
<tr><td>Đồ cổ trang (tại quán chủ đề)</td><td>Khoảng 100.000–200.000 đ/bộ</td><td>Có nơi có thêm dịch vụ làm tóc, trang điểm</td></tr>
<tr><td>Váy tiệc cao cấp</td><td>Khoảng 200.000–500.000 đ</td><td>Tùy mẫu và độ mới</td></tr>
<tr><td>Phụ kiện lẻ</td><td>Khoảng 10.000–30.000 đ/món</td><td>Nhiều tiệm tặng kèm khi thuê đồ</td></tr>
</tbody></table></div>
<p>Dịp lễ, Tết và mùa mai anh đào (khoảng cuối tháng 12 – tháng 2) nhiều mẫu đẹp hết sớm – nên nhắn tiệm giữ đồ trước vài ngày, nhất là đồ Tết và áo dài.</p>

<h2 id="t4">Cách thuê và đặt cọc</h2>
<ol><li><strong>Xem mẫu trước:</strong> phần lớn tiệm đăng mẫu lên Facebook, Instagram, TikTok hoặc gửi ảnh qua Zalo; chọn trước 2–3 mẫu kèm size.</li>
<li><strong>Đến tiệm thử đồ:</strong> nhiều tiệm khuyến khích khách đến thử trực tiếp để vừa người nhất; một số tiệm giao, nhận đồ tận nơi trong trung tâm.</li>
<li><strong>Đặt cọc:</strong> thường bằng tiền mặt hoặc giấy tờ tùy thân – hỏi rõ số tiền cọc và giữ biên nhận.</li>
<li><strong>Hỏi giờ trả:</strong> thuê theo ngày hay theo buổi, trả muộn có tính thêm không.</li>
<li><strong>Kiểm tra đồ</strong> trước khi mang đi: vết rách, vết bẩn, khóa kéo – chụp ảnh lại.</li>
<li><strong>Giữ đồ cẩn thận:</strong> đồ rách hoặc bẩn không giặt được có thể mất cọc hoặc phải đền; không tự giặt, tiệm sẽ giặt ủi sau khi nhận lại.</li></ol>

<h2 id="t5">Gợi ý đồ theo điểm chụp</h2>
<div class="tblwrap"><table><thead><tr><th>Điểm chụp</th><th>Đồ hợp</th></tr></thead><tbody>
<tr><td><a href="../doi-che-cau-dat/index.html">Đồi chè Cầu Đất</a>, <a href="../doi-co-hong-da-lat/index.html">đồi cỏ hồng</a></td><td>Váy maxi trắng, váy hoa nhí, mũ cói, khăn bay</td></tr>
<tr><td><a href="../ga-da-lat/index.html">Ga Đà Lạt</a>, biệt thự Pháp, trường Cao đẳng Sư phạm</td><td>Đồ vintage, áo dài, váy dạ, mũ nồi</td></tr>
<tr><td><a href="../dinh-bao-dai-da-lat/index.html">Dinh Bảo Đại</a></td><td>Áo dài, Việt phục; ở một số dinh có cho thuê trang phục hoàng gia ngay tại chỗ</td></tr>
<tr><td><a href="../ho-tuyen-lam-da-lat/index.html">Hồ Tuyền Lâm</a>, rừng thông</td><td>Váy maxi màu đất, đồ boho, áo len mỏng</td></tr>
<tr><td>Mùa <a href="../mai-anh-dao-da-lat/index.html">mai anh đào</a>, Tết</td><td>Áo dài đỏ, trắng, Việt phục, váy pastel</td></tr>
<tr><td><a href="../san-may-da-lat/index.html">Đồi săn mây</a> lúc bình minh</td><td>Váy dài màu sáng nhưng <strong>mặc áo ấm bên ngoài</strong> – sáng sớm chỉ khoảng 10–15°C</td></tr>
</tbody></table></div>

<h2 id="t6">Mẹo để có ảnh đẹp</h2>
<ul><li><strong>Giờ vàng:</strong> khoảng 7:00–9:00 sáng hoặc 15:00–16:30 chiều, nắng xiên, ảnh mềm và ấm.</li>
<li><strong>Đi giày dễ leo dốc</strong> (giày thể thao, sandal quai hậu), mang giày đẹp theo để thay khi chụp – nhiều đồi, đường đất trơn.</li>
<li><strong>Giữ ấm:</strong> Đà Lạt sáng, tối lạnh; chọn đồ có thể khoác áo len, áo dạ bên ngoài mà vẫn đẹp.</li>
<li><strong>Mùa mưa</strong> (khoảng tháng 5–10): tránh váy quá dài, màu quá sáng dễ dính bùn; chụp buổi sáng trước mưa chiều.</li>
<li><strong>Tôn trọng nơi chụp:</strong> không giẫm lên luống hoa, đồi chè; hỏi trước khi chụp trong vườn, nhà dân; nhiều nơi thu phí chụp ảnh.</li></ul>

<h2 id="t7">Danh sách tiệm thuê đồ chụp ảnh ở Đà Lạt</h2>
<p>Các tiệm dưới đây có nhiều đánh giá tốt trên Google Maps, phần lớn ở gần trung tâm. Gọi hoặc nhắn Zalo để xem mẫu, hỏi giá và giữ đồ trước.</p>
''' + table(THUE_DO, addr_label='Địa chỉ', note=False) + '''
<h2 id="t8">Thuê máy ảnh để tự chụp</h2>
<p>Muốn ảnh đẹp hơn điện thoại mà không thuê thợ, có thể thuê máy ảnh theo ngày ở các tiệm dưới đây (hỏi giá, tiền cọc và hướng dẫn sử dụng):</p>
''' + table(MAY_ANH, addr_label='Địa chỉ') + '''
'''
FAQ = [
 ('Thuê đồ chụp ảnh ở Đà Lạt giá bao nhiêu?','Đồ du lịch, váy maxi thường khoảng 50.000–120.000 đồng/ngày, có tiệm kèm một phụ kiện; đồ cổ trang ở quán chủ đề khoảng 100.000–200.000 đồng/bộ; váy tiệc cao cấp có nơi 200.000–500.000 đồng. Giá tùy tiệm và mẫu.'),
 ('Thuê đồ ở Đà Lạt có phải đặt cọc không?','Thường có, bằng tiền mặt hoặc giấy tờ tùy thân. Đồ bị rách hoặc bẩn không giặt được có thể mất cọc hoặc phải đền – hỏi rõ trước khi thuê.'),
 ('Tiệm thuê đồ chụp ảnh ở Đà Lạt tập trung ở đâu?','Nhiều tiệm ở quanh đường Yersin, Hai Bà Trưng, Nguyễn Văn Trỗi và các con đường gần trung tâm. Bài viết có danh sách 14 tiệm kèm địa chỉ, số điện thoại.'),
 ('Đi Đà Lạt chụp ảnh nên thuê đồ gì?','Đồi chè, đồi cỏ hợp váy maxi, váy hoa nhí và mũ cói; ga Đà Lạt, biệt thự cổ hợp đồ vintage, áo dài; mùa mai anh đào, Tết hợp áo dài, Việt phục. Đi săn mây sáng sớm nhớ mặc áo ấm bên ngoài.'),
 ('Có thuê được máy ảnh ở Đà Lạt không?','Có. Một số tiệm cho thuê máy ảnh theo ngày ở gần trung tâm; bài viết có danh sách kèm số điện thoại. Hỏi giá, tiền cọc và nhờ hướng dẫn sử dụng trước khi đi.'),
]
READ = [('dich-vu-da-lat','Dịch vụ du lịch Đà Lạt: thuê xe, thuê đồ, tour'),('thue-xe-da-lat','Thuê xe Đà Lạt: so sánh mọi loại xe, giá, nơi thuê'),('thue-xe-may-da-lat','Thuê xe máy Đà Lạt'),('doi-che-cau-dat','Đồi chè Cầu Đất'),('mai-anh-dao-da-lat','Mai anh đào Đà Lạt'),
        ('ga-da-lat','Ga Đà Lạt'),('dinh-bao-dai-da-lat','Dinh Bảo Đại Đà Lạt'),('san-may-da-lat','Săn mây Đà Lạt')]
SRC = [('Google Maps – Tiệm thuê đồ chụp ảnh khu vực Đà Lạt (xem 12/12/2026)','https://www.google.com/maps/search/thu%C3%AA+v%C3%A1y+ch%E1%BB%A5p+%E1%BA%A3nh/@11.9404,108.4383,14z'),
       ('Toplist – Cửa hàng cho thuê đầm, váy, phụ kiện du lịch tại Lâm Đồng','https://toplist.vn/top-list/cua-hang-cho-thue-dam-vay-phu-kien-du-lich-gia-re-tai-lam-dong-58689.htm'),
       ('MIA.vn – Lạc Hư Cổ Trấn: thuê đồ cổ trang 100.000–200.000 đ/bộ','https://mia.vn/cam-nang-du-lich/lac-hu-co-tran-da-lat-21681'),
       ('MIA.vn – Hongkong Cổ Trấn 1994: thuê sườn xám, mượn phụ kiện','https://mia.vn/cam-nang-du-lich/hongkong-co-tran-da-lat-21692'),
       ('Vietnam Airlines – Check-in Đà Lạt (giờ đẹp, thuê trang phục hoàng gia)','https://www.vietnamairlines.com/go/vi/plan-book/travel/travel-guide/check-in-da-lat')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Thuê váy maxi, áo dài, Việt phục, đồ cổ trang và phụ kiện check-in: giá tham khảo, cách thuê, đồ hợp từng điểm chụp và danh sách 14 tiệm kèm số điện thoại.',
            link_from=['doi-che-cau-dat','mai-anh-dao-da-lat','thue-xe-may-da-lat'])
print('broken:', check_links())
