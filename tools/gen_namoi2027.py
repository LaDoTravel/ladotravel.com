"""Cẩm nang đón năm mới 2027 ở Đà Lạt (dạng hướng dẫn, không phải tin tức)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'don-nam-moi-2027-da-lat'; DATE = '2026-12-13'
H1 = 'Đón năm mới 2027 ở Đà Lạt: countdown ở đâu, mấy giờ, mặc gì, lịch trình 31/12 – 3/1'
TITLE = 'Đón năm mới 2027 ở Đà Lạt: countdown ở đâu, mặc gì, lịch trình'
DESC = ('Đón năm mới 2027 ở Đà Lạt: chương trình nghệ thuật Chào năm mới 2027 kết hợp bế mạc Festival Hoa diễn ra tối 31/12/2026 tại Quảng trường Lâm Viên; '
        'không gian hoa mở đến 3/1/2027. Đêm giao thừa trời khoảng 12–15°C – mặc gì, đi lại, đặt phòng và lịch trình kỳ nghỉ 1–3/1.')
LEDE = ('Năm nay, đêm giao thừa Dương lịch ở Đà Lạt trùng với đêm bế mạc <strong>Festival Hoa Đà Lạt lần thứ XI</strong>: chương trình nghệ thuật '
        '<strong>Chào năm mới 2027</strong> diễn ra tối <strong>31/12/2026 tại Quảng trường Lâm Viên</strong>, bên hồ Xuân Hương. Các không gian hoa của Festival '
        'còn mở đến <strong>3/1/2027</strong>, nên kỳ nghỉ Tết Dương lịch (thứ Sáu 1/1 nối liền cuối tuần) là dịp vừa đón năm mới vừa xem hoa.')
TOC = [('t1', 'Tóm tắt nhanh'), ('t2', 'Đêm 31/12 xem ở đâu?'), ('t3', 'Thời tiết và mặc gì'), ('t4', 'Đi lại, gửi xe, đặt phòng'),
       ('t5', 'Lịch trình 31/12 – 3/1'), ('t6', 'Mẹo đón giao thừa đông người'), ('hoi-dap', 'Hỏi đáp')]
BODY = '''
<h2 id="t1">Tóm tắt nhanh</h2>
<div class="tblwrap"><table><thead><tr><th>Mục</th><th>Thông tin</th></tr></thead><tbody>
<tr><td>Đêm giao thừa</td><td>Tối thứ Năm 31/12/2026: chương trình nghệ thuật Chào năm mới 2027 kết hợp bế mạc Festival Hoa</td></tr>
<tr><td>Địa điểm chính</td><td>Quảng trường Lâm Viên, phường Xuân Hương – Đà Lạt (bờ hồ Xuân Hương)</td></tr>
<tr><td>Không gian hoa</td><td>Mở từ 17/12/2026 đến 3/1/2027: Vườn hoa Đà Lạt, Trường Cao đẳng Đà Lạt, quanh hồ Xuân Hương, các phố trung tâm</td></tr>
<tr><td>Kỳ nghỉ</td><td>Tết Dương lịch thứ Sáu 1/1/2027, nối với thứ Bảy, Chủ nhật 2–3/1</td></tr>
<tr><td>Nhiệt độ đêm</td><td>Các năm trước khoảng 12–15°C lúc khuya – cần áo khoác dày</td></tr>
<tr><td>Pháo hoa</td><td>Chưa có thông báo chính thức cho đêm 31/12/2026 – LaDo sẽ cập nhật khi có</td></tr>
</tbody></table></div>

<h2 id="t2">Đêm 31/12 xem ở đâu?</h2>
<p><strong>Quảng trường Lâm Viên</strong> là nơi đông vui nhất: tỉnh Lâm Đồng tổ chức chương trình nghệ thuật Chào năm mới 2027 kết hợp bế mạc Festival Hoa Đà Lạt lần thứ XI vào tối 31/12, ở đúng nơi đã khai mạc lễ hội ngày 20/12. Đêm giao thừa năm trước (31/12/2025), hơn 20.000 người dân và du khách đã đổ về quảng trường dù khuya chỉ còn khoảng 12°C.</p>
<ul>
<li><strong>Muốn đứng gần sân khấu:</strong> có mặt từ chiều tối, ăn tối sớm quanh chợ Đà Lạt rồi đi bộ sang.</li>
<li><strong>Muốn thoáng hơn:</strong> đi dạo quanh ''' + '<a href="../ho-xuan-huong-da-lat/index.html">hồ Xuân Hương</a>' + ''' – các cụm hoa, tiểu cảnh của Festival trang trí dọc bờ hồ và các tuyến phố trung tâm.</li>
<li><strong>Muốn ăn uống, mua sắm:</strong> ''' + '<a href="../cho-dem-da-lat/index.html">chợ đêm Đà Lạt</a>' + ''' ngay cạnh, đông nhất khoảng 18h – 22h.</li>
</ul>

<h2 id="t3">Thời tiết và mặc gì</h2>
<p>Cuối tháng 12 là mùa khô ở Đà Lạt, ít mưa, nhưng đêm rất lạnh: các đêm giao thừa gần đây ghi nhận khoảng 15°C (31/12/2024) và 12°C lúc khuya (31/12/2025). Đứng ngoài trời vài tiếng nên mặc:</p>
<ul><li>Áo khoác dày hoặc áo phao, bên trong áo len;</li><li>Khăn quàng, mũ len, găng tay;</li><li>Giày kín, tất dày – tránh dép, váy mỏng.</li></ul>
<p>Xem thêm: ''' + '<a href="../da-lat-thang-12/index.html">Đà Lạt tháng 12</a>' + ''' và ''' + '<a href="../da-lat-thang-1/index.html">thời tiết Đà Lạt tháng 1/2027</a>' + ''', hoặc dự báo từng giờ ở trang <a href="../../thoi-tiet-da-lat/">thời tiết Đà Lạt hôm nay</a>.</p>

<h2 id="t4">Đi lại, gửi xe, đặt phòng</h2>
<ul>
<li><strong>Ở gần trung tâm</strong> (quanh hồ Xuân Hương, chợ Đà Lạt) để đi bộ ra quảng trường, khỏi lo gửi xe và kẹt đường lúc về. Xem ''' + '<a href="../o-dau-khi-di-da-lat/index.html">ở đâu khi đi Đà Lạt</a>' + '''.</li>
<li><strong>Đặt phòng, vé xe, vé máy bay sớm:</strong> kỳ nghỉ 1–3/1 trùng mùa Festival nên rất đông; hỏi rõ giá phụ thu dịp lễ.</li>
<li><strong>Thuê xe:</strong> nếu đi Langbiang, Cầu Đất trong kỳ nghỉ, đặt xe trước – xem ''' + '<a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>' + '''. Đêm giao thừa nên đi bộ hoặc taxi, xe công nghệ.</li>
<li><strong>Đường lên Đà Lạt:</strong> xem cách đi trong bài ''' + '<a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>' + '''.</li>
</ul>

<h2 id="t5">Lịch trình 31/12 – 3/1</h2>
<ol>
<li><strong>31/12 (thứ Năm):</strong> chiều dạo không gian hoa ở ''' + '<a href="../vuon-hoa-thanh-pho-da-lat/index.html">Vườn hoa thành phố</a>' + ''' (mở 6:30 – 18:00); tối ăn ở chợ đêm, rồi ra Quảng trường Lâm Viên đón giao thừa.</li>
<li><strong>1/1 (thứ Sáu):</strong> ngủ bù buổi sáng; chiều đi tuyến hướng nam (''' + '<a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cáp treo – Trúc Lâm</a>' + ''', hồ Tuyền Lâm).</li>
<li><strong>2/1 (thứ Bảy):</strong> dậy sớm ''' + '<a href="../san-may-da-lat/index.html">săn mây</a>' + ''' – cuối tháng 12, đầu tháng 1 là mùa khô; sau đó đi ''' + '<a href="../nui-langbiang-da-lat/index.html">Langbiang</a>' + ''' hoặc ''' + '<a href="../doi-che-cau-dat/index.html">đồi chè Cầu Đất</a>' + '''.</li>
<li><strong>3/1 (Chủ nhật):</strong> ngày cuối của các không gian hoa – xem lại hoa, mua ''' + '<a href="../dac-san-da-lat-lam-qua/index.html">đặc sản làm quà</a>' + ''' rồi về.</li>
</ol>
<p>Chọn thêm tuyến theo thời gian bạn có trong bài ''' + '<a href="../lich-trinh-da-lat/index.html">lịch trình Đà Lạt nửa ngày, 1 ngày, 2–3 ngày</a>' + '''.</p>

<h2 id="t6">Mẹo đón giao thừa đông người</h2>
<ol>
<li><strong>Hẹn trước một điểm gặp</strong> với người đi cùng – chỗ đông người, điện thoại có thể khó gọi.</li>
<li><strong>Giữ đồ cẩn thận:</strong> đeo túi phía trước, không để ví ở túi quần sau.</li>
<li><strong>Trẻ nhỏ, người lớn tuổi:</strong> đứng ở rìa đám đông, mặc thật ấm, mang nước ấm.</li>
<li><strong>Về khách sạn chậm lại 20–30 phút</strong> sau giao thừa để tránh dòng người ra cùng lúc.</li>
</ol>
<p class="note">Lịch chương trình theo thông tin của UBND và Sở Văn hóa, Thể thao và Du lịch tỉnh Lâm Đồng đăng trên báo Lâm Đồng (11–12/2026); giờ cụ thể và việc có bắn pháo hoa hay không có thể thay đổi – nên xem lại gần ngày.</p>
'''
FAQ = [
    ('Đón năm mới 2027 ở Đà Lạt ở đâu?', 'Ở Quảng trường Lâm Viên (phường Xuân Hương – Đà Lạt): tối 31/12/2026 có chương trình nghệ thuật Chào năm mới 2027 kết hợp bế mạc Festival Hoa Đà Lạt lần thứ XI. Quanh hồ Xuân Hương và các phố trung tâm cũng trang trí hoa đến 3/1/2027.'),
    ('Đêm giao thừa ở Đà Lạt có lạnh không?', 'Có. Các đêm giao thừa gần đây khoảng 12–15°C lúc khuya. Nên mặc áo khoác dày, áo len, khăn, mũ len, găng tay và giày kín.'),
    ('Đà Lạt có bắn pháo hoa đêm 31/12/2026 không?', 'Đến ngày 13/12/2026 chưa có thông báo chính thức về pháo hoa đêm giao thừa Dương lịch ở Đà Lạt. LaDo Travel sẽ cập nhật khi có thông tin.'),
    ('Tết Dương lịch 2027 được nghỉ mấy ngày?', 'Tết Dương lịch nghỉ 1 ngày, năm 2027 rơi vào thứ Sáu 1/1, nối với thứ Bảy, Chủ nhật 2–3/1 thành kỳ nghỉ 3 ngày với người làm việc từ thứ Hai đến thứ Sáu.'),
]
READ = [('festival-hoa-da-lat-2026', 'Festival Hoa Đà Lạt 2026 ngày nào? Khai mạc 20/12'), ('lich-trinh-da-lat', 'Lịch trình Đà Lạt theo thời gian'),
        ('da-lat-thang-12', 'Đà Lạt tháng 12: có lạnh không, mặc gì'), ('da-lat-thang-1', 'Thời tiết Đà Lạt tháng 1/2027'),
        ('noel-da-lat', 'Noel ở Đà Lạt 2026'), ('da-lat-tet-2027', 'Đà Lạt Tết 2027'), ('o-dau-khi-di-da-lat', 'Ở đâu khi đi Đà Lạt?')]
SRC = [('Báo Lâm Đồng – Thống nhất khai mạc Festival Hoa Đà Lạt lần thứ XI ngày 20/12/2026 (23/11/2026)', 'https://baolamdong.vn/lam-dong-thong-nhat-khai-mac-festival-hoa-da-lat-lan-thu-xi-ngay-20-12-2026-475414.html'),
       ('Báo Lâm Đồng – Các chương trình Festival Hoa 2026, chào năm mới 2027 ngày 31/12 (26/11/2026)', 'https://baolamdong.vn/print/476046.html'),
       ('Đại biểu Nhân dân – Họp báo Festival Hoa Đà Lạt lần thứ XI (4/12/2026)', 'https://daibieunhandan.vn/festival-hoa-da-lat-lan-thu-xi-lan-toa-sac-hoa-va-am-nhac-10446236.html'),
       ('Báo Lâm Đồng – Đêm chào năm mới 2026 tại Quảng trường Lâm Viên (31/12/2025)', 'https://baolamdong.vn/print/415154.html'),
       ('Báo Lâm Đồng – Bế mạc Festival Hoa lần thứ X, chào năm mới 2025 (31/12/2024)', 'https://baolamdong.vn/be-mac-festival-hoa-da-lat-lan-thu-x-khat-vong-phat-trien-doi-moi-va-vuon-len-cua-lam-dong-257399.html')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Đêm 31/12/2026 Chào năm mới 2027 kết hợp bế mạc Festival Hoa tại Quảng trường Lâm Viên; không gian hoa đến 3/1. Mặc gì, đi lại, lịch trình kỳ nghỉ 1–3/1.',
            home_before='lich-trinh-da-lat',
            link_from=['festival-hoa-da-lat-2026', 'da-lat-thang-12', 'da-lat-thang-1', 'noel-da-lat', 'da-lat-tet-2027'])
print('broken:', check_links())
