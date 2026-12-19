"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-da-lat-di-nha-trang/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (O_TO có tài xế/tour/sân bay); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import O_TO, local, pretty

SLUG = 'thue-xe-da-lat-di-nha-trang'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


ROWS = [r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1] or 'sân bay' in r[1]]
AREA = {
    'en': {'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat', 'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat', 'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat'},
    'ko': {'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동', 'Cam Ly – Đà Lạt': '달랏 깜리 동', 'Lang Biang – Đà Lạt': '달랏 랑비앙 동'},
}
DESC = {
    'en': {'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars and cars with driver',
           'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Cars with driver, 4, 7 and 16 seats; airport transfers, tours, trips to other provinces',
           'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Day tours, cloud-hunting tours, airport transfers, wedding cars'},
    'ko': {'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
           'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
           'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카'},
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices and deposits, and check the vehicle before you set off. Phone numbers are Vietnamese; most businesses also reply on Zalo. '
           'Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '요금과 보증금을 전화로 묻고, 출발 전에 차량을 확인하세요. 전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. '
           '정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % HEAD[lang]]
    for name, desc, addr, ph, star, n in ROWS:
        q = html.escape(name + ' ' + (addr if 'Đà Lạt' in addr else addr + ' Đà Lạt'), quote=True)
        maps = 'https://www.google.com/maps/search/' + re.sub(r'\s+', '+', q)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(DESC[lang][name]), html.escape(AREA[lang][addr]), contact, maps, star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    out.append(NOTE[lang])
    return '\n'.join(out)


SRC_URLS = ['https://www.vietnamtourism.com/vi/transport/da-lat-nha-trang',
            'https://localvietnam.com/lam-dong/dalat/dalat-car-rental/',
            'https://mia.vn/cam-nang-du-lich/top-nha-xe-da-lat-phan-thiet-17453',
            'https://tuoitre.vn/quoc-lo-27c.html',
            'https://tienphong.vn/quoc-lo-28b-o-lam-dong-van-ngon-ngang-cu-dan-ven-duong-kho-vi-bui-post1855611.tpo']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle hire in Da Lat – every option compared') + '. See also: ' + e('thue-xe-o-to-da-lat', 'Da Lat car hire with driver') + ', ' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental in Da Lat') + ', ' + e('di-da-lat-bang-gi', 'how to get to Da Lat') + '''.</p>
<h2 id="t1">How much is a car from Da Lat to Nha Trang?</h2>
<div class="tblwrap"><table><thead><tr><th>Vehicle (one way)</th><th>Reference price 2026</th><th>Notes</th><th>Source</th></tr></thead><tbody>
<tr><td>Private 7-seat car with driver</td><td>About 2,000,000–2,200,000 VND/car</td><td>Excludes 10% VAT; includes driver, fuel, tolls, parking</td><td>LocalVietnam (5/2026)</td></tr>
<tr><td>Private 16-seat van with driver</td><td>About 2,500,000–2,800,000 VND/car</td><td>Suits groups of 8–15</td><td>LocalVietnam (5/2026)</td></tr>
<tr><td>Private car booked on a ticket site</td><td>From about 960,000 VND/car</td><td>Lowest price on the day surveyed; the site does not state the number of seats – ask about the car type and luggage</td><td>Vietnamtourism, compiled from 12Go (12/2026)</td></tr>
<tr><td>Shared limousine (9–28 seats)</td><td>From about 300,000 VND/seat</td><td>About 140 departures a day, 3–4 hours</td><td>Vietnamtourism (12/2026)</td></tr>
<tr><td>Seated coach</td><td>From about 320,000 VND/seat</td><td>About 2 hours 50 minutes – 4 hours</td><td>Vietnamtourism (12/2026)</td></tr>
<tr><td>Cabin bus (VIP)</td><td>From about 400,000 VND/seat</td><td>About 3–3.5 hours</td><td>Vietnamtourism (12/2026)</td></tr>
</tbody></table></div>
<p class="note">Prices are for reference only, compiled from the sources in the table; every company and every day has a different price. Holidays and Tet cost more. Before confirming, ask whether the price includes VAT and pickup outside the centre.</p>

<h2 id="t2">Private car or shared limousine?</h2>
<ul><li><strong>Private car with driver</strong> – best for families with small children or older people, lots of luggage, or groups of 4 or more: pickup on time at your hotel, drop-off at your door in Nha Trang, rest stops when you need them. Split per person, a group of 5–7 in a 7-seat car pays about 300,000–440,000 VND each – close to a limousine ticket.</li>
<li><strong>Limousine, shared van</strong> – best for 1–2 travellers on a budget. Many companies pick up at hotels or a meeting point in central Da Lat and drop off in central Nha Trang and along the beach; some stop at the company office (Vietnamtourism, 12/2026). The downside: fixed times, and several pickups and drop-offs can make the trip longer.</li>
<li><strong>Self-drive</strong> – you need a valid licence and should be used to winding mountain passes; many self-drive rental shops charge extra for returning the car in another city, so ask first. See ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental in Da Lat') + '''.</li></ul>

<h2 id="t3">The Da Lat – Nha Trang road: Khanh Le Pass</h2>
<p>The shortest route is <strong>National Road 27C over the Khanh Le Pass</strong>, about <strong>135 km</strong>; a private car takes about 2 hours 25 minutes – 3.5 hours, a coach about 3–4 hours (Vietnamtourism, 12/2026). The pass has many bends and a long descent from the highlands down to the coastal plain.</p>
<ul><li><strong>Landslides in the rainy season:</strong> roughly October–December the pass is sometimes closed after heavy rain. Vehicles then detour via Phan Rang, about 180 km and about 1 hour longer (Vietnamtourism, 12/2026).</li>
<li><strong>Recent conditions:</strong> on 23 October 2026 traffic on the pass was stopped in 30-minute intervals to clear a landslide; on 29 November 2026 Tuoi Tre newspaper reported a long stretch of NR27C full of potholes, and the Khanh Hoa Department of Construction ordered the contractor to put up warning signs and patch the road. Before you go, ask your driver or bus company about the pass that day.</li>
<li><strong>Travel in daylight</strong> and avoid late afternoons and evenings in the rainy season. If you get carsick: eat lightly, sit in the front rows and take motion-sickness medicine before departure.</li>
<li>In a private car you can ask the driver to stop at a wide, safe spot to rest and take photos – never on a bend. Riding a motorbike or driving yourself: read ''' + e('di-deo-doc-da-lat-an-toan', 'how to ride mountain passes safely') + '''.</li></ul>

<h2 id="t4">Car hire from Da Lat to Mui Ne, Phan Thiet</h2>
<p>Mui Ne and Phan Thiet (former Binh Thuan province, now also part of Lam Dong province) are about 150–160 km from Da Lat. A private 7-seat car with driver costs about <strong>2,100,000–2,300,000 VND one way</strong>, excluding VAT, and takes about 3–3.5 hours (LocalVietnam, 5/2026) – many people stop over in Mui Ne before returning to Ho Chi Minh City.</p>
<ul><li><strong>Route:</strong> Phuong Trang buses take NR20 – Duc Trong – Ta Hine – <strong>NR28B</strong> (Dai Ninh Pass) – NR1A to Phan Thiet and Mui Ne (MIA.vn, 1/2026). NR28B is about 68 km long and being upgraded; at the end of June 2026 a few sections were still being resurfaced (Tien Phong, 1/7/2026) – ask your driver which road is smoother.</li>
<li><strong>Coaches:</strong> about 4 hours 15 minutes – 4 hours 30 minutes; reference fares: Phuong Trang from 180,000 VND, An Phu 150,000–200,000 VND, The Sinh Tourist from 180,000 VND, Tam Hanh 140,000 VND (MIA.vn, 1/2026).</li>
<li>Things to do by the sea: see ''' + e('mui-ne-co-gi-choi', 'things to do in Mui Ne') + ', ' + e('mui-ne-thuoc-tinh-nao', 'which province Mui Ne belongs to') + ' and ' + e('lich-trinh-da-lat-mui-ne-5-ngay', 'a 5-day Da Lat – Mui Ne itinerary') + '''.</li></ul>

<h2 id="t5">Extra charges and booking tips</h2>
<ol><li><strong>VAT:</strong> many price lists exclude 10% VAT (LocalVietnam, 5/2026) – ask for the final price.</li>
<li><strong>Common extra charges:</strong> overtime after 17:00 about 100,000 VND/hour (small car) or 200,000 VND/hour (large vehicle); pickup from a hotel more than 5 km from the centre adds about 100,000–200,000 VND; holidays and Tet cost more (LocalVietnam, 5/2026).</li>
<li><strong>Want to stop along the way</strong> (lunch, long photo stops)? Say so before agreeing the price, because private cars are priced by route and time.</li>
<li><strong>Book</strong> 1–2 days ahead, earlier for weekends, holidays and Tet; confirm the pickup time, driver's phone number and number plate on Zalo.</li>
<li><strong>Luggage:</strong> a 7-seat car carrying 7 people has little boot space – groups of 6–7 with many suitcases should consider a 16-seat van.</li></ol>

<h2 id="t6">Where to book a car or bus</h2>
<p>Some car-with-driver businesses in Da Lat have many good reviews on Google Maps. Call to ask the price of a private car to Nha Trang or Mui Ne for your travel date:</p>
''' + table('en') + '''
<p><strong>Da Lat – Phan Thiet, Mui Ne coaches</strong> (hotlines per MIA.vn, 1/2026): Phuong Trang 1900 6067 · An Phu 1900 272 791 · The Sinh Tourist 028 3838 9597 · Thanh Lich 1900 888 684 · Tam Hanh 1900 088 832. Schedules change by season – call to confirm.</p>
<p><strong>Da Lat – Nha Trang limousines:</strong> LaDo does not yet have a list of companies with phone numbers checked on Google Maps. To find one yourself: open Google Maps, search “limousine Đà Lạt Nha Trang”, choose a company that is still operating with many recent reviews, and read the 1–2 star reviews too; or book through a bus-ticket app that clearly shows departure times and pickup and drop-off points.</p>
'''
en_faq = [
    ('How much is a private car from Da Lat to Nha Trang?', 'For reference in 2026: a private 7-seat car with driver costs about 2.0–2.2 million VND one way and a 16-seat van about 2.5–2.8 million VND, excluding 10% VAT (LocalVietnam, 5/2026). Shared limousines start from about 300,000 VND per seat.'),
    ('How far is Da Lat from Nha Trang and how long does it take?', 'About 135 km over the Khanh Le Pass (NR27C). A private car takes about 2 hours 25 minutes to 3.5 hours; coaches and limousines about 3–4 hours. When the pass is closed, vehicles detour via Phan Rang, about 180 km and about 1 hour longer.'),
    ('Which pass is on the road from Da Lat to Nha Trang?', 'The shortest route is the Khanh Le Pass on National Road 27C. It has many bends, and in the rainy season (roughly October–December) landslides sometimes occur – ask your driver about conditions before you go.'),
    ('How much is a shared bus from Da Lat to Nha Trang?', 'Shared limousines start from about 300,000 VND per seat, seated coaches from about 320,000 VND and cabin buses from about 400,000 VND (Vietnamtourism, 12/2026). Many pick up at hotels in central Da Lat.'),
    ('How much is a car from Da Lat to Mui Ne?', 'A private 7-seat car with driver costs about 2.1–2.3 million VND one way, excluding VAT, and takes about 3–3.5 hours (LocalVietnam, 5/2026). Coaches cost about 140,000–200,000 VND per ticket and take about 4 hours 15 minutes – 4 hours 30 minutes.'),
    ('Can I stop for photos on a private car from Da Lat to Nha Trang?', 'Yes – say so before agreeing the price if you want long stops or detours. Ask the driver to stop at a wide, safe spot, never on a bend of the pass.'),
    ('Is the Khanh Le Pass open in the rainy season?', 'It is usually passable, but traffic is sometimes stopped in intervals to clear landslides (as on 23 October 2026) or the pass is closed after heavy rain. Travel in daylight and ask the bus company about conditions that day.'),
]
en_toc = [('t1', 'Prices'), ('t2', 'Private car or shared limousine?'), ('t3', 'The road: Khanh Le Pass'),
          ('t4', 'Da Lat to Mui Ne, Phan Thiet'), ('t5', 'Extra charges and tips'), ('t6', 'Where to book')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option compared'), ('thue-xe-o-to-da-lat', 'Da Lat car hire: self-drive and with driver'),
           ('thue-xe-tu-lai-da-lat', 'Self-drive car rental in Da Lat'), ('di-deo-doc-da-lat-an-toan', 'Riding Da Lat mountain passes safely'),
           ('mui-ne-thuoc-tinh-nao', 'Which province is Mui Ne in?'), ('di-da-lat-bang-gi', 'How to get to Da Lat'),
           ('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus')]
en_src = list(zip(SRC_URLS, [
    'Vietnamtourism – Da Lat to Nha Trang transport (prices checked 1/12/2026, Vietnamese)',
    'LocalVietnam – Dalat car rental with driver (updated 25/5/2026)',
    'MIA.vn – Top Da Lat – Phan Thiet bus companies (1/2026, Vietnamese)',
    'Tuoi Tre – News on National Road 27C, Khanh Le Pass (10–11/2026, Vietnamese)',
    'Tien Phong – National Road 28B in Lam Dong (1/7/2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat to Nha Trang by car 2026: private car, limousine, Mui Ne | LaDo',
     'Da Lat to Nha Trang by car 2026 – private car and shared limousine prices, Khanh Le Pass, and car hire to Mui Ne, Phan Thiet',
     'Da Lat to Nha Trang by car 2026: private 7-seat car with driver about 2.0–2.2 million VND one way, 16-seat about 2.5–2.8 million, shared limousine from about 300,000 VND/seat; about 135 km over Khanh Le Pass; extra charges; car hire to Mui Ne.',
     'Hiring a <strong>car from Da Lat to Nha Trang</strong> is how many families and groups of friends go from the highlands to the sea: the car picks you up at your hotel and covers about <strong>135 km</strong> '
     'over the <strong>Khanh Le Pass</strong> in roughly 2.5–3.5 hours. This guide collects 2026 prices for private cars with driver and shared limousines, recent conditions on the pass, common extra charges, '
     'tips for choosing a vehicle – and the <strong>Da Lat – Mui Ne, Phan Thiet</strong> route for anyone heading to the southern beaches.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Private 7-seat car with driver about 2.0–2.2 million VND one way, 16-seat about 2.5–2.8 million, shared limousine from about 300,000 VND/seat; 135 km over Khanh Le Pass; car hire to Mui Ne.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리') + ' 시리즈의 글입니다. 함께 보기: ' + k('thue-xe-o-to-da-lat', '달랏 기사 포함 차량 대여') + ', ' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 렌터카') + ', ' + k('di-da-lat-bang-gi', '달랏 가는 방법') + '''.</p>
<h2 id="t1">달랏 – 나트랑 차량 대여 요금은 얼마?</h2>
<div class="tblwrap"><table><thead><tr><th>차량 (편도)</th><th>2026 참고 요금</th><th>비고</th><th>출처</th></tr></thead><tbody>
<tr><td>기사 포함 7인승 단독 차량</td><td>대당 약 2,000,000–2,200,000동</td><td>부가세 10% 별도; 기사, 연료, 통행료, 주차비 포함</td><td>LocalVietnam (2026.5)</td></tr>
<tr><td>기사 포함 16인승 단독 차량</td><td>대당 약 2,500,000–2,800,000동</td><td>8–15명 단체에 적합</td><td>LocalVietnam (2026.5)</td></tr>
<tr><td>예매 사이트에서 예약하는 단독 차량</td><td>대당 약 960,000동부터</td><td>조사한 날의 최저가; 좌석 수가 명시되지 않음 – 차종과 짐을 꼭 확인</td><td>Vietnamtourism, 12Go 자료 (2026.12)</td></tr>
<tr><td>합승 리무진 (9–28석)</td><td>1석 약 300,000동부터</td><td>하루 약 140편, 3–4시간</td><td>Vietnamtourism (2026.12)</td></tr>
<tr><td>좌석 버스</td><td>1석 약 320,000동부터</td><td>약 2시간 50분 – 4시간</td><td>Vietnamtourism (2026.12)</td></tr>
<tr><td>캐빈 버스 (VIP)</td><td>1석 약 400,000동부터</td><td>약 3–3.5시간</td><td>Vietnamtourism (2026.12)</td></tr>
</tbody></table></div>
<p class="note">요금은 표의 출처를 모은 참고용이며, 회사와 날짜마다 다릅니다. 공휴일, 뗏(설)에는 더 비쌉니다. 확정 전에 부가세와 시내 외곽 픽업비가 포함됐는지 물어보세요.</p>

<h2 id="t2">단독 차량과 합승 리무진 중 무엇이 좋을까?</h2>
<ul><li><strong>기사 포함 단독 차량</strong> – 어린아이나 어르신이 있는 가족, 짐이 많거나 4명 이상인 일행에게 좋습니다. 호텔에서 제시간에 태우고 나트랑 숙소 앞까지 내려 주며, 필요할 때 쉬어 갈 수 있습니다. 5–7명이 7인승을 나누면 1인당 약 300,000–440,000동으로 리무진 표값과 비슷합니다.</li>
<li><strong>리무진, 합승 차량</strong> – 1–2명이 경비를 아끼기에 좋습니다. 많은 회사가 달랏 시내 호텔이나 약속 장소에서 태우고 나트랑 시내와 해변을 따라 내려 주며, 일부는 회사 사무실에서 내려 줍니다(Vietnamtourism, 2026.12). 단점: 시간이 정해져 있고 여러 곳에서 태우고 내려 더 오래 걸릴 수 있습니다.</li>
<li><strong>직접 운전</strong> – 유효한 면허가 필요하고 굽은 고갯길에 익숙해야 합니다. 많은 렌터카 업체가 다른 도시에서 반납하면 추가 요금을 받으니 미리 물어보세요. ''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 렌터카') + '''를 참고하세요.</li></ul>

<h2 id="t3">달랏 – 나트랑 길: 카인레(Khánh Lê) 고개</h2>
<p>가장 짧은 길은 <strong>카인레 고개를 넘는 27C번 국도</strong>로 약 <strong>135km</strong>입니다. 단독 차량은 약 2시간 25분 – 3시간 30분, 버스는 약 3–4시간 걸립니다(Vietnamtourism, 2026.12). 고개는 굽은 길이 많고, 고원에서 해안 평야까지 긴 내리막이 이어집니다.</p>
<ul><li><strong>우기 산사태:</strong> 대략 10–12월에는 폭우 뒤 고개가 막힐 때가 있습니다. 그때는 판랑(Phan Rang)으로 돌아가며 약 180km, 1시간 정도 더 걸립니다(Vietnamtourism, 2026.12).</li>
<li><strong>최근 상황:</strong> 2026년 10월 23일에는 산사태 지점 정비를 위해 30분씩 차량 통행을 멈췄고, 2026년 11월 29일 뚜오이째(Tuổi Trẻ) 신문은 27C번 국도 긴 구간에 포트홀이 많다고 보도했으며 카인호아성 건설국이 시공사에 경고 표지 설치와 노면 보수를 요구했습니다. 출발 전에 기사나 버스 회사에 그날 고개 상황을 물어보세요.</li>
<li><strong>낮에 이동</strong>하고, 우기에는 늦은 오후와 저녁을 피하세요. 멀미를 잘 한다면 가볍게 먹고 앞좌석에 앉으며 출발 전에 멀미약을 드세요.</li>
<li>단독 차량이라면 넓고 안전한 곳에 세워 쉬거나 사진을 찍어 달라고 할 수 있습니다. 굽은 길에서는 세우지 마세요. 오토바이나 차를 직접 운전한다면 ''' + k('di-deo-doc-da-lat-an-toan', '고갯길 안전 운전법') + '''을 꼭 읽어 보세요.</li></ul>

<h2 id="t4">달랏에서 무이네, 판티엣 가는 차량 대여</h2>
<p>무이네(Mũi Né), 판티엣(Phan Thiết)(옛 빈투언성, 지금은 럼동성에 속함)은 달랏에서 약 150–160km입니다. 기사 포함 7인승 단독 차량은 편도 약 <strong>2,100,000–2,300,000동</strong>(부가세 별도), 약 3–3.5시간 걸립니다(LocalVietnam, 2026.5). 호찌민시로 돌아가기 전에 무이네에서 쉬어 가는 사람이 많습니다.</p>
<ul><li><strong>경로:</strong> 프엉짱(Phương Trang) 버스는 20번 국도 – 득쫑(Đức Trọng) – 따히네(Tà Hine) – <strong>28B번 국도</strong>(다이닌(Đại Ninh) 고개) – 1A번 국도로 판티엣, 무이네에 갑니다(MIA.vn, 2026.1). 28B번 국도는 약 68km로 확장 공사 중이며, 2026년 6월 말에도 일부 구간 포장이 마무리 중이었습니다(Tiền Phong, 2026.7.1). 어느 길이 더 편한지 기사에게 물어보세요.</li>
<li><strong>버스:</strong> 약 4시간 15분 – 4시간 30분; 참고 요금: 프엉짱 180,000동부터, 안푸(An Phú) 150,000–200,000동, The Sinh Tourist 180,000동부터, 땀하인(Tâm Hạnh) 140,000동(MIA.vn, 2026.1).</li>
<li>바다에서 무엇을 할지: ''' + k('mui-ne-co-gi-choi', '무이네 볼거리') + ', ' + k('lich-trinh-da-lat-mui-ne-5-ngay', '달랏 – 무이네 5일 일정') + '''.</li></ul>

<h2 id="t5">추가 요금과 예약 팁</h2>
<ol><li><strong>부가세:</strong> 많은 요금표가 부가세 10% 별도입니다(LocalVietnam, 2026.5). 최종 금액을 물어보세요.</li>
<li><strong>자주 붙는 추가 요금:</strong> 17:00 이후 초과 시간 시간당 약 100,000동(소형차) 또는 200,000동(대형차); 시내에서 5km 넘게 떨어진 호텔 픽업 약 100,000–200,000동 추가; 공휴일, 뗏에는 더 비쌈(LocalVietnam, 2026.5).</li>
<li><strong>가는 길에 들르고 싶다면</strong>(점심, 긴 사진 촬영) 요금을 정하기 전에 말하세요. 단독 차량은 경로와 시간으로 요금을 매깁니다.</li>
<li><strong>예약</strong>은 1–2일 전, 주말·공휴일·뗏에는 더 일찍 하세요. 잘로(Zalo)로 픽업 시간, 기사 전화번호, 차량 번호판을 다시 확인하세요.</li>
<li><strong>짐:</strong> 7인승에 7명이 타면 트렁크 공간이 거의 없습니다. 캐리어가 많은 6–7명 일행은 16인승을 고려하세요.</li></ol>

<h2 id="t6">차량·버스 예약 연락처</h2>
<p>달랏의 기사 포함 차량 업체 중 구글 지도에서 좋은 리뷰가 많은 곳입니다. 여행 날짜에 맞춰 나트랑, 무이네행 단독 차량 요금을 전화로 물어보세요:</p>
''' + table('ko') + '''
<p><strong>달랏 – 판티엣, 무이네 버스</strong> (대표번호, MIA.vn 2026.1 기준): Phương Trang 1900 6067 · An Phú 1900 272 791 · The Sinh Tourist 028 3838 9597 · Thanh Lịch 1900 888 684 · Tâm Hạnh 1900 088 832. 운행 시간은 계절마다 바뀌니 전화로 확인하세요.</p>
<p><strong>달랏 – 나트랑 리무진:</strong> LaDo는 아직 구글 지도에서 전화번호를 확인한 회사 목록이 없습니다. 직접 찾으려면 구글 지도에서 “limousine Đà Lạt Nha Trang”을 검색해 현재 운영 중이고 최근 리뷰가 많은 회사를 고르고, 별 1–2개 리뷰도 읽어 보세요. 또는 출발 시간과 탑승·하차 장소가 분명히 나오는 버스 예매 앱으로 예약하세요.</p>
'''
ko_faq = [
    ('달랏에서 나트랑까지 단독 차량은 얼마인가요?', '2026년 참고 요금: 기사 포함 7인승은 편도 약 200만–220만 동, 16인승은 약 250만–280만 동이며 부가세 10% 별도입니다(LocalVietnam, 2026.5). 합승 리무진은 1석 약 300,000동부터입니다.'),
    ('달랏에서 나트랑까지 몇 km, 얼마나 걸리나요?', '카인레 고개(27C번 국도)로 약 135km입니다. 단독 차량은 약 2시간 25분에서 3시간 30분, 버스와 리무진은 약 3–4시간 걸립니다. 고개가 막히면 판랑으로 돌아가 약 180km, 1시간 정도 더 걸립니다.'),
    ('달랏 – 나트랑 길은 어느 고개를 넘나요?', '가장 짧은 길은 27C번 국도의 카인레 고개입니다. 굽은 길이 많고 우기(대략 10–12월)에는 산사태가 날 때가 있으니 출발 전에 기사에게 상황을 물어보세요.'),
    ('달랏 – 나트랑 합승 차량은 얼마인가요?', '합승 리무진은 1석 약 300,000동부터, 좌석 버스는 약 320,000동부터, 캐빈 버스는 약 400,000동부터입니다(Vietnamtourism, 2026.12). 많은 차량이 달랏 시내 호텔에서 태웁니다.'),
    ('달랏에서 무이네까지 차량 대여는 얼마인가요?', '기사 포함 7인승은 편도 약 210만–230만 동(부가세 별도), 약 3–3.5시간 걸립니다(LocalVietnam, 2026.5). 버스는 1장 약 140,000–200,000동, 약 4시간 15분 – 4시간 30분 걸립니다.'),
    ('달랏에서 나트랑 가는 단독 차량으로 사진 찍으러 설 수 있나요?', '네. 오래 머물거나 다른 곳에 들르고 싶다면 요금을 정하기 전에 말하세요. 고개의 굽은 길이 아닌 넓고 안전한 곳에 세워 달라고 하세요.'),
    ('우기에도 카인레 고개를 지나갈 수 있나요?', '보통은 지나갈 수 있지만, 산사태 정비로 통행을 일정 시간씩 멈추거나(2026년 10월 23일처럼) 폭우 뒤 막힐 때가 있습니다. 낮에 이동하고 그날 고개 상황을 버스 회사에 물어보세요.'),
]
ko_toc = [('t1', '요금'), ('t2', '단독 차량 vs 합승 리무진'), ('t3', '길: 카인레 고개'),
          ('t4', '달랏 – 무이네, 판티엣'), ('t5', '추가 요금과 팁'), ('t6', '예약 연락처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리'), ('thue-xe-o-to-da-lat', '달랏 렌터카: 셀프 드라이브와 기사 포함'),
           ('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 렌터카'), ('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전'),
           ('di-da-lat-bang-gi', '달랏 가는 방법'), ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스')]
ko_src = list(zip(SRC_URLS, [
    'Vietnamtourism – 달랏에서 나트랑 가는 교통 (2026년 12월 1일 요금 확인, 베트남어)',
    'LocalVietnam – 달랏 기사 포함 차량 대여 (2026년 5월 25일 업데이트, 영어)',
    'MIA.vn – 달랏 – 판티엣 버스 회사 TOP (2026년 1월, 베트남어)',
    '뚜오이째(Tuổi Trẻ) – 27C번 국도, 카인레 고개 소식 (2026년 10–11월, 베트남어)',
    '띠엔퐁(Tiền Phong) – 럼동성 28B번 국도 (2026년 7월 1일, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 – 나트랑 차량 대여 2026: 단독 차량, 리무진, 무이네 | LaDo',
     '달랏 – 나트랑 차량 대여 2026 – 단독 차량·합승 리무진 요금, 카인레 고개, 무이네·판티엣 가는 차량',
     '달랏 – 나트랑 차량 대여 2026: 기사 포함 7인승 편도 약 200만–220만 동, 16인승 약 250만–280만 동, 합승 리무진 1석 약 300,000동부터; 카인레 고개로 약 135km; 추가 요금; 무이네행 차량.',
     '<strong>달랏에서 나트랑까지 차량 대여</strong>는 많은 가족과 친구 일행이 고원에서 바다로 이어 가는 방법입니다. 호텔에서 차가 태워 <strong>카인레(Khánh Lê) 고개</strong>를 넘어 '
     '약 <strong>135km</strong>를 2시간 30분–3시간 30분 정도에 갑니다. 이 글은 기사 포함 단독 차량과 합승 리무진의 2026년 요금, 최근 고개 상황, 자주 붙는 추가 요금, 차량 고르는 팁, '
     '그리고 남쪽 바다로 가는 <strong>달랏 – 무이네, 판티엣</strong> 노선까지 정리했습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '기사 포함 7인승 편도 약 200만–220만 동, 16인승 약 250만–280만 동, 합승 리무진 1석 약 300,000동부터; 카인레 고개 135km; 무이네행 차량.'))

from builder import check_links
print('broken:', check_links())
