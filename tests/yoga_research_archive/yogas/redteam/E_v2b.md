# Red-team E v2b (2026-10-23 IST)
Branch wip/yoga-audit-E (6fa445e), /workspace/audit_E/repo. Nothing modified. Tests on copy /tmp/rtE with venv-astro: **144/144 passed** (tests/test_batch_e*.py).

## E_v2 status
- **E2-1 BPHS 10.9: Fixed.** `arishta_10_9_mode="literal"` requires one hemmed malefic plus at least one benefic in a kendra/trikona, and the hemming benefics may stand anywhere. The old quantified reading is kept as `all_quantified`, alongside `pvr`. Verse (par0110.itx L717): "saumyāntaragataiḥ pāpaiḥ śubhaiḥ kendratrikoṇagaiḥ / sadyo nāśayate 'riṣṭaṃ tadbhāvotthaphalaṃ na tat". Reading the plurals as "at least one" and "hemmed" as adjacent signs is still an Interp, and it is labelled as such. **Confirmed.**
- **E2-2 krura shashtyamsha source: Fixed.** The default is PD 3.5. Entry 51 is flagged as missing from the e-text.
- **E2-3 "pūrṇa" Moon: Fixed.** The default is `purnima`: tithi 15 (168° ≤ e < 180°) or ctx tithi == 15. Tithis are 12° each, so tithi 15 is exactly 168–180°. The text gives no degree edge, so this is marked Interp, which is correct. The Saravali 11.3 "āpūryamāṇa" reading is kept as `shukla_any`. **Confirmed.**
- **E2-7 JB 16.12: Fixed.** The default is `conjunctive`: nakshatra AND vargottama AND full, with Tripushkara as a separate clause.
  - Verse (redteam/src/jb16): "dāsre 'gnibhe vā gurubhe śaśāṅke vargottame pūrṇakalākalāpe tripuṣkare śītakare hi riṣṭaṃ … layaṃ prayāti". The only "vā" falls between the nakshatras, and the Moon is named again ("śītakare") before Tripushkara, which supports the split.
  - **Confirmed (Interp).** `disjunctive` is available as an option.
- E2-10 (the Saravali 12.3 label) is fixed in the docstring as a general bhanga.
- E2-12 gaps are listed in the docstring as not coded.
- **E2-13 is still Unverified:** HS 5.49–51, SC 11, PD 27.2, Jataka Tattva. All are off by default.

## Specific checks
4. **Even-sign shashtyamsha – Confirmed.**
   - BPHS 6.40 (par0110.itx L466) reads "same bhe vyatyayāj jñeyāḥ ṣaṣṭyaṃśeśāḥ", i.e. reversed in even signs.
   - In the code, `61-k` is applied to odd sign-index signs (Taurus, Gemini…) and handled correctly.
   - The `swap_nature` option (Sastri on PD 3.5 "samabhe viparyayam") is a legitimate alternate: "viparyaya" can mean either reversal of order or reversal of nature.
5. **Full Moon / JB 16.12:** see E2-3 and E2-7 above. Both are Confirmed (Interp).
6. **BPHS 10.9 literal mode:** see E2-1. Confirmed. Note that "tadbhāvotthaphalaṃ na tat" is reported only as bhava info; no result-suppression is modelled, which is acceptable.
7. **Pravrajya order table – Confirmed Arsha.**
   - BPHS 79.2–3 (par7180.itx L387–389) reads: "caturādibhir ekasthaiḥ pravrajyā balibhiḥ samāḥ / ravyādibhis tapasvī ca kapālī raktavastrabhṛt / ekadaṇḍī yatiś cakradharo nirgranthikaḥ kramāt". This matches `_PRAVRAJYA_ORDER` exactly.
   - BPHS is the Parashari (Arsha) text, so the `bphs_79` default is correct.
   - The BJ, Saravali and PD tables are paraphrases (labelled as such) and are given as alternates.

## Counts
Confirmed 7 (6.40, purnima, JB 16.12, 10.9 literal, BPHS 79 table, E2-2, E2-10) · Downgrade 0 · Overturned 0 · Unverified 1 group (E2-13, options off) · New 0.

## Go/no-go
**GO.** The default-off options under E2-13 should be spot-checked before anyone enables them.
