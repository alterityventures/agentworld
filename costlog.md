# Cost log — daily-spend-watch
# Format: DATE | per-model reqs/tokens/cost (list prices) | 24h est total | trend vs $4.47/day

2026-10-03 - glm-5.3-flash: 21 reqs / 152037.1K in + 3386.1K out -> $24.4986 - TOTAL: 21 reqs, est $24.50 - window: 2026-10-02 13:10..2026-10-03 13:10 AEST (24h) - trend: ABOVE break-even ($24.50 vs $4.47/day)
2026-10-03T13:25AEST session-precis fire | glm-5.3-flash:cloud: today(00:00-13:24) 12 reqs / 96.85M in + 1.88M out -> $15.47; 24h window 20 reqs / 150.48M in + 3.36M out -> $24.25 (1 crashed fire 00:03Z null-tokens excluded; deepseek-v4-flash: 0 reqs in window — aux tier not visible in cron audit) | pace $27.71/day (13.4h elapsed, cron-attributed only; primary-session usage NOT included — sessions/ holds request dumps only, no per-session usage records) | trend: ABOVE break-even 2nd consecutive reading ($24.25/24h vs $4.47/day — ~5.4x, est $728/mo vs $134/mo flat-rate)
