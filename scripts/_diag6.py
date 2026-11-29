"""列出账号可用的全部数据集，重点找未探查的类别。"""

# 兼容层：无论从哪个目录运行，都能 import brain 并把结果写回项目根目录
import os as _os
import sys as _sys
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent.parent
if str(_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_ROOT))
_os.chdir(_ROOT)

import brain

s = brain.load()
if not brain.authenticated(s):
    print("cookie 失效，请重新登录")
    raise SystemExit(1)

BASE = "https://api.worldquantbrain.com"
sets = []
url = f"{BASE}/data-sets?limit=50"
pages = 0
while url and pages < 10:
    r = s.get(url, headers={"Accept": "application/json;version=2.0"}, timeout=90)
    if r.status_code != 200:
        print(f"status={r.status_code} {r.text[:200]}")
        break
    d = r.json()
    sets.extend(d.get("results", []))
    url = d.get("next")
    pages += 1

print(f"可用数据集总数: {len(sets)}\n")
sets.sort(key=lambda x: x.get("id", ""))
print(f"{'ID':<22} {'字段数':<7} {'alpha数':<9} 名称")
print("-" * 95)
for d in sets:
    print(f'{d.get("id", ""):<22} {str(d.get("fieldCount", "")):<7} '
          f'{str(d.get("alphaCount", "")):<9} {(d.get("name") or "")[:50]}')
