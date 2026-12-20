"""Bản tiếng Anh + tiếng Hàn của /blog/tour-da-lat-3-ngay-2-dem/ (dịch từ bài tiếng Việt đã kiểm chứng 19/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TOUR[:3]); chỉ dịch mô tả và khu vực.
Hàm table(), L() chép từ gen_lang_tour1ngay.py (không import để tránh chạy lại tệp đó)."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

SLUG = 'tour-da-lat-3-ngay-2-dem'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text, anchor=''):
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
    },
    'ko': {
        'Thuê xe du lịch Đà Lạt – Lá Phong Travel': '달랏 1일 투어, 운해 투어, 공항 픽업',
        'Xe Dịch Vụ Đà Lạt – Sang A Còng': '원하는 코스로 다니는 기사 포함 전용 차량, 4–16인승',
        'Cho Thuê Xe Ô Tô Tự Lái Đà Lạt – Thiên An': '일정을 직접 짜는 단체용 기사 포함 또는 셀프 드라이브 차량',
    },
}
HEAD = {'en': ('Business', 'Area', 'Contact', 'Google Maps'), 'ko': ('업체', '지역', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each business\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Ask for the full price, surcharges and what is included before booking. '
           'Phone numbers are Vietnamese; most businesses also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 업체의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '예약 전에 총액, 추가 요금, 포함 내역을 꼭 물어보세요. '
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




MAP = 'https://www.google.com/maps/search/?api=1&query=tour+du+l%E1%BB%8Bch+%C4%90%C3%A0+L%E1%BA%A1t+L%C3%A2m+%C4%90%E1%BB%93ng'
SRC = [
    'https://saigonstartravel.com/tour-da-lat-3-ngay-2-dem',
    'https://dulichcanhviet.com.vn/du-lich-noi-dia/tour-ghep-le-tet/tour-da-lat-3-ngay-2-dem.htm',
    'https://vietthangtravel.com/tour-da-lat-3-ngay-2-dem',
    'https://agotourist.com/tours/tour-da-lat-3-ngay-2-dem/',
    'https://lamdongtours.com/tour-da-lat/tour-sai-gon-da-lat-3-ngay-2-dem-bang-may-bay/',
    'https://datviettour.com.vn/tour-du-lich-da-lat-3-ngay-2-dem-di-ve-bang-may-bay-688',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''
<p class="tip">🧭 Part of the guide <a href="../tour-da-lat-1-ngay/index.html">One-day Da Lat tours – city tours, countryside tours, cloud hunting</a>. See also: {e('tour-san-may-da-lat', 'Da Lat cloud-hunting tours')}, {e('lich-trinh-da-lat-3-ngay-2-dem', 'a 3-day 2-night self-guided itinerary')}, {e('thue-xe-o-to-da-lat', 'car with driver')}. 📞 Need to call now? See <a href="#t10">private car and tour operators with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Shared tour by coach from Ho Chi Minh City</td><td>About 2,390,000–2,490,000 VND (2-star hotel), 2,890,000–2,990,000 VND (3-star), 3,890,000–3,990,000 VND (4-star) per adult – one operator, departures on Tuesdays and Fridays</td></tr>
<tr><td>Group tours (20–45 guests)</td><td>About 2,390,000–2,750,000 VND per person with 2–3 star hotels, priced by group size</td></tr>
<tr><td>Tour starting in Da Lat</td><td>About 2,680,000 VND per adult, 3-star hotel, pickup at Lien Khuong Airport, the intercity bus station or the centre (travel to Da Lat and VAT not included)</td></tr>
<tr><td>Fly-in tour (flights not included)</td><td>About 2,150,000–2,650,000 VND per person for the services in Da Lat; flights quoted separately by date</td></tr>
<tr><td>Time on the road (coach)</td><td>Pickup around 5:00–6:00 on day 1, back in Ho Chi Minh City around 17:00–19:00 on day 3</td></tr>
<tr><td>Usually included</td><td>Transport, 2 hotel nights, meals as listed, entry tickets, guide, travel insurance</td></tr>
<tr><td>Often extra</td><td>Jeep up Langbiang, Datanla alpine coaster, single-room supplement, VAT (depends on operator), drinks, costume rental</td></tr>
<tr><td>Find an operator near you</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 Search "tour du lịch Đà Lạt" on Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Prices in this guide come from the tour operators' own websites (listed under Sources), checked in December 2026, for comparison only. They change with the season, holidays, group size and hotel class – confirm when you book. LaDo does not sell tours and takes no commission.</p>

<h2 id="t2">Da Lat 3-day 2-night tour prices 2026</h2>
<p>The six packages LaDo looked at, grouped by how you travel:</p>
<div class="tblwrap"><table><thead><tr><th>Package (source)</th><th>Adult price</th><th>Transport, hotel</th><th>Notes</th></tr></thead><tbody>
<tr><td>Shared tour from HCMC (Saigon Star Travel)</td><td>2,390,000–3,990,000 VND</td><td>Air-conditioned coach; 2, 3 or 4-star hotel</td><td>Departs Tuesdays and Fridays; Friday price 100,000 VND higher; 8% VAT included</td></tr>
<tr><td>Tour from HCMC (Du lich Canh Viet)</td><td>2,750,000 VND</td><td>29-seat coach; 2-star hotel</td><td>Price for a group of 20; VAT not included; 400,000 VND holiday surcharge</td></tr>
<tr><td>Group tour from HCMC (Viet Thang Travel)</td><td>2,390,000–3,720,000 VND</td><td>45-seat coach; 3–5 star hotels and resorts</td><td>Price for groups of 30–45; 10% VAT not included</td></tr>
<tr><td>Tour starting in Da Lat (AGO Tourist)</td><td>2,680,000 VND</td><td>Pickup at Lien Khuong Airport, the bus station or the centre; 3-star hotel</td><td>Travel to Da Lat, dinner on day 2 and VAT not included</td></tr>
<tr><td>Fly-in tour from HCMC (Lam Dong Tours)</td><td>2,650,000 VND</td><td>Fly to Lien Khuong; 3-star hotel</td><td>Flights and VAT not included</td></tr>
<tr><td>Fly-in group tour (Dat Viet Tour)</td><td>2,150,000–2,450,000 VND</td><td>Fly; 3–4 star hotel</td><td>Price for a group of 40; flights, 10% VAT and airport transfers not included</td></tr>
</tbody></table></div>
<p><strong>Why the gap?</strong> Mostly hotel class (2-star vs 4-star is about 1.5 million VND per person at the same operator), group size, whether VAT is included and whether flights are included. Compare <em>the same hotel class and the same number of meals</em>.</p>

<h2 id="t3">3-day 2-night tours from Ho Chi Minh City by coach</h2>
<p>This is the most popular type for travellers from southern Vietnam. Example: a shared tour departing on Tuesdays and Fridays:</p>
<ul><li><strong>Pickup points:</strong> from 5:00, in turn at District 12, Tan Phu, District 1, Thu Duc and Bien Hoa (some points have motorbike parking).</li>
<li><strong>On the way:</strong> lunch on the road (Di Linh or Bao Loc), arriving in Da Lat in the afternoon of day 1.</li>
<li><strong>Day 3:</strong> leave Da Lat around 10:00–11:00, back in Ho Chi Minh City around 17:00–19:00.</li></ul>
<p>So you only really get about 1.5 days in Da Lat. For more time there, take an {e('xe-khach-sai-gon-da-lat', 'overnight sleeper bus')} to Da Lat and book a tour starting in Da Lat (below), or choose a 3-day 3-night tour with a night on the bus.</p>

<h2 id="t4">Fly-in tours and tours starting in Da Lat</h2>
<ul><li><strong>Tour starting in Da Lat (land tour):</strong> you get to Da Lat yourself; the vehicle picks you up around 6:00–8:30 on day 1 at Lien Khuong Airport, the intercity bus station or the centre, and on day 3 drops you back at the airport or bus station. Suits travellers from Hanoi or central Vietnam, or those arriving by overnight bus.</li>
<li><strong>Fly-in tours:</strong> the price on the website is usually <strong>only for the services in Da Lat</strong>; flights are quoted separately by date. One operator lists reference return fares of about 2,150,000 VND (Vietjet) to 2,750,000 VND (Vietnam Airlines) – fares change by date, so ask for the total package price.</li>
<li>Some fly-in packages <em>do not include airport transfers</em> – ask. The airport is about 30 km from the centre; see {e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat')}.</li></ul>

<h2 id="t5">Sample 3-day 2-night itinerary</h2>
<p>Put together from the packages above (each operator picks different stops, and the order changes by day):</p>
<div class="tblwrap"><table><thead><tr><th>Day</th><th>Coach tour from HCMC</th><th>Tour starting in Da Lat</th></tr></thead><tbody>
<tr><td>Day 1</td><td>Morning on the road; afternoon 1–2 stops (e.g. a pagoda in Dai Ninh, Langbiang mountain or Truc Lam Monastery); free evening at the night market</td><td>A flower garden, a puppy farm, {e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')} and Truc Lam Monastery; hotpot dinner</td></tr>
<tr><td>Day 2</td><td>A full day in Da Lat: flower gardens, an amusement park, {e('nui-langbiang-da-lat', 'Langbiang')}, Lam Vien Square; some packages include a gong show in the evening</td><td>{e('doi-che-cau-dat', 'Cau Dat tea hills')}, a persimmon garden, Linh Phuoc Pagoda, Domaine de Marie church</td></tr>
<tr><td>Day 3</td><td>Morning at {e('thac-da-lat', 'Datanla Falls')} or the Rooster Church; leave for HCMC around 10:00–11:00</td><td>Lam Vien Square, {e('ho-xuan-huong-da-lat', 'Xuan Huong Lake')}, Da Lat market; to the airport or bus station at noon</td></tr>
</tbody></table></div>
<p>Many itineraries include <strong>man-made photo parks</strong> and specialty shops. If you prefer nature (waterfalls, hills, pine forests), ask whether stops can be swapped, or follow {e('lich-trinh-da-lat-3-ngay-2-dem', 'a 3-day 2-night self-guided itinerary')}. If an itinerary still lists Elephant Falls, ask for a replacement – according to Van Hoa newspaper (July 2026), the site has been closed since 2021 (see <a href="../tour-da-lat-1-ngay/index.html">one-day Da Lat tours</a>).</p>

<h2 id="t6">What is and isn't included</h2>
<ul><li><strong>Usually included:</strong> a modern air-conditioned vehicle (transfers and sightseeing), 2 hotel nights (2–4 guests per room), 2–3 breakfasts and 4–5 main meals as listed, entry tickets for listed stops, a Vietnamese-speaking guide, bottled water, travel insurance (packages list a maximum of 40–60 million VND per person per incident).</li>
<li><strong>Usually not included:</strong> the jeep up to Langbiang peak, the Datanla alpine coaster, some sites charged separately, costume rental, café drinks, gong shows (depends on package), single-room supplement, tips, personal expenses. Many operators <strong>do not include 8–10% VAT</strong>.</li>
<li>Some packages <strong>leave out one dinner</strong> (you eat on your own) – count the meals carefully.</li></ul>

<h2 id="t7">Children's prices, surcharges and cancellation</h2>
<ul><li><strong>Children (examples):</strong> one operator – free for ages 1–4, 75% for ages 5–10, adult price from 11; another – 70% for ages 5–10; the tour starting in Da Lat charges 1,340,000 VND for children from 1 m to under 1.2 m tall (sharing the parents' bed), free under 1 m. On fly-in tours, children's airfares follow the airline.</li>
<li><strong>Single-room supplement:</strong> one operator lists 500,000 VND for the whole tour; many only say "surcharge applies" – ask when booking.</li>
<li><strong>Holidays and Tet:</strong> surcharges apply (one operator lists 400,000 VND per guest) with separate cancellation rules. Travelling at Tet? See {e('da-lat-tet-2027', 'Da Lat at Tet 2027')}.</li>
<li><strong>Cancellation (example: Canh Viet):</strong> after registering 30%; 6–10 days before 50%; 3–5 days before 70%; within 24 hours of departure 100%. Other operators post their policies on separate pages – read them before transferring money.</li></ul>

<h2 id="t8">Tour or on your own?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>3-day 2-night tour</th><th>On your own</th></tr></thead><tbody>
<tr><td>Cost</td><td>About 2.4–4 million VND per person including return transport (coach tours), hotel, most meals and tickets</td><td>Add it up yourself: sleeper bus about 250,000–450,000 VND each way, hotel, food, tickets, motorbike rental</td></tr>
<tr><td>Pros</td><td>No planning, booking or driving; suits older travellers, large groups, first-time visitors</td><td>Choose nature stops, linger where you like, no shopping stops</td></tr>
<tr><td>Cons</td><td>Many hours on the coach; fixed schedule; frequent man-made photo parks</td><td>You handle mountain roads and peak-season rooms yourself</td></tr>
</tbody></table></div>
<p>A middle way: take a bus to Da Lat yourself, book a hotel, then buy a <a href="../tour-da-lat-1-ngay/index.html">one-day tour</a> or a {e('tour-san-may-da-lat', 'cloud-hunting tour')} for the day you want a guide, and rent a <a href="../thue-xe-may-da-lat/index.html">motorbike</a> for the rest. Groups of 4–7 can hire a <a href="../thue-xe-o-to-da-lat/index.html">car with driver</a> by the day.</p>

<h2 id="t9">How to choose a 3-day 2-night tour</h2>
<ol><li><strong>Ask for the hotel name</strong> (or the list of equivalent hotels) and whether it is central.</li>
<li><strong>Count the meals and check whether VAT</strong>, flights and airport transfers are included.</li>
<li><strong>Shared tour, or only runs with a full group?</strong> A group price for 30–45 guests usually doesn't apply to 2 people.</li>
<li><strong>Where and when is pickup</strong>, and is there motorbike parking?</li>
<li><strong>Which stops are man-made photo parks and which cost extra</strong> (jeep, alpine coaster, costumes).</li>
<li><strong>Cancellation and date-change terms</strong>, especially at holidays, Tet and in the rainy season.</li>
<li><strong>Read the latest reviews</strong> on Google Maps; don't transfer the full amount in advance to an unknown personal account.</li></ol>

<h2 id="t10">Private car and tour operators in Da Lat</h2>
<p>LaDo has not yet checked the Google Maps pages of the companies selling 3-day 2-night tours in Ho Chi Minh City, so they are not listed. If you travel to Da Lat yourself and want a car and guide for 2–3 days, the local operators below have Google Maps pages with many good reviews – call and ask about multi-day itineraries and prices:</p>
''' + table('en', TOUR[:3]) + '''
<p>To find a package tour company in your own city: search Google Maps for "tour Đà Lạt 3 ngày 2 đêm" or "travel agency" plus your district, pick one with a real office and many recent reviews, and read the latest comments carefully.</p>
'''
en_faq = [
    ('How much is a 3-day 2-night Da Lat tour?', "From the operators' websites (December 2026): a shared coach tour from Ho Chi Minh City is about 2,390,000–3,990,000 VND per person depending on a 2–4 star hotel; group tours for 20–45 guests about 2,390,000–2,750,000 VND with 2–3 star hotels; a tour starting in Da Lat about 2,680,000 VND; fly-in tours about 2,150,000–2,650,000 VND, but flights are not included."),
    ('Where does a 3-day 2-night tour from Ho Chi Minh City go?', 'Day 1 on the road from early morning, with 1–2 stops in the afternoon; day 2 a full day in Da Lat (flower gardens, an amusement park, Langbiang, Lam Vien Square); day 3 a morning visit (Datanla Falls, a church), then back to Ho Chi Minh City around 17:00–19:00. Each operator picks different stops.'),
    ('Does a fly-in 3-day 2-night Da Lat tour include flights?', 'Usually not: the price on the website covers only the services in Da Lat, and flights are quoted separately by date. Some packages also exclude transfers from Lien Khuong Airport – ask for the total package price before booking.'),
    ('Is a 3-day 2-night tour or travelling on your own cheaper?', 'For 1–2 people willing to plan, take a bus and stay in budget hotels, travelling on your own is usually cheaper and more flexible. Tours suit older travellers, large groups and first-time visitors who don\'t want to book rooms or drive mountain passes.'),
    ("How are children's prices calculated?", 'Examples: one operator – free for ages 1–4, 75% for ages 5–10, adult price from 11; another – 70% for ages 5–10; the tour starting in Da Lat charges 1,340,000 VND for children from 1 m to under 1.2 m tall. Children\'s airfares follow the airline.'),
    ("What isn't included in a 3-day 2-night Da Lat tour?", 'Usually the jeep up to Langbiang peak, the Datanla alpine coaster, costume rental, drinks, single-room supplement, tips and personal expenses; many operators exclude 8–10% VAT; some packages leave out one dinner.'),
    ('How much do I lose if I cancel?', 'It depends on the operator. Example: after registering 30%, 6–10 days before 50%, 3–5 days before 70%, within 24 hours of departure 100%. Holidays and Tet usually have stricter separate rules.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', '3-day 2-night tour prices 2026'), ('t3', 'From HCMC by coach'),
          ('t4', 'Fly-in tours, tours starting in Da Lat'), ('t5', 'Sample itinerary'), ('t6', "What's included"),
          ('t7', "Children, surcharges, cancellation"), ('t8', 'Tour or on your own?'), ('t9', 'How to choose'),
          ('t10', 'Private car and tour operators')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat 3-day 2-night self-guided itinerary'),
           ('tour-san-may-da-lat', 'Da Lat cloud-hunting tours'), ('xe-khach-sai-gon-da-lat', 'Saigon – Da Lat buses'),
           ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat'), ('thue-xe-o-to-da-lat', 'Da Lat car rental: self-drive and car with driver')]
en_src = list(zip(SRC, [
    'Saigon Star Travel – Da Lat 3 days 2 nights package from HCMC (prices by hotel class, pickup points, children; Vietnamese)',
    'Du lich Canh Viet – Da Lat 3 days 2 nights tour (group price, surcharges, cancellation; Vietnamese)',
    'Viet Thang Travel – Da Lat 3 days 2 nights tour (prices by group size; Vietnamese)',
    'AGO Tourist – Da Lat 3 days 2 nights tour starting in Da Lat (Vietnamese)',
    'Lam Dong Tours – Saigon – Da Lat 3 days 2 nights fly-in tour (Vietnamese)',
    'Dat Viet Tour – Da Lat 3 days 2 nights by air (Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat 3 day 2 night tour 2026: prices, itinerary, from HCMC | LaDo',
     'Da Lat 3-day 2-night tour 2026 – prices for coach tours from Ho Chi Minh City, fly-in tours, tours starting in Da Lat, sample itinerary and tour vs. travelling on your own',
     'Da Lat 3-day 2-night tours 2026: shared coach tours from HCMC about 2,390,000–3,990,000 VND per person by hotel class; tours starting in Da Lat about 2,680,000 VND; fly-in tours about 2,150,000–2,650,000 VND excluding flights. Itinerary, inclusions, children, cancellation.',
     'A <strong>3-day 2-night Da Lat tour</strong> comes in three main types: by coach from Ho Chi Minh City (almost all of day 1 and day 3 spent on the road), flying into Lien Khuong Airport and joining a tour, '
     'or getting to Da Lat yourself and buying a tour "starting in Da Lat". Prices LaDo found on six operators\' websites (December 2026): shared coach tours from HCMC about '
     '<strong>2,390,000–3,990,000 VND per person</strong> depending on a 2–4 star hotel, tours starting in Da Lat about <strong>2,680,000 VND</strong>, fly-in tours about '
     '<strong>2,150,000–2,650,000 VND</strong> but <em>without flights</em>. This guide compares prices, a sample itinerary, inclusions, children\'s prices, cancellation and when to go on your own.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Coach tours from HCMC about 2.39–3.99 million VND per person by hotel, tours starting in Da Lat, fly-in tours without flights; itinerary, inclusions, children, cancellation.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''
<p class="tip">🧭 <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어</a> 가이드의 일부입니다. 함께 보기: {k('tour-san-may-da-lat', '달랏 운해 투어')}, {k('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 자유여행 일정')}, {k('thue-xe-o-to-da-lat', '기사 포함 차량')}. 📞 바로 연락하려면 <a href="#t10">전화번호가 있는 전용 차량·투어 업체</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>호찌민시 출발 버스 조인 투어</td><td>성인 1인 약 2,390,000–2,490,000동(2성 호텔), 2,890,000–2,990,000동(3성), 3,890,000–3,990,000동(4성) – 한 업체, 화·금요일 출발</td></tr>
<tr><td>단체 투어(20–45명)</td><td>2–3성 호텔 기준 1인 약 2,390,000–2,750,000동, 인원에 따라 요금이 다름</td></tr>
<tr><td>달랏 출발 투어</td><td>성인 1인 약 2,680,000동, 3성 호텔, 리엔크엉 공항·시외버스터미널·시내에서 픽업(달랏까지 교통비, 부가세 불포함)</td></tr>
<tr><td>항공 투어(항공권 불포함)</td><td>달랏 현지 서비스만 1인 약 2,150,000–2,650,000동; 항공권은 날짜별로 따로 견적</td></tr>
<tr><td>이동 시간(버스)</td><td>1일차 약 5:00–6:00 픽업, 3일차 약 17:00–19:00 호찌민시 도착</td></tr>
<tr><td>보통 포함</td><td>차량, 호텔 2박, 일정표상의 식사, 입장권, 가이드, 여행자 보험</td></tr>
<tr><td>추가 비용이 자주 드는 것</td><td>랑비앙 지프, 다딴라 알파인 코스터, 1인실 추가 요금, 부가세(업체별), 음료, 의상 대여</td></tr>
<tr><td>가까운 업체 찾기</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도에서 “tour du lịch Đà Lạt” 검색</a></td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 각 투어 업체 홈페이지(참고 자료에 표시)에서 2026년 12월에 확인한 것으로, 비교용입니다. 시즌, 연휴·뗏(설), 인원, 호텔 등급에 따라 바뀌니 예약할 때 다시 확인하세요. LaDo는 투어를 판매하지 않으며 수수료도 받지 않습니다.</p>

<h2 id="t2">달랏 2박 3일 투어 요금 2026</h2>
<p>LaDo가 살펴본 6개 상품을 이동 방법별로 정리했습니다:</p>
<div class="tblwrap"><table><thead><tr><th>상품(출처)</th><th>성인 요금</th><th>이동, 호텔</th><th>비고</th></tr></thead><tbody>
<tr><td>호찌민시 출발 조인 투어(Saigon Star Travel)</td><td>2,390,000–3,990,000동</td><td>에어컨 관광버스; 2·3·4성 호텔</td><td>화·금요일 출발; 금요일은 100,000동 비쌈; 부가세 8% 포함</td></tr>
<tr><td>호찌민시 출발 투어(Du lich Canh Viet)</td><td>2,750,000동</td><td>29인승 버스; 2성 호텔</td><td>20명 단체 기준; 부가세 불포함; 연휴 추가 400,000동</td></tr>
<tr><td>호찌민시 출발 단체 투어(Viet Thang Travel)</td><td>2,390,000–3,720,000동</td><td>45인승 버스; 3–5성 호텔·리조트</td><td>30–45명 단체 기준; 부가세 10% 불포함</td></tr>
<tr><td>달랏 출발 투어(AGO Tourist)</td><td>2,680,000동</td><td>리엔크엉 공항, 버스터미널 또는 시내 픽업; 3성 호텔</td><td>달랏까지 교통비, 2일차 저녁, 부가세 불포함</td></tr>
<tr><td>호찌민시 출발 항공 투어(Lam Dong Tours)</td><td>2,650,000동</td><td>리엔크엉 공항까지 비행기; 3성 호텔</td><td>항공권, 부가세 불포함</td></tr>
<tr><td>항공 단체 투어(Dat Viet Tour)</td><td>2,150,000–2,450,000동</td><td>비행기; 3–4성 호텔</td><td>40명 단체 기준; 항공권, 부가세 10%, 공항 픽업 불포함</td></tr>
</tbody></table></div>
<p><strong>왜 차이가 날까요?</strong> 주로 호텔 등급(같은 업체에서 2성과 4성은 1인 약 150만 동 차이), 인원, 부가세 포함 여부, 항공권 포함 여부 때문입니다. <em>같은 호텔 등급, 같은 식사 횟수</em>로 비교하세요.</p>

<h2 id="t3">호찌민시 출발 버스 2박 3일 투어</h2>
<p>베트남 남부 여행자에게 가장 흔한 형태입니다. 예: 화·금요일 출발 조인 투어</p>
<ul><li><strong>픽업 장소:</strong> 5:00부터 12군, 떤푸, 1군, 투득, 비엔호아 순서로 픽업(일부 장소는 오토바이 보관 가능).</li>
<li><strong>이동 중:</strong> 길에서 점심(디린 또는 바오록), 1일차 오후 달랏 도착.</li>
<li><strong>3일차:</strong> 약 10:00–11:00 달랏 출발, 약 17:00–19:00 호찌민시 도착.</li></ul>
<p>즉 실제로 달랏에서 보내는 시간은 약 1.5일뿐입니다. 더 오래 머물고 싶다면 {k('xe-khach-sai-gon-da-lat', '야간 침대버스')}로 달랏에 가서 달랏 출발 투어(아래)를 예약하거나, 버스에서 하룻밤을 자는 3박 3일 투어를 고르세요.</p>

<h2 id="t4">항공 투어와 달랏 출발 투어</h2>
<ul><li><strong>달랏 출발 투어(랜드 투어):</strong> 달랏까지는 직접 가고, 1일차 약 6:00–8:30에 리엔크엉 공항·시외버스터미널·시내에서 픽업, 3일차에 공항이나 터미널로 데려다줍니다. 하노이·중부에서 오거나 야간버스로 오는 여행자에게 맞습니다.</li>
<li><strong>항공 투어:</strong> 홈페이지 요금은 보통 <strong>달랏 현지 서비스만</strong>이고, 항공권은 날짜별로 따로 견적합니다. 한 업체는 왕복 항공권 참고가를 약 2,150,000동(비엣젯)–2,750,000동(베트남항공)으로 적었지만 날짜마다 바뀌니 패키지 총액을 물어보세요.</li>
<li>일부 항공 투어는 <em>공항 픽업이 포함되지 않습니다</em> – 꼭 확인하세요. 공항은 시내에서 약 30km 떨어져 있습니다. {k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 시내 가는 법')} 참고.</li></ul>

<h2 id="t5">2박 3일 예시 일정</h2>
<p>위 상품들을 종합했습니다(업체마다 방문지가 다르고, 날짜별 순서도 바뀝니다):</p>
<div class="tblwrap"><table><thead><tr><th>일차</th><th>호찌민시 출발 버스 투어</th><th>달랏 출발 투어</th></tr></thead><tbody>
<tr><td>1일차</td><td>오전 이동; 오후 1–2곳(예: 다이닌의 사찰, 랑비앙 산 또는 쭉람 선원); 저녁 야시장 자유 시간</td><td>꽃 정원, 강아지 농장, {k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')}와 쭉람 선원; 저녁 샤부샤부</td></tr>
<tr><td>2일차</td><td>하루 종일 달랏: 꽃 정원, 놀이공원, {k('nui-langbiang-da-lat', '랑비앙')}, 람비엔 광장; 일부 상품은 저녁에 공(징) 공연</td><td>{k('doi-che-cau-dat', '꺼우닷 차밭')}, 감 농장, 린프억 사원, 도멘 드 마리 성당</td></tr>
<tr><td>3일차</td><td>오전 {k('thac-da-lat', '다딴라 폭포')} 또는 수탉 성당; 약 10:00–11:00 호찌민시로 출발</td><td>람비엔 광장, {k('ho-xuan-huong-da-lat', '쑤언흐엉 호수')}, 달랏 시장; 점심 무렵 공항·터미널로</td></tr>
</tbody></table></div>
<p>많은 일정에 <strong>인공 포토존</strong>과 특산품 상점이 들어 있습니다. 자연(폭포, 언덕, 소나무 숲)을 좋아한다면 방문지를 바꿀 수 있는지 묻거나, {k('lich-trinh-da-lat-3-ngay-2-dem', '2박 3일 자유여행 일정')}을 따라가 보세요. 일정에 아직 코끼리 폭포(Elephant Falls)가 있다면 대체 장소를 물어보세요 – 반호아 신문(2026년 7월)에 따르면 이곳은 2021년부터 운영이 중단되었습니다(<a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a> 참고).</p>

<h2 id="t6">포함·불포함 사항</h2>
<ul><li><strong>보통 포함:</strong> 에어컨 신형 차량(픽업·관광), 호텔 2박(1실 2–4명), 일정표상의 조식 2–3회와 식사 4–5회, 일정 내 입장권, 베트남어 가이드, 생수, 여행자 보험(상품별로 1인 1건당 최대 4,000만–6,000만 동).</li>
<li><strong>보통 불포함:</strong> 랑비앙 정상 지프, 다딴라 알파인 코스터, 별도 요금 관광지, 의상 대여, 카페 음료, 공 공연(상품별), 1인실 추가 요금, 팁, 개인 경비. 많은 업체가 <strong>부가세 8–10%를 포함하지 않습니다</strong>.</li>
<li><strong>저녁 한 끼가 빠진</strong> 상품도 있습니다(직접 식사) – 식사 횟수를 꼼꼼히 보세요.</li></ul>

<h2 id="t7">어린이 요금, 추가 요금, 취소 규정</h2>
<ul><li><strong>어린이(예시):</strong> 한 업체는 1–4세 무료, 5–10세 75%, 11세부터 성인 요금; 다른 업체는 5–10세 70%; 달랏 출발 투어는 키 1m 이상 1.2m 미만(부모와 같은 침대) 1,340,000동, 1m 미만 무료. 항공 투어의 어린이 항공권은 항공사 규정을 따릅니다.</li>
<li><strong>1인실 추가 요금:</strong> 한 업체는 전체 일정 500,000동; 많은 업체가 “추가 요금 있음”만 적으니 예약할 때 물어보세요.</li>
<li><strong>연휴·뗏:</strong> 추가 요금(한 업체는 1인 400,000동)과 별도 취소 규정이 있습니다. 뗏에 간다면 {k('da-lat-tet-2027', '달랏 뗏 2027')} 참고.</li>
<li><strong>투어 취소(예: Canh Viet):</strong> 신청 후 30%; 6–10일 전 50%; 3–5일 전 70%; 출발 24시간 이내 100%. 다른 업체는 별도 페이지에 규정을 올려 두니 송금 전에 읽어 보세요.</li></ul>

<h2 id="t8">투어 vs 자유여행</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>2박 3일 투어</th><th>자유여행</th></tr></thead><tbody>
<tr><td>비용</td><td>1인 약 240만–400만 동, 왕복 교통(버스 투어), 호텔, 대부분의 식사, 입장권 포함</td><td>직접 합산: 침대버스 편도 약 250,000–450,000동, 호텔, 식비, 입장권, 오토바이 렌트</td></tr>
<tr><td>장점</td><td>일정 짜기·숙소 예약·운전 불필요; 어르신, 대규모 일행, 첫 방문자에게 적합</td><td>자연 명소 선택, 마음에 드는 곳에 오래 머묾, 쇼핑 경유 없음</td></tr>
<tr><td>단점</td><td>버스에서 보내는 시간이 김; 고정 일정; 인공 포토존이 잦음</td><td>고갯길, 성수기 숙소를 직접 해결해야 함</td></tr>
</tbody></table></div>
<p>중간 방법: 버스로 달랏까지 직접 가서 호텔을 예약하고, 가이드가 필요한 날에는 <a href="../tour-da-lat-1-ngay/index.html">1일 투어</a>나 {k('tour-san-may-da-lat', '운해 투어')}를, 나머지 날에는 <a href="../thue-xe-may-da-lat/index.html">오토바이</a>를 빌리세요. 4–7명 일행은 <a href="../thue-xe-o-to-da-lat/index.html">기사 포함 차량</a>을 하루 단위로 빌릴 수 있습니다.</p>

<h2 id="t9">2박 3일 투어 고르는 법</h2>
<ol><li><strong>호텔 이름</strong>(또는 동급 호텔 목록)과 시내에 있는지 물어보세요.</li>
<li><strong>식사 횟수를 세고, 부가세</strong>·항공권·공항 픽업 포함 여부를 확인하세요.</li>
<li><strong>조인 투어인지, 단체가 차야만 출발하는지</strong>: 30–45명 단체 요금은 보통 2명에게 적용되지 않습니다.</li>
<li><strong>픽업 장소와 시간</strong>, 오토바이 보관이 가능한지.</li>
<li><strong>어디가 인공 포토존이고 어디가 추가 요금인지</strong>(지프, 알파인 코스터, 의상).</li>
<li><strong>취소·날짜 변경 조건</strong>, 특히 연휴·뗏과 우기.</li>
<li><strong>구글 지도의 최신 리뷰</strong>를 확인하고, 모르는 개인 계좌로 전액을 미리 보내지 마세요.</li></ol>

<h2 id="t10">달랏의 전용 차량·투어 업체</h2>
<p>LaDo는 호찌민시에서 2박 3일 투어를 파는 회사들의 구글 지도 페이지를 아직 확인하지 못해 목록에 넣지 않았습니다. 달랏까지 직접 와서 2–3일 동안 차량과 안내가 필요하다면, 아래 현지 업체들은 구글 지도에 좋은 리뷰가 많습니다 – 전화로 여러 날 일정과 요금을 물어보세요:</p>
''' + table('ko', TOUR[:3]) + '''
<p>살고 있는 도시에서 패키지 투어 회사를 찾으려면 구글 지도에서 “tour Đà Lạt 3 ngày 2 đêm” 또는 “여행사”와 지역 이름을 검색해, 실제 사무실이 있고 최근 리뷰가 많은 곳을 고른 뒤 최신 후기를 꼼꼼히 읽어 보세요.</p>
'''
ko_faq = [
    ('달랏 2박 3일 투어는 얼마인가요?', '업체 홈페이지 기준(2026년 12월): 호찌민시 출발 버스 조인 투어는 2–4성 호텔에 따라 1인 약 2,390,000–3,990,000동; 20–45명 단체 투어는 2–3성 호텔 기준 약 2,390,000–2,750,000동; 달랏 출발 투어 약 2,680,000동; 항공 투어 약 2,150,000–2,650,000동이지만 항공권은 불포함입니다.'),
    ('호찌민시 출발 2박 3일 투어는 어디를 가나요?', '1일차 이른 아침부터 이동, 오후 1–2곳 방문; 2일차 하루 종일 달랏(꽃 정원, 놀이공원, 랑비앙, 람비엔 광장); 3일차 오전 관광(다딴라 폭포, 성당) 후 약 17:00–19:00 호찌민시 도착. 업체마다 방문지가 다릅니다.'),
    ('항공 2박 3일 투어에 항공권이 포함되나요?', '보통 아닙니다: 홈페이지 요금은 달랏 현지 서비스만이고 항공권은 날짜별로 따로 견적합니다. 리엔크엉 공항 픽업이 빠진 상품도 있으니 예약 전에 패키지 총액을 물어보세요.'),
    ('2박 3일 투어와 자유여행 중 어느 쪽이 저렴한가요?', '1–2명이 직접 일정을 짜고 버스와 저렴한 호텔을 이용한다면 보통 자유여행이 더 싸고 자유롭습니다. 투어는 어르신, 대규모 일행, 숙소 예약이나 고갯길 운전을 원하지 않는 첫 방문자에게 맞습니다.'),
    ('어린이 요금은 어떻게 계산하나요?', '예: 한 업체는 1–4세 무료, 5–10세 75%, 11세부터 성인 요금; 다른 업체는 5–10세 70%; 달랏 출발 투어는 키 1m 이상 1.2m 미만 1,340,000동. 어린이 항공권은 항공사 규정을 따릅니다.'),
    ('달랏 2박 3일 투어에 포함되지 않는 것은?', '보통 랑비앙 정상 지프, 다딴라 알파인 코스터, 의상 대여, 음료, 1인실 추가 요금, 팁, 개인 경비가 불포함입니다. 많은 업체가 부가세 8–10%를 포함하지 않고, 저녁 한 끼가 빠진 상품도 있습니다.'),
    ('투어를 취소하면 얼마를 잃나요?', '업체마다 다릅니다. 예: 신청 후 30%, 6–10일 전 50%, 3–5일 전 70%, 출발 24시간 이내 100%. 연휴·뗏에는 보통 더 엄격한 별도 규정이 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '2박 3일 투어 요금 2026'), ('t3', '호찌민시 출발 버스 투어'), ('t4', '항공 투어, 달랏 출발 투어'),
          ('t5', '예시 일정'), ('t6', '포함·불포함 사항'), ('t7', '어린이 요금, 추가 요금, 취소'), ('t8', '투어 vs 자유여행'),
          ('t9', '고르는 법'), ('t10', '전용 차량·투어 업체')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 자유여행 일정'),
           ('tour-san-may-da-lat', '달랏 운해 투어'), ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스'),
           ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 시내'), ('thue-xe-o-to-da-lat', '달랏 렌터카: 셀프 드라이브와 기사 포함')]
ko_src = list(zip(SRC, [
    'Saigon Star Travel – 호찌민시 출발 달랏 2박 3일 패키지 (호텔 등급별 요금, 픽업 장소, 어린이, 베트남어)',
    'Du lich Canh Viet – 달랏 2박 3일 투어 (단체 요금, 추가 요금, 취소 규정, 베트남어)',
    'Viet Thang Travel – 달랏 2박 3일 투어 (인원별 요금, 베트남어)',
    'AGO Tourist – 달랏 출발 2박 3일 투어 (베트남어)',
    'Lam Dong Tours – 사이공 – 달랏 2박 3일 항공 투어 (베트남어)',
    'Dat Viet Tour – 항공 왕복 달랏 2박 3일 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 2박 3일 투어 2026: 요금, 일정, 호찌민 출발 | LaDo',
     '달랏 2박 3일 투어 2026 – 호찌민시 출발 버스 투어, 항공 투어, 달랏 출발 투어 요금, 예시 일정과 투어 vs 자유여행 비교',
     '2026년 달랏 2박 3일 투어: 호찌민시 출발 버스 조인 투어 1인 약 2,390,000–3,990,000동(호텔 등급별), 달랏 출발 투어 약 2,680,000동, 항공 투어 약 2,150,000–2,650,000동(항공권 불포함). 일정, 포함 사항, 어린이, 취소 규정.',
     '<strong>달랏 2박 3일 투어</strong>는 크게 세 가지입니다: 호찌민시에서 버스로 가는 투어(1일차와 3일차는 거의 이동), 리엔크엉 공항까지 비행기로 가서 합류하는 투어, '
     '달랏까지 직접 가서 “달랏 출발” 투어를 사는 방법. LaDo가 6개 업체 홈페이지에서 확인한 요금(2026년 12월): 호찌민시 출발 버스 조인 투어는 2–4성 호텔에 따라 '
     '<strong>1인 약 2,390,000–3,990,000동</strong>, 달랏 출발 투어는 약 <strong>2,680,000동</strong>, 항공 투어는 약 '
     '<strong>2,150,000–2,650,000동</strong>이지만 <em>항공권은 불포함</em>입니다. 이 글에서 요금, 예시 일정, 포함 사항, 어린이 요금, 취소 규정, 자유여행이 나은 경우를 비교합니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '호찌민 출발 버스 투어 1인 약 239만–399만 동(호텔별), 달랏 출발 투어, 항공권 불포함 항공 투어; 일정, 포함 사항, 어린이, 취소.'))

from builder import check_links
print('broken:', check_links())
