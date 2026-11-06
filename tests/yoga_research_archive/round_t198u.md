# Round pt198u — UI final redesign + v2.0.0-test10 (2026-11-06 Asia/Calcutta)

## Done
- Comprehensive UI/UX pass; review: `/workspace/research/ui_final_review.md`
- Screenshots: `/workspace/research/screenshots_test10/` (**54** PNGs)
- Tag: **v2.0.0-test10** @ `41de1b595e337cf078d99f94a10662e4c43daf45`
- APK: https://github.com/jayeshmepani/nirnay/releases/download/v2.0.0-test10/nirnay-release.apk
- SHA-256: `0be983678080a09ec37504041612fee4757739f5470867e009bbee1d73f2f817`
- Commits since test9 (340499e): **7**
- Tests: UI suite **1144** passed / **2** skipped; BARE_ALL **0**/163 failures; format+analyze clean

## Commits
```
41de1b5 Bare numbers: deeper table hop + labelled planet numeric cells
4eeec70 Shorter nested planet column headers (drop trailing Status)
ff77cd9 Fix MuhurtaTableTab date parse and MediaQuery size in app shots
71faf4c UI final: wrap table cells, Match contrast, muhurta/day-sheet shots
a7adb06 Lint: drop redundant Object? on local cell walker
9137bec Tables: wrap cells and flatten nested planet feature columns
1c683b7 UI final pass: flatten nested map cells, explorer grammar, wider shots
```

## Remaining
- Full engine/parity suite beyond UI+BARE not re-run end-to-end this round (prior green at test9; UI/BARE verified on HEAD)
- Live Month calendar grid cells still depend on PanchangService (day sheet + muhurta tabs covered via fixtures)
- Timeline/plot one-letter abbreviations on very narrow segments (intentional)
