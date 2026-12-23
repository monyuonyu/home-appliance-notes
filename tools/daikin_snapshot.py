#!/usr/bin/env python3
"""ダイキン（dsiot）の全項目を保存し、前との差を出す。

  export DAIKIN_HOST=<エアコンのIP>
  python3 daikin_snapshot.py save    今の値を保存する
  （アプリかリモコンで、機能を1つだけ変える）
  python3 daikin_snapshot.py diff    変わった項目を出す
"""
import json
import os
import sys
import tempfile
import urllib.request
from pathlib import Path

SAVED = Path(tempfile.gettempdir()) / "daikin_snapshot.json"
IGNORE = ("last_ope", "/time", "date")  # 何もしなくても変わる項目


def flatten(node, path=""):
    """{pn, pv, pch} の木を {場所: 値} にする。"""
    path = f"{path}/{node['pn']}" if node.get("pn") else path
    found = {path: node["pv"]} if "pv" in node else {}
    for child in node.get("pch") or []:
        found.update(flatten(child, path))
    return found


def fetch(host):
    body = json.dumps({"requests": [{"op": 2, "to": "/dsiot/edge"}]}).encode()
    request = urllib.request.Request(f"http://{host}/dsiot/multireq", data=body,
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=10) as response:
        answer = json.load(response)
    found = {}
    for part in answer.get("responses", []):
        found.update(flatten(part.get("pc") or {}, part.get("fr", "")))
    return found


def main():
    host = os.environ.get("DAIKIN_HOST")
    if not host or sys.argv[1:] not in (["save"], ["diff"]):
        sys.exit(__doc__)
    if sys.argv[1] == "save":
        now = fetch(host)
        SAVED.write_text(json.dumps(now, ensure_ascii=False))
        print(f"{len(now)} 項目を保存した")
        return
    if not SAVED.exists():
        sys.exit("先に save を実行する")
    before, now = json.loads(SAVED.read_text()), fetch(host)
    changed = [k for k in sorted(before.keys() | now.keys())
               if before.get(k) != now.get(k) and not any(x in k for x in IGNORE)]
    for key in changed:
        print(f"{key}\n    {before.get(key)} -> {now.get(key)}")
    print(f"変わった項目: {len(changed)}")


if __name__ == "__main__":
    main()
