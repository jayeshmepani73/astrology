# Red-team: Batch G v2

**Scope:** audit_G.md, audit_G/patches/batch_G_garga_nadi_jaimini.patch, tests.
**Date:** 2026-10-23 IST. I did not modify any audit, code or patch.

**Sources:**
- bphs/SANSKRITDOCS_par2130.itx (BPHS 27, 29, 30)
- phaladeepika itx (PD 6.19, 6.26)
- Garga Hora (Santhanam OCR)

## Table
| ID | Item | Primary text (quote) | Classification | Note / action |
|---|---|---|---|---|
| G2-1 | BPHS 27 sthāna-bala minimums 165/133/96 | BPHS 27 (itx L692–697): "gurusaumyaravINAM tu bhUtaShaT.hkendavo… sitendvostryagnichandrAshcha… bhaumamandayoH ShaNNava kramAt". Read right to left as word-numerals: bhūta-ṣaṭ-indu = 165; tri-agni-candra = 133; ṣaṇ-nava = 96. The verse lists the order "sthAna-dik-cheShTA-samayA-ayane". | **Confirmed.** In this edition the verses are 27.34–36. | Same verse group gives dik 35/50/30, ceṣṭā 50/30/40, kāla 112/100/67, ayana 30/40/20. |
| G2-1b | BPHS 27.32 pinda minimums (used by E v2) | "aMkAgnayo.a~NgarAmAshcha khAgnayA karasindhavaH \| navAgnayaH surAstriMshad dashasaMguNitAH" (×10) = 390/360/300/420/390/330/300 | **Confirmed** | — |
| G2-2 | Arudha helper (BPHS 29) | 29.2: count from the lagna to the lord, then the same count from the lord. 29.4–5: "svasthAnaM saptamaM naivaM padaM… madhyaM turyaM kramAt" (a pada in the house itself becomes the 10th; a pada in the 7th becomes the 4th). "turyasthite nAthe turyameva" (lord in the 4th: the pada is the 4th). 29.7: "dvinAthadvibhayorevaM vij~neyaM sabalAvadhi" (dual-lord signs: count to the stronger). | Exceptions: **Confirmed.** **Default co-lords Mars/Saturn: Downgrade.** BPHS 29.7 says to take the stronger lord; it does not say the default is Mars or Saturn. | The **tie-break** (more conjoined planets, then higher degree) is **not in BPHS 29**. It is a Jaimini/K.N. Rao-style convention: **invented relative to BPHS.** Recommend making `co_lord_mode="stronger"` the default, with the tie-break labelled Interp. |
| G2-3 | Upapada = arudha of the 12th | BPHS 30.2: "tanoranucharAdyat syAdupArUDhaM" (the pada of the house "following" the lagna) | **Downgrade to Alternate.** Tradition reads 12th, but "anuchara" also allows the 2nd. | Add an option. JS 1.4.1-3: **Unverified** (no Jaimini e-text). |
| G2-4 | Upapada yoga ("benefics in/aspecting UL") | BPHS 30.3–4: "shubhakheTagR^ihe tasmin shubhagrahayutekShite \| putradArasukhaM pUrNaM" | **Confirmed.** BPHS 30.3–4 does give the benefic-UL result, so the audit's "not a named classical yoga" is too strong. 30.4–5 also gives the malefic case (pravrājaka, no spouse) unless a benefic aspects or joins. | Fine to code it as a result |
| G2-5 | Saraswati: debility ban removed (PD 6.26) | itx L497–498: "shukravAkpatisudhAkarAtmajaiH kendrakoNasahitairdvitIyagaiH \| svochchamitrabhavaneShu vAkpatau vIryage sati sarasvatIritA" | **Confirmed.** No debility ban for Venus or Mercury. Jupiter must be in its own, exaltation or friend's sign and strong, which implicitly excludes a debilitated Jupiter. | "vīryage" read as sthāna-bala ≥165 is an operational Interp.; label it. |
| G2-6 | Pushkala correction (v1 G-8) | PD 6.19 itx L476–478: "janmeshe sahite vilagnapatinA kendre.adhimitrarkShage \| lagnaM pashyati kashchidatra balavAn" | **FIXED / Confirmed** | — |
| G2-7 | Sun in the 9th in Leo, `status="Conditional"` (GH 27) | Santhanam GH 27: "Should the Sun be in the 9th in Leo, the native will not have surviving co-born. If, however, one exists, he becomes a king." Santhanam's preface: "if one co-born exists **he** reaches a high position". | **Downgrade to Alternate.** "he" probably refers to the **co-born**, not the native. Treating it as the native's rajayoga, even conditionally, is one reading. No Sanskrit GH e-text exists. | Label it "royal result may attach to the co-born". Mainly an arishta for siblings. |
| G2-8 | GH 21 strength: default BPHS 27.34–35 | See G2-1 | **FIXED / Confirmed** (v1 G-3) | — |
| G2-9 | GH 33/35/56-59/63-65; Vahan/Prasada | No Garga Hora e-text | **Still Unverified** | — |
| G2-10 | Tests | Not run (box environment) | Process gap | Re-run |

## v1 → v2
- G-3: **FIXED.**
- G-8: **FIXED.**
- G-1, G-2, G-4, G-5, G-6: unchanged, Confirmed.
- G-7 and G-9: **OPEN** (Unverified).

## Go / no-go
**Conditional GO**, provided:
1. the co-lord default is changed to "stronger" (or documented as Interp.);
2. the GH 27 label is adjusted;
3. the tests are re-run.
