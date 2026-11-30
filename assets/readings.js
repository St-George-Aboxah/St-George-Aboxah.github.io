/* يعرض قراءات اليوم من ملف assets/readings.json */
(function () {
  function esc(s) { return (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function arNum(s) { return (s || "").replace(/[0-9]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩"[+d]; }); }
  function el(id) { return document.getElementById(id); }
  function render(data) {
    if (data.coptic && el("rd-coptic")) el("rd-coptic").textContent = data.coptic.label;
    if (el("rd-greg")) el("rd-greg").textContent = data.gregorian_label || "";
    var upd = el("rd-updated");
    if (upd) upd.textContent = data.gregorian_label ? "محدّثة · " + data.gregorian_label : "";
    var list = el("rd-list");
    if (list && data.readings && data.readings.length) {
      list.innerHTML = data.readings.map(function (r, i) {
        var refs = arNum((r.refs || []).join(" · "));
        var body = '<div class="rd-body"><div class="rd-ref">' + esc(refs) + "</div>";
        if (r.intro) body += '<p class="rd-intro">' + arNum(esc(r.intro)) + "</p>";
        body += '<details class="rd-det"' + (i === 0 ? " open" : "") + "><summary>اقرأ النص</summary>";
        body += '<p class="rd-text">' + esc(r.text) + "</p>";
        if (r.conclusion) body += '<p class="rd-concl">' + esc(r.conclusion) + "</p>";
        body += "</details></div>";
        return '<article class="rd-item"><div class="rd-k">' + esc(r.label) + "</div>" + body + "</article>";
      }).join("");
    }
    var syn = el("rd-syn"), synList = el("rd-syn-list");
    if (syn && synList && data.synaxarium && data.synaxarium.length) {
      synList.innerHTML = data.synaxarium.map(function (x, i) {
        return '<article class="rd-syn-item"><h4>' + esc(x.title) + "</h4>" +
          '<details class="rd-det"' + (i === 0 ? " open" : "") + "><summary>اقرأ التذكار</summary><p class=\"rd-text\">" + esc(x.text) + "</p></details></article>";
      }).join("");
      syn.hidden = false;
    }
  }
  function fromPage() {
    var node = document.getElementById("readings-data");
    if (!node) return false;
    try { render(JSON.parse(node.textContent)); return true; } catch (e) { return false; }
  }
  function load() {
    if (fromPage()) return;
    fetch("assets/readings.json", { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error("no data");
      return r.json();
    }).then(render).catch(function () {
      var upd = el("rd-updated");
      if (upd) upd.textContent = "تعذّر تحميل قراءات اليوم — حاول تحديث الصفحة";
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", load);
  else load();
})();
