"""Bản tiếng Anh + tiếng Hàn của /blog/xe-jeep-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 13/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (O_TO, lọc như bài tiếng Việt); chỉ dịch mô tả và khu vực.
Không thêm số liệu mới."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import O_TO, local, pretty

SLUG = 'xe-jeep-da-lat'
DATE = '2026-12-19'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
WEATHER = '../../../thoi-tiet-da-lat/index.html'


def L(lang, slug, text):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def MORE(lang, items):
    """Đọc thêm: chỉ giữ bài đã có bản cùng ngôn ngữ (build_lang link ../slug/)."""
    return [(a, b) for a, b in items if os.path.exists(os.path.join(ROOT, lang, 'blog', a, 'index.html'))]


ROWS = [r for r in O_TO if 'tài xế' in r[1] or 'Tour' in r[1]]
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
    },
    'ko': {
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '셀프 드라이브 차량, 기사 포함 차량',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '기사 포함 4·7·16인승; 공항 픽업, 투어, 타 지역 이동',
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '1일 투어, 운해 투어, 공항 픽업, 웨딩카',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices and deposits, and see the vehicle before you hire. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '전화로 요금과 보증금을 묻고, 빌리기 전에 차량을 확인하세요. '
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


SRC_URLS = ['https://www.vietnamtourism.com/vi/nui-lang-biang-gan-da-lat-truyen-thuyet-di-bo-hay-di-jeep',
            'https://agotourist.com/langbiang-da-lat/',
            'https://namthientravel.com.vn/review-khu-du-lich-langbiang-da-lat/',
            'https://newlifetravel.vn/lang-cu-lan-da-lat/',
            'https://www.bestprice.vn/blog/diem-den-8/lang-cu-lan-916.html',
            'https://www.getyourguide.com/dalat-l976/jeep-4wd-tours-tc39/',
            'https://triphunter.vn/places/nui-lang-biang/items/xe-jeep-18638']

# ---------------- ENGLISH ----------------
e = lambda s, t: L('en', s, t)
en_body = '''
<p class="tip">🧭 Part of the guide ''' + e('thue-xe-da-lat', 'Vehicle hire in Da Lat – every option compared') + '. See also: ' + e('thue-xe-o-to-da-lat', 'car hire with driver') + ', ' + e('thue-xe-may-da-lat', 'motorbike rental in Da Lat') + ', ' + e('thue-xe-dien-da-lat', 'electric car hire in Da Lat') + '''.</p>
<h2 id="t1">Where do Da Lat jeeps run?</h2>
<p>The well-known jeep routes are all <strong>north of Da Lat</strong>, around the Langbiang massif (Lang Biang – Da Lat ward), so you can combine them in one outing:</p>
<ul><li><strong>''' + e('nui-langbiang-da-lat', 'Langbiang Mountain') + '''</strong> – jeeps climb a steep paved road from the tourist area to <strong>Radar Peak</strong> (about 1,900 m), about 12 km from the centre. This is the most popular jeep route.</li>
<li><strong>''' + e('lang-cu-lan-da-lat', 'Cu Lan Village') + '''</strong> – jeeps drive dirt tracks through the forest, up slopes and across streams; about 20–25 km from the centre via road DT722.</li>
<li><strong>''' + e('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen') + '''</strong> – local jeeps carry visitors up the last steep dirt stretch of about 3 km to the cherry blossom (mai anh dao) forest, busiest in the blossom season around Tet.</li>
<li><strong>Off-road jeep tours</strong> – some tour operators run full-day jeep trips through pine forests, villages, tea hills and waterfalls (see the <a href="#t6">tours section</a>).</li></ul>
<p>We found no reliable source describing jeep hire for <em>self-driving</em> in Da Lat. If you want to drive a high-clearance vehicle yourself, look at SUVs such as the Fortuner in our ''' + e('thue-xe-tu-lai-da-lat', 'self-drive car hire guide') + '''.</p>

<h2 id="t2">Da Lat jeep prices 2026 by route</h2>
<div class="tblwrap"><table><thead><tr><th>Route</th><th>Reference price</th><th>Notes</th><th>Source</th></tr></thead><tbody>
<tr><td>Langbiang: tourist area – Radar Peak</td><td>About 120,000 VND/person return (shared), or about 720,000 VND for a private jeep of up to 6 people</td><td>About 15 minutes each way; gate ticket of about 50,000 VND/adult not included</td><td>Vietnamtourism (11/2026), Agotourist (11/2026)</td></tr>
<tr><td>Cu Lan Village: jeep through forest and streams</td><td>About 150,000 VND/person</td><td>Groups may get a discount; gate ticket not included (about 100,000–150,000 VND/person depending on source)</td><td>Newlifetravel (11/2026), LaDo's Cu Lan Village guide</td></tr>
<tr><td>Mong Dao Nguyen: foot of the hill – cherry blossom forest</td><td>About 100,000 VND/person return</td><td>About 5–7 people per jeep; mainly in blossom season</td><td>VnExpress, Lam Dong Newspaper (1/2026)</td></tr>
<tr><td>Full-day off-road jeep tour (Dalat Loop)</td><td>From about 54 USD/person (listed on an international booking site)</td><td>About 8 hours; price depends on group size – check what is included</td><td>GetYourGuide (12/2026)</td></tr>
</tbody></table></div>
<p class="note">Prices are for reference only, compiled from the sources in the table. Each site quotes differently (one says the Langbiang jeep is only about 60,000 VND/person, another 100,000–150,000 VND/person), so check the price board at the counter and ask whether the price includes the return trip. Prices can be higher on holidays, at Tet and in blossom season.</p>

<h2 id="t3">Jeep to Radar Peak on Langbiang</h2>
<p>From the gate of the Langbiang tourist area, jeeps climb a steep paved road to <strong>Radar Peak</strong> – a viewpoint at about 1,900 m looking down over the valley and Dankia – Suoi Vang Lake. Note that Radar is <strong>not the highest peak</strong> of Langbiang (about 2,167 m); to reach the top of Ba Peak you need to trek, usually with a guide.</p>
<ul><li><strong>Price:</strong> about 120,000 VND/person return in a shared jeep; a private 6-seat jeep is about 720,000 VND (Vietnamtourism, 11/2026). Shared jeeps usually leave once 5–6 passengers are on board.</li>
<li><strong>Children:</strong> some sites say children under 6 travelling with an adult ride the jeep free (Nam Thien Travel, 9/2026) – check again at the counter.</li>
<li><strong>Time:</strong> about 15 minutes each way. The tourist area opens about 7:00–17:00, so jeeps don't go up in time for sunrise.</li>
<li><strong>Walking instead:</strong> walking up the paved road to Radar takes about 1.5–2 hours – good for fit, active people. Details in our ''' + e('nui-langbiang-da-lat', 'Langbiang Mountain guide') + '''.</li></ul>

<h2 id="t4">Cu Lan Village jeep</h2>
<p>This is the most "proper jeep" route: the jeep runs on dirt tracks through pine and old-growth forest, climbs slopes and crosses streams. The reference price is about <strong>150,000 VND/person</strong>, with possible discounts for groups; one source gives a private price of about 300,000 VND per 4-person jeep (BestPrice, no update date). If you don't like the bumps, you can walk instead.</p>
<ul><li>In the dry season (about November–April) the tracks are dry and jeep rides and stream crossings are more pleasant.</li>
<li>Don't cross streams when the water rises after rain; sit firmly and hold the handrail the whole ride.</li>
<li>Combine: morning at ''' + e('thung-lung-vang-ho-suoi-vang', 'Golden Valley – Suoi Vang Lake') + ', midday jeep at Cu Lan, afternoon at Langbiang. See our ' + e('lang-cu-lan-da-lat', 'Cu Lan Village guide') + '''.</li></ul>

<h2 id="t5">Mong Dao Nguyen jeep in cherry blossom season</h2>
<p>The last stretch of about 3 km up to the cherry blossom forest is a steep dirt road with lots of gravel and rocks. Local people run shuttle jeeps from the foot of the hill, about 5–7 people per jeep, for about <strong>100,000 VND/person return</strong> (VnExpress, Lam Dong Newspaper, 1/2026). Both newspapers advise taking the jeep for safety rather than riding a scooter up the gravel slope yourself.</p>
<p>In 2026 the blossoms were at their best from early January to about early February; outside blossom season few jeeps wait for passengers. See ''' + e('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen') + ' and ' + e('mai-anh-dao-da-lat', 'cherry blossoms in Da Lat') + '''.</p>

<h2 id="t6">Full-day off-road jeep tours</h2>
<p>Besides jeeps at the sights, there are full-day jeep tours around the outskirts (foreign visitors often call this the "Dalat Loop"). For example, on the booking site GetYourGuide (checked 12/2026): an off-road tour of about <strong>8 hours</strong>, from about <strong>54 USD/person</strong>, by jeep through pine forests, ethnic villages, viewpoints, a coffee farm, a lake, tea hills and Elephant Falls. There are also tours from Da Lat down to Mui Ne by private car with a sand-dune jeep ride – that jeep part runs in Mui Ne, not Da Lat (see ''' + e('mui-ne-co-gi-choi', 'things to do in Mui Ne') + ''').</p>
<ul><li>Ask clearly: is the price per person or per jeep, and does it include entrance tickets, lunch, water, hotel pick-up and insurance?</li>
<li>Open-top jeeps: bring a jacket, a scarf against dust and sunglasses; in the rainy season it often rains in the afternoon – pick a morning tour.</li>
<li>For a more relaxed day of sights, see ''' + e('tour-da-lat-1-ngay', 'Da Lat day tours') + ''' or hire a car with driver.</li></ul>
<p>Jeeps are not usually used for ''' + e('san-may-da-lat', 'cloud hunting') + ''' at dawn: the areas with jeeps open from about 7:00. For cloud hunting, go by car with driver or by motorbike before sunrise.</p>

<h2 id="t7">Should you take a jeep? Children and older travellers</h2>
<ul><li><strong>Take the jeep if:</strong> you are a family with small children or older people going up to Radar on Langbiang (paved road, smoother); you are short on time; you want to cross streams at Cu Lan.</li>
<li><strong>Think twice:</strong> the dirt routes at Cu Lan and Mong Dao Nguyen are quite bumpy – people with back pain and pregnant women should walk slowly or skip the jeep part. Small children sit on an adult's lap, held firmly.</li>
<li><strong>Safety:</strong> sit firmly, hold the handrail, don't stand or lean out while moving; hold on to phones and cameras on bumpy stretches; ask the driver to stop fully before taking photos.</li>
<li><strong>Weather:</strong> Radar is windier and colder than town – bring a warm layer. See the <a href="''' + WEATHER + '''">Da Lat 14-day weather forecast</a>''' + VI_NOTE['en'] + '''.</li></ul>

<h2 id="t8">Getting to the jeep spots and who to contact</h2>
<p>Jeeps at Langbiang, Cu Lan and Mong Dao Nguyen are sold <strong>at the counter or at the foot of the hill</strong>, no booking needed – arrive, buy a ticket, share a jeep or take one privately. What you need to sort out is getting from the centre to the north:</p>
<ul><li><strong>Motorbike:</strong> road DT722 is quiet and steep – fill up the tank and go in daylight. See ''' + e('thue-xe-may-da-lat', 'motorbike rental in Da Lat') + '''.</li>
<li><strong>Car with driver</strong> to combine Langbiang – Cu Lan – Golden Valley in one day: a 7-seat car for a full-day city tour is about 1.2 million VND (see ''' + e('thue-xe-o-to-da-lat', 'car hire in Da Lat') + '''). Some operators with many good Google Maps reviews:</li></ul>
''' + table('en', ROWS) + '''
<p>LaDo does not yet have a list of <em>jeep tour</em> operators checked on Google Maps. To find one yourself: open Google Maps, search "Dalat jeep tour", pick a business that is still open with many recent reviews, read the 1–2 star reviews carefully, then call to ask for the all-in price before booking.</p>
'''

en_faq = [
    ('How much is the Langbiang jeep?', 'Reference for 2026: about 120,000 VND/person return in a shared jeep, or about 720,000 VND for a private jeep of up to 6 people (Vietnamtourism, 11/2026). The gate ticket of about 50,000 VND/adult is extra. Check the price board at the counter, as each source quotes differently.'),
    ('How long does the jeep up Langbiang take?', 'About 15 minutes each way from the tourist area to Radar Peak (about 1,900 m). Walking up the paved road takes about 1.5–2 hours.'),
    ('How much is the Cu Lan Village jeep?', 'About 150,000 VND/person (2026 reference), with possible discounts for groups; the gate ticket is separate.'),
    ('Where can I hire a jeep in Da Lat?', 'In Da Lat, jeep rides are mostly bought at the sights: the Langbiang tourist area counter, Cu Lan Village, and the foot of Mong Dao Nguyen hill in blossom season. For a full day by jeep, book an off-road jeep tour; search Google Maps for "Dalat jeep tour".'),
    ('Do children pay for the Langbiang jeep?', 'Some sites say children under 6 travelling with an adult ride free. Ask again at the counter, as the rules can change.'),
    ('Should I take the jeep or walk up Langbiang?', 'Families with small children, older people or those short on time should take the jeep. Fit, active people can walk the paved road in about 1.5–2 hours or trek Ba Peak with a guide.'),
    ('How much is a full-day jeep tour in Da Lat?', 'For example on GetYourGuide (12/2026), an off-road jeep tour of about 8 hours costs from about 54 USD/person. Ask whether entrance tickets, lunch and pick-up are included.'),
]
en_toc = [('t1', 'Where do Da Lat jeeps run?'), ('t2', 'Jeep prices 2026 by route'), ('t3', 'Jeep to Radar Peak on Langbiang'),
          ('t4', 'Cu Lan Village jeep'), ('t5', 'Mong Dao Nguyen jeep in blossom season'), ('t6', 'Full-day off-road jeep tours'),
          ('t7', 'Should you take a jeep? Children, older travellers'), ('t8', 'Getting there and who to contact')]
en_more = [('thue-xe-da-lat', 'Vehicle hire in Da Lat: every option, prices, where to hire'), ('nui-langbiang-da-lat', 'Langbiang Mountain: tickets, jeep, trekking'),
           ('lang-cu-lan-da-lat', 'Cu Lan Village: tickets, jeep, stilt houses'), ('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen: cherry blossom season, jeep'),
           ('thue-xe-o-to-da-lat', 'Car hire in Da Lat: self-drive and with driver'), ('tour-da-lat-1-ngay', 'Da Lat day tours')]
en_src = list(zip(SRC_URLS, [
    'Vietnamtourism – Lang Biang Mountain: walk or take the jeep (updated 7 November 2026, Vietnamese)',
    'Agotourist – LangBiang tourist area review (updated 18 November 2026, Vietnamese)',
    'Nam Thien Travel – LangBiang tourist area review 2026: jeep prices (edited 9/2026, Vietnamese)',
    'Newlifetravel – Cu Lan Village review (edited 11/2026, Vietnamese)',
    'BestPrice – Cu Lan Village travel tips (Vietnamese)',
    'GetYourGuide – Dalat Jeep & 4WD tours (checked 12/2026)',
    'TripHunter – Jeeps on Lang Biang Mountain (Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat jeep 2026: Langbiang jeep price, Cu Lan, jeep tours | LaDo',
     'Da Lat jeep 2026 – prices for the jeep up Langbiang, Cu Lan Village, Mong Dao Nguyen and off-road jeep tours',
     'Da Lat jeep 2026: jeep to Radar Peak on Langbiang about 120,000 VND/person return or 720,000 VND per 6-seat jeep, Cu Lan Village jeep about 150,000 VND/person, Mong Dao Nguyen about 100,000 VND/person; off-road tours, children, safety.',
     '<strong>Da Lat jeeps</strong> are open-top jeeps that carry visitors up slopes ordinary vehicles struggle with: Radar Peak on <strong>Langbiang Mountain</strong>, '
     'the dirt and stream-crossing tracks at <strong>Cu Lan Village</strong>, and the gravel climb to the <strong>Mong Dao Nguyen</strong> cherry blossom forest. In Da Lat you usually don\'t "hire a jeep" '
     'to drive yourself – you buy a jeep ticket at the sight, sharing by the seat or taking a whole jeep. This guide gathers 2026 jeep prices by route, '
     'full-day off-road tours, whether to ride or walk, and safety tips.',
     en_toc, en_body, en_faq, MORE('en', en_more), en_src,
     ('Getting around', 'Jeep to Radar Peak on Langbiang about 120,000 VND/person or 720,000 VND per 6-seat jeep, Cu Lan about 150,000 VND/person, Mong Dao Nguyen about 100,000 VND/person; off-road tours, children, safety.'))

# ---------------- KOREAN ----------------
k = lambda s, t: L('ko', s, t)
ko_body = '''
<p class="tip">🧭 ''' + k('thue-xe-da-lat', '달랏 차량 대여 총정리 – 모든 탈것 비교') + ' 시리즈의 글입니다. 함께 보기: ' + k('thue-xe-o-to-da-lat', '기사 포함 차량') + ', ' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + ', ' + k('thue-xe-dien-da-lat', '달랏 전기차 대여') + '''.</p>
<h2 id="t1">달랏 지프는 어디서 타나요?</h2>
<p>유명한 지프 노선은 모두 <strong>달랏 북쪽</strong> 랑비앙 산지(랑비앙–달랏 동) 주변에 있어 한나절에 묶어서 다녀올 수 있습니다.</p>
<ul><li><strong>''' + k('nui-langbiang-da-lat', '랑비앙산(Langbiang)') + '''</strong> – 관광지 입구에서 가파른 포장도로를 따라 <strong>레이더 봉(Radar, 약 1,900m)</strong>까지 올라갑니다. 시내에서 약 12km이며 가장 인기 있는 지프 노선입니다.</li>
<li><strong>''' + k('lang-cu-lan-da-lat', '꾸란 마을(Làng Cù Lần)') + '''</strong> – 숲속 흙길을 달리고 언덕을 넘고 개울을 건넙니다. 시내에서 ĐT722 도로로 약 20–25km.</li>
<li><strong>''' + k('mong-dao-nguyen-da-lat', '몽다오응우옌(Mộng Đào Nguyên)') + '''</strong> – 현지 주민의 지프가 벚꽃(마이안다오) 숲까지 마지막 약 3km의 가파른 흙길을 태워 줍니다. 뗏(설) 무렵 꽃 시즌에 가장 붐빕니다.</li>
<li><strong>오프로드 지프 투어</strong> – 일부 여행사가 소나무 숲, 마을, 차밭, 폭포를 도는 하루 지프 투어를 운영합니다(<a href="#t6">투어 항목</a> 참고).</li></ul>
<p>달랏에서 지프를 빌려 <em>직접 운전</em>하는 서비스에 대한 믿을 만한 자료는 찾지 못했습니다. 차체가 높은 차를 직접 몰고 싶다면 ''' + k('thue-xe-tu-lai-da-lat', '달랏 셀프 드라이브 차량 대여') + ''' 글의 포르투너 같은 SUV를 참고하세요.</p>

<h2 id="t2">2026년 노선별 달랏 지프 요금</h2>
<div class="tblwrap"><table><thead><tr><th>노선</th><th>참고 요금</th><th>비고</th><th>출처</th></tr></thead><tbody>
<tr><td>랑비앙: 관광지 – 레이더 봉</td><td>합승 왕복 1인 약 120,000동, 또는 최대 6명 전용 지프 약 720,000동</td><td>편도 약 15분; 입장권(성인 약 50,000동) 별도</td><td>Vietnamtourism (2026/11), Agotourist (2026/11)</td></tr>
<tr><td>꾸란 마을: 숲길·개울 지프</td><td>1인 약 150,000동</td><td>인원이 많으면 할인 가능; 입장권 별도(출처에 따라 1인 약 100,000–150,000동)</td><td>Newlifetravel (2026/11), LaDo 꾸란 마을 글</td></tr>
<tr><td>몽다오응우옌: 산기슭 – 벚꽃 숲</td><td>왕복 1인 약 100,000동</td><td>지프 1대에 약 5–7명; 주로 꽃 시즌</td><td>VnExpress, 람동 신문 (2026/1)</td></tr>
<tr><td>하루 오프로드 지프 투어 (Dalat Loop)</td><td>1인 약 54달러부터 (국제 예약 사이트 게시 가격)</td><td>약 8시간; 인원과 포함 내역에 따라 다름 – 꼭 확인</td><td>GetYourGuide (2026/12)</td></tr>
</tbody></table></div>
<p class="note">요금은 표에 적은 출처를 모은 참고용입니다. 사이트마다 금액이 달라(랑비앙 지프를 1인 약 60,000동이라 한 곳도, 100,000–150,000동이라 한 곳도 있음) 매표소 요금표를 확인하고 왕복 포함 여부를 물어보세요. 공휴일, 뗏, 꽃 시즌에는 더 비쌀 수 있습니다.</p>

<h2 id="t3">랑비앙 레이더 봉 지프</h2>
<p>랑비앙 관광지 입구에서 지프가 가파른 포장도로를 올라 <strong>레이더 봉</strong>에 닿습니다. 해발 약 1,900m 전망대로, 계곡과 단끼아–수오이방 호수가 내려다보입니다. 단, 레이더 봉은 랑비앙의 <strong>최고봉이 아닙니다</strong>(최고봉 약 2,167m). 바 봉 정상에 오르려면 보통 가이드와 함께 트레킹해야 합니다.</p>
<ul><li><strong>요금:</strong> 합승 왕복 1인 약 120,000동, 6인승 전용 지프 약 720,000동(Vietnamtourism, 2026/11). 합승 지프는 보통 5–6명이 모이면 출발합니다.</li>
<li><strong>어린이:</strong> 어른과 함께 탄 6세 미만은 지프가 무료라고 적은 사이트가 있습니다(Nam Thiên Travel, 2026/9). 매표소에서 다시 확인하세요.</li>
<li><strong>시간:</strong> 편도 약 15분. 관광지는 약 7:00–17:00에 운영하므로 지프로 일출 시간에 맞춰 올라갈 수는 없습니다.</li>
<li><strong>걸어서 오르기:</strong> 포장도로를 걸어 레이더 봉까지 약 1.5–2시간 – 체력 좋고 활동적인 분께 맞습니다. 자세한 내용은 ''' + k('nui-langbiang-da-lat', '랑비앙산') + ''' 글을 보세요.</li></ul>

<h2 id="t4">꾸란 마을 지프</h2>
<p>가장 "지프다운" 노선입니다. 소나무 숲과 원시림 사이 흙길을 달리고 언덕을 오르며 개울을 건넙니다. 참고 요금은 1인 약 <strong>150,000동</strong>이고 인원이 많으면 할인될 수 있습니다. 4인 지프 전세 약 300,000동이라고 적은 출처도 있습니다(BestPrice, 업데이트 날짜 없음). 흔들림이 싫다면 걸어가도 됩니다.</p>
<ul><li>건기(약 11월–4월)에는 길이 말라 지프 타기와 개울 건너기가 더 편합니다.</li>
<li>비가 온 뒤 물이 불었을 때는 개울을 건너지 마세요. 내내 단단히 앉아 손잡이를 잡으세요.</li>
<li>묶어 가기: 오전 ''' + k('thung-lung-vang-ho-suoi-vang', '황금 계곡 – 수오이방 호수') + ', 점심 무렵 꾸란 마을 지프, 오후 랑비앙. ' + k('lang-cu-lan-da-lat', '꾸란 마을') + ''' 글도 참고하세요.</li></ul>

<h2 id="t5">벚꽃 시즌 몽다오응우옌 지프</h2>
<p>벚꽃 숲까지 마지막 약 3km는 자갈과 돌이 많은 가파른 흙길입니다. 현지 주민들이 산기슭에서 셔틀 지프를 운영하며, 1대에 약 5–7명, 왕복 1인 약 <strong>100,000동</strong>입니다(VnExpress, 람동 신문, 2026/1). 두 신문 모두 스쿠터로 자갈 언덕을 직접 오르기보다 안전하게 지프를 타라고 권합니다.</p>
<p>2026년에는 1월 초부터 2월 초 무렵까지 꽃이 만개했습니다. 꽃 시즌이 아니면 기다리는 지프가 거의 없습니다. ''' + k('mong-dao-nguyen-da-lat', '몽다오응우옌') + '과 ' + k('mai-anh-dao-da-lat', '달랏 벚꽃(마이안다오)') + ''' 글을 보세요.</p>

<h2 id="t6">하루 오프로드 지프 투어</h2>
<p>관광지 지프 외에 교외를 도는 하루 지프 투어도 있습니다(외국인 여행자들은 "Dalat Loop"라고 부르기도 합니다). 예를 들어 예약 사이트 GetYourGuide(2026/12 확인)에는 약 <strong>8시간</strong>, 1인 약 <strong>54달러부터</strong>인 오프로드 투어가 있으며, 지프로 소나무 숲, 소수민족 마을, 전망 언덕, 커피 농장, 호수, 차밭, 코끼리 폭포를 돕니다. 달랏에서 무이네까지 전용 차량으로 내려가 모래 언덕 지프를 타는 투어도 있지만, 그 지프는 달랏이 아니라 무이네에서 탑니다(''' + k('mui-ne-co-gi-choi', '무이네 즐길 거리') + ''' 참고).</p>
<ul><li>꼭 물어볼 것: 1인 요금인지 차량 요금인지, 입장권·점심·물·호텔 픽업·보험이 포함되는지.</li>
<li>오픈형 지프이므로 겉옷, 먼지 막을 스카프, 선글라스를 챙기세요. 우기에는 오후에 비가 잦으니 오전 투어를 고르세요.</li>
<li>좀 더 편하게 관광지를 돌고 싶다면 ''' + k('tour-da-lat-1-ngay', '달랏 1일 투어') + ''' 또는 기사 포함 차량을 이용하세요.</li></ul>
<p>지프는 보통 새벽 ''' + k('san-may-da-lat', '운해 감상') + '''에는 쓰이지 않습니다. 지프가 있는 곳은 약 7:00부터 문을 열기 때문입니다. 운해를 보려면 해 뜨기 전에 기사 포함 차량이나 오토바이로 가세요.</p>

<h2 id="t7">지프를 타야 할까? 어린이, 어르신</h2>
<ul><li><strong>지프 추천:</strong> 어린 자녀나 어르신과 함께 랑비앙 레이더 봉에 오르는 가족(포장도로라 덜 흔들림), 시간이 부족한 여행자, 꾸란 마을에서 개울 건너기를 체험하고 싶은 분.</li>
<li><strong>신중하게:</strong> 꾸란 마을과 몽다오응우옌의 흙길은 꽤 흔들립니다. 허리가 아픈 분과 임신부는 천천히 걷거나 지프 구간을 건너뛰세요. 어린아이는 어른 무릎에 앉혀 꼭 잡아 주세요.</li>
<li><strong>안전:</strong> 단단히 앉아 손잡이를 잡고, 달리는 중에 일어서거나 몸을 밖으로 내밀지 마세요. 흔들리는 구간에서는 휴대폰과 카메라를 꽉 쥐고, 사진은 기사에게 완전히 멈춰 달라고 한 뒤 찍으세요.</li>
<li><strong>날씨:</strong> 레이더 봉은 시내보다 바람이 세고 춥습니다. 따뜻한 옷을 챙기세요. <a href="''' + WEATHER + '''">달랏 14일 날씨</a>''' + VI_NOTE['ko'] + '''를 참고하세요.</li></ul>

<h2 id="t8">지프 타는 곳까지 가는 방법과 연락처</h2>
<p>랑비앙, 꾸란 마을, 몽다오응우옌의 지프는 <strong>매표소나 산기슭에서</strong> 바로 팔기 때문에 예약이 필요 없습니다. 도착해서 표를 사고 합승하거나 전세 내면 됩니다. 신경 쓸 부분은 시내에서 북쪽까지 가는 방법입니다.</p>
<ul><li><strong>오토바이:</strong> ĐT722 도로는 한적하고 가파릅니다. 기름을 가득 채우고 밝을 때 다니세요. ''' + k('thue-xe-may-da-lat', '달랏 오토바이 대여') + ''' 참고.</li>
<li><strong>기사 포함 차량</strong>으로 랑비앙 – 꾸란 마을 – 황금 계곡을 하루에 묶기: 7인승 하루 시티 투어 약 120만 동(''' + k('thue-xe-o-to-da-lat', '달랏 차량 대여') + ''' 참고). 구글 지도에서 좋은 리뷰가 많은 업체:</li></ul>
''' + table('ko', ROWS) + '''
<p>LaDo는 아직 구글 지도에서 확인한 <em>지프 투어</em> 업체 목록이 없습니다. 직접 찾으려면 구글 지도에서 "Dalat jeep tour"를 검색하고, 영업 중이며 최근 리뷰가 많은 곳을 골라 1–2점 리뷰를 꼼꼼히 읽은 뒤, 예약 전에 전화로 총액을 물어보세요.</p>
'''

ko_faq = [
    ('랑비앙 지프 요금은 얼마인가요?', '2026년 참고: 합승 왕복 1인 약 120,000동, 최대 6명 전용 지프 약 720,000동(Vietnamtourism, 2026/11). 입장권(성인 약 50,000동)은 별도입니다. 출처마다 금액이 다르니 매표소 요금표를 확인하세요.'),
    ('랑비앙 정상까지 지프로 얼마나 걸리나요?', '관광지에서 레이더 봉(약 1,900m)까지 편도 약 15분입니다. 포장도로를 걸으면 약 1.5–2시간 걸립니다.'),
    ('꾸란 마을 지프 요금은?', '1인 약 150,000동(2026년 참고)이며 인원이 많으면 할인될 수 있습니다. 입장권은 별도입니다.'),
    ('달랏에서 지프는 어디서 빌리나요?', '달랏에서는 대부분 관광지에서 지프 표를 삽니다. 랑비앙 관광지 매표소, 꾸란 마을, 꽃 시즌 몽다오응우옌 산기슭입니다. 하루 종일 지프로 다니려면 오프로드 지프 투어를 예약하세요. 구글 지도에서 "Dalat jeep tour"로 검색하면 됩니다.'),
    ('어린이도 랑비앙 지프 요금을 내나요?', '어른과 함께 탄 6세 미만은 무료라고 적은 사이트가 있습니다. 규정이 바뀔 수 있으니 매표소에서 다시 확인하세요.'),
    ('랑비앙은 지프와 걷기 중 무엇이 좋을까요?', '어린 자녀, 어르신과 함께이거나 시간이 부족하면 지프를 타세요. 체력 좋은 분은 포장도로를 약 1.5–2시간 걷거나 가이드와 바 봉을 트레킹할 수 있습니다.'),
    ('달랏 하루 지프 투어는 얼마인가요?', '예를 들어 GetYourGuide(2026/12)에서 약 8시간 오프로드 지프 투어가 1인 약 54달러부터입니다. 입장권, 점심, 픽업 포함 여부를 물어보세요.'),
]
ko_toc = [('t1', '달랏 지프는 어디서 타나요?'), ('t2', '2026년 노선별 지프 요금'), ('t3', '랑비앙 레이더 봉 지프'),
          ('t4', '꾸란 마을 지프'), ('t5', '벚꽃 시즌 몽다오응우옌 지프'), ('t6', '하루 오프로드 지프 투어'),
          ('t7', '지프를 타야 할까? 어린이, 어르신'), ('t8', '가는 방법과 연락처')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여 총정리: 종류, 요금, 대여처'), ('nui-langbiang-da-lat', '랑비앙산: 입장권, 지프, 트레킹'),
           ('lang-cu-lan-da-lat', '꾸란 마을: 입장권, 지프, 수상 가옥'), ('mong-dao-nguyen-da-lat', '몽다오응우옌: 벚꽃 시즌, 지프'),
           ('thue-xe-o-to-da-lat', '달랏 차량 대여: 셀프 드라이브와 기사 포함'), ('tour-da-lat-1-ngay', '달랏 1일 투어')]
ko_src = list(zip(SRC_URLS, [
    'Vietnamtourism – 랑비앙산: 걸을까 지프를 탈까 (2026년 11월 7일 업데이트, 베트남어)',
    'Agotourist – 랑비앙 관광지 리뷰 (2026년 11월 18일 업데이트, 베트남어)',
    'Nam Thiên Travel – 2026 랑비앙 관광지 리뷰: 지프 요금 (2026년 9월 수정, 베트남어)',
    'Newlifetravel – 꾸란 마을 리뷰 (2026년 11월 수정, 베트남어)',
    'BestPrice – 꾸란 마을 여행 팁 (베트남어)',
    'GetYourGuide – Dalat Jeep & 4WD tours (2026년 12월 확인)',
    'TripHunter – 랑비앙산 지프 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 지프 2026: 랑비앙 지프 요금, 꾸란 마을, 지프 투어 | LaDo',
     '달랏 지프 2026 – 랑비앙, 꾸란 마을, 몽다오응우옌 지프 요금과 오프로드 지프 투어',
     '달랏 지프 2026: 랑비앙 레이더 봉 지프 합승 왕복 1인 약 120,000동 또는 6인승 전용 약 720,000동, 꾸란 마을 지프 1인 약 150,000동, 몽다오응우옌 1인 약 100,000동; 오프로드 투어, 어린이, 안전 수칙.',
     '<strong>달랏 지프</strong>는 일반 차량이 오르기 힘든 언덕길로 관광객을 태워 주는 오픈형 지프입니다. <strong>랑비앙산</strong> 레이더 봉, '
     '흙길과 개울을 건너는 <strong>꾸란 마을</strong>, 자갈길을 올라 닿는 <strong>몽다오응우옌</strong> 벚꽃 숲이 대표적입니다. 달랏에서는 보통 지프를 "빌려서" 직접 운전하지 않고, '
     '관광지에서 지프 표를 사서 좌석 단위로 합승하거나 차 한 대를 전세 냅니다. 이 글에는 2026년 노선별 지프 요금, '
     '하루 오프로드 투어, 지프와 걷기 중 무엇이 나은지, 안전 수칙을 모았습니다.',
     ko_toc, ko_body, ko_faq, MORE('ko', ko_more), ko_src,
     ('교통', '랑비앙 레이더 봉 지프 1인 약 120,000동 또는 6인승 약 720,000동, 꾸란 마을 1인 약 150,000동, 몽다오응우옌 1인 약 100,000동; 오프로드 투어, 어린이, 안전.'))

from builder import check_links
print('broken:', check_links())
