"""Bản tiếng Anh + tiếng Hàn của /blog/thue-xe-dien-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (XE_DIEN); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import XE_DIEN, local, pretty

SLUG = 'thue-xe-dien-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


ROWS = XE_DIEN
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


SRC_URLS = ['https://lamdongtours.com/thue-o-to-da-lat/so-cho/xe-dien/',
            'https://lamdongtours.com/thue-o-to-da-lat/xe-vf3/',
            'https://sigo.vn/news/thue-xe-tu-lai-da-lat',
            'https://www.thuevf3dalat.com/',
            'https://topdalat.com/cac-diem-sac-xe-dien-vinfast-da-lat/',
            'https://lamdong360.net/post/tram-sac-vinfast-da-lat',
            'https://www.sggp.org.vn/lado-taxi-va-xanh-sm-dua-vinfast-vf-3-thanh-phuong-tien-du-lich-dac-biet-tai-da-lat-post809576.html',
            'https://www.vietnamtourism.com/vi/rent/da-lat']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the ''' + e('thue-xe-da-lat', 'Da Lat vehicle hire guide – every option compared') + '''. Prefer a petrol vehicle? See ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental (prices by model)') + ', ' + e('thue-xe-o-to-da-lat', 'car with driver') + ' or ' + e('thue-xe-may-da-lat', 'motorbike rental') + '''. 📞 Need to call now? Jump to <a href="#t8">where to rent an electric car</a>.</p>
<h2 id="t1">Electric car rental prices in Da Lat by model</h2>
<div class="tblwrap"><table><thead><tr><th>Model</th><th>Seats</th><th>Price/day (reference)</th></tr></thead><tbody>
<tr><td>VinFast VF3</td><td>4 (2 doors)</td><td>About 500,000–650,000 VND</td></tr>
<tr><td>VinFast VF5</td><td>5</td><td>About 800,000–950,000 VND</td></tr>
<tr><td>VinFast VF6, VF7</td><td>5</td><td>About 1,100,000–1,300,000 VND</td></tr>
<tr><td>VinFast VF8</td><td>5</td><td>About 1,200,000–1,600,000 VND</td></tr>
<tr><td>VinFast VF9</td><td>7</td><td>About 1,800,000–2,500,000 VND</td></tr>
</tbody></table></div>
<p class="note">Compiled from the public price lists of several Da Lat rental businesses: LamDongTours (updated April 2026), Sigo.vn (June 2025) and thuevf3dalat.com (viewed December 2026). Weekend, holiday and Tet prices are usually higher than weekdays; some businesses give about 10% off for multi-day rentals. Ask for an all-in price before you agree.</p>
<p>Three things to ask clearly: <em>whether the price includes charging</em> (some say “free charging”, others ask you to return the car with the same battery level as at pickup), <em>the daily kilometre limit</em> (some state about 250–300 km/day) and <em>whether out-of-province trips cost more than trips around town</em>.</p>

<h2 id="t2">VF3 or a bigger car?</h2>
<ul><li><strong>VF3</strong> is small, easy to turn in steep lanes and easy to park around ''' + e('ho-xuan-huong-da-lat', 'Xuan Huong Lake') + ' and ' + e('cho-dem-da-lat', 'Da Lat Market') + ''' – good for couples and groups of 2–3 touring town and nearby sights. It has only 2 doors, and the rear seat and boot are small: 4 adults with suitcases will be cramped.</li>
<li><strong>VF5, VF6, VF7</strong> have 5 seats, 4 doors and a bigger battery than the VF3 – good for small families adding ''' + e('doi-che-cau-dat', 'Cau Dat') + ' or ' + e('deo-ta-nung-da-lat', 'Ta Nung Pass') + ''' in one day.</li>
<li><strong>VF8, VF9</strong> are roomy and more comfortable for long drives – good for larger groups, older passengers or continuing beyond Da Lat.</li></ul>

<h2 id="t3">How far does the battery go in Da Lat?</h2>
<p>Da Lat's roads climb and descend constantly, so the battery drains faster than on flat roads. One Da Lat rental business states that a fully charged VF3 actually covers about <strong>160–180 km</strong> on hills with the air conditioning on, and that climbing drains the battery about 30% faster than flat roads; the same source gives about 260 km for the VF5, about 360 km for the VF8 and about 400 km for the VF9 per charge (reference figures; real range depends on how you drive).</p>
<ul><li>For town and nearby sights such as ''' + e('thung-lung-tinh-yeu-doi-mong-mo', 'the Valley of Love') + ', ' + e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake') + ' and ' + e('thac-da-lat', 'Datanla Waterfall') + ''', a VF3 is usually enough for a whole day.</li>
<li>Before going up ''' + e('nui-langbiang-da-lat', 'Langbiang') + ' or ' + e('san-may-da-lat', 'cloud hunting') + ''' at Cau Dat early in the morning, charge fully the night before – do not set off with the battery below about 20%.</li>
<li>Going down the Prenn, Mimosa and Ta Nung passes: set regenerative braking to a high level – it saves the brakes and puts a little charge back into the battery.</li>
<li>Driving to Nha Trang or Mui Ne: rent a car with a bigger battery (VF5 or above), check charging stations along the route in the app beforehand, and ask whether the business allows out-of-province trips.</li></ul>

<h2 id="t4">Electric car charging stations in Da Lat</h2>
<p>Da Lat has many VinFast (V-Green) fast-charging stations open 24/7. Some easy-to-find public stations listed by several local travel sites:</p>
<ul><li><strong>Dinh 3 Bao Dai car park</strong> – 01 Trieu Viet Vuong Street (near ''' + e('dinh-bao-dai-da-lat', 'Bao Dai Palace') + ''').</li>
<li><strong>Da Lat 79 car park</strong> – 234 Tran Dai Nghia Street (on the road to Tuyen Lam Lake).</li>
<li><strong>Nam Ho car park</strong> – 03 Nam Ho Street.</li>
<li><strong>Petrol station No. 27 – V&amp;R</strong> – National Highway 20, towards Cau Dat (Xuan Truong).</li></ul>
<p>There are also many smaller charging points in town. Sources give different numbers of plugs and power for each station, and some stations are under maintenance – always open the <strong>VinFast or V-GREEN app</strong> to see which stations are free before you go. Reference charging price is about <strong>3,858 VND/kWh</strong> (VAT included); leaving the car plugged in long after it is full may incur an idle fee. About 30 minutes at a fast charger adds a good amount of range – handy during breakfast or a coffee stop.</p>

<h2 id="t5">Documents, deposit and contract</h2>
<ul><li><strong>A valid car driving licence</strong>, class B (or B1, B2 issued before 2025). Foreign visitors need a driving permit valid in Vietnam.</li>
<li><strong>A chip-based citizen ID card</strong> or a level-2 VNeID account, or a passport.</li>
<li><strong>Deposit:</strong> businesses state from about 2 million up to 5–10 million VND depending on the car, or a motorbike registered in your name left as collateral together with its registration papers. Get a receipt stating the conditions for getting the deposit back.</li>
<li><strong>At pickup:</strong> film a video around the car, screenshot the <strong>battery % and odometer</strong>, and ask how to open the charging port, how to pay at stations (app or card) and the roadside assistance number if the battery runs out on the road.</li></ul>
<p>Checking the car, insurance and handling minor scrapes work the same as for petrol cars – see the details in ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car rental in Da Lat') + '''.</p>

<h2 id="t6">Renting an electric motorbike in Da Lat</h2>
<p>Most motorbike rental shops in Da Lat rent petrol bikes (manual and automatic scooters). Few have electric motorbikes – if you want one, call the shops in the ''' + e('thue-xe-may-da-lat', 'motorbike rental list') + ''' first, or search “thuê xe máy điện Đà Lạt” on Google Maps and choose a place with many recent reviews.</p>
<ul><li><strong>Licence:</strong> small electric motorbikes (up to 4 kW, design speed no more than 50 km/h – classed as mopeds) need no licence, but the rider must be at least 16; more powerful ones need an A1 licence.</li>
<li><strong>Hills:</strong> Da Lat has many steep slopes; a small electric bike carrying 2 people up a long climb will struggle and drain fast. Ask the shop how far it goes and where to charge, and do not pick an electric bike for long routes such as Langbiang or Cau Dat.</li>
<li>For 1–2 people going far in a day, a ''' + e('thue-xe-may-da-lat', 'petrol scooter or manual bike') + ''' is still the safer choice.</li></ul>

<h2 id="t7">Electric taxis – when you don't want to drive</h2>
<p>No licence, or only a few trips to make: Da Lat has many electric taxis. According to Sai Gon Giai Phong newspaper (August 2025), Lado Taxi works with GSM (Xanh SM) to run more than 2,500 VF5 and VF e34 electric taxis and added the VF3 as a passenger car in Da Lat and Duc Trong; book through the Lado Taxi or Xanh SM apps or the 1900 1111 hotline. (Lado Taxi is a taxi company and has nothing to do with LaDo Travel.) For an electric car with driver for a whole day, see ''' + e('thue-xe-o-to-da-lat', 'car with driver') + ' or ' + e('tour-da-lat-1-ngay', 'Da Lat one-day tours') + '''.</p>

<h2 id="t8">Where to rent an electric car in Da Lat</h2>
<p>A self-drive electric car rental business with many good reviews on Google Maps (Google Maps directory survey, October 2026). Call to ask which models are free, the all-in price, charging fees and the deposit.</p>
''' + table('en', ROWS) + '''
<p>To find more: open Google Maps, search “thuê xe điện Đà Lạt” or “thuê VF3 Đà Lạt”, filter for 4.5 stars or more with many recent reviews, and read the low reviews too to see how they handle deposits, weak batteries and scrapes. Some petrol-car businesses in the ''' + e('thue-xe-tu-lai-da-lat', 'self-drive rental guide') + ''' also have electric cars – just call and ask.</p>
'''

en_faq = [
    ('How much does it cost to rent an electric car in Da Lat?', 'Reference prices: VinFast VF3 about 500,000–650,000 VND/day, VF5 about 800,000–950,000 VND, VF6 and VF7 about 1.1–1.3 million, VF8 about 1.2–1.6 million and VF9 about 1.8–2.5 million VND/day. Weekends, holidays and Tet cost more.'),
    ('Can a rented VF3 make it to Langbiang or Cau Dat?', 'Yes, if you charge fully before setting off. According to one Da Lat rental business, a fully charged VF3 actually covers about 160–180 km on hills; do not start a long climb with the battery below about 20%.'),
    ('Where can I charge an electric car in Da Lat?', 'There are many VinFast fast-charging stations open 24/7, for example the Dinh 3 car park (01 Trieu Viet Vuong), the Da Lat 79 car park (234 Tran Dai Nghia), the Nam Ho car park (03 Nam Ho) and petrol station No. 27 on National Highway 20. Check free stations in the VinFast or V-GREEN app.'),
    ('How much does charging cost in Da Lat?', 'The reference price at VinFast stations is about 3,858 VND/kWh (VAT included). Some rental businesses include charging in the price, others ask you to return the car with the same battery level as at pickup – ask first.'),
    ('What documents do I need to rent a self-drive electric car in Da Lat?', 'A valid class B car licence (or an older B1/B2), a chip-based citizen ID card or level-2 VNeID (or a passport), and a deposit from about 2 million VND upwards or a motorbike registered in your name with its papers, depending on the business.'),
    ('Can I rent an electric motorbike in Da Lat?', 'Yes, but few places offer them; most shops rent petrol bikes. Call ahead. Small electric motorbikes (up to 4 kW, no more than 50 km/h) need no licence and the rider must be at least 16; Da Lat is hilly, so small electric bikes suit the town centre better than long trips.'),
]
en_toc = [('t1', 'Prices by model'), ('t2', 'VF3 or a bigger car?'), ('t3', 'Battery range in Da Lat'), ('t4', 'Charging stations'),
          ('t5', 'Documents, deposit, contract'), ('t6', 'Electric motorbikes'), ('t7', 'Electric taxis'), ('t8', 'Where to rent')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option, prices, where to hire'), ('thue-xe-tu-lai-da-lat', 'Da Lat self-drive car rental: prices by model, documents, deposit'),
           ('thue-xe-o-to-da-lat', 'Da Lat car rental: car with driver, airport transfers'), ('thue-xe-may-da-lat', 'Motorbike rental in Da Lat'),
           ('taxi-da-lat', 'Taxis in Da Lat'), ('di-da-lat-bang-gi', 'How to get to Da Lat')]
en_src = list(zip(SRC_URLS, [
    'LamDongTours – Electric car rental in Da Lat, VF3–VF9 price list (updated 4/2026, Vietnamese)',
    'LamDongTours – Self-drive VF3 rental in Da Lat, range on hills (4/2026, Vietnamese)',
    'Sigo.vn – Self-drive rental in Da Lat: VF3, VF8, VF9 prices, procedures, km limits (6/2025, Vietnamese)',
    'Thuevf3dalat.com – VF3 rental prices, deposit (viewed 12/2026, Vietnamese)',
    'TopDaLat – VinFast charging points in Da Lat, charging price (updated 7/2026, Vietnamese)',
    'Lamdong360 – Addresses of VinFast charging stations in Da Lat (Vietnamese)',
    'SGGP – Lado Taxi and Xanh SM make the VinFast VF 3 a tourist vehicle in Da Lat (8/2025, Vietnamese)',
    'Vietnamtourism – Da Lat vehicle rental directory (Google Maps survey 21/10/2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat electric car rental 2026: VinFast VF3 self-drive, prices, charging | LaDo',
     'Da Lat electric car rental 2026 – self-drive VinFast VF3, VF5, VF8: prices, charging stations, electric motorbikes',
     'Electric car rental in Da Lat 2026: VinFast VF3 about 500,000–650,000 VND/day, VF5 about 800,000–950,000, VF8 about 1.2–1.6 million; battery range on hills, fast chargers at Dinh 3, Nam Ho, Tran Dai Nghia, charging price, documents, deposit and electric motorbikes.',
     '<strong>Electric car rental in Da Lat</strong> is popular with groups of 2–4: the cars are quiet, there is no petrol smell, and they are easy to park on steep, narrow streets. '
     'The most common model is the <strong>VinFast VF3</strong>, at a reference price of about <strong>500,000–650,000 VND/day</strong>; roomier cars such as the VF5, VF8 and VF9 cost more. '
     'This guide helps you choose a model, work out range on Da Lat\'s hills and passes, find charging stations, and understand documents and deposits – plus what to do if you want an electric motorbike.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'VF3 about 500,000–650,000 VND/day, VF5, VF8, VF9; battery range on hills, fast chargers and charging price, documents, deposit, electric motorbikes – plus a business to call directly.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리 – 모든 탈것 비교') + ' 시리즈의 글입니다. 휘발유 차량을 원한다면 ' + k('thue-xe-tu-lai-da-lat', '셀프 드라이브 차량 대여(차종별 요금)') + ', ' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ' 또는 ' + k('thue-xe-may-da-lat', '오토바이 대여') + '''를 보세요. 📞 바로 연락하려면 <a href="#t8">전기차 대여처</a>로 가세요.</p>
<h2 id="t1">달랏 전기차 대여 차종별 요금</h2>
<div class="tblwrap"><table><thead><tr><th>차종</th><th>좌석</th><th>하루 요금 (참고)</th></tr></thead><tbody>
<tr><td>VinFast VF3</td><td>4인승 (2도어)</td><td>약 500,000–650,000동</td></tr>
<tr><td>VinFast VF5</td><td>5인승</td><td>약 800,000–950,000동</td></tr>
<tr><td>VinFast VF6, VF7</td><td>5인승</td><td>약 1,100,000–1,300,000동</td></tr>
<tr><td>VinFast VF8</td><td>5인승</td><td>약 1,200,000–1,600,000동</td></tr>
<tr><td>VinFast VF9</td><td>7인승</td><td>약 1,800,000–2,500,000동</td></tr>
</tbody></table></div>
<p class="note">달랏의 여러 대여 업체가 공개한 요금표를 모았습니다: LamDongTours(2026년 4월 업데이트), Sigo.vn(2025년 6월), thuevf3dalat.com(2026년 12월 확인). 주말, 공휴일, 뗏(설)에는 보통 평일보다 비싸고, 여러 날 빌리면 약 10% 할인해 주는 곳도 있습니다. 계약 전에 총액을 물어보세요.</p>
<p>꼭 물어볼 세 가지: <em>요금에 충전비가 포함되는지</em>(“무료 충전”이라고 하는 곳도 있고, 받을 때와 같은 배터리 잔량으로 반납하라는 곳도 있음), <em>하루 주행 거리 제한</em>(하루 약 250–300km로 적은 곳도 있음), <em>다른 성(省)으로 갈 때 시내 요금과 다른지</em>.</p>

<h2 id="t2">VF3를 고를까, 더 큰 차를 고를까?</h2>
<ul><li><strong>VF3</strong>는 작아서 가파른 골목에서 돌리기 쉽고, ''' + k('ho-xuan-huong-da-lat', '쑤언흐엉 호수') + '와 ' + k('cho-dem-da-lat', '달랏 시장') + ''' 주변에서도 주차하기 쉽습니다. 커플이나 2–3명이 시내와 가까운 명소를 다니기에 좋습니다. 문이 2개뿐이고 뒷좌석과 트렁크가 작아서 성인 4명이 캐리어까지 싣기엔 좁습니다.</li>
<li><strong>VF5, VF6, VF7</strong>은 5인승 4도어로 VF3보다 배터리가 커서, 하루에 ''' + k('doi-che-cau-dat', '꺼우닷(Cầu Đất)') + '이나 ' + k('deo-ta-nung-da-lat', '따눙(Tà Nung) 고개') + '''까지 다녀오는 소가족에게 맞습니다.</li>
<li><strong>VF8, VF9</strong>은 넓고 장거리에 더 편해서 인원이 많거나 어르신과 함께하거나 달랏 밖으로 계속 이동할 때 좋습니다.</li></ul>

<h2 id="t3">달랏에서 배터리로 얼마나 갈 수 있나?</h2>
<p>달랏 길은 오르막과 내리막이 계속 이어져 평지보다 배터리가 빨리 닳습니다. 달랏의 한 대여 업체는 VF3를 완충하면 언덕길에서 에어컨을 켜고 실제로 약 <strong>160–180km</strong>를 가며, 오르막에서는 평지보다 배터리가 약 30% 빨리 줄어든다고 적고 있습니다. 같은 출처에 따르면 1회 충전 시 VF5는 약 260km, VF8은 약 360km, VF9은 약 400km입니다(참고 수치이며 실제는 운전 습관에 따라 다름).</p>
<ul><li>시내와 ''' + k('thung-lung-tinh-yeu-doi-mong-mo', '사랑의 계곡') + ', ' + k('ho-tuyen-lam-da-lat', '뚜옌럼 호수') + ', ' + k('thac-da-lat', '다딴라 폭포') + ''' 같은 가까운 명소라면 VF3로 보통 하루 종일 충분합니다.</li>
<li>이른 아침 ''' + k('nui-langbiang-da-lat', '랑비앙(Langbiang)') + '에 오르거나 꺼우닷으로 ' + k('san-may-da-lat', '운해 보러') + ''' 가기 전에는 전날 밤에 완충하세요. 배터리가 약 20% 미만일 때 출발하지 마세요.</li>
<li>쁘렌(Prenn), 미모사(Mimosa), 따눙 고개를 내려갈 때는 회생 제동을 높은 단계로 두세요. 브레이크 부담을 덜고 배터리도 조금 충전됩니다.</li>
<li>나트랑이나 무이네로 갈 때는 배터리가 큰 차(VF5 이상)를 빌리고, 앱에서 경로상의 충전소를 미리 확인하며, 다른 성으로 가도 되는지 업체에 물어보세요.</li></ul>

<h2 id="t4">달랏 전기차 충전소</h2>
<p>달랏에는 24시간 운영하는 VinFast(V-Green) 급속 충전소가 많습니다. 여러 현지 여행 사이트에 소개된 찾기 쉬운 공용 충전소:</p>
<ul><li><strong>딘 3 바오다이 주차장(Bãi đỗ xe Dinh 3)</strong> – 01 Triệu Việt Vương (''' + k('dinh-bao-dai-da-lat', '바오다이 별궁') + ''' 근처).</li>
<li><strong>달랏 79 주차장(Bãi đỗ xe Đà Lạt 79)</strong> – 234 Trần Đại Nghĩa (뚜옌럼 호수 가는 길).</li>
<li><strong>남호 주차장(Bãi đỗ xe Nam Hồ)</strong> – 03 Nam Hồ.</li>
<li><strong>27번 주유소 – V&amp;R (Cửa hàng xăng dầu số 27)</strong> – 20번 국도, 꺼우닷 방면 (Xuân Trường).</li></ul>
<p>시내에는 작은 충전 지점도 많습니다. 충전소별 충전기 수와 출력은 출처마다 다르고 점검 중인 곳도 있으니, 가기 전에 항상 <strong>VinFast 또는 V-GREEN 앱</strong>에서 빈 충전소를 확인하세요. 충전 요금은 약 <strong>kWh당 3,858동</strong>(VAT 포함)이며, 완충 후에도 오래 꽂아 두면 점유 요금이 붙을 수 있습니다. 급속 충전소에서 약 30분이면 꽤 많이 충전되니 아침 식사나 커피 시간에 들르기 좋습니다.</p>

<h2 id="t5">서류, 보증금과 계약</h2>
<ul><li><strong>유효한 자동차 운전면허</strong> B종(또는 2025년 이전 발급 B1, B2). 외국인은 베트남에서 유효한 운전 허가가 필요합니다.</li>
<li><strong>칩 내장 신분증(CCCD)</strong> 또는 VNeID 2단계 계정, 또는 여권.</li>
<li><strong>보증금:</strong> 차량에 따라 약 2,000,000동부터 5,000,000–10,000,000동까지 적힌 곳이 있고, 본인 명의 오토바이와 등록증을 담보로 맡기는 방법도 있습니다. 보증금 반환 조건이 적힌 영수증을 받으세요.</li>
<li><strong>인수할 때:</strong> 차 주위를 영상으로 찍고 <strong>배터리 %와 주행 거리</strong>를 화면 캡처하세요. 충전구 여는 법, 충전소 결제 방법(앱 또는 카드), 도중에 배터리가 떨어졌을 때 긴급 출동 번호를 물어보세요.</li></ul>
<p>차량 점검, 보험, 접촉 사고 처리는 휘발유 차와 같습니다. 자세한 내용은 ''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 차량 대여') + '''를 보세요.</p>

<h2 id="t6">달랏에서 전기 오토바이 빌리기</h2>
<p>달랏의 오토바이 대여점 대부분은 휘발유 오토바이(기어 오토바이, 스쿠터)를 빌려줍니다. 전기 오토바이를 갖춘 곳은 적으니, 원한다면 ''' + k('thue-xe-may-da-lat', '오토바이 대여점 목록') + '''의 가게에 먼저 전화해 보거나 구글 지도에서 “thuê xe máy điện Đà Lạt”을 검색해 최근 리뷰가 많은 곳을 고르세요.</p>
<ul><li><strong>면허:</strong> 소형 전기 오토바이(출력 4kW 이하, 설계 속도 50km/h 이하 – 원동기로 분류)는 면허가 필요 없지만 만 16세 이상이어야 합니다. 그보다 강한 차량은 A1 면허가 필요합니다.</li>
<li><strong>언덕:</strong> 달랏은 가파른 언덕이 많습니다. 소형 전기 오토바이에 2명이 타고 긴 오르막을 오르면 힘이 약하고 배터리가 빨리 닳습니다. 얼마나 갈 수 있는지, 어디서 충전하는지 가게에 묻고, 랑비앙이나 꺼우닷 같은 먼 코스에는 전기 오토바이를 고르지 마세요.</li>
<li>1–2명이 하루에 멀리 다닌다면 ''' + k('thue-xe-may-da-lat', '휘발유 스쿠터나 기어 오토바이') + '''가 여전히 더 확실한 선택입니다.</li></ul>

<h2 id="t7">전기 택시 – 직접 운전하기 싫을 때</h2>
<p>면허가 없거나 몇 구간만 이동한다면 달랏에는 전기 택시가 많습니다. 사이공 자이퐁(Sài Gòn Giải Phóng) 신문(2025년 8월)에 따르면, 라도 택시(Lado Taxi)는 GSM(Xanh SM)과 협력해 VF5, VF e34 전기 택시 2,500대 이상을 운영하고 VF3를 달랏과 득쫑(Đức Trọng)의 승객용 차량으로 추가했습니다. Lado Taxi, Xanh SM 앱이나 콜센터 1900 1111로 부르세요. (Lado Taxi는 택시 회사이며 LaDo Travel과 관계가 없습니다.) 하루 종일 기사 포함 전기차를 원한다면 ''' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ' 또는 ' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + '''를 보세요.</p>

<h2 id="t8">달랏 전기차 대여처</h2>
<p>구글 지도에서 좋은 리뷰가 많은 셀프 드라이브 전기차 대여 업체입니다(2026년 10월 구글 지도 목록 조사). 대여 가능한 차종, 총액, 충전비, 보증금을 전화로 물어보세요.</p>
''' + table('ko', ROWS) + '''
<p>더 찾으려면: 구글 지도에서 “thuê xe điện Đà Lạt” 또는 “thuê VF3 Đà Lạt”를 검색해 별점 4.5 이상, 최근 리뷰가 많은 곳을 고르고, 낮은 별점 리뷰도 읽어 보증금, 배터리 부족, 접촉 사고를 어떻게 처리하는지 확인하세요. ''' + k('thue-xe-tu-lai-da-lat', '셀프 드라이브 대여 글') + '''에 있는 휘발유 차 업체 중에도 전기차를 갖춘 곳이 있으니 전화해 물어보세요.</p>
'''

ko_faq = [
    ('달랏에서 전기차를 빌리면 얼마인가요?', '참고 요금: VinFast VF3 하루 약 500,000–650,000동, VF5 약 800,000–950,000동, VF6·VF7 약 1,100,000–1,300,000동, VF8 약 1,200,000–1,600,000동, VF9 약 1,800,000–2,500,000동입니다. 주말, 공휴일, 뗏에는 더 비쌉니다.'),
    ('빌린 VF3로 랑비앙이나 꺼우닷까지 갈 수 있나요?', '네, 출발 전에 완충하면 됩니다. 달랏의 한 대여 업체에 따르면 완충한 VF3는 언덕길에서 실제로 약 160–180km를 갑니다. 배터리가 약 20% 미만일 때 긴 오르막을 시작하지 마세요.'),
    ('달랏에서 전기차는 어디서 충전하나요?', '24시간 운영하는 VinFast 급속 충전소가 많습니다. 예: 딘 3 주차장(01 Triệu Việt Vương), 달랏 79 주차장(234 Trần Đại Nghĩa), 남호 주차장(03 Nam Hồ), 20번 국도의 27번 주유소. VinFast 또는 V-GREEN 앱에서 빈 충전소를 확인하세요.'),
    ('달랏 전기차 충전 요금은 얼마인가요?', 'VinFast 충전소의 참고 요금은 kWh당 약 3,858동(VAT 포함)입니다. 충전비가 요금에 포함된 업체도 있고, 받을 때와 같은 배터리 잔량으로 반납하라는 업체도 있으니 미리 물어보세요.'),
    ('달랏에서 셀프 드라이브 전기차를 빌리려면 어떤 서류가 필요한가요?', '유효한 B종(또는 예전 B1, B2) 자동차 면허, 칩 내장 신분증이나 VNeID 2단계(또는 여권), 그리고 업체에 따라 약 2,000,000동 이상의 보증금이나 본인 명의 오토바이와 등록증이 필요합니다.'),
    ('달랏에서 전기 오토바이를 빌릴 수 있나요?', '네, 하지만 갖춘 곳이 적고 대부분 휘발유 오토바이를 빌려줍니다. 미리 전화하세요. 소형 전기 오토바이(4kW 이하, 50km/h 이하)는 면허가 필요 없고 만 16세 이상이면 됩니다. 달랏은 언덕이 많아 소형 전기 오토바이는 먼 거리보다 시내 중심에 더 맞습니다.'),
]
ko_toc = [('t1', '차종별 요금'), ('t2', 'VF3 vs 더 큰 차'), ('t3', '달랏에서 배터리 주행 거리'), ('t4', '충전소'),
          ('t5', '서류, 보증금, 계약'), ('t6', '전기 오토바이'), ('t7', '전기 택시'), ('t8', '대여처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리: 종류, 요금, 대여처'), ('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 차량 대여: 차종별 요금, 서류, 보증금'),
           ('thue-xe-o-to-da-lat', '달랏 자동차 대여: 기사 포함 차량, 공항 픽업'), ('thue-xe-may-da-lat', '달랏 오토바이 대여'),
           ('taxi-da-lat', '달랏 택시'), ('di-da-lat-bang-gi', '달랏 가는 방법')]
ko_src = list(zip(SRC_URLS, [
    'LamDongTours – 달랏 전기차 대여, VF3–VF9 요금표 (2026년 4월 업데이트, 베트남어)',
    'LamDongTours – 달랏 VF3 셀프 드라이브, 언덕길 주행 거리 (2026년 4월, 베트남어)',
    'Sigo.vn – 달랏 셀프 드라이브: VF3, VF8, VF9 요금, 절차, 주행 거리 제한 (2025년 6월, 베트남어)',
    'Thuevf3dalat.com – VF3 대여 요금, 보증금 (2026년 12월 확인, 베트남어)',
    'TopDaLat – 달랏 VinFast 충전 지점, 충전 요금 (2026년 7월 업데이트, 베트남어)',
    'Lamdong360 – 달랏 VinFast 충전소 주소 (베트남어)',
    'SGGP – Lado Taxi와 Xanh SM, VinFast VF 3를 달랏 관광 차량으로 (2025년 8월, 베트남어)',
    'Vietnamtourism – 달랏 차량 대여 목록 (2026년 10월 21일 구글 지도 조사, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 전기차 대여 2026: VinFast VF3 셀프 드라이브, 요금, 충전소 | LaDo',
     '달랏 전기차 대여 2026 – VinFast VF3, VF5, VF8 셀프 드라이브: 요금, 충전소, 전기 오토바이',
     '달랏 전기차 대여 2026: VinFast VF3 하루 약 500,000–650,000동, VF5 약 800,000–950,000동, VF8 약 1,200,000–1,600,000동; 언덕길 배터리 주행 거리, 딘 3·남호·쩐다이응이아 급속 충전소, 충전 요금, 서류, 보증금, 전기 오토바이.',
     '<strong>달랏 전기차 대여</strong>는 2–4명 일행에게 인기 있는 선택입니다. 조용하고 기름 냄새가 없으며, 가파르고 좁은 길에서도 주차하기 쉽습니다. '
     '가장 흔한 차종은 <strong>VinFast VF3</strong>로 참고 요금은 <strong>하루 약 500,000–650,000동</strong>이며, VF5, VF8, VF9 같은 넓은 차는 더 비쌉니다. '
     '이 글은 차종 고르기, 달랏 언덕과 고개길에서의 주행 거리 계산, 충전소 위치, 서류와 보증금, 그리고 전기 오토바이를 원할 때 알아 둘 점을 안내합니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', 'VF3 하루 약 500,000–650,000동, VF5, VF8, VF9; 언덕길 배터리 주행 거리, 급속 충전소와 충전 요금, 서류, 보증금, 전기 오토바이, 바로 전화할 수 있는 대여처.'))

from builder import check_links
print('broken:', check_links())
