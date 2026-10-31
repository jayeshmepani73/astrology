# Frontend task (2026-10-31)
- Branch feat/frontend-ui off origin/feat/astrology-port-base (c340237) in /workspace/port/nirnay
- Architecture decision: port main.py orchestration -> lib/astrology/report/ writing exact Python output tree to a dir; UI renders JSON per category. Parity: run python main.py with ASTRO_NOW_UTC in /tmp copy, diff trees.

## 2026-10-31: natal report milestone
- Commit 669d833 (feat/frontend-ui), pushed: lib/astrology/report/natal_report.dart ports main.py lines 196 to about 1268.
- Parity: test/astrology/report/natal_report_parity_test.dart. Set NATAL_REPORT_GOLDEN to a Python output tree (/tmp/astro733/output, a worktree at 733e3fd that uses the same yoga catalog as the asset). Result: 87/87 files byte-identical.
- The test is skipped when no golden is set. Analyze: no report/ issues.
- Next: Kundli UI (controller, profile form, hub, Chart/Strength/Dasha screens).

## Oct 31 wrap-up
- ce9466a: hub grid overflow fix (MaxCrossAxisExtent grid), ChipWrap analyzer fix, screenshot test, hub golden regen.
- Build check: `flutter build web` fails — pre-existing dart:ffi engine (jpl_moshier, src/engine) is not web-compatible. Linux build impossible: no clang/GTK, apt install failed. No Android SDK on box. Run check done via widget tests rendering every report file + screenshots.
- /tmp/astro733 worktree removed.
- Deferred report files (need panchanga helpers): Natal_Horoscope_Analysis, Biological_Rhythm, Individual_Transit, Prashna_Horary, Svara, Kunda_Lagna, Muhurta_Report, Panchanga_Predictions, Sankranti_Phala, Master_Marriage.
- Full flutter test (after ce9466a): All tests passed, +196 ~4 skipped, 17m47s. flutter analyze: 0 errors/warnings. Golden backup of 733e3fd output: /workspace/research/astro733_output_backup
- 09ad5d0 humanizer committed; running full-tree no_raw_keys (/tmp/nrk.log)
- Humanize: full-tree no_raw_keys 171/171 pass; full flutter test +236 ~4 all pass; screenshots /workspace/research/screenshots_humanized/
- 360787c + follow-up: chart layout reworked after web_ui (rashi number gold at inner corner, faint H# at outer edge, 2-letter planets with ↑/↓ ℞ ✹ markers, legend); crowded houses wrap/shrink, "+n" only as last resort; degrees kept in Planets table (web shows them only in tooltip). Bars: reference label moved to legend, backed value labels. Radar: radius reserves label room. Timeline: full name / abbreviation / nothing, ticks instead of a line through text, "–" instead of "→". Tests: test/ui/chart_layout_test.dart (overlap/containment over all divisional charts × 5 sizes × 2 styles, crowded 5–14 bodies, bars, radar, timeline) + crowded goldens. Screenshots /workspace/research/screenshots_charts/.
