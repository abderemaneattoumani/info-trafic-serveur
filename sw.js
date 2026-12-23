/* Fonctionne sans connexion. Le réseau d'abord, pour toujours servir la dernière version. */
const CACHE = 'info-trafic-1', PAGES = ['./', 'style.css', 'tuile.svg', 'js/page.js', 'js/analyse.js', 'js/savoir.js', 'js/textes.js', 'donnees/modele.json', 'donnees/exemples/disque.log', 'donnees/exemples/attaque.log', 'donnees/exemples/reseau.log', 'donnees/exemples/calme.log', 'polices/overpass.woff2', 'manifest.webmanifest', 'icones/icone.svg', 'icones/icone-180.png'];
self.addEventListener('install', (e) => e.waitUntil(caches.open(CACHE).then((c) => c.addAll(PAGES)).then(() => self.skipWaiting())));
self.addEventListener('activate', (e) => e.waitUntil(caches.keys().then((l) => Promise.all(l.filter((c) => c.startsWith('info-trafic-') && c !== CACHE).map((c) => caches.delete(c)))).then(() => self.clients.claim())));
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope)) return;
  e.respondWith(fetch(e.request).then((r) => { if (r.ok) { const c = r.clone(); e.waitUntil(caches.open(CACHE).then((k) => k.put(e.request, c))); } return r; }).catch(async () => (await caches.match(e.request, { ignoreSearch: true })) ?? Response.error()));
});
