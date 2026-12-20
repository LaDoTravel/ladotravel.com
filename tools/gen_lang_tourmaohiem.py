"""Bản tiếng Anh + tiếng Hàn của /blog/tour-mao-hiem-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 20/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (MAO_HIEM); chỉ dịch mô tả và khu vực.
Hàm table() chép từ gen_lang_tour_sanmay.py (không import để tránh chạy lại tệp đó)."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import MAO_HIEM, local, pretty

SLUG = 'tour-mao-hiem-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
MAP = 'https://www.google.com/maps/search/?api=1&query=canyoning+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'


def L(lang, slug, text, anchor=''):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


AREA = {
    'en': {'Lâm Viên – Đà Lạt': 'Lam Vien ward, Da Lat', 'Xuân Hương – Đà Lạt': 'Xuan Huong ward, Da Lat',
           'Cam Ly – Đà Lạt': 'Cam Ly ward, Da Lat'},
    'ko': {'Lâm Viên – Đà Lạt': '달랏 럼비엔 동', 'Xuân Hương – Đà Lạt': '달랏 쑤언흐엉 동',
           'Cam Ly – Đà Lạt': '달랏 깜리 동'},
}
DESC = {
    'en': {
        'Highland Sport Travel – Adventure Tours Dalat': 'Canyoning, Langbiang – Bidoup trekking, SUP/kayak on Tuyen Lam Lake, camping',
        'Highland Adventure Travel – Da Lat Canyoning Tour': 'Datanla canyoning, packages with the alpine coaster',
        'Da Lat Canyoning – Viet Action Tours': 'Canyoning, mountain biking (sold as combined packages)',
        'Dalat Adventure Tours': 'Adventure tours, trekking, cycling',
        'Canyoning Dalat Tours': 'Datanla canyoning',
    },
    'ko': {
        'Highland Sport Travel – Adventure Tours Dalat': '캐녀닝, 랑비앙·비둡 트레킹, 뚜옌럼 호수 SUP/카약, 캠핑',
        'Highland Adventure Travel – Da Lat Canyoning Tour': '다딴라 폭포 캐녀닝, 알파인 코스터 포함 상품',
        'Da Lat Canyoning – Viet Action Tours': '캐녀닝, 산악자전거 (결합 상품으로 판매)',
        'Dalat Adventure Tours': '어드벤처 투어, 트레킹, 자전거',
        'Canyoning Dalat Tours': '다딴라 폭포 캐녀닝',
    },
}
HEAD = {'en': ('Operator', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices, deposits, departure days and age limits before booking. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '예약 전에 요금, 예약금, 출발일, 나이 제한을 전화로 확인하세요. '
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
    'https://vinpearl.com/en/da-lat-canyoning',
    'https://www.vietnamtourism.com/vi/canyoning-o-da-lat-thac-datanla-gia-ca-don-vi-to-chuc',
    'https://www.highlandsporttravel.com/tour/adventure',
    'https://highlandsporttravel.com/tour/canyoning',
    'https://www.vietnambookingcenter.com/tour/tnk-2026-da-lat-canyoning-1500m-zipline-at-datanla-falls-ttv21',
    'https://www.civitatis.com/en/da-lat/canyoning',
    'https://localvietnam.com/blog/canyoning-dalat/',
    'https://wanderlog.com/place/details/423546',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''<p class="tip">🧭 Part of the guide {e('tour-da-lat-1-ngay', 'One-day Da Lat tours – city tour, countryside, cloud hunting')}. See also: {e('tour-san-may-da-lat', 'Da Lat cloud hunting tour')}, {e('xe-jeep-da-lat', 'Langbiang jeep rides')}, {e('tour-da-lat-2-ngay-1-dem', 'Da Lat 2-day 1-night tours')}. 📞 Want to call now? See <a href="#t10">tour operators with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Datanla canyoning</td><td>About 1,590,000–2,850,000 VND per person; 5–8 hours, hotel pickup about 8:00, lunch, safety gear and guides included</td></tr>
<tr><td>One-day trekking</td><td>Langbiang about 40 USD (≈1,050,000 VND); Bidoup – Nui Ba forest trail 1,150,000 VND; Tuyet Tinh Coc – Lomburr route 1,250,000 VND per person</td></tr>
<tr><td>SUP, kayak on Tuyen Lam Lake</td><td>Half-day SUP about 21 USD (≈550,000 VND); full-day SUP + trekking about 36 USD (≈950,000 VND)</td></tr>
<tr><td>Packages with camping</td><td>1 day 1 night about 75–85 USD; 2 days 1 night (trekking, SUP/kayak, camping, canyoning) from about 110 USD per person (groups of more than 6)</td></tr>
<tr><td>Best season</td><td>Dry season, November – April; in the rainy season waterfalls run high and canyoning may be cancelled or postponed</td></tr>
<tr><td>Age</td><td>Depends on the operator and package: usually from 12, some take children from 7 with an adult, some only from 16 – ask first</td></tr>
<tr><td>Find an operator near you</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 Search “canyoning Da Lat” on Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Prices come from operators' and travel sites' pages (listed under Sources), checked December 2026. USD prices are converted at about 26,000 VND per USD for easy comparison – ask for the VND price when booking. LaDo does not sell tours and takes no commission.</p>

<h2 id="t2">Da Lat adventure tour prices 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Package (source)</th><th>Adult price</th><th>Duration</th><th>Notes</th></tr></thead><tbody>
<tr><td>Canyoning – Vietchallenge (via Vinpearl)</td><td>From 1,590,000 VND; with a 1,500 m jungle zipline from 2,490,000 VND</td><td>6–7 hours</td><td>Two difficulty levels</td></tr>
<tr><td>Canyoning – Highland Adventure Travel (via Vinpearl)</td><td>From 1,590,000 VND; with the alpine coaster from 1,890,000 VND</td><td>7–8 hours</td><td></td></tr>
<tr><td>Canyoning – Highland Sport Travel (operator's site)</td><td>From 52–73 USD (≈1.35–1.9 million VND) depending on version; Vinpearl lists from 1,650,000 VND</td><td>1 day, pickup 8:00–8:15</td><td>Abseils down 18 m and 25 m drops, natural water slides, the “washing machine”; lunch in the forest; coaster ticket extra</td></tr>
<tr><td>Canyoning – Viet Action (via Vinpearl)</td><td>From 2,850,000 VND</td><td>7–8 hours</td><td>Sold only as a combo with a city tour or mountain biking</td></tr>
<tr><td>Canyoning + 1,500 m zipline (Vietnam Booking Center)</td><td>From 102 USD (≈2.65 million VND); children 3–9: 75%</td><td>8:00 – about 15:00</td><td>About 8 km of forest trail, 18 m dry cliff, 25 m waterfall; free cancellation before 17:00 the day before</td></tr>
<tr><td>Langbiang Mountain trek (Highland Sport Travel)</td><td>40 USD (≈1,050,000 VND)</td><td>1 day</td><td></td></tr>
<tr><td>Bidoup – Nui Ba forest trail (Highland Sport Travel)</td><td>1,150,000 VND</td><td>1 day</td><td>Includes transport from Da Lat and lunch</td></tr>
<tr><td>Tuyet Tinh Coc – Lomburr, 24–28 km (Highland Sport Travel)</td><td>1,250,000 VND</td><td>1 day</td><td>Arrange your own transfer; a long route for experienced hikers</td></tr>
<tr><td>Half-day SUP on Tuyen Lam Lake (Highland Sport Travel)</td><td>21 USD (≈550,000 VND)</td><td>Half day</td><td>Includes paddling gear and snacks</td></tr>
<tr><td>Canyoning + sunset SUP + camping (Highland Sport Travel)</td><td>From 85 USD</td><td>1 day 1 night</td><td>Lakeside BBQ, breakfast the next morning</td></tr>
<tr><td>Trekking – SUP/kayak – camping – canyoning (Highland Sport Travel)</td><td>From 110 USD (groups of more than 6)</td><td>2 days 1 night</td><td></td></tr>
</tbody></table></div>
<p><strong>Comparing prices fairly:</strong> international booking sites are usually more expensive than booking directly with the operator (one site lists canyoning from 86 USD, another from 102 USD). When comparing, ask: is hotel pickup included, lunch, photos, insurance, and are all the stages included (the 25 m abseil, the “washing machine”) or is it a shortened version? A Vietnamtourism guide warns that unusually cheap tours should be checked for running the full programme and holding a licence.</p>

<h2 id="t3">Datanla canyoning: what the day looks like</h2>
<p>Canyoning in Da Lat mostly takes place in the gorges and falls of the forest around {e('thac-da-lat', 'Datanla Falls')} (Prenn Pass, about 5 km from Da Lat Market). It is a guided activity with ropes and safety gear – <strong>never go on your own</strong>. Operators' itineraries are quite similar:</p>
<ol><li><strong>About 8:00</strong> hotel pickup; gear handed out (harness, helmet, life jacket, shoes if provided).</li>
<li><strong>Practice on a dry cliff:</strong> learn to let out the rope and hold your position before going down the falls.</li>
<li><strong>Main stages:</strong> abseiling down cliffs and waterfalls about 13–25 m high, sliding down natural rock chutes, jumping into pools (sources mention 3–11 m, usually with a way around if you don't want to jump); some packages add a jungle zipline.</li>
<li><strong>Lunch in the forest</strong>, then the final stage in the afternoon – the “washing machine” waterfall, the most intense stage and the one most dependent on water level.</li>
<li><strong>About 15:00–16:00</strong> back at your hotel.</li></ol>
<p class="tip">Want something gentler? Visit Datanla Falls and ride the alpine coaster (separate ticket at the tourist site) – no skills needed, suits young children and older people. Details in {e('thac-da-lat', 'Da Lat waterfalls')}.</p>

<h2 id="t4">Trekking Langbiang and Bidoup</h2>
<ul><li><strong>{e('nui-langbiang-da-lat', 'Langbiang Mountain')}</strong> (about 12 km from the centre): hike to the summit through pine forest; you can walk the main path inside the tourist area on your own, while a tour takes other trails with a guide and provides lunch. If you don't want to climb, take a {e('xe-jeep-da-lat', 'jeep')}.</li>
<li><strong>{e('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park')}</strong>: primary forest, moss, ancient trees; walk only the routes the park allows, with a guide. A 2-day 1-night package to Bidoup peak with camping starts from about 2,650,000 VND per person (depending on group size).</li>
<li><strong>Tuyet Tinh Coc – Lomburr:</strong> a 24–28 km day route for people already used to long-distance hiking.</li></ul>
<p>Some forest routes around Da Lat are off-limits or ban fires, especially in the dry season – only walk routes the operator is permitted to guide, and never camp or light fires in the pine forest on your own.</p>

<h2 id="t5">SUP, kayaking on Tuyen Lam Lake, camping</h2>
<p>{e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')} (about 7 km from the centre) is where operators run stand-up paddleboarding (SUP) and kayaking in the misty morning or at sunset, often combined with a lakeside walk and camping at a permitted site. It is the “light adventure” option – good for people who don't want to abseil. Always wear a life jacket; early in the morning the water is cold and windy.</p>

<h2 id="t6">Who can join: age, fitness, swimming</h2>
<ul><li><strong>Age:</strong> every operator has its own rule – Vietnamtourism says usually from 12; Vinpearl says some operators take children from 7 with an adult; one booking site says only from 16. Ask about the exact package you book.</li>
<li><strong>Weight:</strong> limited by the safety harness; Vietnamtourism mentions about 100–110 kg.</li>
<li><strong>Swimming:</strong> not required everywhere (life jackets are provided and many pools are shallow), but basic swimming makes you much more confident. If you can't swim, tell the guide beforehand.</li>
<li><strong>Health:</strong> you need moderate fitness and must walk a few km of steep trail. People with a strong fear of heights or water, heart conditions, or who are pregnant should not do canyoning – choose SUP or easy trekking.</li></ul>

<h2 id="t7">Best season</h2>
<p>The dry season, <strong>November – April</strong>, has clear skies and moderate water – the best time for canyoning. <strong>May – October</strong> is rainy with strong currents: light rain usually doesn't stop tours, but in heavy rain or high water tours are cancelled or postponed – ask about the refund policy for weather cancellations before paying a deposit.</p>

<h2 id="t8">Safety: how to choose an operator</h2>
<ul><li>Choose an operator with an office in Da Lat and a Google Maps page with many recent reviews; read the newest comments (sort by “Newest”).</li>
<li>Ask: how many guests per guide, do guides have first-aid certificates, is gear checked before each stage, is guest insurance included?</li>
<li>Check whether your travel insurance covers adventure activities.</li>
<li>Don't hesitate to skip a stage that scares you – guides usually have a way around.</li>
<li>Cancelling in heavy rain is a sign of a careful operator, not a nuisance.</li></ul>

<h2 id="t9">What to bring and wear</h2>
<p>Swimwear or quick-dry clothes underneath, a T-shirt, shoes with good grip that can get wet (or shoes lent by the operator), a towel, a dry change of clothes, sunscreen, insect repellent, a waterproof bag for your phone. Leave jewellery behind; glasses need a strap. Da Lat mornings and evenings are cold – bring a jacket for the ride back.</p>

<h2 id="t10">Adventure tour operators in Da Lat</h2>
<p>The operators below have Google Maps pages with many good reviews (Google data shown via Wanderlog, checked Nov–Dec 2026) – call to ask about departures, prices and age limits:</p>
''' + table('en', MAO_HIEM) + f'''
<p>To find more: open Google Maps and search “canyoning Da Lat” or “trekking Da Lat”, pick places with a real office and many recent reviews, and read the newest comments carefully.</p>
<p class="safe">🌿 <b>Forest trails and grassland:</b> in the rainy season (about May – October), forest paths and streamsides may have <b>leeches</b>; grassy areas and forest edges have biting insects (most active early morning and late afternoon). Wear long trousers, high socks pulled over the trouser legs and closed shoes, and spray repellent on socks and trousers. Stay on existing paths and camp only in permitted areas. If a leech attaches, don't yank it – slide a fingernail under the mouth end to release it, then wash and disinfect; leeches are unpleasant but rarely dangerous.</p>
<p class="safe">🔥 <b>Dry season in the pine forest (about December – April):</b> this is the peak forest-fire risk in Da Lat – dry fallen pine needles catch fire very easily. Early in the dry season, forest managers often carry out <b>controlled burning</b> and cut firebreaks, so smoke at a supervised forest edge is usually that. If you see an unattended fire, move away, go upwind and call <b>114</b>. Please don't light fires, barbecue or burn candles in the pine forest; put out cigarettes completely and take the butts with you; <b>take plastic and glass bottles and broken glass away</b> – in sunlight they can focus light like a magnifying glass and ignite dry needles; camp only at serviced sites where fire is allowed.</p>
'''

en_faq = [
    ('How much is an adventure tour in Da Lat?', 'According to operators\' pages (December 2026): a full day of Datanla canyoning costs about 1,590,000–2,850,000 VND per person, packages with a 1,500 m jungle zipline from about 2,490,000 VND; one-day trekking on Langbiang or Bidoup about 1,050,000–1,250,000 VND; half-day SUP on Tuyen Lam Lake about 21 USD (≈550,000 VND); 2-day 1-night packages with camping from about 110 USD.'),
    ('How much is canyoning in Da Lat?', 'Booking directly with an operator in Da Lat usually costs from about 1,590,000–1,650,000 VND per person (some list 52–73 USD), including hotel pickup, safety gear, guides and lunch. International booking sites list higher prices, about 86–102 USD.'),
    ('Is Datanla canyoning dangerous?', 'It is an adventure activity with real risks, but reputable operators give practice first, provide ropes and safety gear, and have guides at every stage. The “washing machine” stage depends most on water level. Choose an operator with many good reviews, listen to the guides and avoid days of heavy rain.'),
    ('What age can children do canyoning in Da Lat?', 'It depends on the operator: usually from 12; some take children from 7 with an adult; some packages only from 16. Ask about the exact package before booking. Young children are better suited to the Datanla coaster or SUP.'),
    ('Can I do canyoning if I can\'t swim?', 'Many operators still accept you because life jackets are provided and most pools are shallow, but tell the guide beforehand; basic swimming makes it more comfortable. People with a strong fear of water should choose trekking or SUP.'),
    ('What is the best season for canyoning in Da Lat?', 'The dry season, November – April. May – October is rainy with strong waterfalls, and tours may be cancelled or postponed in heavy rain.'),
    ('What should I wear for canyoning?', 'Swimwear or quick-dry clothes, a T-shirt, shoes with good grip that can get wet; bring a towel and a dry change of clothes, sunscreen and a waterproof bag for your phone.'),
    ('Where do trekking tours in Da Lat go?', 'The most popular are Langbiang Mountain (about 40 USD per day with one operator), the Bidoup – Nui Ba forest trail (1,150,000 VND including transport and lunch), the 24–28 km Tuyet Tinh Coc – Lomburr route, and a 2-day 1-night trip to Bidoup peak with camping from about 2,650,000 VND.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Adventure tour prices 2026'), ('t3', 'Datanla canyoning: the day'), ('t4', 'Trekking Langbiang, Bidoup'),
          ('t5', 'SUP, kayak, camping'), ('t6', 'Who can join'), ('t7', 'Best season'),
          ('t8', 'Safety: choosing an operator'), ('t9', 'What to bring and wear'), ('t10', 'Adventure tour operators')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('thac-da-lat', 'Da Lat waterfalls: Datanla, Prenn, Pongour'),
           ('nui-langbiang-da-lat', 'Langbiang Mountain'), ('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park'),
           ('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake'), ('tour-san-may-da-lat', 'Da Lat cloud hunting tour')]
en_src = list(zip(SRC, [
    'Vinpearl – Da Lat canyoning (prices, duration, hotlines of 4 operators)',
    'Vietnamtourism – Canyoning in Da Lat: Datanla, prices, operators and safety (updated 17/11/2026; Vietnamese)',
    'Highland Sport Travel – adventure tours and prices',
    'Highland Sport Travel – canyoning tour',
    'Vietnam Booking Center – Da Lat Canyoning & 1500M Zipline at Datanla Falls',
    'Civitatis – Canyoning in Da Lat',
    'Local Vietnam – Canyoning in Dalat',
    'Wanderlog – place pages (Google data) of the listed operators']))

make('en', SLUG, DATE,
     'Da Lat adventure tours 2026: canyoning, trekking, kayak prices | LaDo',
     'Da Lat adventure tours 2026 – Datanla canyoning prices, Langbiang – Bidoup trekking, SUP and kayak on Tuyen Lam Lake, age limits, season and safety',
     'Da Lat adventure tours 2026: Datanla canyoning about 1,590,000–2,850,000 VND per person, one-day trekking about 1,050,000–1,250,000 VND, half-day SUP from about 550,000 VND; what a canyoning day looks like, age limits, best season, choosing a safe operator.',
     '<strong>Da Lat adventure tours</strong> fall into three main groups: <strong>canyoning</strong> (abseiling down cliffs, sliding and jumping along the Datanla waterfalls), <strong>trekking</strong> (forest hikes on Langbiang and in Bidoup) and <strong>SUP and kayaking</strong> on Tuyen Lam Lake, some with camping. According to operators\' pages (checked December 2026), a full day of canyoning costs about <strong>1,590,000–2,850,000 VND per person</strong>, one-day trekking about <strong>1,050,000–1,250,000 VND</strong>, and half-day SUP from about <strong>550,000 VND</strong>. This guide compares prices, explains how a canyoning day works, who can join, which season to go and how to choose a safe operator.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Canyoning about 1.59–2.85 million VND, trekking Langbiang – Bidoup, SUP on Tuyen Lam Lake; age limits, season, safety, operators.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''<p class="tip">🧭 {k('tour-da-lat-1-ngay', '달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어')} 가이드의 일부입니다. 함께 보기: {k('tour-san-may-da-lat', '달랏 운해 투어')}, {k('xe-jeep-da-lat', '랑비앙 지프')}, {k('tour-da-lat-2-ngay-1-dem', '달랏 1박 2일 투어')}. 📞 바로 연락하고 싶다면 <a href="#t10">투어 업체 연락처</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용</th></tr></thead><tbody>
<tr><td>다딴라(Datanla) 캐녀닝</td><td>1인 약 1,590,000–2,850,000동; 5–8시간, 약 8:00 호텔 픽업, 점심·안전 장비·가이드 포함</td></tr>
<tr><td>1일 트레킹</td><td>랑비앙 약 40달러(≈1,050,000동); 비둡–누이바 숲길 1,150,000동; 뚜옛띤꼭(Tuyết Tinh Cốc)–롬부르(Lomburr) 코스 1인 1,250,000동</td></tr>
<tr><td>뚜옌럼 호수 SUP, 카약</td><td>반나절 SUP 약 21달러(≈550,000동); SUP + 트레킹 하루 약 36달러(≈950,000동)</td></tr>
<tr><td>캠핑 포함 상품</td><td>1일 1박 약 75–85달러; 1박 2일(트레킹, SUP/카약, 캠핑, 캐녀닝) 1인 약 110달러부터(6명 초과 단체)</td></tr>
<tr><td>좋은 계절</td><td>건기 11월–4월; 우기에는 폭포 수량이 많아 캐녀닝이 취소되거나 연기될 수 있음</td></tr>
<tr><td>나이</td><td>업체·상품마다 다름: 보통 12세부터, 7세부터 보호자 동반 시 받는 곳, 16세부터만 받는 곳도 있음 – 미리 문의</td></tr>
<tr><td>가까운 업체 찾기</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도에서 “canyoning Đà Lạt” 검색</a></td></tr>
</tbody></table></div>
<p class="note">요금은 업체와 여행 사이트 페이지(참고 자료에 표기)에서 2026년 12월에 확인했습니다. 달러 요금은 비교하기 쉽도록 1달러 ≈ 26,000동으로 환산했으니 예약할 때 동화 요금을 다시 물어보세요. LaDo는 투어를 판매하지 않으며 수수료를 받지 않습니다.</p>

<h2 id="t2">2026 달랏 어드벤처 투어 요금</h2>
<div class="tblwrap"><table><thead><tr><th>상품 (출처)</th><th>성인 요금</th><th>소요 시간</th><th>비고</th></tr></thead><tbody>
<tr><td>캐녀닝 – Vietchallenge (Vinpearl 기준)</td><td>1,590,000동부터; 1,500m 정글 집라인 포함 2,490,000동부터</td><td>6–7시간</td><td>난이도 두 단계</td></tr>
<tr><td>캐녀닝 – Highland Adventure Travel (Vinpearl 기준)</td><td>1,590,000동부터; 알파인 코스터 포함 1,890,000동부터</td><td>7–8시간</td><td></td></tr>
<tr><td>캐녀닝 – Highland Sport Travel (업체 사이트)</td><td>버전에 따라 52–73달러(≈135만–190만 동)부터; Vinpearl은 1,650,000동부터로 표기</td><td>1일, 8:00–8:15 픽업</td><td>18m·25m 절벽 하강, 자연 워터 슬라이드, “세탁기”; 숲속 점심; 코스터 요금 별도</td></tr>
<tr><td>캐녀닝 – Viet Action (Vinpearl 기준)</td><td>2,850,000동부터</td><td>7–8시간</td><td>시내 투어나 산악자전거와 결합 상품으로만 판매</td></tr>
<tr><td>캐녀닝 + 1,500m 집라인 (Vietnam Booking Center)</td><td>102달러(≈265만 동)부터; 3–9세 어린이 75%</td><td>8:00 – 약 15:00</td><td>숲길 약 8km, 18m 마른 절벽, 25m 폭포; 전날 17:00 전 무료 취소</td></tr>
<tr><td>랑비앙산 트레킹 (Highland Sport Travel)</td><td>40달러(≈1,050,000동)</td><td>1일</td><td></td></tr>
<tr><td>비둡–누이바 숲길 (Highland Sport Travel)</td><td>1,150,000동</td><td>1일</td><td>달랏 출발 차량과 점심 포함</td></tr>
<tr><td>뚜옛띤꼭–롬부르, 24–28km (Highland Sport Travel)</td><td>1,250,000동</td><td>1일</td><td>이동 차량은 직접 준비; 장거리 코스로 걷기에 익숙한 사람용</td></tr>
<tr><td>뚜옌럼 호수 반나절 SUP (Highland Sport Travel)</td><td>21달러(≈550,000동)</td><td>반나절</td><td>패들 장비와 간식 포함</td></tr>
<tr><td>캐녀닝 + 일몰 SUP + 캠핑 (Highland Sport Travel)</td><td>85달러부터</td><td>1일 1박</td><td>호숫가 바비큐, 다음 날 아침 식사</td></tr>
<tr><td>트레킹 – SUP/카약 – 캠핑 – 캐녀닝 (Highland Sport Travel)</td><td>110달러부터 (6명 초과 단체)</td><td>1박 2일</td><td></td></tr>
</tbody></table></div>
<p><strong>요금은 이렇게 비교하세요:</strong> 해외 예약 사이트는 보통 업체에 직접 예약하는 것보다 비쌉니다(한 사이트는 캐녀닝 86달러부터, 다른 사이트는 102달러부터). 비교할 때 호텔 픽업, 점심, 사진, 보험 포함 여부와 모든 구간(25m 하강, “세탁기”)이 들어 있는지, 단축 버전인지 물어보세요. Vietnamtourism 안내 페이지는 지나치게 싼 투어는 프로그램을 다 진행하는지, 허가가 있는지 확인하라고 조언합니다.</p>

<h2 id="t3">다딴라 폭포 캐녀닝: 하루 일정</h2>
<p>달랏 캐녀닝은 주로 {k('thac-da-lat', '다딴라 폭포')} 주변 숲의 계곡과 폭포에서 진행됩니다(프렌 고개, 달랏 시장에서 약 5km). 가이드와 로프, 안전 장비가 필요한 활동이므로 <strong>절대 혼자 가지 마세요</strong>. 업체별 일정은 대체로 비슷합니다.</p>
<ol><li><strong>약 8:00</strong> 호텔 픽업; 장비 지급(하네스, 헬멧, 구명조끼, 제공 시 신발).</li>
<li><strong>마른 절벽에서 연습:</strong> 폭포를 내려가기 전에 로프 푸는 법과 자세 잡는 법을 배웁니다.</li>
<li><strong>주요 구간:</strong> 높이 약 13–25m의 절벽과 폭포 하강, 자연 바위 슬라이드, 웅덩이로 점프(자료에 따라 3–11m, 점프하기 싫으면 보통 돌아가는 길이 있음); 정글 집라인을 더한 상품도 있습니다.</li>
<li><strong>숲속에서 점심</strong> 후 오후에 마지막 구간 – “세탁기(washing machine)” 폭포, 가장 강렬하고 수위의 영향을 가장 많이 받는 구간입니다.</li>
<li><strong>약 15:00–16:00</strong> 호텔 도착.</li></ol>
<p class="tip">좀 더 가볍게 즐기고 싶다면: 다딴라 폭포를 구경하고 알파인 코스터를 타세요(관광지에서 별도 티켓). 기술이 필요 없어 어린아이와 어르신에게 맞습니다. 자세한 내용은 {k('thac-da-lat', '달랏 폭포')} 글을 보세요.</p>

<h2 id="t4">랑비앙, 비둡 트레킹</h2>
<ul><li><strong>{k('nui-langbiang-da-lat', '랑비앙산')}</strong>(중심가에서 약 12km): 소나무 숲을 지나 정상까지 걷습니다. 관광지 안의 주 도로는 혼자서도 걸을 수 있고, 투어는 가이드와 다른 오솔길로 가며 점심을 제공합니다. 오르기 싫다면 {k('xe-jeep-da-lat', '지프')}를 타세요.</li>
<li><strong>{k('vuon-quoc-gia-bidoup-nui-ba', '비둡–누이바 국립공원')}</strong>: 원시림, 이끼, 고목; 공원이 허용한 코스만 가이드와 함께 걷습니다. 비둡 정상 1박 2일 캠핑 상품은 1인 약 2,650,000동부터(인원에 따라 다름).</li>
<li><strong>뚜옛띤꼭–롬부르:</strong> 장거리 걷기에 익숙한 사람을 위한 24–28km 당일 코스.</li></ul>
<p>달랏 숲에는 출입이나 불 피우기가 금지된 코스가 있으며 특히 건기에 그렇습니다. 업체가 안내 허가를 받은 코스만 걷고, 소나무 숲에서 임의로 캠핑하거나 불을 피우지 마세요.</p>

<h2 id="t5">뚜옌럼 호수 SUP, 카약, 캠핑</h2>
<p>{k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')}(중심가에서 약 7km)에서는 안개 낀 아침이나 해 질 녘에 SUP(스탠드업 패들보드)와 카약을 운영하며, 호숫가 걷기와 허가된 장소에서의 캠핑을 함께 하는 경우가 많습니다. 로프 하강을 원하지 않는 사람에게 맞는 “가벼운 모험”입니다. 항상 구명조끼를 입으세요. 이른 아침에는 물이 차고 바람이 붑니다.</p>

<h2 id="t6">누가 참여할 수 있나: 나이, 체력, 수영</h2>
<ul><li><strong>나이:</strong> 업체마다 규정이 다릅니다 – Vietnamtourism은 보통 12세부터, Vinpearl은 7세부터 보호자 동반 시 받는 업체가 있다고 하며, 한 예약 사이트는 16세부터만 받습니다. 예약하는 상품의 규정을 정확히 물어보세요.</li>
<li><strong>체중:</strong> 안전 하네스에 따라 제한되며, Vietnamtourism은 약 100–110kg으로 안내합니다.</li>
<li><strong>수영:</strong> 모든 곳에서 필수는 아니지만(구명조끼 제공, 얕은 웅덩이가 많음) 기본 수영을 할 줄 알면 훨씬 자신감이 생깁니다. 수영을 못하면 미리 가이드에게 말하세요.</li>
<li><strong>건강:</strong> 보통 수준의 체력과 몇 km의 경사로를 걸을 수 있어야 합니다. 고소공포증이나 물 공포가 심한 사람, 심혈관 질환자, 임신부는 캐녀닝을 하지 말고 SUP나 가벼운 트레킹을 고르세요.</li></ul>

<h2 id="t7">언제 가면 좋을까</h2>
<p>건기인 <strong>11월–4월</strong>은 하늘이 맑고 폭포 수량이 적당해 캐녀닝에 가장 좋습니다. <strong>5월–10월</strong>은 비가 많고 물살이 셉니다. 가벼운 비에는 보통 진행하지만 폭우나 물이 불어나면 취소되거나 연기되니, 예약금을 내기 전에 날씨로 인한 취소 시 환불 규정을 물어보세요.</p>

<h2 id="t8">안전: 업체 고르는 법</h2>
<ul><li>달랏에 사무실이 있고 구글 지도에 최근 리뷰가 많은 업체를 고르고, 최신 리뷰를 읽으세요(“최신순” 정렬).</li>
<li>가이드 1명당 손님 수, 가이드의 응급처치 자격증, 구간마다 장비 점검 여부, 손님 보험 포함 여부를 물어보세요.</li>
<li>본인의 여행자 보험이 모험 활동을 보장하는지 확인하세요.</li>
<li>무서운 구간은 망설이지 말고 건너뛰세요 – 가이드는 보통 돌아가는 길을 알고 있습니다.</li>
<li>폭우 때 취소하는 것은 귀찮은 일이 아니라 신중한 업체라는 신호입니다.</li></ul>

<h2 id="t9">준비물과 옷차림</h2>
<p>안에 수영복이나 빨리 마르는 옷, 티셔츠, 젖어도 되는 미끄럽지 않은 신발(또는 업체가 빌려주는 신발), 수건, 갈아입을 마른 옷, 자외선 차단제, 벌레 기피제, 휴대폰 방수팩을 챙기세요. 장신구는 두고 오고, 안경은 끈을 다세요. 달랏은 아침저녁이 추우니 돌아올 때 입을 겉옷을 가져가세요.</p>

<h2 id="t10">달랏 어드벤처 투어 업체</h2>
<p>아래 업체는 구글 지도 페이지에 좋은 리뷰가 많습니다(Wanderlog를 통해 표시되는 구글 데이터, 2026년 11–12월 확인). 출발 일정, 요금, 나이 제한을 전화로 물어보세요.</p>
''' + table('ko', MAO_HIEM) + f'''
<p>더 찾으려면 구글 지도에서 “canyoning Đà Lạt” 또는 “trekking Đà Lạt”을 검색해 실제 사무실이 있고 최근 리뷰가 많은 곳을 고르고, 최신 리뷰를 꼼꼼히 읽으세요.</p>
<p class="safe">🌿 <b>숲길과 풀밭:</b> 우기(약 5–10월)에는 숲길과 계곡 주변에 <b>거머리</b>가 있을 수 있고, 풀밭과 숲 가장자리에는 무는 곤충이 있습니다(이른 아침과 늦은 오후에 활발). 긴 바지, 바지 위로 끌어올린 긴 양말, 막힌 신발을 착용하고 양말과 바지에 기피제를 뿌리세요. 기존 길로만 다니고 허가된 곳에서만 캠핑하세요. 거머리가 붙으면 세게 잡아떼지 말고 입 쪽에 손톱을 밀어 넣어 떼어낸 뒤 씻고 소독하세요. 불쾌하지만 위험한 경우는 드뭅니다.</p>
<p class="safe">🔥 <b>소나무 숲의 건기(약 12–4월):</b> 달랏 산불 위험이 가장 높은 시기로, 마른 솔잎은 아주 쉽게 불이 붙습니다. 건기 초에는 산림 관리 기관이 <b>통제된 소각</b>과 방화선 작업을 하므로, 관리인이 있는 숲 가장자리의 연기는 대개 그 작업입니다. 지키는 사람 없이 타는 불을 보면 멀리 떨어져 바람을 거슬러 이동하고 <b>114</b>에 신고하세요. 소나무 숲에서 불을 피우거나 바비큐, 촛불을 켜지 말고, 담배는 완전히 끄고 꽁초는 가져가세요. <b>플라스틱병, 유리병, 깨진 유리는 꼭 가져가세요</b> – 햇빛 아래에서 돋보기처럼 빛을 모아 마른 솔잎에 불을 붙일 수 있습니다. 캠핑은 불 사용이 허용된 유료 캠핑장에서만 하세요.</p>
'''

ko_faq = [
    ('달랏 어드벤처 투어는 얼마인가요?', '업체 페이지(2026년 12월) 기준: 다딴라 캐녀닝 하루 1인 약 1,590,000–2,850,000동, 1,500m 정글 집라인 포함 상품 약 2,490,000동부터; 랑비앙·비둡 1일 트레킹 약 1,050,000–1,250,000동; 뚜옌럼 호수 반나절 SUP 약 21달러(≈550,000동); 캠핑 포함 1박 2일 약 110달러부터입니다.'),
    ('달랏 캐녀닝은 얼마인가요?', '달랏 현지 업체에 직접 예약하면 보통 1인 약 1,590,000–1,650,000동부터(52–73달러로 표기하는 곳도 있음)이며, 호텔 픽업, 안전 장비, 가이드, 점심이 포함됩니다. 해외 예약 사이트는 약 86–102달러로 더 비쌉니다.'),
    ('다딴라 폭포 캐녀닝은 위험한가요?', '위험이 있는 모험 활동이지만, 믿을 만한 업체는 사전 연습, 로프와 안전 장비, 구간마다 가이드를 제공합니다. “세탁기” 구간이 수위의 영향을 가장 많이 받습니다. 리뷰가 좋은 업체를 고르고 가이드 말을 잘 듣고 폭우가 오는 날은 피하세요.'),
    ('아이는 몇 살부터 달랏 캐녀닝을 할 수 있나요?', '업체마다 다릅니다: 보통 12세부터, 7세부터 보호자 동반 시 받는 곳도 있고 16세부터만 받는 상품도 있습니다. 예약 전에 해당 상품을 확인하세요. 어린아이에게는 다딴라 코스터나 SUP가 더 맞습니다.'),
    ('수영을 못해도 캐녀닝을 할 수 있나요?', '구명조끼가 제공되고 웅덩이 대부분이 얕아 받아 주는 업체가 많지만, 미리 가이드에게 알리세요. 기본 수영을 할 줄 알면 더 편합니다. 물 공포가 심하면 트레킹이나 SUP를 고르세요.'),
    ('달랏 캐녀닝은 언제 가면 좋나요?', '건기인 11월–4월입니다. 5월–10월은 비가 많고 폭포 물살이 세서 폭우 때 투어가 취소되거나 연기될 수 있습니다.'),
    ('캐녀닝할 때 무엇을 입어야 하나요?', '수영복이나 빨리 마르는 옷, 티셔츠, 젖어도 되는 미끄럽지 않은 신발을 입고, 수건과 갈아입을 마른 옷, 자외선 차단제, 휴대폰 방수팩을 챙기세요.'),
    ('달랏 트레킹 투어는 어디로 가나요?', '가장 인기 있는 곳은 랑비앙산(한 업체 기준 하루 약 40달러), 비둡–누이바 숲길(차량·점심 포함 1,150,000동), 24–28km 뚜옛띤꼭–롬부르 코스, 그리고 비둡 정상 1박 2일 캠핑(약 2,650,000동부터)입니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '2026 어드벤처 투어 요금'), ('t3', '다딴라 캐녀닝 하루 일정'), ('t4', '랑비앙, 비둡 트레킹'),
          ('t5', 'SUP, 카약, 캠핑'), ('t6', '참여 조건'), ('t7', '좋은 계절'),
          ('t8', '안전: 업체 고르기'), ('t9', '준비물과 옷차림'), ('t10', '어드벤처 투어 업체')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('thac-da-lat', '달랏 폭포: 다딴라, 프렌, 퐁구르'),
           ('vuon-quoc-gia-bidoup-nui-ba', '비둡–누이바 국립공원'), ('ho-tuyen-lam-da-lat', '뚜옌럼 호수'),
           ('tour-san-may-da-lat', '달랏 운해 투어'), ('xe-jeep-da-lat', '달랏 지프 투어')]
ko_src = list(zip(SRC, [
    'Vinpearl – Da Lat canyoning (요금, 소요 시간, 4개 업체 연락처; 영어)',
    'Vietnamtourism – 달랏 캐녀닝: 다딴라, 요금, 업체, 안전 (2026/11/17 업데이트; 베트남어)',
    'Highland Sport Travel – 어드벤처 투어 목록과 요금 (영어)',
    'Highland Sport Travel – 캐녀닝 투어 (영어)',
    'Vietnam Booking Center – Da Lat Canyoning & 1500M Zipline at Datanla Falls (영어)',
    'Civitatis – Canyoning in Da Lat (영어)',
    'Local Vietnam – Canyoning in Dalat (영어)',
    'Wanderlog – 목록 업체의 장소 페이지 (구글 데이터)']))

make('ko', SLUG, DATE,
     '달랏 어드벤처 투어 2026: 캐녀닝, 트레킹, 카약 요금 | LaDo',
     '달랏 어드벤처 투어 2026 – 다딴라 캐녀닝 요금, 랑비앙·비둡 트레킹, 뚜옌럼 호수 SUP·카약, 나이 제한, 계절과 안전',
     '2026년 달랏 어드벤처 투어: 다딴라 캐녀닝 1인 약 1,590,000–2,850,000동, 1일 트레킹 약 1,050,000–1,250,000동, 반나절 SUP 약 550,000동부터; 캐녀닝 하루 일정, 나이 제한, 좋은 계절, 안전한 업체 고르는 법.',
     '<strong>달랏 어드벤처 투어</strong>는 크게 세 가지입니다: <strong>캐녀닝</strong>(다딴라 폭포를 따라 절벽을 로프로 내려가고, 미끄러지고, 뛰어내리기), <strong>트레킹</strong>(랑비앙과 비둡 숲길 걷기), 그리고 뚜옌럼 호수의 <strong>SUP와 카약</strong>이며 캠핑을 포함한 상품도 있습니다. 업체 페이지(2026년 12월 확인)에 따르면 캐녀닝 하루는 <strong>1인 약 1,590,000–2,850,000동</strong>, 1일 트레킹은 <strong>약 1,050,000–1,250,000동</strong>, 반나절 SUP는 <strong>약 550,000동부터</strong>입니다. 이 글에서는 요금을 비교하고, 캐녀닝 하루가 어떻게 진행되는지, 누가 참여할 수 있는지, 언제 가면 좋은지, 안전한 업체를 어떻게 고르는지 설명합니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '캐녀닝 약 159만–285만 동, 랑비앙·비둡 트레킹, 뚜옌럼 호수 SUP; 나이 제한, 계절, 안전, 업체 연락처.'))

from builder import check_links
print('broken:', check_links())
