#!/usr/bin/env python3
"""Small offline sanity check for the static Telegram Mini App launcher."""

from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "miniapp" / "index.html"


class MiniAppParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.scripts = []
        self.title_open = False
        self.title_text = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])
        if tag == "title":
            self.title_open = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_open = False

    def handle_data(self, data):
        if self.title_open:
            self.title_text += data


def main():
    if not PAGE.is_file():
        raise SystemExit(f"FAIL: missing {PAGE.relative_to(ROOT)}")

    source = PAGE.read_text(encoding="utf-8")
    parser = MiniAppParser()
    parser.feed(source)
    parser.close()

    required_ids = {"url", "open", "save"}
    missing = sorted(required_ids - parser.ids)
    if missing:
        raise SystemExit("FAIL: missing required element IDs: " + ", ".join(missing))

    if "https://telegram.org/js/telegram-web-app.js" not in parser.scripts:
        raise SystemExit("FAIL: Telegram Web App SDK script is missing")

    if not parser.title_text.strip():
        raise SystemExit("FAIL: page title is empty")

    if "MR. PERFECT YADAV MUSIC" not in parser.title_text:
        raise SystemExit("FAIL: expected product title not found")

    print("PASS: Mini App HTML, Telegram SDK and launcher controls are present.")


if __name__ == "__main__":
    main()
