"""Bản tiếng Anh + tiếng Hàn của /blog/tour-da-lat-4-ngay-3-dem/ (dịch từ bài tiếng Việt đã kiểm chứng 20/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TOUR[:3]); chỉ dịch mô tả và khu vực.
Hàm table(), L() chép từ gen_lang_tour3ngay.py."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

SLUG = 'tour-da-lat-4-ngay-3-dem'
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
    'https://intour.vn/tour-khuyen-mai/tour-du-lich-da-lat-4-ngay-3-dem-150',
    'https://dainamtravel.com/da-lat-4-ngay-3-dem-tour-da-lat-tet-am-lich-2026-khoi-hanh-tu-tp-ho-chi-minh',
    'https://huongtientourist.com/tour-da-lat-2024-4-ngay-3-dem-moi-nhat-ct-1/',
    'https://nucuoimekong.com/tour/tour-da-lat-4-ngay-3-dem',
    'https://ilaca.vn/san-pham/tour-ghep-ghep-da-lat-4-ngay-3-dem/',
    'https://latourdalat.com/tour/tour-du-lich-da-lat-4-ngay-3-dem-339.html',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''
<p class="tip">🧭 Part of the guide <a href="../tour-da-lat-1-ngay/index.html">One-day Da Lat tours – city tours, countryside tours, cloud hunting</a>. See also: {e('tour-da-lat-3-ngay-2-dem', 'Da Lat 3-day 2-night tours')}, {e('tour-da-lat-2-ngay-1-dem', 'Da Lat 2-day 1-night tours')}, {e('tour-san-may-da-lat', 'Da Lat cloud-hunting tours')}. 📞 Need to call now? See <a href="#t10">private car and tour operators with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Shared coach tour from Ho Chi Minh City</td><td>About 2,390,000 VND (2-star) – 2,990,000 VND (3-star) – 3,990,000 VND (4-star) per person, priced for groups of 30–45; departs around 4:30 on day 1, back around 19:00 on day 4</td></tr>
<tr><td>Tour starting in Da Lat or at Lien Khuong Airport</td><td>About 2,250,000–6,090,000 VND per person depending on hotel (3–4 star), number of meals and group size; pickup in the morning or at noon on day 1, drop-off at noon on day 4</td></tr>
<tr><td>Children</td><td>Usually free under 5–6 sharing the parents' bed; about 5–10 years 50–80%; adult price from about 10–12</td></tr>
<tr><td>Often not included</td><td>VAT (except some packages), flights, the Langbiang jeep, the Datanla alpine coaster, cable car, gong show; many packages exclude dinners</td></tr>
<tr><td>Common surcharges</td><td>Single room about 800,000–1,500,000 VND; weekends, holidays and Tet</td></tr>
<tr><td>Find an operator near you</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 Search "tour du lịch Đà Lạt" on Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Prices in this guide come from the tour operators' own websites (listed under Sources), checked in December 2026, for comparison only. They change with the season, holidays, group size and hotel class – confirm when you book. LaDo does not sell tours and takes no commission.</p>

<h2 id="t2">Da Lat 4-day 3-night tour prices 2026</h2>
<p>The six packages LaDo looked at, grouped by pickup point:</p>
<div class="tblwrap"><table><thead><tr><th>Package (source)</th><th>Adult price</th><th>Pickup, hotel</th><th>Notes</th></tr></thead><tbody>
<tr><td>Shared tour from HCMC (Intour)</td><td>2,390,000–2,590,000 VND (2-star); 2,890,000–2,990,000 VND (3-star); 3,790,000–3,990,000 VND (4-star)</td><td>Meeting point in HCMC at 4:30 on day 1, back at 19:00 on day 4</td><td>Price for groups of 30–45; 7 main meals (one vegetable buffet) and breakfasts; VAT not included</td></tr>
<tr><td>Lunar New Year tour from HCMC (Dai Nam Travel)</td><td>3,090,000 VND (2-star); 3,990,000 VND (3-star)</td><td>Meeting point at 5:30 on day 1, back around 19:00 on day 4</td><td>Tet 2026 price, a reference for holiday pricing; departs on days 2–4 of Tet; dinner on day 3 on your own</td></tr>
<tr><td>Tour starting in Da Lat (Huong Tien Tourist)</td><td>3,990,000 VND (groups over 30) to 5,490,000 VND (group of 4, 7-seat car)</td><td>Meeting point or Lien Khuong Airport; 3-star hotel</td><td>6 main meals, 3 buffet breakfasts; Friday–Sunday surcharge 300,000 VND; 10% VAT not included</td></tr>
<tr><td>Shared tour from Da Lat bus station (Nu Cuoi Me Kong)</td><td>4,790,000 VND (3-star); 6,090,000 VND (4-star)</td><td>Da Lat intercity bus station 8:00–11:00 on day 1, groups from 4</td><td><strong>VAT included</strong>; 3 breakfasts, 3 lunches, no dinners</td></tr>
<tr><td>Tour starting in Da Lat (ilaca)</td><td>3,800,000 VND</td><td>3–4 star hotel; the page says pickup in central Da Lat but the itinerary says Lien Khuong Airport 8:00–11:00 – ask</td><td>3 breakfasts, 3 lunches, no dinners; VAT not included</td></tr>
<tr><td>Tour from Lien Khuong Airport (Latour Da Lat)</td><td>2,250,000 VND</td><td>Airport pickup at noon on day 1, to the airport around 11:00 on day 4; hotel near Da Lat market (star rating not stated)</td><td>7 meals as listed; parts of the page still say "3 days 2 nights" – check details before booking</td></tr>
</tbody></table></div>
<p><strong>Compare like with like:</strong> the lowest prices are usually for groups of 30–45 or 2-star hotels; for 2–4 people the price is often clearly higher (one operator lists 5,490,000 VND for a group of 4 versus 3,990,000 VND for groups over 30). Compare <em>the same hotel class, the same number of meals (dinners or not), VAT included or not, and the same group size</em>.</p>

<h2 id="t3">Tours from Ho Chi Minh City by coach</h2>
<ul><li><strong>Timing:</strong> all the packages LaDo saw leave very early (4:30–5:30) and return to HCMC around 19:00 on day 4. Days 1 and 4 are mostly on the road (about 300 km each way), usually with lunch in Bao Loc and a stop at {e('thac-pongour', 'Pongour Falls')}.</li>
<li><strong>You really get about 2.5 days in Da Lat</strong> – the same as a 3-day 2-night tour starting in Da Lat plus two travel days.</li>
<li><strong>Group pricing:</strong> the 2.39–3.99 million VND range is for large groups; ask for the price for individual travellers joining a group, and the fixed departure dates.</li>
<li>To make it less tiring: take an {e('xe-khach-sai-gon-da-lat', 'overnight sleeper bus')} yourself, arrive in Da Lat early in the morning and buy a tour starting in Da Lat; or fly to {e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport')}.</li></ul>

<h2 id="t4">Tours starting in Da Lat or at Lien Khuong Airport</h2>
<ul><li>Suits travellers flying in from Hanoi or Da Nang, or arriving by overnight bus: the vehicle picks you up at the bus station, a central meeting point or the airport in the morning or at noon on day 1, and drops you off at noon on day 4.</li>
<li><strong>Almost none include flights or bus tickets</strong>; some operators charge extra for airport or bus station transfers – ask. The airport is about 30 km from the centre.</li>
<li>Coming from Nha Trang: see {e('xe-khach-nha-trang-da-lat', 'Nha Trang – Da Lat buses')} and take an early one to make the pickup time.</li>
<li>Many packages include only breakfast and lunch – for dinner you eat on your own in the centre, see {e('an-gi-o-da-lat', 'what to eat in Da Lat')}. One package charges an extra 900,000–1,100,000 VND per day if you want the car to take you to dinner.</li></ul>

<h2 id="t5">Sample 4-day 3-night itinerary</h2>
<p>Put together from the packages above (each operator picks different stops):</p>
<div class="tblwrap"><table><thead><tr><th>Day</th><th>Coach tour from HCMC</th><th>Tour starting in Da Lat / at the airport</th></tr></thead><tbody>
<tr><td>Day 1</td><td>Depart 4:30, lunch in Bao Loc, arrive in Da Lat around 15:30; {e('thac-da-lat', 'Datanla Falls')} or Pongour; evening stroll around {e('ho-xuan-huong-da-lat', 'Xuan Huong Lake')} and the {e('cho-dem-da-lat', 'night market')}</td><td>Morning or noon pickup; Datanla Falls, Truc Lam Monastery, Lam Vien Square or {e('lang-hoa-van-thanh-da-lat', 'Van Thanh flower village')}; some packages go up {e('nui-langbiang-da-lat', 'Langbiang')} on the first afternoon</td></tr>
<tr><td>Day 2</td><td>Clay Tunnel, a strawberry garden, Domaine de Marie church, Linh Phuoc Pagoda, Langbiang (jeep at your own cost); night market in the evening</td><td>Gardens, photo farms, Domaine de Marie church; one package visits Bao Dai's Palace III, Robin Hill and the {e('vuon-hoa-thanh-pho-da-lat', 'Da Lat Flower Park')}</td></tr>
<tr><td>Day 3</td><td>Truc Lam Monastery, {e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')}, the {e('cap-treo-da-lat-thien-vien-truc-lam', 'Robin Hill cable car')}, vegetable buffet; free afternoon</td><td>{e('doi-che-cau-dat', 'Cau Dat tea hills')}, a {e('vuon-cam-tu-cau-trai-mat-da-lat', 'hydrangea garden')}, Linh Phuoc Pagoda, Crazy House; other packages visit Datanla Falls and Langbiang</td></tr>
<tr><td>Day 4</td><td>Check out at 6:30, Pongour Falls, lunch in Bao Loc, back in HCMC at 19:00</td><td>Breakfast, {e('ga-da-lat', 'Da Lat railway station')} or Da Lat market, drop-off at the bus station or airport around noon</td></tr>
</tbody></table></div>
<p>Four days is enough for both the centre and the outskirts, but many itineraries spend nearly a day at <strong>man-made photo parks</strong> and specialty shops. If you prefer nature, ask to swap in an early-morning {e('san-may-da-lat', 'cloud-hunting trip')}, {e('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park')} or {e('deo-ta-nung-da-lat', 'Ta Nung Pass')}. If an itinerary still lists <strong>Elephant Falls</strong>, ask for a replacement – according to Van Hoa newspaper (July 2026), the site has been closed since 2021 (see <a href="../tour-da-lat-1-ngay/index.html">one-day Da Lat tours</a>).</p>

<h2 id="t6">What is and isn't included</h2>
<ul><li><strong>Usually included:</strong> transport for transfers and sightseeing, 3 hotel nights (2–3 guests per room), breakfast, the main meals listed, entry tickets for listed stops, a Vietnamese-speaking guide, bottled water, travel insurance (packages list 20–40 million VND per person per incident).</li>
<li><strong>Usually not included:</strong> 10% VAT (unless stated), flights, bus tickets, the Langbiang jeep, the Datanla alpine coaster, cable car, evening gong or music shows, drinks, tips (optional), personal expenses.</li>
<li><strong>Dinners:</strong> many tours starting in Da Lat include only 3 breakfasts + 3 lunches. Add 3 dinners when comparing with packages that have 6–7 main meals.</li></ul>

<h2 id="t7">Children's prices and cancellation</h2>
<ul><li><strong>Children (examples):</strong> Intour – free under 5, 70% for ages 5 to under 10, adult price from 10; Dai Nam Travel – free under 2, 400,000 VND for ages 2–4, 70% for ages 5–9; Huong Tien Tourist – no charge for ages 6 and under, 80% for ages 6–10, adult price from 11; Nu Cuoi Me Kong – free under 5 (no own seat), 3,590,000 VND (3-star) for ages 5–10; Latour Da Lat – free under 5 or under 1 m, half price for ages 5–8.</li>
<li><strong>Surcharges:</strong> single room about 800,000–1,500,000 VND (depending on the package; some charge per night), weekends, holidays and Tet. Travelling at Tet? See {e('da-lat-tet-2027', 'Da Lat at Tet 2027')}.</li>
<li><strong>Cancellation (examples):</strong> Intour (individuals joining a group, calculated on the deposit) – 20% after registering, 50% if cancelled 7 days before, 80% 3 days before, 100% on the departure day. Huong Tien Tourist – more than 10 days before 50%, 5–10 days before 75%, within 5 days 100%. Some operators count working days only (excluding Saturdays, Sundays and holidays) – read carefully before transferring money.</li></ul>

<h2 id="t8">4-day 3-night tour or on your own?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>4-day 3-night tour</th><th>On your own</th></tr></thead><tbody>
<tr><td>Cost</td><td>About 2.4–4 million VND per person (from HCMC, large groups) or 2.25–6.1 million (starting in Da Lat), including hotel, transport, tickets and most meals</td><td>Add it up yourself: bus or flights, hotel, food, tickets for each site, <a href="../thue-xe-may-da-lat/index.html">motorbike rental</a> or {e('taxi-da-lat', 'taxis')}</td></tr>
<tr><td>Good for</td><td>Older travellers, families with small children, people who don't drive, first-time visitors</td><td>Couples and friends who can ride a motorbike, nature lovers, people who like to linger</td></tr>
<tr><td>Downsides</td><td>Fixed schedule, early starts; frequent man-made photo parks and shopping stops; tours from HCMC spend almost 2 days on the coach</td><td>You find your own way, book rooms in peak season and handle mountain roads yourself</td></tr>
</tbody></table></div>
<p>With 4 days, travelling on your own is easy: see {e('lich-trinh-da-lat', 'Da Lat itineraries')} and {e('lich-trinh-da-lat-3-ngay-2-dem', 'the 3-day 2-night itinerary')}, then add a day in the countryside. Groups of 4–7 can hire a <a href="../thue-xe-o-to-da-lat/index.html">car with driver</a> by the day and choose their own stops; for a guide on one day, add a <a href="../tour-da-lat-1-ngay/index.html">one-day tour</a> or a {e('tour-san-may-da-lat', 'cloud-hunting tour')}.</p>

<h2 id="t9">How to choose a 4-day 3-night tour</h2>
<ol><li><strong>Ask for the hotel class and name</strong>, whether it is central and includes breakfast.</li>
<li><strong>Count the main meals</strong> (dinners or not) and check whether VAT is included.</li>
<li><strong>Price for how many guests?</strong> A group price for 30–45 guests doesn't apply to 2–4 people.</li>
<li><strong>Pickup time and place, and finish time</strong> – so your bus or flight matches; is there a charge for airport pickup?</li>
<li><strong>Which stops cost extra</strong> (jeep, alpine coaster, cable car, shows) and which are man-made photo parks.</li>
<li><strong>Cancellation and date-change terms</strong>, especially at holidays, Tet and in the rainy season.</li>
<li><strong>Read the latest reviews</strong> on Google Maps; don't transfer the full amount in advance to an unknown personal account.</li></ol>

<h2 id="t10">Private car and tour operators in Da Lat</h2>
<p>If you travel to Da Lat yourself and want a car and guide for a few days, the local operators below have Google Maps pages with many good reviews – call and ask about a 4-day itinerary and prices:</p>
''' + table('en', TOUR[:3]) + '''
<p>To find a package tour company in your own city: search Google Maps for "tour Đà Lạt 4 ngày 3 đêm" or "travel agency" plus your city, pick one with a real office and many recent reviews, and read the latest comments carefully.</p>
'''
en_faq = [
    ('How much is a 4-day 3-night Da Lat tour?', "From the operators' websites (December 2026): a shared coach tour from Ho Chi Minh City is about 2,390,000–3,990,000 VND per person depending on a 2–4 star hotel (priced for groups of 30–45); a tour starting in Da Lat or at Lien Khuong Airport about 2,250,000–6,090,000 VND per person depending on hotel, meals and group size. Most exclude VAT."),
    ('How does a 4-day 3-night tour from Ho Chi Minh City work?', 'Coach packages usually leave a meeting point in HCMC at 4:30–5:30 on day 1, reach Da Lat in the afternoon and return to HCMC around 19:00 on day 4, usually stopping in Bao Loc and at Pongour Falls. You actually spend about 2.5 days in Da Lat.'),
    ('Does a 4-day 3-night Da Lat tour from Hanoi include flights?', 'None of the Lien Khuong Airport pickup packages LaDo saw include flights; the price on the website covers the services in Da Lat. Ask whether airport transfers cost extra.'),
    ('Where does a 4-day 3-night Da Lat tour go?', 'Usually Datanla Falls, Truc Lam Monastery and Tuyen Lam Lake, the Robin Hill cable car, Lam Vien Square, Domaine de Marie church, Linh Phuoc Pagoda, Cau Dat tea hills, Langbiang and the night market; tours from HCMC stop at Pongour Falls. Many packages add photo parks and specialty shops.'),
    ("How are children's prices calculated?", "It varies by operator: usually free under 5–6 sharing the parents' bed; about 5–10 years 50–80% of the adult price; adult price from about 10–12."),
    ("What isn't included in a 4-day 3-night Da Lat tour?", 'Usually 10% VAT, flights or bus tickets, the Langbiang jeep, the Datanla alpine coaster, cable car, gong show, drinks, tips and personal expenses. Many tours starting in Da Lat exclude dinners.'),
    ('For 4 days in Da Lat, tour or on your own?', "Tours suit older travellers, families with small children and people who don't drive. Couples and friends who can ride a motorbike get more flexibility and time for nature on their own; groups of 4–7 can hire a car with driver by the day."),
]
en_toc = [('t1', 'Quick facts'), ('t2', '4-day 3-night tour prices 2026'), ('t3', 'From HCMC by coach'),
          ('t4', 'Tours starting in Da Lat, at the airport'), ('t5', 'Sample itinerary'), ('t6', "What's included"),
          ('t7', "Children, cancellation"), ('t8', 'Tour or on your own?'), ('t9', 'How to choose'),
          ('t10', 'Private car and tour operators')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('tour-da-lat-3-ngay-2-dem', 'Da Lat 3-day 2-night tours'),
           ('tour-da-lat-2-ngay-1-dem', 'Da Lat 2-day 1-night tours'), ('lich-trinh-da-lat', 'Da Lat self-guided itineraries'),
           ('xe-khach-sai-gon-da-lat', 'Saigon – Da Lat buses'), ('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat')]
en_src = list(zip(SRC, [
    'Intour – Da Lat 4 days 3 nights tour (prices by hotel class, children, cancellation; Vietnamese)',
    'Dai Nam Travel – Da Lat 4 days 3 nights Lunar New Year 2026 from HCMC (Vietnamese)',
    'Huong Tien Tourist – Da Lat 4 days 3 nights tour (prices by group size, cancellation; Vietnamese)',
    'Nu Cuoi Me Kong – Da Lat 4 days 3 nights package (Vietnamese)',
    'ilaca – Da Lat 4 days 3 nights shared tour (Vietnamese)',
    'Latour Da Lat – Da Lat 4 days 3 nights tour (Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat 4 day 3 night tour 2026: prices, itinerary, vs DIY | LaDo',
     'Da Lat 4-day 3-night tour 2026 – prices for coach tours from Ho Chi Minh City, tours starting in Da Lat or at Lien Khuong Airport, sample itinerary, children and tour vs. travelling on your own',
     'Da Lat 4-day 3-night tours 2026: shared coach tours from HCMC about 2,390,000–3,990,000 VND per person by hotel class; tours starting in Da Lat or at Lien Khuong Airport about 2,250,000–6,090,000 VND. Itinerary, children, inclusions, cancellation, vs DIY.',
     'A <strong>4-day 3-night Da Lat tour</strong> is the most relaxed length to cover the centre, Tuyen Lam Lake, Cau Dat tea hills and Langbiang without rushing. '
     'Prices LaDo found on six operators\' websites (December 2026) fall into two types: <strong>shared coach tours from Ho Chi Minh City</strong> at about <strong>2,390,000–3,990,000 VND per person</strong> (2–4 star hotels, priced for large groups), '
     'and <strong>tours starting in Da Lat or at Lien Khuong Airport</strong> at about <strong>2,250,000–6,090,000 VND per person</strong> – the gap comes from hotel class, number of meals, group size and whether VAT is included. '
     'This guide compares prices, a sample itinerary, children\'s prices, inclusions and when to go on your own.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Coach tours from HCMC about 2.39–3.99 million VND per person, tours starting in Da Lat or at the airport about 2.25–6.09 million; itinerary, children, cancellation, vs DIY.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''
<p class="tip">🧭 <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어</a> 가이드의 일부입니다. 함께 보기: {k('tour-da-lat-3-ngay-2-dem', '달랏 2박 3일 투어')}, {k('tour-da-lat-2-ngay-1-dem', '달랏 1박 2일 투어')}, {k('tour-san-may-da-lat', '달랏 운해 투어')}. 📞 바로 연락하려면 <a href="#t10">전화번호가 있는 전용 차량·투어 업체</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>호찌민시 출발 버스 조인 투어</td><td>1인 약 2,390,000동(2성) – 2,990,000동(3성) – 3,990,000동(4성), 30–45명 단체 기준; 1일차 약 4:30 출발, 4일차 약 19:00 도착</td></tr>
<tr><td>달랏 또는 리엔크엉 공항 출발 투어</td><td>호텔(3–4성), 식사 횟수, 인원에 따라 1인 약 2,250,000–6,090,000동; 1일차 오전 또는 점심 픽업, 4일차 점심 무렵 샌딩</td></tr>
<tr><td>어린이</td><td>보통 부모와 같은 침대를 쓰는 5–6세 미만 무료; 약 5–10세 50–80%; 약 10–12세부터 성인 요금</td></tr>
<tr><td>보통 불포함</td><td>부가세(일부 상품 제외), 항공권, 랑비앙 지프, 다딴라 알파인 코스터, 케이블카, 공(징) 공연; 저녁 식사가 빠진 상품이 많음</td></tr>
<tr><td>자주 있는 추가 요금</td><td>1인실 약 800,000–1,500,000동; 주말, 연휴·뗏(설)</td></tr>
<tr><td>가까운 업체 찾기</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도에서 “tour du lịch Đà Lạt” 검색</a></td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 각 투어 업체 홈페이지(참고 자료에 표시)에서 2026년 12월에 확인한 것으로, 비교용입니다. 시즌, 연휴·뗏, 인원, 호텔 등급에 따라 바뀌니 예약할 때 다시 확인하세요. LaDo는 투어를 판매하지 않으며 수수료도 받지 않습니다.</p>

<h2 id="t2">달랏 3박 4일 투어 요금 2026</h2>
<p>LaDo가 살펴본 6개 상품을 픽업 장소별로 정리했습니다:</p>
<div class="tblwrap"><table><thead><tr><th>상품(출처)</th><th>성인 요금</th><th>픽업, 호텔</th><th>비고</th></tr></thead><tbody>
<tr><td>호찌민시 출발 조인 투어(Intour)</td><td>2,390,000–2,590,000동(2성); 2,890,000–2,990,000동(3성); 3,790,000–3,990,000동(4성)</td><td>1일차 4:30 호찌민시 집결, 4일차 19:00 도착</td><td>30–45명 단체 기준; 식사 7회(채소 뷔페 1회)와 조식; 부가세 불포함</td></tr>
<tr><td>호찌민시 출발 설 연휴 투어(Dai Nam Travel)</td><td>3,090,000동(2성); 3,990,000동(3성)</td><td>1일차 5:30 집결, 4일차 약 19:00 도착 예정</td><td>2026년 뗏 요금으로 연휴 요금 참고용; 뗏 2–4일째 출발; 3일차 저녁은 각자</td></tr>
<tr><td>달랏 출발 투어(Huong Tien Tourist)</td><td>3,990,000동(30명 초과 단체) – 5,490,000동(4명, 7인승 차량)</td><td>집결지 또는 리엔크엉 공항; 3성 호텔</td><td>식사 6회, 뷔페 조식 3회; 금–일요일 추가 300,000동; 부가세 10% 불포함</td></tr>
<tr><td>달랏 버스터미널 출발 조인 투어(Nu Cuoi Me Kong)</td><td>4,790,000동(3성); 6,090,000동(4성)</td><td>1일차 8:00–11:00 달랏 시외버스터미널, 4명부터</td><td><strong>부가세 포함</strong>; 조식 3회, 점심 3회, 저녁 없음</td></tr>
<tr><td>달랏 출발 투어(ilaca)</td><td>3,800,000동</td><td>3–4성 호텔; 페이지에는 달랏 시내 픽업이라고 되어 있지만 일정표에는 리엔크엉 공항 8:00–11:00 픽업 – 문의 필요</td><td>조식 3회, 점심 3회, 저녁 없음; 부가세 불포함</td></tr>
<tr><td>리엔크엉 공항 출발 투어(Latour Da Lat)</td><td>2,250,000동</td><td>1일차 점심 공항 픽업, 4일차 약 11:00 공항으로; 달랏 시장 근처 호텔(등급 표기 없음)</td><td>일정상 식사 7회; 페이지 일부에 아직 “2박 3일”이라고 적혀 있음 – 예약 전 확인</td></tr>
</tbody></table></div>
<p><strong>제대로 비교하려면:</strong> 가장 낮은 요금은 보통 30–45명 단체나 2성 호텔 기준입니다. 2–4명이면 요금이 확실히 올라가는 경우가 많습니다(한 업체는 4명 5,490,000동, 30명 초과 단체 3,990,000동). <em>같은 호텔 등급, 같은 식사 횟수(저녁 포함 여부), 부가세 포함 여부, 같은 인원</em>으로 비교하세요.</p>

<h2 id="t3">호찌민시 출발 버스 투어</h2>
<ul><li><strong>시간:</strong> LaDo가 본 상품은 모두 매우 이른 시간(4:30–5:30)에 출발해 4일차 약 19:00에 호찌민시로 돌아옵니다. 1일차와 4일차는 대부분 이동(편도 약 300km)이며, 보통 바오록에서 점심을 먹고 {k('thac-pongour', '퐁구르 폭포')}에 들릅니다.</li>
<li><strong>실제로 달랏에서 보내는 시간은 약 2.5일</strong> – 달랏 출발 2박 3일 투어에 이동 이틀을 더한 셈입니다.</li>
<li><strong>단체 요금:</strong> 239만–399만 동은 대규모 단체 기준입니다. 개인 조인 요금과 고정 출발일을 물어보세요.</li>
<li>덜 피곤하게 가려면: {k('xe-khach-sai-gon-da-lat', '야간 침대버스')}로 직접 이른 아침 달랏에 도착해 달랏 출발 투어를 사거나, {k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항')}으로 비행기를 타세요.</li></ul>

<h2 id="t4">달랏·리엔크엉 공항 출발 투어</h2>
<ul><li>하노이·다낭에서 비행기로 오거나 야간버스로 오는 여행자에게 맞습니다: 1일차 오전이나 점심에 버스터미널, 시내 집결지 또는 공항에서 픽업하고, 4일차 점심 무렵 데려다줍니다.</li>
<li><strong>거의 모든 상품에 항공권·버스표가 포함되지 않습니다</strong>. 공항·터미널 픽업을 따로 받는 업체도 있으니 물어보세요. 공항은 시내에서 약 30km 떨어져 있습니다.</li>
<li>나짱에서 온다면 {k('xe-khach-nha-trang-da-lat', '나짱 – 달랏 버스')}의 이른 편을 타야 픽업 시간에 맞출 수 있습니다.</li>
<li>많은 상품이 조식과 점심만 포함합니다 – 저녁은 시내에서 각자 드세요. {k('an-gi-o-da-lat', '달랏에서 뭘 먹을까')} 참고. 저녁 식사 때 차량을 원하면 하루 900,000–1,100,000동을 더 받는 상품도 있습니다.</li></ul>

<h2 id="t5">3박 4일 예시 일정</h2>
<p>위 상품들을 종합했습니다(업체마다 방문지가 다릅니다):</p>
<div class="tblwrap"><table><thead><tr><th>일차</th><th>호찌민시 출발 버스 투어</th><th>달랏 / 공항 출발 투어</th></tr></thead><tbody>
<tr><td>1일차</td><td>4:30 출발, 바오록에서 점심, 약 15:30 달랏 도착; {k('thac-da-lat', '다딴라 폭포')} 또는 퐁구르; 저녁 {k('ho-xuan-huong-da-lat', '쑤언흐엉 호수')} 산책과 {k('cho-dem-da-lat', '야시장')}</td><td>오전–점심 픽업; 다딴라 폭포, 쭉람 선원, 람비엔 광장 또는 {k('lang-hoa-van-thanh-da-lat', '반타인 꽃마을')}; 첫날 오후에 {k('nui-langbiang-da-lat', '랑비앙')}에 오르는 상품도 있음</td></tr>
<tr><td>2일차</td><td>점토 터널, 딸기 농장, 도멘 드 마리 성당, 린프억 사원, 랑비앙(지프 각자 부담); 저녁 야시장</td><td>정원들, 포토 농장, 도멘 드 마리 성당; 한 상품은 바오다이 3궁전, 로빈 언덕, {k('vuon-hoa-thanh-pho-da-lat', '달랏 꽃 정원')} 방문</td></tr>
<tr><td>3일차</td><td>쭉람 선원, {k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')}, {k('cap-treo-da-lat-thien-vien-truc-lam', '로빈 언덕 케이블카')}, 채소 뷔페; 오후 자유</td><td>{k('doi-che-cau-dat', '꺼우닷 차밭')}, {k('vuon-cam-tu-cau-trai-mat-da-lat', '수국 정원')}, 린프억 사원, 크레이지 하우스; 다른 상품은 다딴라 폭포, 랑비앙</td></tr>
<tr><td>4일차</td><td>6:30 체크아웃, 퐁구르 폭포, 바오록에서 점심, 19:00 호찌민시 도착</td><td>조식, {k('ga-da-lat', '달랏 기차역')} 또는 달랏 시장, 점심 무렵 터미널·공항으로</td></tr>
</tbody></table></div>
<p>나흘이면 시내와 교외를 모두 볼 수 있지만, 많은 일정이 거의 하루를 <strong>인공 포토존</strong>과 특산품 상점에 씁니다. 자연을 좋아한다면 이른 아침 {k('san-may-da-lat', '운해 보기')}, {k('vuon-quoc-gia-bidoup-nui-ba', '비둡 – 누이바 국립공원')} 또는 {k('deo-ta-nung-da-lat', '따눙 고개')}로 바꿀 수 있는지 물어보세요. 일정에 아직 <strong>코끼리 폭포(Elephant Falls)</strong>가 있다면 대체 장소를 물어보세요 – 반호아 신문(2026년 7월)에 따르면 이곳은 2021년부터 운영이 중단되었습니다(<a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a> 참고).</p>

<h2 id="t6">포함·불포함 사항</h2>
<ul><li><strong>보통 포함:</strong> 픽업·관광 차량, 호텔 3박(1실 2–3명), 조식, 일정표상의 식사, 일정 내 입장권, 베트남어 가이드, 생수, 여행자 보험(상품별로 1인 1건당 2,000만–4,000만 동).</li>
<li><strong>보통 불포함:</strong> 부가세 10%(포함 표기 상품 제외), 항공권, 버스표, 랑비앙 지프, 다딴라 알파인 코스터, 케이블카, 저녁 공 공연이나 음악 공연, 음료, 팁(선택), 개인 경비.</li>
<li><strong>저녁 식사:</strong> 달랏 출발 상품 중 상당수는 조식 3회 + 점심 3회만 포함합니다. 식사 6–7회 상품과 비교할 때는 저녁 3회 비용을 더하세요.</li></ul>

<h2 id="t7">어린이 요금과 취소 규정</h2>
<ul><li><strong>어린이(예시):</strong> Intour – 5세 미만 무료, 5세 이상 10세 미만 70%, 10세부터 성인 요금; Dai Nam Travel – 2세 미만 무료, 2–4세 400,000동, 5–9세 70%; Huong Tien Tourist – 6세 이하 무료, 6–10세 80%, 11세부터 성인 요금; Nu Cuoi Me Kong – 5세 미만 무료(좌석 없음), 5–10세 3,590,000동(3성); Latour Da Lat – 5세 미만 또는 키 1m 미만 무료, 5–8세 반값.</li>
<li><strong>추가 요금:</strong> 1인실 약 800,000–1,500,000동(상품별, 1박당 받는 곳도 있음), 주말, 연휴·뗏. 뗏에 간다면 {k('da-lat-tet-2027', '달랏 뗏 2027')} 참고.</li>
<li><strong>투어 취소(예시):</strong> Intour(개인 조인, 계약금 기준) – 신청 후 20%, 7일 전 취소 50%, 3일 전 80%, 출발 당일 100%. Huong Tien Tourist – 10일 넘게 전 50%, 5–10일 전 75%, 5일 이내 100%. 영업일(토·일·공휴일 제외)로 계산하는 업체도 있으니 송금 전에 꼼꼼히 읽어 보세요.</li></ul>

<h2 id="t8">3박 4일 투어 vs 자유여행</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>3박 4일 투어</th><th>자유여행</th></tr></thead><tbody>
<tr><td>비용</td><td>1인 약 240만–400만 동(호찌민 출발, 대규모 단체) 또는 225만–610만 동(달랏 출발), 호텔·차량·입장권·대부분의 식사 포함</td><td>직접 합산: 버스 또는 항공권, 호텔, 식비, 관광지별 입장권, <a href="../thue-xe-may-da-lat/index.html">오토바이 렌트</a> 또는 {k('taxi-da-lat', '택시')}</td></tr>
<tr><td>추천 대상</td><td>어르신, 어린 자녀가 있는 가족, 운전하지 않는 사람, 첫 방문자</td><td>오토바이를 탈 줄 아는 커플·친구, 자연을 좋아하고 마음에 드는 곳에 오래 머무는 사람</td></tr>
<tr><td>단점</td><td>고정 일정, 이른 기상; 인공 포토존·쇼핑 경유가 잦음; 호찌민 출발 투어는 거의 이틀을 버스에서 보냄</td><td>길 찾기, 성수기 숙소 예약, 고갯길을 직접 해결해야 함</td></tr>
</tbody></table></div>
<p>4일이면 자유여행도 쉽습니다: {k('lich-trinh-da-lat', '달랏 여행 일정')}과 {k('lich-trinh-da-lat-3-ngay-2-dem', '2박 3일 일정')}을 보고 교외 하루를 더하세요. 4–7명 일행은 <a href="../thue-xe-o-to-da-lat/index.html">기사 포함 차량</a>을 하루 단위로 빌려 방문지를 직접 고를 수 있고, 하루만 가이드가 필요하면 <a href="../tour-da-lat-1-ngay/index.html">1일 투어</a>나 {k('tour-san-may-da-lat', '운해 투어')}를 더하세요.</p>

<h2 id="t9">3박 4일 투어 고르는 법</h2>
<ol><li><strong>호텔 등급과 이름</strong>, 시내에 있는지, 조식이 있는지 물어보세요.</li>
<li><strong>식사 횟수를 세고</strong>(저녁 포함 여부), 부가세 포함 여부를 확인하세요.</li>
<li><strong>몇 명 기준 요금인지</strong>: 30–45명 단체 요금은 2–4명 일행에 적용되지 않습니다.</li>
<li><strong>픽업 시간·장소와 종료 시간</strong> – 버스·항공편을 맞추기 위해; 공항 픽업 추가 요금이 있는지.</li>
<li><strong>추가 요금이 드는 곳</strong>(지프, 알파인 코스터, 케이블카, 공연)과 인공 포토존이 어디인지.</li>
<li><strong>취소·날짜 변경 조건</strong>, 특히 연휴·뗏과 우기.</li>
<li><strong>구글 지도의 최신 리뷰</strong>를 확인하고, 모르는 개인 계좌로 전액을 미리 보내지 마세요.</li></ol>

<h2 id="t10">달랏의 전용 차량·투어 업체</h2>
<p>달랏까지 직접 와서 며칠 동안 차량과 안내가 필요하다면, 아래 현지 업체들은 구글 지도에 좋은 리뷰가 많습니다 – 전화로 4일 일정과 요금을 물어보세요:</p>
''' + table('ko', TOUR[:3]) + '''
<p>살고 있는 도시에서 패키지 투어 회사를 찾으려면 구글 지도에서 “tour Đà Lạt 4 ngày 3 đêm” 또는 “여행사”와 도시 이름을 검색해, 실제 사무실이 있고 최근 리뷰가 많은 곳을 고른 뒤 최신 후기를 꼼꼼히 읽어 보세요.</p>
'''
ko_faq = [
    ('달랏 3박 4일 투어는 얼마인가요?', '업체 홈페이지 기준(2026년 12월): 호찌민시 출발 버스 조인 투어는 2–4성 호텔에 따라 1인 약 2,390,000–3,990,000동(30–45명 단체 기준); 달랏 또는 리엔크엉 공항 출발 투어는 호텔, 식사, 인원에 따라 1인 약 2,250,000–6,090,000동입니다. 대부분 부가세 불포함입니다.'),
    ('호찌민시 출발 3박 4일 투어는 어떻게 진행되나요?', '버스 상품은 보통 1일차 4:30–5:30에 호찌민시 집결지에서 출발해 오후에 달랏에 도착하고, 4일차 약 19:00에 호찌민시로 돌아옵니다. 보통 바오록과 퐁구르 폭포에 들릅니다. 실제 달랏 체류는 약 2.5일입니다.'),
    ('하노이 출발 달랏 3박 4일 투어에 항공권이 포함되나요?', 'LaDo가 본 리엔크엉 공항 픽업 상품은 모두 항공권이 포함되지 않았고, 홈페이지 요금은 달랏 현지 서비스입니다. 공항 픽업·샌딩 추가 요금이 있는지 물어보세요.'),
    ('달랏 3박 4일 투어는 어디를 가나요?', '보통 다딴라 폭포, 쭉람 선원과 뚜옌럼 호수, 로빈 언덕 케이블카, 람비엔 광장, 도멘 드 마리 성당, 린프억 사원, 꺼우닷 차밭, 랑비앙, 야시장이 포함되고, 호찌민 출발 투어는 퐁구르 폭포에 들릅니다. 포토존과 특산품 상점이 추가된 상품이 많습니다.'),
    ('어린이 요금은 어떻게 계산하나요?', '업체마다 다릅니다: 보통 부모와 같은 침대를 쓰는 5–6세 미만 무료, 약 5–10세 성인 요금의 50–80%, 약 10–12세부터 성인 요금입니다.'),
    ('달랏 3박 4일 투어에 포함되지 않는 것은?', '보통 부가세 10%, 항공권이나 버스표, 랑비앙 지프, 다딴라 알파인 코스터, 케이블카, 공 공연, 음료, 팁, 개인 경비가 불포함입니다. 달랏 출발 상품 중 상당수는 저녁 식사가 없습니다.'),
    ('달랏 4일 여행, 투어와 자유여행 중 어느 쪽이 좋을까요?', '투어는 어르신, 어린 자녀가 있는 가족, 운전하지 않는 사람에게 맞습니다. 오토바이를 탈 줄 아는 커플·친구는 자유여행이 더 유연하고 자연을 즐길 시간이 많습니다. 4–7명 일행은 기사 포함 차량을 하루 단위로 빌릴 수 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '3박 4일 투어 요금 2026'), ('t3', '호찌민시 출발 버스 투어'), ('t4', '달랏·공항 출발 투어'),
          ('t5', '예시 일정'), ('t6', '포함·불포함 사항'), ('t7', '어린이 요금, 취소'), ('t8', '투어 vs 자유여행'),
          ('t9', '고르는 법'), ('t10', '전용 차량·투어 업체')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('tour-da-lat-3-ngay-2-dem', '달랏 2박 3일 투어'),
           ('tour-da-lat-2-ngay-1-dem', '달랏 1박 2일 투어'), ('lich-trinh-da-lat', '달랏 자유여행 일정'),
           ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스'), ('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 시내')]
ko_src = list(zip(SRC, [
    'Intour – 달랏 3박 4일 투어 (호텔 등급별 요금, 어린이, 취소 규정, 베트남어)',
    'Dai Nam Travel – 호찌민시 출발 달랏 3박 4일 2026 설 연휴 투어 (베트남어)',
    'Huong Tien Tourist – 달랏 3박 4일 투어 (인원별 요금, 취소 규정, 베트남어)',
    'Nu Cuoi Me Kong – 달랏 3박 4일 패키지 (베트남어)',
    'ilaca – 달랏 3박 4일 조인 투어 (베트남어)',
    'Latour Da Lat – 달랏 3박 4일 투어 (베트남어)']))

make('ko', SLUG, DATE,
     '달랏 3박 4일 투어 2026: 요금, 일정, 자유여행 비교 | LaDo',
     '달랏 3박 4일 투어 2026 – 호찌민시 출발 버스 투어, 달랏·리엔크엉 공항 출발 투어 요금, 예시 일정, 어린이 요금과 투어 vs 자유여행 비교',
     '2026년 달랏 3박 4일 투어: 호찌민시 출발 버스 조인 투어 1인 약 2,390,000–3,990,000동(호텔 등급별), 달랏·리엔크엉 공항 출발 투어 약 2,250,000–6,090,000동. 일정, 어린이, 포함 사항, 취소 규정, 자유여행 비교.',
     '<strong>달랏 3박 4일 투어</strong>는 시내, 뚜옌럼 호수, 꺼우닷 차밭, 랑비앙을 서두르지 않고 둘러보기에 가장 여유로운 길이입니다. '
     'LaDo가 6개 업체 홈페이지에서 확인한 요금(2026년 12월)은 두 가지로 나뉩니다: <strong>호찌민시 출발 버스 조인 투어</strong> 약 <strong>1인 2,390,000–3,990,000동</strong>(2–4성 호텔, 대규모 단체 기준), '
     '<strong>달랏 또는 리엔크엉 공항 출발 투어</strong> 약 <strong>1인 2,250,000–6,090,000동</strong> – 차이는 호텔 등급, 식사 횟수, 인원, 부가세 포함 여부에서 납니다. '
     '이 글에서 요금, 예시 일정, 어린이 요금, 포함 사항, 자유여행이 나은 경우를 비교합니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '호찌민 출발 버스 투어 1인 약 239만–399만 동, 달랏·공항 출발 투어 약 225만–609만 동; 일정, 어린이, 취소, 자유여행 비교.'))

from builder import check_links
print('broken:', check_links())
