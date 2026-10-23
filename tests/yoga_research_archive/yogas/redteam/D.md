# Red-team — Batch D (audit_D.md, patches/batch_D.patch, tests/test_batch_D.py)
Date: 2026-10-23 (IST). The audit, code and patch were not modified.
Fetched live from vedicpupil:
- BPHS 36 → src/bphs36.txt
- BPHS 29 (Arudha) → src/bphs29.txt
- BPHS 7 → src/bphs7.txt
- PD 6.14/6.28/6.44 (verse pages)

Also checked: Sastri's PD 6.44 (https://siva.sh/phaladeepika/6/44) and Raman 1947 (archive.org OCR, /workspace/audit_C/src/raman_flat.txt).

## Executive judgment
On the BPHS 36 yogas the **patch matches the Sanskrit better than audit_D.md's own summary table does**. The table misstates three rules that the code implements correctly:
- **Kahala:** the table says "L4 & L9". BPHS 36.9 says "सुखेशेज्यौ", the 4th lord and Jupiter, and the code uses Jupiter.
- **Bheri:** the table says "L10 strong". 36.15 says "भाग्यपे", the 9th lord, which the code uses.
- **Lakshmi:** the table says "kendra/kona". 36.27 says kendra only, which the code uses.

All Discrepancy verdicts I checked against BPHS 36 are Confirmed. Three items are Downgrade to Alternate:
- **PD 6.44 bhava yogas:** the patch defaults to Sastri's "or". The Sanskrit is a run of instrumentals with no "वा", and vedicpupil reads "and".
- **Bheri occupancy:** the old exclusive reading (all seven planets only in 1/2/7/12) is a defensible alternate that the patch does not offer.
- **Srinatha:** Raman reads "10th lord in the 9th". BPHS 36.18 reads "joined with the 9th lord".

Every yoga that rests only on DB/Nadi/Lomasa citations is Unverified, which the audit itself admits. "Strong" is still the dignity proxy (own/MT/exalted) and is not derived from a verse.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| D-1 | Chamara | Discrepancy | BPHS 36.11 | "लग्नेशे तुङ्गगे केन्द्रे गुरुदृष्टे तु चामरः । शुभद्वये विलग्ने वा नवमे दशमे मदे" https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-36 | **Confirmed** | "Together": the verse does not say whether the two benefics must share one house | Add an option allowing them to be spread across the houses |
| D-2 | Kahala | Discrepancy | BPHS 36.9; Raman #15 | BPHS: "सुखेशेज्यौ मिथः केन्द्रगतौ बलिनि लग्नपे । काहलो वा स्वभोच्चस्थे सुखेशे कर्मपान्विते". Raman: "Lords of the fourth and ninth… in Kendras from each other"; 2nd branch "conjoined with or aspected by" | **Confirmed** (code default = Jupiter; Raman/JP = option). The audit table text is wrong (says L4 & L9 default). | — | Correct the audit table. Code OK. |
| D-3 | Parvata | Discrepancy | BPHS 36.7; Raman #14 | BPHS: "सप्तमे चाऽष्टमे शुद्धे शुभग्रहयुतेऽथवा । केन्द्रेषु शुभयुक्तेषु". Raman: 6th & 8th; "According to some… lords of Lagna and the 12th… mutual Kendras" | **Confirmed**, with alternates as options | "aspected by a natural friend" in the lord variant (attributed to Santhanam's note; not verified) | Verify Santhanam note 3 |
| D-4 | Shankha | Discrepancy | BPHS 36.13; Raman | "सबले लग्नपे पुत्रषष्ठपौ केन्द्रगौ मिथः । शंखो वा लग्नकर्मेशौ चरे बलिनि भाग्यपे"; Raman agrees on branch 1 | **Confirmed** | Dignity proxy for "सबले" | Mark the proxy as operational |
| D-5 | Bheri | Discrepancy | BPHS 36.15; Raman | "सबले भाग्यपे भेरी खगैः स्वान्त्योदयास्तगैः । सबले भाग्यपे वाऽसौ केन्द्रे शुक्रेज्यलग्नपैः". Raman gives the Venus/L1/Jupiter + strong-9th-lord branch | **Confirmed** (code uses L9). The audit table says "L10" (error). The old exclusive reading is a **Downgrade to Alternate**. | "Each house occupied" vs "planets only there" are both readings | Add a bheri_exclusive option |
| D-6 | Mridanga | Correct after fix | BPHS 36.17 | "सबले लग्नपे खेटाः केन्द्रे कोणे स्वभोच्चगाः" | **Confirmed** | "≥2 planets": the verse gives no number | Note it |
| D-7 | Sarada | Discrepancy (single conjunctive list) | BPHS 36.19 | "कर्मेशे सुतगे केन्द्रे बुधेऽर्के सबले स्वभे । चन्द्रात् कोणे गुरौ ज्ञे वा कुजे लाभे च शारदः" | **Confirmed** | — | Apply |
| D-8 | Matsya | Discrepancy | BPHS 36.21 | "धर्मलग्नगते सौम्ये पञ्चमे सदसद्युते । पापे च चतुरस्रस्थे" | **Confirmed** | — | Apply |
| D-9 | Kurma | Discrepancy | BPHS 36.23 | "पुत्रारिमदगाः सौम्याः स्वभोच्चसुहृदंशगाः । त्रिलाभोदयगाः पापाः … स्वभोच्चगाः" | **Confirmed**. Whether "-अंश" governs own/exalted too is a compound-scope question; the option covers it. | — | — |
| D-10 | Khadga | Discrepancy | BPHS 36.25 | "भाग्येशे धनभावास्थे धनेशे भाग्यभावगे । लग्नेशे केन्द्रकोणस्थे" | **Confirmed** | — | Apply |
| D-11 | Lakshmi | Correct after fix | BPHS 36.27 | "केन्द्रे मूलत्रिकोणस्ते भाग्येशे वा स्वभोच्चगे । लग्नाधिपे बलाढ्ये" | **Confirmed** (code: kendra only). The audit table "kendra/kona" is a typo. | Dignity proxy for "बलाढ्य" | Fix the audit text |
| D-12 | Kusuma | Discrepancy (movable lagna) | BPHS 36.29; Raman | "लग्ने स्थिरे भृगौ केन्द्रे चन्द्रकोणे शुभान्विते । मानस्थानगते सौरे". Raman gives a different version (Jupiter in lagna, Moon in 7th, Sun in 2nd) | **Confirmed**. Raman is an option. | — | — |
| D-13 | Srinatha | Correct | BPHS 36.18; Raman | BPHS: "कामेशे कर्मगे तुङ्गे कर्मेशे भाग्यपान्विते". Raman: "lord of the 10th is in the 9th" | **Confirmed**. Raman's version is a **Downgrade to Alternate** (not offered). | — | Add an option |
| D-14 | Srikantha / Virinchi | Discrepancy | PD 6.28 | "लग्नाधीश्वरभास्करामृतकराः केन्द्रत्रिकोणाश्रिताः । स्वोच्चस्वर्क्षसुहृद्गृहानुपगताः" https://vedicpupil.in/library/books/phaladipika/chapter-6/verse-28 | **Confirmed** | — | — |
| D-15 | Mahabhagya | Discrepancy | PD 6.14 | "ओजेष्वर्केन्दुलग्नान्यजनि दिवि पुमंश्चेन्महाभाग्ययोगः । स्त्रीणान्तद्व्यत्यये…" | **Confirmed** | "No gender → not formed" and the exact horizon day/night test are operational | Note it |
| D-16 | Dhenu…Khyati, Bhagya (bhava yogas) | Discrepancy | PD 6.44 | Sanskrit: "भावैः सौम्ययुतेक्षितैस्तदधिपैः सुस्थानगैर्भास्वरैः स्वोच्चस्वर्क्षगतैः" (no वा). vedicpupil: "and". Sastri: "occupying good houses **or** being brilliant and in their exaltation" | Verdict **Confirmed**. Patch default "or" is a **Downgrade to Alternate**: the Sanskrit favours the conjunctive reading (option pd_bhava_conjunctive). | — | Consider defaulting to conjunctive, or flag the choice for Jayesh |
| D-17 | Vishnu | Discrepancy | Raman #62 | OCR: "The combination of the 9th and 10th lords… occurring in the 2nd, combined with the Amsa lord" | **Confirmed** | — | — |
| D-18 | Sreemanta | Discrepancy | BPHS Arudha; JS 1.3.2 | BPHS 29.8: "पदादेकादशे स्थाने ग्रहैर्युक्तोऽथवेक्षिते" → 29.9 "धनवान् जायते" https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-29 | **Confirmed** (the name "Sreemanta" is the DB label) | — | — |
| D-19 | Dasavarga yogas (Parijata…Sridhama) | Stub / Discrepancy (D4 instead of D60) | BPHS 7.20 | "दशवर्गां दिगंशाढ्याः कलांशाः षष्टिभागकाः" (Dashavarga includes D10, D16, D60) | Use D60: **Confirmed**. Combust/defeated exclusion and AL kendra-lord signs: **Unverified** (verse not located) | Possibly the gates | Locate the Vaiseshikamsa verse |
| D-20 | Harihara-Brahma rewire | Wrong-dispatch | BPHS 36 | Not re-located in my fetch | **Unverified** | — | — |
| D-21 | Devendra, Vidya, Lakshmi-Narayana, Ashta Lakshmi, Bhu Dhana, Brahmanda Buddhi, Guru Gangadhara, Makuta | Discrepancy | DB only (Nadi/Lomasa) | Primary text not available | **Unverified** (8) | Every DB rule | Hold behind a "DB-only" flag |
| D-22 | Amsavatara, Dattatreya, Sanjeevani, Sivaraja, Tejo Agni, Satkalatra, Paramparagat Vivah, Sharada, Brihat Dhana, Rashmi, Subharya | No change / OPEN | DB | — | **Unverified** | — | — |
| D-23 | Dead methods (Gouri = Raman #28; Chatussagara = Raman #8) | fixed/left | Raman | Gouri was verified in batch C (Raman #28) | **Confirmed** | — | — |

## Notes
- The patch uses dignity (own/MT/exalted) as the strength test for "बलिनि / सबले / बलाढ्य" throughout. That is operational, not textual; BPHS gives shadbala.
- Nodes are counted as occupants in Bheri (citing "BPHS 3.10"). This is inconsistent with batch B, which excluded nodes for Nabhasa. Raise the policy question.
- Moon paksha is pluggable (default 0–180°). Same open issue as B-6.

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- **D-19 gates → RESOLVED.** BPHS ch.6 (par0110.itx L490–493), Saptavarga/Dasavarga list 6.45–51 (Parijata…Shridhama).
  - 6.52 "svochchamUlatrikoNasvabhavanAdhipateH shubhAH | svAruDhAt kendranAthAnAM vargA grAhyAH": the vargas of the lords of kendras from one's own arudha count.
  - 6.53 "asta~NgatA grahajitA nIchagA durbalAshcha ye | shayanAdigatAstebhya utpannA yoganAshakAH": combust, defeated in war, debilitated, weak, or in shayana and similar avasthas destroy the yoga.
  - So the combust/defeated exclusion and the AL kendra-lord signs are **Confirmed**. Debilitated, weak and shayana are also listed; check that the code covers them.
- **D-20 Harihara/Hari/Hara/Brahma → source located.** BPHS 36.35–36 (par3140.itx L607–609):
  - Hari: benefics in "svAntyAShTa" (2, 12, 8) from the 2nd lord.
  - Hara: "bandhudharmAShTa" (4, 9, 8) from the 7th lord.
  - Brahma: "bandhukarmAya" (4, 10, 11) from the lagna lord.
  - The rewire target sets match. I did not re-check the code's dispatch: Unverified.
- **D-21/D-22 DB-only:** still Unverified. No hits in the BPHS/PD/JP/BJ/LJ/CC e-texts.
