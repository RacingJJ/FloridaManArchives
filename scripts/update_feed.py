#!/usr/bin/env python3
"""Import fresh Florida Man Times RSS headlines into the static archive."""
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
FEED_URL = "https://floridamantimes.com/feed.xml"
HEADERS = {"User-Agent": "FloridaManArchives/1.0 (+https://github.com/RacingJJ/FloridaManArchives)"}

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", unescape(value)).strip()

def main():
    request = urllib.request.Request(FEED_URL, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=25) as response:
        root = ET.fromstring(response.read())

    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"stories": []}
    by_url = {item.get("url"): item for item in old.get("stories", []) if item.get("url")}
    channel = root.find("channel")
    if channel is None:
        raise RuntimeError("RSS feed did not contain a channel element")

    for item in channel.findall("item"):
        title = clean(item.findtext("title"))
        url = (item.findtext("link") or "").strip()
        description = clean(item.findtext("description"))
        pub = item.findtext("pubDate") or ""
        if not title or not url.startswith("https://"):
            continue
        # Keep odd-news topics; avoid importing unrelated routine news.
        haystack = (title + " " + description).lower()
        if not any(word in haystack for word in ("florida man", "florida woman", "weird", "odd", "strange", "bizarre", "wild florida")):
            continue
        try:
            dt = parsedate_to_datetime(pub).astimezone(timezone.utc)
            date = dt.date().isoformat()
            date_label = dt.strftime("%b %-d, %Y")
        except Exception:
            date, date_label = "", "Recently"
        category = "Florida Woman" if "florida woman" in title.lower() else ("Florida Man" if "florida man" in title.lower() else "Odd Florida")
        by_url[url] = {
            "title": title,
            "description": description[:420] or "Open the source for the full report.",
            "location": "Florida",
            "date": date,
            "dateLabel": date_label,
            "category": category,
            "source": "Florida Man Times",
            "url": url
        }

    stories = sorted(by_url.values(), key=lambda x: x.get("date", ""), reverse=True)[:100]
    payload = {"updated": datetime.now(timezone.utc).isoformat(), "stories": stories}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(stories)} stories to {OUT}")

if __name__ == "__main__":
    main()
