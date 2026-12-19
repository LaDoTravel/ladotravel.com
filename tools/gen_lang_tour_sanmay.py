"""Bản tiếng Anh + tiếng Hàn của /blog/tour-san-may-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 19/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TOUR[:3]); chỉ dịch mô tả và khu vực.
Hàm table() chép từ gen_lang_tour1ngay.py (không import để tránh chạy lại tệp đó)."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

SLUG = 'tour-san-may-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
MAP = 'https://www.google.com/maps/search/?api=1&query=Thi%C3%AAn+%C4%91%C6%B0%E1%BB%9Dng+s%C4%83n+m%C3%A2y+C%E1%BA%A7u+%C4%90%E1%BA%A5t+L%C3%A2m+%C4%90%E1%BB%93ng'


def L(lang, slug, text, anchor=''):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


AREA = {
    'en': {'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat', 'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lang Biang – Đà Lạt': '달랏 랑비앙 동', 'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Da Lat day tours, cloud-hunting tours, airport transfers',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Private car with driver – go cloud hunting at the time you choose, 4–16 seats',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Cars with driver or self-drive for groups planning their own morning',
    },
    'ko': {
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '달랏 1일 투어, 운해 투어, 공항 픽업',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '원하는 시간에 운해 보러 가는 기사 포함 전용 차량, 4–16인승',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '아침 일정을 직접 짜는 단체용 기사 포함 또는 셀프 드라이브 차량',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Ask for the itinerary, full price and what is included before booking. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '예약 전에 일정, 총액, 포함 내역을 꼭 물어보세요. '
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


SRC = [
    'https://www.dulichdalat.city/tour-da-lat/tour-san-may-da-lat-don-binh-minh-cuc-chill.html',
    'https://latour.vn/tour/tour-san-may-don-binh-minh-da-lat-374.html',
    'https://agotourist.com/tours/tour-san-may-da-lat/',
    'https://hoadalattravel.vn/dia-diem-du-lich/cau-go-san-may-da-lat/',
    'https://tgroup.vn/service/thien-duong-san-may-cau-dat-da-lat',
    'https://www.expedia.com/things-to-do/cloud-hunting-and-the-glow-of-dawn-in-da-lat.a50033712.activity-details',
    'https://www.pelago.com/vi/activity/pr7333ded-da-lat-2-days-1-night-tour-camping-chasing-the-sea-of-cloud-my-son',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''<p class="tip">🧭 Part of the guide {e('tour-da-lat-1-ngay', 'One-day Da Lat tours – city tour, countryside, cloud hunting')}. See also: {e('san-may-da-lat', 'cloud hunting in Da Lat on your own')}, {e('doi-che-cau-dat', 'Cau Dat tea hills')}, {e('thue-xe-o-to-da-lat', 'car with driver')}. 📞 Want to call now? See <a href="#t10">tour operators and private cars with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Group tour price</td><td>About 200,000–450,000 VND per adult (prices posted by operators, Nov–Dec 2026, usually excluding VAT)</td></tr>
<tr><td>Private car, return trip</td><td>About 700,000 VND (4 seats) – 800,000 VND (7 seats) – 1,100,000 VND (16 seats), excluding tickets and guide (one operator, November 2026)</td></tr>
<tr><td>Pickup – return</td><td>Pickup about 4:00–4:30 at your hotel or a central meeting point; back about 8:00–11:00 depending on the package</td></tr>
<tr><td>Usual cloud-watching spot</td><td>The wooden "cloud bridge" / "cloud-hunting paradise" in the Cau Dat tea hills, Xuan Truong ward – Da Lat (before 2025: Tram Hanh and Xuan Truong communes) – <a href="{MAP}" target="_blank" rel="noopener">📍 Directions on Google Maps</a></td></tr>
<tr><td>From the centre</td><td>About 23–27 km, roughly 50 minutes by car</td></tr>
<tr><td>Time needed</td><td>The whole morning (4:00–11:00); rest or see other places in the afternoon</td></tr>
<tr><td>Best chance of clouds</td><td>Possible all year; most likely on a morning after a night of rain, in the change of seasons and in the cool months of November–February. No operator guarantees clouds</td></tr>
<tr><td>Weather at dawn</td><td>Very cold, often about 12–16°C</td></tr>
</tbody></table></div>
<p class="note">Prices in this guide come from the operators' own pages (listed under Sources) and are for comparison only. They change with the season, holidays and group size – check again when you book.</p>

<h2 id="t2">Da Lat cloud hunting tour prices 2026</h2>
<p>Five morning cloud-hunting packages LaDo looked at (all go to the Cau Dat area):</p>
<div class="tblwrap"><table><thead><tr><th>Package (source)</th><th>Adult price</th><th>Stops</th><th>Back at</th></tr></thead><tbody>
<tr><td>Short package (Dalat Holiday)</td><td>200,000 VND; 250,000 VND with breakfast</td><td>Cau Dat clouds, tea hills, wind turbine field, wind-dried persimmon garden</td><td>About 8:00–10:00</td></tr>
<tr><td>Full-morning package (Latour)</td><td>400,000 VND, excluding 8% VAT</td><td>Wooden cloud bridge, tea hills, persimmon garden, strawberry garden (in season), Loi Cua Gio café</td><td>About 11:00</td></tr>
<tr><td>Sunrise tour (Hoa Dalat Travel)</td><td>400,000 VND, including service, guide, tickets and transport</td><td>Cau Dat wooden cloud bridge and other morning stops</td><td>Morning</td></tr>
<tr><td>Group tour (AGO Tourist, Nov 2026 price)</td><td>450,000 VND, no deposit needed</td><td>Wooden cloud bridge, tea hills and wind turbines, persimmon garden, strawberry garden, Loi Cua Gio café</td><td>About 11:00</td></tr>
<tr><td>English-language tour (Vinadu, sold on Expedia)</td><td>About 29 USD, non-refundable</td><td>Cau Dat cloud-hunting paradise, tea hills, strawberry garden, persimmon garden, Loi Cua Gio café</td><td>About 10:00–11:00</td></tr>
</tbody></table></div>
<p><strong>Why the difference?</strong> Cheap packages usually come back early with fewer stops; pricier ones add a strawberry garden and a café, with a guide all morning. Compare packages with <em>the same number of stops</em> and check whether entry to the cloud-watching area is included.</p>

<h2 id="t3">Morning cloud hunting tour itinerary</h2>
<p>A sample itinerary combined from the packages above (the order can change on the day):</p>
<ul><li><strong>4:00–4:30:</strong> pickup at your hotel or a central meeting point.</li>
<li><strong>5:00–5:30:</strong> arrive at the Cau Dat cloud-watching area and wait for sunrise. The sea of clouds usually lasts only about an hour before it melts in the sun.</li>
<li><strong>6:30–7:00:</strong> Cau Dat tea hills and the wind turbine field – see {e('doi-che-cau-dat', 'Cau Dat tea hills')}.</li>
<li><strong>7:00–8:30:</strong> wind-dried persimmon garden (persimmon season is around the end of the year), tea.</li>
<li><strong>9:00:</strong> strawberry garden (in season) – see {e('vuon-dau-tay-da-lat', 'Da Lat strawberry gardens')}.</li>
<li><strong>10:00:</strong> a café with a view (drinks at your own cost).</li>
<li><strong>11:00:</strong> back at your hotel.</li></ul>
<p>To make a full day of it, pair the cloud-hunting morning with an afternoon in the city – full-day options are in {e('tour-da-lat-1-ngay', 'one-day Da Lat tours')}.</p>

<h2 id="t4">What's included, children's prices</h2>
<ul><li><strong>Usually included:</strong> transport, a guide (or someone to help with photos), entry to the cloud-watching area and gardens on the programme, bottled water.</li>
<li><strong>Usually not included:</strong> breakfast (except packages with breakfast), café drinks, costume rental for photos, shopping, VAT.</li>
<li><strong>Children's prices (examples):</strong> one operator is free for children under 1 m, 50% from 1 m to under 1.2 m, and full price from 1.2 m; another is free under 5 (sharing a seat with parents) and 150,000 VND for ages 5–9; another lists 200,000 VND per child. The English tour on Expedia lists infants sitting on an adult's lap.</li></ul>
<p>Young children must get up at 3:30–4:00 and stand the cold on the hills – think twice with children under 5, and bring a light blanket and warm clothes.</p>

<h2 id="t5">What if there are no clouds? Cancellation</h2>
<p>A sea of clouds is a natural phenomenon and <strong>no operator guarantees it</strong>. None of the pages LaDo read has a refund policy for "went but saw no clouds" – clouds are a bonus, and sunrise over the tea hills is still beautiful.</p>
<ul><li><strong>Bad weather:</strong> one operator (AGO Tourist) says that in heavy rain, storms or thick fog it will move you to the next morning free of charge or cancel and refund 100% of the deposit.</li>
<li><strong>Cancelling (example: Latour):</strong> 15 days or more before – no fee; 7–14 days – 30%; 3–6 days – 50%; within 48 hours – 100%. In force majeure (storms, epidemics, blocked roads) both sides agree on another date.</li>
<li>Tours sold on international sites may be <strong>non-refundable</strong> – read carefully before paying.</li></ul>
<p><strong>Tip:</strong> book the cloud tour for the morning of day 2 of your trip so you have a spare day; check the forecast the night before – light rain overnight and a still morning are good signs (details in {e('san-may-da-lat', 'cloud hunting in Da Lat')}).</p>

<h2 id="t6">Group tour, private car or on your own?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Group tour</th><th>Private car with driver</th><th>Your own motorbike</th></tr></thead><tbody>
<tr><td>Cost</td><td>About 200,000–450,000 VND per person, usually including tickets</td><td>About 700,000–1,100,000 VND per car return, tickets extra</td><td>Bike rental + tickets</td></tr>
<tr><td>Pros</td><td>Cheap for 1–3 people, no riding dark roads</td><td>Choose your stops and stay longer where you like; not expensive split among 4–7 people</td><td>Flexible, pick a quiet hill</td></tr>
<tr><td>Watch out</td><td>Group schedule, stops at cafés and gardens on the programme</td><td>Book the car the evening before</td><td>Dark mountain roads with fog at 4 a.m.; very cold</td></tr>
</tbody></table></div>
<p>Going on your own: see {e('thue-xe-may-da-lat', 'motorbike rental in Da Lat')} and {e('di-deo-doc-da-lat-an-toan', 'riding mountain passes safely')}. Entry to cloud-watching areas when you go alone ranges, according to various sources, from a few tens of thousands to about 150,000 VND per person depending on the area – <strong>no official information</strong>, and many areas charge via a drink. For free cloud hunting closer to the centre: {e('doi-da-phu-da-lat', 'Da Phu hill')}, {e('doi-thien-phuc-duc-da-lat', 'Thien Phuc Duc hill')}.</p>

<h2 id="t7">Overnight camping and cloud hunting tour</h2>
<p>Besides morning tours, there are tours where you sleep in a tent on a hill for sunset, stars and morning clouds. One example sold on Pelago: from about <strong>2,327,500 VND</strong>, camping on a hill near Langbiang Mountain and Golden Lake (Lac Duong area); includes tent, camping gear, a barbecue dinner, breakfast, photos and a self-ridden motorbike up the hill. Not included if you don't ride yourself: a motorbike with a driver (about 300,000 VND per person per trip) or a car (about 500,000 VND per person per trip).</p>
<ul><li>Only camp in <strong>serviced areas where camping is allowed</strong>; never camp on your own in the pine forest.</li>
<li>The dry season (about December–April) is the peak forest-fire risk: use fire only where the campsite allows and put it out completely; ask the operator first.</li>
<li>Nights on the hills can drop below 10°C in the cold season – ask whether sleeping bags and thick blankets are provided. See also {e('nui-langbiang-da-lat', 'Langbiang Mountain')}.</li></ul>

<h2 id="t8">How to choose a reliable cloud hunting tour</h2>
<ol><li><strong>Ask which cloud-watching spot</strong> (Cau Dat wooden bridge, a ticketed cloud area, or a café) – many places share the name "cloud-hunting paradise".</li>
<li><strong>Are entry tickets and VAT included</strong>, and is breakfast included?</li>
<li><strong>Hotel pickup or meeting point</strong>; is there a surcharge for hotels far from the centre?</li>
<li><strong>Policy for rain and thick fog</strong>: change of date or refund of the deposit.</li>
<li><strong>Read recent reviews</strong> on Google Maps (sort by "Newest"), looking at comments on punctual pickup, the vehicle and the guide.</li>
<li><strong>Don't pay the full amount in advance</strong> to unfamiliar sites or accounts; some operators take only a 50% deposit or let you pay after a group tour.</li></ol>

<h2 id="t9">What to wear and bring</h2>
<ul><li>A thick jacket or waterproof windbreaker, a beanie, gloves, a scarf.</li>
<li>Shoes with good grip – paths on the hills are wet with dew and slippery.</li>
<li>A thin raincoat, a power bank, a little cash for drinks and breakfast.</li>
<li>Sleep early and pack the night before – group vans usually don't wait long.</li></ul>

<h2 id="t10">Tour operators and private cars in Da Lat</h2>
<p>The businesses below have Google Maps pages with many good reviews; the first is noted for cloud-hunting tours, the other two rent cars with drivers so you can go cloud hunting at the time you choose. Call to ask about the itinerary and price before booking.</p>
''' + table('en', TOUR[:3]) + '''
<p>To find more: open Google Maps, search "tour săn mây Đà Lạt" (Da Lat cloud hunting tour), pick places with many recent reviews and read the newest comments carefully.</p>
'''

en_faq = [
    ('How much is a cloud hunting tour in Da Lat?', 'A morning group tour costs about 200,000–450,000 VND per adult based on prices posted by operators in November–December 2026, usually including transport, guide, entry to the cloud-watching area and bottled water, but not breakfast, drinks or VAT. A private car for the return trip is about 700,000–1,100,000 VND per car, tickets extra.'),
    ('Where does a Da Lat cloud hunting tour go, and when does it end?', 'A cloud tour is really a morning tour: pickup about 4:00–4:30, clouds at Cau Dat at 5:00–5:30, then tea hills, the wind turbine field, a wind-dried persimmon garden, a strawberry garden (in season) and a café; back about 8:00–11:00. For a full day, add a city tour in the afternoon.'),
    ('What is the cheapest cloud hunting tour?', 'The cheapest short package LaDo found is about 200,000 VND per person (250,000 VND with breakfast), visiting the Cau Dat clouds, tea hills and a persimmon garden and returning early. Cheaper packages usually have fewer stops – compare the same number of stops and check whether tickets are included.'),
    ('How do I choose a reliable cloud hunting tour?', 'Ask which cloud-watching spot, whether tickets and VAT are included, where pickup is, and the policy for rain or thick fog; read the newest reviews on Google Maps; don\'t pay the full amount in advance to an unfamiliar account.'),
    ('Do I get a refund if there are no clouds?', 'Usually not, because the sea of clouds is natural and no operator guarantees it. Some operators move you to the next morning or refund the deposit in heavy rain, storms or thick fog – ask before booking.'),
    ('How much is an overnight camping and cloud hunting tour?', 'One example, a 2-day 1-night tour sold on Pelago, starts from about 2,327,500 VND, camping on a hill near Langbiang Mountain, with tent, barbecue dinner, breakfast and a self-ridden motorbike; if you don\'t ride yourself, add about 300,000 VND (motorbike with driver) or 500,000 VND (car) per person per trip.'),
    ('Can children join a cloud hunting tour, and how are they charged?', 'Yes, but they must get up very early and stand temperatures of 12–16°C. Examples: one operator is free for children under 1 m and 50% from 1 m to under 1.2 m; another is free under 5 and 150,000 VND for ages 5–9.'),
    ('Should I take a tour or go on my own?', 'For 1–3 people not used to dark mountain roads, a group tour is cheaper and safer. Groups of 4–7 should hire a private car with driver. Riding your own motorbike is flexible but means mountain roads at 4 a.m. in fog and real cold.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Cloud hunting tour prices 2026'), ('t3', 'Morning itinerary'), ('t4', "What's included, children's prices"),
          ('t5', 'No clouds? Cancellation'), ('t6', 'Group tour, private car or on your own?'), ('t7', 'Overnight camping tour'),
          ('t8', 'Choosing a reliable tour'), ('t9', 'What to wear and bring'), ('t10', 'Tour operators and private cars')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('san-may-da-lat', 'Cloud hunting in Da Lat: where, when, what to wear'),
           ('doi-che-cau-dat', 'Cau Dat tea hills'), ('thue-xe-o-to-da-lat', 'Car rental in Da Lat: self-drive and with driver'),
           ('xe-jeep-da-lat', 'Jeep rides in Da Lat'), ('nui-langbiang-da-lat', 'Langbiang Mountain')]
en_src = list(zip(SRC, [
    'Dalat Holiday – Sunrise cloud hunting tour (price, itinerary, children; Vietnamese)',
    'Latour – Sunrise cloud hunting tour (price, cancellation; Vietnamese)',
    'AGO Tourist – Da Lat cloud hunting tour (Nov 2026 prices, private car, bad weather; Vietnamese)',
    'Hoa Dalat Travel – Cau Dat wooden cloud bridge (Nov 2026; Vietnamese)',
    'TGroup – Cau Dat cloud-hunting paradise (tickets, distance; Vietnamese)',
    'Expedia – Da Lat Early Morning Cloud Hunting and Sunrise Tour (Vinadu)',
    'Pelago – Da Lat 2 days 1 night: camping and cloud hunting']))

make('en', SLUG, DATE,
     'Da Lat cloud hunting tour 2026: prices, itinerary, tips | LaDo',
     'Da Lat cloud hunting tour 2026 – group and private prices, a morning itinerary at Cau Dat, overnight camping and how to choose a reliable tour',
     'Da Lat cloud hunting tours 2026: group tours about 200,000–450,000 VND per person, pickup 4:00–4:30, clouds at the Cau Dat wooden bridge then tea hills and persimmon gardens, back 8:00–11:00; private car return about 700,000–1,100,000 VND; overnight camping, children\'s prices, what if there are no clouds.',
     'A <strong>Da Lat cloud hunting tour</strong> is a morning tour: a van picks you up at about <strong>4:00–4:30</strong>, takes you to the hills around Cau Dat for sunrise and a sea of clouds, then stops at tea hills and a wind-dried persimmon garden before returning to the centre at about 8:00–11:00. Group tour prices LaDo found on operators\' pages (Nov–Dec 2026) are about <strong>200,000–450,000 VND per person</strong>, differing mainly in the number of stops and whether breakfast is included. This guide compares prices, a sample itinerary, children\'s prices, "what if there are no clouds", overnight camping tours and how to choose a reliable operator.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Group tours about 200,000–450,000 VND per person, 4 a.m. pickup to Cau Dat; private car, overnight camping, children\'s prices, no-cloud policy.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''<p class="tip">🧭 {k('tour-da-lat-1-ngay', '달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어')} 가이드의 일부입니다. 함께 보기: {k('san-may-da-lat', '달랏 운해 직접 보러 가기')}, {k('doi-che-cau-dat', '꺼우덧 차밭 언덕')}, {k('thue-xe-o-to-da-lat', '기사 포함 차량')}. 📞 바로 연락하고 싶다면 <a href="#t10">투어 업체·전용 차량 연락처</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>조인 투어 요금</td><td>성인 1인 약 200,000–450,000동 (업체 게시 요금, 2026년 11–12월, 보통 VAT 별도)</td></tr>
<tr><td>전용 차량 왕복</td><td>약 700,000동(4인승) – 800,000동(7인승) – 1,100,000동(16인승), 입장권·가이드 별도 (한 업체, 2026년 11월 요금)</td></tr>
<tr><td>픽업 – 복귀</td><td>호텔 또는 시내 집합 장소에서 약 4:00–4:30 픽업, 상품에 따라 약 8:00–11:00 복귀</td></tr>
<tr><td>주로 가는 운해 명소</td><td>꺼우덧(Cầu Đất) 차밭 지역의 운해 나무다리 / '운해 천국', 달랏 쑤언쯔엉(Xuân Trường) 동 (2025년 이전 짬한·쑤언쯔엉 사) – <a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도 길찾기</a></td></tr>
<tr><td>시내에서 거리</td><td>약 23–27km, 차로 약 50분</td></tr>
<tr><td>소요 시간</td><td>오전 내내(4:00–11:00), 오후에는 쉬거나 다른 곳 방문</td></tr>
<tr><td>운해 보기 좋은 때</td><td>1년 내내 볼 수 있지만, 밤새 비가 온 다음 날 아침, 환절기, 11–2월 추운 시기에 가장 잘 보입니다. 운해를 보장하는 업체는 없습니다</td></tr>
<tr><td>새벽 날씨</td><td>매우 추움, 보통 약 12–16°C</td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 투어 업체 페이지(참고 자료에 표기)에서 가져온 것으로 비교용입니다. 계절, 명절, 인원에 따라 달라지니 예약할 때 다시 확인하세요.</p>

<h2 id="t2">2026 달랏 운해 투어 요금</h2>
<p>LaDo가 살펴본 아침 운해 투어 5개 상품 (모두 꺼우덧 지역 방문):</p>
<div class="tblwrap"><table><thead><tr><th>상품 (출처)</th><th>성인 요금</th><th>방문지</th><th>복귀</th></tr></thead><tbody>
<tr><td>짧은 상품 (Dalat Holiday)</td><td>200,000동, 아침 식사 포함 시 250,000동</td><td>꺼우덧 운해, 차밭, 풍력 발전 단지, 곶감(바람에 말린 감) 농원</td><td>약 8:00–10:00</td></tr>
<tr><td>오전 풀 상품 (Latour)</td><td>400,000동, VAT 8% 별도</td><td>운해 나무다리, 차밭, 곶감 농원, 딸기 농장(시즌), 러이꾸어저(Lời Của Gió) 카페</td><td>약 11:00</td></tr>
<tr><td>일출 투어 (Hoa Dalat Travel)</td><td>400,000동, 서비스·가이드·입장권·차량 포함</td><td>꺼우덧 운해 나무다리와 아침 명소</td><td>오전</td></tr>
<tr><td>조인 투어 (AGO Tourist, 2026년 11월 요금)</td><td>450,000동, 예약금 불필요</td><td>운해 나무다리, 차밭과 풍력 발전기, 곶감 농원, 딸기 농장, 러이꾸어저 카페</td><td>약 11:00</td></tr>
<tr><td>영어 투어 (Vinadu, Expedia 판매)</td><td>약 29달러, 환불 불가</td><td>꺼우덧 운해 천국, 차밭, 딸기 농장, 감 농원, 러이꾸어저 카페</td><td>약 10:00–11:00</td></tr>
</tbody></table></div>
<p><strong>왜 차이가 날까요?</strong> 저렴한 상품은 보통 일찍 돌아오고 방문지가 적습니다. 비싼 상품은 딸기 농장, 카페가 추가되고 가이드가 오전 내내 동행합니다. <em>방문지 수가 같은</em> 상품끼리 비교하고, 운해 구역 입장권 포함 여부를 확인하세요.</p>

<h2 id="t3">오전 운해 투어 일정</h2>
<p>위 상품들을 종합한 예시 일정 (당일 순서는 바뀔 수 있음):</p>
<ul><li><strong>4:00–4:30:</strong> 호텔 또는 시내 집합 장소에서 픽업.</li>
<li><strong>5:00–5:30:</strong> 꺼우덧 운해 구역 도착, 일출 대기. 운해는 보통 한 시간 정도 이어지다 햇빛에 사라집니다.</li>
<li><strong>6:30–7:00:</strong> 꺼우덧 차밭, 풍력 발전 단지 – {k('doi-che-cau-dat', '꺼우덧 차밭 언덕')} 참고.</li>
<li><strong>7:00–8:30:</strong> 곶감 농원(감 철은 연말 무렵), 차 한잔.</li>
<li><strong>9:00:</strong> 딸기 농장(시즌) – {k('vuon-dau-tay-da-lat', '달랏 딸기 농장')} 참고.</li>
<li><strong>10:00:</strong> 전망 카페 (음료는 각자 주문).</li>
<li><strong>11:00:</strong> 호텔 복귀.</li></ul>
<p>하루 종일 일정으로 만들고 싶다면 아침 운해 투어에 오후 시내 관광을 더하세요 – 종일 투어는 {k('tour-da-lat-1-ngay', '달랏 1일 투어')}에 정리했습니다.</p>

<h2 id="t4">포함 내역, 어린이 요금</h2>
<ul><li><strong>보통 포함:</strong> 차량, 가이드(또는 사진 도우미), 일정 내 운해 구역·농원 입장권, 생수.</li>
<li><strong>보통 불포함:</strong> 아침 식사(조식 포함 상품 제외), 카페 음료, 촬영용 의상 대여, 쇼핑, VAT.</li>
<li><strong>어린이 요금 (예시):</strong> 한 업체는 키 1m 미만 무료, 1m 이상 1.2m 미만 50%, 1.2m부터 성인 요금; 다른 업체는 5세 미만 무료(부모와 좌석 공유), 5–9세 150,000동; 또 다른 업체는 어린이 200,000동. Expedia 영어 투어는 유아는 어른 무릎에 앉는다고 적혀 있습니다.</li></ul>
<p>어린아이는 3시 30분–4시에 일어나 언덕의 추위를 견뎌야 합니다. 5세 미만이라면 신중히 결정하고, 얇은 담요와 따뜻한 옷을 챙기세요.</p>

<h2 id="t5">운해가 없으면? 취소 규정</h2>
<p>운해는 자연 현상이라 <strong>보장하는 업체는 없습니다</strong>. LaDo가 읽은 페이지 중 '갔는데 운해가 없는' 경우의 환불 규정은 없었습니다. 운해는 덤이고, 차밭 위 일출만으로도 충분히 아름답습니다.</p>
<ul><li><strong>악천후:</strong> 한 업체(AGO Tourist)는 폭우, 태풍, 짙은 안개 시 다음 날 아침으로 무료 변경하거나 취소 후 예약금 100% 환불한다고 밝혔습니다.</li>
<li><strong>취소 (예: Latour):</strong> 15일 이상 전 무료, 7–14일 전 30%, 3–6일 전 50%, 48시간 이내 100%. 불가항력(태풍, 전염병, 도로 통제) 시 양측이 다른 날짜를 협의합니다.</li>
<li>해외 사이트에서 판매하는 투어는 <strong>환불 불가</strong>일 수 있으니 결제 전에 꼼꼼히 읽으세요.</li></ul>
<p><strong>팁:</strong> 운해 투어를 여행 둘째 날 아침에 잡아 예비일을 남겨 두세요. 전날 밤 예보를 확인하세요 – 밤사이 약한 비, 바람 없는 아침이면 좋은 신호입니다 (자세한 내용은 {k('san-may-da-lat', '달랏 운해 보기')}).</p>

<h2 id="t6">조인 투어, 전용 차량, 직접 가기?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>조인 투어</th><th>기사 포함 전용 차량</th><th>직접 오토바이로</th></tr></thead><tbody>
<tr><td>비용</td><td>1인 약 200,000–450,000동, 보통 입장권 포함</td><td>왕복 차량당 약 700,000–1,100,000동, 입장권 별도</td><td>오토바이 대여비 + 입장권</td></tr>
<tr><td>장점</td><td>1–3명이면 저렴, 어두운 길 운전 걱정 없음</td><td>방문지를 고르고 원하는 곳에 오래 머묾, 4–7명이 나누면 비싸지 않음</td><td>자유롭고 한적한 언덕 선택 가능</td></tr>
<tr><td>주의</td><td>단체 일정, 일정 내 카페·농원 방문</td><td>전날 저녁에 차량 예약</td><td>새벽 4시 안개 낀 어두운 고갯길, 매우 추움</td></tr>
</tbody></table></div>
<p>직접 간다면 {k('thue-xe-may-da-lat', '달랏 오토바이 대여')}와 {k('di-deo-doc-da-lat-an-toan', '고갯길 안전 운전')}을 보세요. 직접 갈 때 운해 구역 입장료는 출처마다 구역별로 수만 동에서 1인 약 150,000동까지 다양합니다 – <strong>공식 정보 없음</strong>, 음료값으로 받는 곳도 많습니다. 시내에서 더 가까운 무료 운해 명소: {k('doi-da-phu-da-lat', '다푸 언덕')}, {k('doi-thien-phuc-duc-da-lat', '티엔푹득 언덕')}.</p>

<h2 id="t7">1박 2일 캠핑 운해 투어</h2>
<p>아침 투어 외에도 언덕 위 텐트에서 자며 노을, 별, 아침 운해를 보는 투어가 있습니다. 예: Pelago에서 판매하는 투어는 약 <strong>2,327,500동</strong>부터이며, 랑비앙산과 황금 호수(Hồ Vàng) 근처 언덕(락즈엉 지역)에서 캠핑합니다. 텐트, 캠핑 장비, 바비큐 저녁, 아침 식사, 사진 촬영, 언덕까지 직접 타는 오토바이가 포함됩니다. 직접 운전하지 않으면 기사 포함 오토바이(1인 1회 약 300,000동) 또는 자동차(1인 1회 약 500,000동)가 추가됩니다.</p>
<ul><li><strong>캠핑이 허용된 서비스 구역</strong>에서만 캠핑하고, 소나무 숲에서 임의로 캠핑하지 마세요.</li>
<li>건기(약 12–4월)는 산불 위험이 가장 높은 시기입니다. 캠핑장이 허용한 곳에서만 불을 쓰고 완전히 끄세요. 미리 업체에 물어보세요.</li>
<li>추운 시기 언덕의 밤은 10°C 아래로 내려갈 수 있습니다. 침낭과 두꺼운 담요가 있는지 물어보세요. {k('nui-langbiang-da-lat', '랑비앙산')}도 참고하세요.</li></ul>

<h2 id="t8">믿을 만한 운해 투어 고르는 법</h2>
<ol><li><strong>어느 운해 명소인지 물어보세요</strong> (꺼우덧 나무다리, 유료 운해 구역, 카페) – '운해 천국'이라는 이름을 쓰는 곳이 여러 군데입니다.</li>
<li><strong>입장권과 VAT 포함 여부</strong>, 아침 식사 포함 여부.</li>
<li><strong>호텔 픽업인지 집합 장소인지</strong>, 시내에서 먼 호텔은 추가 요금이 있는지.</li>
<li><strong>비, 짙은 안개 시 규정</strong>: 날짜 변경 또는 예약금 환불.</li>
<li><strong>최근 리뷰 확인</strong>: 구글 지도에서 '최신순'으로 정렬해 픽업 시간 준수, 차량, 가이드에 대한 평을 보세요.</li>
<li><strong>낯선 사이트나 계좌에 전액을 미리 보내지 마세요</strong>. 50%만 예약금으로 받거나 조인 투어 후 결제하는 업체도 있습니다.</li></ol>

<h2 id="t9">옷차림과 준비물</h2>
<ul><li>두꺼운 외투나 방수 바람막이, 털모자, 장갑, 목도리.</li>
<li>접지력 좋은 신발 – 언덕길은 이슬에 젖어 미끄럽습니다.</li>
<li>얇은 우비, 보조 배터리, 음료·아침 식사용 현금 약간.</li>
<li>일찍 자고 전날 밤 짐을 챙기세요 – 조인 차량은 오래 기다리지 않습니다.</li></ul>

<h2 id="t10">달랏 투어 업체와 전용 차량</h2>
<p>아래 업체들은 구글 지도에 좋은 리뷰가 많습니다. 첫 번째 업체는 운해 투어를 운영하고, 나머지 두 곳은 원하는 시간에 운해를 보러 갈 수 있도록 기사 포함 차량을 빌려 줍니다. 예약 전에 전화로 일정과 요금을 물어보세요.</p>
''' + table('ko', TOUR[:3]) + '''
<p>더 찾으려면 구글 지도에서 "tour săn mây Đà Lạt"(달랏 운해 투어)를 검색하고, 최근 리뷰가 많은 곳을 골라 최신 평을 꼼꼼히 읽어 보세요.</p>
'''

ko_faq = [
    ('달랏 운해 투어는 얼마인가요?', '아침 조인 투어는 2026년 11–12월 업체 게시 요금 기준 성인 1인 약 200,000–450,000동이며, 보통 차량, 가이드, 운해 구역 입장권, 생수가 포함되고 아침 식사, 음료, VAT는 별도입니다. 전용 차량 왕복은 차량당 약 700,000–1,100,000동이며 입장권은 별도입니다.'),
    ('달랏 운해 투어는 어디를 가고, 몇 시에 끝나나요?', '운해 투어는 사실상 오전 투어입니다. 약 4:00–4:30 픽업, 5:00–5:30 꺼우덧에서 운해, 이어서 차밭, 풍력 발전 단지, 곶감 농원, 딸기 농장(시즌), 카페를 들르고 약 8:00–11:00에 돌아옵니다. 하루 종일 다니려면 오후 시내 투어를 더하세요.'),
    ('가장 저렴한 운해 투어는 얼마인가요?', 'LaDo가 찾은 가장 저렴한 짧은 상품은 1인 약 200,000동(조식 포함 250,000동)으로, 꺼우덧 운해, 차밭, 감 농원을 보고 일찍 돌아옵니다. 저렴한 상품은 방문지가 적은 편이니 같은 방문지 수로 비교하고 입장권 포함 여부를 확인하세요.'),
    ('믿을 만한 운해 투어는 어떻게 고르나요?', '어느 운해 명소인지, 입장권과 VAT 포함 여부, 픽업 장소, 비나 짙은 안개 시 규정을 물어보고, 구글 지도의 최신 리뷰를 확인하세요. 낯선 계좌에 전액을 미리 보내지 마세요.'),
    ('운해가 없으면 환불되나요?', '보통은 안 됩니다. 운해는 자연 현상이라 보장하는 업체가 없습니다. 일부 업체는 폭우, 태풍, 짙은 안개 시 다음 날 아침으로 변경하거나 예약금을 환불해 주니 예약 전에 물어보세요.'),
    ('1박 2일 캠핑 운해 투어는 얼마인가요?', '예를 들어 Pelago에서 판매하는 1박 2일 투어는 약 2,327,500동부터이며, 랑비앙산 근처 언덕에서 캠핑하고 텐트, 바비큐 저녁, 아침 식사, 직접 타는 오토바이가 포함됩니다. 직접 운전하지 않으면 1인 1회 약 300,000동(기사 포함 오토바이) 또는 500,000동(자동차)이 추가됩니다.'),
    ('아이도 운해 투어에 갈 수 있나요? 요금은?', '가능하지만 아주 일찍 일어나야 하고 12–16°C의 추위를 견뎌야 합니다. 예: 한 업체는 키 1m 미만 무료, 1m 이상 1.2m 미만 50%; 다른 업체는 5세 미만 무료, 5–9세 150,000동입니다.'),
    ('투어로 갈까요, 직접 갈까요?', '1–3명이고 어두운 고갯길이 익숙하지 않다면 조인 투어가 더 저렴하고 안전합니다. 4–7명이면 기사 포함 전용 차량을 추천합니다. 직접 오토바이로 가면 자유롭지만 새벽 4시 안개 낀 고갯길을 매우 추운 날씨에 달려야 합니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '2026 운해 투어 요금'), ('t3', '오전 일정'), ('t4', '포함 내역, 어린이 요금'),
          ('t5', '운해가 없으면? 취소 규정'), ('t6', '조인 투어, 전용 차량, 직접 가기'), ('t7', '1박 2일 캠핑 투어'),
          ('t8', '믿을 만한 투어 고르기'), ('t9', '옷차림과 준비물'), ('t10', '투어 업체와 전용 차량')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('san-may-da-lat', '달랏 운해 보기: 장소, 시간, 옷차림'),
           ('doi-che-cau-dat', '꺼우덧 차밭 언덕'), ('thue-xe-o-to-da-lat', '달랏 자동차 렌트: 셀프 드라이브와 기사 포함'),
           ('vuon-dau-tay-da-lat', '달랏 딸기 농장')]
ko_src = list(zip(SRC, [
    'Dalat Holiday – 일출 운해 투어 (요금, 일정, 어린이; 베트남어)',
    'Latour – 일출 운해 투어 (요금, 취소 규정; 베트남어)',
    'AGO Tourist – 달랏 운해 투어 (2026년 11월 요금, 전용 차량, 악천후; 베트남어)',
    'Hoa Dalat Travel – 꺼우덧 운해 나무다리 (2026년 11월; 베트남어)',
    'TGroup – 꺼우덧 운해 천국 (입장권, 거리; 베트남어)',
    'Expedia – Da Lat Early Morning Cloud Hunting and Sunrise Tour (Vinadu, 영어)',
    'Pelago – 달랏 1박 2일 캠핑과 운해 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 운해 투어 2026: 요금, 일정, 고르는 법 | LaDo',
     '달랏 운해 투어 2026 – 조인·전용 차량 요금, 꺼우덧 오전 일정, 1박 2일 캠핑, 믿을 만한 투어 고르는 법',
     '2026년 달랏 운해 투어: 조인 투어 1인 약 200,000–450,000동, 4:00–4:30 픽업, 꺼우덧 나무다리에서 운해 후 차밭·곶감 농원, 8:00–11:00 복귀; 전용 차량 왕복 약 700,000–1,100,000동; 1박 2일 캠핑, 어린이 요금, 운해가 없을 때.',
     '<strong>달랏 운해 투어</strong>는 오전 투어입니다. 약 <strong>4:00–4:30</strong>에 차량이 픽업해 꺼우덧 일대 언덕으로 가서 일출과 운해를 본 뒤, 차밭과 곶감 농원을 들러 약 8:00–11:00에 시내로 돌아옵니다. LaDo가 업체 페이지에서 확인한 조인 투어 요금(2026년 11–12월)은 <strong>1인 약 200,000–450,000동</strong>으로, 주로 방문지 수와 아침 식사 포함 여부에 따라 다릅니다. 이 글에서 요금, 예시 일정, 어린이 요금, "운해가 없으면?", 캠핑 운해 투어, 믿을 만한 업체 고르는 법을 비교했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '조인 투어 1인 약 200,000–450,000동, 새벽 4시 픽업 꺼우덧행; 전용 차량, 1박 2일 캠핑, 어린이 요금, 운해 없을 때.'))

from builder import check_links
print('broken:', check_links())
