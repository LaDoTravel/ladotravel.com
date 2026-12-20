"""Danh bạ đơn vị dịch vụ ở Đà Lạt để khách liên hệ trực tiếp (LaDo không nhận hoa hồng).
Nguồn: trang doanh nghiệp trên Google Maps (xem 12/12/2026) và danh bạ Vietnamtourism (khảo sát Google Maps 21/10/2026).
Cập nhật: sửa danh sách bên dưới rồi chạy lại các tệp gen_* tương ứng (chỉ build, không publish lại).
"""
import html, re

# (tên, loại/ghi chú, khu vực hoặc địa chỉ, điện thoại, sao, số đánh giá)
XE_MAY = [
    ('DV Cho Thuê Xe Máy QT Đà Lạt', 'Xe máy; cửa hàng cho biết bảo dưỡng định kỳ, hỗ trợ 24/24 khi xe hỏng', 'Xuân Hương – Đà Lạt', '+84 975 589 552', '5,0', '1.074'),
    ('Dịch vụ cho thuê xe máy giá rẻ TRI ÂN', 'Xe máy, mở 24 giờ', 'Xuân Hương – Đà Lạt', '+84 903 191 216', '5,0', '671'),
    ('Cho thuê xe máy Đà Lạt – Mr Nguyên', 'Giao xe miễn phí trong trung tâm, tặng 2 mũ bảo hiểm; mở 6:00–21:00', 'Xuân Hương – Đà Lạt', '+84 909 020 903', '4,9', '421'),
    ('Motobike For Rent', 'Đại lý cho thuê xe máy; mở 7:00–21:00', 'Xuân Hương – Đà Lạt', '+84 919 066 494', '4,4', '383'),
    ('Thuê xe máy Đà Lạt – An Dân', 'Xe ga, xe số; mở 6:30–22:00', 'Xuân Hương – Đà Lạt', '+84 899 977 392', '4,8', '292'),
    ('Thuê xe máy – Tài Đà Lạt', 'Xe ga, xe số; giao xe tận nơi, tặng 2 áo mưa; niêm yết “100k/ngày”', 'Lâm Viên – Đà Lạt', '+84 366 248 097', '5,0', '239'),
    ('Thuê xe máy Đà Lạt Lavender', 'Xe ga, xe số; giao xe trong thành phố, giữ hành lý; niêm yết “80.000đ/ngày”', 'Xuân Hương – Đà Lạt', '+84 904 945 678', '4,9', '195'),
    ("Hai's Motorbike Rentals", 'Nhiều loại xe; giao xe miễn phí, tặng 2 mũ', 'Đà Lạt', '+84 399 411 422', '5,0', '188'),
    ('Happy Scooter Rental Dalat', 'Xe ga, mở 24 giờ', 'Xuân Hương – Đà Lạt', '+84 975 715 306', '4,8', '175'),
    ('Thuê xe máy Minh Trung', 'Xe ga đời mới; giao và nhận xe tại chỗ khách', 'Xuân Hương – Đà Lạt', '+84 845 783 333', '5,0', '87'),
]
XE_DAP = [
    ('C9bikes – Dalat bicycle rental & Tours', 'Thuê xe đạp theo giờ, ngày, tuần; có tour xe đạp', 'Cam Ly – Đà Lạt', '+84 394 040 549', '4,9', '157'),
    ('Lá Station – Cho thuê xe đạp Đà Lạt', 'Xe đạp thể thao; mở sáng và chiều tối', 'Xuân Hương – Đà Lạt', '+84 787 230 923', '5,0', '24'),
    ('Thuê xe đạp Đà Lạt', 'Mở 7:00–19:00', 'Xuân Hương – Đà Lạt', '+84 987 639 053', '4,8', '22'),
    ('Dalat Mountain Bike rental', 'Xe đạp leo núi; cũng cho thuê xe máy, ô tô', 'Cam Ly – Đà Lạt', '+84 918 924 302', '5,0', '7'),
]
O_TO = [
    ('Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An', 'Xe tự lái và xe có tài xế', 'Lang Biang – Đà Lạt', '+84 818 737 777', '4,9', '137'),
    ('Xe Dịch Vụ Đà Lạt – Sang A Còng', 'Xe có tài xế 4, 7, 16 chỗ; đưa đón sân bay, tour, đi tỉnh', 'Xuân Hương – Đà Lạt', '+84 377 118 038', '5,0', '121'),
    ('Thuê xe du lịch Đà Lạt – Lá Phong Travel', 'Tour trong ngày, tour săn mây, đưa đón sân bay, xe cưới', 'Cam Ly – Đà Lạt', '+84 947 616 797', '5,0', '110'),
    ('Amazing Xanh Đà Lạt', 'Ô tô điện tự lái (VF3 và các mẫu khác)', 'Cam Ly – Đà Lạt', '+84 942 271 196', '5,0', '79'),
]
TU_LAI = [
    ('Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An', 'Ô tô tự lái, cũng có xe kèm tài xế; mở 24 giờ', 'Lang Biang – Đà Lạt', '+84 818 737 777', '4,9', '137'),
    ('Thuê xe tự lái Đà Lạt', 'Ô tô tự lái; Google Maps chỉ ghi trang web, không ghi số điện thoại', 'Lâm Viên – Đà Lạt', '', '5,0', '96'),
    ('Amazing Xanh Đà Lạt', 'Ô tô điện tự lái (VF3 và các mẫu khác); mở 24 giờ', 'Cam Ly – Đà Lạt', '+84 942 271 196', '5,0', '79'),
]
XE_DIEN = [
    ('Amazing Xanh Đà Lạt', 'Ô tô điện tự lái (VF3 và các mẫu khác); mở 24 giờ', 'Cam Ly – Đà Lạt', '+84 942 271 196', '5,0', '79'),
]
TOUR = [
    ('Thuê xe du lịch Đà Lạt – Lá Phong Travel', 'Tour Đà Lạt trong ngày, tour săn mây, đưa đón sân bay', 'Cam Ly – Đà Lạt', '+84 947 616 797', '5,0', '110'),
    ('Xe Dịch Vụ Đà Lạt – Sang A Còng', 'Xe riêng có tài xế đi tour theo ý khách, 4–16 chỗ', 'Xuân Hương – Đà Lạt', '+84 377 118 038', '5,0', '121'),
    ('Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An', 'Xe có tài xế hoặc tự lái cho nhóm tự lên lịch', 'Lang Biang – Đà Lạt', '+84 818 737 777', '4,9', '137'),
    ('C9bikes – Dalat bicycle rental & Tours', 'Tour xe đạp quanh Đà Lạt', 'Cam Ly – Đà Lạt', '+84 394 040 549', '4,9', '157'),
]
THUE_DO = [
    ('Tiệm Thuê Đồ Mely Đà Lạt', 'Cho thuê trang phục', '74/56 Phù Đổng Thiên Vương, Lâm Viên – Đà Lạt', '+84 337 403 189', '5,0', '998'),
    ('Tiệm Chaiko – Cho thuê đồ tại Đà Lạt', 'Đồ nữ đi chơi, chụp ảnh', '27 Yersin', '+84 793 832 676', '4,9', '516'),
    ('Uyển Thanh House – Cho thuê đồ Đà Lạt', 'Đồ nữ', 'C6 khu quy hoạch đường Bà Triệu', '+84 941 674 290', '5,0', '484'),
    ('Thương Studio Đà Lạt', 'Cho thuê trang phục', 'BL 9 Yersin', '+84 983 070 020', '5,0', '322'),
    ('Tiệm Pampam – Cho thuê đồ và chụp hình ngoại cảnh', 'Thuê đồ + chụp ảnh ngoại cảnh', '1/1A Trần Quý Cáp', '', '4,9', '276'),
    ('Jolly Dalat – Cho thuê đồ chụp hình Đà Lạt', 'Đồ chụp hình', '98 Yersin', '+84 916 825 012', '4,6', '247'),
    ('Tiệm Nắng – Thuê đồ Đà Lạt', 'Đồ đi chơi, chụp ảnh', '86 Thông Thiên Học', '+84 762 505 136', '4,7', '236'),
    ('SAM – Cho Thuê Đồ Đà Lạt', 'Đồ đi chơi, chụp ảnh', '43 Hai Bà Trưng', '+84 919 235 510', '4,9', '113'),
    ('LyTa Dallas – Cho thuê đồ du lịch chụp ảnh', 'Đồ du lịch, chụp ảnh', 'Lô BL 24 khu quy hoạch Yersin', '+84 938 910 045', '4,5', '44'),
    ('4B – Cho thuê đồ xinh Đà Lạt', 'Đồ đi chơi, chụp ảnh', '82/22 Nguyễn Chí Thanh', '+84 826 267 019', '4,9', '34'),
    ('Tiệm Nhà Ốc – Cho thuê trang phục và phụ kiện', 'Trang phục + phụ kiện', '63 Trường Sơn', '+84 336 066 275', '5,0', '26'),
    ('Cho Thuê Váy Chin Chin', 'Váy', '87A Nguyễn Văn Trỗi', '+84 931 241 559', '5,0', '21'),
    ('Mê – Cho Thuê Đồ Đà Lạt', 'Đồ đi chơi, chụp ảnh', '85 Hai Bà Trưng', '+84 702 066 999', '5,0', '21'),
    ('Gấm Hoa Studio – Cho thuê Việt phục', 'Việt phục, áo dài cổ', '53 Nguyễn Văn Trỗi', '+84 379 283 707', '5,0', '11'),
]
MAY_ANH = [
    ('Cho Thuê Máy Ảnh Đà Lạt – Yumi', 'Máy ảnh', '102 Vạn Hạnh', '+84 867 780 890', '5,0', '295'),
    ('Hạ Camera – Cho thuê máy ảnh tại Đà Lạt', 'Máy ảnh', '340/8 Phan Đình Phùng', '+84 769 464 898', '5,0', '253'),
    ('2SAIGON – Thuê máy ảnh Đà Lạt', 'Máy ảnh', '88 Hà Huy Tập', '+84 969 175 227', '5,0', '107'),
]


def local(ph):
    d = re.sub(r'\D', '', ph)
    if d.startswith('84'):
        d = '0' + d[2:]
    return d


def pretty(ph):
    d = local(ph)
    return '%s %s %s' % (d[:4], d[4:7], d[7:]) if len(d) == 10 else d


def table(rows, addr_label='Khu vực / địa chỉ', note=True):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>Đơn vị</th><th>%s</th><th>Liên hệ</th><th>Google Maps</th></tr></thead><tbody>' % addr_label]
    for name, desc, addr, ph, star, n in rows:
        q = html.escape(name + ' ' + (addr if 'Đà Lạt' in addr else addr + ' Đà Lạt'), quote=True)
        maps = 'https://www.google.com/maps/search/' + re.sub(r'\s+', '+', q)
        if ph:
            contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        else:
            contact = '<a href="%s" rel="noopener nofollow" target="_blank">xem trên Maps</a>' % maps
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, maps, star, n))
    out.append('</tbody></table></div>')
    if note:
        out.append('<p class="note">Thông tin lấy từ trang doanh nghiệp trên Google Maps (xem tháng 10–12/2026), số sao và số đánh giá do khách để lại. '
                   'Hãy gọi hỏi giá, tiền cọc và xem xe/đồ trước khi thuê. '
                   'Nếu thông tin chưa đúng hoặc đơn vị muốn cập nhật, anh chị nhắn <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">Fanpage LaDo Travel</a>.</p>')
    return '\n'.join(out)

# Tour mạo hiểm (canyoning, trekking, SUP/kayak) – dữ liệu Google Maps qua Wanderlog (xem 11–12/2026), giá trên trang đơn vị / Vinpearl.
MAO_HIEM = [
    ('Highland Sport Travel – Adventure Tours Dalat', 'Canyoning, trekking Langbiang – Bidoup, SUP/kayak hồ Tuyền Lâm, cắm trại', 'Lâm Viên – Đà Lạt', '+84 965 331 182', '5,0', '3.348'),
    ('Highland Adventure Travel – Da Lat Canyoning Tour', 'Canyoning thác Datanla, có gói kèm máng trượt', 'Xuân Hương – Đà Lạt', '+84 972 536 361', '5,0', '2.316'),
    ('Da Lat Canyoning – Viet Action Tours', 'Canyoning, xe đạp địa hình (bán theo gói kết hợp)', 'Cam Ly – Đà Lạt', '+84 918 924 302', '4,8', '213'),
    ('Dalat Adventure Tours', 'Tour phiêu lưu, trekking, xe đạp', 'Lâm Viên – Đà Lạt', '+84 984 837 128', '4,9', '157'),
    ('Canyoning Dalat Tours', 'Canyoning thác Datanla', 'Lâm Viên – Đà Lạt', '+84 989 666 567', '4,6', '36'),
]
