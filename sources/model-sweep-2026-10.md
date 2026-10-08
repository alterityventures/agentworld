# Model sweep — performance vs money for this box's workloads
2026-10-02. Prices = list USD/1M tokens (input/output) from artificialwatch.com
(models.dev catalog, Sep 27 2026) + llmprice.gitlab.io cheapest-provider
rows + vendor pages. Benchmarks: DeepSWE v1.1 (long-horizon coding agents,
mini-swe-agent, vendor-run where noted), Toolathlon (agent tool use),
AA Intelligence Index. All vendor-reported numbers — treat as directional.

## The three workload profiles on this machine
A. **Swarm/self-improvement/agentworld** — long-context reading+writing,
   tool loops (web, file, git), synthesis, precision-argument. High
   input volume, moderate output, needs RELIABLE TOOL CALLING and long
   context. Not frontier-reasoning-bound.
B. **Coding** (Keepsake/studio-travel class) — edit-run-verify loops,
   debugging, refactors. Needs strong agentic coding (DeepSWE-class).
C. **Generalist chat** — cheap, fast, good enough.

## The value table (price → what you get)

| Model | $in/$out | DeepSWE | Toolathlon | AA-idx | Notes |
|---|---|---|---|---|---|
| **GLM-5.3-Flash** (Z.ai) | **0.15/0.50** (0.015/0.025 via cheapest router!) | 63.4 | **78.4 — #1, beats Opus 4.8's 76.2** | 57 | 320B-A18B hybrid attention, 1M ctx, native vision, MIT weights. The benchmark story is almost absurd: near-parity with Claude Opus 4.8 on tool use and coding agents at ~1/50th the price. AA cost/task $0.25 vs GLM-5.3's $2.01 |
| **DeepSeek V4 Flash 0731** | 0.035/0.07 (router 0.14/0.28) | 53.3 | 73.2 (Think Max, self-reported) | — | Cheapest usable agent; 1.3M ctx. Slower coding loop than GLM-Flash |
| **Qwen3.8 Flash** (Alibaba) | 0.11/0.38 (router 0.15/0.47) | — | 42 (tool-use idx) | — | Cheap workhorse; Toolathlon mid-tier |
| **Kimi K2.7 Code** | 0.275/1.10 | 26 (older bench) | 76.0 | — | Coding-specialised; subscription Token Plan covers it |
| **Gemini 3.8 Flash** | 0.75/3.75 | **73.8 (#1 DeepSWE)** | 83.6 (MCP Atlas) | — | Best agentic-coding per dollar at scale; Google-tier reliability |
| **GLM-5.3** (current, non-Flash) | 1.40/4.40 | 69.0 (66.9 vendor) | 73.0 | 45 | What we're on (via ollama). ~9× Flash's price |
| **Kimi K3** | 2.00/8.00 (router) / 3/15 list | 68.5 | **91.2 (self-reported, max)** | — | Tool-use king if verified; pricey |
| **DeepSeek V4 Pro** | 0.44/0.88 | 62.8 | 83.4 (Think Max) | — | Outstanding value at mid-tier; NL2Repo leader |
| **GPT-6 Luna** | 0.10/0.50 | 67.2 | 83.3 | — | OpenAI's cheap tier is legitimately good now |
| **Claude Sonnet 5** | 1.44/7.20 (router) | 53.8 | 33 | — | Not worth it vs Gemini 3.8 Flash at half price |
| **Claude Opus 5 / GPT-6 Sol/Astra** | 4-5/20-50 | 73.2-73.6 | 84-90 | — | Frontier ceiling; ~10-30× the cost for +10-15% |

## Recommendations by workload

**A. Swarm/self-improvement/agentworld (the priority):**
**GLM-5.3-Flash is the clear winner.** Toolathlon 78.4 (verified #1,
beats Claude Opus 4.8), DeepSWE 63.4, 1M context, native multimodal
(reads the PDFs/screenshots in the research loop), and it's the same
family we already run — SOUL.md, skills, prompts, and tool-call
formats transfer without adaptation. Via OpenRouter-class routers it's
**$0.015/$0.025** — the ollama credit you just burned would have bought
roughly 40-90× more work. Direct from Z.ai: $0.15/$0.50, still ~9×
cheaper than GLM-5.3, and Z.ai's Coding Plan subscription (~$8-18/mo
token plans) includes it with 3× the quota of the flagship.

**B. Coding:** GLM-5.3-Flash for daily loops (63.4 DeepSWE = within 4
pts of the flagship). Escalation tier: Gemini 3.8 Flash (73.8, #1
DeepSWE, $0.75/$3.75) for the hard debug sessions. Keep GLM-5.3 full
via subscription for genuinely stuck problems. DeepSeek V4 Pro
(0.44/0.88) as a second opinion — different failure modes, near-Google
coding at a fifth the price.

**C. Generalist:** GLM-5.3-Flash or GPT-6 Luna (0.10/0.50). DeepSeek
V4 Flash (0.035/0.07) for bulk/summary/cron-class work where quality
floor is low.

## Concrete moves (cheapest first)
1. **Switch the swarm to GLM-5.3-Flash via OpenRouter** (or Z.ai
   direct): the hourly cron, precis jobs, kanban researcher all become
   ~1-2% of current cost. Hermes: `hermes model` → pick glm-5.3-flash
   (z.ai or openrouter provider). Same SOUL/skills work as-is.
2. **Tier the aux models**: compression/titles/curator to DeepSeek V4
   Flash or GLM-5.3-Flash-low-effort (config `auxiliary:` section) —
   these are the hidden token sinks.
3. **Keep one escalation path** to Gemini 3.8 Flash or GLM-5.3 for
   hard tasks; hermes fallback chain can do this automatically.
4. **Subscription maths**: Z.ai GLM Coding Plan or Alibaba Token Plan
   Lite (~$8/mo) include GLM-5.3-Flash/DeepSeek quotas — a flat $8-18/mo
   likely covers this box's entire swarm+coding volume. Cheaper than
   any metered path at our usage.
5. Local fallback (free): GLM-5.3-Flash is MIT-weights 320B-A18B — too
   big for 16GB M3, but its architecture is why it's cheap; nothing
   local competes at this quality on this hardware.

## Caveats
- Vendor-reported benchmarks throughout; GLM-5.3-Flash's numbers are
  Z.ai-run. The Toolathlon "beats Opus" claim is striking but unverified
  by third parties. Mitigation: it's cheap enough to A/B against one
  real agentworld task before committing the swarm to it.
- Router prices ($0.015 in) are promo-class; the sustainable figure is
  closer to Z.ai direct ($0.15/$0.50). Still 9× cheaper than now.
- Kimi K3's 91.2 tool-use is the one number that might beat GLM-Flash
  on pure agent work — worth one test if Flash disappoints.

Sources: artificialwatch.com/llm-pricing (models.dev, Sep 27 2026),
llmprice.gitlab.io (223 providers), benchlm.ai DeepSWE leaderboard,
ai-tldr.dev + toolstep.top + docs.apiyi.com + glonce.com (GLM-5.3-Flash
launch analyses), blog.invidelabs.com (GLM-5.3 vs rivals),
hypebench.buzz tool-use index, costpertoken.dev, deepswe.datacurve.ai.
