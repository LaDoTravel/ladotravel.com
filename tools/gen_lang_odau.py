"""Bản tiếng Anh + tiếng Hàn của /blog/o-dau-khi-di-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 11/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'o-dau-khi-di-da-lat'
DATE = '2026-12-21'
SRC = [
    'https://www.vietnamtourism.com/vi/noi-o-tai-a-lat-cac-khu-vuc-va-lua-chon-khach-san-theo-ngan-',
    'https://baolamdong.vn/mung-3-tet-du-khach-do-ve-da-lat-khach-san-khu-trung-tam-kin-phong-425439.html',
]
VI = '../../../blog/%s/index.html'

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Quick summary: which area suits whom</h2><div class="tblwrap"><table><thead><tr><th>Area</th><th>Best for</th><th>Pros</th><th>Cons</th></tr></thead><tbody>
<tr><td>Around Da Lat Market</td><td>First-timers, no vehicle, food lovers</td><td>Walk to the night market, Xuan Huong Lake, eateries</td><td>Noisy and crowded, especially at weekends and holidays</td></tr>
<tr><td>Xuan Huong Lake – Tran Phu street</td><td>Families, older travellers, people who like strolling</td><td>Beautiful scenery, morning walks around the lake</td><td>Quiet in the evening, few late-night eateries</td></tr>
<tr><td>French villa quarter (Tran Hung Dao, Khoi Nghia Bac Son…)</td><td>Couples, people who want quiet</td><td>Old houses, pine forest, fresh air</td><td>Few places to eat, you often need a ride</td></tr>
<tr><td>Phan Dinh Phung – Nguyen Van Troi</td><td>Young travellers, budget trips, local food fans</td><td>Many places where Da Lat locals eat, low prices</td><td>About 2–3 km from the lake, you need a scooter or a ride</td></tr>
<tr><td>Tuyen Lam Lake – Prenn Pass</td><td>Resort stays, honeymoons, families with small children</td><td>Resorts in the pine forest, lake views, very quiet</td><td>Far from the centre, meals depend on the resort</td></tr>
<tr><td>Outskirts: Trai Mat, Cau Dat, Langbiang</td><td>Cloud hunting, photography, garden homestays</td><td>Close to cloud-hunting spots, tea hills, valley views</td><td>Long roads, very cold nights, you need your own transport</td></tr>
</tbody></table></div><p>If you are only staying 2–3 days and won't rent a vehicle, simply choose <strong>around the market or by Xuan Huong Lake</strong>. If you stay 4 days or more, you can split it: 2 nights in the centre for food and sightseeing, then 1–2 nights at Tuyen Lam Lake or an outskirts homestay to rest and hunt clouds.</p>

<h2 id="t2">Around Da Lat Market</h2><p>This is the most convenient area for first-time visitors. From streets such as <strong>Nguyen Chi Thanh, Nam Ky Khoi Nghia, Le Dai Hanh and Phan Boi Chau</strong>, a few minutes' walk takes you to the <a href="../cho-dem-da-lat/index.html">Da Lat night market</a>, Lam Vien Square and Xuan Huong Lake. Banh can, grilled rice paper, chicken hotpot with e leaves and soy milk are all within walking distance – see <a href="../an-gi-o-da-lat/index.html">what to eat in Da Lat</a>.</p><ul>
<li><strong>Type of lodging:</strong> 1–3 star mini hotels, hostels and a few larger hotels.</li>
<li><strong>Choose:</strong> a room on a high floor, facing the lake or the back, and avoid rooms right on steep streets with constant scooter traffic.</li>
<li><strong>Note:</strong> this area is the first to sell out at holidays. According to Lam Dong newspaper, during Tet 2026 advance bookings on Nguyen Chi Thanh, Nam Ky Khoi Nghia, Le Dai Hanh and Pham Ngu Lao streets reached nearly 100%.</li></ul>

<h2 id="t3">Xuan Huong Lake – Tran Phu street</h2><p>The area around Xuan Huong Lake and Tran Phu street (home to the Dalat Palace and many long-established hotels) is quieter than the market area but still close to the centre. In the morning you can walk a loop of the lake and stop at a lakeside café to watch the mist; in the evening the night market is a 10–15 minute walk away.</p><ul>
<li><strong>Best for:</strong> families travelling with grandparents, people who want quiet but convenience.</li>
<li><strong>Cons:</strong> quite empty in the evening, with few places open late. Some stretches mean walking uphill.</li>
<li><strong>Close to:</strong> Da Lat Railway Station, Bao Dai Palace and Robin Hill (for the <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">cable car to Truc Lam Monastery</a>).</li></ul>

<h2 id="t4">French villa quarter</h2><p>Around <strong>Tran Hung Dao, Khoi Nghia Bac Son and Hung Vuong</strong> streets stand villas built in the French era among pine trees. Many have become boutique hotels or garden homestays. This is the area for people who want to feel "old Da Lat": misty mornings, the sound of wind in the pines at night, almost no horns.</p><ul>
<li><strong>Best for:</strong> couples, remote workers, people who like photographing architecture.</li>
<li><strong>Cons:</strong> eateries are scattered; for dinner you usually need to call a ride or ride your own scooter. Steep, winding roads.</li>
<li><strong>Tip:</strong> ask whether the villa has a heater or electric blanket – old houses have high ceilings and December – January nights are quite cold.</li></ul>

<h2 id="t5">Phan Dinh Phung – Nguyen Van Troi area</h2><p>This is a lively residential area where Da Lat locals actually go for dinner. Phan Dinh Phung street has many places serving banh mi xiu mai (meatball baguette), noodle soup, hotpot and coffee at local prices. Hostels and homestays here are usually cheaper than in the market area, with dorm beds for solo travellers.</p><ul>
<li><strong>Best for:</strong> young travellers, backpackers, budget trips.</li>
<li><strong>Cons:</strong> about 2–3 km from Xuan Huong Lake, not convenient to walk to the centre – rent a scooter or call a ride.</li></ul>

<h2 id="t6">Tuyen Lam Lake and Prenn Pass</h2><p>South of the city, around <strong>Tuyen Lam Lake</strong>, large resorts sit in the pine forest with pools, restaurants and their own activities (kayaking, cycling, camping). From here you are close to Datanla Falls, Truc Lam Monastery and the road to Lien Khuong Airport.</p><ul>
<li><strong>Best for:</strong> resort breaks, honeymoons, families with small children who want to stay in one place.</li>
<li><strong>Cons:</strong> about 15–20 minutes' drive to the centre; meals are mostly inside the resort and cost more than in town.</li>
<li><strong>Combine with:</strong> for sights around the lake see <a href="../thac-da-lat/index.html">Da Lat waterfalls</a> and <a href="../ho-tuyen-lam-da-lat/index.html">Tuyen Lam Lake</a>.</li></ul>

<h2 id="t7">Outskirts homestays: Trai Mat, Cau Dat, Langbiang</h2><p>Many "hill view" homestays famous on social media are on the outskirts: towards <strong>Trai Mat – Cau Dat</strong> (near the tea hills and the eastern cloud-hunting spots), or towards <strong>Langbiang – Lac Duong</strong> to the north. The advantage is waking up to clouds right in front of your porch, without getting up at 4 a.m. to ride there.</p><ul>
<li><strong>Best for:</strong> people going <a href="../san-may-da-lat/index.html">cloud hunting in Da Lat</a>, visiting the <a href="../doi-che-cau-dat/index.html">Cau Dat tea hills</a> or climbing <a href="../nui-langbiang-da-lat/index.html">Langbiang Mountain</a>.</li>
<li><strong>Cons:</strong> from a few km to a few dozen km from the centre, with dark, foggy roads at night; you practically have to drive yourself or book a transfer. Few places to eat near the homestays.</li>
<li><strong>Note:</strong> photos online are usually taken in the best weather. Look at real guest photos in the reviews, and ask the host about hot water, the access road (can a car get in?) and check-in time.</li></ul>

<h2 id="t8">Room prices (reference)</h2><p>The table below summarises double-room prices by area, taken from the Vietnam Tourism guide updated in October 2026. These are weekday prices; weekends and holidays are much higher.</p><div class="tblwrap"><table><thead><tr><th>Area</th><th>Budget</th><th>Mid-range</th><th>Upscale</th></tr></thead><tbody>
<tr><td>Around Da Lat Market</td><td>250,000–350,000 VND</td><td>900,000–1,400,000 VND</td><td>from about 3,500,000 VND</td></tr>
<tr><td>Xuan Huong Lake – Tran Phu</td><td>300,000–450,000 VND</td><td>800,000–1,200,000 VND</td><td>from about 4,000,000 VND</td></tr>
<tr><td>French villa quarter</td><td>350,000–500,000 VND</td><td>1,200,000–1,800,000 VND</td><td>from about 2,500,000 VND</td></tr>
<tr><td>Phan Dinh Phung – Nguyen Van Troi</td><td>dorm bed 120,000–180,000 VND; double room 400,000–550,000 VND</td><td>1,000,000–1,500,000 VND</td><td>from about 2,800,000 VND</td></tr>
</tbody></table></div><p class="note">Price per night, double room, excluding holidays. Tuyen Lam Lake resorts and outskirts homestays vary widely by room type – check booking sites directly.</p>

<h2 id="t9">Booking for Tet 2027</h2><p>Lunar New Year (Tet) is Da Lat's busiest time of year. According to Lam Dong newspaper, during Tet 2026 room prices rose about <strong>1.5–3 times</strong> compared with normal days: a budget single room cost about 600,000 VND per night (about 200,000 VND normally) and doubles up to 1.2 million VND; 2–3 star hotels charged about 700,000–900,000 VND for a single and 1.4–1.6 million VND for a double. Many 4–5 star hotels held prices for guests who booked ahead.</p><ul>
<li><strong>Book early:</strong> if you are going for Tet 2027, book now (December), especially in the market and lake areas.</li>
<li><strong>Choose free cancellation:</strong> so you can change plans if the weather or your holiday dates change.</li>
<li><strong>Avoid the 2nd – 5th day of Tet:</strong> this is the peak. Going before Tet or from the 6th day onwards is easier and cheaper.</li>
<li><strong>Stay outside the centre:</strong> the Phan Dinh Phung area, Tuyen Lam Lake or the outskirts often still have rooms when the centre is full.</li></ul>
<p>For itineraries and festivals see <a href="{VI % 'da-lat-tet-2027'}">Da Lat Tet 2027</a> (Vietnamese), and for the flower season <a href="../mai-anh-dao-da-lat/index.html">Da Lat cherry blossoms</a>.</p>

<h2 id="t10">Tips for choosing a room in Da Lat</h2><ul>
<li><strong>No need for air-conditioning,</strong> but you do need reliable hot water and thick blankets. In the dry season (December – March) nights can drop below 15°C.</li>
<li><strong>Ask about parking:</strong> many mini hotels in the centre sit on narrow slopes that cars struggle to reach.</li>
<li><strong>Get a room with a window:</strong> Da Lat is humid and windowless rooms easily smell musty.</li>
<li><strong>Read recent reviews:</strong> look for comments on noise, hot water and how clean the bedding is.</li>
<li><strong>Beware of booking offers via messages</strong> with unusually low prices that ask for a bank transfer up front – book through a reputable booking site or contact the hotel's own number directly.</li>
<li><strong>Plan your transport:</strong> see <a href="../di-da-lat-bang-gi/index.html">how to get to Da Lat</a> for rides from the airport and bus stations to each area.</li></ul>
'''

en_faq = [
    ('Where should I stay on my first trip to Da Lat?', 'Around Da Lat Market or by Xuan Huong Lake. From there you can walk to the night market, Lam Vien Square and many eateries, and explore the centre without renting a vehicle.'),
    ('Which area of Da Lat is quiet but still close to the centre?', 'The French villa quarter around Tran Hung Dao and Khoi Nghia Bac Son streets, and the Xuan Huong Lake – Tran Phu street area. Both are quieter than the market area and only a few minutes by car from the centre.'),
    ('How much do Da Lat room prices rise at Tet?', 'According to Lam Dong newspaper, during Tet 2026 room prices rose about 1.5–3 times compared with normal days, and the centre was almost fully booked from the 2nd to the 5th day of Tet. Book early and choose free cancellation.'),
    ('Should I stay in an outskirts homestay to hunt clouds?', 'Yes, if you drive yourself and don\'t mind being far from the centre. Homestays towards Trai Mat – Cau Dat or Langbiang let you watch the clouds first thing in the morning. Without a vehicle, it is easier to stay in the centre and book a cloud-hunting tour.'),
    ('Do I need a room with air-conditioning in Da Lat?', 'Hardly ever. What matters more is hot water, thick blankets and a room with a window to avoid damp. In the dry season, nights can drop below 15°C.'),
]
en_toc = [('t1', 'Quick summary: which area suits whom'), ('t2', 'Around Da Lat Market'), ('t3', 'Xuan Huong Lake – Tran Phu'),
          ('t4', 'French villa quarter'), ('t5', 'Phan Dinh Phung – Nguyen Van Troi'), ('t6', 'Tuyen Lam Lake and Prenn Pass'),
          ('t7', 'Outskirts homestays'), ('t8', 'Room prices'), ('t9', 'Booking for Tet 2027'), ('t10', 'Tips for choosing a room')]
en_more = [('di-da-lat-bang-gi', 'How to get to Da Lat'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'),
           ('taxi-da-lat', 'Taxis in Da Lat'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat 3-day itinerary'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat'), ('san-may-da-lat', 'Cloud hunting in Da Lat')]
en_src = list(zip(SRC, [
    'Vietnam Tourism – Where to stay in Da Lat: areas and hotels by budget (updated Oct 2026; Vietnamese)',
    'Lam Dong newspaper – 3rd day of Tet: visitors flock to Da Lat, central hotels fully booked (Feb 2026; Vietnamese)']))

make('en', SLUG, DATE,
     'Where to stay in Da Lat: best areas and room prices 2026 | LaDo',
     'Where to stay in Da Lat? Choosing the right area for your kind of trip',
     'Where to stay in Da Lat? Six areas compared: around the market, Xuan Huong Lake, the French villa quarter, Phan Dinh Phung, Tuyen Lam Lake and outskirts homestays – reference room prices and Tet 2027 booking tips.',
     'Da Lat is not big, but choosing the wrong area can cost you an hour a day getting around – or a night\'s sleep to noise. This guide splits Da Lat into <strong>6 places to stay</strong>: around <strong>Da Lat Market</strong>, by <strong>Xuan Huong Lake</strong>, the <strong>French villa quarter</strong>, the <strong>Phan Dinh Phung</strong> area, <strong>Tuyen Lam Lake</strong> and <strong>outskirts homestays</strong> (Trai Mat, Cau Dat, Langbiang) – with reference prices and booking tips for <strong>Tet 2027</strong>.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Where to stay', 'Six areas to stay in Da Lat compared: who each suits, reference room prices and Tet 2027 booking tips.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">한눈에 보기: 지역별 추천 대상</h2><div class="tblwrap"><table><thead><tr><th>지역</th><th>추천 대상</th><th>장점</th><th>단점</th></tr></thead><tbody>
<tr><td>달랏 시장 주변</td><td>첫 방문, 차량 없음, 먹거리 좋아하는 사람</td><td>야시장, 쑤언흐엉 호수, 식당까지 도보</td><td>시끄럽고 붐빔, 특히 주말과 명절</td></tr>
<tr><td>쑤언흐엉 호수 – 쩐푸 거리</td><td>가족, 어르신, 산책을 좋아하는 사람</td><td>아름다운 풍경, 아침 호숫가 산책</td><td>저녁에 한산하고 늦게 여는 식당이 적음</td></tr>
<tr><td>프랑스 빌라 지구 (쩐흥다오, 커이응이어박선 등)</td><td>커플, 조용함을 원하는 사람</td><td>옛 저택, 소나무 숲, 맑은 공기</td><td>식당이 드물어 자주 차를 불러야 함</td></tr>
<tr><td>판딘풍 – 응우옌반쪼이</td><td>젊은 여행자, 알뜰 여행, 현지 음식 애호가</td><td>달랏 현지인이 가는 식당이 많고 저렴</td><td>호수에서 약 2–3km, 오토바이나 차량 필요</td></tr>
<tr><td>뚜옌럼 호수 – 쁘렌 고개</td><td>휴양, 신혼여행, 어린 자녀 동반 가족</td><td>소나무 숲속 리조트, 호수 전망, 매우 조용함</td><td>시내에서 멀고 식사는 리조트에 의존</td></tr>
<tr><td>교외: 짜이맛, 꺼우덧, 랑비앙</td><td>구름 사냥, 사진, 정원 홈스테이</td><td>구름 명소, 차 언덕, 계곡 전망과 가까움</td><td>길이 멀고 밤이 매우 추우며 직접 운전 필요</td></tr>
</tbody></table></div><p>2–3일만 머물고 차량을 빌리지 않는다면 <strong>시장 주변이나 쑤언흐엉 호숫가</strong>를 고르세요. 4일 이상이라면 나눠서 묵을 수 있습니다: 시내에서 2박하며 먹고 구경한 뒤, 뚜옌럼 호수나 교외 홈스테이에서 1–2박하며 쉬고 구름을 보세요.</p>

<h2 id="t2">달랏 시장 주변</h2><p>처음 오는 여행자에게 가장 편한 지역입니다. <strong>응우옌찌타인(Nguyễn Chí Thanh), 남끼커이응이어(Nam Kỳ Khởi Nghĩa), 레다이하인(Lê Đại Hành), 판보이쩌우(Phan Bội Châu)</strong> 같은 거리에서 몇 분만 걸으면 <a href="{VI % 'cho-dem-da-lat'}">달랏 야시장</a>(베트남어), 럼비엔 광장, 쑤언흐엉 호수에 닿습니다. 반깐, 반짱느엉(구운 라이스페이퍼), 라이에 닭고기 전골, 두유 가게가 모두 걸어갈 거리에 있습니다 – <a href="../an-gi-o-da-lat/index.html">달랏 먹거리</a> 참고.</p><ul>
<li><strong>숙소 형태:</strong> 1–3성 미니 호텔, 호스텔, 일부 대형 호텔.</li>
<li><strong>고르는 법:</strong> 높은 층, 호수 쪽이나 뒤쪽 방을 고르고, 오토바이가 계속 오르내리는 가파른 도로에 붙은 방은 피하세요.</li>
<li><strong>참고:</strong> 명절에 가장 먼저 방이 차는 지역입니다. 람동 신문에 따르면 2026년 뗏(설) 기간 응우옌찌타인, 남끼커이응이어, 레다이하인, 팜응우라오 거리의 사전 예약률이 거의 100%에 달했습니다.</li></ul>

<h2 id="t3">쑤언흐엉 호수 – 쩐푸 거리</h2><p>쑤언흐엉 호수 주변과 쩐푸(Trần Phú) 거리(달랏 팰리스와 오래된 호텔이 많은 곳)는 시장 주변보다 조용하면서도 시내와 가깝습니다. 아침에는 호수 한 바퀴를 걷고 호숫가 카페에서 안개를 바라볼 수 있고, 저녁에는 10–15분 걸으면 야시장입니다.</p><ul>
<li><strong>추천 대상:</strong> 조부모와 함께하는 가족, 조용하면서도 편리함을 원하는 사람.</li>
<li><strong>단점:</strong> 저녁에 꽤 한산하고 늦게까지 여는 가게가 적습니다. 일부 구간은 오르막을 걸어야 합니다.</li>
<li><strong>가까운 곳:</strong> 달랏 기차역, 바오다이 별궁, 로빈 언덕 (<a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">쭉람 선원 케이블카</a> 탑승).</li></ul>

<h2 id="t4">프랑스 빌라 지구</h2><p><strong>쩐흥다오(Trần Hưng Đạo), 커이응이어박선(Khởi Nghĩa Bắc Sơn), 흥브엉(Hùng Vương)</strong> 거리 주변에는 프랑스 시대에 지어진 빌라들이 소나무 숲 사이에 있습니다. 상당수가 부티크 호텔이나 정원 홈스테이가 되었습니다. "옛 달랏"을 느끼고 싶은 사람을 위한 지역으로, 아침엔 안개가 끼고 밤엔 솔바람 소리가 들리며 경적 소리가 거의 없습니다.</p><ul>
<li><strong>추천 대상:</strong> 커플, 원격 근무자, 건축 사진을 좋아하는 사람.</li>
<li><strong>단점:</strong> 식당이 흩어져 있어 저녁을 먹으려면 보통 차를 부르거나 직접 오토바이를 타야 합니다. 경사가 심하고 굽은 길이 많습니다.</li>
<li><strong>팁:</strong> 빌라에 난방기나 전기담요가 있는지 꼭 물어보세요. 옛 저택은 천장이 높아 12월 – 1월 밤에 꽤 춥습니다.</li></ul>

<h2 id="t5">판딘풍 – 응우옌반쪼이 지역</h2><p>달랏 사람들이 실제로 저녁을 먹으러 가는 활기찬 주거 지역입니다. 판딘풍(Phan Đình Phùng) 거리에는 반미 씨우마이(미트볼 반미), 국수, 전골, 커피를 현지 가격으로 파는 가게가 많습니다. 이곳 호스텔과 홈스테이는 보통 시장 주변보다 저렴하고, 혼자 여행하는 사람을 위한 도미토리도 있습니다.</p><ul>
<li><strong>추천 대상:</strong> 젊은 여행자, 배낭여행자, 알뜰 여행.</li>
<li><strong>단점:</strong> 쑤언흐엉 호수에서 약 2–3km로 시내까지 걷기 불편합니다 – 오토바이를 빌리거나 차를 부르세요.</li></ul>

<h2 id="t6">뚜옌럼 호수와 쁘렌 고개</h2><p>시 남쪽 <strong>뚜옌럼 호수(hồ Tuyền Lâm)</strong> 주변에는 소나무 숲속에 수영장, 레스토랑, 자체 활동(카약, 자전거, 캠핑)을 갖춘 대형 리조트가 있습니다. 다딴라 폭포, 쭉람 선원, 리엔크엉 공항 가는 길과 가깝습니다.</p><ul>
<li><strong>추천 대상:</strong> 휴양, 신혼여행, 한곳에 머물고 싶은 어린 자녀 동반 가족.</li>
<li><strong>단점:</strong> 시내까지 차로 약 15–20분, 식사는 주로 리조트 안에서 해야 하고 시내보다 비쌉니다.</li>
<li><strong>함께 둘러보기:</strong> 호수 주변 명소는 <a href="../thac-da-lat/index.html">달랏 폭포</a>와 <a href="../ho-tuyen-lam-da-lat/index.html">뚜옌럼 호수</a> 참고.</li></ul>

<h2 id="t7">교외 홈스테이: 짜이맛, 꺼우덧, 랑비앙</h2><p>SNS에서 유명한 "언덕 전망" 홈스테이 상당수가 교외에 있습니다: <strong>짜이맛(Trại Mát) – 꺼우덧(Cầu Đất)</strong> 방향(차 언덕과 동쪽 구름 명소 근처) 또는 북쪽 <strong>랑비앙(Langbiang) – 락즈엉(Lạc Dương)</strong> 방향입니다. 새벽 4시에 일어나 달려가지 않아도 아침에 일어나면 바로 처마 앞에서 구름을 볼 수 있다는 것이 장점입니다.</p><ul>
<li><strong>추천 대상:</strong> <a href="../san-may-da-lat/index.html">달랏 구름 사냥</a>, <a href="../doi-che-cau-dat/index.html">꺼우덧 차 언덕</a> 방문, <a href="{VI % 'nui-langbiang-da-lat'}">랑비앙 산</a>(베트남어) 등반을 계획하는 사람.</li>
<li><strong>단점:</strong> 시내에서 몇 km에서 수십 km 떨어져 있고 밤길은 어둡고 안개가 낍니다. 직접 운전하거나 픽업 차량을 예약해야 합니다. 홈스테이 주변에 식당이 적습니다.</li>
<li><strong>참고:</strong> 온라인 사진은 보통 날씨가 가장 좋을 때 찍은 것입니다. 후기의 실제 투숙객 사진을 보고, 온수, 진입로(차가 들어갈 수 있는지), 체크인 시간을 주인에게 물어보세요.</li></ul>

<h2 id="t8">객실 요금 참고</h2><p>아래 표는 2026년 10월 업데이트된 Vietnam Tourism 가이드의 지역별 더블룸 요금을 정리한 것입니다. 평일 요금이며 주말과 명절에는 훨씬 비쌉니다.</p><div class="tblwrap"><table><thead><tr><th>지역</th><th>저가</th><th>중급</th><th>고급</th></tr></thead><tbody>
<tr><td>달랏 시장 주변</td><td>250,000–350,000동</td><td>900,000–1,400,000동</td><td>약 3,500,000동부터</td></tr>
<tr><td>쑤언흐엉 호수 – 쩐푸</td><td>300,000–450,000동</td><td>800,000–1,200,000동</td><td>약 4,000,000동부터</td></tr>
<tr><td>프랑스 빌라 지구</td><td>350,000–500,000동</td><td>1,200,000–1,800,000동</td><td>약 2,500,000동부터</td></tr>
<tr><td>판딘풍 – 응우옌반쪼이</td><td>도미토리 120,000–180,000동, 더블룸 400,000–550,000동</td><td>1,000,000–1,500,000동</td><td>약 2,800,000동부터</td></tr>
</tbody></table></div><p class="note">1박 더블룸 요금, 명절 제외. 뚜옌럼 호수 리조트와 교외 홈스테이는 객실 등급에 따라 차이가 커서 예약 사이트에서 직접 확인하세요.</p>

<h2 id="t9">2027년 뗏(설) 숙소 예약</h2><p>음력 설(뗏)은 달랏이 1년 중 가장 붐비는 시기입니다. 람동 신문에 따르면 2026년 뗏 기간 객실 요금은 평소보다 약 <strong>1.5–3배</strong> 올랐습니다: 저가 싱글룸은 1박 약 600,000동(평소 약 200,000동), 더블룸은 최대 120만 동, 2–3성 호텔은 싱글 약 700,000–900,000동, 더블 140만–160만 동이었습니다. 4–5성 호텔 상당수는 사전 예약 고객에게 요금을 유지했습니다.</p><ul>
<li><strong>일찍 예약:</strong> 2027년 뗏에 간다면 지금(12월)부터 예약하세요. 특히 시장 주변과 호숫가.</li>
<li><strong>무료 취소 객실 선택:</strong> 날씨나 휴가 일정이 바뀔 때 계획을 바꿀 수 있도록.</li>
<li><strong>음력 2일 – 5일은 피하기:</strong> 가장 붐비는 때입니다. 설 전이나 음력 6일 이후에 가면 방 구하기 쉽고 저렴합니다.</li>
<li><strong>시내 밖에 묵기:</strong> 시내가 꽉 차도 판딘풍 지역, 뚜옌럼 호수, 교외에는 방이 남아 있는 경우가 많습니다.</li></ul>
<p>일정과 축제는 <a href="{VI % 'da-lat-tet-2027'}">달랏 2027년 뗏</a>(베트남어), 꽃 시즌은 <a href="../mai-anh-dao-da-lat/index.html">달랏 벚꽃(마이아인다오)</a>을 참고하세요.</p>

<h2 id="t10">달랏 숙소 고르는 팁</h2><ul>
<li><strong>에어컨은 필요 없지만</strong> 안정적인 온수와 두꺼운 이불은 필요합니다. 건기(12월 – 3월)에는 밤 기온이 15°C 아래로 내려갈 수 있습니다.</li>
<li><strong>주차를 물어보세요:</strong> 시내 미니 호텔 상당수가 좁은 비탈길에 있어 차가 들어가기 어렵습니다.</li>
<li><strong>창문 있는 방:</strong> 달랏은 습해서 창문 없는 방은 쉽게 곰팡이 냄새가 납니다.</li>
<li><strong>최근 후기 읽기:</strong> 소음, 온수, 침구 청결에 관한 평을 살펴보세요.</li>
<li><strong>메시지로 오는 예약 제안 주의:</strong> 비정상적으로 싸면서 선입금을 요구한다면 조심하세요 – 신뢰할 수 있는 예약 사이트를 이용하거나 호텔 공식 번호로 직접 연락하세요.</li>
<li><strong>이동 계획:</strong> 공항, 버스터미널에서 각 지역까지 가는 방법은 <a href="../di-da-lat-bang-gi/index.html">달랏 가는 방법</a> 참고.</li></ul>
'''

ko_faq = [
    ('달랏 첫 여행이라면 어느 지역에 묵어야 하나요?', '달랏 시장 주변이나 쑤언흐엉 호숫가가 좋습니다. 야시장, 럼비엔 광장, 많은 식당까지 걸어갈 수 있어 차량을 빌리지 않아도 시내를 둘러볼 수 있습니다.'),
    ('조용하면서 시내와 가까운 지역은 어디인가요?', '쩐흥다오, 커이응이어박선 거리 주변의 프랑스 빌라 지구와 쑤언흐엉 호수 – 쩐푸 거리 지역입니다. 두 곳 모두 시장 주변보다 조용하고 차로 몇 분이면 시내에 닿습니다.'),
    ('뗏(설) 기간 달랏 객실 요금은 얼마나 오르나요?', '람동 신문에 따르면 2026년 뗏 기간 객실 요금은 평소보다 약 1.5–3배 올랐고, 음력 2일부터 5일까지 시내는 거의 만실이었습니다. 일찍 예약하고 무료 취소 객실을 고르세요.'),
    ('구름을 보려면 교외 홈스테이에 묵는 게 좋을까요?', '직접 운전하고 시내에서 먼 것을 감수한다면 좋습니다. 짜이맛 – 꺼우덧이나 랑비앙 방향 홈스테이에서는 아침에 바로 구름을 볼 수 있습니다. 차량이 없다면 시내에 묵고 구름 사냥 투어를 예약하는 편이 더 편합니다.'),
    ('달랏 숙소에 에어컨이 필요한가요?', '거의 필요 없습니다. 온수, 두꺼운 이불, 습기를 피할 수 있는 창문 있는 방이 더 중요합니다. 건기에는 밤 기온이 15°C 아래로 내려갈 수 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '달랏 시장 주변'), ('t3', '쑤언흐엉 호수 – 쩐푸'),
          ('t4', '프랑스 빌라 지구'), ('t5', '판딘풍 – 응우옌반쪼이'), ('t6', '뚜옌럼 호수와 쁘렌 고개'),
          ('t7', '교외 홈스테이'), ('t8', '객실 요금'), ('t9', '2027년 뗏 숙소 예약'), ('t10', '숙소 고르는 팁')]
ko_more = [('di-da-lat-bang-gi', '달랏 가는 방법'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기'),
           ('taxi-da-lat', '달랏 택시'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'),
           ('da-lat-co-gi-choi', '달랏 가볼 만한 곳'), ('san-may-da-lat', '달랏 구름 사냥')]
ko_src = list(zip(SRC, [
    'Vietnam Tourism – 달랏 숙소: 지역과 예산별 호텔 (2026년 10월 업데이트, 베트남어)',
    '람동 신문 – 뗏 3일째, 관광객 달랏으로 몰려 시내 호텔 만실 (2026년 2월, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 숙소 어디가 좋을까: 지역별 추천과 2026년 객실 요금 | LaDo',
     '달랏 숙소, 어디에 묵을까? 여행 스타일에 맞는 지역 고르기',
     '달랏 숙소 어디가 좋을까? 시장 주변, 쑤언흐엉 호수, 프랑스 빌라 지구, 판딘풍, 뚜옌럼 호수, 교외 홈스테이 6개 지역 비교 – 객실 요금 참고와 2027년 뗏(설) 예약 팁.',
     '달랏은 크지 않지만 지역을 잘못 고르면 매일 이동에 한 시간을 쓰거나 소음 때문에 잠을 설칠 수 있습니다. 이 글은 달랏을 <strong>6개 숙박 지역</strong>으로 나눕니다: <strong>달랏 시장</strong> 주변, <strong>쑤언흐엉 호수(hồ Xuân Hương)</strong>변, <strong>프랑스 빌라 지구</strong>, <strong>판딘풍</strong> 지역, <strong>뚜옌럼 호수</strong>, <strong>교외 홈스테이</strong>(짜이맛, 꺼우덧, 랑비앙) – 객실 요금 참고와 <strong>2027년 뗏(설)</strong> 예약 팁도 함께 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('숙소', '달랏 6개 숙박 지역 비교: 지역별 추천 대상, 객실 요금 참고, 2027년 뗏 예약 팁.'))
