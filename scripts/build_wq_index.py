"""生成 Learn + 中文论坛资料索引 docs/wq_learn/INDEX.md。"""
from __future__ import annotations

import collections
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEARN = ROOT / "docs" / "wq_learn"
FORUM = ROOT / "docs" / "wq_forum"


def main():
    tutorials = json.loads((LEARN / "tutorials" / "_index.json").read_text(encoding="utf-8"))
    faqs = json.loads((LEARN / "faqs" / "faqs.json").read_text(encoding="utf-8"))
    posts = json.loads((FORUM / "posts.json").read_text(encoding="utf-8"))
    ops = json.loads((LEARN / "operators" / "operators.json").read_text(encoding="utf-8"))
    vcs = json.loads((LEARN / "video_courses" / "video_courses.json").read_text(encoding="utf-8"))

    cat = collections.Counter(f.get("category") for f in faqs)
    pinned = [p for p in posts if str(p.get("pinned")) == "True"]
    top = sorted(posts, key=lambda p: int(p.get("vote_sum") or 0), reverse=True)[:40]
    latest = sorted(posts, key=lambda p: p.get("created_at") or "", reverse=True)[:15]

    L = []
    L.append("# WorldQuant BRAIN 答题参考资料索引\n")
    L.append(f"> 抓取时间：{time.strftime('%Y-%m-%d %H:%M')}（账号会话 YZ44381）\n")
    L.append("> 来源：platform.worldquantbrain.com/learn 与 support.worldquantbrain.com 中文论坛\n")

    L.append("\n## 目录结构\n")
    L.append("| 目录 | 内容 | 文件数 |")
    L.append("|---|---|---|")
    L.append(f"| `docs/wq_learn/tutorials/` | 官方 Learn 文档（26 篇，含 `_all.md` 合并版） | {sum(len(t['pages']) for t in tutorials)} |")
    L.append(f"| `docs/wq_learn/faqs/` | 官方 FAQ（{len(faqs)} 条，`_all.md` 合并版） | 2 |")
    L.append(f"| `docs/wq_learn/operators/` | 运算符参考（{len(ops)} 个，JSON） | 1 |")
    L.append(f"| `docs/wq_learn/video_courses/` | 视频课程目录与简介（{len(vcs)} 门课） | 2 |")
    L.append(f"| `docs/wq_learn/glossary/` | 术语表（中英文页面全文） | 2 |")
    L.append(f"| `docs/wq_forum/` | 中文论坛全部帖子正文（{len(posts)} 帖，`中文论坛帖子合集.md`） | 2 |")
    L.append("| `docs/worldquantAlpha-dev/` | 早期整理的中文学习笔记（14 篇） | 14 |")

    L.append("\n## 一、官方 Learn 文档（26 篇）\n")
    for t in tutorials:
        L.append(f"\n### {t['category']} / {t['id']}\n")
        for p in t["pages"]:
            L.append(f"- {p['title']} → `tutorials/{p['id']}.md`")

    L.append("\n## 二、官方 FAQ 分类分布\n")
    L.append("| 分类 | 条数 |")
    L.append("|---|---|")
    for k, v in cat.most_common():
        L.append(f"| {k} | {v} |")
    L.append("\n全文：`faqs/_all.md`\n")

    L.append("\n## 三、中文论坛帖子（625 帖）\n")
    L.append("全文：`docs/wq_forum/中文论坛帖子合集.md`；原始 JSON：`docs/wq_forum/posts.json`\n")
    if pinned:
        L.append("\n### 置顶帖\n")
        for p in pinned:
            L.append(f"- {p.get('title')}（赞 {p.get('vote_sum')} / 评论 {p.get('comment_count')}）")
    L.append("\n### 高赞帖 Top 40\n")
    L.append("| 标题 | 赞 | 评论 |")
    L.append("|---|---|---|")
    for p in top:
        title = (p.get("title") or "").replace("|", "\\|")
        L.append(f"| {title} | {p.get('vote_sum')} | {p.get('comment_count')} |")
    L.append("\n### 最新 15 帖\n")
    for p in latest:
        L.append(f"- {p.get('created_at','')[:10]} {p.get('title')}")

    L.append("\n## 四、怎么检索\n")
    L.append("```powershell\n")
    L.append("# 在全部资料里搜关键词（示例：turnover、中性化、sub-universe）\n")
    L.append("rg -n -i \"turnover\" docs/wq_learn docs/wq_forum\n")
    L.append("\n# 只在官方 FAQ 里搜\n")
    L.append("rg -n -i \"sub.?universe\" docs/wq_learn/faqs/_all.md\n")
    L.append("\n# 只在论坛帖子里搜\n")
    L.append("rg -n \"prod correlation\" \"docs/wq_forum/中文论坛帖子合集.md\"\n")
    L.append("```\n")

    (LEARN / "INDEX.md").write_text("\n".join(L), encoding="utf-8")
    print("index ->", LEARN / "INDEX.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
