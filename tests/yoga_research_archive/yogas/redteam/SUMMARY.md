# Red-team SUMMARY (2026-10-23 IST)
Row counts by classification. Split rows are counted under each part. "Agree" is a "Correct" verdict that was re-checked and stood.

| Batch | Confirmed | Overturned | Downgrade to Alternate | Unverified | Agree |
|---|---|---|---|---|---|
| A | 8 | 2 (Kalanidhi sign branch; Kemadruma PD 6.5 "no verse") | 5 (Kalpadruma own; Amala OR; Gaja-Kesari Moon-only; Lagnadhi houses; Kemadruma lagna clause) | 1 group | 1 |
| B | 6 (one with misreading flag) | 0 | 0 (alt notes only) | 0 | 0 |
| C | 4 | 1 (NB R3 "mutual") | 2 (R4; old rule 2) | 2 (BPHS 34 placement; Siva #63) | 1 |
| D | 20 | 0 | 3 (PD 6.44 "or" default; Bheri exclusive; Srinatha Raman) | 4 rows (Dasavarga gates; Harihara; 8 DB-only; 11 DB-unchanged) | 0 |
| E | 9 | 0 | 0 | 1 (Maheshwara) | 0 |
| F | 2 (F-1 Balabhadra default, F-2) | 0 | 2 (old Ikkavala = Yādava; orb) | 2 | 0 |
| E_v2 | 11 (incl. 10.9 adjacency, set transcription, edition shift) | 0 | 4 (10.9 quantifiers; Santhanam-only krura set; JB 16.2 full; JB 16.12 disjunctive) | 2 groups (other new options; paksha) + 1 reading | 0 |
| A_v2 | BPHS 36.3 gates (3 editions); A-1, A-3, A-5, A-7, A-11 fixed | 0 | 2 open (A-2 Kalpadruma own; JB 13.14) | BNN/CKN/Moon hook | — |
| C_v2 | R3/R4, JP 7.14, Hara, C-5 now resolved by BPHS 34.11 | 0 (but JP 7.156 old D1 = Alternate, not Wrong) | 2 (D1 parse; svatunga) | argala family + 12 unconfirmed yogas | — |
| D_v2 | PD 6.44 "and", shadbala, Bheri, Srinatha null proof, Dasavarga gates | 0 | — (dignity fallback = invented, labelled) | 8 DB-only + 11 DB | 78/78 tests |
| G_v2 | 165/133/96, PD 6.26, Pushkala, BPHS 30 Upapada result | 0 | 3 (co-lord default; UL "anuchara"; GH 27 "he" = co-born?) | GH 33..65, JS 1.4 | — |
| G | 5 | 1 (Pushkala mistranslation) | 0 | 2 | 0 |

## Invented assumptions (all batches)
- Gaja-Kesari: enemy-sign basis, combust orbs, debilitated-Moon rejection
- Mahapurusha: combust gate used as the strength measure
- B: >180° waning threshold
- C: "mutual" kendra; the BPHS 34 placement branch
- E: Pravrajya sub-labels; dignity proxy for strength
- F: 1″ boundary, "weak", enemy scheme, max-orb default
- G: sthāna-bala proxy; Pushkala Moon/janmeśa swap

- D: dignity proxy for strength; "no gender → not formed"; Dasavarga combust/defeated gates (unverified)

## D-specific audit text errors (code correct)
Kahala (audit says L4&L9; code uses Jupiter per 36.9), Bheri (audit says L10; 36.15 and code: L9), Lakshmi (audit says kendra/kona; 36.27 and code: kendra).

## E v2 (2026-10-23 22:55 IST)
All v1 E findings were fixed (E-3, E-6, E-9, E-10). New: the 10.9 quantifiers are invented, PD 3.5 gives a krura list that differs from Santhanam, and Sar 12.3 is mislabelled as a Moon bhanga.

## v2 round (2026-10-23 23:20 IST)
Merge recommendation:
- A: CONDITIONAL GO. 67/67 tests pass.
- C: CONDITIONAL GO, once the argala default is relabelled non-Arsha and the D1 wording is softened.
- D: GO. 78/78 tests pass. Mark the dignity fallback as provisional.
- G: CONDITIONAL GO, once the co-lord default is changed to "stronger" and the GH 27 label is fixed.

"Unverified resolved" sections were appended to A, B, C, D, E, E_v2, F and G:
- C-5, D-19 and the D-20 source are settled from the typed e-texts.
- The rest remain Unverified because no e-text exists for them: BNN, Raman, Tajika, Garga Sanskrit and Jaimini.

## v2 round, part 2 (2026-10-23 IST)
| Batch | Tests | Confirmed | Downgrade | Unverified | Overturned | Go/no-go |
|---|---|---|---|---|---|---|
| F_v2 | 26/26 repo (stale patches 25) | 3 | 1 | 2 | 0 | Conditional GO (regenerate F04; yogas.py:370 conflict with A, take `is not None`; label swifter_own Interp) |
| A owner defaults | 70/70 in /tmp/amain (1 transient fail on first run) | (a) yes, not new; (b) yes, BS 68.4 is about a weak Sun/Moon, not combustion; (c) yes, compound basis correct per BPHS 3.55-58 | – | – | 0 | Conditional GO (the edits are uncommitted, in /tmp/amain only) |

## v2 round, part 3 (2026-10-23 IST)
| Batch | Tests | Confirmed | Downgrade | Bug/New | Unverified | Overturned | Go/no-go |
|---|---|---|---|---|---|---|---|
| B_v2 | 51/51 | 3 | 1 (Vapi subset default swallows Sankhya in non-kendra signs; BJ 12.5/Sastri favour all-four) | 1 (Dala 4-kendra option unformable when the Moon is excluded) | 0 | 0 | Conditional GO |
| E_v2b | 144/144 | 7 | 0 | 0 | 1 group (E2-13, options off) | 0 | GO |
| C pass 7 | 97/97 | 4 | 0 | 0 | C2-9, C-7 | 0 | GO (C_v2 upgraded from conditional) |
