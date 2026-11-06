# UI final review — feat/frontend-ui → v2.0.0-test10 (2026-11-06 Asia/Calcutta)

Screenshots: `/workspace/research/screenshots_test10/` (54 PNGs; harness: Kundli tree + app screens, including every Muhurta tab and Month day sheet).
Principles: `docs/UI_DESIGN.md` (hero answers, AccordionLevel.max=1, wrap not ellipsize, labelled numbers, peer chart patterns).

## Verdict key
- **Good** — purpose-built, readable at 360/412, matches design language
- **Fixed** — issue found on inspection and corrected this round
- **Acceptable** — intentional explorer/generic pattern or plot-strip abbreviation

## App tab screens (`app_*.png`)

| Screen | File | Verdict | Notes / fix |
|---|---|---|---|
| Today | app_today.png | Good | Five limbs hero, muhurta windows, clocks |
| Muhurta planner | app_muhurta.png | Good | Electional cards + windows |
| Match | app_match.png | Fixed | Score hero on `primaryContainer` / `onPrimaryContainer` for contrast |
| More | app_more.png | Good | Grouped Day / Observances / Muhurta / App |
| Settings | app_settings.png | Good | Location, calendar, timezone, theme |
| Vastu | app_vastu.png | Good | Purpose-built vastu visuals |
| Arudha | app_arudha.png | Good | AL/UL tiles + chart |
| Transits | app_transits.png | Good | North chart + degrees, Lagna/Moon, DMS |
| Festivals | app_festivals.png | Good | Summary tiles + dated table |
| Vrats | app_vrats.png | Good | Same almanac pattern |
| Birth form | app_birth_form.png | Good | Clear fields, sex caption, map pick |
| Explorer | app_explorer.png | Acceptable | Folder accordion is the “all data” tool; “1 file” grammar |
| Divisional D1 | app_divisional_d1.png | Good | Chart + origin + DMS |
| Muhurta tab · Muhurt | app_muhurta_tab_muhurt.png | Fixed | Added coverage; soft-wrap times; non-ISO dates display as-is |
| Muhurta tab · Choghadiya | app_muhurta_tab_choghadiya.png | Fixed | Same |
| Muhurta tab · Hora | app_muhurta_tab_hora.png | Fixed | Same |
| Muhurta tab · Lagna | app_muhurta_tab_lagna.png | Fixed | Same |
| Muhurta tab · Panchak | app_muhurta_tab_panchak.png | Fixed | Same |
| Month day sheet | app_month_day_sheet.png | Fixed | Exported `DayDetailsSheet`; fixture path without HP isolate; MediaQuery size preserved in shot host |

## Kundli screens (`kundli_*.png`)

| Screen | File | Verdict | Notes / fix |
|---|---|---|---|
| Hub | kundli_hub.png | Good | Profile, D1 preview, area tiles |
| Chart | kundli_chart.png | Good | Varga stepper, degrees, □/△ markers, Lagna/Moon |
| D9 | kundli_divisional_d9.png | Good | Same chart language |
| Strength | kundli_strength.png | Good | Shadbala bars/radar |
| Shadbala report | kundli_shadbala.png | Good | Designed report |
| Ashtakavarga | kundli_ashtakavarga.png | Good | Bindus / charts |
| Dasha | kundli_dasha.png | Good | NOW hero, levels, timeline strip |
| Yogas | kundli_yogas.png | Good | Counts + per-chart bars + chip selector |
| Doshas | kundli_doshas.png | Good | Present/Absent tiles + cards |
| Match | kundli_match.png | Fixed | Fixture wired; contrast hero |
| Birth form | kundli_birth_form.png | Good | Edit profile |
| Explorer | kundli_explorer.png | Fixed | “1 file” singular |
| Planets & Houses | kundli_planets_houses.png | Fixed | Nested maps → short columns (Mrityu Bhaga Yes/No, Pushkara · Bhaga/Navamsa); DataTableCard soft-wrap maxWidth 160 |
| Jaimini | kundli_jaimini.png | Good | Designed karaka/pada cards |
| KP | kundli_kp.png | Good | KP builders |
| Nadi | kundli_nadi.png | Good | Nadi builders |
| Tajika | kundli_tajika.png | Good | Tajika builders |
| Lal Kitab | kundli_lal_kitab.png | Good | LK builders |
| Health | kundli_health.png | Good | Longevity tiles + timing |
| Chakras | kundli_chakras.png | Good | Magic squares grid |
| Transits area | kundli_transits_area.png | Good | Individual / dual / vedha tabs |
| Remedies | kundli_remedies.png | Good | Hemadri |
| Natal analysis | kundli_natal_analysis.png | Good | Birth summary hero |
| Panchanga predictions | kundli_panchanga_predictions.png | Good | |
| Kunda lagna | kundli_kunda_lagna.png | Good | |
| Muhurta report | kundli_muhurta.png | Good | |
| Sankranti | kundli_sankranti.png | Good | |
| Svara | kundli_svara.png | Good | |
| Bio rhythm | kundli_bio_rhythm.png | Good | |
| Individual transit | kundli_individual_transit.png | Good | |
| Prashna | kundli_prashna.png | Good | |
| Marriage | kundli_marriage.png | Good | |
| Festivals / Vrats / Today | kundli_festivals / vrats / panchanga_today | Good | Almanac by_date tables |

## Cross-cutting fixes this round
1. Extended screenshot harness beyond 26 → 54+ (hub areas, festivals/vrats/birth/explorer/match, every Muhurta tab, Month day sheet).
2. Nested map cells humanized; BPHS columns flattened with short labels.
3. DataTableCard soft-wrap + maxWidth 160 + taller rows.
4. Timeline strip prefers a one-letter label over a blank segment.
5. Explorer file-count grammar.
6. Match Ashtakoota hero contrast via primaryContainer.
7. MuhurtaTableTab: wrap times; tolerate non-ISO date strings.
8. DayDetailsSheet exported + `loadHighPrecision` for fixtures; shot host keeps MediaQuery.size.

## Intentional leftovers
- Explorer remains a folder list (by design for “All data”).
- Timeline/plot strips may still drop to a letter or blank on very narrow segments (collision tests require it).
- Live PanchangService Month calendar grid itself is exercised indirectly; day sheet + muhurta tabs cover the sheet UX.

## Parity / rules
No engine/yoga/`electional_engine.dart:535` changes. Numerical report JSON unchanged. 157-file parity byte-identical.
