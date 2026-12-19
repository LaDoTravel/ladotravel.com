"""Bản tiếng Anh + tiếng Hàn của /blog/taxi-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng tổng đài: giữ nguyên tên hãng, số điện thoại, nguồn đối chiếu; chỉ dịch mô tả. Không thêm số liệu mới."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT

SLUG = 'taxi-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


SRC_URLS = ['https://lamdongtours.com/phuong-tien-di-da-lat/taxi-da-lat/',
            'https://blog.vexere.com/taxi-da-lat/',
            'https://www.greensm.com/vn-vi/news/taxi-da-lat',
            'https://www.greensm.com/vn-vi/news/lado-taxi-va-xanh-sm-dua-vinfast-vf-3-thanh-phuong-tien-du-lich-dac-biet-tai-da-lat',
            'https://mia.vn/cam-nang-du-lich/thong-tin-taxi-lado-17812',
            'https://mia.vn/cam-nang-du-lich/tong-hop-cac-hang-taxi-da-lat-19582',
            'https://vinpearl.com/vi/taxi-da-lat',
            'https://www.grab.com/vn/blog/lienkhuong-dalat/',
            'https://www.grab.com/vn/blog/driver/lamdong/',
            'https://localvietnam.com/lam-dong/dalat/from-airport-to-dalat/',
            'https://nhandan.vn/ocop/xu-phat-nhieu-truong-hop-quang-cao-kinh-doanh-taxi-trai-phep-tai-lam-dong-post726280.html']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the guide ''' + e('di-da-lat-bang-gi', 'How to get to Da Lat – plane, bus, self-drive') + '. See also: ' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat') + ', ' + e('thue-xe-o-to-da-lat', 'Da Lat car rental with driver') + ', ' + e('thue-xe-da-lat-di-nha-trang', 'hiring a car from Da Lat to Nha Trang') + '''.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Main companies</td><td>Lado (VinFast electric taxis), Green SM (formerly Xanh SM – electric taxis), Mai Linh, Quoc Te, Sao Do, Da Lat Taxi Cooperative</td></tr>
<tr><td>Flag fall</td><td>About 5,000–15,000 VND depending on the company (Green SM charges 30,500 VND for the first 2 km)</td></tr>
<tr><td>Per km (4-seat car)</td><td>About 11,500–15,500 VND/km at first, cheaper on longer trips; 7-seat cars about 13,500–18,700 VND/km</td></tr>
<tr><td>Short trip in the centre</td><td>About 5 km usually costs about 70,000–80,000 VND (based on the companies' fare tables)</td></tr>
<tr><td>Lien Khuong Airport – centre</td><td>About 30 km; taxi about 250,000–450,000 VND depending on source and time</td></tr>
<tr><td>Night, holidays and Tet</td><td>Can be about 10–30% higher than daytime; call 10–15 minutes ahead</td></tr>
<tr><td>Apps</td><td>Lado (own app), Green SM, Grab (GrabCar on the airport route; GrabBike within the province)</td></tr>
</tbody></table></div>
<p class="note">Prices here are reference figures compiled from the sources listed at the end (mainly Lam Dong Tours, updated 24 November 2026). Companies can change fares at any time – check with the hotline or the app before you go.</p>

<h2 id="t2">Da Lat taxi phone numbers</h2>
<p>Online you will find many lists of "15 taxi companies in Da Lat", but the phone numbers differ from page to page. LaDo only kept numbers that <strong>match in at least two independent sources</strong>; where sources disagree, the number is left out.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Company</th><th>Vehicles</th><th>Hotline</th><th>Cross-checked with</th></tr></thead><tbody>
<tr><td><strong>Taxi Lado</strong><br><small>Taxi company from Lam Dong; has its own booking app</small></td><td>VinFast electric cars (switched over in Lam Dong from 8 Feb 2025), 4 and 7 seats</td><td><a href="tel:19001111">1900 1111</a> · branch <a href="tel:02633666777">0263 3666 777</a></td><td>Lam Dong Tours (11/2026), Green SM (2/2025), Mia (2/2025), Vexere (4/2025)</td></tr>
<tr><td><strong>Green SM (Xanh SM)</strong><br><small>Electric taxis, book in the app or by phone</small></td><td>VinFast electric cars</td><td><a href="tel:1555">1555</a> (from 14 Apr 2026, replacing 1900 2088)</td><td>Lam Dong Tours (11/2026), Green SM</td></tr>
<tr><td><strong>Taxi Mai Linh</strong></td><td>Petrol cars, 4 and 7 seats</td><td><a href="tel:1055">1055</a> · Da Lat <a href="tel:02633511511">0263 3511 511</a></td><td>Lam Dong Tours (11/2026), Vexere (4/2025), Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Taxi Quoc Te</strong></td><td>4 and 7 seats</td><td><a href="tel:02633525252">0263 3525 252</a></td><td>Lam Dong Tours (11/2026), Green SM (2/2025), Vinpearl (12/2024), Mia (11/2025)</td></tr>
<tr><td><strong>Taxi Sao Do (Red Star)</strong><br><small>Low flag fall</small></td><td>4 and 7 seats</td><td><a href="tel:02633959595">0263 3959 595</a></td><td>Lam Dong Tours (11/2026), Vexere (4/2025), Vinpearl (12/2024)</td></tr>
<tr><td><strong>Da Lat Taxi Cooperative</strong></td><td>4 and 7 seats</td><td><a href="tel:02633556655">0263 3556 655</a></td><td>Lam Dong Tours (11/2026), Vinpearl (12/2024)</td></tr>
</tbody></table></div>
<p class="note">Thang Loi, Hoa Binh, Phuong Trang and Vina Gold are also mentioned in Da Lat, but each source gives a different number, so LaDo has not listed them. To call one of them, search the company name + "Da Lat" on Google Maps and pick the listing with many recent reviews. Spotted a wrong number? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>

<h2 id="t3">Da Lat taxi fares 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Company</th><th>Flag fall (4 / 7 seats)</th><th>4-seat car</th><th>7-seat car</th></tr></thead><tbody>
<tr><td>Lado</td><td>15,000 / 15,000 VND</td><td>11,800 VND/km; after 26 km 10,500 VND/km</td><td>18,700 VND/km; after 26 km 13,500 VND/km</td></tr>
<tr><td>Green SM</td><td>30,500 VND for the first 2 km</td><td colspan="2">15,500 VND/km (km 3–12) · 14,500 VND/km (km 13–25) · 12,500 VND/km (from km 26)</td></tr>
<tr><td>Mai Linh</td><td>10,000 / 11,000 VND</td><td>13,900 VND/km under 30 km; 10,300 VND/km over 30 km</td><td>15,800 VND/km under 30 km; 13,600 VND/km over 30 km</td></tr>
<tr><td>Quoc Te</td><td>10,000 / 10,000 VND</td><td>15,000 VND/km under 30 km; 11,500 VND/km over 30 km</td><td>18,500 VND/km under 30 km; 13,500 VND/km over 30 km</td></tr>
<tr><td>Sao Do</td><td>5,000 / 5,000 VND</td><td>12,000 VND/km; from about km 21: 9,000 VND/km</td><td>13,500 VND/km; from about km 21: 10,000 VND/km</td></tr>
<tr><td>Da Lat Taxi Cooperative</td><td>11,500 / 12,500 VND</td><td>12,500 VND/km; long trips 9,000 VND/km</td><td>13,500 VND/km; long trips 10,000 VND/km</td></tr>
</tbody></table></div>
<p class="note">Source: Lam Dong Tours (updated 24 November 2026). Each company's flag fall covers a different short distance (a few hundred metres to 2 km), so don't compare flag falls alone – compare the <strong>total fare for the trip</strong>.</p>
<ul><li><strong>Example:</strong> a trip of about 5 km in the centre (say, from Da Lat Market to a hotel on the edge of town) comes to about <strong>70,000–80,000 VND</strong> in a 4-seat car by the table above; a 7-seat car is about 20–30% more.</li>
<li><strong>Going to outlying sights</strong> such as Tuyen Lam Lake, Cau Dat or Ta Nung: ask the driver beforehand whether they will wait or come back for you, because getting a car back in the afternoon from a quiet spot can be hard. For several sights in a day, <a href="#t8">hiring a car by the hour</a> is usually better value.</li>
<li><strong>Electric taxis</strong> (Lado, Green SM) are smooth and have no petrol smell – easier for people who get carsick on the hills.</li></ul>

<h2 id="t4">Lien Khuong Airport taxis</h2>
<p>Lien Khuong Airport (Duc Trong commune) is about <strong>30 km</strong> from central Da Lat, about 35–50 minutes via the Lien Khuong – Prenn expressway. Sources give different one-way fares for a 4-seat taxi: about <strong>250,000–350,000 VND</strong> (Vexere, 4/2025), <strong>250,000–400,000 VND</strong> (LocalVietnam, 5/2026), and about <strong>350,000–450,000 VND</strong> on the meter (Lam Dong Tours, 11/2026) – toll and airport fees may be added.</p>
<ul><li>Use the official taxi rank outside the arrivals hall, not touts inside the terminal. Agree on an all-in price or ask for the meter before you set off.</li>
<li>In 2022, Lam Dong fined several people <strong>posing as taxi companies</strong> in ads on Google, Zalo and Facebook to carry passengers from Lien Khuong Airport; passengers in these cars often paid 2–2.5 times the price of a genuine company car (Nhan Dan newspaper, 11/2022). Call the company's real hotline or book in an app.</li>
<li>For groups of 3–4, lots of luggage or late-night arrivals, a pre-booked transfer (about 250,000–330,000 VND for a 4-seat car) is often the same price as a taxi or cheaper, and someone is waiting for you. Full comparison of taxis, Grab, transfers and buses: ''' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat') + '''.</li>
<li><strong>Taxi from Da Lat to the airport:</strong> call the hotline or book the evening before if you fly early; allow about 50 minutes on the road plus check-in time.</li></ul>

<h2 id="t5">Grab and Green SM: booking by app</h2>
<ul><li><strong>Green SM (Xanh SM):</strong> electric taxis, book in the Green SM app or on 1555. From August 2025, Lado and Green SM added VinFast VF 3 cars for tourists in Da Lat and Duc Trong, bookable in the Lado or Green SM app or on 1900 1111 (Green SM, 21 Aug 2025).</li>
<li><strong>Grab:</strong> GrabCar runs a fixed route between Lien Khuong Airport and Da Lat, with a pickup queue area at the airport from 8 Jan 2026 (Grab). Within Lam Dong province there is GrabBike (motorbike taxi) (Grab, updated 12/2025). Waiting for a Grab car in the city can take longer than an electric taxi – check the app first.</li>
<li><strong>Lado app:</strong> book a Lado taxi and see the estimated fare before you confirm.</li>
<li>Why use an app: you know the price in advance, the plate number and driver's name are saved, and lost items are easier to recover. Install the app and link a card before your trip, as phone signal is weak at some outlying sights.</li></ul>

<h2 id="t6">Taxi from Da Lat to Nha Trang and further</h2>
<p>Da Lat – Nha Trang is about 135–140 km over the Khanh Le Pass. A metered taxi on a long route is usually poor value; call the hotline and ask for an <strong>all-in contract price</strong>, or hire a private car with driver – a 7-seat car costs about 2,000,000–2,200,000 VND one way (2026 reference price). Travelling alone or as a couple, a shared limousine van is much cheaper.</p>
<ul><li>Private car prices, shared limousines, pass conditions and photo stops: ''' + e('thue-xe-da-lat-di-nha-trang', 'hiring a car from Da Lat to Nha Trang or Mui Ne') + '''.</li>
<li>Day trips to far-off sights (Pongour Falls, Dambri, Ta Nung…): ''' + e('thue-xe-o-to-da-lat', 'car with driver') + ' or a ' + e('tour-da-lat-1-ngay', 'Da Lat day tour') + '''.</li>
<li>Mountain passes can have landslides and fog in the rainy season: see ''' + e('di-deo-doc-da-lat-an-toan', 'driving Da Lat\'s passes safely') + '''.</li></ul>

<h2 id="t7">Cheap taxis, 24-hour taxis and avoiding fake taxis</h2>
<ol><li><strong>To save money:</strong> compare the total fare, not just the flag fall. On short trips the companies differ little; on trips over 20–30 km, companies whose per-km rate drops early (Sao Do and Da Lat Taxi Cooperative from about km 21) are cheaper. For 3–4 people, a 4-seat taxi is usually cheaper than a motorbike taxi each.</li>
<li><strong>24-hour taxis:</strong> the big companies take bookings by phone day and night. At night and during holidays and Tet fares can be about 10–30% higher and there are fewer cars – call 10–15 minutes ahead (Vexere, 4/2025).</li>
<li><strong>Avoid fake taxis:</strong> only take cars with a company logo and a meter; don't get into cars offered by strangers at bus stations or the night market. Check the plate matches the text message or app.</li>
<li><strong>Ask before you go:</strong> airport fees, tolls, waiting fees; for far-off sights, ask for an all-in return price.</li>
<li><strong>Photograph the plate</strong> and send it to family when travelling alone at night; keep the receipt or trip history in case you leave something behind.</li></ol>

<h2 id="t8">When to hire a car instead of a taxi</h2>
<div class="tblwrap"><table><thead><tr><th>If you plan to…</th><th>Choose</th></tr></thead><tbody>
<tr><td>Make a few short trips in the centre, go to the night market in the evening</td><td>Taxi, electric taxi, GrabBike</td></tr>
<tr><td>Visit several sights in a day, including outlying ones</td><td>Hire a car by the hour or day: about 200,000–350,000 VND/hour, a full day of 6–8 hours about 1,200,000–1,800,000 VND (Vexere, 4/2025) – see ''' + e('thue-xe-o-to-da-lat', 'car with driver') + '''</td></tr>
<tr><td>Travel freely as a group of young friends, used to driving</td><td>''' + e('thue-xe-may-da-lat', 'Rent a motorbike') + ', ' + e('thue-xe-tu-lai-da-lat', 'a self-drive car') + ' or ' + e('thue-xe-dien-da-lat', 'a VF3 electric car') + '''</td></tr>
<tr><td>No driving licence</td><td>Taxi, car with driver, or ''' + e('thue-xe-khong-can-bang-lai-da-lat', 'vehicles that need no licence') + '''</td></tr>
</tbody></table></div>
<p>Every kind of vehicle in Da Lat compared in one guide: ''' + e('thue-xe-da-lat', 'vehicle rental in Da Lat') + '.</p>'

en_faq = [
    ('What is the Da Lat taxi phone number?', 'Hotlines that match across several sources: Lado 1900 1111 (branch 0263 3666 777), Green SM (Xanh SM) 1555, Mai Linh 1055 or 0263 3511 511, Quoc Te 0263 3525 252, Sao Do 0263 3959 595, Da Lat Taxi Cooperative 0263 3556 655.'),
    ('How much is a taxi in Da Lat per km?', 'A 4-seat car is about 11,500–15,500 VND/km at first and gets cheaper on longer trips; a 7-seat car about 13,500–18,700 VND/km. Flag fall is about 5,000–15,000 VND; Green SM charges 30,500 VND for the first 2 km (Lam Dong Tours, 11/2026).'),
    ('How much is a taxi from Lien Khuong Airport to Da Lat?', 'About 250,000–450,000 VND one way in a 4-seat car depending on the company, time and source; toll and airport fees may be added. Use the official taxi rank, or pre-book a transfer for about 250,000–330,000 VND.'),
    ('How long does a taxi from Da Lat to Lien Khuong Airport take?', 'About 35–50 minutes for the 30 km via the Lien Khuong – Prenn expressway. Book ahead, especially for early-morning flights.'),
    ('Which Da Lat taxi is cheapest?', 'On short trips the companies differ little. Sao Do has a low flag fall (5,000 VND); on long trips Sao Do and Da Lat Taxi Cooperative lower their per-km rate from about km 21. Compare the total fare and ask for an all-in price for long trips.'),
    ('Are there 24-hour taxis in Da Lat?', 'Yes. Big companies such as Lado, Mai Linh and Green SM take bookings by phone and app day and night; at night and during holidays and Tet fares can be about 10–30% higher, so call 10–15 minutes ahead.'),
    ('Can I take a taxi from Da Lat to Nha Trang?', 'Yes, but the route is about 135–140 km, so ask for an all-in contract price rather than using the meter. A private 7-seat car with driver costs about 2,000,000–2,200,000 VND one way; for one or two people a shared limousine is cheaper.'),
    ('Is there Grab or Xanh SM in Da Lat?', 'Yes. Green SM (Xanh SM) runs electric taxis in Da Lat, bookable in the app or on 1555. Grab has GrabCar on the Lien Khuong Airport – Da Lat route and GrabBike within the province; waiting for a Grab car in the city can take longer than a taxi.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Taxi phone numbers'), ('t3', 'Taxi fares 2026'), ('t4', 'Lien Khuong Airport taxis'),
          ('t5', 'Grab and Green SM apps'), ('t6', 'Taxi to Nha Trang and further'), ('t7', 'Cheap, 24-hour and fake taxis'),
          ('t8', 'When to hire a car instead')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat: plane, bus, self-drive'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat: taxi, Grab, transfer, bus'),
           ('thue-xe-o-to-da-lat', 'Da Lat car rental: self-drive and with driver'), ('thue-xe-may-da-lat', 'Da Lat motorbike rental 2026'),
           ('tour-da-lat-1-ngay', 'Da Lat day tours'), ('di-deo-doc-da-lat-an-toan', 'Driving Da Lat\'s mountain passes safely')]
en_src = list(zip(SRC_URLS, [
    'Lam Dong Tours – Da Lat taxis: fares and company phone numbers (updated 24 Nov 2026, Vietnamese)',
    'Vexere – Da Lat taxis: 10 companies (22 Apr 2025, Vietnamese)',
    'Green SM – Da Lat taxis (17 Feb 2025, Vietnamese)',
    'Green SM – Lado Taxi and Xanh SM bring VinFast VF 3 to Da Lat tourism (21 Aug 2025, Vietnamese)',
    'Mia – Lado taxi information (12 Feb 2025, Vietnamese)',
    'Mia – Da Lat taxi companies (8 Nov 2025, Vietnamese)',
    'Vinpearl – Da Lat taxis (18 Dec 2024, Vietnamese)',
    'Grab – GrabCar on the Lien Khuong – Da Lat route (Vietnamese)',
    'Grab – Two-wheel Grab in Lam Dong (updated 11 Dec 2025, Vietnamese)',
    'LocalVietnam – From Airport to Dalat (28 May 2026)',
    'Nhan Dan – Fines for illegal taxi advertising in Lam Dong (22 Nov 2022, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat taxi 2026: phone numbers, fares per km, airport taxi | LaDo',
     'Da Lat taxi 2026 – company phone numbers, fares per km, electric taxis, Grab, Lien Khuong Airport taxis and trips to Nha Trang',
     'Da Lat taxi 2026: Lado (VinFast electric) 1900 1111, Mai Linh 1055, Green SM (Xanh SM) 1555, Quoc Te, Sao Do; flag fall 5,000–15,000 VND, about 11,500–18,700 VND/km; Lien Khuong Airport taxis, Nha Trang trips, night taxis and avoiding fake taxis.',
     'Taxis in <strong>Da Lat</strong> in 2026 are mostly electric: Lado has switched its Lam Dong fleet to VinFast electric cars and Green SM (formerly Xanh SM) also runs electric taxis, '
     'alongside familiar companies such as Mai Linh, Quoc Te and Sao Do. This guide brings together hotline numbers cross-checked across several sources, a per-km fare table, '
     'Lien Khuong Airport taxi prices, taxis to Nha Trang, getting a car at night, and tips to avoid overcharging fake taxis.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'Lado 1900 1111, Mai Linh 1055, Green SM 1555, Quoc Te, Sao Do; about 11,500–18,700 VND/km, airport taxi 250,000–450,000 VND, Nha Trang trips, night taxis, avoiding fake taxis.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('di-da-lat-bang-gi', '달랏 가는 방법 – 비행기, 버스, 자가 운전') + ' 시리즈의 글입니다. 함께 보기: ' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기') + ', ' + k('thue-xe-o-to-da-lat', '달랏 기사 포함 차량 대여') + ', ' + k('thue-xe-da-lat-di-nha-trang', '달랏–나트랑 차량 대여') + '''.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>주요 택시 회사</td><td>라도(Lado, 빈패스트 전기 택시), 그린 SM(Green SM, 옛 이름 Xanh SM – 전기 택시), 마이린(Mai Linh), 꾸옥떼(Quốc Tế), 사오도(Sao Đỏ), 달랏 택시 협동조합</td></tr>
<tr><td>기본요금</td><td>회사별 약 5,000–15,000동 (그린 SM은 첫 2km에 30,500동)</td></tr>
<tr><td>km당 요금 (4인승)</td><td>처음 구간 약 11,500–15,500동/km, 멀리 갈수록 저렴; 7인승 약 13,500–18,700동/km</td></tr>
<tr><td>시내 짧은 이동</td><td>약 5km에 보통 약 70,000–80,000동 (각 회사 요금표 기준)</td></tr>
<tr><td>리엔크엉 공항 – 시내</td><td>약 30km; 택시 약 250,000–450,000동 (출처·시간대에 따라 다름)</td></tr>
<tr><td>야간, 공휴일, 뗏(설)</td><td>낮보다 약 10–30% 비쌀 수 있음; 10–15분 전에 미리 호출</td></tr>
<tr><td>앱</td><td>라도(자체 앱), 그린 SM, 그랩(공항 노선 GrabCar; 성 내 GrabBike)</td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 글 끝에 적은 자료(주로 2026년 11월 24일 업데이트된 Lam Dong Tours)를 모은 참고 가격입니다. 회사가 언제든 요금을 바꿀 수 있으니 출발 전 콜센터나 앱에서 확인하세요.</p>

<h2 id="t2">달랏 택시 콜센터 번호</h2>
<p>인터넷에는 "달랏 택시 회사 15곳" 같은 목록이 많지만 사이트마다 전화번호가 다릅니다. LaDo는 <strong>서로 다른 출처 두 곳 이상에서 일치하는 번호</strong>만 남겼고, 출처마다 다른 회사는 표에 넣지 않았습니다.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>회사</th><th>차량</th><th>콜센터</th><th>대조한 출처</th></tr></thead><tbody>
<tr><td><strong>Taxi Lado</strong><br><small>람동 지역 택시 회사; 자체 호출 앱 운영</small></td><td>빈패스트 전기차 (람동에서 2025년 2월 8일부터 전환), 4·7인승</td><td><a href="tel:19001111">1900 1111</a> · 지점 <a href="tel:02633666777">0263 3666 777</a></td><td>Lam Dong Tours (2026/11), Green SM (2025/2), Mia (2025/2), Vexere (2025/4)</td></tr>
<tr><td><strong>Green SM (Xanh SM)</strong><br><small>전기 택시, 앱 또는 콜센터로 예약</small></td><td>빈패스트 전기차</td><td><a href="tel:1555">1555</a> (2026년 4월 14일부터, 1900 2088 대체)</td><td>Lam Dong Tours (2026/11), Green SM</td></tr>
<tr><td><strong>Taxi Mai Linh</strong></td><td>휘발유 차량 4·7인승</td><td><a href="tel:1055">1055</a> · 달랏 <a href="tel:02633511511">0263 3511 511</a></td><td>Lam Dong Tours (2026/11), Vexere (2025/4), Vinpearl (2024/12), Mia (2025/11)</td></tr>
<tr><td><strong>Taxi Quốc Tế</strong></td><td>4·7인승</td><td><a href="tel:02633525252">0263 3525 252</a></td><td>Lam Dong Tours (2026/11), Green SM (2025/2), Vinpearl (2024/12), Mia (2025/11)</td></tr>
<tr><td><strong>Taxi Sao Đỏ (Red Star)</strong><br><small>기본요금이 낮음</small></td><td>4·7인승</td><td><a href="tel:02633959595">0263 3959 595</a></td><td>Lam Dong Tours (2026/11), Vexere (2025/4), Vinpearl (2024/12)</td></tr>
<tr><td><strong>달랏 택시 협동조합 (HTX Taxi Đà Lạt)</strong></td><td>4·7인승</td><td><a href="tel:02633556655">0263 3556 655</a></td><td>Lam Dong Tours (2026/11), Vinpearl (2024/12)</td></tr>
</tbody></table></div>
<p class="note">탕로이(Thắng Lợi), 호아빈(Hòa Bình), 프엉짱(Phương Trang), 비나골드(Vina Gold)도 달랏에서 언급되지만 출처마다 번호가 달라 아직 넣지 않았습니다. 이 회사들을 부르려면 구글 지도에서 회사 이름 + "Đà Lạt"을 검색해 최근 리뷰가 많은 페이지를 고르세요. 번호가 틀렸다면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>

<h2 id="t3">2026년 달랏 택시 요금</h2>
<div class="tblwrap"><table><thead><tr><th>회사</th><th>기본요금 (4 / 7인승)</th><th>4인승</th><th>7인승</th></tr></thead><tbody>
<tr><td>Lado</td><td>15,000 / 15,000동</td><td>11,800동/km; 26km 이후 10,500동/km</td><td>18,700동/km; 26km 이후 13,500동/km</td></tr>
<tr><td>Green SM</td><td>첫 2km 30,500동</td><td colspan="2">15,500동/km (3–12km) · 14,500동/km (13–25km) · 12,500동/km (26km부터)</td></tr>
<tr><td>Mai Linh</td><td>10,000 / 11,000동</td><td>30km 미만 13,900동/km; 30km 초과 10,300동/km</td><td>30km 미만 15,800동/km; 30km 초과 13,600동/km</td></tr>
<tr><td>Quốc Tế</td><td>10,000 / 10,000동</td><td>30km 미만 15,000동/km; 30km 초과 11,500동/km</td><td>30km 미만 18,500동/km; 30km 초과 13,500동/km</td></tr>
<tr><td>Sao Đỏ</td><td>5,000 / 5,000동</td><td>12,000동/km; 약 21km부터 9,000동/km</td><td>13,500동/km; 약 21km부터 10,000동/km</td></tr>
<tr><td>달랏 택시 협동조합</td><td>11,500 / 12,500동</td><td>12,500동/km; 장거리 9,000동/km</td><td>13,500동/km; 장거리 10,000동/km</td></tr>
</tbody></table></div>
<p class="note">출처: Lam Dong Tours (2026년 11월 24일 업데이트). 회사마다 기본요금이 적용되는 거리(수백 m~2km)가 달라서 기본요금만 비교하지 말고 <strong>전체 요금</strong>을 비교하세요.</p>
<ul><li><strong>예시:</strong> 시내에서 약 5km(예: 달랏 시장에서 시 외곽 호텔까지)를 위 표로 계산하면 4인승 약 <strong>70,000–80,000동</strong>; 7인승은 약 20–30% 더 비쌉니다.</li>
<li><strong>뚜옌럼 호수, 꺼우덧, 따눙 같은 외곽 명소</strong>에 갈 때는 기사에게 기다려 주거나 다시 데리러 올 수 있는지 미리 물어보세요. 한적한 곳에서는 오후에 돌아오는 차를 잡기 어려울 수 있습니다. 하루에 여러 곳을 돈다면 <a href="#t8">시간제 차량 대여</a>가 보통 더 이득입니다.</li>
<li><strong>전기 택시</strong>(라도, 그린 SM)는 조용하고 기름 냄새가 없어 언덕길에서 멀미하는 사람에게 편합니다.</li></ul>

<h2 id="t4">리엔크엉 공항 택시</h2>
<p>리엔크엉(Liên Khương) 공항(득쫑 사)은 달랏 시내에서 약 <strong>30km</strong>, 리엔크엉–쁘렌 고속도로로 약 35–50분 거리입니다. 4인승 편도 택시 요금은 출처마다 다릅니다: 약 <strong>250,000–350,000동</strong>(Vexere, 2025/4), <strong>250,000–400,000동</strong>(LocalVietnam, 2026/5), 미터 택시 약 <strong>350,000–450,000동</strong>(Lam Dong Tours, 2026/11) – 통행료, 공항 진입료가 추가될 수 있습니다.</p>
<ul><li>도착 홀 밖 공식 택시 승강장을 이용하고, 터미널 안에서 호객하는 사람을 따라가지 마세요. 출발 전에 총액을 정하거나 미터기를 켜 달라고 하세요.</li>
<li>2022년 람동성은 구글, 잘로, 페이스북에 <strong>택시 회사를 사칭</strong>해 광고하며 리엔크엉 공항 승객을 태운 여러 명에게 벌금을 부과했습니다. 이런 차를 탄 승객은 정식 택시의 2–2.5배를 내는 경우가 많았습니다(Nhân Dân 신문, 2022/11). 회사의 정확한 콜센터 번호로 부르거나 앱으로 예약하세요.</li>
<li>3–4명, 짐이 많거나 늦은 밤 도착이라면 사전 예약 픽업(4인승 약 250,000–330,000동)이 택시와 비슷하거나 더 싸고, 기사가 미리 기다립니다. 택시·그랩·픽업·버스 전체 비교: ''' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기') + '''.</li>
<li><strong>달랏에서 공항 가는 택시:</strong> 이른 비행기라면 전날 저녁에 콜센터로 예약하세요. 이동 약 50분에 수속 시간을 더해 계산하세요.</li></ul>

<h2 id="t5">그랩, 그린 SM: 앱으로 호출</h2>
<ul><li><strong>그린 SM(Xanh SM):</strong> 전기 택시, 그린 SM 앱 또는 1555로 예약. 2025년 8월부터 라도와 그린 SM은 달랏과 득쫑에서 관광객용 빈패스트 VF 3 차량을 추가했으며, 라도·그린 SM 앱이나 1900 1111로 예약할 수 있습니다(Green SM, 2025년 8월 21일).</li>
<li><strong>그랩:</strong> 리엔크엉 공항–달랏 고정 노선 GrabCar가 있고, 2026년 1월 8일부터 공항에 그랩 대기 구역이 있습니다(Grab). 람동성 안에서는 GrabBike(오토바이 택시)를 쓸 수 있습니다(Grab, 2025/12 업데이트). 시내에서 그랩 차량은 전기 택시보다 오래 기다릴 수 있으니 먼저 앱을 확인하세요.</li>
<li><strong>라도 앱:</strong> 라도 택시를 부르고 예약 전에 예상 요금을 볼 수 있습니다.</li>
<li>앱의 장점: 요금을 미리 알고, 차량 번호와 기사 이름이 저장되며, 두고 내린 물건을 찾기 쉽습니다. 외곽 일부 명소는 휴대폰 신호가 약하니 여행 전에 앱을 설치하고 카드를 연결해 두세요.</li></ul>

<h2 id="t6">달랏에서 나트랑 등 장거리 택시</h2>
<p>달랏–나트랑은 칸레(Khánh Lê) 고개를 넘어 약 135–140km입니다. 장거리 미터 택시는 보통 손해이니 콜센터에 <strong>전체 계약 요금</strong>을 문의하거나 기사 포함 차량을 빌리세요 – 7인승 편도 약 2,000,000–2,200,000동(2026년 참고 가격). 혼자나 둘이라면 합승 리무진이 훨씬 쌉니다.</p>
<ul><li>전용 차량 요금, 합승 리무진, 고갯길 상황과 사진 포인트: ''' + k('thue-xe-da-lat-di-nha-trang', '달랏–나트랑·무이네 차량 대여') + '''.</li>
<li>먼 명소(뽕구르 폭포, 담브리, 따눙 등) 당일 여행: ''' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ' 또는 ' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''.</li>
<li>우기에는 고갯길에 산사태와 안개가 있을 수 있습니다: ''' + k('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전') + '''도 참고하세요.</li></ul>

<h2 id="t7">저렴한 택시, 24시간 택시, 가짜 택시 피하기</h2>
<ol><li><strong>아끼려면:</strong> 기본요금이 아니라 전체 요금을 비교하세요. 짧은 거리는 회사별 차이가 크지 않고, 20–30km 넘는 장거리는 km당 요금이 일찍 내려가는 회사(사오도, 달랏 택시 협동조합은 약 21km부터)가 더 쌉니다. 3–4명이면 각자 오토바이 택시보다 4인승 택시가 보통 더 저렴합니다.</li>
<li><strong>24시간 택시:</strong> 큰 회사들은 밤낮으로 콜센터 예약을 받습니다. 야간·공휴일·뗏에는 요금이 약 10–30% 비싸고 차가 적으니 10–15분 전에 부르세요(Vexere, 2025/4).</li>
<li><strong>가짜 택시 피하기:</strong> 회사 로고와 미터기가 있는 차만 타고, 버스터미널이나 야시장에서 낯선 사람이 권하는 차는 타지 마세요. 차량 번호가 문자나 앱과 일치하는지 확인하세요.</li>
<li><strong>출발 전에 확인:</strong> 공항 요금, 통행료, 대기 요금; 먼 곳은 왕복 총액을 물어보세요.</li>
<li>밤에 혼자 탈 때는 <strong>차량 번호를 찍어</strong> 가족에게 보내고, 영수증이나 이용 기록을 남겨 두면 분실물을 찾기 쉽습니다.</li></ol>

<h2 id="t8">택시 대신 차량을 빌리는 게 나은 경우</h2>
<div class="tblwrap"><table><thead><tr><th>계획</th><th>추천</th></tr></thead><tbody>
<tr><td>시내 짧은 이동 몇 번, 저녁 야시장</td><td>택시, 전기 택시, GrabBike</td></tr>
<tr><td>하루에 외곽 포함 여러 명소</td><td>시간제·하루 차량 대여: 약 200,000–350,000동/시간, 6–8시간 하루 약 1,200,000–1,800,000동(Vexere, 2025/4) – ''' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ''' 참고</td></tr>
<tr><td>자유롭게, 젊은 친구들끼리, 운전에 익숙함</td><td>''' + k('thue-xe-may-da-lat', '오토바이 대여') + ', ' + k('thue-xe-tu-lai-da-lat', '셀프 드라이브 차량') + ', ' + k('thue-xe-dien-da-lat', 'VF3 전기차') + '''</td></tr>
<tr><td>운전면허 없음</td><td>택시, 기사 포함 차량, 또는 ''' + k('thue-xe-khong-can-bang-lai-da-lat', '면허가 필요 없는 탈것') + '''</td></tr>
</tbody></table></div>
<p>달랏의 모든 탈것을 한 글에서 비교: ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리') + '.</p>'

ko_faq = [
    ('달랏 택시 전화번호는?', '여러 출처에서 일치하는 번호: 라도 1900 1111(지점 0263 3666 777), 그린 SM(Xanh SM) 1555, 마이린 1055 또는 0263 3511 511, 꾸옥떼 0263 3525 252, 사오도 0263 3959 595, 달랏 택시 협동조합 0263 3556 655.'),
    ('달랏 택시 요금은 km당 얼마인가요?', '4인승은 처음 구간 약 11,500–15,500동/km이고 멀리 갈수록 저렴해집니다. 7인승은 약 13,500–18,700동/km. 기본요금은 약 5,000–15,000동이며, 그린 SM은 첫 2km에 30,500동입니다(Lam Dong Tours, 2026/11).'),
    ('리엔크엉 공항에서 달랏까지 택시비는?', '4인승 편도 약 250,000–450,000동(회사, 시간, 출처에 따라 다름)이며 통행료, 공항 요금이 추가될 수 있습니다. 공식 택시 승강장을 이용하거나 약 250,000–330,000동에 픽업을 미리 예약하세요.'),
    ('달랏에서 리엔크엉 공항까지 택시로 얼마나 걸리나요?', '리엔크엉–쁘렌 고속도로로 30km, 약 35–50분입니다. 특히 아침 일찍 비행기라면 미리 예약하세요.'),
    ('달랏에서 저렴한 택시는?', '짧은 거리는 회사별 차이가 크지 않습니다. 사오도는 기본요금이 낮고(5,000동), 장거리에서는 사오도와 달랏 택시 협동조합이 약 21km부터 km당 요금을 낮춥니다. 전체 요금을 비교하고 먼 곳은 총액을 물어보세요.'),
    ('달랏에 24시간 택시가 있나요?', '네. 라도, 마이린, 그린 SM 같은 큰 회사는 밤낮으로 콜센터와 앱 예약을 받습니다. 야간·공휴일·뗏에는 약 10–30% 비쌀 수 있으니 10–15분 전에 부르세요.'),
    ('달랏에서 나트랑까지 택시로 갈 수 있나요?', '가능하지만 약 135–140km라서 미터 대신 전체 계약 요금을 물어보세요. 기사 포함 7인승 전용 차량은 편도 약 2,000,000–2,200,000동이고, 인원이 적으면 합승 리무진이 더 쌉니다.'),
    ('달랏에 그랩이나 Xanh SM이 있나요?', '있습니다. 그린 SM(Xanh SM)이 달랏에서 전기 택시를 운영하며 앱이나 1555로 예약합니다. 그랩은 리엔크엉 공항–달랏 노선 GrabCar와 성 내 GrabBike가 있고, 시내에서 그랩 차량은 택시보다 오래 기다릴 수 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '택시 콜센터 번호'), ('t3', '2026년 택시 요금'), ('t4', '리엔크엉 공항 택시'),
          ('t5', '그랩, 그린 SM 앱'), ('t6', '나트랑 등 장거리 택시'), ('t7', '저렴한·24시간·가짜 택시'),
          ('t8', '차량 대여가 나은 경우')]
ko_more = [('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 버스, 자가 운전'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기: 택시, 그랩, 픽업, 버스'),
           ('thue-xe-o-to-da-lat', '달랏 차량 대여: 셀프 드라이브와 기사 포함'), ('thue-xe-may-da-lat', '2026 달랏 오토바이 대여'),
           ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전')]
ko_src = list(zip(SRC_URLS, [
    'Lam Dong Tours – 달랏 택시 요금과 회사별 전화번호 (2026년 11월 24일 업데이트, 베트남어)',
    'Vexere – 달랏 택시 회사 10곳 (2025년 4월 22일, 베트남어)',
    'Green SM – 달랏 택시 (2025년 2월 17일, 베트남어)',
    'Green SM – 라도 택시와 Xanh SM, 달랏 관광용 빈패스트 VF 3 도입 (2025년 8월 21일, 베트남어)',
    'Mia – 라도 택시 정보 (2025년 2월 12일, 베트남어)',
    'Mia – 달랏 택시 회사 모음 (2025년 11월 8일, 베트남어)',
    'Vinpearl – 달랏 택시 (2024년 12월 18일, 베트남어)',
    'Grab – 리엔크엉–달랏 노선 GrabCar (베트남어)',
    'Grab – 람동성 2륜 그랩 (2025년 12월 11일 업데이트, 베트남어)',
    'LocalVietnam – From Airport to Dalat (2026년 5월 28일, 영어)',
    'Nhân Dân 신문 – 람동성 불법 택시 광고 처벌 (2022년 11월 22일, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 택시 2026: 콜센터 번호, km당 요금, 공항 택시 | LaDo',
     '달랏 택시 2026 – 회사별 콜센터 번호, km당 요금, 전기 택시, 그랩, 리엔크엉 공항 택시와 나트랑 이동',
     '달랏 택시 2026: 라도(빈패스트 전기) 1900 1111, 마이린 1055, 그린 SM 1555, 꾸옥떼, 사오도; 기본요금 5,000–15,000동, km당 약 11,500–18,700동; 리엔크엉 공항 택시, 나트랑 이동, 야간 택시, 가짜 택시 피하는 법.',
     '2026년 <strong>달랏 택시</strong>는 대부분 전기 택시입니다. 라도(Lado)는 람동성 차량을 빈패스트 전기차로 바꿨고, 그린 SM(옛 이름 Xanh SM)도 전기 택시를 운영하며, '
     '마이린, 꾸옥떼, 사오도 같은 익숙한 회사도 있습니다. 이 글에는 여러 출처로 대조한 콜센터 번호, km당 요금표, '
     '리엔크엉 공항 택시 요금, 나트랑행 택시, 밤에 차 부르는 법, 바가지 가짜 택시를 피하는 요령을 모았습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '라도 1900 1111, 마이린 1055, 그린 SM 1555, 꾸옥떼, 사오도; km당 약 11,500–18,700동, 공항 택시 250,000–450,000동, 나트랑 이동, 야간·가짜 택시.'))

from builder import check_links
print('broken:', check_links())
