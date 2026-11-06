# Round t192u / t193u progress (updated 2026-11-06 IST)

## Items 1–5 — DONE
1. Vastu diagrams — DONE (aaae4f2); electional Vastu tab + reportVisuals registration
2. Arudha Pada names + chart — DONE (d0d08b6, 80a171d)
3. One-level accordion + Dashakoota like Ashtakoota — DONE (d54a113); InfoCard forces AccordionLevel.max
4. Transit over natal chart — DONE (221bc06)
5. Bare-number check — DONE: fixtures green; golden non-Divisional/non-panchanga via BARE_BATCH (128); Divisional_Charts + panchanga/* skipped (OOM)

## Item 6 — Purpose-built layouts — DONE for report areas; Dashas covered with timeline builders
### Covered in designed_reports / report_visuals
Jaimini (all), KP, Nadi/Bhrigu, Tajika, Lal Kitab, Medical/Gemology/Death/Longevity, Remedies, chakras (Sudarshana/Sarvatobhadra/TriPataki/Magic), Dual/Vedha/Prasna Gochara/Saptashalaka, Shadbala family, Ashtakavarga, Core attributes/aspects/lagnas/bhava chalit, Samhita, Samudrika, Satyacharya/Bhrigu, Prasna maths, Katapayadi, Sakuna, Classical Anka Yantra / Kala Nirnaya / Surya Siddhanta, Vastu Ayadi + Shadvarga, Muhurta/Panchanga/Kunda/Sankranti/Svara/Bio/Transit/Prashna/Marriage/Natal, **all Dashas/** via dashaTimelineVisuals (TimelineStrip + TimelineView).

### Intentionally light / shared UI
- Dasha *screen* already has the "now" hero; per-file builders reuse the same timeline widgets.
- Almanac `panchanga/*` and raw `Divisional_Charts/*` dumps: not given card UIs; bare-number sweep skips them unless BARE_ALL=1.

### Commits (feat/frontend-ui)
ab0b3b8, d2d6f97, e0a62c4, c4251fd, plus follow-ups for classical/dasha/vastu registration and kundli tab test fix.
