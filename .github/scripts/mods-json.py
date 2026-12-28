#!/usr/bin/env python3
"""Tạo danh sách mod cho trang web: mods-json.py <file ra>. Đọc tên và phiên bản trong từng file .jar."""
import json, os, re, sys, tomllib, zipfile

DIRS = [("server-mods", "both"), ("server-mods/chi-server", "server"), ("server-mods/chi-may-choi", "client")]
mods = []
for d, side in DIRS:
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not f.endswith(".jar"):
            continue
        name, ver = f[:-4], ""
        try:
            with zipfile.ZipFile(os.path.join(d, f)) as z:
                m = tomllib.loads(z.read("META-INF/neoforge.mods.toml").decode("utf-8", "replace"))["mods"][0]
                name, ver = str(m.get("displayName") or m["modId"]), str(m.get("version", ""))
                if "${" in ver:
                    x = re.search(r"Implementation-Version: *(.*)", z.read("META-INF/MANIFEST.MF").decode("utf-8", "replace"))
                    ver = x.group(1).strip() if x else ""
        except Exception:
            pass
        mods.append({"name": re.sub("§.", "", name).strip(), "file": f, "version": ver, "side": side})
mods.sort(key=lambda m: m["name"].lower())
out = {"neoforge": "21.1.267", "server": sum(m["side"] != "client" for m in mods),
       "client": sum(m["side"] != "server" for m in mods), "mods": mods}
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(out["server"], "mod server,", out["client"], "mod máy chơi")
