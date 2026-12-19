"""Bản tiếng Anh + tiếng Hàn của /blog/xe-khach-nha-trang-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 19/12/2026).
Bảng nhà xe: giữ nguyên tên, số tổng đài, nguồn đối chiếu; chỉ dịch mô tả. Không thêm số liệu mới."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT

SLUG = 'xe-khach-nha-trang-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


SRC_URLS = ['https://vinpearl.com/vi/xe-da-lat-nha-trang',
            'https://vinwonders.com/vi/bai-viet-du-lich/review-nha-xe-da-lat-nha-trang/',
            'https://www.greensm.com/vn-vi/news/xe-di-nha-trang',
            'https://www.greensm.com/vn-vi/news/tu-nha-trang-di-da-lat-bao-nhieu-km',
            'https://mia.vn/cam-nang-du-lich/thong-tin-nha-xe-khanh-phong-19106',
            'https://mia.vn/cam-nang-du-lich/thong-tin-nha-xe-cuc-tung-17823',
            'https://mia.vn/cam-nang-du-lich/ben-xe-phia-nam-nha-trang-17711',
            'https://toplist.vn/top-list/nha-xe-uy-tin-nhat-chay-tuyen-nha-trang-da-lat-44883.htm',
            'https://www.momo.vn/ve-xe/ve-xe-khach-tu-khanh-hoa-di-lam-dong',
            'https://www.vietnamtourism.com/vi/transport/da-lat-nha-trang',
            'https://tuoitre.vn/deo-khanh-le.html']

FB = '<a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">%s</a>'

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the ''' + e('di-da-lat-bang-gi', 'How to get to Da Lat – plane, bus or self-drive') + ' guide. See also: ' + e('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus') + ', ' + e('thue-xe-da-lat-di-nha-trang', 'private car from Da Lat to Nha Trang') + ', ' + e('taxi-da-lat', 'taxis in Da Lat') + '''.</p>
<h2 id="t1">Quick summary</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Distance</td><td>About 134–135 km on National Road 27C over the Khanh Le Pass; about 179 km on the detour via National Road 1 – 27B – Ngoan Muc Pass</td></tr>
<tr><td>Travel time</td><td>About 3–4 hours by bus (the detour takes about 1 hour longer)</td></tr>
<tr><td>Bus companies</td><td>Phuong Trang (FUTA), Cuc Tung, Khanh Phong, Vu Huong, Lac Hong, The Sinh Tourist, Cat Thien Hai, An Phu Travel… – MoMo lists about 14 companies on the Khanh Hoa – Lam Dong route</td></tr>
<tr><td>Fares</td><td>Usually about 120,000–300,000 VND per person; VIP limousines and cabins about 400,000–680,000 VND at some companies</td></tr>
<tr><td>Departure times</td><td>Most buses run in the daytime, about 6:00–17:30; a few night departures on long-distance routes passing through</td></tr>
<tr><td>Pickup in Nha Trang</td><td>Nha Trang South Bus Station (Vo Nguyen Giap Avenue, about 8 km from the centre), company offices in the city, hotel pickup (depending on the company)</td></tr>
<tr><td>Arrival in Da Lat</td><td>Da Lat Intercity Bus Station (01 To Hien Thanh, Xuan Huong – Da Lat ward) or a company office in the centre</td></tr>
</tbody></table></div>
<p class="note">Fares and times in this guide are reference information compiled from the sources listed at the end (2024–2026). Prices change by date, vehicle type and holiday – call the company hotline or check a booking site before you travel.</p>

<h2 id="t2">Nha Trang to Da Lat bus companies</h2>
<p>Every “top Nha Trang – Da Lat bus companies” list online gives different phone numbers. LaDo only keeps companies whose <strong>hotline matches in at least two independent sources</strong>. Call the company directly to ask about times, fares and pickup points – LaDo does not sell tickets and takes no commission.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>Bus company</th><th>Vehicle type, times (per sources)</th><th>Hotline</th><th>Cross-checked sources</th></tr></thead><tbody>
<tr><td><strong>Phuong Trang (FUTA Bus Lines)</strong><br><small>Pickup and drop-off at Da Lat Bus Station – Nha Trang South Bus Station</small></td><td>Sleeper / limousine sleeper; reference fare about 135,000–200,000 VND</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (8/2025), Green SM (2/2025), VinWonders (7/2025)</td></tr>
<tr><td><strong>Cuc Tung</strong><br><small>Da Lat office: 01 To Hien Thanh; Nha Trang: 198 Ngo Gia Tu</small></td><td>16-seat vans, sleepers, 9–11-seat limousines; about 12 trips a day, from Nha Trang about 6:00–17:00, from Da Lat about 6:30–17:30</td><td><a href="tel:19006606">1900 6606</a></td><td>Mia (7/2026), Vinpearl (8/2025), Toplist</td></tr>
<tr><td><strong>Khanh Phong</strong><br><small>Nha Trang: 4 Tran Phu; Da Lat: 37 Nguyen Van Cu (per Mia)</small></td><td>11-seat limousine; Mia (8/2025) lists 4 trips a day each way, fare about 160,000–230,000 VND</td><td><a href="tel:02583595595">0258 3595 595</a><br><a href="tel:02583823999">0258 3823 999</a></td><td>Mia (8/2025), Vinpearl (8/2025), Green SM (2/2025)</td></tr>
<tr><td><strong>Vu Huong</strong></td><td>16-seat van; Green SM lists a trip about every 2 hours, fare about 120,000–150,000 VND</td><td><a href="tel:0913660078">0913 660 078</a></td><td>Vinpearl (8/2025), Green SM (2/2025)</td></tr>
</tbody></table></div>
<p class="note">Lac Hong, The Sinh Tourist (Sinh Cafe), Hanh Cafe, Cat Thien Hai, An Phu Travel, Dalat Open, Nam Phuong, Xe Nha… also run this route, but sources give different phone numbers or addresses (some still with old area codes), so LaDo has not listed their numbers. To call them, search Google Maps for the company name + “Nha Trang” or “Da Lat” and pick a listing with many recent reviews, or check a booking site (MoMo, Vexere…). If you find a wrong number, message the ''' + FB % 'LaDo Travel Facebook page' + ''' so we can fix it.</p>

<h2 id="t3">Nha Trang to Da Lat bus fares by vehicle type</h2>
<div class="tblwrap"><table><thead><tr><th>Vehicle type</th><th>Reference fare</th><th>Best for</th></tr></thead><tbody>
<tr><td>16–29-seat bus</td><td>About 120,000–180,000 VND</td><td>Budget travel, light luggage</td></tr>
<tr><td>Sleeper (34–45 berths)</td><td>About 135,000–250,000 VND</td><td>Lying down to rest, people with sore backs</td></tr>
<tr><td>9–11-seat limousine (wide seats, often door-to-door pickup)</td><td>About 160,000–300,000 VND; VIP versions about 430,000–600,000 VND at some companies</td><td>Faster, fewer stops, hotel pickup</td></tr>
<tr><td>VIP cabin / limousine with private compartments</td><td>From about 400,000 VND (Vietnamtourism, 12/2026)</td><td>Couples, travellers who want privacy</td></tr>
</tbody></table></div>
<p class="note">Compiled from Vinpearl (8/2025: about 100,000–400,000 VND depending on the company), Green SM (2/2025: about 135,000–240,000 VND), VinWonders (7/2025: about 180,000–250,000 VND), MoMo (Khanh Hoa – Lam Dong ticket page: lowest 180,000 VND, highest 680,000 VND) and Vietnamtourism (1/12/2026: lowest about 250,000 VND, limousines from 300,000 VND – international sites often add a service fee). Fares in 2025 articles may have risen since.</p>
<ul><li><strong>Holidays, Tet, weekends and December</strong> (Christmas, New Year, ''' + e('festival-hoa-da-lat-2026', 'Da Lat Flower Festival') + '''): buses sell out early – book a few days ahead.</li>
<li><strong>Hotel pickup</strong>: ask exactly which areas get free pickup; if you stay far from the centre you may have to go to a meeting point.</li>
<li><strong>Long-distance buses</strong> (from Quy Nhon, Da Nang… to Da Lat via Nha Trang) also sell Nha Trang – Da Lat tickets, including night departures; ask when the bus actually reaches Nha Trang, as it may be late.</li></ul>

<h2 id="t4">Departure times: which bus to take?</h2>
<p>Unlike the Saigon route, Nha Trang – Da Lat buses run mainly in the <strong>daytime</strong>: VinWonders (7/2025) lists the earliest bus at about 7:00 and the latest at about 17:30; Cuc Tung has departures from about 6:00 (Mia, 7/2026). MoMo shows departures from 0:00 to 23:30 because it includes long-distance buses passing through.</p>
<div class="tblwrap"><table><thead><tr><th>Leave at</th><th>Arrive around</th><th>Pros and cons</th></tr></thead><tbody>
<tr><td>6:00 – 9:00</td><td>10:00 – 13:00</td><td>You cross the pass in daylight with less fog and reach Da Lat in time for lunch and an afternoon out. The best choice.</td></tr>
<tr><td>11:00 – 14:00</td><td>Afternoon</td><td>Arrive around check-in time; in the rainy season (about September – December) afternoons on the pass are often rainy and foggy</td></tr>
<tr><td>16:00 – 17:30</td><td>Evening</td><td>Saves a beach day; but you cross the pass at dusk, and in bad weather the pass may be closed at certain hours</td></tr>
</tbody></table></div>
<p>Da Lat is much colder than Nha Trang (evenings can be only 13–16°C), so keep a jacket in your carry-on bag – see ''' + e('da-lat-thang-12', 'Da Lat weather in December') + '''.</p>

<h2 id="t5">Where to board in Nha Trang and get off in Da Lat</h2>
<ul><li><strong>Nha Trang South Bus Station</strong>: on Vo Nguyen Giap Avenue (former Dien Toan commune), about 8 km from the centre; city bus no. 6 runs from the centre about every 20 minutes (Mia, 1/2025). Phuong Trang and Cuc Tung depart from here.</li>
<li><strong>Company offices in the city</strong> (around Tran Phu, Ngo Gia Tu, Hung Vuong streets…): many limousine and tourist bus companies (The Sinh Tourist, Khanh Phong…) board at their offices or pick up from hotels in the centre.</li>
<li><strong>In Da Lat</strong>: buses usually arrive at the <strong>Da Lat Intercity Bus Station</strong> (01 To Hien Thanh, about 2–3 km from Xuan Huong Lake) or drop passengers at the company office; limousines often drop off at hotels in the centre. From the bus station to the centre you can call a ''' + e('taxi-da-lat', 'Da Lat taxi') + ' or ask a ' + e('thue-xe-may-da-lat', 'motorbike rental') + ''' shop to deliver a bike to the station.</li>
<li><strong>The other way (Da Lat – Nha Trang)</strong>: the same companies, boarding at the Da Lat Intercity Bus Station or their offices, with similar times.</li></ul>

<h2 id="t6">The route: Khanh Le Pass and the detour</h2>
<p>Buses take the shortest road, <strong>National Road 27C</strong>: from Nha Trang through Dien Khanh and Khanh Vinh, up the <strong>Khanh Le Pass</strong> (about 33 km long, with many bends), then through the forests of ''' + e('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park') + ''' into Da Lat. The scenery is beautiful, but the climb is long and the bends are sharp.</p>
<ul><li><strong>Rainy season (about September – December)</strong>: landslides are common on the pass. In 2026 Tuoi Tre reported traffic being stopped in 30-minute rounds to clear landslides (23/10), people and vehicles banned from the pass at certain hours in bad weather (11/11), and a pothole-ridden stretch of National Road 27C being patched (29/11). Before you go, call the bus company to ask whether the pass is open that day.</li>
<li><strong>When the pass is closed</strong>: buses take the detour via National Road 1 – 27B (through Cam Ranh and former Ninh Thuan) and up the Ngoan Muc Pass, about 179 km in total and about 1 hour longer. The company may change the departure time or cancel.</li>
<li>Buses won't stop on the pass for photos – for that, ''' + e('thue-xe-da-lat-di-nha-trang', 'hire a private car with a driver') + '. If you drive yourself, read ' + e('di-deo-doc-da-lat-an-toan', 'how to ride Da Lat mountain passes safely') + '''.</li></ul>

<h2 id="t7">Luggage, pets and carsickness</h2>
<ul><li><strong>Carsickness:</strong> the Khanh Le Pass has bend after bend – if you get carsick, choose a front seat (limousine) or a lower berth, eat lightly beforehand, take motion-sickness medicine 30 minutes before as directed on the box, and avoid looking at your phone on the pass.</li>
<li><strong>Luggage:</strong> 9–11-seat limousines have small boots, so each passenger should usually bring just 1 suitcase + 1 backpack – with more luggage, tell the company in advance or choose a sleeper with a large luggage hold.</li>
<li><strong>Pets:</strong> there is no common rule. VinWonders (7/2025) says Lac Hong Limousine accepts pets; ask other companies first, they usually require a closed cage. With a large dog, a private car is easier.</li>
<li><strong>Lost items:</strong> save the hotline, the bus licence plate and the departure time; call as soon as you notice.</li></ul>

<h2 id="t8">Bus or private car?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Bus / shared limousine</th><th>Private car with driver</th></tr></thead><tbody>
<tr><td>Price</td><td>About 120,000–300,000 VND per person</td><td>Vietnamtourism (12/2026) lists about 960,000 VND per car; other 7-seat price lists about 2.0–2.2 million VND one way</td></tr>
<tr><td>Time</td><td>3–4 hours, several pickup and drop-off points</td><td>About 2.5–3.5 hours</td></tr>
<tr><td>Photo stops</td><td>No</td><td>Yes, as agreed</td></tr>
<tr><td>Best for</td><td>1–3 people on a budget</td><td>Groups of 4–7, families with small children, lots of luggage, pets</td></tr>
</tbody></table></div>
<p>Private car prices, surcharges and choosing a driver: ''' + e('thue-xe-da-lat-di-nha-trang', 'Da Lat to Nha Trang car hire') + '. Once in Da Lat and want to get around on your own: ' + e('thue-xe-da-lat', 'compare vehicle hire options in Da Lat') + ', or plan your stops with a ' + e('lich-trinh-da-lat', 'Da Lat itinerary') + '''.</p>
'''
en_faq = [
    ('How much is the bus from Nha Trang to Da Lat?', 'Usually about 120,000–300,000 VND per person: 16–29-seat buses about 120,000–180,000 VND, sleepers about 135,000–250,000 VND, 9–11-seat limousines about 160,000–300,000 VND (reference prices 2025–2026). VIP buses and cabins can cost 400,000 VND or more.'),
    ('Does Phuong Trang run Nha Trang to Da Lat, and what is the hotline?', 'Yes. Phuong Trang (FUTA Bus Lines) runs the Nha Trang – Da Lat route, with pickup and drop-off at Nha Trang South Bus Station and Da Lat Bus Station; hotline 1900 6067.'),
    ('How long is the bus from Nha Trang to Da Lat?', 'About 3–4 hours for roughly 135 km over the Khanh Le Pass (National Road 27C). When the pass is closed, buses take the detour via the Ngoan Muc Pass, about 179 km and about 1 hour longer.'),
    ('What time is the first bus from Nha Trang to Da Lat?', 'Most companies have departures from about 6:00–7:00 (Cuc Tung from about 6:00), with the last bus around 16:00–17:30. Some long-distance buses passing through Nha Trang run at night. Ask the company for exact times before booking.'),
    ('Do Nha Trang – Da Lat limousines pick up from hotels?', 'Many 9–11-seat limousine companies pick up from hotels in central Nha Trang and drop off at hotels in central Da Lat. The free pickup area depends on the company – ask when booking.'),
    ('Which station does the Nha Trang to Da Lat bus leave from?', 'Nha Trang South Bus Station (Vo Nguyen Giap Avenue, about 8 km from the centre) and the companies\' offices in the city. In Da Lat, buses usually arrive at the intercity bus station (01 To Hien Thanh) or a company office.'),
    ('Do buses run over the Khanh Le Pass in the rainy season?', 'Usually yes, but in the rainy season (about September – December) the pass is sometimes stopped in rounds, closed at certain hours or blocked by landslides; buses then take the Ngoan Muc Pass detour or change times. Call the company before you go.'),
    ('Can I take a dog or cat on the Nha Trang – Da Lat bus?', 'There is no common rule. According to VinWonders, Lac Hong Limousine accepts pets; ask other companies first, they usually require a closed cage. With a large pet, a private car is more convenient.'),
]
en_toc = [('t1', 'Quick summary'), ('t2', 'Bus companies'), ('t3', 'Fares by vehicle type'), ('t4', 'Departure times'),
          ('t5', 'Boarding and arrival points'), ('t6', 'Khanh Le Pass and the detour'), ('t7', 'Luggage, pets, carsickness'), ('t8', 'Bus or private car?')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat: plane, bus, self-drive'), ('xe-khach-sai-gon-da-lat', 'Saigon to Da Lat bus'),
           ('thue-xe-da-lat-di-nha-trang', 'Da Lat to Nha Trang private car'), ('taxi-da-lat', 'Taxis in Da Lat: hotlines and fares'),
           ('di-deo-doc-da-lat-an-toan', 'Riding Da Lat mountain passes safely'), ('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park'),
           ('lich-trinh-da-lat', 'Da Lat itineraries')]
en_src = list(zip(SRC_URLS, [
    'Vinpearl – 17 Da Lat – Nha Trang bus companies (11/8/2025, Vietnamese)',
    'VinWonders – Review of Da Lat – Nha Trang bus companies (13/7/2025, Vietnamese)',
    'Green SM – Buses to Nha Trang (21/2/2025, Vietnamese)',
    'Green SM – How far is Nha Trang from Da Lat (21/2/2025, Vietnamese)',
    'Mia – Khanh Phong bus company (22/8/2025, Vietnamese)',
    'Mia – Cuc Tung bus company (7/7/2026, Vietnamese)',
    'Mia – Nha Trang South Bus Station (21/1/2025, Vietnamese)',
    'Toplist – Reliable Nha Trang – Da Lat bus companies (Vietnamese)',
    'MoMo – Bus tickets from Khanh Hoa to Lam Dong (Vietnamese)',
    'Vietnamtourism – Da Lat – Nha Trang (prices updated 1/12/2026, Vietnamese)',
    'Tuoi Tre – Khanh Le Pass news (10–11/2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Nha Trang to Da Lat bus 2026: companies, fares, times | LaDo',
     'Nha Trang to Da Lat bus 2026 – limousine and sleeper companies, fares, departure times, stations and the Khanh Le Pass',
     'Nha Trang to Da Lat bus 2026: about 135 km over the Khanh Le Pass, 3–4 hours; Phuong Trang 1900 6067, Cuc Tung 1900 6606, Khanh Phong, Vu Huong; fares about 120,000–300,000 VND, limousines, sleepers, departures from 6–7am to late afternoon, Nha Trang South Bus Station, pets, carsickness.',
     'The <strong>Nha Trang to Da Lat bus</strong> is the cheapest way to go from the beach to the mountains: about 135 km over the Khanh Le Pass, roughly 3–4 hours on the road, '
     'with fares usually about 120,000–300,000 VND. This guide collects bus company hotlines cross-checked across several sources, fares by vehicle type, departure times, where to board in Nha Trang, '
     'where you get off in Da Lat, the state of the pass in the rainy season – and tips for choosing a bus that won\'t leave you carsick.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'About 135 km over the Khanh Le Pass, 3–4 hours; Phuong Trang 1900 6067, Cuc Tung 1900 6606, Khanh Phong, Vu Huong; fares about 120,000–300,000 VND, door-to-door limousines, times, Nha Trang South Bus Station, the pass in the rainy season.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('di-da-lat-bang-gi', '달랏 가는 방법 – 비행기, 버스, 직접 운전') + ' 시리즈의 글입니다. 함께 보기: ' + k('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스') + ', ' + k('thue-xe-da-lat-di-nha-trang', '달랏 – 나짱 기사 포함 차량') + ', ' + k('taxi-da-lat', '달랏 택시') + '''.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>거리</td><td>컨레(Khánh Lê) 고개를 넘는 27C번 국도로 약 134–135km; 1번 국도 – 27B번 국도 – 응오안묵(Ngoạn Mục) 고개로 돌아가면 약 179km</td></tr>
<tr><td>소요 시간</td><td>버스로 약 3–4시간 (우회로는 약 1시간 더)</td></tr>
<tr><td>버스 회사</td><td>프엉짱(Phương Trang, FUTA), 꾹뚱(Cúc Tùng), 카인퐁(Khanh Phong), 부흐엉(Vũ Hương), 락홍(Lạc Hồng), 더 신 투어리스트(The Sinh Tourist), 깟티엔하이(Cát Thiên Hải), 안푸 트래블(An Phú Travel) 등 – MoMo에는 카인호아 – 럼동 노선에 약 14개 회사가 있습니다</td></tr>
<tr><td>요금</td><td>보통 1인 약 120,000–300,000동; VIP 리무진, 객실형은 일부 회사에서 약 400,000–680,000동</td></tr>
<tr><td>운행 시간</td><td>대부분 낮 시간, 약 6:00–17:30; 지나가는 장거리 노선의 야간 편이 일부 있음</td></tr>
<tr><td>나짱 승차</td><td>나짱 남부 버스터미널(Bến xe phía Nam Nha Trang, 보응우옌잡 대로, 시내에서 약 8km), 시내 회사 사무실, 호텔 픽업(회사에 따라 다름)</td></tr>
<tr><td>달랏 하차</td><td>달랏 시외버스터미널(01 Tô Hiến Thành, 쑤언흐엉 – 달랏 동) 또는 시내 회사 사무실</td></tr>
</tbody></table></div>
<p class="note">이 글의 요금과 시간은 글 끝에 적은 출처(2024–2026)를 모은 참고 정보입니다. 요금은 날짜, 차량 종류, 공휴일에 따라 달라지니 출발 전에 회사 대표번호로 전화하거나 예매 사이트를 확인하세요.</p>

<h2 id="t2">나짱 – 달랏 버스 회사</h2>
<p>인터넷의 “나짱 – 달랏 버스 회사 TOP” 글마다 전화번호가 다릅니다. LaDo는 <strong>서로 다른 출처 두 곳 이상에서 대표번호가 일치하는</strong> 회사만 남겼습니다. 시간, 요금, 승차 장소는 회사에 직접 전화해 물어보세요. LaDo는 표를 팔지 않으며 수수료도 받지 않습니다.</p>
<div class="tblwrap"><table class="danhba"><thead><tr><th>버스 회사</th><th>차량, 운행 시간 (출처 기준)</th><th>대표번호</th><th>대조 출처</th></tr></thead><tbody>
<tr><td><strong>Phuong Trang (FUTA Bus Lines)</strong><br><small>달랏 버스터미널 – 나짱 남부 버스터미널 승하차</small></td><td>슬리핑 버스 / 리무진 슬리핑 버스; 참고 요금 약 135,000–200,000동</td><td><a href="tel:19006067">1900 6067</a></td><td>Vinpearl (8/2025), Green SM (2/2025), VinWonders (7/2025)</td></tr>
<tr><td><strong>Cuc Tung</strong><br><small>달랏 사무실: 01 Tô Hiến Thành; 나짱: 198 Ngô Gia Tự</small></td><td>16인승, 슬리핑 버스, 9–11인승 리무진; 하루 약 12편, 나짱 출발 약 6:00–17:00, 달랏 출발 약 6:30–17:30</td><td><a href="tel:19006606">1900 6606</a></td><td>Mia (7/2026), Vinpearl (8/2025), Toplist</td></tr>
<tr><td><strong>Khanh Phong</strong><br><small>나짱: 4 Trần Phú; 달랏: 37 Nguyễn Văn Cừ (Mia 기준)</small></td><td>11인승 리무진; Mia(8/2025)에 따르면 편도 하루 4편, 요금 약 160,000–230,000동</td><td><a href="tel:02583595595">0258 3595 595</a><br><a href="tel:02583823999">0258 3823 999</a></td><td>Mia (8/2025), Vinpearl (8/2025), Green SM (2/2025)</td></tr>
<tr><td><strong>Vu Huong</strong></td><td>16인승; Green SM에 따르면 약 2시간마다 1편, 요금 약 120,000–150,000동</td><td><a href="tel:0913660078">0913 660 078</a></td><td>Vinpearl (8/2025), Green SM (2/2025)</td></tr>
</tbody></table></div>
<p class="note">락홍, 더 신 투어리스트(신 카페), 하인 카페(Hạnh Cafe), 깟티엔하이, 안푸 트래블, 달랏 오픈(Dalat Open), 남프엉(Nam Phương), 쎄냐(Xe Nhà) 등도 이 노선을 운행하지만 출처마다 전화번호나 주소가 달라(옛 지역번호가 남은 번호도 있음) 아직 표에 넣지 않았습니다. 이 회사들에 연락하려면 Google 지도에서 회사 이름 + “Nha Trang” 또는 “Đà Lạt”을 검색해 최근 리뷰가 많은 곳을 고르거나 예매 사이트(MoMo, Vexere 등)를 확인하세요. 잘못된 번호를 발견하면 ''' + FB % 'LaDo Travel 페이스북 페이지' + '''로 알려 주세요.</p>

<h2 id="t3">차량별 나짱 – 달랏 버스 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차량 종류</th><th>참고 요금</th><th>추천 대상</th></tr></thead><tbody>
<tr><td>16–29인승 좌석</td><td>약 120,000–180,000동</td><td>경비 절약, 짐이 적은 분</td></tr>
<tr><td>슬리핑 버스 (34–45석)</td><td>약 135,000–250,000동</td><td>누워서 쉬고 싶은 분, 허리가 쉽게 아픈 분</td></tr>
<tr><td>9–11인승 리무진 (넓은 좌석, 보통 호텔 픽업)</td><td>약 160,000–300,000동; VIP는 일부 회사에서 약 430,000–600,000동</td><td>빠르고 정차가 적으며 호텔 픽업을 원하는 분</td></tr>
<tr><td>VIP 객실 / 객실형 리무진</td><td>약 400,000동부터 (Vietnamtourism, 12/2026)</td><td>커플, 프라이버시를 원하는 분</td></tr>
</tbody></table></div>
<p class="note">Vinpearl(8/2025: 회사에 따라 약 100,000–400,000동), Green SM(2/2025: 약 135,000–240,000동), VinWonders(7/2025: 약 180,000–250,000동), MoMo(카인호아 – 럼동 예매 페이지: 최저 180,000동, 최고 680,000동), Vietnamtourism(2026년 12월 1일: 최저 약 250,000동, 리무진 300,000동부터 – 해외 사이트는 서비스 수수료가 붙는 경우가 많음)을 종합했습니다. 2025년 글의 요금은 이후 올랐을 수 있습니다.</p>
<ul><li><strong>공휴일, 뗏, 주말, 12월</strong>(크리스마스, 신정, ''' + k('festival-hoa-da-lat-2026', '달랏 꽃 축제') + '''): 일찍 매진되니 며칠 전에 예매하세요.</li>
<li><strong>호텔 픽업</strong>: 무료 픽업 지역을 정확히 물어보세요. 시내에서 멀면 약속 장소까지 나가야 할 수 있습니다.</li>
<li><strong>장거리 버스</strong>(꾸이년, 다낭 등에서 나짱을 거쳐 달랏으로 가는 버스)도 나짱 – 달랏 구간 표를 팔며 야간 편도 있습니다. 실제로 나짱에 도착하는 시간은 늦어질 수 있으니 확인하세요.</li></ul>

<h2 id="t4">운행 시간: 어떤 버스를 탈까?</h2>
<p>사이공 노선과 달리 나짱 – 달랏 노선은 주로 <strong>낮</strong>에 운행합니다. VinWonders(7/2025)는 첫차 약 7:00, 막차 약 17:30으로 적었고, 꾹뚱은 약 6:00부터 운행합니다(Mia, 7/2026). MoMo에는 0:00–23:30 편이 보이는데, 지나가는 장거리 버스가 포함되어 있기 때문입니다.</p>
<div class="tblwrap"><table><thead><tr><th>출발</th><th>도착 무렵</th><th>장단점</th></tr></thead><tbody>
<tr><td>6:00 – 9:00</td><td>10:00 – 13:00</td><td>밝을 때 고개를 넘어 안개가 적고, 달랏에 점심 전에 도착해 오후에 놀 수 있습니다. 가장 추천.</td></tr>
<tr><td>11:00 – 14:00</td><td>오후</td><td>체크인 시간에 맞지만, 우기(약 9–12월)에는 오후에 고개에 비와 안개가 잦습니다</td></tr>
<tr><td>16:00 – 17:30</td><td>저녁</td><td>해변에서 하루를 더 보낼 수 있지만 해질녘에 고개를 넘고, 날씨가 나쁘면 시간대별로 고개 통행이 금지될 수 있습니다</td></tr>
</tbody></table></div>
<p>달랏은 나짱보다 훨씬 춥습니다(저녁에 13–16°C까지 내려가기도 함). 기내용 가방에 겉옷을 챙기세요 – ''' + k('da-lat-thang-12', '달랏 12월 날씨') + ''' 참고.</p>

<h2 id="t5">나짱 승차 장소와 달랏 하차 장소</h2>
<ul><li><strong>나짱 남부 버스터미널</strong>: 보응우옌잡(Võ Nguyên Giáp) 대로(옛 지엔또안 사), 시내에서 약 8km; 시내에서 6번 시내버스가 약 20분마다 있습니다(Mia, 1/2025). 프엉짱과 꾹뚱이 여기서 출발합니다.</li>
<li><strong>시내 회사 사무실</strong>(쩐푸, 응오자뜨, 흥브엉 거리 주변 등): 많은 리무진·여행사 버스(더 신 투어리스트, 카인퐁 등)가 사무실에서 태우거나 시내 호텔로 픽업합니다.</li>
<li><strong>달랏</strong>: 보통 <strong>달랏 시외버스터미널</strong>(01 Tô Hiến Thành, 쑤언흐엉 호수에서 약 2–3km)이나 회사 사무실에 내립니다. 리무진은 시내 호텔 앞까지 데려다주는 경우가 많습니다. 터미널에서 시내까지는 ''' + k('taxi-da-lat', '달랏 택시') + '를 부르거나 ' + k('thue-xe-may-da-lat', '오토바이 대여') + ''' 가게에 터미널로 배달을 부탁할 수 있습니다.</li>
<li><strong>반대 방향(달랏 – 나짱)</strong>: 같은 회사들이 달랏 시외버스터미널이나 사무실에서 태우며 운행 시간도 비슷합니다.</li></ul>

<h2 id="t6">경로: 컨레 고개와 우회로</h2>
<p>버스는 가장 짧은 <strong>27C번 국도</strong>로 갑니다. 나짱에서 지엔카인, 카인빈을 지나 <strong>컨레 고개</strong>(길이 약 33km, 커브가 많음)를 오른 뒤 ''' + k('vuon-quoc-gia-bidoup-nui-ba', '비두프 – 누이바 국립공원') + ''' 숲을 지나 달랏으로 들어갑니다. 경치는 아름답지만 오르막이 길고 커브가 급합니다.</p>
<ul><li><strong>우기(약 9–12월)</strong>: 고개에 산사태가 잦습니다. 2026년 뚜오이째(Tuổi Trẻ)는 산사태 처리를 위해 30분씩 통행을 멈춘 일(10/23), 날씨가 나쁠 때 시간대별로 사람과 차량의 고개 통행을 금지한 일(11/11), 포트홀이 많은 27C번 국도 구간을 보수 중인 일(11/29)을 보도했습니다. 출발 전에 버스 회사에 그날 고개가 열려 있는지 물어보세요.</li>
<li><strong>고개가 막히면</strong>: 1번 – 27B번 국도(깜라인, 옛 닌투언 경유)로 돌아 응오안묵 고개를 오르며, 총 약 179km로 약 1시간 더 걸립니다. 회사가 시간을 바꾸거나 운행을 취소할 수 있습니다.</li>
<li>버스는 사진을 찍으러 고개에서 서지 않습니다. 그러려면 ''' + k('thue-xe-da-lat-di-nha-trang', '기사 포함 차량을 빌리세요') + '. 직접 운전한다면 ' + k('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전법') + '''을 꼭 읽어 보세요.</li></ul>

<h2 id="t7">짐, 반려동물, 멀미</h2>
<ul><li><strong>멀미:</strong> 컨레 고개는 커브가 끝없이 이어집니다. 멀미를 잘 한다면 앞좌석(리무진)이나 아래층 침대를 고르고, 출발 전 가볍게 먹고, 상자에 적힌 안내에 따라 30분 전에 멀미약을 먹고, 고개를 넘을 때 휴대폰을 보지 마세요.</li>
<li><strong>짐:</strong> 9–11인승 리무진은 트렁크가 작아 1인당 보통 캐리어 1개 + 배낭 1개 정도가 좋습니다. 짐이 많으면 미리 알리거나 짐칸이 큰 슬리핑 버스를 고르세요.</li>
<li><strong>반려동물:</strong> 공통 규정은 없습니다. VinWonders(7/2025)에 따르면 락홍 리무진은 반려동물을 허용합니다. 다른 회사는 미리 물어봐야 하며 보통 닫힌 케이지를 요구합니다. 큰 개와 함께라면 개인 차량이 편합니다.</li>
<li><strong>분실물:</strong> 대표번호, 차량 번호판, 출발 시간을 저장해 두고, 알아차리는 즉시 전화하세요.</li></ul>

<h2 id="t8">버스와 개인 차량, 어느 쪽?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>버스 / 합승 리무진</th><th>기사 포함 개인 차량</th></tr></thead><tbody>
<tr><td>요금</td><td>1인 약 120,000–300,000동</td><td>Vietnamtourism(12/2026) 기준 차량당 약 960,000동; 다른 7인승 요금표는 편도 약 200만–220만 동</td></tr>
<tr><td>시간</td><td>3–4시간, 여러 곳에서 승하차</td><td>약 2.5–3.5시간</td></tr>
<tr><td>사진 정차</td><td>불가</td><td>가능 (협의)</td></tr>
<tr><td>추천 대상</td><td>1–3명, 경비 절약</td><td>4–7명 그룹, 어린 자녀가 있는 가족, 짐이 많을 때, 반려동물</td></tr>
</tbody></table></div>
<p>개인 차량 요금, 추가 요금, 기사 고르는 법: ''' + k('thue-xe-da-lat-di-nha-trang', '달랏 – 나짱 차량 대여') + '. 달랏에 도착해 직접 다니고 싶다면 ' + k('thue-xe-da-lat', '달랏 차량 대여 비교') + '를 보거나 ' + k('lich-trinh-da-lat', '달랏 일정') + '''으로 동선을 짜 보세요.</p>
'''
ko_faq = [
    ('나짱에서 달랏 가는 버스는 얼마인가요?', '보통 1인 약 120,000–300,000동입니다. 16–29인승 좌석 약 120,000–180,000동, 슬리핑 버스 약 135,000–250,000동, 9–11인승 리무진 약 160,000–300,000동입니다(2025–2026 참고 요금). VIP, 객실형은 400,000동 이상일 수 있습니다.'),
    ('프엉짱 버스가 나짱 – 달랏을 운행하나요? 대표번호는?', '네. 프엉짱(FUTA Bus Lines)이 나짱 – 달랏 노선을 운행하며 나짱 남부 버스터미널과 달랏 버스터미널에서 승하차합니다. 대표번호는 1900 6067입니다.'),
    ('나짱에서 달랏까지 버스로 얼마나 걸리나요?', '컨레 고개(27C번 국도)를 넘어 약 135km, 약 3–4시간입니다. 고개가 막히면 응오안묵 고개로 돌아 약 179km, 약 1시간 더 걸립니다.'),
    ('나짱 – 달랏 첫차는 몇 시인가요?', '대부분 회사가 약 6:00–7:00부터 운행하며(꾹뚱은 약 6:00부터) 막차는 약 16:00–17:30입니다. 나짱을 지나는 일부 장거리 버스는 밤에도 있습니다. 예매 전에 정확한 시간을 회사에 물어보세요.'),
    ('나짱 – 달랏 리무진은 호텔 픽업을 해 주나요?', '많은 9–11인승 리무진 회사가 나짱 시내 호텔에서 태우고 달랏 시내 호텔에 내려 줍니다. 무료 픽업 범위는 회사마다 다르니 예매할 때 물어보세요.'),
    ('나짱 – 달랏 버스는 어느 터미널에서 출발하나요?', '나짱 남부 버스터미널(보응우옌잡 대로, 시내에서 약 8km)과 시내 회사 사무실입니다. 달랏에서는 보통 시외버스터미널(01 Tô Hiến Thành)이나 회사 사무실에 도착합니다.'),
    ('우기에도 컨레 고개로 버스가 다니나요?', '보통은 다니지만 우기(약 9–12월)에는 고개 통행이 몇 차례 멈추거나 시간대별로 금지되거나 산사태로 막힐 때가 있습니다. 그럴 때는 응오안묵 고개로 돌아가거나 시간을 바꿉니다. 출발 전에 회사에 전화해 보세요.'),
    ('나짱 – 달랏 버스에 개나 고양이를 데려갈 수 있나요?', '공통 규정은 없습니다. VinWonders에 따르면 락홍 리무진은 반려동물을 허용합니다. 다른 회사는 미리 물어봐야 하며 보통 닫힌 케이지를 요구합니다. 큰 반려동물과 함께라면 개인 차량이 편합니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '버스 회사'), ('t3', '차량별 요금'), ('t4', '운행 시간'),
          ('t5', '승차·하차 장소'), ('t6', '컨레 고개와 우회로'), ('t7', '짐, 반려동물, 멀미'), ('t8', '버스와 개인 차량')]
ko_more = [('di-da-lat-bang-gi', '달랏 가는 방법: 비행기, 버스, 직접 운전'), ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스'),
           ('thue-xe-da-lat-di-nha-trang', '달랏 – 나짱 기사 포함 차량'), ('taxi-da-lat', '달랏 택시: 대표번호와 요금'),
           ('di-deo-doc-da-lat-an-toan', '달랏 고갯길 안전 운전'), ('vuon-quoc-gia-bidoup-nui-ba', '비두프 – 누이바 국립공원'),
           ('lich-trinh-da-lat', '달랏 일정')]
ko_src = list(zip(SRC_URLS, [
    'Vinpearl – 달랏 – 나짱 버스 회사 17곳 (2025년 8월 11일, 베트남어)',
    'VinWonders – 달랏 – 나짱 버스 회사 후기 (2025년 7월 13일, 베트남어)',
    'Green SM – 나짱행 버스 (2025년 2월 21일, 베트남어)',
    'Green SM – 나짱에서 달랏까지 거리 (2025년 2월 21일, 베트남어)',
    'Mia – 카인퐁 버스 회사 (2025년 8월 22일, 베트남어)',
    'Mia – 꾹뚱 버스 회사 (2026년 7월 7일, 베트남어)',
    'Mia – 나짱 남부 버스터미널 (2025년 1월 21일, 베트남어)',
    'Toplist – 믿을 만한 나짱 – 달랏 버스 회사 (베트남어)',
    'MoMo – 카인호아 – 럼동 버스표 (베트남어)',
    'Vietnamtourism – 달랏 – 나짱 (2026년 12월 1일 요금 갱신, 베트남어)',
    '뚜오이째 – 컨레 고개 소식 (2026년 10–11월, 베트남어)']))

make('ko', SLUG, DATE,
     '나짱 – 달랏 버스 2026: 버스 회사, 요금, 운행 시간 | LaDo',
     '나짱 – 달랏 버스 2026 – 리무진·슬리핑 버스 회사, 요금, 운행 시간, 터미널과 컨레 고개',
     '나짱 – 달랏 버스 2026: 컨레 고개를 넘어 약 135km, 3–4시간; 프엉짱 1900 6067, 꾹뚱 1900 6606, 카인퐁, 부흐엉; 요금 약 120,000–300,000동, 리무진, 슬리핑 버스, 오전 6–7시부터 오후까지, 나짱 남부 버스터미널, 반려동물, 멀미.',
     '<strong>나짱 – 달랏 버스</strong>는 바다에서 산으로 가는 가장 저렴한 방법입니다. 컨레 고개를 넘어 약 135km, 차로 약 3–4시간이며 요금은 보통 약 120,000–300,000동입니다. '
     '이 글은 여러 출처로 대조한 버스 회사 대표번호, 차량별 요금, 운행 시간, 나짱 승차 장소, 달랏 하차 장소, 우기의 고개 상황 – 그리고 멀미하지 않는 버스 고르는 팁을 정리했습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '컨레 고개를 넘어 약 135km, 3–4시간; 프엉짱 1900 6067, 꾹뚱 1900 6606, 카인퐁, 부흐엉; 약 120,000–300,000동, 호텔 픽업 리무진, 운행 시간, 나짱 남부 버스터미널, 우기의 고개.'))

from builder import check_links
print('broken:', check_links())
