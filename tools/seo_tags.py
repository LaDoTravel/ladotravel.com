"""Tối ưu thẻ SEO trên mọi trang (chạy tự động từ ui_ux.run()).

- <title> dài hơn 65 ký tự: bỏ đuôi " | LaDo" (thương hiệu vẫn có ở og:site_name).
- <meta name="description"> dài hơn 158 ký tự: cắt ở dấu ; , – gần nhất để Google không cắt giữa câu
  (og:description giữ nguyên bản đầy đủ).
- Bài viết: thêm article:published_time / article:modified_time theo schema.
- Bài viết: ảnh chia sẻ riêng (og.png trong thư mục bài, 1200x630, có tiêu đề bài),
  gắn vào og:image, twitter:image và "image" của schema.
Chạy nhiều lần không sao (idempotent).
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import glob
import hashlib
import html
import json
import os
import re

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://ladotravel.com'
BG = (31, 58, 46)
YEL = (243, 182, 49)
F_VI = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
F_VI2 = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
F_KO = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F_KO2 = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
TAG = {'vi': 'Cẩm nang du lịch Đà Lạt – Lâm Đồng',
       'en': 'Da Lat & Lam Dong travel guide',
       'ko': '달랏 · 람동 여행 가이드'}
_logo = None
# Bài về MỘT địa điểm: nút chỉ đường Google Maps ngay dưới đoạn mở đầu (vi/en/ko cùng slug).
MAPQ = {
    'cap-treo-da-lat-thien-vien-truc-lam': 'Ga cáp treo Đà Lạt',
    'cho-dem-da-lat': 'Chợ đêm Đà Lạt',
    'doi-che-cau-dat': 'Đồi chè Cầu Đất Đà Lạt',
    'doi-che-tam-chau-bao-loc': 'Đồi chè Tâm Châu Bảo Lộc',
    'ga-da-lat': 'Ga Đà Lạt',
    'ho-ta-dung': 'Hồ Tà Đùng',
    'ho-tuyen-lam-da-lat': 'Hồ Tuyền Lâm Đà Lạt',
    'ho-xuan-huong-da-lat': 'Hồ Xuân Hương Đà Lạt',
    'khu-du-lich-la-phong-da-lat': 'Khu du lịch Lá Phong Đà Lạt',
    'khu-du-lich-rung-madagui': 'Khu du lịch rừng Madagui',
    'lang-cu-lan-da-lat': 'Làng Cù Lần Đà Lạt',
    'lang-hoa-van-thanh-da-lat': 'Làng hoa Vạn Thành Đà Lạt',
    'mong-dao-nguyen-da-lat': 'Mộng Đào Nguyên Đà Lạt',
    'nui-langbiang-da-lat': 'Khu du lịch Langbiang Đà Lạt',
    'thac-bobla-di-linh': 'Thác Bobla Di Linh',
    'thac-dambri-bao-loc': 'Thác Đambri Bảo Lộc',
    'thac-pongour': 'Thác Pongour Lâm Đồng',
    'thung-lung-vang-ho-suoi-vang': 'Thung Lũng Vàng Đà Lạt',
    'vuon-cam-tu-cau-trai-mat-da-lat': 'Vườn cẩm tú cầu Trại Mát Đà Lạt',
    'vuon-hoa-thanh-pho-da-lat': 'Vườn hoa thành phố Đà Lạt',
    'vuon-quoc-gia-bidoup-nui-ba': 'Vườn quốc gia Bidoup Núi Bà',
    'the-florest-hoa-trong-rung-da-lat': 'The Florest Hoa Trong Rừng Tà Nung',
    'cao-nguyen-hoa-da-lat': 'Cao Nguyên Hoa Đà Lạt',
    'dinh-bao-dai-da-lat': 'Dinh III Bảo Đại Đà Lạt',
    'doi-co-hong-da-lat': 'Đồi Cỏ Hồng Đà Lạt',
    'doi-da-phu-da-lat': 'Đồi Đa Phú Đà Lạt',
    'doi-du-sinh-da-lat': 'Đồi Du Sinh Đà Lạt',
    'doi-thien-phuc-duc-da-lat': 'Đồi Thiên Phúc Đức Đà Lạt',
    'thung-lung-tinh-yeu-doi-mong-mo': 'Thung Lũng Tình Yêu Đà Lạt',
    'deo-ta-nung-da-lat': 'Đèo Tà Nung Đà Lạt',
    'dao-phu-quy': 'Đảo Phú Quý',
}
# Không thêm nút chỉ đường cho điểm đang cấm/rào (vd. dinh-pinhatt-da-lat).
# Liên hệ chính thức (Google Maps, xem 13/12/2026): slug -> [(tên, điện thoại, website)]
CONTACT = {
    'thac-dak-glun': [("KDL thác Đắk G'Lung", '+842616299888', 'https://dakglung.vn/')],
    'thac-prenn-da-lat': [('KDL thác Prenn', '+84949753587', '')],
    'thac-datanla-da-lat': [('KDL thác Datanla', '+84981166068', 'https://dalattourist.com.vn/')],
    'thac-da-lat': [('KDL thác Datanla', '+84981166068', 'https://dalattourist.com.vn/'), ('KDL thác Prenn', '+84949753587', '')],
    'nui-langbiang-da-lat': [('KDL Lang Biang', '+842633839456', 'https://dalattourist.com.vn/')],
    'thung-lung-vang-ho-suoi-vang': [('Thung Lũng Vàng', '+84975152174', 'http://thunglungvang.vn/')],
    'cap-treo-da-lat-thien-vien-truc-lam': [('KDL Cáp treo Đà Lạt', '+84966984212', ''), ('Thiền viện Trúc Lâm', '+842633827565', '')],
    'vuon-hoa-thanh-pho-da-lat': [('Vườn hoa Đà Lạt', '+842633837771', 'https://vuonhoathanhphodalat.com.vn/')],
    'thung-lung-tinh-yeu-doi-mong-mo': [('Đồi Mộng Mơ', '+842633821448', '')],
    'cao-nguyen-hoa-da-lat': [('Cao Nguyên Hoa', '+84983855556', 'https://caonguyenhoadalat.com/')],
    'the-florest-hoa-trong-rung-da-lat': [('The Florest', '+84986757906', 'http://theflorest.com.vn/')],
    'khu-du-lich-la-phong-da-lat': [('KDL Lá Phong', '+84901233994', '')],
    'vuon-cam-tu-cau-trai-mat-da-lat': [('Vườn cẩm tú cầu', '+84983814396', '')],
    'vuon-quoc-gia-bidoup-nui-ba': [('VQG Bidoup – Núi Bà', '+842633747449', 'http://bidouptour.com/')],
    'khu-du-lich-rung-madagui': [('Madagui', '+842633709444', 'http://www.madagui.com.vn/')],
    'thac-dambri-bao-loc': [('KDL thác Đambri', '', 'http://dambri.com.vn/')],
    'thac-bobla-di-linh': [('Thác Bobla', '+84945391616', '')],
}
CONL = {'vi': ('📞 Liên hệ trực tiếp', 'theo Google Maps, 12/2026'), 'en': ('📞 Contact directly', 'from Google Maps, Dec 2026'), 'ko': ('📞 직접 문의', '구글 지도 기준, 2026년 12월')}


def fmt_phone(p):
    d = '0' + p[3:] if p.startswith('+84') else p
    if d.startswith('02') and len(d) == 11:
        return '%s %s %s' % (d[:4], d[4:8], d[8:])
    return '%s %s %s' % (d[:4], d[4:7], d[7:])


def contact_html(slug, lang):
    parts = []
    for name, ph, web in CONTACT[slug]:
        bits = []
        if ph:
            bits.append('<a href="tel:%s">%s</a>' % (ph, fmt_phone(ph)))
        if web:
            host = re.sub(r'^https?://(www\.)?', '', web).rstrip('/')
            bits.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (web, host))
        parts.append('<b>%s</b>: %s' % (esc(name), ' · '.join(bits)))
    lab, note = CONL[lang]
    return '<!-- contact --><p class="contact">%s – %s <small>(%s)</small></p><!-- /contact -->' % (lab, ' &nbsp;|&nbsp; '.join(parts), note)


# Lưu ý đi rừng / bãi cỏ (vùng Lạc Dương cũ và các điểm có đi rừng)
FOREST_SLUGS = {'nui-langbiang-da-lat', 'nui-dai-binh-bao-loc', 'vuon-quoc-gia-bidoup-nui-ba', 'lang-cu-lan-da-lat', 'thung-lung-vang-ho-suoi-vang',
                'mong-dao-nguyen-da-lat', 'doi-thien-phuc-duc-da-lat', 'doi-da-phu-da-lat', 'doi-du-sinh-da-lat', 'khu-du-lich-rung-madagui',
                'du-lich-sinh-thai-ben-vung-lam-dong', 'thac-pongour', 'deo-ta-nung-da-lat', 'tour-mao-hiem-da-lat'}
FOREST = {
    'vi': ('🌿 <b>Đi rừng, bãi cỏ – chuẩn bị một chút là yên tâm:</b> mùa mưa (khoảng tháng 5 – 10), lối mòn trong rừng và ven suối có thể có <b>vắt</b>; '
           'bãi cỏ, bìa rừng có côn trùng đốt như <b>ruồi vàng</b>, muỗi (hay đốt lúc sáng sớm và chiều muộn). Mặc quần dài, tất cao kéo trùm ống quần, giày kín, '
           'xịt chống côn trùng lên tất và ống quần. Đi theo lối có sẵn; dùng nhà vệ sinh ở khu du lịch, quán, trạm dừng thay vì vào bụi cỏ; chỉ cắm trại ở khu được phép, '
           'không tự ý đi đường mòn vào rừng. Bị vắt bám: đừng giật mạnh, lấy móng tay gạt từ phía đầu miệng vắt cho nhả ra rồi rửa sạch, sát trùng – vắt gây khó chịu nhưng hiếm khi nguy hiểm.'),
    'en': ('🌿 <b>Forest trails and grassy areas – a little preparation goes a long way:</b> in the rainy season (about May – October) forest paths and stream banks may have <b>leeches</b>; '
           'grass and forest edges have biting insects such as black flies and mosquitoes (most active early morning and late afternoon). Wear long trousers, long socks pulled over the cuffs, closed shoes, '
           'and insect repellent on socks and cuffs. Stay on marked paths, use the toilets at attractions, cafés and rest stops rather than going into the grass, camp only in permitted areas, '
           'and do not head into the forest on unmarked trails. If a leech attaches, do not yank it: slide a fingernail under the mouth end to release it, then wash and disinfect – annoying, rarely dangerous.'),
    'ko': ('🌿 <b>숲길·풀밭 – 조금만 준비하면 안심:</b> 우기(대략 5–10월)에는 숲길과 개울가에 <b>거머리</b>가 있을 수 있고, 풀밭·숲 가장자리에는 흡혈 파리, 모기 등이 있습니다(이른 아침, 늦은 오후에 활발). '
           '긴바지, 바짓단을 덮는 긴 양말, 막힌 신발을 착용하고 양말과 바짓단에 벌레 기피제를 뿌리세요. 정해진 길로만 다니고, 풀숲 대신 관광지·카페·휴게소 화장실을 이용하며, 허가된 곳에서만 캠핑하세요. '
           '거머리가 붙으면 세게 떼지 말고 손톱으로 입 쪽부터 밀어 떼어낸 뒤 씻고 소독하세요 – 불편하지만 위험한 경우는 드뭅니다.'),
}
FIRE_SLUGS = FOREST_SLUGS | {'ho-tuyen-lam-da-lat', 'tour-san-may-da-lat', 'doi-co-hong-da-lat', 'san-may-da-lat', 'dinh-pinhatt-da-lat', 'lich-trinh-da-lat'}
FIRE = {
    'vi': ('🔥 <b>Mùa khô trong rừng thông (khoảng tháng 12 – 4):</b> đây là cao điểm nguy cơ cháy rừng ở Đà Lạt – lớp lá thông rụng khô rất dễ bắt lửa, và mùa khô 2026 – 2027 được dự báo khô hạn kéo dài. '
           'Đầu mùa khô, các ban quản lý rừng thường chủ động <b>xử lý thực bì (đốt có kiểm soát)</b> và mở đường băng cản lửa: nếu thấy khói ở rìa rừng thông có người trông coi thì đó thường là việc này, không cần hoảng. '
           'Nếu thấy lửa cháy không có ai trông, hãy tránh xa, đi ngược chiều gió và gọi <b>114</b>. Du khách xin đừng đốt lửa, nướng BBQ hay thắp nến trong rừng thông; dập tắt hẳn và mang tàn thuốc theo; <b>mang chai nhựa, chai thủy tinh, mảnh kính về</b> – dưới nắng, chai nước hay mảnh kính có thể hội tụ ánh sáng như kính lúp làm bén lửa lá thông khô (lá thông có nhựa nên bắt lửa và cháy rất đượm); '
           'và chỉ cắm trại ở khu có dịch vụ, nơi được phép dùng lửa – không cắm trại tự phát.'),
    'en': ('🔥 <b>Dry season in the pine forests (about December – April):</b> this is the peak forest-fire risk period around Da Lat – dry pine needles catch fire very easily, and the 2026 – 2027 dry season is forecast to be long and dry. '
           'Early in the dry season, forest managers often carry out <b>controlled burning of undergrowth</b> and cut firebreaks: smoke at a pine-forest edge with workers nearby is usually this, no need to panic. '
           'If you see an unattended fire, move away upwind and call <b>114</b>. Please do not light fires, barbecue or candles in the pine forest; put cigarettes out fully and carry the butts away; <b>take plastic and glass bottles and broken glass with you</b> – in strong sun a water bottle or shard of glass can focus light like a magnifying glass and ignite dry, resinous pine needles; '
           'and camp only at managed campsites where fire is permitted – no wild camping.'),
    'ko': ('🔥 <b>건기의 소나무 숲(대략 12–4월):</b> 달랏 산불 위험이 가장 높은 시기로, 마른 솔잎은 불이 매우 잘 붙고 2026–2027년 건기는 길고 건조할 것으로 예보됐습니다. '
           '건기 초 산림 관리 기관이 <b>통제된 하층 식생 태우기</b>와 방화선 작업을 하기도 하니, 사람이 지키는 숲 가장자리의 연기는 대개 이 작업이므로 놀라지 마세요. '
           '지키는 사람 없는 불을 보면 바람이 불어오는 쪽으로 피하고 <b>114</b>에 신고하세요. 숲에서 불 피우기·바비큐·촛불은 삼가고, 담배는 완전히 끄고 꽁초는 가져가세요. <b>페트병·유리병·유리 조각도 꼭 가져가세요</b> – 강한 햇볕 아래에서 물병이나 유리 조각이 돋보기처럼 빛을 모아 송진이 많은 마른 솔잎에 불을 붙일 수 있습니다. 불 사용이 허가된 관리형 캠핑장에서만 캠핑하세요.'),
}
DRIVE_SLUGS = {'me-linh-coffee-garden-da-lat', 'san-bay-lien-khuong-ve-da-lat', 'tour-san-may-da-lat', 'thue-xe-may-da-lat', 'thue-xe-da-lat', 'thue-xe-tu-lai-da-lat', 'thue-xe-o-to-da-lat', 'thue-xe-dien-da-lat',
               'thue-xe-khong-can-bang-lai-da-lat', 'di-da-lat-bang-gi', 'deo-ta-nung-da-lat', 'xe-jeep-da-lat', 'san-may-da-lat', 'lich-trinh-da-lat', 'thue-xe-da-lat-di-nha-trang'}
DRIVE = {
    'vi': '🛑 <b>Đi đèo dốc:</b> kiểm tra phanh, lốp trước khi đi; không nhận xe thuê quá cũ; xe số về số thấp, xe ga mớm ga giữ 20–30 km/h và không bóp phanh liên tục. Xem <a href="/blog/di-deo-doc-da-lat-an-toan/">cách đi đèo dốc Đà Lạt an toàn</a>.',
    'en': '🛑 <b>Mountain passes:</b> check brakes and tyres first; refuse worn-out rental bikes; on manual bikes use a low gear downhill, on scooters keep 20–30 km/h with a touch of throttle and never hold the brakes all the way down.',
    'ko': '🛑 <b>고개길:</b> 출발 전 브레이크·타이어를 점검하고 낡은 렌털 오토바이는 거절하세요. 매뉴얼 오토바이는 내리막에서 저단 기어, 스쿠터는 시속 20–30km를 유지하며 브레이크를 계속 잡지 마세요.',
}


MAPL = {'vi': '📍 Chỉ đường Google Maps', 'en': '📍 Directions on Google Maps', 'ko': '📍 구글 지도 길찾기'}


def logo():
    global _logo
    if _logo is None:
        im = Image.open(os.path.join(ROOT, 'og.png')).convert('RGB').crop((262, 205, 945, 340))
        h = 58
        _logo = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return _logo


def font(lang, size, bold=True):
    if lang == 'ko':
        return ImageFont.truetype(F_KO if bold else F_KO2, size, index=1)
    return ImageFont.truetype(F_VI if bold else F_VI2, size)


def wrap(d, text, f, width, ko):
    words = list(text) if ko and ' ' not in text else text.split(' ')
    sep = '' if ko and ' ' not in text else ' '
    lines, cur = [], ''
    for w in words:
        t = (cur + sep + w) if cur else w
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def make_og(path, title, lang):
    W, H, M = 1200, 630, 72
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    im.paste(logo(), (M - 6, 56))
    ko = lang == 'ko'
    for size in (66, 60, 54, 50, 46, 42):
        f = font(lang, size)
        lines = wrap(d, title, f, W - 2 * M, ko)
        if len(lines) <= 4:
            break
    lines = lines[:4]
    lh = int(size * 1.28)
    y0 = 150 + (330 - lh * len(lines)) // 2
    for i, ln in enumerate(lines):
        d.text((M, y0 + i * lh), ln, font=f, fill=(255, 255, 255))
    d.rectangle((M, 528, M + 64, 534), fill=YEL)
    d.text((M, 552), TAG[lang] + '  ·  ladotravel.com', font=font(lang, 26, False), fill=(214, 226, 218))
    im.save(path, 'PNG')


def lang_of(p):
    r = os.path.relpath(p, ROOT).replace(os.sep, '/')
    return 'en' if r.startswith('en/') else 'ko' if r.startswith('ko/') else 'vi'


def trim_desc(d, n=158):
    if len(d) <= n:
        return d
    cut = d[:n]

    def ok(i):
        part = cut[:i]
        return part.count('(') == part.count(')') and part.count('“') == part.count('”')
    # 1) hết câu
    ends = [i + 1 for i in range(len(cut) - 1) if cut[i] in '.?!' and cut[i + 1] == ' ' and ok(i + 1)]
    ends = [i for i in ends if i >= 110]
    if ends:
        return cut[:ends[-1]].rstrip()
    # 2) ranh giới vế câu
    best = -1
    for sep in ('; ', ', ', ' – ', ': '):
        i = cut.rfind(sep)
        while i > 0 and not ok(i):
            i = cut.rfind(sep, 0, i)
        best = max(best, i)
    if best >= 100:
        return cut[:best].rstrip(' ,;–:') + '.'
    i = cut.rfind(' ')
    return cut[:i].rstrip(' ,;–:(') + '…'


def esc(s):
    return html.escape(s, quote=True)


HUBDL = {'Đà Lạt': '/blog/da-lat-co-gi-choi/', 'Da Lat': '/en/blog/da-lat-co-gi-choi/', '달랏': '/ko/blog/da-lat-co-gi-choi/'}


def run():
    n = 0
    for p in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        s = open(p, encoding='utf-8').read()
        o = s
        lang = lang_of(p)
        # menu "Đà Lạt" -> bài trụ Đà Lạt có gì chơi (thay vì cuộn tới #diem-den / #sights trên trang chủ)
        s = re.sub(r'(<div class="links">.*?)</div></nav>', lambda m: re.sub(
            r'<a href="[^"]*#(?:diem-den|sights)">(Đà Lạt|Da Lat|달랏)</a>',
            lambda a: '<a href="%s">%s</a>' % (HUBDL.get(a.group(1), '/blog/da-lat-co-gi-choi/'), a.group(1)), m.group(0)), s, count=1, flags=re.S)
        # title
        m = re.search(r'<title>(.*?)</title>', s, re.S)
        if m:
            t = html.unescape(m.group(1))
            if len(t) > 65 and t.endswith(' | LaDo'):
                s = s.replace(m.group(0), '<title>%s</title>' % esc(t[:-7]).replace('&#x27;', "'"), 1)
        # description
        m = re.search(r'<meta name="description" content="([^"]*)">', s)
        if m:
            dsc = html.unescape(m.group(1))
            full = re.search(r'<meta property="og:description" content="([^"]*)">', s)
            nd = trim_desc(html.unescape(full.group(1)) if full else dsc)
            if nd != dsc:
                s = s.replace(m.group(0), '<meta name="description" content="%s">' % esc(nd).replace('&#x27;', "'"), 1)
        rel = os.path.relpath(os.path.dirname(p), ROOT).replace(os.sep, '/')
        is_art = re.fullmatch(r'(en/|ko/)?blog/[a-z0-9-]+', rel) is not None
        if is_art:
            slug = rel.rsplit('/', 1)[-1]
            s = re.sub(r'<!-- map -->.*?<!-- /map -->', '', s, flags=re.S)
            s = re.sub(r'<!-- contact -->.*?<!-- /contact -->', '', s, flags=re.S)
            s = re.sub(r'<!-- safe -->.*?<!-- /safe -->', '', s, flags=re.S)
            blocks = ''
            if slug in FOREST_SLUGS:
                blocks += '<p class="safe">%s</p>' % FOREST[lang]
            if slug in FIRE_SLUGS:
                blocks += '<p class="safe">%s</p>' % FIRE[lang]
            if slug in DRIVE_SLUGS and slug != 'di-deo-doc-da-lat-an-toan':
                blocks += '<p class="safe">%s</p>' % DRIVE[lang]
            if blocks:
                m = re.search(r'<h2 id="(hoi-dap|faq)"', s) or re.search(r'<h2[^>]*>\s*(Hỏi đáp|FAQ|자주 묻는 질문)', s)
                if m:
                    s = s[:m.start()] + '<!-- safe -->' + blocks + '<!-- /safe -->' + s[m.start():]
            if slug in CONTACT:
                s = re.sub(r'(<p class="lede">.*?</p>)', lambda m: m.group(1) + contact_html(slug, lang), s, count=1, flags=re.S)
            if slug in MAPQ:
                import urllib.parse
                u = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(MAPQ[slug])
                tag = '<!-- map --><p class="mapbtn"><a href="%s" target="_blank" rel="noopener" title="%s">%s</a></p><!-- /map -->' % (u, esc(MAPQ[slug]), MAPL[lang])
                s = re.sub(r'(<p class="lede">.*?</p>)', lambda m: m.group(1) + tag, s, count=1, flags=re.S)
        if is_art and 'property="og:type" content="article"' in s:
            dp = re.search(r'"datePublished":\s*"([^"]+)"', s)
            dm = re.search(r'"dateModified":\s*"([^"]+)"', s)
            if dp and 'article:published_time' not in s:
                s = s.replace('<meta property="og:locale"',
                              '<meta property="article:published_time" content="%s"><meta property="article:modified_time" content="%s">\n<meta property="og:locale"'
                              % (dp.group(1), (dm or dp).group(1)), 1)
            elif dm:
                s = re.sub(r'(<meta property="article:modified_time" content=")[^"]*"', r'\g<1>%s"' % dm.group(1), s, count=1)
            ot = re.search(r'<meta property="og:title" content="([^"]*)">', s)
            if ot:
                title = html.unescape(ot.group(1))
                h = hashlib.md5((title + '|v1').encode()).hexdigest()[:8]
                png = os.path.join(os.path.dirname(p), 'og.png')
                url = '%s/%s/og.png?v=%s' % (BASE, rel, h)
                if ('og.png?v=%s' % h) not in s or not os.path.exists(png):
                    make_og(png, title, lang)
                s = re.sub(r'(<meta property="og:image" content=")[^"]*"', r'\g<1>%s"' % url, s, count=1)
                s = re.sub(r'(<meta name="twitter:image" content=")[^"]*"', r'\g<1>%s"' % url, s, count=1)
                bp = re.search(r'"@type":\s*"BlogPosting".*?</script>', s, re.S)
                if bp:
                    blk = bp.group(0)
                    if re.search(r'"image":\s*"', blk):
                        nb = re.sub(r'("image":\s*")[^"]*"', r'\g<1>%s"' % url, blk, count=1)
                    else:
                        nb = blk.replace('"@type": "BlogPosting",', '"@type": "BlogPosting", "image": "%s",' % url, 1).replace('"@type":"BlogPosting",', '"@type":"BlogPosting","image":"%s",' % url, 1)
                    s = s.replace(blk, nb, 1)
        if s != o:
            open(p, 'w', encoding='utf-8').write(s)
            n += 1
    print('seo_tags: sửa', n, 'trang')


if __name__ == '__main__':
    run()
