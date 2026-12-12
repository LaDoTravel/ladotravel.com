"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-may-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py; chỉ dịch mô tả và khu vực."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make
from danhba_dalat import XE_MAY, XE_DAP, local, pretty

SLUG = 'thue-xe-may-da-lat'
DATE = '2026-12-12'
VI = '../../../blog/'   # bài tiếng Việt chưa có bản dịch
SRC = [
    'https://www.vietnamtourism.com/vi/thue-xe-may-a-lat-huong-dan-toan-dien-cho-du-khach',
    'https://www.vietnamtourism.com/vi/rent/da-lat',
    'https://mia.vn/cam-nang-du-lich/top-dia-diem-thue-xe-may-da-lat-19448',
    'https://mytour.vn/vi/blog/cong-nghe/gia-thue-xe-may-da-lat-2026-cap-nhat-moi-nhat-va-thu-tuc-chi-tiet-tu-a-z-mytour.html',
    'https://muaban.net/xe-may/cho-thue-xe-may-tp-da-lat-lam-dong',
    'https://luatvietnam.vn/giao-thong/co-dung-tu-01-01-2025-di-xe-tren-125cm3-phai-thi-lai-bang-lai-863-98608-article.html',
    'https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77',
    'https://vietcetera.com/en/why-many-foreigners-ride-illegally-in-vietnam-without-realizing-it',
]

# ---- dịch mô tả + khu vực trong danh bạ (tên, số điện thoại giữ nguyên)
AREA = {
    'en': {'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat', 'Lâm Viên – Đà Lạt': 'Lam Vien ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat', 'Đà Lạt': 'Da Lat'},
    'ko': {'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동', 'Lâm Viên – Đà Lạt': '달랏 럼비엔 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동', 'Đà Lạt': '달랏'},
}
DESC = {
    'en': {
        'DV Cho Thuê Xe Máy QT Đà Lạt': 'Motorbikes; the shop says bikes are serviced regularly, 24/7 help if a bike breaks down',
        'Dịch vụ cho thuê xe máy giá rẻ TRI ÂN': 'Motorbikes, open 24 hours',
        'Cho thuê xe máy Đà Lạt – Mr Nguyên': 'Free delivery in the centre, 2 helmets included; open 6:00–21:00',
        'Motobike For Rent': 'Motorbike rental agent; open 7:00–21:00',
        'Thuê xe máy Đà Lạt – An Dân': 'Scooters and manual bikes; open 6:30–22:00',
        'Thuê xe máy – Tài Đà Lạt': 'Scooters and manual bikes; delivery to you, 2 raincoats included; listed at "100k/day"',
        'Thuê xe máy Đà Lạt Lavender': 'Scooters and manual bikes; delivery in the city, luggage storage; listed at "80,000 VND/day"',
        "Hai's Motorbike Rentals": 'Many bike types; free delivery, 2 helmets included',
        'Happy Scooter Rental Dalat': 'Scooters, open 24 hours',
        'Thuê xe máy Minh Trung': 'Newer scooters; delivery and pickup where you stay',
        'C9bikes – Dalat bicycle rental & Tours': 'Bicycles by the hour, day or week; cycling tours',
        'Lá Station – Cho thuê xe đạp Đà Lạt': 'Sports bicycles; open mornings and early evenings',
        'Thuê xe đạp Đà Lạt': 'Open 7:00–19:00',
        'Dalat Mountain Bike rental': 'Mountain bikes; also rents motorbikes and cars',
    },
    'ko': {
        'DV Cho Thuê Xe Máy QT Đà Lạt': '오토바이; 업체 설명으로는 정기 정비, 고장 시 24시간 지원',
        'Dịch vụ cho thuê xe máy giá rẻ TRI ÂN': '오토바이, 24시간 영업',
        'Cho thuê xe máy Đà Lạt – Mr Nguyên': '시내 무료 배달, 헬멧 2개 제공; 6:00–21:00 영업',
        'Motobike For Rent': '오토바이 대여점; 7:00–21:00 영업',
        'Thuê xe máy Đà Lạt – An Dân': '스쿠터, 수동 오토바이; 6:30–22:00 영업',
        'Thuê xe máy – Tài Đà Lạt': '스쿠터, 수동 오토바이; 배달 가능, 우비 2벌 제공; "1일 100k" 게시',
        'Thuê xe máy Đà Lạt Lavender': '스쿠터, 수동 오토바이; 시내 배달, 짐 보관; "1일 80,000동" 게시',
        "Hai's Motorbike Rentals": '다양한 차종; 무료 배달, 헬멧 2개 제공',
        'Happy Scooter Rental Dalat': '스쿠터, 24시간 영업',
        'Thuê xe máy Minh Trung': '신형 스쿠터; 숙소로 배달·회수',
        'C9bikes – Dalat bicycle rental & Tours': '자전거 시간·일·주 단위 대여; 자전거 투어',
        'Lá Station – Cho thuê xe đạp Đà Lạt': '스포츠 자전거; 오전과 초저녁 영업',
        'Thuê xe đạp Đà Lạt': '7:00–19:00 영업',
        'Dalat Mountain Bike rental': '산악자전거; 오토바이·자동차도 대여',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'LaDo Travel <strong>takes no advertising money or commission</strong> from these businesses and has not tried every one – call to ask the price and deposit, and look at the bike before renting. '
           'Phone numbers are Vietnamese; most shops also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           'LaDo Travel은 이 업체들로부터 <strong>광고비나 수수료를 받지 않으며</strong> 모든 곳을 직접 이용해 보지는 않았습니다. 대여 전에 전화로 요금과 보증금을 묻고 차량을 직접 확인하세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows, note=True):
    h = HEAD[lang]
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % h]
    for name, desc, addr, ph, star, n in rows:
        q = html.escape(name + ' ' + (addr if 'Đà Lạt' in addr else addr + ' Đà Lạt'), quote=True)
        maps = 'https://www.google.com/maps/search/' + re.sub(r'\s+', '+', q)
        if ph:
            contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        else:
            contact = '<a href="%s" rel="noopener nofollow" target="_blank">%s</a>' % (maps, {'en': 'see on Maps', 'ko': '지도에서 보기'}[lang])
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(DESC[lang][name]), html.escape(AREA[lang][addr]), contact, maps,
                      star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    if note:
        out.append(NOTE[lang])
    return '\n'.join(out)


# ---------------- ENGLISH ----------------
en_body = '''<h2 id="t1">Quick facts</h2>
<p class="tip">📞 Want to book now? Jump to the <a href="#t9">list of 14 motorbike and bicycle rental shops with phone and Zalo numbers</a>.</p>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details (reference)</th></tr></thead><tbody>
<tr><td>Manual bike (Wave, Sirius…)</td><td>About 80,000–110,000 VND/day</td></tr>
<tr><td>Scooter (Vision, Lead, Air Blade…)</td><td>About 100,000–150,000 VND/day; newer or bigger bikes up to 200,000 VND at some shops</td></tr>
<tr><td>Holidays, Tet</td><td>Usually 20–50% more – book ahead</td></tr>
<tr><td>Documents</td><td>ID card or passport; a driving licence valid for the bike</td></tr>
<tr><td>Deposit</td><td>Varies: the shop keeps an ID document, or takes a cash deposit</td></tr>
<tr><td>Delivery</td><td>Many shops deliver to and collect from your hotel; some include raincoats</td></tr>
</tbody></table></div>
<p class="note">Prices are compiled from rental guides and directories updated in 2026 and are for reference only. Confirm the price, deposit and return time before you take the bike.</p>

<h2 id="t2">Da Lat motorbike rental prices</h2>
<div class="tblwrap"><table><thead><tr><th>Bike type</th><th>Price/day (reference)</th><th>Good for</th></tr></thead><tbody>
<tr><td>110cc manual</td><td>About 80,000–110,000 VND</td><td>Riders used to gears, hills, tight budgets</td></tr>
<tr><td>Standard scooter 110–125cc</td><td>About 100,000–150,000 VND</td><td>Most visitors; city riding and paved roads</td></tr>
<tr><td>150–160cc scooter, newer models</td><td>Higher; about 150,000–200,000 VND at some shops</td><td>Riders with the right licence (see the licence section)</td></tr>
<tr><td>Vintage-style Cub 50</td><td>About 120,000–130,000 VND (some shops)</td><td>Photos, short rides near the centre</td></tr>
</tbody></table></div>
<ul><li><strong>Longer rentals:</strong> many shops give a discount for a week or for several bikes.</li>
<li><strong>Through your hotel:</strong> convenient but usually a little more expensive than renting direct.</li>
<li><strong>Fuel:</strong> bikes usually come with just enough to reach the nearest petrol station; return it at the same level or as agreed.</li>
<li><strong>Helmets:</strong> usually included; ask for one that fits, with a visor – early mornings in Da Lat are cold.</li></ul>

<h2 id="t3">Paperwork and deposit</h2>
<p>The process is usually quick: show your ID, sign a rental note (or confirm by message), photograph the bike's condition, then take the key. Common deposit types:</p>
<ul><li><strong>The shop keeps your ID card or passport</strong> – the most common option for Vietnamese renters.</li>
<li><strong>A cash deposit</strong> instead of documents – the amount depends on the bike; ask and get a receipt.</li>
<li><strong>Some shops ask for no deposit</strong>, only ID and a licence, or the details of your hotel room in Da Lat.</li></ul>
<p>Ask in advance: how a "day" is counted (24 hours or calendar day), delivery fees outside the centre, late-return fees, and who pays if the bike breaks down on the road.</p>

<h2 id="t4">Driving licence: new rules from 2025</h2>
<p>Vietnam's 2024 Law on Road Traffic Order and Safety, in force from <strong>1 January 2025</strong>, changed the motorbike licence classes:</p>
<ul><li><strong>A1 licences issued from 1 Jan 2025</strong>: two-wheel motorbikes <strong>up to 125 cc</strong> (or electric up to 11 kW) – enough for most manual bikes and standard scooters.</li>
<li><strong>A1 licences issued before 1 Jan 2025</strong>: still valid for bikes from 50 cc to under 175 cc as before, no need to exchange.</li>
<li><strong>Bikes over 125 cc</strong> (such as some 150–160cc scooters) for holders of the new licence: a <strong>class A licence</strong> is required.</li>
<li>Mopeds under 50 cc (Cub 50…) need no licence, but the rider must be at least 16.</li></ul>
<p><strong>Fines for riding without a licence</strong> under Decree 168/2024: about <strong>2–4 million VND</strong> for bikes up to 125 cc and <strong>6–8 million VND</strong> for bikes over 125 cc. On top of the fine, if you have an accident without a valid licence, insurance will almost certainly not pay.</p>
<p><strong>Foreign visitors:</strong> Vietnam only recognises an <strong>International Driving Permit (IDP) under the 1968 Vienna Convention</strong>, carried together with your original licence. IDPs under the 1949 Geneva Convention (issued by the USA, Canada, Australia and others) are not valid in Vietnam. Without valid documents, choose a car with driver, a taxi or a tour.</p>

<h2 id="t5">Manual bike or scooter?</h2>
<ul><li><strong>Scooter:</strong> easy to ride, good for less experienced riders and city trips. On long descents you brake a lot – brake gently and evenly, don't squeeze hard all the way down.</li>
<li><strong>Manual bike:</strong> cheaper, and on descents you can use a low gear for <strong>engine braking</strong>, which saves the brakes – good for passes such as Prenn, Ta Nung, the road up <a href="../nui-langbiang-da-lat/index.html">Langbiang</a> or the Cau Dat tea hills.</li>
<li>Two people riding up steep hills: pick 125cc or more (within your licence) so the bike doesn't struggle.</li></ul>

<h2 id="t6">Check the bike before you ride off</h2>
<ol><li><strong>Brakes:</strong> test both, ride slowly a few metres in the yard.</li>
<li><strong>Tyres:</strong> check the tread, cracks and pressure.</li>
<li><strong>Lights, horn, indicators, mirrors</strong> – essential in fog.</li>
<li><strong>Fuel</strong> level, and whether the gauges work.</li>
<li><strong>Take photos and a video</strong> around the bike (scratches, cracked plastic) and of the odometer, ideally with the owner present.</li>
<li>Save the shop's phone number and ask whether they help if the bike breaks down on the road.</li></ol>

<h2 id="t7">Tips for riding in Da Lat</h2>
<ul><li><strong>Hills and passes:</strong> slow down early before long descents; on a manual bike shift to a low gear. Never coast downhill with the engine off.</li>
<li><strong>Fog</strong> (most common on dry-season mornings, on passes and cloud-watching hills): lights on, ride slowly, keep your distance; if it is too thick, pull over somewhere safe and wait.</li>
<li><strong>Afternoon rain in the wet season</strong> (about May–October): roads get slippery fast, especially where pine needles lie. Carry a raincoat; sheltering for 20–30 minutes usually lets the rain pass.</li>
<li><strong>Dirt roads up to <a href="../san-may-da-lat/index.html">cloud-watching hills</a></strong> (Da Phu, Du Sinh…): only go when it is dry, ride in a group; if a section is too steep, park and walk.</li>
<li><strong>Cloud hunting at 4–5 a.m.:</strong> it is dark and about 10–15°C – wear a warm jacket and gloves, and a face mask.</li>
<li><strong>Parking:</strong> use attended parking, and ask the price first at busy sights.</li>
<li>Never carry more than 2 people, always fasten your helmet strap, and don't drink and ride.</li></ul>

<h2 id="t8">Motorbike, taxi or tour?</h2>
<div class="tblwrap"><table><thead><tr><th>Option</th><th>Choose it when</th></tr></thead><tbody>
<tr><td>Rent a motorbike</td><td>1–2 people, valid licence, comfortable on hills, want freedom to reach far-off hills, lakes and cafés</td></tr>
<tr><td>Taxi, ride-hailing</td><td>Getting around the centre, in the evening, in the rain, or without a licence</td></tr>
<tr><td>Car with driver</td><td>Families, groups of 4–7, older relatives or small children – see <a href="''' + VI + '''thue-xe-o-to-da-lat/index.html">car rental in Da Lat</a> (in Vietnamese)</td></tr>
<tr><td>Day tour</td><td>You don't want to plan, or want a guide – see <a href="''' + VI + '''tour-da-lat-1-ngay/index.html">Da Lat day tours</a> (in Vietnamese)</td></tr>
</tbody></table></div>
<h2 id="t9">Motorbike and bicycle rental shops</h2>
<p>The shops below have many good reviews on Google Maps. Call or message on Zalo directly to ask about bikes, prices and delivery.</p><h3>Motorbikes and scooters</h3>''' + table('en', XE_MAY, note=False) + '<h3>Bicycles</h3>' + table('en', XE_DAP)

en_faq = [
    ('How much does it cost to rent a motorbike in Da Lat per day?', 'According to guides updated in 2026, manual bikes cost about 80,000–110,000 VND/day and standard scooters about 100,000–150,000 VND/day; newer or bigger bikes can reach about 200,000 VND at some shops. Prices usually rise 20–50% at holidays and Tet.'),
    ('What documents do I need to rent a motorbike in Da Lat?', 'Usually an ID card or passport and a driving licence valid for the bike. Many shops keep a document as a deposit or take a cash deposit; some ask for no deposit.'),
    ('Can foreigners legally ride a motorbike in Da Lat?', 'Only with a licence Vietnam recognises: an International Driving Permit under the 1968 Vienna Convention, carried with your original licence. IDPs under the 1949 Geneva Convention are not valid in Vietnam. Otherwise take a taxi, a car with driver or a tour.'),
    ('What size bike does an A1 licence cover?', 'An A1 licence issued from 1 January 2025 covers two-wheel motorbikes up to 125 cc (or electric up to 11 kW). A1 licences issued before that date still cover 50 to under 175 cc. Bikes over 125 cc need a class A licence for holders of the new licence.'),
    ('What is the fine for riding without a licence?', 'Under Decree 168/2024, about 2–4 million VND for bikes up to 125 cc and 6–8 million VND for bikes over 125 cc. Without a valid licence, insurance usually does not pay after an accident either.'),
    ('Is a manual bike or a scooter better for Da Lat?', 'Scooters are easier in the city; manual bikes are cheaper and let you use a low gear for engine braking on descents, which saves the brakes – better for passes and hill roads.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Rental prices'), ('t3', 'Paperwork and deposit'), ('t4', 'Driving licence: new rules from 2025'),
          ('t5', 'Manual bike or scooter?'), ('t6', 'Check the bike'), ('t7', 'Tips for riding in Da Lat'),
          ('t8', 'Motorbike, taxi or tour?'), ('t9', 'Motorbike and bicycle rental shops')]
en_more = [('da-lat-co-gi-choi', 'Things to do in Da Lat'), ('san-may-da-lat', 'Cloud hunting in Da Lat'),
           ('nui-langbiang-da-lat', 'Langbiang Mountain, Da Lat'), ('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake, Da Lat'),
           ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights')]
en_src = list(zip(SRC, [
    'Vietnamtourism – Renting a motorbike in Da Lat 2026 (Vietnamese)',
    'Vietnamtourism – Da Lat rental directory (Google Maps survey, Oct 2026, Vietnamese)',
    'MIA.vn – Where to rent a motorbike in Da Lat 2026 (Vietnamese)',
    'Mytour – Da Lat motorbike rental prices 2026 (Vietnamese)',
    'Muaban.net – Da Lat motorbike rental price list (Vietnamese)',
    'LuatVietnam – A1 licences and bikes over 125 cc from 1 Jan 2025 (Vietnamese)',
    'MoMo – Fines for riding without a licence under Decree 168/2024 (Vietnamese)',
    'Vietcetera – Why many foreigners ride illegally in Vietnam without realising it']))

make('en', SLUG, DATE,
     'Da Lat motorbike rental 2026: prices, licence, deposit, tips | LaDo',
     'Da Lat motorbike rental 2026 – prices, paperwork, licence rules and tips for riding hills safely',
     'Da Lat motorbike rental prices 2026: manual bikes about 80,000–110,000 VND/day, scooters about 100,000–150,000 VND/day. Deposit, licence rules for foreigners (1968 IDP), fines, bike checks and tips for hills and fog, plus 14 rental shops with phone numbers.',
     'A motorbike is the freest and cheapest way to explore Da Lat: manual bikes cost about <strong>80,000–110,000 VND a day</strong> and scooters about <strong>100,000–150,000 VND a day</strong>, and many shops deliver to your hotel. But Da Lat has steep hills, mountain passes, fog and afternoon rain – this guide covers prices, paperwork, the new licence rules and what you need to know to ride safely.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'Rental prices 2026, deposit, licence rules for foreigners, fines, hill and fog tips, and 14 shops to contact directly.'))

# ---------------- KOREAN ----------------
ko_body = '''<h2 id="t1">한눈에 보기</h2>
<p class="tip">📞 바로 연락하고 싶다면 <a href="#t9">전화·잘로 번호가 있는 오토바이·자전거 대여점 14곳 목록</a>을 보세요.</p>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보 (참고)</th></tr></thead><tbody>
<tr><td>수동 오토바이 (Wave, Sirius 등)</td><td>1일 약 80,000–110,000동</td></tr>
<tr><td>스쿠터 (Vision, Lead, Air Blade 등)</td><td>1일 약 100,000–150,000동; 신형·대형은 일부 업체에서 200,000동까지</td></tr>
<tr><td>공휴일, 뗏(설)</td><td>보통 20–50% 인상 – 미리 예약하세요</td></tr>
<tr><td>서류</td><td>신분증 또는 여권; 차종에 맞는 운전면허</td></tr>
<tr><td>보증금</td><td>업체마다 다름: 신분증을 맡기거나 현금 보증금</td></tr>
<tr><td>배달</td><td>많은 업체가 호텔로 배달·회수, 우비를 주는 곳도 있음</td></tr>
</tbody></table></div>
<p class="note">요금은 2026년에 업데이트된 대여 안내서와 업체 목록을 종합한 참고용입니다. 차량을 받기 전에 요금, 보증금, 반납 시간을 꼭 확인하세요.</p>

<h2 id="t2">달랏 오토바이 대여 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차종</th><th>1일 요금 (참고)</th><th>추천 대상</th></tr></thead><tbody>
<tr><td>110cc 수동</td><td>약 80,000–110,000동</td><td>기어 조작에 익숙한 사람, 언덕길, 저예산</td></tr>
<tr><td>일반 스쿠터 110–125cc</td><td>약 100,000–150,000동</td><td>대부분의 여행자, 시내와 포장도로</td></tr>
<tr><td>150–160cc 스쿠터, 신형</td><td>더 비쌈; 일부 업체 약 150,000–200,000동</td><td>해당 면허 소지자 (면허 항목 참고)</td></tr>
<tr><td>클래식 스타일 커브 50</td><td>약 120,000–130,000동 (일부 업체)</td><td>사진 촬영, 시내 근처 산책</td></tr>
</tbody></table></div>
<ul><li><strong>장기 대여:</strong> 일주일 단위나 여러 대를 빌리면 할인해 주는 곳이 많습니다.</li>
<li><strong>호텔 통해 대여:</strong> 편리하지만 직접 빌리는 것보다 보통 조금 비쌉니다.</li>
<li><strong>연료:</strong> 보통 가까운 주유소까지 갈 만큼만 들어 있습니다. 받을 때와 같은 양으로, 또는 합의한 대로 반납하세요.</li>
<li><strong>헬멧:</strong> 보통 무료 제공. 머리에 맞고 바람막이가 있는 것을 달라고 하세요 – 달랏의 이른 아침은 춥습니다.</li></ul>

<h2 id="t3">절차와 보증금</h2>
<p>절차는 보통 아주 간단합니다. 신분증을 보여 주고, 대여 확인서에 서명(또는 메시지로 확인)하고, 차량 상태를 사진으로 남긴 뒤 열쇠를 받습니다. 흔한 보증금 방식:</p>
<ul><li><strong>신분증이나 여권을 맡기기</strong> – 베트남 현지인에게 가장 흔한 방식.</li>
<li><strong>서류 대신 현금 보증금</strong> – 금액은 차종에 따라 다르니 물어보고 영수증을 받으세요.</li>
<li><strong>보증금 없이</strong> 신분증과 면허만, 또는 달랏 숙소 정보만 요구하는 곳도 있습니다.</li></ul>
<p>미리 물어볼 것: "하루" 계산 방식(24시간 또는 날짜 기준), 시내 밖 배달비, 늦은 반납 요금, 운행 중 고장 시 비용 부담.</p>

<h2 id="t4">운전면허: 2025년부터 바뀐 규정</h2>
<p><strong>2025년 1월 1일</strong>부터 시행된 베트남 2024년 도로교통질서·안전법은 오토바이 면허 등급을 바꾸었습니다.</p>
<ul><li><strong>2025년 1월 1일 이후 발급된 A1 면허</strong>: <strong>125cc 이하</strong> 이륜 오토바이(또는 11kW 이하 전기) – 대부분의 수동 오토바이와 일반 스쿠터에 충분합니다.</li>
<li><strong>2025년 1월 1일 이전 발급된 A1 면허</strong>: 기존처럼 50cc 이상 175cc 미만 운전 가능, 교체 불필요.</li>
<li><strong>125cc 초과</strong>(일부 150–160cc 스쿠터 등)는 새 면허 소지자의 경우 <strong>A 등급 면허</strong>가 필요합니다.</li>
<li>50cc 미만(커브 50 등)은 면허가 필요 없지만 만 16세 이상이어야 합니다.</li></ul>
<p><strong>무면허 운전 벌금</strong>(시행령 168/2024): 125cc 이하 약 <strong>200만–400만 동</strong>, 125cc 초과 <strong>600만–800만 동</strong>. 벌금 외에도 유효한 면허 없이 사고가 나면 보험은 거의 확실히 보상하지 않습니다.</p>
<p><strong>외국인 여행자:</strong> 베트남은 <strong>1968년 비엔나 협약에 따른 국제운전면허증(IDP)</strong>만 인정하며, 본국 면허증을 함께 지참해야 합니다. 1949년 제네바 협약 IDP(미국, 캐나다, 호주 등에서 발급)는 베트남에서 효력이 없습니다. 유효한 서류가 없다면 기사 포함 차량, 택시, 투어를 선택하세요.</p>

<h2 id="t5">수동 오토바이와 스쿠터, 어느 쪽?</h2>
<ul><li><strong>스쿠터:</strong> 운전이 쉬워 초보자와 시내 이동에 적합합니다. 긴 내리막에서는 브레이크를 많이 쓰게 되니 꽉 잡고 있지 말고 부드럽고 고르게 나눠 잡으세요.</li>
<li><strong>수동 오토바이:</strong> 더 저렴하고, 내리막에서 낮은 기어로 <strong>엔진 브레이크</strong>를 쓸 수 있어 브레이크 마모가 적습니다 – 쁘렌, 따눙 고개, 랑비앙(Langbiang) 가는 길, 꺼우닷 차밭 같은 길에 좋습니다.</li>
<li>두 사람이 가파른 언덕을 오른다면 (면허 범위 안에서) 125cc 이상을 고르세요.</li></ul>

<h2 id="t6">출발 전 차량 점검</h2>
<ol><li><strong>브레이크:</strong> 앞뒤 모두 잡아 보고 마당에서 천천히 몇 미터 달려 보세요.</li>
<li><strong>타이어:</strong> 트레드, 균열, 공기압 확인.</li>
<li><strong>전조등, 경적, 방향지시등, 거울</strong> – 안개 속에서 꼭 필요합니다.</li>
<li><strong>연료</strong> 잔량과 계기판 작동 여부.</li>
<li>차량 주변(긁힘, 깨진 플라스틱)과 주행거리를 <strong>사진·영상으로 기록</strong>하세요. 업주가 함께 있으면 더 좋습니다.</li>
<li>업체 전화번호를 저장하고, 운행 중 고장 나면 도와주는지 물어보세요.</li></ol>

<h2 id="t7">달랏 운전 요령</h2>
<ul><li><strong>언덕과 고개:</strong> 긴 내리막 전에 미리 속도를 줄이고, 수동은 낮은 기어로. 시동을 끄고 내려가지 마세요.</li>
<li><strong>안개</strong>(건기 아침, 고갯길과 운해 언덕에서 가장 잦음): 전조등을 켜고 천천히, 차간 거리를 두세요. 너무 짙으면 안전한 곳에 세우고 기다리세요.</li>
<li><strong>우기 오후 비</strong>(약 5–10월): 길이 금세 미끄러워지며, 특히 솔잎이 깔린 구간이 위험합니다. 우비를 챙기고 20–30분 비를 피하면 보통 그칩니다.</li>
<li><strong><a href="../san-may-da-lat/index.html">운해 언덕</a>으로 가는 비포장길</strong>(다푸, 주신 등): 마른 날에만, 일행과 함께 가세요. 너무 가파른 구간은 오토바이를 세워 두고 걸어가세요.</li>
<li><strong>새벽 4–5시 운해 보기:</strong> 어둡고 약 10–15°C로 춥습니다 – 따뜻한 겉옷, 장갑, 마스크를 챙기세요.</li>
<li><strong>주차:</strong> 관리인이 있는 주차장을 이용하고, 붐비는 명소에서는 요금을 먼저 물어보세요.</li>
<li>2명 넘게 타지 말고, 헬멧 끈을 꼭 채우고, 음주 운전은 절대 하지 마세요.</li></ul>

<h2 id="t8">오토바이, 택시, 투어 중 무엇을?</h2>
<div class="tblwrap"><table><thead><tr><th>방법</th><th>이럴 때 선택</th></tr></thead><tbody>
<tr><td>오토바이 대여</td><td>1–2명, 유효한 면허, 언덕길에 익숙, 먼 언덕·호수·카페를 자유롭게 가고 싶을 때</td></tr>
<tr><td>택시, 차량 호출 앱</td><td>시내 이동, 저녁, 비 오는 날, 면허가 없을 때</td></tr>
<tr><td>기사 포함 차량</td><td>가족, 4–7명 일행, 어르신이나 어린아이 동반 – <a href="''' + VI + '''thue-xe-o-to-da-lat/index.html">달랏 차량 대여</a>(베트남어) 참고</td></tr>
<tr><td>1일 투어</td><td>일정을 직접 짜기 싫거나 가이드가 필요할 때 – <a href="''' + VI + '''tour-da-lat-1-ngay/index.html">달랏 1일 투어</a>(베트남어) 참고</td></tr>
</tbody></table></div>
<h2 id="t9">오토바이·자전거 대여점 목록</h2>
<p>아래 업체들은 구글 지도에서 좋은 리뷰가 많은 곳입니다. 전화나 잘로로 직접 차량, 요금, 배달을 문의하세요.</p><h3>오토바이·스쿠터</h3>''' + table('ko', XE_MAY, note=False) + '<h3>자전거</h3>' + table('ko', XE_DAP)

ko_faq = [
    ('달랏 오토바이 대여는 하루에 얼마인가요?', '2026년 안내서 기준 수동 오토바이 1일 약 80,000–110,000동, 일반 스쿠터 약 100,000–150,000동이며, 신형·대형은 일부 업체에서 약 200,000동까지 받습니다. 공휴일과 뗏(설)에는 보통 20–50% 오릅니다.'),
    ('달랏에서 오토바이를 빌릴 때 어떤 서류가 필요한가요?', '보통 신분증이나 여권, 차종에 맞는 운전면허가 필요합니다. 서류를 보증금으로 맡기거나 현금 보증금을 받는 곳이 많고, 보증금이 없는 곳도 있습니다.'),
    ('한국인이 달랏에서 오토바이를 운전할 수 있나요?', '베트남은 1968년 비엔나 협약 국제운전면허증(본국 면허증 지참)만 인정합니다. 1949년 제네바 협약 국제운전면허증은 베트남에서 효력이 없습니다. 유효한 면허가 없다면 택시, 기사 포함 차량, 투어를 이용하세요.'),
    ('A1 면허로 몇 cc까지 탈 수 있나요?', '2025년 1월 1일 이후 발급된 A1 면허는 125cc 이하(또는 11kW 이하 전기) 이륜 오토바이, 그 이전 발급분은 50cc 이상 175cc 미만입니다. 새 면허 소지자가 125cc 초과를 타려면 A 등급 면허가 필요합니다.'),
    ('무면허 운전 벌금은 얼마인가요?', '시행령 168/2024에 따라 125cc 이하 약 200만–400만 동, 125cc 초과 600만–800만 동입니다. 유효한 면허가 없으면 사고 시 보험도 보통 보상하지 않습니다.'),
    ('달랏에서는 수동 오토바이와 스쿠터 중 무엇이 좋나요?', '스쿠터는 시내에서 편하고, 수동 오토바이는 더 저렴하며 내리막에서 낮은 기어로 엔진 브레이크를 쓸 수 있어 고갯길과 언덕길에 더 적합합니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '대여 요금'), ('t3', '절차와 보증금'), ('t4', '운전면허: 2025년 새 규정'),
          ('t5', '수동 vs 스쿠터'), ('t6', '출발 전 점검'), ('t7', '달랏 운전 요령'),
          ('t8', '오토바이, 택시, 투어 비교'), ('t9', '오토바이·자전거 대여점 목록')]
ko_more = [('da-lat-co-gi-choi', '달랏 가볼 만한 곳'), ('san-may-da-lat', '달랏 운해 보기'), ('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'),
           ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'), ('thac-da-lat', '달랏 폭포 총정리')]
ko_src = list(zip(SRC, [
    'Vietnamtourism – 2026 달랏 오토바이 대여 안내 (베트남어)',
    'Vietnamtourism – 달랏 대여 업체 목록 (2026년 10월 구글 지도 조사, 베트남어)',
    'MIA.vn – 2026 달랏 오토바이 대여점 (베트남어)',
    'Mytour – 2026 달랏 오토바이 대여 요금 (베트남어)',
    'Muaban.net – 달랏 오토바이 대여 요금표 (베트남어)',
    'LuatVietnam – 2025년 1월 1일부터 A1 면허와 125cc 초과 차량 (베트남어)',
    'MoMo – 시행령 168/2024 무면허 운전 벌금 (베트남어)',
    'Vietcetera – 많은 외국인이 모르고 불법 운전하는 이유 (영어)']))

make('ko', SLUG, DATE,
     '달랏 오토바이 대여 2026: 요금, 면허, 보증금, 운전 요령 | LaDo',
     '달랏 오토바이 대여 2026 – 요금, 절차, 면허 규정과 언덕길 안전 운전 요령',
     '2026년 달랏 오토바이 대여 요금: 수동 1일 약 80,000–110,000동, 스쿠터 약 100,000–150,000동. 보증금, 외국인 면허 규정(1968 비엔나 협약), 벌금, 차량 점검, 언덕·안개 운전 요령과 연락처가 있는 대여점 14곳.',
     '오토바이는 달랏을 가장 자유롭고 저렴하게 둘러보는 방법입니다. 수동 오토바이는 <strong>하루 약 80,000–110,000동</strong>, 스쿠터는 <strong>하루 약 100,000–150,000동</strong>이고, 많은 업체가 호텔로 배달해 줍니다. 하지만 달랏은 언덕과 고개, 안개, 오후 비가 많습니다 – 요금, 절차, 새 면허 규정과 안전하게 달리기 위해 알아야 할 것을 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '2026 대여 요금, 보증금, 외국인 면허 규정, 벌금, 언덕·안개 운전 요령, 직접 연락할 수 있는 업체 14곳.'))

from builder import check_links
print('broken:', check_links())
