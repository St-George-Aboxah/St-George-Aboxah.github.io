# -*- coding: utf-8 -*-
import os
import json
import html as _html
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or SRC
CHURCH = "كنيسة مارجرجس والأنبا رويس"
CHURCH_FULL = "كنيسة الشهيد العظيم مارجرجس والقديس الأنبا رويس"
PLACE = "أبوكساه · الفيوم"

CROSS_MARK = """<svg class="mark" viewBox="0 0 64 64" fill="none" aria-hidden="true">
<circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.4" opacity=".45"/>
<path d="M29.4 12h5.2v14.4H49v5.2H34.6V52h-5.2V31.6H15v-5.2h14.4z" fill="currentColor"/>
<circle cx="32" cy="9" r="2.2" fill="currentColor"/><circle cx="32" cy="55" r="2.2" fill="currentColor"/>
<circle cx="9" cy="32" r="2.2" fill="currentColor"/><circle cx="55" cy="32" r="2.2" fill="currentColor"/>
</svg>"""

CROSS_BIG = """<svg class="cross" viewBox="0 0 120 160" fill="none" aria-hidden="true">
<path d="M54 10h12v44h40v12H66v84H54V66H14V54h40z" stroke="currentColor" stroke-width="2.2"/>
<circle cx="60" cy="6" r="4" stroke="currentColor" stroke-width="1.8"/>
<circle cx="60" cy="154" r="4" stroke="currentColor" stroke-width="1.8"/>
<circle cx="10" cy="60" r="4" stroke="currentColor" stroke-width="1.8"/>
<circle cx="110" cy="60" r="4" stroke="currentColor" stroke-width="1.8"/>
<circle cx="60" cy="60" r="7" stroke="currentColor" stroke-width="1.4" opacity=".7"/>
</svg>"""

IC_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
IC_USERS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="8" r="3.2"/><path d="M3 19c0-3.3 2.7-5.4 6-5.4s6 2.1 6 5.4"/><path d="M16 11a3 3 0 100-6"/><path d="M17.5 19c0-2.4-.9-4.2-2.3-5.2 3 .2 5.3 2.2 5.3 5.2"/></svg>'
IC_PRAY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v18M5 8h14"/><circle cx="12" cy="12" r="2.2"/></svg>'
IC_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s7-6.1 7-11a7 7 0 10-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>'
IC_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 3h3l2 5-2.2 1.4a12 12 0 005.8 5.8L16 13l5 2v3a2 2 0 01-2.2 2A16 16 0 014 5.2 2 2 0 016 3z"/></svg>'
IC_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'
IC_CAM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.4"/></svg>'
IC_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>'
IC_BOOK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5z"/><path d="M8 7h8M8 11h8"/></svg>'
IC_ROUTE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M4 20c0-6 4-8 8-8s8-2 8-8"/><circle cx="4" cy="20" r="2"/><circle cx="20" cy="4" r="2"/></svg>'
IC_NEWS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/></svg>'

def head(title, desc=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc or CHURCH_FULL + ' · ' + PLACE}">
<link rel="stylesheet" href="assets/style.css">
<meta name="theme-color" content="#0b1d2a">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="assets/icons/icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="كنيسة مارجرجس">
<script src="assets/coptic.js" defer></script>
<script src="assets/pwa.js?v=2" defer></script>
</head>
<body>
<div class="review-bar">نسخة مبدئية قيد المراجعة · بعض المحتوى والمواعيد <b>تجريبية</b> وقابلة للتحديث</div>
"""

# ---------- Coptic date (Anno Martyrum) ----------
import datetime as _dt
AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
COP_MONTHS = ["توت","بابه","هاتور","كيهك","طوبه","أمشير","برمهات","برمودة","بشنس","بئونه","أبيب","مسرى","النسيء"]

def _leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

def _nayrouz(y):
    return _dt.date(y, 9, 12 if _leap(y + 1) else 11)

def coptic_date(d=None):
    d = d or _dt.date.today()
    start = _nayrouz(d.year); cy = d.year - 283
    if d < start:
        start = _nayrouz(d.year - 1); cy = d.year - 284
    doy = (d - start).days + 1
    if doy <= 360:
        m = (doy - 1) // 30; day = (doy - 1) % 30 + 1
    else:
        m = 12; day = doy - 360
    return f"{str(day).translate(AR_DIGITS)} {COP_MONTHS[m]} {str(cy).translate(AR_DIGITS)} ش"

def header(active=""):
    def a(href, label, key):
        cls = ' class="active"' if key == active else ''
        return f'<a href="{href}"{cls}>{label}</a>'
    return f"""<div class="coptic-bar"><div class="wrap coptic-in"><span class="cop-label">التاريخ القبطي · تقويم الشهداء</span><span id="coptic-date">{coptic_date()}</span></div></div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html">
      {CROSS_MARK}
      <span class="brand-txt"><strong>{CHURCH}</strong><span>{PLACE}</span></span>
    </a>
    <nav class="main">
      {a("index.html","الرئيسية","home")}
      {a("mass.html","القداسات","mass")}
      {a("readings.html","القراءات","readings")}
      {a("meetings.html","الاجتماعات","meetings")}
      {a("church.html","الكنيسة","church")}
      {a("library.html","المكتبة","library")}
      {a("sermons.html","العظات والتأملات","sermons")}
      {a("hymns.html","الترانيم","hymns")}
      {a("activities.html","الأنشطة","activities")}
      {a("gallery.html","الصور","gallery")}
      {a("news.html","الأخبار","news")}
      {a("contact.html","تواصل","contact")}
    </nav>
    <details class="mnav">
      <summary aria-label="القائمة"><i></i><i></i><i></i></summary>
      <div class="mnav-panel">
        {a("index.html","الرئيسية","home")}
        {a("mass.html","القداسات","mass")}
        {a("readings.html","القراءات","readings")}
        {a("meetings.html","الاجتماعات","meetings")}
        {a("church.html","الكنيسة","church")}
        {a("library.html","المكتبة","library")}
        {a("sermons.html","العظات والتأملات","sermons")}
        {a("hymns.html","الترانيم","hymns")}
        {a("activities.html","الأنشطة","activities")}
        {a("gallery.html","الصور","gallery")}
        {a("news.html","الأخبار","news")}
        {a("contact.html","تواصل","contact")}
      </div>
    </details>
  </div>
</header>
"""

def footer():
    return f"""<footer>
  <div class="wrap f-grid">
    <div>
      <div class="brand" style="margin-bottom:14px">
        {CROSS_MARK.replace('class="mark"','class="mark" style="width:38px;height:45px;color:#e2c688"')}
        <span class="brand-txt"><strong>{CHURCH}</strong><span>{PLACE}</span></span>
      </div>
      <p>{CHURCH_FULL} · {PLACE}. بيت لكل أبناء الكنيسة، للصلاة والتعليم والخدمة.</p>
    </div>
    <div>
      <h5>الموقع</h5>
      <ul>
        <li><a href="index.html">الرئيسية</a></li>
        <li><a href="mass.html">القداسات</a></li>
        <li><a href="readings.html">القراءات اليومية</a></li>
        <li><a href="meetings.html">الاجتماعات</a></li>
        <li><a href="church.html">الكنيسة</a></li>
        <li><a href="library.html">المكتبة</a></li>
        <li><a href="sermons.html">العظات والتأملات</a></li>
        <li><a href="hymns.html">الترانيم والألحان</a></li>
        <li><a href="activities.html">الأنشطة والرحلات</a></li>
        <li><a href="news.html">الأخبار</a></li>
        <li><a href="gallery.html">الصور</a></li>
        <li><a href="contact.html">تواصل معنا</a></li>
      </ul>
    </div>
    <div>
      <h5>قداسات ثابتة</h5>
      <ul>
        <li>قداس الأحد · ٥:٠٠ ص و ٧:٣٠ ص</li>
        <li>قداس الأربعاء · ٧:٣٠ ص</li>
        <li>قداس الجمعة · ٧:٣٠ ص</li>
        <li>العشية · السبت ٦:٣٠ م</li>
      </ul>
    </div>
    <div>
      <h5>للتواصل</h5>
      <ul>
        <li>أبوكساه، الفيوم</li>
        <li>تليفون: يُضاف لاحقًا</li>
        <li>البريد: يُضاف لاحقًا</li>
      </ul>
    </div>
  </div>
  <div class="wrap f-bottom">
    <span>© ٢٠٢٦ {CHURCH_FULL}. جميع الحقوق محفوظة.</span>
    <span>تصميم مبدئي · غير منشور</span>
  </div>
</footer>
</body>
</html>
"""

CONTENT = os.path.join(SRC, "content")

def _load(name, default):
    """يقرأ ملف المحتوى من content/ — لو الملف ناقص أو فيه خطأ، يرجع للقيمة الافتراضية."""
    path = os.path.join(CONTENT, name)
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            data = data.get("items", [])
        return data if data else default
    except Exception as e:
        print("تحذير: تعذّر قراءة", name, "-", e)
        return default

def _rows(items, default_short):
    rows = []
    for it in items:
        rows.append((it.get("day", ""), it.get("name", ""), it.get("time", ""),
                     bool(it.get("confirmed", False)), it.get("short") or default_short(it)))
    return rows

MASS_ROWS = _rows(_load("masses.json", []), lambda it: f'{it.get("day","")} ({it.get("name","")})')
MEET_ROWS = _rows(_load("meetings.json", []), lambda it: f'{it.get("day","")} · {it.get("name","")}')

BOOKS = _load("books.json", [])
SERMONS = _load("sermons.json", [])

def _fmt_size(path):
    try:
        n = os.path.getsize(os.path.join(SRC, path))
    except Exception:
        return ""
    if n >= 1048576:
        return (f"{n/1048576:.1f}".rstrip("0").rstrip(".")) + " م.ب"
    return str(max(1, round(n/1024))) + " ك.ب"

def books_section():
    if not BOOKS:
        cards = '<div class="card"><div class="body"><h3>لسه مفيش كتب مضافة</h3><p>كتب وملفات الخدمة هتتعرض هنا للقراءة والتحميل.</p><span class="pill-note">يُضاف لاحقًا</span></div></div>'
    else:
        cards = ""
        for b in BOOKS:
            meta = " · ".join(x for x in [b.get("author", ""), (str(b.get("pages", "")) + " صفحة" if b.get("pages") else ""), _fmt_size(b.get("file", ""))] if x)
            cards += f'''<a class="card link" href="{b.get("file","")}" target="_blank" rel="noopener"><div class="thumb">{IC_BOOK}</div><div class="body">
        <span class="date">{b.get("cat","")}</span><h4>{_html.escape(b.get("title",""))}</h4>
        <p>{_html.escape(meta)}</p>
        <span class="more">افتح الكتاب (PDF) ←</span></div></a>
      '''
    return f'''<section class="lib">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">كتب وملفات</div>
      <h2>كتب المكتبة للتحميل</h2>
      <p>كتب وملفات الخدمة بصيغة PDF، اضغط على أي كتاب للقراءة أو التحميل.</p>
    </div>
    <div class="cards">
      {cards}</div>
  </div>
</section>

'''

HYMNS = _load("hymns.json", [])

def hymn_row(h):
    title = _html.escape(h.get("title", ""))
    cantor = _html.escape(h.get("cantor", ""))
    dur = _html.escape(h.get("dur", ""))
    t = h.get("type", "audio")
    src_f = _html.escape(h.get("file", "") or h.get("link", ""))
    ext = ' target="_blank" rel="noopener"' if h.get("link") else ""
    meta = " · ".join(x for x in [cantor, dur] if x)
    if t == "pdf":
        return f'''<a class="audio" href="{src_f}" target="_blank" rel="noopener"><div class="play">{IC_BOOK}</div><div class="audio-txt"><b>{title}</b><span>{meta}</span></div><span class="dur">PDF</span></a>
      '''
    if h.get("link"):
        return f'''<a class="audio" href="{src_f}"{ext}><div class="play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg></div><div class="audio-txt"><b>{title}</b><span>{meta}</span></div><span class="dur">استمع ←</span></a>
      '''
    return f'''<div class="audio hymn-audio"><div class="play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg></div><div class="audio-txt"><b>{title}</b><span>{meta}</span><audio controls preload="none" src="{src_f}" style="width:100%;margin-top:6px;height:36px"></audio></div><a class="dur" href="{src_f}" download>حمّل ←</a></div>
      '''

def hymns_page_body():
    if not HYMNS:
        inner = '<div class="card"><div class="body"><h3>لسه مفيش ترانيم مضافة</h3><p>ترانيم وألحان الكنيسة هتتعرض هنا للاستماع والتحميل.</p><span class="pill-note">يُضاف لاحقًا</span></div></div>'
        wrap = f'<div class="cards">{inner}</div>'
    else:
        wrap = '<div class="audio-list">' + "".join(hymn_row(h) for h in HYMNS) + '</div>'
    return f'''<section class="lib">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">الترانيم والألحان</div>
      <h2>الترانيم والألحان</h2>
      <p>ترانيم وألحان الكنيسة للاستماع المباشر أو التحميل.</p>
    </div>
    {wrap}
  </div>
</section>'''

SERMON_TYPES = {"text": "تأمل مكتوب", "audio": "عظة صوتية", "video": "عظة فيديو"}

def sermon_card(s):
    t = s.get("type", "text")
    label = SERMON_TYPES.get(t, t)
    meta = " · ".join(x for x in [s.get("speaker", ""), s.get("date", "")] if x)
    title = _html.escape(s.get("title", ""))
    if t == "text":
        body = _html.escape(s.get("text", "")).replace("\n", "<br>\n")
        return f'''<figure class="quote-card sermon-card"><span class="date">{label}</span><blockquote>{body}</blockquote><cite>{_html.escape(meta)}</cite></figure>
      '''
    link = _html.escape(s.get("link", ""))
    return f'''<a class="audio" href="{link}" target="_blank" rel="noopener"><div class="play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg></div><div class="audio-txt"><b>{title or label}</b><span>{_html.escape(meta)}</span></div><span class="dur">{label}</span></a>
      '''

def sermons_page_body():
    if not SERMONS:
        inner = '<div class="card"><div class="body"><h3>لسه مفيش عظات مضافة</h3><p>العظات والتأملات هتتعرض هنا نصًا وصوتًا وفيديو.</p><span class="pill-note">يُضاف لاحقًا</span></div></div>'
        wrap = f'<div class="cards">{inner}</div>'
    else:
        wrap = '<div class="quotes sermons-list">' + "".join(sermon_card(s) for s in SERMONS) + '</div>'
    return f'''<section class="lib">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">العظات والتأملات</div>
      <h2>العظات والتأملات</h2>
      <p>كلمة روحية من آباء الكنيسة — تأملات مكتوبة وعظات صوتية ومرئية، وتتجدد باستمرار.</p>
    </div>
    {wrap}
  </div>
</section>'''

def mini_list(rows):
    lis = "\n".join(f'        <li><span>{r[4]}</span><b>{r[2]}</b></li>' for r in rows)
    return '<ul class="mini">\n' + lis + '\n      </ul>'


# ---------- daily.js (آية اليوم وقول آبائي) من content/ ----------
DAILY_TAIL = """/* يختار آية اليوم وقول اليوم حسب تاريخ اليوم */
(function () {
  var verses = window.DAILY_VERSES || [];
  var sayings = window.DAILY_SAYINGS || [];
  if (!verses.length) return;
  var now = new Date();
  var day = Math.floor((Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) - Date.UTC(now.getFullYear(), 0, 0)) / 86400000);
  var v = verses[day % verses.length];
  function put(id, text) { var el = document.getElementById(id); if (el && text) el.textContent = text; }
  put('dv-text', '«' + v.t + '»');
  put('dv-ref', v.r);
  if (sayings.length) {
    var s = sayings[day % sayings.length];
    put('ds-text', '«' + s.t + '»');
    put('ds-who', s.w);
    put('ds-src', s.s);
  }
})();
"""

def write_daily_js():
    verses = _load("verses.json", [])
    sayings = _load("sayings.json", [])
    out = ("// آية اليوم وقول آبائي — يُولَّد من content/verses.json و content/sayings.json\n"
           "// عدّل الملفات دي (أو من لوحة Pages CMS) وبعدين شغّل build.py\n"
           "window.DAILY_VERSES = " + json.dumps(verses, ensure_ascii=False, indent=1) + ";\n\n"
           "window.DAILY_SAYINGS = " + json.dumps(sayings, ensure_ascii=False, indent=1) + ";\n\n"
           + DAILY_TAIL)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    with open(os.path.join(OUT, "assets", "daily.js"), "w", encoding="utf-8") as f:
        f.write(out)

def gallery_grid():
    items = _load("photos.json", [])
    out = []
    for it in items:
        f = it.get("file", "")
        cap = it.get("caption", "")
        alt = it.get("alt") or cap
        src = f if f.startswith(("http", "/", "assets/")) else "assets/photos/" + f
        cls = "g-photo fit" if it.get("fit") else "g-photo"
        by = f'<span class="by">{it["credit"]}</span>' if it.get("credit") else ""
        figcap = f'<figcaption>{cap}{by}</figcaption>' if (cap or by) else ''
        out.append(f'      <figure class="{cls}"><a href="{src}"><img src="{src}" alt="{alt}"></a>{figcap}</figure>')
    return "\n".join(out)

def news_cards():
    items = _load("news.json", [])
    out = []
    for it in items:
        pre = "نموذج · " if it.get("sample") else ""
        out.append(f'      <article class="card"><div class="thumb">{IC_NEWS}</div><div class="body"><span class="date">{pre}{it.get("date","")}</span><h4>{it.get("title","")}</h4><p>{it.get("text","")}</p><span class="more">اقرأ المزيد ←</span></div></article>')
    return "\n".join(out)

def sched_rows(rows):
    out = []
    for row in rows:
        day, what, at = row[0], row[1], row[2]
        real = row[3] if len(row) > 3 else False
        tag = '' if real else ' <span class="row-sample">نموذج</span>'
        out.append(f'<tr><td class="day"><span class="dot"></span>{day}</td><td class="what">{what}</td><td class="at">{at}{tag}</td></tr>')
    return "\n".join(out)

def sched_table(rows, note):
    return f"""<table class="sched">
  <thead><tr><th>اليوم</th><th>الخدمة</th><th>التوقيت</th></tr></thead>
  <tbody>
{sched_rows(rows)}
  </tbody>
</table>
<div class="times-note">{note}</div>"""

# ---------- hero art variants ----------
HERO_MODE = os.environ.get("HERO", "c")

def hero_art():
    if HERO_MODE == "b":
        return """    <figure class="hero-photo">
      <img src="assets/photos/church-5.jpg" alt="واجهة كنيسة مارجرجس والأنبا رويس بأبوكساه">
      <figcaption>واجهة الكنيسة · أبوكساه</figcaption>
    </figure>
    <figure class="banner sm">
      <img src="assets/photos/banner.jpg" alt="بانر الكنيسة">
    </figure>"""
    if HERO_MODE == "e":
        return """    <div class="hero-collage">
      <figure class="big"><img src="assets/photos/church-5.jpg" alt="واجهة كنيسة مارجرجس والأنبا رويس بأبوكساه"><figcaption>واجهة الكنيسة · أبوكساه</figcaption></figure>
      <figure><img src="assets/photos/church-6.jpg" alt="صورة من الكنيسة"></figure>
      <figure><img src="assets/photos/church-4.jpg" alt="الكنيسة ليلًا"><figcaption>الكنيسة ليلًا</figcaption></figure>
    </div>"""
    if HERO_MODE == "d":
        return """    <div class="hero-duo">
      <figure class="duo-photo">
        <img src="assets/photos/church-5.jpg" alt="واجهة كنيسة مارجرجس والأنبا رويس بأبوكساه">
        <figcaption>واجهة الكنيسة · أبوكساه</figcaption>
      </figure>
      <figure class="duo-banner">
        <img src="assets/photos/banner.jpg" alt="بانر الكنيسة">
      </figure>
    </div>"""
    if HERO_MODE == "c":
        return """    <figure class="banner mid">
      <img src="assets/photos/banner.jpg" alt="بانر كنيسة مارجرجس والأنبا رويس بأبوكساه">
    </figure>
    <div class="hero-strip">
      <figure><img src="assets/photos/church-5.jpg" alt="واجهة الكنيسة نهارًا"><figcaption>واجهة الكنيسة</figcaption></figure>
      <figure><img src="assets/photos/church-6.jpg" alt="صورة من الكنيسة"></figure>
      <figure><img src="assets/photos/church-4.jpg" alt="الكنيسة ليلًا"><figcaption>الكنيسة ليلًا</figcaption></figure>
    </div>"""
    return """    <figure class="banner">
      <img src="assets/photos/banner.jpg" alt="بانر كنيسة مارجرجس والأنبا رويس بأبوكساه">
    </figure>"""

# ---------- home ----------
home_body = f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <span class="eyebrow">بيت الله · أبوكساه</span>
      <h1>{CHURCH}</h1>
      <p class="sub">{CHURCH_FULL} · {PLACE}</p>
      <p class="verse">«هذا هو اليوم الذي صنعه الرب، نبتهج ونفرح فيه»<span class="vref">مزمور ١١٨: ٢٤</span></p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="mass.html">القداسات</a>
        <a class="btn btn-ghost" href="church.html">تعرّف على الكنيسة</a>
      </div>
    </div>
    {hero_art()}
  </div>
</section>

<div class="wrap strip">
  <div class="strip-grid">
    <div class="info-card">
      <div class="k">{IC_CLOCK} القداسات</div>
      <h3>القداس الإلهي</h3>
      {mini_list(MASS_ROWS)}
      <span class="badge">مواعيد حقيقية</span>
    </div>
    <div class="info-card">
      <div class="k">{IC_USERS} الاجتماعات</div>
      <h3>اجتماعات الخدمة</h3>
      {mini_list(MEET_ROWS)}
      <span class="badge">مواعيد حقيقية</span>
    </div>
    <div class="info-card">
      <div class="k">{IC_PRAY} الاعتراف</div>
      <h3>أب الاعتراف</h3>
      <p>المواعيد بالميعاد. رقم الكنيسة يُضاف هنا للتواصل.</p>
      <p style="margin-top:12px"><a href="contact.html" style="color:var(--gold);font-weight:700;font-size:14px">تواصل معنا ←</a></p>
    </div>
    <div class="info-card wide">
      <div class="k">{IC_ROUTE} الأنشطة والرحلات</div>
      <h3>الأنشطة والرحلات</h3>
      <p>قسم جديد للأنشطة والرحلات القادمة. المحتوى هيُضاف بعد ما تبعتلنا التفاصيل.</p>
      <a class="btn btn-outline" href="activities.html">شوف القسم</a>
    </div>
  </div>
</div>

<section class="daily" id="daily">
  <div class="wrap daily-in">
    <div class="daily-verse">
      <div class="eyebrow">آية اليوم</div>
      <blockquote id="dv-text">«الرَّبُّ رَاعِيَّ فَلاَ يُعْوِزُنِي شَيْءٌ.»</blockquote>
      <cite id="dv-ref">مزمور ٢٣: ١</cite>
    </div>
    <div class="daily-saying">
      <div class="eyebrow">قول آبائي</div>
      <p id="ds-text">تجلّى اللهُ إنسانًا، لكي يتألّه الإنسان.</p>
      <div class="ds-who"><b id="ds-who">القديس أثناسيوس الرسولي</b><span id="ds-src">في تجسّد الكلمة ٥٤</span></div>
      <span class="pill-note">قائمة الأقوال تحت مراجعة الكهنة</span>
    </div>
  </div>
</section>

<section class="about">
  <div class="wrap about-grid">
    <div>
      <div class="eyebrow" style="color:var(--gold)">عن الكنيسة</div>
      <h2 class="display about-title">أهلاً بكم في بيت الملائكة</h2>
      <p>هنا مكان لكل واحد في أبوكساه: للصلاة، للتعليم، وللخدمة. الكنيسة أبوابها مفتوحة كل يوم، والقداسات والاجتماعات معلنة أسبوعيًا على الموقع.</p>
      <p>على الموقع هتلاقي مواعيد القداسات والاجتماعات، أخبار الكنيسة، صور المناسبات، وطريقة التواصل مع الآباء الكهنة.</p>
      <div class="signature">
        <div class="av">✝</div>
        <div><b>الآباء كهنة الكنيسة</b><span>يُضاف الاسم بعد المراجعة</span></div>
      </div>
    </div>
    <figure class="about-art">
      <img src="assets/photos/church-6.jpg" alt="صورة من الكنيسة">
      <figcaption><blockquote>«ادخلوا إلى ديار الرب بالتسبيح»<cite>مزمور ١٠٠: ٤</cite></blockquote></figcaption>
    </figure>
  </div>
</section>

<section class="times" id="mass">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">القداسات</div>
      <h2>القداسات</h2>
      <p>مواعيد القداسات خلال الأسبوع كما هي معلنة في الكنيسة.</p>
    </div>
    <div class="times-card">
      <div class="times-head">
        <div><h3>قداسات الأسبوع</h3><p>المواعيد قابلة للتغيير في المناسبات والأعياد</p></div>
        <span class="pill-note" style="background:rgba(226,198,136,.12);border-color:rgba(226,198,136,.4);color:#f0e2bf">كل المواعيد المعروضة حقيقية</span>
      </div>
      {sched_table(MASS_ROWS, "ملاحظة: في الأعياد والمناسبات الكبيرة تُعلن مواعيد خاصة على صفحة الأخبار.")}
    </div>
    <div class="center mt24"><a class="btn btn-outline" href="mass.html">كل القداسات</a></div>
  </div>
</section>

<section class="news">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">آخر المستجدات</div>
      <h2>أخبار الكنيسة</h2>
      <p>العناوين دي نماذج لتوضيح الشكل، وبتتغير بأخبار الكنيسة الحقيقية.</p>
    </div>
    <div class="cards">
      <article class="card"><div class="thumb">{IC_NEWS}</div><div class="body">
        <span class="date">نموذج · ٢٨ نوفمبر ٢٠٢٦</span>
        <h4>بدء نهضة الميلاد المجيد</h4>
        <p>تعلن الكنيسة عن بدء النهضة اليومية، مع القداسات والعظات الروحية طوال الأسبوع.</p>
        <span class="more">اقرأ المزيد ←</span></div></article>
      <article class="card"><div class="thumb">{IC_NEWS}</div><div class="body">
        <span class="date">نموذج · ٢٤ نوفمبر ٢٠٢٦</span>
        <h4>اجتماع خدمة مدارس الأحد</h4>
        <p>اجتماع للمخدومين لتنظيم الخدمة وتوزيع الفصول على مراحل السن المختلفة.</p>
        <span class="more">اقرأ المزيد ←</span></div></article>
      <article class="card"><div class="thumb">{IC_NEWS}</div><div class="body">
        <span class="date">نموذج · ١٨ نوفمبر ٢٠٢٦</span>
        <h4>زيارة الأسر وتفقد المرضى</h4>
        <p>خدمة افتقاد الأسر والمرضى في أبوكساه، وتوزيع هدايا البركة على البيوت.</p>
        <span class="more">اقرأ المزيد ←</span></div></article>
    </div>
  </div>
</section>

<section class="libband">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">المكتبة</div>
      <h2>عظات وترانيم وتأملات</h2>
      <p>قسم للعظات الصوتية والترانيم والتأملات ودراسة الكتاب المقدس.</p>
    </div>
    <div class="cards">
      <a class="card link" href="library.html"><div class="thumb">{IC_PLAY}</div><div class="body">
        <span class="date">عظات وترانيم</span><h4>استمع للعظات</h4>
        <p>عظات الآباء الكهنة والترانيم، تُضاف تباعًا على الموقع.</p>
        <span class="more">افتح المكتبة ←</span></div></a>
      <a class="card link" href="library.html"><div class="thumb">{IC_BOOK}</div><div class="body">
        <span class="date">دراسة كتاب</span><h4>دراسة الكتاب المقدس</h4>
        <p>حصص وأسئلة دراسة الكتاب المقدس للخدمة والاجتماعات.</p>
        <span class="more">افتح المكتبة ←</span></div></a>
      <a class="card link" href="sermons.html"><div class="thumb">{IC_PLAY}</div><div class="body">
        <span class="date">العظات والتأملات</span><h4>كلمة روحية</h4>
        <p>تأملات مكتوبة وعظات من آباء الكنيسة، تتجدد باستمرار.</p>
        <span class="more">افتح القسم ←</span></div></a>
      <a class="card link" href="church.html"><div class="thumb">{IC_PRAY}</div><div class="body">
        <span class="date">الكنيسة</span><h4>تاريخ الكنيسة والرعاة</h4>
        <p>نبذة عن الكنيسة وصور الآباء كهنة الكنيسة.</p>
        <span class="more">افتح الصفحة ←</span></div></a>
    </div>
  </div>
</section>

<section class="gallery">
  <div class="wrap">
    <div class="sec-head center">
      <div class="divider">✝</div>
      <h2>صور من الكنيسة</h2>
      <p>مكان صور القداسات والمناسبات، تتبعتلي الصور وأنا أرفعها هنا.</p>
    </div>
    <div class="g-grid home">
      <figure class="g-photo"><img src="assets/photos/church-7.jpg" alt="واجهة الكنيسة والسلالم"><figcaption>واجهة الكنيسة</figcaption></figure>
      <figure class="g-photo"><img src="assets/photos/church-4.jpg" alt="الكنيسة بالليل"><figcaption>الكنيسة بالليل</figcaption></figure>
      <figure class="g-photo"><img src="assets/photos/church-6.jpg" alt="صورة من الكنيسة"></figure>
    </div>
    <div class="center mt24"><a class="btn btn-outline" href="gallery.html">كل الصور</a></div>
  </div>
</section>

<section class="contact" id="contact">
  <div class="wrap">
    <div class="sec-head">
      <div class="eyebrow" style="color:var(--gold)">تواصل</div>
      <h2>تواصل معنا</h2>
      <p>العنوان والمواعيد مبدئية، والتليفون يتحدد بعد ما تبعتلي الرقم الرسمي.</p>
    </div>
    <div class="contact-grid">
      <div class="panel">
        <h3>بيانات الكنيسة</h3>
        <div class="row"><div class="ic">{IC_PIN}</div><div><b>العنوان</b><span>أبوكساه، الفيوم، مصر</span></div></div>
        <div class="row"><div class="ic">{IC_CLOCK}</div><div><b>القداسات</b><span>الأحد ٥:٠٠ ص و ٧:٣٠ ص · الجمعة ٧:٣٠ ص · السبت العشية ٦:٣٠ م</span></div></div>
        <div class="row"><div class="ic">{IC_PHONE}</div><div><b>تليفون</b><span>يُضاف لاحقًا</span></div></div>
        <div class="row"><div class="ic">{IC_MAIL}</div><div><b>بريد إلكتروني</b><span>يُضاف لاحقًا</span></div></div>
        <div class="map"><div><div class="pin"></div>خريطة جوجل · مكان الكنيسة</div></div>
      </div>
      <div class="panel">
        <h3>ابعت رسالة</h3>
        <form onsubmit="return false">
          <div class="f"><label>الاسم</label><input type="text" placeholder="اسمك"></div>
          <div class="f"><label>تليفون</label><input type="tel" placeholder="01xxxxxxxxx"></div>
          <div class="f"><label>رسالتك</label><textarea placeholder="اكتب رسالتك هنا"></textarea></div>
          <button class="btn btn-gold" type="submit" style="width:100%;justify-content:center">إرسال</button>
          <div class="form-note">النموذج للعرض فقط في التصميم المبدئي.</div>
        </form>
      </div>
    </div>
  </div>
</section>
<script src="assets/daily.js" defer></script>
"""

# ---------- inner pages ----------
def page_head(title, sub, crumb):
    return f"""<section class="page-head">
  <div class="wrap in">
    <div class="crumbs"><a href="index.html">الرئيسية</a> / {crumb}</div>
    <h1>{title}</h1>
    <p>{sub}</p>
  </div>
</section>"""

mass_body = page_head("القداسات", "مواعيد القداسات والعشيات خلال الأسبوع", "القداسات") + f"""
<section class="times" style="padding-top:56px">
  <div class="wrap">
    <div class="times-card">
      <div class="times-head">
        <div><h3>قداسات الأسبوع</h3><p>تُعلن المواعيد الخاصة بالأعياد على صفحة الأخبار</p></div>
        <span class="pill-note" style="background:rgba(226,198,136,.12);border-color:rgba(226,198,136,.4);color:#f0e2bf">كل المواعيد المعروضة حقيقية</span>
      </div>
      {sched_table(MASS_ROWS, "ملاحظة: في الأعياد والمناسبات الكبيرة تُعلن مواعيد خاصة على صفحة الأخبار.")}
    </div>
    <div class="cards" style="margin-top:26px">
      <div class="card"><div class="body"><span class="date">قبل القداس</span><h4>الاعتراف</h4><p>مواعيد الاعتراف تُعلن أسبوعيًا.</p></div></div>
      <div class="card"><div class="body"><span class="date">كل يوم</span><h4>صلوات الساعات</h4><p>تُقام صلوات الساعات والتسبحة حسب مواعيد الكنيسة.</p></div></div>
      <div class="card"><div class="body"><span class="date">الأعياد</span><h4>مواعيد خاصة</h4><p>في الأعياد الكبيرة والمناسبات تُعلن مواعيد إضافية هنا.</p></div></div>
    </div>
  </div>
</section>"""

meet_body = page_head("الاجتماعات", "اجتماعات الخدمة والمراحل المختلفة", "الاجتماعات") + f"""
<section class="times" style="padding-top:56px">
  <div class="wrap">
    <div class="times-card">
      <div class="times-head">
        <div><h3>اجتماعات الأسبوع</h3><p>اجتماع الخدمة العام، والشمامسة، والشباب، والقديس يوسف النجار، والقديسة مريم</p></div>
        <span class="pill-note" style="background:rgba(226,198,136,.12);border-color:rgba(226,198,136,.4);color:#f0e2bf">مواعيد حقيقية</span>
      </div>
      {sched_table(MEET_ROWS, "ملاحظة: اجتماع الشمامسة واجتماع الشباب الاتنين نصف شهري والاتنين الجمعة ٦:٠٠ م.")}
    </div>
    <div class="cards" style="margin-top:26px">
      <div class="card"><div class="body"><span class="date">الجمعة · ١٢:٠٠ ظهرًا</span><h4>اجتماع الخدمة العام</h4><p>اجتماع كل خدام الكنيسة: متابعة الخدمة وتوزيع المسؤوليات.</p></div></div>
      <div class="card"><div class="body"><span class="date">نصف شهري · الجمعة ٦:٠٠ م</span><h4>اجتماع الشمامسة</h4><p>اجتماع الشمامسة ومتابعة خدمة المذبح والترتيب.</p></div></div>
      <div class="card"><div class="body"><span class="date">نصف شهري · الجمعة ٦:٠٠ م</span><h4>اجتماع الشباب</h4><p>اجتماع شباب الكنيسة: عظة وترانيم وخدمة.</p></div></div>
      <div class="card"><div class="body"><span class="date">الأحد · ٦:٣٠ م</span><h4>اجتماع القديس يوسف النجار</h4><p>خدمة حكماء الكنيسة</p></div></div>
      <div class="card"><div class="body"><span class="date">الأربعاء · ٦:٠٠ م</span><h4>اجتماع القديسة مريم</h4><p>اجتماع السيدات</p></div></div>
    </div>
  </div>
</section>"""

news_body = page_head("أخبار الكنيسة", "آخر الأخبار والمناسبات والإعلانات", "الأخبار") + """
<section class="news" style="padding-top:56px">
  <div class="wrap">
    <p class="pill-note" style="margin-bottom:24px">العناوين والتواريخ نماذج للعرض</p>
    <div class="cards">
""" + news_cards() + """
    </div>
  </div>
</section>"""

gallery_body = page_head("صور الكنيسة", "صور القداسات والمناسبات والخدمة", "الصور") + """
<section class="gallery" style="padding-top:56px">
  <div class="wrap">
    <div class="g-masonry">
""" + gallery_grid() + """
    </div>
    <p class="credit-note">صور الواجهة بعدسة المصور مينا وهبة وعلامته ظاهرة عليها. دوس على أي صورة تفتح بالحجم الكامل. باقي صور الكنيسة والمناسبات تتبعت وأنا أرفعها.</p>
  </div>
</section>"""

church_body = page_head("الكنيسة", "تاريخ الكنيسة والرعاة والآباء", "الكنيسة") + open(os.path.join(SRC, "parts/church.html"), encoding="utf-8").read()

library_body = page_head("المكتبة", "كتب وعظات وتأملات ودراسة كتاب", "المكتبة") + books_section() + open(os.path.join(SRC, "parts/library.html"), encoding="utf-8").read()

contact_body = page_head("تواصل معنا", "بيانات الكنيسة والوصول إليها", "تواصل معنا") + """
<section class="contact" style="padding-top:56px">
  <div class="wrap contact-grid">
    <div class="panel">
      <h3>بيانات الكنيسة</h3>
      <div class="row"><div class="ic">""" + IC_PIN + """</div><div><b>العنوان</b><span>أبوكساه، الفيوم، مصر</span></div></div>
      <div class="row"><div class="ic">""" + IC_CLOCK + """</div><div><b>القداسات</b><span>الأحد ٥:٠٠ ص و ٧:٣٠ ص · الجمعة ٧:٣٠ ص · السبت العشية ٦:٣٠ م</span></div></div>
      <div class="row"><div class="ic">""" + IC_PHONE + """</div><div><b>تليفون</b><span>يُضاف لاحقًا</span></div></div>
      <div class="row"><div class="ic">""" + IC_MAIL + """</div><div><b>بريد إلكتروني</b><span>يُضاف لاحقًا</span></div></div>
      <div class="map"><div><div class="pin"></div>خريطة جوجل · مكان الكنيسة</div></div>
    </div>
    <div class="panel">
      <h3>ابعت رسالة</h3>
      <form onsubmit="return false">
        <div class="f"><label>الاسم</label><input type="text" placeholder="اسمك"></div>
        <div class="f"><label>تليفون</label><input type="tel" placeholder="01xxxxxxxxx"></div>
        <div class="f"><label>رسالتك</label><textarea placeholder="اكتب رسالتك هنا"></textarea></div>
        <button class="btn btn-gold" type="submit" style="width:100%;justify-content:center">إرسال</button>
        <div class="form-note">النموذج للعرض فقط في التصميم المبدئي.</div>
      </form>
    </div>
  </div>
</section>"""

def _readings_data():
    fp = os.path.join(OUT, "assets/readings.json")
    if not os.path.exists(fp):
        return ""
    with open(fp, encoding="utf-8") as f:
        raw = f.read()
    return '<script id="readings-data" type="application/json">' + raw.replace("</", "<\\/") + "</script>"

readings_body = page_head("القراءات اليومية", "قراءات اليوم حسب التقويم القبطي", "القراءات اليومية") + f"""
<section class="act" style="padding-top:56px">
  <div class="wrap">
    <div class="rd-head">
      <div>
        <div class="eyebrow" style="color:var(--gold)">قراءات اليوم</div>
        <h2 class="rd-date" id="rd-coptic">٢٠ هاتور ١٧٤٣ ش</h2>
        <p class="rd-greg" id="rd-greg"></p>
      </div>
      <span class="pill-note" id="rd-updated">جارٍ تحميل قراءات اليوم…</span>
    </div>

    <div class="rd-list" id="rd-list">
      <div class="rd-row"><div class="rd-k">البولس</div><div class="rd-v">جارٍ التحميل…</div></div>
      <div class="rd-row"><div class="rd-k">الكاثوليكون</div><div class="rd-v">جارٍ التحميل…</div></div>
      <div class="rd-row"><div class="rd-k">الإبركسيس</div><div class="rd-v">جارٍ التحميل…</div></div>
      <div class="rd-row"><div class="rd-k">المزمور</div><div class="rd-v">جارٍ التحميل…</div></div>
      <div class="rd-row"><div class="rd-k">الإنجيل</div><div class="rd-v">جارٍ التحميل…</div></div>
    </div>

    <div class="rd-syn" id="rd-syn" hidden>
      <h3>تذكار اليوم · السنكسار</h3>
      <div id="rd-syn-list"></div>
    </div>

    <div class="rd-attr">
      <p>المصدر: <a href="https://katameros.app" target="_blank" rel="noopener">كاتاميروس</a> — قراءات الكنيسة القبطية الأرثوذكسية، والنصوص من ترجمة فان دايك.</p>
    </div>
  </div>
</section>
{_readings_data()}
<script src="assets/readings.js" defer></script>"""

activities_body = page_head("الأنشطة والرحلات", "أنشطة الكنيسة والرحلات والمناسبات", "الأنشطة والرحلات") + f"""
<section class="act" style="padding-top:56px">
  <div class="wrap">
    <div class="empty-state">
      <div class="ic">{IC_ROUTE}</div>
      <h3>لسه مفيش أنشطة أو رحلات مضافة</h3>
      <p>القسم جاهز، وهنا هيتعرض جدول الأنشطة والرحلات القادمة: النشاط، التاريخ، المكان، وطريقة الحجز. المحتوى هيُضاف بمجرد ما توصلنا التفاصيل من الكنيسة.</p>
      <span class="pill-note">قسم جديد · المحتوى هيُضاف بعد المراجعة</span>
    </div>
  </div>
</section>"""

# ---------- بيانات التواصل من content/site.json ----------
_site = _load("site.json", {})
if isinstance(_site, dict):
    contact_body = contact_body.replace("<b>العنوان</b><span>أبوكساه، الفيوم، مصر</span>",
        "<b>العنوان</b><span>" + (_site.get("address") or "أبوكساه، الفيوم، مصر") + "</span>")
    contact_body = contact_body.replace("<b>تليفون</b><span>يُضاف لاحقًا</span>",
        "<b>تليفون</b><span>" + (_site.get("phone") or "يُضاف لاحقًا") + "</span>")
    contact_body = contact_body.replace("<b>بريد إلكتروني</b><span>يُضاف لاحقًا</span>",
        "<b>بريد إلكتروني</b><span>" + (_site.get("email") or "يُضاف لاحقًا") + "</span>")

pages = [
    ("index.html", "الرئيسية", home_body, "home", f"{CHURCH_FULL} · {PLACE}"),
    ("mass.html", "القداسات", mass_body, "mass", "مواعيد القداسات"),
    ("readings.html", "القراءات اليومية", readings_body, "readings", "قراءات اليوم حسب التقويم القبطي"),
    ("meetings.html", "الاجتماعات", meet_body, "meetings", "اجتماعات الكنيسة"),
    ("church.html", "الكنيسة", church_body, "church", "تاريخ الكنيسة والرعاة"),
    ("library.html", "المكتبة", library_body, "library", "كتب وعظات وتأملات ودراسة كتاب"),
    ("sermons.html", "العظات والتأملات", sermons_page_body(), "sermons", "عظات وتأملات آباء الكنيسة"),
    ("hymns.html", "الترانيم والألحان", hymns_page_body(), "hymns", "ترانيم وألحان الكنيسة للاستماع والتحميل"),
    ("activities.html", "الأنشطة والرحلات", activities_body, "activities", "أنشطة الكنيسة والرحلات"),
    ("news.html", "الأخبار", news_body, "news", "أخبار الكنيسة"),
    ("gallery.html", "الصور", gallery_body, "gallery", "صور الكنيسة"),
    ("contact.html", "تواصل معنا", contact_body, "contact", "بيانات الكنيسة"),
]
for fn, title, body, active, desc in pages:
    if fn == "index.html" and HERO_MODE in ("b", "d", "e"):
        fn = f"index-{HERO_MODE}.html"
    html = head(f"{title} · {CHURCH}", desc) + header(active) + body + footer()
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote", fn, len(html))

write_daily_js()
