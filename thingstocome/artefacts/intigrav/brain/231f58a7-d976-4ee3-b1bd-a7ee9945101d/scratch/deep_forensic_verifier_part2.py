#!/usr/bin/env python3
import hashlib
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path

OUT_JSON = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/deep_forensic_verification_part2.json")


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


def compare_zip_to_dir(zip_path: Path, dir_path: Path):
    if not zip_path.exists() or not dir_path.exists():
        return {"exists": False}
    matched = 0
    mismatched = []
    missing_in_dir = []
    zip_members = set()
    with zipfile.ZipFile(zip_path, "r") as zf:
        for zi in zf.infolist():
            if zi.is_dir():
                continue
            parts = Path(zi.filename).parts
            rel = Path(*parts[1:]) if len(parts) > 1 else Path(zi.filename)
            zip_members.add(str(rel))
            target_p = dir_path / rel
            if not target_p.exists():
                missing_in_dir.append(str(rel))
                continue
            z_hash = hashlib.sha256(zf.read(zi.filename)).hexdigest()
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
    for root, dirs, files in os.walk(dir_path):
        for f in files:
            fp = Path(root) / f
            rel = str(fp.relative_to(dir_path))
            if rel not in zip_members:
                extra_in_dir.append({
                    "file": rel,
                    "size": fp.stat().st_size,
                    "sha256": sha256_file(fp),
                })
    return {
        "zip_size": zip_path.stat().st_size,
        "zip_sha256": sha256_file(zip_path),
        "matched_files": matched,
        "mismatched_files": mismatched,
        "missing_in_dir": missing_in_dir,
        "extra_in_dir": extra_in_dir,
    }


def compare_two_dirs(dir1: Path, dir2: Path):
    if not dir1.exists() or not dir2.exists():
        return {"exists": False}
    matched = 0
    mismatched = []
    only_in_1 = []
    seen_rel = set()
    for root, dirs, files in os.walk(dir1):
        for f in files:
            fp1 = Path(root) / f
            rel = str(fp1.relative_to(dir1))
            seen_rel.add(rel)
            fp2 = dir2 / rel
            if not fp2.exists():
                only_in_1.append(rel)
                continue
            h1 = sha256_file(fp1)
            h2 = sha256_file(fp2)
            if h1 == h2:
                matched += 1
            else:
                mismatched.append({"file": rel, "dir1_sha256": h1, "dir2_sha256": h2})
    only_in_2 = []
    for root, dirs, files in os.walk(dir2):
        for f in files:
            fp2 = Path(root) / f
            rel = str(fp2.relative_to(dir2))
            if rel not in seen_rel:
                only_in_2.append(rel)
    return {
        "matched_files": matched,
        "mismatched_files": mismatched,
        "only_in_1": only_in_1,
        "only_in_2": only_in_2,
    }


def inspect_git_repo(repo_path: Path):
    if not repo_path.exists():
        return {"exists": False}
    return {
        "path": str(repo_path),
        "remote": run_cmd(["git", "remote", "-v"], cwd=repo_path),
        "log": run_cmd(["git", "log", "-n", "5", "--oneline", "--decorate"], cwd=repo_path),
        "status": run_cmd(["git", "status", "--porcelain"], cwd=repo_path),
        "diff": run_cmd(["git", "diff"], cwd=repo_path),
    }


def main():
    out = {}

    # 1. Git repos for forensic tools
    out["git_repos"] = {
        "shrike_lab_timesketch": inspect_git_repo(Path("/Users/curtisfox/shrike/lab-timesketch")),
        "tools_timesketch_install": inspect_git_repo(Path("/Users/curtisfox/tools/timesketch-install/timesketch")),
        "tools_ALEAPP": inspect_git_repo(Path("/Users/curtisfox/shrike/lab/tools-ALEAPP")),
        "tools_iLEAPP": inspect_git_repo(Path("/Users/curtisfox/shrike/lab/tools-iLEAPP")),
    }

    # 2. Compare deploy_timesketch.sh variants
    deploy_scripts = [
        Path("/Users/curtisfox/tools/deploy_timesketch.sh"),
        Path("/Users/curtisfox/tools/timesketch-install/timesketch/contrib/deploy_timesketch.sh"),
        Path("/Users/curtisfox/shrike/lab-timesketch/contrib/deploy_timesketch.sh"),
    ]
    out["deploy_timesketch_variants"] = []
    for ds in deploy_scripts:
        if ds.exists():
            out["deploy_timesketch_variants"].append({
                "path": str(ds),
                "size": ds.stat().st_size,
                "sha256": sha256_file(ds),
            })
    out["deploy_timesketch_diff"] = run_cmd([
        "diff", "-u",
        "/Users/curtisfox/tools/timesketch-install/timesketch/contrib/deploy_timesketch.sh",
        "/Users/curtisfox/tools/deploy_timesketch.sh",
    ])

    # 3. Compare /Users/curtisfox/tools/dftimewolf-main vs Downloads/dftimewolf-main.zip
    out["tools_dftimewolf_vs_zip"] = compare_zip_to_dir(
        Path("/Users/curtisfox/Downloads/dftimewolf-main.zip"),
        Path("/Users/curtisfox/tools/dftimewolf-main"),
    )

    # 4. Compare /Users/curtisfox/Downloads/androidqf-main vs Downloads/androidqf-main.zip
    out["androidqf_vs_zip"] = compare_zip_to_dir(
        Path("/Users/curtisfox/Downloads/androidqf-main.zip"),
        Path("/Users/curtisfox/Downloads/androidqf-main"),
    )

    # 5. Compare /Users/curtisfox/tools/plaso-20260512 vs /Users/curtisfox/Downloads/plaso-20260512 2
    out["plaso_tools_vs_downloads"] = compare_two_dirs(
        Path("/Users/curtisfox/tools/plaso-20260512"),
        Path("/Users/curtisfox/Downloads/plaso-20260512 2"),
    )

    # 6. Inspect Ghidra 12.1.2_PUBLIC in /Users/curtisfox/tools vs 12.1.4_PUBLIC in /Applications
    ghidra_1212 = Path("/Users/curtisfox/tools/ghidra_12.1.2_PUBLIC")
    if ghidra_1212.exists():
        app_prop = ghidra_1212 / "Ghidra/application.properties"
        launch_prop = ghidra_1212 / "support/launch.properties"
        launch_sh = ghidra_1212 / "support/launch.sh"
        ghidra_run = ghidra_1212 / "ghidraRun"
        out["ghidra_12_1_2_tools"] = {
            "path": str(ghidra_1212),
            "application_properties": app_prop.read_text(encoding="utf-8", errors="replace") if app_prop.exists() else None,
            "application_properties_sha256": sha256_file(app_prop) if app_prop.exists() else None,
            "launch_properties_sha256": sha256_file(launch_prop) if launch_prop.exists() else None,
            "launch_sh_sha256": sha256_file(launch_sh) if launch_sh.exists() else None,
            "ghidraRun_sha256": sha256_file(ghidra_run) if ghidra_run.exists() else None,
        }

    # 7. Inspect pytsk3 _build.py in .venv-dfir
    build_py = Path("/Users/curtisfox/shrike/lab/.venv-dfir/lib/python3.12/site-packages/_build.py")
    if build_py.exists():
        records_with_build_py = []
        for rec in sorted(Path("/Users/curtisfox/shrike/lab/.venv-dfir/lib/python3.12/site-packages").glob("*.dist-info/RECORD")):
            txt = rec.read_text(encoding="utf-8", errors="replace")
            for line in txt.splitlines():
                if line.startswith("_build.py,"):
                    records_with_build_py.append({"dist_info": rec.parent.name, "line": line})
        out["venv_dfir_build_py"] = {
            "size": build_py.stat().st_size,
            "sha256": sha256_file(build_py),
            "content": build_py.read_text(encoding="utf-8", errors="replace"),
            "dist_infos_claiming_build_py": records_with_build_py,
        }

    # 8. Inspect .cache-bfebbb2f84e5/shrike-mirror and shrike/lab/estate_snapshot.py & shrike/defsec/forensics_kit
    es_py = Path("/Users/curtisfox/shrike/lab/estate_snapshot.py")
    if es_py.exists():
        out["estate_snapshot_py"] = {
            "size": es_py.stat().st_size,
            "sha256": sha256_file(es_py),
            "content": es_py.read_text(encoding="utf-8", errors="replace"),
        }
    fkit = Path("/Users/curtisfox/shrike/defsec/forensics_kit")
    if fkit.exists():
        fkit_files = []
        for r, d, files in os.walk(fkit):
            for f in sorted(files):
                fp = Path(r) / f
                fkit_files.append({
                    "rel": str(fp.relative_to(fkit)),
                    "size": fp.stat().st_size,
                    "sha256": sha256_file(fp),
                })
        out["defsec_forensics_kit"] = fkit_files

    # 9. Inspect Maltego userdir / caches & Wireshark plugins
    maltego_support = Path("/Users/curtisfox/Library/Application Support/maltego")
    maltego_cask = Path("/opt/homebrew/Caskroom/maltego")
    out["maltego_extra"] = {
        "app_support_exists": maltego_support.exists(),
        "caskroom_files": [str(p) for p in maltego_cask.rglob("*")] if maltego_cask.exists() else [],
    }
    ws_plugins = []
    for wp in [
        Path("/Applications/Wireshark.app/Contents/PlugIns/wireshark"),
        Path("/Users/curtisfox/.local/lib/wireshark/plugins"),
        Path("/Users/curtisfox/.config/wireshark/plugins"),
    ]:
        if wp.exists():
            for r, d, files in os.walk(wp):
                for f in sorted(files):
                    fp = Path(r) / f
                    ws_plugins.append({
                        "path": str(fp),
                        "size": fp.stat().st_size,
                        "sha256": sha256_file(fp) if fp.is_file() else None,
                    })
    out["wireshark_plugins"] = ws_plugins

    # 10. Clean live process tree inspection
    ps_res = run_cmd(["ps", "-axo", "pid,ppid,pgid,uid,user,stat,etime,command"])
    procs = []
    if ps_res["rc"] == 0:
        for line in ps_res["stdout"].splitlines()[1:]:
            parts = line.strip().split(None, 7)
            if len(parts) == 8:
                procs.append({
                    "pid": int(parts[0]),
                    "ppid": int(parts[1]),
                    "pgid": int(parts[2]),
                    "uid": int(parts[3]),
                    "user": parts[4],
                    "stat": parts[5],
                    "etime": parts[6],
                    "cmd": parts[7],
                })
    copy_procs = [
        p for p in procs
        if any(k in p["cmd"].lower() for k in ["desktopserviceshelper", "fileprovider", "cp ", "rsync", "ditto", "fskit", "diskimages", "exfat", "msdos", "finder", "backupd", "cloudd", "proton"])
    ]
    zombies = [p for p in procs if "Z" in p["stat"]]
    non_apple_all = [
        p for p in procs
        if not (
            p["cmd"].startswith("/System/")
            or p["cmd"].startswith("/usr/libexec/")
            or p["cmd"].startswith("/usr/sbin/")
            or p["cmd"].startswith("/usr/bin/")
            or p["cmd"].startswith("/sbin/")
            or p["cmd"].startswith("/bin/")
            or p["cmd"].startswith("/Library/Apple/")
            or p["cmd"] in ("launchd", "logd", "UserEventAgent", "uninstalld", "fseventsd", "powerd", "thermald", "configd", "syslogd", "opendirectoryd", "apsd", "mds", "mds_stores", "distnoted", "cfprefsd", "lsd", "tccd", "secd", "trustd", "securityd", "notifyd", "dasd", " runningboardd", "WindowServer", "loginwindow", " coreaudiod", "bluetoothd", "wifid", "airportd", "mDNSResponder", "mDNSResponderHelper", "symptomsd", "networkserviceproxy", "nehelper", "nesessionmanager", "containermanagerd", "sandboxd", "endpointsecurityd", "syspolicyd", "amfid", "kernelmanagerd", "diskarbitrationd", "storagekitd", "apfsd")
        )
    ]
    out["live_process_summary"] = {
        "total_procs": len(procs),
        "zombies": zombies,
        "copy_or_storage_procs": copy_procs,
        "non_apple_or_custom_procs": non_apple_all,
    }

    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_JSON} ({OUT_JSON.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
