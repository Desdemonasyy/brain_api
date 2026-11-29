"""查用户提交记录与 alpha 清单。"""

# 兼容层：无论从哪个目录运行，都能 import brain 并把结果写回项目根目录
import os as _os
import sys as _sys
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent.parent
if str(_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_ROOT))
_os.chdir(_ROOT)

import json

import brain

s = brain.load()
if not brain.authenticated(s):
    print("cookie 失效")
    raise SystemExit(1)

BASE = "https://api.worldquantbrain.com"


def show(title, url, limit=9000):
    print(f"\n{'=' * 16} {title} {'=' * 16}")
    try:
        r = s.get(url, headers={"Accept": "application/json;version=2.0"}, timeout=60)
        print(f"status={r.status_code}")
        try:
            print(json.dumps(r.json(), ensure_ascii=False, indent=2)[:limit])
        except Exception:  # noqa: BLE001
            print(r.text[:limit])
    except Exception as e:  # noqa: BLE001
        print(f"ERROR: {e}")


show("self alphas", f"{BASE}/users/self/alphas?limit=50", 12000)
show("submissions activity", f"{BASE}/users/self/activities/submissions", 4000)
