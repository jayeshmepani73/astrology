# Pass7 report

2026-11-12 09:57 IST

```json

{
  "activities": 59,
  "activity_records": 1886,
  "pass6_baseline_records": 1797,
  "existing_ids_retained": 1797,
  "new_evidence_records_pass7": 89,
  "new_status_counts": {
    "T": 86,
    "P": 3
  },
  "changed_existing_records": 33,
  "precedence_edges_pass7": 3,
  "source_activity_cells": 245,
  "scan_supported_source_activity_cells": 92,
  "full_activity_certificates": 0
}

```

## Blocker deltas

|Activity|not found p6→p7|partial p6→p7|nf→partial (general-only)|
|---|---|---|---|
|sagai_vagdana|26→25|23→24|2 (0)|
|simantonnayana|21→22|73→72|0 (0)|
|chhathi_shashthi_puja|35→35|20→20|0 (0)|
|griha_pravesh_new|20→21|59→58|0 (0)|
|griha_pravesh_old|25→26|26→25|0 (0)|
|griha_pravesh_after_travel|26→25|24→25|1 (1)|
|vivah|15→15|60→60|1 (0)|
|travel|21→18|52→55|3 (0)|


Still not found per activity: see blocker_resolution_pass7.md. Modern-factor blockers are flagged modern_factor_out_of_scope (user decision 2026-11-12) and counted separately below.

## Research-blocker status per priority activity, excluding modern-factor blockers

```json

{
 "sagai_vagdana": {
  "previous": {
   "partial": 22,
   "not found": 17,
   "unstated in the sources": 2
  },
  "new": {
   "partial": 24,
   "not found": 15,
   "unstated in the sources": 2
  },
  "modern_factor_blockers": 10
 },
 "simantonnayana": {
  "previous": {
   "partial": 72,
   "not found": 12,
   "unstated in the sources": 7,
   "resolved": 2
  },
  "new": {
   "partial": 72,
   "not found": 12,
   "unstated in the sources": 7,
   "resolved": 2
  },
  "modern_factor_blockers": 10
 },
 "chhathi_shashthi_puja": {
  "previous": {
   "partial": 20,
   "not found": 25,
   "unstated in the sources": 9
  },
  "new": {
   "partial": 20,
   "not found": 25,
   "unstated in the sources": 9
  },
  "modern_factor_blockers": 10
 },
 "griha_pravesh_new": {
  "previous": {
   "partial": 58,
   "not found": 11,
   "unstated in the sources": 19,
   "resolved": 1
  },
  "new": {
   "partial": 58,
   "not found": 11,
   "unstated in the sources": 19,
   "resolved": 1
  },
  "modern_factor_blockers": 10
 },
 "griha_pravesh_old": {
  "previous": {
   "partial": 25,
   "not found": 16,
   "unstated in the sources": 2
  },
  "new": {
   "partial": 25,
   "not found": 16,
   "unstated in the sources": 2
  },
  "modern_factor_blockers": 10
 },
 "griha_pravesh_after_travel": {
  "previous": {
   "partial": 24,
   "not found": 16
  },
  "new": {
   "partial": 25,
   "not found": 15
  },
  "modern_factor_blockers": 10
 },
 "vivah": {
  "previous": {
   "partial": 57,
   "not found": 8,
   "unstated in the sources": 20,
   "resolved": 2
  },
  "new": {
   "partial": 58,
   "not found": 7,
   "unstated in the sources": 20,
   "resolved": 2
  },
  "modern_factor_blockers": 11
 },
 "travel": {
  "previous": {
   "partial": 48,
   "not found": 12,
   "unstated in the sources": 8
  },
  "new": {
   "partial": 50,
   "not found": 10,
   "unstated in the sources": 8
  },
  "modern_factor_blockers": 13
 }
}

```

## Modern-factor audit (existing records; audit fields only, IDs unchanged)

```json

{
 "by_class": {
  "text_tied_to_activity_retain": 10,
  "general_scope_not_activity_named_exclude_from_activity_rules": 4,
  "no_activity_scope_exclude_from_activity_rules": 1,
  "modern_website_not_a_text_exclude": 3,
  "mislabelled_classical_time_of_day_not_planetary_hora": 9,
  "ambiguous_hora_term_flag": 2,
  "hora_term_is_varga_division_not_modern_hora": 2
 },
 "records": {
  "VIVAH-131": {
   "factor": "dur_muhurta",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "NP 1.56.438 lists durmuhurta among the great doshas in the marriage context (record direct_activity)."
  },
  "VIVAH-132": {
   "factor": "dur_muhurta",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "NP 1.56.469 \"vivāhādiṣu te varjyāḥ\": weekday-condemned muhurtas explicitly for marriage etc."
  },
  "VIVAH-139": {
   "factor": "varjyam",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "NP 1.56.468 \"vivāhādiṣu kāryeṣu viṣanāḍīṃ vivarjayet\": vishanadi explicitly for marriage etc. (filed under varjyam)."
  },
  "VIVAH-005": {
   "factor": "varjyam",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "MC 6.49-51 vishanadi in the marriage chapter; no quote on record; numeric table already U."
  },
  "VIVAH-007": {
   "factor": "abhijit",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "MC 6.52-55 (marriage chapter) weekday durmuhurtas incl. Wednesday abhijit; text-tied; factor label abhijit (mention only)."
  },
  "NEW_GRAIN_EATING-001-P3C04": {
   "factor": "varjyam",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "MC 2.37 visha-ghati for new-grain eating (activity-named verse)."
  },
  "JEWELLERY_MANUFACTURE-001": {
   "factor": "nakshatra",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "MC 2.19 names tri-pushkara for making ornaments (mention only; factor label nakshatra)."
  },
  "DEBT_REPAYMENT-002": {
   "factor": "gulika",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "Kalaprakasika (translation-based record) ties gulika explicitly to repayment; translation-only, Sanskrit not checked."
  },
  "DEBT_REPAYMENT-002-P3C01": {
   "factor": "gulika",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "Same Kalaprakasika repayment clause (translation-only)."
  },
  "DEBT_REPAYMENT-002-P3C02": {
   "factor": "bhadra",
   "audit": "text_tied_to_activity_retain",
   "rule_architect_exclusion": false,
   "note": "Same Kalaprakasika: vishti + gulika adverse for repayment (translation-only; factor label bhadra)."
  },
  "SAGAI_VAGDANA-021": {
   "factor": "dur_muhurta",
   "audit": "general_scope_not_activity_named_exclude_from_activity_rules",
   "rule_architect_exclusion": true,
   "note": "NP 1.56.227-228 \"śubhakarmasu\": general auspicious-acts scope only; betrothal not named."
  },
  "SIMANTONNAYANA-077": {
   "factor": "dur_muhurta",
   "audit": "general_scope_not_activity_named_exclude_from_activity_rules",
   "rule_architect_exclusion": true,
   "note": "NP 1.56.227-228 general auspicious-acts scope only; simanta not named."
  },
  "GRIHA_PRAVESH_NEW-063": {
   "factor": "dur_muhurta",
   "audit": "general_scope_not_activity_named_exclude_from_activity_rules",
   "rule_architect_exclusion": true,
   "note": "NP 1.56.227-228 general auspicious-acts scope only; entry not named."
  },
  "GRIHA_PRAVESH_OLD-010": {
   "factor": "dur_muhurta",
   "audit": "general_scope_not_activity_named_exclude_from_activity_rules",
   "rule_architect_exclusion": true,
   "note": "NP 1.56.227-228 general auspicious-acts scope only; entry not named."
  },
  "VIVAH-152": {
   "factor": "dwi_tri_pushkara",
   "audit": "no_activity_scope_exclude_from_activity_rules",
   "rule_architect_exclusion": true,
   "note": "NP 1.56.198-200 tri/dvi-pushkara stated with no activity scope."
  },
  "VEHICLE_PURCHASE-003": {
   "factor": "rahu_kala",
   "audit": "modern_website_not_a_text_exclude",
   "rule_architect_exclusion": true,
   "note": "Drik Panchang web notes (rahu-kala); not an in-scope text."
  },
  "VEHICLE_PURCHASE-003-P3C01": {
   "factor": "rahu_kala",
   "audit": "modern_website_not_a_text_exclude",
   "rule_architect_exclusion": true,
   "note": "Drik Panchang web notes (rahu-kala); not an in-scope text."
  },
  "CONTRACTS-002": {
   "factor": "hora",
   "audit": "modern_website_not_a_text_exclude",
   "rule_architect_exclusion": true,
   "note": "Drik hora page; not an in-scope text."
  },
  "GARBHADHANA-002-P3C03": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 5.5-7 sandhya avoidance: time-of-day, filed under hora. Treat as time_of_day."
  },
  "GARBHADHANA-004-P3C05": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 5.5-6 daytime avoidance: time-of-day. Treat as time_of_day."
  },
  "NAMKARANA-002-P3C10": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "Dharmasindhu afternoon/night prohibition: time-of-day. Treat as time_of_day."
  },
  "UPANAYANA-002-P3C03": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 5.40 not afternoon: time-of-day. Treat as time_of_day."
  },
  "UPANAYANA-003-P3C03": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 5.48 night/afternoon/pradosha: time-of-day. Treat as time_of_day."
  },
  "ROYAL_CORONATION-001-P3C07": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 10.1-4 no night: time-of-day. Treat as time_of_day."
  },
  "TRAVEL-005-P3C01": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 11.54 dawn journey except east: time-of-day/direction. Treat as time_of_day."
  },
  "TRAVEL-005-P3C02": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 11.54 godhuli journey except west: time-of-day/direction. Treat as time_of_day."
  },
  "TRAVEL-005-P3C03": {
   "factor": "hora",
   "audit": "mislabelled_classical_time_of_day_not_planetary_hora",
   "rule_architect_exclusion": false,
   "note": "MC 11.54 midnight journey except north: time-of-day/direction. Treat as time_of_day."
  },
  "SAMAVARTANA-003": {
   "factor": "hora",
   "audit": "ambiguous_hora_term_flag",
   "rule_architect_exclusion": false,
   "note": "Nirnayasindhu quoting Vasishtha \"midday auspicious hora\": whether planetary hora or time-portion is not settled; no implementation of planetary hora from this record."
  },
  "SAMAVARTANA-003-P3C01": {
   "factor": "hora",
   "audit": "ambiguous_hora_term_flag",
   "rule_architect_exclusion": false,
   "note": "Same Vasishtha clause (fallback forenoon); ambiguous hora term."
  },
  "VIVAH-076": {
   "factor": "lagna",
   "audit": "hora_term_is_varga_division_not_modern_hora",
   "rule_architect_exclusion": false,
   "note": "Vivahapatala: \"hora\" here is the half-sign varga division; no modern hora."
  },
  "VIVAH-129": {
   "factor": "apavada",
   "audit": "hora_term_is_varga_division_not_modern_hora",
   "rule_architect_exclusion": false,
   "note": "NP 1.56.429-432: hora as a varga in the strength series; no modern hora."
  }
 },
 "new_text_tied_records": [
  "TRAVEL-101",
  "TRAVEL-102"
 ],
 "do_not_implement": [
  "SAGAI_VAGDANA-041",
  "SIMANTONNAYANA-092"
 ]
}

```

## New conflicts (unresolved, verbatim in conflicts_pass7.md)

- P7-C01: Entry-type naming: Muhurta Martanda 6.20 "dvyatmaka" (house destroyed by fire etc.) vs Jyotirnibandha / Vasishtha "dvandva" (fire-fear) vs MC 13.2 "jirna" (old / other-built). Same or different subtype is not stated across works. (4 records)

- P7-C02: Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists (33 records)

- P7-C03: Time of entry: MM 6.20 day only, night "kvacit" vs Vidyamadhaviya day auspicious / night middling (Guru: night good with strong benefic lagna lord; Jyotisharnava: day or night) vs NP 716 day or night vs NP 717 forenoon vs Vasishtha 38.4 (13 records)

- P7-C04: New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists (13 records)

- P7-C05: Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) (13 records)

- P7-C06: Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists (12 records)

- P7-C07: Simanta month (pass7 additions): MM 3.4 4/6/8; Vidyamadhaviya-Atri 4/6/8 solar; Hemadri-quoted Shaunaka 4/6/8, Gobhila 4/6/8, Vishnu 6/8, Brihaspati 6/8, Baijavapa 4/5/6, Soma 6, Jyotihshastra 6/8, Shankha quickening-to-delivery (10 records)

- P7-C08: Simanta repetition: Harita (once; woman-samskara) vs Vishnu-as-quoted (every pregnancy; foetus-samskara) — Hemadri gives a by-view vyavastha, no winner (2 records)

- P7-C09: Marriage after a death following vagdana: Bhrigu (not to be performed) vs Jyotishprakasha (within a month after shanti; vagdana redone) vs Jyotihsagara (no waiting in famine etc. for a grown girl) — MM commentary restricts JP to praudha on parent death (5 records)

- P7-C10: Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) (11 records)

## What happened to each source

- Sankhayana Grhyasutra: full_text_reviewed_for_timing → full_text_reviewed_for_timing; 3 new records. Pass7: SGS 1.6.2-1.6.5 (vagdana procedure/direction) chased from Kane and added; 3 records.

- Naishadhiyacharita with commentary (Mallinatha/Narayana): full_text_obtained_not_reviewed → full_text_reviewed_for_timing; 0 new records. Pass7: OCR keyword sweep (NSP 1952 ed., IA rgfb): only a narrative attestation (Bhima has astrologers fix the marriage lagna/navamsha); no rule; no records (bounded keyword sweep).

- Muhurta Chintamani with Pramitakshara: passage_only → passage_only; 7 new records. Pass7: Pramitakshara on 13.2 rows 7-9 (DLI pdf 236) read from image: no asta consideration for old-house entry; uttarayana months for all three entries, dakshinayana months for jirna; Narada Margashirsha/Kartika. 7 records. Rest of commentary still not swept.

- Muhurta Martanda: full_text_obtained_not_reviewed → passage_only; 29 new records. Pass7: root + Martandavallabha read from page images (IA 202112): simanta 3.4 (p.24), vivaha 4.51 comm. (pp.142-144), griha-pravesha 6.20 (p.197), yatra 7.12-7.13 (pp.216-218). 1904 Khemraj (gxdx) and Gangavishnu (crzy) scans used as OCR concordance only. 29 records.

- Vidyamadhaviya: not_reviewed_inaccessible → passage_only; 34 new records. Pass7: obtained (DLI 2015.485552 vol II, 2015.485553 vol III, with Muhurtadipika; also 325850/486662). Read from page images: simanta (II n35-36), kanya-varana (II n189-190), griha-pravesha (II n297, n302), yatra (III n83, n92-94). 34 records. Other chapters not swept.

- Vasistha Samhita / Brihaspati Samhita (jyotisha): passage_only → passage_only; 0 new records. Pass7: Brihaspati Samhita (jyotisha) retried: GRETIL has only the vyavahara Brihaspati smriti; no IA/DLI hit for the jyotisha samhita. Still not obtained. Brihaspati as quoted by Hemadri recorded under Hemadri.

- Hemadri Caturvargacintamani: full_text_obtained_not_reviewed → passage_only; 16 new records. Pass7: Kalanirnaya simanta-kala passage (DLI 2015.405504, n768-769, p.715) read from a low-resolution scan (656 px, read at 2x): 16 records (quoted Shaunaka, Gobhila, Shankha, Jyotihshastra, Harita, Vishnu, Satyavrata, Brihaspati, Baijavapa, Soma). OCR counts on 405504 and the vol III pt II item found no griha-pravesha/vagdana/sixth-day timing; the eGangotri Kalanirnaya (mxdx) OCR holds only watermarks; dana/vrata/prayashcitta volumes not relevant.

- Kane, History of Dharmasastra: full_text_obtained_not_reviewed → full_text_obtained_not_reviewed; 0 new records. Pass7: used as a locator: Sankhayana via Smrticandrika (found in Hemadri), SGS 1.6 (vagdana, added), SRM vagdana (already in corpus); Vyasa 1.18 not obtained; no Shashthi passage. Secondary; no records.

- SBE 29/30 (Oldenberg, Grhya-sutras): full_text_obtained_not_reviewed → full_text_obtained_not_reviewed; 0 new records. Pass7: used only to check the translation of SGS 1.6.4; secondary, no records.

- A Dictionary of the Vedic Rituals (Sen): not_reviewed_inaccessible → full_text_obtained_not_reviewed; 0 new records. Pass7: obtained (IA a-dictionary-of-the-vedic-rituals-chitrabhanu-sen, OCR). Secondary; its entries point to AGS/ApGS/PGS/KaGS/GGS already in the corpus; no records.

## Rule Architect impacts

- User decision (2026-11-12): use only what the texts state. Records with rule_architect_exclusion=true must not enter activity rules (general auspicious-acts scope, no activity scope, or modern websites). Records with modern_factor_audit=mislabelled_classical_time_of_day_not_planetary_hora are classical time-of-day rules filed under "hora": treat as time_of_day; never compute planetary hora from them. ambiguous_hora_term_flag: do not implement planetary hora.

- Modern-factor blockers (choghadiya, rahu_kala, yamaganda, gulika, hora, holashtak, varjyam, dur_muhurta, dwi_tri_pushkara, kharmas) carry modern_factor_out_of_scope=true. They are not research gaps to fill; implement none of them for an activity unless a record with modern_factor_audit=text_tied_to_activity_retain exists (e.g. VIVAH-131/132/139, travel gulika-direction from Vidyamadhaviya).

- Travel "gulika" in Vidyamadhaviya is a DIRECTION rule (do not travel toward gulika/Saturn-kala/vishti), with gulika defined as the half-prahara of Saturn moving round the directions; it is not the modern weekday time-table "gulika kaal".

- 89 new records (stable IDs continuing pass6 counters). Existing records changed ONLY in audit fields (audit_note, audit_revision, do_not_implement, do_not_implement_reason, modern_factor_audit, rule_architect_exclusion); validation enforces this.

- Entry typology: Muhurta Martanda 6.20 + Martandavallabha gives apurva / sapurva / dvyatmaka with distinct star sets; Pramitakshara rows 8-9 complete the month vyavastha (uttarayana months for all three; dakshinayana months for jirna). Mapping dvyatmaka/dvandva/jirna to griha_pravesh_old still needs a subtype guard (P7-C01).

- P6-EDGE-003 fixed as a no-target custom deference (AGS 1.14.8 names no clause); P6-EDGE-006 retargeted to Vasishtha 38.1 (GRIHA_PRAVESH_NEW-087) with GRIHA_PRAVESH_OLD-057 added as co-winner; both in precedence_pass7.json (p6_edge_fixes).

- Do-not-implement: SAGAI_VAGDANA-041 (MP 5.146) and SIMANTONNAYANA-092 (ViS 27.3 W) carry do_not_implement=true. The Hemadri witness record for Vishnu (6th/8th) is the usable reading.

- Chhathi: no panchang (tithi/vara/nakshatra/lagna...) condition for the 6th-day rite was found in any text read in pass7 (MM, Vidyamadhaviya, Hemadri simanta section, SG pdf 515, SRM pdf 397). Keep those blockers not found; do not infer from neonatal or sutika-snana rules.

- 3 P7 edges, all source_local_only. 10 new unresolved conflicts (conflicts_pass7).

- Status T records cite page images in sources/pass7/scan_checks; transcriptions in transcriptions_pass7.txt. Hemadri scan is low resolution (656 px): readings at 2x, T but flagged in edition.

- Architecture files unchanged (checksum manifests validated); no commits.
