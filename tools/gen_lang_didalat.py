"""Bản tiếng Anh + tiếng Hàn của /blog/di-da-lat-bang-gi/ (dịch từ bài tiếng Việt đã kiểm chứng, 13/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'di-da-lat-bang-gi'
DATE = '2026-12-13'
SRC = [
    'https://vtcnews.vn/tu-ngay-mai-san-bay-lien-khuong-duoc-khai-thac-tro-lai-ar1035034.html',
    'https://baolamdong.vn/san-bay-lien-khuong-du-kien-khai-thac-tro-lai-tu-ngay-19-8-448164.html',
    'https://www.vietnamtourism.com/vi/di-chuyen-en-a-lat-may-bay-xe-khach-va-cac-tuyen-xe-giuong-n',
    'https://znews.vn/du-lich-da-lat-the-nao-khi-san-bay-lien-khuong-dong-cua-post1606345.html',
    'https://vinwonders.com/vi/wonderpedia/news/da-lat-co-san-bay-khong/',
]
VI = '../../../blog/'

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="t1">Quick comparison</h2>
<div class="tblwrap"><table><thead><tr><th>How to travel</th><th>Best when</th></tr></thead><tbody>
<tr><td>Fly (Lien Khuong Airport)</td><td>Coming from Hanoi, the north or central Vietnam, or short on time; about 40–50 minutes from the airport to the centre</td></tr>
<tr><td>Sleeper bus or limousine van</td><td>Coming from Ho Chi Minh City or the south on a budget; about 6–8 hours, many departures a day</td></tr>
<tr><td>Self-drive car</td><td>Families and groups who want to stop in Bao Loc or add a beach; about 5–7 hours from Ho Chi Minh City</td></tr>
<tr><td>Motorbike</td><td>Experienced riders used to mountain passes; about 8–10 hours, ride carefully</td></tr>
<tr><td>Train + bus</td><td>For the experience: train to Phan Rang or Nha Trang, then a bus up to Da Lat</td></tr>
</tbody></table></div>

<h2 id="t2">Flying: the fastest option</h2>
<p>Da Lat is served by Lien Khuong International Airport in Duc Trong. The airport closed temporarily on 4 March 2026 for runway and taxiway repairs and <b>reopened to passengers on 19 August 2026</b>. From the airport to the centre there is an airport bus, taxis and ride-hailing cars; the trip is about 30 km on the Lien Khuong – Prenn expressway and takes around 40–50 minutes. Korean travellers can also read our <a href="../../../ko/blog/dalat-direct-flight-korea/index.html">guide to direct flights from Korea to Da Lat</a> (Korean).</p>
<p class="tip">Tip: book your pickup in advance through an app so you know the price and avoid haggling in the arrivals hall.</p>

<h2 id="t3">Sleeper bus and limousine: the cheapest from Ho Chi Minh City</h2>
<p>There are many departures every day from Ho Chi Minh City, leaving from Mien Dong bus station or the bus companies' own offices and arriving at Da Lat bus station or dropping passengers in the centre. The trip takes about 6–8 hours, usually with a rest stop around Bao Loc. Take a night bus to sleep on board and arrive early in the morning. Around Tet, public holidays and in December, book a few days ahead.</p>

<h2 id="t4">Self-drive: which route?</h2>
<ul><li><b>Highway 20 over Bao Loc Pass:</b> the most familiar route, with a rest stop in <a href="{VI}bao-loc-co-gi-choi/index.html">Bao Loc</a> (Vietnamese); the pass often jams at weekends.</li>
<li><b>Expressway via Phan Thiet, then up to Da Lat:</b> good if you want to add the beach – see the <a href="{VI}lich-trinh-da-lat-mui-ne-5-ngay/index.html">Da Lat – Mui Ne itinerary</a> (Vietnamese).</li>
<li><b>Eastern North–South Expressway, then over Song Pha (Ngoan Muc) Pass:</b> a beautiful pass with many bends; you need to be a confident driver.</li></ul>
<p>Allow about 5–7 hours depending on the route and traffic. Avoid driving mountain passes after dark, in fog or in heavy rain. If you would rather rent a car in Da Lat, see <a href="../thue-xe-o-to-da-lat/index.html">car rental in Da Lat</a>.</p>

<h2 id="t5">From central and northern Vietnam</h2>
<p>From Nha Trang or Phan Rang there are buses up to Da Lat over the Khanh Le and Song Pha passes. From Hanoi (about 1,500 km) flying is really the only sensible choice; if you go by road, split the journey and stay overnight on the way.</p>

<h2 id="t6">Getting around Da Lat</h2>
<ul><li><b>Rent a motorbike:</b> flexible and cheap; only ride if you are used to steep roads – see <a href="../thue-xe-may-da-lat/index.html">motorbike rental in Da Lat</a>.</li>
<li><b>Ride-hailing and taxis:</b> convenient around the centre and for dinner.</li>
<li><b>Car with driver:</b> good for families, early-morning cloud hunting, Langbiang or Cau Dat – see <a href="../thue-xe-o-to-da-lat/index.html">car rental with driver</a> or a <a href="../tour-da-lat-1-ngay/index.html">one-day Da Lat tour</a>.</li></ul>
<p>Plan what to see: <a href="../da-lat-co-gi-choi/index.html">things to do in Da Lat</a> and the <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">3-day, 2-night itinerary</a>.</p>
'''

en_faq = [
    ('What is the cheapest way to get to Da Lat?', 'From Ho Chi Minh City and the south, a sleeper bus is usually the cheapest option; from Hanoi, a discounted flight is usually the better choice.'),
    ('How many hours from Ho Chi Minh City to Da Lat?', 'It is about 300 km: about 6–8 hours by bus, 5–7 hours self-driving and 8–10 hours by motorbike, depending on the route and traffic.'),
    ('Is Lien Khuong Airport open again?', 'Yes. It reopened on 19 August 2026 after more than five months of runway repairs.'),
    ('How far is Lien Khuong Airport from central Da Lat?', 'About 30 km, roughly 40–50 minutes on the Lien Khuong – Prenn expressway.'),
]
en_toc = [('t1', 'Quick comparison'), ('t2', 'Flying: the fastest'), ('t3', 'Sleeper bus and limousine'),
          ('t4', 'Self-drive: which route?'), ('t5', 'From central and northern Vietnam'), ('t6', 'Getting around Da Lat')]
en_more = [('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'), ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'),
           ('thue-xe-o-to-da-lat', 'Car rental in Da Lat: self-drive and with driver'), ('da-lat-co-gi-choi', 'Things to do in Da Lat'),
           ('da-lat-thang-nao-dep-nhat', 'Best time to visit Da Lat')]
en_src = list(zip(SRC, [
    'VTC News – Lien Khuong Airport reopens from 19 Aug 2026 (Vietnamese)',
    'Lam Dong newspaper – Lien Khuong Airport expected to reopen from 19 Aug (Vietnamese)',
    'Vietnam Tourism – Getting to Da Lat (Vietnamese)',
    'Znews – Travelling to Da Lat while Lien Khuong Airport is closed (Vietnamese)',
    'VinWonders – Does Da Lat have an airport? (Vietnamese)']))

make('en', SLUG, DATE,
     'How to get to Da Lat: flights, sleeper bus, self-drive | LaDo',
     'How to get to Da Lat: flights, sleeper bus or self-drive – and how long it takes',
     'How to get to Da Lat: fly into Lien Khuong Airport (reopened 19 Aug 2026, about 30 km from the centre) or take a sleeper bus from Ho Chi Minh City, about 300 km and 6–8 hours.',
     'Da Lat is about 300 km from Ho Chi Minh City: a sleeper bus takes around 6–8 hours and self-driving 5–7 hours depending on the route. From Hanoi or the north, flying makes the most sense. <b>Lien Khuong Airport reopened on 19 August 2026</b> after runway repairs and is about 30 km from the centre via the Lien Khuong – Prenn expressway.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'Flights (Lien Khuong reopened 19/8/2026), sleeper bus 6–8 h from Ho Chi Minh City, self-drive routes and getting around town.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="t1">한눈에 비교</h2>
<div class="tblwrap"><table><thead><tr><th>이동 방법</th><th>이럴 때 좋아요</th></tr></thead><tbody>
<tr><td>비행기 (리엔크엉 공항)</td><td>하노이·북부·중부에서 출발하거나 일정이 짧을 때; 공항에서 시내까지 약 40–50분</td></tr>
<tr><td>슬리핑 버스, 리무진 밴</td><td>호찌민시·남부에서 출발하고 비용을 아끼고 싶을 때; 약 6–8시간, 하루 운행편이 많음</td></tr>
<tr><td>자가용 직접 운전</td><td>가족·친구 단위, 바오록(Bảo Lộc)에 들르거나 바다와 묶고 싶을 때; 호찌민시에서 약 5–7시간</td></tr>
<tr><td>오토바이</td><td>고갯길 운전에 익숙한 사람; 약 8–10시간, 안전 주의</td></tr>
<tr><td>기차 + 버스</td><td>색다른 경험을 원할 때; 기차로 판랑 또는 나트랑까지 간 뒤 버스로 달랏까지</td></tr>
</tbody></table></div>

<h2 id="t2">비행기: 가장 빠른 방법</h2>
<p>달랏은 득쫑(Đức Trọng)에 있는 리엔크엉(Liên Khương) 국제공항을 이용합니다. 공항은 활주로·유도로 보수를 위해 2026년 3월 4일부터 임시 폐쇄되었다가 <b>2026년 8월 19일부터 다시 승객을 받고 있습니다</b>. 공항에서 시내까지는 공항버스, 택시, 차량 호출 앱을 이용할 수 있으며, 리엔크엉–쁘렌 고속도로로 약 30km, 40–50분 정도 걸립니다. 한국에서 출발한다면 <a href="../dalat-direct-flight-korea/index.html">한국–달랏 직항 안내</a>도 참고하세요.</p>
<p class="tip">팁: 앱으로 픽업 차량을 미리 예약하면 요금을 미리 알 수 있고 도착 로비에서 흥정할 필요가 없습니다.</p>

<h2 id="t3">슬리핑 버스, 리무진: 호찌민시에서 가장 저렴</h2>
<p>호찌민시에서는 매일 많은 버스가 미엔동(Miền Đông) 버스터미널이나 버스 회사 사무실에서 출발해 달랏 버스터미널에 도착하거나 시내에 승객을 내려 줍니다. 소요 시간은 약 6–8시간이며 보통 바오록 부근에서 휴식합니다. 야간 버스를 타면 차에서 자고 이른 아침에 도착합니다. 뗏(설), 공휴일, 12월에는 며칠 전에 예약하세요.</p>

<h2 id="t4">직접 운전: 어떤 길로 갈까?</h2>
<ul><li><b>바오록 고개를 넘는 20번 국도:</b> 가장 익숙한 길로, <a href="{VI}bao-loc-co-gi-choi/index.html">바오록</a>(베트남어)에서 쉬어 갈 수 있습니다. 주말에는 고개가 자주 막힙니다.</li>
<li><b>판티엣(Phan Thiết) 경유 고속도로 후 달랏으로:</b> 바다 여행과 묶고 싶을 때 좋습니다 – <a href="{VI}lich-trinh-da-lat-mui-ne-5-ngay/index.html">달랏–무이네 일정</a>(베트남어) 참고.</li>
<li><b>동부 남북 고속도로 후 송파(응오안묵) 고개:</b> 경치가 아름답지만 커브가 많아 운전이 능숙해야 합니다.</li></ul>
<p>경로와 교통 상황에 따라 약 5–7시간 걸립니다. 어두울 때, 안개가 짙거나 비가 많이 올 때는 고갯길 운전을 피하세요. 달랏 현지에서 차를 빌리려면 <a href="../thue-xe-o-to-da-lat/index.html">달랏 렌터카</a>를 참고하세요.</p>

<h2 id="t5">중부·북부에서 가는 방법</h2>
<p>나트랑이나 판랑에서는 카인레(Khánh Lê) 고개, 송파 고개를 넘어 달랏으로 가는 버스가 있습니다. 하노이(약 1,500km)에서는 사실상 비행기가 정답이며, 육로로 간다면 구간을 나누어 중간에 1박하세요.</p>

<h2 id="t6">달랏 시내 이동</h2>
<ul><li><b>오토바이 대여:</b> 자유롭고 저렴하지만 가파른 길에 익숙할 때만 타세요 – <a href="../thue-xe-may-da-lat/index.html">달랏 오토바이 대여</a>.</li>
<li><b>차량 호출 앱, 택시:</b> 시내 이동이나 저녁 식사에 편리합니다.</li>
<li><b>기사 포함 차량:</b> 가족 여행, 새벽 운해 보기, 랑비앙·껌닷 방문에 좋습니다 – <a href="../thue-xe-o-to-da-lat/index.html">기사 포함 렌터카</a> 또는 <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a>.</li></ul>
<p>갈 곳 정하기: <a href="../da-lat-co-gi-choi/index.html">달랏 볼거리·놀거리</a>, <a href="../lich-trinh-da-lat-3-ngay-2-dem/index.html">달랏 2박 3일 일정</a>.</p>
'''

ko_faq = [
    ('달랏에 가장 저렴하게 가는 방법은?', '호찌민시와 남부에서는 보통 슬리핑 버스가 가장 저렴하고, 하노이에서는 할인 항공권이 더 합리적인 경우가 많습니다.'),
    ('호찌민시에서 달랏까지 몇 시간 걸리나요?', '약 300km로, 버스 약 6–8시간, 직접 운전 약 5–7시간, 오토바이 약 8–10시간이며 경로와 교통 상황에 따라 다릅니다.'),
    ('리엔크엉 공항은 다시 운영하나요?', '네. 5개월 넘는 활주로 보수를 마치고 2026년 8월 19일부터 다시 운영하고 있습니다.'),
    ('리엔크엉 공항에서 달랏 시내까지 얼마나 먼가요?', '약 30km이며, 리엔크엉–쁘렌 고속도로로 40–50분 정도 걸립니다.'),
]
ko_toc = [('t1', '한눈에 비교'), ('t2', '비행기: 가장 빠른 방법'), ('t3', '슬리핑 버스, 리무진'),
          ('t4', '직접 운전: 어떤 길로?'), ('t5', '중부·북부에서'), ('t6', '달랏 시내 이동')]
ko_more = [('dalat-direct-flight-korea', '한국–달랏 직항 안내'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'),
           ('thue-xe-may-da-lat', '달랏 오토바이 대여'), ('thue-xe-o-to-da-lat', '달랏 렌터카: 셀프 드라이브와 기사 포함'),
           ('da-lat-co-gi-choi', '달랏 볼거리·놀거리')]
ko_src = list(zip(SRC, [
    'VTC News – 리엔크엉 공항 2026년 8월 19일 운영 재개 (베트남어)',
    '람동 신문 – 리엔크엉 공항 8월 19일 운영 재개 예정 (베트남어)',
    '베트남 관광청 – 달랏 가는 방법 (베트남어)',
    'Znews – 리엔크엉 공항 폐쇄 기간 달랏 여행 (베트남어)',
    'VinWonders – 달랏에 공항이 있나요? (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 가는 방법: 비행기, 슬리핑 버스, 직접 운전 | LaDo',
     '달랏 가는 방법: 비행기, 슬리핑 버스, 직접 운전 – 소요 시간 총정리',
     '달랏 가는 방법: 리엔크엉 공항(2026년 8월 19일 운영 재개, 시내에서 약 30km) 또는 호찌민시에서 슬리핑 버스로 약 300km, 6–8시간.',
     '달랏은 호찌민시에서 약 300km 떨어져 있습니다. 슬리핑 버스로 약 6–8시간, 직접 운전하면 경로에 따라 5–7시간 걸리며, 하노이나 북부에서는 비행기가 가장 합리적입니다. <b>리엔크엉 공항은 활주로 보수를 마치고 2026년 8월 19일부터 다시 운영</b>하고 있으며, 리엔크엉–쁘렌 고속도로로 시내까지 약 30km입니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '비행기(리엔크엉 2026.8.19 재개), 호찌민시발 슬리핑 버스 6–8시간, 운전 경로와 시내 이동.'))
