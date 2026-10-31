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

## 2026-10-31 evening: panchanga-dependent report files
- New lib/astrology/panchanga/{panchanga,muhurta,sankranti}.dart: Python-shaped helpers of panchanga.py, muhurta/__init__.py (+ hora/chogadiya/inauspicious/abhijit calculators) and sankranti.py, over the parity-verified astrology ephemeris/enums. lib/src panchang engine untouched.
- lib/astrology/report/natal_report_panchanga.dart: Natal_Horoscope_Analysis, Panchanga_Predictions, Kunda_Lagna_Rectification, Muhurta_Report, Sankranti_Phala_Report, Svara_Shastra_Report, Biological_Rhythm_Report, Individual_Transit_Report, Prashna_Horary_Report — 9/9 byte-identical to astro733_output_backup (report parity test now 155 files, all identical).
- Relationship/Master_Marriage_Analysis (indent 4, default=str) now byte-identical too: 156 files. The 6 panchanga/*.json parity outputs come from the lib/src panchang engine, not the report generator.
- Screens: Birth summary / Muhurta now / Rhythms & Prashna hub areas + marriage visuals (report_visuals.dart), test/ui/report_visuals_test.dart (20 render+no-overlap+no-raw-key cases at 390 and 1100 px). Screenshots kundli_{natal_analysis,panchanga_predictions,kunda_lagna,muhurta,sankranti,svara,bio_rhythm,individual_transit,prashna,marriage}.png in screenshots_final.
- Coverage audit: docs/FRONTEND_COVERAGE.md — 157 files, 76 dedicated (309 sections), 81 generic-only (484 sections). No file is explorer-only.

- Structured visuals (section_visuals.dart) now cover the 79 files without a hand-built screen; 158 widget tests pass at 390/1100 px. Generic-only count is 0.

## 2026-10-31 night: startup, profiles, electional/match split, perf
- f660822: startup — today panchang (23 s on the box) moved off the UI thread into the worker isolate; splash removed at first frame; BootShell + skeleton; kernel extraction in an isolate. Perf harness test/perf/app_timings_test.dart (PERF=1), before numbers /tmp/perf_before.log.
- Profiles: add/edit/delete/switch sheet, sex field (Male/Female/Other) wired to Jaimini Brahma, Trinity transit, marriage; map picker in the form; non-saving form mode for Match.
- Navigation: Today · Month · Muhurta · Kundli · Match · More. Moment-only sections via electionalSections (+ fixed-input referenceSections), both equal to the full report (electional_sections_test). Kundli keeps natal areas; Transits and Rhythms are time-based with the snapshot stepper (±1m/15m/30m/1h/6h/12h, pick, now).
- Parity after refactor: 156/156 identical.
- ba251c5 pushed: navigation split, profiles sheet, sex, map picker, time stepper, match; fixed self-awaiting load() deadlock.
- lint commit: make lint clean (55 infos fixed; make built from source into /workspace/deps/make since apt is broken). Parity 156/156 after. Perf after: /workspace/research/perf_after.log
- Full flutter test on b8b3a9f: 574 passed, 25 skipped (22 are perf tests without PERF=1), 19m02s, /tmp/ft10.log.
- APK built from worktree /tmp/nb at b8b3a9f (+ kernel copy): /workspace/release/nirnay-release.apk, 100.7 MB, SHA-256 da8ad6a921ef4bda8db5770979e30e2cbd3ad78011866814a05ab4f7aa623a82, debug-key signed. Pre-release https://github.com/jayeshmepani/nirnay/releases/tag/v2.0.0-test2

## 2026-10-31 late: profiling and engine isolate (pt186u)
- Profiled: docs/PERFORMANCE.md (ranked tables). Logs /workspace/research/prof_before.log, prof_after.log; CPU sample of panchang via tool/prof_panchang.dart (/tmp/prof_panchang_cpu.log).
- Root cause: native engine, ~0.3 ms per calc_ut; masterMarriage = 61k positions (20.3 s of 23 s); today panchang = year festival rules (11 s) + year eclipse search (10–14 s); every panchang task used a fresh isolate (cold caches). Engine reports jme_jpl_is_thread_safe()==0 with process-global sidereal mode, so overlapping isolates were unsafe.
- bf2d0cb: EngineWorker (one serial engine isolate, foreground first), jme_compat stats + per-session memo, runPrimary/runDeferred (marriage deferred; on demand for snapshots), eclipse search reuse, anchor lookup on the engine isolate. Parity 156/156 + app-path parity 157/157.
- After: kundli sections 1.8 s (marriage 19.8 s in background), stepper 1.3–1.4 s (was ~23 s), panchang warm 0.54 s (cold 23.4 s unchanged).
- Verified: full suite 574 pass/29 skip; format/lint/analyze clean. Docs 519922e, 02a2fd4. Pre-release v2.0.0-test3 (02a2fd4): https://github.com/jayeshmepani/nirnay/releases/tag/v2.0.0-test3 sha256 107495fc470d568e09966adaa0079b62032346bb8fd399c58566e789148e547f
