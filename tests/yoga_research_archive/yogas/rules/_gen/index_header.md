# Yoga rule architectures — index

- Scope: batches A–G plus shared [primitives.md](primitives.md). Every file has inputs, config options, a T0–T4 evidence table, pseudocode returning RESULT, a decision table, hand-traced edge tests and gaps; every file is evaluated WITH and WITHOUT cancellations (P0).
- Tiers: T0 verse · T1 inference from verse · T2 secondary source · T3 convention/DB · T4 contested.
- Status: DEFINED (cited rule) · ALIAS · CONDITIONAL · NOT APPLICABLE (non-natal, e.g. horse markings) · NO SOURCE (DB rule only, runs only with `allow_unsourced_rules = TRUE`, T3) · BLOCKED.
- Every citation was rechecked against `/workspace/research/yoga_sources/index.md`; tiers were corrected where the cited text was not in the library or did not state the rule.

## Owner decisions (resolved)

| # | Decision | Default | Labelled alternatives | Basis / tier |
|---|---|---|---|---|
| 1 | Moon benefic | Shukla paksha, 0 ≤ elongation < 180 | `moon_benefic_rule` | moon_paksha report, T1 |
| 2 | Aspects | Graha drishti, BPHS 26 | rasi drishti where Jaimini | T0 |
| 3 | Combustion | Surya Siddhanta orbs | Santhanam table | T0; conflict noted |
| 4 | Friendship | compound (q17) | natural | T0 |
| 5 | STRONG | Shadbala minimums 390/360/300/420/390/330/300 virupas (q09) | dignity proxy (old batch-D fallback) | T0; overrides D fallback |
| 6 | Chara karakas | 7-karaka (BPHS 32.1) | 8-karaka (q18) | T0; conflict |
| 7 | Tajika orbs | swifter planet's orb, inclusive (q12b) | max of two (q12) | T0/T2; conflict |
| 8 | Ithasala / Ishrafa | perfected ≤ 0°30′ / separation ≥ 1° | — | audit_F, P9 |
| 9 | Shashta-varsha | `garga_1_7` | Saravali 10.8 literal (impossible) | T1 |
| 10 | Sarvartha-siddhi | verse table (q10), Fri {0,6,16,21,26} | commentary Wed {2,8,12,16}, Fri {0,6,10,21,26} | T0 vs T2; conflict |
| 11 | Mangal dosha | Scheme A {1,4,7,8,12}; WITH cancels R-KJ-03/04 | R-KJ-07/09 option (off); engine union {1,2,4,7,8,12} no source | q11 |
| 12 | Vibhuka planet | Saturn (DB) | Venus (audit_E) | T3 both; conflict |
| 13 | Krishi | D9 chart, 9th house | — | T1 |
| 14 | Vahan | prasada reading | — | T1 |
| 15 | Pushkala | PD 6.19 dispositor; any strong aspector | — | T0 |
| 16 | Chatra | nodes excluded | — | T1 |
| 17 | Sun 9th Leo | CONDITIONAL (GH 27) | GH 54(a) | T0 |
| 18 | Deva Mani, Jayamangala | NOT APPLICABLE | — | horse markings |
| 19 | BPHS 36 yogas (D) | BPHS 36 Sanskrit reading per yoga | JP 7 / PD 6 / Raman as `*_school` options | T0 |
| 20 | PD 6.44 bhava yogas | conjunctive (no वा) | `pd_bhava_conjunctive = FALSE` (Sastri "or") | T0 / T2 |
| 21 | Dasavarga yogas | exact count, D60 list, WITH cancels combust/debilitated (BPHS 6.53) | `dv_count = at_least` | T0 |
| 22 | Harihara Brahma | any of the three (JP 7.162 "three yogas") | `all` (DB) | T0 / T3 |
| 23 | main.py special_lagnas gap | dropped (bug patched, audit_C) | — | — |
