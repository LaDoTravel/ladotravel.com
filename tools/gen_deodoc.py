"""Hướng dẫn an toàn đường đèo dốc quanh Đà Lạt: kiểm tra phanh, chọn xe thuê, xe số / xe ga / ô tô xuống dốc."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builder import build, publish, check_links
SLUG = 'di-deo-doc-da-lat-an-toan'; DATE = '2026-12-13'
H1 = 'Đi đèo dốc Đà Lạt an toàn: kiểm tra phanh, chọn xe thuê, cách xe số, xe ga, ô tô xuống dốc'
TITLE = 'Đi đèo dốc Đà Lạt an toàn: phanh, xe số, xe ga xuống dốc'
DESC = ('Đi đèo dốc Đà Lạt an toàn: kiểm tra phanh trước khi đi, không nhận xe thuê quá cũ, xe số về số thấp để phanh bằng động cơ, '
        'xe ga không bóp phanh liên tục mà mớm ga giữ 20–30 km/h, ô tô về số L/1/2 – và cách xử lý khi phanh yếu.')
LEDE = ('Quanh Đà Lạt có nhiều đèo dốc dài: <strong>Prenn, Mimosa, Tà Nung, Khánh Lê, Bảo Lộc</strong> và các con dốc lên đồi săn mây. '
        'Hai lý do hay khiến xe mất phanh khi xuống dốc là <strong>bóp phanh liên tục làm phanh nóng</strong> và <strong>xe thuê kém chất lượng</strong>. '
        'Bài này tóm lại những việc cần làm trước khi đi, cách chọn xe thuê, và cách xuống dốc đúng với từng loại xe.')
TOC = [('t1', 'Kiểm tra xe trước khi đi đèo'), ('t2', 'Thuê xe: đừng nhận xe quá cũ'), ('t3', 'Xe số xuống dốc'),
       ('t4', 'Xe tay ga xuống dốc'), ('t5', 'Ô tô xuống dốc'), ('t6', 'Khi thấy phanh yếu'), ('t7', 'Các đèo dốc quanh Đà Lạt'), ('hoi-dap', 'Hỏi đáp')]
BODY = '''
<h2 id="t1">Kiểm tra xe trước khi đi đèo</h2>
<ul>
<li><strong>Phanh:</strong> bóp và nhả liên tục vài lần để phát hiện dây phanh kẹt, đứt. Với phanh cơ (phanh đùm), tay phanh nên có hành trình tự do khoảng 2–2,5 cm rồi mới ăn; phanh dầu (phanh đĩa) thì dầu phanh phải cao hơn vạch tối thiểu – theo tài liệu hướng dẫn kiểm tra xe của Honda Việt Nam.</li>
<li><strong>Lốp:</strong> không mòn trơ gai, không nứt, đủ hơi.</li>
<li><strong>Đèn, còi, xi nhan:</strong> đều hoạt động – đèo Đà Lạt sáng sớm và chiều tối hay có sương mù.</li>
<li><strong>Tay ga, tay lái:</strong> tay ga nhả ra phải tự về, tay lái không rơ.</li>
</ul>

<h2 id="t2">Thuê xe: đừng nhận xe quá cũ</h2>
<ol>
<li><strong>Chạy thử một vòng</strong> ngay tại tiệm: bóp phanh trước, phanh sau ở tốc độ chậm, nghe có kêu rít, có lỏng không.</li>
<li><strong>Từ chối xe</strong> có lốp mòn, phanh phải bóp sát tay mới ăn, đèn hỏng, tay ga rít – yêu cầu đổi xe khác. Tiệm uy tín sẽ đổi.</li>
<li><strong>Chụp ảnh, quay video xe</strong> khi nhận để tránh tranh cãi lúc trả.</li>
<li><strong>Đi đèo xa (Tà Nung, Langbiang, Cầu Đất, đi Nha Trang):</strong> nói trước với tiệm để chọn xe khỏe, phanh tốt; người chưa quen đèo nên chọn xe số hoặc thuê xe có tài xế.</li>
</ol>
<p>Danh sách nơi thuê, giá và giấy tờ: <a href="../thue-xe-may-da-lat/index.html">thuê xe máy Đà Lạt</a>, <a href="../thue-xe-da-lat/index.html">thuê xe Đà Lạt</a>.</p>

<h2 id="t3">Xe số xuống dốc</h2>
<ul>
<li><strong>Về số thấp</strong> (số 1 hoặc 2) trước khi xuống dốc dài, để động cơ ghìm xe – nhiều lái xe có kinh nghiệm áp dụng nguyên tắc <em>“lên số nào, xuống số đấy”</em>: con dốc mà lúc leo lên bạn đi số mấy thì lúc xuống cũng để số đó.</li>
<li><strong>Rà phanh nhấp nhả</strong> khi xe bắt đầu nhanh, không bóp giữ suốt.</li>
<li><strong>Không tắt máy, không về số 0 thả trôi</strong> – mất hẳn lực hãm của động cơ.</li>
</ul>

<h2 id="t4">Xe tay ga xuống dốc</h2>
<p>Xe tay ga <strong>không có số thấp</strong> để hãm bằng động cơ như xe số, nên nhiều người bóp phanh cả trước lẫn sau suốt con dốc. Đó là điều nguy hiểm nhất: phanh nóng dần và có thể mất tác dụng.</p>
<ul>
<li><strong>Giữ tốc độ khoảng 20–30 km/h</strong> khi xuống dốc, đi quá nhanh thì côn không còn hãm được.</li>
<li><strong>Mớm ga nhẹ</strong> để côn luôn bám – đó là cách xe ga “phanh bằng động cơ”. Ở tốc độ quá thấp (khoảng 15 km/h trở xuống), côn xe ga tự nhả và xe trôi tự do, nên đừng thả hết ga từ đầu dốc.</li>
<li><strong>Rà phanh ngắt quãng</strong>, cả trước và sau, rồi nhả cho phanh nguội; tránh bóp giữ liên tục.</li>
<li><strong>Cua tay áo:</strong> giảm tốc thật chậm <em>trước</em> khúc cua, ra khỏi cua mới mớm ga lại; không phanh gấp khi đang nghiêng xe.</li>
<li><strong>Dốc dài:</strong> dừng nghỉ khoảng 10–15 phút cho xe hạ nhiệt.</li>
</ul>

<h2 id="t5">Ô tô xuống dốc</h2>
<ul>
<li><strong>Xe số tự động:</strong> về số thấp (L hoặc 1, 2 trên cần số) hoặc dùng lẫy chuyển số để động cơ hãm.</li>
<li><strong>Xe số sàn:</strong> về số thấp, giữ côn bám, không đạp côn thả trôi.</li>
<li><strong>Không đạp phanh liên tục</strong> cả con dốc – nhấp phanh khi xe nhanh lên rồi nhả.</li>
<li>Xe chở đông người, hành lý nhiều càng cần về số thấp sớm.</li>
</ul>

<h2 id="t6">Khi thấy phanh yếu</h2>
<ol>
<li>Bình tĩnh, giữ xe đi thẳng, bám đúng làn, hạn chế đánh lái gấp.</li>
<li><strong>Xe số, ô tô:</strong> về số thấp dần để động cơ hãm.</li>
<li><strong>Ô tô:</strong> kéo phanh tay <strong>từ từ</strong>, tăng lực dần – không giật mạnh để tránh khóa cứng bánh sau, văng đuôi.</li>
<li>Bật đèn khẩn cấp, còi báo xe khác; tìm chỗ dốc lên hoặc làn thoát để giảm tốc.</li>
<li>Dừng hẳn rồi chờ phanh nguội, gọi tiệm cho thuê hoặc cứu hộ – đừng cố chạy tiếp.</li>
</ol>

<h2 id="t7">Các đèo dốc quanh Đà Lạt</h2>
<ul>
<li><strong>Đèo Prenn</strong> (cửa ngõ từ sân bay, Bảo Lộc) và <strong>đèo Mimosa</strong> – đã thông xe lại sau đợt sửa chữa cuối 2025 – đầu 2026; xem <a href="../di-da-lat-bang-gi/index.html">đi Đà Lạt bằng gì</a>.</li>
<li><strong>Đèo Tà Nung</strong> (ĐT725, phía tây) – nhiều dốc, mùa mưa có thể sạt, trơn: <a href="../deo-ta-nung-da-lat/index.html">đèo Tà Nung</a>.</li>
<li><strong>Dốc lên các đồi săn mây</strong> (Đa Phú, Thiên Phúc Đức) và đường lên Mộng Đào Nguyên – đoạn cuối đường đất dốc, sáng sớm có sương: <a href="../san-may-da-lat/index.html">săn mây Đà Lạt</a>.</li>
<li><strong>Đỉnh Radar Langbiang</strong> – đi xe jeep của khu du lịch thay vì tự chạy: <a href="../xe-jeep-da-lat/index.html">xe jeep Đà Lạt</a>.</li>
</ul>
<p class="note">Bài tổng hợp kỹ thuật từ các bài hướng dẫn lái xe an toàn trên báo VnExpress, VTC News, Pháp Luật TP.HCM và tài liệu kiểm tra xe của Honda Việt Nam. Đây là lời khuyên chung; người chưa quen đường đèo nên thuê xe có tài xế.</p>
'''
FAQ = [
    ('Xe tay ga xuống dốc đèo thế nào cho an toàn?', 'Giữ tốc độ khoảng 20–30 km/h, mớm ga nhẹ để côn luôn bám (phanh bằng động cơ), rà phanh ngắt quãng cả trước và sau rồi nhả, không bóp phanh giữ liên tục vì phanh sẽ nóng và có thể mất tác dụng. Dốc dài nên dừng nghỉ 10–15 phút cho xe hạ nhiệt.'),
    ('Xe số xuống dốc nên để số mấy?', 'Về số thấp, thường là số 1 hoặc 2, để động cơ ghìm xe; nhiều lái xe áp dụng nguyên tắc leo lên số nào thì xuống số đó. Không tắt máy hay về số 0 thả trôi.'),
    ('Thuê xe máy ở Đà Lạt cần kiểm tra gì?', 'Chạy thử một vòng, bóp thử phanh trước và sau, xem lốp có mòn không, đèn còi có hoạt động không, tay ga có tự trả về không. Thấy phanh lỏng, lốp mòn thì yêu cầu đổi xe; chụp ảnh xe khi nhận.'),
    ('Ô tô số tự động xuống dốc dài làm thế nào?', 'Chuyển về số thấp (L hoặc 1, 2) hoặc dùng lẫy chuyển số để động cơ hãm, chỉ nhấp phanh khi xe nhanh lên rồi nhả, không đạp phanh suốt con dốc.'),
]
READ = [('thue-xe-may-da-lat', 'Thuê xe máy Đà Lạt: giá, thủ tục, bằng lái'), ('thue-xe-da-lat', 'Thuê xe Đà Lạt 2026'),
        ('thue-xe-tu-lai-da-lat', 'Thuê xe tự lái Đà Lạt'), ('deo-ta-nung-da-lat', 'Đèo Tà Nung Đà Lạt'),
        ('di-da-lat-bang-gi', 'Đi Đà Lạt bằng gì?'), ('xe-jeep-da-lat', 'Xe jeep Đà Lạt')]
SRC = [('VnExpress – Mất phanh và cách phòng tránh', 'https://vnexpress.net/mat-phanh-va-cach-phong-tranh-4878302.html'),
       ('VTC News – Kinh nghiệm đi xe tay ga qua đèo dốc (12/2024)', 'https://vtcnews.vn/kinh-nghiem-di-xe-tay-ga-qua-deo-doc-ar915940.html'),
       ('Pháp Luật TP.HCM – Làm gì để giữ an toàn khi đổ đèo bằng xe máy tay ga?', 'https://plo.vn/lam-gi-de-giu-an-toan-khi-do-deo-bang-xe-may-tay-ga-post521749.html'),
       ('VietNamNet – Bí kíp đổ đèo xe tay ga an toàn', 'https://vietnamnet.vn/bi-kip-do-deo-xe-tay-ga-mot-cach-an-toan-525009.html'),
       ('VnExpress – Phanh xe máy để không bị ngã', 'https://vnexpress.net/phanh-xe-may-de-khong-bi-nga-2196266.html'),
       ('Báo Hà Tĩnh – Những lưu ý khi xe bị mất phanh lúc đổ đèo', 'https://baohatinh.vn/nhung-luu-y-khi-xe-bi-mat-phanh-luc-do-deo-post304945.html'),
       ('Honda Việt Nam – Tài liệu kiểm tra xe trước khi đi (7/2026)', 'https://cdn.honda.com.vn/training-material-video-customer/July2026/sjiciGQpAVDLTK0buJsf.pdf')]
build(SLUG, DATE, TITLE, H1, DESC, LEDE, TOC, BODY, FAQ, READ, SRC, None)
if 'publish' in sys.argv:
    publish(SLUG, DATE, H1, 'Kiểm tra phanh trước khi đi đèo, không nhận xe thuê quá cũ, xe số về số thấp, xe ga mớm ga giữ 20–30 km/h, ô tô về số L – và cách xử lý khi phanh yếu.',
            home_before='don-nam-moi-2027-da-lat',
            link_from=['thue-xe-may-da-lat', 'thue-xe-da-lat', 'thue-xe-tu-lai-da-lat', 'deo-ta-nung-da-lat', 'di-da-lat-bang-gi', 'xe-jeep-da-lat', 'thue-xe-o-to-da-lat'])
print('broken:', check_links())
