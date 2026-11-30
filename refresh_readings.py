#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يجيب قراءات اليوم (القداس + السنكسار) من كاتاميروس ويحفظها في assets/readings.json

الاستخدام:
    python3 refresh_readings.py                 # قراءات النهاردة (توقيت القاهرة)
    python3 refresh_readings.py --date 2026-11-30
لو الجلب فشل، الملف القديم مابيتغيّرش والموقع بيفضل يعرض آخر يوم متاح.
"""
import argparse, datetime, html, json, os, re, sys, urllib.request

API = "https://api.katameros.app/readings/gregorian/{d}?languageId=3"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "readings.json")

AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
MONTHS = ["توت","بابه","هاتور","كيهك","طوبه","أمشير","برمهات","برمودة","بشنس","بئونه","أبيب","مسرى","النسيء"]
G_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
G_DAYS = ["الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]

def ar(n):
    return str(n).translate(AR)

def strip_tags(s):
    if not s:
        return ""
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</p>\s*<p>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()

def reading_item(r):
    refs, parts = [], []
    for p in (r.get("passages") or []):
        book = p.get("bookTranslation") or ""
        ref = p.get("ref") or ""
        refs.append(f"{book} {ref}".strip())
        for v in (p.get("verses") or []):
            num = v.get("number")
            txt = html.unescape(v.get("text") or v.get("content") or "").strip()
            parts.append(f"({ar(num)}) {txt}" if num else txt)
    return {
        "intro": (r.get("introduction") or "").strip(),
        "conclusion": (r.get("conclusion") or "").strip(),
        "refs": refs,
        "text": " ".join(parts).strip(),
    }

def fetch(date):
    url = API.format(d=date.strftime("%d-%m-%Y"))
    req = urllib.request.Request(url, headers={"User-Agent": "church-site/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def build(date):
    data = fetch(date)
    cop = (data.get("copticDate") or "").split("/")
    coptic = None
    if len(cop) == 3:
        d, m, y = (int(x) for x in cop)
        coptic = {"d": d, "m": m, "y": y, "label": f"{ar(d)} {MONTHS[m-1]} {ar(y)} ش"}

    secs = data.get("sections") or []
    mass = next((s for s in secs if s.get("title") == "قداس"), secs[-1] if secs else {})
    readings, synaxarium = [], []
    for ss in (mass.get("subSections") or []):
        title = (ss.get("title") or "").strip()
        rs = ss.get("readings") or []
        if title == "السنكسار":
            for r in rs:
                synaxarium.append({"title": (r.get("title") or "").strip(), "text": strip_tags(r.get("html"))})
        elif title == "المزمور والإنجيل":
            if len(rs) >= 1:
                readings.append(dict(label="المزمور", **reading_item(rs[0])))
            if len(rs) >= 2:
                readings.append(dict(label="الإنجيل", **reading_item(rs[1])))
        elif title in ("البولس", "الكاثوليكون", "الابركسيس", "الإبركسيس"):
            label = "الإبركسيس" if title == "الإبركسيس" else title
            for r in rs:
                readings.append(dict(label=label, **reading_item(r)))
    return {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "source": "https://katameros.app",
        "source_api": "https://api.katameros.app",
        "bible": (data.get("bible") or {}).get("name", ""),
        "gregorian": date.isoformat(),
        "gregorian_label": f"{G_DAYS[date.weekday()]} {ar(date.day)} {G_MONTHS[date.month-1]} {ar(date.year)}",
        "coptic": coptic,
        "readings": readings,
        "synaxarium": synaxarium,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="YYYY-MM-DD (افتراضي: النهاردة)")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    date = datetime.date.fromisoformat(a.date) if a.date else datetime.date.today()
    try:
        payload = build(date)
    except Exception as e:
        print(f"فشل الجلب: {e} — الملف القديم زي ما هو", file=sys.stderr)
        return 1
    if not payload["readings"]:
        print("مفيش قراءات في الرد — الملف القديم زي ما هو", file=sys.stderr)
        return 1
    tmp = a.out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    os.replace(tmp, a.out)
    print(f"تم: {payload['gregorian']} · {payload['coptic']['label'] if payload['coptic'] else ''} · {len(payload['readings'])} قراءة · {len(payload['synaxarium'])} تذكار")
    return 0

if __name__ == "__main__":
    sys.exit(main())
