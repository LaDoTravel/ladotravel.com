"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-o-to-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (O_TO); chỉ dịch mô tả và khu vực."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import O_TO, local, pretty

SLUG = 'thue-xe-o-to-da-lat'
DATE = '2026-12-13'
VI = '../../../blog/'   # bài tiếng Việt chưa có bản dịch
SRC = [
    'https://localvietnam.com/?p=129087',
    'https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong',
    'https://www.vietnamtourism.com/vi/rent/da-lat',
    'https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77',
    'https://vietcetera.com/en/why-many-foreigners-ride-illegally-in-vietnam-without-realizing-it',
]
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu đã có, không thì tới bài tiếng Việt (ghi chú ngôn ngữ)."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


AREA = {
    'en': {'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat', 'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lang Biang – Đà Lạt': '달랏 랑비앙 동', 'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars and cars with driver',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Cars with driver, 4, 7 and 16 seats; airport transfers, tours, trips to other provinces',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Day tours, cloud-hunting tours, airport transfers, wedding cars',
        'Amazing Xanh Đà Lạt': 'Self-drive electric cars (VF3 and other models)',
    },
    'ko': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카',
        'Amazing Xanh Đà Lạt': '셀프 드라이브 전기차 (VF3 등)',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'LaDo Travel <strong>takes no advertising money or commission</strong> from these businesses and has not tried every one – ask for the full price, surcharges and what is included before booking. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           'LaDo Travel은 이 업체들로부터 <strong>광고비나 수수료를 받지 않으며</strong> 모든 곳을 직접 이용해 보지는 않았습니다. 예약 전에 총액, 추가 요금, 포함 내역을 꼭 물어보세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows):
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
    out.append(NOTE[lang])
    return '\n'.join(out)


# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''<h2 id="t1">Self-drive or car with driver?</h2>
<p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle rental in Da Lat – every option compared') + '''. 📞 Want to book now? Jump to the <a href="#t8">list of car rental businesses with phone and Zalo numbers</a>.</p>
<div class="tblwrap"><table><thead><tr><th></th><th>Self-drive car</th><th>Car with driver</th></tr></thead><tbody>
<tr><td>Good for</td><td>People with a car licence who are used to mountain roads</td><td>Families, big groups, people without a licence or who would rather not drive</td></tr>
<tr><td>Price</td><td>Cheaper; fuel and parking not included</td><td>Higher; usually includes the driver and fuel for the agreed route</td></tr>
<tr><td>Freedom</td><td>Go wherever, whenever you like</td><td>Follows the agreed schedule; extra hours cost more</td></tr>
<tr><td>Risk</td><td>You are responsible for scrapes and traffic-camera fines</td><td>The driver knows the roads and where to park</td></tr>
</tbody></table></div>
<p class="note">Prices in this guide are compiled from car rental websites and travel guides updated in 2026 and are for reference only; many quotes exclude VAT. Prices rise at holidays and Tet – confirm before booking.</p>

<h2 id="t2">Self-drive car rental prices in Da Lat</h2>
<div class="tblwrap"><table><thead><tr><th>Car type</th><th>Price/day (reference)</th></tr></thead><tbody>
<tr><td>4 seats (Kia Morning, Vios, Accent…)</td><td>About 600,000–900,000 VND</td></tr>
<tr><td>7 seats (Innova, Xpander, Fortuner…)</td><td>About 800,000–1,200,000 VND</td></tr>
</tbody></table></div>
<p>For prices by model (Morning, Vios, Innova, Fortuner…) see ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental in Da Lat') + '''. Prices are usually per day with a daily kilometre limit (extra kilometres cost more), and exclude fuel, parking and road tolls on longer trips. Cars often sell out at weekends, holidays and Tet, so book a few days ahead.</p>

<h2 id="t3">Car with driver prices</h2>
<div class="tblwrap"><table><thead><tr><th>Service</th><th>7-seat car</th><th>16-seat van</th></tr></thead><tbody>
<tr><td>Full-day city tour in Da Lat</td><td>About 1,200,000 VND</td><td>About 1,300,000–1,800,000 VND</td></tr>
<tr><td>Lien Khuong Airport transfer (one way)</td><td>About 400,000–450,000 VND</td><td>About 800,000–900,000 VND</td></tr>
<tr><td>Da Lat – Nha Trang (one way)</td><td>About 2,000,000–2,200,000 VND</td><td>About 2,500,000–2,800,000 VND</td></tr>
<tr><td>Da Lat – Mui Ne (one way)</td><td>About 2,100,000–2,300,000 VND</td><td>Ask for a quote</td></tr>
<tr><td>Da Lat – Ho Chi Minh City (one way)</td><td>About 3,700,000–4,200,000 VND</td><td>About 4,500,000–4,800,000 VND</td></tr>
</tbody></table></div>
<p>These figures come from a reference price list updated in May 2026 and <strong>exclude 10% VAT</strong>. A 45-seat coach for a large group on a full-day city tour costs about 3.7–4.6 million VND. Many operators also have 4-seat cars, cheaper than 7-seaters.</p>

<h2 id="t4">Common surcharges</h2>
<ul><li><strong>Overtime:</strong> city tours usually run until about 5 p.m.; after that about 100,000 VND/hour for small cars and 200,000 VND/hour for large vehicles.</li>
<li><strong>Pickup far from the centre</strong> (more than about 5 km): some operators add 100,000–200,000 VND per trip.</li>
<li><strong>Evenings, holidays and Tet:</strong> usually a surcharge – ask first.</li>
<li>Entrance tickets and meals for you and the driver: ask whether they are included (private city tours usually do <em>not</em> include tickets).</li></ul>

<h2 id="t5">Paperwork for a self-drive car</h2>
<p>You need a valid <strong>car driving licence</strong> (class B, or B1/B2 issued before 2025), an <strong>ID card</strong> or passport, and a <strong>deposit</strong>; sign a contract, take a video around the car and ask exactly what the insurance covers. Driving a car without a car licence can be fined about 18–20 million VND under Decree 168/2024.
<strong>Foreign visitors:</strong> Vietnam only recognises an International Driving Permit under the 1968 Vienna Convention, carried with your original licence – see the licence section of ''' + e('thue-xe-may-da-lat', 'our Da Lat motorbike rental guide') + '''. Without valid documents, a car with driver is the easy choice.
Full details on prices by model, documents, checking the car at pickup, insurance and Tet prices are in ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental in Da Lat') + '''.</p>

<h2 id="t6">Tips for driving in Da Lat</h2>
<ul><li><strong>Passes:</strong> Prenn (up from Lien Khuong Airport) is easy; Mimosa, Ta Nung and Khanh Le (towards Nha Trang) have many sharp bends – use a low gear on descents and don't ride the brakes.</li>
<li><strong>Early-morning fog and afternoon rain</strong>: lights on, drive slowly, keep your distance.</li>
<li><strong>Parking in the centre</strong> (around Da Lat Market and Xuan Huong Lake) is hard at weekends – ask your hotel about parking and use attended car parks.</li>
<li><strong>Roads up to the cloud-hunting hills</strong> have many narrow dirt sections; cars usually have to park further away, then you walk or switch to a jeep.</li>
<li>City streets are steep with many one-way roads – use a navigation app and watch the signs.</li></ul>

<h2 id="t7">Suggested itinerary by car</h2>
<ul><li><strong>Day 1 – south:</strong> ''' + e('thac-da-lat', 'Datanla Falls') + ', ' + e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake') + ', Truc Lam Zen Monastery; in the evening stroll the ' + e('cho-dem-da-lat', 'night market') + '''.</li>
<li><strong>Day 2 – east:</strong> ''' + e('doi-che-cau-dat', 'Cau Dat tea hills') + ' in the morning, ' + e('ga-da-lat', 'Da Lat Railway Station') + ''' and the train to Trai Mat, the flower village.</li>
<li><strong>Day 3 – north:</strong> ''' + e('nui-langbiang-da-lat', 'Langbiang Mountain') + ''', Cu Lan Village, and a strawberry garden on the way back.</li></ul>
<p>See the detailed plan in ''' + e('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights') + '. For 1–2 people, ' + e('thue-xe-may-da-lat', 'renting a motorbike') + ''' is much cheaper.</p>
<h2 id="t8">Car rental businesses</h2>
<p>Contact them directly to ask about vehicles, all-in prices and surcharges.</p>''' + table('en', O_TO)

en_faq = [
    ('How much does a self-drive car cost in Da Lat?', 'According to car rental websites updated in 2026, a 4-seat car costs about 600,000–900,000 VND/day and a 7-seat car about 800,000–1,200,000 VND/day, excluding fuel and parking. Prices are higher at holidays and Tet.'),
    ('How much is a 7-seat car with driver for a Da Lat city tour?', 'A reference price list from May 2026 gives about 1,200,000 VND for a full-day city tour (excluding VAT), and about 1,300,000–1,800,000 VND for a 16-seat van. Overtime is usually about 100,000 VND/hour for small cars.'),
    ('How much is a private transfer from Lien Khuong Airport to Da Lat?', 'About 400,000–450,000 VND one way in a 7-seat car and 800,000–900,000 VND in a 16-seat van (2026 reference prices, excluding VAT).'),
    ('What documents do I need to rent a self-drive car in Da Lat?', 'A valid car driving licence, an ID card or passport, and the deposit the rental company asks for. Sign a contract, photograph the car and ask about insurance before you drive off. Foreigners need an International Driving Permit under the 1968 Vienna Convention together with their original licence.'),
    ('How much is a private car from Da Lat to Nha Trang or Mui Ne?', 'Reference prices from May 2026 for a 7-seat car: Da Lat – Nha Trang about 2.0–2.2 million VND and Da Lat – Mui Ne about 2.1–2.3 million VND one way, excluding VAT.'),
]
en_toc = [('t1', 'Self-drive or car with driver?'), ('t2', 'Self-drive prices'), ('t3', 'Car with driver prices'), ('t4', 'Common surcharges'),
          ('t5', 'Paperwork for a self-drive car'), ('t6', 'Tips for driving in Da Lat'), ('t7', 'Suggested itinerary by car'), ('t8', 'Car rental businesses')]
en_more = [('thue-xe-may-da-lat', 'Da Lat motorbike rental 2026'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'),
           ('da-lat-co-gi-choi', 'Things to do in Da Lat'), ('mui-ne-thuoc-tinh-nao', 'Which province is Mui Ne in?'),
           ('san-may-da-lat', 'Cloud hunting in Da Lat')]
en_src = list(zip(SRC, [
    'LocalVietnam – Car with driver in Da Lat: prices and options (May 2026)',
    'Muaban.net – Self-drive car rental in Da Lat (Vietnamese)',
    'Vietnamtourism – Da Lat rental directory (Google Maps survey, Oct 2026, Vietnamese)',
    'MoMo – Fines for driving without a licence under Decree 168/2024 (Vietnamese)',
    'Vietcetera – Foreigners and the 1968 International Driving Permit']))

make('en', SLUG, DATE,
     'Da Lat car rental 2026: self-drive, car with driver, prices | LaDo',
     'Da Lat car rental 2026 – self-drive and car with driver: daily prices, airport transfers, trips to Nha Trang and Mui Ne',
     'Da Lat car rental prices 2026: self-drive 4-seat about 600,000–900,000 VND/day, 7-seat about 800,000–1,200,000 VND; 7-seat car with driver for a city tour about 1.2 million VND/day, Lien Khuong Airport transfers, trips to Nha Trang, Mui Ne and Ho Chi Minh City.',
     'For families and groups, a car is the most comfortable way to see Da Lat: no worries about afternoon rain or steep passes, and room for older relatives and small children. You can <strong>rent a self-drive car</strong> (4 seats about 600,000–900,000 VND a day) or <strong>hire a car with driver</strong> (a 7-seat car for a city tour about 1.2 million VND a day) – this guide compares both, with prices for airport transfers and trips to other provinces.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Getting around', 'Self-drive 4–7 seat cars and cars with driver: 2026 daily prices, Lien Khuong Airport transfers, Nha Trang and Mui Ne trips, surcharges and paperwork.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''<h2 id="t1">셀프 드라이브와 기사 포함 차량, 어느 쪽?</h2>
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리') + ''' 시리즈의 글입니다. 📞 바로 연락하고 싶다면 <a href="#t8">전화·잘로 번호가 있는 차량 대여 업체 목록</a>을 보세요.</p>
<div class="tblwrap"><table><thead><tr><th></th><th>셀프 드라이브</th><th>기사 포함 차량</th></tr></thead><tbody>
<tr><td>추천 대상</td><td>자동차 면허가 있고 산길 운전에 익숙한 사람</td><td>가족, 단체, 면허가 없거나 운전이 부담스러운 사람</td></tr>
<tr><td>요금</td><td>더 저렴; 연료비·주차비 별도</td><td>더 비쌈; 보통 기사와 약정 경로의 연료비 포함</td></tr>
<tr><td>자유도</td><td>원하는 곳, 원하는 시간에</td><td>약정한 일정대로; 초과 시간은 추가 요금</td></tr>
<tr><td>위험 부담</td><td>접촉 사고, 무인 단속 벌금은 본인 책임</td><td>기사가 길과 주차 장소를 잘 앎</td></tr>
</tbody></table></div>
<p class="note">요금은 2026년에 업데이트된 차량 대여 사이트와 여행 안내서를 종합한 참고용이며, 많은 견적이 부가세 별도입니다. 공휴일과 뗏(설)에는 더 비싸니 예약 전에 확인하세요.</p>

<h2 id="t2">달랏 셀프 드라이브 대여 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차종</th><th>1일 요금 (참고)</th></tr></thead><tbody>
<tr><td>4인승 (Kia Morning, Vios, Accent 등)</td><td>약 600,000–900,000동</td></tr>
<tr><td>7인승 (Innova, Xpander, Fortuner 등)</td><td>약 800,000–1,200,000동</td></tr>
</tbody></table></div>
<p>차종별 요금(Morning, Vios, Innova, Fortuner 등)은 ''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 차량 대여') + ''' 글을 참고하세요. 요금은 보통 1일 단위이며 하루 주행거리 제한이 있고(초과 시 추가 요금), 연료비, 주차비, 장거리 통행료는 별도입니다. 주말과 공휴일, 뗏에는 차가 금방 동나니 며칠 전에 예약하세요.</p>

<h2 id="t3">기사 포함 차량 요금</h2>
<div class="tblwrap"><table><thead><tr><th>서비스</th><th>7인승</th><th>16인승</th></tr></thead><tbody>
<tr><td>달랏 시내 종일 투어</td><td>약 1,200,000동</td><td>약 1,300,000–1,800,000동</td></tr>
<tr><td>리엔크엉 공항 픽업 (편도)</td><td>약 400,000–450,000동</td><td>약 800,000–900,000동</td></tr>
<tr><td>달랏 – 나트랑 (편도)</td><td>약 2,000,000–2,200,000동</td><td>약 2,500,000–2,800,000동</td></tr>
<tr><td>달랏 – 무이네 (편도)</td><td>약 2,100,000–2,300,000동</td><td>문의</td></tr>
<tr><td>달랏 – 호찌민시 (편도)</td><td>약 3,700,000–4,200,000동</td><td>약 4,500,000–4,800,000동</td></tr>
</tbody></table></div>
<p>위 요금은 2026년 5월에 업데이트된 참고 요금표 기준이며 <strong>부가세 10% 별도</strong>입니다. 대규모 단체용 45인승 버스 시내 종일 투어는 약 370만–460만 동입니다. 4인승 차량을 운영하는 업체도 많으며 7인승보다 저렴합니다.</p>

<h2 id="t4">자주 붙는 추가 요금</h2>
<ul><li><strong>시간 초과:</strong> 시내 투어는 보통 오후 5시 무렵까지이며, 초과 시 소형차 시간당 약 100,000동, 대형차 약 200,000동.</li>
<li><strong>시내에서 먼 곳 픽업</strong>(약 5km 초과): 회당 100,000–200,000동을 더 받는 곳이 있습니다.</li>
<li><strong>야간, 공휴일, 뗏:</strong> 보통 할증이 있으니 미리 물어보세요.</li>
<li>손님과 기사의 입장료, 식사: 포함 여부를 확인하세요(전용 시내 투어는 보통 입장료 <em>불포함</em>).</li></ul>

<h2 id="t5">셀프 드라이브 대여 서류</h2>
<p>유효한 <strong>자동차 운전면허</strong>(B 등급, 또는 2025년 이전 발급 B1·B2), <strong>신분증</strong> 또는 여권, <strong>보증금</strong>이 필요합니다. 계약서에 서명하고, 차량 주위를 영상으로 찍고, 보험 보장 범위를 꼭 확인하세요. 자동차 면허 없이 운전하면 시행령 168/2024에 따라 약 1,800만–2,000만 동의 벌금을 받을 수 있습니다.
<strong>외국인 여행자:</strong> 베트남은 1968년 비엔나 협약에 따른 국제운전면허증(본국 면허증 지참)만 인정합니다 – ''' + k('thue-xe-may-da-lat', '달랏 오토바이 대여 안내') + '''의 면허 항목을 참고하세요. 유효한 서류가 없다면 기사 포함 차량이 가장 편합니다.
차종별 요금, 서류, 인수 시 차량 점검, 보험, 뗏 요금은 ''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 차량 대여') + ''' 글에 자세히 정리했습니다.</p>

<h2 id="t6">달랏 운전 요령</h2>
<ul><li><strong>고갯길:</strong> 쁘렌 고개(리엔크엉 공항에서 올라오는 길)는 무난하고, 미모사, 따눙, 칸레 고개(나트랑 방향)는 급커브가 많습니다 – 내리막에서는 낮은 기어를 쓰고 브레이크를 계속 밟지 마세요.</li>
<li><strong>이른 아침 안개와 오후 비</strong>: 전조등을 켜고 천천히, 차간 거리를 두세요.</li>
<li><strong>시내 주차</strong>(달랏 시장, 쑤언흐엉 호수 주변)는 주말에 꽤 어렵습니다 – 호텔에 주차 공간을 묻고, 관리인이 있는 주차장을 이용하세요.</li>
<li><strong>운해 언덕으로 가는 길</strong>은 좁은 비포장 구간이 많아 승용차는 멀리 세워 두고 걸어가거나 지프로 갈아타야 하는 경우가 많습니다.</li>
<li>시내 도로는 경사가 심하고 일방통행이 많으니 내비게이션을 켜고 표지판을 잘 보세요.</li></ul>

<h2 id="t7">차량 이용 추천 일정</h2>
<ul><li><strong>1일차 – 남쪽:</strong> ''' + k('thac-da-lat', '다딴라 폭포') + ', ' + k('ho-tuyen-lam-da-lat', '뚜옌럼 호수') + ''', 쭉럼 선원, 저녁에는 야시장 산책.</li>
<li><strong>2일차 – 동쪽:</strong> 오전 ''' + k('doi-che-cau-dat', '꺼우닷 차밭') + ', ' + k('ga-da-lat', '달랏 기차역') + '''과 짜이맛행 기차, 꽃마을.</li>
<li><strong>3일차 – 북쪽:</strong> 랑비앙 산(Langbiang), 꾸런 마을, 돌아오는 길에 딸기 농장.</li></ul>
<p>자세한 일정은 ''' + k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정') + '을 참고하세요. 1–2명이라면 ' + k('thue-xe-may-da-lat', '오토바이 대여') + '''가 훨씬 저렴합니다.</p>
<h2 id="t8">차량 대여 업체 목록</h2>
<p>차종, 총액, 추가 요금은 업체에 직접 문의하세요.</p>''' + table('ko', O_TO)

ko_faq = [
    ('달랏 셀프 드라이브 차량 대여는 얼마인가요?', '2026년에 업데이트된 대여 사이트 기준 4인승 1일 약 600,000–900,000동, 7인승 약 800,000–1,200,000동이며 연료비와 주차비는 별도입니다. 공휴일과 뗏에는 더 비쌉니다.'),
    ('달랏 시내 투어용 7인승 기사 포함 차량은 얼마인가요?', '2026년 5월 참고 요금표 기준 종일 시내 투어 약 1,200,000동(부가세 별도), 16인승 약 1,300,000–1,800,000동입니다. 시간 초과 시 소형차는 보통 시간당 약 100,000동이 추가됩니다.'),
    ('리엔크엉 공항에서 달랏까지 전용 차량 픽업은 얼마인가요?', '7인승 편도 약 400,000–450,000동, 16인승 약 800,000–900,000동입니다(2026년 참고 요금, 부가세 별도).'),
    ('달랏에서 셀프 드라이브 차량을 빌리려면 어떤 서류가 필요한가요?', '유효한 자동차 운전면허, 신분증이나 여권, 업체가 요구하는 보증금이 필요합니다. 출발 전에 계약서 서명, 차량 사진 촬영, 보험 확인을 하세요. 외국인은 1968년 비엔나 협약 국제운전면허증과 본국 면허증이 필요합니다.'),
    ('달랏에서 나트랑이나 무이네까지 전용 차량은 얼마인가요?', '2026년 5월 7인승 참고 요금: 달랏 – 나트랑 편도 약 200만–220만 동, 달랏 – 무이네 약 210만–230만 동이며 부가세 별도입니다.'),
]
ko_toc = [('t1', '셀프 드라이브 vs 기사 포함'), ('t2', '셀프 드라이브 요금'), ('t3', '기사 포함 차량 요금'), ('t4', '추가 요금'),
          ('t5', '셀프 드라이브 서류'), ('t6', '달랏 운전 요령'), ('t7', '차량 이용 추천 일정'), ('t8', '차량 대여 업체 목록')]
ko_more = [('thue-xe-may-da-lat', '달랏 오토바이 대여 2026'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'),
           ('dalat-direct-flight-korea', '한국–달랏 직항'), ('da-lat-co-gi-choi', '달랏 가볼 만한 곳'), ('san-may-da-lat', '달랏 운해 보기')]
ko_src = list(zip(SRC, [
    'LocalVietnam – 달랏 기사 포함 차량 요금과 선택 (2026년 5월)',
    'Muaban.net – 달랏 셀프 드라이브 차량 대여 (베트남어)',
    'Vietnamtourism – 달랏 대여 업체 목록 (2026년 10월 구글 지도 조사, 베트남어)',
    'MoMo – 시행령 168/2024 무면허 운전 벌금 (베트남어)',
    'Vietcetera – 외국인과 1968년 국제운전면허증 (영어)']))

make('ko', SLUG, DATE,
     '달랏 차량 대여 2026: 셀프 드라이브, 기사 포함, 요금 | LaDo',
     '달랏 차량 대여 2026 – 셀프 드라이브와 기사 포함 차량: 1일 요금, 공항 픽업, 나트랑·무이네 이동',
     '2026년 달랏 차량 대여 요금: 셀프 드라이브 4인승 1일 약 600,000–900,000동, 7인승 약 800,000–1,200,000동; 시내 투어용 7인승 기사 포함 1일 약 120만 동, 리엔크엉 공항 픽업, 나트랑·무이네·호찌민 이동.',
     '가족이나 단체로 달랏에 간다면 차량이 가장 편합니다. 오후 비나 가파른 고갯길 걱정이 없고, 어르신과 어린아이도 편하게 태울 수 있습니다. <strong>셀프 드라이브</strong>(4인승 하루 약 600,000–900,000동) 또는 <strong>기사 포함 차량</strong>(시내 투어 7인승 하루 약 120만 동)을 빌릴 수 있으며, 이 글에서 두 방법을 비교하고 공항 픽업과 타 지역 이동 요금도 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('교통', '셀프 드라이브 4–7인승과 기사 포함 차량: 2026년 1일 요금, 리엔크엉 공항 픽업, 나트랑·무이네 이동, 추가 요금과 서류.'))

from builder import check_links
print('broken:', check_links())
