"""Bản tiếng Anh + tiếng Hàn của bài trụ /blog/thue-xe-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (XE_MAY[:5], O_TO, XE_DAP[:2]); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import XE_MAY, O_TO, XE_DAP, local, pretty

SLUG = 'thue-xe-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text, anchor=''):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html%s">%s</a>%s' % (VI, slug, anchor, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


AREA = {
    'en': {'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat', 'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동', 'Lang Biang – Đà Lạt': '달랏 랑비앙 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'DV Cho Thuê Xe Máy QT Đà Lạt': 'Motorbikes; the shop says bikes are serviced regularly, 24/7 help if a bike breaks down',
        'Dịch vụ cho thuê xe máy giá rẻ TRI ÂN': 'Motorbikes, open 24 hours',
        'Cho thuê xe máy Đà Lạt – Mr Nguyên': 'Free delivery in the centre, 2 helmets included; open 6:00–21:00',
        'Motobike For Rent': 'Motorbike rental agent; open 7:00–21:00',
        'Thuê xe máy Đà Lạt – An Dân': 'Scooters and manual bikes; open 6:30–22:00',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars and cars with driver',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Cars with driver, 4, 7 and 16 seats; airport transfers, tours, trips to other provinces',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Day tours, cloud-hunting tours, airport transfers, wedding cars',
        'Amazing Xanh Đà Lạt': 'Self-drive electric cars (VF3 and other models)',
        'C9bikes – Dalat bicycle rental & Tours': 'Bicycles by the hour, day or week; bike tours',
        'Lá Station – Cho thuê xe đạp Đà Lạt': 'Sports bikes; open mornings and early evenings',
    },
    'ko': {
        'DV Cho Thuê Xe Máy QT Đà Lạt': '오토바이; 업체 설명으로는 정기 정비, 고장 시 24시간 지원',
        'Dịch vụ cho thuê xe máy giá rẻ TRI ÂN': '오토바이, 24시간 영업',
        'Cho thuê xe máy Đà Lạt – Mr Nguyên': '시내 무료 배달, 헬멧 2개 제공; 6:00–21:00 영업',
        'Motobike For Rent': '오토바이 대여점; 7:00–21:00 영업',
        'Thuê xe máy Đà Lạt – An Dân': '스쿠터, 수동 오토바이; 6:30–22:00 영업',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카',
        'Amazing Xanh Đà Lạt': '셀프 드라이브 전기차 (VF3 등)',
        'C9bikes – Dalat bicycle rental & Tours': '시간·일·주 단위 자전거 대여; 자전거 투어',
        'Lá Station – Cho thuê xe đạp Đà Lạt': '스포츠 자전거; 아침과 이른 저녁 영업',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask the full price, deposit and what is included, and check the vehicle before you take it. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '전화로 총액, 보증금, 포함 내역을 묻고, 받기 전에 차량을 직접 확인하세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows, note=False):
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


SRC_URLS = ['https://www.vietnamtourism.com/vi/rent/da-lat',
            'https://localvietnam.com/?p=129087',
            'https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong',
            'https://mia.vn/cam-nang-du-lich/top-dia-diem-thue-xe-may-da-lat-19448',
            'https://luatvietnam.vn/giao-thong/co-dung-tu-01-01-2025-di-xe-tren-125cm3-phai-thi-lai-bang-lai-863-98608-article.html',
            'https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77']

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = '''
<h2 id="t1">Quick comparison of vehicle types</h2>
<div class="tblwrap"><table><thead><tr><th>Vehicle</th><th>Reference price 2026</th><th>Best for</th><th>Details</th></tr></thead><tbody>
<tr><td>Manual motorbike</td><td>About 80,000–110,000 VND/day</td><td>1–2 people, used to hills, on a budget</td><td>''' + e('thue-xe-may-da-lat', 'Motorbike rental in Da Lat') + '''</td></tr>
<tr><td>Scooter</td><td>About 100,000–150,000 VND/day</td><td>Most visitors, town and paved roads</td><td>''' + e('thue-xe-may-da-lat', 'Motorbike rental in Da Lat') + '''</td></tr>
<tr><td>Self-drive car, 4 seats</td><td>About 600,000–900,000 VND/day</td><td>Car licence holders, small groups, families</td><td>''' + e('thue-xe-tu-lai-da-lat', 'Self-drive car hire in Da Lat') + '''</td></tr>
<tr><td>Self-drive car, 7 seats</td><td>About 800,000–1,200,000 VND/day</td><td>Families, groups of 5–7</td><td>''' + e('thue-xe-tu-lai-da-lat', 'Self-drive car hire in Da Lat') + '''</td></tr>
<tr><td>7-seat car with driver</td><td>About 1,200,000 VND/day city tour (excl. VAT)</td><td>No licence, travelling with older people or small children</td><td>''' + e('thue-xe-o-to-da-lat', 'Car hire in Da Lat') + '''</td></tr>
<tr><td>16-seat van with driver</td><td>About 1,300,000–1,800,000 VND/day</td><td>Groups of 10–15</td><td>''' + e('thue-xe-o-to-da-lat', 'Car hire in Da Lat') + '''</td></tr>
<tr><td>Self-drive electric car (VF3…)</td><td>VF3 about 500,000–650,000 VND/day</td><td>Town driving, short trips, quiet and clean</td><td>''' + e('thue-xe-dien-da-lat', 'Electric vehicle hire in Da Lat') + '''</td></tr>
<tr><td>Bicycle</td><td>About 30,000–50,000 VND/hour around the lake; tandem about 60,000–80,000 VND/hour; sports bike about 150,000 VND/day</td><td>Riding around Xuan Huong Lake, fit riders</td><td>''' + e('thue-xe-dap-da-lat', 'Bicycle rental in Da Lat') + '''</td></tr>
<tr><td>Jeep</td><td>Jeep up to Radar Langbiang about 120,000 VND/person or 720,000 VND per 6-seat jeep; Cu Lan Village about 150,000 VND/person</td><td>Radar Langbiang summit, dirt roads and stream crossings, Mong Dao Nguyen</td><td>''' + e('xe-jeep-da-lat', 'Jeeps in Da Lat') + '''</td></tr>
</tbody></table></div>
<p class="note">Prices are compiled from rental sites and travel guides updated in 2026 and are for reference only. Holidays and Tet are usually 20–50% higher – ask for the all-in price before taking the vehicle.</p>

<h2 id="t2">Which vehicle should you hire?</h2>
<ul><li><strong>1–2 people with a motorbike licence:</strong> a motorbike is the cheapest and most flexible – manual bikes suit mountain passes, scooters suit town.</li>
<li><strong>Families of 3–7:</strong> a 7-seat car – self-drive if someone is used to mountain roads, otherwise hire one with a driver.</li>
<li><strong>Groups of 8–15:</strong> a 16-seat van with driver; split per person it is usually much cheaper than several taxi trips.</li>
<li><strong>Don't want to plan the day yourself:</strong> join a ''' + e('tour-da-lat-1-ngay', 'Da Lat day tour') + '''.</li>
<li><strong>Only around the centre, in the evening or in the rain:</strong> a ''' + e('taxi-da-lat', 'taxi or ride-hailing app') + ''' is easier than hiring a vehicle for the whole day.</li></ul>

<h2 id="t3">Documents and driving licences</h2>
<ul><li><strong>Motorbikes up to 125 cc:</strong> class A1 licence (A1 licences issued from 1/1/2025 cover bikes up to 125 cc only; older A1 licences issued before that date still cover bikes under 175 cc).</li>
<li><strong>Bikes over 125 cc:</strong> people taking a new test need a class A licence.</li>
<li><strong>Hiring without a licence:</strong> legal only for mopeds under 50 cc (some shops have Cub 50s), and the rider must be at least 16. Riding a bigger motorbike without a licence can mean a fine of about 2–4 million VND (bikes up to 125 cc) under Decree 168/2024. More: ''' + e('thue-xe-khong-can-bang-lai-da-lat', 'getting around Da Lat without a licence') + '''.</li>
<li><strong>Cars:</strong> class B licence (B1 and B2 licences issued before 2025 remain valid under transitional rules), ID card or passport, and a deposit if the company asks for one.</li>
<li><strong>Foreign visitors:</strong> you need an international driving permit under the 1968 Vienna Convention together with your original licence; otherwise, hire a vehicle with a driver.</li></ul>

<h2 id="t4">Hiring a car to Nha Trang, Mui Ne or the airport</h2>
<div class="tblwrap"><table><thead><tr><th>Route (one way, 7-seat car with driver)</th><th>Reference price 2026 (excl. VAT)</th></tr></thead><tbody>
<tr><td>''' + e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport – central Da Lat') + '''</td><td>About 400,000–450,000 VND</td></tr>
<tr><td>Da Lat – Nha Trang</td><td>About 2,000,000–2,200,000 VND</td></tr>
<tr><td>Da Lat – Mui Ne</td><td>About 2,100,000–2,300,000 VND</td></tr>
<tr><td>Da Lat – Ho Chi Minh City</td><td>About 3,700,000–4,200,000 VND</td></tr>
</tbody></table></div>
<p>Private car prices, shared limousines, the state of the Khanh Le Pass and the road to Mui Ne: ''' + e('thue-xe-da-lat-di-nha-trang', 'hiring a car from Da Lat to Nha Trang and Mui Ne') + '''.</p>
<p>Heading on to the coast? See the ''' + e('lich-trinh-da-lat-mui-ne-5-ngay', '5-day Da Lat – Mui Ne itinerary') + ' and ' + e('di-da-lat-bang-gi', 'how to get to Da Lat') + '''.</p>

<h2 id="t5">Tips for hiring from a reliable company</h2>
<ol><li>Choose a place with many recent reviews on Google Maps, and read the low ratings too.</li>
<li>Ask for the <strong>all-in price</strong>: how a day is counted, delivery fee, overtime charges, holiday and Tet rates.</li>
<li>Take photos and a video of the vehicle when you collect it; note the fuel level and the odometer.</li>
<li>Ask what happens if the vehicle breaks down on the road, and about insurance for scrapes and bumps.</li>
<li>Book ahead for weekends, holidays, Tet and the cherry blossom season.</li></ol>

<h2 id="t6">Where to hire a vehicle in Da Lat</h2>
<p>A short list – see the full lists in each guide: ''' + e('thue-xe-may-da-lat', '14 motorbike and bicycle rental shops', '#t9') + ', ' + e('thue-xe-o-to-da-lat', 'car hire companies', '#t8') + ', ' + e('thue-xe-tu-lai-da-lat', 'self-drive car hire', '#t8') + ', ' + e('thue-xe-dien-da-lat', 'electric car hire', '#t8') + ', ' + e('thue-xe-dap-da-lat', 'bicycle rental', '#t8') + '''.</p>
<h3>Motorbikes</h3>
''' + table('en', XE_MAY[:5]) + '''
<h3>Self-drive cars, cars with driver, electric cars</h3>
''' + table('en', O_TO) + '''
<h3>Bicycles</h3>
''' + table('en', XE_DAP[:2], note=True) + '''
'''

en_faq = [
    ('How much does it cost to hire a vehicle in Da Lat?', '2026 reference prices: manual motorbikes about 80,000–110,000 VND/day, scooters about 100,000–150,000 VND/day; self-drive 4-seat cars about 600,000–900,000 VND/day, 7-seat about 800,000–1,200,000 VND/day; a 7-seat car with driver for a city tour about 1.2 million VND/day (excl. VAT).'),
    ('Do I need a driving licence to hire a vehicle in Da Lat?', 'Yes, except for mopeds under 50 cc (such as a Cub 50) – these need no licence but the rider must be at least 16. Motorbikes up to 125 cc need an A1 licence; cars need a class B licence (or an older B1/B2). Riding a motorbike up to 125 cc without a licence can mean a fine of about 2–4 million VND. Foreign visitors need an international driving permit (1968 Vienna Convention) with their original licence.'),
    ('How much is a car from Da Lat to Nha Trang?', 'Reference prices from May 2026: a 7-seat car with driver about 2.0–2.2 million VND one way, a 16-seat van about 2.5–2.8 million VND, excluding VAT.'),
    ('What should I hire for a day in Da Lat?', 'For 1–2 people, a motorbike by the day; for families and groups, a 7-seat car with driver for a full-day city tour (about 1.2 million VND); if you would rather not plan the day yourself, join a day tour.'),
    ('How do I find a reliable rental company in Da Lat?', 'Choose a place with many good recent reviews on Google Maps, ask for the all-in price and surcharges, photograph the vehicle when you collect it and ask about the breakdown policy. This guide lists rental companies with phone numbers so you can contact them directly.'),
]
en_toc = [('t1', 'Quick comparison of vehicle types'), ('t2', 'Which vehicle should you hire?'), ('t3', 'Documents and driving licences'),
          ('t4', 'Hiring a car to Nha Trang, Mui Ne, the airport'), ('t5', 'Tips for hiring from a reliable company'), ('t6', 'Where to hire a vehicle in Da Lat')]
en_more = [('thue-xe-may-da-lat', 'Motorbike rental in Da Lat: prices, paperwork, licence'), ('thue-xe-o-to-da-lat', 'Car hire in Da Lat: self-drive and with driver'),
           ('thue-xe-dap-da-lat', 'Bicycle rental in Da Lat: prices, tandem bikes, bike tours'), ('xe-jeep-da-lat', 'Jeeps in Da Lat: Langbiang, Cu Lan, jeep tours'),
           ('taxi-da-lat', 'Taxis in Da Lat'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'),
           ('tour-da-lat-1-ngay', 'Da Lat day tours'), ('di-da-lat-bang-gi', 'How to get to Da Lat')]
en_src = list(zip(SRC_URLS, [
    'Vietnamtourism – Da Lat vehicle rental directory (survey 10/2026, Vietnamese)',
    'LocalVietnam – Car with driver in Da Lat (5/2026, Vietnamese)',
    'Muaban.net – Self-drive car hire in Da Lat (Vietnamese)',
    'MIA.vn – Motorbike rental places in Da Lat 2026 (Vietnamese)',
    'LuatVietnam – A1 licences and bikes over 125 cc from 1/1/2025 (Vietnamese)',
    'MoMo – Fines for riding without a licence (Decree 168/2024, Vietnamese)']))

make('en', SLUG, DATE,
     'Vehicle hire in Da Lat 2026: motorbikes, self-drive cars, cars with driver – prices, where to hire | LaDo',
     'Vehicle hire in Da Lat 2026 – motorbikes, self-drive cars, cars with driver, bicycles: prices, how to choose and reliable places to hire',
     'Vehicle hire in Da Lat 2026: motorbikes about 80,000–150,000 VND/day, self-drive cars 600,000–1,200,000 VND/day, 7-seat car with driver about 1.2 million VND/day; cars to Nha Trang and Mui Ne, licence rules for foreigners, and rental companies with phone numbers.',
     'In Da Lat, picking the right vehicle makes the trip much easier. This guide compares every way to get around – <strong>motorbikes, self-drive cars, cars with driver, electric cars, bicycles and jeeps</strong> – '
     'with 2026 reference prices, the documents you need and a list of well-reviewed rental companies you can call directly.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Motorbikes, self-drive cars, cars with driver, electric cars, bicycles and jeeps compared: 2026 prices, licences, cars to Nha Trang and Mui Ne, and where to hire.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = '''
<h2 id="t1">탈것 종류 한눈에 비교</h2>
<div class="tblwrap"><table><thead><tr><th>종류</th><th>2026년 참고 요금</th><th>이런 분께</th><th>자세히</th></tr></thead><tbody>
<tr><td>수동 오토바이</td><td>하루 약 80,000–110,000동</td><td>1–2명, 오르막 운전에 익숙, 절약형</td><td>''' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + '''</td></tr>
<tr><td>스쿠터</td><td>하루 약 100,000–150,000동</td><td>대부분의 여행자, 시내·포장도로</td><td>''' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + '''</td></tr>
<tr><td>셀프 드라이브 4인승</td><td>하루 약 600,000–900,000동</td><td>자동차 면허 소지자, 소규모 일행, 가족</td><td>''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브') + '''</td></tr>
<tr><td>셀프 드라이브 7인승</td><td>하루 약 800,000–1,200,000동</td><td>가족, 5–7명 일행</td><td>''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브') + '''</td></tr>
<tr><td>기사 포함 7인승</td><td>시티 투어 하루 약 1,200,000동 (부가세 별도)</td><td>면허 없음, 어르신·어린이 동반</td><td>''' + k('thue-xe-o-to-da-lat', '달랏 자동차 대여') + '''</td></tr>
<tr><td>기사 포함 16인승</td><td>하루 약 1,300,000–1,800,000동</td><td>10–15명 단체</td><td>''' + k('thue-xe-o-to-da-lat', '달랏 자동차 대여') + '''</td></tr>
<tr><td>셀프 드라이브 전기차 (VF3 등)</td><td>VF3 하루 약 500,000–650,000동</td><td>시내 이동, 짧은 거리, 조용하고 깨끗한 차를 원할 때</td><td>''' + k('thue-xe-dien-da-lat', '달랏 전기차 대여') + '''</td></tr>
<tr><td>자전거</td><td>호수 주변 시간당 약 30,000–50,000동; 2인용 시간당 약 60,000–80,000동; 스포츠 자전거 하루 약 150,000동</td><td>쑤언흐엉 호수 산책, 체력 좋은 분</td><td>''' + k('thue-xe-dap-da-lat', '달랏 자전거 대여') + '''</td></tr>
<tr><td>지프</td><td>랑비앙 레이더 정상행 지프 1인 약 120,000동 또는 6인승 1대 720,000동; 꾸런 마을(Làng Cù Lần) 1인 약 150,000동</td><td>랑비앙 레이더 정상, 흙길·개울 건너기, 몽다오응우옌(Mộng Đào Nguyên)</td><td>''' + k('xe-jeep-da-lat', '달랏 지프') + '''</td></tr>
</tbody></table></div>
<p class="note">요금은 2026년에 업데이트된 대여 사이트와 여행 안내서를 모은 참고용입니다. 공휴일과 뗏(설)에는 보통 20–50% 비싸니, 차를 받기 전에 총액을 확인하세요.</p>

<h2 id="t2">어떤 탈것을 빌릴까?</h2>
<ul><li><strong>1–2명, 오토바이 면허 있음:</strong> 오토바이가 가장 싸고 자유롭습니다. 수동은 고갯길에, 스쿠터는 시내에 잘 맞습니다.</li>
<li><strong>3–7명 가족:</strong> 7인승 자동차. 산길 운전에 익숙한 사람이 있으면 셀프 드라이브, 아니면 기사 포함으로 빌리세요.</li>
<li><strong>8–15명 단체:</strong> 기사 포함 16인승. 1인당으로 나누면 택시를 여러 번 타는 것보다 대개 훨씬 쌉니다.</li>
<li><strong>일정을 직접 짜기 싫다면:</strong> ''' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''를 이용하세요.</li>
<li><strong>시내만, 저녁에, 비 오는 날:</strong> 하루 종일 차를 빌리는 것보다 ''' + k('taxi-da-lat', '택시나 차량 호출 앱') + '''이 편합니다.</li></ul>

<h2 id="t3">서류와 운전면허</h2>
<ul><li><strong>125cc 이하 오토바이:</strong> A1 면허 (2025년 1월 1일부터 발급된 A1은 125cc 이하만 운전 가능; 그 전에 발급된 A1은 175cc 미만까지 계속 운전 가능).</li>
<li><strong>125cc 초과 오토바이:</strong> 새로 시험을 보는 사람은 A 면허가 필요합니다.</li>
<li><strong>면허 없이 빌리기:</strong> 50cc 미만 모페드(일부 가게에 Cub 50 있음)만 합법이며, 운전자는 만 16세 이상이어야 합니다. 더 큰 오토바이를 면허 없이 타면 시행령 168/2024에 따라 약 200만–400만 동(125cc 이하)의 벌금을 받을 수 있습니다. 자세히: ''' + k('thue-xe-khong-can-bang-lai-da-lat', '달랏 면허 없이 다니기') + '''.</li>
<li><strong>자동차:</strong> B 면허(2025년 전에 발급된 B1, B2는 경과 규정에 따라 계속 사용), 신분증 또는 여권, 업체가 요구하면 보증금.</li>
<li><strong>외국인 여행자:</strong> 1968년 비엔나 협약에 따른 국제운전면허증과 원본 면허증이 함께 필요합니다. 없다면 기사 포함 차량을 빌리세요.</li></ul>

<h2 id="t4">나트랑, 무이네, 공항행 차량</h2>
<div class="tblwrap"><table><thead><tr><th>구간 (편도, 기사 포함 7인승)</th><th>2026년 참고 요금 (부가세 별도)</th></tr></thead><tbody>
<tr><td>''' + k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항 – 달랏 시내') + '''</td><td>약 400,000–450,000동</td></tr>
<tr><td>달랏 – 나트랑</td><td>약 2,000,000–2,200,000동</td></tr>
<tr><td>달랏 – 무이네</td><td>약 2,100,000–2,300,000동</td></tr>
<tr><td>달랏 – 호찌민시</td><td>약 3,700,000–4,200,000동</td></tr>
</tbody></table></div>
<p>전용 차량 요금, 합승 리무진, 칸레 고개(Đèo Khánh Lê) 상황, 무이네 가는 길: ''' + k('thue-xe-da-lat-di-nha-trang', '달랏에서 나트랑·무이네 차량 대여') + '''.</p>
<p>바다까지 이어서 가려면 ''' + k('lich-trinh-da-lat-mui-ne-5-ngay', '달랏 – 무이네 5일 일정') + '과 ' + k('di-da-lat-bang-gi', '달랏 가는 방법') + '''을 참고하세요.</p>

<h2 id="t5">믿을 만한 업체 고르는 요령</h2>
<ol><li>구글 지도에 최근 리뷰가 많은 곳을 고르고, 낮은 별점 리뷰도 읽어 보세요.</li>
<li><strong>총액</strong>을 확실히 물어보세요: 하루 계산 방식, 배달비, 시간 초과 요금, 공휴일·뗏 요금.</li>
<li>차를 받을 때 사진과 동영상을 찍고, 연료량과 주행거리를 기록하세요.</li>
<li>운행 중 고장 났을 때의 처리 방식과 접촉 사고 보험을 물어보세요.</li>
<li>주말, 공휴일, 뗏, 벚꽃(마이안다오) 시즌에는 미리 예약하세요.</li></ol>

<h2 id="t6">달랏 차량 대여처</h2>
<p>요약 목록입니다. 전체 목록은 각 글에서 보세요: ''' + k('thue-xe-may-da-lat', '오토바이·자전거 대여점 14곳', '#t9') + ', ' + k('thue-xe-o-to-da-lat', '자동차 대여 업체', '#t8') + ', ' + k('thue-xe-tu-lai-da-lat', '셀프 드라이브 대여처', '#t8') + ', ' + k('thue-xe-dien-da-lat', '전기차 대여처', '#t8') + ', ' + k('thue-xe-dap-da-lat', '자전거 대여처', '#t8') + '''.</p>
<h3>오토바이</h3>
''' + table('ko', XE_MAY[:5]) + '''
<h3>셀프 드라이브, 기사 포함, 전기차</h3>
''' + table('ko', O_TO) + '''
<h3>자전거</h3>
''' + table('ko', XE_DAP[:2], note=True) + '''
'''

ko_faq = [
    ('달랏 차량 대여 요금은 얼마인가요?', '2026년 참고: 수동 오토바이 하루 약 80,000–110,000동, 스쿠터 하루 약 100,000–150,000동; 셀프 드라이브 4인승 하루 약 600,000–900,000동, 7인승 약 800,000–1,200,000동; 기사 포함 7인승 시티 투어 하루 약 120만 동(부가세 별도)입니다.'),
    ('달랏에서 차량을 빌리려면 운전면허가 필요한가요?', '네. 50cc 미만 모페드(Cub 50 등)만 면허가 필요 없고, 운전자는 만 16세 이상이어야 합니다. 125cc 이하 오토바이는 A1 면허, 자동차는 B 면허(또는 예전 B1, B2)가 필요합니다. 125cc 이하 오토바이를 면허 없이 타면 약 200만–400만 동의 벌금을 받을 수 있습니다. 외국인은 1968년 비엔나 협약 국제운전면허증과 원본 면허증이 필요합니다.'),
    ('달랏에서 나트랑까지 차량 요금은 얼마인가요?', '2026년 5월 참고 요금으로 기사 포함 7인승 편도 약 200만–220만 동, 16인승 약 250만–280만 동이며 부가세 별도입니다.'),
    ('달랏에서 하루 동안 무엇을 빌리면 좋을까요?', '1–2명이면 오토바이 하루 대여, 가족이나 단체면 기사 포함 7인승으로 하루 시티 투어(약 120만 동), 일정을 직접 짜기 싫다면 1일 투어를 추천합니다.'),
    ('달랏에서 믿을 만한 대여 업체는 어떻게 찾나요?', '구글 지도에 최근 좋은 리뷰가 많은 곳을 고르고, 총액과 추가 요금을 묻고, 차를 받을 때 사진을 찍고, 고장 시 처리 방식을 확인하세요. 이 글에 바로 연락할 수 있는 업체 목록과 전화번호가 있습니다.'),
]
ko_toc = [('t1', '탈것 종류 한눈에 비교'), ('t2', '어떤 탈것을 빌릴까?'), ('t3', '서류와 운전면허'),
          ('t4', '나트랑, 무이네, 공항행 차량'), ('t5', '믿을 만한 업체 고르는 요령'), ('t6', '달랏 차량 대여처')]
ko_more = [('thue-xe-may-da-lat', '달랏 오토바이 대여: 요금, 절차, 면허'), ('thue-xe-o-to-da-lat', '달랏 자동차 대여: 셀프 드라이브와 기사 포함'),
           ('thue-xe-dap-da-lat', '달랏 자전거 대여: 요금, 2인용 자전거, 자전거 투어'), ('xe-jeep-da-lat', '달랏 지프: 랑비앙, 꾸런 마을, 지프 투어'),
           ('taxi-da-lat', '달랏 택시'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기'),
           ('tour-da-lat-1-ngay', '달랏 1일 투어'), ('di-da-lat-bang-gi', '달랏 가는 방법')]
ko_src = list(zip(SRC_URLS, [
    'Vietnamtourism – 달랏 차량 대여 목록 (2026년 10월 조사, 베트남어)',
    'LocalVietnam – 달랏 기사 포함 차량 (2026년 5월, 베트남어)',
    'Muaban.net – 달랏 셀프 드라이브 차량 (베트남어)',
    'MIA.vn – 2026년 달랏 오토바이 대여처 (베트남어)',
    'LuatVietnam – 2025년 1월 1일부터 A1 면허와 125cc 초과 오토바이 (베트남어)',
    'MoMo – 무면허 운전 벌금 (시행령 168/2024, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 차량 대여 2026: 오토바이, 셀프 드라이브, 기사 포함 차량 – 요금, 대여처 | LaDo',
     '달랏 차량 대여 2026 – 오토바이, 셀프 드라이브, 기사 포함 차량, 자전거: 요금, 고르는 법, 믿을 만한 대여처',
     '달랏 차량 대여 2026: 오토바이 하루 약 80,000–150,000동, 셀프 드라이브 하루 600,000–1,200,000동, 기사 포함 7인승 하루 약 120만 동; 나트랑·무이네행 차량, 외국인 면허 규정, 전화번호가 있는 대여 업체 목록.',
     '달랏에서는 알맞은 탈것을 고르면 여행이 훨씬 편해집니다. 이 글은 <strong>오토바이, 셀프 드라이브, 기사 포함 차량, 전기차, 자전거, 지프</strong> 등 모든 이동 수단을 '
     '2026년 참고 요금, 필요한 서류, 바로 전화할 수 있는 평점 좋은 대여 업체 목록과 함께 비교합니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '오토바이, 셀프 드라이브, 기사 포함 차량, 전기차, 자전거, 지프 비교: 2026년 요금, 면허, 나트랑·무이네행 차량, 대여처.'))

from builder import check_links
print('broken:', check_links())
