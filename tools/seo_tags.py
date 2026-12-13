"""Tối ưu thẻ SEO trên mọi trang (chạy tự động từ ui_ux.run()).

- <title> dài hơn 65 ký tự: bỏ đuôi " | LaDo" (thương hiệu vẫn có ở og:site_name).
- <meta name="description"> dài hơn 158 ký tự: cắt ở dấu ; , – gần nhất để Google không cắt giữa câu
  (og:description giữ nguyên bản đầy đủ).
- Bài viết: thêm article:published_time / article:modified_time theo schema.
- Bài viết: ảnh chia sẻ riêng (og.png trong thư mục bài, 1200x630, có tiêu đề bài),
  gắn vào og:image, twitter:image và "image" của schema.
Chạy nhiều lần không sao (idempotent).
"""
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
}
# Liên hệ chính thức (Google Maps, xem 13/12/2026): slug -> [(tên, điện thoại, website)]
CONTACT = {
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


def run():
    n = 0
    for p in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        s = open(p, encoding='utf-8').read()
        o = s
        lang = lang_of(p)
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
            if slug in CONTACT:
                s = re.sub(r'(<p class="lede">.*?</p>)', lambda m: m.group(1) + contact_html(slug, lang), s, count=1, flags=re.S)
            if slug in MAPQ and 'google.com/maps' not in s:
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
