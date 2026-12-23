/* Always tries the network first, so an update is never hidden. The saved copy is used only when the network fails.
   Saves the hub itself as it is used, plus any week a teacher saves from the Today page (cache "mm-week"). */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || r.headers.has('range') || /\.(mp4|zip|pdf|docx)$/.test(u.pathname)) return;
  const base = new URL('./', location).pathname, hub = u.pathname === base || u.pathname === base + 'index.html' || u.pathname.startsWith(base + 'assets/hub/') || u.pathname === base + 'assets/matchbook-flame.png';
  e.respondWith((async () => {
    try {
      const res = await fetch(r);
      if (res.ok && hub) { const copy = res.clone(); e.waitUntil(caches.open('mm-hub').then(c => c.put(u.origin + u.pathname, copy))); }
      return res;
    } catch (err) {
      const hit = await caches.match(r, { ignoreSearch: true });
      if (hit) return hit;
      throw err;
    }
  })());
});
