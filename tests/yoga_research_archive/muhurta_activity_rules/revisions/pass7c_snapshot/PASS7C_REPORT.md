# PASS7C REPORT — quote re-read of the 583 unresolved records + P7-EDGE-001 fix

2026-11-12 11:17 IST. Research only. No commits. `architecture/` was not edited. Snapshot of the pass-7b state: `revisions/pass7b_snapshot/`. IDs unchanged (1886 records; no ID added, removed or moved). No rule, interpretation, factor, citation or status field was changed.

## What was done

- I re-read the cited page or verse for each of the **583** records that pass 7b left `unresolved`, using only sources already in `sources/`. Each decided record now has a quote found on that page and a `source_activity_pair_support` tag.
- No parent record's quote was borrowed. Every quote was string-checked (after NFC and whitespace normalisation) against its local copy. Each MC quote was also checked to lie inside the cited verse (`pass7c_work/apply7c.py`, 0 problems).
- How quotes were obtained: **VQ 397** (typed e-text: MC Wikisource, GRETIL grhya/dharma texts, TransLiteral Dharmasindhu/Nirnayasindhu, Brahmakarmasamuccaya, BVP). **TRANSCRIBED 165** (read from page images: Raman 1948, Vriddha Vasishtha Samhita, Piyushadhara, Kalaprakasika, Muhurta Martanda). Short transcriptions are in `sources/pass7c/transcriptions_pass7c.txt`, with only the lines quoted.
- Where the record had no quote, the `quote` field was filled (478 records; old `quote_kind` kept in `pass7c_previous_quote_kind`). Where it already had a quote, that quote was left untouched and the page quote went into `pass7c_context_quote` / `pass7c_context_quote_kind` (84 records). 3 of those existing quotes are not on the cited page (see conflicts).
- New per-record fields: `pass7c_quote_locator`, `pass7c_quote_local_copy`, `pass7c_pair_evidence`, `pass7c_quote_conflict`, `pass7c_note`, `pass7c_previous_unresolved_reason`, `pass7c_previous_pair_support_basis/revision`, `pass7c_existing_quote_on_cited_page`, plus `local_copy` where it was absent. `source_activity_pair_support_revision` = `pass7c`.
- Order of work: vivah, simant, griha pravesh (new, old, after travel), travel, sagai, chhathi, then the rest.

## Result for the 583

| new tag | records |
|---|---|
| direct_activity | 493 |
| contextual_activity | 51 |
| unresolved | 21 |
| general_entry_rule_entry_type_not_specified | 14 |
| related_rite_context_not_activity_named | 3 |
| general_rule_all_acts_scope_stated_by_source | 1 |

**562 resolved, 21 still unresolved.** No new tag values were introduced; every value was already in the corpus vocabulary.

Basis "adjacent verse in the same block names the activity" (the quoted verse continues a verse that names the rite): **18** records: GARBHADHANA-005-P3C01, GARBHADHANA-005-P3C02, GARBHADHANA-005-P3C03, GARBHADHANA-005-P3C04, GARBHADHANA-005-P3C05, ANNAPRASHANA-006-P3C01, ANNAPRASHANA-006-P3C02, ANNAPRASHANA-006-P3C03, ANNAPRASHANA-006-P3C04, KARNAVEDHA-004-C01, KARNAVEDHA-004-C02, KARNAVEDHA-004-C03, KARNAVEDHA-004-C04, UPANAYANA-005-P3C06, IDOL_PRATISHTHA-002-P3C01, IDOL_PRATISHTHA-002-P3C02, IDOL_PRATISHTHA-002-P3C03, IDOL_PRATISHTHA-002-P3C04. All other direct tags rest on the verse itself or on a section/chapter heading naming the activity.

## Per-tag counts, all active records (1753), before → after

Key: D=direct_activity, C=contextual_activity, GE=general_entry_rule_entry_type_not_specified, GA=general_rule_all_acts…, GS=general_rule_auspicious_acts…, N=narrative_attestation_not_rule, XR=cross_reference_interp, RR=related_rite_context_not_activity_named.

| scope | D | C | GE | GA | GS | N | XR | RR | neonatal | grhya-paribhasha | no-activity | C-only | unresolved |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **all active** | 1024→1517 | 6→57 | 76→90 | 14→15 | 9→9 | 17→17 | 11→11 | 8→11 | 2→2 | 1→1 | 1→1 | 1→1 | 583→21 |
| vivah | 156→184 | 0→8 | · | 2→3 | 1→1 | 7→7 | · | · | · | 1→1 | 1→1 | · | 37→0 |
| simantonnayana | 131→158 | 0→2 | · | 2→2 | 2→2 | · | 1→1 | · | · | · | · | · | 31→2 |
| griha_pravesh_new | 82→94 | · | 11→25 | 2→2 | 2→2 | · | 3→3 | · | · | · | · | · | 26→0 |
| griha_pravesh_old | 30→33 | · | 31→31 | 2→2 | 2→2 | · | 1→1 | · | · | · | · | · | 3→0 |
| griha_pravesh_after_travel | 50→50 | · | 34→34 | 1→1 | 1→1 | · | · | 8→9 | · | · | · | · | 1→0 |
| travel | 89→112 | 0→3 | · | 2→2 | · | 2→2 | · | · | · | · | · | · | 27→1 |
| sagai_vagdana | 45→48 | · | · | 2→2 | 1→1 | · | 6→6 | · | · | · | · | · | 3→0 |
| chhathi_shashthi_puja | 37→42 | · | · | 1→1 | · | 7→7 | · | · | 2→2 | · | · | · | 6→1 |

Other activities with records re-read:

| activity | D | C | GE | GA | GS | N | XR | RR | neonatal | grhya-paribhasha | no-activity | C-only | unresolved |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pumsavana | 17→43 | · | · | · | · | · | · | · | · | · | · | · | 26→0 |
| garbhadhana | 18→37 | · | · | · | · | · | · | · | · | · | · | · | 19→0 |
| jatakarma | 8→15 | · | · | · | · | · | · | · | · | · | · | · | 10→3 |
| namkarana | 25→35 | · | · | · | · | · | · | · | · | · | · | · | 10→0 |
| nishkramana | 7→15 | · | · | · | · | · | · | · | · | · | · | · | 8→0 |
| annaprashana | 19→44 | 2→4 | · | · | · | · | · | · | · | · | · | · | 27→0 |
| mundan_chudakarana | 21→47 | 0→5 | · | · | · | · | · | · | · | · | · | · | 31→0 |
| karnavedha | 7→21 | · | · | · | · | · | · | · | · | · | · | · | 14→0 |
| vidyarambha | 5→14 | 0→1 | · | · | · | · | · | · | · | · | · | · | 10→0 |
| upanayana | 23→55 | 0→8 | · | · | · | · | · | · | · | · | · | · | 40→0 |
| keshanta | 4→8 | 0→4 | · | · | · | · | · | · | · | · | · | · | 8→0 |
| samavartana | 14→16 | · | · | · | · | · | · | · | · | · | · | · | 2→0 |
| bhoomi_pujan_shilanyas | 17→25 | · | · | · | · | · | · | · | · | · | · | · | 8→0 |
| vastu_shanti | 5→8 | · | · | · | · | · | · | 0→1 | · | · | · | · | 4→0 |
| property_purchase | 3→13 | 0→4 | · | · | · | · | · | · | · | · | · | · | 14→0 |
| vehicle_purchase | 4→4 | · | · | · | · | · | · | · | · | · | · | · | 4→4 |
| gold_jewellery_purchase | 0→2 | · | · | · | · | · | · | · | · | · | · | · | 3→1 |
| business_shop_opening | 7→15 | 1→1 | · | · | · | · | · | · | · | · | · | · | 8→0 |
| new_job | 2→8 | · | · | · | · | · | · | · | · | · | · | · | 6→0 |
| contracts | 11→16 | 0→1 | · | · | · | · | · | · | · | · | · | · | 15→9 |
| surgery_medical | 3→20 | · | · | · | · | · | · | · | · | · | · | · | 17→0 |
| starting_medicine | 10→13 | · | · | · | · | · | · | · | · | · | · | 1→1 | 3→0 |
| sowing | 4→7 | 1→4 | · | · | · | · | · | · | · | · | · | · | 6→0 |
| harvest | 2→7 | 0→3 | · | · | · | · | · | · | · | · | · | · | 8→0 |
| well_digging | 3→14 | · | · | · | · | · | · | 0→1 | · | · | · | · | 12→0 |
| idol_pratishtha | 56→59 | 0→4 | · | · | · | · | · | · | · | · | · | · | 7→0 |
| yajna_havan | 7→14 | 0→1 | · | · | · | · | · | · | · | · | · | · | 8→0 |
| diksha | 3→14 | · | · | · | · | · | · | · | · | · | · | · | 11→0 |
| loans | 11→21 | · | · | · | · | · | · | · | · | · | · | · | 10→0 |
| legal_matters | 1→8 | · | · | · | · | · | · | · | · | · | · | · | 7→0 |
| cradling | 2→5 | · | · | · | · | · | · | · | · | · | · | · | 3→0 |
| upaveshana | 3→8 | · | · | · | · | · | · | · | · | · | · | · | 5→0 |
| tree_planting | 2→4 | · | · | · | · | · | · | · | · | · | · | · | 2→0 |
| ploughing | 6→13 | · | · | · | · | · | · | · | · | · | · | · | 7→0 |
| grain_storage | 2→8 | · | · | · | · | · | · | · | · | · | · | · | 6→0 |
| new_grain_eating | 2→8 | · | · | · | · | · | · | · | · | · | · | · | 6→0 |
| new_clothes | 2→3 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| jewellery_wearing | 2→3 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| jewellery_manufacture | 0→1 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| cattle_trade | 6→7 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| debt_repayment | 4→7 | · | · | · | · | · | · | · | · | · | · | · | 3→0 |
| shaving | 2→3 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| medicine_preparation | 2→15 | · | · | · | · | · | · | · | · | · | · | · | 13→0 |
| bath_after_illness | 0→3 | · | · | · | · | · | · | · | · | · | · | · | 3→0 |
| bride_entry | 10→16 | · | · | · | · | 1→1 | · | · | · | · | · | · | 6→0 |
| dviragamana | 5→12 | · | · | · | · | · | · | · | · | · | · | · | 7→0 |
| royal_coronation | 1→13 | 1→3 | · | · | · | · | · | · | · | · | · | · | 14→0 |
| vedarambha | 0→1 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| upakarma | 35→36 | · | · | · | · | · | · | · | · | · | · | · | 1→0 |
| boat_building | 1→6 | 1→1 | · | · | · | · | · | · | · | · | · | · | 5→0 |
| coin_minting | 0→6 | · | · | · | · | · | · | · | · | · | · | · | 6→0 |

## Remaining unresolved (21), by reason

### activity_not_named (11)

- **SIMANTONNAYANA-005-P3C01** (MC 5.9): re-read MC 5.9 (typed e-text): "स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोरितरकर्मसु भर्तुरेव" names marriage and the CLASS "गर्भसंस्कार", not simanta by name; the verse does not say which rites the class contains
- **SIMANTONNAYANA-005-P3C02** (MC 5.9): re-read MC 5.9 (typed e-text): "स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोरितरकर्मसु भर्तुरेव" names marriage and the CLASS "गर्भसंस्कार", not simanta by name; the verse does not say which rites the class contains
- **GOLD_JEWELLERY_PURCHASE-002** (MC 2.16): MC 2.16 names buying in general ("क्रये शुभाः"); gold/jewellery not named
- **CONTRACTS-001** (BS99.3–4): BS 99.3–4 (GRETIL, VQ "samprīti^mitra^varaṇāni ca kaulave … syuḥ"; "vaṇiji … vaṇig^yutayaḥ") name friendship/choice of friends and commerce, not contracts; record already says thematic only
- **CONTRACTS-008** (MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139): MC 2.16 names buying and selling ("क्रयर्क्षे विक्रयो नेष्टो"), not contracts/agreements; the commentary pages (PDF 138–139) were not re-read because the root verse already fixes the pair
- **CONTRACTS-009** (MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139): MC 2.16 names buying and selling ("क्रयर्क्षे विक्रयो नेष्टो"), not contracts/agreements; the commentary pages (PDF 138–139) were not re-read because the root verse already fixes the pair
- **CONTRACTS-011** (Raman Muhurtha first-edition1948, printed112/PDF105): Raman p.112 (pdf 105, page image re-read) heads the passage "Selling for Profit" ("Tuesday should be avoided. Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling."); contracts/agreements are not named
- **CONTRACTS-017** (Raman Muhurtha1948 printed112/PDF105): Raman p.112 (pdf 105, page image re-read) heads the passage "Selling for Profit" ("Tuesday should be avoided. Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling."); contracts/agreements are not named
- **CONTRACTS-018** (Raman Muhurtha1948 printed112/PDF105): Raman p.112 (pdf 105, page image re-read) heads the passage "Selling for Profit" ("Tuesday should be avoided. Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling."); contracts/agreements are not named
- **CONTRACTS-019** (Raman Muhurtha1948 printed112/PDF105): Raman p.112 (pdf 105, page image re-read) heads the passage "Selling for Profit" ("Tuesday should be avoided. Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling."); contracts/agreements are not named
- **CONTRACTS-021** (MC2.16 commentary printed84–85/PDF138–139): MC 2.16 names buying and selling ("क्रयर्क्षे विक्रयो नेष्टो"), not contracts/agreements; the commentary pages (PDF 138–139) were not re-read because the root verse already fixes the pair

### source_not_in_sources (9)

- **JATAKARMA-004-P3C01** (Dharmasindhu, Jatakarma-samskara-vidhi): the Dharmasindhu "Jatakarma-samskara-vidhi" section is not among the downloaded TransLiteral sections in sources/ (only pumsavana, simanta, namakarana, chaula, adhika); no copy to re-read
- **JATAKARMA-004-P3C02** (Dharmasindhu, Jatakarma-samskara-vidhi): the Dharmasindhu "Jatakarma-samskara-vidhi" section is not among the downloaded TransLiteral sections in sources/ (only pumsavana, simanta, namakarana, chaula, adhika); no copy to re-read
- **JATAKARMA-004-P3C03** (Dharmasindhu, Jatakarma-samskara-vidhi): the Dharmasindhu "Jatakarma-samskara-vidhi" section is not among the downloaded TransLiteral sections in sources/ (only pumsavana, simanta, namakarana, chaula, adhika); no copy to re-read
- **CHHATHI_SHASHTHI_PUJA-012** (Drik Shashthi-puja Hindi note; modern witness): Drik Panchang Hindi Shashthi-puja note (modern web page) has no copy in sources/; nothing to re-read
- **VEHICLE_PURCHASE-002-P3C01** (Drik vehicle purchase notes): Drik Panchang vehicle-purchase notes have no local copy in sources/
- **VEHICLE_PURCHASE-002-P3C02** (Drik vehicle purchase notes): Drik Panchang vehicle-purchase notes have no local copy in sources/
- **VEHICLE_PURCHASE-003-P3C02** (Drik vehicle purchase notes): Drik Panchang vehicle-purchase notes have no local copy in sources/
- **VEHICLE_PURCHASE-003-P3C03** (Drik vehicle purchase notes): Drik Panchang vehicle-purchase notes have no local copy in sources/
- **TRAVEL-010** (Shri BhumaNiketan ShubhMuhurt, Chandra-vasa section): Shri BhumaNiketan ShubhMuhurt (web page, imprint unidentified) has no copy in sources/; nothing to re-read

### no_source_passage (1)

- **CONTRACTS-010** (Editorial disambiguation based on MC2.16–17,27,42 and Manu8.4–7): editorial disambiguation record; there is no single cited page to quote from

## Quotes that contradict the record (rule not changed; flagged in `pass7c_quote_conflict`)

- **VIVAH-022**: QUOTE: existing record quote "निन्द्यं" is NOT on the cited page; the verse reads "शुभं त्वनिष्टं सततं" (अनिष्टं, "inauspicious"); the sense (birth star inauspicious) agrees with the record, the quoted word does not
- **SIMANTONNAYANA-012**: RULE: the same commentary goes on: "यत्र तु सीमन्तादौ चतुर्थषष्ठाष्टममासरूपं कालत्रय विधानं तत्र शुक्रास्तादिदोषरहितः कालो ग्राह्यः सम्भवात्" — for simanta, which has three allowed months, a time free of Venus-combustion etc. is to be taken where possible; no fault only when family custom fixes one time ("कुलाचारवशात्…नियत एव कालो…तदा न दोषः"). The record states combustion is simply not a defect for simanta; the text restricts that.
- **SIMANTONNAYANA-022**: QUOTE: existing record quote "निन्द्यं" is NOT on the cited page; the verse reads "शुभं त्वनिष्टं सततं" (अनिष्टं, "inauspicious"); the sense (birth star inauspicious) agrees with the record, the quoted word does not
- **ANNAPRASHANA-017**: RULE: the record reads the second alternative as "after a year"; the verse has "संवत्सरे वा" ("or in the year") and Raina's Hindi gloss on the same page reads "वर्ष पर्यन्त" ("up to a year"). Neither says "after" a year. Rule not changed.
- **GRIHA_PRAVESH_AFTER_TRAVEL-002**: FILING: record is filed under house entry after travel; the verses speak of entering a city (पुरे), not a house
- **TRAVEL-011**: QUOTE: existing record quote "निन्द्यं" is NOT on the cited page; the verse reads "शुभं त्वनिष्टं सततं" (अनिष्टं, "inauspicious"); the sense (birth star inauspicious) agrees with the record, the quoted word does not
- **CRADLING-001-P3C01**: RULE: MC 5.15 reads "दन्तार्कभूपधृतिदिङ्मितवासरे" = days 32 (दन्त), 12 (अर्क), 16 (भूप), 18 (धृति), 10 (दिक्); the record gives 12/16/6/10 "against Ganapati's differing 18/12/16/10/32" — the typed MC verse itself matches the 32/12/16/18/10 list and has no 6

Also noted, but not counted as conflicts (in `pass7c_note`):
- SURGERY_MEDICAL-005: polarity: Raman PRESCRIBES the 4th/9th/14th (coinciding with the named stars) for commencing surgery; the record interpretation ("rikta 4/9/14") does not state whether they are required or avoided
- SURGERY_MEDICAL-001-P3C05: KP prescribes ("coinciding with") Chathurthi/Navami/Chathurdhasi for surgery; the record's "Rikta 4/9/14" does not state polarity (same as Raman, SURGERY-005)
- DIKSHA-004: same page also has "Magha tends to intellectual growth", confirming the record's note that the print both praises and forbids Magha
- DIKSHA-003-P3C03: print says movable "good", the record says "best"; order of preference is the same
- PUMSAVANA-019: printed ligature "नृयुगम" read as नृयुग्मम् (Gemini); अबला = Virgo
- ANNAPRASHANA-018: the preceding word ("अयुग्ममासेषु", odd months) is printed in an unclear ligature and not quoted; the Hindi gloss on the page reads "कन्याओं का विषम मासों में"
- CONTRACTS-020: सन्धि is treaty/alliance; mapping to "contracts" is the record's own and is limited as its interpretation says
- UPAKARMA-001: record is a source index for Chapter IX (printed 57–60); only the chapter opening on p.57 was re-read in pass7c

## P7-EDGE-001 fix (`precedence_pass7.json`)

- Before: winners ['VIVAH-188']; citations ['VIVAH-188']; guard "Grown girl (praudha) when a parent has died".
- After: winners **['VIVAH-188', 'VIVAH-187']**; citations ['VIVAH-188', 'VIVAH-187']; target ['VIVAH-186'] (unchanged).
- Guard: "Grown girl (प्रौढायां कन्यकायां), the adverse event after vagdana including even the death of the parents (पित्रोर्मरणेपि: पित्रोः = मातापित्रोः, mother and father; मरणेपि = "even on the death", no "only"), AND all VIVAH-187 conditions: marriage within a month (मासमंतरात्), after performing a shanti (शान्तिंविधाय), after giving a cow (गांदत्त्वा), with the vagdana etc. performed again (वाग्दानादिचरेत्पुनः)"
- `guard_conditions` lists the six terms with their records. `guard_source_lines` gives the two Martanda lines, verified in `sources/pass7/scan_checks/transcriptions_pass7.txt` lines 15–16: "प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात् शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः" / "इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्".
- Readings: मरणेपि = "even on the death", not "only"; पित्रोः = mother and father (gloss "मातापित्रोः"). `limitations` was rewritten to match, and the old values are kept in `pass7c_fix.previous`. The change is logged in CHANGELOG.md and changes.json (`pass7c.edge_changes`).
- Not changed: the interpretations of VIVAH-187 ("when a parent dies") and VIVAH-188 ("when a parent has died") still say "a parent". They are record interpretations, so they are left for the Rule Architect.

## Rule Architect impacts

1. **Tags are not picked up automatically.** `architecture/build_scripts/pair_tags.py` reads tags only from `architecture/pair_support_tags.json` ("never from PASS7B research files directly"), and frozen-corpus values win. The 562 pass7c tags in research `rules.json` reach the build only if the Rule Architect imports them. The vocabulary is unchanged, so `VALUE_NOT_IN_VOCABULARY` should not fire. Records the frozen corpus treats as "PASS7B_UNRESOLVED" are now mostly decided.
2. **Pass-7b error.** GRIHA_PRAVESH_NEW-002-P3C01/02 were tagged GE in 7b, but MC 13.1 itself reads "नवे गृहे" (new house), so they should be direct_activity. They were not in the 583, so their tags were not changed here.
3. **निन्द्यं quote.** The existing quote "निन्द्यं" on VIVAH-022, SIMANTONNAYANA-022 and TRAVEL-011 is not on VVS p.28. The page reads "शुभं त्वनिष्टं सततं", and Nirnayasindhu (annaprashana) quotes Vasishtha the same way. The sense agrees; the word does not.
4. **CRADLING-001-P3C01.** The day list conflicts with MC 5.15 (32/12/16/18/10, no 6).
5. **ANNAPRASHANA-017.** "After a year" is not what the text says ("संवत्सरे वा"; the gloss reads "वर्ष पर्यन्त").
6. **SIMANTONNAYANA-012.** The commentary restricts the "combustion not a defect" claim for simanta.
7. **Surgery polarity.** SURGERY_MEDICAL-005 (Raman) and SURGERY_MEDICAL-001-P3C05 (Kalaprakasika): both texts *prescribe* the 4th/9th/14th for surgery. The records say "Rikta 4/9/14" without stating polarity, so they must not be built as an avoid-list.
8. **Filing.** GRIHA_PRAVESH_AFTER_TRAVEL-002: MC 11.80–81 speak of a king entering a city (पुरे), not a house. It is tagged RR with a FILING flag.
9. **List tags.** Records tagged C (51) and GE rest on lists of acts or general entry, not a named activity. Treat them as weaker than D if the architecture ranks evidence.
10. **Adjacent-verse basis.** 18 records rest on an adjacent verse in the same block. They are listed above in case that basis should be ranked separately.
11. **Concurrent architecture changes.** Between the pass-7b start manifest and the pass-7c start manifest, `architecture/` gained 10 files and 33 files changed (0 removed). During pass 7c these also changed: architecture/TEST_REPORT.md, architecture/validate.py, architecture/validation_report.json. Pass-7c scripts never write to `architecture/`; this is concurrent Rule Architect work.
12. **Stale derived files.** Per-activity `.md` files, the matrix and coverage files were not regenerated (same as pass 7b). `rules.json` is the source of truth.

## Files

- Changed: `rules.json`, `precedence_pass7.json`, `validation.json` (`pass7c` block), `changes.json` (`pass7c` block), `CHANGELOG.md`, `PASS7C_REPORT.md`.
- New: `sources/pass7c/transcriptions_pass7c.txt`, `sources/pass7c/architecture_manifest_at_start.json`, `pass7c_work/` (decision modules d1–d11, `lib7c.py`, `apply7c.py`, `finalize_pass7c.py`, `report_data.json`).
- The start manifest was taken after decisions were drafted (drafting wrote only under `pass7c_work/` and `sources/pass7c/`) and before any write to `rules.json`.
