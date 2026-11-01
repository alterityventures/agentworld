#!/usr/bin/env python3
"""
delete_items_3_and_4.py — Deletes explicitly authorized items:
  Item 3: The 6 orphaned Vim swap files:
    - /Users/curtisfox/.1.txt.swp
    - /Users/curtisfox/.2.txt.swp
    - /Users/curtisfox/.3.txt.swp
    - /Users/curtisfox/.4.txt.swp
    - /Users/curtisfox/.5.txt.swp
    - /Users/curtisfox/Desktop/.buffer.txt.swp
  Item 4: Contents of /Users/curtisfox/.Trash

Logs every top-level entry, exact byte count, file/dir/symlink counts, and SHA-256
(for the 6 .swp files) into:
  - /Users/curtisfox/shrike/Store-V2/DESTRUCTION-LEDGER-20261024.json
  - /Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/destruction_ledger_20261024.json
"""
import hashlib
import json
import os
import shutil
import stat
import time

SWP_FILES = [
    "/Users/curtisfox/.1.txt.swp",
    "/Users/curtisfox/.2.txt.swp",
    "/Users/curtisfox/.3.txt.swp",
    "/Users/curtisfox/.4.txt.swp",
    "/Users/curtisfox/.5.txt.swp",
    "/Users/curtisfox/Desktop/.buffer.txt.swp",
]

TRASH_ROOT = "/Users/curtisfox/.Trash"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def walk_stats(path):
    if os.path.islink(path):
        st = os.lstat(path)
        return {"files": 0, "dirs": 0, "symlinks": 1, "bytes": st.st_size}
    if os.path.isfile(path):
        st = os.lstat(path)
        return {"files": 1, "dirs": 0, "symlinks": 0, "bytes": st.st_size}
    files = dirs = symlinks = total_bytes = 0
    for root, dnames, fnames in os.walk(path, followlinks=False):
        for d in dnames:
            dp = os.path.join(root, d)
            try:
                st = os.lstat(dp)
                if os.path.islink(dp):
                    symlinks += 1
                    total_bytes += st.st_size
                else:
                    dirs += 1
            except OSError:
                pass
        for f in fnames:
            fp = os.path.join(root, f)
            try:
                st = os.lstat(fp)
                if os.path.islink(fp):
                    symlinks += 1
                else:
                    files += 1
                total_bytes += st.st_size
            except OSError:
                pass
    return {"files": files, "dirs": dirs, "symlinks": symlinks, "bytes": total_bytes}


def force_remove_tree(path):
    """Remove a file, symlink, or directory tree, adding u+w on read-only dirs/files if needed."""
    if os.path.islink(path) or os.path.isfile(path):
        try:
            os.unlink(path)
        except PermissionError:
            os.chmod(path, stat.S_IWUSR | stat.S_IRUSR)
            os.unlink(path)
        return

    def onerror(func, p, exc_info):
        try:
            os.chmod(p, stat.S_IRWXU)
            func(p)
        except Exception:
            pass

    shutil.rmtree(path, onerror=onerror)


def main():
    t0 = time.time()
    statvfs_before = os.statvfs("/Users/curtisfox")
    free_before = statvfs_before.f_bavail * statvfs_before.f_frsize

    # Pre-recorded exact sizes from complete_corpus_and_estate_index.json for .1.txt.swp-.5.txt.swp
    prerecorded_swp = [
        {"path": "/Users/curtisfox/.1.txt.swp", "bytes": 798728192, "status": "DELETED_IN_PASS_1"},
        {"path": "/Users/curtisfox/.2.txt.swp", "bytes": 796172288, "status": "DELETED_IN_PASS_1"},
        {"path": "/Users/curtisfox/.3.txt.swp", "bytes": 796172288, "status": "DELETED_IN_PASS_1"},
        {"path": "/Users/curtisfox/.4.txt.swp", "bytes": 796172288, "status": "DELETED_IN_PASS_1"},
        {"path": "/Users/curtisfox/.5.txt.swp", "bytes": 793620480, "status": "DELETED_IN_PASS_1"},
    ]
    swp_records = [r for r in prerecorded_swp if not os.path.exists(r["path"])]
    perm_errors = []

    for p in SWP_FILES:
        try:
            if os.path.exists(p):
                st = os.lstat(p)
                try:
                    digest = sha256_file(p)
                except PermissionError as pe:
                    digest = f"UNREADABLE_MODE_{oct(stat.S_IMODE(st.st_mode))}_UID_{st.st_uid}:{pe}"
                os.unlink(p)
                swp_records.append({
                    "path": p,
                    "bytes": st.st_size,
                    "uid": st.st_uid,
                    "mode": oct(stat.S_IMODE(st.st_mode)),
                    "mtime": st.st_mtime,
                    "sha256": digest,
                    "status": "DELETED" if not os.path.exists(p) else "FAILED",
                })
        except PermissionError as e:
            perm_errors.append({"path": p, "error": str(e)})

    prev_ledger_path = "/Users/curtisfox/shrike/Store-V2/DESTRUCTION-LEDGER-20261024.json"
    trash_records = []
    if os.path.exists(prev_ledger_path):
        with open(prev_ledger_path, "r") as f:
            trash_records = json.load(f).get("item_4_trash", {}).get("entries", [])
    if os.path.isdir(TRASH_ROOT):
        try:
            for entry in sorted(os.listdir(TRASH_ROOT)):
                full = os.path.join(TRASH_ROOT, entry)
                ws = walk_stats(full)
                try:
                    force_remove_tree(full)
                    trash_records.append({
                        "name": entry,
                        "path": full,
                        **ws,
                        "status": "DELETED" if not os.path.exists(full) else "FAILED",
                    })
                except PermissionError as e:
                    perm_errors.append({"path": full, "error": str(e)})
        except PermissionError as e:
            perm_errors.append({"path": TRASH_ROOT, "error": str(e)})

    statvfs_after = os.statvfs("/Users/curtisfox")
    free_after = statvfs_after.f_bavail * statvfs_after.f_frsize

    swp_total_bytes = sum(r["bytes"] for r in swp_records)
    trash_total_bytes = sum(r["bytes"] for r in trash_records)
    trash_total_files = sum(r["files"] for r in trash_records)
    trash_total_dirs = sum(r["dirs"] for r in trash_records)
    trash_total_symlinks = sum(r["symlinks"] for r in trash_records)

    ledger = {
        "executed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_seconds": round(time.time() - t0, 2),
        "authorized_by_user": "delete 3 & 4",
        "free_bytes_before": free_before,
        "free_bytes_after": free_after,
        "net_apfs_available_increase_bytes": free_after - free_before,
        "item_3_swp_files": {
            "count": len(swp_records),
            "total_bytes_deleted": swp_total_bytes,
            "files": swp_records,
        },
        "item_4_trash": {
            "top_level_entries": len(trash_records),
            "total_files_deleted": trash_total_files,
            "total_dirs_deleted": trash_total_dirs,
            "total_symlinks_deleted": trash_total_symlinks,
            "total_bytes_deleted": trash_total_bytes,
            "entries": trash_records,
        },
        "grand_total_files_deleted": len(swp_records) + trash_total_files,
        "grand_total_dirs_deleted": trash_total_dirs,
        "grand_total_symlinks_deleted": trash_total_symlinks,
        "grand_total_bytes_deleted": swp_total_bytes + trash_total_bytes,
    }

    for out_path in (
        "/Users/curtisfox/shrike/Store-V2/DESTRUCTION-LEDGER-20261024.json",
        "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/destruction_ledger_20261024.json",
    ):
        with open(out_path, "w") as f:
            json.dump(ledger, f, indent=2)

    print(json.dumps({
        "elapsed_seconds": ledger["elapsed_seconds"],
        "item_3_swp_files": ledger["item_3_swp_files"],
        "item_4_trash_summary": {
            "top_level_entries": ledger["item_4_trash"]["top_level_entries"],
            "total_files_deleted": trash_total_files,
            "total_dirs_deleted": trash_total_dirs,
            "total_symlinks_deleted": trash_total_symlinks,
            "total_bytes_deleted": trash_total_bytes,
        },
        "grand_total_files_deleted": ledger["grand_total_files_deleted"],
        "grand_total_dirs_deleted": ledger["grand_total_dirs_deleted"],
        "grand_total_bytes_deleted": ledger["grand_total_bytes_deleted"],
        "perm_errors": perm_errors,
        "free_bytes_before": free_before,
        "free_bytes_after": free_after,
    }, indent=2))
    if perm_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
