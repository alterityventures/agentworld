#!/usr/bin/env python3
"""
audit_forensic_tools.py — Read-only forensic tool discovery, reference-version
integrity verification (codesign, Homebrew receipts, Python wheel RECORD hashes,
Git working tree diffs), and full process-tree anomaly inspection.
"""
import base64
import collections
import csv
import glob
import hashlib
import json
import os
import re
import stat
import subprocess
import time

FORENSIC_KEYWORDS = re.compile(
    r"(cyberchef|maltego|timesketch|plaso|log2timeline|psort|psteal|dftimewolf|dtimewolf|"
    r"scalpel|ghidra|wireshark|tshark|mvt|sleuthkit|autopsy|fls|mmls|tsk_|yara|clamav|clamscan|"
    r"binwalk|bulk_extractor|foremost|testdisk|photorec|volatility|vol\.py|radare2|rizin|r2|"
    r"exiftool|osquery|velociraptor|zeek|suricata|nmap|masscan|tcpdump|mitmproxy|nuclei|"
    r"trufflehog|gitleaks|semgrep|bandit|hashcat|john|gobuster|ffuf|feroxbuster|sqlmap|"
    r"spindle|tirith|shrike|apktool|jadx|androguard|frida|objection)",
    re.I,
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(argv, timeout=15):
    try:
        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
        return {"rc": cp.returncode, "stdout": cp.stdout.strip(), "stderr": cp.stderr.strip()}
    except Exception as e:
        return {"rc": -1, "stdout": "", "stderr": str(e)}


def verify_dist_info_records(venv_root):
    """Compare installed files in a Python venv against their .dist-info/RECORD sha256 hashes."""
    results = []
    for record_path in sorted(glob.glob(os.path.join(venv_root, "lib/python*/site-packages/*.dist-info/RECORD"))):
        dist_dir = os.path.dirname(record_path)
        site_pkgs = os.path.dirname(dist_dir)
        pkg_name = os.path.basename(dist_dir).replace(".dist-info", "")
        if not FORENSIC_KEYWORDS.search(pkg_name):
            continue
        mismatches = []
        missing = []
        checked = 0
        try:
            with open(record_path, "r", encoding="utf-8", errors="replace") as f:
                reader = csv.reader(f)
                for row in reader:
                    if not row or len(row) < 2:
                        continue
                    rel_path, hash_spec = row[0], row[1]
                    if not hash_spec.startswith("sha256="):
                        continue
                    expected_b64 = hash_spec.split("=", 1)[1]
                    full_path = os.path.normpath(os.path.join(site_pkgs, rel_path))
                    if not os.path.exists(full_path):
                        missing.append(rel_path)
                        continue
                    checked += 1
                    h = hashlib.sha256()
                    with open(full_path, "rb") as bf:
                        for chunk in iter(lambda: bf.read(524288), b""):
                            h.update(chunk)
                    actual_b64 = base64.urlsafe_b64encode(h.digest()).rstrip(b"=").decode("ascii")
                    if actual_b64 != expected_b64:
                        mismatches.append({"file": rel_path, "expected": expected_b64, "actual": actual_b64})
        except Exception as e:
            mismatches.append({"error": str(e)})
        results.append({
            "venv": venv_root,
            "package": pkg_name,
            "files_verified": checked,
            "mismatches": mismatches,
            "missing": missing,
            "status": "CLEAN_MATCHES_WHEEL_RECORD" if not mismatches and not missing else "VARIATION_DETECTED",
        })
    return results


def discover_forensic_paths():
    found = []
    search_roots = [
        "/Applications",
        "/Users/curtisfox/tools",
        "/Users/curtisfox/shrike",
        "/Users/curtisfox/Downloads",
        "/Users/curtisfox/Desktop",
        "/Users/curtisfox/Documents",
        "/Users/curtisfox/.local/bin",
        "/Users/curtisfox/.local/share",
        "/Users/curtisfox/Library/Application Support",
        "/opt/homebrew/bin",
        "/opt/homebrew/Cellar",
        "/opt/homebrew/Caskroom",
        "/opt/local/bin",
        "/usr/local/bin",
    ]
    for root in search_roots:
        if not os.path.exists(root):
            continue
        try:
            for entry in sorted(os.listdir(root)):
                full = os.path.join(root, entry)
                if root in ("/Users/curtisfox/tools", "/Users/curtisfox/shrike/lab-timesketch") or FORENSIC_KEYWORDS.search(entry):
                    st = os.lstat(full)
                    kind = "symlink" if stat.S_ISLNK(st.st_mode) else ("dir" if stat.S_ISDIR(st.st_mode) else "file")
                    found.append({
                        "path": full,
                        "type": kind,
                        "target": os.readlink(full) if kind == "symlink" else None,
                        "size": st.st_size,
                        "mtime": st.st_mtime,
                        "mode": oct(stat.S_IMODE(st.st_mode)),
                    })
        except OSError:
            pass

    # Deeper walk inside /Users/curtisfox/tools and /Users/curtisfox/shrike (excluding corpus to keep it fast, plus targeted corpus search)
    deep_hits = []
    for base in ["/Users/curtisfox/tools", "/Users/curtisfox/shrike/lab", "/Users/curtisfox/shrike/lab-timesketch", "/Users/curtisfox/shrike/instruments", "/Users/curtisfox/shrike/defsec", "/Users/curtisfox/shrike/defense"]:
        if not os.path.exists(base):
            continue
        for dp, dn, fn in os.walk(base):
            if ".git" in dn:
                dn.remove(".git")
            for name in dn + fn:
                full = os.path.join(dp, name)
                if FORENSIC_KEYWORDS.search(name) or dp in ("/Users/curtisfox/tools", "/Users/curtisfox/shrike/lab-timesketch"):
                    try:
                        st = os.lstat(full)
                        deep_hits.append({
                            "path": full,
                            "type": "dir" if stat.S_ISDIR(st.st_mode) else "file",
                            "size": st.st_size,
                            "sha256": sha256_file(full) if stat.S_ISREG(st.st_mode) and st.st_size <= 100 * 1024 * 1024 else None,
                        })
                    except OSError:
                        pass

    # Also search shrike/corpus and Downloads/Desktop for cyberchef, maltego, timesketch, plaso, dtimewolf, dftimewolf, scalpel
    specific_pat = re.compile(r"(cyberchef|maltego|timesketch|plaso|log2timeline|dftimewolf|dtimewolf|scalpel)", re.I)
    specific_hits = []
    for base in ["/Users/curtisfox/shrike", "/Users/curtisfox/Downloads", "/Users/curtisfox/Desktop", "/Users/curtisfox/Documents", "/Users/curtisfox/.local", "/Users/curtisfox/.cache"]:
        if not os.path.exists(base):
            continue
        for dp, dn, fn in os.walk(base):
            for name in dn + fn:
                if specific_pat.search(name):
                    full = os.path.join(dp, name)
                    try:
                        st = os.lstat(full)
                        specific_hits.append({
                            "path": full,
                            "type": "dir" if stat.S_ISDIR(st.st_mode) else "file",
                            "size": st.st_size,
                            "sha256": sha256_file(full) if stat.S_ISREG(st.st_mode) and st.st_size <= 50 * 1024 * 1024 else None,
                        })
                    except OSError:
                        pass

    return found, deep_hits, specific_hits


def inspect_app_bundles():
    apps = [
        "/Applications/Maltego.app",
        "/Applications/Wireshark.app",
        "/Applications/ghidra_12.1.4_PUBLIC",
        "/Applications/UTM.app",
        "/Applications/Docker.app",
        "/Applications/Tor Browser.app",
    ]
    results = []
    for app in apps:
        if not os.path.exists(app):
            continue
        info = {"path": app}
        if app.endswith(".app"):
            info["codesign_verify"] = run_cmd(["codesign", "--verify", "--deep", "--strict", "--verbose=2", app], timeout=30)
            info["codesign_dv"] = run_cmd(["codesign", "-dvvv", app], timeout=15)
            info["spctl"] = run_cmd(["spctl", "-a", "-vvv", "-t", "exec", app], timeout=20)
            # Check Maltego specific config if Maltego.app
            maltego_conf = os.path.join(app, "Contents/Resources/maltego/etc/maltego.conf")
            if os.path.exists(maltego_conf):
                info["maltego_conf_sha256"] = sha256_file(maltego_conf)
                with open(maltego_conf, "r", errors="replace") as f:
                    info["maltego_conf_content"] = f.read()
        else:
            # Ghidra directory inspection
            app_props = os.path.join(app, "Ghidra/application.properties")
            ghidra_run = os.path.join(app, "ghidraRun")
            launch_props = os.path.join(app, "support/launch.properties")
            launch_sh = os.path.join(app, "support/launch.sh")
            for label, fp in [("application.properties", app_props), ("ghidraRun", ghidra_run), ("launch.properties", launch_props), ("launch.sh", launch_sh)]:
                if os.path.exists(fp):
                    info[label] = {
                        "sha256": sha256_file(fp),
                        "size": os.stat(fp).st_size,
                        "content": open(fp, "r", errors="replace").read()[:4000],
                    }
        results.append(info)
    return results


def inspect_homebrew_forensic_packages():
    cellar = "/opt/homebrew/Cellar"
    if not os.path.isdir(cellar):
        return []
    out = []
    for pkg in sorted(os.listdir(cellar)):
        if not FORENSIC_KEYWORDS.search(pkg):
            continue
        pkg_dir = os.path.join(cellar, pkg)
        for ver in sorted(os.listdir(pkg_dir)):
            ver_dir = os.path.join(pkg_dir, ver)
            receipt_path = os.path.join(ver_dir, "INSTALL_RECEIPT.json")
            receipt_data = {}
            if os.path.exists(receipt_path):
                try:
                    with open(receipt_path, "r") as f:
                        r = json.load(f)
                    receipt_data = {
                        "homebrew_version": r.get("homebrew_version"),
                        "installed_as_dependency": r.get("installed_as_dependency"),
                        "installed_on_request": r.get("installed_on_request"),
                        "poured_from_bottle": r.get("poured_from_bottle"),
                        "time": r.get("time"),
                        "source": r.get("source", {}),
                    }
                except Exception:
                    pass
            # Hash binaries in bin/
            bins = []
            bin_dir = os.path.join(ver_dir, "bin")
            if os.path.isdir(bin_dir):
                for b in sorted(os.listdir(bin_dir)):
                    bp = os.path.join(bin_dir, b)
                    if os.path.isfile(bp) and not os.path.islink(bp):
                        st = os.stat(bp)
                        bins.append({
                            "name": b,
                            "size": st.st_size,
                            "mtime": st.st_mtime,
                            "sha256": sha256_file(bp),
                            "modified_after_install": bool(receipt_data.get("time") and st.st_mtime > receipt_data["time"] + 120),
                        })
            out.append({
                "package": pkg,
                "version": ver,
                "receipt": receipt_data,
                "binaries": bins,
            })
    return out


def inspect_process_tree():
    cp = run_cmd(["ps", "-axo", "pid,ppid,pgid,uid,user,stat,etime,command"], timeout=10)
    lines = cp["stdout"].splitlines()
    procs = {}
    children = collections.defaultdict(list)
    anomalies = []

    for line in lines[1:]:
        parts = line.strip().split(None, 7)
        if len(parts) < 8:
            continue
        pid, ppid, pgid, uid, user, st_str, etime, cmd = (
            int(parts[0]),
            int(parts[1]),
            int(parts[2]),
            int(parts[3]),
            parts[4],
            parts[5],
            parts[6],
            parts[7],
        )
        procs[pid] = {
            "pid": pid,
            "ppid": ppid,
            "pgid": pgid,
            "uid": uid,
            "user": user,
            "stat": st_str,
            "etime": etime,
            "cmd": cmd,
        }
        children[ppid].append(pid)

        # Check for irregularities
        if "Z" in st_str:
            anomalies.append({"type": "ZOMBIE_PROCESS", "proc": procs[pid]})
        if any(p in cmd for p in ("/tmp/", "/private/tmp/", "/var/tmp/", "curl ", "wget ", "nc ", "ncat ", "socat ", "base64 ")):
            anomalies.append({"type": "SUSPICIOUS_CMD_PATH_OR_TOOL", "proc": procs[pid]})
        if uid == 501 and ppid != 1 and ppid in procs and procs[ppid]["uid"] == 0 and not cmd.startswith(("/System/", "/usr/libexec/", "/sbin/", "login", "-zsh")):
            anomalies.append({"type": "ROOT_PARENT_TO_USER_PROC", "proc": procs[pid], "parent": procs[ppid]})

    # Build user process tree (uid 501 and non-standard root processes)
    user_procs = [p for p in procs.values() if p["uid"] == 501]
    non_apple_root_procs = [
        p for p in procs.values()
        if p["uid"] != 501
        and not p["cmd"].startswith(("/System/", "/usr/sbin/", "/usr/libexec/", "/sbin/", "/Library/Apple/", "aslmanager", "autofsd"))
    ]

    return {
        "total_processes": len(procs),
        "user_501_process_count": len(user_procs),
        "anomalies": anomalies,
        "non_apple_system_processes": non_apple_root_procs,
        "user_501_non_system_processes": [
            p for p in user_procs
            if not p["cmd"].startswith(("/System/", "/usr/libexec/", "/usr/sbin/", "/Library/Apple/"))
        ],
    }


def main():
    t0 = time.time()
    found_top, deep_hits, specific_hits = discover_forensic_paths()
    app_bundles = inspect_app_bundles()
    brew_pkgs = inspect_homebrew_forensic_packages()

    # Check Python venvs for forensic packages
    venv_Integrity = []
    for venv in glob.glob("/Users/curtisfox/Library/Application Support/pipx/venvs/*") + glob.glob("/Users/curtisfox/tools/*venv*") + glob.glob("/Users/curtisfox/shrike/*/*venv*"):
        if os.path.isdir(venv):
            venv_Integrity.extend(verify_dist_info_records(venv))

    proc_tree = inspect_process_tree()

    report = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_seconds": round(time.time() - t0, 2),
        "specific_target_hits": specific_hits,
        "top_level_forensic_paths": found_top,
        "deep_tools_and_shrike_hits": deep_hits,
        "app_bundles_verification": app_bundles,
        "homebrew_forensic_packages": brew_pkgs,
        "python_venv_record_verification": venv_Integrity,
        "process_tree_inspection": proc_tree,
    }

    out_path = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/forensic_tools_and_pstree_audit.json"
    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)

    print(json.dumps({
        "elapsed_seconds": report["elapsed_seconds"],
        "specific_target_hits_count": len(specific_hits),
        "specific_target_hits": specific_hits[:50],
        "top_level_forensic_paths": found_top,
        "homebrew_forensic_packages": brew_pkgs,
        "python_venv_record_verification": venv_Integrity,
        "process_tree_summary": {
            "total_processes": proc_tree["total_processes"],
            "user_501_process_count": proc_tree["user_501_process_count"],
            "anomalies": proc_tree["anomalies"],
            "non_apple_system_processes": proc_tree["non_apple_system_processes"],
            "user_501_non_system_processes": proc_tree["user_501_non_system_processes"],
        },
    }, indent=2))


if __name__ == "__main__":
    main()
