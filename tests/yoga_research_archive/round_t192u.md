# Round t192u / t195u / t196u — finished with v2.0.0-test9 (2026-11-06 IST)

## Items 1–5 — DONE (test7 era)
1. Vastu diagrams + reportVisuals registration
2. Arudha Pada names + chart
3. One-level accordion + Dashakoota like Ashtakoota
4. Transit over natal chart
5. Bare-number check with BARE_BATCH (heavy dumps skipped unless BARE_ALL)

## Item 6 — DONE for report screens (test7)
designed_reports + report_visuals cover Jaimini, KP, Nadi/Bhrigu, Tajika, Lal Kitab, Medical/Death/Longevity/Gemology, Remedies, chakras, Dual/Vedha/Prasna Gochara/Saptashalaka, Shadbala, Ashtakavarga, Core attributes/aspects/lagnas/bhava chalit, Samhita, Samudrika, Satyacharya, Classical Anka/Kala/Surya, Vastu Ayadi+Shadvarga, Muhurta family, **all Dashas/** timeline builders.

## pt195u / test8 — DONE
- Peer-style North Indian chart: sign numbers, short names + degrees, status markers + legend, DMS, Lagna/Moon toggle
- Research takeaways in `docs/UI_DESIGN.md`
- Purpose-built panchanga almanac + divisional `VargaStepper`
- Tag: v2.0.0-test8 @ 1b0d955

## pt196u / test9 — DONE
1. Festival/vrat fixtures from Dart generator (`scripts/dump_panchanga_tree_fixtures.dart`): `festivals_2026`, `festivals_only_2026`, `vrats_2026` under tree/panchanga; by_date table UI — tests no longer skip
2. Own-sign (`□`) and moolatrikona (`△`) chart markers + legend/DMS (export flags only)
3. `BARE_ALL` batched: **0 failures** on fixture tree (163 files) and `/tmp/kundli_full` (157), including Divisional_Charts + panchanga
4. Sweep: registered `Doshas/Dosha_Analysis` purpose-built view; screenshot test hardened; analyze/lint clean

## Release test9
- Tag: v2.0.0-test9 @ 340499ec5ee71ae12e2fcaacbe57084e668ed06c
- Full suite: **1686 passed, 32 skipped**
- Screenshots: /workspace/research/screenshots_test9/ (26)
- APK: https://github.com/jayeshmepani/nirnay/releases/download/v2.0.0-test9/nirnay-release.apk
- SHA-256: a15623410a9f189334726999238030d30105e4a6f831eff1661cb53c7d8e752b

### Commits since test8
- 327971f Panchanga festival/vrat tree fixtures from Dart generator
- 9a4ef08 Chart markers for own-sign and moolatrikona with legend
- 1b9ccf5 Dosha analysis purpose-built view; faster bare_all batches
- 523e027 Screenshot test: avoid Google Fonts fetch and mock path_provider
- 340499e Lint: const generatedAt and TextScaler.noScaling in screenshot host

## Remaining (optional / out of scope)
- Timeline strip / plot axis labels still use maxLines:1 + abbreviation by design (collision tests cover them); not general UI ellipsis
- Yoga engines and electional_engine.dart:535 untouched
- android/build/reports/problems/problems-report.html local delete left unstaged on purpose
