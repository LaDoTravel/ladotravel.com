"""Bản tiếng Anh + tiếng Hàn của /blog/food-tour-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 20/12/2026).
Bảng đơn vị: giữ nguyên tên, số điện thoại từ tools/gen_foodtour.py (FOOD); chỉ dịch mô tả, địa chỉ, nguồn."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import local, pretty

SLUG = 'food-tour-da-lat'
DATE = '2026-12-21'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}
MAP = 'https://www.google.com/maps/search/?api=1&query=food+tour+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
FB = 'https://www.facebook.com/ladotravel'


def L(lang, slug, text, anchor=''):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html%s">%s</a>%s' % (VI, slug, anchor, text, VI_NOTE[lang])


# (tên – giữ nguyên, địa chỉ gốc cho link Maps, điện thoại – giữ nguyên, {lang: (mô tả, địa chỉ, nguồn)})
FOOD = [
    ('Dalat Food Tour Adventure – Taste of Dalat', 'Hẻm 1 Trần Phú, phường Xuân Hương – Đà Lạt', '+84 987 639 053', {
        'en': ('Evening walking food tour (sold on Viator/Tripadvisor from about 34–36 USD); English-speaking guides',
               'Alley 1 Tran Phu, Xuan Huong ward, Da Lat', 'Google Maps 4.9★ (18 reviews), seen via Wanderlog, Dec 2026'),
        'ko': ('저녁 도보 푸드 투어(Viator/Tripadvisor에서 약 34–36달러부터 판매); 영어 가이드',
               '달랏 쑤언흐엉 동, 쩐푸 1번 골목 (Hẻm 1 Trần Phú)', '구글 지도 4.9★ (리뷰 18개), Wanderlog 경유 확인, 2026년 12월')}),
    ('Rew Rew Adventures (Công ty TNHH Du Lịch Rew Rew)', 'C32 Hoàng Văn Thụ – Đà Lạt', '+84 387 374 373', {
        'en': ('Evening Walking Food Tour 25 USD per person, 18:00–22:00 every evening; private tours and small groups',
               'C32 Hoang Van Thu, Da Lat', 'Hotline on the operator\'s official website (Dec 2026)'),
        'ko': ('저녁 도보 푸드 투어 1인 25달러, 매일 18:00–22:00; 프라이빗 투어·소규모 그룹 가능',
               '달랏 호앙반투 C32 (C32 Hoàng Văn Thụ)', '업체 공식 웹사이트의 핫라인 (2026년 12월)')}),
    ('Hoa Đà Lạt Travel – food tour “Ăn Hết Đà Lạt”', 'Hẻm 503 Nguyên Tử Lực, phường Lâm Viên – Đà Lạt', '+84 961 246 379', {
        'en': ('Full-day food tour 06:00–22:00 with hotel pickup in the centre; custom packages available',
               'Alley 503 Nguyen Tu Luc, Lam Vien ward, Da Lat', 'Booking number on the operator\'s official website (Dec 2026)'),
        'ko': ('하루 종일 푸드 투어 06:00–22:00, 시내 호텔 픽업; 맞춤 패키지 가능',
               '달랏 럼비엔 동, 응우옌뜨륵 503번 골목 (Hẻm 503 Nguyên Tử Lực)', '업체 공식 웹사이트의 예약 번호 (2026년 12월)')}),
]
HEAD = {'en': ('Operator', 'Address', 'Contact', 'Source'), 'ko': ('업체', '주소', '연락처', '출처')}


def table(lang):
    out = ['<div class="tblwrap"><table class="danhba"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>' % HEAD[lang]]
    for name, addr_vi, ph, tr in FOOD:
        desc, addr, src = tr[lang]
        maps = 'https://www.google.com/maps/search/' + html.escape((name.split(' (')[0].split(' – ')[0] + ' ' + addr_vi).replace(' ', '+'), quote=True)
        contact = '<a href="tel:%s">%s</a> · <a href="https://zalo.me/%s" rel="noopener nofollow" target="_blank">Zalo</a>' % (local(ph), pretty(ph), local(ph))
        out.append('<tr><td><strong>%s</strong><br><small>%s</small></td><td>%s</td><td>%s</td><td><small>%s</small> · <a href="%s" rel="noopener nofollow" target="_blank">Maps</a></td></tr>'
                   % (html.escape(name), html.escape(desc), html.escape(addr), contact, html.escape(src), maps))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


SRC = ['https://rewrew.vn/food-tour-dalat/',
       'https://hoadalattravel.vn/food-tour-da-lat/',
       'https://www.klook.com/activity/170012-da-lat-night-local-food-tour-by-scooter/',
       'https://www.musement.com/uk/da-lat/street-food-tasting-experience-in-da-lat-by-motorbike-442025',
       'https://www.travelersuniverse.com/dalat-street-food-tour/',
       'https://wanderlog.com/place/details/1804820/dalat-food-tour-adventure-taste-of-dalat',
       'https://datviettour.com.vn/tin-tuc/food-tour-da-lat-2026-bi-kip-an-ngon-tai-da-lat',
       'https://grantourismotravels.com/dalat-street-food-tour/']

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''<p class="tip">🧭 Part of the guide {e('tour-da-lat-1-ngay', 'One-day Da Lat tours – city tour, countryside tour, cloud hunting')}. See also: {e('tour-san-may-da-lat', 'Da Lat cloud hunting tour')}, {e('tour-mao-hiem-da-lat', 'Da Lat adventure tours')}, {e('tour-da-lat-2-ngay-1-dem', 'Da Lat 2-day 1-night tour')}. Just want to know what to eat: {e('an-gi-o-da-lat', 'What to eat in Da Lat')}. 📞 Want to book now? See <a href="#t9">operators with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details (for reference)</th></tr></thead><tbody>
<tr><td>Evening walking food tour</td><td>About 25–36 USD per person (≈650,000–940,000 VND); 3–4 hours, starting around 17:30–18:00; about 2–4 km on foot</td></tr>
<tr><td>Evening food tour by motorbike</td><td>About 32 USD per person (≈820,000 VND) on one booking site; 3.5–4 hours, usually with hotel pickup and a stop to see the city at night</td></tr>
<tr><td>Full-day food tour (Vietnamese-language)</td><td>One local operator lists a custom package at 400,000 VND and a full-day package at 750,000–950,000 VND per guest (the page shows two prices – ask when booking)</td></tr>
<tr><td>DIY food tour, 1 day</td><td>About 300,000–500,000 VND per person depending on how many dishes (Dat Viet Tour, Mar 2026)</td></tr>
<tr><td>Typical dishes</td><td>Grilled rice paper (banh trang nuong), banh can, banh mi xiu mai, banh uot long ga, nem nuong, avocado ice cream, che (sweet soup), hot soy milk</td></tr>
<tr><td>Book ahead</td><td>1–2 days (earlier at weekends and holidays); some operators add a single-traveller surcharge</td></tr>
<tr><td>Find operators near you</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 Search “food tour Da Lat” on Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Prices come from operators' pages and booking sites (listed under Sources), checked November–December 2026. USD prices are converted at about 26,000 VND per USD for easy comparison – ask for the VND price when booking. LaDo does not sell tours and takes no commission.</p>

<h2 id="t2">Da Lat food tour prices 2026</h2>
<div class="tblwrap"><table><thead><tr><th>Tour (source)</th><th>Adult price</th><th>Duration, time</th><th>Notes</th></tr></thead><tbody>
<tr><td>Evening Walking Food Tour – Rew Rew (operator's page)</td><td>25 USD (≈650,000 VND)</td><td>About 4 hours, 18:00 – 22:00, every evening</td><td>2–4 km on foot; includes an English-speaking guide, the dishes on the route and bottled water; extra orders and tips not included</td></tr>
<tr><td>Dalat Street Food Tour – Taste of Dalat (sold on Viator)</td><td>From 36 USD (≈940,000 VND); another page shows 34 USD</td><td>About 3 hours, from 17:30</td><td>On foot, meeting in the centre; drinks and beer extra; 257 reviews rated 5.0 on Viator (aggregator page, Oct 2025)</td></tr>
<tr><td>Night Food Tasting &amp; Sightseeing by Scooter (Klook)</td><td>31.65 USD (≈820,000 VND)</td><td>4 hours</td><td>Riding pillion on a scooter, 5+ dishes with drinks, a hill stop to see the city at night; 32 reviews rated 5.0</td></tr>
<tr><td>Street Food Tasting by Motorbike – Hoi An Express (Musement)</td><td>Price not shown on the page</td><td>3.5 hours</td><td>Central hotel pickup and drop-off, insurance, bottled water; minimum 2 adults; free cancellation up to 24 hours before</td></tr>
<tr><td>“Ăn Hết Đà Lạt” – Hoa Da Lat Travel (operator's page)</td><td>Custom package 400,000 VND; full-day package shown as 750,000 VND and 950,000 VND per guest</td><td>06:00 – about 22:00</td><td>Breakfast, lunch, afternoon snacks, dinner and the night market; pickup from hotels in the city (airport and bus station extra); taxes and fees not included – ask whether transport is included</td></tr>
</tbody></table></div>
<p><strong>Compare prices properly:</strong> walking tours are cheaper than motorbike tours because there is no vehicle or driver to pay for. When comparing, ask: how many dishes (usually 5–7), are drinks included, is there hotel pickup, how big is the group, and is there a single-traveller surcharge (one page lists 10 USD). Tours sold on international sites are usually pricier than booking directly with the operator.</p>

<h2 id="t3">How an evening food tour works</h2>
<ol><li><strong>Around 17:30–18:00</strong> meet your guide in the centre (or get picked up at your hotel on a motorbike tour).</li>
<li><strong>5–7 stops</strong>, 15–30 minutes each: family-run eateries, carts on sloping streets, small alleys visitors would struggle to find alone. The guide orders, shows you how to eat each dish and tells its story.</li>
<li><strong>Walking between stops</strong> along hilly streets – Da Lat has lots of slopes, so a walking tour helps you digest; motorbike tours usually add a hill with a view of the city lighting up.</li>
<li><strong>Finish around 21:00–22:00</strong> with something sweet or a cup of hot soy milk, near the {e('cho-dem-da-lat', 'Da Lat night market')} so you can keep strolling.</li></ol>
<p>Menus and stops change by day and by guide – operators all say so clearly; it is not a fixed schedule.</p>

<h2 id="t4">What you eat on a Da Lat food tour</h2>
<p>The dishes that appear most in tour descriptions and guest reviews:</p>
<ul><li><strong>Banh trang nuong</strong> (grilled rice paper) – “Da Lat pizza”, on almost every tour.</li>
<li><strong>Banh can</strong> (small rice-flour cakes) dipped in meatball broth or fish sauce.</li>
<li><strong>Banh mi xiu mai</strong> – a bowl of hot meatballs with bread for dipping; a breakfast dish, but evening tours often stop for it.</li>
<li><strong>Banh uot long ga</strong> (steamed rice rolls with chicken offal), <strong>nem nuong</strong> (grilled pork sausage), <strong>banh beo</strong>; some tours add duck curry or sticky rice.</li>
<li><strong>Avocado ice cream</strong>, <strong>che</strong> (sweet soup), <strong>hot soy milk</strong> (mung bean, peanut, corn or sesame flavours) with pastries.</li>
<li>Motorbike tours or “challenge” tours sometimes include balut (fertilised duck egg) and salt coffee.</li></ul>
<p>For more on each dish and the best time to eat it: {e('an-gi-o-da-lat', 'What to eat in Da Lat')}; to buy as gifts: {e('dac-san-da-lat-lam-qua', 'Da Lat specialties to take home')}.</p>

<h2 id="t5">Walking or motorbike?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>Walking food tour</th><th>Motorbike food tour</th></tr></thead><tbody>
<tr><td>Price</td><td>Cheaper (about 25–36 USD)</td><td>A bit higher (from about 32 USD), usually including hotel pickup</td></tr>
<tr><td>Area</td><td>The centre, around Da Lat Market and nearby alleys</td><td>Wider, plus a spot to see the city at night</td></tr>
<tr><td>Best for</td><td>People who like strolling, groups with older children</td><td>People who prefer not to climb hills and want to see more areas</td></tr>
<tr><td>Note</td><td>Wear comfortable shoes – the streets are steep</td><td>Dress warmly and wear the helmet provided; Da Lat nights are cold and it may rain</td></tr>
</tbody></table></div>

<h2 id="t6">A DIY one-day food tour in Da Lat</h2>
<p>You can eat well without a tour – you just need to know which dish to eat when. The plan below is based on eateries recommended by Dat Viet Tour (Mar 2026, with addresses); opening hours vary, so check Google Maps before you go:</p>
<ul><li><strong>Morning:</strong> banh can (Bánh căn Nhà Chung – 1 Nha Chung street), banh canh bot loc (tapioca noodle soup; Xuân An – 15b Nha Chung), mi Quang (Mì Quảng Cô Ba – 4/2 Hoang Van Thu) or banh mi xiu mai.</li>
<li><strong>Lunch:</strong> bun bo Hue, banh beo, banh loc (Ẩm thực Huế Chú Hồ – 60 Ly Tu Trong) or beef hotpot (Lẩu bò Phan Rang – 1B Hoang Van Thu).</li>
<li><strong>Afternoon:</strong> grilled rice paper, xap xap, yogurt, avocado ice cream, donuts (Donut Quấn Quýt – 172/3 Nguyen Van Troi).</li>
<li><strong>Evening:</strong> chicken hotpot with e leaves (lau ga la e), sturgeon hotpot, nem nuong or grilled food; for vegetarians, Chay Station (alley 15 Luong The Vinh).</li>
<li><strong>Late night:</strong> stroll the {e('cho-dem-da-lat', 'night market')} with a cup of hot soy milk.</li></ul>
<p>A full day costs about <strong>300,000–500,000 VND per person</strong> depending on how many dishes. For places outside the centre, {e('thue-xe-may-da-lat', 'rent a motorbike')} or take a {e('taxi-da-lat', 'taxi')}; park neatly and don't block the pavement around the market.</p>

<h2 id="t7">Vegetarians, allergies, children</h2>
<ul><li><strong>Vegetarian diets and allergies:</strong> tour dishes usually contain pork, seafood and egg and are cooked on shared grills – one operator states this clearly. Tell the operator before booking so they can swap dishes, or decline if they can't accommodate you.</li>
<li><strong>Children:</strong> policies differ and many pages don't say. Walking tours suit older children who can manage 2–4 km of hills; on motorbike tours, ask carefully about seating and helmets for children.</li>
<li><strong>Sensitive stomach:</strong> tell your guide so they can skip unusual dishes (offal, balut) and ask for small portions.</li></ul>

<h2 id="t8">Tips for a Da Lat food tour</h2>
<ul><li><strong>Don't eat dinner first</strong> – 5–7 dishes add up to a full meal.</li>
<li><strong>Dress warmly:</strong> Da Lat evenings are cold, especially from {e('da-lat-thang-12', 'December')} to {e('da-lat-thang-2', 'February')}; bring a light raincoat in the rainy season (about May – October).</li>
<li><strong>Comfortable shoes with good grip:</strong> the streets are steep, with some stairs.</li>
<li><strong>Bring small cash</strong> for extra orders and tips (optional).</li>
<li><strong>Choose an operator</strong> with many recent reviews on Google Maps and read the “Newest” reviews; ask exactly what the price includes before paying a deposit.</li>
<li><strong>Foreign visitors:</strong> the evening tours in the table above have English-speaking guides.</li></ul>

<h2 id="t9">Food tour operators in Da Lat</h2>
<p>The list below comes from operators' official websites or their Google Maps pages (via Wanderlog) – call to ask about schedules, prices and dishes before booking:</p>
''' + table('en') + f'''
<p class="note">LaDo has not opened each operator on Google Maps to check ratings (except Taste of Dalat, Google data via Wanderlog). Before booking, search the operator's name on <a href="{MAP}" target="_blank" rel="noopener">Google Maps</a> and read the latest reviews. If any information is wrong or an operator wants to update it, message the <a href="{FB}" rel="noopener" target="_blank">LaDo Travel Fanpage</a>.</p>
<p>To find more: open Google Maps and search “food tour Da Lat” or “street food tour Dalat”, and pick places with many recent reviews.</p>
'''

en_faq = [
    ('How much is a food tour in Da Lat?', 'According to operators\' pages and booking sites (Nov–Dec 2026): an evening walking food tour costs about 25–36 USD per person (≈650,000–940,000 VND), a motorbike tour about 32 USD (≈820,000 VND); one local operator has a custom full-day package at 400,000 VND and a full-day package shown as 750,000–950,000 VND per guest.'),
    ('What do you eat on a Da Lat food tour?', 'Usually grilled rice paper, banh can, banh mi xiu mai, banh uot long ga, nem nuong, banh beo, avocado ice cream, che and hot soy milk; some tours add duck curry, sticky rice, balut or salt coffee. The menu changes by day.'),
    ('How much does a DIY one-day food tour in Da Lat cost?', 'About 300,000–500,000 VND per person depending on how many dishes (Dat Viet Tour, Mar 2026), not including transport.'),
    ('Is a walking or motorbike food tour better in Da Lat?', 'Walking is cheaper and suits people who like strolling the centre (2–4 km, many hills). Motorbike tours go further, stop to see the city at night, usually include hotel pickup and cost a bit more.'),
    ('What time do Da Lat food tours start?', 'Evening tours usually start around 17:30–18:00 and finish around 21:00–22:00; full-day food tours start at 6:00 in the morning.'),
    ('Can vegetarians join a Da Lat food tour?', 'Yes, if you tell the operator in advance: tour dishes usually contain pork, seafood and egg and are cooked on shared grills, so the operator needs to swap dishes. If you go on your own, Da Lat has many vegetarian eateries, for example Chay Station (alley 15 Luong The Vinh).'),
    ('Do I need to book a Da Lat food tour in advance?', 'Book 1–2 days ahead, earlier at weekends and holidays. Some tours require at least 2 adults; some operators add a surcharge for single travellers.'),
    ('Are there Da Lat food tours for foreign visitors?', 'Yes. The evening walking and motorbike tours in this guide have English-speaking guides and can be booked through the operators\' pages or sites such as Viator and Klook.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'Food tour prices 2026'), ('t3', 'How an evening food tour works'), ('t4', 'What you eat'),
          ('t5', 'Walking or motorbike?'), ('t6', 'DIY one-day food tour'), ('t7', 'Vegetarians, allergies, children'),
          ('t8', 'Tips'), ('t9', 'Food tour operators')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('an-gi-o-da-lat', 'What to eat in Da Lat'),
           ('cho-dem-da-lat', 'Da Lat night market'), ('tour-mao-hiem-da-lat', 'Da Lat adventure tours'),
           ('tour-san-may-da-lat', 'Da Lat cloud hunting tour')]
en_src = list(zip(SRC, [
    'Rew Rew Adventures – Da Lat Evening Walking Food Tour (price, hours, inclusions, hotline)',
    'Hoa Da Lat Travel – “Ăn Hết Đà Lạt” food tour (price, schedule, hotline; Vietnamese)',
    'Klook – Da Lat Night Food Tasting & Sightseeing Tour by Scooter',
    'Musement – Street Food Tasting Experience in Da Lat by Motorbike',
    'Travelers Universe – Dalat Street Food Tour (Viator price, hours, review count; Oct 2025)',
    'Wanderlog – Dalat Food Tour Adventure – Taste of Dalat (Google Maps data)',
    'Dat Viet Tour – Da Lat food tour 2026 (eateries, addresses, costs; 19 Mar 2026; Vietnamese)',
    'Grantourismo – Dalat Street Food Tour (dishes, stops)']))

make('en', SLUG, DATE,
     'Da Lat food tour 2026: night street food tour prices, dishes, DIY | LaDo',
     'Da Lat food tour 2026 – evening walking and motorbike street food tour prices, what you eat, a DIY one-day food tour and a list of operators',
     'Da Lat food tour 2026: evening walking tours about 25–36 USD per person (≈650,000–940,000 VND), motorbike about 32 USD, full-day tours from 400,000 VND; what you eat, walking or motorbike, a DIY one-day food tour for about 300,000–500,000 VND, vegetarian tips and operators.',
     'A <strong>Da Lat food tour</strong> is an evening of eating led by a local: it usually starts in the early evening, on foot or riding pillion on a motorbike, through 5–7 small eateries, tasting grilled rice paper, banh can, banh mi xiu mai, avocado ice cream, hot soy milk… and hearing the story behind each dish. According to operators\' pages and booking sites (checked Nov–Dec 2026), evening walking tours cost about <strong>25–36 USD per person</strong> (≈650,000–940,000 VND) and motorbike tours about <strong>32 USD</strong>; eating your way through a suggested plan on your own costs about <strong>300,000–500,000 VND per person per day</strong>. This guide compares prices, explains how a food tour works, suggests a DIY plan and lists operators you can contact directly.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Evening walking food tours about 25–36 USD per person, motorbike about 32 USD; what you eat, walking or motorbike, DIY one-day food tour, operators.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''<p class="tip">🧭 {k('tour-da-lat-1-ngay', '달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어')} 가이드의 일부입니다. 함께 보기: {k('tour-san-may-da-lat', '달랏 운해 투어')}, {k('tour-mao-hiem-da-lat', '달랏 어드벤처 투어')}, {k('tour-da-lat-2-ngay-1-dem', '달랏 1박 2일 투어')}. 무엇을 먹을지만 궁금하다면: {k('an-gi-o-da-lat', '달랏 음식 총정리')}. 📞 바로 예약하고 싶다면 <a href="#t9">업체 연락처</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>내용 (참고)</th></tr></thead><tbody>
<tr><td>저녁 도보 푸드 투어</td><td>1인 약 25–36달러(≈650,000–940,000동); 3–4시간, 약 17:30–18:00 시작; 약 2–4km 도보</td></tr>
<tr><td>오토바이 저녁 푸드 투어</td><td>한 예약 사이트 기준 1인 약 32달러(≈820,000동); 3.5–4시간, 보통 호텔 픽업과 야경 감상 포함</td></tr>
<tr><td>하루 종일 푸드 투어 (베트남어 진행)</td><td>한 현지 업체가 맞춤 패키지 400,000동, 하루 종일 패키지 1인 750,000–950,000동으로 안내 (페이지에 두 가지 요금이 있으니 예약 시 확인)</td></tr>
<tr><td>혼자 하는 1일 푸드 투어</td><td>먹는 음식 수에 따라 1인 약 300,000–500,000동 (Dat Viet Tour, 2026년 3월)</td></tr>
<tr><td>자주 나오는 음식</td><td>반짱느엉(구운 라이스페이퍼), 반깐, 반미 씨우마이, 반으엇 롱가(닭 내장 쌀국수 말이), 넴느엉, 아보카도 아이스크림, 쩨(디저트 수프), 따뜻한 두유</td></tr>
<tr><td>사전 예약</td><td>1–2일 전 (주말·명절은 더 일찍); 1인 참가 시 추가 요금을 받는 곳도 있음</td></tr>
<tr><td>가까운 업체 찾기</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도에서 “food tour Đà Lạt” 검색</a></td></tr>
</tbody></table></div>
<p class="note">요금은 업체 페이지와 예약 사이트(출처 참고)에서 2026년 11–12월에 확인했습니다. 비교하기 쉽도록 달러 요금은 1달러 ≈ 26,000동으로 환산했으니 예약 시 동화 요금을 다시 확인하세요. LaDo는 투어를 판매하지 않으며 수수료를 받지 않습니다.</p>

<h2 id="t2">2026년 달랏 푸드 투어 요금</h2>
<div class="tblwrap"><table><thead><tr><th>투어 (출처)</th><th>성인 요금</th><th>소요 시간, 시간대</th><th>비고</th></tr></thead><tbody>
<tr><td>Evening Walking Food Tour – Rew Rew (업체 페이지)</td><td>25달러 (≈650,000동)</td><td>약 4시간, 18:00 – 22:00, 매일 저녁</td><td>2–4km 도보; 영어 가이드, 일정 내 음식, 생수 포함; 추가 주문과 팁 불포함</td></tr>
<tr><td>Dalat Street Food Tour – Taste of Dalat (Viator 판매)</td><td>36달러(≈940,000동)부터; 다른 페이지는 34달러</td><td>약 3시간, 17:30부터</td><td>도보, 시내에서 집합; 음료·맥주 별도; Viator 리뷰 257개 평점 5.0 (정리 사이트, 2025년 10월)</td></tr>
<tr><td>Night Food Tasting &amp; Sightseeing by Scooter (Klook)</td><td>31.65달러 (≈820,000동)</td><td>4시간</td><td>스쿠터 뒷좌석 탑승, 음료 포함 5가지 이상 음식, 언덕에서 야경 감상; 리뷰 32개 평점 5.0</td></tr>
<tr><td>Street Food Tasting by Motorbike – Hoi An Express (Musement)</td><td>페이지에 요금 미표시</td><td>3.5시간</td><td>시내 호텔 픽업·샌딩, 보험, 생수; 성인 최소 2명; 24시간 전까지 무료 취소</td></tr>
<tr><td>“Ăn Hết Đà Lạt” – Hoa Da Lat Travel (업체 페이지)</td><td>맞춤 패키지 400,000동; 하루 종일 패키지 1인 750,000동과 950,000동 표기</td><td>06:00 – 약 22:00</td><td>아침, 점심, 오후 간식, 저녁, 야시장; 시내 호텔 픽업 (공항·버스터미널은 추가 요금); 세금·수수료 불포함 – 차량 포함 여부 확인</td></tr>
</tbody></table></div>
<p><strong>요금을 제대로 비교하려면:</strong> 도보 투어는 차량과 기사 비용이 없어서 오토바이 투어보다 저렴합니다. 비교할 때 음식 수(보통 5–7가지), 음료 포함 여부, 호텔 픽업 여부, 그룹 인원, 1인 참가 추가 요금(한 페이지는 10달러로 표기)을 물어보세요. 해외 사이트에서 파는 투어는 업체에 직접 예약하는 것보다 대체로 비쌉니다.</p>

<h2 id="t3">저녁 푸드 투어는 어떻게 진행되나</h2>
<ol><li><strong>약 17:30–18:00</strong> 시내에서 가이드와 만납니다 (오토바이 투어는 호텔 픽업).</li>
<li><strong>5–7곳 방문</strong>, 한 곳당 15–30분: 가족 운영 식당, 비탈길 노점, 여행자가 혼자 찾기 어려운 작은 골목. 가이드가 주문하고 먹는 법과 음식의 유래를 알려 줍니다.</li>
<li><strong>식당 사이는 걸어서</strong> 비탈진 거리를 이동합니다 – 달랏은 언덕이 많아 도보 투어는 소화에 좋고, 오토바이 투어는 보통 불이 켜진 도시를 내려다보는 언덕에 들릅니다.</li>
<li><strong>약 21:00–22:00 마무리</strong> – 디저트나 따뜻한 두유 한 잔으로 끝나며, {k('cho-dem-da-lat', '달랏 야시장')} 근처라 계속 산책할 수 있습니다.</li></ol>
<p>메뉴와 식당은 날짜와 가이드에 따라 바뀝니다 – 업체들이 모두 명시하는 부분이며 고정 일정이 아닙니다.</p>

<h2 id="t4">달랏 푸드 투어에서 먹는 음식</h2>
<p>투어 설명과 후기에 가장 많이 나오는 음식:</p>
<ul><li><strong>반짱느엉</strong>(구운 라이스페이퍼) – “달랏 피자”, 거의 모든 투어에 나옵니다.</li>
<li><strong>반깐</strong>(작은 쌀가루 전) – 미트볼 국물이나 느억맘에 찍어 먹습니다.</li>
<li><strong>반미 씨우마이</strong> – 뜨거운 미트볼 한 그릇에 빵을 찍어 먹는 아침 메뉴지만 저녁 투어에서도 자주 들릅니다.</li>
<li><strong>반으엇 롱가</strong>(닭 내장을 곁들인 쌀국수 말이), <strong>넴느엉</strong>(돼지고기 구이 소시지), <strong>반베오</strong>; 오리 카레, 찹쌀밥(쏘이)을 더하는 투어도 있습니다.</li>
<li><strong>아보카도 아이스크림</strong>, <strong>쩨</strong>(디저트 수프), <strong>따뜻한 두유</strong>(녹두, 땅콩, 옥수수, 참깨 맛)와 빵.</li>
<li>오토바이 투어나 “도전” 투어에서는 홋빗론(부화 직전 오리알)과 소금 커피를 맛보기도 합니다.</li></ul>
<p>음식별 자세한 정보와 먹기 좋은 시간: {k('an-gi-o-da-lat', '달랏 음식 총정리')}; 선물용: {k('dac-san-da-lat-lam-qua', '달랏 특산품 선물')}.</p>

<h2 id="t5">도보 vs 오토바이</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>도보 푸드 투어</th><th>오토바이 푸드 투어</th></tr></thead><tbody>
<tr><td>요금</td><td>더 저렴 (약 25–36달러)</td><td>조금 더 비쌈 (약 32달러부터), 보통 호텔 픽업 포함</td></tr>
<tr><td>범위</td><td>시내, 달랏 시장 주변과 근처 골목</td><td>더 넓음, 야경 명소 추가</td></tr>
<tr><td>추천 대상</td><td>거리 산책을 좋아하는 사람, 큰 아이가 있는 그룹</td><td>언덕 오르기가 부담스럽고 더 많은 곳을 보고 싶은 사람</td></tr>
<tr><td>주의</td><td>편한 신발 – 거리가 가파름</td><td>따뜻하게 입고 업체가 주는 헬멧 착용; 달랏의 밤은 춥고 비가 올 수 있음</td></tr>
</tbody></table></div>

<h2 id="t6">혼자 하는 달랏 1일 푸드 투어</h2>
<p>투어 없이도 맛있게 먹을 수 있습니다 – 어떤 음식을 언제 먹는지만 알면 됩니다. 아래 일정은 Dat Viet Tour가 소개한 식당(2026년 3월, 주소 포함)을 바탕으로 했으며, 영업시간이 가게마다 다르니 가기 전에 구글 지도에서 확인하세요:</p>
<ul><li><strong>아침:</strong> 반깐 (Bánh căn Nhà Chung – 냐쭝 거리 1번지), 반깐 봇록(타피오카 면 국수; Xuân An – 냐쭝 15b), 미꽝 (Mì Quảng Cô Ba – 호앙반투 4/2) 또는 반미 씨우마이.</li>
<li><strong>점심:</strong> 분보후에, 반베오, 반록 (Ẩm thực Huế Chú Hồ – 리뜨쫑 60) 또는 소고기 전골 (Lẩu bò Phan Rang – 호앙반투 1B).</li>
<li><strong>오후:</strong> 반짱느엉, 쌉쌉, 요거트, 아보카도 아이스크림, 도넛 (Donut Quấn Quýt – 응우옌반쪼이 172/3).</li>
<li><strong>저녁:</strong> 닭고기 라에 잎 전골(러우가 라에), 철갑상어 전골, 넴느엉 또는 구이; 채식은 Chay Station (르엉테빈 15번 골목).</li>
<li><strong>늦은 밤:</strong> {k('cho-dem-da-lat', '야시장')} 산책과 따뜻한 두유 한 잔.</li></ul>
<p>하루 비용은 음식 수에 따라 <strong>1인 약 300,000–500,000동</strong>입니다. 시내에서 먼 곳은 {k('thue-xe-may-da-lat', '오토바이 렌트')}나 {k('taxi-da-lat', '택시')}를 이용하고, 시장 주변에서는 인도를 막지 않게 주차하세요.</p>

<h2 id="t7">채식, 알레르기, 어린이</h2>
<ul><li><strong>채식·알레르기:</strong> 투어 음식에는 보통 돼지고기, 해산물, 달걀이 들어가고 같은 그릴에서 조리합니다 – 한 업체는 이를 명시하고 있습니다. 예약 전에 알려서 음식을 바꾸거나, 맞출 수 없으면 거절할 수 있게 하세요.</li>
<li><strong>어린이:</strong> 업체마다 정책이 다르고 많은 페이지에 나와 있지 않습니다. 도보 투어는 언덕길 2–4km를 걸을 수 있는 큰 아이에게 맞고, 오토바이 투어는 아이 좌석과 헬멧을 꼼꼼히 물어보세요.</li>
<li><strong>위가 약하다면:</strong> 가이드에게 말해 낯선 음식(내장, 홋빗론)을 빼고 적은 양으로 달라고 하세요.</li></ul>

<h2 id="t8">달랏 푸드 투어 팁</h2>
<ul><li><strong>저녁을 먼저 먹지 마세요</strong> – 5–7가지를 합치면 한 끼 식사가 됩니다.</li>
<li><strong>따뜻하게 입기:</strong> 달랏의 저녁은 춥고, 특히 {k('da-lat-thang-12', '12월')}–{k('da-lat-thang-2', '2월')}에 그렇습니다; 우기(약 5–10월)에는 얇은 우비를 챙기세요.</li>
<li><strong>편하고 잘 미끄러지지 않는 신발:</strong> 거리가 가파르고 계단 구간도 있습니다.</li>
<li><strong>잔돈 현금</strong>을 추가 주문과 팁(선택)용으로 준비하세요.</li>
<li><strong>업체 고르기:</strong> 구글 지도에 최근 리뷰가 많은 곳을 고르고 “최신순” 리뷰를 읽으세요; 보증금을 보내기 전에 요금에 무엇이 포함되는지 정확히 물어보세요.</li>
<li><strong>외국인 여행자:</strong> 위 표의 저녁 투어들은 영어 가이드가 있습니다.</li></ul>

<h2 id="t9">달랏 푸드 투어 업체</h2>
<p>아래 목록은 업체 공식 웹사이트나 구글 지도 페이지(Wanderlog 경유)에서 가져왔습니다 – 예약 전에 전화로 일정, 요금, 음식을 물어보세요:</p>
''' + table('ko') + f'''
<p class="note">LaDo는 각 업체의 구글 지도 평점을 직접 확인하지 않았습니다 (Taste of Dalat 제외, Wanderlog 경유 구글 데이터). 예약 전에 <a href="{MAP}" target="_blank" rel="noopener">구글 지도</a>에서 업체 이름을 검색해 최신 리뷰를 확인하세요. 정보가 틀렸거나 업체가 수정을 원하면 <a href="{FB}" rel="noopener" target="_blank">LaDo Travel 팬페이지</a>로 메시지를 보내 주세요.</p>
<p>더 찾으려면 구글 지도에서 “food tour Đà Lạt” 또는 “street food tour Dalat”를 검색하고 최근 리뷰가 많은 곳을 고르세요.</p>
'''

ko_faq = [
    ('달랏 푸드 투어는 얼마인가요?', '업체 페이지와 예약 사이트(2026년 11–12월) 기준: 저녁 도보 푸드 투어 1인 약 25–36달러(≈650,000–940,000동), 오토바이 투어 약 32달러(≈820,000동); 한 현지 업체는 하루 종일 맞춤 패키지 400,000동, 하루 종일 패키지 1인 750,000–950,000동으로 안내합니다.'),
    ('달랏 푸드 투어에서는 무엇을 먹나요?', '보통 반짱느엉, 반깐, 반미 씨우마이, 반으엇 롱가, 넴느엉, 반베오, 아보카도 아이스크림, 쩨, 따뜻한 두유가 나오며, 오리 카레, 찹쌀밥, 홋빗론, 소금 커피를 더하는 투어도 있습니다. 메뉴는 날마다 바뀝니다.'),
    ('혼자 하는 달랏 1일 푸드 투어 비용은?', '먹는 음식 수에 따라 1인 약 300,000–500,000동입니다 (Dat Viet Tour, 2026년 3월). 교통비는 별도입니다.'),
    ('달랏 푸드 투어는 도보와 오토바이 중 어느 쪽이 좋나요?', '도보는 더 저렴하고 시내 산책을 좋아하는 사람에게 맞습니다(2–4km, 언덕 많음). 오토바이는 더 멀리 가고 야경 명소에 들르며 보통 호텔 픽업이 포함되지만 조금 더 비쌉니다.'),
    ('달랏 푸드 투어는 몇 시에 시작하나요?', '저녁 투어는 보통 약 17:30–18:00에 시작해 21:00–22:00쯤 끝나고, 하루 종일 푸드 투어는 아침 6:00에 시작합니다.'),
    ('채식주의자도 달랏 푸드 투어에 참가할 수 있나요?', '미리 알리면 가능합니다. 투어 음식에는 보통 돼지고기, 해산물, 달걀이 들어가고 같은 그릴에서 조리하므로 업체가 음식을 바꿔야 합니다. 혼자 다닌다면 달랏에는 채식 식당이 많으며, 예를 들어 Chay Station(르엉테빈 15번 골목)이 있습니다.'),
    ('달랏 푸드 투어는 미리 예약해야 하나요?', '1–2일 전에 예약하고 주말·명절에는 더 일찍 하세요. 성인 최소 2명이 필요한 투어도 있고, 1인 참가 시 추가 요금을 받는 곳도 있습니다.'),
    ('외국인을 위한 달랏 푸드 투어가 있나요?', '있습니다. 이 글의 저녁 도보·오토바이 투어는 영어 가이드가 있으며 업체 페이지나 Viator, Klook 같은 사이트에서 예약할 수 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '2026년 푸드 투어 요금'), ('t3', '저녁 푸드 투어 진행 방식'), ('t4', '먹는 음식'),
          ('t5', '도보 vs 오토바이'), ('t6', '혼자 하는 1일 푸드 투어'), ('t7', '채식, 알레르기, 어린이'),
          ('t8', '팁'), ('t9', '푸드 투어 업체')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('an-gi-o-da-lat', '달랏 음식 총정리'),
           ('dac-san-da-lat-lam-qua', '달랏 특산품 선물'), ('tour-mao-hiem-da-lat', '달랏 어드벤처 투어'),
           ('tour-san-may-da-lat', '달랏 운해 투어')]
ko_src = list(zip(SRC, [
    'Rew Rew Adventures – 달랏 저녁 도보 푸드 투어 (요금, 시간, 포함 사항, 핫라인; 영어)',
    'Hoa Da Lat Travel – “Ăn Hết Đà Lạt” 푸드 투어 (요금, 일정, 핫라인; 베트남어)',
    'Klook – 달랏 스쿠터 야간 푸드 & 관광 투어',
    'Musement – 달랏 오토바이 길거리 음식 투어 (영어)',
    'Travelers Universe – Dalat Street Food Tour (Viator 요금, 시간, 리뷰 수; 2025년 10월, 영어)',
    'Wanderlog – Dalat Food Tour Adventure – Taste of Dalat (구글 지도 데이터)',
    'Dat Viet Tour – 2026 달랏 푸드 투어 (식당, 주소, 비용; 2026년 3월 19일, 베트남어)',
    'Grantourismo – Dalat Street Food Tour (음식, 방문지; 영어)']))

make('ko', SLUG, DATE,
     '달랏 푸드 투어 2026: 야간 길거리 음식 투어 요금, 메뉴, 혼자 가기 | LaDo',
     '달랏 푸드 투어 2026 – 저녁 도보·오토바이 길거리 음식 투어 요금, 먹는 음식, 혼자 하는 1일 푸드 투어와 업체 목록',
     '2026년 달랏 푸드 투어: 저녁 도보 투어 1인 약 25–36달러(≈650,000–940,000동), 오토바이 약 32달러, 하루 종일 투어 400,000동부터; 먹는 음식, 도보 vs 오토바이, 약 300,000–500,000동으로 혼자 하는 1일 푸드 투어, 채식 팁과 업체 목록.',
     '<strong>달랏 푸드 투어</strong>는 현지인이 안내하는 먹방 나들이입니다: 보통 이른 저녁에 시작해 걸어서 또는 오토바이 뒷좌석에 타고 작은 식당 5–7곳을 돌며 반짱느엉(구운 라이스페이퍼), 반깐, 반미 씨우마이, 아보카도 아이스크림, 따뜻한 두유 등을 맛보고 음식마다 얽힌 이야기를 듣습니다. 업체 페이지와 예약 사이트(2026년 11–12월 확인)에 따르면 저녁 도보 투어는 <strong>1인 약 25–36달러</strong>(≈650,000–940,000동), 오토바이 투어는 <strong>약 32달러</strong>이며, 추천 일정대로 혼자 먹으러 다니면 <strong>1인 하루 약 300,000–500,000동</strong>이 듭니다. 이 글에서는 요금을 비교하고, 푸드 투어 진행 방식, 혼자 하는 일정, 직접 연락할 수 있는 업체 목록을 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '저녁 도보 푸드 투어 1인 약 25–36달러, 오토바이 약 32달러; 먹는 음식, 도보 vs 오토바이, 혼자 하는 1일 푸드 투어, 업체 연락처.'))

from builder import check_links
print('broken:', check_links())
