"""Bản tiếng Anh + tiếng Hàn của /blog/thac-pongour/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'thac-pongour'
DATE = '2026-12-22'
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Th%C3%A1c+Pongour+L%C3%A2m+%C4%90%E1%BB%93ng'
SRC = [
    'https://baolamdong.vn/pongour-khuc-tu-tinh-cua-nam-thien-de-nhat-thac-giua-dai-ngan-tay-nguyen-428324.html',
    'https://thuonghieucongluan.com.vn/lam-dong-hon-2-800-du-khach-tray-hoi-thac-pongour-ngay-ram-thang-gieng-a307461.html',
    'https://vinpearl.com/vi/thac-pongour-da-lat',
    'https://vinwonders.com/vi/wonderpedia/news/thac-pongour-da-lat/',
    'https://mia.vn/cam-nang-du-lich/thac-pongour-da-lat-voi-ve-dep-mo-mang-xung-danh-nam-thien-de-nhat-thac-1360',
    'https://baophapluat.vn/truyen-thuyet-pongour-va-ve-dep-hung-vi-o-nam-thien-de-nhat-thac-post337234.html',
]
VI = '../../../blog/%s/index.html'

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Location</td><td>Tan Hoi commune, Lam Dong province (before the 2025 merger: Tan Thanh commune, Duc Trong district; many travel sites say "Tan Nghia hamlet, Ninh Gia commune")</td></tr>
<tr><td>From Da Lat</td><td>About 45–50 km, roughly 1 hour by car or scooter</td></tr>
<tr><td>Entry ticket</td><td>About 20,000 VND for adults, 10,000 VND for children (reference)</td></tr>
<tr><td>Opening hours</td><td>Daily, about 7:00 – 17:00 (sources differ, some say until 18:00)</td></tr>
<tr><td>Time needed</td><td>At least half a day including the drive</td></tr>
<tr><td>Status</td><td>National scenic site, recognised in 2000</td></tr>
<tr><td>Festival</td><td>Every year on the full moon of the first lunar month</td></tr>
</tbody></table></div>
<p class="mapbtn"><a href="{MAPS}" target="_blank" rel="noopener">📍 Directions on Google Maps</a></p>
<p>Pongour is a natural waterfall with no big park or man-made decorations around it. LaDo Travel rates it <strong>5/5 for nature</strong>. The trade-off is distance: it is further than Datanla and Prenn, so plan at least half a day.</p>

<h2 id="t2">What makes Pongour Falls special?</h2><ul>
<li><strong>Seven wide rock tiers:</strong> the falls are not tall and narrow but spread sideways; the water splits into many white ribbons pouring over layered rock steps – hence the name "seven-tier waterfall".</li>
<li><strong>Pool and rock flats at the bottom:</strong> in the dry season the water is gentle and wide rock slabs are exposed, good for resting and for photos of the whole falls.</li>
<li><strong>Surrounding forest:</strong> the path down to the falls runs through woodland, cooler and quieter than the waterfalls near the city.</li>
<li><strong>Picnic space:</strong> there is open ground beside the falls for picnics; many groups camp or barbecue (ask the management where this is allowed).</li>
</ul>
<p>One travel site notes the falls carry <strong>less water than before because of hydropower</strong> upstream – so don't expect the roaring white water of old photos all year round.</p>

<h2 id="t3">Getting there from Da Lat</h2>
<p>From central Da Lat, take the Lien Khuong – Prenn expressway or Prenn Pass down to Lien Khuong, then follow <strong>Highway 20</strong> towards Bao Loc – Ho Chi Minh City. At about <strong>Km 260</strong>, turn right onto a small paved road and continue about 6–7 km to the gate. Coming up from Ho Chi Minh City, turn left at the same junction. On your first trip, search "Thác Pongour" on Google Maps.</p>
<ul>
<li><strong>Scooter:</strong> the most convenient if you are used to long rides; Highway 20 has many trucks and the road to the falls has bends. See <a href="../thue-xe-may-da-lat/index.html">motorbike rental in Da Lat</a>.</li>
<li><strong>Car with driver / taxi:</strong> suits families and groups of 3–4; ask for an all-in price (there – wait – back). See <a href="../thue-xe-o-to-da-lat/index.html">car rental in Da Lat</a>.</li>
<li><strong>Shared tour:</strong> many day "waterfall" tours combine Pongour with Datanla, Linh An Pagoda and more. See <a href="../tour-da-lat-1-ngay/index.html">Da Lat day tours</a>.</li>
</ul>
<p>The falls are fairly close to Lien Khuong Airport, so you can stop on the way to the airport or on the way up to Da Lat from Bao Loc.</p>

<h2 id="t4">Tickets, hours and services</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Reference price</th></tr></thead><tbody>
<tr><td>Adult ticket</td><td>About 20,000 VND</td></tr>
<tr><td>Child ticket</td><td>About 10,000 VND</td></tr>
<tr><td>Scooter parking</td><td>About 5,000 – 10,000 VND</td></tr>
<tr><td>Shuttle from the car park down to the falls</td><td>About 15,000 VND per person per trip (per Vinpearl, Dec 2025)</td></tr>
<tr><td>Opening hours</td><td>About 7:00 – 17:00 daily</td></tr>
</tbody></table></div>
<p>These prices are compiled from travel sites 2023–2025; we have not seen an official 2026 price list, so check at the ticket counter. From the car park it is about a 15-minute walk down to the falls: there is a main path with a gentle slope and a shortcut with many steps (shorter, but tiring on the way back up). Food stalls on site serve mountain-style dishes such as bamboo-tube rice and grilled chicken.</p>

<h2 id="t5">Best season</h2><ul>
<li><strong>Rainy season (about May – October, most water July – September):</strong> the falls pour white, strong and dramatic. Paths are slippery and rocks wet – go in the morning and avoid rainy afternoons.</li>
<li><strong>Dry season (about November – April):</strong> gentle water flowing over the rock tiers like silk ribbons; easier to walk and photograph – good for families with small children.</li>
<li><strong>December:</strong> the start of the dry season, with clear skies; a fine time to go, but don't expect a torrent.</li>
</ul>

<h2 id="t6">Pongour Falls Festival</h2>
<p>The Pongour Falls Festival is held every year on the <strong>full moon of the first lunar month</strong> (in 2027 this falls in late February), with gongs, K'Ho dances and folk games such as bamboo dancing and "nem con" ball throwing. According to Lam Dong newspaper and Thuong hieu &amp; Cong luan, the March 2026 festival drew more than 2,800 visitors even though it fell mid-week. It gets very crowded on festival day, so arrive early. Read more about <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">Central Highlands gong culture in Lam Dong</a>.</p>

<h2 id="t7">Legend and name</h2>
<p>A K'Ho tale tells of the female chief <strong>Kanai</strong>, who tamed four rhinoceroses to help protect her village. When she died, her hair became the waterfall and the rhino horns became the rock tiers. "Pongour" is usually explained as "four rhino horns" in the K'Ho language. The French once called it one of the most beautiful waterfalls in Indochina; many articles link the title "Nam thien de nhat thac" (the finest waterfall of the South) to Emperor Bao Dai. In 2000 the falls were recognised as a national scenic site.</p>

<h2 id="t8">Fitting it into your trip</h2><ul>
<li><strong>A waterfall day:</strong> Datanla in the morning → Prenn (optional) → lunch on the way → Pongour in the afternoon → back to Da Lat before dark. Details in <a href="../thac-da-lat/index.html">Da Lat waterfalls</a>.</li>
<li><strong>Heading south:</strong> Pongour → Dambri Falls (Bao Loc) – see <a href="{VI % 'thac-dambri-bao-loc'}">Dambri Falls</a> and <a href="{VI % 'thac-bobla-di-linh'}">Bobla Falls</a> (Vietnamese) if you follow Highway 20.</li>
<li><strong>Flying out:</strong> check out early, visit Pongour, then head to Lien Khuong Airport.</li>
</ul>

<h2 id="t9">Safety tips</h2><ul>
<li>Wear shoes with good grip; the rocks around the falls are mossy and very slippery, especially in the rainy season.</li>
<li>Don't swim, and don't climb onto the edges of the rock tiers off the path; in the rainy season the water can rise quickly.</li>
<li>Watch the weather: if it rains hard upstream, move away from the riverbed.</li>
<li>Ride carefully on Highway 20 (many trucks); the road into the falls has sharp bends.</li>
<li>Take your rubbish with you or use the bins, and don't carve names into the rocks.</li>
</ul>

<h2 id="t10">Nearby</h2><ul>
<li><strong>Prenn Falls</strong> – at the foot of Prenn Pass on the way back to Da Lat, about 10–12 km from the centre. See <a href="../thac-prenn-da-lat/index.html">Prenn Falls</a>.</li>
<li><strong>Datanla Falls</strong> – on the same Prenn Pass, closer to the city; alpine coaster and zipline. See <a href="../thac-datanla-da-lat/index.html">Datanla Falls</a>.</li>
<li><strong>Lien Khuong Airport</strong> – fairly close to the falls, an easy stop on arrival or departure day. See <a href="../san-bay-lien-khuong-ve-da-lat/index.html">Lien Khuong Airport to Da Lat</a>.</li>
<li><strong>Dambri and Bobla Falls</strong> – further south along Highway 20 towards Di Linh and Bao Loc. See <a href="{VI % 'thac-bobla-di-linh'}">Bobla Falls</a> (Vietnamese).</li>
</ul>
'''

en_faq = [
    ('Where is Pongour Falls, and which commune is it in?', 'Pongour Falls is in Tan Hoi commune, Lam Dong province (before July 2025: Tan Thanh commune, Duc Trong district; many travel sites say Ninh Gia commune). It is about 45–50 km from central Da Lat.'),
    ('How much is the Pongour Falls ticket?', 'About 20,000 VND for adults and 10,000 VND for children; scooter parking about 5,000–10,000 VND; the shuttle down to the falls about 15,000 VND per trip. These are reference prices from travel sites – check at the counter.'),
    ('How long does it take to get from Da Lat to Pongour Falls?', 'About 1 hour. Go down to Lien Khuong, follow Highway 20 towards Bao Loc, turn right at about Km 260, then continue about 6–7 km.'),
    ('When is the best time to visit Pongour Falls?', 'In the rainy season (July–September) the falls have the most water and look most dramatic; in the dry season (November–April) the water is gentle and the rock tiers are easier to walk and photograph.'),
    ('When is the Pongour Falls Festival?', "Every year on the full moon of the first lunar month, with gongs, dances and folk games of the K'Ho people."),
    ('Can you swim at Pongour Falls?', 'It is not recommended. The rocks are slippery and the water can rise quickly in the rainy season; stay on the paths and take photos from safe rock flats.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'What makes it special'), ('t3', 'Getting there from Da Lat'), ('t4', 'Tickets, hours, services'),
          ('t5', 'Best season'), ('t6', 'Pongour Falls Festival'), ('t7', 'Legend and name'), ('t8', 'Fitting it into your trip'),
          ('t9', 'Safety tips'), ('t10', 'Nearby')]
en_more = [('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'), ('thac-prenn-da-lat', 'Prenn Falls, Da Lat'),
           ('thac-datanla-da-lat', 'Datanla Falls, Da Lat'), ('tour-da-lat-1-ngay', 'Da Lat day tours'),
           ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'), ('cong-chieng-tay-nguyen-lam-dong', 'Central Highlands gongs in Lam Dong')]
en_src = list(zip(SRC, [
    'Lam Dong newspaper – Pongour, "the finest waterfall of the South" (Mar 2026, Tan Hoi commune; Vietnamese)',
    'Thuong hieu & Cong luan – Over 2,800 visitors at the Pongour Falls Festival (Mar 2026; Vietnamese)',
    'Vinpearl – Pongour Falls (Dec 2025: tickets, hours, Km 260 route, shuttle; Vietnamese)',
    'VinWonders – Pongour Falls, Da Lat (Jul 2025; Vietnamese)',
    'MIA.vn – Pongour Falls (two paths down, less water due to hydropower; Vietnamese)',
    'Phap Luat Viet Nam – The legend of Pongour (national scenic site in 2000; Vietnamese)']))

make('en', SLUG, DATE,
     'Pongour Falls 2026: tickets, how to get there from Da Lat, best season | LaDo',
     'Pongour Falls – the seven-tier "finest waterfall of the South", about 50 km from Da Lat',
     'Pongour Falls (the seven-tier waterfall) in Tan Hoi commune, Lam Dong, about 45–50 km from Da Lat: tickets about 20,000 VND, route via Highway 20, best season, the full-moon festival, the legend of Kanai and safety tips.',
     '<strong>Pongour Falls</strong> is the widest waterfall around Da Lat: water drops from nearly 40 m over <strong>seven rock tiers</strong> stretching more than 100 m through the forest. It is in Tan Hoi commune (formerly Tan Thanh commune, Duc Trong district), about 45–50 km from central Da Lat, roughly an hour\'s drive. The entry ticket is only about 20,000 VND – one of the cheapest and wildest nature spots in Lam Dong province.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'Seven rock tiers over 100 m wide, about 50 km from Da Lat, ticket about 20,000 VND: route via Highway 20, best season, festival and safety tips.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>위치</td><td>떤호이 사(xã Tân Hội), 람동성 (2025년 통합 전: 득쫑현 떤타인 사; 여러 여행 사이트는 "닌자 사 떤응이아 마을"로 표기)</td></tr>
<tr><td>달랏에서</td><td>약 45–50km, 자동차나 오토바이로 약 1시간</td></tr>
<tr><td>입장권</td><td>성인 약 20,000동, 어린이 약 10,000동 (참고)</td></tr>
<tr><td>운영 시간</td><td>매일 약 7:00 – 17:00 (출처마다 달라 18:00까지라는 곳도 있음)</td></tr>
<tr><td>소요 시간</td><td>이동 포함 최소 반나절</td></tr>
<tr><td>지정</td><td>국가 명승지, 2000년 지정</td></tr>
<tr><td>축제</td><td>매년 음력 1월 보름</td></tr>
</tbody></table></div>
<p class="mapbtn"><a href="{MAPS}" target="_blank" rel="noopener">📍 구글 지도 길찾기</a></p>
<p>퐁구르는 자연 그대로의 폭포로, 주변에 큰 공원이나 인공 조형물이 없습니다. LaDo Travel은 이곳을 <strong>자연 5/5</strong>로 평가합니다. 대신 다딴라·쁘렌보다 멀어서 최소 반나절은 잡아야 합니다.</p>

<h2 id="t2">퐁구르 폭포의 매력</h2><ul>
<li><strong>넓은 7단 바위:</strong> 높이 솟은 폭포가 아니라 옆으로 넓게 펼쳐져, 물줄기가 여러 갈래의 하얀 띠로 나뉘어 층층이 쌓인 바위 계단을 타고 흐릅니다. 그래서 "7단 폭포"라고도 부릅니다.</li>
<li><strong>폭포 아래 웅덩이와 바위 지대:</strong> 건기에는 물살이 순해지고 넓은 바위가 드러나 쉬거나 폭포 전체를 사진에 담기 좋습니다.</li>
<li><strong>주변 숲:</strong> 폭포로 내려가는 길이 숲속으로 나 있어, 도시 근처 폭포보다 훨씬 시원하고 조용합니다.</li>
<li><strong>피크닉 공간:</strong> 폭포 옆에 소풍할 수 있는 빈터가 있고, 캠핑이나 바비큐를 하는 단체도 많습니다 (허용 장소는 관리소에 문의).</li>
</ul>
<p>한 여행 사이트는 상류의 <strong>수력 발전 때문에 예전보다 수량이 줄었다</strong>고 전합니다. 옛날 사진처럼 일 년 내내 물보라가 치는 모습은 기대하지 마세요.</p>

<h2 id="t3">달랏에서 가는 방법</h2>
<p>달랏 시내에서 리엔크엉 – 쁘렌 고속도로나 쁘렌 고개(đèo Prenn)로 리엔크엉까지 내려간 뒤, <strong>20번 국도</strong>를 따라 바오록 – 호찌민 방향으로 갑니다. <strong>약 Km 260</strong> 지점에서 오른쪽 좁은 포장도로로 들어가 약 6–7km 더 가면 입구입니다. 호찌민에서 올라올 때는 같은 갈림길에서 왼쪽으로 꺾습니다. 처음이라면 구글 지도에서 "Thác Pongour"를 검색하세요.</p>
<ul>
<li><strong>오토바이:</strong> 장거리 운전에 익숙하다면 가장 편리합니다. 20번 국도에는 트럭이 많고, 폭포로 들어가는 길에 커브가 있습니다. <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 렌트</a> 참고.</li>
<li><strong>기사 포함 차량 / 택시:</strong> 가족이나 3–4명 일행에 적합합니다. 왕복 – 대기 포함 요금으로 물어보세요. <a href="../thue-xe-o-to-da-lat/index.html">달랏 차량 렌트</a> 참고.</li>
<li><strong>조인 투어:</strong> 많은 당일 "폭포" 투어가 퐁구르를 다딴라, 린안 사원 등과 묶습니다. <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a> 참고.</li>
</ul>
<p>폭포는 리엔크엉 공항에서 꽤 가까워, 공항 가는 길이나 바오록 쪽에서 달랏으로 올라오는 길에 들르기 좋습니다.</p>

<h2 id="t4">입장권, 운영 시간, 편의 시설</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>참고 요금</th></tr></thead><tbody>
<tr><td>성인 입장권</td><td>약 20,000동</td></tr>
<tr><td>어린이 입장권</td><td>약 10,000동</td></tr>
<tr><td>오토바이 주차</td><td>약 5,000 – 10,000동</td></tr>
<tr><td>주차장 – 폭포 셔틀</td><td>1인 1회 약 15,000동 (Vinpearl, 2025년 12월 기준)</td></tr>
<tr><td>운영 시간</td><td>매일 약 7:00 – 17:00</td></tr>
</tbody></table></div>
<p>위 요금은 2023–2025년 여행 사이트를 종합한 것이며, 2026년 공식 요금표는 아직 확인하지 못했으니 매표소에서 다시 확인하세요. 주차장에서 폭포까지는 걸어서 약 15분입니다. 경사가 완만한 큰길과 계단이 많은 지름길이 있습니다 (지름길은 짧지만 올라올 때 힘듭니다). 안에는 대나무통 밥(껌람), 닭구이 같은 산골 음식을 파는 식당이 있습니다.</p>

<h2 id="t5">좋은 시기</h2><ul>
<li><strong>우기 (약 5 – 10월, 수량이 가장 많은 때는 7 – 9월):</strong> 폭포가 하얗게 힘차게 쏟아져 웅장합니다. 길이 미끄럽고 바위가 젖어 있으니 오전에 가고 비 오는 오후는 피하세요.</li>
<li><strong>건기 (약 11 – 4월):</strong> 물이 비단 띠처럼 바위층을 타고 순하게 흘러 다니기 쉽고 사진 찍기 좋습니다. 어린 자녀가 있는 가족에게 알맞습니다.</li>
<li><strong>12월:</strong> 건기의 시작으로 하늘이 맑습니다. 가기 좋지만 거센 물줄기는 기대하지 마세요.</li>
</ul>

<h2 id="t6">퐁구르 폭포 축제</h2>
<p>퐁구르 폭포 축제는 매년 <strong>음력 1월 보름</strong>(2027년에는 2월 말)에 열리며, 징 연주, 커호(K'Ho)족의 춤, 대나무 춤(nhảy sạp)·공 던지기(ném còn) 같은 민속놀이가 펼쳐집니다. 람동 신문과 Thuong hieu &amp; Cong luan에 따르면 2026년 3월 축제에는 평일인데도 2,800명이 넘는 방문객이 찾았습니다. 축제 날은 매우 붐비니 일찍 도착하세요.</p>

<h2 id="t7">전설과 이름</h2>
<p>커호족 이야기에 따르면 여성 족장 <strong>까나이(Kanai)</strong>는 코뿔소 네 마리를 길들여 마을을 함께 지켰습니다. 그녀가 세상을 떠나자 머리카락은 폭포가 되고 코뿔소의 뿔은 바위층이 되었다고 합니다. "퐁구르(Pongour)"는 커호어로 "코뿔소 뿔 네 개"라는 뜻으로 흔히 풀이됩니다. 프랑스인들은 인도차이나에서 가장 아름다운 폭포 중 하나로 불렀고, 많은 글이 "남천제일폭(Nam thiên đệ nhất thác)"이라는 이름을 바오다이 황제와 연결합니다. 2000년에 국가 명승지로 지정되었습니다.</p>

<h2 id="t8">일정에 넣기</h2><ul>
<li><strong>폭포 투어 하루:</strong> 오전 다딴라 → 쁘렌 (선택) → 가는 길에 점심 → 오후 퐁구르 → 어두워지기 전 달랏 복귀. 자세한 내용은 <a href="../thac-da-lat/index.html">달랏 폭포 총정리</a>.</li>
<li><strong>남쪽으로 내려가는 길:</strong> 퐁구르 → 담브리 폭포 (바오록). 20번 국도를 따라간다면 <a href="{VI % 'thac-dambri-bao-loc'}">담브리 폭포</a>, <a href="{VI % 'thac-bobla-di-linh'}">보블라 폭포</a> (베트남어) 참고.</li>
<li><strong>출국하는 날:</strong> 일찍 체크아웃하고 퐁구르에 들른 뒤 리엔크엉 공항으로.</li>
</ul>

<h2 id="t9">안전 수칙</h2><ul>
<li>미끄럼 방지 신발을 신으세요. 폭포 주변 바위는 이끼가 끼어 매우 미끄럽고, 우기에는 더합니다.</li>
<li>수영하지 말고, 길을 벗어나 바위층 가장자리에 올라가지 마세요. 우기에는 물이 빠르게 불어날 수 있습니다.</li>
<li>날씨를 살피세요. 상류에 큰비가 오면 하천 바닥에서 멀리 떨어지세요.</li>
<li>20번 국도(트럭 많음)와 급커브가 있는 진입로에서는 조심해서 운전하세요.</li>
<li>쓰레기는 가져가거나 정해진 곳에 버리고, 바위에 이름을 새기지 마세요.</li>
</ul>

<h2 id="t10">함께 가볼 만한 곳</h2><ul>
<li><strong>쁘렌 폭포</strong> – 달랏으로 돌아오는 길, 쁘렌 고개 아래에 있으며 시내에서 약 10–12km. <a href="../thac-prenn-da-lat/index.html">쁘렌 폭포</a> 참고.</li>
<li><strong>다딴라 폭포</strong> – 같은 쁘렌 고개, 시내에 더 가깝고 알파인 코스터와 짚라인이 있습니다. <a href="../thac-datanla-da-lat/index.html">다딴라 폭포</a> 참고.</li>
<li><strong>리엔크엉 공항</strong> – 폭포에서 꽤 가까워 도착일·출발일에 들르기 쉽습니다. <a href="../san-bay-lien-khuong-ve-da-lat/index.html">리엔크엉 공항에서 달랏 가기</a> 참고.</li>
<li><strong>담브리·보블라 폭포</strong> – 20번 국도를 따라 디린·바오록 방향으로 더 남쪽. <a href="{VI % 'thac-bobla-di-linh'}">보블라 폭포</a> (베트남어) 참고.</li>
</ul>
'''

ko_faq = [
    ('퐁구르 폭포는 어디에 있고, 어느 사(xã)에 속하나요?', '퐁구르 폭포는 람동성 떤호이 사(xã Tân Hội)에 있습니다 (2025년 7월 이전: 득쫑현 떤타인 사, 여러 여행 사이트는 닌자 사로 표기). 달랏 시내에서 약 45–50km 떨어져 있습니다.'),
    ('퐁구르 폭포 입장료는 얼마인가요?', '성인 약 20,000동, 어린이 약 10,000동이고, 오토바이 주차 약 5,000–10,000동, 폭포까지 셔틀 1회 약 15,000동입니다. 여행 사이트 기준 참고 요금이니 매표소에서 확인하세요.'),
    ('달랏에서 퐁구르 폭포까지 얼마나 걸리나요?', '약 1시간입니다. 리엔크엉으로 내려가 20번 국도를 따라 바오록 방향으로 가다가 약 Km 260에서 우회전한 뒤 약 6–7km 더 갑니다.'),
    ('퐁구르 폭포는 언제 가장 아름답나요?', '우기(7–9월)에는 수량이 가장 많아 웅장하고, 건기(11–4월)에는 물이 순해 바위층을 다니며 사진 찍기 쉽습니다.'),
    ('퐁구르 폭포 축제는 언제 열리나요?', '매년 음력 1월 보름에 열리며, 커호족의 징 연주, 춤, 민속놀이가 있습니다.'),
    ('퐁구르 폭포에서 수영할 수 있나요?', '권하지 않습니다. 바위가 미끄럽고 우기에는 물이 빠르게 불어날 수 있습니다. 길을 따라 다니고 안전한 바위 지대에서 사진을 찍으세요.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '폭포의 매력'), ('t3', '달랏에서 가는 방법'), ('t4', '입장권, 운영 시간, 시설'),
          ('t5', '좋은 시기'), ('t6', '퐁구르 폭포 축제'), ('t7', '전설과 이름'), ('t8', '일정에 넣기'),
          ('t9', '안전 수칙'), ('t10', '함께 가볼 만한 곳')]
ko_more = [('thac-da-lat', '달랏 폭포 총정리'), ('thac-prenn-da-lat', '달랏 쁘렌 폭포'), ('thac-datanla-da-lat', '달랏 다딴라 폭포'),
           ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('thue-xe-may-da-lat', '달랏 오토바이 렌트')]
ko_src = list(zip(SRC, [
    '람동 신문 – 퐁구르, "남천제일폭" (2026년 3월, 떤호이 사; 베트남어)',
    'Thuong hieu & Cong luan – 퐁구르 폭포 축제 방문객 2,800명 이상 (2026년 3월; 베트남어)',
    'Vinpearl – 퐁구르 폭포 (2025년 12월: 입장권, 운영 시간, Km 260 경로, 셔틀; 베트남어)',
    'VinWonders – 달랏 퐁구르 폭포 (2025년 7월; 베트남어)',
    'MIA.vn – 퐁구르 폭포 (내려가는 길 두 갈래, 수력 발전으로 수량 감소; 베트남어)',
    '베트남 법률 신문 – 퐁구르 전설 (2000년 국가 명승지; 베트남어)']))

make('ko', SLUG, DATE,
     '퐁구르 폭포 2026: 입장료, 달랏에서 가는 법, 좋은 시기 | LaDo',
     '퐁구르 폭포 – 달랏에서 약 50km, 7단 바위의 "남천제일폭"',
     '람동성 떤호이 사의 퐁구르 폭포(7단 폭포), 달랏에서 약 45–50km: 입장료 약 20,000동, 20번 국도 경로, 좋은 시기, 정월 대보름 축제, 까나이 전설과 안전 수칙.',
     '<strong>퐁구르 폭포(Thác Pongour)</strong>는 달랏 주변에서 가장 넓은 폭포입니다. 40m 가까운 높이에서 숲속 100m 넘게 펼쳐진 <strong>7단 바위</strong>를 타고 물이 쏟아집니다. 떤호이 사(구 득쫑현 떤타인 사)에 있으며 달랏 시내에서 약 45–50km, 차로 약 1시간 거리입니다. 입장료는 약 20,000동으로, 람동성에서 가장 저렴하고 자연 그대로인 명소 중 하나입니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('명소', '폭 100m가 넘는 7단 바위, 달랏에서 약 50km, 입장료 약 20,000동: 20번 국도 경로, 좋은 시기, 축제와 안전 수칙.'))
