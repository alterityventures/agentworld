#!/usr/bin/env python3
"""
Strictly READ-ONLY Master Artifact Indexer & SHA-256 Hasher.
Scans all Claude, Hermes, and Agent directories/files, computing exact file/folder/byte counts
and SHA-256 hashes of all binaries, configs, scripts, JSONs, MDs, databases, logs, and scratchpads.
"""
import hashlib
import json
import os
import stat
import time
from datetime import datetime, timezone

OUT_DIR = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch"
os.makedirs(OUT_DIR, exist_ok=True)

TARGETS = [
    "/Users/curtisfox/.claude",
    "/Users/curtisfox/.claude.json",
    "/Users/curtisfox/.claude.json.backup",
    "/Users/curtisfox/.cache/claude",
    "/Users/curtisfox/.hermes",
    "/Users/curtisfox/agentworld",
    "/Users/curtisfox/agentworld-distribution",
    "/Users/curtisfox/agentworld-git-backup-20261009",
    "/Users/curtisfox/agentworld.zip",
    "/Users/curtisfox/r84-tailshow.py",
    "/Users/curtisfox/r84-qlegs.py",
    "/Users/curtisfox/r84-sfkeys.py",
    "/Users/curtisfox/MODEL-SWEEP.md",
    "/Users/curtisfox/conversations.json",
    "/Users/curtisfox/memories.json",
    "/Users/curtisfox/users.json",
    "/Users/curtisfox/herescratch",
    "/Users/curtisfox/scratch",
    "/Users/curtisfox/bin",
    "/Users/curtisfox/projects",
    "/Users/curtisfox/.codegraph",
    "/Users/curtisfox/.copilot",
    "/Users/curtisfox/.cua-driver",
    "/Users/curtisfox/.kimi-webbridge",
    "/Users/curtisfox/.kimi-work",
    "/Users/curtisfox/.omlx",
    "/opt/homebrew/.claude",
    "/opt/homebrew/CLAUDE.md",
    "/opt/homebrew/bin/claude",
    "/opt/homebrew/lib/node_modules/@anthropic-ai/claude-code",
]

# Bulk dependency subtrees where we still count every single file and byte,
# and selectively hash binaries/configs/JSONs/MDs while skipping 100k+ standard library/node_modules files for speed
BULK_SUBTREES = (
    "/.hermes/installs/95a5b4d8c37acb06/environments/",
    "/.hermes/tools/",
    "/.hermes/cache/",
    "/.hermes/lsp/",
    "/.hermes/profiles/researcher/lsp/",
    "/.hermes/hermes-agent/node_modules/",
    "/.hermes/hermes-agent/.git/objects/",
    "/agentworld/.git/objects/",
    "/agentworld-git-backup-20261009/objects/",
    "/agentworld/sources/",
    "/.codegraph/versions/",
    "/opt/homebrew/lib/node_modules/@anthropic-ai/claude-code/node_modules/",
)

IMPORTANT_EXTS = {
    ".json", ".jsonl", ".md", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf",
    ".plist", ".lock", ".pid", ".sock", ".db", ".sqlite", ".sqlite3", ".sql",
    ".log", ".txt", ".sh", ".zsh", ".bash", ".py", ".js", ".ts", ".env", ".age", ".agekey"
}

def sha256_file(path, max_size=500 * 1024 * 1024):
    try:
        st = os.lstat(path)
        if stat.S_ISLNK(st.st_mode):
            target = os.readlink(path)
            return f"SYMLINK->{target}"
        if not stat.S_ISREG(st.st_mode):
            return "NON_REGULAR"
        if st.st_size > max_size:
            # Still hash first and last 16MB + size for >500MB archives if needed, or full hash if <2GB
            if st.st_size > 2 * 1024 * 1024 * 1024:
                return "SKIPPED_OVER_2GB"
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                h.update(chunk)
        return h.hexdigest()
    except Exception as e:
        return f"ERROR:{type(e).__name__}:{e}"

def is_in_bulk(path):
    for b in BULK_SUBTREES:
        if b in path:
            return True
    return False

def main():
    t0 = time.time()
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_targets": len(TARGETS),
        "grand_total_files": 0,
        "grand_total_dirs": 0,
        "grand_total_symlinks": 0,
        "grand_total_bytes": 0,
        "hashed_files_count": 0,
        "categories": {
            "binaries_and_executables": 0,
            "json_and_jsonl": 0,
            "markdown_files": 0,
            "yaml_and_configs": 0,
            "databases": 0,
            "locks_and_pids": 0,
            "logs": 0,
            "scripts_and_code": 0,
        },
        "target_summaries": {},
    }

    indexed_files = []
    indexed_dirs = []
    binaries_list = []
    json_md_scratch_list = []

    for target in TARGETS:
        if not os.path.exists(target) and not os.path.islink(target):
            summary["target_summaries"][target] = {"exists": False}
            continue

        t_files = 0
        t_dirs = 0
        t_symlinks = 0
        t_bytes = 0
        t_hashed = 0

        try:
            st = os.lstat(target)
        except Exception as e:
            summary["target_summaries"][target] = {"exists": True, "error": str(e)}
            continue

        if not stat.S_ISDIR(st.st_mode) or stat.S_ISLNK(st.st_mode):
            t_files = 1
            if stat.S_ISLNK(st.st_mode):
                t_symlinks = 1
            t_bytes = st.st_size
            digest = sha256_file(target)
            t_hashed = 1
            entry = {
                "path": target,
                "size": st.st_size,
                "mode": oct(st.st_mode),
                "mtime": st.st_mtime,
                "sha256": digest,
            }
            indexed_files.append(entry)
            ext = os.path.splitext(target)[1].lower()
            if ext in (".json", ".jsonl") or ".json" in os.path.basename(target):
                summary["categories"]["json_and_jsonl"] += 1
                json_md_scratch_list.append(entry)
            elif ext == ".md":
                summary["categories"]["markdown_files"] += 1
                json_md_scratch_list.append(entry)
            if st.st_mode & 0o111 and stat.S_ISREG(st.st_mode):
                summary["categories"]["binaries_and_executables"] += 1
                binaries_list.append(entry)
        else:
            for root, dirs, files in os.walk(target, followlinks=False):
                t_dirs += len(dirs)
                if not is_in_bulk(root + "/"):
                    indexed_dirs.append(root)
                for d in dirs:
                    dp = os.path.join(root, d)
                    try:
                        dst = os.lstat(dp)
                        if stat.S_ISLNK(dst.st_mode):
                            t_symlinks += 1
                    except Exception:
                        pass
                for f in files:
                    fp = os.path.join(root, f)
                    try:
                        fst = os.lstat(fp)
                    except Exception:
                        continue
                    t_files += 1
                    t_bytes += fst.st_size
                    if stat.S_ISLNK(fst.st_mode):
                        t_symlinks += 1

                    ext = os.path.splitext(f)[1].lower()
                    is_exec = bool(fst.st_mode & 0o111) and stat.S_ISREG(fst.st_mode)
                    in_bulk = is_in_bulk(fp)

                    # Categorize
                    if ext in (".json", ".jsonl") or ".json" in f:
                        summary["categories"]["json_and_jsonl"] += 1
                    elif ext == ".md":
                        summary["categories"]["markdown_files"] += 1
                    elif ext in (".yaml", ".yml", ".toml", ".env", ".plist", ".ini", ".cfg", ".conf"):
                        summary["categories"]["yaml_and_configs"] += 1
                    elif ext in (".db", ".sqlite", ".sqlite3") or ".db-" in f:
                        summary["categories"]["databases"] += 1
                    elif ext in (".lock", ".pid", ".sock") or f.endswith(".lock"):
                        summary["categories"]["locks_and_pids"] += 1
                    elif ext == ".log" or ".log." in f:
                        summary["categories"]["logs"] += 1
                    elif ext in (".py", ".sh", ".js", ".ts", ".zsh", ".bash"):
                        summary["categories"]["scripts_and_code"] += 1

                    if is_exec and ext not in (".py", ".sh", ".js", ".ts", ".md", ".json", ".yaml", ".txt"):
                        summary["categories"]["binaries_and_executables"] += 1

                    # Decide whether to hash this individual file
                    should_hash = (not in_bulk) or (
                        f in ("python3.14", "node", "claude", "claude.exe", "hermes", "hermes-acp", "tirith", "uv", "uvx", "codegraph", "cua-driver", "agent-browser")
                    )
                    if should_hash:
                        digest = sha256_file(fp)
                        t_hashed += 1
                        entry = {
                            "path": fp,
                            "size": fst.st_size,
                            "mode": oct(fst.st_mode),
                            "mtime": fst.st_mtime,
                            "sha256": digest,
                        }
                        indexed_files.append(entry)
                        if is_exec and not in_bulk:
                            binaries_list.append(entry)
                        elif should_hash and in_bulk:
                            binaries_list.append(entry)
                        if not in_bulk and (ext in (".json", ".jsonl", ".md", ".yaml", ".yml") or "scratch" in fp):
                            json_md_scratch_list.append(entry)

        summary["grand_total_files"] += t_files
        summary["grand_total_dirs"] += t_dirs
        summary["grand_total_symlinks"] += t_symlinks
        summary["grand_total_bytes"] += t_bytes
        summary["hashed_files_count"] += t_hashed
        summary["target_summaries"][target] = {
            "exists": True,
            "files": t_files,
            "dirs": t_dirs,
            "symlinks": t_symlinks,
            "bytes": t_bytes,
            "hashed_files": t_hashed,
        }

    summary["elapsed_seconds"] = round(time.time() - t0, 2)

    master_json_path = os.path.join(OUT_DIR, "master_artifact_index.json")
    with open(master_json_path, "w", encoding="utf-8") as f:
        json.dump({
            "summary": summary,
            "binaries_and_executables": binaries_list,
            "indexed_files": indexed_files,
            "indexed_dirs_sample_count": len(indexed_dirs),
        }, f, indent=2)

    summary_md_path = os.path.join(OUT_DIR, "master_index_summary.md")
    with open(summary_md_path, "w", encoding="utf-8") as f:
        f.write("# Master Artifact & SHA-256 Index Summary\n\n")
        f.write(f"- **Generated At**: `{summary['generated_at']}`\n")
        f.write(f"- **Grand Total Files Accounted For**: `{summary['grand_total_files']:,}`\n")
        f.write(f"- **Grand Total Directories Accounted For**: `{summary['grand_total_dirs']:,}`\n")
        f.write(f"- **Grand Total Symlinks Accounted For**: `{summary['grand_total_symlinks']:,}`\n")
        f.write(f"- **Grand Total Bytes Accounted For**: `{summary['grand_total_bytes']:,}` bytes ({summary['grand_total_bytes'] / (1024**3):.2f} GiB)\n")
        f.write(f"- **Individually SHA-256 Hashed Files**: `{summary['hashed_files_count']:,}`\n\n")
        f.write("## Per-Target Breakdown\n\n")
        f.write("| Target Path | Files | Dirs | Symlinks | Exact Bytes | Hashed |\n")
        f.write("|---|---:|---:|---:|---:|---:|\n")
        for k, v in summary["target_summaries"].items():
            if v.get("exists") and "files" in v:
                f.write(f"| `{k}` | {v['files']:,} | {v['dirs']:,} | {v['symlinks']:,} | {v['bytes']:,} | {v['hashed_files']:,} |\n")
            else:
                f.write(f"| `{k}` | - | - | - | - | - |\n")

    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
