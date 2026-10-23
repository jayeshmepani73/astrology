# Audit C: Raja yogas (Parashari, Viparita, Jaimini, Argala, Neechabhanga)

**Repository:** `/tmp/amain`, commit b797f46, file `astrology/yogas/engine.py`. The original was not touched.
**Test copy:** `/workspace/audit_C/repo`. All patches are applied and staged there, not committed.
**Patches:** `audit_C/patches/C01..C13_*.patch`. They are cumulative, so apply them in order; C13 needs the `_hn` helper from C06. `C00_ALL_combined.patch` holds all of them in one file.
**Tests:** `audit_C/tests/test_raja_batch_c.py` has 14 tests. On the patched copy all 14 pass. On the original b797f46 code 11 fail and 3 pass, so the tests do detect the bugs.

**Source rules**
- Arsha texts (BPHS, Jaimini Upadesha Sutras) are the default. Every other text is recorded as an alternate.
- "Searched, not found" means I looked in these places and found nothing: BPHS (Santhanam text on jyotishvidya), JUS (siva.sh), PD/JP/Saravali (vedicpupil, siva.sh, archive.org), Raman's *300 Combinations* (1947 OCR on archive.org, saved at `/workspace/audit_C/src/raman_flat.txt`), and general web search.
- Hora Sara, Manasagari, Sarvartha Chintamani, Nadi texts and the Samhitas: I found no machine-readable verse text for any of them for these yogas, so their status is "searched, not found / unverifiable". I did not invent any rule from them.
- Uttara Kalamrita 4.22 was found through secondary quotes only.
- JHora/PyJHora count as software behaviour only, never as a source. PyJHora's `raja_yoga.py` (neecha_bhanga, vipareetha, dharma_karmadhipati) and `yoga.py` (harsha/sarala/vimala, indra, siva, gouri, brahma, hari) exist. I did not diff the code line by line, so those are not cited for any rule.

## Global defects found during the audit

| ID | Problem | Effect | Fix |
|---|---|---|---|
| G1 | Missing special lagnas. `main.py` (around line 279) calls `verify_chart` without `special_lagnas`. `calculate_all_jaimini_lagnas` writes the key **"Ghatika Lagna"**, but the engine read "Ghati Lagna" (the key used by `points.py`). | Jaimini Rajayoga's supreme branch and Parama Raja **never ran in production**. | C11 accepts both keys. The caller in `main.py` still has to be wired; that is not patched because it is outside the engine. |
| G2 | Missing planets defaulted to 0.0. `.get(p, 0)` and `if mon:`-style checks treat a missing planet as being at 0° Aries, and treat a real planet at 0.0° as missing. | False results. | C02, C04 and C13. |
| G3 | Moon and Mercury are always counted as benefics (`NATURAL_BENEFICS`). | Affects Trimurti, Subhargala and Hari/Hara/Brahma. | Already flagged globally; not re-patched here. |

## Decision trees and classification

Notation: `H(p)` is the house of `p` from lagna (inclusive count). `K` means kendra (1, 4, 7, 10). `T` means trikona (1, 5, 9).

### 1. Harsha / Sarala / Vimala (dispatch → `_check_vipareeta_raja(6/8/12)`): **Stub**
The old method computed the house and returned None, so the yoga **never fired**. C01 adds `_check_viparita_named`, and only these three names are re-dispatched to it.
```
L = lord(n), n ∈ {6:Harsha, 8:Sarala, 12:Vimala}
└─ L present? no → False
   └─ H(L) ∈ {6,8,12} → YOGA            [PD 6.57; Raman 1947 #109-111]
      ALT-1 (PD 6.57 as read by some translators): the n-th bhava must also be joined
            or aspected by a malefic. Not implemented; this needs a decision.
      ALT-2 (Uttara Kalamrita 4.22, secondary quote): L8 in 6/12, L6 in 8/12, L12 in 6/8,
            linked by exchange, conjunction or aspect, with no link to any other lord.
            Own house is excluded. This is a separate "Viparita/Rajadhirajeshwara" rule;
            not implemented.
      BPHS: searched, not found under these names.
      Retrograde, combustion, degree and avastha qualifiers: none found in the texts.
```
"dur yoga" and "kuhu yoga" still go to the old stub. They belong to another batch and are left unchanged.

### 2. Neechabhanga (`_check_neechabhanga`): **Discrepancy**, fixed in C02
```
For each graha p in Sun..Saturn with dignity = Debilitated (nodes excluded: no
classical basis for node neechabhanga; searched BPHS/PD/JP, not found)
 ├─ R1 lord of the debilitation sign in K from Lagna OR from Moon    → BHANGA [PD 7.26, 7.29, 7.30; JP 7.13]
 ├─ R2 lord of p's EXALTATION sign in K from Lagna OR from Moon      → BHANGA [PD 7.26, 7.29, 7.30; JP 7.13]
 ├─ R3 debilitation-sign lord and exaltation-sign lord in mutual K   → BHANGA ("chakravarti") [PD 7.27]
 ├─ R4 p aspected (graha drishti) by its sign lord                   → BHANGA [PD 7.28]
 │     strength+: p not in 6/8/12                                    [PD 7.28, second half]
 ├─ OPT a: the planet exalted in p's sign is in K ("according to some", translator note)
 │         → this was the old rule 2; now off by default
 └─ OPT b: p itself in K from Lagna/Moon (translator note): not implemented
BPHS: searched, not found. Saravali: ch.45 covers debilitation effects only; not found.
```
- Old bugs: rule 2 used the wrong planet; R3 and R4 were missing; nodes were included; the `if mon:` check had the 0.0 bug.
- Note: R1, R2 and R3 together cover every sign whenever both lords are present (verified exhaustively while writing the tests). Read literally, PD 7.27 makes cancellation very common. This is reported, not changed.

### 3. Kendra/Kona Rajayoga (live method at line 4749; the copy at line 4026 is dead): **Discrepancy**, fixed in C03
```
├─ a planet that owns a K and a T (not L1) and does not own 6/8/12 → YOGA (yogakaraka) [BPHS 34.13; 34.15]
└─ for each kendra lord kl and trikona lord tl (kl ≠ tl):
     exclusion: either one also owns 6/8/12 (L1 exempt)  → skip           [BPHS 34.15]
     ├─ same sign                                          → YOGA          [BPHS 34.11-12]
     ├─ full mutual graha drishti (special aspects too)    → YOGA          [BPHS 34.11-12]
     ├─ exchange                                           → YOGA          [BPHS 34.11-12]
     └─ tl in a kendra, or kl in a trikona                 → YOGA          [BPHS 34.11-12]
Extra BPHS readings, recorded but not used as separate gates: 39.33-34 (L5/L9 joined or mutually
7th) and 39.37 (L4/L10 joined with L5/L9).
```
- Old bugs: the yogakaraka was skipped; only plain 7th-sign opposition counted as aspect; the 34.15 exclusion and the placement rule were missing.
- Open point: does BPHS 34.15 count 3 and 11 as "evil" houses? Unverifiable. I used 6/8/12 only.

### 4. Dharma-Karmadhipati: **Discrepancy**, fixed in C04
```
L9 == L10 → YOGA | conjunct | full mutual aspect | exchange → YOGA   [BPHS 34.11, 39.37; Raman]
```
- Removed: the "mutual kendra/trikona" test. It measured each lord from lagna, not from each other, and has no classical support.
- Also fixed: the 0.0 bug.

### 5–6. Brahma / Hari / Hara (trimurti): **Correct**, apart from G3
- Hari: benefics in 2, 12 and 8 from L2 [BPHS 36.35-36].
- Hara: benefics in 4, 9 and 8 from L7 [BPHS 36.35-36].
- Brahma: benefics in 4, 10 and 11 from L1 [BPHS 36.35-36].
- I did not find a strength, combustion or other qualifier in the text.

### 7. Brahma Yoga (specific): **Discrepancy**, fixed in C08
```
Jupiter in K from L9 AND Venus in K from L11 AND Mercury in K from (L1 OR L10)  [Raman 1947 #65]
```
- The old code used "L11 in K from L2" in place of the Venus and Mercury conditions.
- BPHS: searched, not found.

### 8–9. Hari specific / Hara specific: **Unverifiable** (likely invented)
- I searched BPHS, Raman, PD, JP and the web and found nothing. Not patched, apart from the missing-planet guard needed through `_hn`.
- "hara specific" is also dispatched for hara yoga and guru gangadhara. That is wrong-dispatch risk for another batch.

### 10. Trimurti Yoga (benefics in 2, 9 and 11): **Unverifiable**
- In BPHS 36, "Trimurti" is the umbrella name for Hari, Hara and Brahma. No 2/9/11 rule was found anywhere.

### 11. Siva Yoga: **Discrepancy**, fixed in C06
```
H(L5)=9 AND H(L9)=10 AND H(L10)=5      [Raman 300 Comb. (later edition #50; secondary astrojyoti quote)]
```
- The old rule was "L5–L10 conjunction or aspect", which has no source.

### 12. Indra Yoga: **Discrepancy**, fixed in C07
```
L5 in 11 AND L11 in 5 (exchange) AND Moon in 5   [Raman 1947 #66, verified in the OCR]
```
- The old rule (Mars 3rd from the Moon, Jupiter 7th from Mars) has no source.

### 13. Gauri Yoga: **Discrepancy**, fixed in C05
```
NL = lord of the D9 sign of L10
NL in house 10 AND NL exalted AND L1 in the same sign as NL → YOGA   [Raman 1947 #28, verified]
ALT (Raman: "another school"): L9 and the Moon both in own/exaltation signs that are K/T (school="raman_alternate")
```
- Old bugs: the code did not require NL in the 10th or conjunct L1. Its fallback navamsa used `lon % 30`, which is wrong; it is now `floor(lon * 9 / 30) mod 12`.

### 14–15. Parijata yoga / Parijata (parashara): **Discrepancy** (both), fixed in C10
```
L1 in S1; D1 = lord(S1); D2 = lord(sign of D1); N = lord(navamsa of D1)
for c in {D2, N}: H(c) ∈ K∪T OR c exalted → YOGA                    [JP 7.156, verse text fetched]
ALT allow_own_sign: own sign/MT also counts                          [Raman 1947 #49; OCR partly truncated]
```
- BPHS ch.36: not found. "Parijatamsa" there is a varga dignity (Raman also lists it as one).
- PD 6.35 contains Parvata/Kahala, not Parijata.

### 16. Jaimini Rajayoga: **Discrepancy**, fixed in C11 (see also G1)
```
special lagnas present? no → False
one graha whose Jaimini rashi drishti covers Janma L, Hora L and Ghatika L → YOGA   [JUS 1.3.24]
ALT mode="any": aspects lagna OR HL OR GL                                           [BPHS 39.12, Santhanam English]
OPT occupation_counts: not in the text; off by default
```
- Removed: counting the planet's own sign as an aspect, and the fallback to karaka pairs.

### 17. Parama Raja (Jaimini): **Wrong-dispatch / duplicate**
- The dispatched name is "parama raja yoga (jaimini)", the live method is at line 7409, and it uses the same rule as #16. C11 now delegates it to #16.
- The dead version at line 5971 resembles BPHS 39.48 (benefics in kendras, malefics in 3/6/11), but its thresholds are wrong. It is unused.

### 18–22. AK-AmK, AK-DK, AK-PK, AmK-PK, AmK-DK (conjunction or Jaimini aspect)
- **AK-PK: Correct** [BPHS 39.3-4].
- The other four: **Unverifiable**. They match modern Jaimini practice; I searched BPHS 39 and JUS and found nothing explicit.

### 23. Senadhipa: **Discrepancy**, fixed in C12
```
refs default = {AK, AL, Lagna}; malefic in 3rd AND in 6th from any ref     [BPHS 40.7]
ALT refs={L1,L7}, need_both=False ("karmaṇi dāse vā", 3rd OR 6th)          [JUS 1.3.36; katapayadi karma=3, dāsa=6]
```
- The old code used AL only, with OR.
- Related: JUS 1.3.31-35 (malefics 3/6 from AK; benefics 2/4/5/8 from L1/L7) are rajayogas for the dead `_check_rajalakshana` (see below).

### 24–28. Argala rajayogas: **Discrepancy against the only source found; not patched**
Ardhargala, Tripadargala, Poornargala, Padargala and Subhargala.

The only definition I found is I. Rangacharya, *Lessons in Jaimini Astrology 4* (saptarishisastrology.com). That is a modern source, not Arsha. The JUS argala sutras (1.1.5-9: argala in 2/4/11, obstruction in 12/10/3) do not name these yogas: searched, not found.

| Yoga | Rangacharya's rule | Old code |
|---|---|---|
| Poornargala | Yogada in a movable sign, with 3 occupied argala signs covering movable, fixed and dual signs. | Every planet treated as the Yogada; required occupation of 2, 4 and 11. |
| Tripadargala | Yogada in a fixed sign, 2 such argala signs. | Same as Poornargala. |
| Ardhargala | Yogada in a dual sign, 1 such argala sign. | At least 1. |
| Padargala | Benefic or exalted malefic in the 5th or 9th from the Yogada. | AK with 2/4/11. |
| Subhargala | Benefic argala. | Benefic in 2/4/11 from lagna. |

All of them also require the virodhargala signs to be empty, and count in reverse from even signs. The code ignores both. The Yogada (the aspecting planet across D1/D9/D3) is defined in Rangacharya's Lesson 3, which I could not retrieve. A correct rule tree cannot be written without it, so I left these unpatched rather than invent the missing part.

### 29. Venus-node: **Unverifiable**
- The code checks Venus with a node in a kendra/trikona; the DB rule is a node in 6/8 with Venus in lagna. No source was found for either.

### 30. Sthira-rashi: **Unverifiable**
- Saturn and Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo, attributed to "Garga Hora 39". No text was found. The code does match the DB rule, including the falsy guard (a 0.0 planet counts as missing).

### 31. Karmadhipati: **Unverifiable**
- The rule is L10 in a kendra. C13 fixes the missing-planet bug.

### 32–35. Shakra, Vishwa, Kala, Narayana: **Unverifiable**
- These are kept as they were. C13 fixes the missing-planet bug for all four. I searched Raman (1947 OCR), BPHS, PD and JP and found none of them.

### 36. Subhapada: **Discrepancy (code bug)** with an **Unverifiable** rule
- The rule is L1, L4 and L9 exalted, own sign or moolatrikona.
- C09: the code compared against "Own Sign", but the engine's dignity string is "Own". It also returned True when the lords were missing.

## Dead methods (**Unused-method**)

| Method | Rule in the code | Classical note |
|---|---|---|
| `_check_parivartana` (line 1434) | Exchange, plus Maha/Dainya/Khala | PD ch.6 Parivartana: Dainya involves 6/8/12; Khala involves the 3rd; Maha is the rest. PD chapter verified, verse number unverified. Logic correct, but nothing dispatches it. |
| `_check_rajalakshana` (line 1631) | Benefics in 2/4/5, OR strong L10 with a benefic | Raman #10 Rajalakshana: Jupiter, Venus, Mercury and Moon in lagna or kendras. JUS 1.3.32: benefics in 2/4/5/8 from L1/L7. Neither matches the code. |
| `_check_manipravala` (line 3961) | 2, 3 and 4 occupied | Searched, not found. |
| `_check_prasiddhi` (line 4644) | Jupiter with the Sun | Searched, not found. |
| `_check_rajabhanga` (line 4720) | L10 debilitated, OR L11 debilitated or in a dusthana | Searched, not found. |
| `_check_agni_marutha` (line 4841) | Mars and Saturn in the same sign | Searched, not found. |

## Qualifiers asked for in the directive

You asked me to look for these qualifiers: retrograde, combustion, orb, nakshatra or pada, avastha, and shadbala thresholds. **None of the verses fetched for these yogas states such a qualifier**: BPHS 34/36/39/40, PD 6.57 and 7.26-30, JP 7.13 and 7.156, JUS 1.3.24/31-36, and Raman. The only qualifiers found are:
- PD 7.28: the debilitated planet outside 6/8/12 strengthens the yoga.
- BPHS 34.15: dual lordship of an evil house.
- UK 4.22: no link with other lords.

Strength and timing remarks in Raman's introduction are commentary and are not encoded.

---
## Pass 2–3 progress (2026-10-23, IST)

**New patches:**
- **C14:** `main.py` now passes `special_lagnas=special_lagnas_raw` into the D1 `verify_chart` call. This fixes G1.
- **C15:** Harsha/Sarala/Vimala gets the option `require_malefic_on_bhava` (the alternate reading of PD 6.57).
- **C16:** neechabhanga gets the option `include_self_in_kendra` (translator's note to PD 7.26-30).
- **C17:** kendra-kona gets the options `evil_houses` (the scope of BPHS 34.15 could not be verified) and `use_placement`.
- **C18:** dead method `_check_rajalakshana` is rewritten. Default `school="raman"` follows Raman 1947 #10 (verified in the OCR): Jupiter, Venus, Mercury and Moon all in lagna or kendras. Option `school="jaimini"` follows JUS 1.3.32-33. The branch "strong L10 with a benefic" was removed: searched, not found.
- **C19:** Harsha/Sarala/Vimala gets `school="uttara_kalamrita"`, implemented by `_check_viparita_uk`. The rule is UK 4.22, verified in the library copy (P.S. Sastri translation): L8 in 6/12, L6 in 8/12, L12 in 6/8 (own house excluded), related to another dusthana lord by conjunction, mutual aspect or exchange, and with no such relation to any other planet.

`C00_ALL_combined.patch` has been regenerated and now includes `main.py`.

**Tests:**
- 42 in total, all passing: `test_raja_batch_c.py` (14) and `test_raja_batch_c_branches.py` (28).
- One end-to-end test runs `verify_chart` with the YAML-like database and shows that Jaimini Rajayoga and Parama Raja fire only when special lagnas are passed.

**Library search** (`/workspace/research/yoga_sources/`):

| Text | What I searched for | Result |
|---|---|---|
| Hora Sara (Santhanam, English) | Harsha, Sarala, Vimala, viparita, Siva, Gauri, Vishwa, Sakra, Narayana, Subhapada, Brahma yoga, neechabhanga | No defining verse. The notes mention Jataka Marthanda's opinion that only the lagna lord's neechabhanga is a rajayoga; that is commentary, recorded as an alternate and not coded. Hora Sara 21 (Sarva Bhauma: L1 exalted, not in a debilitated or enemy amsa, alone, in an angle) is a different yoga. |
| Uttara Kalamrita | Viparita | 4.22 verified; coded as C19. |
| Sarvartha Chintamani (Mahidhar Sharma, Hindi) | "Parijata" | Found only "Parijatadi" as a varga-count dignity (ch.1, vv.23-24), cancelled when the planet is in a dusthana, an enemy sign, debilitation, combustion or marana avastha. This supports my note that Parijata in BPHS/SC is a varga label, not the JP 7.156 yoga. |
| Sarvartha Chintamani | Neechabhanga, Harsha, Indra, Gauri, viparita-rajayoga | No defining verse found; the OCR is noisy. |
| Manasagari (Hindi) | Neechabhanga, Parijata, Gauri, Harsha, viparita | No defining verse found. |
| JUS (KVA PDF) | — | The file is still downloading (xref error). Rangacharya's Yogada (needed for the argala yogas) and Garga Hora (needed for Sthira-rashi) are not in the library yet. |

### Pass 3b: new library texts (PD, JP vol II, Saravali, Brihat Jataka; IST)
**Phaladeepika (V. Subrahmanya Sastri, 2nd ed. 1950)**
- **6.57 verified.** Text: "If the lords of the several Bhavas … occupy the 6th, 8th or 12th, **or** if the Bhavas be associated with or aspected by malefics…". This confirms the OR reading as the default; the C15 option `require_malefic_on_bhava` is the AND alternate.
- **PD 6.57 covers all 12 bhavas**, including Kuhu (L4) and Duryoga (L10). Kuhu and Duryoga are outside batch C, but the Dur/Kuhu stubs should reuse `_check_viparita_named` (that is a batch-D note).
- **Neechabhanga PD 7.26-29 verified verbatim** against R1–R4:
  - **7.26:** the lord of the debilitation sign **or** the lord of the planet's exaltation sign is in a kendra from the Lagna or the Moon. The Note says "according to some", the planet exalted in that rasi; that is the `include_exalted_here_variant` option.
  - **7.27:** the two lords are in mutual kendras.
  - **7.28:** the debilitated planet is aspected by its sign lord. It is stronger if the debilitated planet is outside 6/8/12; that is a grading only and is not coded as a gate.
  - **7.29:** repeats 7.26.

**Jataka Parijata**
- Only Vol II (chapters 8–18) is in English in the library. Its index confirms "Neechabhanga Rajayoga vii, 13".
- The text of JP 7.13 and 7.156 (Vol I) is still not in the library. Both remain "cited via secondary/index only".

**Saravali (Santhanam OCR)**
- I searched for neechabhanga, viparita, Harsha, Parijata, Gauri, Sthira and argala: found none in the English OCR.

**Garga Hora**
- Only metadata has arrived so far. Sthira-rashi is still unverified.

## Pass 4–5 (23 Oct 2026, IST): red-team C applied; Moon paksha; all 43 items treed and tested

### Red-team verdicts (redteam/C.md) applied (C20)
| RT | Action |
|---|---|
| C-1 Neechabhanga R3 "mutual kendra" | **Removed.** PD 7.27 says "kendre" (in kendra), which R1/R2 already cover. Sastri's English "mutually" is noted but not coded. Test `test_nb_r3_mutual_removed`. |
| C-2 R4 (PD 7.28 aspect by sign lord) | Moved behind `include_pd_7_28_aspect=False` and labelled as an extension. |
| C-3 "exalted here" variant | Already an option (`include_exalted_here_variant`), off by default. |
| C-4 BPHS 34.11/13/15 | Already applied (C17). |
| C-5 Kendra-kona placement branch | Default is now `use_placement=False`; the branch is an option until a source turns up. |
| C-6 Indra/Brahma/Gauri | Already applied. |
| C-7 Siva #63 | Stays **unverifiable**. The p.#63 scan is needed. Code verdict: unconfirmed. |
| C-8 Harsha/Sarala/Vimala | Applied, with the PD 6.57 option `require_malefic_on_bhava`. |
| C-9 Parijata | Agree, with one refinement below. |

### Moon nature (moon_paksha/report.md)
- `_is_benefic(ctx, p)` default: Moon is benefic iff (Moon−Sun) mod 360 is in [0, 180). This is the Shukla paksha reading of BPHS 3.11, PD 2.27, JP 2.8-9 and HS ch.2.
- `ctx["moon_nature"]` options:
  - `"ashtami"`: 90 ≤ e < 270 (UK translator gloss; Raman GBB).
  - `"always"`: the legacy behaviour.
- `ctx["benefic_fn"]` and `ctx["malefic_fn"]` are full overrides.
- If the Sun is missing, the test falls back to `always`.
- The trimurti family and the argala trikona/third rules use it.

### New primary text this pass: Jataka Parijata Vol I (Sastri), `moon_paksha/jataka_parijata_vol1_sastri_djvu.txt`
- **JP 7.13** (verbatim OCR): "If at a birth, a planet be in its depression and if the lord of the sign occupied by the planet or the lord of its exaltation sign be in a Kendra position in respect to the Moon's place or the Lagna, the person born will be a king and a just ruler." This **confirms R1/R2**.
- **JP 7.14**: "If the lord of the Navamsa occupied by a depressed planet … be in a Kendra or Trikona position and if the Janmalagna be a moveable sign or if the lord of the Janmalagna … be in a Navamsa owned by a moveable sign …". Added as option `include_jp_7_14`.
- **JP 7.156** Parijata: "the lord of the 2nd Rasi thus ascertained or the lord of the Navamsa occupied by the lord of the secondly found Rasi". The navamsa branch therefore belongs to **D2's** navamsa, not D1's.
  - New default: `navamsa_of="D2"`.
  - The old reading of "tad-amsha-natha" is kept as `navamsa_of="D1"`.
  - Verdict: **Unconfirmed / alternate reading** (revised per red-team C_v2 C2-1). Sastri's English supports the D2 navamsa lord, which is now the default. The old D1 reading is an alternate parse of "tad-" (e-text l.1956 "tadaMshanAdhaH") and is grammatically possible, so it is kept as `navamsa_of="D1"`. It is not wrong.
- **JP 7.162** Hariharabrahma: "benefic planets in the 2nd, 12th and 8th … from lord of the 2nd; … Jupiter, the Moon and Mercury in the 4th, 9th and 8th … from lord of the 7th; … the Sun, Venus and Mars occupy the 4th, 10th and 11th from the lord of the Lagna".
  - Added `school="jataka_parijata"` to `_check_hari_trimurti`, `_check_hara` and `_check_brahma_trimurti`.
  - The BPHS 36.35-36 benefic version stays the default.
  - Old code issue: `_check_hara` used houses 4/8/9 and a fixed benefic list. It now uses `_is_benefic`. Code verdict: Correct vs BPHS.

### Argala family (C22): Rangacharya, *Lessons* 3–4 / Argala Application 1 (modern, non-Arsha) on JUS 1.1
- Aspecting-planet order: `_argala_ap_order`, orders 1–6.
- Formation: `_argala_formed`, with three categories:
  - Primary 2/4/11 vs 12/10/3 by count. Option `strict_vacant`.
  - Third: more than 2 malefics in the 3rd.
  - Trikona: benefic or exalted malefic in the 5th/9th, with the other trine vacant.
  - Nodes are excluded.
- Options: `reverse_even` ("also" is the default, or "only"/"never"), `rahu_spoils`, `min_order`.
- Subhargala: JUS 1.3.23 names it. Legacy behaviour is `school="legacy_lagna"`.
- Poornargala (movable, 3 primaries), Tripadargala (fixed, ≥2), Ardhargala (dual, ≥1), Padargala (trikona argala; legacy `school="legacy_ak"`).
  - Source: Rangacharya Lesson 4 only.
  - Searched the whole library (all 60 dirs, `.txt` and `.itx`): **no Arsha verse** names them. Verdict: **unconfirmed**. The old code is not called "wrong" because no primary verse contradicts it.

### Jaimini (C23)
- `_check_jaimini_rajayoga` gains `vargas` (BPHS 39.25: decanate/navamsa) and `same_planet` (Raman §140 says it is ambiguous). `_vsign` computes D9 and D3.
- AK-PK: `school="bphs_39_6"` implements the Maha Raja yoga (BPHS 39.6-7).
- Karaka relation guard: an unknown karaka now returns False.
- Hari/Hara specific: guarded against missing planets (they used to default to longitude 0). Verdict: unconfirmed.

### C24
`_check_sthira_rashi_raja` and `_check_agni_marutha` treated longitude 0.0 as missing. Both now use `is None`.

### Final sweep of the remaining library texts
Shakra, Vishwa, Kala, Narayana, Subhapada, Karmadhipati (as named), Manipravala, Prasiddhi, Rajabhanga, Agni-marutha, Ardha/Tri/Poorna/Padargala: I regex-searched **every** `.txt`/`.itx` in `yoga_sources/` (60 dirs, including Chamatkara Chintamani, Bhavartha Ratnakara, Jataka Desha Marga, the Nadis, Yavana and Vriddha Yavana, Prasna Marga, Tajika).
- "Manipravala" hit only BPHS dasa-phala "muktAmaNipravAlAni" (pearls and coral). It is not a yoga.
- "Prasiddhi" hit only PD 7.1 "…bhUpatiH syAt prasiddhiH" (famous king, a general raja yoga). It is not a named yoga.
- "Karmadhipati" hit only Garga Hora 54 (Dharma-Karmadhipathi).
- Conclusion: **no primary source** for these items. Code verdict: **unconfirmed** for each; their trees are pinned by tests.

### Status: all 43 items have decision trees and branch tests
- Tests are in `audit_C/tests/`: `test_raja_batch_c.py`, `_branches.py`, `_pass4.py`, `_pass5.py`. **79 passed.**
- Patches C01–C24, plus `C00_ALL_combined.patch` (the cumulative staged diff in `/workspace/audit_C/repo`). Nothing was committed and `/tmp/amain` is untouched.
- Still open:
  - The JUS Abhyankar PDF has no text layer.
  - The Raman #63 Siva scan is missing.
  - The Saravali OCR is garbled.
  - Chandra Kala Nadi 5377-79 (amsha-count Harihara) is not coded; it needs a vimshopaka/varga-count engine.

## Pass 6 (23 Oct 2026, IST): q20 verification, q17, q19 (C25, C26)

**JP 7.13, checked against the e-text** `jataka_parijata/SANSKRITDOCS_jAtakapArijAtaH.itx`:
- **VQ** l.1577-1578 (verse number **23** in the e-text = Sastri 7.13): "nIcha~Ngato janmani yo grahaH syAttadrAshinAtho.api taduchchanAthaH | sa chandralagnAdyadi kendravartI rAjA bhaveddharmikachakravartI || 23||". The wording matches PD 7.26 almost word for word. It confirms R1: either lord ("api"), in a kendra from the Moon or Lagna.
- **VQ** l.1579-1580 (e-text verse **24** = Sastri 7.14): "nIchasthitagrahanavAMshapatau trikoNe kendre.athavA charagR^ihe yadi janmalagne | tadbhAvape charagR^ihAMshasamanvite vA …". This confirms the `include_jp_7_14` option.
- The numbering is off by 10 between the e-text and Sastri.
- Parijata (e-text l.1956, v.156): "…sthAneshvaro vA.api tadaMshanAdhaH". "tad" is still ambiguous, so the `navamsa_of` option stays.

**Neechabhanga (C25)**:
- New per-planet rule ids come from `_neechabhanga_rules`.
- `_check_neechabhanga(mode=...)`:
  - `"formation"` (the default) returns a bool, because each verse ends "rAjA/chakravartI bhavet".
  - `"cancellation"` returns `{planet: [rule ids]}`.
- `pd727_reference` is labelled Interp. and cites PD e-text l.709-710:
  - `"lagna"` (default): both lords in a kendra from Lagna.
  - `"lagna_or_moon"`.
  - `"mutual"`: Sastri's English. The Sanskrit has no parasparam or anyonyam.
- `include_pd_7_30` (e-text l.717-718, "dvAv eka eva vA"): both lords, or even one, in a kendra, measured from the `pd727_reference` point.
- Existing options are kept: PD 7.28 aspect, exalted-here, self-in-kendra, JP 7.14.
- `_is_neecha_bhanga(ctx, p)` reads its options from `ctx["neechabhanga_opts"]`.
- `_is_debilitated(ctx, p)` treats a cancelled planet as not debilitated only if `ctx["neechabhanga_lifts_debility"]` is True. That defaults to off, since no verse was found for it (Interp.). It is used in:
  - Gaja Kesari (Moon and Jupiter)
  - `_is_weak`
  - Srikantha
  - Virinchi
  - Saraswati (Nadi)
  - the Jupiter gate of the Rahu-6/Jupiter-kendra yoga

**q17 enemy sign (C25)**:
- `_enemy_sign(ctx, p)` judges from the occupant's viewpoint.
- `ctx["friendship_basis"]` is `"compound"` by default (BPHS 3.57-58), with `"natural"` as the option.
- Own, exaltation and moolatrikona signs are never enemy signs. Nodes never count.
- Fixed a dead gate in Srikantha and Virinchi: they compared against "Enemy Sign", which `get_planet_dignity` never returns. They now use `_enemy_sign`.
- Saraswati (Nadi) used the host-centric dignity; it now uses `_enemy_sign` too.
- ~~Gaja Kesari `bphs_36_3_gates=False`~~ **Withdrawn in pass 7.** Batch A owns Gaja Kesari, with the BPHS 36.3 gates ON. See below.

**q19 (C26, `astrology/horoscope/aspects.py`)**:
- `NODE_GRAHA_DRISHTI="none"` by default. `get_graha_drishti_houses`, `get_aspects_to_planet` and `get_aspects_to_house` take `node_mode` ∈ {none, 7_only, 5_7_9, jyotistattva_full}.
- `ketu_aspects` / `KETU_FOLLOWS_RAHU`.
- Rashi drishti is unchanged and still includes the nodes.

**Tests**: `test_raja_batch_c_pass6.py` (14). Batch C: 93 passed. Repo suite: 187 passed, 1 skipped, 1 failed. The failure is `test_panchang_module_sync`, which needs `/workspace/audit_C/panchang-core/.../today.json`; that file doesn't exist. It is an environment problem, not caused by these changes.


## Pass 7: red-team C_v2 conditions

1. **Argala family: NON-ARSHA default.** The code docstrings, the section comment `_ARGALA_SOURCE` and this report now label the Rangacharya (modern) rules for Subhargala, Poornargala, Tripadargala, Ardhargala and Padargala as the non-Arsha default. They are a reading, not a correction (C2-8).
   - The old behaviour is available as `school="legacy"`. For Subhargala this is an alias of `legacy_lagna`; for Padargala, of `legacy_ak`.
   - Poornargala, Tripadargala and Ardhargala had lost their pre-audit rule. It is restored as `school="legacy"` (`_legacy_argala_from_sign_class`). That rule is any planet in a movable, fixed or dual sign with planets in all of 2/4/11 from it (movable and fixed) or any of them (dual).
   - Its citation is "pre-audit engine rule at b797f46, unsourced". Neither school has an Arsha verse.
2. **JP 7.156:** `navamsa_of="D1"` is relabelled "alternate parse of tad-", not wrong. This is in both the code comment and the Pass 4–5 verdict above (C2-1).
3. **Gaja Kesari: single implementation.** Batch C's `_check_gaja_kesari` is reverted to byte-identical b797f46 code, so it has no batch C flag and no lift. Batch A's implementation, with the BPHS 36.3 "nIchAstArigR^ihair hIne" gates ON by default, is the only one when it is merged.
   - The lift option (`neechabhanga_lifts_debility`) still applies through `_is_debilitated` to the other yogas that use it.
4. **C2-7, BPHS 34.11 "ekabhe.anyataraH sthitaH":** this relation was **missing**. Only exchange, conjunction and mutual aspect were coded. It is now added to `_check_kendra_kona_rajayoga` and `_check_dharma_karmadhipati` as `one_sided_occupation=True`, the default because it is text-confirmed. `False` gives the pre-C27 behaviour.
   - This widens the default results.
5. **C2-2, JP 7.156 "svatuNgago":** whether own sign counts is **OPEN** (owner decision, same as A-2). `allow_own_sign=False` is unchanged.
6. **C2-9 and C-7 (Siva #63):** these remain **unconfirmed**. They are pinned by tests and are not changed.
