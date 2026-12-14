"""从 .state/learn_raw 与已抓 JSON 重新渲染 learn 文档为 Markdown（不重新请求）。"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "wq_learn"


def clean(text: str) -> str:
    text = re.sub(r"<style[\s\S]*?</style>", "", text or "", flags=re.I)
    text = re.sub(r"<script[\s\S]*?</script>", "", text or "", flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</(p|div|li|tr|h\d|blockquote)>", "\n", text, flags=re.I)
    text = re.sub(r"<li[^>]*>", "- ", text, flags=re.I)
    text = re.sub(r"<img[^>]*alt=\"([^\"]*)\"[^>]*>", r"[图片:\1]", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def table_md(v: dict) -> str:
    rows = v.get("data") or []
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    out = []
    for i, row in enumerate(rows):
        cells = [clean(str(c)).replace("|", "\\|").replace("\n", " ") for c in row]
        cells += [""] * (width - len(cells))
        out.append("| " + " | ".join(cells) + " |")
        if i == 0 and v.get("firstRowIsTableHeader", True):
            out.append("|" + "|".join(["---"] * width) + "|")
    return "\n".join(out)


def render_blocks(blocks: list) -> str:
    parts = []
    for b in blocks:
        t = b.get("type")
        v = b.get("value")
        if t == "HEADING":
            level = int(v.get("level", 2)) if isinstance(v, dict) else 2
            content = v.get("content", "") if isinstance(v, dict) else str(v)
            parts.append("\n" + "#" * min(level + 1, 6) + " " + clean(content) + "\n")
        elif t == "TEXT":
            parts.append(clean(str(v)))
        elif t == "EQUATION":
            parts.append("\n$$\n" + str(v) + "\n$$\n")
        elif t == "IMAGE":
            if isinstance(v, dict):
                parts.append(f"\n![{v.get('title','image')}]({v.get('url','')})\n")
            else:
                parts.append(f"\n[IMAGE] {v}\n")
        elif t == "TABLE":
            parts.append("\n" + table_md(v) + "\n")
        elif t == "SIMULATION_EXAMPLE":
            st = v.get("settings", {}) or {}
            expr = v.get("regular") or v.get("combo") or v.get("selection") or ""
            stxt = ", ".join(f"{k}={val}" for k, val in st.items())
            parts.append(f"\n```text\n# settings: {stxt}\n\n{expr}\n```\n")
        elif isinstance(v, list):
            parts.append(render_blocks(v))
        else:
            parts.append(f"\n[{t}] {clean(str(v))}\n")
    return "\n".join(p for p in parts if p and p.strip())


def rebuild_tutorials():
    idx = json.loads((OUT / "tutorials" / "_index.json").read_text(encoding="utf-8"))
    all_md = ["# BRAIN Learn 教程文档（全量）\n", "> 来源：platform.worldquantbrain.com/learn/documentation\n"]
    for tut in idx:
        all_md.append(f"\n# 【{tut['category']}】{tut['id']}\n")
        for p in tut["pages"]:
            f = OUT / "tutorials" / f"{p['id']}.json"
            if not f.exists():
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            body = render_blocks(d.get("content", []))
            header = f"# {d.get('title')}\n\n> 分类: {d.get('category')} | 时长: {d.get('duration')} | 更新: {d.get('lastModified')}\n\n"
            (OUT / "tutorials" / f"{p['id']}.md").write_text(header + body + "\n", encoding="utf-8")
            all_md.append(f"\n## {p['title']}\n\n{body}\n")
    (OUT / "tutorials" / "_all.md").write_text("\n".join(all_md), encoding="utf-8")


def rebuild_faqs():
    f = OUT / "faqs" / "faqs.json"
    faqs = json.loads(f.read_text(encoding="utf-8"))
    lines = ["# BRAIN FAQ（全量）\n", f"> 共 {len(faqs)} 条\n"]
    for q in faqs:
        ans = q.get("answer") or ""
        try:
            blocks = json.loads(ans)
            ans_md = render_blocks(blocks) if isinstance(blocks, list) else clean(str(ans))
        except Exception:
            ans_md = clean(str(ans))
        lines.append(f"\n## [{q.get('category')}] {q.get('question')}\n\n{ans_md}\n")
    (OUT / "faqs" / "_all.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    rebuild_tutorials()
    rebuild_faqs()
    print("rebuilt ->", OUT)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
