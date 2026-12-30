"""Cải tiến giao diện trang chủ (chạy lại an toàn – chỉ thêm khi chưa có):
- ô tìm kiếm + lối tắt chủ đề trong hero
- ô thời tiết Đà Lạt (Open-Meteo, không cần khóa) trong hero
- mục Bài viết: hiện 12 bài mới nhất + nút xem tất cả
- thanh điều hướng các trang tiếng Việt: 'Tất cả bài' + 'Tìm bài' trỏ về /blog/
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import os, re, glob

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
HOME = os.path.join(ROOT, 'index.html')

CSS = '''
/* ui-v2 */
.hsearch{margin:18px 0 0;max-width:620px}
.hsearch div{display:flex;gap:8px;background:#fff;border-radius:999px;padding:5px;box-shadow:0 6px 24px #0003}
.hsearch input{flex:1;border:0;background:transparent;font:inherit;font-size:16px;color:#17261e;padding:0 14px;min-height:46px}
.hsearch input:focus{outline:none}
.hsearch button{border:0;border-radius:999px;background:var(--pri);color:#fff;font:inherit;font-weight:700;padding:0 20px;min-height:46px;cursor:pointer}
.qchips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
.qchips a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:#ffffff2e;border:1px solid #fff9;color:#fff;text-decoration:none;font-size:15px;font-weight:600;backdrop-filter:blur(4px)}
.qchips a:hover{background:var(--acc);color:#1d1a10;border-color:var(--acc)}
.wx{margin-top:18px;display:inline-flex;flex-wrap:wrap;align-items:center;gap:6px 18px;background:#14281fcc;color:#fff;border-radius:16px;padding:12px 18px;backdrop-filter:blur(6px);max-width:100%}
.wx .now{display:flex;align-items:center;gap:10px}
.wx .now b{font-size:30px;line-height:1}
.wx .now span{font-size:14px;line-height:1.3}
.wx .days{display:flex;gap:14px;font-size:13px;line-height:1.35;color:#e3ece6}
.wx .days div{text-align:center}
.wx small{flex-basis:100%;font-size:12px;color:#c9d6ce}
.wx small a{color:inherit}
.wx svg{width:34px;height:34px;flex:none}
.wx .days svg{width:22px;height:22px;display:block;margin:2px auto}
.hero .wx svg{position:static;inset:auto}
@media(min-width:1100px){.hero .txt{position:relative}.hero .txt .wx{position:absolute;right:max(5vw,16px);bottom:clamp(28px,5vw,64px);flex-direction:column;align-items:flex-start;margin:0}}
#blog .plist article:nth-child(n+13){display:none}
.allposts{margin-top:24px}
'''

SEARCH = ('<form class="hsearch" role="search" action="blog/" method="get"><label class="sr" for="hq">Tìm cẩm nang</label>'
          '<div><input id="hq" name="q" type="search" placeholder="Tìm: săn mây, thác, bánh căn, Tết…" autocomplete="off">'
          '<button type="submit">Tìm</button></div></form>'
          '<div class="qchips" aria-label="Chủ đề nhanh">'
          '<a href="blog/?q=s%C4%83n%20m%C3%A2y">Săn mây</a><a href="blog/?q=th%C3%A1c">Thác</a>'
          '<a href="#am-thuc">Ăn gì</a><a href="#lich-trinh">Lịch trình</a><a href="#mua">Mùa đẹp</a>'
          '<a href="#di-chuyen">Đi lại</a><a href="blog/">Tất cả bài</a></div>')

WX = ('<aside class="wx" aria-label="Thời tiết Đà Lạt" aria-live="polite"><div class="now"><span>Đang tải thời tiết Đà Lạt…</span></div>'
      '<small>Nguồn: <a href="https://open-meteo.com/" rel="noopener" target="_blank">Open-Meteo</a></small></aside>')

WX_JS = r'''<script>
{
const box=document.querySelector('.wx');
const I={moon:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z" fill="#f2d27a"/></svg>',sun:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5" fill="#f2b632"/><g stroke="#f2b632" stroke-width="2" stroke-linecap="round"><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></g></svg>',
part:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="9" r="4" fill="#f2b632"/><path d="M8 19h9a4 4 0 0 0 0-8 5 5 0 0 0-9.6 1.5A3.3 3.3 0 0 0 8 19z" fill="#e8eef0"/></svg>',
cloud:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 19h10a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 7 19z" fill="#e8eef0"/></svg>',
fog:'<svg viewBox="0 0 24 24" aria-hidden="true"><g stroke="#e8eef0" stroke-width="2" stroke-linecap="round"><path d="M4 9h16M3 13h18M5 17h14"/></g></svg>',
rain:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 15h10a4 4 0 0 0 0-8 5.5 5.5 0 0 0-10.5 1.8A3.2 3.2 0 0 0 7 15z" fill="#e8eef0"/><g stroke="#8fc3ff" stroke-width="2" stroke-linecap="round"><path d="M8 18l-1 3M12 18l-1 3M16 18l-1 3"/></g></svg>',
storm:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 14h10a4 4 0 0 0 0-8 5.5 5.5 0 0 0-10.5 1.8A3.2 3.2 0 0 0 7 14z" fill="#cfd8dc"/><path d="M12 14l-2 4h3l-2 4" stroke="#f2b632" stroke-width="2" fill="none" stroke-linejoin="round"/></svg>'};
function wc(c){if(c===0)return['Trời quang','sun'];if(c<=2)return['Ít mây','part'];if(c===3)return['Nhiều mây','cloud'];if(c<=48)return['Sương mù','fog'];
 if(c<=67||(c>=80&&c<=82))return['Có mưa','rain'];if(c<=77||c===85||c===86)return['Mưa tuyết','cloud'];return['Mưa dông','storm'];}
const D=['CN','T2','T3','T4','T5','T6','T7'];
fetch('https://api.open-meteo.com/v1/forecast?latitude=11.9404&longitude=108.4583&current=is_day,temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=Asia%2FHo_Chi_Minh&forecast_days=4')
.then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{
 const c=j.current,w=wc(c.weather_code);if(!c.is_day&&(w[1]==='sun'||w[1]==='part'))w[1]='moon';
 let days='';for(let k=1;k<4;k++){const d=new Date(j.daily.time[k]+'T00:00:00'),x=wc(j.daily.weather_code[k]);
  days+='<div><b>'+D[d.getDay()]+'</b>'+I[x[1]]+Math.round(j.daily.temperature_2m_min[k])+'–'+Math.round(j.daily.temperature_2m_max[k])+'°</div>';}
 box.querySelector('.now').innerHTML=I[w[1]]+'<b>'+Math.round(c.temperature_2m)+'°C</b><span>Đà Lạt lúc này<br>'+w[0]+' · ẩm '+c.relative_humidity_2m+'% · gió '+Math.round(c.wind_speed_10m)+' km/h</span>';
 box.insertAdjacentHTML('beforeend','<div class="days">'+days+'</div>');
 const more=box.querySelector('.wx-more');if(more)box.appendChild(more);box.appendChild(box.querySelector('small'));
}).catch(()=>{box.querySelector('.now').innerHTML='<span>Đà Lạt mát quanh năm, khoảng 15–24°C.<br><a href="#mua" style="color:inherit">Xem mùa nào đẹp</a></span>';});
}
</script>
'''


def home():
    s = open(HOME, encoding='utf-8').read()
    if '/* ui-v2 */' not in s:
        s = s.replace('</style>', CSS + '.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}\n</style>', 1)
    anchor = '<a class="btn ghost" href="#cac-vung">Xem 5 vùng du lịch</a>'  # (ui-v3 đã bỏ 2 nút này sau khi chèn)
    if 'class="hsearch"' not in s:
        assert anchor in s
        s = s.replace(anchor, anchor + SEARCH + WX, 1)
    if 'class="allposts"' not in s:
        i = s.find('id="blog"')
        j = s.find('<p class="note">', i)
        n = len(re.findall(r'<article>', s[i:s.find('</section>', i)]))
        s = s[:j] + '<p class="allposts"><a class="btn" href="blog/">Xem tất cả %d bài viết · tìm theo chủ đề</a></p>' % n + s[j:]
    if 'api.open-meteo.com' not in s:
        s = s.replace('</body>', WX_JS + '</body>', 1)
    open(HOME, 'w', encoding='utf-8').write(s)


def nav():
    n = 0
    for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith(('en' + os.sep, 'ko' + os.sep)):
            continue
        s = open(p, encoding='utf-8').read()
        if 'href="/blog/">Tất cả bài</a>' in s:
            continue
        s2 = re.sub(r'<a href="[^"]*#blog">Bài viết</a>(</div></nav>)',
                    r'<a href="/blog/">Tất cả bài</a><a href="/blog/?tim=1">Tìm bài</a>\1', s, count=1)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2); n += 1
    return n


def allcount():
    """Cập nhật số bài trên nút 'Xem tất cả'."""
    s = open(HOME, encoding='utf-8').read()
    i = s.find('id="blog"')
    n = len(re.findall(r'<article>', s[i:s.find('</section>', i)]))
    s = re.sub(r'Xem tất cả \d+ bài viết', 'Xem tất cả %d bài viết' % n, s)
    open(HOME, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    home(); allcount(); print('nav:', nav())
