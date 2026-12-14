"""抓取 BRAIN 平台 Learn 内容：tutorial pages / FAQs / operators / video courses。

用法：python scripts/fetch_wq_learn.py
输出：docs/wq_learn/{tutorials,faqs,operators,video_courses}/
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".state" / "session.json"
OUT = ROOT / "docs" / "wq_learn"
API = "https://api.worldquantbrain.com"
H = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}


def session() -> requests.Session:
    s = requests.Session()
    for c in json.loads(STATE.read_text(encoding="utf-8")).get("cookies", []):
        s.cookies.set(c["name"], c["value"], domain=c["domain"].lstrip("."), path=c.get("path", "/"))
    return s


def get(s: requests.Session, path: str, **kw):
    for attempt in range(4):
        r = s.get(API + path, headers=H, timeout=90, **kw)
        if r.status_code == 429:
            time.sleep(2 + attempt * 2)
            continue
        return r
    return r


def strip_html(text: str) -> str:
    text = re.sub(r"<style[\s\S]*?</style>", "", text, flags=re.I)
    text = re.sub(r"<script[\s\S]*?</script>", "", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</(p|div|li|tr|h\d)>", "\n", text, flags=re.I)
    text = re.sub(r"<li[^>]*>", "- ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def render_blocks(blocks: list, depth: int = 0) -> str:
    parts = []
    for b in blocks:
        t = b.get("type")
        v = b.get("value")
        if t == "HEADING":
            parts.append("\n## " + strip_html(str(v)) + "\n")
        elif t == "TEXT":
            parts.append(strip_html(str(v)))
        elif t == "CODE":
            parts.append("\n```\n" + str(v) + "\n```\n")
        elif t == "TABLE":
            parts.append("\n" + json.dumps(v, ensure_ascii=False, indent=2) + "\n")
        elif t == "IMAGE":
            parts.append("[IMAGE] " + str(v))
        elif t == "VIDEO":
            parts.append("[VIDEO] " + json.dumps(v, ensure_ascii=False)[:300])
        elif isinstance(v, list):
            parts.append(render_blocks(v, depth + 1))
        else:
            parts.append("\n[" + str(t) + "] " + json.dumps(v, ensure_ascii=False)[:800])
    return "\n".join(p for p in parts if p and p.strip())


def main():
    s = session()
    for d in ("tutorials", "faqs", "operators", "video_courses"):
        (OUT / d).mkdir(parents=True, exist_ok=True)

    # 1) tutorial pages
    tutorials = get(s, "/tutorials?limit=200").json()["results"]
    (OUT / "tutorials" / "_index.json").write_text(json.dumps(tutorials, ensure_ascii=False, indent=2), encoding="utf-8")
    md_lines = ["# BRAIN Learn 教程文档\n"]
    count = 0
    for tut in tutorials:
        md_lines.append(f"\n# {tut['category']} / {tut['id']}\n")
        for page in tut["pages"]:
            pid = page["id"]
            r = get(s, f"/tutorial-pages/{pid}")
            if r.status_code != 200:
                print("FAIL page", pid, r.status_code)
                continue
            data = r.json()
            (OUT / "tutorials" / f"{pid}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            body = render_blocks(data.get("content", []))
            (OUT / "tutorials" / f"{pid}.md").write_text(
                f"# {data.get('title')}\n\n> category: {data.get('category')} | duration: {data.get('duration')} | lastModified: {data.get('lastModified')}\n\n{body}\n",
                encoding="utf-8",
            )
            md_lines.append(f"\n## [{tut['category']}] {page['title']}\n\n{body}\n")
            count += 1
            print("OK page", pid, len(body))
    (OUT / "tutorials" / "_all.md").write_text("\n".join(md_lines), encoding="utf-8")

    # 2) FAQs
    faqs = []
    offset = 0
    while True:
        r = get(s, f"/faqs?limit=100&offset={offset}")
        if r.status_code != 200:
            print("FAQ fail", r.status_code)
            break
        data = r.json()
        batch = data.get("results", [])
        faqs.extend(batch)
        offset += len(batch)
        if not data.get("next") or not batch:
            break
    (OUT / "faqs" / "faqs.json").write_text(json.dumps(faqs, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# BRAIN FAQ\n"]
    for f in faqs:
        ans = f.get("answer") or ""
        try:
            blocks = json.loads(ans)
            ans_md = render_blocks(blocks) if isinstance(blocks, list) else strip_html(str(ans))
        except Exception:
            ans_md = strip_html(str(ans))
        lines.append(f"\n## [{f.get('category')}] {f.get('question')}\n\n{ans_md}\n")
    (OUT / "faqs" / "_all.md").write_text("\n".join(lines), encoding="utf-8")
    print("FAQs:", len(faqs))

    # 3) operators
    ops = get(s, "/operators")
    if ops.status_code == 200:
        (OUT / "operators" / "operators.json").write_text(json.dumps(ops.json(), ensure_ascii=False, indent=2), encoding="utf-8")
        print("operators:", len(ops.json()))

    # 4) video courses（含描述）
    vcs, offset = [], 0
    while True:
        r = get(s, f"/video-courses?limit=100&offset={offset}")
        if r.status_code != 200:
            break
        data = r.json()
        batch = data.get("results", [])
        vcs.extend(batch)
        offset += len(batch)
        if not data.get("next") or not batch:
            break
    (OUT / "video_courses" / "video_courses.json").write_text(json.dumps(vcs, ensure_ascii=False, indent=2), encoding="utf-8")
    vlines = ["# BRAIN 视频课程目录\n"]
    for c in vcs:
        vlines.append(f"\n# {c.get('category')} / {c.get('id')}\n")
        for v in c.get("videos", []):
            vlines.append(f"\n## {v.get('title')}\n- id: {v.get('id')} | 时长: {v.get('duration')} | 来源: {v.get('source')} | uid: {v.get('uid')}\n")
            desc = v.get("description")
            if desc:
                vlines.append(strip_html(str(desc)) + "\n")
    (OUT / "video_courses" / "_all.md").write_text("\n".join(vlines), encoding="utf-8")
    print("video courses:", len(vcs))

    # 5) 汇总索引
    print("DONE ->", OUT)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
