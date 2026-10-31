# Frontend task (2026-10-31)
- Branch feat/frontend-ui off origin/feat/astrology-port-base (c340237) in /workspace/port/nirnay
- Architecture decision: port main.py orchestration -> lib/astrology/report/ writing exact Python output tree to a dir; UI renders JSON per category. Parity: run python main.py with ASTRO_NOW_UTC in /tmp copy, diff trees.
