# Audit F: the Tajika (Varshaphala) configurations, Jaimini Yogada, doshas and the panchanga special yogas

Repo audited: astrology main `b797f46` (/tmp/amain, read-only). The fixes were built and tested in `/workspace/audit_F/repo`. All patches apply cleanly to `b797f46` (`git apply --check` passes). Nothing was committed or pushed.

Owner directive applied: **"a configuration alone is not a yoga."** Each yoga below is written as a decision tree. Every branch carries a citation. Alternates are marked ALT. Anything I could not source is marked UNVERIFIED and is reported in the output, not silently decided.

## Sources

| Source | Status |
|---|---|
| Balabhadra, *Hāyanaratna*, ch. 2–3 (Gansten, Brill 2020) | **Read in full.** Used the wisdomlib chapter pages (doc1500892–918) and the archive.org OAPEN djvu text (`oapen-20.500.12657-42540`). Cached in `/workspace/audit_F/src/`. Brill and the OAPEN PDF are blocked for bots. Hāyanaratna quotes the works below verbatim. |
| Saṃjñātantra = Tājika Nīlakaṇṭhī, Saṃjñā-tantra (ST) | Read via the Hāyanaratna quotations. Also downloaded archive.org `tajika_nilakanthi` (Hindi ṭīkā djvu, OCR poor) and checked the ithasala ṭīkā (around line 2185–2240): "ongoing = swifter within its own diptāṃśa; future = slower outside the swifter's orb". |
| Tājikabhūṣaṇa (TBh), Tājikayogasudhānidhi (TYS), Jīrṇatājika, Samarasiṃha (Tājikaśāstra / Manuṣyajātaka), Tejaḥsiṃha (Daivajñālaṃkṛti), Hāyanasindhu, Tājikasāra (TS), Tājikatilaka | Read only as quoted in Hāyanaratna. |
| BPHS | Searched. It has no Tajika configurations, so it is not applicable. Pūrvajanma-śāpa (ch. on curses) is relevant to Pitṛ dosha: it differs from the code (see below). |
| Hora Sara, Jātaka Pārijāta and similar | Searched. No Tajika configurations, not applicable. |
| B. V. Raman, *Varshaphal* | Searched, full text not found online. UNVERIFIED. |
| PyJHora `tajaka_yoga.py` (software only, not an authority) | Ikkavala/Induvara use houses from the lagna. Ithasala uses own-orb ranges. Gairi-Kamboola and Khallasara are TODO. Confirms nothing beyond the texts. |
| Muhūrta Cintāmaṇi ch. 1 | Read: vedicpupil, karmasakha. |
| Jaimini Sūtra 1.3 | Read on siva.sh. Exact sūtra numbers UNVERIFIED. |

## Global rules (apply to every Tajika tree)

- **G1. Significators.** L = lagna lord, K = karya-house lord. In natal use, K = 10th lord, plus the (L, Moon) pair where the Moon is not needed as a third planet. Kamboola, Gairi and Khallasara are invalid when the Moon is a significator, because ST 2.36 requires the Moon as the third planet.
- **G2. Planets.** Only the seven grahas.
- **G3. Aspect by sign** (Hāyanaratna 2.1; TS 57):
  - Counts of 3/11 are friendly (secret) and 5/9 friendly (open).
  - Counts of 4/10 are inimical (secret) and 7 inimical (open).
  - 1 is conjunction, counted as an aspect (Samarasiṃha calls it evil, Vāmana good).
  - 2/6/8/12 are no aspect.
- **G4. Orbs** (Daivajñālaṃkṛti 8.9; TS 88) — REVISED after red-team, see the delta section: Sun 15, Moon 12, Mars 8, Mercury 7, Venus 7, Jupiter 9, Saturn 9. The repo constants match.
  - **Orb rule default = `swifter_own`** (TN ṭīkā; Hāyanaratna 3.3 strength formula). `either_own`, `moiety` and `tilaka12` are labelled options. See delta item 2.
- **G5. Swiftness.** Taken from true motions (Hāyanaratna 3.3, Tājikālaṃkāra). Uses `speed_deg_per_day` from `planetary_states`. If that is missing, the mean order is used and the output is flagged UNVERIFIED.
- **G6. Degrees.** Ithasala and isarapha compare degrees within the sign, with a sign aspect present. No rounding anywhere.

## Classification summary (49 items)

| # | Item | Verdict | Fix |
|---|---|---|---|
| 1 | engine `ikkabala yoga` | **Downgrade to Alternate** (red-team F-1). The old pair test is close to Yādava's TYS 6.5 reading (aspect between two planets in angles or succedents), though stricter because it requires ithasala. The default is now ST 2.17 (all planets). The Yādava reading is kept as `ikkavala_mode="yadava"`, and both results are always reported. | F01 |
| 2 | engine `induvara yoga` | **Wrong.** It tests Moon–benefic ithasala. The text requires all planets in cadents. | F01 |
| 3 | engine `ithasala yoga` | **Discrepancy** for the missing branches, each backed by a verse (TYS 6.7, Vāmana, TBh 4.10, Hāyanaratna 3.3). The moiety orb itself is only an **Alternate**: no verse contradicts it. Has no perfected/future/boundary types, no retrograde rule, no 1° rule, no strength and no true speed. | F01 |
| 4 | engine `isharafa yoga` | **Discrepancy.** No 1° threshold, no strength, no Yādava 12° rule, no Hillāja benefic rule. | F01 |
| 5 | engine `nakta yoga` | **Discrepancy.** Only the Moon can mediate. Tests "no ithasala" instead of "no aspect". Has no between-degrees or direction test. | F01 |
| 6 | engine `yamaya yoga` | **Discrepancy.** Mediators limited to Jupiter, Saturn and Mars. Uses Sahl's variant. Has no no-aspect test and does not use the mediator's own orb. | F01 |
| 7 | engine `manau yoga` | **Wrong.** Any hostile aspect counts. The text requires Mars or Saturn inimically aspecting the *swifter* significator within the malefic's own orb. | F01 |
| 8 | engine `kamboola yoga` | **Discrepancy.** Has no 16-grade classification, no ST 2.53 rule and no strength. Malformed when the Moon is a significator. | F01 |
| 9 | engine `gairi-kamboola yoga` | **Wrong.** Tests Moon within 12° of the Sun. | F01 |
| 10 | engine `khallasara yoga` | **Wrong.** Tests "Kamboola and not Gairi". | F01 |
| 11 | engine `rudda yoga` | **Partial.** Retrograde only. | F01 |
| 12 | engine `duphali-kuttha yoga` | **Wrong.** Tests lagna lord own or exalted. | F01 |
| 13 | engine `dutthottha-davira yoga` | **Wrong.** Tests a malefic significator. | F01 |
| 14 | engine `tambira yoga` | **Wrong.** Tests lagna lord > 29°. | F01 |
| 15 | engine `kuttha yoga` | **Wrong.** A copy of Duphali. | F01 |
| 16 | engine `durpaha yoga` | **Partial.** Checks 6/8/12 only. | F01 |
| 17–33 | `TajikaYogaEngine.check_*` (16) and `calculate_all_yogas` | Ithasala/Easarpha: Discrepancy (same as #3–4).<br>Nakta: requires ithasala with both, Wrong.<br>Yamaya: Discrepancy.<br>Manau: any aspect, mean orb, Wrong.<br>Kamboola: no grades, Discrepancy.<br>Gairi: Moon ≥ 29° with a significator, Wrong.<br>Khallasara: no lord ithasala, Wrong (it is the Jīrṇatājika ALT).<br>Rudda: 6° combust limit, Partial.<br>Duhphali: no slower/swifter test, Wrong.<br>Dutthota: "both retrograde", Wrong.<br>Tambira: "≥ 29 / ≤ 1", Wrong.<br>Kutta: "no aspect + kendra", Wrong.<br>Durapha: any malefic aspect, Partial.<br>Ikkavala/Induvara: logic OK, but houses come from `main.py` as **Aries-based signs**, Wrong input.<br>`calculate_all_yogas`: gates Manau, Rudda and others on its own wrong ithasala. | F01 (canonical module) + F02 (main ctx) |
| 34 | `jaimini.check_rashi_aspect` | **Correct.** The rāśi-dṛṣṭi table matches JS 1.1. | none |
| 35 | `jaimini.calculate_yogada` | **Discrepancy.** `continue` drops further types (lossy). No Lagna+HL+GL / Maha Yogada. Moon type not tied to the Moon-sign lord. Iterates non-graha keys. | F03 |
| 36 | `doshas.check_kaalsarp` | **Unused-classical.** No Ārṣa source; it is a modern convention. Left as is and labelled. | note only |
| 37 | `doshas.check_mangal_dosha` | **Variant / Unverified** (not Wrong): I did not locate the primary text for the {1,4,7,8,12} verse. Uses houses {1,2,4,7,8,12}. The common verse "lagne vyaye ca pātāle jāmitre cāṣṭame kuje" gives {1,4,7,8,12}; the 2nd is a southern variant. Venus is computed but unused. The exceptions are folk rules. | none, owner decision |
| 38 | `doshas.check_pitra_dosha` | **Modern convention.** BPHS pūrvajanma-śāpa rules differ. Labelled, no rewrite without the owner. | note only |
| 39 | `calculate_maitreya_yoga` | PHP parity OK. Classical source UNVERIFIED (searched MC ch.1, not found). | none |
| 40 | `calculate_gajachchhaya_yoga` / `_match_gajachchhaya` | PHP parity OK. Classical rule not re-derived this run: UNVERIFIED. | none |
| 41 | `calculate_special_yogas`, Sarvārtha-siddhi table | **Discrepancy vs MC 1.28–29** in both PHP and Python:<br>Sun +Rohini (3), missing 0 and 18.<br>Tue +12.<br>Wed +24, +25.<br>Thu missing 0.<br>Fri 16 instead of 10.<br>panchang-core documents these as "package rule mappings". | **Owner decision. Applies to all 3 repos.** |
| 42 | Amṛta-siddhi table | Matches common tables. Primary verse not found: UNVERIFIED. | none |
| 43 | `calculate_anandadi_yoga` | **Correct.** MC 1.23–25: names and start nakshatras 0, 4, 8, 12, 16, 20, 24 in the 28-nakshatra order. | none |
| 44 | `calculate_amritadi_yoga` | PHP parity OK. Source UNVERIFIED. | none |
| 45 | `_match_ravi_yoga` | **Correct.** MC 1.27: counts 4, 9, 6, 10, 13, 20. | none |
| 46 | `_match_pushkara`, `_match_aadal_vidaal`, `_match_jwalamukhi` | PHP parity OK. Classical source UNVERIFIED. | none |
| 47 | `_match_weekday_nakshatra`, `_filter_nakshatra`, `_nakshatra28_name` | Helpers. Correct; parity OK. | none |
| 48 | `_count_with_abhijit` | Equivalent to PHP. Correct. | none |
| 49 | Side finding, out of batch: `tajika/engine.py` pañcavargīya bala | **Wrong.**<br>`HADDA_TERMS` ≠ ST 1.33–38 (Aries starts with Mars-6, and the Moon appears in Cancer). ST gives Aries as Jupiter 6, Venus 6, Mercury 8, Mars 5, Saturn 5.<br>The decan sequence `[Mars, Mercury, Jupiter, …][(3s+k)%7]` is wrong: Aries 2nd decan gives Mercury, but the text gives the Sun (Chaldean order, ST 1.30). | Report to the batch owning `tajika/engine.py` |

## Decision trees (implemented in `astrology/tajika/configurations.py`)

### 1–2. Ikkavāla / Induvāra
- **IF** houses are counted from the lagna. Whole-sign is the default because Tajika bhāva cusps are not in ctx. ALT: Hāyanaratna 1.9 quadrant houses.
  - **IF** every one of the 7 planets is in 1, 2, 4, 5, 7, 8, 10 or 11, **THEN Ikkavāla** (ST 2.17).
  - **ELIF** every one is in 3, 6, 9 or 12, **THEN Induvāra** (ST 2.17).
- ALT (Yādava, TYS 6.5): an aspect between just two planets in angle/succedent, or in cadent/angle. Balabhadra rejects it.

### 3. Itthaśāla (L, K)
1. Find the swifter planet f and the slower planet s (G5).
2. **IF** there is a sign aspect (G3):
   - **IF** deg f ≤ deg s:
     - **IF** f is retrograde, **THEN** no itthaśāla (Hāyanaratna 3.3, tradition). A retrograde s ahead still counts, and the output flags `slower_retrograde`.
     - **ELIF** diff ≤ 0;0,30, **THEN perfected** (TYS 6.7).
     - **ELIF** diff ≤ orb (G4), **THEN ongoing** (Tājikālaṃkāra).
     - **ELSE future beyond orb** (TYS 6.11 example; Samarasiṃha). Not counted as a formed itthaśāla, but reported.
   - **ELIF** 0 < deg f − deg s < 1°, **THEN** still itthaśāla (ancient commentator on TBh 4.10).
3. **ELSE** (no sign aspect, or not covered above): **IF** f is at the end of its sign, s is in the *next* sign, and (30 − deg f) + deg s ≤ orb, **THEN future boundary** itthaśāla (Vāmana; the Venus 29° Aquarius / Jupiter 4° Pisces example).
   - ALT: any aspect from the next sign gives the "generalized" type. It is reported, not counted, because it would break the Khallasara example.
4. **Strength** = (orb_f − diff) / orb_f × 20 (Hāyanaratna 3.3; check: Sun 2° Leo, Mars 16° Scorpio → 1;20). It is 0 and flagged when diff exceeds orb_f.
5. **Days remaining** = diff × 12 (TYS 6.35 → 168 days).

### 4. Īsarāpha
- **IF** there is a sign aspect, deg f − deg s ≥ 1°, and the difference is within orb, **THEN Īsarāpha** (TBh 4.10).
- Strength = (f − s) × 20 / orb_f.
- Flag: a pair of benefics is non-destructive (Hillāja).
- Flag: Yādava says it is good at ≥ 12° (TYS 6.12–13). This is only reachable with Sun or Moon orbs; otherwise the result is "separated beyond orb".

### 5. Nakta
1. **IF** there is no sign aspect between L and K (ST 2.25). ALT: no aspect *within orbs* (TYS 6.14), reported in `alternate_matches`.
2. **AND** a mediator m is swifter than both (ST 2.25–27).
3. **AND** m aspects both by sign.
4. **AND** deg giver ≤ deg m ≤ deg receiver, with each gap within orb. The mediator separates from the giver and applies to the receiver (Hāyanaratna 3.5 commentary).
5. **AND** m has an itthaśāla with the receiver.
6. **AND** the giver is the swifter of the two lords (the commentary's direction). ALT: the other direction, reported.

### 6. Yamayā
1. **IF** there is no sign aspect between L and K (TBh 4.13).
2. **AND** the mediator is slower than both.
3. **AND** it aspects both by sign.
4. **AND** deg giver ≤ deg m ≤ deg receiver, with each gap ≤ the **mediator's own orb** (TBh 4.13).
5. **AND** the giver is the swifter lord (ST 2.29–30).
- ALT (Sahl): both lords apply to the slow planet. Reported.

### 7. Maṇaū
1. **IF** there is an itthaśāla between L and K.
2. **AND** Mars or Saturn (not a significator) aspects the **swifter** significator inimically: same sign, 4/10 or 7.
3. **AND** |deg difference| ≤ the malefic's **own** orb, whether its degrees are lower or higher (TYS 6.19; Samarasiṃha MJ 3.8). **THEN Maṇaū.**
- ALT (Haribhaṭṭa): the malefic has an itthaśāla or isarapha with an *enemy* swifter planet. Reported.
- UNVERIFIED (not evaluated): the second limb, where a malefic occupies the house of the matter and takes the light, because the karya house is not passed in.

### 8. Kambūla
1. **IF** the Moon is not a significator.
2. **AND** there is an itthaśāla between L and K.
3. **AND** the Moon has an itthaśāla with L, K or both (ST 2.36). The standard superior/superior reading needs both (Balabhadra). ALT: either one (TYS 6.24).
4. **Grade** = Moon class / planet class, giving 16 grades (ST 2.37–47):
   - Superior: own domicile or exaltation.
   - Middling: own haddā (the **ST 1.33–38** table), own decan (Tājikālaṃkāra / ST 1.30), or own navāṃśa (= musallaha, TYS 4.25). Yādava adds own triplicity (= decan here).
   - Inferior: fall, or an enemy's domicile. Default enemy scheme: Romakatājika/Hillāja aspect scheme, enemy at 1/4/7/10. ALT: Tājikasāra 73 constant enemies (`friendship=`). UNVERIFIED which tradition Balabhadra uses: his example calls the Sun "neutral" to Venus, which fits neither fixed scheme.
   - Neutral: none of the above.
   - "Minute" lack of dignity: within 1″ of the boundary of the division that confers the dignity (ancient commentator on ST 2.42; the ST 2.43 example has all three planets at 10°).
5. **Special rule** (ST 2.53–54): one lord in fall and the other neutral gives an insignificant result.
6. **Strength** = mean of the three 20-point strengths (Hāyanaratna 3.6).

### 9. Gairikambūla
1. **IF** there is an itthaśāla between L and K.
2. **AND** the Moon's sign is not aspected by L or K.
3. **AND** the Moon has no present itthaśāla with any planet.
4. **AND** the Moon is at the end of its sign with a future boundary itthaśāla to a planet P in the next sign (TYS 6.25–26; ST 2.58–60).
5. Auspicious **IF** the next sign is P's domicile or exaltation; otherwise evil (TYS 6.26; Tājikālaṃkāra).
6. Sub-grades as in Kambūla.

### 10. Khallāsara
- **IF** the Moon has no sign aspect and no itthaśāla with L or K, **AND** L and K **have** an itthaśāla, **THEN Khallāsara** (TYS 6.27; Balabhadra's default).
- ALT (Jīrṇatājika): L and K have *no* itthaśāla. Reported.

### 11. Radda
1. **IF** there is an itthaśāla between L and K.
2. **AND** a significator is retrograde, set (combust, from `planetary_states`), or in house 6, 8 or 12 (TYS 6.28).
- TBh 4.26 timing:
  - Swifter cadent, slower angular: delay, then success.
  - Swifter angular, slower cadent: success, then destruction.
- UNVERIFIED (not evaluated): "approaching the Sun's rays" and "overcome by a malefic". No source defines their thresholds.

### 12. Duḥphālikuttha
- **IF** there is an itthaśāla, **AND** the slower planet is in its own domicile, exaltation or own triplicity (decan), **AND** the swifter planet has no dignity (TBh 4.27), **THEN Duḥphālikuttha.**
- ALT (commentator): a dignified swifter planet also accomplishes the matter. Reported, not named Duḥphālikuttha.

### 13. Dutthotthadabīra (Jīrṇatājika)
- **Form 1:** L and K are both weak, have an itthaśāla, and one of them has an itthaśāla with a dignified third planet.
- **Form 2:** two dignified planets, swifter than the weaker (slower) significator, both have an itthaśāla with it.
- "Weak" is taken as fall or an enemy domicile: UNVERIFIED operationalisation. The examples use falls.

### 14. Tambīra (Hāyanasindhu)
- **IF** there is no itthaśāla or īsarāpha between L and K, **AND** one significator is dignified, at the end of its sign, and swifter than a dignified planet in the next sign, with (30 − d) + d′ ≤ the significator's own orb, **THEN Tambīra.**
- The text's example (Saturn 29° Aquarius → Jupiter 5° Pisces) needs true speeds, with Saturn faster. Gansten notes this too.

### 15. Kuttha (TBh 4.29a), per planet
- All of these must hold: dignified; in an angle; aspecting the lagna (automatic from an angle); joined or aspected by a benefic; no malefic contact; not combust; direct.
- UNVERIFIED: kāla-bala is not evaluated.
- Benefics are taken as Jupiter, Venus, Mercury and Moon. The Mercury and Moon conditions are UNVERIFIED.

### 16. Duruḥpha (TBh 4.30), per planet
- Any one of: set; retrograde; joined or aspected by a malefic; in house 6, 8 or 12; in the 7th from its own domicile; itthaśāla with a fallen planet.
- UNVERIFIED (not evaluated): Rāhu's mouth/tail, and the Moon rules of ST 2.73–74.

## Tests

All in `research/yogas/tests/`, built from the texts' worked examples. **22 passed** in the repo copy using `/workspace/venv-astro`.

`test_tajika_configurations_F.py` covers:
- Tables: the ST haddā, Chaldean decan and navāṃśa tables.
- Ithasala strength: Yādava's 1;20 and 168 days, and the moiety ALT failing that example.
- Ithasala types: Vāmana boundary, TYS 6.11 future, the 1° rule and isarapha.
- Nakta: ST 2.26, and the TYS 6.15 ALT.
- Yamayā: ST 2.29.
- Maṇaū: TYS 6.20, three cases.
- Kambūla: ST 2.48 superior/superior, and the ST 2.43 junction rule.
- Gairi (ST 2.58) and Khallāsara examples.
- Radda: three examples, including the TBh 4.26 timing.
- Duḥphāli (TBh 4.27) and Dutthottha (both forms).
- Tambīra, with and without true speed.
- Ikkavāla from the lagna.
- Wrapper and engine delegation.

`test_jaimini_yogada_F.py` covers Maha Yogada, every type reported, the Moon-sign-lord flag, and the non-graha filter.

Not run: the full existing test suite. The run was interrupted; only the batch-F tests were executed.

## Patches (`research/yogas/patches/`)

- **F01_tajika_canonical.patch:**
  - Adds `astrology/tajika/configurations.py`.
  - `TajikaYogaEngine.calculate_all_yogas` delegates to it and a new `.analyze()` is added.
  - The 16 engine dispatch lines call the new `_tajika_canonical`.
  - The old `_check_*` and `check_*` methods are left as dead code for API compatibility; delete them in a follow-up.
- **F02_main_ctx_tajika_yogada.patch:** the Tajika ctx gains `asc_lon` and `planetary_states`, which fixes the houses-from-Aries bug. Yogada receives `special_lagnas`.
- **F03_jaimini_yogada.patch.**
- **F04_tests.patch.**

## Needs the owner (Jayesh): not patched

1. **Sarvārtha-siddhi table vs MC 1.28–29.** It is a festival/muhūrta rule set, and the change must be applied to panchang-core PHP, nirnay and astrology together. The proposed exact sets:
   - Sun {0,7,11,12,18,20,25}
   - Mon {3,4,7,16,21}
   - Tue {0,2,8,25}
   - Wed {2,3,4,12,16}
   - Thu {0,6,7,16,26}
   - Fri {0,6,10,21,26}. ALT: some sites read Anurādhā for Pūrva Phalgunī.
   - Sat {3,14,21}
2. **Mangal dosha 2nd-house default:** keep {1,2,4,7,8,12} or switch to {1,4,7,8,12}? Also, whether to use Venus.
3. **Default orb rule (G4):** "either own" (evidence-based) vs the previous moiety.
4. **Kambūla enemy scheme:** aspect scheme vs Tājikasāra 73.
5. **Side finding #49** (pañcavargīya haddā and decan tables) belongs to another batch.


## Red-team delta (redteam/F.md), applied 23 Oct 2026, 22:40–23:00 IST

1. **F-1 Ikkavala.** Verdict changed from Wrong to Downgrade to Alternate.
   - The ST 2.17 default is kept.
   - The Yādava (TYS 6.5) pair form is added as the labelled option `ikkavala_mode="yadava"`. Both forms are always reported, under `st` and `yadava`.
   - Induvara stays Wrong (it matches neither view; confirmed by the red-team).
2. **F-3 Orb.** The default changed from max-of-orbs (inferred from examples) to **`swifter_own`**, which is textually attested:
   - Tājika Nīlakaṇṭhī Hindi ṭīkā on Saṃjñā verse 4 (archive.org `tajika_nilakanthi`, djvu around line 2226): "वस्तुतः शीघ्रके दीप्तांश संख्याके भीतर", i.e. ongoing = within the swifter planet's orb; future = the swifter still to bring the slower inside its own orb.
   - Hāyanaratna 3.3: the 20-point strength is computed on the swifter planet's orb.
   - Options: `either_own` (inferred from examples), `moiety` (old repo behaviour; no Sanskrit source found anywhere in the full Hāyanaratna text) and `tilaka12` (Tājikatilaka).
   - Known consequence: under the default, TYS 6.21 (Venus 8°, Jupiter 16° Pisces, diff 8 > Venus 7) is *not* a present ithasala. Yādava's own example works only under `either_own`, `moiety` or `tilaka12`. This is now covered by a test.
3. **F-4 "1″ boundary".** The rule itself is attested by the ancient commentator on ST 2.42 (Hāyanaratna 3.6): "The second, minute form, concerning seconds of arc, is when they are located at the [very] beginning or end of a domicile, haddā, decan or ninth-part". **No numeric width is given.**
   - Now a labelled option `sandhi_arcsec` (default 1.0, the narrowest reading, OPERATIONAL). `None` disables it.
   - "Weak" (Dutthottha) and the enemy scheme (Kamboola) were already marked as operational options; that is unchanged.
4. **F-4/F-5 "TBh/TYS not re-fetched".** The verses were read from the cached Hāyanaratna text (`src/c904–c918.txt` and `hr_full.txt`), and the quotes above are taken from it. The red-team's Unverified label means "not re-fetched by the red-team", not "contradicted".
5. **Rule "never call code Wrong without a contradicting primary verse"** — every verdict was re-checked:
   - Ikkavala, Ithasala orb and Mangal were downgraded (see above).
   - Kaalsarp and Pitra stay "no classical source", which is not a Wrong verdict.
   - All remaining Wrong verdicts cite a contradicting verse:
     - Induvara: ST 2.17
     - Manau: TYS 6.19 / MJ 3.8
     - Gairi: TYS 6.25–26
     - Khallasara: TYS 6.27
     - Duhphali: TBh 4.27
     - Dutthottha: Jīrṇatājika
     - Tambira: Hāyanasindhu
     - Kuttha: TBh 4.29a
     - Nakta (tajika file): ST 2.25
     - Haddā side finding: ST 1.33–38
     - Decan side finding: ST 1.30
6. **open_questions/** did not exist when this delta was applied, so no orb or Kamboola answers were incorporated. Re-check it when answers arrive. The orb and Kamboola enemy-scheme choices are switchable without code changes.
7. **Full suite.** Run with F01–F04 applied vs a clean `b797f46` baseline. See the final report.

### open_questions/ answers (q09–q13 arrived during this pass)
- **q12 orbs.**
  - Confirms each planet's own orb (TN 1.81–82; Tājika Bhūṣaṇa 2.9–10; Tājikatilaka). It finds no classical source for the half-sum (modern only). Our `moiety` option is therefore labelled MODERN.
  - q12 notes that TN "does not say whose orb governs" and suggests `max` as the default. This audit's TN ṭīkā line (≈2226, "शीघ्रके दीप्तांश") and the Hāyanaratna 3.3 strength formula point to the swifter planet, so `swifter_own` stays the default and `either_own` (= max) is the switchable option. **This needs an owner decision.**
- **q12 boundary.**
  - The 1″/30″ perfect-ithasala test is already implemented (TN 2.4 / TYS 6.7).
  - The TBh 2.10 1° isarapha rule is already the default.
  - The orb edge is inclusive (Interp.), which matches the code.
  - The dignity-sandhi width is not addressed by q12, so it stays an OPERATIONAL option.
- **q12 Kamboola.**
  - TN 2.22–27 gives the sixteen tiers, with "ari" = Tājika aspect-friendship (TN 1.81). This matches our default `friendship="aspect"`.
  - The Tājikasāra-73 constant-friend scheme remains an option. **The enemy-scheme question is resolved with no code change.**
- **q11 Mangal.**
  - Scheme A (1,12,4,7,8; anonymous verse quoted in the Piyushadhara comm. on MC 6.7, not MC 6.7 itself, per q11b) is primary. Scheme B (the Kerala verse with the 2nd house) is the variant, so the dosha engine's 2nd-house form = Scheme B, **Variant** (confirmed).
  - The cancellations are in matchmaking RULESET R-KJ-01..06. Aligning `doshas/engine.py` with that is left for the owner; it is not patched here.
- **q10 Sarvartha Siddhi.** Table from MC 1.28–29, with Mercury and Venus commentary variants. This is a **muhūrta/panchang rule**: per the owner's rules, it is not patched and needs an owner decision (and applies to all 3 repos).
- **q09 / q13** are not batch F. Nothing applied.

## q12b / q11b adoption
- **Orb default kept `swifter_own`, inclusive (gap ≤ orb):** TN comm. on 2.5-6; Hayanaratna 3.3/3.4. `either_own` = option (TN 1.82 is about aspect strength; Interp.). `moiety` (half-sum) = MODERN option, no primary verse. Regression test `test_orb_modes_tys_6_21` documents the TYS 6.20-22 tension (default: no ithasala; larger-orb and half-sum: ithasala). Added `test_swifter_own_gap_equal_orb_inside`.
- **Mangal citation fixed:** q11, RULESET R-KJ-01. Muhurta Ganapati 62-66 cancellations added as R-KJ-07..10: attributed, scan-unverified, options off by default. `doshas/engine.py` is not changed (no MC 6.7 citation there; alignment still left for the owner).
