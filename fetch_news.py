import json
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

items = []
for it in ET.parse("nrk.xml").getroot().iter("item"):
    title = (it.findtext("title") or "").strip()
    link = (it.findtext("link") or "").strip()
    try:
        date = parsedate_to_datetime(it.findtext("pubDate")).isoformat()
    except Exception:
        date = ""
    if title and link:
        items.append({"title": title, "link": link, "date": date})

if items:
    with open("news.json", "w", encoding="utf-8") as f:
        json.dump(items[:10], f, ensure_ascii=False)
