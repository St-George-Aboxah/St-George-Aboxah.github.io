/* صفحات الموقع من الشبكة دائمًا، والصوت والصور والكتب من الكاش */
const VERSION = "church-v2";
const CACHE = VERSION;
const SHELL = ["./", "./index.html", "./mass.html", "./meetings.html", "./readings.html", "./church.html", "./library.html", "./activities.html", "./gallery.html", "./news.html", "./contact.html", "./assets/style.css", "./assets/fonts.css", "./assets/daily.js", "./assets/coptic.js", "./assets/readings.js", "./assets/readings.json", "./manifest.webmanifest"];

self.addEventListener("install", (e) => {
  e.waitUntil(
    caches.open(CACHE)
      .then((c) => c.addAll(SHELL))
      .catch(() => {})
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

function isPage(request, url) {
  return request.mode === "navigate" || request.destination === "document" ||
         url.pathname.endsWith(".html") || url.pathname.endsWith("/");
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  if (isPage(req, url)) {
    /* الشبكة أولًا — الكاش للطوارئ فقط لو النت قطع */
    e.respondWith(
      fetch(req, { cache: "no-store" })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match(req).then((hit) => hit || caches.match("./index.html")))
    );
    return;
  }

  /* الصور والصوت والكتب والملفات الثابتة: الكاش أولًا */
  e.respondWith(
    caches.match(req).then((hit) => hit || fetch(req).then((res) => {
      const copy = res.clone();
      caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
      return res;
    }).catch(() => Response.error()))
  );
});
