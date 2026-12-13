"""Bản tiếng Anh + tiếng Hàn của /blog/ho-xuan-huong-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'ho-xuan-huong-da-lat'
SHORT = 'https://youtube.com/shorts/QMjD1EVgj1c'
MAP = 'https://www.google.com/maps/search/?api=1&query=H%E1%BB%93%20Xu%C3%A2n%20H%C6%B0%C6%A1ng%20%C4%90%C3%A0%20L%E1%BA%A1t'
SRC = [
    'https://en.wikipedia.org/wiki/Xu%C3%A2n_H%C6%B0%C6%A1ng_Lake',
    'https://sggp.org.vn/48-ty-dong-nao-vet-xay-ke-ho-lang-o-nhiem-giua-da-lat-post864397.html',
    'https://www.vietnamtourism.com/vi/quang-truong-lam-vien-va-ho-xuan-huong-o-a-lat-huong-dan-ay',
    'https://www.vietnamplus.vn/lam-dong-chan-chinh-tinh-trang-xa-thai-gay-o-nhiem-ho-xuan-huong-post934260.vnp',
    'https://www.vtcnews.vn/tieu-diem/boi-qua-ho-xuan-huong.html',
    'https://vinwonders.com/vi/bai-viet-du-lich/vuon-hoa-thanh-pho-da-lat/',
    'https://vinwonders.com/vi/bai-viet-du-lich/ho-xuan-huong-da-lat/',
]

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Quick facts</h2>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Location</td><td>Central Da Lat, Xuan Huong – Da Lat ward; ringed by Tran Quoc Toan, Yersin and Ho Tung Mau streets</td></tr>
<tr><td>Ticket, hours</td><td>Free, open all day</td></tr>
<tr><td>Size</td><td>About 25 ha of water, about 2 km long in a crescent shape</td></tr>
<tr><td>Time needed</td><td>1–2 hours for a stroll; add Lam Vien Square, the city flower garden and Da Lat Market</td></tr>
<tr><td>Best time</td><td>Early morning (mist on the water) and sunset</td></tr>
</tbody></table></div>
<p>Xuan Huong is a man-made lake in the middle of the city, so it is not as wild as Tuyen Lam Lake or Suoi Vang Lake. But its closeness is exactly what makes it special: step out of your hotel and there is the lake, the pines and the mist. LaDo Travel rates it <b>4/5 for nature</b> – a large body of water and green pine hills preserved right in the heart of town.</p>
<p class="tip">🎬 28-second preview: <a href="{SHORT}">Xuan Huong Lake on YouTube Shorts</a></p>

<h2 id="t2">How old is Xuan Huong Lake?</h2>
<p>Before 1919 this was a section of the <b>Cam Ly stream</b>. In 1919 the French engineer Labbé had a dam built across the stream, creating a lake in the middle of the new town. The French called it <b>Grand Lac</b> (Big Lake). The dam was rebuilt in the mid-1930s, and in 1953 the lake was renamed <b>Xuan Huong</b> at the suggestion of Nguyen Vy, then chairman of the town council.</p>
<p>The name still has two interpretations: some say it honours the poet Ho Xuan Huong, others that it simply means the "scent of spring" from the flowers around the lake. The lake is a national-level scenic heritage site and has long been Da Lat's most important public space.</p>

<h2 id="t3">What to do at Xuan Huong Lake</h2>
<h3>Walk around the lake</h3>
<p>A footpath runs almost all the way around the lake. One loop takes about 1.5–2 hours if you go slowly and stop for photos. The prettiest stretch is the shore by Cu Hill and the city flower garden, where pines grow right to the water's edge. There are a few gentle slopes and road crossings – wear trainers and look carefully when crossing.</p>
<h3>Cycle around the lake</h3>
<p>Cycling – especially on a tandem bike – in the morning or early evening is how many couples enjoy the lake without tiring their legs. Bikes for rent are usually found at points along the shore; ask the price and rental time before taking a bike.</p>
<h3>Morning mist and sunset</h3>
<p>From about 5:30 to 7:00 in the dry season, thin mist covers the water and locals exercise along the shore – this is when the lake looks its most beautiful and most "Da Lat". In the late afternoon the sun sets behind Cu Hill and turns the lake orange.</p>
<h3>Coffee and picnics by the water</h3>
<p>Many cafés along the shore look out over the lake, and there are lawns under the pines to sit and rest. Take your rubbish with you and don't feed snacks to the fish.</p>

<h2 id="t4">Places right next to the lake</h2>
<ul><li><b>Lam Vien Square:</b> right on the shore, with two glass structures shaped like a wild sunflower and an artichoke bud – the venue for many events and festivals.</li>
<li><b>Da Lat city flower garden:</b> at the northern end of the lake, with many kinds of flowers; tickets 100,000 VND for adults, 50,000 VND for children (official site, December 2026).</li>
<li><b>Cu Hill:</b> gently rolling grassy hills and a golf course on the western shore.</li>
<li><b>Da Lat Market:</b> a few minutes' walk from Ong Dao bridge; in the evening there is the <a href="../cho-dem-da-lat/index.html">night market</a>.</li>
<li><b>Da Lat Railway Station:</b> about 1 km east of the lake – see <a href="../ga-da-lat/index.html">Da Lat Railway Station</a>.</li></ul>

<h2 id="t5">Best time of day and season</h2>
<ul><li><b>Early mornings in the dry season (November – April):</b> clear skies, mist on the lake, cold – bring a warm jacket.</li>
<li><b>Late December – early February:</b> cherry blossoms bloom around the lake and on nearby streets. See <a href="../mai-anh-dao-da-lat/index.html">Da Lat cherry blossoms</a>.</li>
<li><b>Flower Festival and Tet:</b> lots of decorations around the lake and events in the square; crowded with traffic jams – walk rather than ride. See <a href="../festival-hoa-da-lat-2026/index.html">Da Lat Flower Festival</a>.</li>
<li><b>Rainy season (May – October):</b> frequent afternoon rain; go in the morning.</li></ul>

<h2 id="t6">How is the lake being cleaned?</h2>
<p>The lake takes water from a large upstream catchment with many vegetable and flower farms and residential areas, so in the dry season the settling ponds around the lake are often polluted and smelly. In 2026 Lam Dong province began a project of about 48 billion VND to dredge and embank <b>settling pond No. 2</b> – a small pond that traps rubbish and mud before it flows into Xuan Huong Lake. So you may come across construction work on some upstream stretches. The lake surface is still cleared of rubbish regularly.</p>
<p>Visitors can help in small ways: don't litter, and don't throw leftover food into the lake.</p>

<h2 id="t7">Safety tips</h2>
<ul><li><b>Never swim, and never dare each other to swim across the lake.</b> The lake is deep and cold with a muddy bottom; people have drowned trying to swim across on a dare.</li>
<li>Take care crossing the roads around the lake – traffic moves fairly fast on the slopes.</li>
<li>In the evening, stick to lit stretches near the square and the cafés.</li>
<li>Keep small children away from the embankment edge.</li></ul>
'''

en_faq = [
    ('Is there an entrance fee for Xuan Huong Lake?', 'No. The lake is in the centre of Da Lat, open all day and free. Only places next to it, such as the city flower garden, sell tickets.'),
    ('How long does it take to walk around Xuan Huong Lake?', 'About 1.5–2 hours if you walk slowly and stop for photos. The path has a few gentle slopes and road crossings, so wear trainers.'),
    ('When was Xuan Huong Lake created?', 'In 1919 the engineer Labbé had a dam built across the Cam Ly stream to form the lake, which the French called Grand Lac. It was renamed Xuan Huong in 1953.'),
    ('Is the lake named after the poet Ho Xuan Huong?', 'There are two interpretations: one says it honours the poet Ho Xuan Huong, the other that it refers to the "scent of spring" of the flowers around the lake. There is no definite answer.'),
    ('Can I swim in Xuan Huong Lake?', 'No. The lake is deep and cold with a muddy bottom and no swimming area. People have drowned trying to swim across it on a dare.'),
    ('What is the best time to see Xuan Huong Lake?', 'Early morning, about 5:30–7:00 in the dry season, while mist still lies on the water, and at sunset when the sun goes down behind Cu Hill.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'How old is the lake?'), ('t3', 'What to do'), ('t4', 'Places next to the lake'),
          ('t5', 'Best time and season'), ('t6', 'How the lake is being cleaned'), ('t7', 'Safety tips')]
en_more = [('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake, Da Lat'), ('cho-dem-da-lat', 'Da Lat night market'),
           ('ga-da-lat', 'Da Lat Railway Station'), ('mai-anh-dao-da-lat', 'Da Lat cherry blossoms'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat')]
en_src = list(zip(SRC, [
    'Wikipedia – Xuan Huong Lake',
    'Sai Gon Giai Phong – 48 billion VND to dredge and embank a settling pond in Da Lat (2026, Vietnamese)',
    'Vietnam Tourism – Lam Vien Square and Xuan Huong Lake (Vietnamese)',
    'VietnamPlus – Tackling discharges polluting Xuan Huong Lake (Vietnamese)',
    'VTC News – Young man drowns after a dare to swim across Xuan Huong Lake (Vietnamese)',
    'VinWonders – Da Lat city flower garden (2026 ticket prices, Vietnamese)',
    'VinWonders – Xuan Huong Lake, Da Lat (Vietnamese)']))

make('en', SLUG, '2026-12-13',
     'Xuan Huong Lake, Da Lat: history, lakeside walk, best time | LaDo',
     'Xuan Huong Lake, Da Lat: history, walking around the lake, sunrise mist and nearby sights',
     'Xuan Huong Lake covers about 25 ha in central Da Lat, free and open all day. History since 1919, the lakeside walk, best times for mist and sunset, nearby sights and safety tips.',
     '<b>Xuan Huong Lake</b> is a lake of about 25 ha right in the centre of Da Lat, surrounded by pine hills, old villas and sloping streets. It is open all day and <b>free</b>. The best way to enjoy it is to walk or cycle a loop of the lake early in the morning, while mist still covers the water.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Nature', 'Free, in the city centre: history since 1919, the lakeside walk, sunrise mist and safety tips.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">한눈에 보기</h2>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>위치</td><td>달랏 중심가, 쑤언흐엉–달랏 동(Phường Xuân Hương – Đà Lạt); 쩐꾸옥또안·예르생·호뚱머우 거리가 호수를 둘러쌈</td></tr>
<tr><td>입장료·시간</td><td>무료, 하루 종일 개방</td></tr>
<tr><td>규모</td><td>수면 약 25ha, 초승달 모양으로 길이 약 2km</td></tr>
<tr><td>필요한 시간</td><td>산책 1–2시간; 럼비엔 광장, 달랏 시립 꽃정원, 달랏 시장과 묶어서</td></tr>
<tr><td>가장 좋은 때</td><td>이른 아침(수면 위 안개)과 해 질 녘</td></tr>
</tbody></table></div>
<p>쑤언흐엉 호수는 도심 한가운데 있는 인공 호수라 뚜옌럼 호수나 수오이방 호수처럼 야생적이지는 않습니다. 하지만 가깝다는 점이 바로 매력입니다. 호텔을 나서면 호수와 소나무, 안개가 있습니다. LaDo Travel은 이곳을 <b>자연 5점 만점에 4점</b>으로 평가합니다. 넓은 수면과 푸른 소나무 언덕이 도심 속에 그대로 남아 있기 때문입니다.</p>
<p class="tip">🎬 28초 미리보기: <a href="{SHORT}">쑤언흐엉 호수 YouTube Shorts</a></p>

<h2 id="t2">쑤언흐엉 호수는 언제 생겼나요?</h2>
<p>1919년 이전 이곳은 <b>깜리(Cam Ly) 개울</b>의 한 구간이었습니다. 1919년 프랑스 기술자 라베(Labbé)가 개울을 막는 둑을 쌓아 새 도시 한가운데 호수를 만들었고, 프랑스인들은 이를 <b>그랑 락(Grand Lac, 큰 호수)</b>이라 불렀습니다. 둑은 1930년대 중반에 다시 지어졌고, 1953년 당시 시의회 의장 응우옌 비(Nguyễn Vỹ)의 제안으로 <b>쑤언흐엉(Xuân Hương)</b>으로 이름이 바뀌었습니다.</p>
<p>이름에는 지금도 두 가지 해석이 있습니다. 여류 시인 호쑤언흐엉(Hồ Xuân Hương)을 기리는 이름이라는 설과, 호수 주변 꽃과 풀의 “봄 향기(春香)”를 뜻할 뿐이라는 설입니다. 호수는 국가급 명승지이며 오랫동안 달랏에서 가장 중요한 공공 공간이었습니다.</p>

<h2 id="t3">쑤언흐엉 호수에서 할 일</h2>
<h3>호수 한 바퀴 걷기</h3>
<p>산책로가 호수를 거의 한 바퀴 돕니다. 천천히 걸으며 사진을 찍으면 한 바퀴에 약 1.5–2시간 걸립니다. 가장 아름다운 구간은 꾸 언덕(Đồi Cù)과 시립 꽃정원 쪽 호숫가로, 소나무가 물가까지 자랍니다. 완만한 오르막과 차도를 건너는 곳이 몇 군데 있으니 운동화를 신고, 길을 건널 때 주의하세요.</p>
<h3>자전거로 호수 돌기</h3>
<p>아침이나 이른 저녁에 자전거 – 특히 2인용 자전거 – 를 타는 것은 다리가 덜 아프면서 호수를 즐기는 방법으로 커플들에게 인기입니다. 대여 자전거는 보통 호숫가 여러 곳에 있으니 빌리기 전에 가격과 대여 시간을 물어보세요.</p>
<h3>새벽 안개와 노을</h3>
<p>건기에는 오전 5:30–7:00 무렵 옅은 안개가 수면을 덮고, 주민들이 호숫가에서 운동을 합니다. 호수가 가장 아름답고 가장 “달랏다운” 시간입니다. 늦은 오후에는 꾸 언덕 너머로 해가 지며 호수가 주황빛으로 물듭니다.</p>
<h3>호숫가 카페와 피크닉</h3>
<p>호숫가에는 호수가 보이는 카페가 많고, 소나무 그늘 아래 쉴 수 있는 잔디밭도 있습니다. 쓰레기는 가져가고, 물고기에게 간식을 주지 마세요.</p>

<h2 id="t4">호수 바로 옆 명소</h2>
<ul><li><b>럼비엔 광장(Quảng trường Lâm Viên):</b> 호숫가에 있으며, 야생 해바라기(dã quỳ) 꽃과 아티초크 봉오리 모양의 유리 건물 두 개가 있습니다. 여러 행사와 축제가 열리는 곳입니다.</li>
<li><b>달랏 시립 꽃정원:</b> 호수 북쪽 끝에 있으며 다양한 꽃이 있습니다. 입장료 성인 100,000동, 어린이 50,000동(공식 사이트, 2026년 12월).</li>
<li><b>꾸 언덕(Đồi Cù):</b> 호수 서쪽의 완만한 잔디 언덕과 골프장.</li>
<li><b>달랏 시장:</b> 옹다오 다리에서 걸어서 몇 분; 저녁에는 야시장이 열립니다.</li>
<li><b>달랏 기차역:</b> 호수에서 동쪽으로 약 1km – <a href="../ga-da-lat/index.html">달랏 기차역</a> 글 참고.</li></ul>

<h2 id="t5">좋은 시간대와 계절</h2>
<ul><li><b>건기(11–4월)의 이른 아침:</b> 맑은 하늘, 호수 위 안개, 쌀쌀함 – 따뜻한 옷을 챙기세요.</li>
<li><b>12월 말 – 2월 초:</b> 호수 주변과 근처 거리에 벚꽃(마이안다오)이 핍니다. <a href="../mai-anh-dao-da-lat/index.html">달랏 벚꽃</a> 참고.</li>
<li><b>꽃 축제와 뗏(설) 기간:</b> 호수 주변 장식이 많고 광장에서 행사가 열립니다. 붐비고 차가 막히니 차 대신 걸어 다니세요. <a href="../festival-hoa-da-lat-2026/index.html">달랏 꽃 축제</a> 참고.</li>
<li><b>우기(5–10월):</b> 오후에 비가 자주 오니 오전에 가세요.</li></ul>

<h2 id="t6">호수는 어떻게 정화되고 있나요?</h2>
<p>호수는 채소·꽃 농장과 주거지가 많은 넓은 상류 유역에서 물을 받기 때문에, 건기에는 호수 주변 침전지가 오염되고 냄새가 나는 경우가 많습니다. 2026년 럼동성은 약 480억 동 규모로 <b>2번 침전지</b> – 쓰레기와 진흙이 쑤언흐엉 호수로 흘러들기 전에 걸러 주는 작은 연못 – 를 준설하고 제방을 쌓는 사업을 시작했습니다. 그래서 상류 쪽 일부 구간에서 공사 현장을 만날 수 있습니다. 호수 수면의 쓰레기는 정기적으로 수거되고 있습니다.</p>
<p>여행자도 작은 일로 도울 수 있습니다. 쓰레기를 버리지 말고, 남은 음식을 호수에 버리지 마세요.</p>

<h2 id="t7">안전 수칙</h2>
<ul><li><b>절대 수영하지 말고, 호수 건너 수영하기 내기도 하지 마세요.</b> 호수는 깊고 물이 차가우며 바닥이 진흙입니다. 내기로 호수를 헤엄쳐 건너다 익사한 사례가 있습니다.</li>
<li>호수 주변 도로를 건널 때 조심하세요 – 비탈길에서는 차가 꽤 빠르게 달립니다.</li>
<li>저녁에는 광장과 카페 근처의 조명이 있는 구간으로 다니세요.</li>
<li>어린아이가 제방 가장자리에 가까이 가지 않도록 하세요.</li></ul>
'''

ko_faq = [
    ('쑤언흐엉 호수는 입장료가 있나요?', '없습니다. 호수는 달랏 중심가에 있으며 하루 종일 무료로 개방됩니다. 시립 꽃정원 같은 바로 옆 명소만 입장권을 판매합니다.'),
    ('쑤언흐엉 호수를 한 바퀴 걷는 데 얼마나 걸리나요?', '천천히 걸으며 사진을 찍으면 약 1.5–2시간 걸립니다. 완만한 오르막과 차도를 건너는 곳이 있으니 운동화를 신으세요.'),
    ('쑤언흐엉 호수는 언제 만들어졌나요?', '1919년 기술자 라베가 깜리 개울을 막는 둑을 쌓아 호수를 만들었고, 프랑스인들은 그랑 락이라 불렀습니다. 1953년 쑤언흐엉으로 이름이 바뀌었습니다.'),
    ('호수 이름은 시인 호쑤언흐엉에서 왔나요?', '두 가지 해석이 있습니다. 여류 시인 호쑤언흐엉을 기린다는 설과, 호수 주변 꽃과 풀의 “봄 향기”를 뜻한다는 설입니다. 확실한 결론은 없습니다.'),
    ('쑤언흐엉 호수에서 수영할 수 있나요?', '안 됩니다. 호수는 깊고 물이 차가우며 바닥이 진흙이고 수영 구역이 없습니다. 내기로 호수를 헤엄쳐 건너다 익사한 사례가 있습니다.'),
    ('쑤언흐엉 호수를 보기 가장 좋은 시간은?', '건기 이른 아침 5:30–7:00 무렵 수면에 안개가 남아 있을 때, 그리고 꾸 언덕 너머로 해가 지는 해 질 녘입니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '호수의 역사'), ('t3', '할 일'), ('t4', '호수 옆 명소'),
          ('t5', '좋은 시간대와 계절'), ('t6', '호수 정화'), ('t7', '안전 수칙')]
ko_more = [('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'), ('ga-da-lat', '달랏 기차역'),
           ('mai-anh-dao-da-lat', '달랏 벚꽃'), ('da-lat-co-gi-choi', '달랏 가볼 만한 곳')]
ko_src = list(zip(SRC, [
    'Wikipedia – Xuan Huong Lake (영어)',
    'Sai Gon Giai Phong – 달랏 침전지 준설·제방 480억 동 (2026, 베트남어)',
    'Vietnam Tourism – 럼비엔 광장과 쑤언흐엉 호수 (베트남어)',
    'VietnamPlus – 쑤언흐엉 호수 오염 배출 단속 (베트남어)',
    'VTC News – 쑤언흐엉 호수 수영 내기 익사 사고 (베트남어)',
    'VinWonders – 달랏 시립 꽃정원 (2026년 입장료, 베트남어)',
    'VinWonders – 달랏 쑤언흐엉 호수 (베트남어)']))

make('ko', SLUG, '2026-12-13',
     '달랏 쑤언흐엉 호수: 역사, 호숫가 산책, 새벽 안개 | LaDo',
     '달랏 쑤언흐엉 호수(Hồ Xuân Hương): 역사, 호수 한 바퀴 산책, 새벽 안개와 주변 명소',
     '달랏 중심에 있는 약 25ha의 쑤언흐엉 호수. 무료, 하루 종일 개방. 1919년부터의 역사, 산책로, 안개와 노을 보기 좋은 시간, 주변 명소와 안전 수칙.',
     '<b>쑤언흐엉 호수</b>는 달랏 중심가 한가운데 있는 약 25ha의 호수로, 소나무 언덕과 오래된 빌라, 비탈길에 둘러싸여 있습니다. 하루 종일 개방되며 <b>무료</b>입니다. 이른 아침 수면에 안개가 덮여 있을 때 호수를 한 바퀴 걷거나 자전거로 도는 것이 가장 좋은 방법입니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('명소', '도심 속 무료 호수: 1919년부터의 역사, 호숫가 산책, 새벽 안개와 안전 수칙.'))
