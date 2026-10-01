#!/usr/bin/env bash
# Agentworld Research Collective — one-command deployment.
# Idempotent: safe to re-run. Requires: hermes on PATH, git, python3.
set -euo pipefail

RESEARCH_DIR="${1:-$HOME/agentworld}"
DIST_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PROFILE_NAME="${2:-researcher}"

echo "== agentworld research collective: deploy"
echo "   research dir: $RESEARCH_DIR"
echo "   worker profile: $PROFILE_NAME"

# 1. research dir with the durable log + handoff (never overwrite existing)
mkdir -p "$RESEARCH_DIR/sources"
[ -f "$RESEARCH_DIR/NOTES.md" ] || cp "$DIST_DIR/bootstrap/NOTES-EXAMPLE.md" "$RESEARCH_DIR/NOTES.md"
[ -f "$RESEARCH_DIR/HANDOFF.md" ] || cp "$DIST_DIR/bootstrap/HANDOFF-EXAMPLE.md" "$RESEARCH_DIR/HANDOFF.md"
if [ ! -d "$RESEARCH_DIR/.git" ]; then
  git -C "$RESEARCH_DIR" init -b main >/dev/null
  git -C "$RESEARCH_DIR" add -A
  git -C "$RESEARCH_DIR" -c user.name="swarm" -c user.email="swarm@local" \
    commit -m "bootstrap: research log initialized from example" >/dev/null
fi

# 2. worker profile (clone of the active profile's config, then our SOUL)
if ! hermes profile list 2>/dev/null | grep -q "$PROFILE_NAME"; then
  hermes profile create "$PROFILE_NAME" --clone >/dev/null
  hermes profile describe "$PROFILE_NAME" --text \
    "Research worker in the agentworld collective. Reads the durable log first, \
appends findings with provenance, writes handoffs. Research-only." --overwrite >/dev/null
fi
SOUL_TARGET="$HOME/.hermes/profiles/$PROFILE_NAME/SOUL.md"
sed "s|<YOUR_RESEARCH_DIR>|$RESEARCH_DIR|g" "$DIST_DIR/bootstrap/researcher-SOUL.md" > "$SOUL_TARGET"
echo "   worker SOUL installed -> $SOUL_TARGET"

# 3. skill into the active profile (skill_view finds it by name)
SKILL_DIR="$HOME/.hermes/skills/research/agentworld-research"
mkdir -p "$SKILL_DIR"
cp -R "$DIST_DIR/skills/agentworld-research/." "$SKILL_DIR/"
echo "   skill installed -> $SKILL_DIR"

# 4. cron jobs: hourly research tick + 4h precis + 12h boundary precis
#    (registered against the ACTIVE profile; prompts are self-contained)
python3 - "$DIST_DIR" "$RESEARCH_DIR" <<'PYEOF'
import json, subprocess, sys, pathlib
dist, rdir = sys.argv[1], sys.argv[2]
tmpl = json.loads(pathlib.Path(dist, "cron", "jobs.json").read_text())["jobs"]
sched_display = {"agentworld-hourly": "every 1h",
                 "research-precis-gateway": "every 4h",
                 "session-precis-hook": "every 12h"}
existing = subprocess.run(["hermes", "cron", "list"], capture_output=True, text=True).stdout
for j in tmpl:
    if j["name"] in existing:
        print(f"   cron {j['name']}: already present, skipped")
        continue
    prompt = j["prompt"].replace("~/agentworld", rdir)
    cmd = ["hermes", "cron", "add", "--name", j["name"],
           "--schedule", sched_display[j["name"]], "--deliver", "origin",
           "--workdir", rdir, "--skill", "agentworld-research"]
    if j.get("continuity"):
        cmd.append("--continuity")
    r = subprocess.run(cmd + [prompt], capture_output=True, text=True)
    ok = r.returncode == 0
    print(f"   cron {j['name']}: {'registered' if ok else 'FAILED — ' + r.stdout + r.stderr}")
PYEOF

# 5. census
echo "== deployment complete. Swarm census:"
hermes cron list 2>/dev/null | head -30 || echo "(cron list unavailable — jobs registered above)"
hermes profile list 2>/dev/null | tail -5
echo
echo "Next: precises will arrive in your origin chat on the 4h/12h cadence."
echo "Talk to the worker directly: hermes -p $PROFILE_NAME chat"
echo "The log lives at $RESEARCH_DIR/NOTES.md — read it any time."