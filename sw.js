// Reçoit les alertes « 1 h avant le match » envoyées par le service, même app fermée.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {}; try { d = e.data.json() } catch {}
  e.waitUntil(self.registration.showNotification(d.titre || 'Rugby 2027', { body: d.texte || 'Un match que vous suivez commence bientôt.', icon: 'ballon-192.png', badge: 'ballon-192.png', tag: d.tag || 'rugby', data: { onglet: /^[a-z]{2,10}$/.test(d.onglet) ? d.onglet : '' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const u = new URL('./' + (e.notification.data?.onglet ? '#' + e.notification.data.onglet : ''), self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(l => l[0] ? (l[0].postMessage({ onglet: e.notification.data?.onglet || '' }), l[0].focus()) : self.clients.openWindow(u)));
});
