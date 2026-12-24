#!/usr/bin/env python3
"""Import safe, source-linked Florida odd-news headlines from publisher RSS feeds.

The importer intentionally skips stories whose headlines or summaries contain
graphic, sexual, weapon, drug, alcohol, or other age-inappropriate subjects.
It never invents a story or source URL.
"""
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "stories.json"
FEEDS = [
    ("Florida Man Times", "https://floridamantimes.com/feed.xml"),
    ("FloridaMan.com", "https://floridaman.com/feed/"),
]
HEADERS = {"User-Agent": "FloridaManArchives/2.0 (+https://github.com/RacingJJ/FloridaManArchives)"}
BLOCKED = re.compile(
    r"\b(sexual|sex act|nude|nudity|porn|rape|molest|weapon|gun|rifle|pistol|"
    r"knife|sword|firearm|ammunition|bomb|explosive|shoot|shooting|shot|"
    r"drug|cocaine|meth|fentanyl|heroin|marijuana|cannabis|weed|"
    r"alcohol|beer|wine|liquor|drunk|intoxicated|dui|overdose|"
    r"suicide|self[- ]harm|murder|killed|kill|dead|death|fatal|"
    r"stab|assault|beaten|beating|blood|gore|child abuse|"
    r"domestic violence|sexual performance)\b",
    re.IGNORECASE,
)
ODD_HINTS = ("florida man", "florida woman", "florida's", "florida", "weird", "odd", "strange", "bizarre", "wild")
MAX_DESCRIPTION = 420

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", unescape(value)).strip()

def local_name(tag):
    return tag.rsplit("}", 1)[-1].lower()

def child_text(node, names):
    for child in list(node):
        if local_name(child.tag) in names:
            return "".join(child.itertext()).strip()
    return ""

def read_feed(name, url):
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())
    nodes = [n for n in root.iter() if local_name(n.tag) in ("item", "entry")]
    for node in nodes:
        title = clean(child_text(node, {"title"}))
        link = ""
        for child in list(node):
            if local_name(child.tag) == "link":
                link = child.attrib.get("href") or (child.text or "")
                if link:
                    break
        link = link.strip()
        description = clean(child_text(node, {"description", "summary", "content", "encoded"}))
        date_raw = child_text(node, {"pubdate", "published", "updated", "date"})
        yield name, title, link, description, date_raw

def main():
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"stories": []}
    by_url = {item.get("url"): item for item in old.get("stories", []) if item.get("url")}
    imported = 0
    for source, feed_url in FEEDS:
        try:
            rows = list(read_feed(source, feed_url))
            print(f"{source}: read {len(rows)} feed entries")
        except Exception as exc:
            print(f"WARNING: {source} feed unavailable: {exc}")
            continue
        for source_name, title, url, description, published in rows:
            if not title or not url.startswith("https://") or url in by_url:
                continue
            if BLOCKED.search(title + " " + description):
                continue
            if not any(term in (title + " " + description).lower() for term in ODD_HINTS):
                continue
            try:
                dt = parsedate_to_datetime(published).astimezone(timezone.utc)
                date = dt.date().isoformat()
                date_label = dt.strftime("%b %d, %Y").replace(" 0", " ")
            except Exception:
                date, date_label = "", "Date not listed"
            low = title.lower()
            category = "Florida Woman" if "florida woman" in low else ("Florida Man" if "florida man" in low else "Odd Florida")
            by_url[url] = {
                "title": title,
                "description": (description[:MAX_DESCRIPTION] if description else "Open the publisher's source for the full report."),
                "location": "Florida",
                "date": date,
                "dateLabel": date_label,
                "category": category,
                "source": source_name,
                "url": url,
            }
            imported += 1
    stories = sorted(by_url.values(), key=lambda item: item.get("date", ""), reverse=True)
    payload = {"updated": datetime.now(timezone.utc).isoformat(), "stories": stories}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Added {imported} new stories; archive now contains {len(stories)} stories.")

if __name__ == "__main__":
    main()
