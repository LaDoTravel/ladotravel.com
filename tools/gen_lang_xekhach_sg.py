"""Bản tiếng Anh + tiếng Hàn của /blog/xe-khach-sai-gon-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng nhà xe: giữ nguyên tên, số tổng đài, nguồn đối chiếu; chỉ dịch mô tả. Không thêm số liệu mới."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT

SLUG = 'xe-khach-sai-gon-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


SRC_URLS = ['https://www.momo.vn/ve-xe/ve-xe-khach-tu-ho-chi-minh-di-da-lat',
            'https://www.momo.vn/blog/dat-ve-xe-di-da-lat-c101dt1684',
            'https://www.momo.vn/blog/dat-ve-xe-phuong-trang-di-da-lat-c101dt1740',
            'https://vinpearl.com/vi/nha-xe-di-da-lat',
            'https://vinwonders.com/?p=76842',
            'https://mia.vn/cam-nang-du-lich/nha-xe-giuong-doi-di-da-lat-19719',
            'https://mia.vn/cam-nang-du-lich/xe-phuong-trang-17836',
            'https://baolamdong.vn/thong-tin-can-biet/202402/top-6-nha-xe-limousine-sai-gon-di-da-lat-cap-nhat-moi-nhat-dat-ve-nhanh-9be08f2/',
            'https://www.vietnamtourism.com/vi/transport/ho-chi-minh-city-da-lat',
            'https://www.greensm.com/vn-vi/news/ben-xe-lien-tinh-da-lat',
            'https://tuoitre.vn/khoi-cong-cao-toc-tan-phu-bao-loc-vao-ngay-19-12-2025121611303771.htm']

FB = '<a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">%s</a>'

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the ''' + e('di-da-lat-bang-gi', 'How to get to Da Lat – plane, bus or self-drive') + ' guide. See also: ' + e('taxi-da-lat', 'taxis in Da Lat') + ', ' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat') + ', ' + e('thue-xe-o-to-da-lat', 'Da Lat car rental with driver') + '''.</p>
<h2 id="t1">Quick summary</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Distance</td><td>About 300 km, mostly on National Road 20 via Bao Loc</td></tr>
<tr><td>Travel time</td><td>About 6.5–8 hours (including 1–2 rest stops); longer on holidays and at Tet</td></tr>
<tr><td>Main bus companies</td><td>Phuong Trang (FUTA), Thanh Buoi, Phong Phu, An Anh, Nguyen Kim, Tien Oanh… – MoMo lists more than 20 companies on this route</td></tr>
<tr><td>Fares</td><td>Lowest fare on MoMo about 199,000 VND; sleeper and limousine seats usually about 250,000–450,000 VND; premium double cabins up to about 750,000 VND</td></tr>
<tr><td>Departure times</td><td>Almost around the clock: earliest about 0:00, latest about 23:30 (MoMo)</td></tr>
<tr><td>Departure points in Ho Chi Minh City</td><td>New Mien Dong Bus Station, Mien Tay Bus Station, An Suong Bus Station and the companies' own offices in the city centre</td></tr>
<tr><td>Arrival in Da Lat</td><td>Da Lat Intercity Bus Station (01 To Hien Thanh, Xuan Huong – Da Lat ward, about 2–3 km from the centre) or a company office in town</td></tr>
</tbody></table></div>
<p class="note">Fares in this guide are reference prices compiled from the sources listed at the end (2024–2026). They change by date, time, berth type and holiday – check the real fare on a booking site or call the bus company before you travel.</p>

<h2 id="t2">Saigon to Da Lat bus companies</h2>
<p>There are countless “top Da Lat bus companies” lists online, each with different phone numbers. LaDo only keeps companies whose <strong>hotline matches in at least two independent sources</strong>. Call the company directly to ask about times, fares and pickup points – LaDo does not sell tickets and takes no commission.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Bus company</th><th>Vehicle type (per sources)</th><th>Hotline</th><th>Cross-checked sources</th></tr></thead><tbody>
<tr><td><strong>Phuong Trang (FUTA Bus Lines)</strong><br><small>Most departures, roughly every 30 minutes</small></td><td>34-berth limousine sleeper</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (12/2024), MoMo (11/2024), VinWonders (7/2025), Mia (7/2026)</td></tr>
<tr><td><strong>Thanh Buoi</strong><br><small>Terminal on Le Hong Phong street, former District 5</small></td><td>Sleeper, double-berth limousine</td><td><a href="tel:19006079">1900 6079</a></td><td>Vinpearl (12/2024), VinWonders (7/2025), Vietnamtourism (12/2026)</td></tr>
<tr><td><strong>Phong Phu</strong></td><td>Limousine double cabins, premium cabins</td><td><a href="tel:19009222">1900 9222</a></td><td>Vinpearl (12/2024), Lam Dong Newspaper (2/2024), Mia (11/2025)</td></tr>
<tr><td><strong>An Anh Limousine</strong></td><td>Sleeper, limousine single and double cabins</td><td><a href="tel:19008678">1900 8678</a></td><td>Vinpearl (12/2024), Lam Dong Newspaper (2/2024), Mia (11/2025), VinWonders (7/2025)</td></tr>
<tr><td><strong>Nguyen Kim</strong></td><td>Cabins, single and double berths</td><td><a href="tel:19004699">1900 4699</a></td><td>Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Tien Oanh</strong><br><small>Many night departures, from about 23:00</small></td><td>34-berth sleeper, limousine double cabins</td><td><a href="tel:19006084">1900 6084</a></td><td>Lam Dong Newspaper (2/2024), Mia (11/2025)</td></tr>
</tbody></table></div>
<p class="note">Dien Linh, Long Van, Trong Minh, Kumho Samco, Tan Quang Dung, Thanh Binh Xanh, Limousine Amazing, Da Lat Oi and others also run this route, but sources give different phone numbers for them, so LaDo has not listed their numbers yet. To call one of them, search Google Maps for the company name + “Đà Lạt” and pick the listing with many recent reviews, or check a booking site. Found a wrong number? Message the ''' + FB % 'LaDo Travel Facebook page' + ''' so we can fix it.</p>

<h2 id="t3">Saigon to Da Lat bus fares by vehicle type</h2>
<div class="tblwrap"><table><thead><tr><th>Vehicle type</th><th>Reference fare</th><th>Best for</th></tr></thead><tbody>
<tr><td>Standard sleeper bus (34–40 berths, 2 levels)</td><td>About 200,000–320,000 VND</td><td>Budget travel, sleeping on the bus</td></tr>
<tr><td>Limousine sleeper (curtains, phone charging)</td><td>About 270,000–450,000 VND</td><td>A quieter ride, a wider berth</td></tr>
<tr><td>Limousine single / double cabins, 21–24 cabins</td><td>Single about 330,000–450,000 VND; double about 350,000–750,000 VND</td><td>Couples, families with small children, people who sleep badly on buses</td></tr>
</tbody></table></div>
<p class="note">Compiled from MoMo (10/2024 and the 2026 ticket page: lowest 199,000 VND, highest 699,000 VND), Vinpearl (12/2024), VinWonders (7/2025) and Mia (11/2025). International booking sites often show higher prices (Vietnamtourism lists from about 410,000 VND, 12/2026) because of service fees.</p>
<ul><li><strong>Holidays, Tet, weekends and December</strong>: fares can be higher and tickets sell out early – book a few days ahead, and a few weeks ahead for Tet.</li>
<li><strong>Double cabins</strong> are priced per cabin or per person depending on the company – ask clearly before you transfer money.</li>
<li>Travelling as 4–7 people, with small children, or wanting photo stops along the way: hiring a whole private car with driver (Vietnamtourism lists about 2,340,000 VND/car, 12/2026) is sometimes not much more than buying double-cabin tickets individually.</li></ul>

<h2 id="t4">Departure points in Ho Chi Minh City, arrival in Da Lat</h2>
<ul><li><strong>New Mien Dong Bus Station</strong> (former Thu Duc City, near the Suoi Tien Bus Station metro stop): many Da Lat buses depart here, including Phuong Trang.</li>
<li><strong>Mien Tay Bus Station</strong> (395 Kinh Duong Vuong) and <strong>An Suong Bus Station</strong>: convenient if you stay in the west, Binh Tan, Hoc Mon or Cu Chi.</li>
<li><strong>Company offices in the centre</strong> (former Districts 1 and 5, Tan Binh…): many limousine companies board at their own offices and have shuttle vans picking up across the inner city – ask when booking.</li>
<li><strong>In Da Lat</strong>: buses usually go into <strong>Da Lat Intercity Bus Station</strong> (01 To Hien Thanh, Xuan Huong – Da Lat ward, formerly Ward 3) or drop passengers at the company office in town. Some companies drop off along the way (Bao Loc, Di Linh, Duc Trong, Prenn Pass) and offer a free shuttle to hotels in the centre – ask beforehand.</li></ul>
<p>The road is mainly National Road 20 over the Bao Loc Pass, with a rest stop usually around Madagui or Bao Loc. The Tan Phu – Bao Loc expressway is under construction (started 12/2025) and not open yet. Want to stop along the way? ''' + e('khu-du-lich-rung-madagui', 'Madagui Forest') + ', ' + e('bao-loc-co-gi-choi', 'things to do in Bao Loc') + '''.</p>

<h2 id="t5">Which departure time is best?</h2>
<div class="tblwrap"><table><thead><tr><th>Departure</th><th>Arrive in Da Lat about</th><th>Pros and cons</th></tr></thead><tbody>
<tr><td>22:00 – 23:30 (night bus)</td><td>5:00 – 7:00 am</td><td>Sleep on the bus, save a hotel night, arrive in time for morning ''' + e('san-may-da-lat', 'cloud hunting') + '''; but you arrive before check-in</td></tr>
<tr><td>6:00 – 9:00 am</td><td>Afternoon</td><td>See the Bao Loc Pass scenery, check in on time; but the whole day goes on the road</td></tr>
<tr><td>Midday, afternoon</td><td>Evening</td><td>Fewer passengers, easier to get tickets; but you cross the pass after dark, with fog in the rainy season</td></tr>
</tbody></table></div>
<p>On the night bus, book a hotel that lets you leave luggage from the morning, or pay extra for early check-in. Early mornings in Da Lat can be just 12–15°C, so keep a jacket in your carry-on bag – see ''' + e('da-lat-thang-12', 'Da Lat weather in December') + '''.</p>

<h2 id="t6">Toilets on board, pets and luggage</h2>
<ul><li><strong>Buses with toilets:</strong> some limousine cabin buses have a WC on board – MoMo (10/2024) lists Long Van, Tan Quang Dung, Trong Minh, Tien Oanh (limousine) and Thanh Binh Xanh (double limousine) with WCs. Sleeper buses usually make 1–2 rest stops. Every bus is different, so ask the company when booking.</li>
<li><strong>Pets:</strong> there is no common rule – many companies do not allow dogs or cats in the passenger area; some accept them in a closed cage or carrier, in the luggage hold, or for an extra fee. Call the hotline first; don't turn up at the station and ask. With a large pet, a private car is easier.</li>
<li><strong>Luggage:</strong> suitcases go in the hold below; take only a small bag to your berth. Keep valuables, documents and power banks with you. Bringing a motorbike on the bus must be arranged in advance and is usually charged separately.</li>
<li><strong>Motion sickness:</strong> the Bao Loc and Prenn passes have many bends; if you get carsick, choose a lower berth near the front and eat lightly before the trip.</li></ul>

<h2 id="t7">Booking tickets and avoiding unlicensed buses</h2>
<ol><li><strong>Book</strong> through the hotline, the company's app or website, or a ticket site (Vexere, MoMo…). Check the company name, departure time, pickup point and berth type on the e-ticket.</li>
<li><strong>Don't buy tickets from strangers</strong> at the station gate or through unnamed social media pages; these are often unlicensed or “shared” buses not run by the company, which may leave passengers along the way.</li>
<li><strong>Arrive 15–30 minutes before departure</strong>; if you booked a shuttle, be ready early because it picks up at many places.</li>
<li><strong>Save the hotline and the bus number plate</strong>; if you leave something on the bus, call the hotline straight away with the departure time and seat number.</li>
<li><strong>The return trip</strong> (Da Lat – Saigon) at the end of a holiday and on Sunday afternoons is very busy – book your return at the same time as your outbound ticket.</li></ol>

<h2 id="t8">From the bus station to central Da Lat</h2>
<p>The intercity bus station is about 2–3 km from Xuan Huong Lake. Ask the company beforehand whether it offers a <strong>free shuttle</strong> to your hotel; if not, call a ''' + e('taxi-da-lat', 'taxi in Da Lat') + ' (Lado electric taxi, Green SM, Mai Linh…) – a few kilometres in the centre costs a few tens of thousands of dong. Want your own wheels in Da Lat? ' + e('thue-xe-may-da-lat', 'Rent a motorbike') + ' (many shops deliver to the bus station) or compare all vehicle types in ' + e('thue-xe-da-lat', 'Da Lat vehicle hire') + '''.</p>
'''
en_faq = [
    ('How much is the bus from Saigon to Da Lat?', 'A standard sleeper costs about 200,000–320,000 VND, a limousine sleeper about 270,000–450,000 VND and a limousine double cabin about 350,000–750,000 VND (reference prices 2024–2026). Fares can be higher on holidays and at Tet.'),
    ('What is the Phuong Trang hotline for Da Lat buses?', 'The Phuong Trang (FUTA Bus Lines) hotline is 1900 6067. Phuong Trang runs 34-berth limousine sleepers, roughly every 30 minutes, departing from New Mien Dong, Mien Tay and An Suong bus stations.'),
    ('How long is the bus from Saigon to Da Lat?', 'About 6.5 to 8 hours for roughly 300 km on National Road 20, including 1–2 rest stops. It can take longer on holidays, at Tet or when traffic is heavy on the Bao Loc Pass.'),
    ('Which Saigon to Da Lat buses have a toilet?', 'Some limousine cabin buses have a WC on board, for example according to MoMo: Long Van, Tan Quang Dung, Trong Minh, Tien Oanh (limousine) and Thanh Binh Xanh (double limousine). Sleeper buses usually stop along the way. Ask the company when booking, as every bus is different.'),
    ('Can I take a pet on the bus to Da Lat?', 'There is no common rule. Many companies do not allow dogs or cats in the passenger area; some accept them in a closed cage, in the luggage hold or for an extra fee. Call the company hotline before booking.'),
    ('Sleeper bus or limousine to Da Lat – which is better?', 'Sleeper buses are cheaper and suit budget travel. Limousines, especially cabin limousines, are roomier and quieter, with curtains or a private door, and some have a WC – good for couples, families with small children and people who sleep badly on buses.'),
    ('Which station does the Saigon to Da Lat bus leave from?', 'The main stations in Ho Chi Minh City are New Mien Dong, Mien Tay and An Suong; many limousine companies board at their own offices in the centre and run shuttle vans. In Da Lat, buses usually arrive at the intercity bus station (01 To Hien Thanh) or a company office.'),
    ('Night bus or day bus from Saigon to Da Lat?', 'A night bus (22:00–23:30) lets you sleep on board, arrive early in the morning and save a hotel night. A morning bus lets you see the Bao Loc Pass and check in on time. If you get carsick, avoid crossing the pass after dark in the rainy season.'),
]
en_toc = [('t1', 'Quick summary'), ('t2', 'Bus companies'), ('t3', 'Fares by vehicle type'), ('t4', 'Departure and arrival points'),
          ('t5', 'Best departure time'), ('t6', 'Toilets, pets, luggage'), ('t7', 'Booking and avoiding unlicensed buses'), ('t8', 'Bus station to the centre')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat: plane, bus, self-drive'), ('taxi-da-lat', 'Taxis in Da Lat: hotlines and fares'),
           ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'), ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'),
           ('thue-xe-da-lat', 'Da Lat vehicle hire: every option compared'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat 3-day, 2-night itinerary')]
en_src = list(zip(SRC_URLS, [
    'MoMo – Bus tickets from Ho Chi Minh City to Da Lat (2026 ticket page, Vietnamese)',
    'MoMo – Top 10 limousine bus companies to Da Lat (1/10/2024, Vietnamese)',
    'MoMo – Phuong Trang buses to Da Lat (8/11/2024, Vietnamese)',
    'Vinpearl – Top 16 bus companies to Da Lat (18/12/2024, Vietnamese)',
    'VinWonders – Buses from Saigon to Da Lat (30/7/2025, Vietnamese)',
    'Mia – Double-berth bus companies to Da Lat (28/11/2025, Vietnamese)',
    'Mia – Phuong Trang buses (7/2026, Vietnamese)',
    'Lam Dong Newspaper – Top 6 limousine companies from Saigon to Da Lat (2/2024, Vietnamese)',
    'Vietnamtourism – Ho Chi Minh City to Da Lat (updated 1/12/2026, Vietnamese)',
    'Green SM – Da Lat Intercity Bus Station (25/3/2025, Vietnamese)',
    'Tuoi Tre – Groundbreaking of the Tan Phu – Bao Loc expressway (12/2025, Vietnamese)']))

make('en', SLUG, DATE,
     'Saigon to Da Lat bus 2026: companies, fares, stations | LaDo',
     'Saigon to Da Lat bus 2026 – sleeper and limousine companies, fares, stations, departure times and tips',
     'Saigon to Da Lat bus 2026: about 300 km, 6.5–8 hours; Phuong Trang (FUTA) 1900 6067, Thanh Buoi, Phong Phu, An Anh, Nguyen Kim, Tien Oanh; sleeper, limousine and double-cabin fares about 200,000–750,000 VND; stations, night buses, toilets, pets.',
     'The <strong>Saigon to Da Lat bus</strong> is the cheapest and easiest way to reach Da Lat from Ho Chi Minh City: hundreds of sleeper, limousine and double-cabin buses run each day almost around the clock, '
     'covering about 300 km in roughly 6.5–8 hours. This guide collects the hotlines of the main bus companies, cross-checked across several sources, fares by vehicle type, departure points in Ho Chi Minh City, where you get off in Da Lat, '
     'buses with toilets, travelling with pets – and tips for choosing a departure that gets you there at a good time.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'About 300 km, 6.5–8 hours; Phuong Trang 1900 6067, Thanh Buoi, Phong Phu, An Anh, Nguyen Kim, Tien Oanh; sleeper, limousine, double cabin about 200,000–750,000 VND; stations, night buses, toilets, pets.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('di-da-lat-bang-gi', '달랏 가는 방법 – 비행기, 버스, 직접 운전') + ' 시리즈의 글입니다. 함께 보기: ' + k('taxi-da-lat', '달랏 택시') + ', ' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기') + ', ' + k('thue-xe-o-to-da-lat', '달랏 기사 포함 차량 대여') + '''.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>거리</td><td>약 300km, 주로 바오록(Bảo Lộc)을 지나는 20번 국도</td></tr>
<tr><td>소요 시간</td><td>약 6시간 30분 – 8시간 (휴게소 1–2회 포함); 공휴일, 뗏(설)에는 더 걸릴 수 있음</td></tr>
<tr><td>주요 버스 회사</td><td>프엉짱(Phương Trang, FUTA), 타인브어이(Thành Bưởi), 퐁푸(Phong Phú), 안안(An Anh), 응우옌낌(Nguyễn Kim), 띠엔오아인(Tiến Oanh) 등 – MoMo에는 이 노선을 운행하는 회사가 20곳 이상</td></tr>
<tr><td>요금</td><td>MoMo 최저 요금 약 199,000동; 슬리핑 버스, 리무진은 보통 약 250,000–450,000동; 고급 2인실은 약 750,000동까지</td></tr>
<tr><td>운행 시간</td><td>거의 24시간: 첫차 약 0:00, 막차 약 23:30 (MoMo)</td></tr>
<tr><td>호찌민시 출발지</td><td>신 미엔동 버스터미널(Bến xe Miền Đông mới), 미엔떠이 버스터미널(Bến xe Miền Tây), 안스엉 버스터미널(Bến xe An Sương)과 시내 각 회사 사무실</td></tr>
<tr><td>달랏 도착지</td><td>달랏 시외버스터미널(01 Tô Hiến Thành, 쑤언흐엉 – 달랏 동, 시내에서 약 2–3km) 또는 시내 회사 사무실</td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 글 끝에 적은 출처(2024–2026)를 모은 참고 요금입니다. 날짜, 시간, 좌석 종류, 공휴일에 따라 달라지니 출발 전에 예매 사이트에서 실제 요금을 확인하거나 버스 회사에 전화하세요.</p>

<h2 id="t2">사이공 – 달랏 버스 회사</h2>
<p>인터넷에는 “달랏행 버스 회사 TOP” 목록이 아주 많고, 사이트마다 전화번호가 다릅니다. LaDo는 <strong>서로 다른 출처 두 곳 이상에서 대표번호가 일치하는</strong> 회사만 남겼습니다. 시간, 요금, 탑승 장소는 버스 회사에 직접 전화해 물어보세요. LaDo는 표를 팔지 않고 수수료도 받지 않습니다.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>버스 회사</th><th>차량 종류 (출처 기준)</th><th>대표번호</th><th>대조한 출처</th></tr></thead><tbody>
<tr><td><strong>Phương Trang (FUTA Bus Lines)</strong><br><small>운행 편수가 가장 많고 거의 30분마다 출발</small></td><td>34석 리무진 슬리핑 버스</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (2024.12), MoMo (2024.11), VinWonders (2025.7), Mia (2026.7)</td></tr>
<tr><td><strong>Thành Bưởi</strong><br><small>옛 5군 레홍퐁(Lê Hồng Phong) 거리에 터미널</small></td><td>슬리핑 버스, 2인 침대 리무진</td><td><a href="tel:19006079">1900 6079</a></td><td>Vinpearl (2024.12), VinWonders (2025.7), Vietnamtourism (2026.12)</td></tr>
<tr><td><strong>Phong Phú</strong></td><td>리무진 2인실, 고급 객실</td><td><a href="tel:19009222">1900 9222</a></td><td>Vinpearl (2024.12), 럼동 신문 (2024.2), Mia (2025.11)</td></tr>
<tr><td><strong>An Anh Limousine</strong></td><td>슬리핑 버스, 리무진 1인실·2인실</td><td><a href="tel:19008678">1900 8678</a></td><td>Vinpearl (2024.12), 럼동 신문 (2024.2), Mia (2025.11), VinWonders (2025.7)</td></tr>
<tr><td><strong>Nguyễn Kim</strong></td><td>객실형, 1인·2인 침대</td><td><a href="tel:19004699">1900 4699</a></td><td>Vinpearl (2024.12), Mia (2025.11)</td></tr>
<tr><td><strong>Tiến Oanh</strong><br><small>야간 편이 많음, 약 23:00부터</small></td><td>34석 슬리핑 버스, 리무진 2인실</td><td><a href="tel:19006084">1900 6084</a></td><td>럼동 신문 (2024.2), Mia (2025.11)</td></tr>
</tbody></table></div>
<p class="note">디엔린(Điền Linh), 롱반(Long Vân), 쫑민(Trọng Minh), 금호삼코(Kumho Samco), 떤꽝중(Tân Quang Dũng), 타인빈싸인(Thanh Bình Xanh), Limousine Amazing, 달랏어이(Đà Lạt Ơi) 등도 이 노선을 운행하지만 출처마다 전화번호가 달라 LaDo는 아직 번호를 넣지 않았습니다. 이 회사들에 전화하려면 구글 지도에서 회사 이름 + “Đà Lạt”을 검색해 최근 리뷰가 많은 곳을 고르거나 예매 사이트를 확인하세요. 번호가 틀렸다면 ''' + FB % 'LaDo Travel 페이스북' + '''으로 알려 주세요.</p>

<h2 id="t3">사이공 – 달랏 버스 차량별 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차량 종류</th><th>참고 요금</th><th>이런 분께</th></tr></thead><tbody>
<tr><td>일반 슬리핑 버스 (34–40석, 2층)</td><td>약 200,000–320,000동</td><td>경비 절약, 버스에서 잠잘 수 있는 분</td></tr>
<tr><td>리무진 슬리핑 버스 (커튼, 휴대폰 충전)</td><td>약 270,000–450,000동</td><td>더 조용하고 넓은 침대를 원하는 분</td></tr>
<tr><td>리무진 1인실 / 2인실 (객실 21–24개)</td><td>1인실 약 330,000–450,000동; 2인실 약 350,000–750,000동</td><td>커플, 어린 자녀와 함께하는 가족, 버스에서 잠들기 어려운 분</td></tr>
</tbody></table></div>
<p class="note">MoMo(2024년 10월, 2026년 예매 페이지: 최저 199,000동, 최고 699,000동), Vinpearl(2024년 12월), VinWonders(2025년 7월), Mia(2025년 11월)를 모았습니다. 해외 예매 사이트는 서비스 수수료 때문에 보통 더 비싸게 표시됩니다(Vietnamtourism은 약 410,000동부터, 2026년 12월).</p>
<ul><li><strong>공휴일, 뗏, 주말, 12월</strong>: 요금이 오르고 표가 빨리 매진될 수 있습니다. 며칠 전에, 뗏에는 몇 주 전에 예매하세요.</li>
<li><strong>2인실</strong>은 회사에 따라 객실 단위 또는 1인 단위로 요금을 받습니다. 송금 전에 확실히 물어보세요.</li>
<li>4–7명이 함께 가거나 어린아이가 있거나 가는 길에 사진을 찍으며 쉬고 싶다면, 기사 포함 차량 한 대를 통째로 빌리는 것(Vietnamtourism 기준 차 한 대 약 2,340,000동, 2026년 12월)이 2인실 표를 따로 사는 것과 큰 차이가 없을 때도 있습니다.</li></ul>

<h2 id="t4">호찌민시 출발지, 달랏 하차 장소</h2>
<ul><li><strong>신 미엔동 버스터미널</strong>(옛 투득(Thủ Đức)시, 메트로 수이띠엔(Suối Tiên) 버스터미널역 근처): 프엉짱을 비롯해 달랏행 버스가 많이 출발합니다.</li>
<li><strong>미엔떠이 버스터미널</strong>(395 Kinh Dương Vương)과 <strong>안스엉 버스터미널</strong>: 서쪽, 빈떤(Bình Tân), 혹몬(Hóc Môn), 꾸찌(Củ Chi)에 머무는 분께 편리합니다.</li>
<li><strong>시내 회사 사무실</strong>(옛 1군, 5군, 떤빈(Tân Bình) 등): 많은 리무진 회사가 자체 사무실에서 태우고, 시내 곳곳으로 픽업 셔틀을 운영합니다. 예매할 때 물어보세요.</li>
<li><strong>달랏에서</strong>: 버스는 보통 <strong>달랏 시외버스터미널</strong>(01 Tô Hiến Thành, 쑤언흐엉 – 달랏 동, 옛 3동)에 들어가거나 시내 회사 사무실에서 내려 줍니다. 가는 길(바오록, 지린(Di Linh), 득쫑(Đức Trọng), 쁘렌(Prenn) 고개)에서 내려 주고 시내 호텔까지 무료 셔틀을 운영하는 회사도 있으니 미리 물어보세요.</li></ul>
<p>길은 주로 20번 국도로 바오록 고개를 넘고, 보통 마다구이(Madagui)나 바오록 부근에서 쉽니다. 떤푸 – 바오록(Tân Phú – Bảo Lộc) 고속도로는 공사 중(2025년 12월 착공)이라 아직 이용할 수 없습니다. 가는 길에 들르려면: ''' + k('khu-du-lich-rung-madagui', '마다구이 숲') + ', ' + k('bao-loc-co-gi-choi', '바오록 볼거리') + '''.</p>

<h2 id="t5">몇 시 버스가 좋을까?</h2>
<div class="tblwrap"><table><thead><tr><th>출발</th><th>달랏 도착 (약)</th><th>장단점</th></tr></thead><tbody>
<tr><td>22:00 – 23:30 (야간 버스)</td><td>오전 5:00 – 7:00</td><td>버스에서 자고 호텔 1박을 아끼며, 아침 ''' + k('san-may-da-lat', '운해 보기') + '''에 맞출 수 있음; 하지만 체크인 전에 도착</td></tr>
<tr><td>오전 6:00 – 9:00</td><td>오후</td><td>바오록 고개 풍경을 보고 제때 체크인; 하지만 하루를 길에서 보냄</td></tr>
<tr><td>점심, 오후</td><td>저녁</td><td>승객이 적어 표 구하기 쉬움; 하지만 어두울 때 고개를 넘고, 우기에는 안개</td></tr>
</tbody></table></div>
<p>야간 버스를 탄다면 아침부터 짐을 맡아 주는 호텔을 예약하거나 추가 요금을 내고 얼리 체크인하세요. 달랏의 이른 아침은 12–15°C까지 내려갈 수 있으니 기내용 가방에 겉옷을 챙기세요. ''' + k('da-lat-thang-12', '달랏 12월 날씨') + '''도 참고하세요.</p>

<h2 id="t6">버스 화장실, 반려동물, 짐</h2>
<ul><li><strong>화장실 있는 버스:</strong> 일부 리무진 객실 버스에는 화장실이 있습니다. MoMo(2024년 10월)는 롱반, 떤꽝중, 쫑민, 띠엔오아인(리무진), 타인빈싸인(2인 리무진)에 화장실이 있다고 적고 있습니다. 슬리핑 버스는 보통 1–2회 휴게소에 섭니다. 차마다 다르니 예매할 때 다시 물어보세요.</li>
<li><strong>반려동물:</strong> 공통 규정은 없습니다. 많은 회사가 객실에 개, 고양이를 태우지 않고, 일부는 닫힌 케이지나 가방에 넣어 짐칸에 싣거나 추가 요금을 받고 허용합니다. 터미널에 가서 묻지 말고 미리 대표번호로 전화하세요. 큰 반려동물과 함께라면 차량 대여가 더 쉽습니다.</li>
<li><strong>짐:</strong> 캐리어는 아래 짐칸에 싣고, 침대에는 작은 가방만 가져가세요. 귀중품, 서류, 보조배터리는 몸에 지니세요. 오토바이를 버스에 실으려면 미리 물어봐야 하며 보통 별도 요금이 있습니다.</li>
<li><strong>멀미:</strong> 바오록 고개와 쁘렌 고개는 굽은 길이 많습니다. 멀미를 잘 한다면 앞쪽 아래층 침대를 고르고 출발 전에 가볍게 드세요.</li></ul>

<h2 id="t7">예매 방법과 불법 버스 피하기</h2>
<ol><li><strong>예매</strong>는 대표번호, 회사 앱/웹사이트, 또는 예매 사이트(Vexere, MoMo 등)로 하세요. 전자 티켓에서 회사 이름, 출발 시간, 탑승 장소, 침대 종류를 확인하세요.</li>
<li><strong>낯선 사람에게 표를 사지 마세요.</strong> 터미널 입구에서 호객하거나 이름이 불분명한 SNS 페이지에서 파는 표는 정식 회사가 아닌 불법·“합승” 버스일 수 있고, 도중에 손님을 내려놓기도 합니다.</li>
<li><strong>출발 15–30분 전에 도착</strong>하세요. 셔틀을 예약했다면 여러 곳을 돌며 태우므로 일찍 준비하세요.</li>
<li><strong>대표번호와 버스 번호판을 저장</strong>하세요. 버스에 물건을 두고 내렸다면 바로 대표번호로 전화해 출발 시간과 좌석 번호를 알려 주세요.</li>
<li><strong>돌아오는 길</strong>(달랏 – 사이공)은 연휴 끝과 일요일 오후에 매우 붐빕니다. 가는 표를 살 때 돌아오는 표도 함께 예매하세요.</li></ol>

<h2 id="t8">버스터미널에서 달랏 시내로</h2>
<p>시외버스터미널은 쑤언흐엉 호수에서 약 2–3km 떨어져 있습니다. 호텔까지 <strong>무료 셔틀</strong>이 있는지 버스 회사에 미리 물어보고, 없으면 ''' + k('taxi-da-lat', '달랏 택시') + '(라도(Lado) 전기 택시, Green SM, 마이린(Mai Linh) 등)를 부르세요. 시내 몇 km는 수만 동 정도입니다. 달랏에서 직접 다니고 싶다면 ' + k('thue-xe-may-da-lat', '오토바이 대여') + '(터미널까지 배달해 주는 가게가 많음)를 이용하거나 ' + k('thue-xe-da-lat', '달랏 차량 대여 총정리') + '''에서 모든 탈것을 비교해 보세요.</p>
'''
ko_faq = [
    ('사이공에서 달랏 가는 버스는 얼마인가요?', '일반 슬리핑 버스는 약 200,000–320,000동, 리무진 슬리핑 버스는 약 270,000–450,000동, 리무진 2인실은 약 350,000–750,000동입니다(2024–2026 참고 요금). 공휴일, 뗏에는 더 비쌀 수 있습니다.'),
    ('달랏행 프엉짱 버스 대표번호는 무엇인가요?', '프엉짱(FUTA Bus Lines) 대표번호는 1900 6067입니다. 34석 리무진 슬리핑 버스를 거의 30분마다 운행하며 신 미엔동, 미엔떠이, 안스엉 버스터미널에서 출발합니다.'),
    ('사이공에서 달랏까지 버스로 얼마나 걸리나요?', '20번 국도로 약 300km, 휴게소 1–2회를 포함해 약 6시간 30분에서 8시간입니다. 공휴일, 뗏이나 바오록 고개가 막히면 더 걸릴 수 있습니다.'),
    ('화장실이 있는 사이공 – 달랏 버스는 어느 회사인가요?', '일부 리무진 객실 버스에 화장실이 있습니다. MoMo에 따르면 롱반, 떤꽝중, 쫑민, 띠엔오아인(리무진), 타인빈싸인(2인 리무진) 등입니다. 슬리핑 버스는 보통 도중에 휴게소에 섭니다. 차마다 다르니 예매할 때 물어보세요.'),
    ('달랏행 버스에 반려동물을 데려갈 수 있나요?', '공통 규정은 없습니다. 많은 회사가 객실에 개, 고양이를 태우지 않고, 일부는 닫힌 케이지에 넣어 짐칸에 싣거나 추가 요금을 받고 허용합니다. 예매 전에 대표번호로 물어보세요.'),
    ('달랏행 슬리핑 버스와 리무진 중 어느 쪽이 좋나요?', '슬리핑 버스는 더 저렴해 경비를 아끼기 좋습니다. 리무진, 특히 객실형 리무진은 더 넓고 조용하며 커튼이나 개별 문이 있고 화장실이 있는 차도 있어 커플, 어린 자녀가 있는 가족, 버스에서 잠들기 어려운 분께 맞습니다.'),
    ('사이공 – 달랏 버스는 어느 터미널에서 출발하나요?', '호찌민시의 주요 터미널은 신 미엔동, 미엔떠이, 안스엉 버스터미널입니다. 많은 리무진 회사가 시내 자체 사무실에서 태우고 셔틀을 운영합니다. 달랏에서는 보통 시외버스터미널(01 Tô Hiến Thành)이나 회사 사무실에 도착합니다.'),
    ('사이공 – 달랏 버스는 야간과 낮 중 언제가 좋나요?', '야간 버스(22:00–23:30)는 버스에서 자고 이른 아침 달랏에 도착해 호텔 1박을 아낄 수 있습니다. 아침 버스는 바오록 고개 풍경을 보고 제때 체크인할 수 있습니다. 멀미를 잘 한다면 우기에 어두울 때 고개를 넘는 것은 피하세요.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '버스 회사'), ('t3', '차량별 요금'), ('t4', '출발지와 하차 장소'),
          ('t5', '좋은 출발 시간'), ('t6', '화장실, 반려동물, 짐'), ('t7', '예매와 불법 버스 피하기'), ('t8', '터미널에서 시내로')]
ko_more = [('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 버스, 직접 운전'), ('taxi-da-lat', '달랏 택시: 대표번호와 요금'),
           ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기'), ('thue-xe-may-da-lat', '달랏 오토바이 대여'),
           ('thue-xe-da-lat', '달랏 차량 대여 총정리'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정')]
ko_src = list(zip(SRC_URLS, [
    'MoMo – 호찌민시 – 달랏 버스표 (2026년 예매 페이지, 베트남어)',
    'MoMo – 달랏행 리무진 버스 회사 TOP 10 (2024년 10월 1일, 베트남어)',
    'MoMo – 달랏행 프엉짱 버스 (2024년 11월 8일, 베트남어)',
    'Vinpearl – 달랏행 버스 회사 TOP 16 (2024년 12월 18일, 베트남어)',
    'VinWonders – 사이공에서 달랏 가는 버스 (2025년 7월 30일, 베트남어)',
    'Mia – 달랏행 2인 침대 버스 회사 (2025년 11월 28일, 베트남어)',
    'Mia – 프엉짱 버스 (2026년 7월, 베트남어)',
    '럼동 신문 – 사이공 – 달랏 리무진 회사 TOP 6 (2024년 2월, 베트남어)',
    'Vietnamtourism – 호찌민시에서 달랏 (2026년 12월 1일 업데이트, 베트남어)',
    'Green SM – 달랏 시외버스터미널 (2025년 3월 25일, 베트남어)',
    '뚜오이째(Tuổi Trẻ) – 떤푸 – 바오록 고속도로 착공 (2025년 12월, 베트남어)']))

make('ko', SLUG, DATE,
     '사이공 – 달랏 버스 2026: 버스 회사, 요금, 터미널 | LaDo',
     '사이공 – 달랏 버스 2026 – 슬리핑 버스·리무진 회사, 요금, 터미널, 운행 시간과 팁',
     '사이공(호찌민) – 달랏 버스 2026: 약 300km, 6.5–8시간; 프엉짱(FUTA) 1900 6067, 타인브어이, 퐁푸, 안안, 응우옌낌, 띠엔오아인; 슬리핑 버스·리무진·2인실 약 200,000–750,000동; 터미널, 야간 버스, 화장실, 반려동물.',
     '<strong>사이공 – 달랏 버스</strong>는 호찌민시에서 달랏까지 가장 저렴하고 편한 방법입니다. 매일 수백 편의 슬리핑 버스, 리무진, 2인실 버스가 거의 24시간 운행하며, '
     '약 300km를 6시간 30분–8시간 정도에 갑니다. 이 글은 여러 출처로 대조한 주요 버스 회사 대표번호, 차량별 요금, 호찌민시 출발지, 달랏 하차 장소, '
     '화장실 있는 버스, 반려동물 동반 – 그리고 좋은 시간에 도착하는 버스 고르는 팁을 정리했습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '약 300km, 6.5–8시간; 프엉짱 1900 6067, 타인브어이, 퐁푸, 안안, 응우옌낌, 띠엔오아인; 슬리핑 버스·리무진·2인실 약 200,000–750,000동; 터미널, 야간 버스, 화장실, 반려동물.'))

from builder import check_links
print('broken:', check_links())
