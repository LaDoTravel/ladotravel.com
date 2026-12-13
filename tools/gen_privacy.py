"""Trang Quyền riêng tư (vi / en / ko) – công bố dùng Google Analytics + Cloudflare Web Analytics theo điều khoản GA.
Nhân bản từ trang Giới thiệu, thay tiêu đề, mô tả, đường dẫn và nội dung chính."""
import os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
D = '2026-12-13'
PAGES = {
 'vi': dict(src='gioi-thieu/index.html', out='quyen-rieng-tu/index.html', old='/gioi-thieu/', lang='vi',
  title='Quyền riêng tư – LaDo Travel', h1='Quyền riêng tư',
  desc='LaDo Travel dùng Google Analytics và Cloudflare Web Analytics để đếm lượt xem, lượt bấm; không thu tên, số điện thoại hay email của bạn. Cách tắt theo dõi.',
  body='''<p class="lede">LaDo Travel (ladotravel.com) không yêu cầu đăng ký, không có biểu mẫu thu thông tin cá nhân. Trang này cho biết web đo lượt truy cập thế nào và bạn có thể từ chối ra sao.</p>
<h2 id="do-luot">Web đo lượt truy cập bằng gì?</h2>
<ul><li><strong>Google Analytics 4</strong> (Google): đếm lượt xem từng trang, khách đến từ đâu (Google, Facebook…), dùng điện thoại hay máy tính, quốc gia/tỉnh thành ước lượng, và các lượt bấm như gọi điện, mở Zalo, chỉ đường Google Maps, lưu hay chia sẻ bài. Google Analytics dùng cookie trên trình duyệt của bạn.</li>
<li><strong>Cloudflare Web Analytics</strong> (Cloudflare): đếm lượt xem và tốc độ tải trang, không dùng cookie.</li></ul>
<h2 id="khong-thu">LaDo không thu gì?</h2>
<p>LaDo không thu tên, email, số điện thoại hay nội dung bạn nhập. Khi bạn bấm gọi một cửa hàng trong danh bạ, web chỉ ghi nhận "có một lượt bấm gọi số của cửa hàng X" – không biết bạn là ai. Số liệu chỉ dùng để biết bài nào hữu ích, sửa bài và cải thiện web; LaDo không bán dữ liệu.</p>
<h2 id="tren-may">Dữ liệu lưu trên máy bạn</h2>
<p>Nút "🔖 Lưu bài" lưu danh sách bài ngay trên trình duyệt của bạn (localStorage), không gửi về LaDo. Xóa dữ liệu trang web trong trình duyệt là danh sách mất.</p>
<h2 id="tu-choi">Cách từ chối theo dõi</h2>
<ul><li>Cài tiện ích chính thức của Google để tắt Google Analytics: <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Google Analytics Opt-out</a>.</li>
<li>Chặn hoặc xóa cookie trong cài đặt trình duyệt, hoặc dùng chế độ ẩn danh.</li>
<li>Tìm hiểu cách Google dùng dữ liệu: <a href="https://policies.google.com/technologies/partner-sites?hl=vi" rel="noopener" target="_blank">Cách Google sử dụng dữ liệu khi bạn dùng trang web của đối tác</a>.</li></ul>
<h2 id="lien-he">Liên hệ</h2>
<p>Có câu hỏi về quyền riêng tư? Nhắn LaDo qua <a href="https://m.me/ladotravel" rel="noopener" target="_blank">Messenger</a>. Cập nhật: ''' + D + '''.</p>'''),
 'en': dict(src='en/about/index.html', out='en/privacy/index.html', old='/en/about/', lang='en',
  title='Privacy – LaDo Travel', h1='Privacy',
  desc='LaDo Travel uses Google Analytics and Cloudflare Web Analytics to count page views and clicks; we do not collect your name, phone number or email. How to opt out.',
  body='''<p class="lede">LaDo Travel (ladotravel.com) has no sign-up and no forms that collect personal details. This page explains how we measure visits and how you can opt out.</p>
<h2 id="measure">What we use to measure visits</h2>
<ul><li><strong>Google Analytics 4</strong> (Google): page views, where visitors come from, device type, approximate country/region, and clicks such as calling a business, opening Zalo, Google Maps directions, saving or sharing an article. Google Analytics uses cookies in your browser.</li>
<li><strong>Cloudflare Web Analytics</strong> (Cloudflare): page views and page speed, without cookies.</li></ul>
<h2 id="not">What we do not collect</h2>
<p>We do not collect your name, email, phone number or anything you type. When you tap to call a business in our listings, we only record that "the number of business X was tapped" – not who you are. The data is used to see which guides help and to improve the site; we do not sell it.</p>
<h2 id="device">Stored on your device</h2>
<p>The "🔖 Save" button keeps your list in your own browser (localStorage); it is never sent to us.</p>
<h2 id="optout">How to opt out</h2>
<ul><li>Install Google's official <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Google Analytics Opt-out add-on</a>.</li>
<li>Block or clear cookies in your browser, or browse in private mode.</li>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">How Google uses information from sites that use its services</a>.</li></ul>
<h2 id="contact">Contact</h2>
<p>Questions? Message LaDo on <a href="https://m.me/ladotravel" rel="noopener" target="_blank">Messenger</a>. Updated: ''' + D + '''.</p>'''),
}
URL = {'vi': 'https://ladotravel.com/quyen-rieng-tu/', 'en': 'https://ladotravel.com/en/privacy/'}

for lg, c in PAGES.items():
    s = open(os.path.join(ROOT, c['src']), encoding='utf-8').read()
    he = s.find('</head>')
    head, rest = s[:he], s[he:]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % html.escape(c['title']), head, flags=re.S)
    for k in ('name="description"', 'property="og:description"'):
        head = re.sub(r'(<meta %s content=")[^"]*"' % re.escape(k), lambda m: m.group(1) + html.escape(c['desc']) + '"', head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + html.escape(c['title']) + '"', head)
    head = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', head)
    alts = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (k, v) for k, v in URL.items()) + '<link rel="alternate" hreflang="x-default" href="%s">\n' % URL['en']
    head = re.sub(r'<link rel="canonical" href="[^"]*">', alts + '<link rel="canonical" href="%s">' % URL[lg], head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*"', r'\g<1>%s"' % URL[lg], head)
    head = head.replace('"https://ladotravel.com' + c['old'] + '"', '"%s"' % URL[lg])
    head = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % c['lang'], head)
    if lg == 'ko':
        head = head.replace('content="en_US"', 'content="ko_KR"')
    rest = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + html.escape(c['h1']) + m.group(2), rest, count=1, flags=re.S)
    rest = re.sub(r'(<div class="crumb">.*?<span>›</span><span>)[^<]*(</span>)', lambda m: m.group(1) + html.escape(c['h1']) + m.group(2), rest, count=1, flags=re.S)
    rest = re.sub(r'<time datetime="[^"]*">[^<]*</time>', '<time datetime="%s">%s</time>' % (D, D), rest, count=1)
    rest = re.sub(r'(<main class="prose" id="noidung">).*?(</main>)', lambda m: m.group(1) + c['body'] + m.group(2), rest, count=1, flags=re.S)
    if lg == 'ko':
        rest = rest.replace('href="/en/', 'href="/ko/').replace('href="../index.html"', 'href="../index.html"')
    out = os.path.join(ROOT, c['out'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(head + rest)
    print('wrote', c['out'])
# sitemap
sm = os.path.join(ROOT, 'sitemap.xml'); t = open(sm, encoding='utf-8').read()
for v in URL.values():
    if v not in t:
        t = t.replace('</urlset>', '<url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>' % (v, D))
open(sm, 'w', encoding='utf-8').write(t)
