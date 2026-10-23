# Yoga rule architectures — index

- Scope: batches A–G plus shared [primitives.md](primitives.md). Every file has inputs, config options, a T0–T4 evidence table, pseudocode returning RESULT, a decision table, hand-traced edge tests and gaps; every file is evaluated WITH and WITHOUT cancellations (P0).
- Tiers: T0 verse · T1 inference from verse · T2 secondary source · T3 convention/DB · T4 contested.
- Status: DEFINED (cited rule) · ALIAS · CONDITIONAL · NO SOURCE (DB rule only, runs only with `allow_unsourced_rules = TRUE`, T3) · BLOCKED.
- Every citation was rechecked against `/workspace/research/yoga_sources/index.md`; tiers were corrected where the cited text was not in the library or did not state the rule.

## Owner decisions (resolved)

| # | Decision | Default | Labelled alternatives | Basis / tier |
|---|---|---|---|---|
| 1 | Moon benefic | Shukla paksha, 0 ≤ elongation < 180 | `moon_benefic_rule` | moon_paksha report, T1 |
| 2 | Aspects | Graha drishti, BPHS 26 | rasi drishti where Jaimini | T0 |
| 3 | Combustion | Surya Siddhanta orbs | Santhanam table | T0; conflict noted |
| 4 | Friendship | compound (q17) | natural | T0 |
| 5 | STRONG | Shadbala minimums 390/360/300/420/390/330/300 virupas (q09) | dignity proxy (old batch-D fallback) | T0; overrides D fallback |
| 6 | Chara karakas | 7 karakas (BPHS 32.1-2 "saptaiva"; 32.16 MK = PK) | 8 karakas, 7_rahu_on_tie | T0 (q18 verified) |
| 7 | Tajika ithasala orb | faster planet's own orb, inclusive | either_own (max; TYS 6.20-22 example), slower_own (TBh 4.13), moiety, tilaka12 | T1 interpretation (TN comm. 2.5-6, HR 3.3-3.4; q12b) |
| 8 | Ithasala / Ishrafa | perfected ≤ 0°30′ / separation ≥ 1° | — | audit_F, P9 |
| 9 | Shashta-varsha | `garga_1_7`, Jupiter in a Mars sign in houses 2/6/8 | houses 6/8/12 (Pathak Hindi); Saravali 10.8 (= 10.9 in 1907 ed.) literal never fires; jp_4_44 | T0 (q30 M10) |
| 10 | Sarvartha-siddhi | verse table (q10), Fri {0,6,16,21,26} | commentary Wed {2,8,12,16}, Fri {0,6,10,21,26} | T0 vs T2; conflict |
| 11 | Mangal dosha | houses 1, 4, 7, 8, 12 from Lagna; WITH cancels R-KJ-03/04 | Scheme B, Lagna+Moon+Venus, MG options (off) | T0 (Piyushadhara verse on MC 6.7; q11) |
| 12 | Vibhuka | Gada form: all grahas in 7th and 10th (Yavana name, BJ 12.6 notes) — not a Pravrajya | subset reading | T1 (q29); vibhuka_planet retired |
| 13 | Krishi | D9 chart, 9th house | — | T1 |
| 14 | Vahan | prasada reading | — | T1 |
| 15 | Pushkala | PD 6.19 dispositor; any strong aspector | — | T0 |
| 16 | Chatra | nodes excluded | — | T1 |
| 17 | Sun 9th Leo | CONDITIONAL (GH 27) | GH 54(a) | T0 |
| 18 | Deva Mani, Jayamangala | not evaluated (NOT_EVALUABLE_NO_SOURCE) | — | no natal verse; horse-marking origin unverified, T3 (q30 M12) |
| 19 | BPHS 36 yogas (D) | BPHS 36 Sanskrit reading per yoga | JP 7 / PD 6 / Raman as `*_school` options | T0 |
| 20 | PD 6.44 bhava yogas | conjunctive (no वा) | `pd_bhava_conjunctive = FALSE` (Sastri "or") | T0 / T2 |
| 21 | Dasavarga yogas | exact count, D60 list, WITH cancels combust/debilitated (BPHS 6.53) | `dv_count = at_least` | T0 |
| 22 | Harihara Brahma | any of the three (JP 7.162 "three yogas") | `all` (DB) | T0 / T3 |
| 24 | Neechabhanga | DEFINED from PD 7.26-30; PD 7.27/7.30 both lords in kendra from Lagna or Moon (no "mutual" in e-text) | pd727_reference lagna / mutual; include_pd_7_30; include_jp_7_14 (JP 7.14 = e-text 7.24) | T0 verse, Interp. reference (q30 M8) |
| 25 | Vimsati-dina | DEFINED, Garga Hora 1.6-7; Moon 6/8 (Sanskrit) | 6/9 (English ed., DB) | T0 (q29) |
| 26 | Kemadruma | cancellations ON in WITH mode (BJ 13.3, PD 6.5, JP 7.80) | navamsa-kendra variant OFF | T0 (q30 M4) |
| 27 | Amala | Moon by paksha; Rahu/Ketu count as malefics; Lagna OR Moon | seven_grahas; reference/combiner options | T0 (q30 M1-M3) |
| 28 | Pitra Dosha | JP ch.13 v.34 (e-text l.3640-41) | BPHS pitri-shapa vv.20-26; DB rule (unsourced) | T0 (q30 M13) |
| 23 | main.py special_lagnas gap | dropped (bug patched, audit_C) | — | — |

## Engine divergences (from reconcile/mismatches.md; code not edited)

- The engine has no WITH/WITHOUT dual evaluation (P0) and no `allow_unsourced_rules` gate: the NO SOURCE rules still fire by default in code.
- NATURAL_BENEFICS is static; Mercury is never conditional (rule follows BPHS 3.11).
- Per-yoga notes (Kalanidhi, Kemadruma, Harihara Brahma, Shashta-varsha, Mangal dosha, Vimsati-dina 0° bug, Deva Mani/Jayamangala still fire, Maheshwara, Pitra Dosha, duplicate _check_srinatha) are in each file's gaps.
