#!/usr/bin/env python3
"""Update the "Latest:" line under Writing on the homepage.

Reads the public RSS feed of Continuous Otherwise, takes the newest post and
rewrites the line between the latest-post markers in index.html. Only the
Python standard library is used.

Run it by hand on the Mac after a new post, then commit and push index.html.
(It used to run daily on GitHub, but Substack refuses requests from GitHub's
servers with 403 Forbidden, so the daily job was removed.)

Usage: python3 .github/scripts/update_latest_post.py [path/to/index.html]
Prints whether the line changed. A feed that cannot be read leaves the page
untouched.
"""

import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED_URL = "https://continuousotherwise.substack.com/feed"
INDENT = " " * 16
MARKERS = re.compile(
    r"(<!-- latest-post:start[^>]*-->\n)(.*?)(\n[ \t]*<!-- latest-post:end -->)",
    re.DOTALL,
)


def newest_post(feed_xml: bytes):
    root = ET.fromstring(feed_xml)
    posts = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        date = item.findtext("pubDate")
        if not (title and link.startswith("https://") and date):
            continue
        posts.append((parsedate_to_datetime(date), title, link))
    return max(posts) if posts else None


def render(post) -> str:
    when, title, link = post
    return (
        f'{INDENT}<span class="facts__note">Latest: '
        f'<a href="{html.escape(link)}" target="_blank" rel="noopener">'
        f"<em>{html.escape(title, quote=False)}</em></a> · "
        f"{when.day} {when:%B %Y}</span>"
    )


def main() -> int:
    page = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
    text = page.read_text(encoding="utf-8")
    if not MARKERS.search(text):
        print(f"No latest-post markers found in {page}; nothing to do.")
        return 1

    request = urllib.request.Request(
        FEED_URL, headers={"User-Agent": "neylanaular.com latest-post updater"}
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            post = newest_post(response.read())
    except Exception as err:  # network or feed problem: keep the current line
        print(f"Could not read the feed ({err}); leaving the page as it is.")
        return 0

    if post is None:
        print("The feed has no posts; leaving the page as it is.")
        return 0

    line = render(post)
    updated = MARKERS.sub(lambda m: m.group(1) + line + m.group(3), text, count=1)
    if updated == text:
        print(f"Already up to date: {post[1]}")
        return 0

    page.write_text(updated, encoding="utf-8")
    print(f"Updated the Latest line to: {post[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
