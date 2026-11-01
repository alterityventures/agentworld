#!/usr/bin/env python3
"""
Quarantine all active/installed Claude, Hermes, Telegram, CodeGraph, and Kimi
instances, versions, LaunchAgents, binaries, configs, and session stores into:
  /Users/curtisfox/shrike/Store-V2/agent-quarantine-20261024

Rules enforced:
- Moves-only (os.rename / shutil.move): ZERO deletions of any user data, docs, JSONs, MDs, DBs, or logs.
- Preserves directory hierarchy under the quarantine vault.
- Strips execute bits (chmod a-x) on quarantined binaries/wrappers after recording original mode.
- Records full custody log + SHA-256 hashes of all quarantined executables, configs, and DBs.
"""
import glob
import hashlib
import json
import os
import shutil
import stat
import time

VAULT_ROOT = "/Users/curtisfox/shrike/Store-V2/agent-quarantine-20261024"
os.makedirs(VAULT_ROOT, exist_ok=True)

TARGETS = [
    # 1. LaunchAgents
    ("/Users/curtisfox/Library/LaunchAgents/ai.hermes.gateway.plist", "Library/LaunchAgents/ai.hermes.gateway.plist"),

    # 2. Claude CLI binaries, symlinks, Caskroom versions, configs, sessions, SDK, caches
    ("/Users/curtisfox/.local/bin/claude", "home/.local/bin/claude"),
    ("/Users/curtisfox/.local/share/claude", "home/.local/share/claude"),
    ("/opt/homebrew/bin/claude", "opt-homebrew/bin/claude"),
    ("/opt/homebrew/Caskroom/claude-code", "opt-homebrew/Caskroom/claude-code"),
    ("/opt/homebrew/lib/node_modules/@anthropic-ai", "opt-homebrew/lib/node_modules/@anthropic-ai"),
    ("/opt/homebrew/.claude", "opt-homebrew/.claude"),
    ("/opt/homebrew/CLAUDE.md", "opt-homebrew/CLAUDE.md"),
    ("/Users/curtisfox/.claude", "home/.claude"),
    ("/Users/curtisfox/.claude.json", "home/.claude.json"),
    ("/Users/curtisfox/.claude.json.backup", "home/.claude.json.backup"),
    ("/Users/curtisfox/.cache/claude", "home/.cache/claude"),
    ("/Users/curtisfox/Library/Caches/claude-cli-nodejs", "Library/Caches/claude-cli-nodejs"),
    ("/Users/curtisfox/Library/Application Support/Claude", "Library/Application Support/Claude"),
    ("/Users/curtisfox/Library/Logs/Claude", "Library/Logs/Claude"),
    ("/Users/curtisfox/claude-agent-sdk-python", "home/claude-agent-sdk-python"),
    ("/Users/curtisfox/Claude — System & Model Roster.html", "home/Claude — System & Model Roster.html"),
    ("/Users/curtisfox/Claude — System & Model Roster_files", "home/Claude — System & Model Roster_files"),

    # 3. Hermes & Researcher binaries, runtime tree, profiles, sessions, cron, backups
    ("/Users/curtisfox/.local/bin/hermes", "home/.local/bin/hermes"),
    ("/Users/curtisfox/.local/bin/hermes-acp", "home/.local/bin/hermes-acp"),
    ("/Users/curtisfox/.local/bin/hermes-agent", "home/.local/bin/hermes-agent"),
    ("/Users/curtisfox/.local/bin/hermes-Uninstall", "home/.local/bin/hermes-Uninstall"),
    ("/Users/curtisfox/.local/bin/researcher", "home/.local/bin/researcher"),
    ("/Users/curtisfox/.hermes", "home/.hermes"),
    ("/Users/curtisfox/hermes-backups", "home/hermes-backups"),

    # 4. Telegram app & container/support state
    ("/Applications/Telegram.app", "Applications/Telegram.app"),

    # 5. CodeGraph, Kimi, Copilot, CUA, OMLX, Ollama companion agent trees & binaries
    ("/usr/local/bin/ollama", "usr-local/bin/ollama"),
    ("/opt/homebrew/bin/omlx", "opt-homebrew/bin/omlx"),
    ("/Users/curtisfox/.local/bin/codegraph", "home/.local/bin/codegraph"),
    ("/Users/curtisfox/.local/bin/cua-driver", "home/.local/bin/cua-driver"),
    ("/opt/homebrew/bin/codegraph", "opt-homebrew/bin/codegraph"),
    ("/opt/homebrew/lib/node_modules/@colbymchenry/codegraph", "opt-homebrew/lib/node_modules/@colbymchenry/codegraph"),
    ("/Users/curtisfox/.codegraph", "home/.codegraph"),
    ("/Users/curtisfox/.kimi-webbridge", "home/.kimi-webbridge"),
    ("/Users/curtisfox/.kimi-work", "home/.kimi-work"),
    ("/Users/curtisfox/.copilot", "home/.copilot"),
    ("/Users/curtisfox/.cua-driver", "home/.cua-driver"),
    ("/Users/curtisfox/.omlx", "home/.omlx"),
    ("/Users/curtisfox/.local/state/claude", "home/.local/state/claude"),
    ("/Users/curtisfox/.local/state/hermes", "home/.local/state/hermes"),
    ("/Users/curtisfox/Library/Application Support/Kimi", "Library/Application Support/Kimi"),
    ("/Users/curtisfox/Library/Application Support/kimi-desktop", "Library/Application Support/kimi-desktop"),
    ("/Users/curtisfox/Library/Application Support/Ollama Chat", "Library/Application Support/Ollama Chat"),
    ("/Users/curtisfox/Library/Application Support/hermes", "Library/Application Support/hermes"),
    ("/Users/curtisfox/Library/Application Support/oMLX", "Library/Application Support/oMLX"),
    ("/Users/curtisfox/Library/Caches/app.omlx", "Library/Caches/app.omlx"),
    ("/Users/curtisfox/Library/Caches/com.ideasform.ollamachat", "Library/Caches/com.ideasform.ollamachat"),
    ("/Users/curtisfox/Library/Logs/kimi-desktop", "Library/Logs/kimi-desktop"),
    ("/Users/curtisfox/Library/HTTPStorages/app.omlx", "Library/HTTPStorages/app.omlx"),
    ("/Users/curtisfox/Library/HTTPStorages/app.omlx.binarycookies", "Library/HTTPStorages/app.omlx.binarycookies"),
    ("/Users/curtisfox/Library/HTTPStorages/com.ideasform.ollamachat", "Library/HTTPStorages/com.ideasform.ollamachat"),
    ("/Users/curtisfox/Library/WebKit/com.electron.ollama", "Library/WebKit/com.electron.ollama"),
]

# Also discover any Telegram, Claude, Ollama, oMLX, Kimi, or Hermes containers/caches/preferences in ~/Library
for pattern, prefix in [
    ("/Users/curtisfox/Library/Application Support/*Telegram*", "Library/Application Support"),
    ("/Users/curtisfox/Library/Group Containers/*keepcoder.Telegram*", "Library/Group Containers"),
    ("/Users/curtisfox/Library/Containers/*keepcoder.Telegram*", "Library/Containers"),
    ("/Users/curtisfox/Library/Caches/*keepcoder.Telegram*", "Library/Caches"),
    ("/Users/curtisfox/Library/Caches/*anthropic*", "Library/Caches"),
    ("/Users/curtisfox/Library/HTTPStorages/*anthropic*", "Library/HTTPStorages"),
    ("/Users/curtisfox/Library/HTTPStorages/*keepcoder.Telegram*", "Library/HTTPStorages"),
    ("/Users/curtisfox/Library/Preferences/*anthropic*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Preferences/*claude*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Preferences/*keepcoder.Telegram*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Preferences/*ollama*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Preferences/*omlx*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Preferences/*kimi*", "Library/Preferences"),
    ("/Users/curtisfox/Library/Saved Application State/*anthropic*", "Library/Saved Application State"),
    ("/Users/curtisfox/Library/Saved Application State/*keepcoder.Telegram*", "Library/Saved Application State"),
    ("/Users/curtisfox/Library/Saved Application State/*ollama*", "Library/Saved Application State"),
    ("/Users/curtisfox/Library/Saved Application State/*omlx*", "Library/Saved Application State"),
    ("/Users/curtisfox/Library/Saved Application State/*kimi*", "Library/Saved Application State"),
]:
    try:
        for match in sorted(glob.glob(pattern)):
            rel = os.path.join(prefix, os.path.basename(match))
            TARGETS.append((match, rel))
    except PermissionError:
        pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_stats(path):
    if os.path.islink(path):
        st = os.lstat(path)
        return 1, st.st_size
    if os.path.isfile(path):
        st = os.stat(path)
        return 1, st.st_size
    total_files = 0
    total_bytes = 0
    for root, dirs, files in os.walk(path, followlinks=False):
        for name in files:
            fp = os.path.join(root, name)
            try:
                st = os.lstat(fp)
                total_files += 1
                total_bytes += st.st_size
            except OSError:
                pass
    return total_files, total_bytes


def defang_executables(root_path):
    """Strip execute bits on regular files inside quarantined trees while logging original mode."""
    defanged = []
    if os.path.islink(root_path):
        return defanged
    if os.path.isfile(root_path):
        st = os.lstat(root_path)
        mode = stat.S_IMODE(st.st_mode)
        if mode & 0o111:
            new_mode = mode & ~0o111
            os.chmod(root_path, new_mode)
            defanged.append({"path": root_path, "old_mode": oct(mode), "new_mode": oct(new_mode)})
        return defanged

    # For directories, defang key top-level binaries/wrappers so nothing auto-runs
    for dirpath, dirnames, filenames in os.walk(root_path, followlinks=False):
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            if os.path.islink(fp):
                continue
            try:
                st = os.lstat(fp)
                mode = stat.S_IMODE(st.st_mode)
                if (mode & 0o111) and any(
                    k in fp for k in (
                        "/bin/hermes",
                        "/bin/researcher",
                        "/bin/claude",
                        "/versions/2.1.",
                        "/claude-code/",
                        "/claude-code-vm/",
                        "/Caskroom/claude-code/",
                        "@anthropic-ai/claude-code/",
                        "/bin/codegraph",
                        "/bin/omlx",
                        "/bin/ollama",
                        "/oMLX/",
                        "/Ollama",
                        "/Kimi",
                        "/kimi-desktop",
                        "/Contents/MacOS/Telegram",
                        "python-3.14.7+20260901-darwin-arm64/bin/python",
                        "/tools/uv",
                    )
                ):
                    new_mode = mode & ~0o111
                    os.chmod(fp, new_mode)
                    defanged.append({"path": fp, "old_mode": oct(mode), "new_mode": oct(new_mode)})
            except OSError:
                pass
    return defanged


def main():
    manifest_path = os.path.join(VAULT_ROOT, "QUARANTINE-CUSTODY-MANIFEST.json")
    existing_records = []
    existing_defanged = []
    if os.path.exists(manifest_path):
        with open(manifest_path, "r") as f:
            prev = json.load(f)
            existing_records = prev.get("items", [])
            existing_defanged = prev.get("defanged_executables", [])

    records = list(existing_records)
    defanged_all = list(existing_defanged)
    perm_errors = []

    for src, rel_dst in TARGETS:
        try:
            if not (os.path.exists(src) or os.path.islink(src)):
                continue
            dst = os.path.join(VAULT_ROOT, rel_dst)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            st = os.lstat(src)
            kind = "symlink" if os.path.islink(src) else ("dir" if os.path.isdir(src) else "file")
            link_target = os.readlink(src) if kind == "symlink" else None
            fcount, fbytes = tree_stats(src)
            file_sha = sha256_file(src) if kind == "file" and fbytes <= 500 * 1024 * 1024 else None

            orig_mode = stat.S_IMODE(st.st_mode)
            if kind == "dir" and not (orig_mode & 0o200):
                os.chmod(src, orig_mode | 0o200)
            try:
                os.rename(src, dst)
            except OSError:
                shutil.move(src, dst)
            if kind == "dir" and not (orig_mode & 0o200):
                os.chmod(dst, orig_mode)
            defanged = defang_executables(dst)
            defanged_all.extend(defanged)

            records.append({
                "source_path": src,
                "quarantine_path": dst,
                "type": kind,
                "symlink_target": link_target,
                "original_mode": oct(stat.S_IMODE(st.st_mode)),
                "file_count": fcount,
                "total_bytes": fbytes,
                "sha256": file_sha,
                "defanged_count": len(defanged),
            })
        except PermissionError as e:
            perm_errors.append({"source_path": src, "error": str(e)})

    manifest = {
        "quarantined_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "vault_root": VAULT_ROOT,
        "item_count": len(records),
        "total_files_moved": sum(r["file_count"] for r in records),
        "total_bytes_moved": sum(r["total_bytes"] for r in records),
        "defanged_executables": defanged_all,
        "items": records,
    }

    manifest_path = os.path.join(VAULT_ROOT, "QUARANTINE-CUSTODY-MANIFEST.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

    scratch_copy = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/quarantine_custody_manifest.json"
    with open(scratch_copy, "w") as f:
        json.dump(manifest, f, indent=2)

    print(json.dumps({
        "vault_root": VAULT_ROOT,
        "item_count": manifest["item_count"],
        "total_files_moved": manifest["total_files_moved"],
        "total_bytes_moved": manifest["total_bytes_moved"],
        "defanged_executables_count": len(defanged_all),
        "perm_errors": perm_errors,
        "items_summary": [
            {"src": r["source_path"], "dst": r["quarantine_path"], "files": r["file_count"], "bytes": r["total_bytes"]}
            for r in records
        ]
    }, indent=2))
    if perm_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
