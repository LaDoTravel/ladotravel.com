"""Link nội bộ sạch: trên web dùng "…/blog/abc/" thay vì "…/blog/abc/index.html".

Lý do (30/12/2026): Cloudflare chuyển hướng …/index.html về …/, nên Search Console báo 199 trang
"có lệnh chuyển hướng" và Google từng xếp hạng cả hai địa chỉ của cùng một bài.

Các công cụ cũ tìm/ghép chuỗi href="…/index.html". Để không phải sửa hết, mỗi công cụ `import links`:
  - lúc bắt đầu: expand() tạm trả link về dạng có index.html;
  - lúc thoát chương trình: clean() viết lại dạng sạch.
Chạy tay: python3 tools/links.py        (chỉ làm sạch)
Sửa HTML bằng tay: viết link dạng sạch href="../abc/" (hoặc dạng cũ rồi chạy lệnh trên).
"""
import atexit
import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
# chỉ link tương đối nội bộ: không có "http:", không bắt đầu bằng "/" hay "#"
_LONG = re.compile(r'href="((?:[^":/#?][^":#?]*/)?)index\.html([#?][^"]*)?"')
_SHORT = re.compile(r'href="([^":/#?][^":#?]*/)([#?][^"]*)?"')


def clean_text(s):
    return _LONG.sub(lambda m: 'href="%s%s"' % (m.group(1) or './', m.group(2) or ''), s)


def expand_text(s):
    return _SHORT.sub(lambda m: 'href="%sindex.html%s"' % ('' if m.group(1) == './' else m.group(1), m.group(2) or ''), s)


def _all(fn):
    n = 0
    for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
        with open(p, encoding='utf-8', newline='') as f:
            s = f.read()
        t = fn(s)
        if t != s:
            with open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
            n += 1
    return n


def clean():
    return _all(clean_text)


def expand():
    return _all(expand_text)


if __name__ == '__main__':
    print('links: làm sạch', clean(), 'trang')
else:
    expand()
    atexit.register(clean)
