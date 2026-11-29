"""探测高正交性数据集是否对账号开放，并采样字段。"""

# 兼容层：无论从哪个目录运行，都能 import brain 并把结果写回项目根目录
import os as _os
import sys as _sys
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent.parent
if str(_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_ROOT))
_os.chdir(_ROOT)

import time

import brain

s = brain.load()
if not brain.authenticated(s):
    print("cookie 失效，请重新登录")
    raise SystemExit(1)

BASE = "https://api.worldquantbrain.com"
CANDIDATES = [
    "institutions", "insider", "shortinterest", "earnings",
    "sentiment", "macro", "esg", "analyst45",
]

for ds in CANDIDATES:
    print(f"\n{'=' * 62}\n[{ds}]")
    try:
        r = s.get(f"{BASE}/data-fields?dataset.id={ds}&limit=12",
                  headers={"Accept": "application/json;version=2.0"}, timeout=60)
        if r.status_code != 200:
            print(f"  status={r.status_code}")
            continue
        d = r.json()
        cnt = d.get("count", 0)
        print(f"  字段总数: {cnt}")
        if not cnt:
            continue
        for f in d.get("results", [])[:12]:
            print(f'    {f.get("id"):<42} {f.get("type",""):<7} '
                  f'cov={f.get("coverage")} users={f.get("alphaCount")}  '
                  f'{(f.get("description") or "")[:40]}')
    except Exception as e:  # noqa: BLE001
        print(f"  ERROR: {str(e)[:100]}")
    time.sleep(2)
