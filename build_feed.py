import re, pathlib, datetime
from email.utils import format_datetime
from xml.sax.saxutils import escape

SITE = "https://heliotropist.neocities.org"
TITLE = "HELIOTROPIST"
DESC = "Posts to Heliotropist @ Neocities"

items = []
for f in sorted(pathlib.Path("site/blog").glob("????-??-??.html"), reverse=True):
  html = f.read_text(encoding="utf-8")
  m = re.search(r"<title>(.*?)</title>", html, re.S)
  title = m.group(1).strip() if m else f.stem
  date = datetime.datetime.strptime(f.stem, "%Y-%m-%d").replace(
    hour=12, tzinfo=datetime.timezone.utc)
  url = f"{SITE}/blog/{f.name}"
  items.append(
    f"<item><title>{escape(title)}</title><link>{url}</link>"
    f"<guid>{url}</guid><pubDate>{format_datetime(date)}</pubDate></item"
  )

feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>{escape(TITLE)}</title><link>{SITE}/blog/</link>
<description>{escape(DESC)}</description>
{chr(10).join(items)}
</channel></rss>"""
pathlib.Path("site/feed.xml").write_text(feed, encoding="utf-8")