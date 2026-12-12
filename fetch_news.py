import json
import os
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

items = []
seen = set()
for name in ["siste.xml", "top.xml"]:
    if not os.path.exists(name):
        print(name, "mangler")
        continue
    count = 0
    try:
        root = ET.parse(name).getroot()
    except Exception as e:
        print(name, "kunne ikke leses:", e)
        continue
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        try:
            date = parsedate_to_datetime(it.findtext("pubDate")).isoformat()
        except Exception:
            date = ""
        if title and link and link not in seen:
            seen.add(link)
            items.append({"title": title, "link": link, "date": date})
            count += 1
    print(name, "ga", count, "saker")

items.sort(key=lambda i: i["date"], reverse=True)
if items:
    with open("news.json", "w", encoding="utf-8") as f:
        json.dump(items[:10], f, ensure_ascii=False)
    print("Skrev", min(len(items), 10), "saker")
