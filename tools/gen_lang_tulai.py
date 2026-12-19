"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-tu-lai-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TU_LAI); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TU_LAI, local, pretty

SLUG = 'thue-xe-tu-lai-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


ROWS = TU_LAI
AREA = {
    'en': {'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat', 'Lâm Viên – Đà Lạt': 'Lam Vien ward, Da Lat', 'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lang Biang – Đà Lạt': '달랏 랑비앙 동', 'Lâm Viên – Đà Lạt': '달랏 럼비엔 동', 'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Self-drive cars, also cars with driver; open 24 hours',
        'Thuê xe tự lái Đà Lạt': 'Self-drive cars; Google Maps lists only a website, no phone number',
        'Amazing Xanh Đà Lạt': 'Self-drive electric cars (VF3 and other models); open 24 hours',
    },
    'ko': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량도 있음; 24시간 영업',
        'Thuê xe tự lái Đà Lạt': '셀프 드라이브 차량; 구글 지도에는 웹사이트만 있고 전화번호 없음',
        'Amazing Xanh Đà Lạt': '셀프 드라이브 전기차 (VF3 등); 24시간 영업',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
SEE_MAPS = {'en': 'see on Maps', 'ko': '지도에서 보기'}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices, the deposit and available cars, and inspect the car before you drive off. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '전화로 요금, 보증금, 대여 가능한 차량을 묻고, 출발 전에 차를 꼭 점검하세요. '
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
            contact = '<a href="%s" rel="noopener nofollow" target="_blank">%s</a>' % (maps, SEE_MAPS[lang])
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener nofollow" target="_blank">%s★ (%s)</a></td></tr>'
                   % (html.escape(name), html.escape(DESC[lang][name]), html.escape(AREA[lang][addr]), contact, maps,
                      star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    out.append(NOTE[lang])
    return '\n'.join(out)


SRC_URLS = ['https://muaban.net/o-to/cho-thue-o-to-tp-da-lat-lam-dong',
            'https://tuoitre.vn/thue-xe-tu-lai-dip-tet-khong-con-sot-gia-cao-khach-chan-chu-20260125231452888.htm',
            'https://www.vietnamtourism.com/vi/rent/da-lat',
            'https://mia.vn/cam-nang-du-lich/thue-xe-o-to-tu-lai-tai-da-lat-o-dau-uy-tin-1417',
            'https://www.momo.vn/phat-nguoi/blog/loi-khong-giay-phep-lai-xe-muc-phat-va-cach-momo-giup-ban-giai-quyet-77']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the ''' + e('thue-xe-da-lat', 'Da Lat vehicle hire guide – every option compared') + '''. No car licence? See ''' + e('thue-xe-o-to-da-lat', 'car with driver') + ' or ' + e('thue-xe-may-da-lat', 'motorbike rental') + '''. 📞 Need to call now? Jump to <a href="#t8">where to rent</a>.</p>
<h2 id="t1">Self-drive car rental prices in Da Lat by model</h2>
<div class="tblwrap"><table><thead><tr><th>Model</th><th>Seats</th><th>Price/day (reference)</th></tr></thead><tbody>
<tr><td>Kia Morning</td><td>4–5</td><td>About 600,000 VND</td></tr>
<tr><td>Toyota Altis</td><td>4–5</td><td>About 700,000 VND</td></tr>
<tr><td>Toyota Vios</td><td>4–5</td><td>About 800,000 VND</td></tr>
<tr><td>Ford Ranger (pickup)</td><td>5</td><td>About 900,000 VND</td></tr>
<tr><td>Toyota Innova</td><td>7</td><td>About 800,000 VND</td></tr>
<tr><td>Toyota Fortuner</td><td>7</td><td>About 1,000,000 VND</td></tr>
<tr><td>Hyundai Santa Fe</td><td>7</td><td>About 1,200,000 VND</td></tr>
</tbody></table></div>
<p class="note">Prices follow the reference table on the classifieds site Muaban.net (Da Lat car rental section, viewed December 2026). Each business charges differently depending on the car's age, automatic or manual gearbox, and whether the car is delivered to you – ask for an all-in price.</p>
<p>Prices usually <strong>exclude fuel</strong>, parking and road tolls on longer trips. Some businesses count a rental day by a time window (for example about 8:00–20:00) rather than a full 24 hours and charge extra for late return; some charge by kilometre. Ask three things before you agree: <em>how a day is counted, whether there is a kilometre limit, and what late return costs</em>.</p>
<p>Want a quiet car for town driving? Some businesses offer <strong>self-drive electric cars</strong> such as the VinFast VF3 – see the businesses in the <a href="#t8">list below</a> and ask where the nearest charging point to your accommodation is.</p>

<h2 id="t2">Tet and holiday prices</h2>
<p>Self-drive prices rise sharply at Tet. A survey by Tuoi Tre newspaper before Tet 2026 (nationwide, not Da Lat only) found 4–5-seat cars such as the Vios or i10 going from about 600,000–700,000 VND/day to <strong>1.2–1.5 million VND/day</strong>, and SUVs and 7-seat cars such as the Fortuner or Santa Fe from about 800,000–1 million to about <strong>1.8–almost 2 million VND/day</strong>. Da Lat is a busy destination at Tet, so book early and ask about the minimum number of rental days. See also ''' + e('da-lat-tet-2027', 'Da Lat at Tet 2027') + '''.</p>

<h2 id="t3">Documents and deposit</h2>
<ul><li><strong>A valid car driving licence</strong>: class B under the new law from 1 January 2025; B1 and B2 licences issued earlier remain valid under the transitional rules.</li>
<li><strong>Your own citizen ID card</strong> or passport. Many businesses also ask for proof of residence such as an original household registration book, a KT3 temporary residence book or a VNeID digital ID account.</li>
<li><strong>Deposit:</strong> cash or collateral – some businesses keep the customer's motorbike. The amount depends on the car's value; always get a receipt stating the amount and the conditions for getting it back.</li>
<li><strong>Contract:</strong> read the parts on pickup and return times, kilometre limit, late fees, fuel (return full, or at the level you received it), and who pays traffic camera fines issued during the rental.</li>
<li><strong>Foreign visitors:</strong> you need a driving permit valid in Vietnam (an IDP under the 1968 Vienna Convention together with your original licence); otherwise it is better to ''' + e('thue-xe-o-to-da-lat', 'hire a car with driver') + '''.</li></ul>
<p>Driving a car without a licence can be fined about 18–20 million VND under Decree 168/2024 – and insurance usually does not pay out when the driver has no valid licence.</p>

<h2 id="t4">Checking the car at pickup</h2>
<ol><li><strong>Film a video walking around the car</strong> (saying the date and time aloud) and take close-ups of existing scratches and dents – send them straight to the owner on Zalo so there is a timestamp.</li>
<li>Note the <strong>fuel level and odometer reading</strong>.</li>
<li>Test the <strong>brakes, handbrake, headlights, fog lights and wipers</strong> – essential in Da Lat because of early-morning fog and afternoon rain.</li>
<li>Check the tyres (deep tread, no bulges) and that there is a spare tyre and tools.</li>
<li>Check the car's papers inside the car: registration (or a certified copy as permitted), a valid inspection certificate and compulsory insurance.</li>
<li>Ask for a phone number for roadside assistance if the car breaks down.</li></ol>

<h2 id="t5">Insurance and minor accidents</h2>
<ul><li><strong>Compulsory insurance</strong> (civil liability) only covers damage to third parties, <em>not</em> the car you rented.</li>
<li>Ask whether the car has <strong>physical damage (body) insurance</strong> and what the <strong>excess</strong> is – after a scrape, customers usually pay the excess, small repair costs and the days the car is off the road (days it cannot be rented), depending on the contract.</li>
<li>After a collision: stop safely, photograph the scene and call the owner immediately before agreeing anything yourself or taking the car to a garage.</li></ul>

<h2 id="t6">Tips for mountain passes and parking in Da Lat</h2>
<ul><li><strong>Prenn Pass</strong> (up from Lien Khuong Airport) is wide and easy; <strong>Mimosa Pass</strong>, ''' + e('deo-ta-nung-da-lat', 'Ta Nung Pass') + ''' and <strong>Khanh Le Pass</strong> (to Nha Trang) have many tight bends. On long descents use a low gear (L, B or engine braking mode) instead of riding the brake, which overheats it.</li>
<li><strong>Early-morning fog:</strong> turn on fog lights or dipped headlights, drive slowly and never overtake on a bend.</li>
<li><strong>Steep streets in town:</strong> Da Lat has many steep hills and one-way streets; use the handbrake when you stop on a slope, and practise hill starts first if your car is manual.</li>
<li><strong>Parking:</strong> around ''' + e('cho-dem-da-lat', 'Da Lat Market') + ' and ' + e('ho-xuan-huong-da-lat', 'Xuan Huong Lake') + ''' spaces are very hard to find at weekends and in the evening – use attended car parks and ask your hotel about parking before booking (see ''' + e('o-dau-khi-di-da-lat', 'where to stay in Da Lat') + ''').</li>
<li><strong>Roads up to cloud-hunting hills</strong> such as ''' + e('doi-da-phu-da-lat', 'Da Phu Hill') + ''' have narrow, steep dirt sections – cars usually park at the foot of the hill and you walk up; for the top of Langbiang switch to a jeep.</li>
<li>If you drink, do not drive: drink-driving fines for cars are very heavy and your licence can be suspended.</li></ul>

<h2 id="t7">Self-drive or car with driver?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Self-drive</th><th>Car with driver</th></tr></thead><tbody>
<tr><td>Price</td><td>4-seat about 600,000–900,000 VND/day, excluding fuel</td><td>7-seat city tour about 1.2 million VND/day (excluding VAT)</td></tr>
<tr><td>Suits</td><td>Class B licence holders used to mountain passes who want to go anywhere</td><td>No licence, nervous on passes, travelling with older relatives</td></tr>
<tr><td>Risks</td><td>You handle scrapes, camera fines and finding parking</td><td>The driver knows the roads and parking spots</td></tr>
</tbody></table></div>
<p>See prices for cars with driver, airport transfers and trips to Nha Trang and Mui Ne in ''' + e('thue-xe-o-to-da-lat', 'Da Lat car rental') + '; a 3-day itinerary by car is in ' + e('lich-trinh-da-lat-3-ngay-2-dem', 'the Da Lat 3-day, 2-night itinerary') + '''.</p>

<h2 id="t8">Where to rent a self-drive car in Da Lat</h2>
<p>Businesses with many good reviews on Google Maps. Call to ask which models are free, the all-in price, the deposit and the delivery fee.</p>
''' + table('en', ROWS) + '''
<p>To find more: open Google Maps, search "thuê xe tự lái Đà Lạt" or "Dalat self-drive car rental", filter for 4.5 stars or more with many recent reviews, and read the low reviews too to see how they handle deposits and scrapes.</p>
'''

en_faq = [
    ('How much does a self-drive car cost per day in Da Lat?', 'Reference prices for December 2026: Kia Morning about 600,000 VND, Toyota Vios about 800,000 VND, Toyota Innova about 800,000 VND, Fortuner about 1 million VND and Santa Fe about 1.2 million VND per day, excluding fuel and parking.'),
    ('What documents do I need to rent a self-drive car in Da Lat?', 'A valid class B car licence (or an older B1/B2), a citizen ID card or passport; many businesses also want proof of residence such as a household registration book, KT3 or VNeID, plus a cash deposit or collateral. Foreigners need an IDP under the 1968 Vienna Convention with their original licence.'),
    ('Do I have to pay a deposit for a self-drive car in Da Lat?', 'Yes. Most businesses ask for a cash deposit or collateral (some keep the customer\'s motorbike); the amount depends on the car\'s value. Get a receipt stating the conditions for getting the deposit back.'),
    ('How much is a self-drive car in Da Lat at Tet?', 'A nationwide survey by Tuoi Tre before Tet 2026: 4–5-seat cars about 1.2–1.5 million VND/day, SUVs and 7-seat cars about 1.8–almost 2 million VND/day, around 80% more than normal days. Book early.'),
    ('Can I rent a self-drive electric car in Da Lat?', 'Yes. Some businesses rent self-drive electric cars such as the VinFast VF3; ask for the price directly and check where the nearest charging point to your accommodation is.'),
    ('Is driving a car in Da Lat difficult?', 'Town streets have many hills and one-way streets, with early-morning fog and afternoon rain; the Mimosa, Ta Nung and Khanh Le passes have many tight bends. If you have little experience on mountain roads, hire a car with driver.'),
]
en_toc = [('t1', 'Prices by model'), ('t2', 'Tet and holiday prices'), ('t3', 'Documents and deposit'), ('t4', 'Checking the car at pickup'),
          ('t5', 'Insurance and minor accidents'), ('t6', 'Mountain passes and parking'), ('t7', 'Self-drive or car with driver?'), ('t8', 'Where to rent')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option, prices, where to hire'), ('thue-xe-o-to-da-lat', 'Da Lat car rental: car with driver, airport transfers'),
           ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'), ('di-deo-doc-da-lat-an-toan', 'Driving Da Lat\'s passes and steep roads safely'),
           ('di-da-lat-bang-gi', 'How to get to Da Lat'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat 3-day, 2-night itinerary')]
en_src = list(zip(SRC_URLS, [
    'Muaban.net – Da Lat car rental, reference price table (viewed 12/2026, Vietnamese)',
    'Tuoi Tre – Self-drive car rental at Tet is no longer "hot" (1/2026, Vietnamese)',
    'Vietnamtourism – Da Lat vehicle rental directory (Google Maps survey 21/10/2026, Vietnamese)',
    'MIA.vn – Self-drive car rental in Da Lat: procedures, deposit (Vietnamese)',
    'MoMo – Fines for driving without a licence under Decree 168/2024 (Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat self-drive car rental 2026: prices by model, documents, deposit | LaDo',
     'Da Lat self-drive car rental 2026 – prices by model, documents, deposit, insurance and tips for mountain passes',
     'Da Lat self-drive car rental 2026: Kia Morning about 600,000 VND/day, Vios about 800,000, Innova about 800,000, Fortuner about 1 million; documents, deposit, insurance, Tet prices, parking, mountain passes – plus businesses to call directly.',
     '<strong>Self-drive car rental in Da Lat</strong> suits families and groups with someone used to driving: your own schedule, room for older relatives and small children, and no worries about afternoon rain. '
     'Reference prices are about <strong>600,000–900,000 VND/day</strong> for a 4-seat car and <strong>800,000–1,200,000 VND/day</strong> for a 7-seat car, excluding fuel. '
     'This guide goes step by step: choosing a car, documents, deposit, checking the car at pickup, insurance, mountain passes, parking and a list of businesses to call directly.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Prices by model 2026 (Morning, Vios, Innova, Fortuner…), documents, deposit, checking the car, insurance, Tet prices, mountain passes and parking – plus businesses to call directly.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리 – 모든 탈것 비교') + ' 시리즈의 글입니다. 자동차 면허가 없다면 ' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ' 또는 ' + k('thue-xe-may-da-lat', '오토바이 대여') + '''를 보세요. 📞 바로 연락하려면 <a href="#t8">대여처 목록</a>으로 가세요.</p>
<h2 id="t1">달랏 셀프 드라이브 차량 차종별 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차종</th><th>좌석</th><th>하루 요금 (참고)</th></tr></thead><tbody>
<tr><td>Kia Morning(모닝)</td><td>4–5인승</td><td>약 600,000동</td></tr>
<tr><td>Toyota Altis</td><td>4–5인승</td><td>약 700,000동</td></tr>
<tr><td>Toyota Vios</td><td>4–5인승</td><td>약 800,000동</td></tr>
<tr><td>Ford Ranger (픽업트럭)</td><td>5인승</td><td>약 900,000동</td></tr>
<tr><td>Toyota Innova</td><td>7인승</td><td>약 800,000동</td></tr>
<tr><td>Toyota Fortuner</td><td>7인승</td><td>약 1,000,000동</td></tr>
<tr><td>Hyundai Santa Fe(싼타페)</td><td>7인승</td><td>약 1,200,000동</td></tr>
</tbody></table></div>
<p class="note">요금은 베트남 생활정보 사이트 Muaban.net(달랏 자동차 대여 항목, 2026년 12월 확인)의 참고 표 기준입니다. 차량 연식, 자동·수동 변속기, 숙소까지 차량 배달 여부에 따라 업체마다 다르니 총액을 물어보세요.</p>
<p>요금에는 보통 <strong>기름값이 포함되지 않으며</strong>, 주차비와 장거리 통행료도 별도입니다. 일부 업체는 하루를 24시간이 아니라 시간대(예: 약 8:00–20:00)로 계산해 늦게 반납하면 추가 요금을 받고, 주행 거리로 계산하는 곳도 있습니다. 계약 전에 세 가지를 물어보세요: <em>하루를 어떻게 계산하는지, 주행 거리 제한이 있는지, 늦은 반납 요금은 얼마인지</em>.</p>
<p>시내에서 조용한 차를 원한다면 VinFast VF3 같은 <strong>셀프 드라이브 전기차</strong>를 빌려주는 곳도 있습니다. <a href="#t8">아래 목록</a>의 업체를 확인하고, 숙소 근처 충전소 위치를 미리 물어보세요.</p>

<h2 id="t2">뗏(설)과 연휴 요금</h2>
<p>뗏 기간에는 셀프 드라이브 요금이 크게 오릅니다. 2026년 뗏을 앞두고 뚜오이째(Tuổi Trẻ) 신문이 조사한 결과(달랏만이 아닌 전국 기준), Vios, i10 같은 4–5인승은 하루 약 600,000–700,000동에서 <strong>1,200,000–1,500,000동</strong>으로, Fortuner, Santa Fe 같은 SUV·7인승은 약 800,000–1,000,000동에서 <strong>약 1,800,000–2,000,000동 가까이</strong> 올랐습니다. 달랏은 뗏에 손님이 많은 곳이니 일찍 예약하고 최소 대여 일수를 확인하세요. 함께 보기: ''' + k('da-lat-tet-2027', '2027년 달랏 뗏') + '''.</p>

<h2 id="t3">서류와 보증금</h2>
<ul><li><strong>유효한 자동차 운전면허</strong>: 2025년 1월 1일부터 시행된 새 법의 B종; 그 전에 발급된 B1, B2 면허도 경과 규정에 따라 계속 쓸 수 있습니다.</li>
<li><strong>본인 신분증(CCCD)</strong> 또는 여권. 많은 업체가 호적부, KT3(임시 거주증) 원본이나 VNeID 전자 신분 계정 같은 거주 확인 서류를 추가로 요구합니다.</li>
<li><strong>보증금:</strong> 현금이나 담보물 – 손님의 오토바이를 맡아 두는 곳도 있습니다. 금액은 차량 가치에 따라 다르며, 금액과 반환 조건이 적힌 영수증을 꼭 받으세요.</li>
<li><strong>계약서:</strong> 인수·반납 시간, 주행 거리 제한, 연체료, 연료(가득 받아 가득 반납 또는 받은 수준으로 반납), 대여 기간 중 단속 카메라 벌금 책임 부분을 꼼꼼히 읽으세요.</li>
<li><strong>외국인 여행자:</strong> 베트남에서 유효한 운전 허가(1968년 비엔나 협약에 따른 국제운전면허증과 원본 면허)가 필요합니다. 없으면 ''' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + '''을 이용하는 것이 좋습니다.</li></ul>
<p>면허 없이 자동차를 운전하면 시행령 168/2024에 따라 약 18,000,000–20,000,000동의 벌금을 낼 수 있고, 운전자에게 유효한 면허가 없으면 보험도 보통 보상하지 않습니다.</p>

<h2 id="t4">차량 인수 시 점검</h2>
<ol><li><strong>차 주위를 한 바퀴 돌며 영상을 찍고</strong>(날짜와 시간을 말로 녹음), 기존 긁힘과 찌그러짐을 가까이 찍어 바로 잘로(Zalo)로 차주에게 보내 시간 기록을 남기세요.</li>
<li><strong>연료량과 주행 거리계 숫자</strong>를 기록하세요.</li>
<li><strong>브레이크, 핸드브레이크, 전조등, 안개등, 와이퍼</strong>를 시험해 보세요. 달랏은 이른 아침 안개와 오후 비 때문에 꼭 필요합니다.</li>
<li>타이어(홈이 충분하고 부풀지 않았는지), 스페어타이어와 공구가 있는지 확인하세요.</li>
<li>차 안의 차량 서류를 확인하세요: 등록증(또는 규정에 따른 인증 사본), 유효한 정기검사증, 의무보험.</li>
<li>도중에 차가 고장 날 때 연락할 긴급 출동 전화번호를 물어보세요.</li></ol>

<h2 id="t5">보험과 접촉 사고</h2>
<ul><li><strong>의무보험</strong>(민사 책임)은 제3자의 피해만 보상하며, 빌린 차 자체는 보상하지 <em>않습니다</em>.</li>
<li>차량에 <strong>자차(차체) 보험</strong>이 있는지, <strong>자기부담금</strong>이 얼마인지 물어보세요. 접촉 사고가 나면 계약에 따라 보통 손님이 자기부담금, 소액 수리비, 차가 정비소에 있는 동안의 영업 손실(대여하지 못한 날)을 부담합니다.</li>
<li>사고가 나면: 안전하게 정차하고 현장 사진을 찍은 뒤, 직접 합의하거나 차를 수리하러 가기 전에 바로 차주에게 전화하세요.</li></ul>

<h2 id="t6">달랏 고개길 운전과 주차 요령</h2>
<ul><li><strong>쁘렌(Prenn) 고개</strong>(리엔크엉 공항에서 올라오는 길)는 넓고 운전하기 쉽습니다. <strong>미모사(Mimosa) 고개</strong>, ''' + k('deo-ta-nung-da-lat', '따눙(Tà Nung) 고개') + ''', <strong>칸레(Khánh Lê) 고개</strong>(나트랑 방면)는 급커브가 많습니다. 긴 내리막에서는 저단 기어(L, B 또는 엔진 브레이크 모드)를 쓰고, 브레이크를 계속 밟아 과열시키지 마세요.</li>
<li><strong>이른 아침 안개:</strong> 안개등이나 하향등을 켜고 천천히 달리며, 커브에서는 추월하지 마세요.</li>
<li><strong>시내 언덕길:</strong> 달랏은 가파른 언덕과 일방통행 길이 많습니다. 언덕에서 멈추면 핸드브레이크를 당기고, 수동 차량이라면 언덕 출발을 미리 연습하세요.</li>
<li><strong>주차:</strong> ''' + k('cho-dem-da-lat', '달랏 시장') + '과 ' + k('ho-xuan-huong-da-lat', '쑤언흐엉 호수') + ''' 주변은 주말과 저녁에 자리를 찾기가 매우 어렵습니다. 관리인이 있는 주차장을 이용하고, 숙소 예약 전에 주차 가능 여부를 물어보세요(''' + k('o-dau-khi-di-da-lat', '달랏 숙소 지역 고르기') + ''' 참고).</li>
<li><strong>운해 언덕 가는 길</strong>, 예를 들어 ''' + k('doi-da-phu-da-lat', '다푸 언덕') + '''은 좁고 가파른 흙길 구간이 많아 보통 언덕 아래에 차를 세우고 걸어 올라갑니다. 랑비앙 정상은 지프로 갈아타세요.</li>
<li>술을 마셨다면 운전하지 마세요. 자동차 음주 운전 벌금은 매우 무겁고 면허가 정지될 수 있습니다.</li></ul>

<h2 id="t7">셀프 드라이브와 기사 포함 차량, 어느 쪽?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>셀프 드라이브</th><th>기사 포함 차량</th></tr></thead><tbody>
<tr><td>요금</td><td>4인승 하루 약 600,000–900,000동, 기름값 별도</td><td>7인승 시티 투어 하루 약 1,200,000동 (VAT 별도)</td></tr>
<tr><td>추천 대상</td><td>B종 면허가 있고 고개길 운전에 익숙하며 자유롭게 다니고 싶은 분</td><td>면허가 없거나 고개길이 걱정되거나 어르신과 함께하는 분</td></tr>
<tr><td>위험 부담</td><td>접촉 사고, 단속 카메라 벌금, 주차 자리 찾기를 직접 감당</td><td>기사가 길과 주차 장소를 잘 앎</td></tr>
</tbody></table></div>
<p>기사 포함 차량, 공항 픽업, 나트랑·무이네 이동 요금은 ''' + k('thue-xe-o-to-da-lat', '달랏 자동차 대여') + ', 자동차로 다니는 3일 일정은 ' + k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정') + '''에서 보세요.</p>

<h2 id="t8">달랏 셀프 드라이브 대여처</h2>
<p>구글 지도에서 좋은 리뷰가 많은 업체입니다. 대여 가능한 차종, 총액, 보증금, 배달비를 전화로 물어보세요.</p>
''' + table('ko', ROWS) + '''
<p>더 찾으려면: 구글 지도에서 "thuê xe tự lái Đà Lạt" 또는 "Dalat self-drive car rental"을 검색해 별점 4.5 이상, 최근 리뷰가 많은 곳을 고르고, 낮은 별점 리뷰도 읽어 보증금과 접촉 사고를 어떻게 처리하는지 확인하세요.</p>
'''

ko_faq = [
    ('달랏 셀프 드라이브 차량은 하루 얼마인가요?', '2026년 12월 참고 요금: Kia Morning 약 600,000동, Toyota Vios 약 800,000동, Toyota Innova 약 800,000동, Fortuner 약 1,000,000동, Santa Fe 약 1,200,000동(하루 기준)이며 기름값과 주차비는 별도입니다.'),
    ('달랏에서 셀프 드라이브 차량을 빌리려면 어떤 서류가 필요한가요?', '유효한 B종(또는 예전 B1, B2) 자동차 면허, 신분증 또는 여권이 필요하고, 많은 업체가 호적부, KT3, VNeID 같은 거주 확인 서류와 현금 보증금이나 담보물을 요구합니다. 외국인은 1968년 비엔나 협약에 따른 국제운전면허증과 원본 면허가 필요합니다.'),
    ('달랏 셀프 드라이브 대여에 보증금이 필요한가요?', '네. 대부분 현금 보증금이나 담보물을 요구하며(손님의 오토바이를 맡아 두는 곳도 있음), 금액은 차량 가치에 따라 다릅니다. 보증금 반환 조건이 적힌 영수증을 꼭 받으세요.'),
    ('뗏 기간 달랏 셀프 드라이브 요금은 얼마인가요?', '2026년 뗏 전 뚜오이째 신문의 전국 조사: 4–5인승 하루 약 1,200,000–1,500,000동, SUV와 7인승 하루 약 1,800,000–2,000,000동 가까이로 평소보다 약 80% 비쌌습니다. 일찍 예약하세요.'),
    ('달랏에서 셀프 드라이브 전기차를 빌릴 수 있나요?', '네. VinFast VF3 같은 셀프 드라이브 전기차를 빌려주는 업체가 있습니다. 요금을 직접 묻고 숙소 근처 충전소 위치를 미리 확인하세요.'),
    ('달랏에서 자동차 운전은 어렵나요?', '시내에는 언덕과 일방통행 길이 많고, 이른 아침 안개와 오후 비가 있습니다. 미모사, 따눙, 칸레 고개는 급커브가 많습니다. 산길 운전 경험이 적다면 기사 포함 차량을 이용하세요.'),
]
ko_toc = [('t1', '차종별 요금'), ('t2', '뗏과 연휴 요금'), ('t3', '서류와 보증금'), ('t4', '차량 인수 시 점검'),
          ('t5', '보험과 접촉 사고'), ('t6', '고개길 운전과 주차'), ('t7', '셀프 드라이브 vs 기사 포함'), ('t8', '대여처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리: 종류, 요금, 대여처'), ('thue-xe-o-to-da-lat', '달랏 자동차 대여: 기사 포함 차량, 공항 픽업'),
           ('thue-xe-may-da-lat', '달랏 오토바이 대여'), ('di-deo-doc-da-lat-an-toan', '달랏 고개길·언덕길 안전 운전'),
           ('di-da-lat-bang-gi', '달랏 가는 방법'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정')]
ko_src = list(zip(SRC_URLS, [
    'Muaban.net – 달랏 자동차 대여 참고 요금표 (2026년 12월 확인, 베트남어)',
    'Tuổi Trẻ – 뗏 셀프 드라이브 대여, 더 이상 “과열” 아니다 (2026년 1월, 베트남어)',
    'Vietnamtourism – 달랏 차량 대여 목록 (2026년 10월 21일 구글 지도 조사, 베트남어)',
    'MIA.vn – 달랏 셀프 드라이브 대여: 절차, 보증금 (베트남어)',
    'MoMo – 시행령 168/2024에 따른 무면허 운전 벌금 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 셀프 드라이브 차량 대여 2026: 차종별 요금, 서류, 보증금 | LaDo',
     '달랏 셀프 드라이브 차량 대여 2026 – 차종별 요금, 서류, 보증금, 보험과 고개길 운전 요령',
     '달랏 셀프 드라이브 대여 2026: Kia Morning 하루 약 600,000동, Vios 약 800,000동, Innova 약 800,000동, Fortuner 약 1,000,000동; 서류, 보증금, 보험, 뗏 요금, 주차, 고개길 운전, 바로 전화할 수 있는 대여처.',
     '<strong>달랏 셀프 드라이브 차량 대여</strong>는 운전에 익숙한 사람이 있는 가족이나 친구 여행에 잘 맞습니다. 일정을 마음대로 정하고, 어르신과 아이를 태울 수 있으며, 오후 비도 걱정 없습니다. '
     '참고 요금은 4인승 <strong>하루 약 600,000–900,000동</strong>, 7인승 <strong>하루 약 800,000–1,200,000동</strong>이며 기름값은 별도입니다. '
     '이 글은 차량 선택, 서류, 보증금, 인수 시 점검, 보험, 고개길 운전, 주차, 바로 전화할 수 있는 대여처 목록까지 차례로 안내합니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '2026년 차종별 요금(Morning, Vios, Innova, Fortuner…), 서류, 보증금, 차량 점검, 보험, 뗏 요금, 고개길 운전과 주차, 바로 전화할 수 있는 대여처.'))

from builder import check_links
print('broken:', check_links())
