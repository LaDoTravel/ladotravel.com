"""Trang /thoi-tiet-da-lat/: thời tiết Đà Lạt hiện tại, 24 giờ tới, 14 ngày tới (Open-Meteo, gọi từ trình duyệt).
Khung ở trang chủ (.wx) trỏ tới trang này. Chạy lại an toàn."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import os, re, json, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
SLUG = 'thoi-tiet-da-lat'
URL = 'https://ladotravel.com/%s/' % SLUG

TITLE = 'Thời tiết Đà Lạt hôm nay và 14 ngày tới | LaDo Travel'
DESC = 'Thời tiết Đà Lạt cập nhật liên tục: nhiệt độ hiện tại, từng giờ trong 24 giờ tới và dự báo 14 ngày, kèm gợi ý mặc gì và mùa nào đẹp.'

CSS = '''<style>
.wxp{max-width:1240px;margin:0 auto;padding:24px max(5vw,16px) 64px}
.wxp h2{font-size:clamp(22px,2.6vw,28px);margin:36px 0 12px}
.wnow{display:flex;flex-wrap:wrap;align-items:center;gap:16px 32px;background:var(--pri);color:#fff;border-radius:18px;padding:24px 28px}
.wnow .big{display:flex;align-items:center;gap:14px}.wnow .big b{font-size:56px;line-height:1}
.wnow svg{width:64px;height:64px}
.wnow dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px 24px;margin:0;flex:1}
.wnow dt{font-size:13px;color:#c9d6ce}.wnow dd{margin:0;font-weight:700}
.hours{display:flex;gap:10px;overflow-x:auto;padding-bottom:8px}
.hours div{flex:none;width:78px;text-align:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 4px;font-size:14px}
.hours svg,.days svg{width:30px;height:30px;display:block;margin:4px auto}
.hours small,.days small{color:var(--mute);display:block}
.days{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.days div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;text-align:center}
.days b{display:block}.days .t{font-weight:700}
.wtips{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.wsrc{color:var(--mute);font-size:14px;margin-top:24px}
</style>
'''

JS = r'''<script>
{
const I={moon:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z" fill="#f2d27a"/></svg>',sun:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5" fill="#f2b632"/><g stroke="#f2b632" stroke-width="2" stroke-linecap="round"><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></g></svg>',
part:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="9" r="4" fill="#f2b632"/><path d="M8 19h9a4 4 0 0 0 0-8 5 5 0 0 0-9.6 1.5A3.3 3.3 0 0 0 8 19z" fill="#b8c4c9"/></svg>',
cloud:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 19h10a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 7 19z" fill="#b8c4c9"/></svg>',
fog:'<svg viewBox="0 0 24 24" aria-hidden="true"><g stroke="#9aa8ae" stroke-width="2" stroke-linecap="round"><path d="M4 9h16M3 13h18M5 17h14"/></g></svg>',
rain:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 15h10a4 4 0 0 0 0-8 5.5 5.5 0 0 0-10.5 1.8A3.2 3.2 0 0 0 7 15z" fill="#b8c4c9"/><g stroke="#3b8be0" stroke-width="2" stroke-linecap="round"><path d="M8 18l-1 3M12 18l-1 3M16 18l-1 3"/></g></svg>',
storm:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 14h10a4 4 0 0 0 0-8 5.5 5.5 0 0 0-10.5 1.8A3.2 3.2 0 0 0 7 14z" fill="#9aa8ae"/><path d="M12 14l-2 4h3l-2 4" stroke="#f2b632" stroke-width="2" fill="none" stroke-linejoin="round"/></svg>'};
function wc(c){if(c===0)return['Trời quang','sun'];if(c<=2)return['Ít mây','part'];if(c===3)return['Nhiều mây','cloud'];if(c<=48)return['Sương mù','fog'];
 if(c<=67||(c>=80&&c<=82))return['Có mưa','rain'];if(c<=77||c===85||c===86)return['Mưa tuyết','cloud'];return['Mưa dông','storm'];}
const D=['Chủ nhật','Thứ 2','Thứ 3','Thứ 4','Thứ 5','Thứ 6','Thứ 7'],R=Math.round;
fetch('https://api.open-meteo.com/v1/forecast?latitude=11.9404&longitude=108.4583&current=is_day,temperature_2m,apparent_temperature,relative_humidity_2m,weather_code,wind_speed_10m,precipitation&hourly=temperature_2m,weather_code,precipitation_probability,is_day&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,sunrise,sunset,uv_index_max&timezone=Asia%2FHo_Chi_Minh&forecast_days=14')
.then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{
 const c=j.current,w=wc(c.weather_code),d=j.daily;if(!c.is_day&&(w[1]==='sun'||w[1]==='part'))w[1]='moon';const _=0,tm=s=>s.slice(11,16);
 document.getElementById('wnow').innerHTML='<div class="big">'+I[w[1]]+'<b>'+R(c.temperature_2m)+'°C</b><span>'+w[0]+'<br><small>Cảm giác như '+R(c.apparent_temperature)+'°C</small></span></div>'+
  '<dl><div><dt>Hôm nay</dt><dd>'+R(d.temperature_2m_min[0])+'–'+R(d.temperature_2m_max[0])+'°C</dd></div><div><dt>Khả năng mưa</dt><dd>'+(d.precipitation_probability_max[0]??'–')+'%</dd></div>'+
  '<div><dt>Độ ẩm</dt><dd>'+c.relative_humidity_2m+'%</dd></div><div><dt>Gió</dt><dd>'+R(c.wind_speed_10m)+' km/h</dd></div>'+
  '<div><dt>Mặt trời mọc / lặn</dt><dd>'+tm(d.sunrise[0])+' / '+tm(d.sunset[0])+'</dd></div><div><dt>Chỉ số UV</dt><dd>'+R(d.uv_index_max[0])+'</dd></div></dl>';
 const now=c.time.slice(0,13);let k=j.hourly.time.findIndex(t=>t.slice(0,13)===now);if(k<0)k=0;let h='';
 for(let i=k;i<k+24&&i<j.hourly.time.length;i++){const x=wc(j.hourly.weather_code[i]);if(!j.hourly.is_day[i]&&(x[1]==='sun'||x[1]==='part'))x[1]='moon';h+='<div><small>'+j.hourly.time[i].slice(11,16)+'</small>'+I[x[1]]+'<b>'+R(j.hourly.temperature_2m[i])+'°</b><small>mưa '+(j.hourly.precipitation_probability[i]??0)+'%</small></div>';}
 document.getElementById('hours').innerHTML=h;
 let s='';for(let i=0;i<d.time.length;i++){const dt=new Date(d.time[i]+'T00:00:00'),x=wc(d.weather_code[i]);
  s+='<div><b>'+(i===0?'Hôm nay':D[dt.getDay()])+'</b><small>'+dt.getDate()+'/'+(dt.getMonth()+1)+'</small>'+I[x[1]]+'<span class="t">'+R(d.temperature_2m_min[i])+'–'+R(d.temperature_2m_max[i])+'°C</span><small>'+x[0]+' · mưa '+(d.precipitation_probability_max[i]??0)+'%</small></div>';}
 document.getElementById('days').innerHTML=s;
 document.getElementById('upd').textContent='Cập nhật lúc '+tm(c.time)+' (giờ Việt Nam).';
}).catch(()=>{document.getElementById('wnow').innerHTML='<p>Chưa tải được dữ liệu thời tiết. Thử tải lại trang sau ít phút.</p>';});
}
</script>'''


def build():
    tpl = open(os.path.join(ROOT, 'blog', 'thung-lung-vang-ho-suoi-vang', 'index.html'), encoding='utf-8').read()
    he = tpl.find('</head>')
    head = tpl[:he]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % DESC, head)
    head = head.replace('https://ladotravel.com/blog/thung-lung-vang-ho-suoi-vang/', URL)
    head = head.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % TITLE, head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % DESC, head)
    head = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="Thời tiết Đà Lạt">', head)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": URL + "#page", "url": URL, "name": TITLE, "description": DESC, "inLanguage": "vi",
         "isPartOf": {"@id": "https://ladotravel.com/#website"}, "about": {"@type": "City", "name": "Đà Lạt"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": "https://ladotravel.com/"},
            {"@type": "ListItem", "position": 2, "name": "Thời tiết Đà Lạt", "item": URL}]}]}
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False), head, count=1, flags=re.S)
    head += CSS
    pre = tpl[he:tpl.find('</nav>') + 6]
    foot = tpl[tpl.find('<footer'):].split('<script>')[0]
    body = ('<header class="ahead" id="top"><div class="wrap"><div class="crumb"><a href="../../index.html">Trang chủ</a><span>›</span><span>Thời tiết Đà Lạt</span></div>'
            '<h1>Thời tiết Đà Lạt hôm nay và 14 ngày tới</h1><p class="lede">Nhiệt độ hiện tại, từng giờ trong 24 giờ tới và dự báo 14 ngày cho trung tâm Đà Lạt (độ cao khoảng 1.500 m). Dữ liệu cập nhật mỗi lần mở trang.</p></div></header>'
            '<main id="noidung" class="wxp"><section aria-labelledby="h-now"><h2 id="h-now" class="sr">Thời tiết hiện tại</h2><div class="wnow" id="wnow" aria-live="polite"><p>Đang tải thời tiết Đà Lạt…</p></div><p class="wsrc" id="upd"></p></section>'
            '<section aria-labelledby="h-hr"><h2 id="h-hr">24 giờ tới</h2><div class="hours" id="hours"></div></section>'
            '<section aria-labelledby="h-d"><h2 id="h-d">Dự báo 14 ngày</h2><div class="days" id="days"></div><p class="wsrc">Dự báo càng xa càng kém chính xác; với ngày thứ 8 trở đi chỉ nên xem như xu hướng.</p></section>'
            '<section aria-labelledby="h-t"><h2 id="h-t">Mặc gì khi đi Đà Lạt?</h2><div class="wtips"><ul>'
            '<li>Sáng sớm và tối ở Đà Lạt lạnh hơn ban ngày khá nhiều, nhất là các tháng cuối năm: mang áo khoác dày, khăn và tất.</li>'
            '<li>Đi săn mây lúc 5 giờ sáng: thêm găng tay, áo gió; đường đồi có thể ướt sương.</li>'
            '<li>Mùa mưa (khoảng tháng 5–10) thường mưa chiều: mang áo mưa, giày chống trơn và xếp điểm ngoài trời vào buổi sáng.</li>'
            '<li>Nắng cao nguyên vẫn gắt dù trời mát: kem chống nắng, mũ, kính.</li></ul></div>'
            '<p>Đọc thêm: <a href="../blog/da-lat-thang-nao-dep-nhat/index.html">Đà Lạt tháng nào đẹp nhất</a> · <a href="../blog/san-may-da-lat/index.html">Săn mây Đà Lạt</a> · <a href="../blog/lich-trinh-da-lat-3-ngay-2-dem/index.html">Lịch trình Đà Lạt 3 ngày 2 đêm</a></p></section>'
            '<p class="wsrc">Nguồn dữ liệu: <a href="https://open-meteo.com/" rel="noopener">Open-Meteo</a> (giấy phép CC BY 4.0).</p></main>')
    page = head + pre.replace('href="../../', 'href="../') + '\n' + body.replace('href="../../', 'href="../') + '\n' + foot.replace('href="../../', 'href="../') + JS + '\n</body></html>\n'
    os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
    open(os.path.join(ROOT, SLUG, 'index.html'), 'w', encoding='utf-8').write(page)
    sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    if '<loc>%s</loc>' % URL not in sm:
        sm = sm.replace('</urlset>', '<url><loc>%s</loc><changefreq>hourly</changefreq><xhtml:link rel="alternate" hreflang="vi" href="%s"/><xhtml:link rel="alternate" hreflang="x-default" href="%s"/></url>\n</urlset>' % (URL, URL, URL))
        open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
    # khung ở trang chủ: bấm vào được
    hp = os.path.join(ROOT, 'index.html'); s = open(hp, encoding='utf-8').read()
    if 'class="wx-more"' not in s:
        s = s.replace('<small>Nguồn: <a href="https://open-meteo.com/" rel="noopener" target="_blank">Open-Meteo</a></small></aside>',
                      '<a class="wx-more" href="%s/">Xem 24 giờ & 14 ngày tới ›</a><small>Nguồn: <a href="https://open-meteo.com/" rel="noopener" target="_blank">Open-Meteo</a></small></aside>' % SLUG, 1)
        s = s.replace('/* ui-v3: phần đầu gọn */', '/* ui-v3: phần đầu gọn */\n.wx-more{flex-basis:100%;display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:var(--acc);color:#1d1a10;font-weight:700;font-size:14px;text-decoration:none;width:max-content}\n.wx-more:hover{background:#ffd166}', 1)
        # thêm vào chủ đề nhanh
        s = s.replace('<a href="#mua">Mùa đẹp</a><a href="#di-chuyen">Đi lại</a>', '<a href="#mua">Mùa đẹp</a><a href="%s/">Thời tiết</a><a href="#di-chuyen">Đi lại</a>' % SLUG, 1) if False else s
        open(hp, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    build(); print('ok')
