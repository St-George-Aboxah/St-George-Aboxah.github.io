/* تسجيل الـ service worker — بيشتغل بس لما الموقع يبقى على سيرفر (http/https) */
if ("serviceWorker" in navigator && location.protocol.indexOf("http") === 0) {
  window.addEventListener("load", function () {
    navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(function (reg) {
      reg.update().catch(function () {});
    }).catch(function () {});
  });
}
