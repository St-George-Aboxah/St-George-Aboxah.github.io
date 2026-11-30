/* التاريخ القبطي (تقويم الشهداء) محسوب من التاريخ الميلادي */
(function () {
  var MONTHS = ["توت","بابه","هاتور","كيهك","طوبه","أمشير","برمهات","برمودة","بشنس","بئونه","أبيب","مسرى","النسيء"];
  function isLeap(y) { return y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0); }
  function nayrouz(y) { return Date.UTC(y, 8, isLeap(y + 1) ? 12 : 11); }
  function ar(n) { return String(n).replace(/[0-9]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩"[+d]; }); }
  function coptic(date) {
    var y = date.getFullYear();
    var today = Date.UTC(y, date.getMonth(), date.getDate());
    var start = nayrouz(y), cy = y - 283;
    if (today < start) { start = nayrouz(y - 1); cy = y - 284; }
    var doy = Math.round((today - start) / 86400000) + 1, m, d;
    if (doy <= 360) { m = Math.floor((doy - 1) / 30); d = ((doy - 1) % 30) + 1; }
    else { m = 12; d = doy - 360; }
    return ar(d) + " " + MONTHS[m] + " " + ar(cy) + " ش";
  }
  function fill() {
    var el = document.getElementById("coptic-date");
    if (el) el.textContent = coptic(new Date());
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fill);
  else fill();
  window.copticDate = coptic;
})();

/* يعرض التاريخ القبطي والميلادي في صفحة القراءات إن وجدت */
(function () {
  function fillReadings() {
    var c = document.getElementById("rd-coptic");
    if (!c || !window.copticDate) return;
    var d = new Date();
    c.textContent = window.copticDate(d);
    var g = document.getElementById("rd-greg");
    if (g) {
      var days = ["الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"];
      var months = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
      g.textContent = days[d.getDay()] + " " + d.getDate() + " " + months[d.getMonth()] + " " + d.getFullYear();
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fillReadings);
  else fillReadings();
})();
