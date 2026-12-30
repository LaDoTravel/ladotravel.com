"""Trang "All articles" (/en/blog/) và "전체 여행 글" (/ko/blog/): tìm kiếm + lọc chủ đề.
Lấy danh sách bài từ mục #blog của trang chủ en/ko. Chạy lại được; build_lang.make() tự gọi.
Cũng gắn ô tìm kiếm ở hero trang chủ en/ko, đổi menu "Articles" và nút "Show all" trỏ tới trang này.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_hub import HUB_CSS, HUB_JS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://ladotravel.com'

CFG = {
    'en': dict(
        tpl='thac-da-lat', home='Home', arts='Articles', h1='All articles',
        title='All Da Lat & Lam Dong travel guides | LaDo Travel',
        desc='Search %d English travel guides to Da Lat and Lam Dong, Vietnam: sights, food, itineraries, seasons and getting around.',
        lede='%d English guides to Da Lat and Lam Dong. Type what you are looking for, or filter by topic.',
        label='Search articles', ph='e.g. waterfalls, cloud hunting, train, food…', btn='Search', all='All',
        topic='Filter by topic', none='No matching articles. Try a shorter word or remove a filter.', unit=' articles',
        more_vi='More guides in Vietnamese', locale='en',
        groups=[('places', 'Places & nature', {'Nature', 'Explore', 'Highlands', 'Beach', 'Island', 'Volcanic', 'Tea hills'}),
                ('food', 'Food', {'Food'}),
                ('plan', 'Plan your trip', {'Itinerary', 'Tips', 'Guide', 'Explained', 'From India', 'Getting there'}),
                ('season', 'Seasons & flowers', {'Seasons', 'When to go'}),
                ('culture', 'Culture & experiences', {'Culture', 'Events', 'Experience'})],
        search_label='Search guides', search_ph='Search: waterfalls, train, food…'),
    'ko': dict(
        tpl='thac-da-lat', home='홈', arts='여행 글', h1='전체 여행 글',
        title='달랏·람동 여행 글 전체 보기 | LaDo Travel',
        desc='달랏과 람동 한국어 여행 가이드 %d편: 랑비앙산, 폭포, 바오다이 별장, 오토바이·차량 렌트, 일일 투어, 음식, 일정, 여행 시기와 교통 정보를 한곳에서 검색하세요.',
        lede='달랏·람동 한국어 여행 가이드 %d편. 찾는 내용을 입력하거나 주제로 골라 보세요.',
        label='여행 글 검색', ph='예: 폭포, 운해, 기차, 음식…', btn='검색', all='전체',
        topic='주제별 보기', none='맞는 글이 없습니다. 더 짧은 단어로 찾거나 필터를 해제해 보세요.', unit='편',
        more_vi='베트남어 가이드 더 보기', locale='ko',
        groups=[('places', '명소·자연', {'명소', '고원', '해변', '섬', '화산 지형', '차밭'}),
                ('food', '음식·기념품', {'음식', '기념품'}),
                ('plan', '일정·교통·팁', {'일정', '교통', '팁'}),
                ('season', '꽃·여행 시기', {'꽃', '시기'}),
                ('culture', '축제·체험', {'축제', '체험'})],
        search_label='여행 글 검색', search_ph='검색: 폭포, 기차, 음식…'),
}


def esc(x):
    return html.escape(x, quote=True)


def articles(lang, c):
    s = open(os.path.join(ROOT, lang, 'index.html'), encoding='utf-8').read()
    i = s.find('id="blog"'); j = s.find('</section>', i)
    sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    lm = dict(re.findall(r'<loc>%s/%s/blog/([^/<]+)/</loc>\s*<lastmod>([^<]+)</lastmod>' % (re.escape(BASE), lang), sm))
    out = []
    for cat, slug, title, desc in re.findall(r'<article><small>([^<]*)</small><h3><a href="blog/([^/"]+)/index\.html">(.*?)</a></h3><p>(.*?)</p></article>', s[i:j], re.S):
        cat = html.unescape(cat)
        g = next((gid for gid, _, cs in c['groups'] if cat in cs), 'places')
        out.append(dict(slug=slug, t=html.unescape(re.sub('<[^>]+>', '', title)), d=html.unescape(re.sub('<[^>]+>', '', desc)),
                        c=cat, g=g, date=lm.get(slug, '')[:10]))
    out.sort(key=lambda a: a['date'], reverse=True)
    return out


def build(lang):
    c = CFG[lang]
    arts = articles(lang, c)
    url = f'{BASE}/{lang}/blog/'
    tpl = open(os.path.join(ROOT, lang, 'blog', c['tpl'], 'index.html'), encoding='utf-8').read()
    he = tpl.find('</head>')
    head = tpl[:he]
    title, desc = c['title'], c['desc'] % len(arts)
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head)
    head = re.sub(r'<link rel="canonical"[^>]*>(\s*<link rel="alternate"[^>]*>)*',
                  '<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="vi" href="%s/blog/">\n<link rel="alternate" hreflang="en" href="%s/en/blog/">\n<link rel="alternate" hreflang="ko" href="%s/ko/blog/">\n<link rel="alternate" hreflang="x-default" href="%s/en/blog/">' % (url, BASE, BASE, BASE, BASE),
                  head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = head.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), head)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="LaDo Travel">', head)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    ld = json.loads(m.group(1))
    g = [x for x in ld['@graph'] if x.get('@type') in ('Organization', 'WebSite')]
    g.append({"@type": "CollectionPage", "@id": url + '#page', "url": url, "name": title, "description": desc, "inLanguage": lang,
              "isPartOf": {"@id": BASE + '/#website'}})
    g.append({"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "url": f'{BASE}/{lang}/blog/{a["slug"]}/', "name": a['t']} for k, a in enumerate(arts)]})
    ld['@graph'] = g
    head = head[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + head[m.end(1):]
    # bỏ khối ux cũ trong head mẫu để ui_ux chèn lại đúng
    head = re.sub(r'<style>/\* ux-v1 \*/.*?</style>\n?', '', head, flags=re.S)
    head += HUB_CSS
    bs = tpl.find('<body>'); ne = tpl.find('</nav>', bs) + len('</nav>')
    pre = tpl[he:ne].replace('href="../../../', 'href="../../')
    pre = re.sub(r'<a class="lang" href="[^"]*" hreflang="vi"', '<a class="lang" href="../../blog/index.html" hreflang="vi"', pre, count=1)
    other = 'ko' if lang == 'en' else 'en'
    pre = re.sub(r'<a class="lang" href="[^"]*" hreflang="%s"' % other, '<a class="lang" href="../../%s/blog/index.html" hreflang="%s"' % (other, other), pre, count=1)
    pre = pre.replace('href="../../%s/index.html#blog"' % lang, 'href="index.html"')
    fs = tpl.find('<footer')
    foot = tpl[fs:].split('<script>')[0].replace('href="../../../', 'href="../../')
    gchips = ''.join('<button type="button" data-g="%s" aria-pressed="false">%s <span>%d</span></button>' %
                     (gid, name, sum(1 for a in arts if a['g'] == gid)) for gid, name, _ in c['groups'] if any(a['g'] == gid for a in arts))
    cards = ''.join('<article class="hc" data-g="%s" data-loc=""><small>%s</small><h3><a href="%s/index.html">%s</a></h3><p>%s</p></article>'
                    % (a['g'], esc(a['c']), a['slug'], esc(a['t']), esc(a['d'])) for a in arts)
    main = ('<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../index.html">%s</a><span>›</span><span>%s</span></div>'
            '<h1>%s</h1><p class="meta">%s</p></div></header>'
            '<main id="noidung" class="hub"><form class="hs" role="search" action="./" method="get">'
            '<label for="q">%s</label><div><input id="q" name="q" type="search" placeholder="%s" autocomplete="off"><button type="submit">%s</button></div></form>'
            '<div class="chips" role="group" aria-label="%s"><button type="button" data-g="" aria-pressed="true">%s <span>%d</span></button>%s</div>'
            '<p class="count" aria-live="polite"></p><div class="hgrid">%s</div><p class="none" hidden>%s</p>'
            '<p style="margin-top:28px"><a href="../../blog/index.html" hreflang="vi">%s ›</a></p></main>') % (
        c['home'], c['arts'], c['h1'], c['lede'] % len(arts), c['label'], c['ph'], c['btn'], c['topic'], c['all'], len(arts), gchips, cards, c['none'], c['more_vi'])
    js = HUB_JS.replace("cnt.textContent=n+' bài'", "cnt.textContent=n+'%s'" % c['unit'])
    os.makedirs(os.path.join(ROOT, lang, 'blog'), exist_ok=True)
    open(os.path.join(ROOT, lang, 'blog', 'index.html'), 'w', encoding='utf-8').write(head + pre + '\n' + main + '\n' + foot + js + '\n</body></html>\n')
    # sitemap
    sp = os.path.join(ROOT, 'sitemap.xml'); sm = open(sp, encoding='utf-8').read()
    sm = re.sub(r'\s*<url><loc>%s</loc>.*?</url>' % re.escape(url), '', sm, flags=re.S)
    sm = sm.replace('\n</urlset>', '\n  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (url, arts[0]['date'] if arts else ''))
    open(sp, 'w', encoding='utf-8').write(sm)
    home_links(lang, c, len(arts))
    return len(arts)


def home_links(lang, c, n):
    p = os.path.join(ROOT, lang, 'index.html'); s = open(p, encoding='utf-8').read(); o = s
    # ô tìm kiếm ở hero
    if 'class="hsearch"' not in s:
        form = ('<form class="hsearch" role="search" action="blog/" method="get"><label class="sr" for="hq">%s</label><div>'
                '<input id="hq" name="q" type="search" placeholder="%s" autocomplete="off"><button type="submit">%s</button></div></form>') % (
            c['search_label'], c['search_ph'], c['btn'])
        s = s.replace('<div class="qchips">', form + '<div class="qchips">', 1)
    # menu: Articles -> trang tất cả bài
    s = re.sub(r'(<div class="links">.*?)<a href="#blog">([^<]*)</a>', lambda m: m.group(1) + '<a href="blog/">%s</a>' % m.group(2), s, count=1, flags=re.S)
    # nút "xem tất cả" -> link
    s = re.sub(r'<button type="button" class="btn showall">[^<]*</button>',
               '<a class="btn showall" href="blog/">%s</a>' % ({'en': 'Show all %d articles', 'ko': '여행 글 %d편 모두 보기'}[lang] % n), s, count=1)
    s = re.sub(r'<a class="btn showall" href="blog/">[^<]*</a>', '<a class="btn showall" href="blog/">%s</a>' % ({'en': 'Show all %d articles', 'ko': '여행 글 %d편 모두 보기'}[lang] % n), s, count=1)
    s = s.replace("<script>document.querySelectorAll('.showall').forEach(b=>b.addEventListener('click',()=>{document.querySelector('#blog .plist').classList.add('all');b.remove()}))</script>\n", '')
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
    # menu trong các bài en/ko: Articles -> /xx/blog/
    d = os.path.join(ROOT, lang, 'blog')
    for sl in os.listdir(d):
        q = os.path.join(d, sl, 'index.html')
        if sl == 'index.html' or not os.path.isfile(q):
            continue
        t = open(q, encoding='utf-8').read()
        u = t.replace('href="../../../%s/index.html#blog"' % lang, 'href="../index.html"')
        if u != t:
            open(q, 'w', encoding='utf-8').write(u)


if __name__ == '__main__':
    for L in ('en', 'ko'):
        print(L, build(L), 'bài')
