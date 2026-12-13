"""Bản tiếng Anh + tiếng Hàn của /blog/doi-che-cau-dat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'doi-che-cau-dat'
DATE = '2026-12-13'
MAP = 'https://www.google.com/maps/search/?api=1&query=%C4%90%E1%BB%93i%20ch%C3%A8%20C%E1%BA%A7u%20%C4%90%E1%BA%A5t%20%C4%90%C3%A0%20L%E1%BA%A1t'
VI = '../../../blog/%s/index.html'
SRC = [
    'https://vinwonders.com/vi/wonderpedia/news/doi-che-cau-dat/',
    'https://mia.vn/cam-nang-du-lich/kham-pha-cau-dat-farm-14120',
    'https://nhandan.vn/bao-tang-tra-dau-tien-o-viet-nam-post641126.html',
    'https://vnexpress.net/thoi-su/ly-do-tra-cau-dat-qua-tram-nam-van-thom-ngon-3765604.html',
    'https://ghtk.vn/blog/thanh-pho-da-lat-sau-sap-nhap/',
    'https://baolamdong.vn/doc-dao-khong-gian-van-hoa-am-thuc-tra-382999.html',
    'https://localvietnam.com/lam-dong/dalat/long-dinh-tea-museum/',
    'https://www.klook.com/activity/114867-da-lat-long-dinh-tea-museum-ticket',
]

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Where is Cau Dat tea hill?</h2>
<p>Cau Dat is a highland area southeast of Da Lat, about <b>23–25 km</b> from the old city centre. The best-known tea estate is <b>Cau Dat Farm</b> in Truong Tho hamlet, now part of <b>Xuan Truong – Da Lat ward</b> (formerly Tram Hanh commune; the new ward was created in 2025 from Ward 11 and the communes of Xuan Tho, Xuan Truong and Tram Hanh). The tea grows at about <b>1,650 m</b> above sea level – higher than central Da Lat – so it is cool all year, with frequent mist and clouds in the early morning.</p>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Location</td><td>Truong Tho hamlet, Xuan Truong – Da Lat ward, Lam Dong province (search “Cau Dat Farm” on maps)</td></tr>
<tr><td>Distance</td><td>About 23–25 km from central Da Lat, roughly 40–50 minutes by road</td></tr>
<tr><td>Altitude</td><td>About 1,650 m above sea level</td></tr>
<tr><td>Entrance</td><td>Free according to recent travel sites; tea tours and parking are charged separately</td></tr>
<tr><td>Best time</td><td>End of the rainy season into the dry season (about September – March); early morning for clouds</td></tr>
</tbody></table></div>
<p><a href="{MAP}" rel="noopener">📍 Directions on Google Maps</a></p>

<h2 id="t2">Almost 100 years of Cau Dat tea</h2>
<p>In the early 20th century, the French surveyed the Lam Vien plateau and found that Cau Dat had red soil, a cool climate and the right altitude for tea. After trial planting, in <b>1927</b> they founded the <b>Cau Dat tea estate</b> and built the first tea factory in Lam Dong, processing black tea for export to Europe. Nhan Dan newspaper calls it the first tea factory in Southeast Asia.</p>
<p>After several owners, the old factory was given a new role, and since <b>early 2021</b> it has been a <b>tea museum</b> – presented as the first tea museum in Vietnam – with rooms showing machinery, tools and the story of tea-making through the decades. Today the area mainly produces <b>oolong, green and black tea</b>; leaves are picked in the morning and processed the same day, keeping the light aroma and sweet aftertaste typical of highland tea.</p>

<h2 id="t3">Getting there from central Da Lat</h2>
<p>From the centre (Da Lat market, Xuan Huong lake), head towards <b>Trai Mat</b>, then continue on the road to Xuan Tho – Xuan Truong – Cau Dat. The road is paved with gentle slopes, lined with pine forest, vegetable gardens and greenhouses. The simplest way is to set “Cau Dat Farm” as your destination in a map app.</p>
<ul>
<li><b>Self-drive scooter:</b> the most flexible, especially if you want to chase clouds from 4–5 am. Early-morning roads are empty and dark with thick fog – ride slowly, lights on, wear a warm jacket and gloves. See <a href="../thue-xe-may-da-lat/index.html">scooter rental in Da Lat</a>.</li>
<li><b>Taxi, ride-hailing or private car:</b> good for families and larger groups. Ask the driver to wait or come back for you, as it is hard to get a car back from Cau Dat in the afternoon. See <a href="../thue-xe-o-to-da-lat/index.html">car rental in Da Lat</a>.</li>
<li><b>Joined day tour:</b> many Da Lat tours combine Cau Dat with other stops such as waterfalls, pagodas and vegetable farms – handy if you don't want to drive. See <a href="../tour-da-lat-1-ngay/index.html">Da Lat day tours</a>.</li>
</ul>
<p>New to Da Lat? See <a href="{VI % 'di-da-lat-bang-gi'}">how to get to Da Lat</a> (in Vietnamese) for flights, buses and private cars.</p>

<h2 id="t4">Tickets, tea tours and opening hours</h2>
<p>The figures below are <b>reference prices</b> collected by LaDo from recently updated travel sites; prices may change by season and holiday, so ask again at the counter.</p>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Reference price</th></tr></thead><tbody>
<tr><td>Cau Dat Farm entrance</td><td>Free</td></tr>
<tr><td>Scooter parking</td><td>About 5,000 VND per bike</td></tr>
<tr><td>Tea tour (tea picking and processing, factory – museum visit)</td><td>About 90,000 VND per adult; children under 1.2 m are usually free</td></tr>
<tr><td>Green farm tour</td><td>About 90,000 – 130,000 VND per person depending on the package</td></tr>
<tr><td>Opening hours</td><td>About 7:30 – 17:00 daily</td></tr>
</tbody></table></div>
<p class="tip">Cafés inside the estate charge for drinks separately. If you only want to see the tea hills and take photos, a coffee with a view is enough; if you are curious about tea-making, the tea tour is better value.</p>

<h2 id="t5">Things to do at Cau Dat</h2>
<ul>
<li><b>Walk the tea hills:</b> stroll between the rows of tea layered along the slopes; bright clothes stand out against the green in photos.</li>
<li><b>Tea museum and old tea factory:</b> see the machinery, tools and the almost century-long story of tea-making; best with a tea tour for a proper introduction.</li>
<li><b>Wooden cloud-watching bridge:</b> a wooden walkway at the top of the hill looking over the tea and the valley – a favourite spot for clouds and sunrise.</li>
<li><b>360-degree view café and vintage train carriage:</b> sip tea or coffee overlooking the hills; balconies and a rooftop for photos.</li>
<li><b>Wind turbines:</b> the large turbines on the nearby hills are a popular photo backdrop for couples.</li>
<li><b>Persimmon garden:</b> there is a persimmon garden in the estate, with fruit ripening around September – December.</li>
<li><b>Taste and buy tea:</b> try oolong, green and black tea where they are grown and pick some as gifts – see <a href="{VI % 'dac-san-da-lat-lam-qua'}">Da Lat specialties to take home</a> (in Vietnamese).</li>
</ul>

<h2 id="t6">Long Dinh Tea Museum and Long Dinh tea hills</h2>
<p>Cau Dat has <b>two</b> different tea museums, which people often confuse: the museum inside <b>Cau Dat Farm</b> (the old 1927 tea factory described above) and the <b>Long Dinh Tea Museum</b>, built by Long Dinh Company – a long-established oolong tea maker in the Cau Dat area. Long Dinh Museum is beside National Highway 20, in the Phat Chi area, now part of <b>Xuan Truong – Da Lat ward</b> (formerly Tram Hanh commune), about 20 km from the centre, next to pine forest and the area's tea hills.</p>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Long Dinh Tea Museum</th></tr></thead><tbody>
<tr><td>Location</td><td>National Highway 20, Phat Chi area, Xuan Truong – Da Lat ward (search “Bảo tàng Trà Long Đỉnh” on maps)</td></tr>
<tr><td>Opening hours</td><td>About 8:00 – 16:30 daily, last entry around 16:00 (according to a ticket site, checked 12/12/2026)</td></tr>
<tr><td>Reference ticket</td><td>About 100,000 VND per person for the basic package (visit + tea tasting); about 150,000 VND for the full package with guide, tea eggs and a drink. Prices may change – ask at the counter</td></tr>
<tr><td>Time needed</td><td>About 1 – 2 hours</td></tr>
</tbody></table></div>
<p><b>What to see:</b></p>
<ul>
<li><b>Tea history gallery:</b> hundreds of objects, pictures and old maps about world and Vietnamese tea; a statue of Shennong (Than Nong) at the main entrance. Lam Dong newspaper puts the museum grounds at about 3,500 m².</li>
<li><b>Tea pickers' tools:</b> picking baskets, conical hats, straw raincoats and old tea-processing machines.</li>
<li><b>Tea plants almost a hundred years old</b> brought by the French, plus a small tea garden in the grounds.</li>
<li><b>Tea tasting and tea-based food:</b> try oolong and green tea; the restaurant serves dishes such as tea rice, tea-boiled eggs, black-tea beef noodles and matcha ice cream (the restaurant is closed on some days – ask first if you plan to have lunch).</li>
</ul>
<p><b>Which one to choose?</b> For <b>wide tea hills, clouds and a café</b>, go to Cau Dat Farm. To <b>learn about tea in depth</b>, with a guide and several teas to taste, visit Long Dinh. Both are in the Cau Dat area, about 10–15 minutes apart by road, so you can combine them in one morning: clouds and tea hills first, then Long Dinh at around 9:00 – 10:00 once the museum is open.</p>
<p>The tea hills around the museum and along the Cau Dat road are mostly working land belonging to companies and local families: take photos only from paths and areas open to visitors, and don't walk into the tea rows or pick the buds.</p>

<h2 id="t7">Cloud hunting on the tea hills: what time, which season?</h2>
<p>Cau Dat is one of the best-known places for <a href="../san-may-da-lat/index.html">cloud hunting in Da Lat</a>. To see a sea of clouds, be there from about <b>5:00 – 6:30 am</b>, which means leaving the centre around 4:00 – 4:30. Clouds are best after a night of light rain, with still air and high humidity.</p>
<ul>
<li><b>Cloud season:</b> the end of the rainy season, about September to December, is when thick seas of clouds are most likely. The dry season (December – March) brings clear skies and sunshine – better for photographing the tea hills than for clouds.</li>
<li><b>Not every day has clouds:</b> check the forecast and ask your host or cloud-hunting groups from the day before. Staying 2–3 mornings improves your chances.</li>
<li><b>Opening hours:</b> Cau Dat Farm usually opens from 7:30, so if you want clouds at sunrise, ask your accommodation or locals in advance about a suitable viewpoint.</li>
</ul>
<p class="tip">At dawn, Cau Dat can be a few degrees colder than central Da Lat, and windy. Wear a thick jacket, scarf, wool hat and gloves – see tips in <a href="{VI % 'da-lat-thang-12'}">what to wear in Da Lat in December</a> (in Vietnamese).</p>

<h2 id="t8">Suggested itineraries</h2>
<h3>Half day (early morning, with cloud hunting)</h3>
<ol>
<li><b>4:00 – 4:30:</b> leave the centre and ride to Cau Dat.</li>
<li><b>5:00 – 7:00:</b> clouds and sunrise over the tea hills.</li>
<li><b>7:30 – 9:30:</b> enter Cau Dat Farm, walk the hills, join a tea tour or sit in the café.</li>
<li><b>9:30 – 10:30:</b> late breakfast at a local eatery nearby (there are few restaurants here, so eat at simple places around Tram Hanh), then return to the centre.</li>
</ol>
<h3>A full day</h3>
<ol>
<li><b>Morning:</b> clouds, tea hills and the tea museum as above.</li>
<li><b>Lunch:</b> around Tram Hanh – Xuan Truong.</li>
<li><b>Afternoon:</b> on the way back, stop in the Trai Mat area for a slow walk among greenhouse vegetable gardens; in the evening, back in the centre, stroll the <a href="../cho-dem-da-lat/index.html">Da Lat night market</a>.</li>
</ol>
<p>Cau Dat fits well into a <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">3-day Da Lat itinerary</a> – give it the whole morning of day two or the last day. If you enjoy farm experiences, read about <a href="../trai-nghiem-hai-ca-phe-da-lat/index.html">coffee picking in Da Lat</a>.</p>

<h2 id="t9">Estimated costs per person</h2>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Notes</th></tr></thead><tbody>
<tr><td>Transport</td><td>Daily self-drive scooter rental plus fuel for the round trip of about 50 km; or share a taxi or private car in a group</td></tr>
<tr><td>Entrance</td><td>Free; parking about 5,000 VND</td></tr>
<tr><td>Tea tour</td><td>About 90,000 VND (optional)</td></tr>
<tr><td>Coffee, tea</td><td>According to the menu of the cafés in the estate</td></tr>
<tr><td>Breakfast, lunch</td><td>Inexpensive local eateries; bring water and snacks, as few places are open early in the morning</td></tr>
<tr><td>Tea gifts</td><td>Depends on the type of tea and pack size</td></tr>
</tbody></table></div>

<h2 id="t10">Tips for visiting Cau Dat</h2>
<ul>
<li><b>Check the weather first:</b> heavy rain means slippery roads and clouds that hide everything.</li>
<li><b>Go on a weekday:</b> weekends, Christmas and <a href="{VI % 'da-lat-tet-2027'}">Tet 2027</a> (in Vietnamese) are very busy; arrive early for parking and good photo spots.</li>
<li><b>Shoes with grip:</b> the paths between tea rows are earth and very slippery with morning dew.</li>
<li><b>Don't pull leaves, break branches or step on tea bushes:</b> this is working land of local families and companies.</li>
<li><b>Respect private areas:</b> only enter hills open to visitors; ask before photographing tea pickers.</li>
<li><b>Ride carefully:</b> mountain roads are foggy early in the morning, with trucks carrying farm produce.</li>
<li><b>Combine with flower season:</b> late in the year to early in the new year is <a href="../mai-anh-dao-da-lat/index.html">Da Lat cherry blossom</a> season and the <a href="../festival-hoa-da-lat-2026/index.html">Flower Festival</a>; Cau Dat in the morning, flowers in town in the afternoon.</li>
</ul>
<p>Another tea area in Lam Dong: <a href="{VI % 'doi-che-tam-chau-bao-loc'}">Tam Chau tea hills in Bao Loc</a> (in Vietnamese).</p>
'''

en_faq = [
    ('How far is Cau Dat tea hill from central Da Lat?', 'About 23–25 km to the southeast, roughly 40–50 minutes by scooter or car via Trai Mat – Xuan Truong.'),
    ('Is there an entrance fee for Cau Dat tea hill?', 'According to recently updated travel sites, Cau Dat Farm is free to enter; you only pay for parking (about 5,000 VND) and tea or farm tours if you join one (about 90,000 VND per person for reference). Prices may change, so ask at the counter.'),
    ('What are Cau Dat Farm\'s opening hours?', 'Travel sites list about 7:30 – 17:00 daily. If you want clouds at sunrise, ask your accommodation in advance or choose viewpoints along the nearby tea hills.'),
    ('What time is best for cloud hunting at Cau Dat?', 'About 5:00 – 6:30 am, on days after a night of light rain with still air. The best cloud season is usually the end of the rainy season, about September to December.'),
    ('How old is the Cau Dat tea estate?', 'The French chose the area for tea in the early 20th century and founded the Cau Dat tea estate in 1927. The old factory has been a tea museum open to visitors since early 2021.'),
    ('How is the Long Dinh Tea Museum different from the Cau Dat Farm museum?', 'They are two different places. The Cau Dat Farm museum is in the old 1927 tea factory among wide tea hills. The Long Dinh Tea Museum, built by Long Dinh Company beside National Highway 20 (Phat Chi area, Xuan Truong – Da Lat ward), focuses on tea history and tea tasting; reference tickets are about 100,000 – 150,000 VND, open about 8:00 – 16:30.'),
    ('What should I buy at Cau Dat as a gift?', 'Cau Dat oolong, green and black tea are the most sensible gifts; you can also buy local vegetables and Cau Dat coffee. Buy at the farm shop or from producers with clear labels.'),
    ('Is Cau Dat worth visiting at Tet?', 'Yes. The dry season brings clear skies, sunshine and little rain, good for photographing the tea hills. Tet is crowded, so go early on a weekday morning and bring warm clothes – the area is colder than the centre.'),
]
en_toc = [('t1', 'Where is Cau Dat tea hill?'), ('t2', 'Almost 100 years of Cau Dat tea'), ('t3', 'Getting there'),
          ('t4', 'Tickets, tea tours, opening hours'), ('t5', 'Things to do'), ('t6', 'Long Dinh Tea Museum'),
          ('t7', 'Cloud hunting: when?'), ('t8', 'Suggested itineraries'), ('t9', 'Estimated costs'), ('t10', 'Tips')]
en_more = [('san-may-da-lat', 'Cloud hunting in Da Lat'), ('da-lat-co-gi-choi', 'Things to do in Da Lat'),
           ('nui-langbiang-da-lat', 'Langbiang mountain, Da Lat'), ('lich-trinh-da-lat-3-ngay-2-dem', '3-day Da Lat itinerary'),
           ('trai-nghiem-hai-ca-phe-da-lat', 'Coffee picking in Da Lat'), ('thue-xe-may-da-lat', 'Scooter rental in Da Lat'),
           ('tour-da-lat-1-ngay', 'Da Lat day tours'), ('mai-anh-dao-da-lat', 'Da Lat cherry blossoms')]
en_src = list(zip(SRC, [
    'VinWonders – Cau Dat tea hill, Da Lat (Vietnamese)',
    'Mia.vn – Exploring Cau Dat Farm (Vietnamese)',
    'Nhan Dan – The first tea museum in Vietnam (Vietnamese)',
    'VnExpress – Why Cau Dat tea is still fragrant after a hundred years (Vietnamese)',
    'GHTK – Da Lat after the 2025 merger (Vietnamese)',
    'Lam Dong newspaper – A unique space of tea culture and cuisine (Long Dinh Tea Museum, Vietnamese)',
    'Local Vietnam – Long Dinh Tea Museum (tickets, opening hours)',
    'Klook – Long Dinh Tea Museum ticket (checked 12/12/2026)']))

make('en', SLUG, DATE,
     'Cau Dat tea hill, Da Lat: getting there, tea tours, clouds | LaDo',
     'Cau Dat tea hill, Da Lat: getting there, tea tours, cloud hunting and tips 2026',
     'Cau Dat tea hill is about 23–25 km from central Da Lat at about 1,650 m, with a tea factory dating from 1927. Getting there, tickets, tea tours, cloud times, itineraries and tips.',
     'Green rows of tea running along the hillsides, a white sea of clouds at sunrise and a tea factory almost a hundred years old – <b>Cau Dat</b> is a place many Da Lat visitors want to see at least once. This guide covers getting there, reference tickets and tea tours, cloud-hunting times, half-day and full-day plans, costs and tips.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'Tea hills at 1,650 m with a 1927 tea factory: getting there, free entry, tea tours, Long Dinh museum, cloud times.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">껌닷(Cầu Đất) 차밭은 어디에 있나요?</h2>
<p>껌닷은 달랏 남동쪽의 고원 지대로, 옛 시내 중심에서 약 <b>23–25km</b> 떨어져 있습니다. 가장 많이 알려진 차밭은 쯔엉토 마을의 <b>껌닷 팜(Cầu Đất Farm)</b>으로, 현재는 <b>쑤언쯔엉–달랏 동(phường Xuân Trường – Đà Lạt)</b>에 속합니다(이전 짬하인 사; 새 동은 2025년 11동과 쑤언토·쑤언쯔엉·짬하인 사를 합쳐 만들어졌습니다). 차밭은 해발 약 <b>1,650m</b>로 달랏 시내보다 높아 일 년 내내 서늘하고, 이른 아침에는 안개와 구름이 자주 낍니다.</p>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>위치</td><td>쯔엉토 마을, 쑤언쯔엉–달랏 동, 람동성 (지도에서 “Cau Dat Farm” 검색)</td></tr>
<tr><td>거리</td><td>달랏 시내에서 약 23–25km, 차로 약 40–50분</td></tr>
<tr><td>해발</td><td>약 1,650m</td></tr>
<tr><td>입장료</td><td>최근 여행 사이트 기준 무료. 차 투어와 주차는 별도</td></tr>
<tr><td>좋은 시기</td><td>우기 끝부터 건기까지 (약 9월 – 3월), 운해는 이른 아침</td></tr>
</tbody></table></div>
<p><a href="{MAP}" rel="noopener">📍 Google 지도 길찾기</a></p>

<h2 id="t2">100년 가까운 껌닷 차의 역사</h2>
<p>20세기 초 프랑스인들은 럼비엔 고원을 조사하다가 껌닷이 붉은 흙, 서늘한 기후, 차 재배에 알맞은 고도를 갖췄다는 것을 알게 되었습니다. 시험 재배를 거쳐 <b>1927년</b> <b>껌닷 차 농장</b>을 세우고 람동성 최초의 차 공장을 지어 유럽 수출용 홍차를 만들었습니다. 년전(Nhân Dân) 신문은 이곳을 동남아시아 최초의 차 공장이라고 소개합니다.</p>
<p>여러 주인을 거친 옛 공장은 용도가 바뀌어 <b>2021년 초</b>부터 <b>차 박물관</b>이 되었습니다. 베트남 최초의 차 박물관으로 소개되며, 시대별 기계·도구와 차 만드는 이야기를 전시합니다. 오늘날 이 지역은 주로 <b>우롱차, 녹차, 홍차</b>를 생산합니다. 찻잎은 아침에 따서 당일 가공해 고산 차 특유의 은은한 향과 단 뒷맛을 지킵니다.</p>

<h2 id="t3">달랏 시내에서 가는 방법</h2>
<p>시내(달랏 시장, 쑤언흐엉 호수)에서 <b>짜이맛(Trại Mát)</b> 방향으로 간 뒤 쑤언토 – 쑤언쯔엉 – 껌닷 방향 도로를 따라갑니다. 포장도로에 완만한 오르막이 있고, 길 양옆에 소나무 숲, 채소밭, 비닐하우스가 이어집니다. 지도 앱에 “Cau Dat Farm”을 목적지로 넣는 것이 가장 쉽습니다.</p>
<ul>
<li><b>오토바이 직접 운전:</b> 가장 자유롭습니다. 특히 새벽 4–5시에 운해를 보러 갈 때 좋습니다. 새벽길은 한적하고 어두우며 안개가 짙으니 천천히, 전조등을 켜고, 따뜻한 옷과 장갑을 착용하세요. <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 대여</a> 참고.</li>
<li><b>택시, 차량 호출 앱, 전용 차량:</b> 가족이나 일행이 많을 때 좋습니다. 껌닷에서는 오후에 돌아오는 차를 잡기 어려우니 기사에게 기다리거나 다시 데리러 와 달라고 하세요. <a href="../thue-xe-o-to-da-lat/index.html">달랏 차량 대여</a> 참고.</li>
<li><b>당일 조인 투어:</b> 많은 달랏 투어가 껌닷을 폭포, 사원, 채소 농장 등과 묶어 갑니다. 직접 운전하기 싫다면 편리합니다. <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a> 참고.</li>
</ul>

<h2 id="t4">입장료, 차 투어, 운영 시간</h2>
<p>아래 금액은 LaDo가 최근 업데이트된 여행 사이트에서 모은 <b>참고 가격</b>입니다. 계절과 연휴에 따라 바뀔 수 있으니 매표소에서 다시 확인하세요.</p>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>참고 가격</th></tr></thead><tbody>
<tr><td>껌닷 팜 입장</td><td>무료</td></tr>
<tr><td>오토바이 주차</td><td>대당 약 5,000동</td></tr>
<tr><td>차 투어 (찻잎 따기·가공 체험, 공장 – 박물관 관람)</td><td>성인 약 90,000동, 키 1.2m 미만 어린이는 보통 무료</td></tr>
<tr><td>그린 농장 투어</td><td>패키지에 따라 1인 약 90,000 – 130,000동</td></tr>
<tr><td>운영 시간</td><td>매일 약 7:30 – 17:00</td></tr>
</tbody></table></div>
<p class="tip">농장 안 카페는 음료값을 따로 받습니다. 차밭을 보고 사진만 찍고 싶다면 카페에 앉아 경치를 즐기는 것으로 충분하고, 차 만드는 과정이 궁금하다면 차 투어가 더 값어치 있습니다.</p>

<h2 id="t5">껌닷에서 할 것</h2>
<ul>
<li><b>차밭 산책:</b> 언덕을 따라 층층이 이어진 차나무 사이를 걸어 보세요. 밝은 색 옷이 초록 배경에서 사진이 잘 나옵니다.</li>
<li><b>차 박물관과 옛 차 공장:</b> 기계와 도구, 100년 가까운 차 만들기 이야기를 볼 수 있습니다. 자세한 설명을 들으려면 차 투어와 함께 가는 것이 좋습니다.</li>
<li><b>운해 전망 나무다리:</b> 언덕 꼭대기의 나무 산책로로, 차밭과 계곡이 내려다보이는 운해·일출 명소입니다.</li>
<li><b>360도 전망 카페와 옛 기차 객차:</b> 차나 커피를 마시며 언덕을 감상하고, 발코니와 옥상에서 사진을 찍을 수 있습니다.</li>
<li><b>풍력 발전기:</b> 근처 언덕의 큰 풍력 발전기는 커플들이 즐겨 찾는 사진 배경입니다.</li>
<li><b>감나무 정원:</b> 차밭 안에 감나무 정원이 있으며 감은 약 9 – 12월에 익습니다.</li>
<li><b>차 시음과 구매:</b> 재배지에서 바로 우롱차, 녹차, 홍차를 맛보고 선물용으로 사 보세요. <a href="../dac-san-da-lat-lam-qua/index.html">달랏 특산품 선물</a> 참고.</li>
</ul>

<h2 id="t6">롱딘 차 박물관과 롱딘 차밭</h2>
<p>껌닷에는 사람들이 자주 헷갈리는 <b>두 개</b>의 차 박물관이 있습니다. 하나는 <b>껌닷 팜</b> 안의 박물관(위에서 소개한 1927년 옛 차 공장)이고, 다른 하나는 껌닷 지역의 오래된 우롱차 생산업체인 롱딘 회사가 지은 <b>롱딘 차 박물관(Bảo tàng Trà Long Đỉnh)</b>입니다. 롱딘 박물관은 국도 20호선 옆 팟찌(Phát Chi) 지역, 현재 <b>쑤언쯔엉–달랏 동</b>(이전 짬하인 사)에 있으며, 시내에서 약 20km, 소나무 숲과 차밭 바로 옆입니다.</p>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>롱딘 차 박물관</th></tr></thead><tbody>
<tr><td>위치</td><td>국도 20호선, 팟찌 지역, 쑤언쯔엉–달랏 동 (지도에서 “Bảo tàng Trà Long Đỉnh” 검색)</td></tr>
<tr><td>운영 시간</td><td>매일 약 8:00 – 16:30, 입장은 약 16:00 전까지 (티켓 판매 사이트 기준, 2026년 12월 12일 확인)</td></tr>
<tr><td>참고 요금</td><td>기본 패키지(관람 + 차 시음) 1인 약 100,000동, 해설·차 달걀·음료 포함 전체 패키지 약 150,000동. 요금은 바뀔 수 있으니 매표소에서 확인하세요</td></tr>
<tr><td>소요 시간</td><td>약 1 – 2시간</td></tr>
</tbody></table></div>
<p><b>볼거리:</b></p>
<ul>
<li><b>차 역사 전시실:</b> 세계와 베트남 차에 관한 유물, 그림, 옛 지도 수백 점. 정문에는 신농(Thần Nông) 상이 있습니다. 람동 신문에 따르면 박물관 부지는 약 3,500m²입니다.</li>
<li><b>차 농부의 농기구:</b> 찻잎 바구니, 논라(삿갓), 도롱이, 옛 차 가공 기계.</li>
<li><b>프랑스인이 들여온 100년 가까운 차나무</b>와 부지 안의 작은 차밭.</li>
<li><b>차 시음과 차 요리:</b> 우롱차와 녹차를 맛보고, 식당에서는 차 밥, 차 달걀, 홍차 소고기 국수, 말차 아이스크림 등을 팝니다(식당은 쉬는 날이 있으니 점심을 먹으려면 미리 물어보세요).</li>
</ul>
<p><b>어디를 고를까요?</b> <b>넓은 차밭, 운해, 카페</b>를 원한다면 껌닷 팜, 해설을 들으며 여러 차를 맛보고 <b>차에 대해 깊이 알고</b> 싶다면 롱딘으로 가세요. 두 곳은 같은 껌닷 지역에 있어 차로 10–15분 거리이므로 오전 한나절에 묶을 수 있습니다. 먼저 운해와 차밭을 보고, 박물관이 문을 연 9:00 – 10:00쯤 롱딘으로 이동하세요.</p>
<p>박물관 주변과 껌닷 도로변의 차밭은 대부분 기업과 주민의 생산지입니다. 방문객에게 개방된 길과 구역에서만 사진을 찍고, 차 이랑에 함부로 들어가거나 새순을 따지 마세요.</p>

<h2 id="t7">차밭 운해: 몇 시, 어느 계절?</h2>
<p>껌닷은 <a href="../san-may-da-lat/index.html">달랏 운해</a> 명소 중 가장 유명한 곳 가운데 하나입니다. 운해를 보려면 <b>새벽 5:00 – 6:30</b>쯤 도착해야 하므로 시내에서 4:00 – 4:30쯤 출발해야 합니다. 밤새 가벼운 비가 내린 뒤 바람이 잔잔하고 습도가 높은 날 운해가 가장 아름답습니다.</p>
<ul>
<li><b>운해 시즌:</b> 우기 끝 무렵인 약 9월부터 12월까지 두꺼운 운해를 만나기 가장 쉽습니다. 건기(12월 – 3월)에는 하늘이 맑고 햇살이 좋아 운해보다는 차밭 사진에 더 알맞습니다.</li>
<li><b>매일 운해가 있는 것은 아닙니다:</b> 일기 예보를 확인하고 숙소 주인이나 전날 운해를 본 사람들에게 물어보세요. 2–3일 아침을 머물면 기회가 늘어납니다.</li>
<li><b>운영 시간:</b> 껌닷 팜은 보통 7:30에 문을 열므로, 일출 운해를 보려면 숙소나 현지인에게 알맞은 전망 지점을 미리 물어보세요.</li>
</ul>
<p class="tip">새벽 껌닷은 달랏 시내보다 몇 도 더 춥고 바람이 셉니다. 두꺼운 외투, 목도리, 털모자, 장갑을 챙기세요.</p>

<h2 id="t8">추천 일정</h2>
<h3>반나절 (이른 아침, 운해 포함)</h3>
<ol>
<li><b>4:00 – 4:30:</b> 시내 출발, 껌닷으로 이동.</li>
<li><b>5:00 – 7:00:</b> 차밭 위 운해와 일출 감상.</li>
<li><b>7:30 – 9:30:</b> 껌닷 팜 입장, 차밭 산책, 차 투어 또는 카페에서 경치 감상.</li>
<li><b>9:30 – 10:30:</b> 근처 현지 식당에서 늦은 아침(이 지역은 식당이 적어 짬하인 주변 소박한 식당 추천) 후 시내로 복귀.</li>
</ol>
<h3>하루 일정</h3>
<ol>
<li><b>오전:</b> 위와 같이 운해, 차밭, 차 박물관.</li>
<li><b>점심:</b> 짬하인 – 쑤언쯔엉 주변에서 식사.</li>
<li><b>오후:</b> 돌아오는 길에 짜이맛 지역에 들러 천천히 걸으며 비닐하우스 채소밭 구경, 저녁에는 시내로 돌아와 달랏 야시장 산책.</li>
</ol>
<p>껌닷은 <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">달랏 2박 3일 일정</a>에 넣기 좋습니다. 둘째 날이나 마지막 날 오전을 통째로 비워 두세요.</p>

<h2 id="t9">1인 예상 비용</h2>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>참고</th></tr></thead><tbody>
<tr><td>교통</td><td>오토바이 하루 대여 + 왕복 약 50km 기름값, 또는 일행과 택시·전용 차량 비용 분담</td></tr>
<tr><td>입장료</td><td>무료, 주차 약 5,000동</td></tr>
<tr><td>차 투어</td><td>약 90,000동 (선택)</td></tr>
<tr><td>커피, 차</td><td>농장 안 카페 메뉴 기준</td></tr>
<tr><td>아침, 점심</td><td>저렴한 현지 식당. 이른 아침에는 문 연 곳이 적으니 물과 간식을 챙기세요</td></tr>
<tr><td>차 선물</td><td>차 종류와 포장 무게에 따라 다름</td></tr>
</tbody></table></div>

<h2 id="t10">껌닷 여행 팁</h2>
<ul>
<li><b>날씨를 먼저 확인:</b> 비가 많이 오면 길이 미끄럽고 구름이 모든 것을 가립니다.</li>
<li><b>평일에 가기:</b> 주말, 크리스마스, 2027년 뗏(설)에는 매우 붐빕니다. 주차 자리와 좋은 사진 지점을 위해 일찍 가세요.</li>
<li><b>미끄럼 방지 신발:</b> 차 이랑 사이 길은 흙길이라 아침 이슬에 매우 미끄럽습니다.</li>
<li><b>잎을 뜯거나 가지를 꺾거나 차나무를 밟지 마세요:</b> 주민과 기업의 생산지입니다.</li>
<li><b>사유지 존중:</b> 방문객에게 개방된 언덕에만 들어가고, 찻잎 따는 사람을 찍고 싶다면 먼저 물어보세요.</li>
<li><b>안전 운전:</b> 이른 아침 고갯길은 안개가 끼고 농산물 트럭이 오갑니다.</li>
<li><b>꽃 시즌과 함께:</b> 연말부터 연초까지는 <a href="../mai-anh-dao-da-lat/index.html">달랏 벚꽃</a> 철이자 <a href="../festival-hoa-da-lat-2026/index.html">꽃 축제</a> 기간입니다. 오전에는 껌닷, 오후에는 시내에서 꽃 구경을 하세요.</li>
</ul>
'''

ko_faq = [
    ('껌닷 차밭은 달랏 시내에서 얼마나 떨어져 있나요?', '남동쪽으로 약 23–25km이며, 짜이맛 – 쑤언쯔엉 방향으로 오토바이나 자동차로 약 40–50분 걸립니다.'),
    ('껌닷 차밭은 입장료가 있나요?', '최근 업데이트된 여행 사이트에 따르면 껌닷 팜은 입장료가 무료이며, 주차비(약 5,000동)와 참여하는 경우 차 투어·농장 투어 비용(참고 1인 약 90,000동)만 냅니다. 요금은 바뀔 수 있으니 매표소에서 확인하세요.'),
    ('껌닷 팜은 몇 시에 문을 여나요?', '여행 사이트에는 매일 약 7:30 – 17:00로 나와 있습니다. 일출 운해를 보고 싶다면 숙소에 미리 물어보거나 근처 차밭의 전망 지점을 고르세요.'),
    ('껌닷에서 운해를 보기 가장 좋은 시간은 언제인가요?', '새벽 약 5:00 – 6:30, 밤새 가벼운 비가 내린 뒤 바람이 잔잔한 날입니다. 운해 시즌은 보통 우기 끝 무렵인 약 9월부터 12월까지입니다.'),
    ('껌닷 차밭은 언제부터 있었나요?', '프랑스인들이 20세기 초 이 지역을 차 재배지로 골랐고 1927년 껌닷 차 농장을 세웠습니다. 옛 차 공장은 2021년 초부터 차 박물관으로 방문객을 맞고 있습니다.'),
    ('롱딘 차 박물관과 껌닷 팜 박물관은 어떻게 다른가요?', '서로 다른 곳입니다. 껌닷 팜 박물관은 넓은 차밭 가운데 1927년 옛 차 공장 안에 있습니다. 롱딘 차 박물관은 롱딘 회사가 국도 20호선 옆(팟찌 지역, 쑤언쯔엉–달랏 동)에 지었으며 차 역사 전시와 시음 중심입니다. 참고 요금은 약 100,000 – 150,000동, 운영 시간은 약 8:00 – 16:30입니다.'),
    ('껌닷에서 선물로 무엇을 사면 좋나요?', '껌닷 우롱차, 녹차, 홍차가 가장 무난한 선물입니다. 그 밖에 껌닷 지역 채소와 커피도 살 수 있습니다. 농장 매장이나 라벨이 분명한 곳에서 사세요.'),
    ('뗏(설) 연휴에 껌닷에 가도 될까요?', '네. 건기에는 하늘이 맑고 햇살이 좋으며 비가 적어 차밭 사진 찍기 좋습니다. 뗏에는 붐비니 평일 이른 아침에 가고, 시내보다 추우니 따뜻한 옷을 챙기세요.'),
]
ko_toc = [('t1', '껌닷 차밭은 어디에?'), ('t2', '100년 가까운 차의 역사'), ('t3', '가는 방법'), ('t4', '입장료, 차 투어, 운영 시간'),
          ('t5', '껌닷에서 할 것'), ('t6', '롱딘 차 박물관'), ('t7', '운해: 몇 시, 어느 계절?'), ('t8', '추천 일정'),
          ('t9', '1인 예상 비용'), ('t10', '여행 팁')]
ko_more = [('san-may-da-lat', '달랏 운해 보기'), ('da-lat-co-gi-choi', '달랏에서 할 것'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'),
           ('thue-xe-may-da-lat', '달랏 오토바이 대여'), ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('dac-san-da-lat-lam-qua', '달랏 특산품 선물'),
           ('mai-anh-dao-da-lat', '달랏 벚꽃')]
ko_src = list(zip(SRC, [
    'VinWonders – 달랏 껌닷 차밭 (베트남어)',
    'Mia.vn – 껌닷 팜 탐방 (베트남어)',
    'Nhân Dân – 베트남 최초의 차 박물관 (베트남어)',
    'VnExpress – 껌닷 차가 100년이 지나도 향기로운 이유 (베트남어)',
    'GHTK – 2025년 통합 이후의 달랏 (베트남어)',
    '람동 신문 – 차 문화·음식 공간 (롱딘 차 박물관, 베트남어)',
    'Local Vietnam – 롱딘 차 박물관 (요금, 운영 시간, 영어)',
    'Klook – 롱딘 차 박물관 입장권 (2026년 12월 12일 확인)']))

make('ko', SLUG, DATE,
     '달랏 껌닷 차밭: 가는 방법, 차 투어, 운해 | LaDo',
     '달랏 껌닷(Cầu Đất) 차밭: 가는 방법, 차 투어, 운해와 여행 팁 2026',
     '달랏 시내에서 약 23–25km, 해발 약 1,650m의 껌닷 차밭과 1927년 차 공장. 가는 방법, 입장료, 차 투어, 운해 시간, 일정과 팁.',
     '언덕을 따라 길게 이어진 초록 차밭, 해 뜰 무렵의 하얀 운해, 100년 가까운 차 공장 – <b>껌닷(Cầu Đất)</b>은 달랏을 찾는 많은 사람이 한 번은 들르고 싶어 하는 곳입니다. 이 글은 가는 방법, 참고 입장료와 차 투어, 운해 시간, 반나절·하루 일정, 비용과 팁을 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('자연', '해발 1,650m 차밭과 1927년 차 공장: 가는 방법, 무료 입장, 차 투어, 롱딘 박물관, 운해 시간.'))
