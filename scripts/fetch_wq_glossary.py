"""抓取 BRAIN 帮助中心术语表文章。"""
from __future__ import annotations

import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".state" / "session.json"
OUT = ROOT / "docs" / "wq_learn" / "glossary"
URLS = {
    "glossary_en": "https://support.worldquantbrain.com/hc/en-us/articles/4902349883927-Click-here-for-a-list-of-terms-and-their-definitions",
    "glossary_zh": "https://support.worldquantbrain.com/hc/zh-cn/articles/4902349883927",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="msedge", args=["--no-sandbox", "--disable-gpu"])
        ctx = browser.new_context(storage_state=str(STATE), user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36")
        page = ctx.new_page()
        for name, url in URLS.items():
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(5000)
                title = page.title()
                body = page.inner_text("body")
                (OUT / f"{name}.md").write_text(f"# {title}\n\n> {url}\n\n{body}\n", encoding="utf-8")
                print(name, title, len(body), flush=True)
            except Exception as exc:
                print("FAIL", name, exc, flush=True)
            time.sleep(3)
        browser.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
