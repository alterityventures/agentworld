#!/usr/bin/env python3
import base64
import csv
import hashlib
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path

AUDIT_JSON = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/forensic_tools_and_pstree_audit.json")
OUT_JSON = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/deep_forensic_verification_report.json")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def run_cmd(cmd, cwd=None):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=30)
        return {"rc": r.returncode, "stdout": r.stdout, "stderr": r.stderr}
    except Exception as e:
        return {"rc": -1, "stdout": "", "stderr": str(e)}


def verify_venv_records(venv_root: Path):
    results = []
    for dist_info in sorted(venv_root.glob("lib/python*/site-packages/*.dist-info")):
        pkg_name = dist_info.name[:-10]
        rec_file = dist_info / "RECORD"
        site_pkgs = dist_info.parent
        if not rec_file.exists():
            continue
        mismatches = []
        missing = []
        checked = 0
        try:
            with open(rec_file, "r", encoding="utf-8", errors="replace") as f:
                reader = csv.reader(f)
                for row in reader:
                    if not row or len(row) < 2:
                        continue
                    rel_path, hash_spec = row[0], row[1]
                    if rel_path.endswith(".pyc") or "__pycache__" in rel_path:
                        continue
                    full_p = (site_pkgs / rel_path).resolve()
                    if not full_p.exists():
                        missing.append(rel_path)
                        continue
                    if hash_spec.startswith("sha256="):
                        expected_b64 = hash_spec.split("=", 1)[1]
                        digest = hashlib.sha256(full_p.read_bytes()).digest()
                        actual_b64 = base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")
                        checked += 1
                        if actual_b64 != expected_b64:
                            mismatches.append({
                                "file": rel_path,
                                "expected_b64": expected_b64,
                                "actual_b64": actual_b64,
                                "actual_sha256": digest.hex(),
                            })
        except Exception as e:
            mismatches.append({"error": str(e)})

        if mismatches or missing or any(
            k in pkg_name.lower()
            for k in [
                "plaso", "dfvfs", "dftimewolf", "dfdatetime", "dtfabric",
                "timesketch", "mvt", "yara", "volatility", "capstone",
                "unicorn", "pefile", "LIEF", "r2pipe", "frida", "mitmproxy",
                "scapy", "impacket", "pytsk3", "libbde", "libesedb", "libevtx",
                "libewf", "libfsapfs", "libfsntfs", "libfvde", "libfwnt",
                "libfwsi", "liblnk", "libmsiecf", "libolecf", "libqcow",
                "libregf", "libscca", "libsigscan", "libsmdev", "libsmraw",
                "libvhdi", "libvmdk", "libvshadow", "libvslvm", "artifacts",
                "acstore",
            ]
        ):
            results.append({
                "package": pkg_name,
                "checked_files": checked,
                "mismatches": mismatches,
                "missing": missing,
            })
    return results


def main():
    report = {}

    # 1. Summarize previously generated audit JSON
    if AUDIT_JSON.exists():
        data = json.loads(AUDIT_JSON.read_text(encoding="utf-8"))
        report["prev_audit_keys"] = list(data.keys())
        report["top_level_forensic_paths"] = data.get("top_level_forensic_paths", [])
        report["app_bundles_verification"] = data.get("app_bundles_verification", [])
        report["homebrew_forensic_packages"] = data.get("homebrew_forensic_packages", [])
        report["python_venv_record_verification"] = data.get("python_venv_record_verification", [])
        report["process_tree_prev"] = data.get("process_tree_inspection", {})
        # Filter deep_tools_and_shrike_hits to top directories
        hits = data.get("deep_tools_and_shrike_hits", [])
        report["deep_tools_and_shrike_hits_count"] = len(hits)
        report["deep_tools_and_shrike_hits_sample"] = hits[:200]

    # 2. Enumerate /Users/curtisfox/shrike/lab, /Users/curtisfox/shrike, /Users/curtisfox/tools
    dir_listings = {}
    for d in [
        "/Users/curtisfox/shrike",
        "/Users/curtisfox/shrike/lab",
        "/Users/curtisfox/shrike/defsec",
        "/Users/curtisfox/tools",
        "/Users/curtisfox/Downloads",
    ]:
        p = Path(d)
        if p.exists():
            entries = []
            for child in sorted(p.iterdir()):
                st = child.lstat()
                entries.append({
                    "name": child.name,
                    "is_dir": child.is_dir(),
                    "size": st.st_size,
                    "mtime": st.st_mtime,
                })
            dir_listings[d] = entries
    report["key_directories"] = dir_listings

    # 3. Inspect CyberChef (/Users/curtisfox/shrike/lab/tools-cyberchef)
    cc_dir = Path("/Users/curtisfox/shrike/lab/tools-cyberchef")
    cc_info = {"exists": cc_dir.exists(), "files": []}
    if cc_dir.exists():
        for root, dirs, files in os.walk(cc_dir):
            for f in sorted(files):
                fp = Path(root) / f
                st = fp.lstat()
                entry = {
                    "rel_path": str(fp.relative_to(cc_dir)),
                    "size": st.st_size,
                    "mtime": st.st_mtime,
                    "sha256": sha256_file(fp) if fp.is_file() else None,
                }
                if fp.suffix in (".html", ".js", ".json", ".css", ".md", ".txt") and st.st_size < 5_000_000:
                    txt = fp.read_text(encoding="utf-8", errors="replace")
                    urls = sorted(set(re.findall(r"https?://[^\s\"'<>`]+", txt)))
                    net_apis = sorted(set(re.findall(r"\b(?:fetch|XMLHttpRequest|WebSocket|sendBeacon|eval|Function)\b", txt)))
                    entry["urls_sample"] = urls[:50]
                    entry["url_count"] = len(urls)
                    entry["net_apis"] = net_apis
                    if fp.name == "CyberChef_v11.5.0.html":
                        entry["head_1000"] = txt[:1000]
                        entry["tail_1000"] = txt[-1000:]
                cc_info["files"].append(entry)
    report["cyberchef_inspection"] = cc_info

    # 4. Inspect Timesketch (/Users/curtisfox/shrike/lab-timesketch)
    ts_dir = Path("/Users/curtisfox/shrike/lab-timesketch")
    ts_info = {"exists": ts_dir.exists()}
    if ts_dir.exists():
        ts_info["git_remote"] = run_cmd(["git", "remote", "-v"], cwd=ts_dir)
        ts_info["git_log"] = run_cmd(["git", "log", "-n", "5", "--oneline", "--decorate"], cwd=ts_dir)
        ts_info["git_status"] = run_cmd(["git", "status", "--porcelain", "-uall"], cwd=ts_dir)
        ts_info["git_diff"] = run_cmd(["git", "diff"], cwd=ts_dir)
        ts_info["git_fsck"] = run_cmd(["git", " status"], cwd=ts_dir)
        # Check timesketch.ini if exists
        ini_p = ts_dir / "timesketch.ini"
        if ini_p.exists():
            ts_info["timesketch_ini"] = {
                "size": ini_p.stat().st_size,
                "sha256": sha256_file(ini_p),
                "content": ini_p.read_text(encoding="utf-8", errors="replace")[:4000],
            }
    report["timesketch_inspection"] = ts_info

    # 5. Inspect Plaso & .venv-dfir
    venv_dfir = Path("/Users/curtisfox/shrike/lab/.venv-dfir")
    dfir_info = {"exists": venv_dfir.exists()}
    if venv_dfir.exists():
        dfir_info["record_verification"] = verify_venv_records(venv_dfir)
        bins = []
        for b in sorted((venv_dfir / "bin").iterdir()):
            st = b.lstat()
            bins.append({
                "name": b.name,
                "is_symlink": b.is_symlink(),
                "target": os.readlink(b) if b.is_symlink() else None,
                "size": st.st_size,
                "sha256": sha256_file(b) if b.is_file() and not b.is_symlink() else None,
            })
        dfir_info["bin_entries"] = bins
    report["venv_dfir_inspection"] = dfir_info

    # Check Downloads/plaso-20260512 2
    plaso_dl = Path("/Users/curtisfox/Downloads/plaso-20260512 2")
    plaso_dl_info = {"exists": plaso_dl.exists()}
    if plaso_dl.exists():
        file_count = 0
        total_bytes = 0
        py_files_modified = []
        for root, dirs, files in os.walk(plaso_dl):
            for f in files:
                fp = Path(root) / f
                st = fp.lstat()
                file_count += 1
                total_bytes += st.st_size
        plaso_dl_info["file_count"] = file_count
        plaso_dl_info["total_bytes"] = total_bytes
        pkg_info = plaso_dl / "PKG-INFO"
        if pkg_info.exists():
            plaso_dl_info["pkg_info_sha256"] = sha256_file(pkg_info)
            plaso_dl_info["pkg_info_head"] = pkg_info.read_text(encoding="utf-8", errors="replace")[:1500]
        # Compare overlapping files between Downloads/plaso-20260512 2/plaso and .venv-dfir/lib/python3.12/site-packages/plaso
        venv_plaso = venv_dfir / "lib/python3.12/site-packages/plaso"
        dl_plaso = plaso_dl / "plaso"
        if venv_plaso.exists() and dl_plaso.exists():
            diffs = []
            matched = 0
            for root, dirs, files in os.walk(dl_plaso):
                for f in files:
                    if f.endswith(".pyc"):
                        continue
                    fp_dl = Path(root) / f
                    rel = fp_dl.relative_to(dl_plaso)
                    fp_venv = venv_plaso / rel
                    if fp_venv.exists():
                        h_dl = sha256_file(fp_dl)
                        h_v = sha256_file(fp_venv)
                        if h_dl == h_v:
                            matched += 1
                        else:
                            diffs.append({
                                "rel": str(rel),
                                "dl_sha256": h_dl,
                                "venv_sha256": h_v,
                                "dl_size": fp_dl.stat().st_size,
                                "venv_size": fp_venv.stat().st_size,
                            })
            plaso_dl_info["comparison_with_venv_20260720"] = {
                "identical_files": matched,
                "changed_files_between_20260512_and_20260720_count": len(diffs),
                "changed_files_sample": diffs[:30],
            }
    report["plaso_downloads_inspection"] = plaso_dl_info

    # 6. Inspect dfTimewolf (Downloads/dftimewolf-main vs Downloads/dftimewolf-main.zip)
    dftw_zip = Path("/Users/curtisfox/Downloads/dftimewolf-main.zip")
    dftw_dir = Path("/Users/curtisfox/Downloads/dftimewolf-main")
    dftw_info = {
        "zip_exists": dftw_zip.exists(),
        "dir_exists": dftw_dir.exists(),
    }
    if dftw_zip.exists():
        dftw_info["zip_size"] = dftw_zip.stat().st_size
        dftw_info["zip_sha256"] = sha256_file(dftw_zip)
        if dftw_dir.exists():
            matched = 0
            mismatched = []
            missing_in_dir = []
            zip_members = set()
            with zipfile.ZipFile(dftw_zip, "r") as zf:
                for zi in zf.infolist():
                    if zi.is_dir():
                        continue
                    # zi.filename starts with dftimewolf-main/
                    parts = Path(zi.filename).parts
                    rel = Path(*parts[1:]) if len(parts) > 1 else Path(zi.filename)
                    zip_members.add(str(rel))
                    target_p = dftw_dir / rel
                    if not target_p.exists():
                        missing_in_dir.append(str(rel))
                        continue
                    z_bytes = zf.read(zi.filename)
                    z_hash = hashlib.sha256(z_bytes).hexdigest()
                    d_hash = sha256_file(target_p)
                    if z_hash == d_hash:
                        matched += 1
                    else:
                        mismatched.append({
                            "file": str(rel),
                            "zip_sha256": z_hash,
                            "dir_sha256": d_hash,
                        })
            extra_in_dir = []
            for root, dirs, files in os.walk(dftw_dir):
                for f in files:
                    fp = Path(root) / f
                    rel = str(fp.relative_to(dftw_dir))
                    if rel not in zip_members:
                        extra_in_dir.append({
                            "file": rel,
                            "size": fp.stat().st_size,
                            "sha256": sha256_file(fp),
                        })
            dftw_info["zip_vs_dir_comparison"] = {
                "matched_files": matched,
                "mismatched_files": mismatched,
                "missing_in_dir": missing_in_dir,
                "extra_in_dir": extra_in_dir,
            }
    report["dftimewolf_inspection"] = dftw_info

    # 7. Inspect Scalpel configs & outputs & check for any scalpel binary
    scalpel_configs = [
        "/Users/curtisfox/shrike/corpus/evidence-2026-07-31/14-google-data-nonempty/scalpel-fishwater.conf",
        "/Users/curtisfox/shrike/corpus/c2-2026-08-01/30-workspace-audit/scalpel-fishwater.conf",
    ]
    scalpel_info = {"configs": [], "audit_txt": []}
    for sc in scalpel_configs:
        scp = Path(sc)
        if scp.exists():
            scalpel_info["configs"].append({
                "path": sc,
                "size": scp.stat().st_size,
                "sha256": sha256_file(scp),
                "content": scp.read_text(encoding="utf-8", errors="replace"),
            })
    for aud in [
        "/Users/curtisfox/shrike/corpus/evidence-2026-07-31/16-carving-recovery/scalpel-output/audit.txt",
        "/Users/curtisfox/shrike/corpus/c2-2026-08-01/16-carving-recovery/scalpel-output/audit.txt",
    ]:
        ap = Path(aud)
        if ap.exists():
            scalpel_info["audit_txt"].append({
                "path": aud,
                "size": ap.stat().st_size,
                "sha256": sha256_file(ap),
                "content": ap.read_text(encoding="utf-8", errors="replace")[:3000],
            })
    report["scalpel_inspection"] = scalpel_info

    # 8. Inspect Ghidra (/Users/curtisfox/tools/ghidra_12.1.4_PUBLIC or any ghidra in /Users/curtisfox)
    ghidra_info = []
    for gp in [
        Path("/Users/curtisfox/tools/ghidra_12.1.4_PUBLIC"),
        Path("/Users/curtisfox/shrike/lab/ghidra"),
        Path("/opt/homebrew/Caskroom/ghidra"),
    ]:
        if gp.exists():
            app_prop = gp / "Ghidra/application.properties"
            launch_prop = gp / "support/launch.properties"
            launch_sh = gp / "support/launch.sh"
            ghidra_run = gp / "ghidraRun"
            entry = {
                "path": str(gp),
                "application_properties": app_prop.read_text(encoding="utf-8", errors="replace") if app_prop.exists() else None,
                "launch_properties": launch_prop.read_text(encoding="utf-8", errors="replace") if launch_prop.exists() else None,
                "launch_sh_sha256": sha256_file(launch_sh) if launch_sh.exists() else None,
                "ghidraRun_sha256": sha256_file(ghidra_run) if ghidra_run.exists() else None,
            }
            ghidra_info.append(entry)
    report["ghidra_inspection"] = ghidra_info

    # 9. Check all hidden and non-hidden Python venvs in /Users/curtisfox for forensic packages & RECORD integrity
    all_venvs = []
    for search_base in [
        Path("/Users/curtisfox/shrike"),
        Path("/Users/curtisfox/tools"),
        Path("/Users/curtisfox/.local"),
    ]:
        if not search_base.exists():
            continue
        for root, dirs, files in os.walk(search_base):
            if "pyvenv.cfg" in files:
                vp = Path(root)
                all_venvs.append({
                    "venv_path": str(vp),
                    "pyvenv_cfg": (vp / "pyvenv.cfg").read_text(encoding="utf-8", errors="replace"),
                    "record_check": verify_venv_records(vp),
                })
    report["all_venvs_verification"] = all_venvs

    # 10. Live Process Tree & Anomaly Inspection
    ps_res = run_cmd(["ps", "-axo", "pid,ppid,pgid,sess,uid,user,stat,lstart,etime,command"])
    procs = []
    if ps_res["rc"] == 0:
        lines = ps_res["stdout"].splitlines()
        for line in lines[1:]:
            # pid ppid pgid sess uid user stat lstart(5 tokens: Day Mon DD HH:MM:SS YYYY) etime command
            m = re.match(
                r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\S+)\s+(\S+)\s+([A-Za-z]{3}\s+[A-Za-z]{3}\s+\d+\s+\d+:\d+:\d+\s+\d{4})\s+(\S+)\s+(.*)$",
                line,
            )
            if m:
                procs.append({
                    "pid": int(m.group(1)),
                    "ppid": int(m.group(2)),
                    "pgid": int(m.group(3)),
                    "sess": int(m.group(4)),
                    "uid": int(m.group(5)),
                    "user": m.group(6),
                    "stat": m.group(7),
                    "lstart": m.group(8),
                    "etime": m.group(9),
                    "command": m.group(10),
                })
    by_pid = {p["pid"]: p for p in procs}
    children_map = {}
    for p in procs:
        children_map.setdefault(p["ppid"], []).append(p["pid"])

    # Identify interesting process groups:
    # - All user=curtisfox non-Apple processes
    # - Active backup/copy processes (Finder, desktopservicesd, cp, rsync, ditto, tar, diskimages, fskitd, etc.)
    # - Processes running from /Users/curtisfox, /opt/homebrew, /tmp, /var/folders, /private/tmp
    # - Orphaned user processes (ppid == 1 and uid == 501 and not standard /System/Library or /usr/libexec)
    non_system_procs = []
    orphaned_user_procs = []
    copy_backup_procs = []
    for p in procs:
        cmd = p["command"]
        if any(k in cmd.lower() for k in ["cp ", "rsync", "ditto", "desktopservices", "fileprovider", "cloudd", "backup", "timemachine", "fskit", "diskimages", "usb", "exfat", "apfs"]):
            copy_backup_procs.append(p)
        if not (
            cmd.startswith("/System/")
            or cmd.startswith("/usr/libexec/")
            or cmd.startswith("/usr/sbin/")
            or cmd.startswith("/sbin/")
            or cmd.startswith("/Library/Apple/")
        ):
            non_system_procs.append(p)
        if p["ppid"] == 1 and p["uid"] == 501 and not (
            cmd.startswith("/System/")
            or cmd.startswith("/usr/libexec/")
            or cmd.startswith("/usr/sbin/")
        ):
            orphaned_user_procs.append(p)

    # Check open network sockets via lsof -i -P -n
    lsof_net = run_cmd(["lsof", "-i", "-P", "-n"])
    # Check unlinked open files via lsof +L1
    lsof_unlinked = run_cmd(["lsof", "+L1"])

    report["live_process_tree"] = {
        "total_processes": len(procs),
        "non_system_processes": non_system_procs,
        "orphaned_user_processes": orphaned_user_procs,
        "copy_backup_processes": copy_backup_procs,
        "lsof_network": lsof_net["stdout"].splitlines()[:200],
        "lsof_unlinked": lsof_unlinked["stdout"].splitlines()[:200],
    }

    OUT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_JSON} ({OUT_JSON.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
