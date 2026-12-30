"""Tạo trang /blog/ (Tất cả bài viết: tìm kiếm + lọc) và site/search.json
từ danh sách bài ở mục #blog của trang chủ + ngày lastmod trong sitemap.
Chạy: python3 tools/build_hub.py   (builder.publish() tự gọi sau mỗi bài mới)
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import os, re, json, html

ROOT = os.environ.get('LADO_SITE', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'))

GROUPS = [
    ('diem-den', 'Điểm đến & thiên nhiên', {'Khám phá', 'Thiên nhiên', 'Mùa hoa', 'Biển đảo', 'Mũi Né'}),
    ('an-uong', 'Ăn uống & đặc sản', {'Đặc sản', 'Ẩm thực', 'Ăn chơi', 'Nông sản'}),
    ('kinh-nghiem', 'Lịch trình & kinh nghiệm', {'Lịch trình', 'Kinh nghiệm', 'Cẩm nang', 'Di chuyển', 'Hỏi đáp'}),
    ('mua', 'Mùa & thời tiết', {'Thời tiết', 'Thời điểm'}),
    ('van-hoa', 'Văn hóa & sự kiện', {'Văn hóa', 'Trải nghiệm', 'Sự kiện', 'Lễ Tết'}),
    ('dich-vu', 'Thuê xe & tour', {'Thuê xe & tour'}),
]


def group_of(cat):
    for gid, name, cats in GROUPS:
        if cat in cats:
            return gid
    return 'diem-den'


def articles():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    i = s.find('id="blog"')
    j = s.find('</section>', i)
    seg = s[i:j]
    sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    lm = dict(re.findall(r'<loc>https://ladotravel\.com/blog/([^/<]+)/</loc>\s*(?:<[^>]+>\s*)*?<lastmod>([^<]+)</lastmod>', sm))
    out = []
    for cat, href, title, desc in re.findall(
            r'<article><small>([^<]*)</small><h3><a href="blog/([^/"]+)/index\.html">(.*?)</a></h3><p>(.*?)</p></article>', seg, re.S):
        t = html.unescape(re.sub('<[^>]+>', '', title))
        d = html.unescape(re.sub('<[^>]+>', '', desc))
        loc = 'da-lat' if ('Đà Lạt' in t or 'da-lat' in href) else 'lam-dong'
        out.append({'slug': href, 't': t, 'd': d, 'c': html.unescape(cat), 'g': group_of(html.unescape(cat)),
                    'loc': loc, 'date': lm.get(href, '')[:10]})
    # cùng ngày: bài thêm vào sitemap sau (mới hơn) lên trước
    pos = {m.group(1): k for k, m in enumerate(re.finditer(r'<loc>https://ladotravel\.com/blog/([^/<]+)/</loc>', sm))}
    out.sort(key=lambda a: (a['date'], pos.get(a['slug'], -1)), reverse=True)
    return out


def esc(x):
    return html.escape(x, quote=True)


def sort_home(arts):
    """Xếp danh sách bài ở trang chủ: mới nhất lên đầu (giữ nguyên HTML từng bài)."""
    hp = os.path.join(ROOT, 'index.html')
    s = open(hp, encoding='utf-8').read()
    i = s.find('<div class="plist">', s.find('id="blog"'))
    j = s.find('</div>', i)
    inner = s[i + len('<div class="plist">'):j]
    items = re.findall(r'<article>.*?</article>', inner, re.S)
    order = {a['slug']: k for k, a in enumerate(arts)}
    def key(x):
        m = re.search(r'href="blog/([^/"]+)/', x)
        return order.get(m.group(1), 999) if m else 999
    new = ''.join(sorted(items, key=key))
    if new != inner:
        open(hp, 'w', encoding='utf-8').write(s[:i + len('<div class="plist">')] + new + s[j:])


def build():
    arts = articles()
    sort_home(arts)
    json.dump([{'t': a['t'], 'd': a['d'], 'c': a['c'], 'u': '/blog/%s/' % a['slug']} for a in arts],
              open(os.path.join(ROOT, 'search.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    tpl = open(os.path.join(ROOT, 'blog', 'thung-lung-vang-ho-suoi-vang', 'index.html'), encoding='utf-8').read()
    head_end = tpl.find('</head>')
    head = tpl[:head_end]
    title = 'Tất cả bài viết du lịch Đà Lạt – Lâm Đồng | LaDo Travel'
    desc = 'Tìm nhanh %d cẩm nang du lịch Đà Lạt và Lâm Đồng: điểm đến thiên nhiên, ăn gì, lịch trình, mùa đẹp, đi lại – lọc theo chủ đề và khu vực.' % len(arts)
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), head)
    head = re.sub(r'https://ladotravel\.com/blog/thung-lung-vang-ho-suoi-vang/', 'https://ladotravel.com/blog/', head)
    head = re.sub(r'<meta property="og:type" content="article">', '<meta property="og:type" content="website">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), head)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="LaDo Travel">', head)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": "https://ladotravel.com/blog/#page", "url": "https://ladotravel.com/blog/",
         "name": title, "description": desc, "inLanguage": "vi",
         "isPartOf": {"@id": "https://ladotravel.com/#website"}},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": k + 1, "url": "https://ladotravel.com/blog/%s/" % a['slug'], "name": a['t']}
            for k, a in enumerate(arts)]}]}
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False), head, count=1, flags=re.S)
    head += HUB_CSS
    body_start = tpl.find('<body>')
    nav_end = tpl.find('</nav>', body_start) + len('</nav>')
    pre = tpl[head_end:nav_end].replace('href="../../', 'href="../')
    foot_start = tpl.find('<footer')
    foot = tpl[foot_start:].replace('href="../../', 'href="../')
    gchips = ''.join('<button type="button" data-g="%s" aria-pressed="false">%s <span>%d</span></button>' %
                     (gid, name, sum(1 for a in arts if a['g'] == gid)) for gid, name, _ in GROUPS)
    cards = ''.join(
        '<article class="hc" data-g="%s" data-loc="%s"><small>%s · <time datetime="%s">%s</time></small>'
        '<h3><a href="%s/index.html">%s</a></h3><p>%s</p></article>' % (
            a['g'], a['loc'], esc(a['c']), a['date'], '/'.join(reversed(a['date'].split('-'))) if a['date'] else '',
            a['slug'], esc(a['t']), esc(a['d'])) for a in arts)
    main = ('<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../index.html">Trang chủ</a><span>›</span><span>Bài viết</span></div>'
            '<h1>Tất cả bài viết</h1><p class="lede">%d cẩm nang du lịch Đà Lạt và Lâm Đồng. Gõ điều bạn cần tìm, hoặc lọc theo chủ đề và khu vực.</p></div></header>'
            '<main id="noidung" class="hub"><form class="hs" role="search" action="./" method="get">'
            '<label for="q">Tìm bài viết</label><div><input id="q" name="q" type="search" placeholder="Ví dụ: săn mây, thác, bánh căn, Tết…" autocomplete="off">'
            '<button type="submit">Tìm</button></div></form>'
            '<div class="chips" role="group" aria-label="Lọc theo chủ đề"><button type="button" data-g="" aria-pressed="true">Tất cả <span>%d</span></button>%s</div>'
            '<div class="chips" role="group" aria-label="Lọc theo khu vực"><button type="button" data-loc="" aria-pressed="true">Mọi nơi</button>'
            '<button type="button" data-loc="da-lat" aria-pressed="false">Đà Lạt</button><button type="button" data-loc="lam-dong" aria-pressed="false">Lâm Đồng khác</button></div>'
            '<p class="count" aria-live="polite"></p><div class="hgrid">%s</div><p class="none" hidden>Chưa có bài phù hợp. Thử từ khác ngắn hơn, hoặc bỏ bớt bộ lọc.</p></main>'
            % (len(arts), len(arts), gchips, cards))
    page = head + pre + '\n' + main + '\n' + foot.split('<script>')[0] + HUB_JS + '\n</body></html>\n'
    open(os.path.join(ROOT, 'blog', 'index.html'), 'w', encoding='utf-8').write(page)
    # sitemap entry
    smp = os.path.join(ROOT, 'sitemap.xml')
    sm = open(smp, encoding='utf-8').read()
    if '<loc>https://ladotravel.com/blog/</loc>' not in sm:
        entry = ('<url><loc>https://ladotravel.com/blog/</loc><lastmod>%s</lastmod>'
                 '<xhtml:link rel="alternate" hreflang="vi" href="https://ladotravel.com/blog/"/>'
                 '<xhtml:link rel="alternate" hreflang="x-default" href="https://ladotravel.com/blog/"/></url>\n' % (arts[0]['date'] if arts else ''))
        sm = sm.replace('</urlset>', entry + '</urlset>')
    else:
        sm = re.sub(r'(<loc>https://ladotravel\.com/blog/</loc><lastmod>)[^<]*', lambda m: m.group(1) + (arts[0]['date'] if arts else ''), sm)
    open(smp, 'w', encoding='utf-8').write(sm)
    return len(arts)


HUB_CSS = '''<style>
.hub{max-width:1240px;margin:0 auto;padding:24px max(5vw,16px) 64px}
.hs label{display:block;font-weight:700;margin-bottom:6px}
.hs div{display:flex;gap:8px;max-width:640px}
.hs input{flex:1;min-height:48px;padding:0 16px;font:inherit;border:2px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink)}
.hs input:focus{outline:none;border-color:var(--hl)}
.hs button{min-height:48px;padding:0 22px;border:0;border-radius:999px;background:var(--acc);color:#1d1a10;font:inherit;font-weight:700;cursor:pointer}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}
.chips button{min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink);font:inherit;font-size:15px;cursor:pointer}
.chips button span{color:var(--mute);font-size:13px}
.chips button[aria-pressed=true]{background:var(--pri);color:#fff;border-color:var(--pri)}
.chips button[aria-pressed=true] span{color:#d7e3db}
.count{color:var(--mute);margin:20px 0 8px}
.hgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:16px}
.hc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
.hc small{color:var(--mute);font-size:13px}
.hc h3{font-size:18px;margin:6px 0}
.hc h3 a{text-decoration:none}.hc h3 a:hover{text-decoration:underline}
.hc p{color:var(--mute);font-size:15px;margin:0}
.none{margin-top:16px}
</style>
'''

HUB_JS = r'''<script>
{
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d');
const cards=[...document.querySelectorAll('.hc')];cards.forEach(c=>c.dataset.txt=norm(c.textContent));
const q=document.getElementById('q'),cnt=document.querySelector('.count'),none=document.querySelector('.none');
let g='',loc='';
function run(){const w=norm(q.value).split(/\s+/).filter(Boolean);let n=0;
 cards.forEach(c=>{const ok=(!g||c.dataset.g===g)&&(!loc||c.dataset.loc===loc)&&w.every(x=>c.dataset.txt.includes(x));c.hidden=!ok;if(ok)n++});
 cnt.textContent=n+' bài';none.hidden=n>0;}
document.querySelectorAll('.chips').forEach(f=>f.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 f.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
 if('g' in b.dataset)g=b.dataset.g;if('loc' in b.dataset)loc=b.dataset.loc;run();}));
document.querySelector('.hs').addEventListener('submit',e=>{e.preventDefault();run();history.replaceState(null,'',q.value?'?q='+encodeURIComponent(q.value):'./');});
q.addEventListener('input',run);
const sp=new URLSearchParams(location.search),p=sp.get('q');if(p)q.value=p;if(sp.has('tim'))q.focus();run();
}
</script>'''

if __name__ == '__main__':
    print('hub:', build(), 'bài')
