"""Gộp các khung Đà Lạt (10 điểm đến, Ăn gì, Lịch trình, Mùa đẹp, Đi lại) vào khung
"5 vùng du lịch của Lâm Đồng" dạng tab. Vùng khác: giới thiệu + bài viết về vùng đó.
Chạy một lần (có kiểm tra để không chạy trùng)."""
import os, re, json, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
HP = os.path.join(ROOT, 'index.html')

REGION_KEYS = {  # vùng -> từ khóa trong slug bài viết
    'bao-loc': ['bao-loc', 'dambri', 'di-linh', 'cau-dat'],
    'mui-ne': ['mui-ne', 'phan-thiet'],
    'phu-quy': ['phu-quy'],
    'dak-nong': ['ta-dung', 'gia-nghia', 'dak-nong', 'nui-lua'],
}


def sec(s, sid):
    k = s.find('id="%s"' % sid)
    i = s.rfind('<section', 0, k)
    j = s.find('</section>', i) + len('</section>')
    return i, j


def inner_wrap(block):
    """phần bên trong <div class="wrap"> … </div></section>, bỏ h2"""
    a = block.find('<div class="wrap">') + len('<div class="wrap">')
    b = block.rfind('</div></section>')
    t = block[a:b]
    return re.sub(r'<h2>.*?</h2>', '', t, count=1, flags=re.S)


def build():
    s = open(HP, encoding='utf-8').read()
    if 'class="rtabs"' in s:
        print('đã có'); return
    arts = json.load(open(os.path.join(ROOT, 'search.json'), encoding='utf-8'))

    # 1. thẻ vùng
    i, j = sec(s, 'cac-vung'); cv = s[i:j]
    cards = re.findall(r'<article class="card[^"]*" data-c="([^"]*)"><div class="art">(<svg.*?</svg>)</div><div class="body"><span class="tag">[^<]*</span><h3>([^<]*)</h3><p>(.*?)</p>', cv, re.S)
    assert len(cards) == 5, len(cards)
    lead = re.search(r'<p class="lead">(.*?)</p>', cv).group(1)

    # 2. nội dung Đà Lạt
    i2, j2 = sec(s, 'diem-den'); dd = inner_wrap(s[i2:j2])
    dd = dd.replace('Những nơi đáng đi nhất cho lần đầu đến Đà Lạt. Chọn nhóm để lọc nhanh.', 'Những nơi đáng đi nhất cho lần đầu đến Đà Lạt.')
    k = s.find('<section class="band soft duo">'); kj = s.find('</section>', k) + 10; duo = s[k:kj]
    am = re.search(r'<div id="am-thuc">(.*?)</div><div id="lich-trinh">', duo, re.S).group(1)
    lt = re.search(r'<div id="lich-trinh">(.*?)</div></div></section>', duo, re.S).group(1)
    am = re.sub(r'<h2>.*?</h2>', '', am); lt = re.sub(r'<h2>.*?</h2>', '', lt)
    i3, j3 = sec(s, 'mua'); mua = inner_wrap(s[i3:j3])
    i4, j4 = sec(s, 'di-chuyen'); dc = inner_wrap(s[i4:j4])

    SUB = [('diem-den', 'Điểm đến', dd), ('am-thuc', 'Ăn gì', am), ('lich-trinh', 'Lịch trình 3 ngày', lt),
           ('mua', 'Mùa đẹp', mua), ('di-chuyen', 'Đi lại', dc)]

    rid = ['da-lat', 'bao-loc', 'mui-ne', 'phu-quy', 'dak-nong']
    tabs = ''.join(
        '<button type="button" role="tab" id="rt-%s" aria-controls="rp-%s" aria-selected="%s" tabindex="%s"><span class="th">%s</span><span><small>%s</small>%s</span></button>'
        % (r, r, 'true' if n == 0 else 'false', '0' if n == 0 else '-1', c[1], c[0], c[2]) for n, (r, c) in enumerate(zip(rid, cards)))

    # panel Đà Lạt
    stabs = ''.join('<button type="button" role="tab" id="st-%s" aria-controls="%s" aria-selected="%s" tabindex="%s">%s</button>'
                    % (sid, sid, 'true' if n == 0 else 'false', '0' if n == 0 else '-1', name) for n, (sid, name, _) in enumerate(SUB))
    spanels = ''.join('<div class="spanel" id="%s" role="tabpanel" aria-labelledby="st-%s"%s>%s</div>'
                      % (sid, sid, '' if n == 0 else ' hidden', body) for n, (sid, name, body) in enumerate(SUB))
    p_dalat = ('<div class="rpanel" id="rp-da-lat" role="tabpanel" aria-labelledby="rt-da-lat"><p class="rdesc">%s <a href="blog/da-lat-co-gi-choi/index.html">Đà Lạt có gì chơi →</a></p>'
               '<div class="stabs" role="tablist" aria-label="Cẩm nang Đà Lạt">%s</div>%s</div>') % (cards[0][3], stabs, spanels)

    panels = p_dalat
    for r, c in zip(rid[1:], cards[1:]):
        items = [a for a in arts if any(k in a['u'] for k in REGION_KEYS[r])]
        lis = ''.join('<li><a href="%s">%s</a></li>' % (a['u'].lstrip('/') + 'index.html', html.escape(a['t'])) for a in items[:6])
        body = ('<ul class="rlist">%s</ul>' % lis) if lis else '<p class="soon">Cẩm nang đang được chuẩn bị.</p>'
        panels += ('<div class="rpanel" id="rp-%s" role="tabpanel" aria-labelledby="rt-%s" hidden><p class="rdesc">%s</p>%s</div>' % (r, r, c[3], body))

    new = ('<section class="band" id="cac-vung"><div class="wrap"><h2>5 vùng du lịch của Lâm Đồng</h2><p class="lead">%s</p>'
           '<div class="rtabs" role="tablist" aria-label="Chọn vùng">%s</div>%s</div></section>') % (lead, tabs, panels)

    # 3. thay: cac-vung -> new; bỏ diem-den, duo, mua, di-chuyen
    cuts = sorted([(i2, j2), (k, kj), (i3, j3), (i4, j4)], reverse=True)
    for a, b in cuts:
        s = s[:a] + s[b:]
    i, j = sec(s, 'cac-vung')
    s = s[:i] + new + s[j:]

    s = s.replace('</style>', CSS + '</style>', 1)
    s = s.replace('</body>', JS + '</body>', 1)
    open(HP, 'w', encoding='utf-8').write(s)
    print('xong')


CSS = '''
/* regions: 5 vùng dạng tab */
.rtabs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-bottom:16px}
.rtabs button{display:flex;align-items:center;gap:10px;text-align:left;font:inherit;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px;cursor:pointer;min-height:56px}
.rtabs button[aria-selected=true]{border:2px solid var(--acc);box-shadow:0 4px 14px #0001}
.rtabs .th{flex:none;width:56px;height:40px;border-radius:9px;overflow:hidden;position:relative}
.rtabs .th svg{position:absolute;inset:0;width:100%;height:100%}
.rtabs small{display:block;color:var(--mute);font-size:12px}
.rtabs span span,.rtabs button>span:last-child{font-weight:700;font-size:15px;line-height:1.25}
.rdesc{color:var(--mute);margin:0 0 12px;max-width:80ch;font-size:15px}
.rdesc a{font-weight:700;color:var(--hl)}
.stabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin-bottom:14px}
.stabs button{font:inherit;font-size:15px;font-weight:600;background:none;border:0;border-bottom:3px solid transparent;padding:8px 12px;min-height:44px;color:var(--mute);cursor:pointer}
.stabs button[aria-selected=true]{color:var(--ink);border-bottom-color:var(--acc)}
.rpanel[hidden],.spanel[hidden]{display:none}
.spanel .mo{min-height:96px;padding:10px 8px}
.spanel .mo.wet{background:light-dark(#d9e6f2,#22313d)}.spanel .legend span::before{background:var(--soft)}.spanel .legend span.w::before{background:light-dark(#d9e6f2,#22313d)}
.spanel .lead{margin-bottom:10px}
.rlist{margin:0;padding-left:18px;display:grid;gap:6px;columns:2}
.rlist a{font-weight:600}
@media(max-width:900px){.rtabs{display:flex;overflow-x:auto;margin-inline:calc(-1*max(5vw,16px));padding:0 max(5vw,16px) 6px}.rtabs button{flex:none;width:200px}.stabs{flex-wrap:nowrap;overflow-x:auto}.stabs button{flex:none}.rlist{columns:1}}
'''

JS = r'''<script>
/* tab vùng + tab con Đà Lạt; link #diem-den, #am-thuc… mở đúng tab */
(function(){
function wire(list,onpick){const tabs=[...list.querySelectorAll('[role=tab]')];
 function pick(t,focus){tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on});if(focus)t.focus();if(onpick)onpick(t);}
 tabs.forEach(t=>t.addEventListener('click',()=>pick(t)));
 list.addEventListener('keydown',e=>{const i=tabs.indexOf(document.activeElement);if(i<0)return;
  if(e.key==='ArrowRight'){pick(tabs[(i+1)%tabs.length],true);e.preventDefault()}if(e.key==='ArrowLeft'){pick(tabs[(i+tabs.length-1)%tabs.length],true);e.preventDefault()}});
 return pick;}
const rl=document.querySelector('.rtabs'),sl=document.querySelector('.stabs');if(!rl)return;
const pickR=wire(rl),pickS=wire(sl);
function go(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;
 const st=document.getElementById('st-'+h);
 if(st){pickR(document.getElementById('rt-da-lat'));pickS(st);const sc=()=>document.getElementById('cac-vung').scrollIntoView();sc();setTimeout(sc,60);setTimeout(sc,400);}}
addEventListener('hashchange',go);go();addEventListener('load',()=>{if(location.hash)go()});
})();
</script>
'''

if __name__ == '__main__':
    build()
