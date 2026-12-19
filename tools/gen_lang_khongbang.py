"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-khong-can-bang-lai-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (XE_DAP, O_TO có tài xế/tour); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import XE_DAP, O_TO, local, pretty

SLUG = 'thue-xe-khong-can-bang-lai-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text, frag=''):
    p = os.path.join(ROOT, lang, 'blog', slug, 'index.html')
    if os.path.exists(p):
        f = frag if frag and ('id="%s"' % frag) in open(p, encoding='utf-8').read() else ''
        return '<a href="../%s/index.html%s">%s</a>' % (slug, '#' + f if f else '', text)
    return '<a href="%s%s/index.html%s">%s</a>%s' % (VI, slug, '#' + frag if frag else '', text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


DRIVER = [r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1]]
AREA = {
    'en': {'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat', 'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat', 'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat'},
    'ko': {'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동', 'Cam Ly – Đà Lạt': '달랏 깜리 동', 'Lang Biang – Đà Lạt': '달랏 랑비앙 동'},
}
DESC = {
    'en': {
        'C9bikes – Dalat bicycle rental & Tours': 'Bicycles by the hour, day or week; bike tours',
        'Lá Station – Cho thuê xe đạp Đà Lạt': 'Sports bikes; open mornings and early evenings',
        'Thuê xe đạp Đà Lạt': 'Open 7:00–19:00',
        'Dalat Mountain Bike rental': 'Mountain bikes; also rents motorbikes and cars',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars and cars with driver',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Cars with driver, 4, 7 and 16 seats; airport transfers, tours, trips to other provinces',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Day tours, cloud-hunting tours, airport transfers, wedding cars',
    },
    'ko': {
        'C9bikes – Dalat bicycle rental & Tours': '시간·일·주 단위 자전거 대여; 자전거 투어',
        'Lá Station – Cho thuê xe đạp Đà Lạt': '스포츠 자전거; 아침과 이른 저녁 영업',
        'Thuê xe đạp Đà Lạt': '영업 7:00–19:00',
        'Dalat Mountain Bike rental': '산악자전거; 오토바이·자동차도 대여',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices, deposits and availability, and check the vehicle before you set off. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '요금, 보증금, 예약 가능 여부를 전화로 묻고, 출발 전에 차량을 점검하세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows, note=True):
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
    if note:
        out.append(NOTE[lang])
    return '\n'.join(out)


SRC_URLS = ['https://tienphong.vn/tu-ngay-158-nguoi-du-16-tuoi-co-con-duoc-dieu-khien-xe-may-50cc-khong-post1857645.tpo',
            'https://luatvietnam.vn/tin-van-ban-moi/giao-xe-may-cho-con-chua-du-tuoi-dieu-khien-phat-den-10-trieu-dong-186-100561-article.html',
            'https://www.momo.vn/phat-nguoi/blog/loi-giao-xe-cho-nguoi-khong-du-dieu-kien-84',
            'https://thuvienphapluat.vn/phap-luat/duong-hai-chieu-la-gi-toc-do-khai-thac-toi-da-doi-voi-xe-gan-may-tren-duong-hai-chieu-la-bao-nhieu--189436-199838.html',
            'https://nguoiquansat.vn/tu-1-1-2025-truong-hop-nao-di-xe-may-dien-bat-buoc-co-bang-lai-xe-156849.html',
            'https://vinwonders.com/vi/bai-viet-du-lich/thue-xe-may-da-lat/',
            'https://www.vietnamtourism.com/vi/thue-xe-may-a-lat-huong-dan-toan-dien-cho-du-khach',
            'https://www.vietnamtourism.com/vi/rent/da-lat']

# ---------------- ENGLISH ----------------
e = lambda s, t, f='': L('en', s, t, f)
en_body = '''
<p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle hire in Da Lat – every option compared') + '. Have an A1 licence? See ' + e('thue-xe-may-da-lat', 'motorbike rental in Da Lat (prices, paperwork)') + '. Want someone else to drive? See ' + e('thue-xe-o-to-da-lat', 'car hire with driver') + ' or ' + e('tour-da-lat-1-ngay', 'Da Lat day tours') + '''.</p>
<h2 id="t1">Which vehicles can you rent without a licence?</h2>
<p>Under Vietnam's 2024 Law on Road Traffic Order and Safety (in force from 1 January 2025), the A1 licence covers two-wheel motorcycles up to 125 cm³ (or electric motors up to 11 kW). Vehicles smaller than a "motorcycle" need no licence:</p>
<div class="tblwrap"><table><thead><tr><th>Vehicle</th><th>Licence needed?</th><th>Rider requirements</th></tr></thead><tbody>
<tr><td>Moped under 50 cm³ (Cub 50, 50cc scooter)</td><td>No</td><td>Aged 16 or over, helmet on; the bike must be registered and have a number plate</td></tr>
<tr><td>Small electric scooter (up to 4 kW, design speed no more than 50 km/h)</td><td>No</td><td>Aged 16 or over</td></tr>
<tr><td>Bicycle, e-bike</td><td>No</td><td>Wear a helmet on an e-bike</td></tr>
<tr><td>Manual or automatic bikes of 110–125cc (Wave, Vision, Air Blade…)</td><td><strong>Yes – A1 licence</strong></td><td>Aged 18 or over</td></tr>
<tr><td>Bikes over 125 cm³</td><td><strong>Yes – A licence</strong> (old A1 licences issued before 2025 cover bikes under 175 cm³)</td><td>Aged 18 or over</td></tr>
<tr><td>Self-drive cars, including the VF3 electric car</td><td><strong>Yes – B licence</strong> (or the old B1, B2)</td><td>Aged 18 or over</td></tr>
</tbody></table></div>
<p class="note">Summary based on the 2024 Law on Road Traffic Order and Safety and explainers from LuatVietnam, Thu vien Phap luat and Tien Phong newspaper (7/2026). For motorbike licence classes in more detail, see the section on ''' + e('thue-xe-may-da-lat', 'licences under the new law', 't4') + '''.</p>
<p>The key point: <strong>most rental bikes in Da Lat are 110–125cc manual bikes and scooters</strong> – these need an A1 licence. Some shops may not ask to see one, but if you are stopped it is the rider who is fined, and if there is a crash, insurance usually won't pay out.</p>

<h2 id="t2">Renting a 50cc bike in Da Lat</h2>
<p>50cc bikes are far less common than 110–125cc ones in Da Lat's rental shops. Most 2026 rental directories and guides list only bikes of 110cc and up. VinWonders' Da Lat motorbike rental guide mentions one place renting the <strong>Cub 50</strong> at 340 Phan Dinh Phung (Xuan Huong ward, Da Lat), reference price about <strong>120,000–130,000 VND/day</strong> – LaDo has not been able to check this place on Google Maps, so call to confirm they still have bikes and that the bike really is under 50 cm³ before you go.</p>
<ul><li><strong>How to find one:</strong> call the shops in the ''' + e('thue-xe-may-da-lat', 'motorbike rental list', 't9') + ''' and ask directly whether they have a 50cc bike that needs no licence. Search Google Maps for "thuê xe 50cc Đà Lạt" or "thuê Cub 50 Đà Lạt" to find more.</li>
<li><strong>Check the papers:</strong> look at the registration card (or the copy the owner gives you) to make sure it states an engine size under 50 cm³. Some "Cub-style" bikes are actually 110cc – these still need an A1 licence.</li>
<li><strong>Book ahead</strong> for weekends, holidays and Tet, as each shop usually has only a few.</li>
<li>Check the brakes, tyres and lights when you pick it up, as with any bike – see ''' + e('thue-xe-may-da-lat', 'checking the bike before you ride off', 't6') + '''.</li></ul>

<h2 id="t3">Can a 50cc bike handle Da Lat's hills?</h2>
<p>Da Lat has many long slopes and mountain passes. A 50cc bike has a small engine: fine for one person in the city centre, but <strong>very weak carrying two people up a long climb</strong>. Under Circular 38/2024 of the Ministry of Transport, mopeds may go no faster than <strong>40 km/h</strong>.</p>
<ul><li><strong>Good for:</strong> pottering around ''' + e('ho-xuan-huong-da-lat', 'Xuan Huong Lake') + ', ' + e('cho-dem-da-lat', 'Da Lat market') + ', ' + e('ga-da-lat', 'Da Lat railway station') + ''' and cafés in town.</li>
<li><strong>Not advisable:</strong> long, steep trips such as ''' + e('nui-langbiang-da-lat', 'Langbiang') + ', the Cau Dat tea hills, Prenn Pass, Mimosa Pass, or ' + e('san-may-da-lat', 'cloud hunting') + ''' before dawn in thick fog – take a car with driver, a jeep or a tour instead.</li>
<li>Going downhill: slow down early, use both brakes evenly, and never switch off the engine to coast.</li></ul>

<h2 id="t4">What is the fine for riding without a licence?</h2>
<ul><li><strong>Riders</strong> of motorcycles up to 125 cm³ without a licence: about <strong>2–4 million VND</strong>; over 125 cm³: about <strong>6–8 million VND</strong> (Decree 168/2024).</li>
<li><strong>Owners</strong> who hand a vehicle to someone not qualified to ride it (no suitable licence, under age): about <strong>8–10 million VND</strong> for individuals, 16–20 million VND for organisations (Clause 10, Article 32, Decree 168/2024). That is why reputable shops ask for your licence – a good sign, not a hassle.</li>
<li><strong>Under-16s</strong> may not ride even a 50cc bike. Those aged 16 to under 18 may ride only mopeds, not 110–125cc bikes.</li></ul>
<p class="note">Fines summarised from LuatVietnam and MoMo (checked 12/2026). Rules may be amended (for example, Decree 238/2026 changes the fines for 16- to under-18-year-olds riding motorcycles, in force from 15 August 2026) – ask the traffic police or read the original text if you need to be sure.</p>

<h2 id="t5">Renting a bicycle or e-bike</h2>
<p>Bicycles need no licence and are ideal for mornings and early evenings around ''' + e('ho-xuan-huong-da-lat', 'Xuan Huong Lake') + ''' – the lakeside road is fairly flat compared with the rest of the city, and many couples pick a tandem. Some places rent by the hour, day or week and run guided bike tours (see the <a href="#t8">list</a>; more in ''' + e('thue-xe-dap-da-lat', 'bicycle rental in Da Lat') + ''').</p>
<ul><li>Leave the lake area and the hills begin: if you don't exercise much, stay around the lake; for ''' + e('thung-lung-tinh-yeu-doi-mong-mo', 'the Valley of Love') + ' or ' + e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake') + ''' use another vehicle or join a bike tour with a support vehicle.</li>
<li><strong>E-bikes and electric scooters:</strong> few shops keep them – call ahead. A small electric bike carrying two up a long climb is weak and drains its battery quickly; more in the section on ''' + e('thue-xe-dien-da-lat', 'renting an electric motorbike', 't6') + '''.</li>
<li>A self-drive electric car (VF3 and others) <strong>still needs a B licence</strong>.</li></ul>

<h2 id="t6">No licence? How to get around Da Lat</h2>
<div class="tblwrap"><table><thead><tr><th>Option</th><th>Best for</th><th>More details</th></tr></thead><tbody>
<tr><td>Taxi, electric taxi</td><td>A few rides a day, evenings, rainy weather</td><td>''' + e('taxi-da-lat', 'Taxis in Da Lat') + '''</td></tr>
<tr><td>4–7-seat car with driver by the day</td><td>Families, groups, older travellers, small children; a city tour costs about 1.2 million VND/day for a 7-seater</td><td>''' + e('thue-xe-o-to-da-lat', 'Car hire in Da Lat') + '''</td></tr>
<tr><td>Shared or private day tour</td><td>Not wanting to plan yourself, 1–2 travellers</td><td>''' + e('tour-da-lat-1-ngay', 'Da Lat day tours') + '''</td></tr>
<tr><td>Jeep to Radar peak</td><td>Getting up Langbiang without riding the steep road yourself</td><td>''' + e('xe-jeep-da-lat', 'Jeeps in Da Lat') + '''</td></tr>
<tr><td>Walking + bicycle</td><td>Staying in the centre, around Xuan Huong Lake – Da Lat market</td><td>''' + e('o-dau-khi-di-da-lat', 'Where to stay in Da Lat') + '''</td></tr>
</tbody></table></div>
<p>Tip: if you stay near the centre, spend the first day walking around the lake and market, then hire a car with driver or join a tour on the second day for the farther sights (waterfalls, tea hills, cloud hunting) – usually cheaper and less tiring than sorting it out yourself. See the suggestions in the ''' + e('lich-trinh-da-lat-3-ngay-2-dem', '3-day, 2-night Da Lat itinerary') + '''.</p>

<h2 id="t7">Foreign visitors without a licence</h2>
<p>Vietnam only recognises International Driving Permits (IDP) issued under the 1968 Vienna Convention, carried together with your original licence; IDPs under the 1949 Geneva Convention are not valid. Visitors without valid documents may, like Vietnamese riders, only ride mopeds under 50 cm³, small electric scooters or bicycles – otherwise take taxis, a car with driver or a tour.</p>

<h2 id="t8">Where to rent bicycles and cars with driver</h2>
<p>Businesses with many good Google Maps reviews (directory surveyed on Google Maps 10–12/2026). Call ahead to ask about prices and availability. For 50cc bikes, see how to find one in the <a href="#t2">50cc section</a>.</p>
<h3>Bicycles and bike tours</h3>
''' + table('en', XE_DAP, note=False) + '''
<h3>Cars with driver, tours</h3>
''' + table('en', DRIVER) + '''
'''

en_faq = [
    ('Can I rent a vehicle in Da Lat without a licence?', 'Yes – mopeds under 50 cm³ (such as the Cub 50), small electric scooters (up to 4 kW, design speed no more than 50 km/h), bicycles and e-bikes; moped riders must be at least 16. 110–125cc manual bikes and scooters need an A1 licence, and cars need a B licence.'),
    ('Do I need a licence for a 50cc bike?', 'No. Mopeds under 50 cm³ need no licence, but the rider must be at least 16 and wear a helmet, and the bike must be registered with a number plate. The maximum speed for mopeds is 40 km/h.'),
    ('Can I rent a 50cc bike in Da Lat?', 'Yes, but they are rare; most shops rent 110–125cc bikes. The VinWonders guide mentions one place renting the Cub 50 at 340 Phan Dinh Phung, reference price about 120,000–130,000 VND/day. Call ahead and check the registration card to make sure the bike is under 50 cm³.'),
    ('What is the fine for riding a motorbike without a licence in Da Lat?', 'Under Decree 168/2024, about 2–4 million VND for bikes up to 125 cm³ and 6–8 million VND for bikes over 125 cm³. An owner who hands a bike to someone without a suitable licence can also be fined about 8–10 million VND (individuals).'),
    ('Can a 50cc bike go up Langbiang or to Cau Dat?', 'Not advisable. A 50cc bike carrying two is very weak on long climbs and may go no faster than 40 km/h. Take a jeep up Langbiang; for Cau Dat and cloud hunting, hire a car with driver or join a tour.'),
    ('How can I get around Da Lat without a licence?', 'Walk and cycle around Xuan Huong Lake, use taxis or electric taxis for short trips, hire a car with driver by the day (a 7-seat city tour is about 1.2 million VND) or join a day tour; take a jeep up Langbiang.'),
]
en_toc = [('t1', 'Which vehicles need no licence?'), ('t2', 'Renting a 50cc bike'), ('t3', 'Can a 50cc bike handle the hills?'),
          ('t4', 'Fines for riding without a licence'), ('t5', 'Bicycles and e-bikes'), ('t6', 'How to get around without a licence'),
          ('t7', 'Foreign visitors without a licence'), ('t8', 'Where to rent bicycles, cars with driver')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option, prices, where to hire'), ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat: prices, paperwork, licence'),
           ('thue-xe-o-to-da-lat', 'Car hire in Da Lat: cars with driver, airport transfers'), ('thue-xe-dien-da-lat', 'Electric vehicle hire in Da Lat'),
           ('thue-xe-dap-da-lat', 'Bicycle rental in Da Lat'), ('tour-da-lat-1-ngay', 'Da Lat day tours'), ('di-da-lat-bang-gi', 'How to get to Da Lat')]
en_src = list(zip(SRC_URLS, [
    'Tien Phong – From 15/8, can 16-year-olds still ride 50cc motorbikes? (7/2026, Vietnamese)',
    'LuatVietnam – Handing a motorbike to an unqualified rider: fines up to 10 million VND (Decree 168/2024, Vietnamese)',
    'MoMo – Fines for handing a vehicle to an unqualified driver under Decree 168/2024 (Vietnamese)',
    'Thu vien Phap luat – Maximum speed for mopeds (Circular 38/2024, Vietnamese)',
    'Nguoi Quan Sat – When an electric motorbike requires a licence (from 1/1/2025, Vietnamese)',
    'VinWonders – Top motorbike rental addresses in Da Lat (including a Cub 50 rental, Vietnamese)',
    'Vietnamtourism – Motorbike rental in Da Lat: a guide for travellers (updated 10/2026, Vietnamese)',
    'Vietnamtourism – Da Lat vehicle rental directory (Google Maps survey 21/10/2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat without a driving licence 2026: 50cc bikes, bicycles, fines | LaDo',
     'Getting around Da Lat without a driving licence 2026 – 50cc bikes, bicycles, e-bikes, cars with driver: what is legal, and the fines',
     'Renting a vehicle in Da Lat without a licence 2026: only 50cc mopeds (Cub 50), small electric scooters up to 4 kW, bicycles and e-bikes are legal; riders must be 16+. Fines for riding without a licence, and other ways to get around: taxis, cars with driver, jeeps, tours.',
     'Can you <strong>rent a vehicle in Da Lat without a driving licence</strong>? Yes, but only a few kinds: <strong>mopeds under 50cc</strong> (such as the Cub 50), '
     '<strong>small electric scooters</strong>, <strong>bicycles</strong> and <strong>e-bikes</strong>. The 110–125cc scooters and manual bikes most shops rent all need an A1 licence – '
     'a shop not asking for your licence does not mean you are allowed to ride. This guide explains which vehicles are legal, the fines, whether a 50cc bike can climb Da Lat\'s hills '
     'and the easy ways to get around without a licence.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Only 50cc mopeds, small electric scooters and bicycles need no licence; riders must be 16+. Fines, whether a 50cc bike can climb the hills, and how to get around without a licence.'))

# ---------------- KOREAN ----------------
k = lambda s, t, f='': L('ko', s, t, f)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리 – 모든 탈것 비교') + ' 시리즈의 글입니다. A1 면허가 있다면 ' + k('thue-xe-may-da-lat', '달랏 오토바이 대여(요금, 절차)') + '를, 기사가 운전해 주길 원하면 ' + k('thue-xe-o-to-da-lat', '기사 포함 차량 대여') + ' 또는 ' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''를 보세요.</p>
<h2 id="t1">면허 없이 빌릴 수 있는 탈것은?</h2>
<p>베트남 「도로교통 질서·안전법 2024」(2025년 1월 1일 시행)에 따르면 A1 면허는 125cm³ 이하(또는 전기 모터 11kW 이하) 이륜 오토바이용입니다. "오토바이"보다 작은 탈것은 면허가 필요 없습니다.</p>
<div class="tblwrap"><table><thead><tr><th>탈것</th><th>면허 필요?</th><th>운전자 조건</th></tr></thead><tbody>
<tr><td>50cm³ 미만 모페드(Cub 50, 50cc 스쿠터)</td><td>불필요</td><td>만 16세 이상, 헬멧 착용; 차량 등록·번호판 필수</td></tr>
<tr><td>소형 전기 스쿠터(4kW 이하, 설계 속도 50km/h 이하)</td><td>불필요</td><td>만 16세 이상</td></tr>
<tr><td>자전거, 전기 자전거</td><td>불필요</td><td>전기 자전거는 헬멧 착용</td></tr>
<tr><td>110–125cc 수동 오토바이·스쿠터(Wave, Vision, Air Blade 등)</td><td><strong>필요 – A1 면허</strong></td><td>만 18세 이상</td></tr>
<tr><td>125cm³ 초과 오토바이</td><td><strong>필요 – A 면허</strong>(2025년 이전 발급된 구 A1 면허는 175cm³ 미만 가능)</td><td>만 18세 이상</td></tr>
<tr><td>셀프 드라이브 자동차(전기차 VF3 포함)</td><td><strong>필요 – B 면허</strong>(또는 구 B1, B2)</td><td>만 18세 이상</td></tr>
</tbody></table></div>
<p class="note">「도로교통 질서·안전법 2024」와 LuatVietnam, Thư viện Pháp luật, 띠엔퐁(Tiền Phong) 신문(2026년 7월) 해설을 바탕으로 요약했습니다. 오토바이 면허 등급은 ''' + k('thue-xe-may-da-lat', '새 법에 따른 면허', 't4') + ''' 항목에서 더 자세히 볼 수 있습니다.</p>
<p>중요한 점: <strong>달랏 대여 오토바이 대부분은 110–125cc 수동·스쿠터</strong>이며, 이 차량은 A1 면허가 필요합니다. 면허를 묻지 않는 가게도 있지만 단속에 걸리면 운전자가 벌금을 내고, 사고가 나면 보험이 보통 보상하지 않습니다.</p>

<h2 id="t2">달랏에서 50cc 빌리기</h2>
<p>달랏 대여점에서 50cc는 110–125cc보다 훨씬 드뭅니다. 2026년 대여 목록과 안내서 대부분은 110cc 이상만 소개합니다. VinWonders의 달랏 오토바이 대여 안내서에는 340 Phan Đình Phùng(달랏 쑤언흐엉 동)에서 <strong>Cub 50</strong>을 빌려주는 곳이 나오며, 참고 요금은 <strong>하루 약 120,000–130,000동</strong>입니다. LaDo는 이곳을 구글 지도에서 확인하지 못했으니, 가기 전에 차량이 남아 있는지, 정말 50cm³ 미만인지 전화로 확인하세요.</p>
<ul><li><strong>찾는 법:</strong> ''' + k('thue-xe-may-da-lat', '오토바이 대여점 목록', 't9') + '''의 가게에 전화해 면허 없이 탈 수 있는 50cc가 있는지 직접 물어보세요. 구글 지도에서 "thuê xe 50cc Đà Lạt", "thuê Cub 50 Đà Lạt"로 검색하면 더 찾을 수 있습니다.</li>
<li><strong>서류 확인:</strong> 등록증(또는 주인이 주는 사본)에 배기량이 50cm³ 미만으로 적혀 있는지 보세요. "커브 모양" 오토바이 중에는 실제로 110cc인 것도 있어 A1 면허가 필요합니다.</li>
<li>가게마다 몇 대뿐이라 주말, 공휴일, 뗏(설)에는 <strong>미리 예약</strong>하세요.</li>
<li>받을 때 브레이크, 타이어, 등을 점검하는 건 일반 오토바이와 같습니다. ''' + k('thue-xe-may-da-lat', '출발 전 차량 점검', 't6') + '''을 참고하세요.</li></ul>

<h2 id="t3">50cc로 달랏 언덕을 오를 수 있나?</h2>
<p>달랏은 긴 오르막과 고갯길이 많습니다. 50cc는 엔진이 작아 시내에서 혼자 타기엔 괜찮지만, <strong>둘이 타고 긴 오르막을 오르면 매우 힘이 부족</strong>합니다. 교통운수부 통지 38/2024에 따라 모페드의 최고 속도는 <strong>40km/h</strong>입니다.</p>
<ul><li><strong>적합:</strong> ''' + k('ho-xuan-huong-da-lat', '쑤언흐엉 호수') + ', ' + k('cho-dem-da-lat', '달랏 시장') + ', ' + k('ga-da-lat', '달랏 기차역') + ''', 시내 카페 둘러보기.</li>
<li><strong>비추천:</strong> ''' + k('nui-langbiang-da-lat', '랑비앙') + ', 꺼우닷 차밭, 쁘렌 고개, 미모사 고개처럼 멀고 가파른 곳, 또는 짙은 안개 속 새벽 ' + k('san-may-da-lat', '운해 보기') + ''' – 기사 포함 차량, 지프, 투어를 이용하세요.</li>
<li>내리막: 일찍 속도를 줄이고 앞뒤 브레이크를 고르게 쓰며, 시동을 끄고 내려가지 마세요.</li></ul>

<h2 id="t4">면허 없이 타면 벌금은 얼마?</h2>
<ul><li><strong>운전자</strong>: 125cm³ 이하 오토바이 무면허 약 <strong>200만–400만 동</strong>, 125cm³ 초과 약 <strong>600만–800만 동</strong>(정령 168/2024).</li>
<li><strong>차량 주인</strong>이 자격 없는 사람(맞는 면허 없음, 미성년)에게 차를 맡기면 개인 약 <strong>800만–1,000만 동</strong>, 단체 1,600만–2,000만 동(정령 168/2024 제32조 10항). 그래서 제대로 된 가게는 면허를 묻습니다 – 번거로움이 아니라 좋은 신호입니다.</li>
<li><strong>만 16세 미만</strong>은 50cc도 탈 수 없습니다. 만 16–18세 미만은 모페드만 탈 수 있고 110–125cc는 안 됩니다.</li></ul>
<p class="note">벌금은 LuatVietnam과 MoMo(2026년 12월 조회)를 요약했습니다. 규정은 바뀔 수 있습니다(예: 정령 238/2026은 만 16–18세 미만의 오토바이 운전 벌금을 바꾸며 2026년 8월 15일 시행). 확실히 알고 싶다면 교통경찰에게 묻거나 원문을 확인하세요.</p>

<h2 id="t5">자전거, 전기 자전거 빌리기</h2>
<p>자전거는 면허가 필요 없고 아침이나 이른 저녁 ''' + k('ho-xuan-huong-da-lat', '쑤언흐엉 호수') + ''' 주변을 달리기에 좋습니다. 호숫가 길은 시내 다른 곳보다 꽤 평탄하고, 2인용 자전거를 고르는 커플도 많습니다. 시간·일·주 단위로 빌려주고 가이드 자전거 투어를 하는 곳도 있습니다(<a href="#t8">목록</a> 참고; 자세한 내용은 ''' + k('thue-xe-dap-da-lat', '달랏 자전거 대여') + ''').</p>
<ul><li>호수 일대를 벗어나면 오르막입니다. 운동을 잘 안 한다면 호수 주변만 도시고, ''' + k('thung-lung-tinh-yeu-doi-mong-mo', '사랑의 계곡') + '이나 ' + k('ho-tuyen-lam-da-lat', '뚜옌럼 호수') + '''는 다른 탈것이나 지원 차량이 따르는 자전거 투어를 이용하세요.</li>
<li><strong>전기 자전거·전기 스쿠터:</strong> 갖춘 가게가 적으니 미리 전화하세요. 소형 전기차로 둘이 긴 오르막을 오르면 힘이 약하고 배터리도 빨리 닳습니다. ''' + k('thue-xe-dien-da-lat', '전기 오토바이 빌리기', 't6') + ''' 항목을 참고하세요.</li>
<li>셀프 드라이브 전기차(VF3 등)는 <strong>여전히 B 면허가 필요</strong>합니다.</li></ul>

<h2 id="t6">면허가 없다면 달랏에서 어떻게 다닐까?</h2>
<div class="tblwrap"><table><thead><tr><th>방법</th><th>적합한 경우</th><th>자세히</th></tr></thead><tbody>
<tr><td>택시, 전기 택시</td><td>하루 몇 구간, 저녁, 비 오는 날</td><td>''' + k('taxi-da-lat', '달랏 택시') + '''</td></tr>
<tr><td>기사 포함 4–7인승 일일 대여</td><td>가족, 단체, 어르신·어린이 동반; 7인승 시티 투어 하루 약 120만 동</td><td>''' + k('thue-xe-o-to-da-lat', '달랏 차량 대여') + '''</td></tr>
<tr><td>조인 투어, 프라이빗 1일 투어</td><td>일정 짜기 싫을 때, 1–2명 여행</td><td>''' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''</td></tr>
<tr><td>지프로 레이더 봉우리까지</td><td>가파른 길을 직접 운전하지 않고 랑비앙 오르기</td><td>''' + k('xe-jeep-da-lat', '달랏 지프') + '''</td></tr>
<tr><td>도보 + 자전거</td><td>시내 숙박, 쑤언흐엉 호수 – 달랏 시장 일대</td><td>''' + k('o-dau-khi-di-da-lat', '달랏 숙소 지역') + '''</td></tr>
</tbody></table></div>
<p>팁: 시내 근처에 묵는다면 첫날은 호수와 시장을 걸어서 둘러보고, 둘째 날 기사 포함 차량이나 투어로 먼 곳(폭포, 차밭, 운해)을 가는 편이 혼자 해결하는 것보다 대개 싸고 덜 피곤합니다. ''' + k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정') + '''에서 구체적인 제안을 보세요.</p>

<h2 id="t7">면허 없는 외국인 여행자</h2>
<p>베트남은 1968년 비엔나 협약에 따른 국제운전면허증(IDP)만 인정하며, 원래 면허증을 함께 지녀야 합니다. 1949년 제네바 협약 IDP는 쓸 수 없습니다. 유효한 서류가 없는 외국인도 베트남 사람과 마찬가지로 50cm³ 미만 모페드, 소형 전기 스쿠터, 자전거만 탈 수 있으니, 그 외에는 택시, 기사 포함 차량, 투어를 이용하세요.</p>

<h2 id="t8">자전거·기사 포함 차량 대여처</h2>
<p>구글 지도에서 좋은 리뷰가 많은 업체입니다(2026년 10–12월 구글 지도 조사). 요금과 예약 가능 여부를 미리 전화로 물어보세요. 50cc 찾는 법은 <a href="#t2">50cc 항목</a>을 보세요.</p>
<h3>자전거, 자전거 투어</h3>
''' + table('ko', XE_DAP, note=False) + '''
<h3>기사 포함 차량, 투어</h3>
''' + table('ko', DRIVER) + '''
'''

ko_faq = [
    ('달랏에서 면허 없이 탈것을 빌릴 수 있나요?', '50cm³ 미만 모페드(Cub 50 등), 소형 전기 스쿠터(4kW 이하, 설계 속도 50km/h 이하), 자전거, 전기 자전거는 가능합니다. 모페드 운전자는 만 16세 이상이어야 합니다. 110–125cc 수동·스쿠터는 A1 면허, 자동차는 B 면허가 필요합니다.'),
    ('50cc는 면허가 필요한가요?', '아니요. 50cm³ 미만 모페드는 면허가 필요 없지만, 운전자는 만 16세 이상이고 헬멧을 써야 하며 차량은 등록·번호판이 있어야 합니다. 모페드 최고 속도는 40km/h입니다.'),
    ('달랏에 50cc 대여점이 있나요?', '있지만 드뭅니다. 대부분은 110–125cc를 빌려줍니다. VinWonders 안내서에 340 Phan Đình Phùng에서 Cub 50을 빌려주는 곳이 나오며 참고 요금은 하루 약 120,000–130,000동입니다. 미리 전화하고 등록증으로 50cm³ 미만인지 확인하세요.'),
    ('달랏에서 무면허로 오토바이를 타면 벌금은 얼마인가요?', '정령 168/2024에 따라 125cm³ 이하는 약 200만–400만 동, 125cm³ 초과는 약 600만–800만 동입니다. 맞는 면허가 없는 사람에게 차를 맡긴 주인도 약 800만–1,000만 동(개인) 벌금을 받을 수 있습니다.'),
    ('50cc로 랑비앙이나 꺼우닷에 갈 수 있나요?', '추천하지 않습니다. 50cc는 둘이 타고 긴 오르막을 오르면 매우 약하고, 최고 40km/h까지만 달릴 수 있습니다. 랑비앙은 지프로, 꺼우닷과 운해 보기는 기사 포함 차량이나 투어로 가세요.'),
    ('면허가 없으면 달랏에서 무엇을 타고 다니나요?', '쑤언흐엉 호수 주변은 걷거나 자전거, 짧은 구간은 택시나 전기 택시, 하루 단위로 기사 포함 차량(7인승 시티 투어 약 120만 동)이나 1일 투어를 이용하고, 랑비앙은 지프로 오르세요.'),
]
ko_toc = [('t1', '면허 없이 빌릴 수 있는 탈것'), ('t2', '50cc 빌리기'), ('t3', '50cc로 언덕을 오를 수 있나?'),
          ('t4', '무면허 벌금'), ('t5', '자전거, 전기 자전거'), ('t6', '면허 없이 다니는 방법'),
          ('t7', '면허 없는 외국인 여행자'), ('t8', '자전거·기사 포함 차량 대여처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리: 종류, 요금, 대여처'), ('thue-xe-may-da-lat', '달랏 오토바이 대여: 요금, 절차, 면허'),
           ('thue-xe-o-to-da-lat', '달랏 차량 대여: 기사 포함, 공항 픽업'), ('thue-xe-dien-da-lat', '달랏 전기차 대여'),
           ('thue-xe-dap-da-lat', '달랏 자전거 대여'), ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('di-da-lat-bang-gi', '달랏 가는 방법')]
ko_src = list(zip(SRC_URLS, [
    'Tiền Phong – 8월 15일부터 만 16세는 50cc를 탈 수 있나? (2026년 7월, 베트남어)',
    'LuatVietnam – 자격 없는 사람에게 오토바이를 맡기면 최대 1,000만 동 벌금 (정령 168/2024, 베트남어)',
    'MoMo – 정령 168/2024에 따른 자격 없는 운전자에게 차량을 맡긴 위반 (베트남어)',
    'Thư viện Pháp luật – 모페드 최고 속도 (통지 38/2024, 베트남어)',
    'Người Quan Sát – 전기 오토바이에 면허가 필요한 경우 (2025년 1월 1일부터, 베트남어)',
    'VinWonders – 달랏 오토바이 대여 주소 (Cub 50 대여처 포함, 베트남어)',
    'Vietnamtourism – 달랏 오토바이 대여 여행자 안내 (2026년 10월 업데이트, 베트남어)',
    'Vietnamtourism – 달랏 차량 대여 목록 (2026년 10월 21일 구글 지도 조사, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 면허 없이 다니기 2026: 50cc, 자전거, 무면허 벌금 | LaDo',
     '달랏 면허 없이 다니기 2026 – 50cc, 자전거, 전기 자전거, 기사 포함 차량: 무엇이 합법인지, 벌금은 얼마인지',
     '달랏 면허 없이 탈것 빌리기 2026: 50cc 모페드(Cub 50), 4kW 이하 소형 전기 스쿠터, 자전거, 전기 자전거만 합법이며 운전자는 만 16세 이상. 무면허 벌금, 그리고 택시, 기사 포함 차량, 지프, 투어 등 다른 이동 방법.',
     '<strong>달랏에서 면허 없이 탈것을 빌릴 수</strong> 있을까요? 가능하지만 몇 종류뿐입니다: <strong>50cc 미만 모페드</strong>(Cub 50 등), '
     '<strong>소형 전기 스쿠터</strong>, <strong>자전거</strong>, <strong>전기 자전거</strong>. 대부분의 가게가 빌려주는 110–125cc 스쿠터와 수동 오토바이는 모두 A1 면허가 필요합니다 – '
     '가게가 면허를 묻지 않는다고 타도 되는 것은 아닙니다. 이 글에서는 무엇이 합법인지, 벌금, 50cc로 달랏 언덕을 오를 수 있는지, '
     '면허 없이 편하게 다니는 방법을 설명합니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '50cc 모페드, 소형 전기 스쿠터, 자전거만 면허 불필요(만 16세 이상). 벌금, 50cc로 언덕을 오를 수 있는지, 면허 없이 다니는 방법.'))

from builder import check_links
print('broken:', check_links())
