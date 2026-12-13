"""Bản tiếng Anh + tiếng Hàn của /blog/don-nam-moi-2027-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'don-nam-moi-2027-da-lat'
DATE = '2026-12-13'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, nếu chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html">%s</a>%s' % (slug, text, NOTE[lang])


SRC = [
    'https://baolamdong.vn/lam-dong-thong-nhat-khai-mac-festival-hoa-da-lat-lan-thu-xi-ngay-20-12-2026-475414.html',
    'https://baolamdong.vn/print/476046.html',
    'https://daibieunhandan.vn/festival-hoa-da-lat-lan-thu-xi-lan-toa-sac-hoa-va-am-nhac-10446236.html',
    'https://baolamdong.vn/print/415154.html',
    'https://baolamdong.vn/be-mac-festival-hoa-da-lat-lan-thu-x-khat-vong-phat-trien-doi-moi-va-vuon-len-cua-lam-dong-257399.html',
]

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = f'''<h2 id="t1">Quick facts</h2>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>New Year's Eve</td><td>Thursday evening, 31 December 2026: the "Welcome New Year 2027" art show, combined with the closing of the Flower Festival</td></tr>
<tr><td>Main venue</td><td>Lam Vien Square, Xuan Huong – Da Lat ward (on the shore of Xuan Huong Lake)</td></tr>
<tr><td>Flower spaces</td><td>Open 17 December 2026 – 3 January 2027: Da Lat Flower Garden, Da Lat College, around Xuan Huong Lake and the central streets</td></tr>
<tr><td>Holiday</td><td>New Year's Day is Friday 1 January 2027, joined to Saturday and Sunday 2–3 January</td></tr>
<tr><td>Night temperature</td><td>In previous years about 12–15°C late at night – bring a thick jacket</td></tr>
<tr><td>Fireworks</td><td>No official announcement yet for the night of 31 December 2026 – LaDo will update when there is one</td></tr>
</tbody></table></div>

<h2 id="t2">Where to see in the New Year on 31 December</h2>
<p><strong>Lam Vien Square</strong> is the liveliest spot: Lam Dong province holds the "Welcome New Year 2027" art show together with the closing ceremony of the 11th Da Lat Flower Festival on the evening of 31 December, at the same place where the festival opens on 20 December. On last year's New Year's Eve (31 December 2025), more than 20,000 locals and visitors packed the square even though it dropped to about 12°C late at night.</p>
<ul>
<li><strong>To stand near the stage:</strong> arrive in the late afternoon, have an early dinner around Da Lat Market, then walk over.</li>
<li><strong>For more space:</strong> stroll around {e('ho-xuan-huong-da-lat', 'Xuan Huong Lake')} – festival flower displays and decorations line the lake shore and the central streets.</li>
<li><strong>For food and shopping:</strong> the {e('cho-dem-da-lat', 'Da Lat night market')} is right next door, busiest around 18:00 – 22:00.</li>
</ul>

<h2 id="t3">Weather and what to wear</h2>
<p>Late December is the dry season in Da Lat, with little rain, but the nights are very cold: recent New Year's Eves recorded about 15°C (31 December 2024) and 12°C late at night (31 December 2025). If you will stand outdoors for a few hours, wear:</p>
<ul><li>A thick jacket or puffer coat, with a sweater underneath;</li><li>A scarf, wool hat and gloves;</li><li>Closed shoes and thick socks – avoid sandals and thin skirts.</li></ul>
<p>See also: {e('da-lat-thang-12', 'Da Lat in December')} and {e('da-lat-thang-1', 'Da Lat weather in January 2027')}, or the hourly forecast on the <a href="../../../thoi-tiet-da-lat/">Da Lat weather today</a> page (Vietnamese).</p>

<h2 id="t4">Getting around, parking and accommodation</h2>
<ul>
<li><strong>Stay near the centre</strong> (around Xuan Huong Lake and Da Lat Market) so you can walk to the square, with no worries about parking or traffic jams on the way back. See {e('o-dau-khi-di-da-lat', 'where to stay in Da Lat')}.</li>
<li><strong>Book rooms, bus and flight tickets early:</strong> the 1–3 January holiday falls in the Flower Festival season, so it is very busy; ask clearly about holiday surcharges.</li>
<li><strong>Vehicle rental:</strong> if you plan to visit Langbiang or Cau Dat during the holiday, book a vehicle in advance – see {e('thue-xe-da-lat', 'vehicle rental in Da Lat')}. On New Year's Eve itself, walk or take a taxi or ride-hailing car.</li>
<li><strong>Getting to Da Lat:</strong> see {e('di-da-lat-bang-gi', 'how to get to Da Lat')}.</li>
</ul>

<h2 id="t5">Itinerary for 31 December – 3 January</h2>
<ol>
<li><strong>31 December (Thursday):</strong> in the afternoon, walk the flower spaces at the {e('vuon-hoa-thanh-pho-da-lat', 'City Flower Garden')} (open 6:30 – 18:00); have dinner at the night market, then head to Lam Vien Square for the countdown.</li>
<li><strong>1 January (Friday):</strong> sleep in; in the afternoon take the southern route ({e('cap-treo-da-lat-thien-vien-truc-lam', 'cable car – Truc Lam Monastery')}, Tuyen Lam Lake).</li>
<li><strong>2 January (Saturday):</strong> get up early for {e('san-may-da-lat', 'cloud hunting')} – late December and early January are the dry season; then go to {e('nui-langbiang-da-lat', 'Langbiang Mountain')} or the {e('doi-che-cau-dat', 'Cau Dat tea hills')}.</li>
<li><strong>3 January (Sunday):</strong> the last day of the flower spaces – see the flowers once more, buy {e('dac-san-da-lat-lam-qua', 'local specialities as gifts')}, then head home.</li>
</ol>
<p>Pick more routes by the time you have in {e('lich-trinh-da-lat', 'Da Lat itineraries: half day, 1 day, 2–3 days')}.</p>

<h2 id="t6">Tips for a crowded countdown</h2>
<ol>
<li><strong>Agree on a meeting point</strong> with your group beforehand – in big crowds, phone calls may not get through.</li>
<li><strong>Watch your belongings:</strong> wear your bag in front and do not keep your wallet in a back pocket.</li>
<li><strong>Small children and older people:</strong> stay at the edge of the crowd, dress very warmly and bring a flask of warm water.</li>
<li><strong>Wait 20–30 minutes</strong> after midnight before heading back to your hotel, to avoid the crowd leaving all at once.</li>
</ol>
<p class="note">Programme details follow information from the People's Committee and the Department of Culture, Sports and Tourism of Lam Dong province published in Lam Dong newspaper (November – December 2026); exact times and whether there will be fireworks may change – check again close to the date.</p>
'''
en_faq = [
    ('Where to celebrate New Year 2027 in Da Lat?', 'At Lam Vien Square (Xuan Huong – Da Lat ward): on the evening of 31 December 2026 there is the "Welcome New Year 2027" art show combined with the closing of the 11th Da Lat Flower Festival. Xuan Huong Lake and the central streets are also decorated with flowers until 3 January 2027.'),
    ('Is it cold in Da Lat on New Year\'s Eve?', 'Yes. Recent New Year\'s Eves were about 12–15°C late at night. Wear a thick jacket, a sweater, a scarf, a wool hat, gloves and closed shoes.'),
    ('Are there fireworks in Da Lat on 31 December 2026?', 'As of 13 December 2026 there is no official announcement of fireworks for New Year\'s Eve in Da Lat. LaDo Travel will update when there is news.'),
    ('How long is the New Year holiday in Vietnam in 2027?', 'New Year\'s Day is a one-day holiday. In 2027 it falls on Friday 1 January, joined to Saturday and Sunday 2–3 January to make a 3-day break for people who work Monday to Friday.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Where to go on 31 December'), ('t3', 'Weather and what to wear'),
          ('t4', 'Getting around and accommodation'), ('t5', 'Itinerary 31 Dec – 3 Jan'), ('t6', 'Tips for the crowds')]
en_more = [('festival-hoa-da-lat-2026', 'Da Lat Flower Festival 2026'), ('lich-trinh-da-lat', 'Da Lat itineraries by time'),
           ('san-may-da-lat', 'Cloud hunting in Da Lat'), ('di-da-lat-bang-gi', 'How to get to Da Lat'),
           ('cho-dem-da-lat', 'Da Lat night market'), ('thue-xe-may-da-lat', 'Scooter rental in Da Lat')]
en_src = list(zip(SRC, [
    'Lam Dong newspaper – 11th Da Lat Flower Festival to open on 20 Dec 2026 (23 Nov 2026, Vietnamese)',
    'Lam Dong newspaper – Flower Festival 2026 programmes, New Year 2027 show on 31 Dec (26 Nov 2026, Vietnamese)',
    'Dai Bieu Nhan Dan – Press conference on the 11th Da Lat Flower Festival (4 Dec 2026, Vietnamese)',
    'Lam Dong newspaper – New Year 2026 night at Lam Vien Square (31 Dec 2025, Vietnamese)',
    'Lam Dong newspaper – Closing of the 10th Flower Festival, welcoming 2025 (31 Dec 2024, Vietnamese)']))

make('en', SLUG, DATE,
     'New Year 2027 in Da Lat: countdown venue, what to wear, itinerary | LaDo',
     'New Year 2027 in Da Lat: where to count down, what to wear, itinerary for 31 Dec – 3 Jan',
     'New Year 2027 in Da Lat: the "Welcome New Year 2027" show and Flower Festival closing on 31 Dec 2026 at Lam Vien Square; flower spaces open until 3 Jan. Nights about 12–15°C.',
     'This year, New Year\'s Eve in Da Lat coincides with the closing night of the <strong>11th Da Lat Flower Festival</strong>: the <strong>"Welcome New Year 2027"</strong> art show takes place on the evening of <strong>31 December 2026 at Lam Vien Square</strong>, by Xuan Huong Lake. The festival\'s flower spaces stay open until <strong>3 January 2027</strong>, so the New Year holiday (Friday 1 January joined to the weekend) is a chance to welcome the new year and see the flowers too.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Events', 'New Year\'s Eve show and Flower Festival closing at Lam Vien Square on 31 Dec 2026; flowers until 3 Jan. What to wear, getting around, 1–3 Jan itinerary.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = f'''<h2 id="t1">한눈에 보기</h2>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>새해 전야</td><td>2026년 12월 31일(목) 저녁: "2027 새해맞이" 예술 공연과 꽃 축제 폐막식이 함께 열림</td></tr>
<tr><td>주요 장소</td><td>럼비엔 광장(Quảng trường Lâm Viên), 쑤언흐엉 – 달랏 동(쑤언흐엉 호숫가)</td></tr>
<tr><td>꽃 전시 공간</td><td>2026년 12월 17일 – 2027년 1월 3일 운영: 달랏 꽃 정원, 달랏 전문대학, 쑤언흐엉 호수 주변, 시내 중심 거리</td></tr>
<tr><td>연휴</td><td>신정은 2027년 1월 1일(금), 1월 2–3일 토·일요일과 이어짐</td></tr>
<tr><td>밤 기온</td><td>예년 기준 늦은 밤 약 12–15°C – 두꺼운 외투 필요</td></tr>
<tr><td>불꽃놀이</td><td>2026년 12월 31일 밤에 대한 공식 발표 아직 없음 – 발표되면 LaDo가 업데이트</td></tr>
</tbody></table></div>

<h2 id="t2">12월 31일 밤 어디서 볼까?</h2>
<p><strong>럼비엔 광장</strong>이 가장 붐비고 활기찬 곳입니다. 럼동성은 12월 31일 저녁, 12월 20일 축제 개막식이 열리는 바로 그 장소에서 "2027 새해맞이" 예술 공연과 제11회 달랏 꽃 축제 폐막식을 함께 엽니다. 작년 새해 전야(2025년 12월 31일)에는 늦은 밤 기온이 약 12°C까지 내려갔는데도 2만 명이 넘는 주민과 여행자가 광장을 찾았습니다.</p>
<ul>
<li><strong>무대 가까이 서고 싶다면:</strong> 늦은 오후부터 도착해 달랏 시장 주변에서 이른 저녁을 먹고 걸어가세요.</li>
<li><strong>좀 더 여유롭게:</strong> {k('ho-xuan-huong-da-lat', '쑤언흐엉 호수')} 주변을 산책하세요 – 호숫가와 시내 거리를 따라 축제 꽃 장식이 이어집니다.</li>
<li><strong>먹거리·쇼핑:</strong> 바로 옆 {k('cho-dem-da-lat', '달랏 야시장')}, 18:00 – 22:00 무렵이 가장 붐빕니다.</li>
</ul>

<h2 id="t3">날씨와 옷차림</h2>
<p>12월 말은 달랏의 건기로 비가 적지만 밤은 매우 춥습니다. 최근 새해 전야 기온은 약 15°C(2024년 12월 31일), 늦은 밤 12°C(2025년 12월 31일)였습니다. 몇 시간 야외에 서 있으려면:</p>
<ul><li>두꺼운 외투나 패딩, 안에 스웨터;</li><li>목도리, 털모자, 장갑;</li><li>막힌 신발과 두꺼운 양말 – 샌들, 얇은 치마는 피하세요.</li></ul>
<p>함께 보기: {k('da-lat-thang-12', '12월의 달랏')}, {k('da-lat-thang-1', '2027년 1월 달랏 날씨')}, 또는 <a href="../../../thoi-tiet-da-lat/">오늘의 달랏 날씨</a>(베트남어) 페이지의 시간별 예보.</p>

<h2 id="t4">교통, 주차, 숙소</h2>
<ul>
<li><strong>시내 중심에 묵으세요</strong>(쑤언흐엉 호수, 달랏 시장 주변). 광장까지 걸어갈 수 있어 주차 걱정도, 돌아올 때 교통 체증 걱정도 없습니다. {k('o-dau-khi-di-da-lat', '달랏 숙소 지역 고르기')} 참고.</li>
<li><strong>숙소, 버스표, 항공권은 일찍 예약:</strong> 1월 1–3일 연휴는 꽃 축제 기간과 겹쳐 매우 붐빕니다. 연휴 추가 요금을 꼭 확인하세요.</li>
<li><strong>차량 렌트:</strong> 연휴에 랑비앙이나 꺼우닷에 갈 계획이라면 미리 예약하세요 – {k('thue-xe-da-lat', '달랏 차량 렌트')} 참고. 새해 전야 당일에는 걷거나 택시, 차량 호출 앱을 이용하세요.</li>
<li><strong>달랏까지 가는 길:</strong> {k('di-da-lat-bang-gi', '달랏 가는 방법')} 참고.</li>
</ul>

<h2 id="t5">12월 31일 – 1월 3일 일정</h2>
<ol>
<li><strong>12월 31일(목):</strong> 오후에 {k('vuon-hoa-thanh-pho-da-lat', '달랏 시립 꽃 정원')}(6:30 – 18:00 운영)의 꽃 전시 공간 산책, 저녁은 야시장에서 먹고 럼비엔 광장에서 카운트다운.</li>
<li><strong>1월 1일(금):</strong> 오전에는 푹 쉬고, 오후에 남쪽 코스({k('cap-treo-da-lat-thien-vien-truc-lam', '케이블카 – 쭉람 선원')}, 뚜옌럼 호수).</li>
<li><strong>1월 2일(토):</strong> 일찍 일어나 {k('san-may-da-lat', '운해 보기')} – 12월 말, 1월 초는 건기입니다. 이후 {k('nui-langbiang-da-lat', '랑비앙 산')} 또는 {k('doi-che-cau-dat', '꺼우닷 차 언덕')}.</li>
<li><strong>1월 3일(일):</strong> 꽃 전시 공간의 마지막 날 – 꽃을 한 번 더 보고 {k('dac-san-da-lat-lam-qua', '선물용 특산품')}을 산 뒤 귀가.</li>
</ol>
<p>가진 시간에 맞춘 더 많은 코스는 {k('lich-trinh-da-lat', '달랏 일정: 반나절, 1일, 2–3일')}에서 고르세요.</p>

<h2 id="t6">붐비는 카운트다운을 위한 팁</h2>
<ol>
<li><strong>일행과 만날 장소를 미리 정하세요</strong> – 사람이 많으면 전화가 잘 안 될 수 있습니다.</li>
<li><strong>소지품 주의:</strong> 가방은 앞으로 메고 지갑을 뒷주머니에 넣지 마세요.</li>
<li><strong>어린이, 어르신:</strong> 인파 가장자리에 서고, 아주 따뜻하게 입고, 따뜻한 물을 챙기세요.</li>
<li><strong>자정 후 20–30분 늦게</strong> 숙소로 출발하면 한꺼번에 빠져나가는 인파를 피할 수 있습니다.</li>
</ol>
<p class="note">행사 일정은 럼동 신문(2026년 11–12월)에 실린 럼동성 인민위원회 및 문화체육관광국 정보를 따랐습니다. 정확한 시간과 불꽃놀이 여부는 바뀔 수 있으니 날짜가 가까워지면 다시 확인하세요.</p>
'''
ko_faq = [
    ('2027년 새해를 달랏 어디서 맞이하나요?', '럼비엔 광장(쑤언흐엉 – 달랏 동)입니다. 2026년 12월 31일 저녁 "2027 새해맞이" 예술 공연과 제11회 달랏 꽃 축제 폐막식이 함께 열립니다. 쑤언흐엉 호수 주변과 시내 거리도 2027년 1월 3일까지 꽃으로 장식됩니다.'),
    ('달랏 새해 전야는 춥나요?', '네. 최근 새해 전야의 늦은 밤 기온은 약 12–15°C였습니다. 두꺼운 외투, 스웨터, 목도리, 털모자, 장갑, 막힌 신발을 준비하세요.'),
    ('2026년 12월 31일 달랏에서 불꽃놀이를 하나요?', '2026년 12월 13일 현재 달랏 새해 전야 불꽃놀이에 대한 공식 발표는 없습니다. 소식이 있으면 LaDo Travel이 업데이트합니다.'),
    ('2027년 베트남 신정 연휴는 며칠인가요?', '신정은 하루 쉬는 공휴일로, 2027년에는 1월 1일 금요일이라 1월 2–3일 토·일요일과 이어져 월–금 근무자에게는 3일 연휴가 됩니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '12월 31일 밤 어디서'), ('t3', '날씨와 옷차림'),
          ('t4', '교통과 숙소'), ('t5', '12/31 – 1/3 일정'), ('t6', '인파 대비 팁')]
ko_more = [('festival-hoa-da-lat-2026', '2026 달랏 꽃 축제'), ('lich-trinh-da-lat', '시간별 달랏 일정'),
           ('san-may-da-lat', '달랏 운해 보기'), ('di-da-lat-bang-gi', '달랏 가는 방법'),
           ('dac-san-da-lat-lam-qua', '달랏 선물용 특산품'), ('thue-xe-may-da-lat', '달랏 오토바이 렌트')]
ko_src = list(zip(SRC, [
    '럼동 신문 – 제11회 달랏 꽃 축제 2026년 12월 20일 개막 확정 (2026년 11월 23일, 베트남어)',
    '럼동 신문 – 2026 꽃 축제 프로그램, 12월 31일 2027 새해맞이 (2026년 11월 26일, 베트남어)',
    'Đại biểu Nhân dân – 제11회 달랏 꽃 축제 기자회견 (2026년 12월 4일, 베트남어)',
    '럼동 신문 – 럼비엔 광장 2026 새해맞이 밤 (2025년 12월 31일, 베트남어)',
    '럼동 신문 – 제10회 꽃 축제 폐막, 2025 새해맞이 (2024년 12월 31일, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 2027 새해맞이: 카운트다운 장소, 옷차림, 일정 | LaDo',
     '달랏에서 2027 새해맞이: 카운트다운 장소, 옷차림, 12/31 – 1/3 일정',
     '달랏 2027 새해맞이: 2026년 12월 31일 럼비엔 광장에서 "2027 새해맞이" 공연과 꽃 축제 폐막식, 꽃 전시는 1월 3일까지. 밤 기온 약 12–15°C, 옷차림과 일정.',
     '올해 달랏의 양력 새해 전야는 <strong>제11회 달랏 꽃 축제</strong> 폐막 밤과 겹칩니다. <strong>"2027 새해맞이"</strong> 예술 공연이 <strong>2026년 12월 31일 저녁 럼비엔 광장</strong>(쑤언흐엉 호숫가)에서 열립니다. 축제 꽃 전시 공간은 <strong>2027년 1월 3일</strong>까지 운영되므로, 신정 연휴(1월 1일 금요일부터 주말까지)에 새해도 맞이하고 꽃도 볼 수 있습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('행사', '2026년 12월 31일 럼비엔 광장 새해 전야 공연과 꽃 축제 폐막, 꽃 전시는 1월 3일까지. 옷차림, 교통, 1월 1–3일 일정.'))
