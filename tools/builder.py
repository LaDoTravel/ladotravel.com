"""Bộ tạo bài blog tiếng Việt cho ladotravel.com theo khuôn bài Thung Lũng Vàng."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import json, re, html, os
import os
ROOT = os.environ.get('LADO_SITE', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'))
TEMPLATE = f'{ROOT}/blog/thung-lung-vang-ho-suoi-vang/index.html'

def build(slug, date, title, h1, desc, lede, toc, body, faq, readmore, sources, about=None):
    url = f'https://ladotravel.com/blog/{slug}/'
    faq_ld = [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]
    art = {"@type":"BlogPosting","@id":url+"#article","headline":h1,"description":desc,"inLanguage":"vi","url":url,
           "mainEntityOfPage":url,"datePublished":date,"dateModified":date,"image":"https://ladotravel.com/og.png",
           "author":{"@id":"https://ladotravel.com/#org"},"publisher":{"@id":"https://ladotravel.com/#org"},
           "isPartOf":{"@id":"https://ladotravel.com/#website"}}
    if about: art["about"] = about
    t = open(TEMPLATE).read()
    he = t.find('</head>'); head = t[:he]
    head = head.replace('thung-lung-vang-ho-suoi-vang', slug)
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', head, flags=re.S)
    for k,v in [('name="description"',desc),('property="og:description"',desc),('property="og:title"',h1),('property="og:image:alt"',h1)]:
        head = re.sub(r'(<meta '+re.escape(k)+r' content=")[^"]*', lambda m: m.group(1)+html.escape(v), head)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, flags=re.S)
    keep = [n for n in json.loads(m.group(1))['@graph'] if n['@type'] in ('Organization','WebSite')]
    graph = keep + [art,
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Trang chủ","item":"https://ladotravel.com/"},{"@type":"ListItem","position":2,"name":h1,"item":url}]},
        {"@type":"FAQPage","inLanguage":"vi","mainEntity":faq_ld}]
    head = head[:m.start(1)] + json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False, separators=(',',':')) + head[m.end(1):]
    toc_html = ''.join(f'<li><a href="#{i}">{html.escape(n)}</a></li>' for i,n in toc)
    det = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in faq)
    rm = ''.join(f'<li><a href="../{s}/index.html">{html.escape(n)}</a></li>' for s,n in readmore)
    src = ''.join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(n)}</a></li>' for n,u in sources)
    content = (f'<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../../index.html">Trang chủ</a><span>›</span><span>Bài viết</span></div>'
               f'<h1>{html.escape(h1)}</h1><p class="meta">Cập nhật: <time datetime="{date}">{date}</time> · Biên tập: LaDo Travel</p></div></header>'
               f'<main class="prose" id="noidung"><p class="lede">{lede}</p><div class="toc"><b>Nội dung bài</b><ol>{toc_html}</ol></div>{body}'
               f'<h2 id="hoi-dap">Hỏi đáp</h2>{det}<h2>Đọc thêm</h2><ul>{rm}</ul><h2>Nguồn tham khảo</h2><ul class="src">{src}</ul></main>')
    a = t.find('<header class="ahead"'); b = t.find('<footer>')
    out = head + t[he:a] + content + t[b:]
    os.makedirs(f'{ROOT}/blog/{slug}', exist_ok=True)
    open(f'{ROOT}/blog/{slug}/index.html','w').write(out)
    for s,_ in readmore:
        assert os.path.exists(f'{ROOT}/blog/{s}/index.html'), s
    return url

def publish(slug, date, h1, card_text, home_before='mong-dao-nguyen-da-lat', link_from=(), plan_old=None, plan_new=None):
    """Thêm thẻ trang chủ, sitemap, link 'Đọc thêm' từ các bài khác, cập nhật kế hoạch."""
    p = f'{ROOT}/index.html'; s = open(p).read()
    anchor = f'<article><small>Khám phá</small><h3><a href="blog/{home_before}/index.html">'
    assert s.count(anchor) == 1 and f'blog/{slug}/' not in s
    card = f'<article><small>Khám phá</small><h3><a href="blog/{slug}/index.html">{html.escape(h1)}</a></h3><p>{html.escape(card_text)}</p></article>'
    open(p,'w').write(s.replace(anchor, card+anchor))
    p = f'{ROOT}/sitemap.xml'; s = open(p).read(); u = f'https://ladotravel.com/blog/{slug}/'
    assert u not in s
    s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{date}</lastmod><xhtml:link rel="alternate" hreflang="vi" href="{u}"/><xhtml:link rel="alternate" hreflang="x-default" href="{u}"/></url>\n</urlset>')
    open(p,'w').write(s)
    for other in link_from:
        f = f'{ROOT}/blog/{other}/index.html'; s = open(f).read()
        m = re.search(r'<h2[^>]*>Đọc thêm</h2>\s*<ul[^>]*>', s); assert m, other
        j = m.end()
        s = s[:j] + f'<li><a href="../{slug}/index.html">{html.escape(h1)}</a></li>' + s[j:]
        open(f,'w').write(s)
    if plan_old:
        p = f'{ROOT}/../ke-hoach/thien-nhien-da-lat.md'; s = open(p).read()
        assert plan_old in s; open(p,'w').write(s.replace(plan_old, plan_new))
    # trang /blog/ (tìm kiếm + lọc), search.json, xếp bài mới lên đầu trang chủ, số bài trên nút
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_hub, ui_home
    build_hub.build(); ui_home.allcount(); import ui_ux; ui_ux.run()

def check_links():
    bad = []
    for dp,_,fs in os.walk(ROOT):
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(dp,f); s = open(p).read()
            for h in re.findall(r'href="([^"#:]+)(?:#[^"]*)?"', s):
                if h.startswith('//'): continue
                h = h.split('?')[0] or './'
                t = os.path.normpath(os.path.join(dp,h)) if not h.startswith('/') else ROOT+h
                if os.path.isdir(t): t = os.path.join(t,'index.html')
                if not os.path.exists(t): bad.append((p,h))
    return bad
