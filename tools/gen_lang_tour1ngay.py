"""Bản tiếng Anh + tiếng Hàn của /blog/tour-da-lat-1-ngay/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TOUR); chỉ dịch mô tả và khu vực.
Hàm table() và NOTE dùng lại từ gen_lang_thueoto.py (chép phần cần thiết, không import để tránh chạy lại tệp đó)."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

SLUG = 'tour-da-lat-1-ngay'
DATE = '2026-12-13'
VI = '../../../blog/'   # bài tiếng Việt chưa có bản dịch
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text, anchor=''):
    """Link tới bản cùng ngôn ngữ nếu đã có, không thì tới bài tiếng Việt (ghi chú ngôn ngữ)."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


AREA = {
    'en': {'Lang Biang – Đà Lạt': 'Lang Biang ward, Da Lat', 'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lang Biang – Đà Lạt': '달랏 랑비앙 동', 'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': 'Da Lat day tours, cloud-hunting tours, airport transfers',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': 'Private car with driver for a tour of your choice, 4–16 seats',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': 'Cars with driver or self-drive for groups planning their own day',
        'C9bikes – Dalat bicycle rental & Tours': 'Bicycle tours around Da Lat',
    },
    'ko': {
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '달랏 1일 투어, 운해 투어, 공항 픽업',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '원하는 코스로 다니는 기사 포함 전용 차량, 4–16인승',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '일정을 직접 짜는 단체용 기사 포함 또는 셀프 드라이브 차량',
        'C9bikes – Dalat bicycle rental & Tours': '달랏 주변 자전거 투어',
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


SRC = [
    'https://www.vietnambooking.com/du-lich/tour-city-da-lat-1-ngay.html',
    'https://www.vietnambooking.com/du-lich/tour-da-lat-1-ngay.html',
    'https://www.vietnambooking.com/du-lich/tour-langbiang-1-ngay.html',
    'https://localvietnam.com/?p=129087',
    'https://www.klook.com/en-AU/destination/c207-da-lat/1002-day-trips/',
    'https://baovanhoa.vn/du-lich/lam-dong-yeu-cau-dung-ban-ve-tham-quan-trai-phep-tai-thac-voi-247939.html',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = '''<h2 id="t1">Types of one-day Da Lat tours</h2><p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle rental in Da Lat – every option compared') + '''. 📞 Want to book now? Jump to the <a href="#t8">list of local tour and private car operators with phone numbers</a>.</p>
<div class="tblwrap"><table><thead><tr><th>Tour type</th><th>What it is</th><th>Best for</th></tr></thead><tbody>
<tr><td>Group city tour</td><td>Shared group, 16–45 seat coach, fixed schedule, cheapest price per person</td><td>1–3 travellers, first visit to Da Lat</td></tr>
<tr><td>Private tour (car + driver)</td><td>You choose the stops and times, with or without a guide</td><td>Families, groups of 4–7, older relatives, small children</td></tr>
<tr><td>Countryside and waterfall tour</td><td>Pongour Falls, Datanla, flower villages, tea hills, Linh An Pagoda…</td><td>Nature lovers who have already seen the centre</td></tr>
<tr><td>Cloud-hunting tour</td><td>Very early start (around 4–5 am), often with a jeep ride</td><td>Early risers, dry season</td></tr>
<tr><td>Adventure tour</td><td>Canyoning, trekking, kayaking on Tuyen Lam Lake</td><td>Young, active travellers</td></tr>
</tbody></table></div>
<p class="note">Prices in this guide come from tour and car rental websites updated in 2026 and are for reference only. They change with the season, group size, public holidays and Tet.</p>

<h2 id="t2">Group city tour: price and sample itinerary</h2>
<p>For example, one group city tour on sale in 2026 costs <strong>890,000 VND per adult</strong>, including: tour vehicle, guide, lunch (meals from about 140,000 VND each), first entry tickets to the stops on the programme, travel insurance and drinking water. <strong>Not included</strong>: 8% VAT, the alpine coaster and the walk down to Datanla Falls, personal expenses and stops outside the programme.</p>
<p><strong>Sample itinerary:</strong></p>
<ul><li><strong>Morning:</strong> ''' + e('dinh-bao-dai-da-lat', 'Bao Dai Palace') + ''' – Truc Lam Monastery – ''' + e('thac-da-lat', 'Datanla Falls') + '''.</li>
<li><strong>Lunch:</strong> at a restaurant.</li>
<li><strong>Afternoon:</strong> a photo park, the ''' + e('vuon-hoa-thanh-pho-da-lat', 'Da Lat Flower Garden') + ''' or the ''' + e('thung-lung-tinh-yeu-doi-mong-mo', 'Valley of Love') + ''' (extra charge on some tours), a hydrangea garden, Dream Hill.</li></ul>
<p>Group city tours usually pick up from hotels in the centre; be at the pickup point 15 minutes early. The order of stops may change from day to day.</p>

<h2 id="t3">Private tour with car and driver</h2>
<p>If there are 4 or more of you, hiring a private car with driver is often <strong>not more expensive</strong> than a group tour, and far more flexible. Reference prices for 2026 (excluding VAT):</p>
<ul><li>7-seat car, full-day city tour: about <strong>1,200,000 VND</strong>.</li>
<li>16-seat van: about <strong>1,300,000–1,800,000 VND</strong>.</li>
<li>Overtime (after about 5 pm): about 100,000 VND per hour for small cars.</li></ul>
<p>Private car prices usually <em>do not include</em> entry tickets or meals. Choose stops to suit your interests: nature (lakes, hills, waterfalls), cafés with a view, or places for children. See more prices and surcharges in the guide to ''' + e('thue-xe-o-to-da-lat', 'car rental in Da Lat') + '''.</p>

<h2 id="t4">Countryside, waterfall and cloud-hunting tours</h2>
<ul><li><strong>Waterfall tours:</strong> usually combine ''' + e('thac-da-lat', 'Datanla, Prenn and Pongour') + ''' with flower villages, tea hills, Linh An Pagoda, a cricket farm and a weasel coffee farm.</li>
<li><strong>Cloud-hunting tours:</strong> leave while it is still dark for a cloud-viewing hill, often with a jeep ride; best in the dry season (around November – April). Read the ''' + e('san-may-da-lat', 'cloud-hunting guide') + ''' first.</li>
<li><strong>Langbiang tours:</strong> many tours <em>do not include</em> the jeep up to Radar Peak (one tour lists about 120,000 VND per person) – ask first. See ''' + e('nui-langbiang-da-lat', 'Langbiang Mountain') + '''.</li></ul>
<p><strong>⚠️ Beware of tours that include Elephant Falls:</strong> many tour websites (international ones too) still list "Elephant Waterfall" in their itineraries, but according to Van Hoa newspaper (July 2026) the site <strong>has been closed since 2021</strong>. Ask the operator which stop will replace it before you pay.</p>

<h2 id="t5">Children's prices and cancellation</h2>
<p>Example rules from one group city tour in 2026:</p>
<ul><li>Under 4 (or under 1 m): free, parents pay any separately charged items; one free child per adult.</li>
<li>Aged 4–9 (1 m to under 1.3 m): <strong>75% of the adult price</strong>, including meal, seat and tickets.</li>
<li>From 10 (or from 1.3 m): adult price.</li>
<li><strong>Cancellation:</strong> fees from 30% to 100% depending on when you cancel; at Tet and public holidays tours are usually <strong>non-refundable, non-cancellable and non-changeable</strong>.</li></ul>
<p>Every operator has its own rules – read the cancellation terms carefully, especially for Tet.</p>

<h2 id="t6">6 things to check before booking</h2>
<ol><li><strong>What the price includes:</strong> entry tickets, lunch, VAT, jeep, alpine coaster?</li>
<li><strong>Whether each stop is still open</strong> (Elephant Falls, for example, is closed) and whether it is a man-made photo park.</li>
<li><strong>Group size and vehicle</strong>: a 45-seat coach moves slower and waits longer than a 16-seat van.</li>
<li><strong>Pickup and drop-off times</strong>, and where you are picked up if your hotel is far from the centre.</li>
<li><strong>Cancellation and date-change terms</strong>, especially if it rains.</li>
<li><strong>Recent reviews</strong> of the operator (Google Maps, booking sites).</li></ol>

<h2 id="t7">Tour or on your own?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Tour</th><th>On your own (motorbike/car)</th></tr></thead><tbody>
<tr><td>Pros</td><td>No need to know the roads, a guide with you, many stops in one day</td><td>Your own schedule, stay longer where you like, cheaper for small groups</td></tr>
<tr><td>Cons</td><td>Fixed schedule, frequent shopping stops and photo parks</td><td>You plan everything and ride hills, passes and fog</td></tr>
<tr><td>Choose it when</td><td>Short trip, older relatives, no driving licence</td><td>You have a licence, love nature and stay 2–3 days or more</td></tr>
</tbody></table></div>
<p>To go on your own, see ''' + e('thue-xe-may-da-lat', 'motorbike rental in Da Lat') + ''' and the ''' + e('lich-trinh-da-lat-3-ngay-2-dem', '3-day Da Lat itinerary') + '''.</p>
<h2 id="t8">Tour and private car operators in Da Lat</h2>
<p>Besides online booking sites, you can contact the local operators below directly to ask about itineraries and prices.</p>
''' + table('en', TOUR) + '\n'

en_faq = [
    ('How much is a one-day Da Lat tour?', 'For example, one group city tour in 2026 costs 890,000 VND per adult, including transport, guide, lunch, first entry tickets, insurance and drinking water, excluding 8% VAT. A private 7-seat car with driver for a full-day city tour is about 1.2 million VND per car (excluding tickets, meals and VAT).'),
    ('Where does a Da Lat city tour go?', 'Sample itinerary: in the morning Bao Dai Palace, Truc Lam Monastery and Datanla Falls; lunch at a restaurant; in the afternoon a photo park, the Da Lat Flower Garden or the Valley of Love, a hydrangea garden and Dream Hill. The order may change from day to day.'),
    ('How are children charged on Da Lat tours?', 'Example from one 2026 tour: under 4 (under 1 m) free; aged 4–9 (1 m to under 1.3 m) 75% of the adult price; from 10 or 1.3 m tall, adult price. Each operator has its own rules.'),
    ('Can I still visit Elephant Falls on a Da Lat tour?', 'According to Van Hoa newspaper (July 2026), the Elephant Falls site has been closed since 2021, but many tour websites still list it. Ask the operator which stop will replace it before booking.'),
    ('Should I join a group tour or hire a private car in Da Lat?', 'For 1–3 people a group tour is cheaper. For 4 or more, a private 7-seat car with driver (about 1.2 million VND per day) is often not much more expensive and lets you choose your own times and stops.'),
]
en_toc = [('t1', 'Types of one-day tours'), ('t2', 'Group city tour: price and itinerary'), ('t3', 'Private tour with car and driver'),
          ('t4', 'Countryside, waterfalls and clouds'), ('t5', "Children's prices, cancellation"), ('t6', '6 things to check before booking'),
          ('t7', 'Tour or on your own?'), ('t8', 'Tour and private car operators')]
en_more = [('thue-xe-o-to-da-lat', 'Da Lat car rental: self-drive and car with driver'), ('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'),
           ('san-may-da-lat', 'Cloud hunting in Da Lat'), ('da-lat-co-gi-choi', 'Things to do in Da Lat'),
           ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights')]
en_src = list(zip(SRC, [
    'Vietnam Booking – One-day Da Lat city tour (price, inclusions, cancellation; Vietnamese)',
    "Vietnam Booking – One-day Da Lat tour (children's prices; Vietnamese)",
    'Vietnam Booking – One-day Langbiang tour (jeep not included; Vietnamese)',
    'LocalVietnam – Car with driver in Da Lat (May 2026)',
    'Klook – Day trips in Da Lat',
    'Van Hoa newspaper – Illegal ticket sales stopped at Elephant Falls (July 2026, Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat day tour 2026: city tour, cloud hunting, prices | LaDo',
     'One-day Da Lat tour 2026 – city tour, countryside tours, cloud hunting: prices, itineraries and how to choose',
     'One-day Da Lat tours 2026: group city tour about 890,000 VND per person (transport, guide, lunch, tickets), private 7-seat car with driver about 1.2 million VND per car. Tour types, sample itinerary, children\'s prices, cancellation and what to check before booking.',
     'If you would rather not plan the day or ride mountain passes yourself, a <strong>one-day Da Lat tour</strong> is the easiest option: pickup from your hotel, a guide, and 5–7 stops in a day. A group city tour costs about <strong>890,000 VND per person</strong> including transport, lunch and entry tickets; a private car with driver going wherever you like is about <strong>1.2 million VND per 7-seat car</strong>. This guide helps you pick the right kind of tour and avoid the common traps.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Group city tours, private car with driver, waterfall and cloud-hunting tours: 2026 prices, sample itinerary, children\'s prices, cancellation and 6 checks.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = '''<h2 id="t1">달랏 1일 투어의 종류</h2><p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 교통수단 대여 – 모든 차량 비교') + ''' 가이드의 일부입니다. 📞 바로 연락하고 싶다면 <a href="#t8">전화번호가 있는 달랏 현지 투어·전용 차량 업체 목록</a>으로 가세요.</p>
<div class="tblwrap"><table><thead><tr><th>투어 종류</th><th>특징</th><th>추천 대상</th></tr></thead><tbody>
<tr><td>조인 시내 투어</td><td>여러 손님과 함께, 16–45인승 버스, 정해진 일정, 1인 기준 가장 저렴</td><td>1–3명, 달랏 첫 방문</td></tr>
<tr><td>전용 투어(차량 + 기사)</td><td>방문지와 시간을 직접 선택, 가이드 포함 여부 선택 가능</td><td>가족, 4–7명 단체, 어르신·어린아이 동반</td></tr>
<tr><td>교외·폭포 투어</td><td>퐁가우(Pongour) 폭포, 다딴라(Datanla), 꽃 마을, 차밭, 린안(Linh Ẩn) 사원…</td><td>자연을 좋아하고 시내는 이미 본 사람</td></tr>
<tr><td>운해 투어</td><td>아주 이른 출발(새벽 4–5시경), 지프 구간이 있는 경우가 많음</td><td>일찍 일어날 수 있는 사람, 건기 여행</td></tr>
<tr><td>어드벤처 투어</td><td>캐니어닝, 트레킹, 뚜옌럼 호수 카약</td><td>활동적인 젊은 여행자</td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 2026년에 업데이트된 투어 판매·차량 대여 사이트에서 가져온 참고 가격입니다. 계절, 인원, 공휴일과 뗏(설)에 따라 달라집니다.</p>

<h2 id="t2">조인 시내 투어: 요금과 예시 일정</h2>
<p>예를 들어 2026년에 판매 중인 한 조인 시내 투어는 <strong>성인 1인 890,000동</strong>이며 포함 내역은 투어 차량, 가이드, 점심(1인 약 140,000동부터), 일정 내 관광지 첫 입장권, 여행자 보험, 생수입니다. <strong>불포함</strong>: 부가세 8%, 다딴라 폭포 알파인 코스터와 도보 하산, 개인 경비, 일정 외 방문지.</p>
<p><strong>예시 일정:</strong></p>
<ul><li><strong>오전:</strong> ''' + k('dinh-bao-dai-da-lat', '바오다이 궁전') + ''' – 쭉럼 선원 – ''' + k('thac-da-lat', '다딴라 폭포') + '''.</li>
<li><strong>점심:</strong> 식당에서 식사.</li>
<li><strong>오후:</strong> 포토존 한 곳, ''' + k('vuon-hoa-thanh-pho-da-lat', '달랏 시립 꽃 정원') + ''' 또는 ''' + k('thung-lung-tinh-yeu-doi-mong-mo', '사랑의 계곡') + '''(일부 투어는 추가 요금), 수국 정원, 꿈의 언덕(Đồi Mộng Mơ).</li></ul>
<p>조인 시내 투어는 보통 시내 호텔에서 픽업하며, 픽업 장소에 15분 일찍 나가 있는 것이 좋습니다. 방문 순서는 날에 따라 바뀔 수 있습니다.</p>

<h2 id="t3">기사 포함 전용 차량 투어</h2>
<p>4명 이상이라면 기사 포함 전용 차량이 조인 투어보다 <strong>크게 비싸지 않은</strong> 경우가 많고 훨씬 자유롭습니다. 2026년 참고 요금(부가세 별도):</p>
<ul><li>7인승 종일 시내 투어: 약 <strong>1,200,000동</strong>.</li>
<li>16인승: 약 <strong>1,300,000–1,800,000동</strong>.</li>
<li>시간 초과(오후 5시경 이후): 소형차 시간당 약 100,000동.</li></ul>
<p>전용 차량 요금에는 보통 입장권과 식사가 <em>포함되지 않습니다</em>. 자연(호수, 언덕, 폭포), 전망 좋은 카페, 아이들이 좋아할 곳 등 취향대로 방문지를 고르세요. 요금과 추가 요금은 ''' + k('thue-xe-o-to-da-lat', '달랏 차량 대여') + ''' 글에 더 자세히 있습니다.</p>

<h2 id="t4">교외·폭포·운해 투어</h2>
<ul><li><strong>폭포 투어:</strong> 보통 ''' + k('thac-da-lat', '다딴라, 프렌, 퐁가우 폭포') + '''를 꽃 마을, 차밭, 린안 사원, 귀뚜라미 농장, 족제비 커피 농장과 묶습니다.</li>
<li><strong>운해 투어:</strong> 어두울 때 출발해 운해 언덕에 오르며 지프 구간이 있는 경우가 많습니다. 건기(대략 11월–4월)가 가장 좋습니다. 먼저 ''' + k('san-may-da-lat', '달랏 운해 보기') + ''' 글을 읽어 보세요.</li>
<li><strong>랑비앙 투어:</strong> 많은 투어가 라다 봉우리까지 가는 지프 요금을 <em>포함하지 않습니다</em>(한 투어 기준 1인 약 120,000동). 미리 물어보세요.</li></ul>
<p><strong>⚠️ 코끼리 폭포(Thác Voi)가 포함된 투어 주의:</strong> 많은 투어 사이트(해외 사이트 포함)가 아직도 일정에 'Elephant Waterfall / 코끼리 폭포'를 넣고 있지만, 반호아(Văn Hóa) 신문(2026년 7월)에 따르면 이 관광지는 <strong>2021년부터 운영이 중단</strong>되었습니다. 결제 전에 어느 곳으로 대체하는지 확인하세요.</p>

<h2 id="t5">어린이 요금과 취소 규정</h2>
<p>2026년 한 조인 시내 투어의 예:</p>
<ul><li>4세 미만(또는 키 1m 미만): 무료, 별도 요금 항목은 부모가 부담; 성인 1명당 어린이 1명 무료.</li>
<li>4–9세(키 1m 이상 1.3m 미만): <strong>성인 요금의 75%</strong>, 식사·좌석·입장권 포함.</li>
<li>10세 이상(또는 키 1.3m 이상): 성인 요금.</li>
<li><strong>취소:</strong> 취소 시점에 따라 30%–100% 수수료; 뗏과 공휴일에는 보통 <strong>환불·취소·변경 불가</strong>입니다.</li></ul>
<p>업체마다 규정이 다르니, 특히 뗏 기간에는 취소 조건을 꼼꼼히 읽으세요.</p>

<h2 id="t6">예약 전에 확인할 6가지</h2>
<ol><li><strong>요금 포함 내역:</strong> 입장권, 점심, 부가세, 지프, 알파인 코스터?</li>
<li><strong>방문지가 아직 운영 중인지</strong>(예: 코끼리 폭포는 폐쇄) 그리고 인공 포토존인지.</li>
<li><strong>단체 인원과 차량 종류</strong>: 45인승 버스는 16인승보다 이동이 느리고 대기 시간이 깁니다.</li>
<li><strong>픽업·하차 시간</strong>, 호텔이 시내에서 멀다면 픽업 장소.</li>
<li><strong>취소·날짜 변경 조건</strong>, 특히 비가 올 때.</li>
<li>업체의 <strong>최근 리뷰</strong>(구글 지도, 예약 사이트).</li></ol>

<h2 id="t7">투어로 갈까, 직접 다닐까?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>투어</th><th>직접 다니기(오토바이/자동차)</th></tr></thead><tbody>
<tr><td>장점</td><td>길 걱정 없음, 가이드 동행, 하루에 여러 곳 방문</td><td>시간 자유, 마음에 드는 곳에 오래 머묾, 인원이 적으면 더 저렴</td></tr>
<tr><td>단점</td><td>일정 고정, 쇼핑 매장과 포토존 방문이 잦음</td><td>일정을 직접 짜야 하고 언덕, 고갯길, 안개 속 운전</td></tr>
<tr><td>이럴 때 추천</td><td>짧은 여행, 어르신 동반, 운전면허 없음</td><td>면허 있음, 자연을 좋아함, 2–3일 이상 머묾</td></tr>
</tbody></table></div>
<p>직접 다니려면 ''' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + '''와 ''' + k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정') + ''' 글을 참고하세요.</p>
<h2 id="t8">달랏 투어·전용 차량 업체</h2>
<p>온라인 예약 사이트 외에도 아래 현지 업체에 직접 연락해 일정과 요금을 문의할 수 있습니다.</p>
''' + table('ko', TOUR) + '\n'

ko_faq = [
    ('달랏 1일 투어는 얼마인가요?', '예를 들어 2026년 한 조인 시내 투어는 성인 1인 890,000동이며 차량, 가이드, 점심, 첫 입장권, 보험, 생수가 포함되고 부가세 8%는 별도입니다. 기사 포함 7인승 전용 차량으로 종일 시내 투어를 하면 차량당 약 120만 동입니다(입장권, 식사, 부가세 별도).'),
    ('달랏 시내 투어는 어디를 가나요?', '예시 일정: 오전 바오다이 궁전, 쭉럼 선원, 다딴라 폭포; 점심은 식당; 오후 포토존, 달랏 시립 꽃 정원 또는 사랑의 계곡, 수국 정원, 꿈의 언덕. 순서는 날에 따라 바뀔 수 있습니다.'),
    ('달랏 투어 어린이 요금은 어떻게 되나요?', '2026년 한 투어의 예: 4세 미만(키 1m 미만) 무료; 4–9세(키 1m 이상 1.3m 미만) 성인 요금의 75%; 10세 이상 또는 키 1.3m 이상 성인 요금. 업체마다 규정이 다릅니다.'),
    ('달랏 투어로 코끼리 폭포에 아직 갈 수 있나요?', '반호아 신문(2026년 7월)에 따르면 코끼리 폭포 관광지는 2021년부터 운영이 중단되었지만, 많은 투어 사이트가 아직 일정에 넣고 있습니다. 예약 전에 어느 곳으로 대체하는지 물어보세요.'),
    ('달랏에서 조인 투어와 전용 차량 중 무엇이 좋나요?', '1–3명이면 조인 투어가 더 저렴합니다. 4명 이상이면 기사 포함 7인승 전용 차량(하루 약 120만 동)이 크게 비싸지 않으면서 시간과 방문지를 자유롭게 정할 수 있습니다.'),
]
ko_toc = [('t1', '1일 투어의 종류'), ('t2', '조인 시내 투어: 요금과 일정'), ('t3', '기사 포함 전용 차량 투어'),
          ('t4', '교외·폭포·운해 투어'), ('t5', '어린이 요금, 취소 규정'), ('t6', '예약 전 확인할 6가지'),
          ('t7', '투어 vs 직접 다니기'), ('t8', '투어·전용 차량 업체 목록')]
ko_more = [('thue-xe-o-to-da-lat', '달랏 차량 대여: 셀프 드라이브와 기사 포함'), ('thac-da-lat', '달랏 폭포: 다딴라, 프렌, 퐁가우'),
           ('san-may-da-lat', '달랏 운해 보기'), ('da-lat-co-gi-choi', '달랏 가볼 만한 곳'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정')]
ko_src = list(zip(SRC, [
    'Vietnam Booking – 달랏 1일 시내 투어 (요금, 포함 내역, 취소 규정, 베트남어)',
    'Vietnam Booking – 달랏 1일 투어 (어린이 요금, 베트남어)',
    'Vietnam Booking – 랑비앙 1일 투어 (지프 불포함, 베트남어)',
    'LocalVietnam – 달랏 기사 포함 차량 (2026년 5월, 영어)',
    'Klook – 달랏 당일 투어 (영어)',
    '반호아 신문 – 코끼리 폭포 불법 입장권 판매 중단 (2026년 7월, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 1일 투어 2026: 시내 투어, 운해 투어, 요금 | LaDo',
     '달랏 1일 투어 2026 – 시내 투어, 교외 투어, 운해 투어: 요금, 일정, 고르는 법',
     '2026년 달랏 1일 투어: 조인 시내 투어 1인 약 890,000동(차량, 가이드, 점심, 입장권 포함), 기사 포함 7인승 전용 차량 차량당 약 120만 동. 투어 종류, 예시 일정, 어린이 요금, 취소 규정, 예약 전 확인 사항.',
     '일정을 짜거나 고갯길을 직접 운전하고 싶지 않다면 <strong>달랏 1일 투어</strong>가 가장 편합니다. 호텔 픽업, 가이드 동행, 하루 5–7곳 방문. 조인 시내 투어는 차량, 점심, 입장권 포함 <strong>1인 약 890,000동</strong>, 원하는 곳으로 다니는 기사 포함 전용 차량은 <strong>7인승 차량당 약 120만 동</strong>입니다. 이 글에서 알맞은 투어를 고르고 흔한 함정을 피하는 방법을 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '조인 시내 투어, 기사 포함 전용 차량, 폭포·운해 투어: 2026 요금, 예시 일정, 어린이 요금, 취소 규정, 확인할 6가지.'))

from builder import check_links
print('broken:', check_links())
