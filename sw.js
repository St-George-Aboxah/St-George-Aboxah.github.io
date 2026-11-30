/* تخزين مؤقت بسيط لصفحات الموقع عشان يفتح بسرعة ولو النت ضعيف */
const CACHE = "church-v1";
const SHELL = ["./", "./index.html", "./mass.html", "./meetings.html", "./readings.html", "./church.html", "./library.html", "./activities.html", "./gallery.html", "./news.html", "./contact.html", "./assets/style.css", "./assets/fonts.css", "./assets/daily.js", "./assets/coptic.js", "./assets/readings.js", "./assets/readings.json", "./manifest.webmanifest"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()).catch(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then((hit) => hit || fetch(e.request).then((res) => {
      const copy = res.clone();
      caches.open(CACHE).then((c) => c.put(e.request, copy)).catch(() => {});
      return res;
    }).catch(() => caches.match("./index.html")))
  );
});
