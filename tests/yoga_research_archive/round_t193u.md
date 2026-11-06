# Round t193u (2026-11-06 IST) — screen redesign continued → v2.0.0-test7

## Done this round
- Fixed dirty WIP: medical overflow, house-keyed labels (1–12), KeyValueTable flex columns, InfoCard forces accordion max so nothing collapses inside cards; goldens updated.
- Purpose-built `designed_reports.dart` covering Jaimini (non-arudha), KP horary, Nadi/Bhrigu, Tajika, Lal Kitab, Medical/Gemology/Longevity/Death, Remedies, Sudarshana/Sarvatobhadra/TriPataki/Magic squares, Dual/Vedha/Prasna Gochara/Saptashalaka, Shadbala family, Ashtakavarga, Core house lords/states/dispositors/aspects/special lagnas/bhava chalit/etc., Samhita, Samudrika, Satyacharya/Bhrigu bindu/keys, Prasna mathematics, Katapayadi, Sakuna.
- Bare-number test: fixtures green; golden non-Divisional non-panchanga (128 files) green in BARE_BATCH slices; Divisional_Charts and panchanga dumps skipped to avoid OOM (BARE_ALL=1 to force).
- Accordion: max 1; cards wrap child at AccordionLevel.max (inline, not collapsible).

## Still remaining (not purpose-built)
- Most Dashas/* timelines (AutoView TimelineView still used; not redesigned as dedicated heroes beyond existing Dasha screen).
- Classical_Texts: Anka_Yantra, Kala_Nirnaya, Surya_Siddhanta_Ephemeris (Vastu shadvarga already on Vastu tab).
- Panchanga_Muhurta/Vastu_Ayadi_Report raw path (electional Vastu tab uses vastuVisuals).
- panchanga/* almanac JSON and Divisional_Charts/* dumps for bare-number coverage.


## Continued in t195u → v2.0.0-test8
See round_t192u.md for test8 release details.
