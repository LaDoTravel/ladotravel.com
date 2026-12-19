"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-dap-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (XE_DAP); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import XE_DAP, local, pretty

SLUG = 'thue-xe-dap-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
WEATHER = '../../../thoi-tiet-da-lat/index.html'


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


ROWS = XE_DAP
AREA = {
    'en': {'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat', 'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동', 'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'C9bikes – Dalat bicycle rental & Tours': 'Bicycles by the hour, day or week; bike tours',
        'Lá Station – Cho thuê xe đạp Đà Lạt': 'Sports bikes; open mornings and early evenings',
        'Thuê xe đạp Đà Lạt': 'Open 7:00–19:00',
        'Dalat Mountain Bike rental': 'Mountain bikes; also rents motorbikes and cars',
    },
    'ko': {
        'C9bikes – Dalat bicycle rental & Tours': '시간·일·주 단위 자전거 대여; 자전거 투어',
        'Lá Station – Cho thuê xe đạp Đà Lạt': '스포츠 자전거; 아침과 이른 저녁 영업',
        'Thuê xe đạp Đà Lạt': '영업 7:00–19:00',
        'Dalat Mountain Bike rental': '산악자전거; 오토바이·자동차도 대여',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October 2026); stars and review counts are left by customers. '
           'Call to ask about prices, bike types and availability, and check the bike before you ride. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '전화로 요금, 자전거 종류, 대여 가능 여부를 묻고, 타기 전에 자전거를 점검하세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows):
    h = HEAD[lang]
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % h]
    for name, desc, addr, ph, star, n in rows:
        q = html.escape(name + ' ' + (addr if 'Đà Lạt' in addr else addr + ' Đà Lạt'), quote=True)
        maps = 'https://www.google.com/maps/search/' + re.sub(r'\s+', '+', q)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(DESC[lang][name]), html.escape(AREA[lang][addr]), contact, maps,
                      star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    out.append(NOTE[lang])
    return '\n'.join(out)


SRC_URLS = ['https://www.decathlon.vn/blog/thue-xe-dap-da-lat/',
            'https://letsflytravel.vn/di-chuyen-noi-thanh-da-lat',
            'https://www.vietnamtourism.com/vi/quang-truong-lam-vien-va-ho-xuan-huong-o-a-lat-huong-dan-ay',
            'https://www.vietnamtourism.com/vi/rent/da-lat',
            'https://bikesbooking.com/en/rent-a-bicycle-in-Da-Lat',
            'https://magpie.travel/things-to-do/crazy-8-mountain-bike-tour-from-dalat/111530a7-bd53-438b-969b-c09924cbc941']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle hire in Da Lat – every option compared') + '. See also: ' + e('thue-xe-khong-can-bang-lai-da-lat', 'getting around without a licence') + ', ' + e('thue-xe-may-da-lat', 'motorbike rental in Da Lat') + ', ' + e('thue-xe-dien-da-lat', 'electric vehicle hire in Da Lat') + '''.</p>
<h2 id="t1">Da Lat bicycle rental prices 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Bike type / where</th><th>Reference price</th><th>Source</th></tr></thead><tbody>
<tr><td>Single bike at the stands around Xuan Huong Lake</td><td>About 30,000–50,000 VND/hour</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Tandem bike around Xuan Huong Lake</td><td>About 60,000–80,000 VND/hour</td><td>Let's Fly Travel (8/2026)</td></tr>
<tr><td>Sports bike – C9bikes</td><td>50,000 VND/2 hours · 70,000 VND/4 hours · 120,000 VND/6 hours · 150,000 VND/day</td><td>Decathlon (updated 1/2026)</td></tr>
<tr><td>Mountain bike – Dalat Mountain Bike Rental</td><td>60,000 VND/2 hours · 120,000 VND/day (price for Vietnamese customers)</td><td>Decathlon (updated 1/2026)</td></tr>
<tr><td>Ordinary city bike, by the day</td><td>About 70,000–90,000 VND/day in low season, 100,000–150,000 VND/day in high season</td><td>Bikesbooking</td></tr>
<tr><td>E-assist bike, full-suspension mountain bike</td><td>About 150,000–250,000 VND/day</td><td>Bikesbooking</td></tr>
</tbody></table></div>
<p class="note">Prices are compiled from the sources in the table and are for reference only – ask the shop again before you rent. In high season (about November to April, especially late December, January and Tet) prices are often higher and good bikes go early.</p>
<ul><li><strong>A 1–2 hour ride around the lake:</strong> renting at a lakeside stand is easiest; you pay by the hour.</li>
<li><strong>Half a day to a full day:</strong> rent from a bike shop (list <a href="#t8">at the end</a>) – multi-gear sports bikes with good brakes make hills much easier than city bikes.</li>
<li><strong>Several days:</strong> some places rent by the week – call for a price.</li></ul>

<h2 id="t2">Tandem bikes around Xuan Huong Lake</h2>
<p>Tandem bikes (two seats, two sets of pedals) are a favourite with couples at ''' + e('ho-xuan-huong-da-lat', 'Xuan Huong Lake') + '''. The stands around the lake rent single and tandem bikes by the hour. One lap of the lake is about <strong>5 km</strong> and takes about <strong>25–30 minutes</strong> at an easy pace (about 1 hour 15 minutes on foot) – one hour is enough for a lap with photo stops.</p>
<ul><li><strong>Best time:</strong> early morning, when mist is still on the water and the roads are quiet; or late afternoon before heading to the ''' + e('cho-dem-da-lat', 'Da Lat night market') + '''.</li>
<li><strong>The road:</strong> the lakeside road is fairly flat compared with the rest of the city, but there are still motorbikes and cars – keep to the right edge and don't ride two or three abreast.</li>
<li><strong>Tandems are harder to brake and turn than single bikes:</strong> the front rider steers and brakes, the back rider only pedals; try a short stretch before joining the main road.</li>
<li>To cycle among pines and flowers away from motorbikes: ''' + e('the-florest-hoa-trong-rung-da-lat', 'The Florest – Hoa Trong Rung') + ''' in Ta Nung offers bikes inside the park, about 20,000 VND/15 minutes (Decathlon, 1/2026).</li></ul>

<h2 id="t3">Routes for every fitness level</h2>
<div class="tblwrap"><table><thead><tr><th>Route</th><th>Difficulty</th><th>Suggestion</th></tr></thead><tbody>
<tr><td>Lap of Xuan Huong Lake (about 5 km)</td><td>Easy – fairly flat</td><td>Fine for everyone, tandems included; passes Lam Vien Square and the ''' + e('vuon-hoa-thanh-pho-da-lat', 'City Flower Garden') + '''</td></tr>
<tr><td>Lake – Tran Phu and Le Dai Hanh streets – Da Lat market area</td><td>Easy to moderate, a few short climbs</td><td>Combine with breakfast and coffee in town; walk the bike up steep bits if tired</td></tr>
<tr><td>Xuan Huong Lake – ''' + e('ga-da-lat', 'Da Lat railway station') + ''' (about 1 km)</td><td>Moderate – some hills</td><td>Visit the old station, then return to the lake</td></tr>
<tr><td>Out to ''' + e('thung-lung-tinh-yeu-doi-mong-mo', 'the Valley of Love') + ' or ' + e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake') + '''</td><td>Hard – long climbs, roads shared with cars</td><td>Only for riders used to mountain roads on multi-gear sports bikes; beginners should join a tour with a support vehicle</td></tr>
<tr><td>Dirt roads and pine forest outside town (tour routes)</td><td>Hard – rough terrain, trails</td><td>Go with a guided tour (see <a href="#t5">bike tours</a>)</td></tr>
</tbody></table></div>
<p class="note">Suggested flat stretches: around the lake, Tran Phu, Le Dai Hanh and the night market area (Let's Fly Travel, 8/2026). Lake lap distance and riding time from Vietnamtourism (updated 11/2026).</p>

<h2 id="t4">Electric bike rental</h2>
<p>E-bikes and pedal-assist bikes make hills far less tiring. Few shops have them ready, so call ahead. According to Decathlon (1/2026), one place renting e-bikes on Nguyen Tu Luc street charges from about 35,000 VND/hour; pedal-assist bikes by the day cost about 150,000–250,000 VND (Bikesbooking).</p>
<ul><li><strong>Wear a helmet</strong> on an e-bike – it is compulsory.</li>
<li>The battery drains fast on long climbs and with heavy loads; charge fully and ask how far the bike can go before a long ride.</li>
<li>E-bikes need no licence. For electric scooters or a VF3 electric car, see ''' + e('thue-xe-dien-da-lat', 'electric vehicle hire in Da Lat') + ''' (electric cars still need a car licence).</li></ul>

<h2 id="t5">Mountain bike tours</h2>
<p>Da Lat has many mountain bike tours through pine forests, dirt roads and villages around the city. Tours usually include the bike, helmet, guide, drinking water and hotel transfers. For example:</p>
<ul><li><strong>The "Crazy 8" route</strong> by Phat Tire Ventures: about 37 km, 4–5 hours, on dirt roads and narrow trails, climbing from about 1,500 m to about 1,650 m; includes guide, bike, helmet, gloves, picnic lunch, forest permit and hotel transfers (according to the booking site Magpie).</li>
<li><strong>North Da Lat</strong>, about 22 km with climbs and views of the Langbiang range; a pine forest route of about 33 km; and multi-day rides from Da Lat down to Mui Ne or Nha Trang (Decathlon, 1/2026).</li>
<li>C9bikes also runs bike tours around Da Lat (see the <a href="#t8">list</a>).</li></ul>
<p>Tour prices vary by route, group size and bike type – ask the operator directly. Off-road routes need good fitness and cycling experience; beginners should choose a short route or a tour with a support vehicle. For something gentler, see ''' + e('tour-da-lat-1-ngay', 'Da Lat day tours') + '''.</p>

<h2 id="t6">Documents, deposit and checking the bike</h2>
<ul><li><strong>Documents:</strong> hourly rental at the lakeside stands is usually simple; day rental at a shop may require an ID card. According to Decathlon (1/2026), C9bikes asks for ID and a 1,500,000 VND deposit – ask about the deposit and how it is refunded when you call.</li>
<li><strong>Check before you ride:</strong> front and rear brakes, tyres, chain, lights (if riding at night), and saddle height. Photograph the bike when you collect it to avoid disputes over scratches.</li>
<li><strong>Ask clearly:</strong> return time, return point, and whether a lock, helmet and raincoat are included.</li></ul>

<h2 id="t7">Tips for cycling in Da Lat</h2>
<ul><li><strong>Don't judge by the map:</strong> 3 km in Da Lat can mean 3 km of hills. Getting off and walking up long climbs is normal.</li>
<li><strong>Going downhill:</strong> apply both brakes evenly and early, don't freewheel; slow down more when roads are wet.</li>
<li><strong>Weather:</strong> in the rainy season (about May–October) it often rains in the afternoon – ride in the morning. Early mornings are cold, so wear a light jacket and gloves. See the <a href="''' + WEATHER + '''">Da Lat 14-day weather forecast</a>''' + VI_NOTE['en'] + '''.</li>
<li><strong>At night:</strong> you need front and rear lights or a reflective vest; many stretches around the lake are quite dark.</li>
<li><strong>Small children and older people:</strong> stick to the lake lap. For farther sights (waterfalls, tea hills, ''' + e('san-may-da-lat', 'cloud hunting') + ') take a ' + e('thue-xe-o-to-da-lat', 'car with driver') + ''' or a tour.</li></ul>

<h2 id="t8">Where to rent a bicycle in Da Lat</h2>
<p>Bike shops listed on Google Maps (surveyed 10/2026). Call ahead about prices, bike types and availability – especially at weekends, holidays and Tet. For hourly tandem rental, go straight to the stands around Xuan Huong Lake.</p>
''' + table('en', ROWS) + '''
<p>In addition, according to Decathlon (1/2026), mountain bike tour operators include <strong>Phat Tire Ventures</strong> (109 Nguyen Van Troi, 0927 798 937) and <strong>Dalat Adventure Tours</strong> (224/1 Yersin, 0984 837 128) – LaDo has not yet checked these two on Google Maps. Search Google Maps for "Dalat bicycle rental", "Xuan Huong Lake tandem bike" or "Dalat bike tour" to find more.</p>
'''

en_faq = [
    ('How much does it cost to rent a bicycle in Da Lat?', '2026 reference prices: a single bike at the stands around Xuan Huong Lake is about 30,000–50,000 VND/hour; a sports bike from a shop is about 120,000–150,000 VND/day (e.g. C9bikes 50,000 VND/2 hours, 150,000 VND/day according to Decathlon, 1/2026); an e-assist bike is about 150,000–250,000 VND/day.'),
    ('How much is a tandem bike at Xuan Huong Lake?', "About 60,000–80,000 VND/hour (Let's Fly Travel, 8/2026), rented at the lakeside stands. One lap of the lake is about 5 km and takes about 25–30 minutes at an easy pace."),
    ('Where can I rent a bicycle in Da Lat?', 'By the hour at the stands around Xuan Huong Lake; by the day or week at bike shops such as C9bikes, Lá Station, Thuê xe đạp Đà Lạt (Ho Tung Mau street) and Dalat Mountain Bike Rental – this guide has a table with phone numbers and Google Maps ratings.'),
    ('Is cycling in Da Lat tiring?', 'Around Xuan Huong Lake and a few streets in town (Tran Phu, Le Dai Hanh) it is quite easy. Outside the centre there are long climbs, suited only to experienced riders on multi-gear sports bikes; beginners should rent an e-bike or join a tour with a support vehicle.'),
    ('Do I need to pay a deposit to rent a bicycle?', 'It depends. Hourly rental at lakeside stands is usually simple; day rental at a shop may need an ID card and a deposit – for example C9bikes asks for a 1,500,000 VND deposit according to Decathlon (1/2026).'),
    ('Are there bike tours in Da Lat?', 'Yes. Several operators run mountain bike tours through pine forests and dirt roads, for example a route of about 37 km in 4–5 hours including bike, helmet, guide and hotel transfers; there are also multi-day rides from Da Lat down to Mui Ne and Nha Trang. Prices depend on the route – ask the operator directly.'),
    ('Do I need a licence for an e-bike in Da Lat?', 'No licence is needed, but you must wear a helmet. Larger electric scooters and electric cars do need a licence.'),
]
en_toc = [('t1', 'Bicycle rental prices 2026'), ('t2', 'Tandem bikes around Xuan Huong Lake'), ('t3', 'Routes for every fitness level'),
          ('t4', 'Electric bike rental'), ('t5', 'Mountain bike tours'), ('t6', 'Documents, deposit and checking the bike'),
          ('t7', 'Tips for cycling in Da Lat'), ('t8', 'Where to rent a bicycle')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option, prices, where to hire'), ('thue-xe-khong-can-bang-lai-da-lat', 'Getting around Da Lat without a licence'),
           ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat: prices, paperwork, licence'), ('thue-xe-dien-da-lat', 'Electric vehicle hire in Da Lat'),
           ('ho-xuan-huong-da-lat', 'Xuan Huong Lake, Da Lat'), ('tour-da-lat-1-ngay', 'Da Lat day tours')]
en_src = list(zip(SRC_URLS, [
    'Decathlon – Bicycle rental spots in Da Lat (published 8/2025, updated 1/2026, Vietnamese)',
    "Let's Fly Travel – Getting around Da Lat: motorbikes, taxis, bicycles (8/2026, Vietnamese)",
    'Vietnamtourism – Lam Vien Square and Xuan Huong Lake (updated 11/2026, Vietnamese)',
    'Vietnamtourism – Da Lat vehicle rental directory (Google Maps survey 21/10/2026, Vietnamese)',
    'Bikesbooking – Rent a bicycle in Da Lat (seasonal prices)',
    'Magpie – Crazy 8 Mountain Bike Tour from Dalat (Phat Tire Ventures)']))

make('en', SLUG, DATE,
     'Da Lat bicycle rental 2026: prices, Xuan Huong Lake tandem bikes, where to rent | LaDo',
     'Da Lat bicycle rental 2026 – hourly prices, tandem bikes around Xuan Huong Lake, e-bikes, bike tours and where to rent',
     'Da Lat bicycle rental 2026: single bikes around Xuan Huong Lake about 30,000–50,000 VND/hour, tandems about 60,000–80,000 VND/hour, sports bikes about 120,000–150,000 VND/day; flat routes, e-bikes, mountain bike tours, deposits – plus shops to call directly.',
     '<strong>Renting a bicycle in Da Lat</strong> is the gentlest way to explore <strong>Xuan Huong Lake</strong> early in the morning or in the evening – no licence, no fuel, '
     'and only a few tens of thousands of dong an hour. But Da Lat is a hilly city: leave the lake area and the long climbs begin. '
     'This guide gathers 2026 rental prices by the hour and the day, tandem bikes, e-bikes, routes for different fitness levels, mountain bike tours and a list of shops you can call directly.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Single bikes around Xuan Huong Lake about 30,000–50,000 VND/hour, tandems about 60,000–80,000 VND/hour, sports bikes about 150,000 VND/day; flat routes, e-bikes, mountain bike tours – plus shops to call directly.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리 – 모든 탈것 비교') + ' 시리즈의 글입니다. 함께 보기: ' + k('thue-xe-khong-can-bang-lai-da-lat', '면허 없이 다니기') + ', ' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + ', ' + k('thue-xe-dien-da-lat', '달랏 전기차 대여') + '''.</p>
<h2 id="t1">2026년 달랏 자전거 대여 요금</h2>
<div class="tblwrap"><table><thead><tr><th>자전거 종류 / 대여처</th><th>참고 요금</th><th>출처</th></tr></thead><tbody>
<tr><td>쑤언흐엉 호수 주변 대여소의 1인용 자전거</td><td>시간당 약 30,000–50,000동</td><td>Let's Fly Travel (2026/8)</td></tr>
<tr><td>쑤언흐엉 호수 2인용(탠덤) 자전거</td><td>시간당 약 60,000–80,000동</td><td>Let's Fly Travel (2026/8)</td></tr>
<tr><td>스포츠 자전거 – C9bikes</td><td>2시간 50,000동 · 4시간 70,000동 · 6시간 120,000동 · 하루 150,000동</td><td>Decathlon (2026/1 업데이트)</td></tr>
<tr><td>산악자전거 – Dalat Mountain Bike Rental</td><td>2시간 60,000동 · 하루 120,000동 (베트남인 고객 요금)</td><td>Decathlon (2026/1 업데이트)</td></tr>
<tr><td>일반 시티 자전거, 하루 대여</td><td>비수기 하루 약 70,000–90,000동, 성수기 하루 100,000–150,000동</td><td>Bikesbooking</td></tr>
<tr><td>전기 보조 자전거, 풀서스펜션 산악자전거</td><td>하루 약 150,000–250,000동</td><td>Bikesbooking</td></tr>
</tbody></table></div>
<p class="note">요금은 표에 적은 출처를 모은 참고용입니다. 빌리기 전에 가게에 다시 물어보세요. 성수기(약 11월–4월, 특히 12월 말, 1월, 뗏)에는 요금이 오르고 좋은 자전거는 일찍 나갑니다.</p>
<ul><li><strong>호수 주변 1–2시간 산책:</strong> 호숫가 대여소에서 바로 빌려 시간 단위로 내는 것이 가장 편합니다.</li>
<li><strong>반나절–하루:</strong> 자전거 가게에서 빌리세요(<a href="#t8">글 끝</a> 목록). 기어가 많고 브레이크가 좋은 스포츠 자전거가 시티 자전거보다 오르막이 훨씬 수월합니다.</li>
<li><strong>며칠 대여:</strong> 주 단위로 빌려 주는 곳도 있으니 전화로 요금을 물어보세요.</li></ul>

<h2 id="t2">쑤언흐엉 호수 2인용 자전거</h2>
<p>2인용 자전거(안장 둘, 페달 둘)는 ''' + k('ho-xuan-huong-da-lat', '쑤언흐엉 호수(Hồ Xuân Hương)') + '''에서 커플들이 즐겨 타는 탈것입니다. 호수 주변 대여소에서 1인용과 2인용을 시간 단위로 빌려 줍니다. 호수 한 바퀴는 약 <strong>5km</strong>로, 천천히 달리면 약 <strong>25–30분</strong>(걸으면 약 1시간 15분) 걸립니다. 1시간이면 사진 찍으며 한 바퀴 돌기에 충분합니다.</p>
<ul><li><strong>좋은 시간:</strong> 호수에 안개가 남아 있고 길이 한산한 이른 아침, 또는 ''' + k('cho-dem-da-lat', '달랏 야시장') + '''에 가기 전 늦은 오후.</li>
<li><strong>도로:</strong> 호숫가 길은 시내 다른 곳보다 비교적 평탄하지만 오토바이와 자동차가 다닙니다. 오른쪽 가장자리로 다니고 두세 대가 나란히 달리지 마세요.</li>
<li><strong>2인용은 1인용보다 제동과 회전이 어렵습니다:</strong> 앞사람이 핸들과 브레이크를 맡고 뒷사람은 페달만 밟습니다. 큰길에 나가기 전에 짧은 구간에서 연습하세요.</li>
<li>오토바이 없이 소나무와 꽃 사이를 달리고 싶다면: 따눙의 ''' + k('the-florest-hoa-trong-rung-da-lat', '더 플로레스트(The Florest – Hoa Trong Rừng)') + '''에서 단지 안 자전거를 15분 약 20,000동에 빌려 줍니다(Decathlon, 2026/1).</li></ul>

<h2 id="t3">체력별 자전거 코스</h2>
<div class="tblwrap"><table><thead><tr><th>코스</th><th>난이도</th><th>제안</th></tr></thead><tbody>
<tr><td>쑤언흐엉 호수 한 바퀴(약 5km)</td><td>쉬움 – 비교적 평탄</td><td>2인용 자전거 포함 누구나 가능; 람비엔 광장, ''' + k('vuon-hoa-thanh-pho-da-lat', '달랏 시립 꽃 정원') + ''' 경유</td></tr>
<tr><td>호수 – 쩐푸(Trần Phú)·레다이하인(Lê Đại Hành) 거리 – 달랏 시장 일대</td><td>쉬움–보통, 짧은 오르막 몇 곳</td><td>시내에서 아침 식사, 커피와 함께; 힘들면 오르막은 끌고 걷기</td></tr>
<tr><td>쑤언흐엉 호수 – ''' + k('ga-da-lat', '달랏 기차역') + ''' (약 1km)</td><td>보통 – 오르막 있음</td><td>옛 기차역을 둘러보고 호수로 돌아오기</td></tr>
<tr><td>''' + k('thung-lung-tinh-yeu-doi-mong-mo', '사랑의 계곡') + ', ' + k('ho-tuyen-lam-da-lat', '뚜옌럼 호수') + '''까지</td><td>어려움 – 긴 오르막, 자동차와 같은 도로</td><td>산길에 익숙하고 다단 기어 스포츠 자전거를 탄 분만; 초보자는 지원 차량이 따르는 투어 추천</td></tr>
<tr><td>교외 흙길과 소나무 숲(투어 코스)</td><td>어려움 – 험한 지형, 오솔길</td><td>가이드 투어로(<a href="#t5">자전거 투어</a> 참고)</td></tr>
</tbody></table></div>
<p class="note">평탄한 구간 추천: 호수 주변, 쩐푸, 레다이하인 거리, 야시장 일대(Let's Fly Travel, 2026/8). 호수 둘레와 소요 시간은 Vietnamtourism(2026/11 업데이트) 기준입니다.</p>

<h2 id="t4">전기 자전거 대여</h2>
<p>전기 자전거나 전기 보조 자전거를 타면 오르막이 훨씬 덜 힘듭니다. 갖춘 가게가 많지 않으니 미리 전화하세요. Decathlon(2026/1)에 따르면 응우옌뜨륵(Nguyên Tử Lực) 거리의 한 곳은 시간당 약 35,000동부터 전기 자전거를 빌려 주고, 전기 보조 자전거 하루 대여는 약 150,000–250,000동입니다(Bikesbooking).</p>
<ul><li>전기 자전거를 탈 때는 <strong>헬멧을 꼭 쓰세요</strong>. 의무 사항입니다.</li>
<li>긴 오르막이나 짐이 무거우면 배터리가 빨리 닳습니다. 완충하고, 멀리 가기 전에 주행 가능 거리를 물어보세요.</li>
<li>전기 자전거는 면허가 필요 없습니다. 전기 오토바이나 VF3 전기차는 ''' + k('thue-xe-dien-da-lat', '달랏 전기차 대여') + ''' 글을 보세요(전기차는 자동차 면허가 필요합니다).</li></ul>

<h2 id="t5">산악자전거 투어</h2>
<p>달랏에는 시 주변 소나무 숲, 흙길, 마을을 달리는 산악자전거 투어가 많습니다. 보통 자전거, 헬멧, 가이드, 식수, 호텔 픽업이 포함됩니다. 예를 들면:</p>
<ul><li>Phat Tire Ventures의 <strong>"Crazy 8" 코스</strong>: 약 37km, 4–5시간, 흙길과 좁은 오솔길, 해발 약 1,500m에서 약 1,650m까지 오름; 가이드, 자전거, 헬멧, 장갑, 피크닉 점심, 산림 출입 허가, 호텔 픽업 포함(예약 사이트 Magpie 기준).</li>
<li>랑비앙 산맥이 보이는 오르막이 있는 약 22km의 <strong>북부 달랏</strong> 코스, 약 33km 소나무 숲 코스, 그리고 달랏에서 무이네나 나트랑까지 내려가는 며칠짜리 투어(Decathlon, 2026/1).</li>
<li>C9bikes도 달랏 주변 자전거 투어를 운영합니다(<a href="#t8">목록</a> 참고).</li></ul>
<p>투어 요금은 코스, 인원, 자전거 종류에 따라 다르니 업체에 직접 물어보세요. 오프로드 코스는 체력과 자전거 경험이 필요합니다. 초보자는 짧은 코스나 지원 차량이 따르는 투어를 고르세요. 좀 더 가벼운 일정은 ''' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''를 참고하세요.</p>

<h2 id="t6">서류, 보증금, 자전거 점검</h2>
<ul><li><strong>서류:</strong> 호숫가 대여소의 시간 대여는 보통 간단합니다. 가게에서 하루 빌릴 때는 신분증을 요구할 수 있습니다. Decathlon(2026/1)에 따르면 C9bikes는 신분증과 보증금 1,500,000동을 받습니다. 전화할 때 보증금 액수와 환불 방법을 물어보세요.</li>
<li><strong>출발 전 점검:</strong> 앞뒤 브레이크, 타이어, 체인, 라이트(밤에 탈 경우), 안장 높이. 받을 때 자전거 사진을 찍어 두면 흠집 분쟁을 막을 수 있습니다.</li>
<li><strong>꼭 물어볼 것:</strong> 반납 시간, 반납 장소, 자물쇠·헬멧·우비 포함 여부.</li></ul>

<h2 id="t7">달랏 자전거 여행 팁</h2>
<ul><li><strong>지도만 보고 판단하지 마세요:</strong> 달랏의 3km는 3km 내내 오르막일 수 있습니다. 긴 오르막에서 내려서 끌고 걷는 것은 흔한 일입니다.</li>
<li><strong>내리막:</strong> 일찍부터 양쪽 브레이크를 고르게 잡고, 그냥 내려가지 마세요. 비가 오면 길이 미끄러우니 더 감속하세요.</li>
<li><strong>날씨:</strong> 우기(약 5–10월)에는 오후에 비가 잦으니 오전에 타세요. 이른 아침은 추우니 얇은 겉옷과 장갑을 챙기세요. <a href="''' + WEATHER + '''">달랏 14일 날씨</a>''' + VI_NOTE['ko'] + '''를 참고하세요.</li>
<li><strong>밤에:</strong> 앞뒤 라이트나 반사 조끼가 있어야 합니다. 호수 주변에도 꽤 어두운 구간이 많습니다.</li>
<li><strong>어린이, 어르신:</strong> 호수 한 바퀴만 추천합니다. 먼 곳(폭포, 차밭, ''' + k('san-may-da-lat', '운해 감상') + ')은 ' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + '''이나 투어를 이용하세요.</li></ul>

<h2 id="t8">달랏 자전거 대여처</h2>
<p>구글 지도에 등록된 자전거 가게입니다(2026/10 조사). 요금, 자전거 종류, 대여 가능 여부를 미리 전화로 물어보세요. 특히 주말, 공휴일, 뗏에는 꼭 확인하세요. 2인용 자전거를 시간 단위로 빌리려면 쑤언흐엉 호숫가 대여소로 바로 가면 됩니다.</p>
''' + table('ko', ROWS) + '''
<p>또한 Decathlon(2026/1)에 따르면 산악자전거 투어 업체로 <strong>Phat Tire Ventures</strong>(109 Nguyễn Văn Trỗi, 0927 798 937)와 <strong>Dalat Adventure Tours</strong>(224/1 Yersin, 0984 837 128)가 있습니다. LaDo는 이 두 곳의 구글 지도 정보를 아직 확인하지 않았습니다. 구글 지도에서 "Dalat bicycle rental", "Dalat bike tour", "thuê xe đạp Đà Lạt"로 검색하면 더 찾을 수 있습니다.</p>
'''

ko_faq = [
    ('달랏 자전거 대여 요금은 얼마인가요?', '2026년 참고: 쑤언흐엉 호수 주변 대여소 1인용 자전거 시간당 약 30,000–50,000동, 가게의 스포츠 자전거 하루 약 120,000–150,000동(예: C9bikes 2시간 50,000동, 하루 150,000동, Decathlon 2026/1 기준), 전기 보조 자전거 하루 약 150,000–250,000동입니다.'),
    ('쑤언흐엉 호수 2인용 자전거는 얼마인가요?', "시간당 약 60,000–80,000동(Let's Fly Travel, 2026/8)이며 호숫가 대여소에서 빌립니다. 호수 한 바퀴는 약 5km, 천천히 달리면 약 25–30분 걸립니다."),
    ('달랏에서 자전거는 어디서 빌리나요?', '시간 단위는 쑤언흐엉 호수 주변 대여소에서, 하루나 주 단위는 C9bikes, Lá Station, Thuê xe đạp Đà Lạt(호뚱머우 거리), Dalat Mountain Bike Rental 같은 자전거 가게에서 빌립니다. 이 글에 전화번호와 구글 지도 별점 표가 있습니다.'),
    ('달랏에서 자전거 타기 힘든가요?', '쑤언흐엉 호수 주변과 시내 일부 거리(쩐푸, 레다이하인)는 꽤 쉽습니다. 시내를 벗어나면 긴 오르막이라 다단 기어 스포츠 자전거에 익숙한 분께만 맞습니다. 초보자는 전기 자전거를 빌리거나 지원 차량이 따르는 투어를 이용하세요.'),
    ('자전거를 빌릴 때 보증금이 필요한가요?', '곳에 따라 다릅니다. 호숫가 대여소 시간 대여는 보통 간단하고, 가게에서 하루 빌릴 때는 신분증과 보증금이 필요할 수 있습니다. 예를 들어 Decathlon(2026/1)에 따르면 C9bikes는 보증금 1,500,000동을 받습니다.'),
    ('달랏에 자전거 투어가 있나요?', '있습니다. 여러 업체가 소나무 숲과 흙길을 달리는 산악자전거 투어를 운영합니다. 예를 들어 약 37km, 4–5시간 코스에 자전거, 헬멧, 가이드, 호텔 픽업이 포함됩니다. 달랏에서 무이네, 나트랑까지 며칠간 달리는 투어도 있습니다. 요금은 코스에 따라 다르니 업체에 직접 물어보세요.'),
    ('달랏에서 전기 자전거를 타려면 면허가 필요한가요?', '면허는 필요 없지만 헬멧은 꼭 써야 합니다. 큰 전기 오토바이와 전기차는 면허가 필요합니다.'),
]
ko_toc = [('t1', '2026년 자전거 대여 요금'), ('t2', '쑤언흐엉 호수 2인용 자전거'), ('t3', '체력별 자전거 코스'),
          ('t4', '전기 자전거 대여'), ('t5', '산악자전거 투어'), ('t6', '서류, 보증금, 자전거 점검'),
          ('t7', '달랏 자전거 여행 팁'), ('t8', '자전거 대여처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리: 종류, 요금, 대여처'), ('thue-xe-khong-can-bang-lai-da-lat', '달랏 면허 없이 다니기'),
           ('thue-xe-may-da-lat', '달랏 오토바이 대여: 요금, 절차, 면허'), ('thue-xe-dien-da-lat', '달랏 전기차 대여'),
           ('ho-xuan-huong-da-lat', '달랏 쑤언흐엉 호수'), ('tour-da-lat-1-ngay', '달랏 1일 투어')]
ko_src = list(zip(SRC_URLS, [
    'Decathlon – 달랏 자전거 대여처 (2025년 8월 게시, 2026년 1월 업데이트, 베트남어)',
    "Let's Fly Travel – 달랏 시내 이동: 오토바이, 택시, 자전거 (2026년 8월, 베트남어)",
    'Vietnamtourism – 람비엔 광장과 쑤언흐엉 호수 (2026년 11월 업데이트, 베트남어)',
    'Vietnamtourism – 달랏 차량 대여 목록 (2026년 10월 21일 구글 지도 조사, 베트남어)',
    'Bikesbooking – Rent a bicycle in Da Lat (계절별 요금)',
    'Magpie – Crazy 8 Mountain Bike Tour from Dalat (Phat Tire Ventures)']))

make('ko', SLUG, DATE,
     '달랏 자전거 대여 2026: 요금, 쑤언흐엉 호수 2인용 자전거, 대여처 | LaDo',
     '달랏 자전거 대여 2026 – 시간별 요금, 쑤언흐엉 호수 2인용 자전거, 전기 자전거, 자전거 투어와 대여처',
     '달랏 자전거 대여 2026: 쑤언흐엉 호수 1인용 시간당 약 30,000–50,000동, 2인용 약 60,000–80,000동, 스포츠 자전거 하루 약 120,000–150,000동; 평탄한 코스, 전기 자전거, 산악자전거 투어, 보증금, 바로 전화할 수 있는 대여처.',
     '<strong>달랏 자전거 대여</strong>는 이른 아침이나 저녁에 <strong>쑤언흐엉 호수</strong>를 둘러보는 가장 여유로운 방법입니다. 면허도, 기름값도 필요 없고 '
     '시간당 몇만 동이면 됩니다. 하지만 달랏은 언덕 도시라 호수 일대를 벗어나면 긴 오르막이 시작됩니다. '
     '이 글에는 2026년 시간·일 단위 대여 요금, 2인용 자전거, 전기 자전거, 체력별 코스, 산악자전거 투어, 바로 전화할 수 있는 대여처 목록을 모았습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '쑤언흐엉 호수 1인용 자전거 시간당 약 30,000–50,000동, 2인용 약 60,000–80,000동, 스포츠 자전거 하루 약 150,000동; 평탄한 코스, 전기 자전거, 산악자전거 투어, 대여처.'))

from builder import check_links
print('broken:', check_links())
