# Round pt199u — screen census + 100% exploration → v2.0.0-test11 (2026-11-06 Asia/Calcutta)

## Census (exact)

| Layer | Total | Purpose-built | Generic only | Screenshotted | Not explored |
|---|---:|---:|---:|---:|---:|
| App / shell | 53 | 53 | 0 | 53 | 0 |
| Report routes | 163 | 163 | 0 | 163 | 0 |
| **Combined** | **216** | **216** | **0** | **216** | **0** |

- PNG files: **225** under `/workspace/research/screenshots_test11/` (27 app, 35 kundli, 163 report)
- Newly fixed this round: **8** formerly unshot app/shell screens + per-route PNGs for all **163** reports (test10 had 54 PNGs; 8 shell + 145 report routes lacked individual exploration)
- Docs: `docs/SCREEN_CENSUS.md`, `docs/FRONTEND_COVERAGE.md`, `/workspace/research/screen_census.md`

## Month grid live-data path

`MonthCalendarView` seeds fixtures for shots and normalizes `{calendar:…}` (fixture) and `{YYYY-MM:…}` (live `PanchangService`) via `_normalizeMonthPayload` on seed, cache read, and compute write.

## Commits since test10 (`41de1b5`)

```
a8ae144 docs: test11 screen census — 216/216 purpose-built, 0 unexplored
458b38c Screenshot harness: disable GoogleFonts fetch; plain theme capture
e715da4 Fix gap-screen overflows; seed Month/eclipse/observance for shots
81e535d Census of every reachable screen; seed Month/observance/eclipse for shots
```

## Tests

- Full suite: **1802** passed, **32** skipped (`All other tests passed!`)
- Eclipse engine parity: **passed**
- Observance / decision / month calendar parity: included in full suite (passed)
- Natal report parity (`NATAL_REPORT_GOLDEN=/workspace/research/astro733_output_backup`): **3** passed (156/157 files byte-identical)
- BARE_ALL batched: **0** file failures of **163**
- Gap overflow suite (360/412 × 1/1.3/2): **49** passed
- format / analyze: clean

## Release

- Tag: **v2.0.0-test11** @ `a8ae1448c9c285bda2c42ee4fc7c25f7c0678be3`
- APK SHA-256: `df3e98718baa400c79775cab385ad58f81e67dc36867cf6695242602b68ed8c5`
