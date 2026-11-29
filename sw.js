// Offline-Fähigkeit: App-Hülle aus dem Cache, Daten immer zuerst frisch aus dem Netz.
const CACHE = "cockpit-v3";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icons/fox.svg", "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return; // Kurs-API und Schriften nicht abfangen
  // Netz zuerst, bei Ausfall die letzte Version aus dem Cache
  e.respondWith(
    fetch(e.request).then(res => {
      const copy = res.clone();
      caches.open(CACHE).then(c => c.put(url.pathname.endsWith("data.json") ? new Request("data.json") : e.request, copy));
      return res;
    }).catch(() => caches.match(url.pathname.endsWith("data.json") ? "data.json" : e.request).then(r => r || caches.match("index.html")))
  );
});
