"""Bản tiếng Anh + tiếng Hàn của /blog/thue-do-chup-anh-da-lat/ (dịch từ bài tiếng Việt đã kiểm chứng 12/12/2026).
Bảng danh bạ: giữ nguyên tên, số điện thoại, số sao từ tools/danhba_dalat.py (THUE_DO, MAY_ANH); chỉ dịch mô tả,
địa chỉ tiếng Anh viết không dấu, tiếng Hàn giữ địa chỉ gốc (đưa tài xế xem)."""
import os, sys, re, html, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make, ROOT
from danhba_dalat import THUE_DO, MAY_ANH, local, pretty

SLUG = 'thue-do-chup-anh-da-lat'
DATE = '2026-12-20'
VI = '../../../blog/'
VI_NOTE = {'en': ' (in Vietnamese)', 'ko': '(베트남어)'}


def L(lang, slug, text, anchor=''):
    if os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html')):
        return '<a href="../%s/index.html%s">%s</a>' % (slug, anchor, text)
    return '<a href="%s%s/index.html">%s</a>%s' % (VI, slug, text, VI_NOTE[lang])


def noacc(s):
    s = s.replace('Đ', 'D').replace('đ', 'd')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def addr_txt(lang, addr):
    if lang == 'en':
        a = noacc(addr).replace(' – Da Lat', ', Da Lat').replace('khu quy hoach duong', 'planned area,').replace('khu quy hoach', 'planned area').replace('Lo ', 'Lot ')
        return a if 'Da Lat' in a else a + ', Da Lat'
    return addr + ('' if 'Đà Lạt' in addr else ', 달랏')


DESC = {
    'en': {'Cho thuê trang phục': 'Outfit rental', 'Đồ nữ đi chơi, chụp ảnh': 'Women\'s outfits for outings and photos', 'Đồ nữ': 'Women\'s outfits',
           'Thuê đồ + chụp ảnh ngoại cảnh': 'Outfit rental + outdoor photo shoots', 'Đồ chụp hình': 'Photo outfits',
           'Đồ đi chơi, chụp ảnh': 'Outfits for outings and photos', 'Đồ du lịch, chụp ảnh': 'Travel and photo outfits',
           'Trang phục + phụ kiện': 'Outfits + accessories', 'Váy': 'Dresses', 'Việt phục, áo dài cổ': 'Viet phuc, traditional ao dai',
           'Máy ảnh': 'Cameras'},
    'ko': {'Cho thuê trang phục': '의상 대여', 'Đồ nữ đi chơi, chụp ảnh': '여성 나들이·촬영 의상', 'Đồ nữ': '여성 의상',
           'Thuê đồ + chụp ảnh ngoại cảnh': '의상 대여 + 야외 촬영', 'Đồ chụp hình': '촬영 의상',
           'Đồ đi chơi, chụp ảnh': '나들이·촬영 의상', 'Đồ du lịch, chụp ảnh': '여행·촬영 의상',
           'Trang phục + phụ kiện': '의상 + 소품', 'Váy': '드레스', 'Việt phục, áo dài cổ': '비엣푹, 전통 아오자이',
           'Máy ảnh': '카메라'},
}
HEAD = {'en': ('Shop', 'Address', 'Contact', 'Google Maps'), 'ko': ('가게', '주소', '연락처', '구글 지도')}
NOTE = {
    'en': ('<p class="note">Details come from each shop\'s Google Maps page (checked October–December 2026); stars and review counts are left by customers. '
           'Call to ask about prices and the deposit, and look at the outfit or camera before renting. '
           'Phone numbers are Vietnamese; most shops also reply on Zalo. Wrong details or want an update? Message the <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel Facebook page</a>.</p>'),
    'ko': ('<p class="note">정보는 각 가게의 구글 지도 페이지(2026년 10–12월 확인)에서 가져왔고, 별점과 리뷰 수는 손님들이 남긴 것입니다. '
           '빌리기 전에 전화로 가격과 보증금을 물어보고 옷이나 카메라를 직접 확인하세요. '
           '전화번호는 베트남 번호이며, 대부분 잘로(Zalo) 메시지로도 답합니다. 정보가 틀렸거나 수정이 필요하면 <a href="https://www.facebook.com/ladotravel" rel="noopener" target="_blank">LaDo Travel 페이스북</a>으로 알려 주세요.</p>'),
}


def table(lang, rows, note=True):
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
                   % (html.escape(name), html.escape(DESC[lang][desc]), html.escape(addr_txt(lang, addr)), contact, maps,
                      star.replace(',', '.'), n.replace('.', ',')))
    out.append('</tbody></table></div>')
    if note:
        out.append(NOTE[lang])
    return '\n'.join(out)


SRC = [
    'https://www.google.com/maps/search/thu%C3%AA+v%C3%A1y+ch%E1%BB%A5p+%E1%BA%A3nh/@11.9404,108.4383,14z',
    'https://toplist.vn/top-list/cua-hang-cho-thue-dam-vay-phu-kien-du-lich-gia-re-tai-lam-dong-58689.htm',
    'https://mia.vn/cam-nang-du-lich/lac-hu-co-tran-da-lat-21681',
    'https://mia.vn/cam-nang-du-lich/hongkong-co-tran-da-lat-21692',
    'https://www.vietnamairlines.com/go/vi/plan-book/travel/travel-guide/check-in-da-lat',
]

# ---------------- ENGLISH ----------------
e = lambda s, t, a='': L('en', s, t, a)
en_body = f'''
<h2 id="t1">Quick facts</h2><p class="tip">🧭 Part of the guide <a href="../thue-xe-da-lat/index.html">Da Lat vehicle rental – every option compared</a>. 📞 Need to call now? See the <a href="#t7">list of 14 outfit rental shops</a> and <a href="#t8">camera rental shops</a> with phone numbers and Zalo.</p>
<div class="tblwrap"><table><thead><tr><th>Item</th><th>Details (for reference)</th></tr></thead><tbody>
<tr><td>Travel outfits, maxi dresses, fashion dresses</td><td>About 50,000–120,000 VND per day; some shops include one accessory</td></tr>
<tr><td>Period costumes, Viet phuc</td><td>About 100,000–200,000 VND per outfit at themed cafés and studios</td></tr>
<tr><td>High-end party dresses</td><td>Higher; some places about 200,000–500,000 VND</td></tr>
<tr><td>Extra accessories</td><td>About 10,000–30,000 VND per item (hats, baskets, scarves, jewellery…)</td></tr>
<tr><td>Outfit + photo shoot + make-up package</td><td>Some studios from about 850,000 VND per package</td></tr>
<tr><td>Where the shops are</td><td>Around Yersin, Hai Ba Trung and Nguyen Van Troi streets, near the centre</td></tr>
</tbody></table></div>
<p class="note">Prices are compiled from travel guides and shop pages and are for reference only; every shop and every outfit is priced differently. Ask about the price, deposit and return time before renting.</p>

<h2 id="t2">What can you rent?</h2>
<ul><li><strong>Travel dresses:</strong> long maxi dresses, floral dresses, princess-style dresses, boho sets, vintage outfits, matching couple outfits.</li>
<li><strong>Ao dai and Viet phuc:</strong> traditional ao dai, modern ao dai and Viet phuc (historical Vietnamese dress such as the nhat binh and ao tac) – good for old villas, Bao Dai's palaces and Tet (Lunar New Year).</li>
<li><strong>Period costumes and qipao:</strong> many themed cafés and film-set style venues rent outfits on the spot.</li>
<li><strong>Mongolian-style and farm outfits:</strong> suit grassy hills, flower fields and strawberry farms; some shops rent them with a full set of accessories.</li>
<li><strong>Party and evening dresses:</strong> for weddings, anniversaries or a glamorous shoot.</li>
<li><strong>Accessories:</strong> straw hats, berets, rattan baskets, boho scarves, hair clips, earrings, necklaces, shoes; with period costumes some shops lend paper fans, umbrellas and old suitcases.</li></ul>

<h2 id="t3">Reference rental prices</h2>
<div class="tblwrap"><table><thead><tr><th>Type</th><th>Reference price</th><th>Notes</th></tr></thead><tbody>
<tr><td>Maxi dresses, travel outfits</td><td>About 50,000–120,000 VND/day</td><td>Some shops include one accessory</td></tr>
<tr><td>Mongolian-style and themed outfits</td><td>A little more than travel outfits</td><td>Usually with a full set of accessories</td></tr>
<tr><td>Period costumes (at themed venues)</td><td>About 100,000–200,000 VND/outfit</td><td>Some offer hair styling and make-up too</td></tr>
<tr><td>High-end party dresses</td><td>About 200,000–500,000 VND</td><td>Depends on design and condition</td></tr>
<tr><td>Single accessories</td><td>About 10,000–30,000 VND/item</td><td>Many shops add them free with an outfit</td></tr>
</tbody></table></div>
<p>Around holidays, Tet and the cherry blossom season (roughly late December – February) the best designs go early – message the shop a few days ahead to hold an outfit, especially Tet outfits and ao dai.</p>

<h2 id="t4">How renting and deposits work</h2>
<ol><li><strong>Look at designs first:</strong> most shops post their outfits on Facebook, Instagram or TikTok, or send photos over Zalo; pick 2–3 designs and your size in advance.</li>
<li><strong>Try them on at the shop:</strong> many shops encourage you to come in so the outfit fits well; some deliver and collect within the centre.</li>
<li><strong>Pay a deposit:</strong> usually cash or an ID document – ask exactly how much and keep the receipt.</li>
<li><strong>Ask about the return time:</strong> by the day or by the session, and whether late returns cost extra.</li>
<li><strong>Check the outfit</strong> before leaving: tears, stains, zips – take photos.</li>
<li><strong>Look after it:</strong> torn outfits or stains that won't wash out may cost you the deposit or a fee; don't wash it yourself, the shop cleans and irons it after you return it.</li></ol>

<h2 id="t5">What to wear at each photo spot</h2>
<div class="tblwrap"><table><thead><tr><th>Photo spot</th><th>Suitable outfits</th></tr></thead><tbody>
<tr><td>{e('doi-che-cau-dat', 'Cau Dat tea hills')}, {e('doi-co-hong-da-lat', 'pink grass hills')}</td><td>White maxi dress, floral dress, straw hat, flowing scarf</td></tr>
<tr><td>{e('ga-da-lat', 'Da Lat railway station')}, French villas, the Teachers' College</td><td>Vintage outfits, ao dai, wool dresses, berets</td></tr>
<tr><td>{e('dinh-bao-dai-da-lat', "Bao Dai's palaces")}</td><td>Ao dai, Viet phuc; some palaces rent royal costumes on site</td></tr>
<tr><td>{e('ho-tuyen-lam-da-lat', 'Tuyen Lam Lake')}, pine forests</td><td>Earth-tone maxi dresses, boho outfits, thin sweaters</td></tr>
<tr><td>{e('mai-anh-dao-da-lat', 'Cherry blossom')} season, Tet</td><td>Red or white ao dai, Viet phuc, pastel dresses</td></tr>
<tr><td>{e('san-may-da-lat', 'Cloud-hunting hills')} at sunrise</td><td>Long light-coloured dresses, but <strong>wear a warm layer on top</strong> – early mornings are only about 10–15°C</td></tr>
</tbody></table></div>

<h2 id="t6">Tips for better photos</h2>
<ul><li><strong>Golden hours:</strong> about 7:00–9:00 in the morning or 15:00–16:30 in the afternoon, when the low sun gives soft, warm light.</li>
<li><strong>Wear shoes you can climb in</strong> (trainers, sandals with a back strap) and bring nice shoes to change into for photos – many hills and dirt paths are slippery.</li>
<li><strong>Stay warm:</strong> Da Lat is cold in the morning and evening; choose outfits that still look good with a sweater or wool coat over them.</li>
<li><strong>Rainy season</strong> (about May – October): avoid very long dresses and very light colours that pick up mud; shoot in the morning before the afternoon rain.</li>
<li><strong>Respect the places you shoot:</strong> don't step on flower beds or tea rows; ask before shooting in gardens and private homes; many places charge a photo fee.</li></ul>

<h2 id="t7">Outfit rental shops in Da Lat</h2>
<p>The shops below have many good reviews on Google Maps, and most are near the centre. Call or message on Zalo to see designs, ask prices and hold an outfit in advance.</p>
''' + table('en', THUE_DO, note=False) + '''
<h2 id="t8">Renting a camera to shoot yourself</h2>
<p>If you want better photos than your phone without hiring a photographer, you can rent a camera by the day from the shops below (ask about the price, deposit and how to use it):</p>
''' + table('en', MAY_ANH) + '''
'''
en_faq = [
    ('How much does it cost to rent photo outfits in Da Lat?', 'Travel outfits and maxi dresses are usually about 50,000–120,000 VND per day, some with one accessory included; period costumes at themed venues about 100,000–200,000 VND per outfit; high-end party dresses 200,000–500,000 VND in some places. Prices depend on the shop and design.'),
    ('Do I need to pay a deposit to rent outfits in Da Lat?', 'Usually yes, in cash or with an ID document. Torn outfits or stains that won\'t wash out may cost you the deposit or a fee – ask before renting.'),
    ('Where are the outfit rental shops in Da Lat?', 'Many are around Yersin, Hai Ba Trung and Nguyen Van Troi streets and other roads near the centre. This guide lists 14 shops with addresses and phone numbers.'),
    ('What should I rent for photos in Da Lat?', 'Tea and grass hills suit maxi dresses, floral dresses and straw hats; the railway station and old villas suit vintage outfits and ao dai; cherry blossom season and Tet suit ao dai and Viet phuc. For early cloud hunting, wear a warm layer on top.'),
    ('Can I rent a camera in Da Lat?', 'Yes. Some shops near the centre rent cameras by the day; this guide lists them with phone numbers. Ask about the price and deposit and ask them to show you how to use it before you go.'),
]
en_toc = [('t1', 'Quick facts'), ('t2', 'What can you rent?'), ('t3', 'Reference prices'), ('t4', 'Renting and deposits'),
          ('t5', 'What to wear at each spot'), ('t6', 'Tips for better photos'), ('t7', 'Outfit rental shops'), ('t8', 'Camera rental')]
en_more = [('thue-xe-da-lat', 'Da Lat vehicle rental: every option compared'), ('thue-xe-may-da-lat', 'Da Lat motorbike rental'),
           ('doi-che-cau-dat', 'Cau Dat tea hills'), ('mai-anh-dao-da-lat', 'Da Lat cherry blossoms'), ('ga-da-lat', 'Da Lat railway station'),
           ('dinh-bao-dai-da-lat', "Bao Dai's palaces in Da Lat"), ('san-may-da-lat', 'Cloud hunting in Da Lat')]
en_src = list(zip(SRC, [
    'Google Maps – photo outfit rental shops in Da Lat (checked 12/12/2026)',
    'Toplist – dress and travel accessory rental shops in Lam Dong (in Vietnamese)',
    'MIA.vn – Lac Hu Co Tran: period costume rental 100,000–200,000 VND per outfit (in Vietnamese)',
    'MIA.vn – Hongkong Co Tran 1994: qipao rental, borrowed accessories (in Vietnamese)',
    'Vietnam Airlines – Da Lat check-in spots (best times, royal costume rental, in Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat Photo Outfit Rental 2026: Dresses, Ao Dai, Prices, Shops | LaDo',
     'Da Lat photo outfit rental – dresses, ao dai, Viet phuc and accessories: prices, how to rent and a list of shops',
     'Rent maxi dresses, ao dai, Viet phuc, period costumes and photo accessories in Da Lat: reference prices from about 50,000–120,000 VND per day, '
     'how renting and deposits work, outfit ideas for each photo spot and 14 shops with addresses and phone numbers.',
     'Don\'t want to carry a suitcase of dresses to Da Lat? The city has plenty of <strong>photo outfit rental shops</strong>: maxi dresses, princess-style dresses, boho sets, '
     'ao dai, Viet phuc and period costumes, plus hats, baskets, scarves and jewellery. Travel outfits usually cost only about <strong>50,000–120,000 VND per day</strong>. '
     'This guide helps you pick outfits for each photo spot, explains how renting works and gives you a list of shops to contact directly.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Services', 'Maxi dresses, ao dai, Viet phuc, period costumes and accessories: reference prices, how to rent, outfits for each spot and 14 shops with phone numbers.'))

# ---------------- KOREAN ----------------
k = lambda s, t, a='': L('ko', s, t, a)
ko_body = f'''
<h2 id="t1">한눈에 보기</h2><p class="tip">🧭 이 글은 <a href="../thue-xe-da-lat/index.html">달랏 차량 대여 – 모든 종류 비교</a> 가이드의 일부입니다. 📞 바로 연락하고 싶다면 전화번호와 잘로가 있는 <a href="#t7">의상 대여점 14곳</a>과 <a href="#t8">카메라 대여점</a>을 보세요.</p>
<div class="tblwrap"><table><thead><tr><th>항목</th><th>정보(참고용)</th></tr></thead><tbody>
<tr><td>여행복, 맥시 드레스, 패션 드레스</td><td>하루 약 50,000–120,000동, 소품 1개를 포함해 주는 가게도 있음</td></tr>
<tr><td>고전 의상, 비엣푹(베트남 전통 의상)</td><td>테마 카페·스튜디오에서 한 벌 약 100,000–200,000동</td></tr>
<tr><td>고급 파티 드레스</td><td>더 비쌈, 약 200,000–500,000동인 곳도 있음</td></tr>
<tr><td>추가 소품</td><td>개당 약 10,000–30,000동(모자, 바구니, 스카프, 액세서리…)</td></tr>
<tr><td>의상 + 촬영 + 메이크업 패키지</td><td>약 850,000동부터인 스튜디오도 있음</td></tr>
<tr><td>가게가 모인 곳</td><td>시내 가까운 이에르생(Yersin), 하이바쯩(Hai Bà Trưng), 응우옌반쪼이(Nguyễn Văn Trỗi) 거리 주변</td></tr>
</tbody></table></div>
<p class="note">가격은 여행 안내서와 가게 소개 페이지를 모은 참고용이며, 가게와 의상마다 다릅니다. 빌리기 전에 가격, 보증금, 반납 시간을 물어보세요.</p>

<h2 id="t2">무엇을 빌릴 수 있나요?</h2>
<ul><li><strong>여행용 드레스:</strong> 긴 맥시 드레스, 잔꽃무늬 원피스, 공주풍 드레스, 보헤미안 세트, 빈티지 의상, 커플룩.</li>
<li><strong>아오자이, 비엣푹:</strong> 전통 아오자이, 개량 아오자이, 비엣푹(녓빈, 아오떡 등 베트남 옛 의복) – 오래된 빌라, 바오다이 궁전, 뗏(설날)에 잘 어울립니다.</li>
<li><strong>고전 의상, 치파오:</strong> 많은 테마 카페와 세트장형 명소에서 그 자리에서 의상을 빌려줍니다.</li>
<li><strong>몽골풍 의상, 농장 의상:</strong> 풀 언덕, 꽃밭, 딸기 농장에 어울리며, 소품까지 함께 빌려주는 가게도 있습니다.</li>
<li><strong>파티·이브닝 드레스:</strong> 결혼식, 기념일, 화려한 촬영용.</li>
<li><strong>소품:</strong> 밀짚모자, 베레모, 등나무 바구니, 보헤미안 스카프, 머리핀, 귀걸이, 목걸이, 신발; 고전 의상을 빌리면 종이부채, 우산, 옛날 가방을 빌려주는 가게도 있습니다.</li></ul>

<h2 id="t3">대여료 참고</h2>
<div class="tblwrap"><table><thead><tr><th>종류</th><th>참고 가격</th><th>비고</th></tr></thead><tbody>
<tr><td>맥시 드레스, 여행복</td><td>하루 약 50,000–120,000동</td><td>소품 1개 포함인 가게도 있음</td></tr>
<tr><td>몽골풍·테마 의상</td><td>여행복보다 조금 비쌈</td><td>보통 소품 일체 포함</td></tr>
<tr><td>고전 의상(테마 명소)</td><td>한 벌 약 100,000–200,000동</td><td>헤어·메이크업 서비스가 있는 곳도 있음</td></tr>
<tr><td>고급 파티 드레스</td><td>약 200,000–500,000동</td><td>디자인과 상태에 따라 다름</td></tr>
<tr><td>소품 낱개</td><td>개당 약 10,000–30,000동</td><td>의상을 빌리면 무료로 주는 가게가 많음</td></tr>
</tbody></table></div>
<p>연휴, 뗏, 벚꽃(마이안다오) 시즌(대략 12월 말 – 2월)에는 예쁜 의상이 빨리 나갑니다 – 며칠 전에 가게에 메시지를 보내 맡아 두세요. 특히 뗏 의상과 아오자이.</p>

<h2 id="t4">빌리는 방법과 보증금</h2>
<ol><li><strong>먼저 디자인 보기:</strong> 대부분의 가게가 페이스북, 인스타그램, 틱톡에 의상을 올리거나 잘로로 사진을 보내 줍니다. 2–3벌과 사이즈를 미리 고르세요.</li>
<li><strong>가게에서 입어 보기:</strong> 몸에 잘 맞도록 직접 와서 입어 보라고 권하는 가게가 많고, 시내에서는 배달·수거해 주는 가게도 있습니다.</li>
<li><strong>보증금:</strong> 보통 현금이나 신분증 – 금액을 정확히 묻고 영수증을 챙기세요.</li>
<li><strong>반납 시간 확인:</strong> 하루 단위인지 반나절 단위인지, 늦게 반납하면 추가 요금이 있는지.</li>
<li><strong>가져가기 전에 의상 점검:</strong> 찢어진 곳, 얼룩, 지퍼 – 사진을 찍어 두세요.</li>
<li><strong>조심해서 다루기:</strong> 찢어지거나 지워지지 않는 얼룩이 생기면 보증금을 잃거나 배상해야 할 수 있습니다. 직접 빨지 마세요. 반납 후 가게에서 세탁·다림질합니다.</li></ol>

<h2 id="t5">촬영지별 추천 의상</h2>
<div class="tblwrap"><table><thead><tr><th>촬영지</th><th>어울리는 의상</th></tr></thead><tbody>
<tr><td>{k('doi-che-cau-dat', '꺼우닷 차밭')}, {k('doi-co-hong-da-lat', '핑크 그라스 언덕')}</td><td>흰 맥시 드레스, 잔꽃무늬 원피스, 밀짚모자, 날리는 스카프</td></tr>
<tr><td>{k('ga-da-lat', '달랏역')}, 프랑스풍 빌라, 사범대학</td><td>빈티지 의상, 아오자이, 모직 원피스, 베레모</td></tr>
<tr><td>{k('dinh-bao-dai-da-lat', '바오다이 궁전')}</td><td>아오자이, 비엣푹; 일부 궁전은 현장에서 왕실 의상을 빌려줌</td></tr>
<tr><td>{k('ho-tuyen-lam-da-lat', '뚜옌럼 호수')}, 소나무 숲</td><td>흙빛 맥시 드레스, 보헤미안 의상, 얇은 니트</td></tr>
<tr><td>{k('mai-anh-dao-da-lat', '벚꽃(마이안다오)')} 시즌, 뗏</td><td>빨간색·흰색 아오자이, 비엣푹, 파스텔 원피스</td></tr>
<tr><td>해 뜰 무렵 {k('san-may-da-lat', '운해 언덕')}</td><td>밝은색 긴 드레스, 단 <strong>겉에 따뜻한 옷을 입으세요</strong> – 이른 아침은 약 10–15°C</td></tr>
</tbody></table></div>

<h2 id="t6">사진을 잘 찍는 요령</h2>
<ul><li><strong>골든 아워:</strong> 아침 약 7:00–9:00, 오후 약 15:00–16:30. 비스듬한 햇살로 사진이 부드럽고 따뜻합니다.</li>
<li><strong>오르막에 편한 신발</strong>(운동화, 뒤끈 샌들)을 신고, 촬영용 예쁜 신발을 따로 챙기세요 – 언덕과 흙길이 미끄러운 곳이 많습니다.</li>
<li><strong>보온:</strong> 달랏은 아침저녁이 춥습니다. 니트나 모직 코트를 걸쳐도 예쁜 옷을 고르세요.</li>
<li><strong>우기</strong>(약 5–10월): 너무 긴 드레스나 진흙이 잘 묻는 아주 밝은 색은 피하고, 오후 비가 오기 전 아침에 촬영하세요.</li>
<li><strong>촬영지 존중:</strong> 꽃밭이나 차밭을 밟지 말고, 정원이나 민가에서는 먼저 물어보세요. 촬영료를 받는 곳이 많습니다.</li></ul>

<h2 id="t7">달랏 촬영 의상 대여점 목록</h2>
<p>아래 가게들은 구글 지도에 좋은 리뷰가 많고 대부분 시내 가까이에 있습니다. 전화나 잘로 메시지로 디자인을 보고 가격을 물어 미리 맡아 두세요.</p>
''' + table('ko', THUE_DO, note=False) + '''
<h2 id="t8">카메라를 빌려 직접 찍기</h2>
<p>사진사를 고용하지 않고 휴대폰보다 좋은 사진을 원한다면 아래 가게에서 하루 단위로 카메라를 빌릴 수 있습니다(가격, 보증금, 사용법을 물어보세요):</p>
''' + table('ko', MAY_ANH) + '''
'''
ko_faq = [
    ('달랏에서 촬영 의상을 빌리면 얼마인가요?', '여행복, 맥시 드레스는 보통 하루 약 50,000–120,000동이며 소품 1개를 포함해 주는 가게도 있습니다. 테마 명소의 고전 의상은 한 벌 약 100,000–200,000동, 고급 파티 드레스는 200,000–500,000동인 곳도 있습니다. 가게와 디자인에 따라 다릅니다.'),
    ('달랏에서 의상을 빌릴 때 보증금이 필요한가요?', '보통 필요하며 현금이나 신분증으로 냅니다. 찢어지거나 지워지지 않는 얼룩이 생기면 보증금을 잃거나 배상해야 할 수 있으니 빌리기 전에 물어보세요.'),
    ('달랏 의상 대여점은 어디에 모여 있나요?', '시내 가까운 이에르생, 하이바쯩, 응우옌반쪼이 거리와 주변 길에 많습니다. 이 글에 주소와 전화번호가 있는 14곳의 목록이 있습니다.'),
    ('달랏 여행 사진에는 어떤 옷을 빌리면 좋나요?', '차밭과 풀 언덕에는 맥시 드레스, 잔꽃무늬 원피스, 밀짚모자; 달랏역과 오래된 빌라에는 빈티지 의상과 아오자이; 벚꽃 시즌과 뗏에는 아오자이와 비엣푹이 어울립니다. 새벽 운해를 보러 갈 때는 겉에 따뜻한 옷을 입으세요.'),
    ('달랏에서 카메라를 빌릴 수 있나요?', '네. 시내 가까운 몇몇 가게가 하루 단위로 카메라를 빌려줍니다. 이 글에 전화번호와 함께 목록이 있습니다. 가격과 보증금을 묻고, 출발 전에 사용법을 알려 달라고 하세요.'),
]
ko_toc = [('t1', '한눈에 보기'), ('t2', '빌릴 수 있는 것'), ('t3', '대여료 참고'), ('t4', '빌리는 방법과 보증금'),
          ('t5', '촬영지별 추천 의상'), ('t6', '사진 요령'), ('t7', '의상 대여점 목록'), ('t8', '카메라 대여')]
ko_more = [('thue-xe-da-lat', '달랏 차량 대여: 모든 종류 비교'), ('thue-xe-may-da-lat', '달랏 오토바이 대여'),
           ('doi-che-cau-dat', '꺼우닷 차밭'), ('mai-anh-dao-da-lat', '달랏 벚꽃(마이안다오)'), ('ga-da-lat', '달랏역'),
           ('dinh-bao-dai-da-lat', '달랏 바오다이 궁전'), ('san-may-da-lat', '달랏 운해')]
ko_src = list(zip(SRC, [
    '구글 지도 – 달랏 촬영 의상 대여점 (2026.12.12 확인)',
    'Toplist – 럼동성 드레스·여행 소품 대여점 (베트남어)',
    'MIA.vn – 락흐 꼬짠: 고전 의상 대여 한 벌 100,000–200,000동 (베트남어)',
    'MIA.vn – 홍콩 꼬짠 1994: 치파오 대여, 소품 대여 (베트남어)',
    'Vietnam Airlines – 달랏 체크인 명소 (좋은 시간대, 왕실 의상 대여, 베트남어)']))

make('ko', SLUG, DATE,
     '달랏 촬영 의상 대여 2026: 드레스, 아오자이, 가격, 가게 | LaDo',
     '달랏 촬영 의상 대여 – 드레스, 아오자이, 비엣푹, 소품: 가격, 빌리는 방법, 가게 목록',
     '달랏에서 맥시 드레스, 아오자이, 비엣푹, 고전 의상, 촬영 소품 빌리기: 하루 약 50,000–120,000동부터의 참고 가격, 빌리는 방법과 보증금, 촬영지별 추천 의상, 주소·전화번호가 있는 가게 14곳.',
     '달랏에 드레스를 가득 담은 가방을 들고 가기 싫다면? 달랏에는 <strong>촬영 의상 대여점</strong>이 아주 많습니다. 맥시 드레스, 공주풍 드레스, 보헤미안 세트, '
     '아오자이, 비엣푹, 고전 의상에 모자, 바구니, 스카프, 액세서리까지. 여행복은 보통 <strong>하루 약 50,000–120,000동</strong>이면 됩니다. '
     '이 글에서 촬영지별로 어울리는 옷을 고르고, 빌리는 방법을 알아보고, 직접 연락할 수 있는 가게 목록을 확인하세요.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('서비스', '맥시 드레스, 아오자이, 비엣푹, 고전 의상, 소품: 참고 가격, 빌리는 방법, 촬영지별 의상, 전화번호가 있는 가게 14곳.'))

from builder import check_links
print('broken:', check_links())
