"""Áp giao diện gọn của trang chủ tiếng Việt cho trang chủ tiếng Anh (en/) và tiếng Hàn (ko/):
hero gọn + chủ đề nhanh + khung thời tiết, khung "5 vùng" dạng tab (gộp Điểm đến, Ăn gì, Lịch trình,
Mùa, Đi lại, mẹo riêng, FAQ), 8 bài mới + nút xem tất cả, tự cuộn sau 15 giây. Chạy một lần (có kiểm tra)."""
import os, re, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_home, ui_regions

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')

T = {
 'en': dict(
   lede='<strong>LaDo Travel</strong> – Lam Dong travel guide: Da Lat, Bao Loc, Mui Ne, Phu Quy and Dak Nong.',
   nav=[('#regions', 'Regions'), ('#sights', 'Da Lat'), ('#food', 'Food'), ('#itinerary', 'Itinerary'), ('#when-to-go', 'When to go'), ('#blog', 'Articles')],
   chips=[('#sights', 'Top sights'), ('#food', 'Food'), ('#itinerary', '3-day itinerary'), ('#when-to-go', 'When to go'),
          ('#getting-there', 'Getting there'), ('#from-india', 'From India'), ('#blog', 'Articles')],
   wx_aria='Da Lat weather', wx_load='Loading Da Lat weather…', wx_more='24-hour & 14-day forecast ›', wx_src='Source',
   sub=[('sights', 'Top sights'), ('food', 'Food'), ('itinerary', '3-day itinerary'), ('when-to-go', 'When to go'),
        ('getting-there', 'Getting there'), ('from-india', 'From India'), ('faq', 'FAQ')],
   regions_aria='Choose a region', dalat_aria='Da Lat guide', soon='Guide coming soon.', more_dalat='Things to do in Da Lat →',
   more_dalat_href='blog/da-lat-co-gi-choi/index.html', showall='Show all %d articles', stop='Stop auto-scroll',
   keys={'bao-loc': ['bao-loc'], 'mui-ne': ['mui-ne', 'phan-thiet'], 'phu-quy': ['phu-quy'], 'dak-nong': ['ta-dung', 'dak-nong']},
   w=dict(clear='Clear', part='Partly cloudy', cloud='Cloudy', fog='Fog', rain='Rain', snow='Sleet', storm='Thunderstorm',
          days="['Sun','Mon','Tue','Wed','Thu','Fri','Sat']", now='Da Lat now', hum='humidity', wind='wind',
          fallback='Da Lat is cool all year, about 15–24°C.<br><a href="#when-to-go" style="color:inherit">When to go</a>')),
 'ko': dict(
   lede='<strong>LaDo Travel</strong> – 람동 여행 가이드: 달랏, 바오록, 무이네, 푸꾸이, 닥농.',
   nav=[('#regions', '지역'), ('#sights', '달랏'), ('#food', '음식'), ('#itinerary', '일정'), ('#when-to-go', '시기'), ('#blog', '여행 글')],
   chips=[('#sights', '명소'), ('#food', '음식'), ('#itinerary', '2박 3일 일정'), ('#when-to-go', '여행 시기'),
          ('#getting-there', '교통'), ('#korea-tips', '한국인 팁'), ('#blog', '여행 글')],
   wx_aria='달랏 날씨', wx_load='달랏 날씨 불러오는 중…', wx_more='24시간 · 14일 예보 ›', wx_src='출처',
   sub=[('sights', '명소'), ('food', '음식'), ('itinerary', '2박 3일 일정'), ('when-to-go', '여행 시기'),
        ('getting-there', '교통'), ('korea-tips', '한국인 팁'), ('faq', 'FAQ')],
   regions_aria='지역 선택', dalat_aria='달랏 가이드', soon='가이드 준비 중입니다.', more_dalat='달랏 볼거리 →',
   more_dalat_href='blog/da-lat-co-gi-choi/index.html', showall='여행 글 %d개 모두 보기', stop='자동 스크롤 멈추기',
   keys={'bao-loc': ['bao-loc'], 'mui-ne': ['mui-ne', 'phan-thiet'], 'phu-quy': ['phu-quy'], 'dak-nong': ['ta-dung', 'dak-nong']},
   w=dict(clear='맑음', part='구름 조금', cloud='흐림', fog='안개', rain='비', snow='진눈깨비', storm='뇌우',
          days="['일','월','화','수','목','금','토']", now='지금 달랏', hum='습도', wind='바람',
          fallback='달랏은 일 년 내내 선선합니다 (약 15–24°C).<br><a href="#when-to-go" style="color:inherit">여행 시기 보기</a>')),
}


def sec(s, sid):
    k = s.find('id="%s"' % sid)
    if k < 0:
        return None
    i = s.rfind('<section', 0, k)
    return i, s.find('</section>', i) + len('</section>')


def inner(block):
    a = block.find('<div class="wrap">') + len('<div class="wrap">')
    b = block.rfind('</div></section>')
    return re.sub(r'<h2>.*?</h2>', '', block[a:b], count=1, flags=re.S)


def wx_js(t):
    js = ui_home.WX_JS
    w = t['w']
    rep = [("'Trời quang'", "'%s'" % w['clear']), ("'Ít mây'", "'%s'" % w['part']), ("'Nhiều mây'", "'%s'" % w['cloud']),
           ("'Sương mù'", "'%s'" % w['fog']), ("'Có mưa'", "'%s'" % w['rain']), ("'Mưa tuyết'", "'%s'" % w['snow']),
           ("'Mưa dông'", "'%s'" % w['storm']), ("['CN','T2','T3','T4','T5','T6','T7']", w['days']),
           ("Đà Lạt lúc này<br>", w['now'] + '<br>'), ("' · ẩm '", "' · %s '" % w['hum']), ("% · gió '", "% · " + w['wind'] + " '"),
           ('Đà Lạt mát quanh năm, khoảng 15–24°C.<br><a href="#mua" style="color:inherit">Xem mùa nào đẹp</a>', w['fallback'])]
    for a, b in rep:
        assert a in js, a
        js = js.replace(a, b)
    # bản mới nhất ở trang VI: mặt trăng ban đêm + nút "xem thêm" nằm cuối
    vi = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r"const I=\{moon:'[^']*',", vi)
    if m and 'moon:' not in js:
        js = js.replace('const I={', m.group(0)[:-1].replace('const I={', 'const I={') + ',', 1) if False else js.replace("const I={", m.group(0), 1)
        js = js.replace("current=temperature_2m,relative_humidity_2m", "current=is_day,temperature_2m,relative_humidity_2m", 1)
        js = js.replace(" const c=j.current,w=wc(c.weather_code);", " const c=j.current,w=wc(c.weather_code);if(!c.is_day&&(w[1]==='sun'||w[1]==='part'))w[1]='moon';", 1)
    js = js.replace(" box.appendChild(box.querySelector('small'));", " const more=box.querySelector('.wx-more');if(more)box.appendChild(more);box.appendChild(box.querySelector('small'));")
    return js


def autoscroll_js(t):
    vi = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<script>\n/\* tự cuộn chậm.*?</script>\n', vi, re.S)
    return m.group(0).replace('Dừng tự cuộn', t['stop'])


def vi_css():
    vi = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    st = re.search(r'<style>(.*?)</style>', vi, re.S).group(1)
    return st[st.find('/* ui-v2 */'):]


def build(L):
    t = T[L]
    p = os.path.join(ROOT, L, 'index.html')
    s = open(p, encoding='utf-8').read()
    if 'class="rtabs"' in s:
        print(L, 'đã có'); return
    # hero
    s = re.sub(r'<a class="btn" href="#[^"]*">[^<]*</a><a class="btn ghost" href="#[^"]*">[^<]*</a>(</div></header>)', r'\1', s, count=1)
    s = s.replace('preserveAspectRatio="xMidYMax slice"', 'preserveAspectRatio="xMidYMid slice"', 1)
    a = s.find('<header class="hero"'); b = s.find('</header>', a)
    hh = re.sub(r'(<h1>.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>' + t['lede'] + '</p>', s[a:b], count=1, flags=re.S)
    s = s[:a] + hh + s[b:]
    s = re.sub(r'(<nav.*?<div class="links">).*?(</div></nav>)', lambda m: m.group(1) + ''.join('<a href="%s">%s</a>' % x for x in t['nav']) + m.group(2), s, count=1, flags=re.S)
    chips = '<div class="qchips">' + ''.join('<a href="%s">%s</a>' % c for c in t['chips']) + '</div>'
    wx = ('<aside class="wx" aria-label="%s" aria-live="polite"><div class="now"><span>%s</span></div>'
          '<a class="wx-more" href="/thoi-tiet-da-lat/" hreflang="vi">%s</a><small>%s: <a href="https://open-meteo.com/" rel="noopener" target="_blank">Open-Meteo</a></small></aside>') % (
          t['wx_aria'], t['wx_load'], t['wx_more'], t['wx_src'])
    s = s.replace('</div></header>', chips + wx + '</div></header>', 1)
    # khung vùng
    i, j = sec(s, 'regions'); cv = s[i:j]
    cards = re.findall(r'<article class="card[^"]*" data-c="([^"]*)"><div class="art">(<svg.*?</svg>)</div><div class="body"><span class="tag">[^<]*</span><h3>([^<]*)</h3><p>(.*?)</p>', cv, re.S)
    assert len(cards) == 5
    lead = re.search(r'<p class="lead">(.*?)</p>', cv).group(1)
    h2 = re.search(r'<h2>(.*?)</h2>', cv).group(1)
    subs = []
    cuts = []
    for sid, name in t['sub']:
        r = sec(s, sid)
        if not r:
            continue
        cuts.append(r)
        cls = 'spanel faq' if sid == 'faq' else 'spanel'
        subs.append((sid, name, inner(s[r[0]:r[1]]), cls))
    rid = ['da-lat', 'bao-loc', 'mui-ne', 'phu-quy', 'dak-nong']
    tabs = ''.join(
        '<button type="button" role="tab" id="rt-%s" aria-controls="rp-%s" aria-selected="%s" tabindex="%s"><span class="th">%s</span><span><small>%s</small>%s</span></button>'
        % (r, r, 'true' if n == 0 else 'false', '0' if n == 0 else '-1', c[1], c[0], c[2]) for n, (r, c) in enumerate(zip(rid, cards)))
    stabs = ''.join('<button type="button" role="tab" id="st-%s" aria-controls="%s" aria-selected="%s" tabindex="%s">%s</button>'
                    % (sid, sid, 'true' if n == 0 else 'false', '0' if n == 0 else '-1', name) for n, (sid, name, _, _) in enumerate(subs))
    spanels = ''.join('<div class="%s" id="%s" role="tabpanel" aria-labelledby="st-%s"%s>%s</div>'
                      % (cls, sid, sid, '' if n == 0 else ' hidden', body) for n, (sid, name, body, cls) in enumerate(subs))
    panels = ('<div class="rpanel" id="rp-da-lat" role="tabpanel" aria-labelledby="rt-da-lat"><p class="rdesc">%s <a href="%s">%s</a></p>'
              '<div class="stabs" role="tablist" aria-label="%s">%s</div>%s</div>') % (cards[0][3], t['more_dalat_href'], t['more_dalat'], t['dalat_aria'], stabs, spanels)
    blogdir = os.path.join(ROOT, L, 'blog')
    slugs = sorted(os.listdir(blogdir))
    for r, c in zip(rid[1:], cards[1:]):
        items = []
        for sl in slugs:
            if any(k in sl for k in t['keys'][r]):
                h = open(os.path.join(blogdir, sl, 'index.html'), encoding='utf-8').read()
                m = re.search(r'<h1>(.*?)</h1>', h, re.S)
                items.append('<li><a href="blog/%s/index.html">%s</a></li>' % (sl, re.sub('<[^>]+>', '', m.group(1)) if m else sl))
        body = ('<ul class="rlist">%s</ul>' % ''.join(items)) if items else '<p class="soon">%s</p>' % t['soon']
        panels += '<div class="rpanel" id="rp-%s" role="tabpanel" aria-labelledby="rt-%s" hidden><p class="rdesc">%s</p>%s</div>' % (r, r, c[3], body)
    new = ('<section class="band" id="regions"><div class="wrap"><h2>%s</h2><p class="lead">%s</p>'
           '<div class="rtabs" role="tablist" aria-label="%s">%s</div>%s</div></section>') % (h2, lead, t['regions_aria'], tabs, panels)
    for a, b in sorted(cuts, reverse=True):
        s = s[:a] + s[b:]
    i, j = sec(s, 'regions')
    s = s[:i] + new + s[j:]
    # bài viết: 8 bài + nút xem tất cả
    i, j = sec(s, 'blog')
    n = s[i:j].count('<article>')
    if n > 8:
        k = s.rfind('</div></section>', i, j)
        s = s[:k] + '<p class="allposts"><button type="button" class="btn showall">%s</button></p>' % (t['showall'] % n) + s[k:]
    css = vi_css() + '\n.hero{min-height:0!important}\n#blog .plist.all article{display:block!important}\n'
    s = s.replace('</style>', css + '</style>', 1)
    js = (wx_js(t) + ui_regions.JS.replace("getElementById('cac-vung')", "getElementById('regions')")
          + autoscroll_js(t)
          + "<script>document.querySelectorAll('.showall').forEach(b=>b.addEventListener('click',()=>{document.querySelector('#blog .plist').classList.add('all');b.remove()}))</script>\n")
    s = s.replace('</body>', js + '</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(L, 'xong', [x[0] for x in subs])


if __name__ == '__main__':
    for L in ('en', 'ko'):
        build(L)
