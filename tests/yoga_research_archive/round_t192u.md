# Round t192u / t195u — finished with v2.0.0-test8 (2026-11-06 IST)

## Items 1–5 — DONE (test7 era)
1. Vastu diagrams + reportVisuals registration
2. Arudha Pada names + chart
3. One-level accordion + Dashakoota like Ashtakoota
4. Transit over natal chart
5. Bare-number check with BARE_BATCH (heavy dumps skipped unless BARE_ALL)

## Item 6 — DONE for report screens (test7)
designed_reports + report_visuals cover Jaimini, KP, Nadi/Bhrigu, Tajika, Lal Kitab, Medical/Death/Longevity/Gemology, Remedies, chakras, Dual/Vedha/Prasna Gochara/Saptashalaka, Shadbala, Ashtakavarga, Core attributes/aspects/lagnas/bhava chalit, Samhita, Samudrika, Satyacharya, Classical Anka/Kala/Surya, Vastu Ayadi+Shadvarga, Muhurta family, **all Dashas/** timeline builders.

## pt195u / test8 — DONE
- Peer-style North Indian chart: sign numbers in corners, planet short names + in-sign degrees, export-only status markers + legend, DMS list, Lagna/Moon origin toggle — shared across Chart, Transit, designed divisional, arudha painters.
- Research takeaways appended to `docs/UI_DESIGN.md` (Drik / AstroSage / Astro-Seek / Hora Prakash patterns for charts, panchang, festivals, dashas, ashtakavarga, shadbala, match, divisionals).
- Purpose-built `panchangaAlmanacVisuals` (today’s five limbs, month calendar, eclipses) and `divisionalChartVisuals` with `VargaStepper` when ReportScope is present.
- Bare-number OOM fix: heavy Divisional/panchanga only with `BARE_ALL=1`; fixture still covers D1/D9; `scripts/bare_all_batched.sh` runs one file per process.
- Fixture tree: remaining vargas + sample panchanga JSON; goldens refreshed.

## Release test8
- Tag: v2.0.0-test8 @ 1b0d955568adb996586c4022e66c7e4f0048672f
- Full suite: 1659 passed, 50 skipped
- Screenshots: /workspace/research/screenshots_test8/ (app_* + kundli_*)
- APK: https://github.com/jayeshmepani/nirnay/releases/download/v2.0.0-test8/nirnay-release.apk
- SHA-256: 972f0b4b8c4b2fd31216c3e820859c36121f94d8e52e31dfa6d56e23a80d8c7e

### Commits since test7
- 7d27961 Charts: in-sign degrees, status markers with legend, DMS list, Lagna/Moon origin
- 1b0d955 Peer-style charts + panchanga/varga views, bare batching, fixtures, goldens

## Still remaining
- Festival/vrat fixture JSON not in tree (designed_reports tests skip those paths); purpose-built table path is ready when fixtures land.
- Optional chart polish: own-sign / moolatrikona markers not drawn (flags exist in export but no glyph in peer brief).
- Do not touch astrology yoga work or electional_engine.dart:535.
- android/build/reports/problems/problems-report.html local delete left unstaged on purpose.
