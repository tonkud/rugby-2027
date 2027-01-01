// 1. Ouvre l'app sans réseau : la page, les polices, l'icône et les photos chiffrées sont gardées sur le téléphone.
//    Réseau d'abord, donc une nouvelle version arrive dès l'ouverture suivante. data.json est géré par la page.
const C = 'rugby-1', R = self.registration.scope, FIXES = ['hanken-grotesk-400.woff2', 'hanken-grotesk-600.woff2', 'hanken-grotesk-700.woff2', 'ballon-180.png', 'ballon-192.png', 'manifest.webmanifest', 'photos.enc'];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => Promise.allSettled(['', ...FIXES].map(u => c.add(new Request(R + u, { cache: 'no-cache' })))))) });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(l => Promise.all(l.filter(k => k !== C && k.startsWith('rugby-')).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url), n = u.href.split(/[?#]/)[0], page = q.mode === 'navigate' && (n === R || n === R + 'index.html');
  if (q.method !== 'GET' || !(page || n.startsWith(R) && FIXES.includes(n.slice(R.length)))) return;
  const cle = page ? R : n;
  const net = fetch(cle, { cache: 'no-cache' }).then(async r => { if (r.ok) await (await caches.open(C)).put(cle, r.clone()); return r });
  e.waitUntil(net.catch(() => {}));
  e.respondWith((async () => {
    const garde = await caches.match(cle, { cacheName: C }); if (!garde) return net;
    if (!page && !n.endsWith('.enc')) return garde;                                    // polices et icônes : tout de suite, actualisées en arrière-plan
    return Promise.race([net.then(r => r.ok ? r : garde, () => garde), new Promise(f => setTimeout(f, 4000, garde))]);
  })());
});
// 2. Reçoit les alertes « 1 h avant le match » envoyées par le service, même app fermée.
self.addEventListener('push', e => {
  let d = {}; try { d = e.data.json() } catch {}
  e.waitUntil(self.registration.showNotification(d.titre || 'Rugby 2027', { body: d.texte || 'Un match que vous suivez commence bientôt.', icon: 'ballon-192.png', badge: 'ballon-192.png', tag: d.tag || 'rugby', data: { onglet: /^[a-z]{2,10}$/.test(d.onglet) ? d.onglet : '' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const u = new URL('./' + (e.notification.data?.onglet ? '#' + e.notification.data.onglet : ''), self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(l => l[0] ? (l[0].postMessage({ onglet: e.notification.data?.onglet || '' }), l[0].focus()) : self.clients.openWindow(u)));
});
