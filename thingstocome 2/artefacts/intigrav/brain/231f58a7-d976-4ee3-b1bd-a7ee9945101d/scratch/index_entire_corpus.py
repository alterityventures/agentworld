#!/usr/bin/env python3
"""
index_entire_corpus.py — Full byte-level census and seal index of:
1. /Users/curtisfox/shrike/corpus (all subdirectories, tarballs, and .seal manifests)
2. /Users/curtisfox/shrike/Store-V2 (agent-quarantine-20261024, app-cull-quarantine-20261021, etc.)
3. /Users/curtisfox top-level directories and files (complete home directory byte accounting)
"""
import glob
import hashlib
import json
import os
import time


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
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


def load_seal_for(entry_path):
    seal_dir = entry_path + ".seal"
    if not os.path.isdir(seal_dir):
        return None
    seals = sorted(glob.glob(os.path.join(seal_dir, "seal-*.json")))
    if not seals:
        return None
    latest = seals[-1]
    try:
        with open(latest, "r") as f:
            d = json.load(f)
        return {
            "seal_path": latest,
            "seal_file_sha256": sha256_file(latest),
            "manifest_sha256": d.get("manifest_sha256"),
            "sealed_files": len(d.get("files", [])) if "files" in d else d.get("file_count"),
            "sealed_bytes": d.get("total_bytes"),
        }
    except Exception as e:
        return {"seal_path": latest, "error": str(e)}


def main():
    t0 = time.time()
    corpus_root = "/Users/curtisfox/shrike/corpus"
    corpus_entries = []
    for name in sorted(os.listdir(corpus_root)):
        if name.endswith(".seal") or name == ".DS_Store":
            continue
        full = os.path.join(corpus_root, name)
        st = walk_stats(full)
        seal_info = load_seal_for(full)
        file_sha = sha256_file(full) if os.path.isfile(full) and not os.path.islink(full) else None
        # Also break down second-level subdirectories for large corpus entries (>100 MB)
        sub_breakdown = []
        if os.path.isdir(full) and st["bytes"] >= 100 * 1024 * 1024:
            for sub in sorted(os.listdir(full)):
                if sub == ".DS_Store":
                    continue
                sub_full = os.path.join(full, sub)
                sst = walk_stats(sub_full)
                sub_breakdown.append({
                    "name": sub,
                    "path": sub_full,
                    **sst,
                })
        corpus_entries.append({
            "name": name,
            "path": full,
            "type": "dir" if os.path.isdir(full) else "file",
            **st,
            "sha256": file_sha,
            "seal": seal_info,
            "subdirectories": sub_breakdown,
        })

    store_v2_root = "/Users/curtisfox/shrike/Store-V2"
    store_v2_entries = []
    for name in sorted(os.listdir(store_v2_root)):
        if name.endswith(".seal") or name == ".DS_Store":
            continue
        full = os.path.join(store_v2_root, name)
        st = walk_stats(full)
        seal_info = load_seal_for(full)
        store_v2_entries.append({
            "name": name,
            "path": full,
            **st,
            "seal": seal_info,
        })

    # Also account for top-level /Users/curtisfox items (excluding Library which is large OS state, or summarizing it)
    home_root = "/Users/curtisfox"
    home_entries = []
    for name in sorted(os.listdir(home_root)):
        if name in (".DS_Store", "Library"):
            continue
        full = os.path.join(home_root, name)
        st = walk_stats(full)
        file_sha = None
        if os.path.isfile(full) and not os.path.islink(full) and st["bytes"] <= 200 * 1024 * 1024:
            try:
                file_sha = sha256_file(full)
            except OSError:
                pass
        home_entries.append({
            "name": name,
            "path": full,
            "type": "symlink" if os.path.islink(full) else ("dir" if os.path.isdir(full) else "file"),
            **st,
            "sha256": file_sha,
        })

    report = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_seconds": round(time.time() - t0, 2),
        "corpus_summary": {
            "root": corpus_root,
            "entry_count": len(corpus_entries),
            "total_files": sum(e["files"] for e in corpus_entries),
            "total_dirs": sum(e["dirs"] for e in corpus_entries),
            "total_symlinks": sum(e["symlinks"] for e in corpus_entries),
            "total_bytes": sum(e["bytes"] for e in corpus_entries),
        },
        "store_v2_summary": {
            "root": store_v2_root,
            "entry_count": len(store_v2_entries),
            "total_files": sum(e["files"] for e in store_v2_entries),
            "total_dirs": sum(e["dirs"] for e in store_v2_entries),
            "total_symlinks": sum(e["symlinks"] for e in store_v2_entries),
            "total_bytes": sum(e["bytes"] for e in store_v2_entries),
        },
        "home_summary_excluding_Library": {
            "root": home_root,
            "entry_count": len(home_entries),
            "total_files": sum(e["files"] for e in home_entries),
            "total_dirs": sum(e["dirs"] for e in home_entries),
            "total_symlinks": sum(e["symlinks"] for e in home_entries),
            "total_bytes": sum(e["bytes"] for e in home_entries),
        },
        "corpus_entries": corpus_entries,
        "store_v2_entries": store_v2_entries,
        "home_entries": home_entries,
    }

    out_path = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/complete_corpus_and_estate_index.json"
    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)

    print(json.dumps({
        "elapsed_seconds": report["elapsed_seconds"],
        "corpus_summary": report["corpus_summary"],
        "store_v2_summary": report["store_v2_summary"],
        "home_summary_excluding_Library": report["home_summary_excluding_Library"],
        "corpus_table": [
            {
                "name": e["name"],
                "files": e["files"],
                "dirs": e["dirs"],
                "bytes": e["bytes"],
                "manifest_sha256": e["seal"]["manifest_sha256"] if e["seal"] else e["sha256"],
            }
            for e in corpus_entries
        ],
        "store_v2_table": [
            {
                "name": e["name"],
                "files": e["files"],
                "dirs": e["dirs"],
                "bytes": e["bytes"],
                "manifest_sha256": e["seal"]["manifest_sha256"] if e["seal"] else None,
            }
            for e in store_v2_entries
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
