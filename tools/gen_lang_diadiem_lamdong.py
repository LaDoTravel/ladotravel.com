"""Bản tiếng Anh + tiếng Hàn của bài trụ /blog/dia-diem-du-lich-lam-dong/ (dịch từ bài tiếng Việt 24/12/2026, không thêm số liệu mới)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'dia-diem-du-lich-lam-dong'
DATE = '2026-12-26'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}
SRC = ['https://daihoiso.lamdong.gov.vn/',
       'https://thuvienphapluat.vn/hoi-dap-phap-luat/dac-khu-phu-quy-thuoc-tinh-nao-sau-sap-nhap-138091660.html',
       'https://vtcnews.vn/dien-mao-moi-san-bay-lien-khuong-sau-5-thang-nang-cap-ar1035134.html']


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html" hreflang="vi">%s</a>%s' % (slug, text, NOTE[lang])


def places(lang, items, start):
    lab = {'en': ('Ticket (reference):', 'Full guide'), 'ko': ('참고 요금:', '자세히 보기')}[lang]
    out = ''
    for i, (slug, name, txt, ve) in enumerate(items, start):
        out += f'<h3>{i}. {name}</h3><p>{txt}</p><p><strong>{lab[0]}</strong> {ve} → {L(lang, slug, lab[1])}</p>'
    return out


# ================= ENGLISH =================
EN_DL = [
    ('ho-xuan-huong-da-lat', 'Xuan Huong Lake', 'A lake of about 25 ha right in the city centre. Walk or cycle a loop early in the morning while mist still hangs on the water, then stop at Lam Vien Square on the shore.', 'free, open all day.'),
    ('vuon-hoa-thanh-pho-da-lat', 'Da Lat Flower Garden', 'Almost 12 ha on the north shore of Xuan Huong Lake, with more than 100 kinds of flowers that change with the seasons. Flat paths, good for older relatives and small children.', '100,000 VND adults, 50,000 VND children.'),
    ('ga-da-lat', 'Da Lat Railway Station', 'A station opened in 1938 with three pointed roofs. The tourist train runs about 7 km to Trai Mat, stops so you can visit Linh Phuoc Pagoda, then returns.', 'return train about 98,000–191,000 VND depending on seat class.'),
    ('dinh-bao-dai-da-lat', 'Bao Dai\'s Palace (Palace III)', 'The summer palace of Emperor Bao Dai in a pine forest, still holding much of the old furniture. Palace I also reopened in June 2026.', 'about 30,000 VND (2025 source).'),
    ('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake', 'The largest lake around Da Lat, about 350 ha among pine hills, 7 km from the centre. Most beautiful at sunrise; boats and kayaks available.', 'lake entry free, boats charged separately.'),
    ('cap-treo-da-lat-thien-vien-truc-lam', 'Cable car and Truc Lam Monastery', 'A cable car about 2.3 km long from Robin Hill to the monastery, looking down over pine forest. From the monastery it is a 15–20 minute walk to Tuyen Lam Lake.', 'return cable car 150,000 VND, monastery free.'),
    ('thac-datanla-da-lat', 'Datanla Falls', 'The waterfall park closest to the centre, about 5 km away. The alpine coaster through the forest is why many people stop here.', 'gate about 80,000 VND, return coaster about 130,000 VND.'),
    ('nui-langbiang-da-lat', 'Langbiang Mountain', 'A massif about 2,167 m high, 12 km from the centre. Go up to Radar Peak by jeep or on foot for a view over all of Da Lat.', 'gate ticket, jeep charged separately; see the price table in the guide.'),
    ('doi-che-cau-dat', 'Cau Dat tea hills', 'Tea hills at about 1,650 m, 23–25 km from the centre, a well-known spot for watching the sea of clouds. Get there before sunrise.', 'free according to recent sources; parking and tea tours extra.'),
    ('lang-cu-lan-da-lat', 'Cu Lan Village', 'A small valley with a stream, lake and wooden stilt houses in pine forest, 20–25 km from the centre. Suits groups of friends who want jeep rides and a campfire.', 'about 100,000 VND.'),
    ('vuon-quoc-gia-bidoup-nui-ba', 'Bidoup – Nui Ba National Park', 'Primary forest, the core zone of the Langbiang World Biosphere Reserve. The visitor centre is about 36 km from Da Lat; book a guided tour for forest walks.', '40,000 VND adults, 20,000 VND pupils and students.'),
    ('samten-hills-da-lat', 'Samten Hills Dalat', 'A Vajrayana Buddhist complex in Don Duong commune, with a prayer-wheel stupa more than 37 m tall. About 15 km from Lien Khuong Airport, easy to add on your arrival or departure day.', 'about 250,000 VND adults.'),
    ('thac-pongour', 'Pongour Falls', 'The widest waterfall around Da Lat: water drops nearly 40 m over 7 rock tiers and spreads more than 100 m wide. 45–50 km from Da Lat, in Tan Hoi commune.', 'about 20,000 VND adults.'),
]
EN_BL = [
    ('thac-dambri-bao-loc', 'Dambri Falls', 'A waterfall more than 60 m high in the forest, 18 km from central Bao Loc. A glass lift goes down to the foot of the falls, so older visitors can manage it.', 'combo about 250,000 VND adults.'),
    ('doi-che-tam-chau-bao-loc', 'Tam Chau tea hills', 'Green tea slopes on the road to Dambri Falls, so combine them in one outing. Best early in the morning in the dry season.', 'tea hills free according to 2024–2025 sources; services at Tam Chau Farm extra.'),
    ('nui-dai-binh-bao-loc', 'Dai Binh Mountain', 'From the mountain you see Bao Loc among tea hills; on dry-season mornings clouds fill the valley. 11–12 km from the centre; go with someone who knows the way.', 'no ticket gate.'),
    ('bao-loc-co-gi-choi', 'Linh Quy Phap An "gate of heaven"', 'A hilltop pagoda with a wooden gate looking out over a valley of clouds. It is a place of practice, so dress modestly and speak quietly.', 'see directions and tips in the Bao Loc guide.'),
    ('thac-bobla-di-linh', 'Bobla Falls', 'Di Linh\'s big waterfall, right beside Highway 20, 75–80 km from Da Lat. An easy stop when driving up from Ho Chi Minh City.', 'about 220,000 VND adults, electric cart included.'),
    ('khu-du-lich-rung-madagui', 'Madagui Forest Park', 'A forest of about 1,200 ha with streams, caves and outdoor activities. About halfway between Ho Chi Minh City and Da Lat, at Km 152 of Highway 20.', 'gate 30,000 VND weekdays, 50,000 VND holidays; activities extra.'),
]
EN_BE = [
    ('bau-trang-doi-cat-trang', 'Bau Trang white sand dunes', 'White dunes beside two freshwater lakes in Hoa Thang commune, about 48 km from Phan Thiet. Go at sunrise when it is cool and the light is good for photos.', 'a gate ticket of a few tens of thousands of VND – sources differ; dune buggies extra.'),
    ('doi-cat-bay-mui-ne', 'Mui Ne sand dunes ("flying sand dunes")', 'Orange-gold dunes next to the coast road, where the wind constantly reshapes the sand. Go 5:30–7:30 or 16:00–18:00 and avoid midday.', 'free; sand-sled rental and parking extra.'),
    ('suoi-tien-mui-ne', 'Fairy Stream (Suoi Tien)', 'A shallow red-orange stream running under layered, multicoloured sand cliffs. The water is ankle-deep and children love it.', 'sources differ: free or about 15,000 VND.'),
    ('hai-dang-ke-ga', 'Ke Ga Lighthouse', 'A granite tower built in 1897 on a small island more than 200 m offshore, about 30 km south of Phan Thiet. Only take boats run by registered households, wear a life jacket and don\'t cross when the sea is rough.', 'return boat about 50,000 VND, no official price yet.'),
    ('nui-ta-cu-phan-thiet', 'Ta Cu Mountain', 'A 649 m mountain beside Highway 1A, reached by cable car or a walk of about 3 km through forest. At the top are old pagodas and a reclining Buddha.', 'return cable car combo about 250,000 VND.'),
    ('bai-da-bay-mau-co-thach', 'Co Thach seven-coloured pebble beach', 'Tens of thousands of smooth, multicoloured pebbles along the shore, about 100 km north of Phan Thiet. Look and take photos only – don\'t take stones home.', 'no source found listing an entry ticket.'),
    ('cu-lao-cau-hon-cau', 'Cu Lao Cau (Hon Cau island)', 'A small uninhabited island in a marine protected area, about 10 km offshore. Check boats and the weather before you go.', 'boat about 250,000 VND return.'),
    ('ho-da-mi', 'Da Mi – Ham Thuan lakes', 'Hydropower lakes dotted with small islands covered in fruit orchards, in La Da commune. Between Bao Loc and Phan Thiet on Highway 55, a good rest stop when linking the mountains and the sea.', 'no fee to see the lake; boats and stays extra.'),
]
EN_PQ = [('dao-phu-quy', 'Phu Quy Island', 'A special island zone about 56 nautical miles from Phan Thiet, 2.5–3.5 hours by fast boat. The island is just over 18 km², so 2–3 days on a rented scooter covers it all: Trieu Duong Bay, Ganh Hang, Doc Phuot and Hon Tranh. Boats may be postponed in rough seas, so keep a spare day.', 'see boat prices and schedules in the guide.')]
EN_DN = [
    ('ho-ta-dung', 'Ta Dung Lake', 'A lake among forested mountains with more than 36 islands large and small, often called the "Ha Long Bay of the Central Highlands". About 45 km from Gia Nghia on Highway 28; best seen from above.', 'depends on viewpoint and boat services.'),
    ('thac-dak-glun', 'Dak G\'Lun Falls', 'A forest waterfall in Tuy Duc commune, about 55 km from Gia Nghia. Quiet and unspoilt, for people who prefer forest to photo spots.', 'sources differ; call the tourist site before you go.'),
]

en_body = f'''<h2 id="chon-vung">Which region should you choose?</h2>
<p>Lam Dong covers about 24,233 km² and is Vietnam's largest province, so don't try to see it all in one trip. Pick one region as your base and, if you have days to spare, add the neighbouring one.</p>
<div class="tblwrap"><table><thead><tr><th>Region</th><th>Best for</th><th>Time needed</th><th>Don't miss</th></tr></thead><tbody>
<tr><td><a href="#da-lat">Da Lat</a></td><td>First-timers, cool weather, flowers, cloud watching</td><td>3 days</td><td>Tuyen Lam Lake, Langbiang, Cau Dat</td></tr>
<tr><td><a href="#bao-loc">Bao Loc – Di Linh</a></td><td>Road trips from Ho Chi Minh City, waterfalls and tea hills, fewer crowds</td><td>1–2 days</td><td>Dambri Falls, Tam Chau tea hills</td></tr>
<tr><td><a href="#bien">Phan Thiet – Mui Ne</a></td><td>Families, beaches, sand dunes, seafood</td><td>2–3 days</td><td>Bau Trang, Fairy Stream, Ke Ga</td></tr>
<tr><td><a href="#phu-quy">Phu Quy Island</a></td><td>Island lovers, snorkelling over coral, those fine with boat rides</td><td>3 days</td><td>Trieu Duong Bay, Ganh Hang, Doc Phuot</td></tr>
<tr><td><a href="#dak-nong">Dak Nong</a></td><td>Repeat Da Lat visitors who like lakes and forest</td><td>2 days</td><td>Ta Dung Lake</td></tr></tbody></table></div>
<h2 id="da-lat">Da Lat and around (13 places)</h2><p>Most places are within 25 km of Xuan Huong Lake, easy by scooter or taxi.</p>
{places('en', EN_DL, 1)}
<p>More ideas in town: {L('en', 'da-lat-co-gi-choi', 'things to do in Da Lat')} and {L('en', 'thac-da-lat', 'Da Lat waterfalls')}.</p>
<h2 id="bao-loc">Bao Loc – Di Linh – Da Huoai (6 places)</h2><p>These places lie along or near Highway 20, the Ho Chi Minh City – Da Lat road. Give them 1–2 days of their own or stop on the way.</p>
{places('en', EN_BL, 14)}
<h2 id="bien">Phan Thiet – Mui Ne and the coast (8 places)</h2><p>Before 1 July 2025 this area belonged to Binh Thuan province. It is sunny, with less rain than the highlands.</p>
{places('en', EN_BE, 20)}
<p>Plans and places to eat on the coast: {L('en', 'mui-ne-co-gi-choi', 'things to do in Mui Ne')}.</p>
<h2 id="phu-quy">Phu Quy Island (1 place)</h2>
{places('en', EN_PQ, 28)}
<h2 id="dak-nong">Dak Nong (2 places)</h2><p>This region is home to the Dak Nong UNESCO Global Geopark, famous for its volcanic caves.</p>
{places('en', EN_DN, 29)}
<h2 id="lich-trinh">Combining places by number of days</h2><div class="tblwrap"><table><thead><tr><th>Time</th><th>Where to go</th></tr></thead><tbody>
<tr><td>2-day weekend from Ho Chi Minh City</td><td>Bao Loc: Dambri Falls, Tam Chau tea hills, clouds the next morning; or Phan Thiet – Mui Ne</td></tr>
<tr><td>3 days 2 nights</td><td>All in Da Lat: {L('en', 'lich-trinh-da-lat-3-ngay-2-dem', 'hour-by-hour itinerary')}</td></tr>
<tr><td>4 days</td><td>1 day in Bao Loc – Di Linh on the way up, 3 days in Da Lat</td></tr>
<tr><td>5 days 4 nights</td><td>3 days in Da Lat, 2 days by the sea: {L('en', 'lich-trinh-da-lat-mui-ne-5-ngay', 'Da Lat – Mui Ne itinerary')}</td></tr>
<tr><td>6–7 days</td><td>Phan Thiet – Mui Ne plus Phu Quy Island, or Da Lat plus Ta Dung</td></tr></tbody></table></div>
<h2 id="mua">When to go</h2><ul><li><strong>December – April (dry season):</strong> the easiest time, with little rain in both the mountains and on the coast. Late January – February brings cherry blossoms to Da Lat.</li><li><strong>May – November (rainy season in the highlands):</strong> afternoon rain is common. Waterfalls are full and beautiful but roads are slippery; don't go close to falls when the water is high.</li><li><strong>Tet and public holidays:</strong> crowded, with higher room prices. Read {L('en', 'da-lat-tet-2027', 'Da Lat at Tet 2027')} before booking.</li></ul><p>Month by month: {L('en', 'da-lat-thang-nao-dep-nhat', 'best time to visit Da Lat')}.</p>
<h2 id="di-lai">Getting between regions</h2><ul><li><strong>Ho Chi Minh City – Bao Loc – Da Lat:</strong> Highway 20. Ho Chi Minh City to Bao Loc is about 180–190 km, then about 110 km more to Da Lat. See {L('en', 'di-da-lat-bang-gi', 'how to get to Da Lat')}.</li><li><strong>By air:</strong> Lien Khuong Airport reopened on 19 August 2026, about 30 km from central Da Lat. See {L('en', 'san-bay-lien-khuong-ve-da-lat', 'Lien Khuong Airport to Da Lat')}.</li><li><strong>Da Lat – Mui Ne:</strong> Highway 28B over Dai Ninh Pass, about 4–5 hours. Travel in daylight.</li><li><strong>Bao Loc – Phan Thiet:</strong> Highway 55, past the Ham Thuan – Da Mi lakes.</li><li><strong>Phu Quy:</strong> fast boat from Phan Thiet port.</li></ul>
<p>Prices in this guide are for reference and may change at holidays and Tet. The source for each price is listed at the end of each place's detailed guide. To budget transport, rooms and food by number of days, see {L('en', 'du-lich-lam-dong-tu-tuc', 'Lam Dong on your own: costs')}. For an overview of the whole province, see the <a href="../../index.html">Lam Dong travel guide</a>.</p>'''

en_faq = [
    ('Where should I go in Lam Dong on a first trip?', 'Choose 3 days in Da Lat: Xuan Huong Lake, Tuyen Lam Lake, Langbiang, Cau Dat and Datanla Falls. With 5 days, add 2 days in Mui Ne.'),
    ('Which travel regions does Lam Dong include after the 2025 merger?', 'Since 1 July 2025, Lam Dong includes the former provinces of Lam Dong, Binh Thuan and Dak Nong. It can be divided into 5 regions: Da Lat, Bao Loc – Di Linh, Phan Thiet – Mui Ne, Phu Quy Island and Dak Nong.'),
    ('Does Lam Dong have beaches?', 'Yes. After merging with Binh Thuan, Lam Dong has the coast of Phan Thiet, Mui Ne, Ke Ga, Co Thach and the Phu Quy special island zone.'),
    ('Which places in Lam Dong are free?', 'Xuan Huong Lake, Tuyen Lam Lake, Truc Lam Monastery and the Mui Ne sand dunes charge no entry fee. Parking, boats, cable cars and other services are extra.'),
    ('What is the best season to visit Lam Dong?', 'December to April is the dry season, good both for cloud watching in Da Lat and for swimming in Mui Ne.'),
    ('How long does it take from Da Lat to Mui Ne?', 'About 4–5 hours on Highway 28B over Dai Ninh Pass. The road has many bends and steep sections, so travel in daylight.'),
]
en_toc = [('chon-vung', 'Which region?'), ('da-lat', 'Da Lat and around (13)'), ('bao-loc', 'Bao Loc – Di Linh – Da Huoai (6)'),
          ('bien', 'Phan Thiet – Mui Ne and the coast (8)'), ('phu-quy', 'Phu Quy Island (1)'), ('dak-nong', 'Dak Nong (2)'),
          ('lich-trinh', 'By number of days'), ('mua', 'When to go'), ('di-lai', 'Getting between regions')]
en_more = [('da-lat-co-gi-choi', 'Things to do in Da Lat'), ('ho-ta-dung', 'Ta Dung Lake'), ('mui-ne-thuoc-tinh-nao', 'Which province is Mui Ne in?'),
           ('lich-trinh-da-lat-3-ngay-2-dem', 'Da Lat itinerary: 3 days 2 nights'), ('di-da-lat-bang-gi', 'How to get to Da Lat'),
           ('da-lat-thang-nao-dep-nhat', 'Best time to visit Da Lat')]
en_src = list(zip(SRC, [
    'Lam Dong Province – General introduction (area) (Vietnamese)',
    'Thu Vien Phap Luat – Phu Quy special zone, Resolution 1671/NQ-UBTVQH15 (Vietnamese)',
    'VTC News – Lien Khuong Airport reopens 19 August 2026 (Vietnamese)']))

make('en', SLUG, DATE,
     '30 places to visit in Lam Dong 2026–2027: tickets, getting there | LaDo',
     '30 places to visit in Lam Dong by 5 regions: Da Lat, Bao Loc, Mui Ne, Phu Quy, Dak Nong',
     '30 places to visit in Lam Dong after the 2025 merger, by 5 regions: Da Lat, Bao Loc, Mui Ne, Phu Quy, Dak Nong. Reference tickets, getting there, best season, itineraries.',
     '<strong>Places to visit in Lam Dong</strong> are no longer just Da Lat: since 1 July 2025, Lam Dong, Binh Thuan and Dak Nong have merged, so one province now holds pine hills, tea hills, sand dunes, beaches, an island and volcanoes. '
     'This guide picks 30 places worth the trip, grouped into 5 regions so you can combine nearby spots, with reference ticket prices and links to detailed guides.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Lam Dong', '30 places worth visiting in Lam Dong after the merger, by 5 regions: reference tickets, getting there, best season and how to combine them.'))

# ================= KOREAN =================
KO_DL = [
    ('ho-xuan-huong-da-lat', '쑤언흐엉 호수', '시내 한가운데에 있는 약 25ha의 호수입니다. 물 위에 안개가 남아 있는 이른 아침에 걷거나 자전거로 한 바퀴 돈 뒤, 호숫가 럼비엔 광장에 들러 보세요.', '무료, 하루 종일 개방.'),
    ('vuon-hoa-thanh-pho-da-lat', '달랏 꽃 정원', '쑤언흐엉 호수 북쪽에 있는 약 12ha의 정원으로, 계절마다 바뀌는 100여 종의 꽃이 있습니다. 길이 평탄해 어르신과 어린아이에게 좋습니다.', '성인 100,000동, 어린이 50,000동.'),
    ('ga-da-lat', '달랏 기차역', '1938년에 문을 연, 뾰족한 지붕 세 개가 있는 역입니다. 관광 열차가 약 7km 떨어진 짜이맛까지 가서 린프억 사원을 둘러볼 시간을 준 뒤 돌아옵니다.', '왕복 열차 좌석 등급에 따라 약 98,000–191,000동.'),
    ('dinh-bao-dai-da-lat', '바오다이 궁전 (제3궁전)', '소나무 숲속에 있는 바오다이 황제의 여름 별궁으로, 옛 가구와 물건이 많이 남아 있습니다. 제1궁전도 2026년 6월에 다시 문을 열었습니다.', '약 30,000동 (2025년 자료).'),
    ('ho-tuyen-lam-da-lat', '뚜옌럼 호수', '달랏 주변에서 가장 큰 호수로, 소나무 언덕 사이 약 350ha이며 시내에서 7km입니다. 일출 때 가장 아름답고 보트와 카약을 탈 수 있습니다.', '호수 입장 무료, 보트는 별도.'),
    ('cap-treo-da-lat-thien-vien-truc-lam', '케이블카와 쭉람 선원', '로빈 언덕에서 선원까지 약 2.3km를 가는 케이블카로, 소나무 숲을 내려다봅니다. 선원에서 뚜옌럼 호수까지 걸어서 15–20분입니다.', '케이블카 왕복 150,000동, 선원 무료.'),
    ('thac-datanla-da-lat', '다딴라 폭포', '시내에서 가장 가까운(약 5km) 폭포 관광지입니다. 숲을 가로지르는 알파인 코스터 때문에 많은 사람이 찾습니다.', '입장 약 80,000동, 알파인 코스터 왕복 약 130,000동.'),
    ('nui-langbiang-da-lat', '랑비앙 산', '높이 약 2,167m의 산으로 시내에서 12km입니다. 지프차나 도보로 레이더 봉우리에 오르면 달랏 전체가 내려다보입니다.', '입장권 있음, 지프차 별도. 자세한 요금표는 본문 참고.'),
    ('doi-che-cau-dat', '껌닷(Cầu Đất) 차밭', '해발 약 1,650m의 차밭으로 시내에서 23–25km이며, 운해를 보는 명소입니다. 해 뜨기 전에 도착하세요.', '최근 자료 기준 무료, 주차와 차 투어는 별도.'),
    ('lang-cu-lan-da-lat', '꾸런 마을 (Làng Cù Lần)', '소나무 숲속에 개울, 호수, 나무 수상가옥이 있는 작은 계곡으로 시내에서 20–25km입니다. 지프차를 타고 캠프파이어를 즐기려는 친구 일행에게 좋습니다.', '약 100,000동.'),
    ('vuon-quoc-gia-bidoup-nui-ba', '비둡–누이바 국립공원', '원시림이자 랑비앙 세계 생물권 보전지역의 핵심 구역입니다. 방문자 센터는 달랏에서 약 36km이며, 숲 트레킹은 가이드 투어를 예약하세요.', '성인 40,000동, 학생 20,000동.'),
    ('samten-hills-da-lat', '삼텐 힐스 달랏 (Samten Hills)', '던즈엉 사에 있는 금강승 불교 단지로, 높이 37m가 넘는 마니차 대탑이 있습니다. 리엔크엉 공항에서 약 15km라 도착일이나 출발일에 넣기 좋습니다.', '성인 약 250,000동.'),
    ('thac-pongour', '퐁구르 폭포', '달랏 주변에서 가장 넓은 폭포로, 물이 7단 바위를 따라 약 40m 떨어지며 폭이 100m가 넘습니다. 달랏에서 45–50km, 떤호이 사에 있습니다.', '성인 약 20,000동.'),
]
KO_BL = [
    ('thac-dambri-bao-loc', '담브리 폭포', '숲속에 있는 높이 60m가 넘는 폭포로 바오록 시내에서 18km입니다. 폭포 아래까지 유리 엘리베이터가 있어 어르신도 갈 수 있습니다.', '성인 패키지 약 250,000동.'),
    ('doi-che-tam-chau-bao-loc', '땀쩌우 차밭', '담브리 폭포 가는 길에 있는 푸른 차밭이라 한 번에 묶어 가기 좋습니다. 건기 이른 아침이 가장 예쁩니다.', '2024–2025년 자료 기준 차밭 무료, 땀쩌우 팜 서비스는 별도.'),
    ('nui-dai-binh-bao-loc', '다이빈 산', '산 위에서 차밭에 둘러싸인 바오록이 보이고, 건기 아침에는 구름이 계곡을 덮습니다. 시내에서 11–12km이며 길을 아는 사람과 함께 가세요.', '매표소 없음.'),
    ('bao-loc-co-gi-choi', '린꾸이팝안 사원 "하늘의 문"', '언덕 위 사원으로, 나무 문 너머로 구름 낀 계곡이 보입니다. 수행하는 곳이니 단정하게 입고 조용히 말하세요.', '가는 길과 주의사항은 바오록 글 참고.'),
    ('thac-bobla-di-linh', '보블라 폭포', '디린의 큰 폭포로 20번 국도 바로 옆, 달랏에서 75–80km입니다. 호찌민시에서 차로 올라올 때 들르기 쉽습니다.', '성인 약 220,000동 (전동차 포함).'),
    ('khu-du-lich-rung-madagui', '마다구이 숲 관광지', '개울, 동굴, 야외 놀이 시설이 있는 약 1,200ha의 숲입니다. 호찌민시–달랏 길의 중간쯤, 20번 국도 152km 지점에 있습니다.', '입장 평일 30,000동, 공휴일 50,000동, 놀이 시설은 별도.'),
]
KO_BE = [
    ('bau-trang-doi-cat-trang', '바우짱 화이트 샌듄', '호아탕 사에 있는 두 담수호 옆 하얀 모래언덕으로, 판티엣에서 약 48km입니다. 시원하고 사진이 잘 나오는 일출 시간에 가세요.', '입장권 수만 동 (자료마다 다름), 사륜 바이크는 별도.'),
    ('doi-cat-bay-mui-ne', '무이네 모래언덕 ("날리는 모래언덕")', '해안 도로 옆 주황빛 모래언덕으로, 바람에 따라 모래 모양이 계속 바뀝니다. 5:30–7:30이나 16:00–18:00에 가고 한낮은 피하세요.', '무료, 모래 썰매 대여와 주차는 별도.'),
    ('suoi-tien-mui-ne', '요정의 샘 (Suối Tiên)', '여러 색 층이 진 모래 절벽 아래로 흐르는 얕은 주황빛 개울입니다. 물이 발목 정도라 아이들이 아주 좋아합니다.', '자료마다 다름: 무료 또는 약 15,000동.'),
    ('hai-dang-ke-ga', '께가 등대', '1897년에 화강암으로 지은 등대로, 판티엣 남쪽 약 30km, 해안에서 200m 넘게 떨어진 작은 섬에 있습니다. 등록된 가구의 보트만 타고 구명조끼를 입으며, 파도가 높으면 건너가지 마세요.', '보트 왕복 약 50,000동 (공식 요금 없음).'),
    ('nui-ta-cu-phan-thiet', '따꾸 산', '1A번 국도 옆 649m의 산으로, 케이블카나 숲길 약 3km 도보로 오릅니다. 산 위에 오래된 사원과 와불상이 있습니다.', '케이블카 왕복 패키지 약 250,000동.'),
    ('bai-da-bay-mau-co-thach', '꼬탁 칠색 자갈 해변', '판티엣 북쪽 약 100km 해안을 따라 매끈한 색색의 자갈 수만 개가 깔려 있습니다. 구경하고 사진만 찍고, 돌은 가져가지 마세요.', '입장료를 적은 자료는 아직 찾지 못했습니다.'),
    ('cu-lao-cau-hon-cau', '꾸라오꺼우 섬 (혼까우)', '해양보호구역 안에 있는 무인도로 해안에서 약 10km입니다. 출발 전 배편과 날씨를 확인하세요.', '배 왕복 약 250,000동.'),
    ('ho-da-mi', '다미 – 함투언 호수', '과수원으로 덮인 작은 섬이 많은 수력발전 호수로, 라자 사에 있습니다. 55번 국도의 바오록과 판티엣 사이에 있어 산과 바다를 잇는 길에 쉬어 가기 좋습니다.', '호수 구경은 무료, 보트와 숙소는 별도.'),
]
KO_PQ = [('dao-phu-quy', '푸꾸이 섬', '판티엣에서 약 56해리 떨어진 섬 특구로, 고속선으로 2.5–3.5시간 걸립니다. 섬 면적은 18km² 남짓이라 오토바이를 빌려 2–3일이면 쭈이엔즈엉 만, 가인항, 족풋, 혼짠까지 다 둘러볼 수 있습니다. 파도가 높으면 배가 연기될 수 있으니 하루 여유를 두세요.', '배 요금과 시간은 본문 참고.')]
KO_DN = [
    ('ho-ta-dung', '따둥 호수', '산과 숲 사이에 크고 작은 섬 36개 이상이 떠 있는 호수로, "떠이응우옌의 하롱베이"라 불립니다. 자응이아에서 28번 국도로 약 45km이며, 높은 곳에서 내려다볼 때 가장 아름답습니다.', '전망 지점과 보트 서비스에 따라 다름.'),
    ('thac-dak-glun', '닥글룬 폭포', '뚜이득 사에 있는 숲속 폭포로 자응이아에서 약 55km입니다. 한적하고 자연 그대로라 포토존보다 숲을 좋아하는 사람에게 맞습니다.', '자료마다 다름, 가기 전에 관광지에 전화해 보세요.'),
]

ko_body = f'''<h2 id="chon-vung">어느 지역을 고를까?</h2>
<p>람동성은 면적이 약 24,233km²로 베트남에서 가장 큰 성입니다. 한 번에 다 돌려고 하지 말고, 한 지역을 거점으로 정한 뒤 날짜가 남으면 이웃 지역을 이어 가세요.</p>
<div class="tblwrap"><table><thead><tr><th>지역</th><th>추천 대상</th><th>필요한 기간</th><th>꼭 갈 곳</th></tr></thead><tbody>
<tr><td><a href="#da-lat">달랏</a></td><td>첫 방문, 선선한 날씨, 꽃, 운해</td><td>3일</td><td>뚜옌럼 호수, 랑비앙, 껌닷</td></tr>
<tr><td><a href="#bao-loc">바오록 – 디린</a></td><td>호찌민시에서 차로 오는 여행, 폭포와 차밭, 한적함</td><td>1–2일</td><td>담브리 폭포, 땀쩌우 차밭</td></tr>
<tr><td><a href="#bien">판티엣 – 무이네</a></td><td>가족, 바다, 모래언덕, 해산물</td><td>2–3일</td><td>바우짱, 요정의 샘, 께가</td></tr>
<tr><td><a href="#phu-quy">푸꾸이 섬</a></td><td>섬과 산호 스노클링을 좋아하고 배 타기가 괜찮은 사람</td><td>3일</td><td>쭈이엔즈엉 만, 가인항, 족풋</td></tr>
<tr><td><a href="#dak-nong">닥농</a></td><td>달랏을 여러 번 가 봤고 호수와 숲을 좋아하는 사람</td><td>2일</td><td>따둥 호수</td></tr></tbody></table></div>
<h2 id="da-lat">달랏과 주변 (13곳)</h2><p>대부분 쑤언흐엉 호수에서 반경 25km 안에 있어 오토바이나 택시로 다니기 편합니다.</p>
{places('ko', KO_DL, 1)}
<p>시내 여행 아이디어 더 보기: {L('ko', 'da-lat-co-gi-choi', '달랏에서 할 것')}, {L('ko', 'thac-da-lat', '달랏 폭포 총정리')}.</p>
<h2 id="bao-loc">바오록 – 디린 – 다후오아이 (6곳)</h2><p>호찌민시–달랏을 잇는 20번 국도를 따라, 또는 그 근처에 있습니다. 1–2일을 따로 잡거나 가는 길에 들러도 됩니다.</p>
{places('ko', KO_BL, 14)}
<h2 id="bien">판티엣 – 무이네와 바다 (8곳)</h2><p>2025년 7월 1일 전에는 빈투언성이었던 지역입니다. 햇볕이 강하고 고원보다 비가 적습니다.</p>
{places('ko', KO_BE, 20)}
<p>해변 지역 일정과 맛집: {L('ko', 'mui-ne-co-gi-choi', '무이네에서 할 것')}.</p>
<h2 id="phu-quy">푸꾸이 섬 (1곳)</h2>
{places('ko', KO_PQ, 28)}
<h2 id="dak-nong">닥농 (2곳)</h2><p>화산 동굴로 유명한 유네스코 세계지질공원 닥농이 있는 지역입니다.</p>
{places('ko', KO_DN, 29)}
<h2 id="lich-trinh">일수별 코스 짜기</h2><div class="tblwrap"><table><thead><tr><th>기간</th><th>추천 코스</th></tr></thead><tbody>
<tr><td>호찌민시에서 주말 2일</td><td>바오록: 담브리 폭포, 땀쩌우 차밭, 다음 날 아침 운해. 또는 판티엣 – 무이네</td></tr>
<tr><td>2박 3일</td><td>달랏만: {L('ko', 'lich-trinh-da-lat-3-ngay-2-dem', '시간대별 일정')}</td></tr>
<tr><td>4일</td><td>올라가는 길에 바오록 – 디린 1일, 달랏 3일</td></tr>
<tr><td>4박 5일</td><td>달랏 3일, 바다 2일: {L('ko', 'lich-trinh-da-lat-mui-ne-5-ngay', '달랏 – 무이네 일정')}</td></tr>
<tr><td>6–7일</td><td>판티엣 – 무이네와 푸꾸이 섬, 또는 달랏과 따둥</td></tr></tbody></table></div>
<h2 id="mua">언제 가면 좋을까?</h2><ul><li><strong>12–4월 (건기):</strong> 산과 바다 모두 비가 적어 가장 다니기 좋습니다. 1월 말–2월에는 달랏에 벚꽃이 핍니다.</li><li><strong>5–11월 (고원의 우기):</strong> 오후에 비가 자주 옵니다. 폭포는 수량이 많아 멋지지만 길이 미끄럽고, 물이 많을 때는 폭포 가까이 내려가지 마세요.</li><li><strong>뗏(설)과 연휴:</strong> 붐비고 숙박비가 오릅니다. 예약 전에 {L('ko', 'da-lat-tet-2027', '2027년 뗏 달랏 여행')}을 읽어 보세요.</li></ul><p>월별 자세한 정보: {L('ko', 'da-lat-thang-nao-dep-nhat', '달랏 여행 최적기')}.</p>
<h2 id="di-lai">지역 간 이동</h2><ul><li><strong>호찌민시 – 바오록 – 달랏:</strong> 20번 국도. 호찌민시에서 바오록까지 약 180–190km, 달랏까지 약 110km를 더 갑니다. {L('ko', 'di-da-lat-bang-gi', '달랏 가는 방법')} 참고.</li><li><strong>비행기:</strong> 리엔크엉 공항이 2026년 8월 19일 운항을 재개했으며 달랏 시내에서 약 30km입니다. {L('ko', 'san-bay-lien-khuong-ve-da-lat', '공항에서 달랏 시내 가기')} 참고.</li><li><strong>달랏 – 무이네:</strong> 다이닌 고개를 넘는 28B번 국도로 약 4–5시간. 낮에 이동하세요.</li><li><strong>바오록 – 판티엣:</strong> 함투언 – 다미 호수 지역을 지나는 55번 국도.</li><li><strong>푸꾸이:</strong> 판티엣항에서 고속선.</li></ul>
<p>요금은 참고용이며 연휴와 뗏에는 바뀔 수 있습니다. 각 요금의 출처는 장소별 상세 글 끝에 있습니다. 일수별 교통·숙박·식비 예산은 {L('ko', 'du-lich-lam-dong-tu-tuc', '람동 자유여행 비용')}을, 성 전체 개요는 <a href="../../index.html">람동 여행 가이드</a>를 참고하세요.</p>'''

ko_faq = [
    ('람동 첫 여행은 어디로 가면 좋나요?', '달랏 3일을 추천합니다: 쑤언흐엉 호수, 뚜옌럼 호수, 랑비앙, 껌닷, 다딴라 폭포. 5일이 있으면 무이네 2일을 더하세요.'),
    ('2025년 통합 후 람동에는 어떤 여행 지역이 있나요?', '2025년 7월 1일부터 람동성은 옛 람동, 빈투언, 닥농 세 성을 합친 곳입니다. 달랏, 바오록 – 디린, 판티엣 – 무이네, 푸꾸이 섬, 닥농의 5개 지역으로 나눌 수 있습니다.'),
    ('람동에 바다가 있나요?', '있습니다. 빈투언과 합쳐진 뒤 판티엣, 무이네, 께가, 꼬탁 해안과 푸꾸이 섬 특구가 람동에 속합니다.'),
    ('람동에서 무료로 갈 수 있는 곳은?', '쑤언흐엉 호수, 뚜옌럼 호수, 쭉람 선원, 무이네 모래언덕은 입장료가 없습니다. 주차, 보트, 케이블카 등 서비스는 별도입니다.'),
    ('람동 여행은 언제가 가장 좋나요?', '12월부터 4월까지 건기로, 달랏 운해 보기와 무이네 해수욕 모두에 좋습니다.'),
    ('달랏에서 무이네까지 얼마나 걸리나요?', '다이닌 고개를 넘는 28B번 국도로 약 4–5시간입니다. 커브와 경사가 많으니 낮에 이동하세요.'),
]
ko_toc = [('chon-vung', '어느 지역을 고를까?'), ('da-lat', '달랏과 주변 (13곳)'), ('bao-loc', '바오록 – 디린 – 다후오아이 (6곳)'),
          ('bien', '판티엣 – 무이네와 바다 (8곳)'), ('phu-quy', '푸꾸이 섬 (1곳)'), ('dak-nong', '닥농 (2곳)'),
          ('lich-trinh', '일수별 코스'), ('mua', '언제 가면 좋을까?'), ('di-lai', '지역 간 이동')]
ko_more = [('da-lat-co-gi-choi', '달랏에서 할 것'), ('lich-trinh-da-lat-3-ngay-2-dem', '달랏 2박 3일 일정'), ('di-da-lat-bang-gi', '달랏 가는 방법'),
           ('mai-anh-dao-da-lat', '달랏 벚꽃'), ('ho-tuyen-lam-da-lat', '달랏 뚜옌럼 호수'), ('thac-da-lat', '달랏 폭포 총정리')]
ko_src = list(zip(SRC, [
    '람동성 – 일반 소개 (면적) (베트남어)',
    '법률 도서관 – 푸꾸이 특구, 결의 1671/NQ-UBTVQH15 (베트남어)',
    'VTC News – 리엔크엉 공항 2026년 8월 19일 재개 (베트남어)']))

make('ko', SLUG, DATE,
     '람동 여행지 30곳 2026–2027: 입장료, 가는 방법 | LaDo',
     '람동 여행지 30곳, 5개 지역별: 달랏, 바오록, 무이네, 푸꾸이, 닥농',
     '2025년 통합 후 람동성 여행지 30곳을 달랏, 바오록, 무이네, 푸꾸이, 닥농 5개 지역으로 정리. 참고 입장료, 가는 방법, 좋은 시기, 일수별 코스.',
     '<strong>람동 여행지</strong>는 이제 달랏만이 아닙니다. 2025년 7월 1일 람동, 빈투언, 닥농이 하나로 합쳐져, 한 성 안에 소나무 언덕, 차밭, 모래언덕, 바다, 섬, 화산까지 있습니다. '
     '이 글은 가 볼 만한 30곳을 골라 5개 지역으로 묶었습니다. 가까운 곳끼리 엮을 수 있게 참고 입장료와 상세 글 링크를 함께 정리했습니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('람동', '통합 후 람동성 가 볼 만한 30곳을 5개 지역별로: 참고 입장료, 가는 방법, 좋은 시기, 코스 짜기.'))
