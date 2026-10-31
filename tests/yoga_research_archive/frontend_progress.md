# Frontend task (2026-10-31)
- Branch feat/frontend-ui off origin/feat/astrology-port-base (c340237) in /workspace/port/nirnay
- Architecture decision: port main.py orchestration -> lib/astrology/report/ writing exact Python output tree to a dir; UI renders JSON per category. Parity: run python main.py with ASTRO_NOW_UTC in /tmp copy, diff trees.

## 2026-10-31: natal report milestone
- Commit 669d833 (feat/frontend-ui), pushed: lib/astrology/report/natal_report.dart ports main.py lines 196 to about 1268.
- Parity: test/astrology/report/natal_report_parity_test.dart. Set NATAL_REPORT_GOLDEN to a Python output tree (/tmp/astro733/output, a worktree at 733e3fd that uses the same yoga catalog as the asset). Result: 87/87 files byte-identical.
- The test is skipped when no golden is set. Analyze: no report/ issues.
- Next: Kundli UI (controller, profile form, hub, Chart/Strength/Dasha screens).
