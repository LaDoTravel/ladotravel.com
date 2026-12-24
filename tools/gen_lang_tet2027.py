"""Bản tiếng Anh + tiếng Hàn của /blog/da-lat-tet-2027/ (dịch từ bài tiếng Việt đã kiểm chứng, cập nhật 10/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'da-lat-tet-2027'
DATE = '2026-12-24'
SRC = [
    'https://vtcnews.vn/tet-nguyen-dan-2027-la-ngay-nao-duong-lich-ar1053523.html',
    'https://hatinh.gov.vn/vi/bai-viet/tet-nguyen-dan-2027-cong-chuc-vien-chuc-duoc-nghi-7-ngay-lien-tuc',
    'https://news.laodong.vn/du-lich/tin-tuc/du-khach-den-lam-dong-dip-tet-tang-vot-doanh-thu-hon-1800-ti-dong-1658236.html',
    'https://baolamdong.vn/mung-3-tet-du-khach-do-ve-da-lat-khach-san-khu-trung-tam-kin-phong-425439.html',
    'https://mia.vn/cam-nang-du-lich/tong-hop-day-du-kinh-nghiem-di-da-lat-vao-tet-nguyen-dan-1616',
    'https://vnexpress.net/da-lat-kin-phong-cuoi-tuan-4704184.html',
    'https://baovanhoa.vn/du-lich-cuoi-nam-2026-nhung-diem-den-nao-dang-len-ngoi-dip-giang-sinh-tet-duong-lich.html',
]
VI = '../../../blog/%s/index.html'

# ---------------- ENGLISH ----------------
en_body = f'''<h2 id="m1">Key Tet 2027 dates</h2><div class="tblwrap"><table><thead><tr><th>Milestone</th><th>Calendar date</th></tr></thead><tbody>
<tr><td>Kitchen Gods day (23rd of the 12th lunar month)</td><td>Saturday 30 January 2027</td></tr>
<tr><td>Public-sector holiday starts (28th of the 12th lunar month)</td><td>Thursday 4 February 2027</td></tr>
<tr><td>Lunar New Year's Eve (29th – there is no 30th this year)</td><td>Friday evening 5 February 2027</td></tr>
<tr><td>Day 1 of the Year of the Goat (Dinh Mui)</td><td>Saturday 6 February 2027</td></tr>
<tr><td>Holiday ends (day 5)</td><td>Wednesday 10 February 2027</td></tr>
</tbody></table></div>
<p>Government employees get 7 days off in a row; private companies may choose a different schedule – check with your employer.</p>

<h2 id="m2">When to visit Da Lat around Tet?</h2><ul>
<li><strong>Before Tet (about 20 January – 3 February 2027):</strong> cherry blossoms (mai anh dao) are usually out, the streets are not yet packed and prices are gentler. This is the window LaDo Travel recommends most.</li>
<li><strong>Days 1–5 of Tet (6–10 February 2027):</strong> the busiest days. During Tet 2026, hotels in the city centre were fully booked from day 2, and some raised prices sharply.</li>
<li><strong>After day 6:</strong> crowds thin out; blossoms may still be there if they open late.</li>
</ul>

<h2 id="m3">Booking rooms and transport for Tet</h2><ul>
<li><strong>Book your room at least a month ahead</strong>, preferably with free cancellation, and screenshot the confirmed price.</li>
<li>Areas outside the centre (Tuyen Lam Lake, Trai Mat, Cau Dat) usually still have rooms and are quieter – see <a href="../o-dau-khi-di-da-lat/index.html">where to stay in Da Lat</a>.</li>
<li>Book flights and buses early: tickets into Da Lat just before Tet, and out of Da Lat just after, sell out fast. See <a href="../di-da-lat-bang-gi/index.html">how to get to Da Lat</a>.</li>
<li>Lam Dong province requires businesses to display prices and sell at the listed price; if you are overcharged, you can report it to the local authorities.</li>
</ul>

<h2 id="m4">Things to do in Da Lat at Tet</h2><ul>
<li><strong>Cherry blossoms:</strong> they usually bloom right around Lunar New Year. See <a href="../mai-anh-dao-da-lat/index.html">the 2027 cherry blossom calendar and viewing spots</a>.</li>
<li><strong>Stroll around <a href="../ho-xuan-huong-da-lat/index.html">Xuan Huong Lake</a> and Lam Vien Square</strong> with their Tet decorations.</li>
<li><strong>Flower villages <a href="{VI % 'lang-hoa-van-thanh-da-lat'}">Van Thanh</a> and <a href="{VI % 'lang-hoa-thai-phien-da-lat'}">Thai Phien</a></strong> in the days before Tet.</li>
<li><strong>New Year pagoda visits:</strong> Linh Phuoc Pagoda and <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">Truc Lam Zen Monastery</a></li>
<li><strong>Morning cloud hunting</strong> in Cau Dat – the dry season brings clear skies. See <a href="../san-may-da-lat/index.html">cloud hunting tips</a>.</li>
</ul>

<h2 id="m5">Da Lat weather at Tet</h2>
<p>Early February is still the dry season: mild sunshine and cool days, cold nights and early mornings. Pack a warm jacket, a scarf and a beanie. See also <a href="../da-lat-thang-nao-dep-nhat/index.html">the best time to visit Da Lat</a>.</p>

<h2 id="m7">Western New Year 2027 in Da Lat</h2>
<p>New Year's Day, 1 January 2027, is a Friday, so many Vietnamese get a 3-day weekend (Friday to Sunday). Because it comes more than a month before Lunar New Year, many families take a short 2–4 day Da Lat trip at this time.</p><ul>
<li><b>Events:</b> late 2026 is the season of the <a href="../festival-hoa-da-lat-2026/index.html">Da Lat Flower Festival</a>; a New Year 2027 countdown programme is planned for the evening of 31 December 2026, and Xuan Huong Lake and Lam Vien Square will be very crowded. Details: <a href="../don-nam-moi-2027-da-lat/index.html">New Year 2027 in Da Lat</a>.</li>
<li><b>Flowers:</b> the last wild sunflowers (da quy) and pink grass; a few cherry trees may start to bloom here and there.</li>
<li><b>Weather:</b> dry season, clear skies, cold mornings and nights – bring a warm jacket.</li>
<li><b>Rooms:</b> book early, as this is also the year-end peak.</li>
</ul>
'''

en_faq = [
    ('When is Tet 2027?', 'Day 1 of the Year of the Goat (Dinh Mui) is Saturday 6 February 2027; Lunar New Year\'s Eve is the evening of Friday 5 February 2027.'),
    ('How many days off are there for Tet 2027 in Vietnam?', 'Government employees get 7 days in a row, from 4 to 10 February 2027. Private companies may choose a different schedule.'),
    ('Is Da Lat crowded during Tet?', 'Very, especially on days 1–5. During Tet 2026, Lam Dong province welcomed about 1 million visitors.'),
    ('How early should I book a hotel in Da Lat for Tet?', 'At least about a month ahead, preferably a room with free cancellation.'),
    ('Are there cherry blossoms in Da Lat at Tet?', 'Usually yes: cherry blossoms open around Lunar New Year and are prettiest just before and during Tet.'),
    ('Is Da Lat cold at Tet?', 'Yes, especially early in the morning and at night; days are usually mild and sunny. Bring a warm jacket, a scarf and socks.'),
    ('What is on in Da Lat for New Year 2027 (1 January)?', '1 January 2027 is a Friday, giving a 3-day weekend; late 2026 is also the Da Lat Flower Festival season with a New Year countdown programme, plus the last wild sunflowers and pink grass.'),
]
en_toc = [('m1', 'Key Tet 2027 dates'), ('m2', 'When to visit around Tet'), ('m3', 'Booking rooms and transport'),
          ('m4', 'Things to do at Tet'), ('m5', 'Weather at Tet'), ('m7', 'Western New Year 2027')]
en_more = [('mai-anh-dao-da-lat', 'Da Lat cherry blossoms 2027'), ('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen – cherry blossom forest on Langbiang'),
           ('don-nam-moi-2027-da-lat', 'New Year 2027 in Da Lat: countdown, what to wear, 31 Dec – 3 Jan itinerary'),
           ('o-dau-khi-di-da-lat', 'Where to stay in Da Lat'), ('lich-trinh-da-lat', 'Da Lat itinerary'),
           ('da-lat-thang-nao-dep-nhat', 'Best time to visit Da Lat')]
en_src = list(zip(SRC, [
    'VTC News – When is Lunar New Year 2027 (in Vietnamese)',
    'Ha Tinh provincial portal – 7 days off for Tet 2027 for public employees (in Vietnamese)',
    'Lao Dong – Nearly 1 million visitors to Lam Dong at Tet 2026 (in Vietnamese)',
    'Lam Dong Newspaper – Central hotels fully booked at Tet (in Vietnamese)',
    'MIA.vn – Tips for visiting Da Lat at Lunar New Year (in Vietnamese)',
    'VnExpress – Cherry blossoms follow the lunar calendar (in Vietnamese)',
    'Bao Van Hoa – Year-end travel 2026: Christmas and New Year destinations (in Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat at Tet 2027: holiday dates, when to go, booking tips | LaDo',
     'Da Lat at Tet 2027 (Lunar New Year): when to go, how to book, what to do',
     'Lunar New Year (Tet) 2027 falls on 6 February; public holiday 4–10 February 2027. Tips for Da Lat at Tet: avoid peak days, book early, cherry blossoms, weather.',
     'Lunar New Year (<strong>Tet</strong>) 2027, the Year of the Goat, falls on <strong>Saturday 6 February 2027</strong>; government employees are off for 7 days in a row, from 4 to 10 February 2027. Da Lat is extremely busy at Tet: during Tet 2026 Lam Dong province welcomed about 1 million visitors and many central hotels were fully booked. If you plan to come at Tet, book early and choose dates just off the peak.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Events', 'Tet 2027 falls on 6 Feb, holiday 4–10 Feb: best days to visit, booking tips, cherry blossoms, weather and New Year 2027.'))

# ---------------- KOREAN ----------------
ko_body = f'''<h2 id="m1">2027년 뗏 주요 날짜</h2><div class="tblwrap"><table><thead><tr><th>일정</th><th>양력 날짜</th></tr></thead><tbody>
<tr><td>조왕신 날 (음력 12월 23일, Ông Công ông Táo)</td><td>2027년 1월 30일 (토)</td></tr>
<tr><td>공무원 연휴 시작 (음력 12월 28일)</td><td>2027년 2월 4일 (목)</td></tr>
<tr><td>섣달그믐 밤 (음력 12월 29일 – 올해는 30일이 없음)</td><td>2027년 2월 5일 (금) 저녁</td></tr>
<tr><td>정미년 설날 (음력 1월 1일)</td><td>2027년 2월 6일 (토)</td></tr>
<tr><td>연휴 종료 (음력 1월 5일)</td><td>2027년 2월 10일 (수)</td></tr>
</tbody></table></div>
<p>베트남 공무원은 7일 연속으로 쉬며, 민간 기업은 다른 일정을 택할 수 있습니다.</p>

<h2 id="m2">뗏 기간 달랏, 언제 가면 좋을까?</h2><ul>
<li><strong>뗏 이전 (2027년 1월 20일경 – 2월 3일):</strong> 달랏 벚꽃(마이안다오, mai anh đào)이 대개 피어 있고, 거리가 아직 붐비지 않으며 가격도 비교적 부담이 적습니다. LaDo Travel이 가장 추천하는 시기입니다.</li>
<li><strong>설날 1–5일 (2027년 2월 6–10일):</strong> 가장 붐빕니다. 2026년 뗏에는 시내 중심 호텔이 설날 2일부터 만실이었고, 일부는 요금을 크게 올렸습니다.</li>
<li><strong>설날 6일 이후:</strong> 여행객이 점차 줄고, 꽃이 늦게 피면 아직 볼 수 있습니다.</li>
</ul>

<h2 id="m3">뗏 기간 숙소 예약과 교통 팁</h2><ul>
<li><strong>숙소는 최소 한 달 전에 예약</strong>하고, 무료 취소가 가능한 곳을 고르세요. 확정된 요금은 캡처해 두세요.</li>
<li>시내에서 떨어진 지역(뚜옌럼 호수, 짜이맛, 꺼우덧)은 대개 방이 남아 있고 더 조용합니다 – <a href="../o-dau-khi-di-da-lat/index.html">달랏 숙소 지역 고르기</a> 참고.</li>
<li>항공권과 버스표도 일찍 예약하세요. 뗏 직전 달랏행, 뗏 직후 달랏 출발 표는 빨리 매진됩니다. <a href="../di-da-lat-bang-gi/index.html">달랏 가는 방법</a> 참고.</li>
<li>람동성은 업소에 가격 게시와 게시 가격대로 판매할 것을 요구합니다. 바가지를 당하면 지방 당국에 신고할 수 있습니다.</li>
</ul>

<h2 id="m4">뗏 기간 달랏에서 할 일</h2><ul>
<li><strong>벚꽃 구경:</strong> 대개 음력설 무렵에 핍니다. <a href="../mai-anh-dao-da-lat/index.html">2027년 달랏 벚꽃 시기와 명소</a> 참고.</li>
<li><strong><a href="../ho-xuan-huong-da-lat/index.html">쑤언흐엉 호수</a>와 럼비엔 광장 산책</strong> – 뗏 장식을 즐기기 좋습니다.</li>
<li><strong>꽃 마을 <a href="{VI % 'lang-hoa-van-thanh-da-lat'}">반타인(Vạn Thành)</a>, <a href="{VI % 'lang-hoa-thai-phien-da-lat'}">타이피엔(Thái Phiên)</a></strong> – 뗏 직전에 방문하기 좋습니다.</li>
<li><strong>새해 사찰 방문:</strong> 린프억 사원(chùa Linh Phước), <a href="../cap-treo-da-lat-thien-vien-truc-lam/index.html">쭉럼 선원</a></li>
<li><strong>아침 운해 구경</strong> – 꺼우덧, 건기라 하늘이 맑습니다. <a href="../san-may-da-lat/index.html">운해 구경 팁</a> 참고.</li>
</ul>

<h2 id="m5">뗏 기간 달랏 날씨</h2>
<p>2월 초는 아직 건기입니다. 낮에는 햇살이 부드럽고 선선하며, 밤과 이른 아침은 춥습니다. 두꺼운 외투, 목도리, 털모자를 챙기세요.</p>

<h2 id="m7">2027년 양력 새해의 달랏</h2>
<p>2027년 1월 1일은 금요일이라 많은 베트남인이 금–일 3일 연휴를 보냅니다. 음력설과 한 달 넘게 떨어져 있어, 이 시기에 2–4일 짧은 달랏 여행을 떠나는 가족이 많습니다.</p><ul>
<li><b>행사:</b> 2026년 말은 <a href="../festival-hoa-da-lat-2026/index.html">달랏 꽃 축제</a> 시즌으로, 2026년 12월 31일 저녁 2027년 새해맞이 프로그램이 계획되어 있어 쑤언흐엉 호수와 럼비엔 광장이 매우 붐빕니다. 자세히: <a href="../don-nam-moi-2027-da-lat/index.html">달랏에서 2027년 새해맞이</a>.</li>
<li><b>꽃:</b> 끝물의 야생 해바라기(다꾸이, dã quỳ)와 분홍 억새(cỏ hồng), 일부 지역에서는 벚꽃이 드문드문 피기 시작할 수 있습니다.</li>
<li><b>날씨:</b> 건기, 맑은 하늘, 아침과 밤은 추우니 두꺼운 외투를 챙기세요.</li>
<li><b>숙소:</b> 연말 성수기와 겹치니 일찍 예약하세요.</li>
</ul>
'''

ko_faq = [
    ('2027년 뗏(베트남 설날)은 언제인가요?', '정미년 설날(음력 1월 1일)은 2027년 2월 6일 토요일이고, 섣달그믐 밤은 2월 5일 금요일 저녁입니다.'),
    ('2027년 뗏 연휴는 며칠인가요?', '베트남 공무원은 2027년 2월 4일부터 10일까지 7일 연속으로 쉽니다. 민간 기업은 다른 일정을 택할 수 있습니다.'),
    ('뗏 기간 달랏은 붐비나요?', '매우 붐빕니다. 특히 설날 1–5일이 그렇습니다. 2026년 뗏에 람동성에는 약 100만 명이 방문했습니다.'),
    ('뗏 기간 달랏 숙소는 얼마나 미리 예약해야 하나요?', '최소 한 달 전쯤, 무료 취소가 가능한 방으로 예약하세요.'),
    ('뗏 기간에 달랏 벚꽃을 볼 수 있나요?', '대개 볼 수 있습니다. 달랏 벚꽃은 음력설 무렵에 피며, 뗏 직전과 뗏 기간에 가장 아름답습니다.'),
    ('뗏 기간 달랏은 춥나요?', '네, 특히 이른 아침과 밤에 춥습니다. 낮에는 대개 햇살이 부드럽고 쾌적합니다. 두꺼운 외투, 목도리, 양말을 챙기세요.'),
    ('2027년 양력 새해(1월 1일) 달랏에는 무엇이 있나요?', '2027년 1월 1일은 금요일이라 3일 연휴입니다. 2026년 말은 달랏 꽃 축제 시즌으로 새해맞이 프로그램이 있고, 끝물의 야생 해바라기와 분홍 억새도 볼 수 있습니다.'),
]
ko_toc = [('m1', '2027년 뗏 주요 날짜'), ('m2', '언제 가면 좋을까'), ('m3', '숙소 예약과 교통'),
          ('m4', '뗏 기간 할 일'), ('m5', '뗏 기간 날씨'), ('m7', '2027년 양력 새해')]
ko_more = [('mai-anh-dao-da-lat', '2027년 달랏 벚꽃'), ('mong-dao-nguyen-da-lat', '몽다오응우옌 – 랑비앙 벚꽃 숲'),
           ('don-nam-moi-2027-da-lat', '달랏에서 2027년 새해맞이'), ('o-dau-khi-di-da-lat', '달랏 숙소 지역 고르기'),
           ('lich-trinh-da-lat', '달랏 여행 일정'), ('di-da-lat-bang-gi', '달랏 가는 방법')]
ko_src = list(zip(SRC, [
    'VTC News – 2027년 음력설은 양력 며칠인가 (베트남어)',
    '하띤성 포털 – 2027년 뗏 공무원 7일 연휴 (베트남어)',
    '라오동 – 2026년 뗏 람동성 방문객 약 100만 명 (베트남어)',
    '람동 신문 – 뗏 기간 시내 중심 호텔 만실 (베트남어)',
    'MIA.vn – 음력설 달랏 여행 팁 (베트남어)',
    'VnExpress – 달랏 벚꽃은 음력에 맞춰 핀다 (베트남어)',
    'Bao Van Hoa – 2026년 연말 크리스마스·양력 새해 여행지 (베트남어)']))

make('ko', SLUG, DATE,
     '2027년 뗏(베트남 설날) 달랏 여행: 연휴 날짜, 시기, 숙소 예약 | LaDo',
     '2027년 뗏(베트남 설날) 달랏 여행 – 언제 가고, 어떻게 예약하고, 무엇을 할까',
     '2027년 뗏(베트남 설날)은 2월 6일, 공무원 연휴는 2월 4–10일. 뗏 기간 달랏 여행 팁: 가장 붐비는 날 피하기, 숙소 조기 예약, 벚꽃, 날씨.',
     '2027년 베트남 설날(<strong>뗏, Tết</strong>) 정미년 첫날은 <strong>2027년 2월 6일 토요일</strong>이며, 베트남 공무원은 2월 4일부터 10일까지 7일 연속으로 쉽니다. 뗏 기간 달랏은 매우 붐빕니다. 2026년 뗏에 람동성에는 약 100만 명이 방문했고 시내 중심 호텔 상당수가 만실이었습니다. 뗏에 간다면 숙소를 일찍 예약하고 가장 붐비는 날을 살짝 피하세요.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('행사', '2027년 뗏은 2월 6일, 연휴 2월 4–10일: 추천 시기, 숙소 예약 팁, 벚꽃, 날씨, 2027년 양력 새해.'))
