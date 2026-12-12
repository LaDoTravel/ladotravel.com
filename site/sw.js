/* LaDo Travel – service worker: đọc lại bài đã xem khi mất sóng */
const V = 'lado-v1';
const PAGES = 'lado-pages-v1';
const PRE = ['/', '/offline.html', '/icon-192.png', '/logo.png'];
const MAX_PAGES = 80;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(PRE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V && k !== PAGES).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

async function trim() {
  const c = await caches.open(PAGES), ks = await c.keys();
  for (let i = 0; i < ks.length - MAX_PAGES; i++) await c.delete(ks[i]);
}
function key(req) { const u = new URL(req.url); u.search = ''; u.hash = ''; return u.href; }

self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.startsWith('/media/') || u.pathname === '/sw.js') return;
  if (r.mode === 'navigate') {
    // trang: lấy mới từ mạng trước, mất sóng thì dùng bản đã lưu
    e.respondWith((async () => {
      try {
        const res = await fetch(r);
        if (res.ok) { const c = await caches.open(PAGES); c.put(key(r), res.clone()); trim(); }
        return res;
      } catch (err) {
        return (await caches.match(key(r))) || (await caches.match(r.url)) || caches.match('/offline.html');
      }
    })());
    return;
  }
  // tệp khác (ảnh, search.json…): dùng bản lưu ngay, cập nhật ngầm
  e.respondWith((async () => {
    const c = await caches.open(V), hit = await c.match(r);
    const net = fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; }).catch(() => hit);
    return hit || net;
  })());
});
