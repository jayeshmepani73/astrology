# Red-team — Batch A (audit_A.md, audit_A_trees.md)
Date: 2026-10-23 (IST). The audits, code and patches were not modified.

## Executive judgment
Most of Batch A's "Wrong" verdicts hold up against the Sanskrit. Two patch defaults go against the BPHS text:
- **Kalanidhi:** the patch deletes the "Jupiter in a sign of Mercury/Venus" branch.
- **Kalpadruma:** own sign is excluded by default.

audit_A_trees also says no verse supports the old Kemadruma "Moon in kendra" cancellation, but Phaladeepika 6.5 does. Amala, Subha/Asubha, Hara, Kemadruma conjunction scope and Lagnadhi malefic purity are confirmed.

Sources:
- BPHS: https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-N/verse-M
- PD: …/phaladipika/…
- JP: …/jataka-parijata/…
- Cached copies are in redteam/src/.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| A-1 | Kalanidhi | Wrong (sign branch is an error; needs yuti/drishti of Me & Ve) | BPHS 36.31-32 | "…क्षत्रे तयोर्वा सम्प्रप्ते…" (or having gone to the sign of those two). BPHS ch.36 v.31. JP 7.158 also has the sign OR-branch. | **Overturned (in part)**. The sign branch is Arsha. The missing yuti/drishti branch is a real gap (Confirmed). | Patch docstring "does NOT form the yoga (prior engine error)" | Restore the sign branch as an OR. Keep the yuti_or_drishti branch. |
| A-2 | Kalpadruma | Wrong (own sign not in BPHS) | BPHS 36.33 | "केन्द्रे कोणे स्वतुङ्गे वा". vedicpupil renders it "own or exalted". The same compound in JP 7.156 is rendered "own exaltation". | **Downgrade to Alternate** | That "svatuṅga" can only mean exaltation | Make the default accept own sign, or present both readings. The option already exists. |
| A-3 | Amala | Wrong (code needs exactly one planet) | BPHS 36.5; PD 6.19; JP 7.118 | BPHS 36.5 "केवलैश्च शुभैः" (only benefics) in the 10th from lagna and (tathā) from the Moon. PD and JP: from the Moon OR the lagna. | **Confirmed** (the "exactly one" rule is wrong). AND vs OR is an edition choice, so OR is a Downgrade. | — | Accept 1+ benefics with no malefic. Expose an AND/OR option. |
| A-4 | Subha / Asubha | Wrong | BPHS 36.1 | "लग्ने शुभयुते … व्ययस्वगैः" means benefics in the lagna, OR in the 12th and 2nd. | **Confirmed** | — | Apply as audited |
| A-5 | Gaja-Kesari | Discrepancy (lagna kendra missing) | BPHS 36.3; PD 6.14; JP 7.116 | BPHS counts from lagna/Moon. PD 6.14 and JP 7.116 count Jupiter in a kendra from the Moon. | **Confirmed** (BPHS). The old Moon-only rule is a **Downgrade to Alternate** (PD/JP). | Guest-centric enemy-sign basis, combust orbs, rejection of a debilitated Moon | Keep the Moon-only rule as an option. Mark the extra gates as operational. |
| A-6 | Hara | Wrong | BPHS 36.35 | Benefics in the 4th, 9th and 8th from the 7th lord | **Confirmed** | — | Apply |
| A-7 | Lagnadhi | Wrong (houses 6/7/8 → 7/8; malefic check missing) | BPHS 36.37; JP 7.114 | BPHS: benefics in 7/8 from lagna, no malefic. JP 7.114: 6/7/8, no malefic, none in the 4th. | Houses: **Downgrade to Alternate** (code matches JP). Missing malefic check: **Confirmed**. | — | Make the house set an option (BPHS 7/8 vs JP 6/7/8). Add the malefic check. |
| A-8 | Adhi | Correct | BPHS 37.5 | 6/7/8 from the Moon | Agree | — | — |
| A-9 | Vasumati | Discrepancy (upachaya from Moon or lagna) | BPHS 37.6; PD 6.19 | BPHS "वृद्धिगतैः": vedicpupil reads 11th; Santhanam reads upachayas. PD 6.19 reads upachayas from the Moon or lagna. | **Confirmed** (supported by PD) | — | Apply, with a note on the BPHS reading |
| A-10 | Kemadruma (formation) | Wrong (only 2nd/12th checked; conjunction ignored) | BPHS 37.11 | "चन्द्रादाद्यधनाऽन्त्यस्थो" covers the 1st, 2nd and 12th from the Moon | **Confirmed** | — | Apply |
| A-11 | Kemadruma (cancellation, Moon/planets in kendra) | audit_A_trees: old Moon-in-kendra cancellation "no verse located" | BPHS 37.11-12; PD 6.5 | PD 6.5: no Kemadruma when the Moon is in a kendra or joined by a planet | **Overturned** (the audit statement is wrong; the old cancellation is sourced). The lagna-kendra clause is a **Downgrade** ("or" in vedicpupil vs cancellation in Santhanam). | — | Keep the PD 6.5 cancellation as an option. Correct audit_A_trees. |
| A-12 | Pancha Mahapurusha | Discrepancy (from Moon too; strength) | PD 6.1/6.4; JP 7.59 | PD counts from the lagna or Moon. JP 7.59 has "बलिष्ठाः" (strong). | **Confirmed** | Combust gate as the measure of strength (the auditor flagged it) | Keep the combust gate as an option |
| A-x | Items resting only on BNN or other un-fetched texts | various | — | Not fetched | **Unverified** | — | Re-check against a primary text |

## Notes
- The Kalanidhi patch's own docstring says "Sanskrit wording not independently verified". The red-team fetch shows the verse contains the "वा" sign branch.
- No quotes were fabricated. Every Sanskrit quote above comes from the vedicpupil verse pages cached in redteam/src/verses/ and redteam/src/bphs*.txt.

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- **A-x BNN/Atri items:** still Unverified. The round-2 library has no BNN or Atri e-text.
- **A-5 GK gates:** BPHS 36.3 checked in sanskritdocuments par3140.itx: "nIchAstArigR^ihairhIne". The gates are now Confirmed (see A_v2.md).
