"""用浏览器会话低频抓取中文论坛帖子（Zendesk community API）。

用法：python scripts/fetch_wq_forum.py
输出：docs/wq_forum/
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".state" / "session.json"
OUT = ROOT / "docs" / "wq_forum"
TOPIC = "12913416465431"
RAW = ROOT / ".state" / "forum_raw"

FETCH_JS = """async (u) => {
    const r = await fetch(u, {credentials: 'include'});
    const t = await r.text();
    return [r.status, t];
}"""


def strip_html(text: str) -> str:
    text = re.sub(r"<style[\s\S]*?</style>", "", text or "", flags=re.I)
    text = re.sub(r"<script[\s\S]*?</script>", "", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</(p|div|li|tr|h\d|blockquote)>", "\n", text, flags=re.I)
    text = re.sub(r"<li[^>]*>", "- ", text, flags=re.I)
    text = re.sub(r"<img[^>]*alt=\"([^\"]*)\"[^>]*>", r"[图片:\1]", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    for a, b in [("&nbsp;", " "), ("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'")]:
        text = text.replace(a, b)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="msedge", args=["--no-sandbox", "--disable-gpu"])
        ctx = browser.new_context(storage_state=str(STATE), user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36")
        page = ctx.new_page()
        page.goto(f"https://support.worldquantbrain.com/hc/zh-cn/community/topics/{TOPIC}", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)

        def fetch(url, tries=6):
            for i in range(tries):
                status, text = page.evaluate(FETCH_JS, url)
                if status == 200:
                    return json.loads(text)
                print(f"  [{status}] retry {i+1} in 65s: {text[:80]}", flush=True)
                time.sleep(65)
            return None

        all_posts = []
        page_no = 1
        while True:
            url = f"https://support.worldquantbrain.com/api/v2/community/topics/{TOPIC}/posts.json?per_page=100&page={page_no}"
            data = fetch(url)
            if not data:
                break
            posts = data.get("posts", [])
            all_posts.extend(posts)
            print(f"page {page_no}: +{len(posts)} total {len(all_posts)} / {data.get('count')}", flush=True)
            if not posts or not data.get("next_page") or page_no >= (data.get("page_count") or 1):
                break
            page_no += 1
            time.sleep(65)

        browser.close()

    (RAW / "posts.json").write_text(json.dumps(all_posts, ensure_ascii=False, indent=2), encoding="utf-8")
    print("TOTAL posts:", len(all_posts))

    lines = ["# WorldQuant BRAIN 中文论坛帖子\n", f"> 抓取时间：{time.strftime('%Y-%m-%d %H:%M')} | 帖子数：{len(all_posts)}\n"]
    for post in all_posts:
        title = post.get("title") or "(无标题)"
        body = strip_html(post.get("details") or post.get("body") or "")
        lines.append(
            f"\n\n---\n\n## {title}\n\n"
            f"- 作者: {post.get('author_id')} | 创建: {post.get('created_at')} | 投票: {post.get('vote_sum')} | 评论: {post.get('comment_count')}\n"
            f"- 链接: {post.get('html_url')}\n\n{body}\n"
        )
    (OUT / "中文论坛帖子合集.md").write_text("".join(lines), encoding="utf-8")
    (OUT / "posts.json").write_text(json.dumps(all_posts, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE ->", OUT)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
