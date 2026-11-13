# PASS7D_REPORT

Pass7d applied 2026-11-12 11:28 IST; resumed and finished 2026-11-13 17:47 IST. Research only: no edits to architecture/, no commits. validation_ok=True (validation.json → pass7d, 22 checks).

## Resume

At the stop, rules.json, precedence_pass7.json, conflicts_pass7.json and conflicts_pass7d.json had been written; changes.json, validation.json and CHANGELOG.md were still at the pass7c state, and the derived pages, matrix and coverage files were still from pass7. rules.json was valid JSON. A dry re-run of `pass7d_work/apply7d.py` from `revisions/pass7c_snapshot/` reproduced all four files byte-for-byte, so nothing was restored and nothing was applied twice.

## Counts

- Records: 1886 in 59 activities; 1753 active (not source bundles or exclusions).

- Records changed: 19 (2 are source bundles); field changes: 72; records moved: 1; factor changes: 1. Every before value is in `pass7d_history` and equals the pass7c snapshot.

- Changed IDs: ANNAPRASHANA-017, CRADLING-001, CRADLING-001-P3C01, GRIHA_PRAVESH_AFTER_TRAVEL-002, GRIHA_PRAVESH_NEW-002-P3C01, GRIHA_PRAVESH_NEW-002-P3C02, JATAKARMA-004-P3C01, JATAKARMA-004-P3C02, JATAKARMA-004-P3C03, SAGAI_VAGDANA-048, SIMANTONNAYANA-012, SIMANTONNAYANA-022, SURGERY_MEDICAL-001, SURGERY_MEDICAL-001-P3C05, SURGERY_MEDICAL-005, TRAVEL-011, VIVAH-022, VIVAH-187, VIVAH-188.

- Pair-tag changes: 6 — GRIHA_PRAVESH_AFTER_TRAVEL-002 related_rite_context_not_activity_named → direct_activity; GRIHA_PRAVESH_NEW-002-P3C01 general_entry_rule_entry_type_not_specified → direct_activity; GRIHA_PRAVESH_NEW-002-P3C02 general_entry_rule_entry_type_not_specified → direct_activity; JATAKARMA-004-P3C01 unresolved → direct_activity; JATAKARMA-004-P3C02 unresolved → direct_activity; JATAKARMA-004-P3C03 unresolved → direct_activity.

- Active unresolved: 21 → 18. direct_activity: 1517 → 1523. general_entry_rule_entry_type_not_specified: 90 → 88. related_rite_context_not_activity_named: 11 → 10.

- Wording changes in other files: 2 (precedence_pass7.json statement for VIVAH-188; conflicts_pass7.json P7-C09 title), with history. New conflicts: 3 (P7D-C01..C03). Notes: 3 (P7D-N01..N03).

- Regenerated: 59 activity pages, activity_factor_matrix.json/.tsv (1 cell change: cradling/masa A→U, because CRADLING-001-P3C01 is now event_relative_day), coverage_pass7.tsv (recomputed against the pass6 snapshot, so changed_existing now includes the 7b/7c/7d changes) and new coverage_pass7d.tsv.

## Scope items

1. **7 quote/rule/filing conflicts corrected to the page reading** (pass7c_quote_conflict_status=corrected_in_pass7d): VIVAH-022, SIMANTONNAYANA-022, TRAVEL-011 (quote "निन्द्यं" is not on VVS p.28; now "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।"); SIMANTONNAYANA-012 (Piyushadhara limit: a time free of Venus combustion where three times are allowed; no fault only when family custom fixes the time); ANNAPRASHANA-017 ("संवत्सरे वा", gloss "वर्ष पर्यन्त"; not "after a year"); CRADLING-001-P3C01 (MC 5.15 days 32/12/16/18/10, the same set as Ganapati; factor masa→event_relative_day; bundle CRADLING-001 interpretation fixed); GRIHA_PRAVESH_AFTER_TRAVEL-002 (a king entering a city, not a house: moved to travel after TRAVEL-019, direct_activity, ID kept).

2. GRIHA_PRAVESH_NEW-002-P3C01/-P3C02 → direct_activity (MC 13.1 "नृपतेर्नवे गृहे").

3. SURGERY_MEDICAL-005 (Raman p.167) and -001-P3C05 (KP p.162): the 4th/9th/14th are PRESCRIBED, not avoided (pass7d_polarity=prescribed_not_avoided; bundle -001 wording too). No surgery record avoids them (P7D-N03).

4. VIVAH-187/-188 (and SAGAI_VAGDANA-048 scope_note, which had the same wording): "even on the death of the parents (mother and father)" (पित्रोर्मरणेपि; पित्रोः = मातापित्रोः; अपि = even, not only).

5. **Dharmasindhu jatakarma — settled, all 3 direct_activity.** The section "धर्मसिंधु - जातकर्मसंस्कारविधि" (TransLiteral Marathi, the cited URL; `sources/pass7d/z80512021020_body.txt`) gives the quotes (VQ); the Khemraj 1907 Sanskrit print, p.144 "अथ जातकर्म" (page image n172), is the TRANSCRIBED witness. P3C01: a dikshita does not perform jatakarma until after the avabhritha bath (Marathi prints "अवमृथ", Sanskrit "अवभृथस्नानांते"). P3C02: some say that after a birth during death-impurity, jatakarma is done when the impurity ends ("केचिन्मृताशौचे…"). P3C03: a birth during another sapinda's impurity gives the father immediate purity for bath, gifts and jatakarma. The Marathi says this is birth impurity ("सपिंडाचें सोयर"); the Sanskrit says "अन्यसपिंडाशौचमध्ये" and does not name the kind of impurity. Kept verbatim as P7D-C03, unresolved.

6. **J12** — see below.

## J12 results (j12_verification_pass7d.json/.md)

**(a) Lord tables stated in the corpus**, quoted verbatim: MC 2.1 (Wikisource e-text, lines 200–203; 28 lords, "क्रमात्"), BS 97.4–5 (GRETIL; 28 lords), and VVS vol.1 14.1, printed p.201 (page image; root verse 27 lords, Hindi gloss 28 "अभिजित् सहित"). There are also two decoding glosses: the VMO p.246 gloss on Shripati, and the NS 1906 p.74 Hindi gloss. Result: **22/22 MC clean-text decodings confirmed, 0 corrected, 0 uncertain.** Verbatim differences: (i) count — VVS root has no Brahma/Abhijit, MC has "विधि", BS has "brahmā"; (ii) synonyms for 18 nakshatras (e.g. Ashlesha उरग | phaṇi | वाताशाः; Jyeshtha इन्द्र | śakra | सुरप; Shravana गोविन्द | hari | विष्णु); (iii) no text gives a different deity for the same nakshatra. Some decodings rest on a synonym or a gloss rather than the same word in a table: आग्नेय (वह्नि/dahana; VVS gloss "अग्नि"; VVS p.203 Kashyapa "अग्निभे" under the Krittika head), अहि (no table has "अहि"; the NS gloss decodes "मूलेंद्राह्यार्द्रभं" as "मूल ज्येष्ठा आश्लेषा आर्द्रा"), and अन्त्य (ordinal: last = पूषा).

**(b) OCR-damaged readings against page images: 32 items checked, 31 confirmed, 1 corrected, 0 still uncertain.** By group: {"NS": 23, "VMO": 7, "VM 1.17": 1, "VVS": 1}. On the count: The brief counts 21 OCR-damaged readings. The J12 file lists, for these four sources: Narada Samhita 1906, 23 decoded tokens in 7 definitions (20 written "token -> nakshatra" and 3 bare names: चित्रा, मूल, आर्द्रा); Viramitrodaya gloss, 7 group readings; Vidyamadhaviya 1.17, one root reading shared by 5 definitions; VVS सुरसचिव, 1. 20 arrowed NS tokens + सुरसचिव = 21, which may be the brief's count; all 32 items were checked so none is missed.

- Narada Samhita 1906 p.74 (pdf 84): all 23 tokens confirmed. The J12 note on अम्बुप needs amending: it is legible on the 1906 page itself ("…दित्यंबुप…"), not only in the parallel. The OCR "शशिभशुप्रं" is "शशिभमुग्रं". The Hindi gloss differs: it puts भरणी in साधारण ("विशाखा, भरणी, कृत्तिका") and gives no ugra list.

- Viramitrodaya p.246 (leaf 126): all 7 group readings confirmed.

- Vidyamadhaviya 1.17 (p.28, commentary p.29): **corrected.** The "extra चर" is in the print and the metre needs it. The commentary explains it ("अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय", an ubhaya sign being sthira in its first half and chara in the second). The decodings for the 5 sign definitions are confirmed.

- VVS सुरसचिव (p.211, pdf 239): confirmed ("सुरसचिवाश्विनिहस्तताराः"); Brihaspati = Pushya via the VVS table "अङ्गिरा", glossed "(बृहस्पति)".

## For the Rule Architect

- The research rules.json changes are **not** in architecture/pair_support_tags.json, which still has the old values for GRIHA_PRAVESH_NEW-002-P3C01/-P3C02 (general_entry…), GRIHA_PRAVESH_AFTER_TRAVEL-002 (related_rite…) and JATAKARMA-004-P3C01..03 (unresolved). Frozen values win in pair_tags.py, so these need an explicit update to take effect.

- GRIHA_PRAVESH_AFTER_TRAVEL-002 moved to travel (city entry by a king on the departure day; overlaps TRAVEL-019, P7D-N02). CRADLING-001-P3C01 factor masa→event_relative_day (the cradling masa cell is now U). Interpretation changes in 13 records, including the corrected quotes for VIVAH-022, SIMANTONNAYANA-022 and TRAVEL-011 and the surgery polarity.

- New unresolved conflicts: P7D-C01 (simanta: Raman ignores combustion; Piyushadhara limits it), P7D-C02 (annaprashana year: VVS "up to a year" vs Narada "when the year is complete"), P7D-C03 (jatakarma impurity, Marathi vs Sanskrit).

- J12: correct the VM 1.17 note (not OCR); amend the NS अम्बुप note; consider the NS gloss's भरणी in साधारण (gloss only, the Sanskrit does not say it); the VVS root lord list has 27 entries (Abhijit only in the gloss); the MC e-text has a corrupt "अहिर्बुÞय" (अहिर्बुध्न्य; affects no decoding); the VM commentary's half-sthira/half-chara reading of ubhaya signs is a possible new definition point.

- Narada Purana DEF-STAR-CHARA-NP/UGRA-NP stay READING_UNCERTAIN (out of scope); the NS page ("वस्वादित्यंबुपस्वाति", "पूर्वामघांतकम्") suggests what the corrupt GRETIL readings are, but does not settle them.

- architecture/: architecture/ differs from the pass7d start manifest (0 changed/removed, 1 added): ['architecture/J12_DECODINGS_FOR_REVIEW.md'] — pass7d scripts never write there (concurrent Rule Architect work). Between the pass7c and pass7d start manifests: {"added": 41, "removed": 0, "changed": 26} (concurrent work, not this pass). The J12 file was read only; it was unchanged during the check (mtime 2026-11-12 11:25 IST).

- Still unresolved (18 active): SIMANTONNAYANA-005-P3C01/-P3C02, CHHATHI_SHASHTHI_PUJA-012, VEHICLE_PURCHASE-002-P3C01/-P3C02, -003-P3C02/-P3C03, GOLD_JEWELLERY_PURCHASE-002, CONTRACTS-001/-008/-009/-010/-011/-017/-018/-019/-021, TRAVEL-010 (reasons unchanged from pass7c).

## Files

rules.json, precedence_pass7.json, conflicts_pass7.json, conflicts_pass7d.json, j12_verification_pass7d.json/.md, 59 activity .md pages, activity_factor_matrix.json/.tsv, coverage_pass7.tsv, coverage_pass7d.tsv, validation.json (pass7d), changes.json (pass7d), CHANGELOG.md (# Pass7d), sources/pass7d/ (transcriptions_pass7d.txt and page images), pass7d_work/ (edits7d, apply7d, j12_verify, regen7d, finalize7d, report7d), revisions/pass7d_snapshot/.
