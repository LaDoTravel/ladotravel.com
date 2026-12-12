"""Tối ưu trải nghiệm toàn trang (chạy lại được, có đánh dấu ux-v1):
1. Chân trang: bỏ cột "Sắp ra mắt" đã lỗi thời -> "Vùng khác" có link tới bài thật.
2. Trên điện thoại: thanh menu tự ẩn khi cuộn xuống, hiện lại khi cuộn lên (đỡ chiếm 1/7 màn hình).
3. Nút "lên đầu trang" sau khi cuộn quá 1,5 màn hình.
4. Video Shorts xem ngay trong bài: ảnh bìa + nút phát, bấm mới tải YouTube (không làm chậm trang).
"""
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
    'vi': dict(top='Lên đầu trang', play='Phát video'),
    'en': dict(top='Back to top', play='Play video'),
    'ko': dict(top='맨 위로', play='동영상 재생'),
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
@media (prefers-reduced-motion:reduce){nav,.to-top{transition:none}}
</style>'''

JS = '''<script>/* ux-v1 */
(function(){
var L=%s;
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
            s = re.sub(r'<script>/\* ux-v1 \*/.*?</script>\n?', '', s, flags=re.S)
            if '</body>' in s and '<nav' in s:
                lab = LABEL[lg]
                js = JS % ('{top:"%s",play:"%s"}' % (lab['top'], lab['play']))
                s = s.replace('</head>', CSS + '\n</head>', 1).replace('</body>', js + '\n</body>', 1)
            if s != o:
                open(p, 'w', encoding='utf-8').write(s)
                n += 1
    print('đã sửa', n, 'trang')


if __name__ == '__main__':
    run()
