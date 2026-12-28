#!/usr/bin/env python3
"""Thêm / gỡ mod cho server ModSlime (dùng trong workflow "Quản lý mod").

  mod-manager.py them <slug hoặc link Modrinth>
  mod-manager.py go   <một phần tên file .jar>
  mod-manager.py danh_sach

Ghi danh sách file đã đổi vào /tmp/mod-changes.txt (dòng "+ đường_dẫn" hoặc "- đường_dẫn")
và phần tóm tắt cho người dùng vào /tmp/mod-summary.md.
"""
import hashlib, json, os, re, sys, urllib.parse, urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "modslime-server-manager (github actions)"}
MC, LOADER = "1.21.1", "neoforge"
DIRS = {"both": "server-mods", "server": "server-mods/chi-server", "client": "server-mods/chi-may-choi"}
CHANGES, SUMMARY = [], []


def req(url, data=None):
    body = json.dumps(data).encode() if data is not None else None
    h = dict(UA, **({"Content-Type": "application/json"} if body else {}))
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h), timeout=60) as r:
        return json.load(r)


def all_jars():
    out = []
    for d in sorted(set(DIRS.values())):
        if os.path.isdir(d):
            out += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".jar")]
    return out


def installed_projects():
    """project_id của các mod đang có (tra theo mã SHA1 của file trên Modrinth)."""
    hashes = {}
    for p in all_jars():
        hashes[hashlib.sha1(open(p, "rb").read()).hexdigest()] = p
    found = req(f"{API}/version_files", {"hashes": list(hashes), "algorithm": "sha1"}) if hashes else {}
    return {v["project_id"]: hashes[h] for h, v in found.items()}


def slug_from(text):
    text = text.strip()
    if "curseforge.com" in text:
        sys.exit("Link CurseForge không tự tải được (CurseForge chặn tải tự động). "
                 "Hãy tải file .jar bản NeoForge 1.21.1 về rồi upload vào thư mục server-mods trên GitHub (xem HUONG-DAN-MOD.md).")
    m = re.search(r"modrinth\.com/(?:mod|plugin|datapack|project)/([^/?#\s]+)", text)
    return m.group(1) if m else text


def side_of(project):
    c, s = project.get("client_side"), project.get("server_side")
    if s == "unsupported" or (c == "required" and s == "optional"):
        return "client"   # chỉ cần ở máy người chơi
    if c == "unsupported" or (s == "required" and c == "optional"):
        return "server"   # chỉ cần ở server
    return "both"


def install(ref, present, depth=0, seen=None):
    seen = seen if seen is not None else set()
    p = req(f"{API}/project/{urllib.parse.quote(ref)}")
    if p["id"] in seen:
        return
    seen.add(p["id"])
    link = f"https://modrinth.com/mod/{p['slug']}"
    if p["id"] in present:
        if depth == 0:
            SUMMARY.append(f"- **{p['title']}** đã có sẵn trên server ({present[p['id']]}), bỏ qua")
        return
    q = urllib.parse.urlencode({"loaders": json.dumps([LOADER]), "game_versions": json.dumps([MC])})
    versions = req(f"{API}/project/{p['id']}/version?{q}")
    if not versions:
        sys.exit(f"\"{p['title']}\" không có bản NeoForge {MC} trên Modrinth ({link}).")
    v = next((x for x in versions if x["version_type"] == "release"), versions[0])
    f = next((x for x in v["files"] if x.get("primary")), v["files"][0])
    side = side_of(p)
    dest = os.path.join(DIRS[side], f["filename"])
    os.makedirs(DIRS[side], exist_ok=True)
    urllib.request.urlretrieve(f["url"], dest)
    if hashlib.sha1(open(dest, "rb").read()).hexdigest() != f["hashes"]["sha1"]:
        sys.exit(f"File tải về bị lỗi: {f['filename']}")
    CHANGES.append("+ " + dest)
    where = {"both": "server + máy người chơi", "server": "chỉ server", "client": "chỉ máy người chơi"}[side]
    SUMMARY.append(f"- Thêm **{p['title']}** {v['version_number']} ({where}{', thư viện bắt buộc' if depth else ''}): {link}")
    for d in v["dependencies"]:
        if d["dependency_type"] == "required" and d.get("project_id"):
            install(d["project_id"], present, depth + 1, seen)
        elif d["dependency_type"] == "incompatible" and d.get("project_id") in present:
            sys.exit(f"\"{p['title']}\" xung đột với mod đang có: {present[d['project_id']]}")


def remove(name):
    key = re.sub(r"[\s_\-.]", "", name.lower())
    hits = [p for p in all_jars() if key and key in re.sub(r"[\s_\-.]", "", os.path.basename(p).lower())]
    if not hits:
        sys.exit(f"Không thấy mod nào có tên chứa \"{name}\". Chạy lại với Hành động = danh_sach để xem tên các mod.")
    if len(hits) > 1:
        sys.exit("Có nhiều mod khớp, hãy ghi tên cụ thể hơn:\n" + "\n".join("  " + h for h in hits))
    os.remove(hits[0])
    CHANGES.append("- " + hits[0])
    SUMMARY.append(f"- Gỡ **{os.path.basename(hits[0])}**")


def main():
    act = sys.argv[1]
    arg = " ".join(sys.argv[2:]).strip()
    if act == "danh_sach":
        jars = all_jars()
        SUMMARY.append(f"### Danh sách mod ({len(jars)} file)")
        SUMMARY.append("Thư mục `server-mods` = server + người chơi, `chi-server` = chỉ server, `chi-may-choi` = chỉ máy người chơi.\n")
        SUMMARY.extend(f"- `{j}`" for j in jars)
    elif act == "them":
        if not arg:
            sys.exit("Hãy ghi tên hoặc link mod trên Modrinth vào ô \"Mod\".")
        present = installed_projects()
        for part in [x for x in re.split(r"[,\n]+", arg) if x.strip()]:
            install(slug_from(part), present)
        if not CHANGES:
            sys.exit("Không có mod nào mới để thêm:\n" + "\n".join(SUMMARY))
    elif act == "go":
        if not arg:
            sys.exit("Hãy ghi tên file mod cần gỡ vào ô \"Mod\".")
        for part in [x for x in re.split(r"[,\n]+", arg) if x.strip()]:
            remove(part.strip())
    open("/tmp/mod-changes.txt", "w").write("\n".join(CHANGES) + ("\n" if CHANGES else ""))
    open("/tmp/mod-summary.md", "w").write("\n".join(SUMMARY) + "\n")
    print("\n".join(SUMMARY))


if __name__ == "__main__":
    main()
