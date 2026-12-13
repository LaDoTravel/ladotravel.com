"""Bản tiếng Anh + tiếng Hàn của /blog/san-bay-lien-khuong-ve-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026, tools/gen_sanbay.py).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (O_TO, lọc xe có tài xế / đưa đón sân bay); chỉ dịch mô tả và khu vực."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import O_TO, local, pretty

SLUG = 'san-bay-lien-khuong-ve-da-lat'
DATE = '2026-12-13'
VI = '../../../blog/'
SRC = [
    'https://localvietnam.com/lam-dong/dalat/from-airport-to-dalat/',
    'https://www.vietnamtourism.com/vi/di-chuyen-en-a-lat-may-bay-xe-khach-va-cac-tuyen-xe-giuong-n',
    'https://lamdongtours.com/dia-diem-du-lich-da-lat/cong-trinh-kien-truc/san-bay-lien-khuong-da-lat/',
    'https://letsflytravel.vn/may-bay-di-da-lat',
    'https://www.grab.com/vn/blog/driver/grabcar-sanbaylienkhuong/',
    'https://www.grab.com/vn/blog/lienkhuong-dalat/',
    'https://blog.vexere.com/xe-buyt-da-lat/',
    'https://baolamdong.vn/san-bay-lien-khuong-don-chuyen-bay-dau-tien-tro-lai-lam-dong-460234.html',
    'https://dantri.com.vn/thoi-su/sua-xong-duong-bang-san-bay-lien-khuong-hut-khach-den-da-lat-ra-sao-20260820173837427.htm',
    'https://www.momo.vn/blog/san-bay-lien-khuong-da-lat-c101dt908',
]
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=S%C3%A2n+bay+Li%C3%AAn+Kh%C6%B0%C6%A1ng+L%C3%A2m+%C4%90%E1%BB%93ng'


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu đã có, không thì tới bài tiếng Việt (ghi chú ngôn ngữ)."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


ROWS = [r for r in O_TO if 'tài xế' in r[1] or 'sân bay' in r[1]]
AREA = {
    'en': {'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat', 'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lang Biang – Đà Lạt': '달랏 랑비앙 동', 'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars and cars with driver',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Cars with driver, 4, 7 and 16 seats; airport transfers, tours, trips to other provinces',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Day tours, cloud-hunting tours, airport transfers, wedding cars',
    },
    'ko': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Ask for the full price for your flight time before booking. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '예약 전에 항공편 시간 기준 총액을 꼭 물어보세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows):
    h = HEAD[lang]
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % h]
    for name, desc, addr, ph, star, n in rows:
        q = html.escape(name + ' ' + (addr if 'Đà Lạt' in addr else addr + ' Đà Lạt'), quote=True)
        maps = 'https://www.google.com/maps/search/' + re.sub(r'\s+', '+', q)
        if ph:
            contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        else:
            contact = '<a href="%s" rel="noopener nofollow" target="_blank">%s</a>' % (maps, {'en': 'see on Maps', 'ko': '지도에서 보기'}[lang])
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(DESC[lang][name]), html.escape(AREA[lang][addr]), contact, maps,
                      star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    out.append(NOTE[lang])
    return '\n'.join(out)


# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = f'''
<p class="tip">🧭 Part of the guide {e('di-da-lat-bang-gi', 'How to get to Da Lat: flights, sleeper bus, self-drive')}. See also: {e('thue-xe-o-to-da-lat', 'Da Lat car rental with driver')}, {e('thue-xe-da-lat', 'Vehicle rental in Da Lat – every option compared')}, {e('thue-xe-tu-lai-da-lat', 'Self-drive car rental in Da Lat')}.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Address</td><td>Lien Khuong International Airport, Duc Trong commune, Lam Dong (formerly Lien Nghia town, Duc Trong district)</td></tr>
<tr><td>Status</td><td>Reopened on 19 August 2026 after runway and taxiway repairs (closed from 4 March 2026); the old terminal is still in use</td></tr>
<tr><td>Distance to central Da Lat</td><td>About 28–30 km, roughly 35–50 minutes by car</td></tr>
<tr><td>Route</td><td>Lien Khuong – Prenn expressway, then the Prenn Pass into the city (motorbikes are not allowed on the expressway)</td></tr>
<tr><td>Reference prices (one way)</td><td>Pre-booked 4-seat transfer about 250,000–330,000 VND · taxi about 250,000–400,000 VND · Grab, Xanh SM about 250,000–450,000 VND · local bus about 20,000–40,000 VND</td></tr>
<tr><td>Hours</td><td>Pre-booked cars and taxis: according to flight times; bus: daytime only (sources differ, roughly until 18:00–19:00)</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 Directions on Google Maps</a></p>

<h2 id="t2">Lien Khuong Airport to Da Lat: options and prices</h2>
<div class="tblwrap"><table><thead><tr><th>Option (one way)</th><th>Reference price 2026</th><th>Best for</th><th>Source</th></tr></thead><tbody>
<tr><td>Pre-booked transfer (meets you in the hall, drops you at your hotel)</td><td>4-seat about 250,000–330,000 VND; 7-seat about 300,000–390,000 VND; 16-seat about 700,000–900,000 VND – usually including tolls and airport fees</td><td>Families, groups, late arrivals, lots of luggage</td><td>Lam Dong Tours (8/2026), LocalVietnam (5/2026)</td></tr>
<tr><td>Car arranged by your hotel</td><td>About 400,000–600,000 VND</td><td>Not wanting to find a car yourself</td><td>Vietnamtourism (10/2026)</td></tr>
<tr><td>Taxi from the airport rank</td><td>About 250,000–400,000 VND (4-seat), tolls may be added</td><td>No car booked in advance</td><td>LocalVietnam (5/2026), Let's Fly Travel (8/2026)</td></tr>
<tr><td>Grab, Xanh SM (ride-hailing apps)</td><td>About 250,000–290,000 VND + tolls (LocalVietnam); about 350,000–450,000 VND (Vietnamtourism)</td><td>App users who want to know the price upfront</td><td>LocalVietnam (5/2026), Vietnamtourism (10/2026)</td></tr>
<tr><td>Motorbike taxi (xe om)</td><td>About 150,000–200,000 VND</td><td>Solo travellers with little luggage, dry weather</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Bus</td><td>About 20,000–40,000 VND per person</td><td>Solo travellers arriving in daytime with light bags</td><td>LocalVietnam (5/2026), Let's Fly Travel (8/2026)</td></tr>
</tbody></table></div>
<p class="note">Prices are for reference only, compiled from the sources in the table; they vary quite a lot between sources, and peak hours, holidays and late nights usually cost more. Ask whether tolls and airport fees are included before you get in.</p>
<ul><li><strong>A pre-booked transfer</strong> is the least stressful option: the driver waits in the arrivals hall with a name sign and takes you straight to your hotel. Some companies include about 60 minutes of free waiting from the actual landing time (Lam Dong Tours, 8/2026) – ask when booking in case your flight is late.</li>
<li><strong>Taxi:</strong> use the official taxi desk or rank near the arrivals exit, not people approaching you inside the terminal (LocalVietnam, 5/2026). Agree a fixed price or ask for the meter before setting off.</li>
<li><strong>Grab:</strong> since 8 January 2026 Grab has a pickup queue at Lien Khuong Airport; drivers collect passengers at a designated spot under the direction of airport staff (Grab, 1/2026). The airport – Da Lat route has a fixed one-way fare that does not include tolls and airport fees (Grab, 5/2025). Install the app and add a card before you fly.</li></ul>

<h2 id="t3">How far is it, how long does it take, which road?</h2>
<p>The airport is about <strong>28–30 km</strong> from central Da Lat. Cars usually take the <strong>Lien Khuong – Prenn expressway</strong>, then the short <strong>Prenn Pass</strong> into the city; it takes about 35–50 minutes, or about 60–70 minutes by bus because of stops along the way.</p>
<ul><li><strong>Prenn Pass</strong> is the gateway pass and easy compared with other passes around Da Lat; it has reopened after widening and repairs. In the rainy season, drive slowly in late-afternoon fog.</li>
<li><strong>Motorbikes are not allowed on</strong> the Lien Khuong – Prenn expressway (MoMo); if you ride from the airport, follow Highway 20 and read {e('di-deo-doc-da-lat-an-toan', 'how to ride the mountain passes safely')}.</li>
<li>Want to drive yourself from the airport? Many companies offering {e('thue-xe-tu-lai-da-lat', 'self-drive car rental')} deliver cars to the airport – ask about the delivery fee when booking.</li></ul>

<h2 id="t4">Is there an airport bus?</h2>
<p>Many older articles get this wrong. There used to be a Phuong Trang (FUTA) airport bus from the arrivals hall to the city centre; according to LocalVietnam (updated 5/2026) it <strong>stopped running in 2023</strong> and has not resumed. A few other sites still mention a "shuttle" at about 60,000–80,000 VND per person but do not name the operator – ask the information desk in the arrivals hall or your hotel first, and don't count on it.</p>
<ul><li><strong>Regular bus:</strong> the Duc Trong – Da Lat route stops on Highway 20, in front of La 1988 café, about a <strong>1.2 km walk</strong> from the terminal; about 20,000 VND, running until about 18:00 (LocalVietnam, 5/2026). In the other direction, Vexere lists the route starting from 1 Le Thi Hong Gam street, about 5:30–19:00, every 15–30 minutes (1/2026).</li>
<li>Suits solo travellers with light bags arriving in daytime. Dragging a suitcase 1.2 km along the highway is not a good idea – a taxi or Grab is worth the money then.</li>
<li>After the airport reopened, the Lam Dong transport department said it would review airport – city connections and improve bus, taxi and contract-car services (Dan Tri, 8/2026). LaDo will update this page if a new route starts.</li></ul>

<h2 id="t5">From Da Lat to Lien Khuong Airport</h2>
<ol><li><strong>When to leave:</strong> allow about 50 minutes on the road, plus the check-in time your airline requires (for domestic flights, usually arrive about 1.5–2 hours early). Early mornings can be foggy and Prenn Pass gets busy on holidays – leave a little earlier.</li>
<li><strong>Book a car the evening before</strong> if you have an early flight; many transfer services also do the trip to the airport at a similar price.</li>
<li><strong>Checked out early with time to spare?</strong> You can stop at Datanla Falls, Truc Lam Monastery or Pongour Falls on the way (see below) – tell your driver in advance, as private cars are priced by route and time.</li>
<li>Buying local specialities to take home: see {e('dac-san-da-lat-lam-qua', 'Da Lat specialities to take home')} – and remember your airline's cabin-baggage rules for liquids such as wet jams and wine.</li></ol>

<h2 id="t6">Tips for when you land</h2>
<ul><li><strong>Da Lat is much colder than Ho Chi Minh City or a Hanoi summer:</strong> keep a jacket in your cabin bag, especially on evening flights or from December to February. See {e('da-lat-thang-12', 'Da Lat weather in December')}.</li>
<li><strong>Arriving late:</strong> book a car in advance, because there is no bus after 18:00 and fewer taxis wait.</li>
<li><strong>Take a photo of the number plate</strong> and send it to someone if you travel alone in the evening.</li>
<li><strong>Staying outside the centre</strong> (Tuyen Lam, Lang Biang, Cau Dat…): give your address when booking, as fixed prices usually only cover the central area. Choosing a place to stay: {e('o-dau-khi-di-da-lat', 'where to stay in Da Lat')}.</li></ul>

<h2 id="t7">Where to book an airport transfer</h2>
<p>Several Da Lat car-with-driver companies do airport transfers and have good reviews on Google Maps. Call or message on Zalo for a price for your flight time:</p>
''' + table('en', ROWS) + f'''
<p><strong>Taxi:</strong> LaDo does not yet have a list of taxi companies with hotline numbers checked on Google Maps. At the airport, follow the signs to the official taxi rank; or open Google Maps, search "taxi Lien Khuong airport" and choose a company that is open and has many recent reviews.</p>

<h2 id="t8">Stops on the way from the airport</h2>
<ul><li>{e('thac-pongour', 'Pongour Falls')} – the largest tiered waterfall in the area, fairly close to the airport: from Lien Khuong take Highway 20 towards Bao Loc, turn right at about Km 260 and continue about 6–7 km. Good on your departure day or if you arrive early.</li>
<li>{e('thac-da-lat', 'Datanla Falls')} – right by Prenn Pass on the way into the city, with an alpine coaster and cable car.</li>
<li>{e('cap-treo-da-lat-thien-vien-truc-lam', 'Truc Lam Monastery and the cable car')} and {e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')} – near the end of the expressway, a few kilometres off the road.</li>
<li>Planning your first day: {e('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights')}.</li></ul>
'''

en_faq = [
    ('How far is Lien Khuong Airport from Da Lat?', 'About 28–30 km. Cars take the Lien Khuong – Prenn expressway, then the Prenn Pass into the city centre.'),
    ('How long does it take from Lien Khuong Airport to Da Lat?', 'About 35–50 minutes by car, taxi or Grab; about 60–70 minutes by bus because of stops along the way.'),
    ('Which pass does the road from the airport take?', 'Cars use the Lien Khuong – Prenn expressway and the short Prenn Pass at the end to enter the city. Prenn is the gateway pass and easy to drive. Motorbikes are not allowed on the expressway and must use Highway 20.'),
    ('Is there an airport bus from Lien Khuong to Da Lat?', 'The Phuong Trang airport bus stopped in 2023, according to LocalVietnam (5/2026). The Duc Trong – Da Lat bus stops on Highway 20, about a 1.2 km walk from the terminal, costs about 20,000 VND and runs until about 18:00. Ask the airport information desk, as schedules may change.'),
    ('How much is a taxi from Lien Khuong Airport to Da Lat?', 'About 250,000–400,000 VND for a 4-seat car, plus tolls in some cases. Use the official taxi rank near the arrivals exit and agree the price or ask for the meter before leaving.'),
    ('How much is a pre-booked airport transfer?', 'About 250,000–330,000 VND for a 4-seat car, 300,000–390,000 VND for a 7-seat car and 700,000–900,000 VND for a 16-seat van, one way, usually including tolls and airport fees (Lam Dong Tours 8/2026, LocalVietnam 5/2026).'),
    ('Can I book a Grab at Lien Khuong Airport?', 'Yes. Since 8 January 2026 Grab has a pickup queue at Lien Khuong Airport, with drivers collecting passengers at a designated spot. The airport – Da Lat fare is fixed and does not include tolls or airport fees.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Options and prices'), ('t3', 'Distance, time and route'), ('t4', 'Is there an airport bus?'),
          ('t5', 'From Da Lat to the airport'), ('t6', 'Tips for when you land'), ('t7', 'Where to book a transfer'), ('t8', 'Stops on the way')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat: flights, sleeper bus, self-drive'), ('thue-xe-o-to-da-lat', 'Da Lat car rental: self-drive and with driver'),
           ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat')]
en_src = list(zip(SRC, [
    'LocalVietnam – From Airport to Dalat (updated 28 May 2026)',
    'Vietnamtourism – Getting to Da Lat (updated 1 Oct 2026, in Vietnamese)',
    'Lam Dong Tours – Lien Khuong Airport 2026 (transfer prices checked 22 Aug 2026, in Vietnamese)',
    "Let's Fly Travel – Flights to Da Lat (22 Aug 2026, in Vietnamese)",
    'Grab – Pickup queue at Lien Khuong Airport (8 Jan 2026, in Vietnamese)',
    'Grab – GrabCar fixed route Lien Khuong – Da Lat (updated 29 May 2025, in Vietnamese)',
    'Vexere – Da Lat buses 2026 (Jan 2026, in Vietnamese)',
    'Bao Lam Dong – Lien Khuong welcomes its first flight after reopening (19 Aug 2026, in Vietnamese)',
    'Dan Tri – Runway repaired: how Lien Khuong is drawing visitors to Da Lat (20 Aug 2026, in Vietnamese)',
    'MoMo – About Lien Khuong Airport (in Vietnamese)']))

make('en', SLUG, DATE,
     'Lien Khuong Airport to Da Lat 2026: distance, taxi, Grab, bus | LaDo',
     'Lien Khuong Airport to Da Lat 2026 – how far, how long, which road; taxi, Grab, transfers and bus prices',
     'Lien Khuong Airport to Da Lat 2026: about 30 km, 35–50 minutes via the Lien Khuong – Prenn expressway; 4-seat transfer about 250,000–330,000 VND, taxi about 250,000–400,000 VND, Grab pickup queue, limited buses.',
     '<strong>Lien Khuong Airport</strong> is about <strong>30 km</strong> from Da Lat, roughly <strong>35–50 minutes</strong> by car via the Lien Khuong – Prenn expressway. '
     'The airport is in Duc Trong commune (Lam Dong) and has been receiving passengers again since <strong>19 August 2026</strong> after more than five months of runway repairs. This guide compares pre-booked transfers, '
     'taxis, Grab and the bus: 2026 prices, where to get picked up, which road you take, and when to leave Da Lat for your flight home.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'About 30 km, 35–50 minutes; pre-booked transfers, taxi, Grab and bus prices 2026, and when to leave for your flight.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = f'''
<p class="tip">🧭 {k('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 슬리핑 버스, 직접 운전')} 가이드의 일부입니다. 함께 보기: {k('thue-xe-o-to-da-lat', '달랏 기사 포함 차량 대여')}, {k('thue-xe-da-lat', '달랏 차량 대여 – 종류별 비교')}, {k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 렌터카')}. 한국에서 출발한다면 {k('dalat-direct-flight-korea', '한국–달랏 직항 안내')}도 참고하세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>주소</td><td>리엔크엉(Liên Khương) 국제공항, 람동성 득쫑(Đức Trọng) 사 (옛 득쫑현 리엔응이아 읍)</td></tr>
<tr><td>운영 상황</td><td>활주로·유도로 보수(2026년 3월 4일부터 폐쇄)를 마치고 2026년 8월 19일부터 운영 재개; 기존 터미널을 그대로 사용</td></tr>
<tr><td>달랏 시내까지</td><td>약 28–30km, 차로 약 35–50분</td></tr>
<tr><td>경로</td><td>리엔크엉–쁘렌(Prenn) 고속도로 후 쁘렌 고개를 넘어 시내로 (고속도로는 오토바이 통행 금지)</td></tr>
<tr><td>참고 요금 (편도)</td><td>사전 예약 픽업 4인승 약 250,000–330,000동 · 택시 약 250,000–400,000동 · 그랩(Grab), 싼SM(Xanh SM) 약 250,000–450,000동 · 버스 약 20,000–40,000동</td></tr>
<tr><td>운행 시간</td><td>예약 차량·택시: 항공편 시간에 맞춤; 버스: 낮에만 운행 (자료마다 다르며 대략 18:00–19:00까지)</td></tr>
</tbody></table></div>
<p><a href="{MAPS}" target="_blank" rel="noopener">📍 구글 지도 길찾기</a></p>

<h2 id="t2">리엔크엉 공항에서 달랏 가는 방법과 요금</h2>
<div class="tblwrap"><table><thead><tr><th>이동 방법 (편도)</th><th>2026년 참고 요금</th><th>이런 분께</th><th>출처</th></tr></thead><tbody>
<tr><td>사전 예약 픽업 (로비에서 대기, 호텔까지)</td><td>4인승 약 250,000–330,000동; 7인승 약 300,000–390,000동; 16인승 약 700,000–900,000동 – 보통 통행료·공항 요금 포함</td><td>가족, 단체, 늦은 도착, 짐이 많을 때</td><td>Lam Dong Tours (2026.8), LocalVietnam (2026.5)</td></tr>
<tr><td>호텔에서 잡아 주는 차량</td><td>약 400,000–600,000동</td><td>직접 차를 찾기 번거로울 때</td><td>Vietnamtourism (2026.10)</td></tr>
<tr><td>공항 택시 승강장</td><td>약 250,000–400,000동 (4인승), 통행료 별도일 수 있음</td><td>미리 차를 예약하지 않았을 때</td><td>LocalVietnam (2026.5), Let's Fly Travel (2026.8)</td></tr>
<tr><td>그랩, 싼SM (차량 호출 앱)</td><td>약 250,000–290,000동 + 통행료 (LocalVietnam); 약 350,000–450,000동 (Vietnamtourism)</td><td>앱에 익숙하고 요금을 미리 알고 싶을 때</td><td>LocalVietnam (2026.5), Vietnamtourism (2026.10)</td></tr>
<tr><td>오토바이 택시 (쌔옴)</td><td>약 150,000–200,000동</td><td>혼자, 짐이 적고 날씨가 맑을 때</td><td>Let's Fly Travel (2026.8)</td></tr>
<tr><td>버스</td><td>1인 약 20,000–40,000동</td><td>혼자, 낮에 도착하고 짐이 적을 때</td><td>LocalVietnam (2026.5), Let's Fly Travel (2026.8)</td></tr>
</tbody></table></div>
<p class="note">요금은 표의 출처를 모은 참고용이며 자료마다 차이가 큽니다. 출퇴근 시간, 명절·연휴, 심야에는 보통 더 비쌉니다. 탑승 전에 통행료와 공항 요금이 포함되었는지 꼭 물어보세요.</p>
<ul><li><strong>사전 예약 픽업</strong>이 가장 마음 편합니다. 기사가 도착 로비에서 이름판을 들고 기다렸다가 호텔까지 바로 데려다줍니다. 실제 착륙 시각부터 약 60분 무료 대기를 해 주는 곳도 있으니(Lam Dong Tours, 2026.8) 항공편 지연에 대비해 예약할 때 확인하세요.</li>
<li><strong>택시:</strong> 도착 로비 출구 근처의 공식 택시 카운터나 승강장을 이용하고, 터미널 안에서 호객하는 사람은 따라가지 마세요(LocalVietnam, 2026.5). 출발 전에 정액 요금을 정하거나 미터기를 켜 달라고 하세요.</li>
<li><strong>그랩:</strong> 2026년 1월 8일부터 리엔크엉 공항에 그랩 대기 구역이 생겼고, 기사는 공항 안내 직원의 안내에 따라 지정된 장소에서 승객을 태웁니다(Grab, 2026.1). 공항–달랏 구간은 편도 고정 요금이며 통행료와 공항 요금은 별도입니다(Grab, 2025.5). 출발 전에 앱을 설치하고 카드를 등록해 두세요.</li></ul>

<h2 id="t3">거리, 소요 시간, 경로</h2>
<p>공항은 달랏 시내에서 약 <strong>28–30km</strong> 떨어져 있습니다. 차량은 보통 <strong>리엔크엉–쁘렌 고속도로</strong>를 타고, 고속도로가 끝나면 짧은 <strong>쁘렌 고개</strong>를 넘어 시내로 들어갑니다. 약 35–50분 걸리며, 버스는 중간 정차 때문에 약 60–70분 걸립니다.</p>
<ul><li><strong>쁘렌 고개</strong>는 달랏의 관문 고개로, 다른 고개보다 운전하기 쉽고 확장·보수 공사를 마치고 개통되었습니다. 우기에는 늦은 오후 안개가 끼니 천천히 운전하세요.</li>
<li>리엔크엉–쁘렌 고속도로는 <strong>오토바이 통행 금지</strong>입니다(MoMo). 공항에서 오토바이로 간다면 20번 국도를 이용하고 {k('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전 요령')}을 꼭 읽어 보세요.</li>
<li>공항에서 직접 운전하고 싶다면 {k('thue-xe-tu-lai-da-lat', '셀프 드라이브 렌터카')} 업체 중 공항으로 차를 가져다주는 곳이 많습니다 – 예약할 때 배차 요금을 물어보세요.</li></ul>

<h2 id="t4">공항버스가 있나요?</h2>
<p>오래된 글에서 자주 틀리는 부분입니다. 예전에는 프엉짱(Phương Trang, FUTA) 공항버스가 도착 로비에서 시내까지 운행했지만, LocalVietnam(2026년 5월 업데이트)에 따르면 <strong>2023년에 운행을 중단</strong>했고 아직 재개하지 않았습니다. 일부 사이트에는 1인 약 60,000–80,000동의 "셔틀"이 있다고 나오지만 운영사 이름이 없으니, 도착 로비 안내 데스크나 호텔에 먼저 물어보고 이 차량에 기대지 마세요.</p>
<ul><li><strong>일반 버스:</strong> 득쫑–달랏 노선 버스가 20번 국도의 라 1988(La 1988) 카페 앞에 정차하며, 터미널에서 <strong>걸어서 약 1.2km</strong>입니다. 요금 약 20,000동, 약 18:00까지 운행합니다(LocalVietnam, 2026.5). 달랏에서 출발하는 방향은 Vexere에 따르면 레티홍검(Lê Thị Hồng Gấm) 거리 1번지에서 약 5:30–19:00, 15–30분 간격으로 출발합니다(2026.1).</li>
<li>낮에 도착하고 짐이 적은 1인 여행자에게 맞습니다. 국도를 따라 캐리어를 끌고 1.2km를 걷는 것은 권하지 않으며, 그럴 때는 택시나 그랩이 낫습니다.</li>
<li>공항 재개 후 람동성 교통 당국은 공항–달랏 시내 연결을 점검하고 버스, 택시, 계약 차량의 서비스 질을 높이겠다고 밝혔습니다(Dân Trí, 2026.8). 새 노선이 생기면 LaDo가 업데이트하겠습니다.</li></ul>

<h2 id="t5">달랏에서 리엔크엉 공항 가기</h2>
<ol><li><strong>출발 시간:</strong> 이동 시간 약 50분에 항공사가 요구하는 수속 시간을 더하세요(국내선은 보통 약 1.5–2시간 전 도착 권장). 이른 아침에는 안개가 끼고 연휴에는 쁘렌 고개가 붐비니 조금 일찍 출발하세요.</li>
<li><strong>이른 비행기라면 전날 저녁에 차량을 예약</strong>하세요. 많은 픽업 업체가 공항으로 가는 편도도 비슷한 요금에 운행합니다.</li>
<li><strong>체크아웃 후 시간이 남는다면</strong> 가는 길에 다딴라 폭포, 쭉럼 선원, 퐁구어 폭포에 들를 수 있습니다(아래 참고). 전용 차량은 경로와 시간으로 요금을 정하니 기사에게 미리 알려 주세요.</li>
<li>기념품으로 특산품을 산다면 {k('dac-san-da-lat-lam-qua', '달랏 특산품 선물')}을 참고하고, 잼(물기 있는 것)이나 와인 같은 액체류의 기내 반입 규정을 확인하세요.</li></ol>

<h2 id="t6">도착했을 때 알아 둘 점</h2>
<ul><li><strong>달랏은 호찌민시나 여름의 하노이보다 훨씬 춥습니다:</strong> 특히 저녁 비행기나 12–2월에는 기내 가방에 외투를 챙기세요. {k('da-lat-thang-12', '12월 달랏 날씨')} 참고.</li>
<li><strong>늦게 도착한다면:</strong> 18:00 이후에는 버스가 없고 대기 택시도 적으니 차량을 미리 예약하세요.</li>
<li>저녁에 혼자 이동한다면 <strong>차량 번호판을 사진으로 찍어</strong> 가족에게 보내 두세요.</li>
<li><strong>시내에서 먼 곳에 묵는다면</strong>(뚜옌럼, 랑비앙, 껌닷 등) 예약할 때 주소를 알려 주세요. 정액 요금은 보통 시내 중심까지만 해당됩니다. 숙소 고르기: {k('o-dau-khi-di-da-lat', '달랏 숙소 지역 고르기')}.</li></ul>

<h2 id="t7">공항 픽업 예약할 곳</h2>
<p>달랏의 기사 포함 차량 업체 몇 곳이 공항 픽업을 하며 구글 지도 평가가 좋습니다. 항공편 시간을 알려 주고 전화나 잘로로 요금을 문의하세요:</p>
''' + table('ko', ROWS) + f'''
<p><strong>택시:</strong> LaDo는 아직 구글 지도에서 대표번호를 확인한 택시 회사 목록이 없습니다. 공항에서는 안내 표지를 따라 공식 택시 승강장으로 가거나, 구글 지도에서 "taxi sân bay Liên Khương"을 검색해 영업 중이고 최근 리뷰가 많은 회사를 고르세요.</p>

<h2 id="t8">공항에서 오는 길에 들를 곳</h2>
<ul><li>{k('thac-pongour', '퐁구어(Pongour) 폭포')} – 이 지역에서 가장 큰 계단식 폭포로 공항에서 꽤 가깝습니다. 리엔크엉에서 20번 국도를 따라 바오록 방향으로 가다 약 Km 260 지점에서 우회전해 약 6–7km 더 갑니다. 출국하는 날이나 일찍 도착한 날에 좋습니다.</li>
<li>{k('thac-da-lat', '다딴라(Datanla) 폭포')} – 시내로 들어가는 쁘렌 고개 바로 옆에 있으며 알파인 코스터와 케이블카가 있습니다.</li>
<li>{k('cap-treo-da-lat-thien-vien-truc-lam', '쭉럼 선원과 케이블카')}, {k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')} – 고속도로 끝 무렵에서 몇 km만 들어가면 됩니다.</li>
<li>첫날 계획 세우기: {k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정')}.</li></ul>
'''

ko_faq = [
    ('리엔크엉 공항에서 달랏까지 몇 km인가요?', '약 28–30km입니다. 차량은 리엔크엉–쁘렌 고속도로를 타고 쁘렌 고개를 넘어 시내 중심으로 들어갑니다.'),
    ('리엔크엉 공항에서 달랏까지 얼마나 걸리나요?', '자동차, 택시, 그랩으로 약 35–50분, 버스는 중간 정차 때문에 약 60–70분 걸립니다.'),
    ('공항에서 달랏으로 가는 길은 어느 고개를 지나나요?', '차량은 리엔크엉–쁘렌 고속도로를 이용하고 끝에서 짧은 쁘렌 고개를 넘어 시내로 들어갑니다. 쁘렌 고개는 관문 고개로 운전하기 쉽습니다. 오토바이는 고속도로를 이용할 수 없어 20번 국도로 가야 합니다.'),
    ('리엔크엉 공항에서 달랏 가는 공항버스가 있나요?', 'LocalVietnam(2026.5)에 따르면 프엉짱 공항버스는 2023년에 운행을 중단했습니다. 득쫑–달랏 노선 버스가 터미널에서 걸어서 약 1.2km 떨어진 20번 국도에 정차하며, 요금은 약 20,000동, 약 18:00까지 운행합니다. 일정이 바뀔 수 있으니 공항 안내 데스크에 물어보세요.'),
    ('리엔크엉 공항에서 달랏까지 택시비는 얼마인가요?', '4인승 기준 약 250,000–400,000동이며 통행료가 추가될 수 있습니다. 도착 로비 출구 근처의 공식 택시 승강장을 이용하고, 출발 전에 요금을 정하거나 미터기를 켜 달라고 하세요.'),
    ('공항 픽업을 미리 예약하면 얼마인가요?', '편도 기준 4인승 약 250,000–330,000동, 7인승 약 300,000–390,000동, 16인승 약 700,000–900,000동이며 보통 통행료와 공항 요금이 포함됩니다(Lam Dong Tours 2026.8, LocalVietnam 2026.5).'),
    ('리엔크엉 공항에서 그랩을 부를 수 있나요?', '네. 2026년 1월 8일부터 리엔크엉 공항에 그랩 대기 구역이 있고, 기사가 지정된 장소에서 승객을 태웁니다. 공항–달랏 요금은 고정 요금이며 통행료와 공항 요금은 별도입니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '이동 방법과 요금'), ('t3', '거리, 시간, 경로'), ('t4', '공항버스가 있나요?'),
          ('t5', '달랏에서 공항 가기'), ('t6', '도착했을 때 알아 둘 점'), ('t7', '공항 픽업 예약할 곳'), ('t8', '오는 길에 들를 곳')]
ko_more = [('dalat-direct-flight-korea', '한국–달랏 직항 안내'), ('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 슬리핑 버스, 직접 운전'),
           ('thue-xe-o-to-da-lat', '달랏 차량 대여: 셀프 드라이브와 기사 포함'), ('thue-xe-may-da-lat', '달랏 오토바이 대여'),
           ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정')]
ko_src = list(zip(SRC, [
    'LocalVietnam – 공항에서 달랏 가기 (2026년 5월 28일 업데이트, 영어)',
    'Vietnamtourism – 달랏 가는 방법 (2026년 10월 1일 업데이트, 베트남어)',
    'Lam Dong Tours – 리엔크엉 공항 2026 (픽업 요금 2026년 8월 22일 확인, 베트남어)',
    "Let's Fly Travel – 달랏 항공편 (2026년 8월 22일, 베트남어)",
    'Grab – 리엔크엉 공항 그랩 대기 구역 (2026년 1월 8일, 베트남어)',
    'Grab – 리엔크엉–달랏 고정 요금 GrabCar (2025년 5월 29일 업데이트, 베트남어)',
    'Vexere – 2026년 달랏 버스 (2026년 1월, 베트남어)',
    '람동 신문 – 리엔크엉 공항 운영 재개 첫 항공편 (2026년 8월 19일, 베트남어)',
    'Dân Trí – 활주로 보수 후 리엔크엉 공항 (2026년 8월 20일, 베트남어)',
    'MoMo – 리엔크엉 공항 정보 (베트남어)']))

make('ko', SLUG, DATE,
     '리엔크엉 공항에서 달랏 가기 2026: 거리, 택시, 그랩, 버스 | LaDo',
     '리엔크엉 공항에서 달랏 가기 2026 – 거리, 소요 시간, 경로; 택시·그랩·픽업·버스 요금',
     '리엔크엉 공항에서 달랏까지 약 30km, 리엔크엉–쁘렌 고속도로로 35–50분; 4인승 픽업 약 250,000–330,000동, 택시 약 250,000–400,000동, 그랩 대기 구역, 버스는 운행이 적음.',
     '<strong>리엔크엉(Liên Khương) 공항</strong>은 달랏에서 약 <strong>30km</strong> 떨어져 있으며, 리엔크엉–쁘렌 고속도로로 차로 약 <strong>35–50분</strong> 걸립니다. '
     '공항은 람동성 득쫑 사에 있으며, 5개월 넘는 활주로 보수를 마치고 <strong>2026년 8월 19일</strong>부터 다시 승객을 받고 있습니다. 이 글에서는 사전 예약 픽업, '
     '택시, 그랩, 버스를 비교합니다: 2026년 요금, 타는 곳, 경로, 그리고 귀국할 때 달랏에서 몇 시에 출발해야 하는지까지 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '약 30km, 35–50분; 2026년 공항 픽업·택시·그랩·버스 요금과 귀국 시 출발 시간.'))

from builder import check_links
print('broken:', check_links())
