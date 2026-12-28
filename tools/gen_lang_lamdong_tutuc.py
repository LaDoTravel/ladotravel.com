"""Bản tiếng Anh + tiếng Hàn của /blog/du-lich-lam-dong-tu-tuc/ (dịch từ bài tiếng Việt 25/12/2026, không thêm số liệu mới)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'du-lich-lam-dong-tu-tuc'
DATE = '2026-12-28'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}
SRC = ['https://mia.vn/cam-nang-du-lich/lich-trinh-va-chi-phi-di-da-lat-3-ngay-2-dem-tu-tuc-1736',
       'https://mia.vn/cam-nang-du-lich/chi-phi-di-bao-loc-2n1d-tu-tphcm-sieu-tiet-kiem-6315',
       'https://mia.vn/cam-nang-du-lich/bo-tui-kinh-nghiem-du-lich-mui-ne-tu-a-den-z-7395',
       'https://www.vietnamtourism.com/vi/transport/ho-chi-minh-city-mui-ne',
       'https://vinwonders.com/vi/bai-viet-du-lich/du-lich-phan-thiet-tu-tuc/']


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html" hreflang="vi">%s</a>%s' % (slug, text, NOTE[lang])


def T(head, rows):
    h = ''.join('<th>%s</th>' % x for x in head)
    r = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in row) + '</tr>' for row in rows)
    return '<div class="tblwrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, r)


# ================= ENGLISH =================
E = lambda s, t: L('en', s, t)
en_body = f'''<h2 id="tom-tat">Quick summary</h2>
{T(['Trip (from Ho Chi Minh City)', 'Estimated cost per person', 'Notes'], [
 ['Bao Loc, 2 days 1 night', 'About 1.6 million VND', 'Bus, budget room shared by 2, rented motorbike'],
 ['Da Lat, 3 days 2 nights', 'About 2–4.5 million VND', 'Depends on sleeper bus or limousine, budget or mid-range room'],
 ['Da Lat – Mui Ne, 5 days 4 nights', 'About 3.6–6.9 million VND', '3 days in the mountains, 2 days by the sea, back to Ho Chi Minh City from Mui Ne']])}
<p>Prices are for weekdays, 2 people sharing one room, not including fuel, coffee or souvenirs. At public holidays and Tet, transport and rooms can cost much more. How each line is calculated is in the <a href="#mau-ngan-sach">sample budgets</a> section.</p>
<h2 id="chon-vung">Choose a region and number of days</h2>
<p>Since 1 July 2025, Lam Dong also includes the former provinces of Binh Thuan and Dak Nong, so for an independent trip pick one region as your base and add a neighbouring region only if you have extra days. Places by region are listed in {E("dia-diem-du-lich-lam-dong", "30 places to visit in Lam Dong")}.</p>
<ul><li><strong>A 2-day weekend:</strong> Bao Loc (Dambri Falls, Tam Chau tea hills, cloud watching at Linh Quy Phap An Pagoda) or Phan Thiet – Mui Ne. See {E("bao-loc-co-gi-choi", "things to do in Bao Loc")}.</li>
<li><strong>3 days 2 nights:</strong> all in Da Lat – {E("lich-trinh-da-lat-3-ngay-2-dem", "a session-by-session itinerary")}.</li>
<li><strong>5 days 4 nights:</strong> 3 days in Da Lat, 2 days by the sea – {E("lich-trinh-da-lat-mui-ne-5-ngay", "Da Lat – Mui Ne itinerary")}.</li>
<li><strong>6–7 days:</strong> add {E("dao-phu-quy", "Phu Quy Island")} (boat from Phan Thiet) or {E("ho-ta-dung", "Ta Dung Lake")} in the Dak Nong area.</li></ul>
<h2 id="dat-truoc">What to book in advance?</h2>
{T(['Item', 'When to book ahead', 'Why'], [
 ['Bus or flight tickets', 'Weekends, holidays, Tet', 'Buses between Ho Chi Minh City and Da Lat run almost day and night, but good seats sell out at busy times; holiday and Tet flights can cost 2–3 times a normal day (Mia).'],
 ['Rooms', 'Holidays, Tet, weekends in flower season', f'Lam Dong newspaper reported that at Tet 2026 Da Lat room prices rose about 1.5–3 times and the centre was almost fully booked from the 2nd to the 5th day of Tet. See {E("o-dau-khi-di-da-lat", "where to stay")}.'],
 ['Pick-up at Lien Khuong Airport', 'If you arrive in the evening', f'The bus near the airport only runs in daytime, until about 18:00. See {E("san-bay-lien-khuong-ve-da-lat", "airport to Da Lat")}.'],
 ['Boat to Phu Quy', 'Weekends, around 30 April', 'Boats often sell out when the sea is calm and may be postponed in rough seas – keep 1 spare day.'],
 ['Guided forest tour', '1–2 days ahead', f'Forest walks in {E("vuon-quoc-gia-bidoup-nui-ba", "Bidoup – Nui Ba")} or trekking should be done with a guide; don\'t follow unknown trails on your own.'],
 ['Rented motorbike', 'Holidays, Tet', f'Prices usually rise about 20–50%. See {E("thue-xe-may-da-lat", "Da Lat motorbike rental")}.']])}
<p>On normal weekdays you can book rooms, motorbikes and tickets after you arrive.</p>
<h2 id="di-lai">Getting there and between regions</h2>
{T(['Route', 'Reference price per person, one way', 'Time'], [
 ['Ho Chi Minh City – Bao Loc (bus)', 'About 200,000 VND (Mia, 9/2023)', 'About 180–190 km on Highway 20'],
 ['Ho Chi Minh City – Da Lat (bus)', 'Sleeper about 200,000–320,000 VND; limousine about 270,000–450,000 VND', f'About 6.5–8 hours. See {E("xe-khach-sai-gon-da-lat", "Saigon – Da Lat bus")}'],
 ['Ho Chi Minh City – Mui Ne (bus)', 'From about 200,000 VND (sleeper), limousine from about 270,000 VND (Vietnamtourism, 12/2026)', 'About 3–4.5 hours, about 220 km'],
 ['Da Lat – Mui Ne (bus, shared car)', 'About 150,000–250,000 VND', 'About 4–5 hours over Dai Ninh Pass (Highway 28B)'],
 ['Lien Khuong Airport – Da Lat', 'Pre-booked 4-seat car about 250,000–330,000 VND per car; bus about 20,000 VND', 'About 28–30 km, 35–50 minutes by car']])}
<ul><li><strong>In Da Lat:</strong> renting a motorbike is cheapest and most convenient; otherwise use {E("taxi-da-lat", "taxis and ride-hailing apps")} or the {E("xe-buyt-da-lat", "bus")} (about 20,000 VND per ride to Langbiang or Duc Trong, daytime only).</li>
<li><strong>Licence:</strong> an A1 licence issued from 1 January 2025 allows motorbikes up to 125 cc. Without a licence, don\'t rent a motorbike – see {E("thue-xe-khong-can-bang-lai-da-lat", "ways to get around without a licence")}.</li>
<li><strong>Motorbikes are banned on the Lien Khuong – Prenn expressway</strong>; ride mountain passes in daylight, especially Dai Ninh Pass and Bao Loc Pass in the rain. See {E("di-deo-doc-da-lat-an-toan", "riding mountain passes safely")}.</li>
<li>Other ways to reach Da Lat (flying, driving yourself): {E("di-da-lat-bang-gi", "how to get to Da Lat")}.</li></ul>
<h2 id="chi-phi">Price of each item</h2>
{T(['Item', 'Reference price', 'Source'], [
 ['Room in Da Lat (double, per night)', 'Budget near the market about 250,000–350,000 VND; mid-range about 900,000–1,400,000 VND', E("o-dau-khi-di-da-lat", "Where to stay in Da Lat")],
 ['Room in Bao Loc (per night)', 'Budget hotel or homestay about 250,000–350,000 VND; dorm about 80,000 VND per person', 'Mia (9/2023)'],
 ['Room in Mui Ne (per night)', 'Homestay under about 1 million VND; 4–5 star resort about 1–5 million VND', 'Mia (1/2026)'],
 ['Food in Da Lat', 'About 30,000–60,000 VND per dish; about 1–1.5 million VND per person for a 3-day 2-night trip', 'Mia (2/2025)'],
 ['Motorbike rental in Da Lat', 'Manual about 80,000–110,000 VND/day; scooter about 100,000–150,000 VND/day', E("thue-xe-may-da-lat", "Da Lat motorbike rental")],
 ['Some tickets', 'City Flower Garden 100,000 VND; Datanla Falls gate about 80,000 VND; Robin Hill cable car return 150,000 VND; Dambri Falls combo about 250,000 VND; Xuan Huong Lake, Tuyen Lam Lake and the flying sand dunes are free', E("dia-diem-du-lich-lam-dong", "30 places to visit in Lam Dong")],
 ['Jeep on the Mui Ne dunes', 'About 550,000 VND per 6-seat jeep', E("lich-trinh-da-lat-mui-ne-5-ngay", "Da Lat – Mui Ne itinerary")]])}
<p>Dishes to try and street prices: {E("an-gi-o-da-lat", "what to eat in Da Lat")}, {E("cho-dem-da-lat", "Da Lat night market")}.</p>
<h2 id="mau-ngan-sach">Sample budgets by number of days</h2>
<p>LaDo added up the budgets below from the price tables above, for <strong>one person</strong> travelling from Ho Chi Minh City, with 2 people sharing a room and a motorbike. They are estimates to help you plan, not package prices.</p>
<h3>Bao Loc, 2 days 1 night – about 1.6 million VND</h3>
{T(['Item', 'Calculation', 'Amount'], [
 ['Return bus', '200,000 VND × 2 ways', '400,000 VND'],
 ['Room, 1 night', '250,000–350,000 VND, split by 2', '125,000–175,000 VND'],
 ['Motorbike 2 days + fuel', 'About 300,000 VND + 100,000 VND, split by 2 (Mia)', '200,000 VND'],
 ['Food, 2 days', 'Local eateries (Mia)', '600,000 VND'],
 ['Tickets', 'Dambri Falls combo; tea hills and Linh Quy Phap An Pagoda free', '250,000 VND'],
 ['<strong>Total</strong>', '', '<strong>About 1,575,000–1,625,000 VND</strong>']])}
<h3>Da Lat, 3 days 2 nights – about 2–4.5 million VND</h3>
{T(['Item', 'Budget', 'Comfortable'], [
 ['Return bus', 'Sleeper 200,000 VND × 2 = 400,000 VND', 'Limousine 450,000 VND × 2 = 900,000 VND'],
 ['Room, 2 nights (split by 2)', 'Budget: 250,000–350,000 VND', 'Mid-range: 900,000–1,400,000 VND'],
 ['Food', '1,000,000 VND', '1,500,000 VND'],
 ['Motorbike 3 days (split by 2)', 'Scooter 100,000 VND/day: 150,000 VND', 'Scooter 150,000 VND/day: 225,000 VND'],
 ['Tickets', 'Flower Garden + Datanla; Xuan Huong, Tuyen Lam and the monastery free: 180,000 VND', 'Add cable car 150,000 VND, Datanla coaster about 130,000 VND, Bidoup 40,000 VND: 500,000 VND'],
 ['<strong>Total</strong>', '<strong>About 2–2.1 million VND</strong>', '<strong>About 4–4.5 million VND</strong>']])}
<p>If you fly instead of taking the bus, add the air fare (Mia gives about 1 million VND one way from Ho Chi Minh City on a normal day) and the transfer from the airport into the city.</p>
<h3>Da Lat – Mui Ne, 5 days 4 nights – about 3.6–6.9 million VND</h3>
{T(['Item', 'Budget', 'Comfortable'], [
 ['Ho Chi Minh City → Da Lat', '200,000 VND', '450,000 VND'],
 ['3 days in Da Lat (2 nights room, food, motorbike, tickets – as above)', '1,580,000–1,680,000 VND', '3,125,000–3,625,000 VND'],
 ['Da Lat → Mui Ne', '150,000 VND', '250,000 VND'],
 ['Room in Mui Ne, 2 nights (split by 2)', 'If about 500,000 VND/night: 500,000 VND', 'If about 1,000,000 VND/night: 1,000,000 VND'],
 ['Food, 2 days by the sea', 'Estimated at the Da Lat rate: about 670,000 VND', 'About 1,000,000 VND'],
 ['Dune jeep (2 people, 1 jeep)', '550,000 VND split by 2: 275,000 VND', '275,000 VND'],
 ['Mui Ne → Ho Chi Minh City', '200,000 VND', '270,000 VND'],
 ['<strong>Total</strong>', '<strong>About 3.6–3.7 million VND</strong>', '<strong>About 6.4–6.9 million VND</strong>']])}
<p>The sources LaDo could read give no specific budget room price for Mui Ne (Mia only says homestays are under about 1 million VND a night), so this line is an assumption – check real prices on a booking app and replace it. In a group of 4–6 sharing a jeep, this part is much cheaper.</p>
<h2 id="tiet-kiem">Money-saving tips</h2>
<ul><li>Travel midweek and avoid holidays, Tet and flower-season weekends: rooms and transport are cheaper and easier to choose.</li>
<li>Take an overnight sleeper bus up to Da Lat: you save one night\'s room and have the whole first day to explore.</li>
<li>Pick plenty of free places: Xuan Huong Lake, Tuyen Lam Lake, Truc Lam Monastery, {E("san-may-da-lat", "cloud watching")} on hills that charge no ticket, the flying sand dunes in Mui Ne.</li>
<li>Group nearby places in the same half-day to save fuel, for example the monastery – Tuyen Lam Lake – Datanla, or Dambri Falls – Tam Chau tea hills.</li>
<li>Eat at local eateries and Da Lat market; ask the price before ordering in busy tourist areas.</li>
<li>Check the motorbike and take photos of its condition when you pick it up, to avoid disputes when you return it.</li></ul>
<h2 id="tour-hay-tu-tuc">Independent trip or tour?</h2>
<p>A 3-day 2-night Da Lat tour by road from Ho Chi Minh City costs about 2.39–3.99 million VND per person depending on a 2–4 star hotel (prices LaDo saw on operators\' websites, 12/2026), close to the independent budgets above. A tour saves you arranging transport and rooms; going on your own lets you choose places and times (early-morning cloud watching, staying longer where you like). To compare in detail: {E("tour-da-lat-3-ngay-2-dem", "Da Lat 3-day 2-night tours")}, {E("tour-da-lat-tu-tphcm", "Da Lat tours from Ho Chi Minh City")}.</p>
<p>Prices in this guide are for reference and may change by season and day. For an overview of the regions, food and best seasons, see the <a href="../../index.html">Lam Dong travel guide</a>.</p>'''

en_faq = [
    ('How much does an independent trip to Lam Dong cost?', 'From Ho Chi Minh City, 2 people sharing a room, on weekdays: Bao Loc 2 days 1 night about 1.6 million VND per person; Da Lat 3 days 2 nights about 2–4.5 million VND; Da Lat – Mui Ne 5 days 4 nights about 3.6–6.9 million VND. Holidays and Tet cost more.'),
    ('How much do I need for 3 days 2 nights in Da Lat on my own?', 'About 2 million VND per person with a sleeper bus, a budget room and a rented scooter; about 4–4.5 million VND with a limousine bus and a mid-range hotel.'),
    ('What should I book in advance for Lam Dong?', 'On weekdays, only your bus or flight ticket. At holidays and Tet, book rooms and motorbikes ahead too. If you land at Lien Khuong Airport in the evening, book a pick-up; for Phu Quy at weekends, book the boat early.'),
    ('How do I travel between Da Lat, Bao Loc and Mui Ne?', 'Ho Chi Minh City – Bao Loc – Da Lat on Highway 20; Da Lat – Mui Ne on Highway 28B over Dai Ninh Pass, about 4–5 hours, bus or shared car about 150,000–250,000 VND per person; Bao Loc – Phan Thiet on Highway 55.'),
    ('How can I explore Da Lat on my own without a motorbike licence?', 'Use taxis, ride-hailing apps, buses to outlying places (about 20,000 VND per ride, daytime only) or hire a car with driver by the day. Don\'t rent a motorbike without a licence.'),
    ('When is the best season for an independent trip to Lam Dong?', 'December to April is the dry season, good for cloud watching in Da Lat and Bao Loc and for swimming in Mui Ne.'),
]
en_toc = [('tom-tat', 'Quick summary'), ('chon-vung', 'Choose a region and days'), ('dat-truoc', 'What to book ahead?'),
          ('di-lai', 'Getting there and around'), ('chi-phi', 'Price of each item'), ('mau-ngan-sach', 'Sample budgets'),
          ('tiet-kiem', 'Money-saving tips'), ('tour-hay-tu-tuc', 'Independent or tour?')]
en_more = [('dia-diem-du-lich-lam-dong', '30 places to visit in Lam Dong'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'),
           ('o-dau-khi-di-da-lat', 'Where to stay in Da Lat'), ('di-da-lat-bang-gi', 'How to get to Da Lat'),
           ('thue-xe-may-da-lat', 'Da Lat motorbike rental'), ('tour-da-lat-3-ngay-2-dem', 'Da Lat 3-day 2-night tours')]
en_src = list(zip(SRC, [
    'Mia.vn – Da Lat 3 days 2 nights itinerary and costs (2/2025) (Vietnamese)',
    'Mia.vn – Cost of a 2-day trip to Bao Loc from Ho Chi Minh City (9/2023) (Vietnamese)',
    'Mia.vn – Mui Ne travel tips (1/2026) (Vietnamese)',
    'Vietnamtourism – Ho Chi Minh City to Mui Ne buses (updated 12/2026) (Vietnamese)',
    'VinWonders – Independent travel in Phan Thiet (12/2025) (Vietnamese)']))

make('en', SLUG, DATE,
     'Lam Dong on your own 2027: costs, transport, sample budgets | LaDo',
     'Independent travel in Lam Dong: costs by number of days, what to book, getting around',
     'Independent travel in Lam Dong: costs for 2, 3 and 5 days in Bao Loc, Da Lat and Mui Ne; sourced prices for transport, rooms, food, tickets; what to book ahead.',
     '<strong>Independent travel in Lam Dong</strong> is not hard – you just need to choose the right region and work out transport and room costs in advance. '
     'This guide gathers sourced prices (buses, rooms, food, motorbike rental, entrance tickets) into 3 sample budgets: Bao Loc 2 days 1 night, Da Lat 3 days 2 nights and Da Lat – Mui Ne 5 days 4 nights, plus a list of what to book ahead.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Lam Dong', 'Costs of an independent Lam Dong trip by number of days: sample budgets for Bao Loc, Da Lat, Mui Ne; sourced prices and what to book ahead.'))

# ================= KOREAN =================
K = lambda s, t: L('ko', s, t)
ko_body = f'''<h2 id="tom-tat">한눈에 보기</h2>
{T(['여행 (호찌민시 출발)', '1인 예상 비용', '참고'], [
 ['바오록(Bảo Lộc) 1박 2일', '약 160만 동', '버스, 2인 1실 저가 숙소, 오토바이 렌트'],
 ['달랏 2박 3일', '약 200만–450만 동', '침대 버스/리무진, 저가/중급 숙소에 따라 다름'],
 ['달랏 – 무이네 4박 5일', '약 360만–690만 동', '산 3일, 바다 2일, 무이네에서 호찌민시로 귀환']])}
<p>평일, 2인 1실 기준이며 기름값, 커피, 기념품은 포함하지 않았습니다. 공휴일과 뗏(설) 연휴에는 교통비와 숙박비가 훨씬 비쌀 수 있습니다. 각 항목 계산법은 <a href="#mau-ngan-sach">예산 예시</a>에 있습니다.</p>
<h2 id="chon-vung">지역과 일수 고르기</h2>
<p>2025년 7월 1일부터 람동성은 옛 빈투언성과 닥농성까지 포함하므로, 자유여행은 한 지역을 거점으로 정하고 날이 남을 때 이웃 지역을 더하는 것이 좋습니다. 지역별 여행지는 {K("dia-diem-du-lich-lam-dong", "람동 여행지 30곳")}에 정리되어 있습니다.</p>
<ul><li><strong>주말 2일:</strong> 바오록(담브리 폭포, 땀쩌우 차밭, 린꾸이팝안 사원 운해) 또는 판티엣 – 무이네. {K("bao-loc-co-gi-choi", "바오록에서 할 것")} 참고.</li>
<li><strong>2박 3일:</strong> 달랏에서만 – {K("lich-trinh-da-lat-3-ngay-2-dem", "시간대별 일정")}.</li>
<li><strong>4박 5일:</strong> 달랏 3일, 바다 2일 – {K("lich-trinh-da-lat-mui-ne-5-ngay", "달랏 – 무이네 일정")}.</li>
<li><strong>6–7일:</strong> {K("dao-phu-quy", "푸꾸이 섬")}(판티엣에서 배) 또는 닥농 지역의 {K("ho-ta-dung", "따둥 호수")}를 추가.</li></ul>
<h2 id="dat-truoc">미리 예약할 것은?</h2>
{T(['항목', '미리 예약이 필요한 때', '이유'], [
 ['버스표, 항공권', '주말, 공휴일, 뗏', '호찌민시 – 달랏 버스는 거의 밤낮으로 운행하지만 성수기에는 좋은 자리가 빨리 찹니다. 공휴일·뗏 항공권은 평일의 2–3배가 될 수 있습니다(Mia).'],
 ['숙소', '공휴일, 뗏, 꽃 시즌 주말', f'람동 신문에 따르면 2026년 뗏에 달랏 숙박비가 약 1.5–3배 올랐고, 뗏 2일부터 5일까지 시내 중심은 거의 만실이었습니다. {K("o-dau-khi-di-da-lat", "어디에 묵을까")} 참고.'],
 ['리엔크엉 공항 픽업', '저녁에 도착할 때', f'공항 근처 버스는 낮에만, 약 18:00까지 운행합니다. {K("san-bay-lien-khuong-ve-da-lat", "공항에서 달랏 가기")} 참고.'],
 ['푸꾸이행 배', '주말, 4월 30일 연휴', '바다가 잔잔한 철에는 자주 매진되고 파도가 높으면 연기될 수 있으니 하루 여유를 두세요.'],
 ['가이드 동반 숲 투어', '1–2일 전', f'{K("vuon-quoc-gia-bidoup-nui-ba", "비둡 – 누이바")} 숲길이나 트레킹은 가이드와 함께 가고, 모르는 길을 혼자 가지 마세요.'],
 ['오토바이 렌트', '공휴일, 뗏', f'가격이 보통 약 20–50% 오릅니다. {K("thue-xe-may-da-lat", "달랏 오토바이 렌트")} 참고.']])}
<p>평일에는 숙소, 오토바이, 입장권 모두 현지에서 예약해도 됩니다.</p>
<h2 id="di-lai">이동: 람동 가는 법과 지역 간 이동</h2>
{T(['구간', '1인 편도 참고 요금', '소요 시간'], [
 ['호찌민시 – 바오록 (버스)', '약 200,000동 (Mia, 2023년 9월)', '20번 국도로 약 180–190km'],
 ['호찌민시 – 달랏 (버스)', '침대 버스 약 200,000–320,000동, 리무진 약 270,000–450,000동', f'약 6시간 30분–8시간. {K("xe-khach-sai-gon-da-lat", "사이공 – 달랏 버스")} 참고'],
 ['호찌민시 – 무이네 (버스)', '침대 버스 약 200,000동부터, 리무진 약 270,000동부터 (Vietnamtourism, 2026년 12월)', '약 3–4시간 30분, 약 220km'],
 ['달랏 – 무이네 (버스, 합승차)', '약 150,000–250,000동', '다이닌 고개(28B번 국도) 경유 약 4–5시간'],
 ['리엔크엉 공항 – 달랏', '사전 예약 4인승 차량 대당 약 250,000–330,000동, 버스 약 20,000동', '약 28–30km, 차로 35–50분']])}
<ul><li><strong>달랏 시내:</strong> 오토바이 렌트가 가장 싸고 편합니다. 오토바이를 타지 않는다면 {K("taxi-da-lat", "택시·차량 호출 앱")}이나 {K("xe-buyt-da-lat", "버스")}(랑비앙, 득쫑까지 1회 약 20,000동, 낮에만 운행)를 이용하세요.</li>
<li><strong>면허:</strong> 2025년 1월 1일부터 발급된 A1 면허로는 125cc까지 운전할 수 있습니다. 면허가 없으면 오토바이를 빌리지 마세요 – {K("thue-xe-khong-can-bang-lai-da-lat", "면허 없이 다니는 방법")} 참고.</li>
<li><strong>리엔크엉 – 프렌 고속도로는 오토바이 통행 금지</strong>입니다. 고개 길은 낮에 다니고, 특히 비 올 때 다이닌 고개와 바오록 고개를 조심하세요. {K("di-deo-doc-da-lat-an-toan", "고갯길 안전 운전")} 참고.</li>
<li>달랏 가는 다른 방법(비행기, 직접 운전): {K("di-da-lat-bang-gi", "달랏 가는 방법")}.</li></ul>
<h2 id="chi-phi">항목별 가격</h2>
{T(['항목', '참고 가격', '출처'], [
 ['달랏 숙소 (더블룸/1박)', '시장 근처 저가 약 250,000–350,000동, 중급 약 900,000–1,400,000동', K("o-dau-khi-di-da-lat", "달랏 어디에 묵을까")],
 ['바오록 숙소 (1박)', '저가 호텔·홈스테이 약 250,000–350,000동, 도미토리 1인 약 80,000동', 'Mia (2023년 9월)'],
 ['무이네 숙소 (1박)', '홈스테이 약 100만 동 이하, 4–5성 리조트 약 100만–500만 동', 'Mia (2026년 1월)'],
 ['달랏 식비', '한 그릇 약 30,000–60,000동, 2박 3일 1인 약 100만–150만 동', 'Mia (2025년 2월)'],
 ['달랏 오토바이 렌트', '기어 오토바이 하루 약 80,000–110,000동, 스쿠터 하루 약 100,000–150,000동', K("thue-xe-may-da-lat", "달랏 오토바이 렌트")],
 ['주요 입장료', '달랏 꽃 정원 100,000동, 다딴라 폭포 입구 약 80,000동, 로빈 언덕 케이블카 왕복 150,000동, 담브리 폭포 패키지 약 250,000동, 쑤언흐엉 호수·뚜옌럼 호수·무이네 모래언덕 무료', K("dia-diem-du-lich-lam-dong", "람동 여행지 30곳")],
 ['무이네 모래언덕 지프', '6인승 지프 1대 약 550,000동', K("lich-trinh-da-lat-mui-ne-5-ngay", "달랏 – 무이네 일정")]])}
<p>먹어 볼 음식과 가격: {K("an-gi-o-da-lat", "달랏에서 뭐 먹을까")}, {K("cho-dem-da-lat", "달랏 야시장")}.</p>
<h2 id="mau-ngan-sach">일수별 예산 예시</h2>
<p>아래 예시는 LaDo가 위 가격표를 더해 만든 것으로, 호찌민시에서 출발하는 <strong>1인</strong> 기준이며 2명이 방과 오토바이를 함께 쓴다고 가정했습니다. 계획을 돕기 위한 추정치이며 패키지 가격이 아닙니다.</p>
<h3>바오록 1박 2일 – 약 160만 동</h3>
{T(['항목', '계산', '금액'], [
 ['왕복 버스', '200,000동 × 2회', '400,000동'],
 ['숙소 1박', '250,000–350,000동, 2인 분담', '125,000–175,000동'],
 ['오토바이 2일 + 기름값', '약 300,000동 + 100,000동, 2인 분담 (Mia)', '200,000동'],
 ['식비 2일', '현지 식당 (Mia)', '600,000동'],
 ['입장료', '담브리 폭포 패키지, 차밭·린꾸이팝안 사원은 무료', '250,000동'],
 ['<strong>합계</strong>', '', '<strong>약 1,575,000–1,625,000동</strong>']])}
<h3>달랏 2박 3일 – 약 200만–450만 동</h3>
{T(['항목', '절약형', '여유형'], [
 ['왕복 버스', '침대 버스 200,000동 × 2 = 400,000동', '리무진 450,000동 × 2 = 900,000동'],
 ['숙소 2박 (2인 분담)', '저가: 250,000–350,000동', '중급: 900,000–1,400,000동'],
 ['식비', '1,000,000동', '1,500,000동'],
 ['오토바이 3일 (2인 분담)', '스쿠터 하루 100,000동: 150,000동', '스쿠터 하루 150,000동: 225,000동'],
 ['입장료', '꽃 정원 + 다딴라, 쑤언흐엉·뚜옌럼·쭉람 선원 무료: 180,000동', '케이블카 150,000동, 다딴라 알파인 코스터 약 130,000동, 비둡 40,000동 추가: 500,000동'],
 ['<strong>합계</strong>', '<strong>약 200만–210만 동</strong>', '<strong>약 400만–450만 동</strong>']])}
<p>버스 대신 비행기를 탄다면 항공권(Mia 기준 평일 호찌민시 출발 편도 약 100만 동)과 공항에서 시내까지의 교통비를 더하세요.</p>
<h3>달랏 – 무이네 4박 5일 – 약 360만–690만 동</h3>
{T(['항목', '절약형', '여유형'], [
 ['호찌민시 → 달랏', '200,000동', '450,000동'],
 ['달랏 3일 (숙소 2박, 식비, 오토바이, 입장료 – 위 예시와 같음)', '1,580,000–1,680,000동', '3,125,000–3,625,000동'],
 ['달랏 → 무이네', '150,000동', '250,000동'],
 ['무이네 숙소 2박 (2인 분담)', '1박 약 500,000동이라면: 500,000동', '1박 약 1,000,000동이라면: 1,000,000동'],
 ['바닷가 식비 2일', '달랏 식비 기준 추정: 약 670,000동', '약 1,000,000동'],
 ['모래언덕 지프 (2인 1대)', '550,000동 2인 분담: 275,000동', '275,000동'],
 ['무이네 → 호찌민시', '200,000동', '270,000동'],
 ['<strong>합계</strong>', '<strong>약 360만–370만 동</strong>', '<strong>약 640만–690만 동</strong>']])}
<p>LaDo가 확인한 자료에는 무이네 저가 숙소의 구체적인 가격이 없어서(Mia는 홈스테이가 1박 약 100만 동 이하라고만 적음) 이 줄은 가정치입니다. 예약 앱에서 실제 가격을 확인해 바꿔 넣으세요. 4–6명이 지프 한 대를 나눠 타면 이 부분은 훨씬 저렴해집니다.</p>
<h2 id="tiet-kiem">비용 절약 팁</h2>
<ul><li>공휴일, 뗏, 꽃 시즌 주말을 피해 주중에 가면 숙소와 교통이 더 싸고 고르기 쉽습니다.</li>
<li>야간 침대 버스로 달랏에 올라가면 숙박 1박을 아끼고 첫날을 온전히 쓸 수 있습니다.</li>
<li>무료 명소를 많이 넣으세요: 쑤언흐엉 호수, 뚜옌럼 호수, 쭉람 선원, 입장료 없는 언덕에서의 {K("san-may-da-lat", "운해 보기")}, 무이네 모래언덕.</li>
<li>가까운 곳은 같은 반나절에 묶어 기름값을 아끼세요. 예: 쭉람 선원 – 뚜옌럼 호수 – 다딴라, 또는 담브리 폭포 – 땀쩌우 차밭.</li>
<li>현지 식당과 달랏 시장에서 드시고, 관광객이 많은 곳에서는 주문 전에 가격을 물어보세요.</li>
<li>오토바이를 받을 때 상태를 확인하고 사진을 찍어 두면 반납할 때 다툼을 피할 수 있습니다.</li></ul>
<h2 id="tour-hay-tu-tuc">자유여행 vs 투어</h2>
<p>호찌민시에서 차로 가는 달랏 2박 3일 투어는 2–4성 호텔에 따라 1인 약 239만–399만 동입니다(LaDo가 여행사 사이트에서 확인한 가격, 2026년 12월). 위 자유여행 예산과 비슷합니다. 투어는 교통과 숙소 걱정이 없고, 자유여행은 장소와 시간(이른 아침 운해, 마음에 드는 곳에 오래 머물기)을 마음대로 고를 수 있습니다. 자세히 비교하려면: {K("tour-da-lat-3-ngay-2-dem", "달랏 2박 3일 투어")}, {K("tour-da-lat-tu-tphcm", "호찌민시 출발 달랏 투어")}.</p>
<p>이 글의 가격은 참고용이며 계절과 날짜에 따라 바뀔 수 있습니다. 지역, 음식, 좋은 시기 개요는 <a href="../../index.html">람동 여행 가이드</a>를 보세요.</p>'''

ko_faq = [
    ('람동 자유여행 비용은 얼마나 드나요?', '호찌민시 출발, 2인 1실, 평일 기준: 바오록 1박 2일 1인 약 160만 동, 달랏 2박 3일 약 200만–450만 동, 달랏 – 무이네 4박 5일 약 360만–690만 동입니다. 공휴일과 뗏에는 더 비쌉니다.'),
    ('달랏 2박 3일 자유여행에는 얼마가 필요한가요?', '침대 버스, 저가 숙소, 스쿠터 렌트라면 1인 약 200만 동, 리무진 버스와 중급 호텔이라면 약 400만–450만 동입니다.'),
    ('람동 자유여행에서 미리 예약할 것은?', '평일에는 버스표나 항공권만 있으면 됩니다. 공휴일과 뗏에는 숙소와 오토바이도 미리 예약하세요. 저녁에 리엔크엉 공항에 도착하면 픽업을, 주말에 푸꾸이에 간다면 배표를 일찍 예약하세요.'),
    ('달랏, 바오록, 무이네 사이는 어떻게 이동하나요?', '호찌민시 – 바오록 – 달랏은 20번 국도, 달랏 – 무이네는 다이닌 고개를 넘는 28B번 국도로 약 4–5시간이며 버스나 합승차는 1인 약 150,000–250,000동, 바오록 – 판티엣은 55번 국도입니다.'),
    ('오토바이 면허가 없으면 달랏 자유여행은 어떻게 하나요?', '택시, 차량 호출 앱, 근교행 버스(1회 약 20,000동, 낮에만 운행)를 이용하거나 기사 포함 차량을 하루 단위로 빌리세요. 면허 없이 오토바이를 빌리지 마세요.'),
    ('람동 자유여행은 언제가 좋나요?', '12월부터 4월까지 건기로, 달랏·바오록 운해 보기와 무이네 해수욕 모두에 좋습니다.'),
]
ko_toc = [('tom-tat', '한눈에 보기'), ('chon-vung', '지역과 일수 고르기'), ('dat-truoc', '미리 예약할 것'),
          ('di-lai', '이동 방법'), ('chi-phi', '항목별 가격'), ('mau-ngan-sach', '예산 예시'),
          ('tiet-kiem', '비용 절약 팁'), ('tour-hay-tu-tuc', '자유여행 vs 투어')]
ko_more = [('dia-diem-du-lich-lam-dong', '람동 여행지 30곳'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'),
           ('o-dau-khi-di-da-lat', '달랏 어디에 묵을까'), ('di-da-lat-bang-gi', '달랏 가는 방법'),
           ('thue-xe-may-da-lat', '달랏 오토바이 렌트'), ('tour-da-lat-3-ngay-2-dem', '달랏 2박 3일 투어')]
ko_src = list(zip(SRC, [
    'Mia.vn – 달랏 2박 3일 자유여행 일정과 비용 (2025년 2월) (베트남어)',
    'Mia.vn – 호찌민시 출발 바오록 1박 2일 비용 (2023년 9월) (베트남어)',
    'Mia.vn – 무이네 여행 팁 (2026년 1월) (베트남어)',
    'Vietnamtourism – 호찌민시 – 무이네 버스 (2026년 12월 갱신) (베트남어)',
    'VinWonders – 판티엣 자유여행 (2025년 12월) (베트남어)']))

make('ko', SLUG, DATE,
     '람동 자유여행 2027: 비용, 교통, 예산 예시 | LaDo',
     '람동 자유여행: 일수별 비용, 미리 예약할 것, 이동 방법',
     '람동 자유여행 비용: 바오록, 달랏, 무이네 2·3·5일 예산. 출처 있는 교통비, 숙박비, 식비, 입장료와 미리 예약할 것, 지역 간 이동 방법.',
     '<strong>람동 자유여행</strong>은 어렵지 않습니다. 지역을 잘 고르고 교통비와 숙박비만 미리 계산하면 됩니다. '
     '이 글은 출처가 있는 가격(버스, 숙소, 식비, 오토바이 렌트, 입장료)을 모아 바오록 1박 2일, 달랏 2박 3일, 달랏 – 무이네 4박 5일의 3가지 예산 예시로 정리하고, 미리 예약할 것도 함께 담았습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('람동', '일수별 람동 자유여행 비용: 바오록, 달랏, 무이네 예산 예시와 출처 있는 가격, 미리 예약할 것.'))
