"""Bản tiếng Anh + tiếng Hàn của /blog/xe-buyt-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 19/12/2026).
Chỉ dịch nội dung bài tiếng Việt, không thêm số liệu mới. Bài không có danh bạ, không có video Shorts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT

SLUG = 'xe-buyt-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


SRC_URLS = ['https://blog.vexere.com/xe-buyt-da-lat/',
            'https://www.greensm.com/vn-vi/news/ben-xe-lien-tinh-da-lat',
            'https://samtenhills.vn/lo-trinh-cac-chuyen-xe-bus-da-lat/',
            'https://khainamtransport.com/xe-buyt-da-lat-tuyen-da-lat-duc-trong-lo-trinh-gio-chay-gia-ve/',
            'https://baogialai.com.vn/khai-truong-tuyen-xe-buyt-da-lat-dam-rong-post287509.html',
            'https://baolamdong.vn/de-xuat-khai-thac-tuyen-xe-dien-ket-noi-da-lat-bao-loc-voi-san-bay-lien-khuong-286292.html',
            'https://cafef.vn/tu-1-8-da-lat-co-thay-doi-moi-du-khach-va-nguoi-dan-can-nam-ro-188260731150444589.chn',
            'https://www.hop-on-hop-off-tickets.com/da-lat-bus-tours/',
            'https://traveloka.com/en-en/activities/vietnam/product/da-lat-double-decker-bus-by-city-sightseeing-4632235382017']

FB = '<a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">%s</a>'

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the ''' + e('di-da-lat-bang-gi', 'How to get to Da Lat – plane, bus or self-drive') + ' guide. See also: ' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat') + ', ' + e('taxi-da-lat', 'taxis in Da Lat') + ', ' + e('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus') + '''.</p>
<h2 id="t1">Quick summary</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Route type</td><td>Buses linking Da Lat with nearby communes and wards (Duc Trong, Lac Duong, Don Duong, Xuan Truong, Bao Loc…); there is no separate inner-city bus network yet</td></tr>
<tr><td>Main terminal</td><td>The local bus station (provincial bus station) on Mai Anh Dao Street, Lam Vien – Da Lat ward (formerly Ward 8); buses pass along many central streets and pick up on the way</td></tr>
<tr><td>Fares</td><td>About 20,000 VND per ride on the nearer routes (Duc Trong, Lac Duong, Don Duong, Xuan Truong); about 30,000 VND to Phu Son, about 50,000 VND to Bao Loc (Vexere, 1/2026)</td></tr>
<tr><td>Operating hours</td><td>About 5:30 to 18:00–19:00 (sources differ); no night buses</td></tr>
<tr><td>Frequency</td><td>About every 15–30 minutes on the main routes</td></tr>
<tr><td>To Lien Khuong Airport</td><td>No bus goes into the terminal; the Duc Trong route stops on National Road 20, about 1.2 km from the terminal – details below</td></tr>
<tr><td>Payment</td><td>Usually cash to the conductor when you board – bring small notes</td></tr>
</tbody></table></div>
<p class="note">Routes, fares and times in this guide are reference information compiled from the sources listed at the end (2024–2026). Sources don't agree on route numbers or last-bus times – ask the conductor or staff at the station before boarding. If you spot wrong information, message the ''' + FB % 'LaDo Travel Facebook page' + ''' so we can fix it.</p>

<h2 id="t2">Da Lat bus routes</h2>
<p>The list below shows routes that appear in several roundup sites (Vexere 1/2026, Green SM 3/2025, Samten Hills 12/2024). Route numbers are given by only one or two sources, so LaDo puts them in brackets for you to compare with the sign on the front of the bus.</p>
<div class="tblwrap"><table><thead><tr><th>Route</th><th>Terminus</th><th>Distance, fare (Vexere 1/2026)</th><th>Notes</th></tr></thead><tbody>
<tr><td><strong>Da Lat – Duc Trong</strong> (no. 70 per Green SM)</td><td>Duc Trong Bus Station (Lien Nghia area)</td><td>About 35 km, about 20,000 VND</td><td>Runs along National Road 20 past the Lien Khuong Airport area; the busiest route</td></tr>
<tr><td><strong>Da Lat – Lac Duong</strong> (no. 48 per Samten Hills)</td><td>Foot of Langbiang Mountain, Lac Duong commune</td><td>About 20,000 VND</td><td>The best route for visitors – see “Which routes suit visitors?”</td></tr>
<tr><td><strong>Da Lat – Don Duong</strong></td><td>D’Ran Bus Station</td><td>About 59 km, about 20,000 VND</td><td>Runs down National Road 27 over the D’Ran Pass; Green SM lists a bus about every 15 minutes</td></tr>
<tr><td><strong>Da Lat – Xuan Truong</strong> (no. 40 per Samten Hills)</td><td>Tram Hanh hamlet</td><td>About 40 km, about 20,000 VND</td><td>Towards Trai Mat and Cau Dat</td></tr>
<tr><td><strong>Da Lat – Phu Son</strong></td><td>Phu Son (towards Lam Ha)</td><td>About 65 km, about 30,000 VND</td><td>According to sources, via Provincial Road 725, Ta Nung and Nam Ban</td></tr>
<tr><td><strong>Da Lat – Bao Loc</strong> (no. 60 per Samten Hills)</td><td>458 Tran Phu, Bao Loc</td><td>About 120 km, about 50,000 VND</td><td>A long ride; for a more comfortable seat, take an intercity coach</td></tr>
<tr><td><strong>Da Lat – Dam Rong</strong></td><td>Hamlet 1, former Ro Men commune</td><td>About 120 km; planned fare 90,000 VND at launch</td><td>Run by Lam Dong Motor Transport JSC since 1/8/2024, about every 40 minutes, from Da Lat about 5:30–16:30 (Gia Lai newspaper, 8/2024)</td></tr>
</tbody></table></div>
<p class="note">Green SM (3/2025) and Samten Hills (12/2024) also list route no. 47 Da Lat – Dai Lao (about 4:20–20:00) and no. 36 Da Lat – Thai Phien, but Vexere (1/2026) does not, and LaDo could not verify them, so they are noted for reference only. To reach ''' + e('lang-hoa-thai-phien-da-lat', 'Thai Phien flower village') + ''' (a few km from the centre), a taxi or ride-hailing car is simpler.</p>

<h2 id="t3">Da Lat bus fares and operating hours</h2>
<ul><li><strong>Fares:</strong> about <strong>20,000 VND per ride</strong> on the nearer routes, about 30,000–50,000 VND on longer ones (Vexere, 1/2026). A conductor usually collects cash on board; short hops within a route may be charged less – ask the conductor.</li>
<li><strong>Hours:</strong> Vexere (1/2026) and Green SM (3/2025) list about 5:30–19:00; another article on the Duc Trong route (6/2026) gives about 5:30–18:00 and notes “some sources say until 19:00”. To be safe, treat <strong>around 17:00 as the time to catch your bus back</strong>.</li>
<li><strong>Frequency:</strong> about every 15–30 minutes; outside peak hours you may wait longer.</li>
<li><strong>No night buses</strong> – after dinner or the night market, get back by ''' + e('taxi-da-lat', 'taxi') + ''' or ride-hailing car.</li></ul>

<h2 id="t4">Where is the Da Lat bus station, and where to board?</h2>
<ul><li><strong>Local bus station (provincial bus station) on Mai Anh Dao Street</strong> – Lam Vien – Da Lat ward, north of Xuan Huong Lake: the starting point of most routes above. The Gia Lai newspaper (8/2024) calls it “Mai Anh Dao Bus Station, Ward 8”.</li>
<li><strong>Boarding along the way:</strong> according to the routes listed by Vexere, buses pass through many central streets such as Phu Dong Thien Vuong, Dinh Tien Hoang, the Hoa Binh area, 3/2 Street, Tran Phu… You can stand at a stop with a bus sign on these streets and wave the bus down – ask a nearby shopkeeper which bus goes which way.</li>
<li><strong>Don't confuse it with the intercity bus station</strong> (01 To Hien Thanh, Xuan Huong – Da Lat ward): that station mainly serves coaches to Ho Chi Minh City, Nha Trang… – see ''' + e('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus') + ' and ' + e('xe-khach-nha-trang-da-lat', 'Nha Trang to Da Lat bus') + '''.</li>
<li><strong>Finding the right place:</strong> open Google Maps and search “bến xe buýt Đà Lạt” or “bến xe Mai Anh Đào”, pick the place with many recent reviews and look at visitors' photos of the route board.</li></ul>

<h2 id="t5">Which routes suit visitors?</h2>
<div class="tblwrap"><table><thead><tr><th>To get to</th><th>Take the route</th><th>Notes</th></tr></thead><tbody>
<tr><td>''' + e('nui-langbiang-da-lat', 'Langbiang Mountain') + ''', Cu Lan village towards Lac Duong</td><td>Da Lat – Lac Duong</td><td>Get off at the foot of Langbiang, buy a ticket, then walk or take a ''' + e('xe-jeep-da-lat', 'jeep') + ''' to the top. Head back before the last bus.</td></tr>
<tr><td>Lien Khuong Airport, Pongour Waterfall, the Duc Trong area</td><td>Da Lat – Duc Trong</td><td>The bus stops on National Road 20; for sights far from the main road, continue by motorbike taxi or taxi.</td></tr>
<tr><td>Trai Mat, Cau Dat area</td><td>Da Lat – Xuan Truong</td><td>Ask the conductor for the nearest stop; tea hills and cloud-hunting spots are usually far from the road – for early starts it's better to ''' + e('thue-xe-da-lat', 'hire a vehicle') + '''.</td></tr>
<tr><td>Ta Nung Pass, Nam Ban</td><td>Da Lat – Phu Son</td><td>Lovely scenery you can enjoy from your seat – see ''' + e('deo-ta-nung-da-lat', 'Ta Nung Pass') + '''. To stop for photos, a motorbike or car is easier.</td></tr>
<tr><td>In the centre (market, Xuan Huong Lake, Da Lat Station)</td><td>Few convenient routes</td><td>The centre is small; walking, a taxi or ride-hailing is faster than waiting for a bus.</td></tr>
</tbody></table></div>

<h2 id="t6">Lien Khuong Airport bus</h2>
<p>Many older articles still mention the “Phuong Trang airport bus”, but according to LocalVietnam (updated 5/2026) it stopped running in 2023. There are now two cheap options:</p>
<ul><li><strong>The Duc Trong route bus</strong>: stops on National Road 20, in front of La 1988 café, about 1.2 km on foot from the terminal; about 20,000 VND, running until about 18:00 (LocalVietnam, 5/2026). Dragging a suitcase 1.2 km is tiring – only suitable if you travel light.</li>
<li><strong>A route from 1 Le Thi Hong Gam</strong> (near the centre) to the airport: listed by Vexere (1/2026) and Samten Hills, with fares given as about 30,000–50,000 VND; LaDo could not confirm actual times, so call ahead before going.</li>
<li>In 2025 an electric bus route Da Lat – airport was proposed (about 50 minutes, planned fare 20,000–30,000 VND, Lam Dong newspaper 5/2025). At the time of writing, LaDo had not seen news of it opening.</li></ul>
<p>Arriving late at night, or travelling as a family with lots of luggage: book a transfer or a taxi – prices and how to book in ''' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat') + '''.</p>

<h2 id="t7">Double-decker sightseeing bus</h2>
<p>Besides route buses, Da Lat has an <strong>open-top double-decker sightseeing bus</strong> (sold on booking sites as City Sightseeing Da Lat, a hop-on hop-off service). According to these sites, one loop takes about 60 minutes around the centre, stopping at places such as Da Lat Market, Da Lat Railway Station, the City Flower Garden, Bao Dai's Palace, the Rooster Church and Hang Nga Villa (Crazy House); the first bus is around 9:00.</p>
<ul><li>Ticket prices, last-bus times and the starting point differ between sites, and one site showed sold out (12/2026) – <strong>no official information yet</strong>; ask your hotel reception or check a booking site before you go.</li>
<li>The open top deck is quite cold in the morning and late afternoon and it may rain – bring a jacket and a light raincoat.</li></ul>

<h2 id="t8">Tips for taking the bus in Da Lat</h2>
<ul><li>Bring <strong>small notes</strong> (10,000–20,000 VND); tell the conductor where you want to get off so they can remind you.</li>
<li>Take a photo of the route board at the station or on the bus; also ask <strong>when the last bus back leaves</strong>.</li>
<li>Da Lat roads are steep and buses brake hard – hold on to the rails; if you get carsick, sit near the front.</li>
<li>Buses are not affected by the restriction on vehicles over 29 seats entering central Da Lat from 1/8/2026 (the rule exempts buses), but at peak hours, weekends and holidays buses may be slow.</li>
<li>In the holiday season (Christmas, Tet, the ''' + e('festival-hoa-da-lat-2026', 'Flower Festival') + ''') buses are crowded and you may have to stand.</li></ul>

<h2 id="t9">Bus, taxi or motorbike hire?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Bus</th><th>Taxi, ride-hailing</th><th>Motorbike hire</th></tr></thead><tbody>
<tr><td>Cost</td><td>About 20,000–50,000 VND per ride</td><td>By the km – see ''' + e('taxi-da-lat', 'taxi fares') + '''</td><td>By the day – see ''' + e('thue-xe-may-da-lat', 'motorbike rental prices') + '''</td></tr>
<tr><td>Flexibility</td><td>Fixed routes, daytime only</td><td>Anywhere, including evenings</td><td>Total freedom, stop for photos anytime</td></tr>
<tr><td>Best for</td><td>Solo travellers with little luggage, going to nearby communes like Lac Duong, Duc Trong</td><td>Families, evenings, rainy weather</td><td>People used to riding steep roads</td></tr>
</tbody></table></div>
<p>To see several places in one day without driving: see a ''' + e('tour-da-lat-1-ngay', 'Da Lat day tour') + ' or compare vehicle options in ' + e('thue-xe-da-lat', 'Da Lat vehicle hire') + '. To group places by time: ' + e('lich-trinh-da-lat', 'Da Lat itineraries') + '''.</p>
'''
en_faq = [
    ('Does Da Lat have city buses?', 'Da Lat does not have a dense inner-city bus network like Ho Chi Minh City. Current routes mainly run from the local bus station on Mai Anh Dao Street to Duc Trong, Lac Duong, Don Duong, Xuan Truong, Bao Loc… and pass through some central streets, so they still pick up passengers in the city.'),
    ('How much is the bus in Da Lat?', 'Nearer routes such as Da Lat – Duc Trong, Lac Duong, Don Duong and Xuan Truong cost about 20,000 VND per ride; Da Lat – Phu Son about 30,000 VND; Da Lat – Bao Loc about 50,000 VND (Vexere, 1/2026). You usually pay cash on board.'),
    ('What time do Da Lat buses run?', 'From about 5:30 in the morning to 18:00–19:00 depending on the route and the source; there are no night buses. Catch your bus back before about 17:00 and ask the conductor when the last bus leaves.'),
    ('Where is the Da Lat bus station?', 'The local bus station (provincial bus station) is on Mai Anh Dao Street, Lam Vien – Da Lat ward (formerly Ward 8), north of Xuan Huong Lake. The intercity bus station at 01 To Hien Thanh mainly serves coaches to other provinces.'),
    ('Can I take the bus from Da Lat to Langbiang Mountain?', 'Yes. Take the Da Lat – Lac Duong route and get off at the foot of Langbiang; the fare is about 20,000 VND. At the foot of the mountain, buy a ticket for the tourist area, then walk or take a jeep to the top; remember to head back before the last afternoon bus.'),
    ('Is there a bus from Lien Khuong Airport to Da Lat?', 'No bus goes into the terminal. The Duc Trong – Da Lat route bus stops on National Road 20, about 1.2 km from the terminal, for about 20,000 VND, running until about 18:00 (LocalVietnam, 5/2026). The Phuong Trang airport bus stopped running in 2023.'),
    ('How much is the Da Lat double-decker bus, and where does it go?', 'The open-top double-decker bus (City Sightseeing) runs a loop of about 60 minutes around the centre, stopping at Da Lat Market, Da Lat Railway Station, the City Flower Garden, Bao Dai\'s Palace, the Rooster Church and Crazy House. There is no official information on ticket prices yet – check a booking site or ask your hotel.'),
    ('Is the bus convenient for tourists in Da Lat?', 'It is convenient if you travel alone with little luggage and go to places near main roads such as Langbiang or Duc Trong. In the centre, in the evening, or for groups and families, a taxi, ride-hailing or a hired motorbike is more convenient.'),
]
en_toc = [('t1', 'Quick summary'), ('t2', 'Bus routes'), ('t3', 'Fares and hours'), ('t4', 'Bus station and stops'),
          ('t5', 'Routes for visitors'), ('t6', 'Lien Khuong Airport bus'), ('t7', 'Double-decker bus'), ('t8', 'Tips'),
          ('t9', 'Bus, taxi or motorbike?')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat: plane, bus, self-drive'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'),
           ('taxi-da-lat', 'Taxis in Da Lat: hotlines and fares'), ('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus'),
           ('xe-khach-nha-trang-da-lat', 'Nha Trang to Da Lat bus'), ('nui-langbiang-da-lat', 'Langbiang Mountain'),
           ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat')]
en_src = list(zip(SRC_URLS, [
    'Vexere – Da Lat buses: routes, fares, schedules 2026 (1/2026, Vietnamese)',
    'Green SM – Da Lat intercity bus station and bus routes (3/2025, Vietnamese)',
    'Samten Hills – Da Lat bus routes (12/2024, Vietnamese)',
    'Khai Nam Transport – Da Lat – Duc Trong bus (6/2026, Vietnamese)',
    'Gia Lai newspaper – Da Lat – Dam Rong bus route opens (1/8/2024, Vietnamese)',
    'Lam Dong newspaper – Proposed electric bus Da Lat, Bao Loc – Lien Khuong Airport (5/2025, Vietnamese)',
    'CafeF – From 1/8 Da Lat restricts vehicles over 29 seats, except buses (31/7/2026, Vietnamese)',
    'Hop-on-hop-off-tickets – City Sightseeing Da Lat',
    'Traveloka – Da Lat double decker bus']))

make('en', SLUG, DATE,
     'Da Lat bus 2026: routes, fares, times, airport bus | LaDo',
     'Da Lat bus 2026 – routes, fares, hours, Mai Anh Dao bus station, buses to Langbiang, the airport and the double-decker bus',
     'Da Lat bus 2026: routes from Mai Anh Dao bus station to Duc Trong, Lac Duong (Langbiang), Don Duong, Bao Loc, Xuan Truong; fares about 20,000–50,000 VND, about 5:30–18:00/19:00, every 15–30 minutes; Lien Khuong Airport bus, double-decker sightseeing bus and tips for visitors.',
     'The <strong>Da Lat bus</strong> is the cheapest way to get around: the usual fare is about 20,000 VND per ride on routes to Duc Trong, Lac Duong (Langbiang Mountain) and Don Duong, '
     'with buses running in the daytime from about 5:30 to 18:00–19:00. But Da Lat has no dense inner-city bus network like Ho Chi Minh City – routes mainly run from the city out to the communes and pass along a few central streets. '
     'This guide gathers the routes recorded by several sources, fares, hours, where to board, which routes suit visitors – and where sources still disagree, so you can double-check before you go.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Routes from Mai Anh Dao station to Duc Trong, Lac Duong (Langbiang), Don Duong, Bao Loc; about 20,000–50,000 VND, about 5:30–18:00/19:00; Lien Khuong Airport bus, double-decker sightseeing bus.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('di-da-lat-bang-gi', '달랏 가는 방법 – 비행기, 버스, 직접 운전') + ' 시리즈의 글입니다. 함께 보기: ' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기') + ', ' + k('taxi-da-lat', '달랏 택시') + ', ' + k('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스') + '''.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>노선 형태</td><td>달랏과 주변 사·동(득쫑 Đức Trọng, 락즈엉 Lạc Dương, 돈즈엉 Đơn Dương, 쑤언쯔엉 Xuân Trường, 바오록 Bảo Lộc 등)을 잇는 버스; 아직 별도의 시내버스망은 없음</td></tr>
<tr><td>주요 터미널</td><td>마이안다오(Mai Anh Đào) 거리의 버스터미널(성내 버스터미널), 럼비엔 – 달랏 동(옛 8동); 버스가 시내 여러 거리를 지나며 길에서도 태움</td></tr>
<tr><td>요금</td><td>가까운 노선(득쫑, 락즈엉, 돈즈엉, 쑤언쯔엉) 1회 약 20,000동; 푸선(Phú Sơn) 약 30,000동, 바오록 약 50,000동 (Vexere, 2026년 1월)</td></tr>
<tr><td>운행 시간</td><td>약 5:30부터 18:00–19:00까지 (출처마다 다름); 야간 버스 없음</td></tr>
<tr><td>배차 간격</td><td>주요 노선 약 15–30분마다</td></tr>
<tr><td>리엔크엉 공항 가기</td><td>공항 터미널까지 들어가는 버스는 없음; 득쫑 노선이 20번 국도에 정차하며 터미널에서 약 1.2km – 아래에 자세히</td></tr>
<tr><td>요금 지불</td><td>보통 탈 때 차장에게 현금 – 잔돈 준비</td></tr>
</tbody></table></div>
<p class="note">이 글의 노선, 요금, 시간은 글 끝에 적은 출처(2024–2026)를 모은 참고 정보입니다. 출처마다 노선 번호와 막차 시간이 다르니 타기 전에 차장이나 터미널 직원에게 물어보세요. 잘못된 정보를 발견하면 ''' + FB % 'LaDo Travel 페이스북 페이지' + '''로 알려 주세요.</p>

<h2 id="t2">달랏 버스 노선</h2>
<p>아래는 여러 정리 사이트(Vexere 2026년 1월, Green SM 2025년 3월, Samten Hills 2024년 12월)에 공통으로 나오는 노선입니다. 노선 번호는 한두 곳만 적고 있어 괄호 안에 넣었으니 버스 앞의 표지판과 비교해 보세요.</p>
<div class="tblwrap"><table><thead><tr><th>노선</th><th>종점</th><th>거리, 요금 (Vexere 2026년 1월)</th><th>참고</th></tr></thead><tbody>
<tr><td><strong>달랏 – 득쫑</strong> (Green SM 기준 70번)</td><td>득쫑 버스터미널 (리엔응이아 Liên Nghĩa 지역)</td><td>약 35km, 약 20,000동</td><td>20번 국도를 따라 리엔크엉 공항 부근을 지남; 가장 승객이 많은 노선</td></tr>
<tr><td><strong>달랏 – 락즈엉</strong> (Samten Hills 기준 48번)</td><td>락즈엉 사, 랑비앙(Langbiang)산 아래</td><td>약 20,000동</td><td>여행자에게 가장 알맞은 노선 – “여행자에게 맞는 노선” 참고</td></tr>
<tr><td><strong>달랏 – 돈즈엉</strong></td><td>드란(D’Ran) 버스터미널</td><td>약 59km, 약 20,000동</td><td>27번 국도로 드란 고개를 내려감; Green SM 기준 약 15분마다 1대</td></tr>
<tr><td><strong>달랏 – 쑤언쯔엉</strong> (Samten Hills 기준 40번)</td><td>짬하인(Trạm Hành) 마을</td><td>약 40km, 약 20,000동</td><td>짜이맛(Trại Mát), 꺼우덧(Cầu Đất) 방향</td></tr>
<tr><td><strong>달랏 – 푸선</strong></td><td>푸선 (럼하 Lâm Hà 방향)</td><td>약 65km, 약 30,000동</td><td>출처에 따르면 725번 성도, 따눙(Tà Nung), 남반(Nam Ban) 경유</td></tr>
<tr><td><strong>달랏 – 바오록</strong> (Samten Hills 기준 60번)</td><td>458 Trần Phú, 바오록</td><td>약 120km, 약 50,000동</td><td>장거리; 편하게 앉아 가려면 시외버스가 나음</td></tr>
<tr><td><strong>달랏 – 담롱</strong>(Đam Rông)</td><td>옛 로멘(Rô Men) 사 1번 마을</td><td>약 120km; 개통 당시 예정 요금 90,000동</td><td>2024년 8월 1일부터 럼동 자동차운송 주식회사가 운행, 약 40분마다, 달랏 출발 약 5:30–16:30 (자라이 신문, 2024년 8월)</td></tr>
</tbody></table></div>
<p class="note">Green SM(2025년 3월)과 Samten Hills(2024년 12월)는 47번 달랏 – 다이라오(Đại Lào, 약 4:20–20:00)와 36번 달랏 – 타이피엔(Thái Phiên)도 적었지만 Vexere(2026년 1월)에는 없고 LaDo도 확인하지 못해 참고로만 남깁니다. 시내에서 몇 km 떨어진 ''' + k('lang-hoa-thai-phien-da-lat', '타이피엔 꽃 마을') + '''에 가려면 택시나 차량 호출 앱이 더 간단합니다.</p>

<h2 id="t3">달랏 버스 요금과 운행 시간</h2>
<ul><li><strong>요금:</strong> 가까운 노선 <strong>1회 약 20,000동</strong>, 먼 노선 약 30,000–50,000동 (Vexere, 2026년 1월). 보통 차 안에서 차장이 현금을 받으며, 노선 안의 짧은 구간은 더 싸게 받을 수도 있으니 차장에게 물어보세요.</li>
<li><strong>운행 시간:</strong> Vexere(2026년 1월), Green SM(2025년 3월)은 약 5:30–19:00으로 적었고, 득쫑 노선에 관한 다른 글(2026년 6월)은 약 5:30–18:00이며 “19:00까지라는 출처도 있다”고 적었습니다. 안전하게 <strong>약 17:00를 돌아오는 버스를 탈 시간</strong>으로 생각하세요.</li>
<li><strong>배차 간격:</strong> 약 15–30분마다; 출퇴근 시간 외에는 더 기다릴 수 있습니다.</li>
<li><strong>야간 버스 없음</strong> – 저녁 식사나 야시장 후에는 ''' + k('taxi-da-lat', '택시') + '''나 차량 호출 앱으로 돌아오세요.</li></ul>

<h2 id="t4">달랏 버스터미널은 어디, 어디서 타나?</h2>
<ul><li><strong>마이안다오 거리의 버스터미널(성내 버스터미널)</strong> – 럼비엔 – 달랏 동, 쑤언흐엉 호수 북쪽: 위 노선 대부분의 출발점입니다. 자라이 신문(2024년 8월)은 “마이안다오 버스터미널, 8동”이라고 불렀습니다.</li>
<li><strong>길에서 타기:</strong> Vexere가 적은 노선에 따르면 버스는 푸동티엔브엉(Phù Đổng Thiên Vương), 딘띠엔호앙(Đinh Tiên Hoàng), 호아빈(Hòa Bình) 일대, 3/2 거리, 쩐푸(Trần Phú) 등 시내 여러 거리를 지납니다. 이 거리의 버스 표지판이 있는 정류장에 서서 손을 들어 세우면 됩니다 – 어느 버스가 어느 방향인지는 근처 상인에게 물어보세요.</li>
<li><strong>시외버스터미널과 혼동하지 마세요</strong>(01 Tô Hiến Thành, 쑤언흐엉 – 달랏 동): 주로 호찌민시, 나짱 등으로 가는 시외버스용입니다 – ''' + k('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스') + ', ' + k('xe-khach-nha-trang-da-lat', '나짱 – 달랏 버스') + ''' 참고.</li>
<li><strong>정확한 위치 찾기:</strong> Google 지도에서 “bến xe buýt Đà Lạt” 또는 “bến xe Mai Anh Đào”를 검색해 최근 리뷰가 많은 곳을 고르고, 방문자가 찍은 노선표 사진을 확인하세요.</li></ul>

<h2 id="t5">여행자에게 맞는 노선은?</h2>
<div class="tblwrap"><table><thead><tr><th>가고 싶은 곳</th><th>탈 노선</th><th>참고</th></tr></thead><tbody>
<tr><td>''' + k('nui-langbiang-da-lat', '랑비앙산') + ''', 락즈엉 방향 꾸런(Cù Lần) 마을</td><td>달랏 – 락즈엉</td><td>랑비앙산 아래에서 내려 표를 산 뒤 걸어서 또는 ''' + k('xe-jeep-da-lat', '지프') + '''로 정상에 오릅니다. 막차 전에 돌아오세요.</td></tr>
<tr><td>리엔크엉 공항, 퐁구르(Pongour) 폭포, 득쫑 일대</td><td>달랏 – 득쫑</td><td>버스는 20번 국도에 정차; 큰길에서 먼 관광지는 오토바이 택시나 택시로 더 가야 합니다.</td></tr>
<tr><td>짜이맛, 꺼우덧 일대</td><td>달랏 – 쑤언쯔엉</td><td>가장 가까운 하차 지점을 차장에게 물어보세요; 차밭, 구름 사냥 명소는 보통 길에서 멀어 새벽에 간다면 ''' + k('thue-xe-da-lat', '차량을 빌리는') + ''' 편이 낫습니다.</td></tr>
<tr><td>따눙 고개, 남반</td><td>달랏 – 푸선</td><td>차에 앉아서도 멋진 경치를 볼 수 있습니다 – ''' + k('deo-ta-nung-da-lat', '따눙 고개') + ''' 참고. 사진을 찍으려고 멈추려면 오토바이나 자동차가 편합니다.</td></tr>
<tr><td>시내 (시장, 쑤언흐엉 호수, 달랏 기차역)</td><td>편한 노선이 적음</td><td>시내는 작아서 걷거나 택시, 차량 호출 앱이 버스를 기다리는 것보다 빠릅니다.</td></tr>
</tbody></table></div>

<h2 id="t6">리엔크엉 공항 버스</h2>
<p>오래된 글에는 아직 “프엉짱 공항버스”가 나오지만, LocalVietnam(2026년 5월 갱신)에 따르면 이 버스는 2023년에 운행을 멈췄습니다. 지금은 저렴한 방법이 두 가지 있습니다.</p>
<ul><li><strong>득쫑 노선 버스</strong>: 20번 국도의 La 1988 카페 앞에 정차하며 터미널까지 걸어서 약 1.2km; 약 20,000동, 약 18:00까지 운행 (LocalVietnam, 2026년 5월). 캐리어를 끌고 1.2km를 걷기는 꽤 힘들어 짐이 가벼울 때만 알맞습니다.</li>
<li><strong>1 Lê Thị Hồng Gấm(시내 부근)에서 공항으로 가는 노선</strong>: Vexere(2026년 1월)와 Samten Hills에 나오며 요금은 출처마다 약 30,000–50,000동; LaDo는 실제 운행 시간을 확인하지 못했으니 가기 전에 전화로 물어보세요.</li>
<li>2025년에 달랏 – 공항 전기버스 노선이 제안되었습니다(약 50분, 예정 요금 20,000–30,000동, 럼동 신문 2025년 5월). 글을 쓰는 시점까지 LaDo는 개통 소식을 보지 못했습니다.</li></ul>
<p>밤늦게 도착하거나 짐이 많은 가족 여행이라면 픽업 차량이나 택시를 예약하세요 – 요금과 예약 방법은 ''' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기') + '''에 있습니다.</p>

<h2 id="t7">시내 관광 2층 버스</h2>
<p>노선버스 외에 달랏에는 <strong>지붕이 없는 2층 관광버스</strong>가 있습니다(예약 사이트에서 City Sightseeing Đà Lạt라는 이름으로 판매, 여러 번 타고 내리는 홉온 홉오프 방식). 이 사이트들에 따르면 시내를 한 바퀴 도는 데 약 60분이며 달랏 시장, 달랏 기차역, 시립 꽃 정원, 바오다이 별궁, 수탉 성당, 항응아 빌라(크레이지 하우스) 등에 정차하고 첫차는 약 9:00입니다.</p>
<ul><li>요금, 막차 시간, 출발 장소는 사이트마다 다르고 매진으로 표시된 사이트도 있었습니다(2026년 12월) – <strong>아직 공식 정보 없음</strong>; 가기 전에 호텔 프런트에 묻거나 예약 사이트를 확인하세요.</li>
<li>지붕 없는 2층은 아침과 늦은 오후에 꽤 춥고 비가 올 수 있으니 겉옷과 얇은 우비를 챙기세요.</li></ul>

<h2 id="t8">달랏 버스 이용 팁</h2>
<ul><li><strong>잔돈</strong>(10,000–20,000동)을 준비하고, 내릴 곳을 차장에게 분명히 말해 알려 달라고 하세요.</li>
<li>터미널이나 버스 안의 노선표를 사진으로 찍어 두고, <strong>돌아오는 막차 시간</strong>도 함께 물어보세요.</li>
<li>달랏은 경사가 많고 버스가 급정거하니 손잡이를 꼭 잡으세요; 멀미를 한다면 앞쪽에 앉으세요.</li>
<li>2026년 8월 1일부터 시행된 달랏 시내 29인승 초과 차량 제한에서 버스는 제외되지만, 출퇴근 시간, 주말, 명절에는 느려질 수 있습니다.</li>
<li>연휴철(크리스마스, 뗏, ''' + k('festival-hoa-da-lat-2026', '꽃 축제') + ''')에는 버스가 붐벼 서서 가야 할 때도 있습니다.</li></ul>

<h2 id="t9">버스, 택시, 오토바이 대여 중 무엇이 좋을까?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>버스</th><th>택시, 차량 호출</th><th>오토바이 대여</th></tr></thead><tbody>
<tr><td>비용</td><td>1회 약 20,000–50,000동</td><td>거리 기준 – ''' + k('taxi-da-lat', '택시 요금') + ''' 참고</td><td>하루 기준 – ''' + k('thue-xe-may-da-lat', '오토바이 대여 요금') + ''' 참고</td></tr>
<tr><td>자유도</td><td>정해진 노선, 낮에만</td><td>어디든, 저녁에도</td><td>자유롭게, 원할 때 사진 정차</td></tr>
<tr><td>추천 대상</td><td>혼자, 짐이 적은 여행자, 락즈엉·득쫑 같은 가까운 사로 갈 때</td><td>가족, 저녁, 비 오는 날</td><td>경사길 운전에 익숙한 분</td></tr>
</tbody></table></div>
<p>운전하지 않고 하루에 여러 곳을 보려면 ''' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '를 보거나 ' + k('thue-xe-da-lat', '달랏 차량 대여') + '에서 차량을 비교해 보세요. 시간별로 동선 짜기: ' + k('lich-trinh-da-lat', '달랏 일정') + '''.</p>
'''
ko_faq = [
    ('달랏에 시내버스가 있나요?', '달랏에는 호찌민시처럼 촘촘한 시내버스망이 없습니다. 지금 노선은 주로 마이안다오 거리의 버스터미널에서 득쫑, 락즈엉, 돈즈엉, 쑤언쯔엉, 바오록 등으로 가며 시내 일부 거리를 지나기 때문에 시내에서도 승객을 태웁니다.'),
    ('달랏 버스 요금은 얼마인가요?', '달랏 – 득쫑, 락즈엉, 돈즈엉, 쑤언쯔엉 같은 가까운 노선은 1회 약 20,000동, 달랏 – 푸선 약 30,000동, 달랏 – 바오록 약 50,000동입니다(Vexere, 2026년 1월). 보통 차 안에서 현금으로 냅니다.'),
    ('달랏 버스는 몇 시부터 몇 시까지 운행하나요?', '노선과 출처에 따라 아침 약 5:30부터 18:00–19:00까지이며 야간 버스는 없습니다. 약 17:00 전에 돌아오는 버스를 타고, 막차 시간을 차장에게 물어보세요.'),
    ('달랏 버스터미널은 어디에 있나요?', '버스터미널(성내 버스터미널)은 쑤언흐엉 호수 북쪽, 럼비엔 – 달랏 동(옛 8동) 마이안다오 거리에 있습니다. 01 Tô Hiến Thành의 시외버스터미널은 주로 다른 성으로 가는 시외버스용입니다.'),
    ('달랏에서 랑비앙산까지 버스로 갈 수 있나요?', '네. 달랏 – 락즈엉 노선을 타고 랑비앙산 아래에서 내리면 되며 요금은 약 20,000동입니다. 산 아래에서 관광지 표를 산 뒤 걸어서 또는 지프로 정상에 오르고, 오후 막차 전에 돌아오세요.'),
    ('리엔크엉 공항에서 달랏 가는 버스가 있나요?', '공항 터미널까지 들어가는 버스는 없습니다. 득쫑 – 달랏 노선 버스가 터미널에서 약 1.2km 떨어진 20번 국도에 정차하며 약 20,000동, 약 18:00까지 운행합니다(LocalVietnam, 2026년 5월). 프엉짱 공항버스는 2023년에 운행을 멈췄습니다.'),
    ('달랏 2층 버스는 얼마이고 어디를 가나요?', '지붕 없는 2층 버스(City Sightseeing)는 시내를 약 60분 동안 한 바퀴 돌며 달랏 시장, 달랏 기차역, 시립 꽃 정원, 바오다이 별궁, 수탉 성당, 크레이지 하우스에 정차합니다. 요금은 아직 공식 정보가 없으니 예약 사이트를 보거나 호텔에 물어보세요.'),
    ('달랏에서 버스는 여행자에게 편한가요?', '혼자, 짐이 적고 랑비앙이나 득쫑처럼 큰길 가까운 곳에 간다면 편합니다. 시내, 저녁, 단체나 가족 여행이라면 택시, 차량 호출 앱이나 오토바이 대여가 더 편합니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '버스 노선'), ('t3', '요금과 운행 시간'), ('t4', '터미널과 정류장'),
          ('t5', '여행자에게 맞는 노선'), ('t6', '리엔크엉 공항 버스'), ('t7', '2층 관광버스'), ('t8', '이용 팁'),
          ('t9', '버스, 택시, 오토바이')]
ko_more = [('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 버스, 직접 운전'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기'),
           ('taxi-da-lat', '달랏 택시: 대표번호와 요금'), ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스'),
           ('xe-khach-nha-trang-da-lat', '나짱 – 달랏 버스'), ('nui-langbiang-da-lat', '랑비앙산'),
           ('thue-xe-may-da-lat', '달랏 오토바이 대여')]
ko_src = list(zip(SRC_URLS, [
    'Vexere – 달랏 버스: 노선, 요금, 시간표 2026 (2026년 1월, 베트남어)',
    'Green SM – 달랏 시외버스터미널과 버스 노선 (2025년 3월, 베트남어)',
    'Samten Hills – 달랏 버스 노선 (2024년 12월, 베트남어)',
    'Khai Nam Transport – 달랏 – 득쫑 버스 (2026년 6월, 베트남어)',
    '자라이 신문 – 달랏 – 담롱 버스 노선 개통 (2024년 8월 1일, 베트남어)',
    '럼동 신문 – 달랏, 바오록 – 리엔크엉 공항 전기버스 제안 (2025년 5월, 베트남어)',
    'CafeF – 8월 1일부터 달랏 29인승 초과 차량 제한, 버스 제외 (2026년 7월 31일, 베트남어)',
    'Hop-on-hop-off-tickets – City Sightseeing Da Lat (영어)',
    'Traveloka – Da Lat double decker bus (영어)']))

make('ko', SLUG, DATE,
     '달랏 버스 2026: 노선, 요금, 운행 시간, 공항 버스 | LaDo',
     '달랏 버스 2026 – 노선, 요금, 운행 시간, 마이안다오 버스터미널, 랑비앙·공항 가는 버스와 2층 관광버스',
     '달랏 버스 2026: 마이안다오 버스터미널에서 득쫑, 락즈엉(랑비앙), 돈즈엉, 바오록, 쑤언쯔엉으로 가는 노선; 요금 약 20,000–50,000동, 약 5:30–18:00/19:00, 15–30분 간격; 리엔크엉 공항 버스, 2층 관광버스와 여행자 팁.',
     '<strong>달랏 버스</strong>는 가장 저렴한 이동 수단입니다. 득쫑, 락즈엉(랑비앙산), 돈즈엉으로 가는 노선은 보통 1회 약 20,000동이며 낮 시간 약 5:30부터 18:00–19:00까지 운행합니다. '
     '다만 달랏에는 호찌민시처럼 촘촘한 시내버스망이 없고, 노선은 주로 시내에서 주변 사로 나가며 시내 몇몇 거리를 지납니다. '
     '이 글은 여러 출처에 나오는 노선, 요금, 운행 시간, 타는 곳, 여행자에게 맞는 노선 – 그리고 출처마다 아직 다른 부분을 정리해 출발 전에 다시 확인할 수 있게 했습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '마이안다오 터미널에서 득쫑, 락즈엉(랑비앙), 돈즈엉, 바오록으로; 약 20,000–50,000동, 약 5:30–18:00/19:00; 리엔크엉 공항 버스, 2층 관광버스.'))

from builder import check_links
print('broken:', check_links())
