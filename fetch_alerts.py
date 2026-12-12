import json
import os

RANK = {"Red": 3, "Orange": 2, "Yellow": 1}


def short(text, n=400):
    text = (text or "").strip()
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


ok = False
data = {}
try:
    with open("alerts_raw.json", encoding="utf-8") as f:
        raw = f.read().strip()
    data = json.loads(raw) if raw else {"features": []}
    ok = True
except Exception as e:
    print("Kunne ikke lese varsler:", e)

if ok:
    alerts = []
    for feat in data.get("features", []):
        p = feat.get("properties", {}) or {}
        if p.get("status", "Actual") != "Actual":
            continue
        if str(p.get("geographicDomain", "land")).lower() == "marine":
            continue
        when = p.get("when") or {}
        interval = when.get("interval") if isinstance(when, dict) else None
        end = p.get("eventEndingTime") or (interval[1] if interval and len(interval) > 1 else "")
        alerts.append({
            "title": short(p.get("title") or p.get("eventAwarenessName") or p.get("event"), 160),
            "level": p.get("riskMatrixColor") or "",
            "area": short(p.get("area"), 120),
            "text": short(p.get("description")),
            "consequences": short(p.get("consequences")),
            "instruction": short(p.get("instruction")),
            "end": end or "",
        })
    alerts.sort(key=lambda a: RANK.get(a["level"], 0), reverse=True)
    with open("alerts.json", "w", encoding="utf-8") as f:
        json.dump(alerts, f, ensure_ascii=False)
    print("Skrev", len(alerts), "varsler")
elif not os.path.exists("alerts.json"):
    with open("alerts.json", "w", encoding="utf-8") as f:
        f.write("[]")
