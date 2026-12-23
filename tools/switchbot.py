#!/usr/bin/env python3
"""SwitchBot のクラウド API を、署名つきで1回呼ぶ。

  export SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=...
  python3 switchbot.py devices
  python3 switchbot.py status <deviceId>
  python3 switchbot.py send <deviceId> <命令> [値] [--customize]
"""
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.request
import uuid

API = "https://api.switch-bot.com/v1.1"


def call(path, body=None):
    token, secret = os.environ["SWITCHBOT_TOKEN"], os.environ["SWITCHBOT_SECRET"]
    t, nonce = str(int(time.time() * 1000)), str(uuid.uuid4())
    sign = base64.b64encode(hmac.new(secret.encode(), f"{token}{t}{nonce}".encode(), hashlib.sha256).digest())
    request = urllib.request.Request(
        API + path, data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": token, "sign": sign.decode(), "t": t, "nonce": nonce,
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)


def main():
    args = [a for a in sys.argv[1:] if a != "--customize"]
    if args == ["devices"]:
        answer = call("/devices")
    elif len(args) == 2 and args[0] == "status":
        answer = call(f"/devices/{args[1]}/status")
    elif len(args) in (3, 4) and args[0] == "send":
        answer = call(f"/devices/{args[1]}/commands", {
            "command": args[2], "parameter": args[3] if len(args) == 4 else "default",
            "commandType": "customize" if "--customize" in sys.argv else "command"})
    else:
        sys.exit(__doc__)
    print(json.dumps(answer, ensure_ascii=False, indent=2))
    sys.exit(answer.get("statusCode") != 100)


if __name__ == "__main__":
    main()
