# Batch B audit: Nabhasa yogas (Ashraya, Dala, Akriti, Sankhya) + Subha + Shoola (Arishta)

Code audited: `/tmp/amain/astrology/yogas/engine.py` at `b797f46` (not modified).
Fix: `audit_B/patches/batch_B_nabhasa_subha.patch` (diff against the same commit).
Tests: `audit_B/tests/test_nabhasa_batch_b.py`, which uses constructed Aries-Lagna charts. Against the original code, 19 of 20 tests fail. With the patch applied, all 20 pass.

## Sources (all opened during this audit)
- **BPHS ch. 35, Sanskrit (TransLiteral edition):** https://www.transliteral.org/pages/z110720154656/view
  - Verse-by-verse text at vedicpupil.in (ch. 35).
  - Santhanam's English is at jyotishvidya.com/ch35.htm.
- **BPHS 36.1 (Subha/Asubha):** vedicpupil.in ch. 36 and astrojyoti.com bphspage4-4.
- **Brihat Jataka ch. 12:**
  - Sanskrit at vedicpupil.in.
  - Vijnanananda's translation and table at vedicreader.com/b/brihajjatakam_vijnanananda/13.
  - Chestofbooks translation (with Garga and Badarayana notes): chestofbooks.com, Chapter XII.
- **Not verified this session:** Saravali ch. 21, Phaladeepika ch. 6, Jataka Parijata, Hora Sara, Raman's *Three Hundred Important Combinations*, Brihat Saunaka Hora, and JHora's behaviour. I quote none of them. Where I mention them, they are marked UNVERIFIED.

## Key verses
| Ref | Text (Sanskrit, as published) | Rule |
|---|---|---|
| BPHS 35.7 | सर्वैश्चरे स्थितै रज्जुः स्थिरस्थैर्मुसलः … नलाख्यो द्विस्वभावस्थैः | All 7 in movable / fixed / dual signs |
| BPHS 35.8 | केन्द्रत्रयगतैः सौम्यैः पापैर्वा … मालाभुजंगाख्यौ | Benefics (or malefics) in three Kendras give Mala (or Sarpa) |
| BJ 12.2 (notes) | Garga: three Kendras; Badarayana: no planet of the other kind in any Kendra | Dala exclusivity |
| BPHS 35.9 | आसन्नकेन्द्रद्वयगैः सर्वैर्… गदा; शकटं लग्नजायास्थैः; खाम्बुगैर्विहगः | Gada: two adjacent Kendras. Sakata: 1 and 7. Vihaga: 10 and 4 |
| BPHS 35.10 | स्रृङ्गाटकं लग्नात्मजतपःस्थितैः; अन्यस्थानात् त्रिकोणस्थैः … हल | Sringataka: 1/5/9. Hala: the other trine sets |
| BPHS 35.11 | लग्नजायास्थितैः सौम्यैः पापाख्यैः खाऽम्बुसंस्थितैः … वज्र; विपरीत … यव | Vajra: benefics in 1/7, malefics in 10/4. Yava: the reverse |
| BPHS 35.12 | सर्वकेन्द्रगतैः सर्वैर्मिश्रैः कमल; केन्द्रादन्यत्रगैः सर्वैः … वापी | Kamala: all planets, mixed, in all Kendras. Vapi: all outside Kendras. Santhanam and BJ 12.5 (Vijnanananda): all four Panapharas or all four Apoklimas |
| BPHS 35.13 | यूपो लग्नाच्चतुर्भस्थैः शरस्तुर्यात् … शक्तिर्मदात् … दण्डो मध्यात् | Four signs from the 1st/4th/7th/10th: Yupa / Shara / Shakti / Danda |
| BPHS 35.14 | लग्नात् सप्तमगैर्नौका कूटस्तुर्यात् … छत्र … चाप | Seven signs from the 1st/4th/7th/10th. Santhanam: "the planets should occupy seven continuous houses" |
| BJ 12.8 | अर्धचन्द्रस्तु नावाद्यैः प्रोक्तस्त्वन्यऋक्षसंस्थितैः | Ardhachandra: seven signs starting from any non-Kendra house (eight variants, per Vijnanananda). BPHS ch. 35 names it (35.5) and gives its effects (35.40), but I found no defining verse in the edition I checked |
| BPHS 35.15 / BJ 12.9 | लग्नादेकान्तरस्थैः षड्भगैश्चक्रम्; धनादेकान्तरस्थैः समुद्रः | Chakra: six alternate signs from Lagna. Samudra: six alternate signs from the 2nd |
| BPHS 35.16-17 / BJ 12.10 | … वीणा सप्तभगैः सर्वैर्विहायान्यानुदीरितान् | Number of signs occupied 1–7: Gola, Yuga, Shula, Kedara, Pasha, Dama(ni), Veena/Vallaki. These apply **only if no earlier Nabhasa yoga forms** |
| BPHS 35.50 | — | Nabhasa results operate throughout all dashas. There is no classical cancellation clause |
| BPHS 36.1 | लग्ने शुभयुते योगः शुभः … व्ययस्वगैः शुभैः | Subha: a benefic in Lagna, **or** benefics in both the 12th and 2nd |

## Interpretation decisions (default, with alternates noted)
1. **Planets:** the seven grahas only. Rahu and Ketu are excluded from every Nabhasa yoga, per Raman 1947 ("the seven planets", nos. 71–106) and BJ 12. Correction (red-team B-5): the "सप्त" in BPHS 35.6 counts the seven Sankhya yogas, not planets, so it is not evidence for excluding the nodes.
2. **Every house in the pattern must be occupied.** For example, Gada needs both Kendras and Nauka needs all seven houses.
   - Santhanam says this explicitly for 35.14.
   - Vijnanananda's table reads "all planets promiscuously in" the listed houses.
   - The structural reason: under the subset reading, all 7 planets in Lagna would fire Sakata, Gada, Yupa, Nauka, Chatra, Danda and Kamala together, and Gola could never form.
   - Alternate (subset) reading: available as an option if the owner wants it.
3. **Benefics/malefics for Mala, Sarpa, Vajra and Yava:** benefics are Jupiter, Venus, Mercury and Moon; malefics are Sun, Mars and Saturn.
   - Alternate (Garga, BJ 12.2 note): benefics are Mercury, Jupiter and Venus only. Not applied.
   - Moon's phase and Mercury's association are not considered (BPHS 3 classification). Option only.
4. **Mala/Sarpa:** at least 3 *distinct* Kendras hold benefics (or malefics), and no planet of the other group is in any Kendra (Badarayana).
5. **Vapi:** default is all four Panapharas, or all four Apoklimas, occupied (Santhanam, Vijnanananda).
   - The literal Sanskrit reading "all outside Kendras" is a recorded alternate. It would swallow every non-Kendra Gola and Yuga.
6. **Sankhya precedence:** a Sankhya yoga is suppressed when any Dala or Akriti yoga forms.
   - Ashraya yogas are left out of the check by default (`include_ashraya=False`). Every single-sign chart is also Rajju, Musala or Nala, so counting them would make Gola impossible.
   - **Owner decision needed** if the literal reading is wanted.
7. **Vajra and Yava** are astronomically impossible under the "all planets" reading. Mercury and Venus can never be 90° from the Sun, and Vajra puts the Sun in a Kendra square to them. They are implemented faithfully and will never fire. Recorded as a note, not a bug.
8. **DB cancellation and strength text:** the "Results are reduced if weak/afflicted…" text is generic boilerplate with no classical source. Nabhasa yogas carry no cancellation in BPHS 35 (see 35.50). Recommend tagging it as non-classical.

## Per-yoga results
| Yoga | Classical rule (house from Lagna) | Code before | Class | Fix |
|---|---|---|---|---|
| rajju | All 7 in movable signs (BPHS 35.7) | `_check_rajju` all-in-movable | Correct | — |
| musala | All 7 in fixed signs | correct | Correct | — |
| nala | All 7 in dual signs | correct | Correct | — |
| maala | Benefics in ≥3 distinct Kendras, no malefic in a Kendra (35.8; BJ 12.2) | counted benefic *planets* (3 in one Kendra passed) | Discrepancy | `_check_dala` counts distinct Kendras |
| sarpa | Mirror of Maala, Sun/Mars/Saturn only | `_check_nabhasa_dala`: one malefic was enough, and Rahu/Ketu were counted | Discrepancy | `_check_sarpa` |
| gada | All in two adjacent Kendras, both occupied (35.9) | subset (one house passed) | Discrepancy | equality |
| sakata | All in 1 and 7, both occupied (35.9) | generic akriti subset | Discrepancy | new `_check_sakata` |
| vihaga | All in 4 and 10, both occupied | subset | Discrepancy | equality |
| sringataka | All in 1/5/9, all occupied (35.10) | subset | Discrepancy | equality |
| hala | All in {2,6,10}, {3,7,11} or {4,8,12}, all occupied | subset | Discrepancy | equality |
| vajra | Benefics exactly fill 1 and 7; malefics exactly fill 4 and 10 (35.11) | "some benefic in 1 and in 7", others ignored | Discrepancy | `_check_vajra_yava` |
| vajra yoga (parashara) | same as Vajra | sent to `_check_nabhasa_akriti`, which has no vajra branch, so always False | Wrong-dispatch | route to `_check_vajra` |
| vajra yoga (saunaka) | DB: same rule; source UNVERIFIED | always False | Wrong-dispatch | route to `_check_vajra`; source unverified |
| yava | Reverse of Vajra (35.11) | Moon left out (could be anywhere) | Discrepancy | shared helper, Moon counted as benefic |
| kamala | All 7 in Kendras, all four occupied (35.12 सर्वकेन्द्र … मिश्रैः) | all-in-Kendras only (all in 1 and 4 passed) | Discrepancy | all four required |
| kamala yoga (saunaka) | DB: mixed benefics/malefics in all four Kendras; source UNVERIFIED | akriti "kamala" branch (four Kendras occupied, but planets outside Kendras allowed) | Discrepancy | route to `_check_kamala` |
| vapi | All four Panapharas or all four Apoklimas (Santhanam 35.12; BJ) | any non-Kendra mixture | Discrepancy (by default reading) | equality to one group |
| yupa / sara / shakti / danda | Four signs from 1/4/7/10, all occupied (35.13) | subset | Discrepancy | equality in `_check_4_continuous_houses` |
| nauka / koota / chatra / chapa | Seven signs from 1/4/7/10, all occupied (35.14) | subset | Discrepancy | equality in `_check_7_consecutive_houses` |
| kuta yoga | alias of Koota | akriti looks for "koota" but the name is "kuta", so always False | Wrong-dispatch | route to `_check_koota` |
| ardhachandra | Seven consecutive signs starting from 2, 3, 5, 6, 8, 9, 11 or 12 (BJ 12.8; no defining verse found in BPHS) | only start 2, subset | Discrepancy | all 8 starts, equality |
| chakra | Six alternate from Lagna, all six occupied (35.15) | also accepted the Samudra set; subset | Discrepancy | equality to {1,3,5,7,9,11} |
| samudra | Six alternate from the 2nd, all six occupied | subset | Discrepancy | equality |
| gola / yuga / kedara / pasha | n signs, and no Dala or Akriti yoga (35.16-17; BJ 12.10) | count only | Discrepancy | precedence added |
| shoola yoga (nabhasa) | 3 signs + precedence | akriti has no branch, so always False | Wrong-dispatch | route to `_check_soola` |
| veena yoga | 7 signs + precedence | akriti has no branch, so always False | Wrong-dispatch | route to `_check_vallaki` |
| (dama/damini) | 6 signs + precedence (35.16) | not in DB or dispatch | Missing | `_check_damini` added; needs a DB entry (owner) |
| subha yoga | Benefic in Lagna **or** benefics in both 2nd and 12th (BPHS 36.1) | required all three houses | Discrepancy | `has_1 or (has_2 and has_12)` |
| shoola yoga (arishta) | DB: malefics in 6, 8 and 12. **No classical source found; UNVERIFIABLE** | malefics incl. nodes in each of 6/8/12 | Unverified | none; owner to supply a source or drop it |

## Unused methods assigned to batch B
- `_check_nabhasa_sankhya`: unused duplicate of the Sankhya counts.
  - It has no precedence check.
  - Its `"sula"/"shoola"` and `"vallaki"/"veena"` branches would have been right if dispatched there.
  - Recommend deleting it.
- `_check_nabhasa_ashraya`: unused duplicate of Rajju/Musala/Nala. Correct logic. Recommend deleting it.
- `_check_vallaki`: now used for "veena yoga", with precedence added.
- `_check_soola`: now used for "shoola yoga (nabhasa)". Precedence comes from the patched helper.
- Two more methods are no longer dispatched after the patch: `_check_nabhasa_akriti` and `_check_nabhasa_dala`. Recommend deleting both. They are left in place in the patch to keep the diff small.

## Open items for the owner
1. Sankhya precedence with Ashraya (decision 6).
2. Vapi: Santhanam/BJ reading (the default) or the literal BPHS reading.
3. Garga's benefic set (no Moon) for the Dala yogas.
4. A source for Shoola (Arishta), and Brihat Saunaka Hora for the two Saunaka entries.
5. A Damini entry in the yoga DB.
6. Saravali 21, Phaladeepika 6, Jataka Parijata, Hora Sara, Raman and JHora were not cross-checked this session.

## Addendum: full source coverage (Task 2)

Citation fix: the Vapi text is BJ **12.5** ("वापि तद्यदि केन्द्रबाह्यतः"). BJ **12.6** is Varahamihira's doubt that Vajra and Yava can occur (Mercury and Venus can never be 4th from the Sun).

Source files: `audit_B/src/` holds `saravali_chapter-21.txt`, `brihat-jataka_chapter-12.txt`, `jataka-parijata_chapter-7_page_3.txt`, `phaladipika_chapter-6.txt`, `hs.txt` (Hora Sara, Santhanam translation, ch. 19, archive.org), `raman_nabhasa.txt` (B.V. Raman, *300 Important Combinations*, 1947 ed., nos. 71–106, archive.org) and `pyjhora_yoga.py` (PyJHora `yoga.py`, GitHub naturalstupid/PyJHora).

### How each text compares with the BPHS default

| Topic | Saravali 21 | BJ 12 / JP 7 | Phaladeepika 6 | Hora Sara 19 | Raman 300 | PyJHora (software, not a text) | Effect on the patch |
|---|---|---|---|---|---|---|---|
| Rajju, Musala, Nala | Sign groups | Same (BJ 12.2) | not checked beyond 6.39–41 | 7 planets in movable, fixed or dual signs. The note says it may also be judged from the Moon | Same. Cites Garga: the other two groups must be empty, and not all 4 signs of the group need to be occupied | Includes Rahu and Ketu (SUN_TO_KETU) | None. Option to note: Hora Sara allows counting from the Moon |
| Ashraya mixed with other yogas | 21.7: gives no result | BJ 12.12: fruitless, and the other yoga gives the result. BJ 12.3 / JP 7.167: coincides with Yava, Abja, Vajra, Andaja, Gola | – | – | – | – | **Not implemented. Owner decision needed (OPEN-B1)** |
| Mala/Sarpa | Benefics or malefics in kendras, no "three" | Same. Commentary: Garga requires 3 kendras, Badarayana requires none of the other group in kendras | – | "all benefics in kendras" (natural benefics) | "all benefics occupy kendras … exclusively"; **the Moon is left out** (3 benefics, 3 malefics) | Exactly 3 kendras hold a benefic (`== 3`) | Default (BPHS: 3 kendras) kept. Raman's "Moon excluded, kendras exclusive" becomes an alternate option |
| Gada, Sakata, Vihaga | Gada: 2 adjacent kendras | Same | – | Sakata 1/7, Vihaga 4/10 | Same. The Yavanas split Gada into 4 named yogas (Gada, Sanaha, Vibhuka, Dhuriya) | Exact set match (equality reading) | None. Supports the equality reading |
| Sringataka | 1/5/9 | Same | – | 1/5/9 | 1/5/9 | Equality | None |
| Hala | Other trines | Same | – | **"Lagna and 12th hold all the planets"** (Santhanam's translation; the Sanskrit is unclear in OCR) | Other trines | Other trines (2/6/10, 3/7/11, 4/8/12) | None. Hora Sara variant recorded, not adopted (it conflicts with every other text) |
| Vajra, Yava | As BPHS | BJ 12.6 doubts they can occur | – | – | As BPHS. Notes that Varahamihira is sceptical | **Presence-based**: at least one benefic in 1 and in 7, at least one malefic in 4 and in 10 | None (still impossible under the exclusive reading) |
| Kamala, Vapi | Kamala: mixed in kendras. Vapi: outside kendras | BJ 12.5 / JP 7.169: Vapi is the same arrangement outside kendras | – | – | **Vapi: four panaparas or four apoklimas** | Kamala: subset of kendras. Vapi: subset of panaparas or apoklimas (no occupancy requirement) | None. Raman confirms the patch's Vapi default |
| Yupa, Ishu, Shakti, Danda | 4 houses from kendras | BJ 12.7 | – | not covered | 4 contiguous houses from each kendra | Subset (not all houses must be occupied) | None. PyJHora differs from the equality reading |
| Nau, Kuta, Chhatra, Chapa | 7 signs from kendras | Same | – | – | "without a break" | Requires every house occupied | None. Supports equality |
| Ardhachandra | 7 signs starting from a non-kendra | BJ 12.8 | – | – | 8 variants listed explicitly | 8 offsets, all houses occupied | None. Matches the patch |
| Chakra | in 21.16 | Same | – | **"six odd rasis (Aries, Gemini, Leo…)"**: sign-based, not counted from the lagna. Also adds Shankha (9/11/1/4), Indra and others not in BPHS | 1/3/5/7/9/11 from lagna | Same as Raman, with occupancy | None. Hora Sara sign-based variant recorded |
| Samudra | 21.16 (Jaladhi) | Same | – | 2/4/6/8/10/12, "other houses having no planets" | Even houses | Equality | None |
| Sankhya precedence | 21.19: no clause | BJ 12.10, JP 7.173: only after excluding the earlier yogas | 6.39–41: same as BJ | – | "provided no other Nabhasa yoga is present" | **No precedence**: pure counts | None. Raman supports the patch. PyJHora would flag Sankhya alongside Akriti |
| Shoola (arishta: malefics in 6/8/12) | – | – | – | – | – | – | **Still unverified.** Every text found treats Shoola/Sula only as the 3-sign Sankhya yoga. Manasagari ch. 4 (arishta chapter, vedicpupil) has no Shoola. Keep it flagged as having no classical source |
| Brihat Saunaka Hora | – | – | – | – | – | – | **Still unverified.** No online text found (searched archive.org and the web). The `saunaka` variants remain uncited |
| JHora documentation | – | – | – | – | – | – | **No official JHora help or PVR text covers Nabhasa** (PVR's *Vedic Astrology: An Integrated Approach* PDF has no "Nabhasa" in its text). PyJHora is shown only as a software reference |

### OPEN-B1 (owner decision)
BJ 12.12 and Saravali 21.7 say that when Ashraya mixes with Dala or Akriti, Ashraya gives no result. The proposed flag `ashraya_suppressed_by_dala_akriti` would default to False to preserve current behaviour. It is not added to the patch: under BPHS, the default text, the rule is absent, and BJ 12.3 makes Ashraya coincide with Gola, which leaves the Ashraya–Sankhya ordering unresolved.

### Phaladeepika ch. 6
A grep of the vedicpupil ch. 6 text finds no Ashraya, Dala or Akriti definitions. Its only शकट is the Moon-based Sakata (6/8/12 from Jupiter), which is a different yoga. Only the Sankhya precedence in 6.39–41 was confirmed. PD therefore gives **no evidence on the other batch B Nabhasa rules**.

## Task 3: full rule trees (owner directive "a placement alone is not a yoga")

### Qualifier sweep: what the texts actually say
Every Nabhasa and Subha verse in BPHS 35/36, BJ 12, Saravali 21, JP 7 (7.125–126, 7.164–173), Phaladeepika 6 (6.39–41), Hora Sara 19 and Raman 300 (nos. 71–107) was searched for retrograde, combust, debilitated, strength, degree, orb, aspect, navamsha, nakshatra or pada, cancellation and dasha conditions. Search terms covered both the English translations and the Sanskrit (vakra, asta, nicha, bala, drishti).

- **No text in this set attaches any of those qualifiers to any Nabhasa yoga or to Subha.** None was invented. The engine therefore deliberately ignores `planetary_states` for these yogas, and a test pins this.
- The texts do state such qualifiers when they intend them. BPHS 36.3 (Gajakesari) explicitly excludes a debilitated, combust or enemy-sign Jupiter. Their absence from 35/36.1 is therefore read as "not required" (Arsha default). This is an inference, labelled as such.
- **The only qualifier with a classical source is the benefic/malefic definition itself.** BPHS 3.11 (vedicpupil numbering): Sun, Saturn, Mars, the **waning Moon**, Rahu and Ketu are krura, and **Mercury is krura when joined with a krura planet**. This is now implemented (`BENEFIC_CLASSIFICATION="bphs_3_11"`, the default) for Subha, Mala/Srik, Sarpa, Vajra and Yava.
  - The verse gives no degree threshold for "waning". The code reads it as Moon−Sun elongation > 180° (Krishna paksha), which is an interpretation and is marked OPEN-B2. Alternates: kshina only near Amavasya, or the elongation limits from other texts. None is cited here yet.
  - "Joined" is read as same sign.
  - `"static"` keeps the old fixed lists. Raman's "Moon left out" is recorded but not coded.
- **Results timing:** results are active in all dashas (BPHS 35 end, Saravali 21.20, BJ 12, final verse (verse number not checked)). No dasha gate.
- **Texts named by the owner but not obtained online:** Garga (known only as quoted in BJ commentary and Raman), Yavana Jataka, Sarvartha Chintamani, Manasagari Nabhasa section (only ch. 4 arishta checked: nothing), Nadi texts, Samhitas (Brihat Samhita has no Nabhasa chapter to my knowledge, not verified), and Brihat Saunaka. **UNVERIFIED.** No branches were taken from them.

### Decision trees (default branch is Arsha; [alt] means an option that is recorded, not the default)

**Common gate N0 (all Nabhasa):** use only the 7 grahas, with all 7 positions known (BPHS 35, BJ 12.1). Houses are whole-sign from the Lagna; [alt] Hora Sara 19 note: Ashraya may also be counted from the Moon. Retrograde, combust, debilitated, strength, degree, aspect and nakshatra are **not tested** (no text). Results are active in all dashas.

1. **Ashraya: Rajju / Musala / Nala**
   - Are all 7 planets in movable / fixed / dual signs? If yes, the yoga forms. There is no occupancy requirement on the 4 signs ([alt] some commentators require all 4 signs; Garga, per Raman, rejects this).
   - [alt, OPEN-B1] If a Dala or Akriti yoga is also present, the Ashraya gives no result (BJ 12.12, Saravali 21.7).
   - [alt] Count from the Moon (Hora Sara).
2. **Dala: Mala (Srik) / Sarpa**
   - Classify planets per BPHS 3.11. Are benefics (or malefics) in at least 3 distinct kendras, with none of the other group in a kendra? If yes, the yoga forms.
   - [alt] Any number of kendras (Saravali, BJ: no "three"). [alt] Exactly 3 (PyJHora). [alt] Moon excluded (Raman).
3. **Akriti, equality reading** (every listed house occupied, and no planet elsewhere): Gada (2 adjacent kendras), Sakata (1/7), Vihaga (4/10), Sringataka (1/5/9), Hala (2/6/10, 3/7/11, 4/8/12; [alt] Lagna and 12th, Hora Sara), Kamala (4 kendras), Vapi (4 panapharas or 4 apoklimas; [alt] literally "outside kendras"), Yupa/Ishu/Shakti/Danda (4 consecutive houses from a kendra), Nau/Kuta/Chhatra/Chapa (7 houses from a kendra), Ardhachandra (7 houses from a non-kendra, 8 variants), Chakra (1,3,5,7,9,11; [alt] odd signs, Hora Sara), Samudra (even houses).
   - [alt] Subset reading (PyJHora for Kamala, Vapi and Yupa) is not the default.
4. **Vajra / Yava:** benefics (per 3.11) exactly in {1,7} and malefics exactly in {4,10}, or the reverse.
   - Astronomically impossible (BJ 12.6); the code is kept for completeness. [alt] Presence-based (PyJHora).
5. **Sankhya:** Vallaki 7 signs, Damini 6, Pasha 5, Kedara 4, Shoola 3, Yuga 2, Gola 1.
   - These count only if no Dala or Akriti yoga is present (BJ 12.10, JP 7.173, PD 6.39–41, Raman). Ashraya is excluded from this check by default (`include_ashraya=False`, OPEN-B1).
   - [alt] No precedence (Saravali 21.19 silent; PyJHora).
6. **Subha (BPHS 36.1, JP 7.125):** classify per 3.11.
   - The yoga forms if a benefic is in the Lagna, or benefics are in both the 2nd and 12th.
   - The text does not say whether a malefic also in the Lagna cancels it. **OPEN-B3**: currently not cancelled. JP's "शुभाशुभाढ्ये" leaves the mixed case undefined. PyJHora requires the Lagna to be unafflicted (software only).
7. **Shoola (arishta, malefics in 6/8/12):** no classical source found. It stays flagged; nothing was implemented.

### Code and test deltas
- `engine.py`: new `BENEFIC_CLASSIFICATION` and `_natures(ctx)` (BPHS 3.11). Used by `_check_dala` (Mala, Sarpa), `_check_vajra_yava` and `_check_subha`.
- Tests: now 26 (6 new: waning Moon, Mercury with malefic, Mercury with Rahu, static mode, Mala with waning Moon, states ignored). Fixtures were changed in 3 existing tests so the Moon is waxing where a benefic Moon was intended.
- Patched repo: 213 passed, 1 skipped, 1 deselected (the existing PHP-output failure). The patch has been regenerated.


## Task 4: red-team verdicts and Moon nature (deltas)
- **Red-team B-1 to B-4: all confirmed; no code change.** B-1: BJ 12.2's "केन्द्रैः" (no count) is recorded as an alternate; in code this is the existing `Kendra count 1/≥3` option in the rules files.
- **B-5:** the node-exclusion citation was re-cited (see Decisions §1).
- **B-6:** the 180° threshold is now labelled operational (see below).
- **B-3:** a new option, `AKRITI_OCCUPANCY` = "exclusive" (default) | "subset". It goes through `_akriti_eq` in Kamala, Vapi, Hala, Chakra, Vihaga, Gada, Sakata, Sringataka, Samudra, the 4-house spans (Yupa…Danda) and the 7-house spans (Nau…Chapa, Ardhachandra).
- **Moon nature** (per `research/moon_paksha/report.md`):
  - `MOON_NATURE_RULE="paksha"` (default): benefic iff 0 ≤ e < 180, with e = (Moon − Sun) mod 360. The root texts say only "waning", so the edges are an interpretation (report Interp.). The Amavasya instant e = 0 counts as Shukla (benefic), and e = 180 counts as Krishna (malefic).
  - `"ashtami"`: Shukla 8 to Krishna 8 (Raman GBB; the Uttara Kalamrita gloss), with `MOON_ASHTAMI_EDGE` = "half_moon" (90 ≤ e < 270, default) or "tithi_start" (84 ≤ e < 264). No source settles the edge.
  - `MOON_BENEFIC_ASSOCIATION_OVERRIDE` (default False; JP 2.10 and Santhanam's note on BPHS 3.11): a waning Moon that is conjunct (same sign) with a benefic, or aspected by one, becomes benefic.
    - Aspect model used (Interp.): the 7th aspect for all benefics, plus Jupiter's 5th and 9th.
    - Benefics here are Jupiter, Venus, and Mercury when Mercury is itself benefic.
  - The 120/240° bands and Paksha Bala are **strength** rules, not nature rules, so they are not applied to nature.
- **Open questions:** `research/yogas/open_questions/` **does not exist**. The adopted defaults are those already written in `research/yogas/rules/*.md`, and they match the code:
  - Ashraya precedence (OPEN-B1): off; BJ 12.12 / Saravali 21.7 suppression stays an option. *Not yet coded as a flag.*
  - Vapi: four panapharas or four apoklimas; [alt] literally outside the kendras.
  - Subha with a malefic in the Lagna (OPEN-B3): not blocked; [alt] block it.
  - Moon in Mala/Sarpa: included under BPHS 3.11. `BENEFIC_CLASSIFICATION="raman_no_moon"` excludes it for Dala, Vajra and Yava only; Subha still uses the Moon.
- **Tests:** 41 (15 new: paksha edges ×4, ashtami ×8, association override, raman_no_moon, Akriti subset). The full patched suite gives 228 passed, 1 skipped, 1 deselected (pre-existing PHP-file failure). The patch is 539 lines.

## Task 5 deltas
- `ASHRAYA_SUPPRESSED_BY_DALA_AKRITI` (default False; BJ 12.12, Saravali 21.7). When it is True, Rajju, Musala and Nala return False if any Dala or Akriti yoga forms. The original checks are kept as `_check_rajju_raw`, `_check_musala_raw` and `_check_nala_raw`. Sankhya precedence still excludes Ashraya (`include_ashraya=False`), so the two rules cannot form a loop. OPEN-B1 is closed as a setting.
- Tests: 43 (+2). Full suite: 230 passed, 1 skipped, 1 deselected. Patch: 575 lines.
- `open_questions/` re-check (23 Oct 2026, 22:4x IST): it contains only q09–q13 (strength, Sarvartha Siddhi, Mangal dosha, Tajika orbs, Rashmi/Saraswati/etc.). **None of them covers Ashraya precedence, Vapi, Subha with a malefic, or the Moon in Mala/Sarpa**, so the four defaults are unchanged. Re-check when matching files appear.
