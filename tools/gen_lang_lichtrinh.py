"""Bản tiếng Anh + tiếng Hàn của /blog/lich-trinh-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'lich-trinh-da-lat'
DATE = '2026-12-13'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, nếu chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html">%s</a>%s' % (slug, text, NOTE[lang])


SRC = [
    'https://www.sggp.org.vn/thong-tuyen-duong-cam-ly-phuoc-thanh-ket-noi-cac-diem-du-lich-da-lat-post860972.html',
    'https://mia.vn/cam-nang-du-lich/cap-treo-da-lat-co-gi-dac-sac-19550',
    'https://travel.com.vn/tin-tuc-du-lich/thung-lung-vang-da-lat-v18554.aspx',
    'https://vinwonders.com/vi/wonderpedia/news/doi-che-cau-dat/',
    'https://cafef.vn/tin-vui-cho-toan-bo-nguoi-dan-o-tinh-rong-nhat-viet-nam-188261102111907286.chn',
    'https://vuonhoathanhphodalat.com.vn/lich-su-hinh-thanh/',
    'https://mia.vn/cam-nang-du-lich/the-florest-hoa-trong-rung-da-lat-review-21089',
]

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = f'''<h2 id="t1">Pick a route by the time you have</h2>
<div class="tblwrap"><table><thead><tr><th>Time</th><th>Route</th><th>Best for</th><th>See</th></tr></thead><tbody>
<tr><td>Half day</td><td>Xuan Huong Lake – Da Lat Market – Da Lat Station – night market</td><td>Just arrived, on foot, afternoon and evening</td><td><a href="#t2">Route 1</a></td></tr>
<tr><td>Half day (early morning)</td><td>One cloud-hunting hill near town: Du Sinh, Da Phu or Thien Phuc Duc</td><td>Photographers who can get up at 4–5 am</td><td><a href="#t3">Route 2</a></td></tr>
<tr><td>1 day</td><td>South: cable car – Truc Lam Monastery – Tuyen Lam Lake – Datanla Falls</td><td>Families, first-time visitors</td><td><a href="#t4">Route 3</a></td></tr>
<tr><td>1 day</td><td>North: Golden Valley – Suoi Vang Lake – Langbiang Mountain</td><td>Mountain lovers, jeep rides</td><td><a href="#t5">Route 4</a></td></tr>
<tr><td>1 day</td><td>East: Cau Dat cloud hunting – tea hills – Trai Mat hydrangeas – vintage train</td><td>Clouds, tea hills, old railway station</td><td><a href="#t6">Route 5</a></td></tr>
<tr><td>1 day</td><td>West: Van Thanh flower village – Ta Nung Pass – Cao Nguyen Hoa – The Florest</td><td>Flower lovers, wild sunflower season</td><td><a href="#t7">Route 6</a></td></tr>
<tr><td>Half day – 1 day</td><td>Pongour Falls (about 45–50 km away)</td><td>Wild waterfalls, own transport</td><td><a href="#t8">Route 7</a></td></tr>
<tr><td>2–3 days</td><td>Combine 2–3 of the routes above</td><td>A weekend break</td><td><a href="#t9">Route 8</a></td></tr>
<tr><td>5 days</td><td>2 days in Da Lat, then down to the beach at Mui Ne</td><td>Mountains and sea in one trip</td><td><a href="#t9">Route 9</a></td></tr>
</tbody></table></div>

<h2 id="t2">Route 1 – Half day: the town centre on foot</h2>
<p class="tip">⏱ 3–5 hours · 🚶 almost all walkable · 💰 mostly free</p>
<ol>
<li>{e('ho-xuan-huong-da-lat', 'Xuan Huong Lake')} – a 1–2 hour stroll, free, open all day.</li>
<li>{e('cho-dem-da-lat', 'Da Lat Market')} – a few minutes' walk from Ong Dao bridge, for local specialities and snacks.</li>
<li>{e('ga-da-lat', 'Da Lat Railway Station')} – about 1 km east of the lake; the station is open about 7:00 – 18:00. With time to spare, take the vintage train down to Trai Mat (about 30 minutes each way).</li>
<li>Evening: the {e('cho-dem-da-lat', 'Da Lat night market')} – busiest around 18:00 – 22:00.</li>
</ol>
<p>Alternatives: the {e('vuon-hoa-thanh-pho-da-lat', 'City Flower Garden')} (open 6:30 – 18:00, allow 1.5 – 2 hours) right by the lake; {e('dinh-bao-dai-da-lat', 'Bao Dai Palace')} if you like old architecture.</p>

<h2 id="t3">Route 2 – Half day: cloud hunting near town</h2>
<p class="tip">⏱ 4:30 – 9:00 am · 🛵 scooter · 💰 the hills sell no tickets</p>
<ul>
<li>{e('doi-du-sinh-da-lat', 'Du Sinh Hill')} – the closest, about 6 km west; wild, with no facilities.</li>
<li>{e('doi-thien-phuc-duc-da-lat', 'Thien Phuc Duc Hill')} – about 10 km (around 20 minutes); the easiest road up, facing Langbiang Mountain.</li>
<li>{e('doi-da-phu-da-lat', 'Da Phu Hill')} – about 10–12 km; the last stretch is a steep dirt and rock track.</li>
</ul>
<p>Pick <strong>one</strong> hill, be there before sunrise, come back for breakfast and continue with Route 1 or Route 3. Compare the spots in detail in our guide to {e('san-may-da-lat', 'cloud hunting in Da Lat')}.</p>

<h2 id="t4">Route 3 – 1 day south: cable car – Tuyen Lam – Datanla</h2>
<p class="tip">⏱ full day · 📍 grouped around Prenn Pass, 3–7 km from the centre · 👨‍👩‍👧 family-friendly</p>
<ol>
<li>Morning: the {e('cap-treo-da-lat-thien-vien-truc-lam', 'Robin Hill cable car')} – the station is at the top of Prenn Pass, about 3 km from Xuan Huong Lake; the line is about 2.3 km long and takes around 12–15 minutes.</li>
<li>{e('cap-treo-da-lat-thien-vien-truc-lam', 'Truc Lam Monastery')} – allow 45–60 minutes and dress modestly.</li>
<li>Walk 15–20 minutes down to {e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')} – boat, kayak, lunch by the lake.</li>
<li>Afternoon: {e('thac-da-lat', 'Datanla Falls')} – about 5 km from the centre, with a forest alpine coaster.</li>
</ol>
<p>Strong winds or thunderstorms can pause the cable car, and it closes on Thursday afternoons for maintenance – check the operating hours in the cable car guide before you go.</p>

<h2 id="t5">Route 4 – 1 day north: Golden Valley – Langbiang</h2>
<p class="tip">⏱ full day · 📍 12–16 km north · 🚙 jeeps to the top of Langbiang</p>
<ol>
<li>Morning: {e('thung-lung-vang-ho-suoi-vang', 'Golden Valley and Suoi Vang Lake')} – about 12–16 km from the centre, easy to combine in one morning.</li>
<li>Midday – afternoon: {e('nui-langbiang-da-lat', 'Langbiang Mountain')} – about 12 km from the centre; reach the top by jeep or on foot.</li>
<li>If you still have energy: {e('lang-cu-lan-da-lat', 'Cu Lan Village')} (about 20–25 km, open about 7:30 – 17:00) or, around Tet, {e('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen')} for cherry blossoms.</li>
</ol>

<h2 id="t6">Route 5 – 1 day east: Cau Dat – Trai Mat</h2>
<p class="tip">⏱ 4:00 am – afternoon · 📍 Cau Dat is about 23–25 km away, towards Trai Mat · 🌫 clouds + tea hills</p>
<ol>
<li>Leave your hotel around 4:00 – 4:30 to catch the clouds at the {e('doi-che-cau-dat', 'Cau Dat tea hills')} (about 40–50 minutes' drive).</li>
<li>After sunrise: walk the tea hills, drink tea, visit a tea factory.</li>
<li>On the way back: the {e('vuon-cam-tu-cau-trai-mat-da-lat', 'Trai Mat hydrangea garden')} – about 10–15 km from the centre, on the same Highway 20 side.</li>
<li>Afternoon: Trai Mat station, then the {e('ga-da-lat', 'vintage train')} back to Da Lat Station (a line of about 7 km).</li>
</ol>

<h2 id="t7">Route 6 – 1 day west: Ta Nung Pass</h2>
<p class="tip">⏱ full day · 📍 the pass starts about 10–15 km from Da Lat Market · 🌼 best in wild sunflower season</p>
<ol>
<li>On the way out: {e('lang-hoa-van-thanh-da-lat', 'Van Thanh flower village')} – about 3 km west of the centre.</li>
<li>Morning: {e('deo-ta-nung-da-lat', 'Ta Nung Pass')} and {e('cao-nguyen-hoa-da-lat', 'Cao Nguyen Hoa')} right at opening time (7:00 – 17:30, about 11 km from the centre).</li>
<li>Midday: lunch along the pass.</li>
<li>Afternoon: {e('the-florest-hoa-trong-rung-da-lat', 'The Florest')}; stay until about 16:00 – 17:30 for the sunset, then head back before dark (the forest road has no lights).</li>
</ol>
<p>In the rainy season Ta Nung Pass can be slippery or hit by landslides – check the weather before you go.</p>
<p>To continue north (Langbiang, Golden Valley) without going back through the centre, take the <strong>Cam Ly – Phuoc Thanh</strong> road: 8.9 km, newly asphalted and open since July 2026.</p>

<h2 id="t8">Route 7 – Further out: Pongour Falls</h2>
<p class="tip">⏱ at least half a day · 📍 about 45–50 km, around 1 hour's drive · 🕖 open about 7:00 – 17:00</p>
<p>{e('thac-pongour', 'Pongour Falls')} is the widest natural waterfall around Da Lat, with 7 rock tiers; entry is about 20,000 VND. Because it is far, go by private vehicle or hire a car with driver (see {e('thue-xe-o-to-da-lat', 'car hire in Da Lat')}). Note: the falls carry less water than before because of a hydropower plant upstream, so don't expect the foaming torrents of older photos. In the dry season the water is gentle and rock shelves are exposed for sitting; in the rainy season the mossy rocks are very slippery and the water can rise quickly.</p>

<h2 id="t9">Routes 8, 9 – 2 days, 3 days, 5 days</h2>
<ul>
<li><strong>2 days 1 night:</strong> Day 1 – Route 3 (south), with Route 1 (night market) in the evening. Day 2 – Route 5 (Cau Dat clouds, Trai Mat) or Route 4 (Langbiang), then head home.</li>
<li><strong>3 days 2 nights:</strong> see the session-by-session plan in our {e('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat 3-day 2-night independent itinerary')}.</li>
<li><strong>5 days 4 nights, mountains + sea:</strong> {e('lich-trinh-da-lat-mui-ne-5-ngay', 'Da Lat – Mui Ne 5-day itinerary')}.</li>
<li><strong>Prefer not to plan:</strong> a {e('tour-da-lat-1-ngay', 'Da Lat day tour')} bundles the southern sights for you.</li>
</ul>

<h2 id="t10">Planning tips</h2>
<ol>
<li><strong>One direction per half day</strong> – crossing from north to south in one session wastes a lot of time on the road.</li>
<li><strong>Cloud hunting:</strong> be there around 5:00 – 6:30, ideally after a rainy or humid night with no wind; the sea of clouds usually lasts only about an hour before it burns off.</li>
<li><strong>Visit sunny spots (flower hills, waterfalls) early or late in the day</strong> – cooler and better for photos.</li>
<li><strong>Rainy season (May – November)</strong> usually brings afternoon rain: put outdoor sights in the morning.</li>
<li><strong>Getting around:</strong> 1–2 people can rent a scooter; families can hire a 7-seat car with driver – see {e('thue-xe-may-da-lat', 'scooter rental')} and {e('thue-xe-o-to-da-lat', 'car hire')}. Tap 🔖 Save to reopen this page on the road.</li>
</ol>
<p class="note">Distances, opening hours and ticket prices come from LaDo Travel's detailed guides (each lists its own sources, updated 2025–2026). Opening hours can change with the season and holidays – check again before you go.</p>
'''

en_faq = [
    ('Where should I go with one day in Da Lat?', 'On a first visit, go south: Robin Hill cable car, Truc Lam Monastery, Tuyen Lam Lake and Datanla Falls – all about 3–7 km from the centre, grouped around Prenn Pass. If you love clouds, go east: the Cau Dat tea hills at sunrise, then Trai Mat.'),
    ('What can I see in half a day in Da Lat?', 'Walk the centre: Xuan Huong Lake, Da Lat Market, Da Lat Station (about 1 km from the lake) and the night market in the evening. Or go cloud hunting at dawn on a hill near town such as Du Sinh (about 6 km) or Thien Phuc Duc (about 10 km).'),
    ('How many days do I need in Da Lat?', '2 days 1 night is enough for the centre and one direction (usually south). 3 days 2 nights adds cloud hunting and Langbiang. To add the beach at Mui Ne, plan 5 days 4 nights.'),
    ('Should I visit several directions in one day in Da Lat?', 'No. The sights are spread in four directions around the city; stick to one direction per half day to spend less time on the road, especially on steep mountain roads.'),
]
en_toc = [('t1', 'Pick a route by time'), ('t2', 'Half day: the town centre'), ('t3', 'Half day: cloud hunting near town'),
          ('t4', '1 day south: cable car – Tuyen Lam – Datanla'), ('t5', '1 day north: Golden Valley – Langbiang'),
          ('t6', '1 day east: Cau Dat – Trai Mat'), ('t7', '1 day west: Ta Nung Pass'), ('t8', 'Further out: Pongour Falls'),
          ('t9', '2, 3 and 5 days'), ('t10', 'Planning tips')]
en_more = [('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'), ('da-lat-co-gi-choi', 'Things to do in Da Lat'),
           ('san-may-da-lat', 'Cloud hunting in Da Lat'), ('tour-da-lat-1-ngay', 'Da Lat day tours'),
           ('thue-xe-may-da-lat', 'Scooter rental in Da Lat'), ('da-lat-thang-nao-dep-nhat', 'Best time to visit Da Lat')]
en_src = list(zip(SRC, [
    'SGGP – Cam Ly – Phuoc Thanh road opens (Jul 2026, Vietnamese)',
    'MIA.vn – Da Lat cable car (Oct 2025, Vietnamese)',
    'Travel.com.vn – Golden Valley, Da Lat (Sep 2026, Vietnamese)',
    'VinWonders – Cau Dat tea hills, Da Lat (Vietnamese)',
    'CafeF – Da Lat – Trai Mat train tickets (Nov 2026, Vietnamese)',
    'Da Lat City Flower Garden – official site (Vietnamese)',
    'MIA.vn – The Florest, Da Lat (Jul 2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat itinerary: half day, 1 day, 2–3 days – 9 routes | LaDo',
     'Da Lat itinerary by time: half day, 1 day, 2, 3 and 5 days – 9 routes grouping nearby sights',
     'Da Lat itineraries by the time you have: half a day in the centre or cloud hunting, one day in each direction (south, north, east, west), Pongour Falls, and 2-, 3- and 5-day plans.',
     'Da Lat has plenty to see, but the sights are spread in four directions around the city. The least tiring way to travel is <strong>one direction per half day</strong>. Below are 9 suggested routes, chosen by how much time you have, from half a day to 5 days. Follow each link for ticket prices, opening hours and directions.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Itinerary', '9 routes by time: half day, one day in each direction, Pongour Falls, and 2-, 3- and 5-day plans.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = f'''<h2 id="t1">시간별로 빠르게 고르기</h2>
<div class="tblwrap"><table><thead><tr><th>시간</th><th>코스</th><th>추천 대상</th><th>보기</th></tr></thead><tbody>
<tr><td>반나절</td><td>쑤언흐엉 호수 – 달랏 시장 – 달랏 기차역 – 야시장</td><td>막 도착, 도보, 오후·저녁</td><td><a href="#t2">코스 1</a></td></tr>
<tr><td>반나절(새벽)</td><td>시내 근처 운해 언덕 한 곳: 주신, 다푸 또는 티엔푹득</td><td>사진 좋아하고 새벽 4–5시에 일어날 수 있는 분</td><td><a href="#t3">코스 2</a></td></tr>
<tr><td>1일</td><td>남쪽: 케이블카 – 쭉람 선원 – 뚜옌럼 호수 – 다딴라 폭포</td><td>가족, 첫 방문</td><td><a href="#t4">코스 3</a></td></tr>
<tr><td>1일</td><td>북쪽: 황금 계곡 – 수오이방 호수 – 랑비앙 산</td><td>산 좋아하는 분, 지프 투어</td><td><a href="#t5">코스 4</a></td></tr>
<tr><td>1일</td><td>동쪽: 꺼우닷 운해 – 차 언덕 – 짜이맛 수국 정원 – 옛 열차</td><td>운해, 차 언덕, 옛 기차역</td><td><a href="#t6">코스 5</a></td></tr>
<tr><td>1일</td><td>서쪽: 반타인 꽃마을 – 따눙 고개 – 까오응우옌화 – 더 플로레스트</td><td>꽃 좋아하는 분, 야생 해바라기 시즌</td><td><a href="#t7">코스 6</a></td></tr>
<tr><td>반나절 – 1일</td><td>뽕구르 폭포(약 45–50km)</td><td>자연 그대로의 폭포, 개인 차량</td><td><a href="#t8">코스 7</a></td></tr>
<tr><td>2–3일</td><td>위 코스 2–3개 조합</td><td>주말여행</td><td><a href="#t9">코스 8</a></td></tr>
<tr><td>5일</td><td>달랏 2일 후 무이네 바다로</td><td>산과 바다를 함께</td><td><a href="#t9">코스 9</a></td></tr>
</tbody></table></div>

<h2 id="t2">코스 1 – 반나절: 시내 걷기</h2>
<p class="tip">⏱ 3–5시간 · 🚶 거의 걸어서 가능 · 💰 대부분 무료</p>
<ol>
<li>{k('ho-xuan-huong-da-lat', '쑤언흐엉 호수(Xuân Hương)')} – 1–2시간 산책, 무료, 하루 종일 개방.</li>
<li>{k('cho-dem-da-lat', '달랏 시장')} – 옹다오 다리에서 걸어서 몇 분, 특산품과 간식.</li>
<li>{k('ga-da-lat', '달랏 기차역')} – 호수에서 동쪽으로 약 1km, 역은 약 7:00 – 18:00 개방. 시간이 있으면 옛 열차를 타고 짜이맛까지(편도 약 30분).</li>
<li>저녁: {k('cho-dem-da-lat', '달랏 야시장')} – 약 18시 – 22시에 가장 붐빕니다.</li>
</ol>
<p>대안: 호숫가 바로 옆 {k('vuon-hoa-thanh-pho-da-lat', '달랏 시립 꽃 정원')}(6:30 – 18:00 개방, 1.5 – 2시간 권장), 옛 건축을 좋아하면 {k('dinh-bao-dai-da-lat', '바오다이 궁전')}.</p>

<h2 id="t3">코스 2 – 반나절: 시내 근처 운해</h2>
<p class="tip">⏱ 새벽 4:30 – 9:00 · 🛵 오토바이 · 💰 언덕들은 입장권 없음</p>
<ul>
<li>{k('doi-du-sinh-da-lat', '주신 언덕(Đồi Du Sinh)')} – 가장 가까움, 서쪽으로 약 6km, 자연 그대로이며 편의시설 없음.</li>
<li>{k('doi-thien-phuc-duc-da-lat', '티엔푹득 언덕(Đồi Thiên Phúc Đức)')} – 약 10km(20분 정도), 오르는 길이 가장 쉽고 랑비앙 산을 마주봅니다.</li>
<li>{k('doi-da-phu-da-lat', '다푸 언덕(Đồi Đa Phú)')} – 약 10–12km, 마지막 구간은 가파른 흙·돌길.</li>
</ul>
<p><strong>한 곳</strong>만 골라 해 뜨기 전에 도착하고, 돌아와 아침을 먹은 뒤 코스 1이나 코스 3으로 이어가세요. 자세한 비교는 {k('san-may-da-lat', '달랏 운해 보기')} 글을 참고하세요.</p>

<h2 id="t4">코스 3 – 남쪽 1일: 케이블카 – 뚜옌럼 – 다딴라</h2>
<p class="tip">⏱ 하루 · 📍 쁘렌 고개 주변, 시내에서 3–7km · 👨‍👩‍👧 가족 추천</p>
<ol>
<li>오전: {k('cap-treo-da-lat-thien-vien-truc-lam', '로빈 언덕 케이블카')} – 쁘렌 고개 초입, 쑤언흐엉 호수에서 약 3km. 길이 약 2.3km, 12–15분 정도 걸립니다.</li>
<li>{k('cap-treo-da-lat-thien-vien-truc-lam', '쭉람 선원')} – 45–60분 권장, 단정한 복장.</li>
<li>걸어서 15–20분 내려가면 {k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')} – 보트, 카약, 호숫가 점심.</li>
<li>오후: {k('thac-da-lat', '다딴라 폭포')} – 시내에서 약 5km, 숲을 가르는 알파인 코스터.</li>
</ol>
<p>강풍이나 뇌우 때는 케이블카가 일시 중단될 수 있고, 목요일 오후는 정비로 쉽니다. 가기 전에 케이블카 글에서 운행 시간을 확인하세요.</p>

<h2 id="t5">코스 4 – 북쪽 1일: 황금 계곡 – 랑비앙</h2>
<p class="tip">⏱ 하루 · 📍 북쪽으로 12–16km · 🚙 랑비앙 정상까지 지프</p>
<ol>
<li>오전: {k('thung-lung-vang-ho-suoi-vang', '황금 계곡(Thung Lũng Vàng)과 수오이방 호수')} – 시내에서 약 12–16km, 오전 한나절에 함께 둘러볼 수 있습니다.</li>
<li>점심 – 오후: {k('nui-langbiang-da-lat', '랑비앙 산')} – 시내에서 약 12km, 지프나 도보로 정상까지.</li>
<li>힘이 남으면: {k('lang-cu-lan-da-lat', '꾸런 마을(Làng Cù Lần)')}(약 20–25km, 약 7:30 – 17:00 개방), 또는 뗏(설) 무렵 {k('mong-dao-nguyen-da-lat', '몽다오응우옌')}에서 벚꽃 구경.</li>
</ol>

<h2 id="t6">코스 5 – 동쪽 1일: 꺼우닷 – 짜이맛</h2>
<p class="tip">⏱ 새벽 4:00 – 오후 · 📍 꺼우닷은 짜이맛 방향 약 23–25km · 🌫 운해 + 차 언덕</p>
<ol>
<li>새벽 4:00 – 4:30쯤 호텔을 나서 {k('doi-che-cau-dat', '꺼우닷 차 언덕(Cầu Đất)')}에서 운해 보기(차로 40–50분 정도).</li>
<li>해 뜬 뒤: 차 언덕 산책, 차 마시기, 차 공장 구경.</li>
<li>돌아오는 길: {k('vuon-cam-tu-cau-trai-mat-da-lat', '짜이맛 수국 정원')} – 시내에서 약 10–15km, 같은 20번 국도 방향.</li>
<li>오후: 짜이맛 역에서 {k('ga-da-lat', '옛 열차')}를 타고 달랏 역으로(노선 약 7km).</li>
</ol>

<h2 id="t7">코스 6 – 서쪽 1일: 따눙 고개</h2>
<p class="tip">⏱ 하루 · 📍 고개 입구는 달랏 시장에서 약 10–15km · 🌼 야생 해바라기 시즌이 가장 예쁨</p>
<ol>
<li>가는 길: {k('lang-hoa-van-thanh-da-lat', '반타인 꽃마을(Vạn Thành)')} – 시내에서 서쪽으로 약 3km.</li>
<li>오전: 문 여는 시간에 맞춰 {k('deo-ta-nung-da-lat', '따눙 고개(Tà Nung)')}와 {k('cao-nguyen-hoa-da-lat', '까오응우옌화(Cao Nguyên Hoa)')}(7:00 – 17:30, 시내에서 약 11km).</li>
<li>점심: 고갯길에서 식사.</li>
<li>오후: {k('the-florest-hoa-trong-rung-da-lat', '더 플로레스트(The Florest – Hoa Trong Rừng)')}, 약 16:00 – 17:30까지 머물며 노을을 보고 어두워지기 전에 돌아오세요(숲길에 가로등이 없음).</li>
</ol>
<p>우기에는 따눙 고개가 미끄럽거나 비탈면 붕괴가 있을 수 있으니 날씨를 확인하고 가세요.</p>
<p>시내를 거치지 않고 북쪽(랑비앙, 황금 계곡)으로 이어가려면 <strong>깜리 – 프억타인(Cam Ly – Phước Thành)</strong> 도로를 이용하세요. 길이 8.9km, 아스팔트 포장을 마치고 2026년 7월부터 개통했습니다.</p>

<h2 id="t8">코스 7 – 조금 멀리: 뽕구르 폭포</h2>
<p class="tip">⏱ 최소 반나절 · 📍 약 45–50km, 차로 1시간 정도 · 🕖 약 7:00 – 17:00 개방</p>
<p>{k('thac-pongour', '뽕구르 폭포(Pongour)')}는 달랏 주변에서 가장 넓은 자연 폭포로, 7단의 바위층이 있고 입장료는 약 20,000동입니다. 멀기 때문에 개인 차량이나 기사 포함 렌터카로 가는 것이 좋습니다({k('thue-xe-o-to-da-lat', '달랏 렌터카')} 참고). 참고: 상류 수력발전소 때문에 예전보다 수량이 적으니 옛 사진처럼 물보라가 치는 모습은 기대하지 마세요. 건기에는 물이 잔잔하고 앉아 쉴 바위가 드러나며, 우기에는 이끼 낀 바위가 매우 미끄럽고 물이 빠르게 불어날 수 있습니다.</p>

<h2 id="t9">코스 8, 9 – 2일, 3일, 5일</h2>
<ul>
<li><strong>1박 2일:</strong> 1일차 – 코스 3(남쪽), 저녁 코스 1(야시장). 2일차 – 코스 5(꺼우닷 운해, 짜이맛) 또는 코스 4(랑비앙) 후 귀가.</li>
<li><strong>2박 3일:</strong> {k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 자유여행 일정')}에서 시간대별 일정을 보세요.</li>
<li><strong>4박 5일, 산 + 바다:</strong> {k('lich-trinh-da-lat-mui-ne-5-ngay', '달랏 – 무이네 5일 일정')}.</li>
<li><strong>직접 짜기 싫다면:</strong> {k('tour-da-lat-1-ngay', '달랏 1일 투어')}가 남쪽 명소를 묶어 줍니다.</li>
</ul>

<h2 id="t10">일정 짜는 팁</h2>
<ol>
<li><strong>반나절에 한 방향</strong> – 한 번에 북쪽에서 남쪽으로 가로지르면 차에서 시간을 많이 버립니다.</li>
<li><strong>운해:</strong> 약 5:00 – 6:30에 도착, 비가 오거나 습하고 바람 없는 밤 다음 날이 가장 좋습니다. 운해는 보통 한 시간 정도 지나면 햇볕에 걷힙니다.</li>
<li><strong>햇볕이 강한 곳(꽃 언덕, 폭포)은 이른 아침이나 늦은 오후에</strong> – 시원하고 사진도 예쁩니다.</li>
<li><strong>우기(5월 – 11월)</strong>에는 보통 오후에 비가 오니 야외 명소는 오전에 몰아서 가세요.</li>
<li><strong>이동:</strong> 1–2명은 오토바이 렌트, 가족은 기사 포함 7인승 차량 – {k('thue-xe-may-da-lat', '오토바이 렌트')}와 {k('thue-xe-o-to-da-lat', '렌터카')} 글 참고. 🔖 저장 버튼을 눌러 두면 여행 중에 이 페이지를 다시 열 수 있습니다.</li>
</ol>
<p class="note">거리, 운영 시간, 입장료는 LaDo Travel의 각 상세 글(글마다 출처 표기, 2025–2026 업데이트)에서 가져왔습니다. 운영 시간은 계절과 연휴에 따라 바뀔 수 있으니 가기 전에 다시 확인하세요.</p>
'''

ko_faq = [
    ('달랏 1일 여행은 어디로 가야 하나요?', '처음이라면 남쪽: 로빈 언덕 케이블카, 쭉람 선원, 뚜옌럼 호수, 다딴라 폭포 – 모두 시내에서 약 3–7km로 쁘렌 고개 주변에 모여 있습니다. 운해를 좋아하면 동쪽: 일출 무렵 꺼우닷 차 언덕 후 짜이맛.'),
    ('달랏 반나절이면 어디를 갈 수 있나요?', '시내 걷기: 쑤언흐엉 호수, 달랏 시장, 달랏 기차역(호수에서 약 1km), 저녁에는 야시장. 또는 새벽에 주신(약 6km)이나 티엔푹득(약 10km) 같은 시내 근처 언덕에서 운해 보기.'),
    ('달랏은 며칠이면 충분한가요?', '1박 2일이면 시내와 한 방향(보통 남쪽). 2박 3일이면 운해와 랑비앙까지. 무이네 바다까지 가려면 4박 5일.'),
    ('달랏에서 하루에 여러 방향을 가도 되나요?', '권하지 않습니다. 명소가 도시 주변 네 방향에 흩어져 있어 반나절에 한 방향만 가야 차에서 보내는 시간이 줄어듭니다. 특히 고갯길에서는 더욱 그렇습니다.'),
]
ko_toc = [('t1', '시간별로 고르기'), ('t2', '반나절: 시내 걷기'), ('t3', '반나절: 시내 근처 운해'),
          ('t4', '남쪽 1일: 케이블카 – 뚜옌럼 – 다딴라'), ('t5', '북쪽 1일: 황금 계곡 – 랑비앙'),
          ('t6', '동쪽 1일: 꺼우닷 – 짜이맛'), ('t7', '서쪽 1일: 따눙 고개'), ('t8', '조금 멀리: 뽕구르 폭포'),
          ('t9', '2일, 3일, 5일'), ('t10', '일정 짜는 팁')]
ko_more = [('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'), ('da-lat-co-gi-choi', '달랏 가볼 만한 곳'),
           ('san-may-da-lat', '달랏 운해 보기'), ('tour-da-lat-1-ngay', '달랏 1일 투어'),
           ('thue-xe-may-da-lat', '달랏 오토바이 렌트'), ('di-da-lat-bang-gi', '달랏 가는 방법')]
ko_src = list(zip(SRC, [
    'SGGP – 깜리 – 프억타인 도로 개통 (2026년 7월, 베트남어)',
    'MIA.vn – 달랏 케이블카 (2025년 10월, 베트남어)',
    'Travel.com.vn – 달랏 황금 계곡 (2026년 9월, 베트남어)',
    'VinWonders – 달랏 꺼우닷 차 언덕 (베트남어)',
    'CafeF – 달랏 – 짜이맛 열차표 (2026년 11월, 베트남어)',
    '달랏 시립 꽃 정원 – 공식 사이트 (베트남어)',
    'MIA.vn – 달랏 더 플로레스트 (2026년 7월, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 일정: 반나절, 1일, 2–3일 – 추천 코스 9가지 | LaDo',
     '시간별 달랏 일정: 반나절, 1일, 2·3·5일 – 가까운 명소를 묶은 9가지 코스',
     '가진 시간에 맞춘 달랏 일정: 반나절 시내 걷기나 운해, 방향별 1일 코스(남·북·동·서), 뽕구르 폭포, 1박 2일·2박 3일·4박 5일 계획.',
     '달랏은 볼거리가 많지만 도시 주변 네 방향에 흩어져 있습니다. 가장 덜 피곤한 방법은 <strong>반나절에 한 방향만</strong> 가는 것입니다. 아래는 반나절부터 5일까지, 가진 시간에 맞춰 고르는 9가지 추천 코스입니다. 각 명소 링크에서 입장료, 운영 시간, 가는 길을 자세히 볼 수 있습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('일정', '시간별 9가지 코스: 반나절, 방향별 1일, 뽕구르 폭포, 1박 2일·2박 3일·4박 5일.'))
