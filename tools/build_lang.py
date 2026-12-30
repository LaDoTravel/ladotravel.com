"""Tạo bản tiếng Anh / tiếng Hàn cho một bài tiếng Việt đã có (dịch nội dung đã kiểm chứng).
Dùng: from build_lang import make; make('en', slug, date, title, h1, desc, lede, toc, body, faq, readmore, sources, card=(tag, text))
- Khung trang lấy từ một bài cùng ngôn ngữ đã có (TEMPLATE).
- Cập nhật: bài tiếng Việt (hreflang + nút ngôn ngữ), sitemap, danh sách bài ở trang chủ en/ko.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import os, re, json, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://ladotravel.com'
TEMPLATE = {'en': 'nui-langbiang-da-lat', 'ko': 'mong-dao-nguyen-da-lat'}
L10N = {
    'en': dict(home='Home', arts='Articles', upd='Updated', by='By LaDo Travel', toc='In this article', faq='FAQ',
               more='Read next', src='Sources', locale='en_US', name='English'),
    'ko': dict(home='홈', arts='여행 글', upd='업데이트', by='LaDo Travel 편집', toc='목차', faq='자주 묻는 질문',
               more='함께 읽기', src='참고 자료', locale='ko_KR', name='한국어'),
}
NAV = {
    'en': [('#regions', 'Regions'), ('#sights', 'Da Lat'), ('#food', 'Food'), ('#itinerary', 'Itinerary'), ('#when-to-go', 'When to go'), ('#blog', 'Articles')],
    'ko': [('#regions', '지역'), ('#sights', '달랏'), ('#food', '음식'), ('#itinerary', '일정'), ('#when-to-go', '시기'), ('#blog', '여행 글')],
}


def esc(x):
    return html.escape(x, quote=True)


def nav_links(lang, prefix):
    return ''.join(('<a href="%s%s/blog/index.html">%s</a>' % (prefix, lang, t)) if h == '#blog' else ('<a href="%s%s/index.html%s">%s</a>' % (prefix, lang, h, t)) for h, t in NAV[lang])


def fix_nav_all(lang):
    """Menu bài viết en/ko: 6 mục như trang chủ."""
    d = os.path.join(ROOT, lang, 'blog')
    for sl in os.listdir(d):
        p = os.path.join(d, sl, 'index.html')
        s = open(p, encoding='utf-8').read()
        n = re.sub(r'(<nav[^>]*>.*?<div class="links">).*?(</div></nav>)',
                   lambda m: m.group(1) + nav_links(lang, '../../../') + m.group(2), s, count=1, flags=re.S)
        if n != s:
            open(p, 'w', encoding='utf-8').write(n)


def alt_list(slug, cur):
    out = [('vi', f'{BASE}/blog/{slug}/')]
    for x in ('en', 'ko'):
        if x == cur or os.path.exists(os.path.join(ROOT, x, 'blog', slug, 'index.html')):
            out.append((x, f'{BASE}/{x}/blog/{slug}/'))
    return out


def xdef(slug, cur):
    d = dict(alt_list(slug, cur))
    return d.get('en', d['vi'])


def link_langs(slug):
    """Nút ngôn ngữ trên các bản en/ko của bài: trỏ tới bản dịch nếu có, không thì về trang chủ ngôn ngữ đó."""
    for cur in ('en', 'ko'):
        p = os.path.join(ROOT, cur, 'blog', slug, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        for x in ('en', 'ko'):
            if x == cur:
                continue
            has = os.path.exists(os.path.join(ROOT, x, 'blog', slug, 'index.html'))
            href = '../../../%s/blog/%s/index.html' % (x, slug) if has else '../../../%s/index.html' % x
            s = re.sub(r'<a class="lang" href="[^"]*" hreflang="%s"' % x, '<a class="lang" href="%s" hreflang="%s"' % (href, x), s, count=1)
        open(p, 'w', encoding='utf-8').write(s)


def make(lang, slug, date, title, h1, desc, lede, toc, body, faq, readmore, sources, card):
    t = L10N[lang]
    url = f'{BASE}/{lang}/blog/{slug}/'
    vi = f'{BASE}/blog/{slug}/'
    tp = os.path.join(ROOT, lang, 'blog', TEMPLATE[lang], 'index.html')
    s = open(tp, encoding='utf-8').read()
    head_end = s.find('</head>')
    head, rest = s[:head_end], s[head_end:]
    # ---- head
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), head, count=1)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head, count=1)
    head = re.sub(r'<link rel="canonical"[^>]*>(\s*<link rel="alternate"[^>]*>)*',
                  '<link rel="canonical" href="%s">\n' % url + ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (x, u) for x, u in alt_list(slug, lang)) + '<link rel="alternate" hreflang="x-default" href="%s">' % xdef(slug, lang),
                  head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(h1), head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), head)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="%s">' % esc(h1), head)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    ld = json.loads(m.group(1))
    g = [x for x in ld['@graph'] if x.get('@type') in ('Organization', 'WebSite')]
    g.append({"@type": "BlogPosting", "@id": url + '#article', "headline": h1, "description": desc, "inLanguage": lang, "url": url,
              "mainEntityOfPage": url, "datePublished": date, "dateModified": date, "image": BASE + '/og.png',
              "author": {"@id": BASE + '/#org'}, "publisher": {"@id": BASE + '/#org'}, "isPartOf": {"@id": BASE + '/#website'}})
    g.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t['home'], "item": f'{BASE}/{lang}/'},
        {"@type": "ListItem", "position": 2, "name": h1, "item": url}]})
    g.append({"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]})
    ld['@graph'] = g
    head = head[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + head[m.end(1):]
    # ---- nav: nút tiếng Việt trỏ đúng bài
    rest = re.sub(r'<a class="lang" href="[^"]*" hreflang="vi" lang="vi">',
                  '<a class="lang" href="../../../blog/%s/index.html" hreflang="vi" lang="vi">' % slug, rest, count=1)
    rest = re.sub(r'(<nav[^>]*>.*?<div class="links">).*?(</div></nav>)',
                  lambda mm: mm.group(1) + nav_links(lang, '../../../') + mm.group(2), rest, count=1, flags=re.S)
    # ---- nội dung
    tochtml = ''.join('<li><a href="#%s">%s</a></li>' % (a, b) for a, b in toc + [('faq', t['faq']), ('read-next', t['more'])])
    faqhtml = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in faq)
    rm = ''.join('<li><a href="../%s/index.html">%s</a></li>' % (a, b) for a, b in readmore)
    src = ''.join('<li><a href="%s" rel="noopener">%s</a></li>' % (a, b) for a, b in sources)
    main = ('<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../../../%s/index.html">%s</a><span>›</span><span>%s</span></div>'
            '<h1>%s</h1><p class="meta">%s: <time datetime="%s">%s</time> · %s</p></div></header>'
            '<main class="prose" id="noidung"><p class="lede">%s</p><div class="toc"><b>%s</b><ol>%s</ol></div>%s'
            '<h2 id="faq">%s</h2>%s<h2 id="read-next">%s</h2><ul>%s</ul><h2>%s</h2><ul class="src">%s</ul></main>') % (
        lang, t['home'], t['arts'], h1, t['upd'], date, date, t['by'], lede, t['toc'], tochtml, body, t['faq'], faqhtml, t['more'], rm, t['src'], src)
    a = rest.find('<header class="ahead"')
    b = rest.find('</main>') + len('</main>')
    rest = rest[:a] + main + rest[b:]
    out = os.path.join(ROOT, lang, 'blog', slug)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(head + rest)
    # ---- bài tiếng Việt
    vp = os.path.join(ROOT, 'blog', slug, 'index.html')
    v = open(vp, encoding='utf-8').read()
    if f'hreflang="{lang}" href="{url}"' not in v:
        v = re.sub(r'(<link rel="alternate" hreflang="vi" href="[^"]*">)', r'\1\n<link rel="alternate" hreflang="%s" href="%s">' % (lang, url), v, count=1)
        if lang == 'en':
            v = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="%s">' % url, v, count=1)
    v = re.sub(r'<a class="lang" href="[^"]*" hreflang="%s" lang="%s">' % (lang, lang),
               '<a class="lang" href="../../%s/blog/%s/index.html" hreflang="%s" lang="%s">' % (lang, slug, lang, lang), v, count=1)
    open(vp, 'w', encoding='utf-8').write(v)
    # ---- sitemap (dòng vi + dòng ngôn ngữ mới, cùng bộ alternate)
    sp = os.path.join(ROOT, 'sitemap.xml')
    sm = open(sp, encoding='utf-8').read()
    langs = ['vi'] + [x for x in ('en', 'ko') if os.path.exists(os.path.join(ROOT, x, 'blog', slug, 'index.html'))]
    href = {'vi': vi, 'en': f'{BASE}/en/blog/{slug}/', 'ko': f'{BASE}/ko/blog/{slug}/'}
    xd = href['en'] if 'en' in langs else vi
    alts = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (x, href[x]) for x in langs) + \
        '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % xd
    for x in langs:
        sm = re.sub(r'\s*<url><loc>%s</loc>.*?</url>' % re.escape(href[x]), '', sm, flags=re.S)
    lm = re.search(r'<loc>%s</loc><lastmod>([^<]+)' % re.escape(vi), open(sp, encoding='utf-8').read())
    vdate = lm.group(1) if lm else date
    add = ''.join('\n  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>' % (href[x], vdate if x == 'vi' else date, alts) for x in langs)
    sm = sm.replace('\n</urlset>', add + '\n</urlset>')
    open(sp, 'w', encoding='utf-8').write(sm)
    # ---- trang chủ en/ko: thêm vào đầu danh sách bài
    hp = os.path.join(ROOT, lang, 'index.html')
    h = open(hp, encoding='utf-8').read()
    if f'href="blog/{slug}/index.html"' not in h[h.find('id="blog"'):]:
        i = h.find('<div class="plist">', h.find('id="blog"')) + len('<div class="plist">')
        h = h[:i] + '<article><small>%s</small><h3><a href="blog/%s/index.html">%s</a></h3><p>%s</p></article>' % (card[0], slug, h1, card[1]) + h[i:]
        n = h[h.find('id="blog"'):].count('<article>')
        h = re.sub(r'(class="btn showall">)[^<]*', lambda mm: mm.group(1) + ({'en': 'Show all %d articles', 'ko': '여행 글 %d개 모두 보기'}[lang] % n), h, count=1)
        open(hp, 'w', encoding='utf-8').write(h)
    link_langs(slug)
    import build_hub_lang
    build_hub_lang.build(lang)
    import ui_ux
    ui_ux.run()
    print('ok', lang, slug)
