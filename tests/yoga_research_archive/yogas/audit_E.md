# Batch E audit: Arishta / Daridra / Dosha / Ayur / Pravrajya yogas

**Scope**
- Code audited: `/tmp/amain/astrology/yogas/engine.py` at `b797f46`. It was not modified.
- All work was done in the copy at `/workspace/audit_E/repo`.

**Fix**
- Patch: `audit_E/patches/batch_E.patch`, a `git diff` against `b797f46` (1535 lines).
- The patch adds an `options` argument to `YogaVerifier(options=...)`. Interpretation switches live in `_AUDIT_E_DEFAULT_OPTIONS`. Each default follows the Arsha or literal text, and every alternate is available as an option.

**Tests**
- File: `audit_E/tests/test_batch_e.py`, with 17 constructed charts.
- Run it from the repo root with `pytest`.
- Original code: **15 fail, 2 pass**. The 2 that pass are negative cases.
- Patched code: **17/17 pass**.

## Sources opened during this audit
- **BPHS** (vedicpupil.in, verse-by-verse Sanskrit with English):
  - ch. 9: arishta
  - ch. 25: verses 62, 68 and 71 opened individually (Gulika)
  - ch. 32
  - ch. 42: Daridra
  - ch. 43: Ayur
  - ch. 79: Pravrajya
  - ch. 85: inauspicious births, Vishti
  - ch. 89
  - All other chapters were scanned for keywords.
- **Brihat Jataka** 5.6 (paraja birth) and 15.1 (pravrajya), on vedicpupil.
- **Phaladeepika 6.57–6.64**: wisdomlib (V. Subrahmanya Sastri), siva.sh and vedicpupil (Sanskrit).
- **Saravali**:
  - ch. 10 (arishta), from the reliableastrology.com translation.
  - ch. 20 (pravrajya), from vedicpupil.
- **Jataka Parijata 15.15** (pravrajya), from vedicpupil.
- **Raman, *Three Hundred Important Combinations***:
  - Appendix I on Kala Sarpa, quoted at barbarapijan.com.
  - archive.org full text located. Nos. 109–111 (Harsha / Sarala / Vimala) were not re-read in this session.
- **JHora**: documented only through jagannathahora.com (Kaal Sarpa: Sun to Saturn checked in both directions). This is software, not a text.

### Searched, not found
- **Hora Sara**: no online text found for pravrajya, daridra or arishta.
- **Garga Hora**: no primary text online. The repo's `tests/docs/sources/garga-hora.md` is a digest, used here as a hint only.
- **Lomasa Samhita**: no Bahistree text found.
- **Suka Nadi**: rules 60/81 not found.
- **Devala Hora**: Kaal Sarp not found. Raman states Kala Sarpa "does not find a place in the classical astrological literature".
- **Bhrigu Nandi Nadi**: Shrapit not found.
- **Jaimini Upadesa Sutras**: the DB's verse numbers 1.2.34, 1.2.119–121, 1.4.44–49 and 2.1.1–6 could not be opened. They are marked UNVERIFIED.
- **BPHS** (all 97 chapters keyword-scanned): no 6-year or 20-day arishta, and no "Bhadra dosha" name. Vishti appears in 85.2.

## Summary
| # | Yoga (DB name) | Method / line | Class. | Source used | Fix |
|---|---|---|---|---|---|
| 1 | amitayu | `_check_amitayu` L5419 | Correct | BPHS 43.55 | none (nodes excluded; they can never both sit in 3/6/11) |
| 2 | bhadra dosha | `_check_bhadra_dosha` L5507 | Discrepancy | BPHS 85.2 (Vishti birth); 85.1 says a good lagna/benefics do not prevent it | Unsourced Jupiter cancellation removed (option `bhadra_jupiter_cancel`) |
| 3 | daridra yoga | `_check_daridra_11th_lord` L3982 | Discrepancy | BPHS 42.2–42.11, 42.16–17 | Rewritten to BPHS 42. The 11th-lord-alone rule is not BPHS. The `"Rahus"` typo meant Rahu was never matched |
| 4 | goluka pravrajya | L5620 | Discrepancy | BPHS 79.2–5, 79.10; BJ 15.1; Saravali 20; JP 15.15 | Shared `_pravrajya`: 7 grahas only, strongest by Shadbala, combust → not initiated. Name unverified (mapped to Moon) |
| 5 | hamsa pravrajya | L5646 | Discrepancy | same | Same fix (Jupiter) |
| 6 | shakti pravrajya | L8245 | Discrepancy | same | Code checked Moon+Saturn, which is BPHS 79.6–8, a different rule. Fixed (Mars) |
| 7 | vibhuka pravrajya | dispatch L362 → `_check_brihat_dhana` | Wrong-dispatch | same | New `_check_vibhuka_pravrajya` (Venus) |
| 8 | gulika dosha | L4437 | Correct (minor bug) | BPHS 25.62 (Gulika in 1st, adverse) | `if not g_lon` treated 0.0° as missing; now `is None`. The DB's "10th" is contradicted by BPHS 25.71 (favourable). The 7th (25.68, adverse) is a possible option, not added |
| 9 | muni ayu | L8191 | Discrepancy | BPHS 43.58 + 6.45–47 (varga counts) + 6.52–53 | Rewritten: Jupiter in lagna in Simhasanamsha (5), Mars Paravata (6), Saturn Devaloka (7), dashavarga incl. D60, option `at_least` |
| 10 | daridra (phaladeepika) | L8282 | Discrepancy | PD 6.57 (11th bhava) | Generic `_pd_bhava_yoga` |
| 11 | dur yoga | dispatch → `_check_vipareeta_raja(6)` | Wrong-dispatch / Stub | PD 6.57 (10th bhava) | `_check_dur` |
| 12 | duskrti | L8300 | Discrepancy | PD 6.57 (7th) | malefic clause added |
| 13 | kuhu | dispatch → `_check_vipareeta_raja(4)` | Wrong-dispatch / Stub | PD 6.57 (4th) | `_check_kuhu` |
| 14 | nirbhagya | L8318 | Discrepancy | PD 6.57 (9th) | malefic clause added |
| 15 | pamara | L8336 | Discrepancy | PD 6.57 (5th) | malefic clause added |
| 16 | nīhśva | L8139 | Discrepancy (bug) | PD 6.57 (2nd) | A longitude was passed to `get_house_num_from_lagna`; the unguarded `planets[lord2]` lookup is also fixed |
| 17 | mrityu (mṛti) | L8159 | Discrepancy | PD 6.57: Mriti is the **3rd** bhava | was 8th-lord/lagna-lord exchange on longitude; fixed |
| 18 | jaimini ayu | L5761 | Discrepancy | BPHS 43.33–43.43 (three pairs; table 43.36–38 matches the code) | Pair 2 was Lagna+Moon; it must be **Saturn+Moon**. The HL key `"HL"` never exists (real key `"Hora Lagna"`), so pair 3 was always skipped. The majority test `>= len/2` let 1 of 2 decide. Missing 43.39–40 tie and Moon-in-1/7 rules. DB rule text has the table wrong |
| 19 | jaimini daridra | L5837 | Discrepancy (source unverified) | DB "JUS 1.2.34" UNVERIFIED | Saturn removed (not in DB rule); dusthana branch added |
| 20 | jaimini kemadruma | L5885 | Correct vs DB (source unverified) | DB "JUS 1.2.119–121" UNVERIFIED | Unreachable dead code after `return False` deleted |
| 21 | maheshwara | L4460 | Unverified (no primary verse; not called wrong) | Secondary Jaimini literature (JUS verse UNVERIFIED): Maheshwara = lord of 8th from **AK**, not from karakamsa. It is a significator, not a yoga | Reference changed to AK's D1 sign; "formed = dignified" kept as a project convention (flagged) |
| 22 | parajata | L1383 | Discrepancy | BJ 5.6 (verified) | Default BJ 5.6. Option `karakamsa` (DB/Jaimini, unverified) now reads **D9** occupants; the old code mixed in D1 longitudes. Unsourced Jupiter cancellation removed |
| 23 | shrapit | L3613 | Correct vs DB (modern; source unverified) | none found | none (`if not sat` falsy at 0.0° noted, low impact) |
| 24 | homeless | L8454 | Discrepancy (source unverified) | DB: Suka Nadi rules 60/81 | Code checked "no planets in kendras", which is unrelated. Rewritten to the DB rules |
| 25 | arishta bhanga (kendra-shubha) | L6474 | Discrepancy (source unverified) | Garga (digest) | Threshold of 2 was arbitrary; now 1 strong (not debilitated/combust) benefic. Dead code removed |
| 26 | shashta-varsha mrityu | L6390 | Stub | Garga (digest only) | Implemented the DB rule: Jupiter in Aries/Scorpio in 2/6/8. "Shashta" = 6 years, not 60. Close classical analogue: Saravali 10.4 (Jupiter in 8th in a Mars sign aspected by Sun/Moon/Mars/Saturn → 3 years) |
| 27 | vimsati-dina mrityu | L6827 | Correct vs DB (source unverified) | Garga (digest) | none |
| 28 | kaal sarp | L7506 | Stub | Raman 300 Comb. App. I (modern; both directions); JHora checks both directions | Implemented: all 7 grahas strictly inside one arc |
| 29 | bahistree | L8939 | Discrepancy (source unverified) | Lomasa (not found). Closest classical: BJ 5.6 | Moon 7th aspect, malefic **aspect** on 10th, Jupiter 5/7/9 aspect in the cancellation |

### Dead / unused methods assigned to this batch
| Method | Verdict |
|---|---|
| `_check_sanyasa_hamsa/vibhuka/goluka/shakti` | Duplicate stubs of the pravrajya check. **Deleted** in the patch (superseded by `_pravrajya`). |
| `_check_shrapit_yoga` | Duplicate of `_check_shrapit` that also accepts mutual aspect. **Deleted**. |
| `_check_asubha_yoga` | One-line delegate to `_check_asubha` (another batch). Harmless; left in. |
| `_check_angaraka` | Mars+Ketu same sign (modern name; no classical source found). Unused; left in. Wire it or delete it. |
| `_check_niska` | All 7 grahas in houses 2–5. No source found for the name; the pattern resembles a Nabhasa Yupa-type span but does not match BPHS 35.13 (Yupa = 1–4). Unused; left in. |

## Rule specs (defaults; houses counted from the Lagna unless stated)

**PD 6.57**
- Text: "duḥsthair bhāvagṛheśvarair aśubhasaṃyuktekṣitair vā kramād bhāvaiḥ…"
- Rule: the lord of bhava H is in 6/8/12, **or** bhava H is joined or aspected by malefics.
- Names: 1 Ava, 2 Nihsva, 3 Mriti, 4 Kuhu, 5 Pamara, 6 Harsha, 7 Dushkriti, 8 Sarala, 9 Nirbhagya, 10 Duryoga, 11 Daridra, 12 Vimala.
- Malefics: conjunction counts Sun, Mars, Saturn, Rahu and Ketu. Aspect uses only the graha drishti of Sun, Mars and Saturn.
- Options:
  - `node_aspects` adds the 5/7/9 aspects of the nodes.
  - `pd_bhava_mode="lord_only"` drops the malefic clause. This is a stricter reading; it is not verified as Raman's.
- The literal "or" makes these yogas very common.

**BPHS 42 (Daridra)**
- Maraka lords are the lords of the 2nd and 7th.
- "Joined" means same sign. "Aspected" means graha drishti per BPHS 26 / `ASPECT_RULES`.
- 42.2/42.3: lagna lord in 12th (or 6th) and that house's lord in the lagna, with maraka contact.
- 42.4: Ketu with the lagna and the Moon; lagna lord in 8th, with maraka contact.
- 42.5: lagna lord in 6/8/12 with a malefic, and 2nd lord in "ripu" or debilitated. Ripu defaults to the 6th house; option `enemy_sign`.
- 42.6: lagna lord joined with a trika lord, AND (aspected by malefics, OR with Saturn, OR without benefic aspect).
- 42.7: 5th lord in the 6th and 9th lord in the 12th, aspected by a maraka lord.
- 42.8: a malefic in the lagna that is not the 9th or 10th lord, with maraka contact.
- 42.9: a trika lord sits in sign S, the lord of S is in a trika house, and S has malefic contact.
- 42.10: the lord of the Moon's navamsha sign is with a maraka lord or in the 2nd/7th.
- 42.11: the lagna lord and the D9-lagna lord are both in 6/8/12, with maraka contact.
- 42.16–17: Mars and Saturn in the 2nd without Mercury's aspect; Sun in the 2nd aspected by Saturn.
- 42.12–15: general and dasha statements; not evaluated.

**BPHS 79 (Pravrajya)**
- Rule: four or more of the 7 grahas in one sign. The order follows the **strongest**. Requires `planetary_states[p]["shadbala"]`; without it the check returns False (undecidable rather than guessed).
- Orders by planet:

  | Planet | BPHS 79.2–3 | BJ 15.1 | Saravali 20 | JP 15.15 |
  |---|---|---|---|---|
  | Sun | Tapasvi | Vanyashana | Tapasvi | Vanaprastha |
  | Moon | Kapali | Vriddha | Vratin | Guru |
  | Mars | Raktavastra | Shakya | Shakta | Shakta |
  | Mercury | Ekadandi | Ajivika | Bhikshu | Jivaka |
  | Jupiter | Yati | Bhikshu | Sanyasi | Bhikshu |
  | Venus | Chakradhara | Charaka | Charaka | Charaka |
  | Saturn | Nirgranthika | Nirgrantha | Nirgrantha | Vivasa |

- JP alternate: JP adds the condition that the group is in a kendra or trikona. Possible future option.
- Combustion and war:
  - 79.4: strongest combust → devotee only, not formed.
  - 79.10: defeated in war → order abandoned. Read from `planetary_states[p]["war_defeated"]` if supplied.
- The labels Goluka / Hamsa / Shakti / Vibhuka are **not found** in any of these texts. The planet mapping is the project's own.

**BPHS 43.58 (Muni)**
- Saturn in Devalokamsha, Mars in Paravatamsha, Jupiter in Simhasanamsha **in the lagna**.
- Varga counts (BPHS 6.45–47): Simhasana 5, Paravata 6, Devaloka 7, out of dashavarga D1, D2, D3, D7, D9, D10, D12, D16, D30, D60.
- A good varga is exalted, moolatrikona or own sign (6.52). The 6.52 option counting kendra lords from the own arudha is not implemented.
- 6.53: combust or debilitated planets spoil the yoga.

**BPHS 43.33–43.49 (Jaimini three-pair ayu)**
- Pairs: (lagna lord, 8th lord), (Saturn, Moon), (Lagna, Hora Lagna).
- Table (43.36–38):
  - Long: movable+movable, fixed+dual.
  - Medium: movable+fixed, dual+dual.
  - Short: movable+dual, fixed+fixed.
- Decision: majority (43.39). If all three differ, use Lagna/HL. If the Moon is in the 1st or 7th, use Saturn/Moon (43.40).
- Kakshya change (43.47–49) is not applied; it is a recommended follow-up.

**Other rules**
- **Vishti/Bhadra (BPHS 85.2):** karana #8, 15, …, 57 counted from Kimstughna = 1; the code is verified. No cancellation in the text.
- **Gulika (BPHS 25.62–73):** house results only; no "dosha" is defined.
  - 1st (25.62) adverse.
  - 7th (25.68) adverse.
  - 10th (25.71) favourable.
- **Parajata (BJ 5.6):**
  - Born of another if any of these holds:
    - Jupiter does not aspect both the lagna and the Moon.
    - The Moon is joined with the Sun and Jupiter does not aspect that conjunction.
    - The Sun–Moon conjunction is joined by a malefic.
  - Jupiter occupying the sign is counted as contact.
- **Kaal Sarp (modern; Raman App. I):**
  - All 7 grahas between Rahu and Ketu, in either direction.
  - Raman: the yoga is defunct if a planet is with Rahu or Ketu. This is implemented by longitude (strictly inside the arc). A same-sign reading is a possible option.

## Notes for other batches
- `_check_vipareeta_raja` (L7479) never returns a value. Harsha, Sarala and Vimala use it, so they can never fire.
- The `if not lon` falsy-at-0° pattern recurs across the engine.
- `_count_beneficial_vargas` uses D4 instead of D60 for dashavarga (BPHS 7.20).
- `_check_sage_life_span` (around L6856) and the placeholders `_check_devaloka/_gopura/_simhasana_yoga` overlap with Muni ayu.

---
## Decision trees (owner directive, pass 1)
Legend: [cite] = verified this session; ALT = alternate reading (option key); UNV = unverified / not found.

### Arishta-bhanga (kendra-shubha) — default BPHS 10
- OR-branches (any → formed):
  1. Mercury ∨ Jupiter ∨ Venus in house 1/4/7/10 from lagna — no strength, dignity or combustion qualifier; Moon NOT listed [BPHS 10.2]
  2. Jupiter strong ∧ in lagna [BPHS 10.3]
  3. Lagna lord strong ∧ in kendra [BPHS 10.4] ("strong" undefined in text → own/MT/exalted ∧ not combust; project convention, flagged)
  4. Night birth in shukla paksha with lagna aspected by benefics, or day birth in krishna paksha [BPHS 10.5] → NOT IMPLEMENTED (needs a birth-time flag not in ctx)
  5. Jupiter conjunct Mars, or Jupiter aspects Mars [BPHS 10.7]
  6. Benefics in kendra/trikona with malefics hemmed between benefics [BPHS 10.9] → NOT IMPLEMENTED (needs a "between" definition)
- ALT moon-based bhangas [Saravali 11.3–11.16, book numbering (vedicpupil page idx 2–9); per-verse mapping unverified]: Moon full ∧ aspected by all planets; Moon in a benefic varga aspected by a benefic; benefics in 6/7/8 from Moon unmixed with malefics; birth lord strong and aspected by benefics; Moon in 3/4/6/10/11 from the lagna lord aspected by benefics. Recorded only, not coded.
- ALT `arishta_bhanga_mode=db_garga` (Ju/Ve/Me/Moon in kendra, not debilitated or combust). Garga source UNV.
- Tests: test_ab_10_2…, test_ab_moon_alone…, test_ab_10_4…, test_ab_10_7…

### Pravrajya (Goluka/Hamsa/Shakti/Vibhuka …)
- Gate: ≥4 planets in one sign [BPHS 79.1; BJ 15.1; Saravali 20.1]
  - ALT `pravrajya_kendra_trikona`: the group must be in a kendra or trikona [JP 15.15]
- Type = the strongest of the group, by shadbala [BPHS 79.2–3; BJ 15.1]. Without shadbala → undecidable (returns None).
- Strongest combust → devoted, not initiated (NOT formed) [BJ 15.2; BPHS 79.4]
- Strongest defeated in planetary war ∧ aspected by others → initiated on request only (NOT formed as the full yoga) [BJ 15.2; Saravali 20.21]
- Other branches, recorded but not coded:
  - lord of the Moon-sign unaspected by others aspects Saturn [BJ 15.3; BPHS 79.6–8; JP 15.20]
  - Moon in a Saturn drekkana in a Mars/Saturn navamsha, aspected by Saturn [BJ 15.3; Saravali 20.22]
  - with a raja yoga → king-ascetic [Saravali 20.37; BJ 15.4]
  - Saravali 20.2–19 lists of specific 4–6 planet groups; these are subsumed by the ≥4 gate
- Tests: combust, war, no-shadbala, JP option, plus earlier tests.

### Other 27 yogas
The rule specs in the sections above already carry their verse-cited qualifiers and alternates:
- BPHS 42.2–18 clause list
- PD 6.57 lord-in-dusthana OR malefic yuti/drishti (`pd_bhava_mode`)
- Jaimini ayu: BPHS 43.33–49 including Moon in 1/7 and the tie rule
- BJ 5.6 parajata
- BPHS 85 vishti
- BPHS 25 Gulika
- Raman App. I Kala Sarpa
Each additional qualifier the directive lists (retrograde, nakshatra/pada, avastha) was checked against the cited chapters. None of those chapters adds such a qualifier for these yogas; where a text is silent, the tree has no such node.

### Texts searched this pass
- Found and used: Saravali 10, 11, 20 and BJ 6, 15 (vedicpupil); JP 3, 15; PD 6, 13.
- Not consulted (no time): Uttara Kalamrita, Sarvartha Chintamani, Manasagari.
- Searched, not found: Hora Sara, Garga Hora, Nadi primary texts. Jaimini Sutra verse numbers: only via BPHS 43.

Full per-yoga decision trees: [audit_E_trees.md](audit_E_trees.md)
