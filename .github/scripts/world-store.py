#!/usr/bin/env python3
"""Thay world trên main mà luôn giữ lại world vừa bị thay ở nhánh `world-truoc`.

  world-store.py moi        : đưa ./world (vừa tạo) lên main, world cũ sang world-truoc
  world-store.py khoi_phuc  : đổi chỗ world trên main với world trong world-truoc (bấm lần nữa là đổi lại)

Nhánh world-truoc chỉ có 1 commit: thư mục world/ + info.json. DRY_RUN=1: làm hết trừ việc đổi nhánh.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

REPO, TOKEN = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"]
DRY = os.environ.get("DRY_RUN") == "1"
KEEP = "world-truoc"
WHO = {"name": "modslime-bot", "email": "modslime-bot@users.noreply.github.com"}


def api(method, path, body=None, missing_ok=False):
    for attempt in range(5):
        req = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json",
                                              "Content-Type": "application/json", "User-Agent": "modslime-world"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404 and missing_ok:
                return None
            if e.code >= 500 and attempt < 4:
                time.sleep(4 * (attempt + 1))
                continue
            raise SystemExit(f"::error::{method} {path} -> {e.code}: {e.read().decode(errors='replace')[:300]}")


def git(*args, **kw):
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE, text=True, **kw).stdout.strip()


def head(branch):
    r = api("GET", f"/git/ref/heads/{branch}", missing_ok=True)
    return r and r["object"]["sha"]


def entries(commit):
    tree = api("GET", f"/git/commits/{commit}")["tree"]["sha"]
    return tree, {t["path"]: t["sha"] for t in api("GET", f"/git/trees/{tree}")["tree"]}


def snapshot(world_sha, info):
    """Commit không có cha, chỉ gồm world/ + info.json."""
    tree = api("POST", "/git/trees", {"tree": [
        {"path": "world", "mode": "040000", "type": "tree", "sha": world_sha},
        {"path": "info.json", "mode": "100644", "type": "blob", "content": json.dumps(info, ensure_ascii=False)}]})["sha"]
    return api("POST", "/git/commits", {"message": "World trước khi thay", "tree": tree, "parents": [], "author": WHO})["sha"]


def set_keep(commit):
    if head(KEEP):
        api("PATCH", f"/git/refs/heads/{KEEP}", {"sha": commit, "force": True})
    else:
        api("POST", "/git/refs", {"ref": f"refs/heads/{KEEP}", "sha": commit})


def main(mode):
    base = head("main")
    base_tree, cur = entries(base)
    if "world" not in cur and mode == "khoi_phuc":
        raise SystemExit("::error::main không có world")
    old_keep = head(KEEP)
    if mode == "khoi_phuc":
        if not old_keep:
            if DRY:
                print("Chưa có world-truoc, bỏ qua.")
                return
            raise SystemExit("::error::Không có world nào để lấy lại.")
        _, kept = entries(old_keep)
        world_new = kept["world"]
        msg, info = "Lấy lại world trước", {"hanh_dong": "khoi_phuc", "luc": int(time.time())}
    else:
        info = {"hanh_dong": "moi", **json.load(open("/tmp/world-info.json"))}
        msg = f"Tạo world mới (seed {info['seed']}, spawn {info['spawn'] or 'mặc định'})"
        env = {**os.environ, "GIT_INDEX_FILE": "/tmp/world-index"}
        git("add", "-f", "--sparse", "world", env=env)  # index riêng, chỉ có world/
        world_new = git("rev-parse", git("write-tree", env=env) + ":world")

    # Giữ world cũ trước (mới tạo object, chưa đổi nhánh nào)
    keep = snapshot(cur["world"], info) if "world" in cur else None

    if mode == "khoi_phuc":
        tree = api("POST", "/git/trees", {"base_tree": base_tree, "tree": [
            {"path": "world", "mode": "040000", "type": "tree", "sha": world_new}]})["sha"]
        new = api("POST", "/git/commits", {"message": msg, "tree": tree, "parents": [base], "author": WHO})["sha"]
        if not DRY:
            api("PATCH", "/git/refs/heads/main", {"sha": new, "force": False})
    else:
        git("fetch", "-q", "--depth=1", "--filter=blob:none", "origin", base)
        rows = [r for r in git("ls-tree", base).splitlines() if r.split("\t", 1)[1] != "world"]
        rows.append(f"040000 tree {world_new}\tworld")
        tree = git("mktree", "--missing", input="\n".join(rows) + "\n")
        new = git("-c", "user.name=" + WHO["name"], "-c", "user.email=" + WHO["email"], "commit-tree", tree, "-p", base, "-m", msg)
        # Không ép ghi đè: main đổi giữa chừng thì GitHub từ chối và không có gì bị thay đổi
        git("push", "-q", *(["--dry-run"] if DRY else []), "origin", f"{new}:refs/heads/main")
    diff = {k for k in cur if k != "world"}
    print(f"{'(thử) ' if DRY else ''}main {base[:8]} -> {new[:8]}; giữ nguyên {len(diff)} mục khác; world cũ -> {KEEP} {str(keep)[:8]}")
    if keep and not DRY:
        set_keep(keep)


main(sys.argv[1])
