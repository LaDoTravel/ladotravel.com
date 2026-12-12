"""Bản tiếng Anh + tiếng Hàn của /blog/vuon-quoc-gia-bidoup-nui-ba/ (dịch từ bài tiếng Việt đã kiểm chứng 11/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'vuon-quoc-gia-bidoup-nui-ba'
DATE = '2026-12-13'
MAP = 'https://www.google.com/maps/search/?api=1&query=V%C6%B0%E1%BB%9Dn+qu%E1%BB%91c+gia+Bidoup+N%C3%BAi+B%C3%A0+L%C3%A2m+%C4%90%E1%BB%93ng'
VI = '../../../blog/%s/index.html'
SRC = [
    'https://bidoupnuiba.gov.vn/dich-vu/bang-gia-dich-vu/',
    'https://bidoupnuiba.gov.vn/dich-vu/tour-tuyen-du-lich-sinh-thai/tuyen-sinh-thai-bidoup-17-km/',
    'https://vtcnews.vn/vuon-quoc-gia-bidoup-nui-ba-la-phoi-xanh-cua-cao-nguyen-lam-dong-ar1009509.html',
    'https://www.vietnamplus.vn/lam-dong-cong-nhan-diem-du-lich-vuon-quoc-gia-bidoup-nui-ba-post922595.vnp',
    'https://vietnamnews.vn/life-style/1157971/discovering-the-mossy-forest-of-hon-giao.html',
    'https://www.tinnhanhchungkhoan.vn/chinh-phuc-dinh-bidoup-noc-nha-lam-dong-post154478.html',
]

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Quick facts</h2>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Type</td><td>National park, primary forest, core zone of the Langbiang World Biosphere Reserve (UNESCO, 2015)</td></tr>
<tr><td>Location</td><td>Langbiang Plateau, north – northeast of Da Lat (Lac Duong commune, Lang Biang ward, Dam Rong 4 commune)</td></tr>
<tr><td>From central Da Lat</td><td>Visitor centre about 36 km; Hon Giao mossy forest about 60 km</td></tr>
<tr><td>Entrance ticket</td><td>40,000 VND adults, 20,000 VND pupils and students (park price list, valid from 1 January 2024)</td></tr>
<tr><td>Guided tours</td><td>From 150,000 VND (half day) to 1,950,000 VND (Bidoup summit, 2 days 1 night)</td></tr>
<tr><td>Highlights</td><td>Bidoup Peak 2,287 m – highest in Lam Dong; Hon Giao mossy forest; Thien Thai waterfall; ancient po mu trees</td></tr>
<tr><td>Good for</td><td>Forest walks, nature photography, birdwatching, camping; school and student study trips</td></tr>
</tbody></table></div>
<p><a href="{MAP}" rel="noopener">📍 Directions on Google Maps</a></p>
<p>If the tourist parks around Da Lat give you well-groomed pine forest, <b>Bidoup – Nui Ba National Park</b> is where you meet the real forest: primary broadleaf forest, damp mossy forest, headwater streams and peaks above 2,000 m. This is not a place for a quick photo stop – to see what makes the park special, give it at least half a day and walk with a guide.</p>
<p class="note">Ticket and tour prices in this article come from the <b>price list on the park's official website</b> (marked valid from 1 January 2024). Prices may have changed, so call to confirm before you go.</p>

<h2 id="t2">What is Bidoup – Nui Ba like?</h2>
<p>Bidoup – Nui Ba National Park covers almost the whole Langbiang Plateau, about 64,000 ha, with forest cover above 96% (VTC News, March 2026). It has several ranges above 2,000 m: <b>Bidoup (2,287 m, the highest in Lam Dong)</b>, <b>Nui Ba – Langbiang (2,167 m)</b>, Hon Giao, Chu Yang Kao, Gia Rich…</p>
<ul><li><b>Biodiversity:</b> more than 1,900 species of higher plants, more than 250 orchid species and more than 440 vertebrate species, many listed in the Vietnam Red Book and by the IUCN.</li>
<li><b>The K'Ho people's "sacred" trees:</b> Da Lat five-needle pine, po mu (Fokienia) and bach tung – precious trees found only in high mountains. On the way to Bidoup summit there is a po mu tree believed to be about 1,300 years old.</li>
<li><b>Source of two river systems:</b> the Dong Nai and the Srepok. Walking trails often follow the headwater streams of the Da Nhim river.</li>
<li><b>Titles:</b> core zone of the Langbiang World Biosphere Reserve (UNESCO, 2015), ASEAN Heritage Park; in 2024 the province recognised it as a Tourist Site (Decision 140/QD-UBND, 22 January 2024).</li></ul>
<p>What sets a trip here apart from ordinary tourist parks is that <b>the guides are local</b>, many of them from K'Ho families. They tell you the names of the trees, how the K'Ho use the forest, and which places are thought to be home to the Water spirit – things you won't read on a signboard.</p>

<h2 id="t3">Sightseeing and trekking routes</h2>
<h3>1. Thien Thai route (half day, about 3.5 km) – easy</h3>
<p>Starting from the visitor centre, you walk through three-needle pine and broadleaf forest to <b>Thien Thai waterfall</b>, hear about the forest and K'Ho culture, and have a picnic lunch. Good for families with older children and first-time forest walkers.</p>
<h3>2. Thien Thai – Dung Jar Gieng ranger station (1 day, about 10 km) – moderate</h3>
<p>Longer than the route above, passing pine hills, local coffee plots and the headwater streams of the Da Nhim river. It usually starts around 8:00–8:30 and returns around 14:00–15:00. You need the fitness to walk all day, with some uphill sections.</p>
<h3>3. Hon Giao biodiversity route (half day, 1 day or 2 days 1 night)</h3>
<p>Hon Giao lies at about 1,800 m near the Khanh Hoa border and is famous for its <b>mossy forest</b>: low, dense trees with trunks and branches covered in green moss, sparkling with dew in the early morning. Many orchids grow on the trunks here, usually blooming around February – March. Hon Giao is right beside the Da Lat – Nha Trang road, so it makes a good half-day stop on the way to the coast.</p>
<h3>4. Bidoup summit (2 days 1 night) – hard</h3>
<p>The "roof of Lam Dong" route: on day one you walk through pine forest, cross a river and climb to a campsite at the forest edge; on day two you push through dense forest to the 2,287 m summit, often covered in cloud and very damp. Some steep sections need a rope. This route <b>must be booked in advance and done with a guide</b>; porters can be hired.</p>
<p class="tip">Choosing a route: on a first visit, the half-day Thien Thai or Hon Giao route is enough to understand how "real forest" differs from tourist forest. Only choose Bidoup summit if you have done a one-day mountain hike without being exhausted.</p>

<h2 id="t4">Park price list (reference)</h2>
<p>Taken from the service price list on <a href="{SRC[0]}" rel="noopener">bidoupnuiba.gov.vn</a>, marked valid from 1 January 2024. Unit: VND per person unless stated otherwise.</p>
<div class="tblwrap"><table><thead><tr><th>Service</th><th>Price</th><th>Includes</th></tr></thead><tbody>
<tr><td>Entrance ticket</td><td>40,000 (pupils/students 20,000)</td><td>Insurance</td></tr>
<tr><td>Thien Thai half day (3.5 km)</td><td>250,000 (pupils/students 150,000)</td><td>Ticket, guide, picnic lunch</td></tr>
<tr><td>Thien Thai – Dung Jar Gieng 1 day (10 km)</td><td>250,000 (pupils/students 150,000)</td><td>Ticket, guide, picnic lunch</td></tr>
<tr><td>Hon Giao half day</td><td>150,000</td><td>Ticket, guide</td></tr>
<tr><td>Hon Giao 1 day</td><td>290,000</td><td>Ticket, guide, lunch, drinking water, insurance</td></tr>
<tr><td>Hon Giao 2 days 1 night</td><td>1,590,000</td><td>Ticket, tent, guide, 3 meals, insurance</td></tr>
<tr><td>Bidoup summit 2 days 1 night</td><td>1,950,000</td><td>4 meals, tent, sleeping bag, ticket, guide, drinking water, insurance</td></tr>
<tr><td>Dung Jar Gieng 2 days 1 night</td><td>950,000</td><td>Guide, insurance</td></tr>
<tr><td>Porter (up to 30 kg)</td><td>600,000 per porter per day</td><td></td></tr>
<tr><td>Campsite rental</td><td>60,000 per guest per night</td><td></td></tr>
<tr><td>Rooms at the park</td><td>400,000 – 500,000 per room per night; whole house 1,600,000 – 2,000,000</td><td></td></tr>
<tr><td>Campfire</td><td>500,000 per time</td><td></td></tr>
</tbody></table></div>
<p>The park also offers gong performances for groups (book ahead). Learn more about these instruments in <a href="../cong-chieng-tay-nguyen-lam-dong/index.html">Central Highlands gongs in Lam Dong</a>.</p>
<p><b>Example total</b> for one person on the 1-day Thien Thai route, riding a scooter from Da Lat: tour about 250,000 VND + scooter rental about 100,000 – 150,000 VND per day + fuel – roughly 400,000 – 450,000 VND in total. By taxi or a car with driver, add the cost of the round trip of about 70 km.</p>

<h2 id="t5">Getting there and booking</h2>
<p>From central Da Lat, head north through Lac Duong (at the foot of Langbiang mountain), then follow <b>provincial road 723 – the Da Lat to Nha Trang road</b>. The park's visitor centre is about 36 km from Da Lat; Hon Giao is further along the same road, about 60 km. The pass has many bends and morning fog – ride slowly with your lights on.</p>
<ul><li><b>Scooter:</b> the most flexible, but only if you are used to mountain passes. See <a href="../thue-xe-may-da-lat/index.html">scooter rental in Da Lat</a>.</li>
<li><b>Car with driver:</b> good for groups of 4–7, especially when combining Hon Giao with the trip to Nha Trang. See <a href="../thue-xe-o-to-da-lat/index.html">car rental in Da Lat</a>.</li>
<li><b>Transport arranged by the park:</b> the park's website lists a transport service, to be booked together with the tour.</li>
<li><b>How to book:</b> contact Bidoup – Nui Ba National Park at least a few days ahead (earlier for weekends and Tet).</li></ul>
<p>Head office: Sub-zone 97, Lac Duong commune, Lam Dong province<br>Representative office: 22 Pasteur, Xuan Huong ward, Da Lat<br>Phone: (0263) 3502005 · Zalo/mobile: 0947 047 449<br>Email: vqgbdnb@lamdong.gov.vn</p>

<h2 id="t6">Suggested plans</h2>
<h3>One day: Thien Thai forest</h3>
<ul><li><b>6:30</b> – breakfast in Da Lat; bring a warm jacket and a raincoat.</li>
<li><b>7:00 – 8:00</b> – ride to the visitor centre (about 36 km).</li>
<li><b>8:00 – 8:30</b> – introduction to the forest and the K'Ho people, start walking.</li>
<li><b>Midday</b> – picnic lunch in the forest, rest at Thien Thai waterfall.</li>
<li><b>14:00 – 15:00</b> – back to the centre, ride back to Da Lat before dark.</li>
<li><b>Evening</b> – warm up with dinner at the <a href="../cho-dem-da-lat/index.html">Da Lat night market</a>.</li></ul>
<h3>Two days one night: Bidoup summit</h3>
<ul><li><b>Day 1, morning</b> – meet the guide, walk through pine forest and cross the Da Nhim river.</li>
<li><b>Day 1, afternoon</b> – climb to the campsite at the forest edge, pitch tents, dinner, early night.</li>
<li><b>Day 2, morning</b> – through dense forest to Bidoup summit, 2,287 m; photos at the marker.</li>
<li><b>Day 2, afternoon</b> – descend and return to Da Lat to rest.</li></ul>
<h3>Half day: Hon Giao on the Da Lat – Nha Trang road</h3>
<p>Leave Da Lat early and do the half-day Hon Giao tour in the morning (the mossy forest is most beautiful while the dew is still there), have lunch, then drive down the pass to Nha Trang. Combine with <a href="../nui-langbiang-da-lat/index.html">Langbiang mountain</a> and <a href="{VI % 'thung-lung-vang-ho-suoi-vang'}">Golden Valley – Suoi Vang lake</a> (in Vietnamese) the day before for the full "north of Da Lat" set. For a longer trip, see the <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">3-day Da Lat itinerary</a>.</p>

<h2 id="t7">Best season</h2>
<ul><li><b>Dry season (about December – April):</b> the best time for trekking: drier trails, fewer leeches, clear skies. Nights in the mountains are very cold.</li>
<li><b>February – March:</b> orchid season at Hon Giao; also when cherry blossoms bloom in Da Lat – see <a href="../mai-anh-dao-da-lat/index.html">Da Lat cherry blossoms</a>.</li>
<li><b>Tet 2027:</b> book tours early. The park is far less crowded than the tourist sites in the city, a good way to avoid traffic jams.</li>
<li><b>Rainy season (about May – October):</b> the greenest forest and fullest streams, but slippery trails and many leeches. Choose short routes and go in the morning.</li></ul>
<p>See also <a href="../da-lat-thang-nao-dep-nhat/index.html">the best time to visit Da Lat</a>.</p>

<h2 id="t8">Tips, what to bring and safety</h2>
<ul><li><b>Always register and walk with a guide.</b> Do not enter the special-use forest on your own; getting lost in primary forest is very dangerous, and many places have no phone signal.</li>
<li><b>Shoes:</b> hiking boots or trainers with good grip; no sandals.</li>
<li><b>Leeches:</b> long socks with trouser legs tucked in; you can spray leech repellent on shoes and socks – especially in the rainy season and near streams.</li>
<li><b>Warm clothes and a raincoat:</b> nights in the mountains can drop below 10°C and the weather changes fast. Bring gloves and a wool hat if you sleep in a tent.</li>
<li><b>Fitness:</b> train by walking for a few weeks before climbing Bidoup; bring personal medicines.</li>
<li><b>Keep the forest clean:</b> take your rubbish back, don't break plants, don't pick wild orchids, no fires outside designated places. Read more about <a href="../du-lich-sinh-thai-ben-vung-lam-dong/index.html">sustainable nature travel in Lam Dong</a>.</li></ul>
'''

en_faq = [
    ('How far is Bidoup – Nui Ba National Park from Da Lat?', 'The park\'s visitor centre (the starting point for the Thien Thai and Bidoup routes) is on provincial road 723 towards Nha Trang, about 36 km from Da Lat according to the park\'s website. The Hon Giao mossy forest is further, about 60 km, near the Khanh Hoa border.'),
    ('How much is the entrance ticket to Bidoup – Nui Ba National Park?', 'According to the park\'s price list valid from 1 January 2024: 40,000 VND for adults and 20,000 VND for pupils and students, insurance included. Guided tours range from 150,000 VND (Hon Giao half day) to 1,950,000 VND (Bidoup summit, 2 days 1 night). Call the park to confirm prices before you go.'),
    ('Can I climb Bidoup Peak on my own?', 'It is not advisable and usually not allowed. Bidoup Peak lies in special-use forest; visitors must register with the park in advance and go with a guide. The park\'s 2-day 1-night tour includes a guide, tent, sleeping bag, meals and insurance.'),
    ('Which route is best for beginners?', 'The half-day Thien Thai route (about 3.5 km) or the half-day Hon Giao route are the easiest. If you are fit, try the 1-day Thien Thai – Dung Jar Gieng station route (about 10 km). Only do the 2-day Bidoup summit trek once you are used to steep climbs and sleeping in a tent.'),
    ('When is the best time to visit Bidoup – Nui Ba?', 'The dry season, about December to April, brings dry trails, fewer leeches and clear skies. February – March is when many orchids bloom at Hon Giao. In the rainy season (May – October) the forest is green but slippery and full of leeches – not ideal for beginners.'),
    ('What should I bring to Bidoup?', 'Hiking shoes with good grip, long socks against leeches, a raincoat, warm clothes (nights in the mountains can fall below 10°C), gloves, a torch, personal medicines and a bag to carry your rubbish back. For 2 days, bring dry clothes wrapped in a plastic bag.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'What is Bidoup – Nui Ba like?'), ('t3', 'Sightseeing and trekking routes'), ('t4', 'Park price list'),
          ('t5', 'Getting there and booking'), ('t6', 'Suggested plans'), ('t7', 'Best season'), ('t8', 'Tips, what to bring and safety')]
en_more = [('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake: boat, sunrise kayak, maple grove'), ('nui-langbiang-da-lat', 'Langbiang mountain, Da Lat'),
           ('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen cherry blossom forest'), ('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'),
           ('san-may-da-lat', 'Cloud hunting in Da Lat'), ('cong-chieng-tay-nguyen-lam-dong', 'Central Highlands gongs in Lam Dong'),
           ('du-lich-sinh-thai-ben-vung-lam-dong', 'Sustainable nature travel in Lam Dong'), ('da-lat-co-gi-choi', 'Things to do in Da Lat')]
en_src = list(zip(SRC, [
    'Bidoup – Nui Ba National Park – Service price list (valid from 1 Jan 2024, Vietnamese)',
    'Bidoup – Nui Ba National Park – Ecotourism routes (Vietnamese)',
    'VTC News – Bidoup – Nui Ba, the green lung of the Lam Dong plateau (Mar 2026, Vietnamese)',
    'VietnamPlus – Lam Dong recognises Bidoup – Nui Ba National Park as a Tourist Site (Jan 2024, Vietnamese)',
    'Viet Nam News – Discovering the mossy forest of Hon Giao',
    'Tin nhanh Chung khoan – Conquering Bidoup, the "roof" of Lam Dong (Vietnamese)']))

make('en', SLUG, DATE,
     'Bidoup – Nui Ba National Park: tickets, trekking routes | LaDo',
     'Bidoup – Nui Ba National Park, Da Lat: tickets, trekking routes, getting there',
     'Primary forest 36 km from Da Lat: official 2024 ticket and tour prices, Thien Thai, Hon Giao mossy forest and Bidoup summit (2,287 m) routes, booking contacts, plans and safety tips.',
     'About 36 km northeast of Da Lat, <b>Bidoup – Nui Ba National Park</b> is the largest area of primary forest on the Langbiang Plateau: Bidoup Peak at 2,287 m, the Hon Giao mossy forest and Thien Thai waterfall. The entrance ticket is 40,000 VND; guided walks with local K\'Ho guides run from half a day to 2 days 1 night.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'Official ticket and tour prices, Thien Thai, Hon Giao mossy forest and Bidoup summit routes, booking and safety.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">한눈에 보기</h2>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>유형</td><td>국립공원, 원시림, 랑비앙 세계생물권보전지역(UNESCO, 2015)의 핵심 구역</td></tr>
<tr><td>위치</td><td>랑비앙 고원, 달랏 북쪽 – 북동쪽 (락즈엉 사, 랑비앙 동, 담롱 4 사)</td></tr>
<tr><td>달랏 시내에서</td><td>방문자 센터 약 36km, 혼자오(Hòn Giao) 이끼 숲 약 60km</td></tr>
<tr><td>입장료</td><td>성인 40,000동, 초중고생·대학생 20,000동 (공원 요금표, 2024년 1월 1일부터 적용)</td></tr>
<tr><td>가이드 투어</td><td>150,000동(반나절)부터 1,950,000동(비둡 정상 1박 2일)까지</td></tr>
<tr><td>볼거리</td><td>람동성 최고봉 비둡 봉 2,287m, 혼자오 이끼 숲, 티엔타이 폭포, 오래된 뽀무(pơ mu) 나무</td></tr>
<tr><td>추천 대상</td><td>숲길 걷기, 자연 사진, 탐조, 캠핑을 좋아하는 사람, 학생 체험 학습</td></tr>
</tbody></table></div>
<p><a href="{MAP}" rel="noopener">📍 Google 지도 길찾기</a></p>
<p>달랏 주변 관광지가 잘 가꾼 소나무 숲을 보여 준다면, <b>비둡–누이바 국립공원(Vườn quốc gia Bidoup – Núi Bà)</b>은 진짜 숲을 만나는 곳입니다. 활엽수 원시림, 축축한 이끼 숲, 강의 발원지 개울, 2,000m가 넘는 봉우리들이 있습니다. “빨리 사진 찍고 가는” 곳이 아니므로, 제대로 즐기려면 최소 반나절을 잡고 가이드와 함께 걸으세요.</p>
<p class="note">이 글의 입장료와 투어 요금은 <b>공원 공식 웹사이트의 요금표</b>(2024년 1월 1일부터 적용)를 옮긴 것입니다. 요금이 바뀌었을 수 있으니 출발 전에 전화로 확인하세요.</p>

<h2 id="t2">비둡–누이바는 어떤 곳인가요?</h2>
<p>비둡–누이바 국립공원은 랑비앙 고원 거의 전체를 덮고 있으며 면적은 약 64,000ha, 산림 피복률은 96%가 넘습니다(VTC News, 2026년 3월). 2,000m가 넘는 산줄기가 여럿 있습니다: <b>비둡(2,287m, 람동성 최고봉)</b>, <b>누이바 – 랑비앙(2,167m)</b>, 혼자오, 쯔양까오, 자릭…</p>
<ul><li><b>생물 다양성:</b> 고등식물 1,900종 이상, 난초 250종 이상, 척추동물 440종 이상이 살며, 그중 다수가 베트남 적색목록과 IUCN 목록에 올라 있습니다.</li>
<li><b>커호족의 “신성한” 나무:</b> 달랏 오엽송, 뽀무, 박뚱 – 높은 산에서만 자라는 귀한 나무입니다. 비둡 정상 가는 길에는 수령 약 1,300년으로 알려진 뽀무 나무가 있습니다.</li>
<li><b>두 강의 발원지:</b> 동나이 강과 스레폭 강. 트레킹 코스는 주로 다님(Đa Nhim) 강 상류 개울을 따라갑니다.</li>
<li><b>지정:</b> 랑비앙 세계생물권보전지역 핵심 구역(UNESCO, 2015), 아세안 유산공원. 2024년 성 정부가 관광지로 지정했습니다(2024년 1월 22일 결정 140/QĐ-UBND).</li></ul>
<p>일반 관광지와 가장 다른 점은 <b>현지인 가이드</b>입니다. 많은 가이드가 커호족 가정 출신으로, 나무 이름, 커호족이 숲을 이용하는 방법, 물의 신이 산다고 여겨지는 곳 등 안내판에서는 읽을 수 없는 이야기를 들려줍니다.</p>

<h2 id="t3">관람·트레킹 코스</h2>
<h3>1. 티엔타이 코스 (반나절, 약 3.5km) – 쉬움</h3>
<p>방문자 센터에서 출발해 삼엽송 숲과 활엽수 숲을 걸어 <b>티엔타이(Thiên Thai) 폭포</b>까지 가며, 숲과 커호족 문화에 대한 설명을 듣고 피크닉 점심을 먹습니다. 큰 아이가 있는 가족, 처음 숲길을 걷는 사람에게 좋습니다.</p>
<h3>2. 티엔타이 – 등자르지엥(Đưng Jar Giêng) 산림 초소 (하루, 약 10km) – 보통</h3>
<p>위 코스보다 길며 소나무 언덕, 주민들의 커피 밭, 다님 강 상류 개울을 지납니다. 보통 8:00–8:30쯤 출발해 14:00–15:00쯤 돌아옵니다. 오르막 구간이 있어 하루 종일 걸을 체력이 필요합니다.</p>
<h3>3. 혼자오 생물 다양성 코스 (반나절, 하루 또는 1박 2일)</h3>
<p>혼자오는 카인호아 성 경계 근처 해발 약 1,800m에 있으며 <b>이끼 숲</b>으로 유명합니다. 키 작은 나무가 빽빽하고 줄기와 가지가 초록 이끼로 덮여 있으며, 이른 아침이면 이슬이 반짝입니다. 나무줄기에 붙어 자라는 난초가 많아 보통 2–3월쯤 꽃이 핍니다. 달랏 – 나짱 도로 바로 옆이라 바다로 가는 길에 반나절 들르기 좋습니다.</p>
<h3>4. 비둡 정상 등반 (1박 2일) – 어려움</h3>
<p>“람동의 지붕” 코스입니다. 첫날은 소나무 숲을 걷고 강을 건너 숲 가장자리 야영지까지 오르고, 둘째 날은 밀림을 뚫고 2,287m 정상에 오릅니다. 정상은 자주 구름에 덮이고 매우 습합니다. 로프를 잡아야 하는 가파른 구간도 있습니다. 이 코스는 <b>반드시 사전 예약하고 가이드와 함께</b> 가야 하며, 짐꾼을 고용할 수 있습니다.</p>
<p class="tip">코스 고르기: 처음이라면 티엔타이나 혼자오 반나절 코스만으로도 “진짜 숲”이 관광지 숲과 어떻게 다른지 충분히 느낄 수 있습니다. 비둡 정상은 하루 산행을 크게 지치지 않고 해 본 적이 있을 때만 고르세요.</p>

<h2 id="t4">공원 요금표 (참고)</h2>
<p><a href="{SRC[0]}" rel="noopener">bidoupnuiba.gov.vn</a>의 서비스 요금표(2024년 1월 1일부터 적용)에서 옮겼습니다. 단위: 별도 표시가 없으면 1인당 동(VND).</p>
<div class="tblwrap"><table><thead><tr><th>서비스</th><th>요금</th><th>포함 내역</th></tr></thead><tbody>
<tr><td>입장권</td><td>40,000 (학생 20,000)</td><td>보험</td></tr>
<tr><td>티엔타이 반나절 (3.5km)</td><td>250,000 (학생 150,000)</td><td>입장권, 가이드, 피크닉 점심</td></tr>
<tr><td>티엔타이 – 등자르지엥 하루 (10km)</td><td>250,000 (학생 150,000)</td><td>입장권, 가이드, 피크닉 점심</td></tr>
<tr><td>혼자오 반나절</td><td>150,000</td><td>입장권, 가이드</td></tr>
<tr><td>혼자오 하루</td><td>290,000</td><td>입장권, 가이드, 점심, 식수, 보험</td></tr>
<tr><td>혼자오 1박 2일</td><td>1,590,000</td><td>입장권, 텐트, 가이드, 식사 3회, 보험</td></tr>
<tr><td>비둡 정상 1박 2일</td><td>1,950,000</td><td>식사 4회, 텐트, 침낭, 입장권, 가이드, 식수, 보험</td></tr>
<tr><td>등자르지엥 1박 2일</td><td>950,000</td><td>가이드, 보험</td></tr>
<tr><td>짐꾼 (최대 30kg)</td><td>1명 1일 600,000</td><td></td></tr>
<tr><td>야영지 대여</td><td>1인 1박 60,000</td><td></td></tr>
<tr><td>공원 내 숙소</td><td>객실 1박 400,000 – 500,000, 독채 1,600,000 – 2,000,000</td><td></td></tr>
<tr><td>캠프파이어</td><td>1회 500,000</td><td></td></tr>
</tbody></table></div>
<p>공원에서는 단체를 위한 징(공 찌엥) 공연도 운영합니다(사전 예약).</p>
<p><b>비용 예시:</b> 혼자 달랏에서 오토바이로 가서 티엔타이 하루 코스를 걷는 경우, 투어 약 250,000동 + 오토바이 대여 하루 약 100,000 – 150,000동 + 기름값으로 총 약 400,000 – 450,000동입니다. 택시나 기사 포함 차량을 이용하면 왕복 약 70km 차비가 더해집니다.</p>

<h2 id="t5">가는 방법과 예약</h2>
<p>달랏 시내에서 북쪽으로 락즈엉(랑비앙 산 아래)을 지나 <b>723번 성도 – 달랏–나짱 도로</b>를 따라갑니다. 공원 방문자 센터는 달랏에서 약 36km, 혼자오는 같은 도로를 따라 더 가서 약 60km입니다. 고갯길은 굽은 곳이 많고 아침에 안개가 끼니 천천히, 전조등을 켜고 달리세요.</p>
<ul><li><b>오토바이:</b> 가장 자유롭지만 고갯길 운전에 익숙할 때만 권합니다. <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 대여</a> 참고.</li>
<li><b>기사 포함 차량:</b> 4–7명 일행, 특히 나짱 가는 길에 혼자오를 들를 때 좋습니다. <a href="../thue-xe-o-to-da-lat/index.html">달랏 차량 대여</a> 참고.</li>
<li><b>공원에 차량 요청:</b> 공원 웹사이트에 운송 서비스가 있으며 투어와 함께 미리 예약해야 합니다.</li>
<li><b>예약 방법:</b> 최소 며칠 전에 비둡–누이바 국립공원에 연락하세요(주말과 뗏은 더 일찍).</li></ul>
<p>본부: Tiểu khu 97, xã Lạc Dương, tỉnh Lâm Đồng (락즈엉 사 97 구역)<br>대표 사무소: 22 Pasteur, phường Xuân Hương, Đà Lạt<br>전화: (0263) 3502005 · Zalo/휴대폰: 0947 047 449<br>이메일: vqgbdnb@lamdong.gov.vn</p>

<h2 id="t6">추천 일정</h2>
<h3>하루: 티엔타이 숲</h3>
<ul><li><b>6:30</b> – 달랏에서 아침 식사, 따뜻한 옷과 우비 챙기기.</li>
<li><b>7:00 – 8:00</b> – 방문자 센터까지 이동 (약 36km).</li>
<li><b>8:00 – 8:30</b> – 숲과 커호족 소개를 듣고 걷기 시작.</li>
<li><b>점심</b> – 숲속 피크닉 점심, 티엔타이 폭포에서 휴식.</li>
<li><b>14:00 – 15:00</b> – 센터로 돌아와 어두워지기 전에 달랏으로 복귀.</li>
<li><b>저녁</b> – 달랏 야시장에서 따뜻한 저녁.</li></ul>
<h3>1박 2일: 비둡 정상</h3>
<ul><li><b>1일차 오전</b> – 가이드와 만나 소나무 숲을 걷고 다님 강을 건넙니다.</li>
<li><b>1일차 오후</b> – 숲 가장자리 야영지로 올라 텐트 설치, 저녁 식사, 일찍 취침.</li>
<li><b>2일차 오전</b> – 밀림을 지나 비둡 정상 2,287m, 표지석에서 사진.</li>
<li><b>2일차 오후</b> – 하산 후 달랏으로 돌아와 휴식.</li></ul>
<h3>반나절: 달랏 – 나짱 길의 혼자오</h3>
<p>달랏을 일찍 출발해 오전에 혼자오 반나절 투어를 하고(이끼 숲은 이슬이 남아 있을 때 가장 아름답습니다), 점심을 먹은 뒤 고개를 내려가 나짱으로 갑니다. 전날 랑비앙 산과 황금 계곡 – 쑤오이방 호수를 다녀오면 “달랏 북부”를 모두 둘러보게 됩니다. 더 긴 일정은 <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">달랏 2박 3일 일정</a>을 참고하세요.</p>

<h2 id="t7">좋은 시기</h2>
<ul><li><b>건기 (약 12–4월):</b> 트레킹에 가장 좋은 때입니다. 숲길이 마르고 거머리가 적으며 하늘이 맑습니다. 산의 밤은 매우 춥습니다.</li>
<li><b>2–3월:</b> 혼자오의 난초 철이자 달랏 벚꽃 철입니다. <a href="../mai-anh-dao-da-lat/index.html">달랏 벚꽃</a> 참고.</li>
<li><b>2027년 뗏(설):</b> 투어를 일찍 예약하세요. 공원은 시내 관광지보다 훨씬 덜 붐벼 교통 체증을 피하기 좋습니다.</li>
<li><b>우기 (약 5–10월):</b> 숲이 가장 푸르고 개울 물이 많지만 길이 미끄럽고 거머리가 많습니다. 짧은 코스를 골라 오전에 가세요.</li></ul>

<h2 id="t8">팁, 준비물, 안전 수칙</h2>
<ul><li><b>항상 예약하고 가이드와 함께 걸으세요.</b> 특별용도림에 혼자 들어가지 마세요. 원시림에서 길을 잃으면 매우 위험하고, 휴대폰이 안 터지는 곳이 많습니다.</li>
<li><b>신발:</b> 등산화나 접지력 좋은 운동화. 샌들은 안 됩니다.</li>
<li><b>거머리 대비:</b> 긴 양말을 신고 바짓단을 양말 안에 넣으세요. 신발과 양말에 거머리 기피제를 뿌려도 좋습니다 – 특히 우기와 개울 근처에서.</li>
<li><b>따뜻한 옷과 우비:</b> 산의 밤은 10°C 아래로 내려갈 수 있고 날씨가 빨리 바뀝니다. 텐트에서 잔다면 장갑과 털모자도 챙기세요.</li>
<li><b>체력:</b> 비둡에 오를 계획이라면 몇 주 전부터 걷기 연습을 하고, 개인 상비약을 챙기세요.</li>
<li><b>숲을 깨끗하게:</b> 쓰레기는 가져가고, 식물을 꺾거나 야생 난초를 따지 말고, 지정된 곳 밖에서 불을 피우지 마세요.</li></ul>
'''

ko_faq = [
    ('비둡–누이바 국립공원은 달랏에서 얼마나 떨어져 있나요?', '티엔타이·비둡 코스의 출발점인 방문자 센터는 나짱 방향 723번 성도에 있으며, 공원 웹사이트 기준 달랏에서 약 36km입니다. 혼자오 이끼 숲은 더 멀어 약 60km, 카인호아 성 경계 근처입니다.'),
    ('비둡–누이바 국립공원 입장료는 얼마인가요?', '2024년 1월 1일부터 적용된 공원 요금표 기준 성인 40,000동, 초중고생·대학생 20,000동이며 보험이 포함됩니다. 가이드 투어는 150,000동(혼자오 반나절)부터 1,950,000동(비둡 정상 1박 2일)까지입니다. 출발 전 공원에 전화해 요금을 다시 확인하세요.'),
    ('비둡 정상에 혼자 올라가도 되나요?', '권하지 않으며 보통 허용되지 않습니다. 비둡 정상은 특별용도림 안에 있어 공원에 미리 등록하고 가이드와 함께 가야 합니다. 공원의 1박 2일 투어에는 가이드, 텐트, 침낭, 식사, 보험이 포함됩니다.'),
    ('트레킹 초보자는 어느 코스가 좋나요?', '티엔타이 반나절 코스(약 3.5km)나 혼자오 반나절 코스가 가장 쉽습니다. 체력이 좋다면 티엔타이 – 등자르지엥 초소 하루 코스(약 10km)도 좋습니다. 비둡 정상 1박 2일은 가파른 오르막과 텐트 숙박에 익숙할 때만 가세요.'),
    ('비둡–누이바는 언제 가는 게 가장 좋나요?', '약 12월부터 4월까지의 건기에는 숲길이 마르고 거머리가 적으며 하늘이 맑습니다. 2–3월은 혼자오에 난초가 많이 피는 때입니다. 우기(5–10월)에는 숲이 푸르지만 미끄럽고 거머리가 많아 초보자에게는 맞지 않습니다.'),
    ('비둡에 갈 때 무엇을 챙겨야 하나요?', '접지력 좋은 등산화, 거머리를 막을 긴 양말, 우비, 따뜻한 옷(산의 밤은 10°C 아래로 내려갈 수 있음), 장갑, 손전등, 개인 상비약, 쓰레기를 담아 올 봉투. 1박 2일이라면 비닐봉지에 싼 여벌 옷도 챙기세요.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '비둡–누이바는 어떤 곳인가요?'), ('t3', '관람·트레킹 코스'), ('t4', '공원 요금표'),
          ('t5', '가는 방법과 예약'), ('t6', '추천 일정'), ('t7', '좋은 시기'), ('t8', '팁, 준비물, 안전 수칙')]
ko_more = [('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'), ('mong-dao-nguyen-da-lat', '몽다오응우옌 벚꽃 숲'), ('thac-da-lat', '달랏 폭포 총정리'),
           ('san-may-da-lat', '달랏 운해 보기'), ('mai-anh-dao-da-lat', '달랏 벚꽃'), ('da-lat-co-gi-choi', '달랏에서 할 것')]
ko_src = list(zip(SRC, [
    '비둡–누이바 국립공원 – 서비스 요금표 (2024년 1월 1일부터 적용, 베트남어)',
    '비둡–누이바 국립공원 – 생태관광 코스 (베트남어)',
    'VTC News – 람동 고원의 허파, 비둡–누이바 국립공원 (2026년 3월, 베트남어)',
    'VietnamPlus – 람동성, 비둡–누이바 국립공원 관광지 지정 (2024년 1월, 베트남어)',
    'Viet Nam News – 혼자오 이끼 숲 탐방 (영어)',
    'Tin nhanh Chung khoan – “람동의 지붕” 비둡 정상 정복 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 비둡–누이바 국립공원: 입장료, 트레킹 코스 | LaDo',
     '달랏 비둡–누이바 국립공원: 입장료, 트레킹 코스, 가는 방법',
     '달랏에서 36km 떨어진 원시림. 2024년 공식 입장료·투어 요금, 티엔타이·혼자오 이끼 숲·비둡 정상(2,287m) 코스, 예약 연락처, 일정과 안전 수칙.',
     '달랏에서 북동쪽으로 약 36km, <b>비둡–누이바 국립공원</b>은 랑비앙 고원에서 가장 넓은 원시림입니다. 해발 2,287m의 비둡 봉, 혼자오 이끼 숲, 티엔타이 폭포가 있습니다. 입장료는 40,000동이며, 커호족 현지 가이드와 함께하는 숲길 투어는 반나절부터 1박 2일까지 있습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('자연', '공식 입장료·투어 요금, 티엔타이·혼자오 이끼 숲·비둡 정상 코스, 예약과 안전 수칙.'))
