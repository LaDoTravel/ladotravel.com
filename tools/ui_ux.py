"""Tối ưu trải nghiệm toàn trang (chạy lại được, có đánh dấu ux-v1):
1. Chân trang: bỏ cột "Sắp ra mắt" đã lỗi thời -> "Vùng khác" có link tới bài thật.
2. Trên điện thoại: thanh menu tự ẩn khi cuộn xuống, hiện lại khi cuộn lên (đỡ chiếm 1/7 màn hình).
3. Nút "lên đầu trang" sau khi cuộn quá 1,5 màn hình.
4. Video Shorts xem ngay trong bài: ảnh bìa + nút phát, bấm mới tải YouTube (không làm chậm trang).
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import links  # link nội bộ sạch (xem tools/links.py)
import json
import os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')

FOOT = {
    'vi': ('<div><b>Sắp ra mắt</b><span>Cẩm nang Mũi Né · Bảo Lộc · Phú Quý · Đắk Nông</span></div>',
           '<div><b>Vùng khác</b><a href="/blog/bao-loc-co-gi-choi/">Bảo Lộc</a><a href="/blog/mui-ne-co-gi-choi/">Mũi Né</a>'
           '<a href="/blog/dao-phu-quy/">Đảo Phú Quý</a><a href="/blog/ho-ta-dung/">Tà Đùng – Đắk Nông</a></div>'),
    'en': ('<div><b>Coming soon</b><span>Guides to Mui Ne · Bao Loc · Phu Quy · Dak Nong</span></div>',
           '<div><b>Other regions</b><a href="/en/blog/mui-ne-thuoc-tinh-nao/">Mui Ne – Phan Thiet</a>'
           '<a href="/en/blog/ho-ta-dung/">Ta Dung Lake – Dak Nong</a><span>Bao Loc · Phu Quy guides coming soon</span></div>'),
}

LABEL = {
    'vi': dict(top='Lên đầu trang', play='Phát video', share='Chia sẻ bài', copied='Đã chép link', install='📲 Cài LaDo Travel lên điện thoại', save='Lưu bài', saved='Đã lưu', list='🔖 Bài đã lưu', empty='Chưa lưu bài nào', close='Đóng'),
    'en': dict(top='Back to top', play='Play video', share='Share', copied='Link copied', install='📲 Install LaDo Travel on your phone', save='Save', saved='Saved', list='🔖 Saved articles', empty='Nothing saved yet', close='Close'),
    'ko': dict(top='맨 위로', play='동영상 재생', share='공유하기', copied='링크 복사됨', install='📲 LaDo Travel 앱 설치', save='저장', saved='저장됨', list='🔖 저장한 글', empty='저장한 글이 없습니다', close='닫기'),
}

CSS = '''<style>/* ux-v1 */
nav{transition:transform .25s ease}
@media (max-width:760px){nav.nav-up{transform:translateY(-100%)}}
.to-top{position:fixed;right:14px;bottom:14px;z-index:29;width:44px;height:44px;border-radius:50%;border:1px solid #ffffff55;background:#1d3a2ccc;color:#fff;font-size:20px;line-height:1;cursor:pointer;box-shadow:0 4px 14px #0003;opacity:0;pointer-events:none;transform:translateY(8px);transition:opacity .2s,transform .2s;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.to-top.on{opacity:1;pointer-events:auto;transform:none}
.yt{position:relative;display:block;width:min(100%,300px);aspect-ratio:9/16;margin:14px 0 22px;border:0;padding:0;border-radius:16px;overflow:hidden;background:#000 center/cover no-repeat;cursor:pointer;box-shadow:0 6px 22px #0002}
.yt::after{content:"";position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:14px;background:#e62117 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 7l8 5-8 5z' fill='%23fff'/%3E%3C/svg%3E") center/30px no-repeat;opacity:.92;transition:opacity .2s}
.yt:hover::after{opacity:1}
.yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
@media (max-width:760px){.toc.toc-c ol{display:none}.toc .toc-t{all:unset;display:flex;justify-content:space-between;align-items:center;width:100%;font-weight:800;cursor:pointer;min-height:28px}.toc .toc-t::after{content:"▾";font-size:14px;transition:transform .2s}.toc:not(.toc-c) .toc-t::after{transform:rotate(180deg)}.toc:not(.toc-c) ol{margin-top:10px}}
@media (min-width:761px){.toc .toc-t{all:unset;font-weight:800}.toc .toc-t::after{content:none}}
/* chân trang: mạng xã hội 1 dòng */
footer .soc{display:inline-flex;flex-wrap:wrap;gap:2px 0;font-size:0}
footer .soc a{font-size:15px;white-space:nowrap;margin-right:16px}
@media (min-width:900px){footer .wrap{grid-template-columns:1.7fr 1fr 1fr}}
@media (max-width:480px){footer .soc a{font-size:14px;margin-right:12px}}
footer .inst{display:block;margin-top:12px;min-height:40px;padding:0 16px;border-radius:999px;border:1px solid #f2b63288;background:#f2b63222;color:#fff;font:inherit;font-size:14px;font-weight:700;cursor:pointer}
/* trang chi tiết */
.rprog{position:fixed;left:0;top:0;height:3px;width:0;background:#f2b632;z-index:40;pointer-events:none}
.ahead{padding:clamp(16px,2vw,26px) max(5vw,16px) clamp(18px,2.2vw,28px)}
.ahead .crumb{font-size:14px}
.ahead h1{font-size:clamp(26px,2.9vw,36px);line-height:1.2;margin:.25em 0 .35em}
.prose>.lede{font-size:18px;line-height:1.65;color:inherit;margin:0 0 20px;font-weight:500}
.ahead .meta{margin-top:4px}
.ahead .meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin:10px 0 0}
.prose{padding-top:22px}
.share{display:inline-flex;align-items:center;gap:6px;min-height:30px;padding:0 12px;border-radius:999px;border:1px solid #ffffff55;background:#ffffff14;color:#fff;font:inherit;font-size:13px;font-weight:700;cursor:pointer}
.share:hover{background:#ffffff26}
.share svg{width:16px;height:16px}
.share.sv-on{background:#f3b631;border-color:#f3b631;color:#1d3a2c}
.svl{display:inline-flex;align-items:center;margin:10px 10px 0 0;min-height:36px;padding:0 14px;border-radius:999px;border:1px solid #ffffff55;background:transparent;color:inherit;font:inherit;font-size:14px;cursor:pointer}
dialog.svd{margin:auto;inset:0;border:0;border-radius:16px;padding:0;width:min(520px,92vw);max-height:80vh;box-shadow:0 20px 60px #0005}
dialog.svd::backdrop{background:#0007}
.svd .h{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;background:#1d3a2c;color:#fff;font-weight:700}
.svd .h button{background:none;border:0;color:#fff;font-size:22px;cursor:pointer}
.svd ul{list-style:none;margin:0;padding:6px 0;overflow:auto;max-height:60vh}
.svd li{display:flex;gap:10px;align-items:flex-start;padding:10px 18px;border-bottom:1px solid #eee}
.svd li a{flex:1;color:#1d3a2c;font-weight:600;text-decoration:none;line-height:1.4}
.svd li button{background:none;border:0;color:#999;font-size:18px;cursor:pointer}
.svd p{padding:18px;margin:0;color:#666}
.mapbtn{margin:-4px 0 18px}.contact{margin:-6px 0 14px;font-size:15px;line-height:1.7}.contact a{font-weight:700;white-space:nowrap}.contact small{opacity:.65}.mapbtn a{display:inline-flex;align-items:center;min-height:40px;padding:0 16px;border-radius:999px;background:#1d3a2c;color:#fff!important;font-weight:700;font-size:15px;text-decoration:none}.mapbtn a:hover{background:#2a5040}
.ganote{font-size:12px;opacity:.6;margin:14px 0 0}
.safe{margin:18px 0;padding:12px 14px;border-radius:12px;background:#fff8e6;border-left:4px solid #f3b631;font-size:15px;line-height:1.65}
.fixnote{margin:22px 0 6px;font-size:14px;opacity:.75}
.trust{margin:28px 0 8px;padding:14px 16px;border-radius:12px;background:#f3f6f4;border-left:4px solid #f3b631;font-size:15px;line-height:1.6}
.trust a{font-weight:700}
ul.rnext{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
ul.rnext li{margin:0}
ul.rnext a{display:flex;justify-content:space-between;align-items:center;gap:10px;height:100%;box-sizing:border-box;padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:var(--card);text-decoration:none;color:inherit;font-weight:600;font-size:15px;line-height:1.45;transition:border-color .15s,transform .15s}
ul.rnext a::after{content:"›";font-size:22px;color:#c8962a;flex:none}
ul.rnext a:hover{border-color:#c8962a;transform:translateY(-1px)}
.toc-side{display:none}
@media (min-width:1300px){.toc-side{display:block;position:fixed;top:96px;left:max(16px,calc(50% - 410px - 268px));width:240px;max-height:calc(100vh - 130px);overflow:auto;font-size:14px;line-height:1.45;opacity:0;pointer-events:none;transition:opacity .2s}
.toc-side.on{opacity:1;pointer-events:auto}
.toc-side b{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#6b7a70;margin-bottom:8px}
.toc-side a{display:block;padding:6px 10px;border-left:2px solid var(--line);color:#4a5a50;text-decoration:none}
.toc-side a:hover{color:#1d3a2c}
.toc-side a.act{border-left-color:#c8962a;color:#1d3a2c;font-weight:700;background:#c8962a12}}
@media (max-width:640px){
.ahead{padding:18px 16px 22px}
.ahead h1{font-size:26px;line-height:1.22}
.prose>.lede{font-size:17px}
.prose{font-size:16.5px}
table.tcards,table.tcards tbody{display:block;border:0}
table.tcards thead{display:none}
table.tcards tr{display:block;border:1px solid var(--line);border-radius:12px;margin:0 0 10px;overflow:hidden;background:var(--card)}
table.tcards td{display:grid;grid-template-columns:36% 1fr;gap:10px;border:0;border-top:1px solid var(--line);padding:8px 12px;text-align:left}
table.tcards td::before{content:attr(data-label);font-weight:700;font-size:13px;color:#6b7a70}
table.tcards td:first-child{display:block;border-top:0;background:#1d3a2c0d;font-weight:800}
table.tcards td:first-child::before{content:none}
.tblwrap:has(table.tcards){overflow:visible;border:0}
}
@media (prefers-reduced-motion:reduce){nav,.to-top,.toc-side{transition:none}}
</style>'''

JS = '''<script>/* ux-v1 */
(function(){
var L=__L__;
/* app: đọc lại khi mất sóng */
if('serviceWorker' in navigator&&location.protocol==='https:')addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})});
var dp;addEventListener('beforeinstallprompt',function(ev){ev.preventDefault();dp=ev;var f=document.querySelector('footer .wrap>div');if(!f||document.querySelector('.inst'))return;
 var ib=document.createElement('button');ib.type='button';ib.className='inst';ib.textContent=L.install;
 ib.addEventListener('click',function(){if(!dp)return;dp.prompt();dp.userChoice.finally(function(){dp=null;ib.remove()})});f.appendChild(ib);});
/* bài đã lưu (lưu trên máy người đọc) */
function SV(){try{return JSON.parse(localStorage.getItem('lado-saved')||'[]')}catch(e){return []}}
function SVw(a){try{localStorage.setItem('lado-saved',JSON.stringify(a.slice(0,100)))}catch(e){}}
var pre=(location.pathname.match(/^\\/(en|ko)\\//)||[])[0]||'/';
function svb(){var f=document.querySelector('footer .wrap>div');if(!f)return;var a=SV().filter(function(x){return x.u.indexOf(pre)===0&&(pre!=='/'||!/^\\/(en|ko)\\//.test(x.u))});
 var btn=document.querySelector('.svl');if(!a.length){if(btn)btn.remove();return}
 if(!btn){btn=document.createElement('button');btn.type='button';btn.className='svl';f.appendChild(btn);btn.addEventListener('click',svo)}
 btn.textContent=L.list+' ('+a.length+')';}
function svo(){var d=document.querySelector('dialog.svd');if(d)d.remove();d=document.createElement('dialog');d.className='svd';
 var h=document.createElement('div');h.className='h';h.textContent=L.list;var x=document.createElement('button');x.type='button';x.setAttribute('aria-label',L.close);x.textContent='\\u00d7';x.onclick=function(){d.close()};h.appendChild(x);d.appendChild(h);
 var a=SV().filter(function(x){return x.u.indexOf(pre)===0&&(pre!=='/'||!/^\\/(en|ko)\\//.test(x.u))});
 if(!a.length){var p=document.createElement('p');p.textContent=L.empty;d.appendChild(p)}
 else{var ul=document.createElement('ul');a.forEach(function(it){var li=document.createElement('li');var l=document.createElement('a');l.href=it.u;l.textContent=it.t;
  var r=document.createElement('button');r.type='button';r.textContent='\\u00d7';r.setAttribute('aria-label','x');r.onclick=function(){SVw(SV().filter(function(y){return y.u!==it.u}));li.remove();svb();var b2=document.querySelector('.share.sv-on');if(b2&&it.u===location.pathname)location.reload()};
  li.appendChild(l);li.appendChild(r);ul.appendChild(li)});d.appendChild(ul)}
 d.addEventListener('click',function(e){if(e.target===d)d.close()});document.body.appendChild(d);d.showModal();}
svb();
/* menu tự ẩn trên điện thoại */
var nav=document.querySelector('nav'),lastY=scrollY;
addEventListener('scroll',function(){var y=scrollY;if(!nav)return;
 if(innerWidth<=760&&y>lastY+6&&y>140&&!nav.contains(document.activeElement))nav.classList.add('nav-up');
 else if(y<lastY-6||y<140)nav.classList.remove('nav-up');lastY=y;},{passive:true});
/* nút lên đầu trang */
var b=document.createElement('button');b.type='button';b.className='to-top';b.setAttribute('aria-label',L.top);b.title=L.top;b.textContent='\\u2191';
b.addEventListener('click',function(){scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});
document.body.appendChild(b);
function tt(){b.classList.toggle('on',scrollY>innerHeight*1.5&&!document.querySelector('.as-stop'))}
addEventListener('scroll',tt,{passive:true});tt();
/* mục lục thu gọn trên điện thoại */
document.querySelectorAll('.toc').forEach(function(t){var h=t.querySelector('b');if(!h)return;var c=t.querySelectorAll('li').length;
 var btn=document.createElement('button');btn.type='button';btn.className='toc-t';btn.textContent=h.textContent+' ('+c+')';h.replaceWith(btn);
 t.classList.add('toc-c');btn.setAttribute('aria-expanded','false');
 btn.addEventListener('click',function(){var o=t.classList.toggle('toc-c');btn.setAttribute('aria-expanded',String(!o))});
 t.addEventListener('click',function(e){if(e.target.closest('a'))t.classList.add('toc-c')});});
/* trang chi tiết */
var main=document.querySelector('main.prose'),head=document.querySelector('.ahead');
if(main&&head){
 var bar=document.createElement('div');bar.className='rprog';document.body.appendChild(bar);
 function pr(){var a=main.offsetTop,z=main.offsetTop+main.offsetHeight-innerHeight;bar.style.width=Math.max(0,Math.min(1,(scrollY-a)/(z-a||1)))*100+'%'}
 addEventListener('scroll',pr,{passive:true});pr();
 var meta=head.querySelector('.meta');if(meta){var sh=document.createElement('button');sh.type='button';sh.className='share';
  sh.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>'+L.share;
  sh.addEventListener('click',function(){var u=location.href.split('#')[0].split('?')[0],t=document.title;
   if(navigator.share)navigator.share({title:t,url:u}).catch(function(){});
   else if(navigator.clipboard)navigator.clipboard.writeText(u).then(function(){sh.lastChild.textContent=L.copied;setTimeout(function(){sh.lastChild.textContent=L.share},2000)});});
  meta.innerHTML='<span>'+meta.innerHTML+'</span>';meta.appendChild(sh);
  var sv=document.createElement('button');sv.type='button';sv.className='share';var me=location.pathname;
  function svs(){var on=SV().some(function(x){return x.u===me});sv.classList.toggle('sv-on',on);sv.textContent=(on?'\\u2714 ':'\\ud83d\\udd16 ')+(on?L.saved:L.save);sv.setAttribute('aria-pressed',String(on))}
  sv.addEventListener('click',function(){var a=SV(),i=a.findIndex(function(x){return x.u===me});
   if(i>=0)a.splice(i,1);else a.unshift({u:me,t:(document.querySelector('h1')||{}).textContent||document.title});SVw(a);svs();svb()});
  svs();meta.appendChild(sv);}
 main.querySelectorAll('table').forEach(function(tb){var th=[].map.call(tb.querySelectorAll('thead th'),function(x){return x.textContent.trim()});if(!th.length)return;
  tb.querySelectorAll('tbody tr').forEach(function(tr){[].forEach.call(tr.children,function(td,i){if(th[i])td.setAttribute('data-label',th[i])})});tb.classList.add('tcards');});
 main.querySelectorAll('h2').forEach(function(h){var u=h.nextElementSibling;if(u&&u.tagName==='UL'&&!u.classList.contains('src')&&u.querySelectorAll('a').length===u.children.length&&/Đọc thêm|Read next|함께 읽기/.test(h.textContent))u.classList.add('rnext')});
 var toc=main.querySelector('.toc');
 if(toc){var side=document.createElement('aside');side.className='toc-side';side.setAttribute('aria-label',(toc.querySelector('.toc-t,b')||{}).textContent||'');
  var tt=document.createElement('b');tt.textContent=((toc.querySelector('.toc-t,b')||{}).textContent||'').replace(/\\s*\\(\\d+\\)$/,'');side.appendChild(tt);
  var links=[];toc.querySelectorAll('a').forEach(function(a){var c=a.cloneNode(true);side.appendChild(c);links.push(c)});document.body.appendChild(side);
  var secs=links.map(function(a){return document.getElementById(decodeURIComponent(a.hash.slice(1)))});
  var foot=document.querySelector('footer');
  function sp(){var ft=foot?foot.getBoundingClientRect().top:innerHeight*2,room=Math.min(innerHeight-130,ft-96-24);
   side.style.maxHeight=Math.max(room,0)+'px';side.classList.toggle('on',toc.getBoundingClientRect().bottom<0&&room>140);var cur=0;
   secs.forEach(function(e,i){if(e&&e.getBoundingClientRect().top<220)cur=i});links.forEach(function(a,i){a.classList.toggle('act',i===cur)})}
  addEventListener('scroll',sp,{passive:true});addEventListener('resize',sp);sp();}
}
/* video Shorts xem ngay trong bài */
document.querySelectorAll('main a[href*="youtube.com/shorts/"]').forEach(function(a){
 var m=a.href.match(/shorts\\/([A-Za-z0-9_-]{6,})/);if(!m)return;var id=m[1],p=a.closest('p');if(!p||p.nextElementSibling&&p.nextElementSibling.classList.contains('yt'))return;
 var v=document.createElement('button');v.type='button';v.className='yt';v.setAttribute('aria-label',L.play+': '+a.textContent);
 v.style.backgroundImage='url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg)';
 v.addEventListener('click',function(){var w=document.createElement('div');w.className='yt';var f=document.createElement('iframe');
  f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&playsinline=1&rel=0';f.title=a.textContent;
  f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;w.appendChild(f);v.replaceWith(w);});
 p.after(v);});
})();
</script>'''


# Google Analytics 4: điền mã đo G-XXXX vào đây (để trống = không gắn).
GA_ID = 'G-WPN5VC1D7J'
GA = {
    'vi': 'Web dùng Google Analytics để đếm lượt xem và lượt bấm (không thu tên, số điện thoại của bạn).',
    'en': 'This site uses Google Analytics to count page views and clicks (no names or phone numbers collected).',
    'ko': '이 사이트는 Google Analytics로 조회수와 클릭 수를 집계합니다(이름·전화번호는 수집하지 않음).',
}


def ga_block(lg):
    if not GA_ID:
        return ''
    return ('<!-- ga --><script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
            '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());'
            'gtag("config","%s",{anonymize_ip:true});'
            'document.addEventListener("click",function(e){var a=e.target.closest("a,button");if(!a)return;var h=a.getAttribute("href")||"",ev=null,lab="";'
            'if(h.indexOf("tel:")===0){ev="goi_dien";lab=h.slice(4)}'
            'else if(h.indexOf("zalo.me")>-1){ev="mo_zalo";lab=h.split("/").pop()}'
            'else if(h.indexOf("google.com/maps")>-1){ev="chi_duong";lab=(a.closest("tr")||a).textContent.trim().slice(0,80)}'
            'else if(h.indexOf("m.me/")>-1){ev="nhan_messenger"}'
            'else if(/youtube|facebook|tiktok|pinterest|instagram/.test(h)){ev="mo_mang_xa_hoi";lab=h}'
            'else if(a.classList.contains("share")){ev=a.classList.contains("sv-on")||/L\u01b0u|Save|\uc800\uc7a5/.test(a.textContent)?"luu_bai":"chia_se"}'
            'else if(h.indexOf("http")===0&&h.indexOf(location.host)<0){ev="link_ngoai";lab=h}'
            'if(ev)gtag("event",ev,{nhan:lab,trang:location.pathname})},true);</script>'
            '<!-- /ga -->') % (GA_ID, GA_ID)


PRV = {
    'vi': ('<a href="/gioi-thieu/">Giới thiệu LaDo Travel</a>', '/quyen-rieng-tu/', 'Quyền riêng tư'),
    'en': ('<a href="/en/about/">About LaDo Travel</a>', '/en/privacy/', 'Privacy'),
    'ko': ('<a href="/en/about/">About LaDo Travel</a>', '/en/privacy/', '개인정보 보호'),
}


TRUST = {
    'vi': '<!-- trust --><p class="fixnote">Thấy thông tin sai hoặc đã thay đổi? <a href="https://m.me/ladotravel" rel="noopener" target="_blank">Nhắn LaDo</a> để sửa giúp người đi sau.</p><!-- /trust -->',
    'en': '<!-- trust --><p class="fixnote">Spotted something wrong or out of date? <a href="https://m.me/ladotravel" rel="noopener" target="_blank">Message LaDo</a> so we can fix it.</p><!-- /trust -->',
    'ko': '<!-- trust --><p class="fixnote">틀리거나 바뀐 정보가 있나요? <a href="https://m.me/ladotravel" rel="noopener" target="_blank">LaDo에 알려 주세요</a>.</p><!-- /trust -->',
}


def lang_of(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, '/')
    return 'en' if rel.startswith('en/') else 'ko' if rel.startswith('ko/') else 'vi'


def run():
    n = 0
    for dp, _, fs in os.walk(ROOT):
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding='utf-8').read()
            o = s
            lg = lang_of(p)
            if lg in FOOT:
                s = s.replace(*FOOT[lg])
            s = re.sub(r'<style>/\* ux-v1 \*/.*?</style>\n?', '', s, flags=re.S)
            s = re.sub(r'<!-- pwa -->.*?<!-- /pwa -->\n?', '', s, flags=re.S)
            s = re.sub(r'<!-- trust -->.*?<!-- /trust -->', '', s, flags=re.S)
            s = re.sub(r'<!-- ga -->.*?<!-- /ga -->', '', s, flags=re.S)
            s = re.sub(r'<!-- prv -->.*?<!-- /prv -->', '', s, flags=re.S)
            if GA_ID:
                s = s.replace('</footer>', ga_block(lg) + '</footer>', 1)
                about, purl, plab = PRV[lg]
                s = s.replace(about, about + '<!-- prv --><a href="%s">%s</a><!-- /prv -->' % (purl, plab), 1)
            if re.search(r'/blog/[a-z0-9-]+/index\.html$', p.replace(os.sep, '/')) and '<main class="prose"' in s and 'class="ahead' in s:
                s = s.replace('</main>', TRUST[lg] + '</main>', 1)
            s = s.replace('<link rel="apple-touch-icon" href="/logo.png">', '<link rel="apple-touch-icon" href="/apple-touch-icon.png">')
            if '</head>' in s and '<nav' in s and not p.endswith('offline.html'):
                mf = {'vi': '/manifest.webmanifest', 'en': '/en/manifest.webmanifest', 'ko': '/ko/manifest.webmanifest'}[lg]
                s = s.replace('</head>', '<!-- pwa --><link rel="manifest" href="%s"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="LaDo Travel"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><!-- /pwa -->\n</head>' % mf, 1)
            s = re.sub(r'<script>/\* ux-v1 \*/.*?</script>\n?', '', s, flags=re.S)
            if '</body>' in s and '<nav' in s:
                lab = LABEL[lg]
                js = JS.replace('__L__', json.dumps(lab, ensure_ascii=False))
                s = s.replace('</head>', CSS + '\n</head>', 1).replace('</body>', js + '\n</body>', 1)
            if s != o:
                tmp = p + '.tmp'
                with open(tmp, 'w', encoding='utf-8') as fh:
                    fh.write(s)
                os.replace(tmp, p)
                n += 1
    print('đã sửa', n, 'trang')
    try:
        import seo_tags
        seo_tags.run()
    except Exception as e:  # thiếu Pillow/phông thì bỏ qua, không chặn việc đăng bài
        print('seo_tags lỗi, bỏ qua:', e)


if __name__ == '__main__':
    run()
