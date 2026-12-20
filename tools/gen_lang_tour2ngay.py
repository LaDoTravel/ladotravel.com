"""Bản tiếng Anh + tiếng Hàn của /blog/tour-da-lat-2-ngay-1-dem/ (dịch từ bài tiếng Việt đã kiểm chứng 20/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (TOUR[:3]); chỉ dịch mô tả và khu vực.
Hàm table(), L() chép từ gen_lang_tour1ngay.py (không import để tránh chạy lại tệp đó)."""
import os, sys, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import TOUR, local, pretty

SLUG = 'tour-da-lat-2-ngay-1-dem'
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
    'https://hanoiviptours.vn/vi/tours/da-lat-2-days-1-night-tour',
    'https://newlifetravel.vn/tour-du-lich-da-lat-2-ngay-1-dem/',
    'https://hoadalattravel.vn/tour-da-lat/danh-sach/tour-da-lat-2-ngay-1-dem/',
    'https://ninhchutravellife.vn/tour-du-lich-da-lat-2-ngay-1-dem/',
    'https://intournhatrang.com/tour-hang-tuan/tour-du-lich-da-lat-2-ngay-1-dem-153',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''
<p class="tip">🧭 Part of the guide <a href="../tour-da-lat-1-ngay/index.html">One-day Da Lat tours – city tours, countryside tours, cloud hunting</a>. See also: {e('tour-da-lat-3-ngay-2-dem', '3-day 2-night Da Lat tours')}, {e('tour-san-may-da-lat', 'Da Lat cloud-hunting tours')}, {e('xe-khach-nha-trang-da-lat', 'Nha Trang – Da Lat buses')}. 📞 Need to call now? See <a href="#t10">private car and tour operators with phone numbers</a>.</p>
<h2 id="t1">Quick facts</h2><div class="tblwrap"><table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Tour starting in Da Lat, 3-star hotel, meals included</td><td>About 2,100,000–2,350,000 VND per adult (2 operators); pickup in the centre around 8:30 on day 1, ends around 15:00 on day 2</td></tr>
<tr><td>Shared tour starting in Da Lat, 1-star hotel, no meals</td><td>About 1,650,000 VND per person (one operator); pickup at the central bus station or a meeting point in town</td></tr>
<tr><td>Tour from Phan Rang – Ninh Chu</td><td>About 1,490,000 VND per adult for groups of 25 or more; pickup 6:30 on day 1, back around 18:00 on day 2</td></tr>
<tr><td>Tour from Ho Chi Minh City</td><td>Usually 2 days 2 nights (sleeping on overnight buses); one operator lists about 2,250,000 VND. Or take a bus yourself and book a tour starting in Da Lat</td></tr>
<tr><td>Children</td><td>Usually free under 90 cm–1 m (or under 5), 50–70% of the adult price for older children – each operator counts differently</td></tr>
<tr><td>Usually not included</td><td>VAT, rides inside tourist sites (Datanla alpine coaster, cable car, Langbiang jeep), drinks, tips</td></tr>
<tr><td>Find an operator near you</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 Search "tour du lịch Đà Lạt" on Google Maps</a></td></tr>
</tbody></table></div>
<p class="note">Prices in this guide come from the tour operators' own websites (listed under Sources), checked in December 2026, for comparison only. They change with the season, holidays, group size and hotel class – confirm when you book. LaDo does not sell tours and takes no commission.</p>

<h2 id="t2">Da Lat 2-day 1-night tour prices 2026</h2>
<p>The five packages LaDo looked at, grouped by pickup point:</p>
<div class="tblwrap"><table><thead><tr><th>Package (source)</th><th>Adult price</th><th>Pickup, hotel</th><th>Notes</th></tr></thead><tbody>
<tr><td>2D1N tour starting in Da Lat (Hanoi Vip Tours)</td><td>2,350,000 VND</td><td>Meeting point in central Da Lat at 8:30; 3-star hotel</td><td>1 buffet breakfast and 3 main meals; VAT not included; 5% off for groups of 10+</td></tr>
<tr><td>2D1N tour starting in Da Lat (New Life Travel)</td><td>2,100,000 VND</td><td>Central Da Lat at 8:30; 3-star hotel</td><td>3 main meals and 1 buffet breakfast; VAT not included</td></tr>
<tr><td>Shared 2D1N tour (Hoa Dalat Travel)</td><td>1,650,000 VND</td><td>Central bus station or a meeting point in town; 1-star hotel</td><td><strong>No meals</strong>, possibly no breakfast; hotel upgrades cost extra; taxes not included</td></tr>
<tr><td>Tour from Phan Rang – Ninh Chu (Ninh Chu Travel Life)</td><td>1,490,000 VND</td><td>Pickup 6:30 at a meeting point; 3-star hotel</td><td>Group price for 25+ guests, not valid at holidays or Tet; VAT not included</td></tr>
<tr><td>2D1N tour by hotel class (Intour Nha Trang)</td><td>1,280,000 VND (2-star), 1,450,000 VND (3-star), 1,790,000 VND (4-star)</td><td>Pickup 6:00 – the page says departures from Saigon, Binh Duong, Dong Nai; 45-seat coach</td><td>10% VAT not included; the page does not say exactly where pickup is – ask before booking</td></tr>
</tbody></table></div>
<p><strong>Compare like with like:</strong> the 1,650,000 VND package is cheaper because of the 1-star hotel and no meals; add about 3–4 meals and perhaps a room upgrade and it comes close to the 3-star packages. Compare <em>the same hotel class, the same number of meals, and whether VAT is included</em>.</p>

<h2 id="t3">Tours starting in Da Lat</h2>
<p>This is the most common type of 2-day 1-night tour: you get to Da Lat yourself (bus or plane) and the tour vehicle picks you up in the centre or at the bus station around 8:30.</p>
<ul><li><strong>Arrive before 8:00 on day 1</strong> and book your return after 17:00 on day 2 (one operator recommends this). An overnight bus from Ho Chi Minh City or Nha Trang fits well.</li>
<li><strong>The tour ends around 15:00 on day 2</strong> and drops you back at the original pickup point – if you are flying out, ask whether they will take you to Lien Khuong Airport (about 30 km from the centre; see {e('san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat')}).</li>
<li>The evening in Da Lat is usually <strong>free</strong>: stroll around Xuan Huong Lake or the night market. Some packages suggest a gong show or an evening train, charged separately.</li></ul>

<h2 id="t4">Tours from Nha Trang, Phan Rang, Ho Chi Minh City and Hanoi</h2>
<ul><li><strong>From Phan Rang – Ninh Chu:</strong> there is a 2-day round trip by road (pickup 6:30, back around 18:00 on day 2), about 1,490,000 VND per person for groups of 25 or more.</li>
<li><strong>From Nha Trang:</strong> about 135 km over the Khanh Le Pass, 3–4 hours. You can book a full package in Nha Trang, or take an early {e('xe-khach-nha-trang-da-lat', 'Nha Trang – Da Lat bus')} yourself and book a tour starting in Da Lat. In the rainy season (about September – December) ask about pass conditions.</li>
<li><strong>From Ho Chi Minh City:</strong> about 300 km, 6–8 hours by road, so a 2-day 1-night trip by day bus spends almost all its time on the road. Operators usually sell a <strong>2-day 2-night tour</strong> (overnight bus both ways; one lists about 2,250,000 VND) – or take an {e('xe-khach-sai-gon-da-lat', 'overnight sleeper bus')} yourself and book a tour starting in Da Lat. For a slower pace, see {e('tour-da-lat-3-ngay-2-dem', '3-day 2-night tours')}.</li>
<li><strong>From Hanoi:</strong> you need to fly; tour prices online usually cover only the services in Da Lat – ask whether flights and airport transfers are included.</li></ul>

<h2 id="t5">Sample 2-day 1-night itinerary</h2>
<p>Put together from the packages above (each operator picks different stops):</p>
<div class="tblwrap"><table><thead><tr><th>Day</th><th>Tour starting in Da Lat (typical)</th><th>Other routes</th></tr></thead><tbody>
<tr><td>Day 1</td><td>8:30 pickup; puppy farm, wine cellar; lunch; afternoon Robin Hill – {e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')}, Truc Lam Monastery, {e('thac-da-lat', 'Datanla Falls')}; 17:00 hotel check-in; free evening</td><td>One package visits the {e('doi-che-cau-dat', 'Cau Dat tea hills')} and the wind farm in the morning, Lam Vien Square in the afternoon</td></tr>
<tr><td>Day 2</td><td>Breakfast, check-out; a flower garden, local specialty shopping, hotpot-with-vegetables lunch; coffee with a hill view; back to pickup point around 15:00</td><td>One package lets you choose one direction: Ta Nung, Cau Dat or {e('nui-langbiang-da-lat', 'Langbiang')}; another visits Domaine de Marie church, {e('lang-hoa-van-thanh-da-lat', 'Van Thanh flower village')} and Da Lat market</td></tr>
</tbody></table></div>
<p>Two days only fit about 8–10 stops. Many itineraries include <strong>man-made photo parks</strong> and specialty shops. If you prefer nature (waterfalls, tea hills, pine forests, cloud hunting), ask whether stops can be swapped, or add a {e('tour-san-may-da-lat', 'cloud-hunting tour')} on the morning of day 2. If an itinerary still lists Elephant Falls, ask for a replacement – according to Van Hoa newspaper (July 2026), the site has been closed since 2021 (see <a href="../tour-da-lat-1-ngay/index.html">one-day Da Lat tours</a>).</p>

<h2 id="t6">What is and isn't included</h2>
<ul><li><strong>Usually included:</strong> transport for pickup and sightseeing, 1 hotel night (2–3 guests per room), 1 breakfast and 2–3 main meals, entry tickets for listed stops, a Vietnamese-speaking guide, bottled water, travel insurance (packages list 40–50 million VND per person per incident).</li>
<li><strong>Usually not included:</strong> VAT (8–10%), rides inside tourist sites (Datanla alpine coaster, cable car, Langbiang jeep, campfire), drinks, evening shows, tips for the guide and driver (optional), personal expenses.</li>
<li><strong>Budget packages</strong> may include no meals at all and only a 1-star hotel – read the "included" line carefully.</li></ul>

<h2 id="t7">Children's prices and cancellation</h2>
<ul><li><strong>Children (examples):</strong> Hanoi Vip Tours – free under 90 cm, 1,175,000 VND for 90 cm–1.3 m; New Life Travel – free under 1 m, 70% (1,470,000 VND) for 1–1.3 m; Ninh Chu Travel Life – one child under 5 sharing the parents' bed is free, a second child 50%, ages 5–10 1,040,000 VND, from 11 years adult price; Intour Nha Trang – free under 5, 50% for ages 5–10.</li>
<li><strong>Surcharges:</strong> single room, hotel upgrade, holidays and Tet (many listed prices do not apply at holidays). Travelling at Tet? See {e('da-lat-tet-2027', 'Da Lat at Tet 2027')}.</li>
<li><strong>Cancellation (example: Ninh Chu Travel Life, groups under 10):</strong> 10–15 days before – free; 7–9 days – 50%; 3–6 days – 70%; departure day – 100%. Intour Nha Trang counts from the deposit: after signing 20%, from 7 days before 50%, 3 days before 70%, departure day 100%. Other operators post their policies on separate pages – read them before transferring money.</li></ul>

<h2 id="t8">2 days 1 night: tour or on your own?</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>2-day 1-night tour</th><th>On your own</th></tr></thead><tbody>
<tr><td>Cost</td><td>About 1.65–2.35 million VND per person (starting in Da Lat) including hotel, transport, tickets and most meals (except budget packages)</td><td>Add it up yourself: hotel, food, tickets for each stop, <a href="../thue-xe-may-da-lat/index.html">motorbike rental</a> or taxis</td></tr>
<tr><td>Best for</td><td>Older travellers, families with small children, people who don't drive, first-time visitors</td><td>Couples and friends who can ride a motorbike, nature lovers, people who like to linger</td></tr>
<tr><td>Downsides</td><td>Fixed schedule; frequent stops at man-made photo parks and shops</td><td>You find your own way and book your own rooms in peak season</td></tr>
</tbody></table></div>
<p>Groups of 4–7: hiring a <a href="../thue-xe-o-to-da-lat/index.html">car with driver</a> by the day and choosing your own stops is usually more flexible than a shared tour. With a day and a half, a <a href="../tour-da-lat-1-ngay/index.html">one-day tour</a> plus half a day on your own also works.</p>

<h2 id="t9">How to choose a 2-day 1-night tour</h2>
<ol><li><strong>Ask for the hotel class and name</strong>, whether it is central, and whether breakfast is included.</li>
<li><strong>Count the meals and check whether VAT is included</strong>.</li>
<li><strong>Pickup time, pickup place and end time</strong> – so your bus or flight fits.</li>
<li><strong>Shared tour, or only runs with a full group?</strong> A 25-guest group price doesn't apply to 2 people.</li>
<li><strong>Which stops cost extra</strong> (alpine coaster, cable car, jeep) and which are man-made photo parks.</li>
<li><strong>Cancellation and date-change terms</strong>, especially at holidays, Tet and in the rainy season.</li>
<li><strong>Read the latest reviews</strong> on Google Maps; don't transfer the full amount in advance to an unknown personal account.</li></ol>

<h2 id="t10">Private car and tour operators in Da Lat</h2>
<p>If you get to Da Lat yourself and want a vehicle and someone to show you around for 2 days, the local businesses below have Google Maps pages with many good reviews – call and ask about a 2-day itinerary and price:</p>
''' + table('en', TOUR[:3]) + '''
<p>To find a package-tour company in your own city: open Google Maps and search "Da Lat 2 day 1 night tour" or "travel agency" plus your city name, choose one with a real office and many recent reviews, and read the latest comments carefully.</p>
'''
en_faq = [
    ('How much is a 2-day 1-night Da Lat tour?', "From the operators' websites (December 2026): a tour starting in Da Lat with a 3-star hotel and meals is about 2,100,000–2,350,000 VND per person; a shared tour with a 1-star hotel and no meals is about 1,650,000 VND; a tour from Phan Rang – Ninh Chu is about 1,490,000 VND for groups of 25 or more. Most prices exclude VAT."),
    ('Are there cheap 2-day 1-night Da Lat tours?', 'The cheapest packages LaDo found (about 1,280,000–1,650,000 VND) usually use 1–2 star hotels, some include no meals, or are prices for large groups. Once you add meals, VAT and surcharges, the gap with a 3-star package is small – compare the same hotel class and number of meals.'),
    ('Is there a 2-day 1-night Da Lat tour from Ho Chi Minh City?', 'Ho Chi Minh City is about 300 km away, 6–8 hours by road, so operators usually sell 2-day 2-night tours (overnight bus both ways; one lists about 2,250,000 VND). Alternatively, take an overnight sleeper bus yourself and book a 2-day 1-night tour starting in Da Lat.'),
    ('What about a 2-day 1-night Da Lat tour from Nha Trang?', 'Nha Trang is about 135 km from Da Lat over the Khanh Le Pass, 3–4 hours by road. You can book a full package in Nha Trang, or take an early bus yourself and book a tour starting in Da Lat (pickup around 8:30). In the rainy season, ask about pass conditions first.'),
    ('Where does a 2-day 1-night Da Lat tour go?', 'A typical schedule: day 1 – puppy farm, wine cellar, Robin Hill, Tuyen Lam Lake, Truc Lam Monastery, Datanla Falls; day 2 – a flower garden, specialty shopping, hotpot-with-vegetables lunch, coffee with a hill view, back around 15:00. Some packages go to the Cau Dat tea hills, Langbiang or Ta Nung.'),
    ("How are children's prices calculated?", 'Each operator differs: free under 90 cm or under 1 m (or under 5); 90 cm–1.3 m or ages 5–10 about 50–70% of the adult price; from about 1.3 m or 11 years, adult price.'),
    ("What isn't included in a 2-day 1-night Da Lat tour?", 'Usually VAT of 8–10%, rides inside tourist sites (Datanla alpine coaster, cable car, Langbiang jeep), drinks, evening shows, tips and personal expenses. Budget packages may include no meals at all.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', '2-day 1-night tour prices 2026'), ('t3', 'Tours starting in Da Lat'),
          ('t4', 'From Nha Trang, Phan Rang, HCMC, Hanoi'), ('t5', 'Sample itinerary'), ('t6', "What's included"),
          ('t7', "Children's prices and cancellation"), ('t8', 'Tour or on your own?'), ('t9', 'How to choose'),
          ('t10', 'Private car and tour operators')]
en_more = [('tour-da-lat-1-ngay', 'One-day Da Lat tours: city tour, private car, cloud hunting'), ('tour-san-may-da-lat', 'Da Lat cloud-hunting tours'),
           ('xe-khach-nha-trang-da-lat', 'Nha Trang – Da Lat buses'), ('xe-khach-sai-gon-da-lat', 'Saigon – Da Lat buses'),
           ('thue-xe-o-to-da-lat', 'Da Lat car rental: self-drive and car with driver')]
en_src = list(zip(SRC, [
    "Hanoi Vip Tours – Da Lat 2 days 1 night tour (prices, children, itinerary; Vietnamese)",
    'New Life Travel – Da Lat 2 days 1 night tour (Vietnamese)',
    'Hoa Dalat Travel – List of Da Lat 2 days 1 night tours (Vietnamese)',
    "Ninh Chu Travel Life – Da Lat 2 days 1 night tour (group price, children, cancellation; Vietnamese)",
    'Intour Nha Trang – Da Lat 2 days 1 night (prices by hotel class, cancellation; Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat 2 day 1 night tour 2026: prices, itinerary, kids | LaDo',
     'Da Lat 2-day 1-night tour 2026 – prices for tours starting in Da Lat, from Nha Trang, Phan Rang and Ho Chi Minh City (2 days 2 nights by overnight bus), sample itinerary and children\'s prices',
     'Da Lat 2-day 1-night tours 2026: starting in Da Lat about 1,650,000–2,350,000 VND per person depending on hotel and meals; from Phan Rang – Ninh Chu about 1,490,000 VND (groups of 25); from Ho Chi Minh City usually 2 days 2 nights by overnight bus, about 2,250,000 VND. Itinerary, children, inclusions, cancellation.',
     'A <strong>2-day 1-night Da Lat tour</strong> suits you best if you are already in Da Lat or nearby (Nha Trang, Phan Rang, Bao Loc): pickup around 8:30 on day 1, one hotel night, finishing around 15:00 on day 2. '
     'Prices LaDo found on five operators\' websites (December 2026): tours starting in Da Lat cost about <strong>1,650,000–2,350,000 VND per person</strong> – the difference is mostly the hotel class (1-star or 3-star) and whether meals are included. '
     'From Ho Chi Minh City, about 300 km away, a "2-day" tour is usually <strong>2 days 2 nights</strong> (overnight bus both ways). This guide compares prices, a sample itinerary, children\'s prices, inclusions and how to choose.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Tours', 'Tours starting in Da Lat about 1.65–2.35 million VND per person, tours from Nha Trang and Phan Rang, 2 days 2 nights from HCMC; itinerary, children, cancellation.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''
<p class="tip">🧭 <a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어 – 시내 투어, 교외 투어, 운해 투어</a> 가이드의 일부입니다. 함께 보기: {k('tour-da-lat-3-ngay-2-dem', '달랏 2박 3일 투어')}, {k('tour-san-may-da-lat', '달랏 운해 투어')}, {k('xe-khach-nha-trang-da-lat', '나트랑 – 달랏 버스')}. 📞 바로 연락하려면 <a href="#t10">전화번호가 있는 전용 차량·투어 업체</a>를 보세요.</p>
<h2 id="t1">한눈에 보기</h2><div class="tblwrap"><table><thead><tr><th>항목</th><th>정보</th></tr></thead><tbody>
<tr><td>달랏 출발 투어, 3성급 호텔, 식사 포함</td><td>성인 1인 약 2,100,000–2,350,000동 (2개 업체), 1일차 약 8:30 시내 픽업, 2일차 약 15:00 종료</td></tr>
<tr><td>달랏 출발 조인 투어, 1성급 호텔, 식사 불포함</td><td>1인 약 1,650,000동 (1개 업체), 시내 버스터미널 또는 시내 약속 장소 픽업</td></tr>
<tr><td>판랑 – 닌쯔 출발 투어</td><td>25명 이상 단체 기준 성인 1인 약 1,490,000동, 1일차 6:30 픽업, 2일차 약 18:00 복귀</td></tr>
<tr><td>호찌민시 출발 투어</td><td>보통 2박 2일(야간버스에서 숙박), 한 업체 기준 약 2,250,000동; 또는 직접 버스를 타고 와서 달랏 출발 투어 예약</td></tr>
<tr><td>어린이</td><td>보통 키 90cm–1m 미만(또는 5세 미만) 무료, 그 이상은 성인 요금의 50–70% – 업체마다 기준이 다름</td></tr>
<tr><td>보통 불포함</td><td>부가세(VAT), 관광지 안 놀이기구(다딴라 알파인 코스터, 케이블카, 랑비앙 지프), 음료, 팁</td></tr>
<tr><td>가까운 업체 찾기</td><td><a href="{MAP}" target="_blank" rel="noopener">📍 구글 지도에서 “tour du lịch Đà Lạt” 검색</a></td></tr>
</tbody></table></div>
<p class="note">이 글의 요금은 투어 업체 홈페이지(참고 자료에 표기)를 2026년 12월에 확인한 것으로 비교용입니다. 계절, 연휴·뗏(설), 인원, 호텔 등급에 따라 달라지니 예약할 때 다시 확인하세요. LaDo는 투어를 판매하지 않으며 수수료도 받지 않습니다.</p>

<h2 id="t2">달랏 1박 2일 투어 요금 2026</h2>
<p>LaDo가 확인한 5개 상품을 픽업 장소별로 정리했습니다:</p>
<div class="tblwrap"><table><thead><tr><th>상품 (출처)</th><th>성인 요금</th><th>픽업, 호텔</th><th>비고</th></tr></thead><tbody>
<tr><td>달랏 출발 1박 2일 (Hanoi Vip Tours)</td><td>2,350,000동</td><td>달랏 시내 약속 장소 8:30; 3성급 호텔</td><td>뷔페 조식 1회, 주식 3회 포함; 부가세 불포함; 10명 이상 5% 할인</td></tr>
<tr><td>달랏 출발 1박 2일 (New Life Travel)</td><td>2,100,000동</td><td>달랏 시내 8:30; 3성급 호텔</td><td>주식 3회, 뷔페 조식 1회 포함; 부가세 불포함</td></tr>
<tr><td>조인 1박 2일 (Hoa Dalat Travel)</td><td>1,650,000동</td><td>시내 버스터미널 또는 시내 약속 장소; 1성급 호텔</td><td><strong>식사 불포함</strong>, 조식이 없을 수도 있음; 호텔 업그레이드 추가 요금; 세금 불포함</td></tr>
<tr><td>판랑 – 닌쯔 출발 (Ninh Chu Travel Life)</td><td>1,490,000동</td><td>약속 장소 6:30 픽업; 3성급 호텔</td><td>25명 이상 단체 요금, 연휴·뗏 제외; 부가세 불포함</td></tr>
<tr><td>호텔 등급별 1박 2일 (Intour Nha Trang)</td><td>1,280,000동 (2성), 1,450,000동 (3성), 1,790,000동 (4성)</td><td>6:00 픽업 – 페이지에는 사이공, 빈즈엉, 동나이 출발로 적혀 있음; 45인승 버스</td><td>부가세 10% 불포함; 정확한 픽업 장소가 적혀 있지 않으니 예약 전에 확인</td></tr>
</tbody></table></div>
<p><strong>제대로 비교하려면:</strong> 1,650,000동 상품이 싼 이유는 1성급 호텔에 식사가 없기 때문입니다. 식사 3–4회와 객실 업그레이드 비용을 더하면 3성급 상품과 비슷해집니다. <em>같은 호텔 등급, 같은 식사 횟수, 부가세 포함 여부</em>를 맞춰 비교하세요.</p>

<h2 id="t3">달랏 출발 투어</h2>
<p>가장 흔한 1박 2일 투어 방식입니다. 달랏까지는 직접 오고(버스, 비행기), 투어 차량이 오전 8:30쯤 시내나 버스터미널에서 픽업합니다.</p>
<ul><li><strong>1일차 8:00 전에 도착</strong>하고, 돌아가는 교통편은 2일차 17:00 이후로 예약하세요(한 업체의 권장 사항). 호찌민시나 나트랑에서 야간버스를 타면 딱 맞습니다.</li>
<li><strong>2일차 약 15:00에 종료</strong>되며 처음 픽업 장소에 내려 줍니다. 비행기로 돌아간다면 리엔크엉 공항까지 데려다주는지 물어보세요(공항은 시내에서 약 30km, {k('san-bay-lien-khuong-ve-da-lat', '리엔크엉 공항에서 달랏 가기')} 참고).</li>
<li>달랏의 밤은 보통 <strong>자유 시간</strong>입니다. 쑤언흐엉 호수나 야시장을 산책하세요. 일부 상품은 저녁 공(징) 공연이나 기차를 소개하지만 요금은 별도입니다.</li></ul>

<h2 id="t4">나트랑, 판랑, 호찌민시, 하노이 출발 투어</h2>
<ul><li><strong>판랑 – 닌쯔 출발:</strong> 이틀 동안 차로 왕복하는 상품(6:30 픽업, 2일차 약 18:00 복귀)이 있으며 25명 이상 단체 기준 1인 약 1,490,000동입니다.</li>
<li><strong>나트랑 출발:</strong> 칸레 고개를 넘어 약 135km, 3–4시간입니다. 나트랑에서 패키지를 사거나, 이른 {k('xe-khach-nha-trang-da-lat', '나트랑 – 달랏 버스')}를 직접 타고 와서 달랏 출발 투어를 예약할 수 있습니다. 우기(약 9–12월)에는 고갯길 상황을 물어보세요.</li>
<li><strong>호찌민시 출발:</strong> 약 300km, 차로 6–8시간이라 낮 버스로 1박 2일을 하면 거의 길에서 시간을 보냅니다. 업체들은 보통 <strong>2박 2일 투어</strong>(왕복 야간버스, 한 업체 기준 약 2,250,000동)를 판매합니다. 또는 {k('xe-khach-sai-gon-da-lat', '야간 침대버스')}를 직접 타고 와서 달랏 출발 투어를 예약하세요. 여유 있게 다니려면 {k('tour-da-lat-3-ngay-2-dem', '2박 3일 투어')}를 보세요.</li>
<li><strong>하노이 출발:</strong> 비행기를 타야 합니다. 홈페이지 투어 요금은 보통 달랏 현지 서비스만 포함하니 항공권과 공항 픽업이 포함되는지 확인하세요.</li></ul>

<h2 id="t5">1박 2일 예시 일정</h2>
<p>위 상품들을 종합한 것입니다(업체마다 방문지가 다름):</p>
<div class="tblwrap"><table><thead><tr><th>일자</th><th>달랏 출발 투어 (일반적)</th><th>다른 코스</th></tr></thead><tbody>
<tr><td>1일차</td><td>8:30 픽업; 강아지 농장, 와인 저장고; 점심; 오후 로빈 언덕 – {k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')}, 쭉람 선원, {k('thac-da-lat', '다딴라 폭포')}; 17:00 호텔 체크인; 저녁 자유</td><td>한 상품은 오전에 {k('doi-che-cau-dat', '꺼우닷 차밭')}과 풍력발전 단지, 오후에 럼비엔 광장을 방문</td></tr>
<tr><td>2일차</td><td>조식, 체크아웃; 꽃 정원, 특산품 쇼핑, 채소 샤부샤부(러우) 점심; 언덕 전망 카페; 약 15:00 픽업 장소 복귀</td><td>한 상품은 따눙, 꺼우닷, {k('nui-langbiang-da-lat', '랑비앙')} 중 한 곳을 선택; 다른 상품은 도멘 드 마리 성당, {k('lang-hoa-van-thanh-da-lat', '반타인 꽃마을')}, 달랏 시장 방문</td></tr>
</tbody></table></div>
<p>이틀이면 약 8–10곳 정도 갈 수 있습니다. 많은 일정에 <strong>인공 포토존</strong>과 특산품 가게가 들어 있습니다. 자연(폭포, 차밭, 소나무 숲, 운해)을 좋아한다면 방문지를 바꿀 수 있는지 물어보거나, 2일차 아침에 {k('tour-san-may-da-lat', '운해 투어')}를 추가하세요. 일정에 아직 코끼리 폭포가 있다면 대체 장소를 물어보세요. 반호아 신문(2026년 7월)에 따르면 이곳은 2021년부터 운영이 중단되었습니다(<a href="../tour-da-lat-1-ngay/index.html">달랏 1일 투어</a> 참고).</p>

<h2 id="t6">포함 사항과 불포함 사항</h2>
<ul><li><strong>보통 포함:</strong> 픽업·관광 차량, 호텔 1박(방당 2–3명), 조식 1회와 주식 2–3회, 일정 내 입장권, 베트남어 가이드, 생수, 여행자 보험(상품에 따라 1인 1사고당 4,000만–5,000만 동).</li>
<li><strong>보통 불포함:</strong> 부가세(8–10%), 관광지 안 놀이기구(다딴라 알파인 코스터, 케이블카, 랑비앙 지프, 캠프파이어), 음료, 저녁 프로그램, 가이드·기사 팁(선택), 개인 경비.</li>
<li><strong>저가 상품</strong>은 식사가 하나도 없고 호텔이 1성급일 수 있으니 “포함 사항”을 꼼꼼히 읽으세요.</li></ul>

<h2 id="t7">어린이 요금과 취소 규정</h2>
<ul><li><strong>어린이 (예시):</strong> Hanoi Vip Tours – 90cm 미만 무료, 90cm–1.3m 1,175,000동; New Life Travel – 1m 미만 무료, 1–1.3m 70%(1,470,000동); Ninh Chu Travel Life – 부모와 같은 침대를 쓰는 5세 미만 1명 무료, 둘째 아이 50%, 5–10세 1,040,000동, 11세부터 성인 요금; Intour Nha Trang – 5세 미만 무료, 5–10세 50%.</li>
<li><strong>추가 요금:</strong> 1인실, 호텔 업그레이드, 연휴·뗏(많은 게시 요금이 연휴에는 적용되지 않음). 뗏에 간다면 {k('da-lat-tet-2027', '2027 달랏 뗏')}을 보세요.</li>
<li><strong>취소 (예시: Ninh Chu Travel Life, 10명 미만):</strong> 10–15일 전 무료; 7–9일 전 50%; 3–6일 전 70%; 출발 당일 100%. Intour Nha Trang은 계약금 기준: 계약 후 20%, 7일 전부터 50%, 3일 전 70%, 출발 당일 100%. 다른 업체는 별도 페이지에 규정을 게시하니 송금 전에 읽어 보세요.</li></ul>

<h2 id="t8">1박 2일: 투어 vs 자유여행</h2>
<div class="tblwrap"><table><thead><tr><th></th><th>1박 2일 투어</th><th>자유여행</th></tr></thead><tbody>
<tr><td>비용</td><td>1인 약 165만–235만 동(달랏 출발), 호텔, 차량, 입장권, 대부분의 식사 포함(저가 상품 제외)</td><td>직접 합산: 호텔, 식사, 방문지별 입장권, <a href="../thue-xe-may-da-lat/index.html">오토바이 대여</a> 또는 택시</td></tr>
<tr><td>추천 대상</td><td>어르신, 어린아이와 함께하는 가족, 운전하지 않는 사람, 첫 방문객</td><td>오토바이를 탈 줄 아는 커플·친구, 자연을 좋아하고 마음에 드는 곳에 오래 머물고 싶은 사람</td></tr>
<tr><td>단점</td><td>고정 일정; 인공 포토존과 상점에 자주 들름</td><td>길을 직접 찾고, 성수기에 숙소를 직접 예약해야 함</td></tr>
</tbody></table></div>
<p>4–7명 그룹이라면 <a href="../thue-xe-o-to-da-lat/index.html">기사 포함 차량</a>을 하루 단위로 빌려 원하는 곳을 고르는 편이 조인 투어보다 유연합니다. 하루 반 일정이라면 <a href="../tour-da-lat-1-ngay/index.html">1일 투어</a> + 반나절 자유여행도 좋습니다.</p>

<h2 id="t9">1박 2일 투어 고르는 법</h2>
<ol><li><strong>호텔 등급과 이름</strong>, 시내에 있는지, 조식이 있는지 물어보세요.</li>
<li><strong>식사 횟수를 세고 부가세 포함 여부</strong>를 확인하세요.</li>
<li><strong>픽업 시간·장소와 종료 시간</strong> – 버스나 항공권을 맞추기 위해.</li>
<li><strong>조인 투어인지, 단체가 차야만 출발하는지</strong>: 25명 단체 요금은 2명에게 적용되지 않습니다.</li>
<li><strong>추가 요금이 드는 곳</strong>(알파인 코스터, 케이블카, 지프)과 인공 포토존은 어디인지.</li>
<li><strong>취소·날짜 변경 조건</strong>, 특히 연휴·뗏과 우기.</li>
<li><strong>구글 지도의 최신 리뷰</strong>를 확인하고, 모르는 개인 계좌로 전액을 미리 보내지 마세요.</li></ol>

<h2 id="t10">달랏의 전용 차량·투어 업체</h2>
<p>달랏까지 직접 와서 이틀 동안 차량과 안내가 필요하다면, 아래 현지 업체들은 구글 지도에 좋은 리뷰가 많습니다 – 전화로 2일 일정과 요금을 물어보세요:</p>
''' + table('ko', TOUR[:3]) + '''
<p>살고 있는 도시에서 패키지 투어 회사를 찾으려면 구글 지도에서 “달랏 1박 2일 투어” 또는 “여행사”와 도시 이름을 검색해, 실제 사무실이 있고 최근 리뷰가 많은 곳을 고른 뒤 최신 후기를 꼼꼼히 읽어 보세요.</p>
'''
ko_faq = [
    ('달랏 1박 2일 투어는 얼마인가요?', '업체 홈페이지 기준(2026년 12월): 3성급 호텔과 식사가 포함된 달랏 출발 투어는 1인 약 2,100,000–2,350,000동, 1성급 호텔·식사 불포함 조인 투어는 약 1,650,000동, 판랑 – 닌쯔 출발 투어는 25명 이상 단체 기준 약 1,490,000동입니다. 대부분 부가세 불포함입니다.'),
    ('저렴한 달랏 1박 2일 투어가 있나요?', 'LaDo가 찾은 가장 싼 상품(약 1,280,000–1,650,000동)은 보통 1–2성급 호텔을 쓰거나, 식사가 없거나, 대규모 단체 요금입니다. 식사, 부가세, 추가 요금을 더하면 3성급 상품과 차이가 크지 않으니 같은 호텔 등급과 식사 횟수로 비교하세요.'),
    ('호찌민시 출발 달랏 1박 2일 투어가 있나요?', '호찌민시는 약 300km, 차로 6–8시간이라 업체들은 보통 2박 2일 투어(왕복 야간버스, 한 업체 기준 약 2,250,000동)를 판매합니다. 또는 야간 침대버스를 직접 타고 와서 달랏 출발 1박 2일 투어를 예약할 수 있습니다.'),
    ('나트랑 출발 달랏 1박 2일 투어는 어떤가요?', '나트랑은 칸레 고개를 넘어 달랏까지 약 135km, 차로 3–4시간입니다. 나트랑에서 패키지를 사거나, 이른 버스를 직접 타고 와서 달랏 출발 투어(약 8:30 픽업)를 예약할 수 있습니다. 우기에는 고갯길 상황을 먼저 물어보세요.'),
    ('달랏 1박 2일 투어는 어디를 가나요?', '일반적인 일정: 1일차 강아지 농장, 와인 저장고, 로빈 언덕, 뚜옌럼 호수, 쭉람 선원, 다딴라 폭포; 2일차 꽃 정원, 특산품 쇼핑, 채소 샤부샤부 점심, 언덕 전망 카페 후 약 15:00 복귀. 꺼우닷 차밭, 랑비앙, 따눙에 가는 상품도 있습니다.'),
    ('어린이 요금은 어떻게 계산하나요?', '업체마다 다릅니다: 키 90cm 또는 1m 미만(또는 5세 미만) 무료; 90cm–1.3m 또는 5–10세는 성인 요금의 약 50–70%; 약 1.3m 또는 11세부터 성인 요금.'),
    ('달랏 1박 2일 투어에 포함되지 않는 것은?', '보통 부가세 8–10%, 관광지 안 놀이기구(다딴라 알파인 코스터, 케이블카, 랑비앙 지프), 음료, 저녁 프로그램, 팁, 개인 경비가 불포함입니다. 저가 상품은 식사가 하나도 없을 수 있습니다.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '1박 2일 투어 요금 2026'), ('t3', '달랏 출발 투어'), ('t4', '나트랑·판랑·호찌민·하노이 출발'),
          ('t5', '예시 일정'), ('t6', '포함·불포함 사항'), ('t7', '어린이 요금과 취소 규정'), ('t8', '투어 vs 자유여행'),
          ('t9', '고르는 법'), ('t10', '전용 차량·투어 업체')]
ko_more = [('tour-da-lat-1-ngay', '달랏 1일 투어: 시내 투어, 전용 차량, 운해'), ('tour-san-may-da-lat', '달랏 운해 투어'),
           ('xe-khach-nha-trang-da-lat', '나트랑 – 달랏 버스'), ('xe-khach-sai-gon-da-lat', '사이공 – 달랏 버스'),
           ('thue-xe-o-to-da-lat', '달랏 렌터카: 셀프 드라이브와 기사 포함')]
ko_src = list(zip(SRC, [
    'Hanoi Vip Tours – 달랏 1박 2일 투어 (요금, 어린이, 일정, 베트남어)',
    'New Life Travel – 달랏 1박 2일 투어 (베트남어)',
    'Hoa Dalat Travel – 달랏 1박 2일 투어 목록 (베트남어)',
    'Ninh Chu Travel Life – 달랏 1박 2일 투어 (단체 요금, 어린이, 취소 규정, 베트남어)',
    'Intour Nha Trang – 달랏 1박 2일 (호텔 등급별 요금, 취소 규정, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 1박 2일 투어 2026: 요금, 일정, 어린이 | LaDo',
     '달랏 1박 2일 투어 2026 – 달랏 출발, 나트랑·판랑·호찌민시 출발(야간버스 2박 2일) 요금, 예시 일정과 어린이 요금',
     '2026년 달랏 1박 2일 투어: 달랏 출발 1인 약 1,650,000–2,350,000동(호텔과 식사에 따라), 판랑 – 닌쯔 출발 약 1,490,000동(25명 단체), 호찌민시 출발은 보통 야간버스 2박 2일 약 2,250,000동. 일정, 어린이, 포함 사항, 취소 규정.',
     '<strong>달랏 1박 2일 투어</strong>는 이미 달랏에 있거나 가까운 곳(나트랑, 판랑, 바오록)에 있을 때 가장 알맞습니다. 1일차 약 8:30 픽업, 호텔 1박, 2일차 약 15:00 종료. '
     'LaDo가 5개 업체 홈페이지에서 확인한 요금(2026년 12월): 달랏 출발 투어는 <strong>1인 약 1,650,000–2,350,000동</strong>이며, 차이는 주로 호텔 등급(1성 또는 3성)과 식사 포함 여부입니다. '
     '약 300km 떨어진 호찌민시에서는 “2일” 투어가 보통 <strong>2박 2일</strong>(왕복 야간버스)입니다. 이 글에서 요금, 예시 일정, 어린이 요금, 포함 사항, 고르는 법을 비교합니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('투어', '달랏 출발 1인 약 165만–235만 동, 나트랑·판랑 출발, 호찌민 출발 2박 2일; 일정, 어린이, 취소 규정.'))

from builder import check_links
print('broken:', check_links())
