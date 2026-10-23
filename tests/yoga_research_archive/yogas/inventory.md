# Yoga inventory — astrology @ b797f46

Engine: `astrology/yogas/engine.py` (9056 lines). Dispatch: `verify_chart` → loops 236 DB entries in `tests/data/yogas_merged_comprehensive.json` → `check_library(name)` (lines 182-662).

## Global findings

- 236 DB yogas, 236 dispatcher branches, all matched (0 orphans either side).
- 69 `_check_*` methods are dead (never dispatched).
- 11 methods defined twice; Python keeps only the last: `_check_sunapha` [880, 2281], `_check_anapha` [893, 2288], `_check_durudhara` [896, 2302], `_check_srinatha` [1165, 3272], `_check_chamara` [1189, 3219], `_check_kendra_kona_rajayoga` [4026, 4749], `_check_sivaraja` [4182, 7386], `_check_brihat_dhana` [4854, 6018], `_check_garga_arishta_rahu_moon` [5194, 8514], `_check_parama_raja` [5971, 7409], `_check_mullu` [6933, 7104]
- Kurma yoga can never fire (see entry).
- Several names dispatch to unrelated methods (see 'name/method mismatch' flags), e.g. vibhuka pravrajya & bhu dhana → `_check_brihat_dhana`; kuhu → `_check_vipareeta_raja(4)`; dur & harsha both → `_check_vipareeta_raja(6)`; guru gangadhara → `_check_hara_specific`; harihara brahma → `_check_brahma_specific`.
- Natural benefics constant includes Moon unconditionally (no paksha bala) and Mercury unconditionally (no association rule): `constants.py:137-138`.

## Batch counts

| Batch | Family | Dispatched yogas | Dead methods | Extra-module fns |
|---|---|---|---|---|
| A | Pancha Mahapurusha + Chandra/Surya (lunar/solar) yogas | 29 | 4 | 0 |
| B | Nabhasa yogas (Ashraya/Dala/Akriti/Sankhya) | 37 | 4 | 0 |
| C | Raja yogas (Parashari, Viparita, Jaimini, Argala, Neechabhanga) | 37 | 6 | 0 |
| D | Dhana / named benefic / Bhava / Varga-Lomasa / Relationship yogas | 54 | 6 | 0 |
| E | Arishta / Daridra / Dosha / Ayur / Sanyasa yogas | 29 | 8 | 0 |
| F | Tajika (Varshaphala) yogas + non-engine yoga modules (tajika/yogas.py, jaimini yogada, doshas engine, panchanga special yogas) | 16 | 0 | 33 |
| G | Garga Hora, Nadi (Bhrigu/Kashyapa/Saptarishi/Suka), Jaimini misc | 34 | 41 | 0 |

---
# Batch A: Pancha Mahapurusha + Chandra/Surya (lunar/solar) yogas


## adhi yoga  
`_check_adhi_yoga(ctx)` — def line 1750–1777, dispatch line 186. DB category: Raja/Dhana; system: Parashara

**DB rule:** Benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and/or 8th houses from the Moon.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**Citations in code:** Adhi Yoga (Chandradhi) - BPHS Ch 37

**Strength calc present:** False; helpers: get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_adhi_yoga(self, ctx):
        """
        Adhi Yoga (Chandradhi) - BPHS Ch 37
        Formation: Benefic planets (Mercury, Jupiter, and/or Venus) occupy the 6th, 7th, and/or 8th houses from the Moon.
        Effects: Leadership and authority, prosperity and wealth, victory over enemies and health,
        longevity, emotional stability, harmonious relationships, fame and respect.
        """
        # Rule: Benefics in 6, 7, 8 from Moon.
        mon_lon = ctx["planets"].get("Moon")
        if not mon_lon:
            return False
        mon_sign = get_sign(mon_lon)

        houses_occupied = set()
        benefic_count = 0

        for b in ["Mercury", "Jupiter", "Venus"]:
            if b not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][b])
            h_from_moon = ((s - mon_sign) % 12) + 1
            if h_from_moon in [6, 7, 8]:
                houses_occupied.add(h_from_moon)
                benefic_count += 1

        # If only 1 benefic is there (like Jupiter), it is a weak Adhi.
        # Given user strictness, let's require at least 2 benefics or 2 houses.
        return benefic_count >= 1  # At least one benefic in 6, 7, or 8 from Moon
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [39, 41, 42, 47, 48, 49] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [66, 67, 69, 78, 81] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [17, 18, 19, 166] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [215, 288, 363] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [91, 93] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/project_reference.md` lines [502] (1 hits) — LOW-MEDIUM: project notes

## amala  
`_check_amala(ctx)` — def line 1957–1996, dispatch line 188. DB category: Named; system: Parashara

**DB rule:** Natural BENEFIC (Jupiter/Venus/Mercury/waxing Moon) ALONE in 10th house from Lagna OR Moon. Malefics or multiple planets in 10th negate the yoga. Grants lasting fame through ethical action.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': 'Effects of 10th House'}]

**Citations in code:** Amala Yoga - BPHS

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_amala(self, ctx):
        """
        Amala Yoga - BPHS
        Formation: Natural BENEFIC (Jupiter/Venus/Mercury/waxing Moon) ALONE in 10th house from Lagna OR Moon.
        Malefics or multiple planets in 10th negate the yoga. Grants lasting fame through ethical action.
        Effects: The native attains lasting fame that endures 'as long as the Moon and stars exist';
        honored by kings, rulers, and authority figures; enjoys abundant pleasures and comforts;
        charitable and generous nature; fond of and helpful to relatives; pious, religious, and virtuous in conduct;
        maintains spotless character and reputation.
        """
        # Check 10th house from Lagna
        planets_in_10th_from_lagna = []
        for p, lon in ctx["planets"].items():
            h_lagna = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])
            if h_lagna == 10:
                planets_in_10th_from_lagna.append(p)

        # If only one planet in 10th from Lagna and it's a benefic
        if len(planets_in_10th_from_lagna) == 1:
            single_planet = planets_in_10th_from_lagna[0]
            if single_planet in NATURAL_BENEFICS:
                return True

        # Check 10th house from Moon
        mon = ctx["planets"].get("Moon")
        if mon:
            moon_sign = get_sign(mon)
            planets_in_10th_from_moon = []
            for p, lon in ctx["planets"].items():
                h_moon = ((get_sign(lon) - moon_sign) % 12) + 1
                if h_moon == 10:
                    planets_in_10th_from_moon.append(p)

            # If only one planet in 10th from Moon and it's a benefic
            if len(planets_in_10th_from_moon) == 1:
                single_planet = planets_in_10th_from_moon[0]
                if single_planet in NATURAL_BENEFICS:
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [37, 129, 131, 132, 399] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/grok.md` lines [3, 13, 49, 150] (4 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/audits/audit-by-chatgpt .md` lines [273, 363, 381] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [24, 25] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part15.md` lines [80] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [2] (1 hits) — LOW-MEDIUM: project notes

## anapha yoga  
`_check_anapha(ctx)` — def line 2288–2300, dispatch line 194. DB category: Raja/Dhana; system: Parashara

**DB rule:** Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 12th house from Moon. Sun, Rahu, Ketu excluded. Grants king-like qualities and inner strength.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**FLAGS:**
- method defined 2x at lines [893, 2288]; only the last (line 2288) runs

**Citations in code:** Anapha Yoga - BPHS Ch 37

**Strength calc present:** True; helpers: _check_adj_with_subset

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_anapha(self, ctx):
        """
        Anapha Yoga - BPHS Ch 37
        Formation: Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 12th house from Moon.
        Sun, Rahu, Ketu excluded. Grants king-like qualities and inner strength.
        Effects: The native is likened to a king - possessing royal qualities; free from diseases and health issues;
        virtuous and ethical in conduct; famous and well-recognized; charming and attractive personality;
        happy and content in life.
        """
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 12, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [96, 98, 99] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-gemini.md` lines [91, 92] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [23, 67] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [25, 44] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [28, 29] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [32, 139] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## asubha yoga  
`_check_asubha(ctx)` — def line 1998–2028, dispatch line 198. DB category: Classical/BPHS; system: Parashara

**DB rule:** Malefics occupy Lagna (1st) AND 2nd House AND 12th House.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '13 (Effects of 1st House)'}]

**Citations in code:** Asubha Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_asubha(self, ctx):
        """
        Asubha Yoga - BPHS Ch 36
        Formation: The Lagna (1st House) is hemmed in or occupied by Natural Malefics (Saturn, Mars, Sun, Rahu/Ketu)
        in the 1st, 2nd, and 12th houses. Specifically requires Natural Malefics in these three houses (Lagna, 2nd, and 12th).
        Effects: The native is lustful; inclined to sinful deeds; unhappy; may be treacherous or work against others;
        suffers from poverty or loss of status.
        Context: A crushing yoga where the self (1st) is besieged by negative energy from wealthy/family (2nd) and loss (12th) houses.
        """
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

        # Check if all three houses (1st, 2nd, 12th) have malefics
        lagna_has_malefic = False
        house2_has_malefic = False
        house12_has_malefic = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][m])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h == 1:  # Lagna (1st house)
                lagna_has_malefic = True
            elif h == 2:  # 2nd house
                house2_has_malefic = True
            elif h == 12:  # 12th house
                house12_has_malefic = True

        # All three conditions must be met
        return lagna_has_malefic and house2_has_malefic and house12_has_malefic
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [30, 263, 264, 265, 363, 381] (6 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/bphs.md` lines [137, 138, 139] (3 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [125, 127, 387] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [7] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [47] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [25] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## bhadra yoga  
`_check_bhadra(ctx)` — def line 665–701, dispatch line 202. DB category: Mahapurusha; system: Parashara

**DB rule:** MERCURY in Kendra (1/4/7/10) in own sign (Gemini/Virgo) or exaltation (Virgo). Must not be combust (<7° from Sun). One of 5 Pancha Mahapurusha yogas - intellectual excellence.

**DB cancellations:** ["Combustion, heavy malefic affliction, or weakness of the yoga-forming planet can reduce the yoga from 'great person' status to ordinary competence.", 'If the planet is in Kendra but not in own/exaltation (or otherwise lacks strength), results become partial/conditional.']

**DB strength conditions:** ['Strong when the planet is in a Kendra (1/4/7/10) and in own or exaltation sign, with good Shadbala and minimal affliction.', "Stronger if it also forms from the Moon (the planet is in Kendra from Moon as well), and if Sun and Moon are not weak (classics caution that weak luminaries can reduce 'kingly' outcomes).", 'Gives peak results in the daśā/antardaśā of the yoga-forming planet and its dispositors.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '75'}]

**Citations in code:** Bhadra Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)

**Cancellation/affliction logic lines:** `Must not be combust (<14° from Sun). One of 5 Pancha Mahapurusha yogas - intellectual excellence.` | `# Check if Mercury is combust (within 14 degrees of Sun)` | `if diff < COMBUSTION_ORBS["Mercury"]:  # Within combustion range`

**Strength calc present:** False; helpers: abs, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_bhadra(self, ctx):
        """
        Bhadra Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: MERCURY in Kendra (1/4/7/10) in own sign (Gemini/Virgo) or exaltation (Virgo).
        Must not be combust (<14° from Sun). One of 5 Pancha Mahapurusha yogas - intellectual excellence.
        Effects: The native possesses high intelligence and sharp analytical mind; exceptional communication and writing skills;
        rational, logical thinking ability; articulate and persuasive in speech; success in business, law, teaching, journalism, IT, or commerce;
        accumulated wealth through intellectual pursuits; luxurious, comfortable life; compassionate and helpful nature; self-dependent attitude.
        Context: Named 'Bhadra' meaning 'auspicious/blessed,' it indicates intellectual excellence.
        """
        # Check if Mercury is in a Kendra
        mercury = ctx["planets"].get("Mercury")
        if not mercury:
            return False

        # Check if Mercury is in Kendra
        mer_house = get_house_num_from_lagna(get_sign(mercury), ctx["asc_sign"])
        if not check_kendra(mer_house):
            return False

        # Check if Mercury is in own sign (Gemini/Virgo) or exaltation (Virgo)
        mer_sign = get_sign(mercury)
        # Mercury owns Gemini (2) and Virgo (5), and is exalted in Virgo (5)
        if mer_sign not in [2, 5]:  # Gemini or Virgo
            return False

        # Check if Mercury is combust (within 14 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Mercury and Sun
            diff = abs(mercury - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Mercury"]:  # Within combustion range
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [16, 18, 19] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [44, 45, 46] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [9, 11, 12] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/project_reference.md` lines [353, 500] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [8, 9] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [291, 336] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## budhaditya  
`_check_budhaditya(ctx)` — def line 5545–5563, dispatch line 208. DB category: Solar; system: Parashara

**DB rule:** Sun and Mercury CONJUNCT in same house. Strongest when 7-14° apart (avoiding combustion). Best in Kendras. Grants intellect, communication, leadership.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '38'}]

**Citations in code:** Budhaditya Yoga ('Mercury + Sun') - BPHS Ch 38

**Cancellation/affliction logic lines:** `Caution - Combustion: If Mercury is within 6° of Sun, it becomes combust, reducing positive effects: intelligence may su`

**Strength calc present:** True; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_budhaditya(self, ctx):
        """
        Budhaditya Yoga ('Mercury + Sun') - BPHS Ch 38
        Formation: Sun and Mercury in conjunction (same house). As the Sun never separates far from Mercury (maximum 28°),
        this yoga is common but varies in strength based on degree separation and house placement.
        Effects: The native possesses sharp intellect and quick thinking; excellent communication skills, both verbal and written;
        strong analytical and problem-solving abilities; mental clarity and decisiveness; leadership qualities and confidence;
        success in career, especially government roles; financial prosperity; harmonious family relationships.
        Caution - Combustion: If Mercury is within 6° of Sun, it becomes combust, reducing positive effects: intelligence may suffer,
        communication issues, financial instability. Ideal separation: 7-14° for full benefits.
        Context: One of the most common yet powerful yogas - the intellectual planet (Mercury) energized by the soul planet (Sun).
        """
        sun = ctx["planets"].get("Sun")
        mer = ctx["planets"].get("Mercury")
        if not sun or not mer:
            return False

        # Check if Sun and Mercury are in the same sign (conjunction)
        return get_sign(sun) == get_sign(mer)
```
</details>

**tests/ hints:**
- `tests/comprehensive_astrology_reference_part8.md` lines [91] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [12] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [169] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/sources/garga-hora.md` lines [139] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [36] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [89] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## chandra mangala yoga  
`_check_chandra_mangala(ctx)` — def line 1341–1351, dispatch line 214. DB category: Dosha; system: Parashara

**DB rule:** Moon and Mars in Conjunction (Same Sign) or Mutual Aspect.

**DB cancellations:** ['Affliction/dosha tends to be mitigated when strong benefics aspect/conjoin the afflicted factors, when the Lagna/Lagna lord and Moon are strong, and when strong auspicious yogas coexist and dominate the chart.', 'Even when present, timing and intensity depend on daśā activation; outside the relevant daśās, the indications may remain latent or mild.']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '37 (Lunar Yogas)'}]

**Citations in code:** # Moon + Mars conjunction (or aspect? BPHS usually implies Conjunction for named yoga). | Chandra Mangala Yoga - BPHS Ch 37 (Lunar Yogas)

**Strength calc present:** True; helpers: is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chandra_mangala(self, ctx):
        """
        Chandra Mangala Yoga - BPHS Ch 37 (Lunar Yogas)
        Formation: Moon and Mars in CONJUNCTION or MUTUAL ASPECT.
        Effects: The native earns wealth through unscrupulous means or aggressive business tactics;
        possesses mental strength and determination; mother may face difficulties;
        emotional intensity and passion; financial gains, often through competitive or aggressive methods;
        may have challenging temperament combining lunar sensitivity with Martian aggression.
        """
        # Moon + Mars conjunction (or aspect? BPHS usually implies Conjunction for named yoga).
        return is_conjunct("Moon", "Mars", ctx["planets"])
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [15] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [8] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [60] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [16] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [40] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/all_yogas.txt` lines [21] (1 hits) — META: lists/logs/reports, not rule sources

## durudhara  
`_check_durudhara(ctx)` — def line 2302–2316, dispatch line 228. DB category: Raja/Dhana; system: Parashara

**DB rule:** Planets in BOTH 2nd AND 12th houses from Moon. Combines Sunapha + Anapha effects. Sun, Rahu, Ketu excluded. Most complete Lunar yoga - balanced support.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**FLAGS:**
- method defined 2x at lines [896, 2302]; only the last (line 2302) runs

**Citations in code:** Durudhara Yoga - BPHS Ch 37

**Strength calc present:** True; helpers: _check_anapha, _check_sunapha

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_durudhara(self, ctx):
        """
        Durudhara Yoga - BPHS Ch 37
        Formation: Planets in BOTH 2nd AND 12th houses from Moon.
        Sun, Rahu, Ketu excluded. Combines Sunapha + Anapha effects.
        Most complete Lunar yoga - balanced support.
        Effects: The native is charitable and generous; wealthy with material abundance;
        enjoys various pleasures of life; possesses conveyances and vehicles; commands servants and helpers;
        gains fame through eloquent speech, learning, and valor; experiences financial stability,
        mental strength, and emotional balance.
        """
        # Rule: Planets (except Sun) in BOTH 2nd and 12th from Moon.
        has_2 = self._check_sunapha(ctx)
        has_12 = self._check_anapha(ctx)
        return has_2 and has_12
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [102, 104, 105] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/bphs-audit.md` lines [23, 67] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [91, 92] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [33, 140] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [502] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [22] (1 hits) — LOW-MEDIUM: project notes

## gaja-kesari  
`_check_gaja_kesari(ctx)` — def line 1819–1861, dispatch line 232. DB category: Raja; system: Parashara

**DB rule:** Jupiter in Kendra (1st, 4th, 7th, 10th) from Moon, or Jupiter-Moon conjunction. Both should be strong.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** # Check Moon strength (per Parashara) | # NOTE: In Parashara, Moon's relationship with Saturn is NEUTRAL (not Enemy). | Gaja-Kesari Yoga ('Elephant-Lion') - BPHS Ch 36

**Cancellation/affliction logic lines:** `# Only true debilitation (Scorpio) weakens the yoga significantly.` | `if moon_dignity == "Debilitated":` | `# Check Jupiter strength (not debilitated)` | `if jup_dignity == "Debilitated":`

**Strength calc present:** True; helpers: check_kendra, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gaja_kesari(self, ctx):
        """
        Gaja-Kesari Yoga ('Elephant-Lion') - BPHS Ch 36
        Formation: Jupiter in Kendra (1st, 4th, 7th, or 10th) from Moon, or when they conjoin.
        Both should be strong.
        Effects: The native is virtuous, intelligent, and full of noble qualities; wealthy and accumulates
        significant resources; famous and enjoys lasting good reputation; long-lived with stable health;
        protection from enemies and obstacles; stable mind, emotional intelligence, and good memory;
        natural leadership abilities and royal bearing; blessed with education, learning, and wisdom.
        Context: Named for the qualities of an elephant (Gaja - wisdom, memory) and lion (Kesari - courage, royalty),
        this yoga combines Jupiter's wisdom with Moon's mental stability.
        """
        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        if not jup or not mon:
            return False

        # Check Jupiter in Kendra from Moon
        dist = ((get_sign(jup) - get_sign(mon)) % 12) + 1
        is_kendra = check_kendra(dist)

        # Check conjunction
        is_conjunction = get_sign(jup) == get_sign(mon)

        # Either Jupiter in Kendra from Moon OR conjunction
        if not (is_kendra or is_conjunction):
            return False

        # Check Moon strength (per Parashara)
        # NOTE: In Parashara, Moon's relationship with Saturn is NEUTRAL (not Enemy).
        # So Moon in Capricorn/Aquarius does NOT disqualify Gaja-Kesari.
        # Only true debilitation (Scorpio) weakens the yoga significantly.
        moon_dignity = get_planet_dignity("Moon", mon)

        if moon_dignity == "Debilitated":
            return False  # Moon in Scorpio - yoga significantly weakened

        # Check Jupiter strength (not debilitated)
        jup_dignity = get_planet_dignity("Jupiter", jup)
        if jup_dignity == "Debilitated":
            return False  # Jupiter in Capricorn - yoga nullified

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [114, 116, 117, 243] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [268, 363, 381] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [79] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [24] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [33] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [95] (1 hits) — LOW-MEDIUM: project notes

## hamsa yoga  
`_check_hamsa(ctx)` — def line 703–739, dispatch line 244. DB category: Mahapurusha; system: Parashara

**DB rule:** JUPITER in Kendra (1/4/7/10) in own signs (Sagittarius/Pisces) or exaltation (Cancer). Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - wisdom/spirituality.

**DB cancellations:** ["Combustion, heavy malefic affliction, or weakness of the yoga-forming planet can reduce the yoga from 'great person' status to ordinary competence.", 'If the planet is in Kendra but not in own/exaltation (or otherwise lacks strength), results become partial/conditional.']

**DB strength conditions:** ['Strong when the planet is in a Kendra (1/4/7/10) and in own or exaltation sign, with good Shadbala and minimal affliction.', "Stronger if it also forms from the Moon (the planet is in Kendra from Moon as well), and if Sun and Moon are not weak (classics caution that weak luminaries can reduce 'kingly' outcomes).", 'Gives peak results in the daśā/antardaśā of the yoga-forming planet and its dispositors.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '75'}]

**Citations in code:** # Check if Jupiter is combust (within 11 degrees of Sun per BPHS) | Hamsa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)

**Cancellation/affliction logic lines:** `Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - wisdom/spirituality.` | `# Check if Jupiter is combust (within 11 degrees of Sun per BPHS)` | `if diff < COMBUSTION_ORBS["Jupiter"]:  # Within combustion range`

**Strength calc present:** False; helpers: abs, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hamsa(self, ctx):
        """
        Hamsa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: JUPITER in Kendra (1/4/7/10) in own signs (Sagittarius/Pisces) or exaltation (Cancer).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - wisdom/spirituality.
        Effects: The native possesses exceptional wisdom and philosophical intellect; strong spiritual inclinations and moral integrity;
        respected as a guide, teacher, or mentor; prosperity and good fortune; high political or government positions possible;
        compassionate, generous, and ethical nature; long lifespan and good health; valued for counsel and guidance;
        may have a melodious voice; marks of sacred symbols on palms.
        """
        # Check if Jupiter is in a Kendra
        jupiter = ctx["planets"].get("Jupiter")
        if not jupiter:
            return False

        # Check if Jupiter is in Kendra
        jup_house = get_house_num_from_lagna(get_sign(jupiter), ctx["asc_sign"])
        if not check_kendra(jup_house):
            return False

        # Check if Jupiter is in own signs (Sagittarius/Pisces) or exaltation (Cancer)
        jup_sign = get_sign(jupiter)
        # Jupiter owns Sagittarius (8) and Pisces (11), and is exalted in Cancer (3)
        if jup_sign not in [8, 11, 3]:  # Sagittarius, Pisces, or Cancer
            return False

        # Check if Jupiter is combust (within 11 degrees of Sun per BPHS)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Jupiter and Sun
            diff = abs(jupiter - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Jupiter"]:  # Within combustion range
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [28, 30, 31] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/bphs-audit.md` lines [22, 69, 79] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [112, 113, 114] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [15, 17, 18] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [29, 30] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [295, 330] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## hara yoga  
`_check_hara_specific(ctx)` — def line 7358–7365, dispatch line 246. DB category: Lunar; system: Parashara

**DB rule:** Benefics occupy 4th, 8th, and 9th houses from the 7th Lord.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**FLAGS:**
- method _check_hara_specific shared by 3 different yoga names: hara yoga, guru gangadhara yoga, hara yoga (specific)

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hara_specific(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        l10_sign = get_sign(ctx["planets"].get(l10, 0))
        l7 = get_house_lord(7, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        h7 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l7, 0)), l10_sign)
        h9 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l9, 0)), l10_sign)
        return h7 in [1, 4, 5, 7, 9, 10] and h9 in [1, 4, 5, 7, 9, 10]
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 26, 27] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [31, 210] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [73, 125] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [81, 344] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [81] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [78] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kalanidhi yoga  
`_check_kalanidhi(ctx)` — def line 5672–5723, dispatch line 254. DB category: Raja/Dhana; system: Parashara

**DB rule:** Jupiter in 2nd or 5th house AND (Conjoined/Aspected by Mercury AND Venus, OR in signs of Mer/Ven).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Citations in code:** Kalanidhi Yoga ('Treasure of Time') - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kalanidhi(self, ctx):
        """
        Kalanidhi Yoga ('Treasure of Time') - BPHS Ch 36
        Formation: Jupiter in 2nd or 5th house AND (Conjoined/Aspected by Mercury AND Venus, OR in signs ruled by Mercury/Venus).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Combines the wisdom of Jupiter with the intelligence of Mercury and the luxury/arts of Venus.
        """
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        # Jupiter must be in 2nd or 5th house
        if jup_house not in [2, 5]:
            return False

        # Check if Jupiter is conjoined with Mercury and Venus
        mer = ctx["planets"].get("Mercury")
        ven = ctx["planets"].get("Venus")
        if not mer or not ven:
            return False

        jup_sign = get_sign(jup)
        mer_sign = get_sign(mer)
        ven_sign = get_sign(ven)

        # Check conjunction
        if jup_sign == mer_sign and jup_sign == ven_sign:
            return True

        # Check if Jupiter is in Mercury's or Venus's sign
        # Get sign lords to check if Jupiter is in Mercury/Venus sign
        jup_in_mer_sign = False
        jup_in_ven_sign = False

        # Mercury rules Gemini (2) and Virgo (5)
        if jup_sign in [2, 5]:
            jup_in_mer_sign = True

        # Venus rules Taurus (1) and Libra (6)
        if jup_sign in [1, 6]:
            jup_in_ven_sign = True

        if jup_in_mer_sign or jup_in_ven_sign:
            return True

        # Check aspect by Mercury and Venus
        # This would require more complex aspect checking
        # For now, we'll just check conjunction possibility
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [153, 155, 156, 157, 415, 417] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [1, 208] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [133, 134] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [35] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [28] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [47] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kalpadruma yoga  
`_check_kalpadruma(ctx)` — def line 2134–2192, dispatch line 256. DB category: Lunar; system: Parashara

**DB rule:** Dispositor Chain: Lagna Lord (A) -> Dispositor (B) -> Dispositor (C) -> Navamsa Lord (D). ALL 4 planets must be in Kendra/Trikona or Exaltation/Own Sign.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**Citations in code:** Kalpadruma Yoga ('Tree of Wishes') - BPHS Ch 36

**Strength calc present:** True; helpers: _is_strong, get_house_lord, get_house_num_from_lagna, get_sign, get_sign_lord, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kalpadruma(self, ctx):
        """
        Kalpadruma Yoga ('Tree of Wishes') - BPHS Ch 36
        Formation Logic (Step-by-Step Chain):
        (1) Identify the Lagna Lord (Planet A).
        (2) Identify the Dispositor of Planet A, i.e., the lord of the sign occupied by Planet A (Planet B).
        (3) Identify the Dispositor of Planet B (Planet C).
        (4) Identify the Navamsa Lord of Planet C (Planet D).
        Condition: All four planets (A, B, C, D) must be placed in either a Kendra (1, 4, 7, 10), a Trikona (1, 5, 9),
        or be in their Own or Exaltation sign. The strength must be unbroken across the chain.
        Effects: The native becomes a king or equal; possesses vast influence and wealth; is righteous, merciful, and strong-minded;
        engages in successful battles (literal or metaphorical).
        """
        # 1. P1: Lagna Lord
        p1 = get_house_lord(1, ctx["asc_sign"])
        if not p1 or p1 not in ctx["planets"]:
            return False

        # 2. P2: Dispositor of P1
        s1 = get_sign(ctx["planets"][p1])
        p2 = get_sign_lord(s1)
        if not p2 or p2 not in ctx["planets"]:
            return False

        # 3. P3: Dispositor of P2
        s2 = get_sign(ctx["planets"][p2])
        p3 = get_sign_lord(s2)
        if not p3 or p3 not in ctx["planets"]:
            return False

        # 4. P4: Navamsa Dispositor of P3
        # Look up P3 in D9 charts (stored as longitude floats)
        if "D9" not in ctx["charts"]:
            return False
        p3_d9_lon = ctx["charts"]["D9"].get(p3)
        if p3_d9_lon is None:
            return False
        s3_d9 = int(p3_d9_lon / 30)  # Get sign from longitude
        p4 = get_sign_lord(s3_d9)
        if not p4 or p4 not in ctx["planets"]:
            return False

        # Check Condition for ALL P1, P2, P3, P4
        check_list = [p1, p2, p3, p4]
        valid_houses = [1, 4, 7, 10, 5, 9]

        for p in check_list:
            # Check House in D1
            lon = ctx["planets"][p]
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            in_k_t = h in valid_houses
            is_strong = self._is_strong(p, ctx)  # Exalt/Own/Mool

            if not (in_k_t or is_strong):
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [101, 103, 116, 273, 294, 295] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [90, 92, 93] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [28, 30, 114] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [36, 105] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [212] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/chatgpt.md` lines [152] (1 hits) — LOW-MEDIUM: project notes

## kemadruma yoga  
`_check_kemadruma(ctx)` — def line 1863–1920, dispatch line 262. DB category: Dosha; system: Parashara

**DB rule:** No planets (excluding Sun) in 2nd or 12th from Moon. Often cancelled by planets in Kendras.

**DB cancellations:** ['Kemadruma is cancelled if there is at least one planet (other than the Sun) in the 2nd or 12th from the Moon.', 'Kemadruma is also cancelled if the Moon is in a Kendra from the Lagna, or if benefic planets occupy Kendras from the Moon (Gajakesari/Adhi-type supports).', 'Strong Jupiter aspect/conjunction to the Moon is a classic mitigation and can convert outcomes to resilience rather than deprivation.']

**DB strength conditions:** ['Most harmful when the Moon is weak (waning, combust/afflicted, in debilitation or enemy sign) and simultaneously isolated with no supporting Kendras.', 'More pronounced if the Lagna/Lagna lord are also weak and the chart lacks counterbalancing dhanayogas/rajayogas.', 'Particularly eventful during Moon daśā/antardaśā or when Moon-related houses are activated.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**Citations in code:** Kemadruma Yoga - BPHS Ch 37

**Cancellation/affliction logic lines:** `Cancellation Rules (Kemadruma Bhanga) per JSON:` | `1. Any planet (other than Sun) in 2nd or 12th from Moon cancels it` | `2. Moon in Kendra from Lagna cancels it` | `3. Benefic planets in Kendras from Moon cancels it (Gajakesari/Adhi-type)` | `# 2. Check Cancellation: Moon in Kendra from Lagna` | `return False  # Cancelled - Moon in Kendra` | `# 3. Check Cancellation: Benefic planets in Kendra from Moon` | `return False  # Cancelled - Benefic in Kendra from Moon`

**Strength calc present:** False; helpers: _check_adj, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kemadruma(self, ctx):
        """
        Kemadruma Yoga - BPHS Ch 37
        Formation: NO planets (excluding Sun, Rahu, Ketu) in 2nd or 12th houses from the Moon.

        Cancellation Rules (Kemadruma Bhanga) per JSON:
        1. Any planet (other than Sun) in 2nd or 12th from Moon cancels it
        2. Moon in Kendra from Lagna cancels it
        3. Benefic planets in Kendras from Moon cancels it (Gajakesari/Adhi-type)
        4. Jupiter aspect/conjunction to Moon mitigates it

        Effects: Financial difficulties, lack of support, mental distress.
        """
        # 1. Check Primary Condition: No valid planets in 2 or 12 from Moon
        has_2 = self._check_adj("Moon", 2, ["Sun", "Rahu", "Ketu"], ctx)
        has_12 = self._check_adj("Moon", 12, ["Sun", "Rahu", "Ketu"], ctx)

        if has_2 or has_12:
            return False  # Not Kemadruma - planets present

        # 2. Check Cancellation: Moon in Kendra from Lagna
        moon_lon = ctx["planets"].get("Moon")
        if moon_lon:
            moon_sign = get_sign(moon_lon)
            moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
            if check_kendra(moon_house):
                return False  # Cancelled - Moon in Kendra

        # 3. Check Cancellation: Benefic planets in Kendra from Moon
        if moon_lon:
            moon_sign = get_sign(moon_lon)
            for p in ["Jupiter", "Venus", "Mercury"]:  # Natural benefics
                if p not in ctx["planets"]:
                    continue
                p_sign = get_sign(ctx["planets"][p])
                # Kendra from Moon = 1/4/7/10 houses from Moon's sign
                dist = ((p_sign - moon_sign) % 12) + 1
                if dist in [1, 4, 7, 10]:
                    return False  # Cancelled - Benefic in Kendra from Moon

        # 4. Check Cancellation: Jupiter conjunct Moon
        if moon_lon and "Jupiter" in ctx["planets"]:
            jup_lon = ctx["planets"]["Jupiter"]
            if get_sign(moon_lon) == get_sign(jup_lon):
                return False  # Cancelled - Jupiter conjunct Moon

        # 5. Check Cancellation: Any planet in Kendra from Lagna (original check)
        for p in YOGA_PLANETS:
            if p in ["Rahu", "Ketu"]:
                continue
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if check_kendra(h):
                return False  # Cancelled

        return True
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [94, 100, 105, 106, 108, 110] (12 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/jaimini.md` lines [113, 117, 120, 189] (4 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/audit-by-chatgpt .md` lines [293, 295, 363] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [152, 153, 154] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [39, 110] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [60, 116] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## lagnadhi yoga  
`_check_lagnadhi(ctx)` — def line 1779–1817, dispatch line 276. DB category: Classical/BPHS; system: Parashara

**DB rule:** Benefics (Mercury, Jupiter, Venus) in 6th, 7th, 8th from Lagna, without malefic aspect/conjunction.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Lagnadhi Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_lagnadhi(self, ctx):
        """
        Lagnadhi Yoga - BPHS Ch 36
        Formation: Benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and 8th houses from the Ascendant (Lagna),
        without aspect or conjunction of malefics.
        Effects: The native becomes a person of high status, distinct from ordinary men; serves kings or becomes a king/minister;
        learned, wealthy, and long-lived; victorious over enemies (6th house), happy in marriage (7th house), and resilient (8th house).
        """
        # Rule: Benefics in 6, 7, 8 from Lagna w/o Malefics.
        # User Feedback: Malefic in 7th breaks it.
        # Check Occupancy 6, 7, 8 by Benefics
        occupied_by_benefic = False
        houses_checked = [6, 7, 8]

        # 1. Must have benefics
        for b in ["Mercury", "Jupiter", "Venus"]:
            if b not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][b])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in houses_checked:
                occupied_by_benefic = True

        if not occupied_by_benefic:
            return False

        # 2. Must NOT have Malefics in those houses (Conjunction check)
        # Note: Text also says "Aspect", but Aspect is hard to check perfectly without full engine.
        # Checking Conjunction first.
        malefics = NATURAL_MALEFICS
        for m in malefics:
            if m not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][m])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in houses_checked:
                return False  # Malefic present in Adhi zone -> Broken

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [46] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [221] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/bphs-audit.md` lines [70] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [30] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [53] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [30] (1 hits) — LOW-MEDIUM: project notes

## malavya yoga  
`_check_malavya(ctx)` — def line 741–777, dispatch line 286. DB category: Mahapurusha; system: Parashara

**DB rule:** VENUS in Kendra (1/4/7/10) in own signs (Taurus/Libra) or exaltation (Pisces). Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - beauty/luxury/art.

**DB cancellations:** ["Combustion, heavy malefic affliction, or weakness of the yoga-forming planet can reduce the yoga from 'great person' status to ordinary competence.", 'If the planet is in Kendra but not in own/exaltation (or otherwise lacks strength), results become partial/conditional.']

**DB strength conditions:** ['Strong when the planet is in a Kendra (1/4/7/10) and in own or exaltation sign, with good Shadbala and minimal affliction.', "Stronger if it also forms from the Moon (the planet is in Kendra from Moon as well), and if Sun and Moon are not weak (classics caution that weak luminaries can reduce 'kingly' outcomes).", 'Gives peak results in the daśā/antardaśā of the yoga-forming planet and its dispositors.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '75'}]

**Citations in code:** Malavya Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)

**Cancellation/affliction logic lines:** `Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - luxury/artistic excellence.` | `# Check if Venus is combust (within 10 degrees of Sun)` | `if diff < COMBUSTION_ORBS["Venus"]:  # Within combustion range`

**Strength calc present:** False; helpers: abs, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_malavya(self, ctx):
        """
        Malavya Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: VENUS in Kendra (1/4/7/10) in own signs (Taurus/Libra) or exaltation (Pisces).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - luxury/artistic excellence.
        Effects: The native possesses artistic talents and appreciation for beauty; luxury and comfort in life;
        success in creative fields like art, music, dance; attracts wealth through aesthetic pursuits;
        charming personality; romantic and affectionate nature; enjoys sensual pleasures;
        gains from feminine influences; may have fair complexion; graceful movements.
        """
        # Check if Venus is in a Kendra
        venus = ctx["planets"].get("Venus")
        if not venus:
            return False

        # Check if Venus is in Kendra
        ven_house = get_house_num_from_lagna(get_sign(venus), ctx["asc_sign"])
        if not check_kendra(ven_house):
            return False

        # Check if Venus is in own signs (Taurus/Libra) or exaltation (Pisces)
        ven_sign = get_sign(venus)
        # Venus owns Taurus (1) and Libra (6), and is exalted in Pisces (11)
        if ven_sign not in [1, 6, 11]:  # Taurus, Libra, or Pisces
            return False

        # Check if Venus is combust (within 10 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Venus and Sun
            diff = abs(venus - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Venus"]:  # Within combustion range
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [40, 42, 43] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [177, 178, 179] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [21, 23, 24] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/grok.md` lines [25, 98] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [500] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [51] (1 hits) — LOW-MEDIUM: project notes

## ruchaka yoga  
`_check_ruchaka(ctx)` — def line 818–854, dispatch line 310. DB category: Mahapurusha; system: Parashara

**DB rule:** MARS in Kendra (1/4/7/10) in own signs (Aries/Scorpio) or exaltation (Capricorn). Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - martial excellence.

**DB cancellations:** ["Combustion, heavy malefic affliction, or weakness of the yoga-forming planet can reduce the yoga from 'great person' status to ordinary competence.", 'If the planet is in Kendra but not in own/exaltation (or otherwise lacks strength), results become partial/conditional.']

**DB strength conditions:** ['Strong when the planet is in a Kendra (1/4/7/10) and in own or exaltation sign, with good Shadbala and minimal affliction.', "Stronger if it also forms from the Moon (the planet is in Kendra from Moon as well), and if Sun and Moon are not weak (classics caution that weak luminaries can reduce 'kingly' outcomes).", 'Gives peak results in the daśā/antardaśā of the yoga-forming planet and its dispositors.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '75'}]

**Citations in code:** Ruchaka Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)

**Cancellation/affliction logic lines:** `Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - courage/excellence.` | `# Check if Mars is combust (within 17 degrees of Sun)` | `if diff < COMBUSTION_ORBS["Mars"]:  # Within combustion range`

**Strength calc present:** True; helpers: abs, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ruchaka(self, ctx):
        """
        Ruchaka Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: MARS in Kendra (1/4/7/10) in own signs (Aries/Scorpio) or exaltation (Capricorn).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - courage/excellence.
        Effects: The native possesses courage, valor, and determination; leadership in military or combat situations;
        success in competitive fields; physical strength and stamina; ability to overcome obstacles;
        authoritative nature; success through bold initiatives; gains through service in defense or security;
        respect earned through bravery; ability to protect and defend others; strong willpower.
        """
        # Check if Mars is in a Kendra
        mars = ctx["planets"].get("Mars")
        if not mars:
            return False

        # Check if Mars is in Kendra
        mar_house = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
        if not check_kendra(mar_house):
            return False

        # Check if Mars is in own signs (Aries/Scorpio) or exaltation (Capricorn)
        mar_sign = get_sign(mars)
        # Mars owns Aries (0) and Scorpio (7), and is exalted in Capricorn (9)
        if mar_sign not in [0, 7, 9]:  # Aries, Scorpio, or Capricorn
            return False

        # Check if Mars is combust (within 17 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Mars and Sun
            diff = abs(mars - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Mars"]:  # Within combustion range
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [4, 6, 7] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [234, 235, 236] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [3, 5, 6] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/grok.md` lines [22, 83] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [500] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [63] (1 hits) — LOW-MEDIUM: project notes

## sasa yoga  
`_check_sasa(ctx)` — def line 779–816, dispatch line 322. DB category: Mahapurusha; system: Parashara

**DB rule:** SATURN in Kendra (1/4/7/10) in own signs (Capricorn/Aquarius) or exaltation (Libra). Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - authority/discipline.

**DB cancellations:** ["Combustion, heavy malefic affliction, or weakness of the yoga-forming planet can reduce the yoga from 'great person' status to ordinary competence.", 'If the planet is in Kendra but not in own/exaltation (or otherwise lacks strength), results become partial/conditional.']

**DB strength conditions:** ['Strong when the planet is in a Kendra (1/4/7/10) and in own or exaltation sign, with good Shadbala and minimal affliction.', "Stronger if it also forms from the Moon (the planet is in Kendra from Moon as well), and if Sun and Moon are not weak (classics caution that weak luminaries can reduce 'kingly' outcomes).", 'Gives peak results in the daśā/antardaśā of the yoga-forming planet and its dispositors.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '75'}]

**Citations in code:** Sasa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)

**Cancellation/affliction logic lines:** `Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - discipline/power excellence.` | `# Check if Saturn is combust (within 15 degrees of Sun)` | `if diff < COMBUSTION_ORBS["Saturn"]:  # Within combustion range`

**Strength calc present:** False; helpers: abs, check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sasa(self, ctx):
        """
        Sasa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: SATURN in Kendra (1/4/7/10) in own signs (Capricorn/Aquarius) or exaltation (Libra).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - discipline/power excellence.
        Effects: The native possesses discipline, hard work, and perseverance; gains success through sustained effort;
        authority and responsibility; leadership in organizational structures; patience and endurance;
        material success through systematic approaches; respect earned through dedication;
        ability to handle difficult situations; gains through service to others;
        recognition for hard work and commitment.
        """
        # Check if Saturn is in a Kendra
        saturn = ctx["planets"].get("Saturn")
        if not saturn:
            return False

        # Check if Saturn is in Kendra
        sat_house = get_house_num_from_lagna(get_sign(saturn), ctx["asc_sign"])
        if not check_kendra(sat_house):
            return False

        # Check if Saturn is in own signs (Capricorn/Aquarius) or exaltation (Libra)
        sat_sign = get_sign(saturn)
        # Saturn owns Capricorn (9) and Aquarius (10), and is exalted in Libra (6)
        if sat_sign not in [9, 10, 6]:  # Capricorn, Aquarius, or Libra
            return False

        # Check if Saturn is combust (within 15 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Saturn and Sun
            diff = abs(saturn - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Saturn"]:  # Within combustion range
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [257, 258, 259] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [27, 29, 30] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/grok.md` lines [26, 103] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [500] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [69] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [32] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## shakata yoga  
`_check_shakata(ctx)` — def line 1362–1381, dispatch line 324. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 planets in 1st and 7th houses only.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**Citations in code:** Shakata Yoga - BPHS

**Cancellation/affliction logic lines:** `Cancellation: If Moon is in Kendra from Lagna.` | `# Cancellation: If Moon is in Kendra from Lagna?`

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shakata(self, ctx):
        """
        Shakata Yoga - BPHS
        Formation: Moon in 6th, 8th, or 12th from Jupiter.
        Effects: The native may face obstacles and challenges, especially in emotional and mental well-being.
        Cancellation: If Moon is in Kendra from Lagna.
        """
        # Moon in 6th, 8th, or 12th from Jupiter.
        # Cancellation: If Moon is in Kendra from Lagna?
        mon = ctx["planets"].get("Moon")
        jup = ctx["planets"].get("Jupiter")
        if not mon or not jup:
            return False

        s_m = get_sign(mon)
        s_j = get_sign(jup)

        # House of Moon from Jupiter
        h = ((s_m - s_j) % 12) + 1
        return h in [6, 8, 12]
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [236, 238, 239, 240, 243, 244] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [216, 228, 232, 248, 250, 251] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/project_reference.md` lines [501] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [70] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [27] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/lists/implemented_keywords.txt` lines [63] (1 hits) — META: lists/logs/reports, not rule sources

## sunapha yoga  
`_check_sunapha(ctx)` — def line 2281–2286, dispatch line 344. DB category: Raja/Dhana; system: Parashara

**DB rule:** Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 2nd house from Moon. Sun, Rahu, Ketu excluded. Grants wealth, intellect, and king-like status.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '37'}]

**FLAGS:**
- method defined 2x at lines [880, 2281]; only the last (line 2281) runs
- very short implementation (6 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_adj_with_subset

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sunapha(self, ctx):
        # Rule: Any planet (except Sun) in 2nd from Moon.
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 2, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )
```
</details>

**tests/ hints:**
- `tests/non sage researchs/grok.md` lines [31, 138, 146] (3 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [90, 92, 93] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-gemini.md` lines [90, 92] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [23, 67] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [25, 44] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [299, 300] (2 hits) — LOW-MEDIUM: project notes

## ubhayachari  
`_check_ubhayachari(ctx)` — def line 2095–2103, dispatch line 348. DB category: Solar; system: Parashara

**DB rule:** Planets in BOTH 2nd AND 12th houses from Sun. Combines Vesi + Vasi effects. Moon, Rahu, Ketu excluded. Grants king-like status and comprehensive support.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '38'}]

**Citations in code:** Ubhayachari Yoga - Nadi Astrology

**Strength calc present:** False; helpers: _check_adj

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ubhayachari(self, ctx):
        """
        Ubhayachari Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 2nd house from Sun AND Sun with Moon, Rahu, or Ketu in 12th house from Sun.
        Effects: The native has dual nature, moving between extremes; may have fluctuating fortunes.
        """
        return self._check_adj(
            "Sun", 2, ["Moon", "Rahu", "Ketu"], ctx
        ) and self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [119, 123, 125, 126] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [363, 383] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [305, 306] (2 hits) — LOW-MEDIUM: project notes
- `tests/project_reference.md` lines [503] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [82] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [168] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## vasi  
`_check_vasi(ctx)` — def line 2113–2119, dispatch line 356. DB category: Solar; system: Parashara

**DB rule:** Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 12th house from Sun. Moon, Rahu, Ketu excluded. Grants skills, fame, learning, hidden support.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '38'}]

**Citations in code:** Vasi Yoga - Nadi Astrology

**Strength calc present:** False; helpers: _check_adj

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vasi(self, ctx):
        """
        Vasi Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 12th house from Sun.
        Effects: Similar to Ubhayachari but with specific focus on 12th house influences.
        """
        return self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [186, 258, 333, 334, 361, 383] (6 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [114, 116, 118, 352] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [321, 322] (2 hits) — LOW-MEDIUM: project notes
- `tests/project_reference.md` lines [503] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [86] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [245] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## vesi yoga  
`_check_vesi(ctx)` — def line 2105–2111, dispatch line 360. DB category: Solar; system: Parashara

**DB rule:** Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 2nd house from Sun. Moon, Rahu, Ketu excluded. Grants fairness, truth, happiness, analytical ability.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '38'}]

**Citations in code:** Vesi Yoga - Nadi Astrology

**Strength calc present:** False; helpers: _check_adj

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vesi(self, ctx):
        """
        Vesi Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 2nd house from Sun.
        Effects: Similar to Ubhayachari but with specific focus on 2nd house influences.
        """
        return self._check_adj("Sun", 2, ["Moon", "Rahu", "Ketu"], ctx)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [114, 116, 117, 352] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/garga-hora-audit.md` lines [78, 79] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [363, 383] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [328, 329] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [3, 42] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [503] (1 hits) — LOW-MEDIUM: project notes

## vasumati yoga  
`_check_vasumati_yoga(ctx)` — def line 7493–7504, dispatch line 396. DB category: Dhana; system: Parashara/Standard

**DB rule:** Benefics (Mer, Jup, Ven) occupy Upachaya houses (3, 6, 10, 11) from Lagna or Moon.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS/Phaladeepika', 'chapter': '36'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vasumati_yoga(self, ctx):
        benefics = ["Mercury", "Jupiter", "Venus"]
        upachaya = [3, 6, 10, 11]
        count = 0
        for b in benefics:
            if b in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][b]), ctx["asc_sign"]
                )
                if h in upachaya:
                    count += 1
        return count >= 3
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [138, 140, 141] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [135, 137, 138] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [106] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [23] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [325] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [151] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## subhakartari yoga  
`_check_subhakartari(ctx)` — def line 8117–8137, dispatch line 492. DB category: Protective / Benefic Enclosure; system: Phaladeepika (also classical Parashari usage)

**DB rule:** **Lagna** is hemmed between Benefics in 2nd and 12th Houses. **Protective shielding corridor.**

**DB cancellations:** ['Cancelled if both flanking planets are malefics (becomes Papakartari Yoga).', 'Negligible if benefics are powerless (low strength, heavy affliction).', 'Nullified if the protected bhava lord is destroyed (severe debilitation + affliction).']

**DB strength conditions:** ['Stronger when benefics are in own, exalted, or moolatrikona signs.', 'Stronger when Jupiter participates.', 'Stronger when repeated from Moon or Arudha Lagna.', 'Manifests primarily during periods of the benefic planets forming the enclosure.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '1-4'}]

**Strength calc present:** False; helpers: get_planet_in_house, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_subhakartari(self, ctx):
        """
        Subhakartari: Benefics in 2nd and 12th from Lagna.
        """
        p_2 = get_planet_in_house(2, ctx["asc_sign"], ctx["planets"])
        p_12 = get_planet_in_house(12, ctx["asc_sign"], ctx["planets"])

        if not p_2 or not p_12:
            return False

        bens_2 = [p for p in p_2 if p in NATURAL_BENEFICS]
        bens_12 = [p for p in p_12 if p in NATURAL_BENEFICS]

        if len(bens_2) == len(p_2) and len(bens_12) == len(p_12):
            return {
                "house_2_planets": p_2,
                "house_12_planets": p_12,
                "is_formed": True,
                "note": f"Lagna protected by {', '.join(p_2)} and {', '.join(p_12)}.",
            }
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/grok.md` lines [53] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [196] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## chandra mouleeswara yoga  
`_check_chandra_mouleeswara(ctx)` — def line 6078–6106, dispatch line 510. DB category: Named; system: Nadi

**DB rule:** Jupiter + Moon + Ketu in Conjunction or tight relationship. Bhrigu Nandi Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part III: Three Planet Combinations'}]

**Citations in code:** # Nadi "connection" usually allows trines, but let's check Conjunction first. | Chandra Mouleeswara Yoga - Bhrigu Nandi Nadi

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chandra_mouleeswara(self, ctx):
        """
        Chandra Mouleeswara Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Moon + Ketu in conjunction or close relationship.
        Represents Shiva (Mouleeswara) with Moon.
        """
        # Rule: Jupiter + Moon + Ketu.
        # Strict: All three conjunct?
        # Nadi "connection" usually allows trines, but let's check Conjunction first.
        # Or Jup+Moon (Gajakesari/Jiva-Mind) + Ketu (Moksha/Shiva).

        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        ket = ctx["planets"].get("Ketu")

        if not jup or not mon or not ket:
            return False

        # Check if Jup-Moon connection AND Moon-Ketu connection exists
        # Simplest form: Jup Conjunct Moon AND Moon Conjunct Ketu? (All 3 in same sign)

        s_jup = get_sign(jup)
        s_mon = get_sign(mon)
        s_ket = get_sign(ket)

        if s_jup == s_mon and s_mon == s_ket:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [135] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [36] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/nadi-audit.md` lines [66] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/reports/yoga_corrections_report.md` lines [23] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [23] (1 hits) — META: lists/logs/reports, not rule sources

## guru-chandra yoga  
`_check_guru_chandra(ctx)` — def line 6175–6220, dispatch line 520. DB category: Named; system: Nadi

**DB rule:** Jupiter + Moon in Conjunction OR both in Lagna/Trikonas. Bhrigu Nandi Nadi.

**DB cancellations:** ["Saturn or Rahu afflicting creates 'Shadowed Yoga' variant."]

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** # Also check reverse? If Moon is 5th from Jup, Jup is 9th from Moon. | # This covers "Both in Trikonas" concept in Nadi (Planets in same element signs aspect/connect). | Guru-Chandra Yoga ('Jupiter-Moon') - BPHS

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_guru_chandra(self, ctx):
        """
        Guru-Chandra Yoga ('Jupiter-Moon') - BPHS
        Formation: Jupiter and Moon in conjunction (same house/sign) OR mutual aspect OR in Kendra relationship.
        Effects: The native possesses wisdom combined with emotional intelligence;
        has a balanced approach to knowledge and feelings;
        gains through teaching, counseling, or advisory roles;
        enjoys mental peace and emotional stability;
        has a compassionate and understanding nature;
        combines spiritual wisdom with practical emotional intelligence;
        blessed with good health and mental well-being;
        may be involved in education, psychology, or healing professions;
        has the ability to guide others with both wisdom and empathy;
        experiences harmony between intellectual and emotional faculties.
        Context: Combines Guru (Jupiter - wisdom, knowledge) with Chandra (Moon - mind, emotions) - creates balanced wisdom-emotion integration.
        """
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")

        if not jup or not moon:
            return False

        # Check if Jupiter and Moon are in conjunction
        jup_sign = get_sign(jup)
        jup_sign = get_sign(jup)
        moon_sign = get_sign(moon)

        # 1. Conjunction (Same Sign)
        if jup_sign == moon_sign:
            return True

        # 2. Trikona Relationship (1, 5, 9 houses relative to each other)
        # This covers "Both in Trikonas" concept in Nadi (Planets in same element signs aspect/connect).
        # If Jup in Aries (1), Moon in Leo (5) -> Connected.
        # Relative house must be 1, 5, or 9.

        # House of Moon from Jup
        rel_house = ((moon_sign - jup_sign) % 12) + 1
        if rel_house in [1, 5, 9]:
            return True

        # Also check reverse? If Moon is 5th from Jup, Jup is 9th from Moon.
        # So checking one way covers strict Trikona (120 deg) connection.
        # Note: Opposition (7) is NOT Trikona. Kendra (4, 10) is NOT Trikona.

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [140] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [27] (1 hits) — META: lists/logs/reports, not rule sources

## chandratreya yoga  
`_check_chandratreya(ctx)` — def line 8707–8732, dispatch line 588. DB category: Lunar; system: Atri Hora

**DB rule:** Moon in trines to Mercury and Jupiter.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Atri Hora (Lineage)', 'chapter': 'Lunar Yogas'}]

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chandratreya(self, ctx):
        """Chandratreya (Atri Hora): Moon in trines to Mercury and Jupiter."""
        planets = ctx["planets"]
        ctx["asc_sign"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        jup = planets.get("Jupiter")
        if moon is None or mer is None or jup is None:
            return False
        moon_sign = get_sign(moon)
        mer_sign = get_sign(mer)
        jup_sign = get_sign(jup)
        # Trine = 0, 4, or 8 signs apart (same element)
        moon_mer_dist = (mer_sign - moon_sign) % 12
        moon_jup_dist = (jup_sign - moon_sign) % 12
        if moon_mer_dist not in [0, 4, 8]:
            return False
        if moon_jup_dist not in [0, 4, 8]:
            return False
        return {
            "moon_sign": moon_sign,
            "mercury_trine": moon_mer_dist,
            "jupiter_trine": moon_jup_dist,
            "is_formed": True,
            "note": "Moon in trines to Mercury and Jupiter per Atri lineage.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [174] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [261] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## gurumangala yoga  
`_check_gurumangala(ctx)` — def line 8795–8812, dispatch line 594. DB category: Raja/Wisdom; system: Brihaspati Hora

**DB rule:** Conjunction of Jupiter and Mars.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Brihaspati Hora', 'chapter': 'Planetary Combinations'}]

**Strength calc present:** False; helpers: get_sign, has_mutual_aspect

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gurumangala(self, ctx):
        """Gurumangala: Jupiter+Mars conjunction or mutual aspect."""
        planets = ctx["planets"]
        jup = planets.get("Jupiter")
        mars = planets.get("Mars")
        if jup is None or mars is None:
            return False
        conjunct = get_sign(jup) == get_sign(mars)
        mutual = (
            has_mutual_aspect("Jupiter", "Mars", planets) if not conjunct else False
        )
        if not conjunct and not mutual:
            return False
        return {
            "link": "Conjunction" if conjunct else "Mutual Aspect",
            "is_formed": True,
            "note": "Guru-Mangal. Courage with wisdom. Success in ventures.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [177] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [267] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

### Dead methods in this family
- `_check_mahapurusha` lines [856]
- `_check_budha_aditya` lines [1337]
- `_check_guru_mangala` lines [1353]
- `_check_dhana_lunar` lines [4694]

---
# Batch B: Nabhasa yogas (Ashraya/Dala/Akriti/Sankhya)


## ardhachandra  
`_check_ardhachandra(ctx)` — def line 2897–2910, dispatch line 196. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy 7 consecutive houses starting from a Panaphara (2/5/8/11) or Apoklima (3/6/9/12) house. NOT starting from a Kendra (1/4/7/10).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Ardhachandra Yoga ('Half Moon') - BPHS Ch 35

**Strength calc present:** False; helpers: _check_7_consecutive_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ardhachandra(self, ctx):
        """
        Ardhachandra Yoga ('Half Moon') - BPHS Ch 35
        Formation: All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy 7 consecutive houses
        starting from a Panaphara (2nd, 5th, 8th, 11th) or Apoklima (3rd, 6th, 9th, 12th) house - NOT from a Kendra.
        Effects: The native leads or commands armies, military forces, or large groups; possesses a splendid, magnetic,
        and impressive physical appearance; naturally strong, both physically and mentally; honored and favored by kings,
        rulers, or influential authority figures; receives gifts of gems, gold, and ornaments; commands respect and
        admiration from others; has a natural leadership presence and charisma; successful in competitive or strategic endeavors.
        Context: This is one of the more favorable Akriti yogas, granting power through service rather than inheritance
        (since it starts from Panaphara/Apoklima, not Kendra).
        """
        # Rule: All planets in houses 2-8
        return self._check_7_consecutive_houses(ctx, 2)
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [32, 33] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [6] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [28] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [65] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [25] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [8] (1 hits) — LOW-MEDIUM: project notes

## chakra  
`_check_chakra(ctx)` — def line 2629–2663, dispatch line 210. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 distinct planets occupy 6 alternating houses starting from Lagna (1, 3, 5, 7, 9, 11). (Sankhya Yoga by Odds).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Chakra Yoga ('Wheel') - BPHS Ch 35

**Strength calc present:** False; helpers: get_sign, range, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chakra(self, ctx):
        """
        Chakra Yoga ('Wheel') - BPHS Ch 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE houses starting from the Lagna (Ascendant).
        The wheel (Chakra) symbolizes complete sovereignty and the cycle of creation.
        Effects: The native becomes an emperor or attains imperial-level authority; achieves the highest levels of power and command;
        wears symbols of authority (crowns, regalia, honors); has a naturally commanding and royal presence; exercises complete dominion in their sphere of influence;
        respected and revered as supreme authority; accumulates vast wealth and resources; enjoys luxury befitting royalty.
        Context: This is one of the most powerful Akriti yogas, signifying complete circular power (like a chakra/wheel) that turns in the native's favor.
        """
        # Rule: All planets in 6 alternate signs from Lagna
        # Alternate signs: 1,3,5,7,9,11 or 2,4,6,8,10,12
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_signs = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        # From Lagna sign, determine which alternate set
        lagna_sign = ctx["asc_sign"]

        # Set starting from Lagna (odd positions: Lagna, Lagna+2, Lagna+4, etc.)
        set1 = set()
        for i in range(6):
            set1.add((lagna_sign + i * 2) % 12)

        # Even positions from Lagna
        set2 = set()
        for i in range(6):
            set2.add((lagna_sign + 1 + i * 2) % 12)

        return occupied_signs.issubset(set1) or occupied_signs.issubset(set2)
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/claude.md` lines [58, 59, 103, 104, 147, 256] (24 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [93, 94, 98, 103, 232, 237] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/qwen.md` lines [55, 59, 61, 63, 71, 222] (11 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/gemini.md` lines [118, 120, 303, 316, 335, 336] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/z.ai.md` lines [145, 150, 151, 152, 216, 217] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/detabes/gemini.md` lines [161, 164, 259] (3 hits) — LOW-MEDIUM: project notes

## chapa  
`_check_chapa(ctx)` — def line 2883–2895, dispatch line 216. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 7 consecutive houses starting from the 10th house (10→11→12→1→2→3→4). Houses 5-9 remain empty.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Chapa Yoga ('Bow', also called Dhanushi Yoga) - BPHS Chapter 35

**Strength calc present:** False; helpers: _check_7_consecutive_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chapa(self, ctx):
        """
        Chapa Yoga ('Bow', also called Dhanushi Yoga) - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 10th house (houses 10-11-12-1-2-3-4).
        The bow shape symbolizes tension, hidden power, and the ability to strike from distance.
        Effects: The native tends to be a liar or speaks untruth when convenient; skilled at protecting secrets and concealing information;
        may have thieving tendencies or association with such activities; fond of wandering, especially in forests, wilderness, or isolated places;
        lacks consistent fortune or luck in early/late life; experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down; skilled in matters requiring stealth, strategy, or indirect approach.
        Context: This is a challenging yoga indicating an unconventional life path and moral flexibility, but grants survival skills and adaptability.
        """
        # Rule: All planets in 7 houses from 10th
        return self._check_7_consecutive_houses(ctx, 10)
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit_verification_report.md` lines [11, 48] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [62, 195] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [16] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [114] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [1678] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/misc/my-chart.md` lines [58] (1 hits) — LOW-MEDIUM: project notes

## chatra  
`_check_chatra(ctx)` — def line 2869–2881, dispatch line 218. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 7 consecutive houses starting from the 7th house (7→8→9→10→11→12→1). Houses 2-6 remain empty.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Chatra Yoga ('Umbrella/Parasol') - BPHS Chapter 35

**Strength calc present:** False; helpers: _check_7_consecutive_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chatra(self, ctx):
        """
        Chatra Yoga ('Umbrella/Parasol') - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 7th house (houses 7-8-9-10-11-12-1).
        The umbrella/parasol symbolizes protection, royal dignity, and shelter.
        Effects: The native is characterized by intelligence and wisdom; genuinely helpful and supportive to relatives and kinfolk;
        kind-hearted, compassionate, and nurturing; dear to kings, rulers, and persons of authority; happy at both the beginning and end of life (a rare blessing);
        blessed with longevity and good health; provides protection and shelter to others like an umbrella; enjoys a generally fortunate and blessed existence;
        respected in society as a protector or benefactor.
        Context: This is one of the most favorable Akriti yogas, indicating a life of giving, protection, and earned respect through genuine kindness.
        """
        # Rule: All planets in 7 houses from 7th
        return self._check_7_consecutive_houses(ctx, 7)
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [404, 406, 407, 411] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [17, 155] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/garga-hora.md` lines [99, 197] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/garga-hora-audit.md` lines [16, 75] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [63, 195] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [18, 137] (2 hits) — LOW-MEDIUM: project notes

## danda  
`_check_danda(ctx)` — def line 2372–2383, dispatch line 220. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy 4 consecutive houses starting from 10th house (10→11→12→1). Houses 2-9 remain empty. Named 'Staff' indicating servitude and hardship.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Danda Yoga ('Staff/Rod') - BPHS Chapter 35

**Strength calc present:** False; helpers: _check_4_continuous_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_danda(self, ctx):
        """
        Danda Yoga ('Staff/Rod') - BPHS Chapter 35
        Formation: All seven classical planets occupy four consecutive houses starting from the 10th house (houses 10-11-12-1).
        The staff symbolizes punishment, servitude, and rigidity.
        Effects: The native may experience loss of spouse and children; can become indigent or impoverished; tends to be unkind or harsh in behavior;
        alienated from or rejected by kinfolk; lives a miserable, unhappy existence; may find themselves serving mean, lowly, or unworthy people;
        lacks happiness from wife and children.
        Context: One of the challenging Akriti yogas. The staff analogy suggests one who is beaten down or must carry the burden of punishment - a rigid, difficult life path.
        """
        # Rule: All 7 planets in 4 continuous houses from 10th
        return self._check_4_continuous_houses(ctx, start_from=10)
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [69, 353] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [18] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [108] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [17] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [58] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [63] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## gada  
`_check_gada(ctx)` — def line 2813–2841, dispatch line 230. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy two successive Kendra houses (1&4, or 4&7, or 7&10, or 10&1). Concentration in two angular areas. Named after Vishnu's mace.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Gada Yoga ('Mace/Club') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** True; helpers: get_house_num_from_lagna, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gada(self, ctx):
        """
        Gada Yoga ('Mace/Club') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy two SUCCESSIVE Kendra houses (1-4, 4-7, 7-10, or 10-1).
        Named after the mace weapon of Lord Vishnu, it symbolizes power gained through effort.
        Effects: The native constantly strives to earn wealth through dedicated effort; performs sacrificial rites and religious ceremonies;
        skilled in Shastras (scriptures) and music; possessed with wealth, gold, and precious stones; accumulates resources through persistent work;
        knowledgeable in both sacred and artistic traditions; successful through determined action rather than luck.
        Context: A favorable yoga indicating earned success through effort, like wielding a mace effectively requires strength and skill.
        """
        # Rule: All planets in two adjacent Kendra houses (1-4, 4-7, 7-10, or 10-1)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Valid adjacent Kendra pairs
        valid_pairs = [{1, 4}, {4, 7}, {7, 10}, {10, 1}]

        for pair in valid_pairs:
            if occupied_houses.issubset(pair):
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 27] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [93, 94] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [124, 125] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [501] (1 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part15.md` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [23] (1 hits) — LOW-MEDIUM: project notes

## gola  
`_check_gola(ctx)` — def line 3144–3160, dispatch line 234. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly 1 sign (Rashi). 11 houses remain completely empty. This is extremely rare. Results vary based on the hosting sign's nature and planets' dignity.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native is described as strong physically but devoid of wealth, learning, and intelligence; | Gola Yoga ('Sphere/Globe') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas

**Cancellation/affliction logic lines:** `A stellium in an exalted or own sign produces vastly different results than one in a debilitated sign.`

**Strength calc present:** True; helpers: _count_occupied_signs

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gola(self, ctx):
        """
        Gola Yoga ('Sphere/Globe') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly ONE Rashi (sign/house).
        This is the rarest Sankhya yoga as it requires a massive planetary stellium in a single sign.
        Effects per BPHS and Saravali: The native is described as strong physically but devoid of wealth, learning, and intelligence;
        characterized as dirty, sorrowful, miserable, and lacking direction in life; dependent on others for support;
        short-lived or facing early hardships; devoid of relatives and social standing; lives a wandering or homeless existence.
        Alternative interpretation (with mitigating factors): If the stellium is in the 9th house with Moon full, conjunct Jupiter and Venus,
        with Mercury in Navamsha Lagna, the effects can transform to: idealistic nature, courage, long life, good health,
        success, wisdom, and intellectual power.
        Context: Effects depend heavily on which sign hosts the stellium and the dignity/strength of the planets involved.
        A stellium in an exalted or own sign produces vastly different results than one in a debilitated sign.
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 1 sign
        return self._count_occupied_signs(ctx) == 1
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [103, 104] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [130, 131] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/project_reference.md` lines [501] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [25] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [129] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/claude.md` lines [333] (1 hits) — LOW-MEDIUM: project notes

## hala  
`_check_hala(ctx)` — def line 2478–2511, dispatch line 240. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy one of three trine sets (NOT 1-5-9): either houses 2/6/10, or 3/7/11, or 4/8/12. Creates plough-like triangular distribution.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** # From BPHS: other triangular sets | Effects per BPHS and Saravali: The native tends to be gluttonous or overeats; experiences poverty or financial struggles; | Hala Yoga ('Plough') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hala(self, ctx):
        """
        Hala Yoga ('Plough') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy houses in trine sets OTHER than the primary 1-5-9 trikona.
        Possible formations: houses 2-6-10; 3-7-11; or 4-8-12.
        Named after the plough, symbolizing agricultural labor, toil, and earthly work.
        Effects per BPHS and Saravali: The native tends to be gluttonous or overeats; experiences poverty or financial struggles;
        generally miserable or unhappy disposition; agitated, restless, or anxious mind; abandoned by or separated from friends and relatives;
        works in service of others rather than being independent; life involves hard labor and toil like ploughing a field.
        Context: This is a challenging yoga indicating a life of hard work with limited rewards. The plough analogy suggests someone
        whose effort benefits others more than themselves.
        """
        # Rule: All planets in triangular houses (not 1/5/9 set)
        # Triangular could mean 2/6/10 or 3/7/11 or 4/8/12
        # From BPHS: other triangular sets
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all houses are triangular (120 degrees apart)
        # Valid sets: {2,6,10}, {3,7,11}, {4,8,12}
        valid_sets = [{2, 6, 10}, {3, 7, 11}, {4, 8, 12}]

        for valid_set in valid_sets:
            if occupied_houses.issubset(valid_set):
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [272, 274, 275, 279] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [308, 363, 382] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [110, 111] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [28] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [82] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [12] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kamala  
`_check_kamala(ctx)` — def line 2419–2432, dispatch line 258. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ALL FOUR Kendra houses (1/4/7/10). Houses 2-3, 5-6, 8-9, 11-12 remain empty. Most auspicious - complete angular occupation like a lotus with four petals.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kamala(self, ctx):
        # Rule: All 7 planets occupy the 4 Kendra houses (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        kendra_houses = KENDRA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in kendra_houses:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [308, 310, 311, 315] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [35, 36, 39, 150] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [144, 151, 154] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [139, 140, 141] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [37, 194] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [222, 232] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## kedara yoga  
`_check_kedara(ctx)` — def line 3459–3461, dispatch line 260. DB category: Nabhasa (Sankhya); system: Parashara

**DB rule:** All 7 classical planets occupy exactly 4 distinct signs (Rashis).

**DB cancellations:** ['Superseded if any Asraya, Dala, or Akriti Nabhasa yoga is present.', 'Results enhanced rather than cancelled when benefics dominate the 4 occupied signs.']

**DB strength conditions:** ['Most auspicious when the 4 occupied signs include Kendras or Trikonas.', 'Enhanced when Jupiter and Venus are among the strong planets in the formation.', 'Best results during Dashas of well-dignified planets in the stelliums.']

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- very short implementation (3 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _count_occupied_signs

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kedara(self, ctx):
        # Rule: All 7 planets in only 4 signs
        return self._count_occupied_signs(ctx) == 4
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [150, 151] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [38] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [541] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [126] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [24] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [142] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## koota  
`_check_koota(ctx)` — def line 2865–2867, dispatch line 268. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 7 consecutive houses starting from 4th house (4→5→6→7→8→9→10). Houses 11-12-1-2-3 remain empty. Associated with forts, prisons, isolation.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**FLAGS:**
- very short implementation (3 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_7_consecutive_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_koota(self, ctx):
        # Rule: All planets in 7 houses from 4th
        return self._check_7_consecutive_houses(ctx, 4)
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [163, 195] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [42] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [112] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/vivah_researches/matchmaking_defaults.md` lines [29] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/master.md` lines [871] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/qwen.md` lines [67] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## kuta yoga  
`_check_nabhasa_akriti('kuta yoga', ctx)` — def line 1000–1041, dispatch line 274. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 planets in houses 4 to 10 continuously.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [45] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/vivah_researches/qwen.md` lines [606] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [27] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## maala  
`_check_maala(ctx)` — def line 5725–5755, dispatch line 280. DB category: Nabhasa; system: Parashara

**DB rule:** Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 3+ Kendras (1/4/7/10) AND NO natural malefics (Sun/Mars/Saturn) in Kendras. Opposite of Sarpa - benefic dominance in angles.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_maala(self, ctx):
        """
        Maala Yoga - Nabhasa Dala Yoga opposite to Sarpa
        Rule: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 3+ Kendras (1/4/7/10)
              AND NO natural malefics (Sun/Mars/Saturn) in Kendras.
        """
        kendras = KENDRA_HOUSES

        # Count benefics in Kendras
        benefics_in_kendras = 0
        for p in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if house in kendras:
                    benefics_in_kendras += 1

        # Check if malefics are in Kendras
        malefics_in_kendras = False
        for p in ["Sun", "Mars", "Saturn"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if house in kendras:
                    malefics_in_kendras = True
                    break

        # Need at least 3 benefics in Kendras and no malefics in Kendras
        return benefics_in_kendras >= 3 and not malefics_in_kendras
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [313, 314, 363] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [48] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [51] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/bphs-audit.md` lines [65] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit_verification_report.md` lines [13] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [55] (1 hits) — LOW-MEDIUM: project notes

## musala  
`_check_musala(ctx)` — def line 2538–2550, dispatch line 294. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY fixed signs (Taurus/Leo/Scorpio/Aquarius). No planets in movable or dual signs. Indicates honor, wisdom, steadfastness, lasting achievement.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_musala(self, ctx):
        # Rule: All 7 planets in Fixed signs (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        fixed_signs = FIXED_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in fixed_signs:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [176, 178, 179, 183] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [190, 191] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [187, 358] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [55] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [161] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [38] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## nala  
`_check_nala(ctx)` — def line 2405–2417, dispatch line 296. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY dual signs (Gemini/Virgo/Sagittarius/Pisces). No planets in movable or fixed signs. Indicates skill, adaptability, duality, and accumulation.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nala(self, ctx):
        # Rule: All 7 planets in Dual signs (2, 5, 8, 11)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        dual_signs = DUAL_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in dual_signs:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [188, 190, 191, 195] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [192, 193] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [59, 116] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [187, 188] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [56] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [162] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## nauka  
`_check_nauka(ctx)` — def line 2861–2863, dispatch line 298. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 7 consecutive houses starting from Lagna (1→2→3→4→5→6→7). Houses 8-12 remain empty. Livelihood connected to water or navigation.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**FLAGS:**
- very short implementation (3 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_7_consecutive_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nauka(self, ctx):
        # Rule: All planets in houses 1-7 (from Lagna)
        return self._check_7_consecutive_houses(ctx, 1)
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [380, 382, 383] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [194, 195] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part15.md` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [57] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [111] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [18] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## pasha yoga  
`_check_pasha(ctx)` — def line 3463–3475, dispatch line 306. DB category: Nabhasa (Sankhya); system: Parashara

**DB rule:** All 7 classical planets occupy exactly 5 distinct signs (Rashis). 7 houses remain empty. Named 'Noose,' indicating themes of attachment, skill, and potential entanglement.

**DB cancellations:** ['Superseded if any Asraya, Dala, or Akriti Nabhasa yoga is present.', "Negative 'bondage' effects reduced when benefics are strong and unafflicted."]

**DB strength conditions:** ['Positive effects (wealth, skill) dominate when Jupiter/Venus are well-placed.', 'Negative effects (entanglement) stronger when Saturn/Mars/Rahu dominate.', 'Context of the 5 occupied signs (benefic vs malefic ruled) affects interpretation.']

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native experiences poverty and destitution; may engage in sinful or unethical acts; | Pasha Yoga ('Noose') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: _count_occupied_signs

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_pasha(self, ctx):
        """
        Pasha Yoga ('Noose') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly five signs (Rashis).
        Named after the noose weapon of Lord Shiva, symbolizing binding, restriction, and control.
        Effects per BPHS and Saravali: The native experiences poverty and destitution; may engage in sinful or unethical acts;
        tends to be cruel or harsh in behavior; may be a habitual thief or involved in stealing;
        faces imprisonment or bondage; has a quarrelsome or contentious nature; may be involved in binding contracts or agreements;
        experiences restriction and limitation in life; may face legal entanglements.
        Context: This is one of the challenging Akriti yogas, indicating a life of constraint and moral challenges.
        """
        # Rule: All 7 planets in only 5 signs
        return self._count_occupied_signs(ctx) == 5
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [42, 117, 186, 235, 360] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/qwen.md` lines [32, 45, 50, 82] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [210, 211] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [61] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [25] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [143] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajju  
`_check_rajju(ctx)` — def line 2513–2536, dispatch line 308. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY movable signs (Aries/Cancer/Libra/Capricorn). No planets in fixed or dual signs. Indicates wandering, travel, foreign connections.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native is dynamic and energetic; moves frequently or travels extensively; | Rajju Yoga ('Cord/Rope') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_rajju(self, ctx):
        """
        Rajju Yoga ('Cord/Rope') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Movable signs (Aries, Cancer, Libra, Capricorn).
        Named after the cord/rope, symbolizing movement, flexibility, and dynamic action.
        Effects per BPHS and Saravali: The native is dynamic and energetic; moves frequently or travels extensively;
        adapts easily to new environments and situations; has a flexible and versatile nature;
        undertakes many journeys or changes residences often; may be involved in transportation or travel-related activities;
        possesses leadership qualities suitable for pioneering ventures; has the ability to initiate new projects;
        experiences life changes and transitions frequently; may have a restless or wandering disposition.
        Context: This yoga indicates a life of movement and change, with the native being adaptable and suited for new beginnings.
        """
        # Rule: All 7 planets in Movable signs (0, 3, 6, 9)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        movable_signs = MOVABLE_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in movable_signs:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [164, 166, 167, 171] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/grok.md` lines [13, 57, 114] (3 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 27] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [227, 228] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [62] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [160] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## sakata  
`_check_nabhasa_akriti('sakata', ctx)` — def line 1000–1041, dispatch line 312. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY the 1st and 7th houses. Houses 2-6 and 8-12 remain empty. Creates cart-like burden distribution. Different from Moon-Jupiter Sakata.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [240, 241, 242, 243, 244] (5 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/grok.md` lines [36, 124, 126, 144] (4 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [553, 555] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [14, 131] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [47, 97] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [77] (1 hits) — LOW-MEDIUM: project notes

## samudra  
`_check_samudra(ctx)` — def line 2912–2941, dispatch line 314. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 distinct planets occupy 6 alternating houses starting from 2nd (2, 4, 6, 8, 10, 12). (Sankhya Yoga by Evens).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native is wealthy and prosperous; possesses vast resources like an ocean; | Samudra Yoga ('Ocean') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_sign, range, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_samudra(self, ctx):
        """
        Samudra Yoga ('Ocean') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE signs starting from the 2nd house (signs 2, 4, 6, 8, 10, 12 from Lagna).
        Named after the ocean, symbolizing vastness, depth, and fluidity.
        Effects per BPHS and Saravali: The native is wealthy and prosperous; possesses vast resources like an ocean;
        has deep knowledge and wisdom; emotionally stable and mature;
        adapts well to changing circumstances; has a fluid, flexible nature;
        enjoys material abundance and comfort; may be involved in water-related activities or businesses;
        has a calming, soothing presence; may be involved in healing or therapeutic activities;
        possesses intuitive abilities; experiences life's ups and downs like ocean waves but remains stable.
        Context: This yoga indicates vast resources and adaptability, like the ocean that encompasses everything and remains constant despite surface changes.
        """
        # Rule: All planets in 6 alternate signs from 2nd house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Alternate signs from 2nd: 2, 4, 6, 8, 10, 12 (houses)
        second_sign = (ctx["asc_sign"] + 1) % 12
        valid_signs = set()
        for _i in range(6):
            valid_signs.add((second_sign + _i * 2) % 12)

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in valid_signs:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [65] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [119] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/occult.md` lines [150] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/z.md` lines [83] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [361] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/master.md` lines [903] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## sara  
`_check_sara(ctx)` — def line 2972–2989, dispatch line 316. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 4 consecutive houses starting from 4th house (4→5→6→7). Houses 1-2-3 and 8-12 remain empty. Associated with animals, hunting, and livelihood through creatures.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native has a structured and organized life; builds solid foundations for success; | Sara Yoga ('Arrow Shaft') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: _check_4_continuous_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sara(self, ctx):
        """
        Sara Yoga ('Arrow Shaft') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 4th house (houses 4-5-6-7).
        Named after the arrow shaft, symbolizing support, structure, and connection between elements.
        Effects per BPHS and Saravali: The native has a structured and organized life; builds solid foundations for success;
        connects different aspects of life effectively; may be involved in construction, architecture, or structural work;
        provides support to others like an arrow shaft supports the arrowhead;
        has a methodical and systematic approach to tasks;
        builds bridges between different areas of knowledge or society;
        may be involved in education, counseling, or mediation;
        has a stabilizing influence on surroundings;
        creates lasting and meaningful connections;
        may have skills in crafts, manufacturing, or technical fields.
        Context: This yoga indicates structural support and connection abilities.
        """
        # Rule: All planets in 4 signs starting from 4th house
        return self._check_4_continuous_houses(ctx, start_from=4)
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/claude.md` lines [123, 127, 130, 314, 361] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [186, 249, 361] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/occults/z.md` lines [238, 301] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [66] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/occult.md` lines [669] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [46] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## sarpa  
`_check_nabhasa_dala('sarpa', ctx)` — def line 955–998, dispatch line 320. DB category: Nabhasa; system: Parashara

**DB rule:** Natural MALEFICS (Sun/Mars/Saturn, optionally Rahu/Ketu) in 3+ Kendras (1/4/7/10) AND NO natural benefics (Jupiter/Venus/Mercury/Moon) in Kendras. Opposite of Maala - malefic dominance.

**DB cancellations:** ['Affliction/dosha tends to be mitigated when strong benefics aspect/conjoin the afflicted factors, when the Lagna/Lagna lord and Moon are strong, and when strong auspicious yogas coexist and dominate the chart.', 'Even when present, timing and intensity depend on daśā activation; outside the relevant daśās, the indications may remain latent or mild.']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Nabhasa Dala Yogas (BPHS Ch 35):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_dala(self, name, ctx):
        """
        Nabhasa Dala Yogas (BPHS Ch 35):
        - Mala (Garland): ONLY natural benefics (Jupiter, Venus, Mercury, waxing Moon)
          occupy the Kendra houses (1, 4, 7, 10). No natural malefics in Kendras.
        - Sarpa (Serpent): ONLY natural malefics (Sun, Mars, Saturn, Rahu, Ketu)
          occupy the Kendra houses. No natural benefics in Kendras.
        """
        kendras = KENDRA_HOUSES
        benefics_in_kendra = []
        malefics_in_kendra = []

        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            if p in ["Rahu", "Ketu"]:
                continue  # Nodes handled separately for Sarpa
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in kendras:
                if p in NATURAL_BENEFICS:
                    benefics_in_kendra.append(p)
                if p in NATURAL_MALEFICS:
                    malefics_in_kendra.append(p)

        # Check Rahu/Ketu in Kendras for Sarpa
        for node in ["Rahu", "Ketu"]:
            if node in ctx["planets"]:
                s = get_sign(ctx["planets"][node])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in kendras:
                    malefics_in_kendra.append(node)

        n_lower = name.lower()

        # Mala: Benefics in Kendras AND no malefics in Kendras
        if "mala" in n_lower:
            return len(benefics_in_kendra) > 0 and len(malefics_in_kendra) == 0

        # Sarpa: Malefics in Kendras AND no benefics in Kendras
        if "sarpa" in n_lower:
            return len(malefics_in_kendra) > 0 and len(benefics_in_kendra) == 0

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [56, 60, 61, 63, 123, 313] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [207, 212, 214, 215, 219] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [90, 131, 132, 253, 254] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [7, 49, 50] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/bphs.md` lines [54, 56] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-deepseek.md` lines [138, 163] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## shakti  
`_check_shakti(ctx)` — def line 2355–2370, dispatch line 326. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 4 consecutive houses starting from 7th house (7→8→9→10). Houses 1-6 and 11-12 remain empty. Paradoxically named 'Power' but indicates unsuccessful endeavors.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native possesses exceptional strength and power; has commanding presence and authority; | Shakti Yoga ('Power/Energy') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** True; helpers: _check_4_continuous_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shakti(self, ctx):
        """
        Shakti Yoga ('Power/Energy') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 7th house (houses 7-8-9-10).
        Named after the divine feminine energy/power of the cosmos.
        Effects per BPHS and Saravali: The native possesses exceptional strength and power; has commanding presence and authority;
        exercises control over others; may hold positions of power or leadership;
        has the ability to influence and dominate situations; may be involved in governance or administration;
        possesses executive abilities and decision-making power;
        capable of implementing changes and reforms; may have martial or warrior-like qualities;
        exercises protective power over subordinates or followers.
        Context: This yoga indicates concentrated power in the relationship/otherness sector (7th house),
        suggesting power through partnerships or over others.
        """
        # Rule: All 7 planets in 4 continuous houses from 7th
        return self._check_4_continuous_houses(ctx, start_from=7)
```
</details>

**tests/ hints:**
- `tests/data/reports/researchs/grok.md` lines [3, 68, 143, 270, 320, 327] (7 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [356, 358, 359, 363] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part8.md` lines [64, 66] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [71, 72] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [107, 333] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/qwen-research.md` lines [40, 391] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## shoola yoga (arishta)  
`_check_shoola_arishta(ctx)` — def line 3187–3207, dispatch line 332. DB category: Nabhasa; system: Parashara

**DB rule:** Malefics in 6th, 8th, and 12th houses. 'Thorn' - indicates adversity and resilience.

**DB cancellations:** ['Affliction/dosha tends to be mitigated when strong benefics aspect/conjoin the afflicted factors, when the Lagna/Lagna lord and Moon are strong, and when strong auspicious yogas coexist and dominate the chart.', 'Even when present, timing and intensity depend on daśā activation; outside the relevant daśās, the indications may remain latent or mild.']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Strength calc present:** False; helpers: get_planet_in_house

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shoola_arishta(self, ctx):
        """
        Shoola Yoga (Arishta)
        Formation: Malefics in 6th, 8th, and 12th houses.
        """
        # Houses 6, 8, 12 must contain at least one Malefic
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

        for h in [6, 8, 12]:
            house_planets = get_planet_in_house(h, ctx["asc_sign"], ctx["planets"])
            # Check if any planet in house is a Malefic
            has_malefic = False
            for p in house_planets:
                if p in malefics:
                    has_malefic = True
                    break
            if not has_malefic:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/claude.md` lines [43, 44, 88, 89, 116, 117] (15 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [78, 79, 117, 118, 274, 333] (9 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [275, 276, 277] (3 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md` lines [24, 40] (2 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved.1` lines [24, 40] (2 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved` lines [24, 43] (2 hits) — LOW-MEDIUM: project notes

## shoola yoga (nabhasa)  
`_check_nabhasa_akriti('shoola yoga (nabhasa)', ctx)` — def line 1000–1041, dispatch line 334. DB category: Nabhasa (Sankhya); system: Parashara

**DB rule:** All 7 classical planets occupy exactly 3 distinct signs (Rashis). 9 houses remain empty. Named after Lord Shiva's trident, indicating both challenging and transformative energy.

**DB cancellations:** ['Superseded if any Asraya, Dala, or Akriti Nabhasa yoga is present.', 'Effects reduced when benefic planets are strong in the occupied signs.']

**DB strength conditions:** ['More challenging when malefics (Mars, Saturn, Sun) dominate the 3 occupied signs.', 'Moderated when natural benefics are well-placed within the stelliums.', 'Transformative potential increased if Jupiter is strong and unafflicted.']

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/claude.md` lines [43, 44, 88, 89, 116, 117] (15 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [78, 79, 117, 118, 274, 333] (9 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [275, 276, 277] (3 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md` lines [24, 40] (2 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved.1` lines [24, 40] (2 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved` lines [24, 43] (2 hits) — LOW-MEDIUM: project notes

## sringataka  
`_check_sringataka(ctx)` — def line 2943–2970, dispatch line 340. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY houses 1, 5, and 9 (Dharma Trikona). Houses 2-4, 6-8, 10-12 remain empty. Creates triangular concentration in dharmic houses.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native is focused and goal-oriented; has clear direction in life; | Sringataka Yoga ('Arrow') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sringataka(self, ctx):
        """
        Sringataka Yoga ('Arrow') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Trikona houses only (1, 5, 9).
        Named after the arrow, symbolizing direction, aim, and focused energy.
        Effects per BPHS and Saravali: The native is focused and goal-oriented; has clear direction in life;
        possesses spiritual and intellectual inclinations; gains through righteous means;
        enjoys happiness from children and creative pursuits; may have religious or spiritual inclinations;
        experiences good fortune and luck; has a philosophical bent of mind;
        may be involved in teaching, counseling, or guiding others;
        tends to achieve success through dharma/righteousness;
        has a natural ability to hit targets or achieve objectives;
        may be involved in archery, sports, or precision activities.
        Context: This yoga indicates focused energy directed toward spiritual and intellectual pursuits.
        """
        # Rule: All planets in Trikona houses (1, 5, 9) only
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        trikona_houses = TRIKONA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in trikona_houses:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [78] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [25] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [220] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [87] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/implemented_keywords.txt` lines [70] (1 hits) — META: lists/logs/reports, not rule sources

## subha yoga  
`_check_subha(ctx)` — def line 1540–1557, dispatch line 342. DB category: Nabhasa/Other; system: Parashara

**DB rule:** Natural Benefics occupy Lagna (1st) AND 2nd House AND 12th House.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Subha Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: _has_benefic_in_house

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_subha(self, ctx):
        """
        Subha Yoga - BPHS Ch 36
        Formation: Lagna (1st) hemmed in or occupied by Natural Benefics.
        Rule Strictness: Requires Benefics in 1st, 2nd, AND 12th.
        Refined Rule: (Benefic in 1) OR (Benefics in 2 AND 12 - Kartikari).
        Wait, JSON Rule says: "Lagna (1st) hemmed in or occupied... in the 1st, 2nd, AND 12th houses."
        This phrasing "occupied... in 1, 2, AND 12" implies ALL THREE.
        Let's stick to the stricter interpretation if the previous was too loose, or allow (1 + (2 & 12)).
        Actually, standard Subha/Asubha usually relates to the Lagna itself.
        If the rule says "Occupied by Benefics in 1, 2, and 12", it means 3 houses.
        """
        # Strict Check: Benefics in 1 AND 2 AND 12.
        has_1 = self._has_benefic_in_house(1, ctx)
        has_2 = self._has_benefic_in_house(2, ctx)
        has_12 = self._has_benefic_in_house(12, ctx)

        return has_1 and has_2 and has_12
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [27, 30, 113, 184, 227, 264] (10 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [105, 114, 116, 117, 118, 125] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [137, 138, 139] (3 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/data/extracted_yogas_info.txt` lines [79] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [205] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [688] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## vajra  
`_check_vajra(ctx)` — def line 2434–2476, dispatch line 350. DB category: Nabhasa; system: Parashara

**DB rule:** Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 1st & 7th houses AND natural MALEFICS (Sun/Mars/Saturn) in 4th & 10th houses. Cross pattern with benefics on horizontal, malefics on vertical axis.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Vajra Yoga ('Thunderbolt/Diamond') - BPHS Ch 35

**Strength calc present:** True; helpers: get_house_num_from_lagna, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vajra(self, ctx):
        """
        Vajra Yoga ('Thunderbolt/Diamond') - BPHS Ch 35
        Formation: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 1st and 7th houses AND Natural MALEFICS (Sun/Mars/Saturn) in 4th and 10th houses.
        Named after the thunderbolt/diamond, symbolizing indestructibility, strength, and spiritual power.
        Effects: The native possesses exceptional strength and resilience; has an unbreakable will and determination;
        achieves success through persistence and endurance; has a commanding presence and authority;
        gains through hard work and sustained effort; may be involved in construction, engineering, or structural work;
        has the ability to withstand challenges and obstacles;
        may be associated with weapons, tools, or instruments of power;
        possesses executive abilities and decision-making power;
        may have a transformative impact on others or society.
        Context: This yoga indicates concentrated power and strength like the thunderbolt of Indra or the diamond's indestructibility.
        """
        # Rule: Benefics in 1st and 7th houses; Malefics in 4th and 10th houses
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]
        malefics = NATURAL_MALEFICS_WITHOUT_NODES

        # Check benefics in 1 and 7
        benefic_houses = set()
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                benefic_houses.add(h)

        # Must have benefics in BOTH 1 and 7
        if not ({1, 7}.issubset(benefic_houses)):
            return False

        # Check malefics in 4 and 10
        malefic_houses = set()
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                malefic_houses.add(h)

        # Must have malefics in BOTH 4 and 10
        if not ({4, 10}.issubset(malefic_houses)):
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [284, 286, 287, 288, 291, 298] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [144, 148, 153, 154, 316] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [221, 298, 304, 363, 382] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [310, 311, 312, 313] (4 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [83, 84, 195] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [135, 197] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## vajra yoga (parashara)  
`_check_nabhasa_akriti('vajra yoga (parashara)', ctx)` — def line 1000–1041, dispatch line 352. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** Benefics in 1/7, Malefics in 4/10.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [284, 286, 287, 288, 291, 298] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [144, 148, 153, 154, 316] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [221, 298, 304, 363, 382] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [310, 311, 312, 313] (4 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [83, 84, 195] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [135, 197] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## vapi  
`_check_vapi(ctx)` — def line 2599–2627, dispatch line 354. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy either all FOUR Panapharas (2/5/8/11) OR all FOUR Apoklimas (3/6/9/12). Kendras remain empty. Well-like accumulation pattern.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native may be involved in water-related activities or businesses; | Vapi Yoga ('Well/Pond') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vapi(self, ctx):
        """
        Vapi Yoga ('Well/Pond') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Panaphara (2nd, 5th, 8th, 11th)
        or Apoklima (3rd, 6th, 9th, 12th) houses, NOT in Kendras (1st, 4th, 7th, 10th).
        Named after the well/pond, symbolizing depth, nourishment, and hidden resources.
        Effects per BPHS and Saravali: The native may be involved in water-related activities or businesses;
        has access to hidden or deep resources; may work in wells, ponds, irrigation, or water management;
        possesses deep knowledge or understanding; may be involved in excavation or digging activities;
        has a nurturing and supportive nature; may be involved in healing or therapeutic activities;
        gains through service to others; may have connections with rural or agricultural communities;
        experiences gradual but steady progress in life.
        Context: This yoga indicates access to deep, hidden resources like a well provides water from underground sources.
        """
        # Rule: All planets in Panapharas (2,5,8,11) or Apoklimas (3,6,9,12), none in Kendras
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        panapharas = PANAPARA_HOUSES
        apoklimas = [3, 6, 9, 12]
        valid_houses = panapharas + apoklimas

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [316, 317, 318] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [85] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [99] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [16] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [137] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [54] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## veena yoga  
`_check_nabhasa_akriti('veena yoga', ctx)` — def line 1000–1041, dispatch line 358. DB category: Nabhasa (Sankhya); system: Parashara

**DB rule:** All 7 classical planets occupy exactly 7 distinct signs (Rashis).

**DB cancellations:** ['Superseded if any Asraya, Dala, or Akriti Nabhasa yoga is present.', 'Effects enhanced rather than cancelled when planets are in good dignity.']

**DB strength conditions:** ['Most auspicious when all 7 planets are in good dignity (own/exalted/moolatrikona).', 'Artistic talents enhanced when Venus is particularly strong.', 'Leadership abilities strengthened when Sun/Jupiter are well-placed.']

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [68, 326] (2 hits) — LOW-MEDIUM: project notes
- `tests/project_reference.md` lines [501] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [87] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [123] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [27] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [144] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## vihaga  
`_check_vihaga(ctx)` — def line 2786–2811, dispatch line 364. DB category: Nabhasa; system: Parashara

**DB rule:** All 7 classical planets occupy ONLY the 4th and 10th houses. Houses 1-3, 5-9, 11-12 remain empty. Creates bird-like restless distribution on the vertical axis.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native may be a sinner or engage in wrongful acts; may have thieving tendencies or association with theft; | Vihaga Yoga ('Bird') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vihaga(self, ctx):
        """
        Vihaga Yoga ('Bird') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy only the 4th and 10th houses.
        Named after the bird, symbolizing flight, freedom, and the ability to soar above earthly concerns.
        Effects per BPHS and Saravali: The native may be a sinner or engage in wrongful acts; may have thieving tendencies or association with theft;
        tends to wander or travel frequently; may be involved in forest, wilderness, or isolated environments;
        lacks consistent fortune or luck in early and later life portions;
        experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down;
        skilled in matters requiring stealth, strategy, or indirect approach;
        may have a restless or wandering disposition.
        Context: This yoga indicates an unconventional life path with moral flexibility but grants survival skills and adaptability.
        """
        # Rule: All 7 planets in 4th and 10th houses only (bird in flight)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in [4, 10]:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [260, 262, 263, 264, 267] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [330, 331] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [90] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [72] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [11] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [132] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## yava  
`_check_yava(ctx)` — def line 2552–2597, dispatch line 370. DB category: Nabhasa; system: Parashara

**DB rule:** Natural MALEFICS (Sun/Mars/Saturn) in 1st & 7th houses AND natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 4th & 10th houses. Reverse of Vajra - malefics horizontal, benefics vertical.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native experiences moderate prosperity and basic sustenance; | Yava Yoga ('Barley Grain') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_yava(self, ctx):
        """
        Yava Yoga ('Barley Grain') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: Natural Malefic planets (Sun/Mars/Saturn) occupy the 1st and 7th houses,
        while Natural Benefic planets (Jupiter/Venus/Mercury) occupy the 4th and 10th houses.
        Named after barley grain, symbolizing sustenance, nourishment, and basic needs.
        Effects per BPHS and Saravali: The native experiences moderate prosperity and basic sustenance;
        gains through agricultural or food-related activities;
        may be involved in farming, food production, or nutrition;
        has a practical and grounded approach to life;
        achieves success through simple, honest means;
        may have connections with rural communities or agricultural societies;
        gains through service to others in basic needs;
        experiences steady but not spectacular progress;
        blessed with basic necessities and simple comforts;
        may be involved in health, nutrition, or wellness fields.
        Context: This is the opposite of Vajra Yoga - instead of concentrated power, it indicates basic sustenance and practical living.
        """
        # Rule: Malefics in 1st and 7th; Benefics in 4th and 10th
        # This is opposite of Vajra
        malefics = ["Sun", "Mars", "Saturn"]
        benefics = ["Jupiter", "Venus", "Mercury"]

        # Check malefics in 1 and 7
        malefic_houses = set()
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                malefic_houses.add(h)

        if not ({1, 7}.issubset(malefic_houses)):
            return False

        # Check benefics in 4 and 10
        benefic_houses = set()
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                benefic_houses.add(h)

        if not ({4, 10}.issubset(benefic_houses)):
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [288, 291, 296, 298, 299, 300] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [303, 363, 382] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [345, 346, 347] (3 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [678, 684] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [93] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [90] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## yuga yoga  
`_check_yuga(ctx)` — def line 3162–3181, dispatch line 372. DB category: Nabhasa (Sankhya); system: Parashara

**DB rule:** All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly 2 distinct signs (Rashis). 10 houses remain empty. Creates extreme planetary concentration in two areas of life.

**DB cancellations:** ['Superseded if any Asraya, Dala, or Akriti Nabhasa yoga is also present.', 'Effects mitigated if both occupied signs are benefic signs with well-dignified planets.']

**DB strength conditions:** ['Less malefic if the 2 occupied signs are ruled by benefics (Jupiter, Venus).', 'Dignity of planets within the stelliums significantly modifies outcomes.', 'Results manifest primarily during Dashas of the planets forming the concentration.']

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native experiences life in duality and cycles; | Yuga Yoga ('Age/Era') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas

**Strength calc present:** False; helpers: _count_occupied_signs

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_yuga(self, ctx):
        """
        Yuga Yoga ('Age/Era') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly TWO Rashis (signs/houses).
        Named after the cosmic ages (Yugas), symbolizing duality, balance, and cyclical time.
        Effects per BPHS and Saravali: The native experiences life in duality and cycles;
        may have contrasting characteristics or behaviors;
        gains through partnerships or dualistic approaches;
        experiences both highs and lows in life;
        has the ability to balance opposing forces;
        may be involved in activities related to time, cycles, or duality;
        gains through cooperation with others;
        experiences life's dual nature (pleasure/pain, gain/loss, etc.);
        may have a balanced perspective on life's opposites;
        blessed with the wisdom to navigate through different phases of life.
        Context: This yoga represents the duality of existence - like the cosmic Yugas that come in pairs (e.g., Dvapara-Yuga and Treta-Yuga).
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 2 signs
        return self._count_occupied_signs(ctx) == 2
```
</details>

**tests/ hints:**
- `tests/docs/sources/occults/detabes/gemini.md` lines [67, 137, 141, 250, 251] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/gemini.md` lines [79, 121, 235, 238, 241] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/master.md` lines [101, 468, 472, 858, 861] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/project_reference.md` lines [292, 294, 300] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/occult.md` lines [137, 138, 362] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/grok.md` lines [25, 41, 66] (3 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## yupa  
`_check_yupa(ctx)` — def line 2335–2353, dispatch line 374. DB category: Nabhasa (Akriti); system: Parashara

**DB rule:** All 7 classical planets occupy 4 consecutive houses starting from Lagna (1→2→3→4). Houses 5-12 remain empty. Associated with Vedic rituals, sacrifices, spiritual knowledge.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '35'}]

**Citations in code:** Effects per BPHS and Saravali: The native is deeply spiritual and devoted to rituals; | Yupa Yoga ('Sacred Post/Sacrificial Stake') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas

**Strength calc present:** False; helpers: _check_4_continuous_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_yupa(self, ctx):
        """
        Yupa Yoga ('Sacred Post/Sacrificial Stake') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the Lagna (houses 1-2-3-4).
        Named after the sacred post used in Vedic sacrifices, symbolizing sacrifice, ritual, and spiritual dedication.
        Effects per BPHS and Saravali: The native is deeply spiritual and devoted to rituals;
        performs religious ceremonies and sacrifices;
        may be involved in priesthood or religious services;
        gains through spiritual or religious activities;
        has a sacrificial nature and willingness to give up personal comforts for higher purposes;
        may be involved in healing or therapeutic activities;
        experiences spiritual transformation through challenges;
        blessed with spiritual protection and guidance;
        may have connections with sacred sites or pilgrimage places;
        gains through service to the divine or spiritual community.
        Context: This yoga indicates spiritual dedication and sacrifice - like the sacred post that holds the ritual together.
        """
        # Rule: All 7 planets in 4 continuous houses from Lagna (1-2-3-4)
        return self._check_4_continuous_houses(ctx, start_from=1)
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [352, 353] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [95] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [105] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [17] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [55] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [63] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kamala yoga (saunaka)  
`_check_nabhasa_akriti('kamala yoga (saunaka)', ctx)` — def line 1000–1041, dispatch line 628. DB category: Nabhasa; system: Saunaka Hora

**DB rule:** Mixed arrangement of benefics and malefics distributed across all four Kendras (1, 4, 7, 10).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Brihat Saunaka Hora', 'chapter': 'Nabhasa'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [308, 310, 311, 315] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [35, 36, 39, 150] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [144, 151, 154] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [139, 140, 141] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [37, 194] (2 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [222, 232] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## vajra yoga (saunaka)  
`_check_nabhasa_akriti('vajra yoga (saunaka)', ctx)` — def line 1000–1041, dispatch line 630. DB category: Nabhasa; system: Saunaka Hora

**DB rule:** All Benefics in 1st and 7th houses; All Malefics in 4th and 10th houses.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Brihat Saunaka Hora', 'chapter': 'Nabhasa'}]

**FLAGS:**
- method _check_nabhasa_akriti shared by 7 different yoga names: kuta yoga, sakata, shoola yoga (nabhasa), vajra yoga (parashara), veena yoga, kamala yoga (saunaka), vajra yoga (saunaka)

**Strength calc present:** False; helpers: _get_occupied_houses

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [284, 286, 287, 288, 291, 298] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [144, 148, 153, 154, 316] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [221, 298, 304, 363, 382] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [310, 311, 312, 313] (4 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [83, 84, 195] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [135, 197] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

### Dead methods in this family
- `_check_nabhasa_sankhya` lines [899]
- `_check_nabhasa_ashraya` lines [937]
- `_check_vallaki` lines [2991]
- `_check_soola` lines [3183]

---
# Batch C: Raja yogas (Parashari, Viparita, Jaimini, Argala, Neechabhanga)


## brahma (trimurti)  
`_check_brahma_trimurti(ctx)` — def line 3004–3032, dispatch line 206. DB category: Raja; system: Parashara

**DB rule:** Natural Benefics (Jup/Ven/Mer/Moon) occupy 4th, 10th, and 11th houses from the Lagna Lord.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Citations in code:** Brahma (Trimurti) Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_lord, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brahma_trimurti(self, ctx):
        """
        Brahma (Trimurti) Yoga - BPHS Ch 36
        Formation: Natural Benefic planets (Jupiter, Venus, Mercury, strong Moon) must occupy the 4th, 10th, and 11th houses
        counted from the Lagna Lord.
        Effects: The native earns through knowledge and wisdom; is highly respected by learned people; is long-lived and charitable;
        possesses creative power; enjoys good health and wealth.
        Context: Activates the creative/creation aspect (Brahma) relative to the self (Lagna Lord).
        """
        # Rule: Benefics in 4th/10th/11th from Lagna Lord
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        l1_sign = get_sign(ctx["planets"][l1])
        target_houses = [4, 10, 11]

        for h in target_houses:
            target_sign = (l1_sign + h - 1) % 12
            has_benefic = False
            for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
                if b in ctx["planets"]:
                    if get_sign(ctx["planets"][b]) == target_sign:
                        has_benefic = True
                        break
            if not has_benefic:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [75, 77, 78, 79, 80, 81] (13 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/claude.md` lines [37, 41, 82, 86, 114, 123] (12 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [72, 76, 124, 206, 327, 331] (8 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [10, 49, 50, 51, 52, 117] (7 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [11, 33, 91, 208] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [35, 37, 71, 78] (4 hits) — MEDIUM-LOW: prior AI audit; leads only

## dharma-karmadhipati  
`_check_dharma_karmadhipati(ctx)` — def line 2030–2093, dispatch line 226. DB category: Raja Yoga; system: Parashara

**DB rule:** 9th lord and 10th lord connected through: Conjunction (best in 10th), mutual aspect, house exchange, or mutual Kendra/Trikona placement. Strongest Raja Yoga - unites fortune with action.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '41'}]

**Citations in code:** Dharma-Karmadhipati Yoga - BPHS

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_lord, get_house_num_from_lagna, get_sign, has_mutual_aspect, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dharma_karmadhipati(self, ctx):
        """
        Dharma-Karmadhipati Yoga - BPHS
        Formation: 9th lord and 10th lord connected through:
        Conjunction (best in 10th), mutual aspect, house exchange, or mutual Kendra/Trikona placement.
        Effects: Highly auspicious for success, financial prosperity, and fame;
        inclination towards righteous actions; clear sense of purpose and destiny;
        ability to fulfill duties even in challenges; recognition for work;
        potential for high government positions; clear life direction; professional success;
        capacity for positive world impact; profound wisdom; spiritual growth; harmonious relationships.
        Context: This is one of the strongest Raja Yogas - unites Bhagya (fortune/luck) with Karma (action/work) -
        the perfect alignment of destiny and effort.
        """
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False

        # If same planet (e.g. Saturn for Taurus/Libra), it is a Yoga (Raja Yoga Karaka)
        if l9 == l10:
            return True

        # OR Conjunction
        if is_conjunct(l9, l10, ctx["planets"]):
            return True

        # OR Mutual Aspect (7th house mainly or special mutual)
        if has_mutual_aspect(l9, l10, ctx["planets"]):
            return True

        # Get longitudes first
        l9_lon = ctx["planets"].get(l9)
        l10_lon = ctx["planets"].get(l10)

        # OR Exchange (Parivartana)
        # L9 in Sign of L10 AND L10 in Sign of L9
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            # Find lords of these signs
            from astrology.utils import SIGN_LORDS

            lord_s9 = SIGN_LORDS[s9] if s9 < 12 else None
            lord_s10 = SIGN_LORDS[s10] if s10 < 12 else None

            # If L9 is in L10's sign (lord_s9 == l10) AND L10 is in L9's sign (lord_s10 == l9)
            if lord_s9 == l10 and lord_s10 == l9:
                return True

        # OR Mutual Kendra/Trikona placement
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            h9 = get_house_num_from_lagna(s9, ctx["asc_sign"])
            h10 = get_house_num_from_lagna(s10, ctx["asc_sign"])

            # Check if L9 is in Kendra/Trikona from L10's position and vice versa
            l9_in_kt_from_l10 = check_kendra(h9) or check_trikona(h9)
            l10_in_kt_from_l9 = check_kendra(h10) or check_trikona(h10)

            if l9_in_kt_from_l10 and l10_in_kt_from_l9:
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [46, 65, 67, 124] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [21, 138] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [80, 81] (2 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [174, 180] (2 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [317] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-chatgpt.md` lines [38] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## hari (trimurti)  
`_check_hari_trimurti(ctx)` — def line 3034–3060, dispatch line 248. DB category: Raja; system: Parashara

**DB rule:** Natural Benefics (Jup/Ven/Mer/Moon) occupy 2nd, 8th, and 12th houses from the 2nd Lord.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Citations in code:** Hari (Trimurti) - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_lord, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hari_trimurti(self, ctx):
        """
        Hari (Trimurti) - BPHS Ch 36
        Formation: Natural Benefic planets (Jupiter/Venus/Mercury/Moon) occupy the 2nd, 8th, and 12th houses counted from the 2nd Lord.
        Effects: The native is happy and learned; possesses gold and wealth; is favored by kings/rulers; enjoys family happiness.
        Context: Part of the Hari-Hara-Brahma set, focusing on preservation (Hari/Vishnu).
        """
        # Rule: Benefics in 2nd/8th/12th from 2nd Lord
        l2 = get_house_lord(2, ctx["asc_sign"])
        if not l2 or l2 not in ctx["planets"]:
            return False

        l2_sign = get_sign(ctx["planets"][l2])
        target_houses = [2, 8, 12]

        for h in target_houses:
            target_sign = (l2_sign + h - 1) % 12
            has_benefic = False
            for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
                if b in ctx["planets"]:
                    if get_sign(ctx["planets"][b]) == target_sign:
                        has_benefic = True
                        break
            if not has_benefic:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [48, 80, 343] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [32, 209] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [38, 78] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 27] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [81] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [48] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## kendra/kona rajayoga  
`_check_kendra_kona_rajayoga(ctx)` — def line 4749–4783, dispatch line 264. DB category: Raja; system: Parashara

**DB rule:** KENDRA lord (1/4/7/10) combines with KONA lord (1/5/9) through conjunction, mutual aspect, or house exchange. Foundation of all Raja yogas - Vishnu-Lakshmi union.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '41'}]

**FLAGS:**
- method defined 2x at lines [4026, 4749]; only the last (line 4749) runs

**Strength calc present:** False; helpers: abs, get_house_lord, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kendra_kona_rajayoga(self, ctx):
        # Kendra/Kona Rajayoga: Kendra Lord and Trikona Lord conjunct or mutually aspect.
        from astrology.utils import SIGN_LORDS

        kendra_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 4, 7, 10]]
        trikona_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 5, 9]]

        # Remove None
        kendra_lords = [lord for lord in kendra_lords if lord]
        trikona_lords = [lord for lord in trikona_lords if lord]

        for kl in kendra_lords:
            for tl in trikona_lords:
                if kl == tl:
                    continue  # Same planet (e.g. L1)
                if kl not in ctx["planets"] or tl not in ctx["planets"]:
                    continue

                sk = get_sign(ctx["planets"][kl])
                st = get_sign(ctx["planets"][tl])

                if sk == st:
                    return True  # Conjunction

                # Aspect (7th)
                if abs(sk - st) == 6:
                    return True

                # Exchange
                lord_k = SIGN_LORDS[sk]
                lord_t = SIGN_LORDS[st]
                if lord_k == tl and lord_t == kl:
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [46, 124] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [40] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [155] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [46] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [152] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/all_yogas.txt` lines [60] (1 hits) — META: lists/logs/reports, not rule sources

## neechabhanga  
`_check_neechabhanga(ctx)` — def line 2194–2279, dispatch line 300. DB category: Raja Yoga; system: Parashara

**DB rule:** Debilitated planet's debilitation CANCELLED through: Dispositor in Kendra, exaltation planet in Kendra, exchange/conjunction with dispositor, exalted in Navamsha, or retrograde. Rise from weakness to power.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '41 (Raja Yogas)'}]

**Citations in code:** Neechabhanga Yoga - BPHS

**Cancellation/affliction logic lines:** `def _check_neechabhanga(self, ctx):` | `Neechabhanga Yoga - BPHS` | `Formation: Cancellation of debilitation of a planet through specific conditions.` | `Effects: Nullifies the negative effects of a debilitated planet,` | `Cancellation Conditions:` | `1. The dispositor of the debilitated planet is in a Kendra from Lagna or Moon.` | `2. The planet that is exalted in the sign of debilitation is in a Kendra from Lagna or Moon.` | `3. The lord of the sign occupied by the debilitated planet is in a Kendra from Lagna or Moon.`

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_planet_dignity, get_sign, get_sign_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_neechabhanga(self, ctx):
        """
        Neechabhanga Yoga - BPHS
        Formation: Cancellation of debilitation of a planet through specific conditions.
        Effects: Nullifies the negative effects of a debilitated planet,
        allowing it to give positive results.
        Cancellation Conditions:
        1. The dispositor of the debilitated planet is in a Kendra from Lagna or Moon.
        2. The planet that is exalted in the sign of debilitation is in a Kendra from Lagna or Moon.
        3. The lord of the sign occupied by the debilitated planet is in a Kendra from Lagna or Moon.
        """
        # Find any debilitated planet.
        # Check cancellations.

        debilitated_planets = []
        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            dig = get_planet_dignity(p, lon)
            if dig == "Debilitated":
                debilitated_planets.append(p)

        if not debilitated_planets:
            return False

        # Check cancellation for EACH debilitated planet
        for p in debilitated_planets:
            is_cancelled = False
            s = get_sign(ctx["planets"][p])

            # Rule 1: Dispositor of Deb Planet (Sign Lord) in Kendra from Lagna or Moon.
            lord = get_sign_lord(s)
            if lord and lord in ctx["planets"]:
                l_lon = ctx["planets"][lord]

                # Check from Lagna
                h_l = get_house_num_from_lagna(get_sign(l_lon), ctx["asc_sign"])
                if check_kendra(h_l):
                    is_cancelled = True

                # Check from Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(l_lon) - s_m) % 12) + 1
                    if check_kendra(h_m):
                        is_cancelled = True

            if is_cancelled:
                return True

            # Rule 2: Planet that is Exalted in that sign in Kendra from Lagna/Moon.
            # Map of Exaltation Signs owners.
            # Sign Index -> Planet that Exalts there.
            # Aries(0)->Sun, Taurus(1)->Moon, Capricorn(9)->Mars, Virgo(5)->Mercury,
            # Cancer(3)->Jupiter, Pisces(11)->Venus, Libra(6)->Saturn.
            exalts_in = {
                0: "Sun",
                1: "Moon",
                9: "Mars",
                5: "Mercury",
                3: "Jupiter",
                11: "Venus",
                6: "Saturn",
            }
            who_exalts_here = exalts_in.get(s)

            if who_exalts_here and who_exalts_here in ctx["planets"]:
                p_ex_lon = ctx["planets"][who_exalts_here]
                # Check Kendra from Lagna
                h_l = get_house_num_from_lagna(get_sign(p_ex_lon), ctx["asc_sign"])
                if check_kendra(h_l):
                    is_cancelled = True

                # Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(p_ex_lon) - s_m) % 12) + 1
                    if check_kendra(h_m):
                        is_cancelled = True

            if is_cancelled:
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [198, 199] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [58] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [42] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [111] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [64] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [178] (1 hits) — LOW-MEDIUM: project notes

## parijata yoga  
`_check_parijata_yoga(ctx)` — def line 8217–8243, dispatch line 302. DB category: Raja; system: Parashara

**DB rule:** Dispositor of Lagna Lord in Kendra or Trikona from Lagna.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** "note": "Wealth, success, spiritual growth per BPHS.",

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_num_from_lagna, get_planet_dignity, get_sign, get_sign_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parijata_yoga(self, ctx):
        """Parijata Yoga: LL in kendra/trikona, dispositor exalted/own in kendra."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        ll_house = get_house_num_from_lagna(get_sign(planets[ll]), asc_sign)
        if not (check_kendra(ll_house) or check_trikona(ll_house)):
            return False
        ll_sign = get_sign(planets[ll])
        dispositor = get_sign_lord(ll_sign)
        if dispositor not in planets:
            return False
        disp_dig = get_planet_dignity(dispositor, planets[dispositor])
        if disp_dig not in ["Exalted", "Own", "Moolatrikona"]:
            return False
        disp_house = get_house_num_from_lagna(get_sign(planets[dispositor]), asc_sign)
        if not check_kendra(disp_house):
            return False
        return {
            "lagna_lord": ll,
            "ll_house": ll_house,
            "dispositor": dispositor,
            "dispositor_dignity": disp_dig,
            "dispositor_house": disp_house,
            "is_formed": True,
            "note": "Wealth, success, spiritual growth per BPHS.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/gemini.md` lines [88, 90, 92, 94, 313, 338] (6 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [36, 59, 105, 190] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [19, 38, 69, 76] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [28, 114, 369] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/dasha_transits/qwen.md` lines [7, 11, 17] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [67, 196, 399] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## trimurti yoga  
`_check_trimurti_yoga(ctx)` — def line 4100–4128, dispatch line 346. DB category: Raja; system: Parashara

**DB rule:** Natural Benefic planets occupy the 2nd, 9th, and 11th houses (one in each).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Citations in code:** Trimurti Yoga ('The Trinity') - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_trimurti_yoga(self, ctx):
        """
        Trimurti Yoga ('The Trinity') - BPHS Ch 36
        Formation: Natural Benefic Planets (Jupiter, Venus, Mercury) must occupy the 2nd, 9th, and 11th houses.
        One in each house.
        """
        # Check 2, 9, 11 for Benefics
        benefics = ["Jupiter", "Venus", "Mercury"]
        # Moon can count if strong, but standard rule implies the major benefics
        # Let's check strict placement: One benefic in 2, One in 9, One in 11.

        houses_to_check = [2, 9, 11]
        occupied_count = 0

        for h in houses_to_check:
            has_ben = False
            for p in benefics:
                if p not in ctx["planets"]:
                    continue
                ph = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if ph == h:
                    has_ben = True
                    break
            if has_ben:
                occupied_count += 1

        return occupied_count == 3
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [11, 31, 32, 81] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [30, 73, 75, 125] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 25, 26] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [50, 115, 116] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [1, 217] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/checklists/verification_checklist.md` lines [12, 37] (2 hits) — LOW-MEDIUM: project notes

## harsha yoga  
`_check_vipareeta_raja(6, ctx)` — def line 7479–7483, dispatch line 382. DB category: Viparita Raja; system: Parashara/Phaladeepika

**DB rule:** 6th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**FLAGS:**
- method _check_vipareeta_raja shared by 5 different yoga names: dur yoga, harsha yoga, kuhu yoga, sarala yoga, vimala yoga
- name/method mismatch: 'harsha yoga' dispatched to _check_vipareeta_raja('6', 'ctx') — verify intended rule
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [273, 289, 291, 293, 294] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [119, 120, 121] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [99] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/death.md` lines [229] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [39] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [35] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## sarala yoga  
`_check_vipareeta_raja(8, ctx)` — def line 7479–7483, dispatch line 390. DB category: Viparita Raja; system: Parashara/Phaladeepika

**DB rule:** 8th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**FLAGS:**
- method _check_vipareeta_raja shared by 5 different yoga names: dur yoga, harsha yoga, kuhu yoga, sarala yoga, vimala yoga
- name/method mismatch: 'sarala yoga' dispatched to _check_vipareeta_raja('8', 'ctx') — verify intended rule
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [275, 289, 297, 299, 300] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [430, 432, 433, 437] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [248, 249, 250] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [103] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [40] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [36] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## vimala yoga  
`_check_vipareeta_raja(12, ctx)` — def line 7479–7483, dispatch line 392. DB category: Viparita Raja; system: Parashara/Phaladeepika

**DB rule:** 12th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**FLAGS:**
- method _check_vipareeta_raja shared by 5 different yoga names: dur yoga, harsha yoga, kuhu yoga, sarala yoga, vimala yoga
- name/method mismatch: 'vimala yoga' dispatched to _check_vipareeta_raja('12', 'ctx') — verify intended rule
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [279, 289, 303, 305, 306] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [442, 444, 445, 449] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [3, 25, 27] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [332, 333, 334] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [104] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/garga-hora.md` lines [45] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## parijata yoga (parashara)  
`_check_parijata_classic(ctx)` — def line 4072–4098, dispatch line 394. DB category: Raja; system: Parashara/Standard

**DB rule:** Lagna Lord in auspicious sign AND its dispositor (and dispositor's dispositor) dignified in Kendra/Trine. OR Benefics strongly influencing 11th.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika/BPHS', 'chapter': '6/36'}]

**Citations in code:** Distinct from Jaimini Parajata. | Parijata Yoga ('Coral Tree') - BPHS Ch 36

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_lord, get_house_num_from_lagna, get_sign, get_sign_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parijata_classic(self, ctx):
        """
        Parijata Yoga ('Coral Tree') - BPHS Ch 36
        Formation: Dispositor of Lagna Lord in Kendra (1/4/7/10) or Trikona (1/5/9) from Lagna.
        Distinct from Jaimini Parajata.
        Restricted to D1 (Rashi) Chart as it relies on Lagna Lord specifically.
        """
        # Strict Check: Only for D1
        if ctx.get("chart_type", "D1") != "D1":
            return False

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        # Dispositor of L1
        l1_lon = ctx["planets"][l1]
        l1_sign = get_sign(l1_lon)
        disp = get_sign_lord(l1_sign)

        if not disp or disp not in ctx["planets"]:
            return False

        # Check house of Dispositor
        h = get_house_num_from_lagna(get_sign(ctx["planets"][disp]), ctx["asc_sign"])

        return check_kendra(h) or check_trikona(h)
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/gemini.md` lines [88, 90, 92, 94, 313, 338] (6 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [36, 59, 105, 190] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [19, 38, 69, 76] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [28, 114, 369] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/dasha_transits/qwen.md` lines [7, 11, 17] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [67, 196, 399] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## ardhargala  
`_check_ardhargala(ctx)` — def line 3871–3921, dispatch line 398. DB category: Raja Yoga; system: Jaimini

**DB rule:** Yogada in Dual Sign AND planets in ONLY 1 of the 3 primary Argala positions (2nd OR 4th OR 11th from Yogada). JUS 1.1.5-10.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Ardhargala Yoga ('Half Obstruction') - Jaimini System

**Strength calc present:** False; helpers: count_in_rel, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ardhargala(self, ctx):
        """
        Ardhargala Yoga ('Half Obstruction') - Jaimini System
        Formation: A Yogada (supporting) planet in a Dual sign (Gemini, Virgo, Sagittarius, Pisces) receiving Argala (intervention/support)
        from benefic planets in the 2nd, 4th, and 11th houses. Named 'half-bolt' indicating partial or moderate support.
        Effects: The native experiences partial or moderate support from external sources;
        receives limited help and assistance in endeavors;
        favorable circumstances develop but in a restricted manner;
        obstacles are partially removed by beneficial influences;
        gains through limited support from others;
        moderate positive outcomes from external factors;
        some protection from malefic influences through partial benefic intervention;
        experiences moderate success rather than exceptional achievements;
        gains come with conditions or limitations.
        Context: Argala means 'bolt' or 'intervention' - Ardhargala specifically indicates 'half-intervention' or partial support rather than complete.
        """
        # Rule: Yogada in a dual sign receiving Argala from one source.
        # Simplification: Check if any planet is in a Dual Sign and has planets in 2nd/4th/11th (Primary Argala).
        # "Yogada" specifically is a planet aspecting Lagna and GL/HL. Validating that is complex.
        # We will assume checking for *Argala* on a planet in Dual sign is the core distinct feature here for the "Ardhargala" pattern.
        # Ardhargala usually implies "Half Bolt" or "Obstruction"? No, "Argala" is Bolt. "Ardh" is Half.
        # Condition: Benefic Argala on a Dual Sign planet, with one obstruction?
        # Let's stick to the extracted rule: "Yogada in a dual sign receiving Argala from one source."
        # We will check: Any planet in Dual Sign (Gem, Vir, Sag, Pis) having planets in 2nd, 4th, or 11th.

        dual_signs = DUAL_SIGNS

        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in dual_signs:
                # Check Argala (Planets in 2, 4, 11 from it)
                # 2nd
                get_house_num_from_lagna(get_sign(lon), s)  # Wait, relative house.
                # House 2 from s is (s + 1) % 12
                # We need to count planets in specific signs.

                # Helper to count planets in relative house
                def count_in_rel(h, s=s):
                    ts = (s + h - 1) % 12
                    c = 0
                    for _pl, plon in ctx["planets"].items():
                        if get_sign(plon) == ts:
                            c += 1
                    return c

                argala_count = count_in_rel(2) + count_in_rel(4) + count_in_rel(11)

                if argala_count >= 1:
                    return True  # Satisfies "Receiving Argala"

        return False
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [34, 35] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [107] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/jaimini.md` lines [57] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [55] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [107] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [161] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## jaimini rajayoga  
`_check_jaimini_rajayoga(ctx)` — def line 3724–3811, dispatch line 406. DB category: Raja Yoga; system: Jaimini

**DB rule:** PRIMARY: One planet aspects Janma Lagna + Hora Lagna + Ghatika Lagna (Supreme Raja Yoga). SECONDARY: AK conjoined/aspecting AmK, PK, or DK. JUS 1.3.24-27.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** # Jaimini Aspects: | # Supreme Jaimini Rajayoga (JUS 1.3.24-27) | def _check_jaimini_rajayoga(self, ctx): | or self._check_jaimini_karaka_relation("Amatyakaraka", "Darakaraka", ctx) | or self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx) | or self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx) | or self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx) | self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)

**Strength calc present:** False; helpers: _check_jaimini_karaka_relation, check_dual, check_fixed, check_movable, get_rashi_aspects, get_sign, list, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_rajayoga(self, ctx):
        # Supreme Jaimini Rajayoga (JUS 1.3.24-27)
        # One planet aspects Janma Lagna + Hora Lagna + Ghatika Lagna

        # 1. Check for Supreme Yoga using Special Lagnas if available
        if (
            "Hora Lagna" in ctx["special_lagnas"]
            and "Ghati Lagna" in ctx["special_lagnas"]
        ):
            jl_sign = ctx["asc_sign"]
            hl_lon = ctx["special_lagnas"]["Hora Lagna"]
            gl_lon = ctx["special_lagnas"]["Ghati Lagna"]

            hl_sign = get_sign(hl_lon)
            gl_sign = get_sign(gl_lon)

            # Check for any planet aspecting all three
            # Jaimini Aspects:
            # Movable (1,4,7,10) aspect Fixed (2,5,8,11) except adjacent
            # Fixed aspect Movable except adjacent
            # Dual aspect other Duals

            def get_rashi_aspects(s):
                # s is 0-based index
                from astrology.utils import check_dual, check_fixed, check_movable

                if check_movable(
                    s + 1
                ):  # util expects 1-based house num for k/t checks? No, Movable check usually expects Sign Index?
                    # Let's check utility usage or implement raw.
                    # Raw: 0(Ar), 3(Cn), 6(Li), 9(Cp) -> Aspect Fixed (1,4,7,10) except (s+1) or (s-1)?
                    # Aries(0) aspects Leo(4), Scorp(7), Aqu(10) (Fixed, excludes Tau(1))
                    # Cancer(3) aspects Scorp(7), Aqu(10), Tau(1) (Fixed, excludes Leo(4))
                    # Libra(6) aspects Aqu(10), Tau(1), Leo(4) (Fixed, excludes Scorp(7))
                    # Cap(9) aspects Tau(1), Leo(4), Scorp(7) (Fixed, excludes Aqu(10))
                    if s == 0:
                        return [4, 7, 10]
                    if s == 3:
                        return [7, 10, 1]
                    if s == 6:
                        return [10, 1, 4]
                    if s == 9:
                        return [1, 4, 7]

                elif check_fixed(s + 1):
                    # Fixed aspects Movable except adjacent (prev)
                    # Tau(1) aspects Cn(3), Li(6), Cp(9) (Movable, excludes Ar(0))
                    # Leo(4) aspects Li(6), Cp(9), Ar(0) (Movable, excludes Cn(3))
                    # Sc(7) aspects Cp(9), Ar(0), Cn(3) (Movable, excludes Li(6))
                    # Aq(10) aspects Ar(0), Cn(3), Li(6) (Movable, excludes Cp(9))
                    if s == 1:
                        return [3, 6, 9]
                    if s == 4:
                        return [6, 9, 0]
                    if s == 7:
                        return [9, 0, 3]
                    if s == 10:
                        return [0, 3, 6]

                elif check_dual(s + 1):
                    # Dual(2,5,8,11) aspects other Duals
                    # Gem(2) aspects Vir(5), Sag(8), Pis(11)
                    others = list(DUAL_SIGNS)  # Make a copy to modify
                    others.remove(s)
                    return others
                return []

            target_signs = {jl_sign, hl_sign, gl_sign}

            for _p_name, p_lon in ctx["planets"].items():
                p_sign = get_sign(p_lon)
                aspects = set(get_rashi_aspects(p_sign))
                aspects.add(
                    p_sign
                )  # Planet aspects its own sign by presence? Usually yes for "influence".

                # Check coverage
                if target_signs.issubset(aspects):
                    return True

        # 2. Fallback to Karaka Association (Standard)
        return (
            self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)
            or self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)
            or self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)
            or self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)
            or self._check_jaimini_karaka_relation("Amatyakaraka", "Darakaraka", ctx)
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [111, 112, 113, 114, 115] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [40, 59, 60, 61, 62] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [106, 107, 108, 109, 110] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [147, 148, 149, 150, 176] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [4, 31, 44] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/jaimini.md` lines [64] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## jaimini rajayoga (ak-amk)  
`_check_jaimini_ak_amk(ctx)` — def line 3813–3814, dispatch line 408. DB category: Raja; system: Jaimini

**DB rule:** Atmakaraka (highest degree planet) and Amatyakaraka (2nd highest) connected through conjunction, Jaimini aspect, or same sign. Career aligned with soul purpose. Jaimini system.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Citations in code:** def _check_jaimini_ak_amk(self, ctx): | return self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)

**Strength calc present:** False; helpers: _check_jaimini_karaka_relation

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_ak_amk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [111, 112, 113, 114, 115] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [40, 59, 60, 61, 62] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [106, 107, 108, 109, 110] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [147, 148, 149, 150, 176] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [4, 31, 44] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/jaimini.md` lines [64] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## jaimini rajayoga (ak-dk)  
`_check_jaimini_ak_dk(ctx)` — def line 3816–3817, dispatch line 410. DB category: Raja; system: Jaimini

**DB rule:** Connection (Conjunction or Aspect) between Atmakaraka (AK) and Darakaraka (DK).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Citations in code:** def _check_jaimini_ak_dk(self, ctx): | return self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)

**Strength calc present:** False; helpers: _check_jaimini_karaka_relation

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_ak_dk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [111, 112, 113, 114, 115] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [40, 59, 60, 61, 62] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [106, 107, 108, 109, 110] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [147, 148, 149, 150, 176] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [4, 31, 44] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/jaimini.md` lines [64] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## jaimini rajayoga (ak-pk)  
`_check_jaimini_ak_pk(ctx)` — def line 3819–3820, dispatch line 412. DB category: Raja; system: Jaimini

**DB rule:** Atmakaraka (highest degree) and Putrakaraka (5th highest) connected. Creativity and children central to life purpose. Jaimini system - creative fulfillment.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Citations in code:** def _check_jaimini_ak_pk(self, ctx): | return self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)

**Strength calc present:** False; helpers: _check_jaimini_karaka_relation

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_ak_pk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [111, 112, 113, 114, 115] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [40, 59, 60, 61, 62] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [106, 107, 108, 109, 110] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [147, 148, 149, 150, 176] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [4, 31, 44] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/jaimini.md` lines [64] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## jaimini rajayoga (amk-pk)  
`_check_jaimini_amk_pk(ctx)` — def line 3822–3823, dispatch line 414. DB category: Raja; system: Jaimini

**DB rule:** Amatyakaraka (2nd highest) and Putrakaraka (5th highest) connected. Career success through creativity, intellect, or children-related fields. Jaimini system.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Citations in code:** def _check_jaimini_amk_pk(self, ctx): | return self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)

**Strength calc present:** False; helpers: _check_jaimini_karaka_relation

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_amk_pk(self, ctx):
        return self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [111, 112, 113, 114, 115] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [40, 59, 60, 61, 62] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [106, 107, 108, 109, 110] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [147, 148, 149, 150, 176] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [4, 31, 44] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/jaimini.md` lines [64] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## padargala  
`_check_padargala(ctx)` — def line 3923–3959, dispatch line 420. DB category: Raja Yoga; system: Jaimini

**DB rule:** Benefic/Exalted Malefic in 5th or 9th from Yogada. Jaimini Trikona Argala.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Padargala Yoga - Jaimini System

**Strength calc present:** False; helpers: get_sign, has_planet

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_padargala(self, ctx):
        """
        Padargala Yoga - Jaimini System
        Formation: Planets positioned in the 2nd, 4th, or 11th houses from the Atmakaraka (AK) - the planet with highest longitude.
        Effects: The native experiences various forms of obstruction or hindrance in life;
        may face obstacles in achieving goals;
        experiences delays or blockages in important areas;
        may have to work harder to achieve success;
        can indicate periods of restriction or limitation;
        may face challenges that require patience and perseverance to overcome.
        Context: Argala means 'bolt' or 'barrier' - Padargala specifically refers to obstructions from specific angular positions (2nd, 4th, 11th) from the spiritual significator (AK).
        """
        # Rule: Planets in 2nd, 4th, or 11th from Atmakaraka (AK).
        # We will check from Atmakaraka (AK).
        karakas = ctx.get("karakas")
        if not karakas:
            return False
        ak = karakas.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return False

        s = get_sign(ctx["planets"][ak])

        def has_planet(rel_h):
            ts = (s + rel_h - 1) % 12
            for p, lon in ctx["planets"].items():
                if p == ak:
                    continue
                if get_sign(lon) == ts:
                    return True
            return False

        # Check 2, 4, 11
        if has_planet(2) or has_planet(4) or has_planet(11):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [3, 31, 32] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [45, 120] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [203, 204] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [118] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [55] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [108] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## parama raja yoga (jaimini)  
`_check_parama_raja(ctx)` — def line 7409–7477, dispatch line 424. DB category: Raja Yoga; system: Jaimini

**DB rule:** ONE planet aspects Janma Lagna + Hora Lagna + Ghatika Lagna simultaneously via Jaimini Rashi Drishti. JUS 1.3.24-27.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.3 (Sutras 24-27)'}]

**FLAGS:**
- method defined 2x at lines [5971, 7409]; only the last (line 7409) runs

**Citations in code:** # Standard Jaimini: Aries aspects Leo, Scorpio, Aquarius. | # Using Jaimini Rashi Drishti logic | Parama Raja Yoga (Jaimini) | Rule: ONE planet aspects Janma Lagna, Hora Lagna, and Ghatika Lagna via Jaimini Rashi Drishti. | def get_jaimini_aspects(s_idx): | p_aspects = get_jaimini_aspects(p_sign)

**Strength calc present:** False; helpers: get_jaimini_aspects, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parama_raja(self, ctx):
        """
        Parama Raja Yoga (Jaimini)
        Rule: ONE planet aspects Janma Lagna, Hora Lagna, and Ghatika Lagna via Jaimini Rashi Drishti.
        """
        if "Hora Lagna" not in ctx.get(
            "special_lagnas", {}
        ) or "Ghati Lagna" not in ctx.get("special_lagnas", {}):
            return False

        jl_sign = ctx["asc_sign"]
        hl_lon = ctx["special_lagnas"]["Hora Lagna"]
        gl_lon = ctx["special_lagnas"]["Ghati Lagna"]

        hl_sign = get_sign(hl_lon)
        gl_sign = get_sign(gl_lon)

        targets = {jl_sign, hl_sign, gl_sign}

        # Check every planet to see if it aspects ALL three targets
        # Using Jaimini Rashi Drishti logic

        def get_jaimini_aspects(s_idx):
            # Movable (0,3,6,9) aspects Fixed (1,4,7,10) except adjacent
            # Fixed aspects Movable except adjacent
            # Dual aspects Dual
            from astrology.constants import DUAL_SIGNS, FIXED_SIGNS, MOVABLE_SIGNS

            aspects = []
            if s_idx in MOVABLE_SIGNS:
                # Aspects Fixed except adjacent
                # Adjacent forward? usually adjacent means the one next to it.
                # Ar(0) aspects Le(4), Sc(7), Aq(10). (Not Ta(1)).
                # Cn(3) aspects Sc(7), Aq(10), Ta(1). (Not Le(4)).
                for f in FIXED_SIGNS:
                    # Is adjacent?
                    # Ar(0) adjacent to Tau(1) and Pisc(11).
                    # But rule is "Fixed signs except the one adjacent".
                    # For Aries(0), Adj Fixed is Taurus(1)? No, Taurus is next.
                    # Standard Jaimini: Aries aspects Leo, Scorpio, Aquarius.
                    if f != (s_idx + 1) % 12:  # Check forward adjacency?
                        # Wait. 0+1=1. So if f=1 (Tau), Skip.
                        aspects.append(f)
            elif s_idx in FIXED_SIGNS:
                # Aspects Movable except adjacent
                # Tau(1) aspects Cn(3), Li(6), Cp(9). (Not Ar(0)).
                # Ar(0) is (s_idx - 1).
                for m in MOVABLE_SIGNS:
                    if m != (s_idx - 1) % 12:
                        aspects.append(m)
            elif s_idx in DUAL_SIGNS:
                # Aspects other Duals
                for d in DUAL_SIGNS:
                    if d != s_idx:
                        aspects.append(d)
            return set(aspects)

        for _p_name, p_lon in ctx["planets"].items():
            p_sign = get_sign(p_lon)
            # Planet aspects sign it is IN? Usually yes for influence,
            # but yoga says "aspects". If planet is IN JL, it controls JL.
            # "Connects" is the word.
            p_aspects = get_jaimini_aspects(p_sign)
            p_aspects.add(p_sign)  # Include presence

            if targets.issubset(p_aspects):
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [120] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [18] (1 hits) — META: lists/logs/reports, not rule sources

## poornargala  
`_check_poornargala(ctx)` — def line 4569–4590, dispatch line 426. DB category: Raja Yoga; system: Jaimini

**DB rule:** Yogada in Movable Sign + Planets in 3+ Argala signs (2/4/11/5/9) without obstruction. Highest Jaimini Rajayoga.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Poornargala Yoga ('Complete Obstruction') - Jaimini System

**Strength calc present:** False; helpers: _check_argala_on_sign, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_poornargala(self, ctx):
        """
        Poornargala Yoga ('Complete Obstruction') - Jaimini System
        Formation: A Yogada (supporting) planet in a Movable sign (Aries, Cancer, Libra, Capricorn) receiving Argala (intervention)
        from planets in the 2nd, 4th, and 11th houses simultaneously.
        Effects: The native experiences complete or full obstruction in important areas of life;
        may face comprehensive blocks or barriers to progress;
        obstacles that seem to come from multiple directions simultaneously;
        challenges that require significant effort to overcome;
        may experience delays or complete stops in important endeavors;
        requires patience and perseverance to navigate through obstructions.
        Context: Argala means 'bolt' or 'barrier' - Poornargala specifically indicates a complete or full barrier that requires comprehensive solutions.
        """
        # Rule: "Yogada in movable sign receiving Argala from 2, 4, 11". (Found).
        # Simplified: Planet in Movable sign with planets in 2, 4, 11.
        movable = MOVABLE_SIGNS
        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in movable:
                if self._check_argala_on_sign(ctx, s, [2, 4, 11]):
                    return True
        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/jaimini-audit.md` lines [29, 38, 53] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [202, 212, 213] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [121] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/jaimini.md` lines [55] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-chatgpt.md` lines [55] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [105] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## senadhipa yoga  
`_check_senadhipa(ctx)` — def line 1922–1955, dispatch line 428. DB category: Raja; system: Jaimini

**DB rule:** Natural Malefics (Mars/Saturn/Rahu/Ketu/Sun) in 3rd AND/OR 6th houses from Arudha Lagna (AL). JUS 1.3.36.

**DB cancellations:** ['If the same positions are dominated by malefics or the relevant lords are weak/afflicted, the yoga’s promise becomes mixed or reverses (status without stability, wealth with disputes, etc.).']

**DB strength conditions:** ['Stronger when the relevant pada/Argala positions are occupied/aspected by strong benefics and when the concerned houses (especially 10th/11th significations) are themselves strong.', 'Daśā timing is judged via Jaimini daśās (e.g., Chara) and the periods of the influencing planets/signs.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Strength calc present:** False; helpers: _get_arudha_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_senadhipa(self, ctx):
        """
        Senadhipa Yoga ('Commander-in-Chief') - JUS 1.3.36
        Formation: Natural Malefics in 3rd AND/OR 6th houses from Arudha Lagna (AL).
        Effects: Military commander, armed forces, executive leadership.
        """
        # Get AL from arudhas or calculate
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is None:
            return False

        # 3rd and 6th from AL
        third_from_al = (al_sign + 2) % 12
        sixth_from_al = (al_sign + 5) % 12

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        malefic_in_3 = False
        malefic_in_6 = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            p_sign = get_sign(ctx["planets"][m])
            if p_sign == third_from_al:
                malefic_in_3 = True
            if p_sign == sixth_from_al:
                malefic_in_6 = True

        return malefic_in_3 or malefic_in_6
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [263, 264] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [122] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [118] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [166] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/jaimini-audit.md` lines [44] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [32] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## subhargala  
`_check_subhargala(ctx)` — def line 4551–4567, dispatch line 432. DB category: Argala; system: Jaimini

**DB rule:** Benefics in 2nd, 4th, or 11th from reference point (Lagna/Moon/house). Jaimini Argala concept - benefic 'intervention' supporting that life area. Obstructable from 3rd/10th/12th.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Subhargala Yoga - Jaimini System

**Strength calc present:** False; helpers: _check_argala

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_subhargala(self, ctx):
        """
        Subhargala Yoga - Jaimini System
        Formation: Benefic Argala (Benefic planets in 2nd, 4th, and 11th houses from Lagna).
        Effects: The native experiences auspicious intervention or support from external sources;
        receives help and assistance in important endeavors;
        favorable circumstances develop unexpectedly;
        obstacles are removed by beneficial influences;
        gains through the support of others;
        positive outcomes from external factors;
        protection from malefic influences through benefic intervention.
        Context: Argala means 'intervention' - Subhargala specifically indicates beneficial intervention that aids the native.
        """
        # Rule: Benefic Argala (Benefics in 2, 4, 11).
        # Check from Lagna for general "Subhargala".
        # Benefics in 2, 4, 11 from Lagna?
        return self._check_argala(ctx, from_point="Lagna", nature="Benefic")
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [293, 294] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [124] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [120] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [168] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/jaimini-audit.md` lines [57] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [31] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## tripadargala  
`_check_tripadargala(ctx)` — def line 4967–4993, dispatch line 434. DB category: Raja Yoga; system: Jaimini

**DB rule:** Yogada in Fixed Sign AND planets in 2 of 3 primary Argala positions (2 out of: 2nd, 4th, 11th from Yogada). JUS 1.1.5-10.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Tripadargala Yoga - Jaimini System

**Strength calc present:** False; helpers: _check_argala_on_sign, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_tripadargala(self, ctx):
        """
        Tripadargala Yoga - Jaimini System
        Formation: Yogada (supporting) planet in a Fixed sign (Taurus, Leo, Scorpio, Aquarius) receiving benefic Argala (intervention/support)
        from planets in the 2nd, 4th, and 11th houses.
        Effects: The native gains royal or high-status positions;
        achieves success through support from others;
        receives beneficial interventions at critical moments;
        enjoys protection and assistance in important endeavors;
        gains through collective efforts and teamwork;
        has the ability to influence and command others;
        experiences favorable circumstances and opportunities;
        may hold positions of authority or leadership;
        blessed with resources and support systems.
        Context: Tripadargala means 'threefold intervention' - indicating strong support from multiple directions.
        """
        # Fixed signs: Taurus(1), Leo(4), Scorpio(7), Aquarius(10)
        fixed_signs = FIXED_SIGNS

        # Check if any planet in a fixed sign has Argala support from 2, 4, 11
        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in fixed_signs:
                # Check Argala from positions 2, 4, 11 from this sign
                if self._check_argala_on_sign(ctx, s, [2, 4, 11]):
                    return True
        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [3, 32] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [45, 120] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [303, 304] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [125] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/jaimini.md` lines [56] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-deepseek.md` lines [106] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## venus-node raja yoga  
`_check_venus_node_raja(ctx)` — def line 8469–8492, dispatch line 542. DB category: Raja; system: Suka Nadi

**DB rule:** Rahu or Ketu in 6th or 8th house AND Venus occupies the Ascendant.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Suka Jataka', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_venus_node_raja(self, ctx):
        """Venus-Node Raja Yoga: Venus conjunct Rahu/Ketu in kendra/trikona."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ven = planets.get("Venus")
        if ven is None:
            return False
        ven_sign = get_sign(ven)
        ven_h = get_house_num_from_lagna(ven_sign, asc_sign)
        if not (check_kendra(ven_h) or check_trikona(ven_h)):
            return False
        node = None
        for n in ["Rahu", "Ketu"]:
            if n in planets and get_sign(planets[n]) == ven_sign:
                node = n
                break
        if not node:
            return False
        return {
            "venus_house": ven_h,
            "node": node,
            "is_formed": True,
            "note": f"Venus-{node} amplifies Venusian powers. Material success.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [151] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [132] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## sthira-rashi raja yoga  
`_check_sthira_rashi_raja(ctx)` — def line 6424–6449, dispatch line 576. DB category: Raja; system: Garga Hora

**DB rule:** Saturn+Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo. (Sutra 39).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Sutra 39'}]

**Citations in code:** Sthira-Rashi Raja Yoga ('Fixed Sign Royal') - Garga Hora Sutra 39

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sthira_rashi_raja(self, ctx):
        """
        Sthira-Rashi Raja Yoga ('Fixed Sign Royal') - Garga Hora Sutra 39
        Formation: Saturn + Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo.
        Strict Geometric Formation.
        """
        # Rule: Sat+Moon in Virgo (Sign 5)
        # Mars in Capricorn (Sign 9)
        # Rahu in Aquarius (Sign 10)
        # Jupiter in Leo (Sign 4)

        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        mar = ctx["planets"].get("Mars")
        rah = ctx["planets"].get("Rahu")
        jup = ctx["planets"].get("Jupiter")

        if not sat or not mon or not mar or not rah or not jup:
            return False

        return (
            (get_sign(sat) == 5 and get_sign(mon) == 5)
            and (get_sign(mar) == 9)
            and (get_sign(rah) == 10)
            and (get_sign(jup) == 4)
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [168] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [10] (1 hits) — META: lists/logs/reports, not rule sources

## gauri yoga  
`_check_gauri(ctx)` — def line 9021–9056, dispatch line 632. DB category: Tantric/Raja; system: Shiva Hora

**DB rule:** Lord of the Navamsa occupied by the 10th Lord is Exalted AND combined with Lagna Lord in the 10th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Shiva Hora', 'chapter': 'Trikona Yogas'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign, get_sign_lord, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gauri(self, ctx):
        """Gauri (Shiva Hora): 10th Lord's Navamsa dispositor exalted + LL in 10th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        # Check LL in 10th house
        ll_h = get_house_num_from_lagna(get_sign(planets[ll]), asc_sign)
        if ll_h != 10:
            return False
        # Get 10th Lord
        l10 = get_house_lord(10, asc_sign)
        if not l10 or l10 not in planets:
            return False
        # Get 10th Lord's Navamsa sign (D9)
        charts = ctx.get("charts", {})
        d9 = charts.get("D9", {})
        if d9 and l10 in d9:
            nav_sign = get_sign(d9[l10])
        else:
            # Fallback: compute navamsa sign from longitude
            l10_lon = planets[l10]
            nav_sign = int((l10_lon % 30) / (30.0 / 9.0)) % 12
        nav_lord = get_sign_lord(nav_sign)
        if nav_lord not in planets:
            return False
        nav_lord_dig = get_planet_dignity(nav_lord, planets[nav_lord])
        if nav_lord_dig != "Exalted":
            return False
        return {
            "lagna_lord": ll,
            "10th_lord": l10,
            "navamsa_dispositor": nav_lord,
            "dispositor_dignity": nav_lord_dig,
            "is_formed": True,
            "note": "10L Navamsa lord exalted + LL in 10th. Grace of Goddess Gauri per Shiva Hora.",
        }
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [243, 320] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/qwen.md` lines [388, 396] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [196] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [130] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/master.md` lines [106] (1 hits) — LOW-MEDIUM: project notes

## karmadhipati yoga  
`_check_karmadhipati(ctx)` — def line 7232–7236, dispatch line 636. DB category: Career/Raja; system: Parashara

**DB rule:** 10th Lord placed in a Kendra house (1, 4, 7, 10).

**DB cancellations:** ['Weakened if the 10th Lord is Debilitated or Combust.', 'Weakened if aspected by hostile malefics.']

**DB strength conditions:** ['Stronger if the 10th Lord is Exalted or in Own Sign.', 'Stronger if aspected by benefics (Jupiter/Venus).']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': 'Bhavas (10th House)'}]

**FLAGS:**
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_karmadhipati(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        return get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l10, 0)), ctx["asc_sign"]
        ) in [1, 4, 7, 10]
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [46, 65, 67, 124] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [21, 138, 198] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [77, 80, 81] (3 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [156, 174, 180] (3 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [260, 317] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-chatgpt.md` lines [38] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## indra yoga  
`_check_indra_yoga(ctx)` — def line 7249–7262, dispatch line 642. DB category: Raja; system: Parashara

**DB rule:** Mars in 3rd from Moon AND Jupiter in 7th from Mars.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Classical', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_indra_yoga(self, ctx):
        moon_sign = get_sign(ctx["planets"].get("Moon", 0))
        if (
            get_house_num_from_lagna(get_sign(ctx["planets"].get("Mars", 0)), moon_sign)
            == 3
        ):
            mars_sign = get_sign(ctx["planets"].get("Mars", 0))
            return (
                get_house_num_from_lagna(
                    get_sign(ctx["planets"].get("Jupiter", 0)), mars_sign
                )
                == 7
            )
        return False
```
</details>

**tests/ hints:**
- `tests/data/reports/researchs/qwen.md` lines [67, 78, 94] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/nadi.md` lines [65, 70, 118] (3 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/detabes/gemini.md` lines [123, 125, 191] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [63, 65, 66] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part3.md` lines [103, 122] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [20, 201] (2 hits) — LOW-MEDIUM: project notes

## shakra yoga  
`_check_shakra_yoga(ctx)` — def line 7264–7279, dispatch line 644. DB category: Raja; system: Parashara

**DB rule:** Venus in 9th from Moon AND Jupiter in 4th from Venus.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Classical', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shakra_yoga(self, ctx):
        moon_sign = get_sign(ctx["planets"].get("Moon", 0))
        if (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Venus", 0)), moon_sign
            )
            == 9
        ):
            ven_sign = get_sign(ctx["planets"].get("Venus", 0))
            return (
                get_house_num_from_lagna(
                    get_sign(ctx["planets"].get("Jupiter", 0)), ven_sign
                )
                == 4
            )
        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [202] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [265] (1 hits) — LOW-MEDIUM: project notes

## vishwa yoga  
`_check_vishwa_yoga(ctx)` — def line 7281–7291, dispatch line 646. DB category: Raja; system: Parashara

**DB rule:** Jupiter and Venus conjoined in the 10th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Classical', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vishwa_yoga(self, ctx):
        return (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Jupiter", 0)), ctx["asc_sign"]
            )
            == 10
            and get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Venus", 0)), ctx["asc_sign"]
            )
            == 10
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [203] (1 hits) — LOW-MEDIUM: project notes

## kala yoga  
`_check_kala_yoga(ctx)` — def line 7293–7303, dispatch line 648. DB category: Raja; system: Parashara

**DB rule:** Jupiter and Saturn conjoined in the 10th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Classical', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kala_yoga(self, ctx):
        return (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Jupiter", 0)), ctx["asc_sign"]
            )
            == 10
            and get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Saturn", 0)), ctx["asc_sign"]
            )
            == 10
        )
```
</details>

**tests/ hints:**
- `tests/docs/bala_researchs_by_AIs/qwen.md` lines [290, 292, 776, 778, 1139] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/bala_researchs_by_AIs/grok.md` lines [8, 32, 115, 171] (4 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/bala_researchs_by_AIs/chatgpt.md` lines [10, 195, 197, 450] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/gemini.md` lines [178, 302, 333] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [316, 317, 318] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part10.md` lines [65, 77] (2 hits) — LOW-MEDIUM: project notes

## subhapada yoga  
`_check_subhapada(ctx)` — def line 7305–7315, dispatch line 650. DB category: Raja; system: Parashara

**DB rule:** Lords of 1, 4, and 9 are all in Own Sign or Exalted.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Classical', 'chapter': 'General Yogas'}]

**Strength calc present:** False; helpers: all, get_house_lord, get_planet_dignity

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_subhapada(self, ctx):
        l1 = get_house_lord(1, ctx["asc_sign"])
        l4 = get_house_lord(4, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        p_list = [l1, l4, l9]
        return all(
            get_planet_dignity(p, ctx["planets"].get(p, 0))
            in ["Exalted", "Own Sign", "Moolatrikona"]
            for p in p_list
            if p in ctx["planets"]
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [205] (1 hits) — LOW-MEDIUM: project notes

## narayana yoga  
`_check_narayana_angular(ctx)` — def line 7317–7325, dispatch line 652. DB category: Raja; system: Parashara

**DB rule:** Mercury, Jupiter, and Venus all in Kendra houses.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'BPHS/Classical', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: all, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_narayana_angular(self, ctx):
        p_list = ["Mercury", "Jupiter", "Venus"]
        houses = [
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get(p, 0)), ctx["asc_sign"]
            )
            for p in p_list
        ]
        return all(h in [1, 4, 7, 10] for h in houses)
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/claude.md` lines [34, 79, 298, 335, 447, 453] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [69, 130, 131, 288, 324] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/gemini.md` lines [130, 132, 141, 143] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/z.ai.md` lines [24, 78, 176] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/grok.md` lines [19, 63, 129] (3 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/dasha_transits/qwen.md` lines [97, 153, 275] (3 hits) — LOW-MEDIUM: project notes

## shiva yoga  
`_check_shiva_yoga_raj(ctx)` — def line 7327–7332, dispatch line 654. DB category: Raja; system: Parashara

**DB rule:** Conjunction of 5th Lord and 10th Lord.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'BPHS', 'chapter': 'Raja Yogas'}]

**FLAGS:**
- very short implementation (6 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, has_mutual_aspect, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shiva_yoga_raj(self, ctx):
        l5 = get_house_lord(5, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        return is_conjunct(l5, l10, ctx["planets"]) or has_mutual_aspect(
            l5, l10, ctx["planets"]
        )
```
</details>

**tests/ hints:**
- `tests/data/reports/researchs/grok.md` lines [42, 43, 44, 76, 95, 102] (18 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/sources/occults/z.md` lines [41, 70, 94, 101, 113, 119] (9 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [62, 223, 236, 245, 320, 366] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/researchs/claude.md` lines [41, 44, 53, 395, 434, 537] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/qwen-research.md` lines [331, 581, 762, 793, 887] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/occults/detabes/gemini.md` lines [5, 15, 19, 156, 158] (5 hits) — LOW-MEDIUM: project notes

## brahma yoga (specific)  
`_check_brahma_specific(ctx)` — def line 7334–7346, dispatch line 656. DB category: Raja/Wisdom; system: Parashara

**DB rule:** Jupiter in Kendra from 9th Lord AND Lord 11 in Kendra from Lord 2 (simplified variant per user request).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36 (Yogas)'}]

**FLAGS:**
- method _check_brahma_specific shared by 2 different yoga names: harihara brahma yoga, brahma yoga (specific)

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brahma_specific(self, ctx):
        l9 = get_house_lord(9, ctx["asc_sign"])
        l9_sign = get_sign(ctx["planets"].get(l9, 0))
        if get_house_num_from_lagna(
            get_sign(ctx["planets"].get("Jupiter", 0)), l9_sign
        ) in [1, 4, 7, 10]:
            l2 = get_house_lord(2, ctx["asc_sign"])
            l2_sign = get_sign(ctx["planets"].get(l2, 0))
            l11 = get_house_lord(11, ctx["asc_sign"])
            return get_house_num_from_lagna(
                get_sign(ctx["planets"].get(l11, 0)), l2_sign
            ) in [1, 4, 7, 10]
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [75, 77, 78, 79, 80, 81] (13 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/claude.md` lines [37, 41, 82, 86, 114, 123] (12 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [72, 76, 124, 206, 327, 331] (8 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [10, 49, 50, 51, 52, 117] (7 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [11, 33, 91, 208] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [35, 37, 71, 78] (4 hits) — MEDIUM-LOW: prior AI audit; leads only

## hari yoga (specific)  
`_check_hari_specific(ctx)` — def line 7348–7356, dispatch line 658. DB category: Raja/Wealth; system: Parashara

**DB rule:** Benefics in 2nd, 8th, 12th from 2nd Lord (or user variant: Venus in Kendra from Lord 2).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hari_specific(self, ctx):
        l2 = get_house_lord(2, ctx["asc_sign"])
        l2_sign = get_sign(ctx["planets"].get(l2, 0))
        if get_house_num_from_lagna(
            get_sign(ctx["planets"].get("Venus", 0)), l2_sign
        ) in [1, 4, 7, 10]:
            l11 = get_house_lord(11, ctx["asc_sign"])
            return is_conjunct(l11, "Venus", ctx["planets"])
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [48, 80, 343] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [32, 209] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [38, 78] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 27] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [81] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [48] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## hara yoga (specific)  
`_check_hara_specific(ctx)` — def line 7358–7365, dispatch line 660. DB category: Raja; system: Parashara

**DB rule:** Benefics in 4, 9, 8 from 7th Lord.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**FLAGS:**
- method _check_hara_specific shared by 3 different yoga names: hara yoga, guru gangadhara yoga, hara yoga (specific)

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hara_specific(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        l10_sign = get_sign(ctx["planets"].get(l10, 0))
        l7 = get_house_lord(7, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        h7 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l7, 0)), l10_sign)
        h9 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l9, 0)), l10_sign)
        return h7 in [1, 4, 5, 7, 9, 10] and h9 in [1, 4, 5, 7, 9, 10]
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 26, 27] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [31, 210] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [73, 125] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [81, 344] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [81] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [78] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

### Dead methods in this family
- `_check_parivartana` lines [1434]
- `_check_rajalakshana` lines [1631]
- `_check_manipravala` lines [3961]
- `_check_prasiddhi` lines [4644]
- `_check_rajabhanga` lines [4720]
- `_check_agni_marutha` lines [4841]

---
# Batch D: Dhana / named benefic / Bhava / Varga-Lomasa / Relationship yogas


## amsavatara yoga  
`_check_amsavatara(ctx)` — def line 5468–5505, dispatch line 192. DB category: Named; system: Parashara

**DB rule:** Venus and Jupiter in Kendra (1/4/7/10) AND Saturn Exalted in Kendra (Libra) AND Movable Lagna (Aries/Cancer/Libra/Capricorn).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '35/36'}]

**Citations in code:** Amsavatara Yoga - 'Incarnation of a Portion of God' from BPHS (Chapter 35/36)

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_amsavatara(self, ctx):
        """
        Amsavatara Yoga - 'Incarnation of a Portion of God' from BPHS (Chapter 35/36)
        Formation: Venus and Jupiter in Kendra houses, while Saturn is exalted in a Kendra house, and the Ascendant is a Movable sign.
        Effects: The native is said to be an unsullied scholar, an equal to a ruler, fond of pleasures but with controlled passions,
        highly intelligent, and knowledgeable in scriptures (Vedanta). They possess executive power and artistic sensitivity.
        Context: Represents a high-level incarnation of divine qualities - mixing enjoyment (Venus) with wisdom (Jupiter) and authority (Saturn).
        """
        # Check Venus and Jupiter in Kendra
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        if not ven or not jup:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(jup_house)):
            return False

        # Check Saturn Exalted in Kendra (Saturn exalted in Libra - index 6)
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        sat_sign = get_sign(sat)
        sat_house = get_house_num_from_lagna(sat_sign, ctx["asc_sign"])

        # Saturn must be exalted (in Libra) and in a Kendra
        if sat_sign != 6 or not check_kendra(sat_house):  # Libra is index 6
            return False

        # Check for Movable Lagna (Aries=0, Cancer=3, Libra=6, Capricorn=9)
        movable_signs = MOVABLE_SIGNS
        if ctx["asc_sign"] not in movable_signs:
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [185, 187] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [4] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [71] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/lists/strict_audit_v2_report.txt` lines [5] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/deep_audit_v3_full_list.txt` lines [13] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/batch13_targets.txt` lines [3] (1 hits) — META: lists/logs/reports, not rule sources

## bheri yoga  
`_check_bheri(ctx)` — def line 1267–1305, dispatch line 204. DB category: Classical/BPHS; system: Parashara

**DB rule:** 9th Lord strong (Exalted/Own/Kendra/Trikona) AND All 7 planets occupy ONLY 1st, 2nd, 7th, and 12th houses.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Bheri Yoga ('Kettledrum') - BPHS Ch 36

**Strength calc present:** True; helpers: check_kendra, check_trikona, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_bheri(self, ctx):
        """
        Bheri Yoga ('Kettledrum') - BPHS Ch 36
        Formation: (1) The 9th Lord (Lord of Fortune/Dharma) must be strong (in Exaltation, Own Sign, or Vargottama, and placed in a Kendra/Trikona).
        (2) ALL seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) must be distributed within the 1st (Lagna), 2nd, 7th, and 12th houses.
        Effects: The native is blessed with long life; possesses substantial wealth and property; is happy and religiously inclined;
        commands respect and authority like a king; enjoys family bliss.
        Context: The placement in 1/7 (Self/Partner) and 2/12 (Wealth/Expenditure) creates a balanced axis of resources and relationships supported by strong Dharma (9th).
        """
        # Check 9th Lord strength
        l9 = get_house_lord(9, ctx["asc_sign"])
        if not l9 or l9 not in ctx["planets"]:
            return False

        # Check if 9th Lord is strong (in own/exaltation or in Kendra/Trikona)
        l9_lon = ctx["planets"][l9]
        l9_dignity = get_planet_dignity(l9, l9_lon)
        is_strong_dignity = l9_dignity in ["Exalted", "Own", "Moolatrikona"]

        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        is_strong_position = check_kendra(l9_house) or check_trikona(l9_house)

        if not (is_strong_dignity and is_strong_position):
            return False

        # Check that ALL 7 planets are in ONLY 1st, 2nd, 7th, and 12th houses
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        target_houses = [1, 2, 7, 12]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in target_houses:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [186, 255, 318, 361] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [228, 230, 383, 399] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [10] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [207] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [175] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/bphs-audit.md` lines [32] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## chamara  
`_check_chamara(ctx)` — def line 3219–3270, dispatch line 212. DB category: Raja; system: Parashara

**DB rule:** Lagna Lord EXALTED in Kendra + Jupiter's aspect, OR 2 benefics in Lagna/7th/9th/10th. Named after royal whisk - grants scholarly excellence and royal status.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '34'}]

**FLAGS:**
- method defined 2x at lines [1189, 3219]; only the last (line 3219) runs

**Strength calc present:** False; helpers: check_kendra, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chamara(self, ctx):
        # Rule: Lagna Lord exalted OR in own sign, placed in a Kendra house, AND aspected by Jupiter.
        # Note: "Aspected by Jupiter" requires aspect logic.

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        # Check Dignity (Exalted or Own)
        l1_lon = ctx["planets"][l1]
        dig = get_planet_dignity(l1, l1_lon)
        if dig not in ["Exalted", "Own Sign"]:
            return False

        # Check Placement (Kendra)
        l1_sign = get_sign(l1_lon)
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        # Check Aspect by Jupiter
        # If Jupiter is L1, it aspects itself? Classic texts usually imply aspect from *another* benefic,
        # but if L1 is Jupiter and it's in Kendra/Exalted, does it count?
        # Usually Chamara requires L1 well placed + Jupiter aspect/association.
        # Let's verify standard aspect rules.
        # Jupiter aspects 5, 7, 9 houses from itself.

        jupyter = ctx["planets"].get("Jupiter")
        if not jupyter:
            return False

        ju_sign = get_sign(jupyter)

        # Calculate signs aspected by Jupiter
        aspects = [
            (ju_sign + 4) % 12,
            (ju_sign + 6) % 12,
            (ju_sign + 8) % 12,
        ]  # 5th, 7th, 9th (index offset 4, 6, 8)
        # Note: (start_sign_idx + offset) % 12

        # If Jupiter is in same sign as L1, is it "aspected"? Usually "associated".
        # Text says "aspected by Jupiter". Often includes conjunction in broad sense, or specifically drishti.
        # Let's count conjunction or aspect.

        if ju_sign == l1_sign:
            return True  # Conjunction

        if l1_sign in aspects:
            return True  # Aspect

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [43, 118, 186, 239, 360] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [57, 58, 59] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [214, 230, 399] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [99, 145] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [292, 293] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [14] (1 hits) — LOW-MEDIUM: project notes

## devendra yoga  
`_check_devendra(ctx)` — def line 5565–5618, dispatch line 224. DB category: Named; system: Parashara

**DB rule:** Fixed Lagna (Fixed Signs) AND Exchange between Lagna/11th Lords AND Exchange between 2nd/10th Lords.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': 'Raja Yogas'}]

**Citations in code:** Devendra Yoga - BPHS Chapter 36

**Strength calc present:** False; helpers: all, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_devendra(self, ctx):
        """
        Devendra Yoga - BPHS Chapter 36
        Formation: Fixed Lagna (Fixed Signs) AND Exchange between Lagna/11th Lords AND Exchange between 2nd/10th Lords.
        Named after the King of Gods (Indra).
        Effects: The native becomes a ruler of men, comparable to Indra; possesses immense wealth (2nd/11th connection);
        enjoys a high reputation; commands vast resources; is beautiful or attractive; and has a regal demeanor.
        It creates a powerful link between Self (1st), Gains (11th), Wealth (2nd), and Career (10th).
        Context: Indra is the deity of thunder, rain, and the heavens, symbolizing supreme sovereignty.
        """
        # Check for Fixed Lagna (Taurus=1, Leo=4, Scorpio=7, Aquarius=10)
        fixed_signs = FIXED_SIGNS
        if ctx["asc_sign"] not in fixed_signs:
            return False

        # Get house lords
        l1_lord = get_house_lord(1, ctx["asc_sign"])
        l11_lord = get_house_lord(11, ctx["asc_sign"])
        l2_lord = get_house_lord(2, ctx["asc_sign"])
        l10_lord = get_house_lord(10, ctx["asc_sign"])

        if not all([l1_lord, l11_lord, l2_lord, l10_lord]):
            return False

        # Check if l1_lord is in position of l11_lord and vice versa (exchange)
        l1_lord_pos = ctx["planets"].get(l1_lord)
        l11_lord_pos = ctx["planets"].get(l11_lord)
        l2_lord_pos = ctx["planets"].get(l2_lord)
        l10_lord_pos = ctx["planets"].get(l10_lord)

        if not all([l1_lord_pos, l11_lord_pos, l2_lord_pos, l10_lord_pos]):
            return False

        # Check exchange between Lagna (1st) and 11th lords
        l1_house_from_l11 = get_house_num_from_lagna(
            get_sign(l1_lord_pos), ctx["asc_sign"]
        )
        l11_house_from_l1 = get_house_num_from_lagna(
            get_sign(l11_lord_pos), ctx["asc_sign"]
        )

        exchange_1_11 = l1_house_from_l11 == 11 and l11_house_from_l1 == 1

        # Check exchange between 2nd and 10th lords
        l2_house_from_l10 = get_house_num_from_lagna(
            get_sign(l2_lord_pos), ctx["asc_sign"]
        )
        l10_house_from_l2 = get_house_num_from_lagna(
            get_sign(l10_lord_pos), ctx["asc_sign"]
        )

        exchange_2_10 = l2_house_from_l10 == 10 and l10_house_from_l2 == 2

        return exchange_1_11 and exchange_2_10
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [20] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [71] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/lists/strict_audit_v2_report.txt` lines [5] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/deep_audit_v3_full_list.txt` lines [91] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/batch13_targets.txt` lines [8] (1 hits) — META: lists/logs/reports, not rule sources

## harihara brahma yoga  
`_check_brahma_specific(ctx)` — def line 7334–7346, dispatch line 250. DB category: Named; system: Parashara

**DB rule:** Benefics in 2/8/12 from 2nd Lord (Hari) AND Benefics in 4/8/9 from 7th Lord (Hara) AND Benefics in 4/10/11 from Lagna Lord (Brahma).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36 (Verses 35-36)'}]

**FLAGS:**
- method _check_brahma_specific shared by 2 different yoga names: harihara brahma yoga, brahma yoga (specific)
- name/method mismatch: 'harihara brahma yoga' dispatched to _check_brahma_specific('ctx',) — verify intended rule

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brahma_specific(self, ctx):
        l9 = get_house_lord(9, ctx["asc_sign"])
        l9_sign = get_sign(ctx["planets"].get(l9, 0))
        if get_house_num_from_lagna(
            get_sign(ctx["planets"].get("Jupiter", 0)), l9_sign
        ) in [1, 4, 7, 10]:
            l2 = get_house_lord(2, ctx["asc_sign"])
            l2_sign = get_sign(ctx["planets"].get(l2, 0))
            l11 = get_house_lord(11, ctx["asc_sign"])
            return get_house_num_from_lagna(
                get_sign(ctx["planets"].get(l11, 0)), l2_sign
            ) in [1, 4, 7, 10]
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [75, 77, 83, 411] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/bphs-audit.md` lines [37, 71] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [117, 118] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part15.md` lines [81] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [33] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [153] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kahala yoga  
`_check_kahala(ctx)` — def line 1559–1585, dispatch line 252. DB category: Named; system: Parashara

**DB rule:** (Lords of 4th and 9th in Mutual Kendras AND Lagna Lord strong) OR (4th Lord Exalted/Own conjoined 10th Lord).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '36'}]

**Citations in code:** Kahala Yoga ('Drum') - BPHS Ch 36

**Strength calc present:** True; helpers: _is_strong, check_kendra, get_house_lord, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kahala(self, ctx):
        """
        Kahala Yoga ('Drum') - BPHS Ch 36
        Formation: Two variants exist: (1) The 4th Lord and 9th Lord are in mutual Kendra positions (1, 4, 7, 10 from each other)
        AND the Lagna Lord is strong. (2) The 4th Lord is Exalted or in its Own Sign AND is conjoined with the 10th Lord.
        Effects: The native is aggressive; daring; head of a village/army or organization; wealthy; commands resources.
        Context: Combines heart/home (4th) with fortune (9th) or career (10th) to create a leader with emotional/foundational strength.
        """
        # Rule: Lords of 4th and 9th in mutual Kendras, AND Lagna Lord is strong.
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not self._is_strong(l1, ctx):
            return False

        l4 = get_house_lord(4, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])

        if not l4 or not l9:
            return False
        l4_lon = ctx["planets"].get(l4)
        l9_lon = ctx["planets"].get(l9)

        if not l4_lon or not l9_lon:
            return False

        # Check mutual kendra
        dist = ((get_sign(l4_lon) - get_sign(l9_lon)) % 12) + 1
        return check_kendra(dist)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [57, 59, 60, 61] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [283, 363, 381] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [19, 50] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [129, 130] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [34] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [157] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## khadga  
`_check_khadga(ctx)` — def line 3477–3508, dispatch line 266. DB category: Raja; system: Parashara

**DB rule:** 9th lord in 2nd house AND 2nd lord in 9th house (mutual exchange/Parivartana). Named 'Sword' - cuts through obstacles. Links wealth with fortune.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Strength calc present:** True; helpers: check_kendra, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_khadga(self, ctx):
        # Rule: 2nd Lord in 9th, 9th Lord in 2nd, and Lagna Lord in a Kendra.
        # This is a Parivartana between 2nd and 9th + L1 strength.

        l2 = get_house_lord(2, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        if not (l2 and l9 and l1):
            return False
        if not (l2 in ctx["planets"] and l9 in ctx["planets"] and l1 in ctx["planets"]):
            return False

        # Check L2 in 9th
        l2_sign = get_sign(ctx["planets"][l2])
        l2_house = get_house_num_from_lagna(l2_sign, ctx["asc_sign"])
        if l2_house != 9:
            return False

        # Check L9 in 2nd
        l9_sign = get_sign(ctx["planets"][l9])
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        if l9_house != 2:
            return False

        # Check L1 in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [159, 160] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [41] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [196] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-deepseek.md` lines [156] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [123] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [70] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kurma yoga  
`_check_kurma(ctx)` — def line 2728–2784, dispatch line 270. DB category: Named; system: Parashara

**DB rule:** Benefics in 5th, 6th, and 7th Houses occuping Own/Exaltation/Friendly Signs. (Alternate: Malefics in 1/3/11 in Own/Exaltation).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '35'}]

**FLAGS:**
- KNOWN ISSUE: can never fire. Code requires a dignified benefic in EACH of 5th,6th,7th AND a malefic (Sun/Mars/Saturn) in own/exalt (Moolatrikona excluded, so Sun in Leo 0-20° fails) in EACH of 1st,3rd,11th. Mercury (≤28°) and Venus (≤47°) from the Sun cannot sit in 5-7 when Sun is in 1/11; with Sun in 3rd only Leo-Sun/Gemini-lagna works (Venus Libra 5th) and then 6th=Scorpio has no benefic that is own/exalted/MT → astronomically impossible. Classical text (BPHS/Phaladeepika 6.x) speaks of benefics in 5,6,7 collectively with dignity; per-house occupancy is an implementation over-constraint. Also docstring says 'friendly sign' but code omits Friend.

**Citations in code:** Formation per BPHS: | Kurma Yoga ('Tortoise') - BPHS Ch 35 (Named Yogas)

**Strength calc present:** False; helpers: all, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kurma(self, ctx):
        """
        Kurma Yoga ('Tortoise') - BPHS Ch 35 (Named Yogas)
        Named after Lord Vishnu's Kurma avatar, symbolizing stability and patience.

        Formation per BPHS:
        - Natural benefics (Jupiter, Venus, Mercury, Moon) in 5th, 6th, 7th houses
          AND these benefics must be in own/exaltation/friendly sign
        - Natural malefics (Sun, Mars, Saturn) in 1st, 3rd, 11th houses
          AND these malefics must be in own/exaltation sign

        Effects: The native is kingly, wealthy, grateful, happy, helpful.
        """
        benefic_houses = [5, 6, 7]
        malefic_houses = [1, 3, 11]

        # Track which houses have qualifying benefics
        benefic_in_target = {5: False, 6: False, 7: False}
        for b in NATURAL_BENEFICS:
            if b not in ctx["planets"]:
                continue
            b_lon = ctx["planets"][b]
            s = get_sign(b_lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h in benefic_houses:
                # Check dignity: Own, Exalted, or Moolatrikona
                dig = get_planet_dignity(b, b_lon)
                if dig in ["Exalted", "Own", "Moolatrikona"]:
                    benefic_in_target[h] = True

        # Must have at least benefics in ALL THREE target houses (5, 6, 7)
        if not all(benefic_in_target.values()):
            return False

        # Track which houses have qualifying malefics
        malefic_in_target = {1: False, 3: False, 11: False}
        for m in NATURAL_MALEFICS:
            if m in ["Rahu", "Ketu"]:
                continue  # Nodes excluded for Kurma
            if m not in ctx["planets"]:
                continue
            m_lon = ctx["planets"][m]
            s = get_sign(m_lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h in malefic_houses:
                # Check dignity: Own or Exalted only (stricter rule for malefics)
                dig = get_planet_dignity(m, m_lon)
                if dig in ["Exalted", "Own"]:
                    malefic_in_target[h] = True

        # Must have at least malefics in ALL THREE target houses (1, 3, 11)
        if not all(malefic_in_target.values()):
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/data/reports/researchs/grok.md` lines [42, 96, 106, 107, 185, 188] (11 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/comprehensive_astrology_reference_part12.md` lines [68] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [43] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/qwen-research.md` lines [520] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/occults/z.md` lines [153] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/gemini.md` lines [241] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## kusuma yoga  
`_check_kusuma(ctx)` — def line 3638–3669, dispatch line 272. DB category: Classical/BPHS; system: Parashara

**DB rule:** Fixed Lagna (Taurus/Leo/Scorpio/Aquarius) AND Venus in Kendra AND Moon in Trikona with Benefic AND Saturn in 10th.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36 (Verses 29-30)'}]

**Citations in code:** Kusuma Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kusuma(self, ctx):
        """
        Kusuma Yoga - BPHS Ch 36
        Formation: Fixed Lagna (Taurus/Leo/Scorpio/Aquarius) AND Venus in Kendra
        AND Moon in Trikona with Benefic AND Saturn in 10th House.
        Effects: The native acts like a king; charitable and wealthy;
        enjoys pleasures; has spotless reputation.
        """
        # Rule: Venus in Kendra, Moon in Trikona, Saturn in 10th.
        ven = ctx["planets"].get("Venus")
        mon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")

        if not (ven and mon and sat):
            return False

        # Check Venus in Kendra
        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if not check_kendra(ven_house):
            return False

        # Check Moon in Trikona (1, 5, 9)
        mon_house = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if mon_house not in [1, 5, 9]:
            return False

        # Check Saturn in 10th
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if sat_house != 10:
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [159, 161, 162, 163, 427, 429] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/misc/my-chart.md` lines [136, 137, 138, 142] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [1, 204] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/audit-by-chatgpt .md` lines [328, 363] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [44] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [71] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## lakshmi yoga  
`_check_lakshmi(ctx)` — def line 1084–1113, dispatch line 278. DB category: Raja; system: Parashara

**DB rule:** 9th lord in Kendra (1/4/7/10) in own/exalted/moolatrikona AND Lagna Lord strong. Named after Goddess Lakshmi - grants wealth, fortune, virtue.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Lakshmi Yoga - BPHS Ch 36

**Strength calc present:** True; helpers: _is_strong, check_kendra, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_lakshmi(self, ctx):
        """
        Lakshmi Yoga - BPHS Ch 36
        Formation: The 9th lord (lord of fortune/dharma) is in a Kendra (1/4/7/10);
        AND the 9th lord is in Moolatrikona, own sign, or exaltation;
        AND the Lagna Lord is strong (endowed with strength).
        Effects: The native is charming and attractive; virtuous and ethical in conduct;
        attains kingly status or great authority; blessed with many sons and progeny;
        accumulates abundant wealth; achieves lasting fame and recognition;
        possesses high moral merits; enjoys the complete blessings of Goddess Lakshmi.
        """
        # L9 in Kendra in Own/Exalt/Mool + L1 Strong
        l9 = get_house_lord(9, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        # Check L1 Strength
        if not self._is_strong(l1, ctx):
            return False

        # Check L9
        l9_lon = ctx["planets"].get(l9)
        if not l9_lon:
            return False
        if not self._is_strong(l9, ctx):
            return False  # Must be in dignity

        # Check L9 in Kendra
        s = get_sign(l9_lon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        return check_kendra(h)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [47, 149, 197] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [147, 149, 150] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [128, 130] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [115, 117] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [200, 266] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-deepseek.md` lines [18, 54] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## mahabhagya  
`_check_mahabhagya(ctx)` — def line 3510–3597, dispatch line 282. DB category: Named; system: Parashara

**DB rule:** MALES: Day birth + Lagna/Sun/Moon all in ODD signs. FEMALES: Night birth + Lagna/Sun/Moon all in EVEN signs. Gender-specific formation for great fortune.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** # Sun traverses 12 -> 1 (sunrise) -> 10 (noon) -> 7 (sunset)? | Mahabhagya Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_mahabhagya(self, ctx):
        """
        Mahabhagya Yoga - BPHS Ch 36
        Formation: MALES: Day birth + Lagna/Sun/Moon all in ODD signs.
        FEMALES: Night birth + Lagna/Sun/Moon all in EVEN signs.
        Effects: The native is blessed with immense luck and fortune from birth;
        often born into wealthy families; possesses charming, attractive personality;
        uninterrupted educational journey; continuous flow of wealth and money;
        lives a luxurious, comfortable life; good character and compassionate nature;
        harmonious married life; happiness from children.
        """
        # Rule:
        # Male: Day birth, Sun/Moon/Asc in Odd signs.
        # Female: Night birth, Sun/Moon/Asc in Even signs.
        # Note: We don't have gender or exact Day/Night boolean in ctx yet.
        # We will infer Day/Night from Sun's position relative to Ascendant (Approx).
        # Sun in Houses 7, 8, 9, 10, 11, 12 => Day (visible above horizon, roughly).
        # Sun in Houses 1, 2, 3, 4, 5, 6 => Night (below horizon).
        # Note: This is an approximation. House 1/7 can be twilight.
        # A better check would be distinct. simpler: Return True if *either* condition set matches.

        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        asc_sign = ctx["asc_sign"]

        if not sun or not moon:
            return False

        sun_sign = get_sign(sun)
        moon_sign = get_sign(moon)

        # Calculate Sun House to approximate Day/Night
        sun_house = get_house_num_from_lagna(sun_sign, asc_sign)
        # Roughly: 7 to 12 is Day, 1 to 6 is Night.
        # (Technically Sun in 1st can be Day if just risen, but we stick to broadly accepted house positions for day/night differentiation in absence of sunset times).
        # Actually classical texts say: Sun in 1-7 is Day? No, Ascendant is East.
        # 1st house is Eastern Horizon. 7th is Western.
        # Sun traverses 12 -> 1 (sunrise) -> 10 (noon) -> 7 (sunset)?
        # Wait, diurnal motion is clockwise in houses?
        # Sun rises in 1st, moves to 12th, 11th, 10th (Noon), 9th... 7th (Sunset).
        # So Sun in 12, 11, 10, 9, 8, 7 is DAY.
        # Sun in 6, 5, 4, 3, 2, 1 is NIGHT.
        # Wait, Sun in 1st is sunrise.

        # Let's adjust: Sun in 1 could be day or night.
        # Let's check the logic: 10th is Noon. 7th is Sunset.
        # So 7 to 12 (roughly) is visible sky? No.
        # 1 (Rise) -> 12 -> ... -> 7 (Set).
        # So 8, 9, 10, 11, 12, 1 are Day?
        # 10 is MC (Noon).
        # So houses 7,8,9,10,11,12 are the visible hemisphere. Yes.
        # Houses 1,2,3,4,5,6 are invisible.
        # So Sun in 7-12 is Day.

        # But wait, Sun rises in 1. So 1 contains the Sunrise.
        # For Mahabhagya, exact IsDay is crucial. Without it, verifying is hard.
        # I will check for consistency:
        # Male pattern: Sun/Moon/Asc Odd.
        # Female pattern: Sun/Moon/Asc Even.
        # If one of these sign patterns matches, I will return True and note assumption.

        # Check Odd Signs (Male Pattern)
        (
            (sun_sign % 2 == 0) and (moon_sign % 2 == 0) and (asc_sign % 2 == 0)
        )  # 0-indexed: Aries=0(Odd), Taurus=1(Even)
        # Wait. Aries=0. 0 is Even number, but Aries is Odd sign (1).
        # Pattern:
        # 0 (Aries) -> Odd
        # 1 (Taurus) -> Even
        # 2 (Gemini) -> Odd
        # So even index = Odd Sign. Odd index = Even Sign.

        all_odd = (sun_sign % 2 == 0) and (moon_sign % 2 == 0) and (asc_sign % 2 == 0)
        all_even = (sun_sign % 2 != 0) and (moon_sign % 2 != 0) and (asc_sign % 2 != 0)

        if all_odd:
            # Requires Day Birth
            # Assume Day if Sun in 7-12
            return (
                sun_house in [7, 8, 9, 10, 11, 12] or sun_house == 1
            )  # Allow 1 for sunrise

        if all_even:
            # Requires Night Birth
            # Sun in 1-6 (excluding 1 if we count it as day?)
            return sun_house in [2, 3, 4, 5, 6]

        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/grok.md` lines [3, 13, 48, 149] (4 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [172, 173] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [49] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [26] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [137] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [71] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## makuta yoga  
`_check_makuta(ctx)` — def line 7066–7102, dispatch line 284. DB category: Named; system: Parashara

**DB rule:** Jupiter in 9th from 9th Lord AND Benefic in 9th from Jupiter AND Saturn in 10th House.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Classic/BPHS', 'chapter': 'Raja Yogas'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_makuta(self, ctx):
        """
        Makuta Yoga ('Crown')
        1. Jup in 9th from 9th Lord.
        2. Benefic in 9th from Jup.
        3. Sat in 10th.
        """
        # 3. Sat in 10th
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False
        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if h_sat != 10:
            return False

        # 1. Jup in 9th from 9th Lord
        l9 = get_house_lord(9, ctx["asc_sign"])
        if not l9 or l9 not in ctx["planets"]:
            return False

        l9_sign = get_sign(ctx["planets"][l9])
        h_jup_from_l9 = ((get_sign(ctx["planets"].get("Jupiter")) - l9_sign) % 12) + 1
        if h_jup_from_l9 != 9:
            return False

        # 2. Benefic in 9th from Jup
        jup_sign = get_sign(ctx["planets"].get("Jupiter"))
        target_sign = (jup_sign + 8) % 12  # 9th sign from Jupiter

        has_benefic = False
        for ben in NATURAL_BENEFICS:
            if ben in ctx["planets"]:
                if get_sign(ctx["planets"][ben]) == target_sign:
                    has_benefic = True
                    break

        return has_benefic
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [50] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [71] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/lists/strict_audit_v2_report.txt` lines [5] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/deep_audit_v3_full_list.txt` lines [217] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/batch13_targets.txt` lines [9] (1 hits) — META: lists/logs/reports, not rule sources

## matsya yoga  
`_check_matsya(ctx)` — def line 2665–2726, dispatch line 288. DB category: Named; system: Parashara

**DB rule:** Benefics in Lagna and 9th House AND Malefics in 4th and 8th Houses AND Mixed planets in 5th House.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_matsya(self, ctx):
        # Rule: Benefics in Lagna/9th, Malefics in 4th/8th, mixed planets in 5th
        benefics = ["Jupiter", "Venus", "Mercury"]
        malefics = ["Sun", "Mars", "Saturn"]

        # Check benefics in 1 and 9
        benefic_in_1 = False
        benefic_in_9 = False
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 1:
                    benefic_in_1 = True
                if h == 9:
                    benefic_in_9 = True

        if not (benefic_in_1 and benefic_in_9):
            return False

        # Check malefics in 4 and 8
        malefic_in_4 = False
        malefic_in_8 = False
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 4:
                    malefic_in_4 = True
                if h == 8:
                    malefic_in_8 = True

        if not (malefic_in_4 and malefic_in_8):
            return False

        # Check mixed planets (both benefic and malefic) in 5th
        # "Mixed" implies at least one of each type
        has_benefic_in_5 = False
        has_malefic_in_5 = False

        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 5:
                    has_benefic_in_5 = True

        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 5:
                    has_malefic_in_5 = True

        # Moon is natural benefic, check if in 5th
        if "Moon" in ctx["planets"]:
            s = get_sign(ctx["planets"]["Moon"])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 5:
                has_benefic_in_5 = True

        return has_benefic_in_5 and has_malefic_in_5
```
</details>

**tests/ hints:**
- `tests/docs/sources/occults/occult.md` lines [323, 326, 339, 536] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [170, 171, 183, 184] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/claude.md` lines [196, 633] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/z.md` lines [80, 153] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [101, 154] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [121, 237] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## mridanga  
`_check_mridanga(ctx)` — def line 1307–1335, dispatch line 290. DB category: Named; system: Parashara

**DB rule:** Lagna Lord STRONG (own/exalted) AND other planets in Kendras/Konas or own/exalted signs. Named after royal drum - announces kingly status and recognition.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** # BPHS: L1 Strong + Planets in Own/Exalt in Kendras/Trikonas.

**Strength calc present:** True; helpers: _is_strong, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_mridanga(self, ctx):
        # Rule: Lagna Lord strong, and other planets in own/exaltation signs in Kendras/Trikonas.
        # "Other planets" - how many? Usually implies significant strength across chart.
        # BPHS: L1 Strong + Planets in Own/Exalt in Kendras/Trikonas.
        # Let's require L1 Strong AND at least 2 other planets Strong in Kendra/Trikona.

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not self._is_strong(l1, ctx):
            return False

        strong_others_count = 0
        valid_houses = [1, 4, 7, 10, 5, 9]

        for p, lon in ctx["planets"].items():
            if p == l1:
                continue
            if p not in YOGA_PLANETS:
                continue

            # Check Strength
            dig = get_planet_dignity(p, lon)
            if dig in ["Exalted", "Own", "Moolatrikona"]:
                # Check House
                s = get_sign(lon)
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in valid_houses:
                    strong_others_count += 1

        return strong_others_count >= 2
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [188, 189] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [53] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [207] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [179] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/list-by-deepseek.md` lines [42] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [136] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## parvata yoga  
`_check_parvata(ctx)` — def line 1587–1624, dispatch line 304. DB category: Raja; system: Parashara

**DB rule:** Benefics in Kendras + 6th/8th houses empty or only benefics, OR Lagna lord and 12th lord in mutual Kendras with benefic aspects. Named 'Mountain' - stable eminence.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Strength calc present:** False; helpers: _is_house_safe, check_kendra, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parvata(self, ctx):
        # Rule: Benefics in Kendras (all? or just present?), AND 6th/8th vacant or occupied ONLY by benefics.
        # Strict Parvata: Benefics occupy the Kendras (plural implies significant presence), AND 6/8 clean.
        # Helper for "House Vacant or Benefic Only"

        # Option 1: Benefics in Kendras + 6/8 Free/Benefic
        opt1 = False
        if self._is_house_safe(6, ctx) and self._is_house_safe(8, ctx):
            has_benefic_in_kendra = False
            valid_kendras = KENDRA_HOUSES
            for p in NATURAL_BENEFICS:
                if p not in ctx["planets"]:
                    continue
                s = get_sign(ctx["planets"][p])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in valid_kendras:
                    has_benefic_in_kendra = True
                    break
            if has_benefic_in_kendra:
                opt1 = True

        if opt1:
            return True

        # Option 2: Lagna Lord and 12th Lord in Mutual Kendras
        l1 = get_house_lord(1, ctx["asc_sign"])
        l12 = get_house_lord(12, ctx["asc_sign"])

        if l1 and l12 and l1 in ctx["planets"] and l12 in ctx["planets"]:
            l1_lon = ctx["planets"][l1]
            l12_lon = ctx["planets"][l12]

            # Check if they are in Kendras from each other
            dist = ((get_sign(l1_lon) - get_sign(l12_lon)) % 12) + 1
            if check_kendra(dist):
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [51, 53, 54, 55, 60, 61] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [278, 363, 381] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/reports/researchs/grok.md` lines [86, 275] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [208, 209] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [60] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [151] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## sarada yoga  
`_check_sarada(ctx)` — def line 4919–4961, dispatch line 318. DB category: Classical/BPHS; system: Parashara

**DB rule:** 10th Lord in 5th House AND (Mercury OR Sun) in a Kendra (1/4/7/10).

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Shuka Nadi', 'chapter': 'Classical Tradition'}]

**Citations in code:** Sarada Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: check_kendra, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sarada(self, ctx):
        """
        Sarada Yoga - BPHS Ch 36
        Formation: 10th Lord in 5th house AND Mercury/Jupiter in Kendra AND Sun strong (in own sign Leo or exalted in Aries).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Combines career (10th) with creativity/intellect (5th) and wisdom (Mercury/Jupiter) with solar vitality.
        """
        # 1. 10th Lord in 5th house
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l10 or l10 not in ctx["planets"]:
            return False

        l10_h = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if l10_h != 5:
            return False

        # 2. Mercury or Jupiter in Kendra
        mer = ctx["planets"].get("Mercury")
        jup = ctx["planets"].get("Jupiter")

        mer_in_kendra = False
        jup_in_kendra = False

        if mer:
            h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
            mer_in_kendra = check_kendra(h)
        if jup:
            h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
            jup_in_kendra = check_kendra(h)

        if not (mer_in_kendra or jup_in_kendra):
            return False

        # 3. Sun strong (own sign Leo or exalted in Aries)
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False
        sun_sign = get_sign(sun)
        # Leo = 4, Aries = 0
        sun_strong = sun_sign in [0, 4]

        return sun_strong
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [186, 252, 323, 361] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [67] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [351] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/bphs-audit.md` lines [41] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [76] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [31] (1 hits) — LOW-MEDIUM: project notes

## shankha yoga  
`_check_shankha(ctx)` — def line 1225–1265, dispatch line 330. DB category: Raja; system: Parashara

**DB rule:** 5th lord and 6th lord in mutual Kendras from each other + Lagna lord strong. Named 'Conch Shell' - dharmic life and auspicious fortune.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Shankha Yoga ('Conch') - BPHS Ch 36

**Strength calc present:** False; helpers: _is_strong, check_kendra, check_movable, get_house_lord, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shankha(self, ctx):
        """
        Shankha Yoga ('Conch') - BPHS Ch 36
        Formation: Two variants exist: (1) Lagna Lord strong AND 5th Lord and 6th Lord in mutual Kendra positions (1/4/7/10 from each other).
        (2) Lagna Lord and 10th Lord in Movable signs AND 9th Lord strong.
        Effects: The native is wealthy and prosperous; enjoys material comforts and luxuries;
        has a good reputation and is respected; gains from foreign lands or international activities;
        enjoys success in business or professional life; may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through intellectual or scholarly pursuits (5th) over obstacles/enemies (6th);
        has a commanding presence and authority;
        may be involved in education, research, or medical fields.
        Context: Combines intelligence/creativity (5th) with the ability to overcome obstacles (6th) under strong self (Lagna).
        """
        # Rule 1: L1 Strong + L5/L6 in Mutual Kendras (1/4/7/10 from each other)
        # Rule 2: L1 & L10 in Movable + L9 Strong
        l1 = get_house_lord(1, ctx["asc_sign"])
        if self._is_strong(l1, ctx):
            l5 = get_house_lord(5, ctx["asc_sign"])
            l6 = get_house_lord(6, ctx["asc_sign"])
            if l5 and l6:
                l5_lon = ctx["planets"].get(l5)
                l6_lon = ctx["planets"].get(l6)
                if l5_lon and l6_lon:
                    dist = ((get_sign(l5_lon) - get_sign(l6_lon)) % 12) + 1
                    if check_kendra(dist):
                        return True

        # Rule 2
        l10 = get_house_lord(10, ctx["asc_sign"])
        l1_lon = ctx["planets"].get(l1)
        l10_lon = ctx["planets"].get(l10)
        l9 = get_house_lord(9, ctx["asc_sign"])

        if l1_lon and l10_lon and self._is_strong(l9, ctx):
            s1 = get_sign(l1_lon)
            s10 = get_sign(l10_lon)
            if check_movable(s1) and check_movable(s10):
                return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [267, 268] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [73] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [169] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/z.md` lines [164] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-chatgpt.md` lines [44] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-deepseek.md` lines [43] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## srikantha yoga  
`_check_srikantha(ctx)` — def line 4324–4358, dispatch line 336. DB category: Named; system: Parashara

**DB rule:** Lagna Lord + Sun + Moon all in Kendra/Trikona AND in good dignity (Own/Exalted/Friendly).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Srikantha Yoga - BPHS

**Cancellation/affliction logic lines:** `if dig in ["Debilitated", "Enemy Sign"]:`

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_srikantha(self, ctx):
        """
        Srikantha Yoga - BPHS
        Formation: Lagna Lord, Sun, and Moon all in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND Strong (in own/exaltation/moolatrikona).
        Effects: The native is spiritually inclined and wise; possesses divine knowledge and understanding;
        has a good reputation and is respected; gains from spiritual or religious activities;
        enjoys success in spiritual or educational fields; may have connections with temples or religious institutions;
        possesses executive abilities and leadership qualities in spiritual matters;
        gains through devotion and spiritual practices;
        has a commanding presence in religious or philosophical discussions;
        may be involved in teaching or spreading spiritual knowledge.
        Context: Combines self (Lagna), soul (Sun), and mind (Moon) in powerful positions for spiritual advancement.
        """
        # Rule: Lagna Lord, Sun, Moon all in Kendra/Trikona & Strong (Exalted/Own/Friendly).
        targets = ["Sun", "Moon"]
        l1 = get_house_lord(1, ctx["asc_sign"])
        if l1:
            targets.append(l1)

        for p in targets:
            if p not in ctx["planets"]:
                return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            # Kendra or Trikona
            if not (check_kendra(h) or check_trikona(h)):
                return False

            # Dignity
            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]:
                return False

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [76] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [234] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/verification_checklist.md` lines [84] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [128] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/final_proof.txt` lines [6, 8] (2 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/duplicates_inspection.txt` lines [91, 93] (2 hits) — META: lists/logs/reports, not rule sources

## srinatha yoga  
`_check_srinatha(ctx)` — def line 3272–3309, dispatch line 338. DB category: Raja; system: Parashara

**DB rule:** 7th Lord Exalted in 10th House AND 10th Lord conjoined with 9th Lord.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': 'Raja Yogas'}]

**FLAGS:**
- method defined 2x at lines [1165, 3272]; only the last (line 3272) runs

**Citations in code:** Srinatha Yoga - BPHS Ch 36

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_srinatha(self, ctx):
        """
        Srinatha Yoga - BPHS Ch 36
        Formation: 7th Lord exalted in 10th house AND 9th Lord & 10th Lord are conjoined.
        Effects: The native is wealthy and prosperous; enjoys material comforts and luxuries;
        has a good reputation and is respected; gains from foreign lands or international activities;
        enjoys success in business or professional life; may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through partnerships or relationships;
        may be involved in trade, commerce, or diplomatic activities;
        has a commanding presence and authority.
        Context: Combines partnership (7th) with career (10th) and fortune (9th) to create material success.
        """
        # Rule: 7th Lord exalted in 10th house AND 9th Lord & 10th Lord are conjoined.
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]:
            return False

        # Check L7 exalted
        l7_lon = ctx["planets"][l7]
        if get_planet_dignity(l7, l7_lon) != "Exalted":
            return False

        # Check L7 in 10th
        l7_sign = get_sign(l7_lon)
        l7_house = get_house_num_from_lagna(l7_sign, ctx["asc_sign"])
        if l7_house != 10:
            return False

        # Check L9 and L10 conjunction
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False
        if l9 not in ctx["planets"] or l10 not in ctx["planets"]:
            return False

        return get_sign(ctx["planets"][l9]) == get_sign(ctx["planets"][l10])
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [44, 119, 186, 243, 360] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [3, 25] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [291, 292] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [85, 86] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [183] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## virinchi yoga  
`_check_virinchi(ctx)` — def line 4360–4419, dispatch line 366. DB category: Named; system: Parashara

**DB rule:** Jupiter, Saturn, and 5th Lord in Kendra (1/4/7/10) or Trikona (1/5/9) houses.

**DB cancellations:** ["If any of the three key planets (Jupiter, Saturn, 5th Lord) are combust, debilitated (without cancellation), or heavily afflicted by nodes (Rahu/Ketu), the yoga's full spiritual potency is reduced.", 'Placement in Dusthanas (6, 8, 12) for any of the three participants breaks the primary formation (since rule requires Kendra/Trikona).']

**DB strength conditions:** ['Strongest if planets are in their own, exalted, or Moolatrikona signs while being in Kendra/Trikona.', 'Connection (conjunction/aspect) between the involved planets enhances the coherence of the effects (e.g., Jupiter conjunct 5th Lord).', 'Participation of the Lagna Lord strengthens the personal applicability of the yoga.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Virinchi Yoga - BPHS Ch 36

**Cancellation/affliction logic lines:** `if dig in ["Debilitated", "Enemy Sign"]:`

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_virinchi(self, ctx):
        """
        Virinchi Yoga - BPHS Ch 36
        Formation: Jupiter, Saturn, and the 5th Lord all positioned in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND strong (in own/exaltation/moolatrikona).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Named after Brahma's creative power - grants creative and intellectual excellence.
        """
        # Rule: Jupiter, Saturn, 5th Lord all in Kendra/Trikona & Strong.
        l5 = get_house_lord(5, ctx["asc_sign"])
        targets = ["Jupiter", "Saturn"]
        if l5:
            targets.append(l5)

        for p in targets:
            if p not in ctx["planets"]:
                return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            if not (check_kendra(h) or check_trikona(h)):
                return False

            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]:
                return False

        return True

        # Rule:
        # Variant 1: 5th & 11th Lords exchange, Moon in 5th.
        # Variant 2: Mars in 3rd, Saturn in 12th... (Too specific)
        # We try Variant 1 (Parivartana 5-11 + Moon).

        l5 = get_house_lord(5, ctx["asc_sign"])
        l11 = get_house_lord(11, ctx["asc_sign"])
        if not l5 or not l11:
            return False

        p5 = ctx["planets"].get(l5)
        p11 = ctx["planets"].get(l11)
        if not p5 or not p11:
            return False

        s5 = get_sign(p5)
        s11 = get_sign(p11)

        h5 = get_house_num_from_lagna(s5, ctx["asc_sign"])
        h11 = get_house_num_from_lagna(s11, ctx["asc_sign"])

        # Exchange: L5 in 11, L11 in 5
        if h5 == 11 and h11 == 5:
            # Moon in 5th
            mon = ctx["planets"].get("Moon")
            if mon:
                hmon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
                if hmon == 5:
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [91] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [71] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [99] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [130] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/duplicates_inspection.txt` lines [107, 108, 109] (3 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/lists/all_yogas.txt` lines [138] (1 hits) — META: lists/logs/reports, not rule sources

## vishnu  
`_check_vishnu(ctx)` — def line 3090–3132, dispatch line 368. DB category: Named; system: Parashara

**DB rule:** Benefics in Kendras (1/4/7/10) OR Kendra lords strong and well-placed. Kendras are 'Vishnu Sthanas' - Lord Vishnu's houses of protection and preservation.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '36'}]

**Citations in code:** Vishnu Yoga (Trimurti) - BPHS Ch 36

**Strength calc present:** False; helpers: check_kendra, get_house_lord, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vishnu(self, ctx):
        """
        Vishnu Yoga (Trimurti) - BPHS Ch 36
        Formation: 9th Lord (Fortune/Dharma) exalted AND 10th Lord (Career/Action) in Kendra house OR with natural benefics (Jupiter/Venus/Mercury/Moon).
        Effects: The native is righteous and follows dharma; successful in career and professional life;
        gains through righteous means and ethical conduct;
        enjoys respect and recognition for work;
        may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through service to society or public welfare;
        has a balanced approach to duty and righteousness;
        may be involved in governance, administration, or public service;
        achieves success through systematic and ethical approaches.
        Context: Combines fortune/righteousness (9th) with career/action (10th) to create dharmic success.
        """
        # Rule: 9th Lord exalted + 10th Lord in Kendra or with Benefics
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])

        if not l9 or l9 not in ctx["planets"]:
            return False
        if not l10 or l10 not in ctx["planets"]:
            return False

        # L9 must be exalted
        if get_planet_dignity(l9, ctx["planets"][l9]) != "Exalted":
            return False

        # L10 in Kendra or with Benefics
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])

        # Check if in Kendra
        if check_kendra(l10_house):
            return True

        # Check if conjunct Benefics
        for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if b in ctx["planets"]:
                if get_sign(ctx["planets"][b]) == l10_sign:
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/qwen-research.md` lines [331, 934, 951, 982] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [92, 197] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [42, 188] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [78, 372] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/death.md` lines [140, 323] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [185, 266] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka

## sreemanta yoga  
`_check_sreemanta(ctx)` — def line 7169–7183, dispatch line 430. DB category: Dhana Yoga; system: Jaimini

**DB rule:** Moon OR Jupiter OR Venus in the 2nd house from Arudha Lagna (Koshapada). JUS 1.3.15.

**DB cancellations:** ['Malefics in 2nd from AL diminish or negate the yoga.', 'If the benefic is combust or debilitated without cancellation, results are reduced.']

**DB strength conditions:** ['Exalted benefic in 2nd from AL = dynastic wealth.', 'Multiple benefics (Moon + Jupiter + Venus) = extreme prosperity.']

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.3 (Sutra 15)'}]

**Strength calc present:** False; helpers: _get_arudha_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sreemanta(self, ctx):
        """
        Sreemanta Yoga
        Moon, Jupiter, or Venus in 2nd from Arudha Lagna (AL).
        """
        al_sign = self._get_arudha_lagna(ctx)

        # 2nd from AL
        target_sign = (al_sign + 1) % 12

        for p in ["Moon", "Jupiter", "Venus"]:
            if p in ctx["planets"]:
                if get_sign(ctx["planets"][p]) == target_sign:
                    return True
        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [3, 31, 45] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [289, 290] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [123] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [114] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [164] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/jaimini-audit.md` lines [14] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## paramparagat vivah yoga  
`_check_paramparagat_vivah(ctx)` — def line 7587–7606, dispatch line 440. DB category: Relationship; system: Bhrigu Samhita

**DB rule:** Moon in the 7th house aspected by Jupiter.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Yogavali', 'chapter': 'Karma Vipaka'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_paramparagat_vivah(self, ctx):
        # Rule: Moon in 7th house aspected by Jupiter.
        moon = ctx["planets"].get("Moon")
        jupiter = ctx["planets"].get("Jupiter")
        if not moon or not jupiter:
            return False

        # Moon in 7th
        h_moon = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if h_moon != 7:
            return False

        # Jupiter aspecting Moon (5, 7, 9)
        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        # Check standard aspects
        diff = (moon_sign - jup_sign) % 12
        if diff in [4, 6, 8]:  # 5th, 7th, 9th aspect (index diff 4, 6, 8)
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [128] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [48] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## dhenu yoga  
`_check_dhenu(ctx)` — def line 8083–8084, dispatch line 478. DB category: Bhava Yoga (House-based Fortune); system: Phaladeepika

**DB rule:** Benefic in **2nd House** AND Strong 2nd Lord; OR 2nd Lord is Strong and House has no Malefics. **Steady wealth replenishment.**

**DB cancellations:** ['If the wealth channel and its lords are heavily afflicted, results reduce into earning with struggle and poor retention.']

**DB strength conditions:** ['Stronger when Jupiter/Venus influence wealth houses and the relevant lord(s) are dignified and protected.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '46'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dhenu(self, ctx):
        return self._check_bhava_yoga_generic(2, ctx)
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [83, 84] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [157] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [125] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/bphs-audit.md` lines [16] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [26] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [112] (1 hits) — LOW-MEDIUM: project notes

## saurya yoga  
`_check_saurya(ctx)` — def line 8086–8087, dispatch line 480. DB category: Bhava Yoga (Power/Status); system: Phaladeepika

**DB rule:** Benefic in **3rd House** AND Strong 3rd Lord; OR 3rd Lord is Strong and House has no Malefics. **Leadership and valor.**

**DB cancellations:** ['If authority factors are heavily afflicted, valor can manifest as conflict, rashness, or ego troubles rather than stable status.']

**DB strength conditions:** ['Strong Sun and strong kendra support (especially 1st/10th axis) increases leadership manifestation.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '47'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_saurya(self, ctx):
        return self._check_bhava_yoga_generic(3, ctx)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [90] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## jaladhi yoga  
`_check_jaladhi(ctx)` — def line 8089–8090, dispatch line 482. DB category: Bhava Yoga (Abundance); system: Phaladeepika

**DB rule:** Benefic in **4th House** AND Strong 4th Lord; OR 4th Lord is Strong and House has no Malefics. **Oceanic abundance.**

**DB cancellations:** ['If the wealth/gains axis is severely afflicted, abundance becomes turbulent (wealth with instability, storms in the ocean).']

**DB strength conditions:** ['Stronger when benefics dominate and the gains/wealth lords are dignified and well-supported.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '48'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaladhi(self, ctx):
        return self._check_bhava_yoga_generic(4, ctx)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [91] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## astra yoga  
`_check_astra(ctx)` — def line 8092–8095, dispatch line 484. DB category: Bhava Yoga (Skill/Combat/Tools); system: Phaladeepika

**DB rule:** Benefic in **6th House** (or Strong Malefic) AND Strong 6th Lord. **Tactical intelligence and skill.**

**DB cancellations:** ['If the decisive/technical significators are severely afflicted, the ‘weapon’ energy can turn into injury, disputes, or self-harmful rashness rather than skill.']

**DB strength conditions:** ['Best when the key planets are strong and the yoga activates upachaya houses (3/6/10/11) for constructive mastery.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '50'}]

**FLAGS:**
- very short implementation (4 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_astra(self, ctx):
        # Astra (6th): Usually Malefics are good in 6th (Upachaya)?
        # But for "Bhava Good Yoga", it usually means strong/benefic.
        return self._check_bhava_yoga_generic(6, ctx)
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [93] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## kama yoga  
`_check_kama(ctx)` — def line 8097–8098, dispatch line 486. DB category: Bhava Yoga (Desire/Enjoyment); system: Phaladeepika

**DB rule:** Benefic in **7th House** AND Strong 7th Lord. **Worldly pleasures and fulfilled desire.**

**DB cancellations:** ['If pleasure significators are heavily afflicted, kama becomes dissatisfaction, scandal, or compulsive excess rather than happiness.']

**DB strength conditions:** ['Stronger and healthier when Venus is dignified and supported by Jupiter and a strong Moon.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '51'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kama(self, ctx):
        return self._check_bhava_yoga_generic(7, ctx)
```
</details>

**tests/ hints:**
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [395, 438, 522, 602, 608, 780] (6 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/chatgpt-research.md` lines [466, 645, 790] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/qwen.md` lines [710, 719] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part9.md` lines [16] (1 hits) — LOW-MEDIUM: project notes
- `tests/project_reference.md` lines [222] (1 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part8.md` lines [37] (1 hits) — LOW-MEDIUM: project notes

## asura yoga  
`_check_asura(ctx)` — def line 8100–8108, dispatch line 488. DB category: Bhava Yoga (Malefic Dominance); system: Phaladeepika

**DB rule:** **Malefics in 8th House** OR 8th Lord is Malefic and Strong. **Aggressive power and strategy.**

**DB cancellations:** ['Strong benefics in kendras/trikonas can convert Asura tendencies into disciplined leadership rather than destructiveness.']

**DB strength conditions:** ['Results intensify during the daśā/antardaśā of the dominating malefics and during harsh transits to key angles.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '52'}]

**Strength calc present:** False; helpers: any, get_planet_in_house

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_asura(self, ctx):
        # Asura (8th): 8th House Yoga.
        # Usually requires Malefics? Or Strong 8th Lord?
        # Check if Malefics in 8th or 8th Lord is Malefic and strong.
        occupants = get_planet_in_house(8, ctx["asc_sign"], ctx["planets"])
        has_malefic = any(p in NATURAL_MALEFICS for p in occupants)
        if has_malefic:
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/docs/sources/occults/z.md` lines [13, 43, 137] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [559, 1253] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/occults/occult.md` lines [30, 322] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/detabes/gemini.md` lines [9, 13] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [26] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/detabes/grok.md` lines [8] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## khyati yoga  
`_check_khyati(ctx)` — def line 8110–8111, dispatch line 490. DB category: Bhava Yoga (Fame/Reputation); system: Phaladeepika

**DB rule:** Benefic in **10th House** AND Strong 10th Lord. **Public renoun and lasting fame.**

**DB cancellations:** ['If public/reputation houses are severely damaged, fame can shift into notoriety or controversy.']

**DB strength conditions:** ['Best when benefics support the career/reputation axis and the relevant lord(s) are strong and unafflicted.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '54'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_bhava_yoga_generic

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_khyati(self, ctx):
        return self._check_bhava_yoga_generic(10, ctx)
```
</details>

## rashmi yoga  
`_check_rashmi_yoga(ctx)` — def line 7535–7585, dispatch line 498. DB category: Raja; system: Bhrigu Samhita

**DB rule:** Harmonic link/ray connection between Sun and Moon (distinct from Amavasya/Purnima) without Rahu/Ketu interference.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Samhita', 'chapter': 'Rashmi Context'}]

**Citations in code:** Rashmi Yoga (Bhrigu Nadi)

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_rashmi_yoga(self, ctx):
        """
        Rashmi Yoga (Bhrigu Nadi)
        Rule: Sun and Moon in Conjunction or Trine (1-5-9) interactions,
        free from Rahu/Ketu conjunctions.
        """
        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if not sun or not moon:
            return False

        # Check Node Interference
        rahu = ctx["planets"].get("Rahu")
        ketu = ctx["planets"].get("Ketu")

        sun_sign = get_sign(sun)
        moon_sign = get_sign(moon)

        if rahu:
            r_sign = get_sign(rahu)
            if r_sign == sun_sign or r_sign == moon_sign:
                return False
        if ketu:
            k_sign = get_sign(ketu)
            if k_sign == sun_sign or k_sign == moon_sign:
                return False

        # Check Harmony (Trine or Conjunction)
        # Conjunction
        if sun_sign == moon_sign:
            return True

        # Trine (1-5-9) -> Signs are same element (Fire/Earth/Air/Water)
        # or simply distance % 4 == 0? No.
        # Trine signs: 1,5,9 -> 0,4,8 index.
        # Signs: 0,1,2,3...
        # Same Triplicity: s1 % 3 == s2 % 3 ? No.
        # Fire: 0, 4, 8. (Diff 4)
        # Earth: 1, 5, 9.
        # Air: 2, 6, 10.
        # Water: 3, 7, 11.
        # So yes, s1 % 4 != s2 % 4 but...
        # Wait, Fire(0) -> Leo(4) -> Sag(8). (Step 4).
        # So s1 % 4 should be equal? No.
        # 0%4=0, 4%4=0, 8%4=0. Yes.
        # 1%4=1, 5%4=1, 9%4=1. Yes.

        if sun_sign % 4 == moon_sign % 4:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [23, 25, 27, 29, 32, 35] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part14.md` lines [21] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [129] (1 hits) — LOW-MEDIUM: project notes

## satkalatra yoga  
`_check_satkalatra_yoga(ctx)` — def line 7608–7648, dispatch line 500. DB category: Relationship; system: Bhrigu Samhita

**DB rule:** Lord of 7th house OR Venus associates (conjuncts/aspects) with Mercury or Jupiter.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Yogavali', 'chapter': 'Karma Vipaka'}]

**Strength calc present:** False; helpers: get_house_lord, get_sign, has_mutual_aspect, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_satkalatra_yoga(self, ctx):
        # Rule: Lord of 7th OR Venus associates (conjunct/aspect) with Mercury OR Jupiter.
        l7 = get_house_lord(7, ctx["asc_sign"])
        targets = []
        if l7:
            targets.append(l7)
        if "Venus" not in targets:
            targets.append("Venus")

        benefics = ["Mercury", "Jupiter"]

        for t in targets:
            if t not in ctx["planets"]:
                continue
            for b in benefics:
                if b not in ctx["planets"]:
                    continue
                if t == b:
                    continue  # Avoid self-association

                # Conjunction
                if is_conjunct(t, b, ctx["planets"]):
                    return True
                # Aspect (Mutual) - Simplified to mutual 1/7 here for association, or full aspect check
                if has_mutual_aspect(t, b, ctx["planets"]):
                    return True

                # One way aspect? "Associates" usually implies mutual or strong influence.
                # Let's check if Benefic aspects Target
                b_sign = get_sign(ctx["planets"][b])
                t_sign = get_sign(ctx["planets"][t])

                # Mercury: 7th aspect
                if b == "Mercury":
                    if (t_sign - b_sign) % 12 == 6:
                        return True
                # Jupiter: 5, 7, 9
                if b == "Jupiter":
                    if (t_sign - b_sign) % 12 in [4, 6, 8]:
                        return True
        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [130] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [45] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## subharya yoga  
`_check_subharya_yoga(ctx)` — def line 7650–7684, dispatch line 502. DB category: Relationship; system: Bhrigu Samhita

**DB rule:** **Lagna Lord strong** AND 2nd house supported by Benefics. **Marital bliss and wealth support.**

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'BPHS', 'chapter': 'Effects of 2nd House'}]

**Strength calc present:** True; helpers: _get_dignity, get_house_lord, get_planet_in_house, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_subharya_yoga(self, ctx):
        """
        Subharya Yoga: Lagna Lord strong AND 2nd house supported by Benefics.
        """
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]

        # 1. Lagna Lord Strength
        l1 = ctx["asc_lord"]
        l1_lon = planets[l1]
        l1_dig = self._get_dignity(l1, l1_lon, ctx)
        is_l1_strong = l1_dig in ["Exalted", "Own", "Moolatrikona", "Friend"]

        # 2. 2nd House Support
        # Check occupants
        occupants = get_planet_in_house(2, asc_sign, planets)
        benefics = [p for p in occupants if p in NATURAL_BENEFICS]

        # Check Lord of 2nd? (Definition says "supported by benefics", can mean occupants or lord strength)
        l2 = get_house_lord(2, asc_sign)
        l2_lon = planets[l2]
        l2_dig = self._get_dignity(l2, l2_lon, ctx)
        is_l2_strong = l2_dig in ["Exalted", "Own", "Friend"]

        if is_l1_strong and (len(benefics) > 0 or is_l2_strong):
            analysis = {
                "lagna_lord_strength": l1_dig,
                "second_house_benefics": benefics,
                "second_lord_strength": l2_dig,
                "is_formed": True,
                "note": "Auspicious combination of self-strength and domestic support.",
            }
            return analysis

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [131] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [42] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## bhu dhana yoga  
`_check_brihat_dhana(ctx)` — def line 6018–6036, dispatch line 504. DB category: Dhana; system: Nadi

**DB rule:** Venus + Rahu in Conjunction. Bhrigu Nandi Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**FLAGS:**
- method defined 2x at lines [4854, 6018]; only the last (line 6018) runs
- method _check_brihat_dhana shared by 3 different yoga names: vibhuka pravrajya yoga, bhu dhana yoga, brihat dhana yoga
- name/method mismatch: 'bhu dhana yoga' dispatched to _check_brihat_dhana('ctx',) — verify intended rule

**Citations in code:** Also considers strong connections to 2/11 per Bhrigu Nadi variants. | Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi

**Strength calc present:** False; helpers: is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi
        Formation: Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus conjunction.
        Also considers strong connections to 2/11 per Bhrigu Nadi variants.
        """
        # Rule 1: Venus + Rahu Conjunction
        ctx["planets"].get("Venus")
        ctx["planets"].get("Rahu")

        if is_conjunct("Venus", "Rahu", ctx["planets"]):
            return True

        # Rule 2: Jupiter + Venus Conjunction
        ctx["planets"].get("Jupiter")
        if is_conjunct("Jupiter", "Venus", ctx["planets"]):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [132] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [21] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [25] (1 hits) — META: lists/logs/reports, not rule sources

## brahmanda buddhi yoga  
`_check_brahmanda_buddhi(ctx)` — def line 6038–6076, dispatch line 506. DB category: Named; system: Nadi

**DB rule:** Mercury + Rahu in Conjunction. Bhrigu Nandi Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** Brahmanda Buddhi Yoga ('Cosmic Intelligence') - BPHS | Context: Brahmanda means 'cosmic universe' and Buddhi means 'intelligence' - grants understanding of universal principles.

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brahmanda_buddhi(self, ctx):
        """
        Brahmanda Buddhi Yoga ('Cosmic Intelligence') - BPHS
        Formation: Jupiter and Mercury in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND in their own, exaltation, or Moolatrikona signs.
        Effects: The native possesses cosmic intelligence and universal wisdom;
        has profound understanding of life's mysteries;
        excels in philosophical, scientific, or metaphysical studies;
        gains knowledge of higher truths and cosmic laws;
        may be involved in research, teaching, or spiritual pursuits;
        possesses exceptional analytical and cognitive abilities;
        understands complex concepts and systems;
        has intuitive insights into universal principles;
        may be drawn to cosmology, physics, or spiritual sciences;
        blessed with intellectual brilliance and wisdom.
        Context: Brahmanda means 'cosmic universe' and Buddhi means 'intelligence' - grants understanding of universal principles.
        """
        # This yoga involves Jupiter and Mercury in Kendra or Trikona houses in their own, exaltation, or Moolatrikona signs
        jup = ctx["planets"].get("Jupiter")
        mer = ctx["planets"].get("Mercury")

        if not jup or not mer:
            return False

        # Check if Jupiter and Mercury are in Kendra or Trikona houses
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        mer_house = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        # Check if both are in Kendra or Trikona
        jup_kt = check_kendra(jup_house) or check_trikona(jup_house)
        mer_kt = check_kendra(mer_house) or check_trikona(mer_house)

        # Also check if they are in their own or exaltation signs
        jup_dignity = get_planet_dignity("Jupiter", jup)
        mer_dignity = get_planet_dignity("Mercury", mer)

        jup_strong = jup_dignity in ["Exalted", "Own", "Moolatrikona"]
        mer_strong = mer_dignity in ["Exalted", "Own", "Moolatrikona"]

        return (jup_kt and mer_kt) and (jup_strong or mer_strong)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [133] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [22] (1 hits) — META: lists/logs/reports, not rule sources

## brihat dhana yoga  
`_check_brihat_dhana(ctx)` — def line 6018–6036, dispatch line 508. DB category: Dhana; system: Nadi

**DB rule:** Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus OR strong wealth-planet connections to 2/11. Bhrigu Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**FLAGS:**
- method defined 2x at lines [4854, 6018]; only the last (line 6018) runs
- method _check_brihat_dhana shared by 3 different yoga names: vibhuka pravrajya yoga, bhu dhana yoga, brihat dhana yoga

**Citations in code:** Also considers strong connections to 2/11 per Bhrigu Nadi variants. | Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi

**Strength calc present:** False; helpers: is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi
        Formation: Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus conjunction.
        Also considers strong connections to 2/11 per Bhrigu Nadi variants.
        """
        # Rule 1: Venus + Rahu Conjunction
        ctx["planets"].get("Venus")
        ctx["planets"].get("Rahu")

        if is_conjunct("Venus", "Rahu", ctx["planets"]):
            return True

        # Rule 2: Jupiter + Venus Conjunction
        ctx["planets"].get("Jupiter")
        if is_conjunct("Jupiter", "Venus", ctx["planets"]):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [134] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/misc/missing_yogas_part2.md` lines [35] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/nadi-audit.md` lines [26] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [125] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [34] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/lists/all_yogas.txt` lines [17] (1 hits) — META: lists/logs/reports, not rule sources

## dattatreya yoga  
`_check_dattatreya(ctx)` — def line 6108–6137, dispatch line 512. DB category: Named; system: Nadi

**DB rule:** Jupiter + Mercury + Sun in Conjunction OR 1-5-9 Trine. Bhrigu Nandi Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part III: Three Planet Combinations'}]

**Citations in code:** Dattatreya Yoga - Bhrigu Nandi Nadi

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dattatreya(self, ctx):
        """
        Dattatreya Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Mercury + Sun in Conjunction or 1-5-9 Trine relationship.
        Represents the Guru of Gurus (Dattatreya).
        """
        # Rule: Jup + Mer + Sun.
        # Check Conjunction OR Trines (Same Element signs).
        jup = ctx["planets"].get("Jupiter")
        mer = ctx["planets"].get("Mercury")
        sun = ctx["planets"].get("Sun")

        if not jup or not mer or not sun:
            return False

        s_jup = get_sign(jup)
        s_mer = get_sign(mer)
        s_sun = get_sign(sun)

        # Check if all 3 are in same element (Trine group)
        # Signs 0,4,8 (Fire); 1,5,9 (Earth); 2,6,10 (Air); 3,7,11 (Water)
        # Modulo 4 gives index in triplicity? No, Modulo 4 isn't standard triplicity.
        # Triplicity: 1,5,9. (Indices 0, 4, 8). Remainder mod 3?
        # 0%4=0. 4%4=0. 8%4=0. Yes, sign_index % 4 gives element group.

        g_jup = s_jup % 4
        g_mer = s_mer % 4
        g_sun = s_sun % 4

        return (g_jup == g_mer) and (g_mer == g_sun)
```
</details>

**tests/ hints:**
- `tests/docs/sources/occults/detabes/gemini.md` lines [118, 120, 121, 191, 239] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/occult.md` lines [214, 253] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [136] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/misc/missing_yogas_part2.md` lines [55] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/vivah_researches/grok.md` lines [122] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/audits/audit_verification_report.md` lines [39] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## guru gangadhara yoga  
`_check_hara_specific(ctx)` — def line 7358–7365, dispatch line 518. DB category: Named; system: Nadi

**DB rule:** Saturn, Moon, and Jupiter in Conjunction or Mutual Trines (1-5-9 relationship).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part III: Three Planet Combinations'}]

**FLAGS:**
- method _check_hara_specific shared by 3 different yoga names: hara yoga, guru gangadhara yoga, hara yoga (specific)
- name/method mismatch: 'guru gangadhara yoga' dispatched to _check_hara_specific('ctx',) — verify intended rule

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hara_specific(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        l10_sign = get_sign(ctx["planets"].get(l10, 0))
        l7 = get_house_lord(7, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        h7 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l7, 0)), l10_sign)
        h9 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l9, 0)), l10_sign)
        return h7 in [1, 4, 5, 7, 9, 10] and h9 in [1, 4, 5, 7, 9, 10]
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [139] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [27] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/nadi-audit.md` lines [38] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [39] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [126] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [115] (1 hits) — LOW-MEDIUM: project notes

## sanjeevani yoga  
`_check_sanjeevani(ctx)` — def line 4532–4549, dispatch line 524. DB category: Named; system: Nadi

**DB rule:** Jupiter and Venus in Conjunction (occupying the same sign).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** Sanjeevani Yoga ('Life-giving/Revival') - BPHS

**Strength calc present:** False; helpers: is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sanjeevani(self, ctx):
        """
        Sanjeevani Yoga ('Life-giving/Revival') - BPHS
        Formation: Jupiter and Venus in conjunction (same house/sign) OR mutual aspect OR strong connection.
        Effects: The native possesses healing and restorative abilities;
        has knowledge of medicines and therapeutic treatments;
        may be involved in medical, healing, or therapeutic professions;
        brings life and vitality to others;
        has the power to revive and rejuvenate;
        blessed with good health and longevity;
        may have expertise in Ayurveda, alternative medicine, or healing arts;
        brings hope and renewal to difficult situations;
        has a nurturing and life-supporting nature;
        may be involved in environmental conservation or life-sustaining activities.
        Context: Named after the mythological herb that revives the dead - grants life-giving and healing powers.
        """
        # Rule: Conjunction of Jupiter and Venus.
        return is_conjunct("Jupiter", "Venus", ctx["planets"])
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 39] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [142] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [26] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/nadi-audit.md` lines [37] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [128] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [125] (1 hits) — LOW-MEDIUM: project notes

## sharada yoga  
`_check_sharada(ctx)` — def line 4130–4180, dispatch line 528. DB category: Named; system: Nadi

**DB rule:** 10th Lord in 4th + 4th Lord in 10th (exchange) + Lagna Lord in Kendra + Moon in 5th/9th. Shuka Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Shuka Nadi', 'chapter': 'Vidya Yogas'}]

**Citations in code:** Sharada Yoga ('Blessing of Goddess Sharada/Saraswati') - Shuka Nadi Tradition

**Strength calc present:** False; helpers: all, check_kendra, get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sharada(self, ctx):
        """
        Sharada Yoga ('Blessing of Goddess Sharada/Saraswati') - Shuka Nadi Tradition
        Formation: (1) 10th Lord in the 4th House. (2) 4th Lord in the 10th House (Parivartana exchange).
        (3) Lagna Lord in a Kendra (1/4/7/10). (4) Moon in the 5th or 9th house.
        Effects: The native possesses unmatched scholarship; makes milestone contributions in knowledge fields;
        achieves king-like academic prominence; gains fame through learning and teaching;
        succeeds in education, research, or spiritual instruction; blessed by Goddess Saraswati (Sharada);
        combines career success with intellectual excellence; has emotional support for learning;
        creates a knowledge-action circuit through 4th/10th exchange;
        blessed with wisdom and practical application of knowledge.
        Context: Sharada is another name for Saraswati, emphasizing the autumn (Sharad) aspect of knowledge blooming.
        """
        # Rule: 10th Lord in 4th, 4th Lord in 10th (exchange), Lagna Lord in Kendra, Moon in 5th/9th.
        l10 = get_house_lord(10, ctx["asc_sign"])
        l4 = get_house_lord(4, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        if not all([l10, l4, l1]):
            return False
        if not all([l10 in ctx["planets"], l4 in ctx["planets"], l1 in ctx["planets"]]):
            return False

        # Check 10th Lord in 4th house
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])
        if l10_house != 4:
            return False

        # Check 4th Lord in 10th house
        l4_sign = get_sign(ctx["planets"][l4])
        l4_house = get_house_num_from_lagna(l4_sign, ctx["asc_sign"])
        if l4_house != 10:
            return False

        # Check Lagna Lord in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        # Check Moon in 5th or 9th
        moon = ctx["planets"].get("Moon")
        if not moon:
            return False
        moon_sign = get_sign(moon)
        moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
        if moon_house not in [5, 9]:
            return False

        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [101, 103, 324, 350] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [144] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [94] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/occults/detabes/gemini.md` lines [192] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/nadi-audit.md` lines [76] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [27] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## sivaraja yoga  
`_check_sivaraja(ctx)` — def line 7386–7407, dispatch line 532. DB category: Named; system: Nadi

**DB rule:** Jupiter and Sun in Conjunction (same sign) OR 1-5-9 Trine relationship. Bhrigu Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**FLAGS:**
- method defined 2x at lines [4182, 7386]; only the last (line 7386) runs

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_sivaraja(self, ctx):
        # Rule: Jupiter and Sun in Conjunction (same sign) OR 1-5-9 Trine.
        jup = ctx["planets"].get("Jupiter")
        sun = ctx["planets"].get("Sun")
        if not jup or not sun:
            return False

        j_sign = get_sign(jup)
        s_sign = get_sign(sun)

        # Conjunction
        if j_sign == s_sign:
            return True

        # Trine (1-5-9 relationship = 0, 4, 8 index diff)
        # Signs of same element are trined.
        if j_sign % 4 == s_sign % 4:  # Wait, trine is mod 4?
            # Fire: 0, 4, 8. 0%4=0. Yes.
            # Earth: 1, 5, 9. 1%4=1. Yes.
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/docs/audits/nadi-audit.md` lines [23, 24, 36, 48] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/sources/nadi.md` lines [25, 117] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 39] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [146] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [131] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [127] (1 hits) — LOW-MEDIUM: project notes

## tejo agni yoga  
`_check_tejo_agni(ctx)` — def line 6753–6772, dispatch line 536. DB category: Raja; system: Nadi

**DB rule:** Sun and Mars in Conjunction (Same Sign) or Mutual Aspect.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** Tejo Agni Yoga (Nadi) - Sun + Mars

**Strength calc present:** False; helpers: abs, get_sign, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_tejo_agni(self, ctx):
        """
        Tejo Agni Yoga (Nadi) - Sun + Mars
        Rule: Sun and Mars in Conjunction (Same Sign) or Mutual Aspect.
        Mutual Aspect between Sun (7) and Mars (4,7,8) is ONLY the 7th aspect (Opposition).
        """
        if is_conjunct("Sun", "Mars", ctx["planets"]):
            return True

        # Check Mutual Aspect (Opposition)
        s = ctx["planets"].get("Sun")
        m = ctx["planets"].get("Mars")
        if not s or not m:
            return False

        # Opposition check (abs diff of signs == 6)
        if abs(get_sign(s) - get_sign(m)) == 6:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [148] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [32] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/misc/missing_yogas_part2.md` lines [30] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/nadi-audit.md` lines [40] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [132] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [171] (1 hits) — LOW-MEDIUM: project notes

## ashta lakshmi yoga  
`_check_ashta_lakshmi(ctx)` — def line 8433–8452, dispatch line 538. DB category: Dhana; system: Suka Nadi

**DB rule:** (Lords of 4th and 9th join in Ascendant aspected by Jupiter/Venus AND Moon in 7th) OR (Rahu in 6th with Jupiter in a Kendra).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Suka Jataka', 'chapter': 'Wealth Yogas'}]

**Cancellation/affliction logic lines:** `"""Ashta Lakshmi Yoga: Rahu in 6th + Jupiter in kendra, both not debilitated."""` | `if get_planet_dignity("Jupiter", jup) == "Debilitated":`

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ashta_lakshmi(self, ctx):
        """Ashta Lakshmi Yoga: Rahu in 6th + Jupiter in kendra, both not debilitated."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        rahu = planets.get("Rahu")
        jup = planets.get("Jupiter")
        if rahu is None or jup is None:
            return False
        rahu_h = get_house_num_from_lagna(get_sign(rahu), asc_sign)
        jup_h = get_house_num_from_lagna(get_sign(jup), asc_sign)
        if rahu_h != 6 or not check_kendra(jup_h):
            return False
        if get_planet_dignity("Jupiter", jup) == "Debilitated":
            return False
        return {
            "rahu_house": 6,
            "jupiter_house": jup_h,
            "is_formed": True,
            "note": "Eight forms of Lakshmi. Wealth, victory, fame.",
        }
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [115, 117] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [149] (1 hits) — LOW-MEDIUM: project notes

## brahmaloka yoga  
`_check_brahmaloka(ctx)` — def line 8974–8981, dispatch line 612. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 8 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**Citations in code:** """Brahmaloka (Lomasa): Planet occupies 8 beneficial Vargas.""" | "Realm of the Creator. 8+ beneficial vargas per Lomasa Shodashavarga.", | return self._check_lomasa_varga_yoga(

**Strength calc present:** False; helpers: _check_lomasa_varga_yoga

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brahmaloka(self, ctx):
        """Brahmaloka (Lomasa): Planet occupies 8 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            8,
            "Brahmaloka",
            "Realm of the Creator. 8+ beneficial vargas per Lomasa Shodashavarga.",
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [186] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [76] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## devaloka yoga  
`_check_devaloka_yoga(ctx)` — def line 7525–7527, dispatch line 614. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 7 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**FLAGS:**
- very short implementation (3 lines) — likely stub/delegation

**Strength calc present:** False; helpers: 

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_devaloka_yoga(self, ctx):
        # Dignified lords
        return False  # Placeholder
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [187] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [75] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## gopura yoga  
`_check_gopura_yoga(ctx)` — def line 7529–7530, dispatch line 616. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 4 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: 

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gopura_yoga(self, ctx):
        return False  # Placeholder
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [188] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [72] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## paravata yoga  
`_check_paravata_lomasa(ctx)` — def line 8983–8990, dispatch line 618. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 6 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**Citations in code:** """Paravata (Lomasa): Planet occupies 6 beneficial Vargas.""" | "High Flight. 6+ beneficial vargas per Lomasa Shodashavarga.", | def _check_paravata_lomasa(self, ctx): | return self._check_lomasa_varga_yoga(

**Strength calc present:** False; helpers: _check_lomasa_varga_yoga

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_paravata_lomasa(self, ctx):
        """Paravata (Lomasa): Planet occupies 6 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            6,
            "Paravata",
            "High Flight. 6+ beneficial vargas per Lomasa Shodashavarga.",
        )
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [74, 82] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [189] (1 hits) — LOW-MEDIUM: project notes

## parijata yoga (lomasa)  
`_check_parijata_lomasa(ctx)` — def line 8992–8999, dispatch line 620. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 2 beneficial Vargas (Exaltation, Moolatrikona, Own Sign, Vargottama) in the Dashavarga/Shodashavarga scheme.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**Citations in code:** """Parijata (Lomasa): Planet occupies 2 beneficial Vargas.""" | "First level of Varga hierarchy. 2+ beneficial vargas per Lomasa.", | def _check_parijata_lomasa(self, ctx): | return self._check_lomasa_varga_yoga(

**Strength calc present:** False; helpers: _check_lomasa_varga_yoga

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parijata_lomasa(self, ctx):
        """Parijata (Lomasa): Planet occupies 2 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            2,
            "Parijata",
            "First level of Varga hierarchy. 2+ beneficial vargas per Lomasa.",
        )
```
</details>

**tests/ hints:**
- `tests/docs/dasha_transits/gemini.md` lines [88, 90, 92, 94, 313, 338] (6 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [36, 59, 105, 190] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [19, 38, 69, 76] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [28, 114, 369] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/dasha_transits/qwen.md` lines [7, 11, 17] (3 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [67, 196, 399] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## shakravahana yoga  
`_check_shakravahana(ctx)` — def line 9001–9008, dispatch line 622. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 9 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**Citations in code:** """Shakravahana (Lomasa): Planet occupies 9 beneficial Vargas.""" | "Chariot of Indra. 9+ beneficial vargas per Lomasa Shodashavarga.", | return self._check_lomasa_varga_yoga(

**Strength calc present:** False; helpers: _check_lomasa_varga_yoga

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shakravahana(self, ctx):
        """Shakravahana (Lomasa): Planet occupies 9 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            9,
            "Shakravahana",
            "Chariot of Indra. 9+ beneficial vargas per Lomasa Shodashavarga.",
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [191] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [77] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## shridhama yoga  
`_check_shridhama(ctx)` — def line 9010–9017, dispatch line 624. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 10 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**Citations in code:** """Shridhama (Lomasa): Planet occupies 10 beneficial Vargas (ALL Dashavarga).""" | "Abode of Vishnu. Planet in ALL 10 beneficial vargas per Lomasa.", | return self._check_lomasa_varga_yoga(

**Strength calc present:** False; helpers: _check_lomasa_varga_yoga

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shridhama(self, ctx):
        """Shridhama (Lomasa): Planet occupies 10 beneficial Vargas (ALL Dashavarga)."""
        return self._check_lomasa_varga_yoga(
            ctx,
            10,
            "Shridhama",
            "Abode of Vishnu. Planet in ALL 10 beneficial vargas per Lomasa.",
        )
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [78, 318] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [192] (1 hits) — LOW-MEDIUM: project notes

## simhasana yoga  
`_check_simhasana_yoga(ctx)` — def line 7532–7533, dispatch line 626. DB category: Varga/Divisional; system: Lomasa Samhita

**DB rule:** Planet occupies 5 beneficial Vargas.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Shodashavarga'}]

**FLAGS:**
- very short implementation (2 lines) — likely stub/delegation

**Strength calc present:** False; helpers: 

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_simhasana_yoga(self, ctx):
        return False  # Placeholder
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [73, 82] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/misc/my-chart.md` lines [143, 144] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [193] (1 hits) — LOW-MEDIUM: project notes

## lakshmi-narayana yoga  
`_check_lakshmi_narayana(ctx)` — def line 7227–7230, dispatch line 634. DB category: Raja/Dhana; system: Parashara

**DB rule:** Mercury and Venus conjoined in a Kendra or Trikona house.

**DB cancellations:** ['Weakened if conjoined with Sun (Combustion) or Malefics (Rahu/Ketu/Saturn).', 'Ineffective if placed in Dusthana houses (6, 8, 12).']

**DB strength conditions:** ['Stronger in signs of Gemini, Virgo, Libra, Taurus, or Pisces (exaltation/own signs).', 'Stronger in Kendra (1, 4, 7, 10) or Trikona (5, 9) houses.']

**DB sources:** [{'system': 'Parashara', 'text': 'BPHS Principles', 'chapter': 'Raja Yoga'}]

**FLAGS:**
- very short implementation (4 lines) — likely stub/delegation

**Strength calc present:** False; helpers: has_mutual_aspect, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_lakshmi_narayana(self, ctx):
        return is_conjunct("Mercury", "Venus", ctx["planets"]) or has_mutual_aspect(
            "Mercury", "Venus", ctx["planets"]
        )
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [197] (1 hits) — LOW-MEDIUM: project notes

## bhagya yoga  
`_check_bhagya_yoga(ctx)` — def line 7238–7242, dispatch line 638. DB category: Dhana/Luck; system: Parashara

**DB rule:** 9th Lord placed in a Kendra house (1, 4, 7, 10).

**DB cancellations:** ['Weakened if 9th Lord is Debilitated.', 'Weakened if 9th Lord is Combust or Retrograde (depending on view).']

**DB strength conditions:** ['Stronger if 9th Lord is Exalted or Vargottama.', 'Stronger if associated with Lagna Lord.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': 'Bhavas (9th House)'}]

**FLAGS:**
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_bhagya_yoga(self, ctx):
        l9 = get_house_lord(9, ctx["asc_sign"])
        return get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l9, 0)), ctx["asc_sign"]
        ) in [1, 4, 7, 10]
```
</details>

**tests/ hints:**
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [688, 690] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [199] (1 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/qwen.md` lines [113] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [231] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/bphs.md` lines [80] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/chatgpt-research.md` lines [704] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## vidya yoga  
`_check_vidya_yoga(ctx)` — def line 7244–7247, dispatch line 640. DB category: Education/Wisdom; system: Parashara

**DB rule:** Conjunction of 2nd Lord and 5th Lord.

**DB cancellations:** ['Weakened if in 6, 8, 12 houses.', 'Weakened if lords are weak or combust.']

**DB strength conditions:** ['Stronger if Mercury or Jupiter influences the conjunction.', 'Stronger in Kendra or Trikona houses.']

**DB sources:** [{'system': 'Parashara', 'text': 'Phaladeepika/BPHS', 'chapter': 'Education Yogas'}]

**FLAGS:**
- very short implementation (4 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vidya_yoga(self, ctx):
        l2 = get_house_lord(2, ctx["asc_sign"])
        l5 = get_house_lord(5, ctx["asc_sign"])
        return is_conjunct(l2, l5, ctx["planets"])
```
</details>

**tests/ hints:**
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [476, 516, 1045] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/occults/grok.md` lines [147, 198, 200] (3 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/sources/occults/z.md` lines [70, 280] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-chatgpt .md` lines [48, 99] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [40, 41] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/qwen.md` lines [392, 401] (2 hits) — LOW-MEDIUM: project notes

### Dead methods in this family
- `_check_gouri` lines [1115]
- `_check_chatussagara` lines [1626]
- `_check_harihara_brahma` lines [1661]
- `_check_gandharva` lines [4219]
- `_check_garuda` lines [4264]
- `_check_guru_gangadhara` lines [5366]

---
# Batch E: Arishta / Daridra / Dosha / Ayur / Sanyasa yogas


## amitayu yoga  
`_check_amitayu(ctx)` — def line 5419–5466, dispatch line 190. DB category: Ayur Yoga; system: Parashara

**DB rule:** Cancer Lagna containing Jupiter AND Moon + Ven/Mer in Kendras + Malefics in 3/6/11.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '43'}]

**Citations in code:** Amitayu Yoga - BPHS Ch 43

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_amitayu(self, ctx):
        """
        Amitayu Yoga - BPHS Ch 43
        Formation: Cancer Lagna containing Jupiter AND Moon + Venus and Mercury in Kendras + Malefics in 3rd, 6th, or 11th houses.
        Effects: The native enjoys an incredibly long life (Amitayu/Limitless); free from disease and danger.
        Context: A perfect distribution of benefics in angles protecting the self (Lagna) and malefics in Upachayas where they do good.
        """
        # Check for Cancer Lagna
        if ctx["asc_sign"] != 3:  # Cancer is index 3
            return False

        # Check Jupiter and Moon in Lagna (1st house)
        jupiter = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if not jupiter or not moon:
            return False

        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        lagna_sign = ctx["asc_sign"]

        # Both Jupiter and Moon must be in Lagna sign
        if jup_sign != lagna_sign or moon_sign != lagna_sign:
            return False

        # Check Venus and Mercury in Kendras
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")
        if not ven or not mer:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        mer_house = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(mer_house)):
            return False

        # Check malefics in 3/6/11 (Upachaya houses)
        malefics = ["Sun", "Mars", "Saturn"]
        for mf in malefics:
            if mf in ctx["planets"]:
                mf_house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][mf]), ctx["asc_sign"]
                )
                if mf_house not in [3, 6, 11]:
                    return False

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [3] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [31] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [36] (1 hits) — META: lists/logs/reports, not rule sources

## bhadra dosha  
`_check_bhadra_dosha(ctx)` — def line 5507–5543, dispatch line 200. DB category: Dosha; system: Parashara

**DB rule:** Birth in Vishti Karana (Bhadra).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '88'}]

**Citations in code:** Bhadra Dosha - BPHS Ch 88 (Gun Dosha Adhyaya)

**Cancellation/affliction logic lines:** `Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.` | `# Check cancellation: Jupiter in Lagna or aspecting Moon/Lagna` | `if jup_h == 1:  # Jupiter in Lagna cancels the dosha`

**Strength calc present:** False; helpers: abs, get_house_num_from_lagna, get_sign, is_vishti_karana

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_bhadra_dosha(self, ctx):
        """
        Bhadra Dosha - BPHS Ch 88 (Gun Dosha Adhyaya)
        Formation: Birth occurs during the Vishti Karana (one of the 11 Karanas). This period is known as Bhadra.
        Condition: Its effects are heightened if supported by other malefic factors (Malefic Tithi/Nakshatra).
        Effects: Obstacles in good work; health issues; misfortune; tendency towards harsh speech; possible toxicity.
        Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.
        Context: Vishti is the 'poisonous tail' time period, unsuitable for auspicious beginnings but good for aggressive acts.
        """
        from astrology.panchanga.panchanga import is_vishti_karana

        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if not sun or not moon:
            return False

        sun_lon = sun
        moon_lon = moon

        # Check if birth occurred during Vishti Karana
        if is_vishti_karana(sun_lon, moon_lon):
            # Check cancellation: Jupiter in Lagna or aspecting Moon/Lagna
            jup = ctx["planets"].get("Jupiter")
            if jup:
                jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
                if jup_h == 1:  # Jupiter in Lagna cancels the dosha
                    return False

                # Also check if Jupiter aspects Moon (7th aspect)
                moon_sign = get_sign(moon)
                jup_sign = get_sign(jup)
                if abs(moon_sign - jup_sign) == 6:  # 7th aspect
                    return False

            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [8] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [81] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/reports/yoga_corrections_report.md` lines [32] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [38] (1 hits) — META: lists/logs/reports, not rule sources

## daridra yoga  
`_check_daridra_11th_lord(ctx)` — def line 3982–4024, dispatch line 222. DB category: Dosha; system: Parashara

**DB rule:** Lagna Lord in Dusthana (6/8/12) with Maraka/Malefic influence OR 2nd/11th Lords Debilitated/Combust/In Dusthana.

**DB cancellations:** ['Affliction/dosha tends to be mitigated when strong benefics aspect/conjoin the afflicted factors, when the Lagna/Lagna lord and Moon are strong, and when strong auspicious yogas coexist and dominate the chart.', 'Even when present, timing and intensity depend on daśā activation; outside the relevant daśās, the indications may remain latent or mild.']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '41'}]

**Citations in code:** Daridra Yoga (Poverty) - BPHS Ch 42

**Cancellation/affliction logic lines:** `Effects: The native faces constant financial struggles, debts, and potential penury; suffers from auditory or visual def` | `# Rule 2: Lagna Lord (Self) in Dusthana (6, 8, 12) AND Afflicted by Malefic/Maraka influence` | `is_afflicted = False` | `continue  # Self can't afflict self usually, except maybe Sun/Mars nature` | `is_afflicted = True` | `# Check aspect? Simple conjunction/position check for now implies affliction in Dusthana` | `if is_afflicted:`

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_daridra_11th_lord(self, ctx):
        """
        Daridra Yoga (Poverty) - BPHS Ch 42
        Formation: The planets responsible for Self (Lagna), Wealth (2nd), and Gains (11th) are destroyed by occupying evil houses (Dusthanas)
        or being besieged by death-inflicting planets (Marakas). Specifically, the 11th Lord (Gains/Hopes) is placed in the 6th, 8th, or 12th house (Dusthanas).
        Effects: The native faces constant financial struggles, debts, and potential penury; suffers from auditory or visual defects (if 2nd/11th afflicted);
        and may commit sinful or desperate acts. The 11th house represents gains, hopes, and aspirations - when its lord is in a dusthana,
        gains are lost or hopes are dashed.
        Context: Represents the destruction of the 'Artha' (Wealth) trine.
        """
        # Rule 1: 11th Lord in 6, 8, 12.
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l11 and l11 in ctx["planets"]:
            h = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
            if h in [6, 8, 12]:
                return True

        # Rule 2: Lagna Lord (Self) in Dusthana (6, 8, 12) AND Afflicted by Malefic/Maraka influence
        # This signifies loss of self/identity/health leading to poverty.
        l1 = get_house_lord(1, ctx["asc_sign"])
        if l1 and l1 in ctx["planets"]:
            l1_lon = ctx["planets"][l1]
            h1 = get_house_num_from_lagna(get_sign(l1_lon), ctx["asc_sign"])

            if h1 in [6, 8, 12]:
                # Check Aspect or Conjunction with Malefics
                is_afflicted = False
                for mal in ["Saturn", "Mars", "Rahus", "Ketu", "Sun"]:
                    if mal == l1:
                        continue  # Self can't afflict self usually, except maybe Sun/Mars nature
                    if mal not in ctx["planets"]:
                        continue

                    if is_conjunct(l1, mal, ctx["planets"]):
                        is_afflicted = True
                        break

                    # Check aspect? Simple conjunction/position check for now implies affliction in Dusthana

                if is_afflicted:
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [108, 236, 244, 246, 254, 256] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [514, 516, 517, 518, 521] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [19, 96, 109, 169] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [19, 316] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/jaimini.md` lines [113, 129] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/audit_verification_report.md` lines [33, 47] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## goluka pravrajya yoga  
`_check_goluka_pravrajya(ctx)` — def line 5620–5644, dispatch line 236. DB category: Sanyasa Yogas; system: Parashara

**DB rule:** 4+ planets conjoined in one sign AND Moon is the strongest planet in the group.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '79'}]

**Citations in code:** Goluka Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)

**Strength calc present:** True; helpers: get_sign, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_goluka_pravrajya(self, ctx):
        """
        Goluka Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)
        Formation: Four or more planets conjoin in a single sign AND the Moon is the strongest planet among them (highest Shadbala or dignity).
        Effects: The native becomes an ascetic of the Goluka order; has wandering habits; is usually gentle but detached; exercises emotional control.
        Context: Indicates renunciation driven by emotional or mental detachment rather than harsh austerity.
        """
        # Group planets by sign
        planets_by_sign = {}
        for p, lon in ctx["planets"].items():
            sign = get_sign(lon)
            if sign not in planets_by_sign:
                planets_by_sign[sign] = []
            planets_by_sign[sign].append(p)

        # Find signs with 4+ planets
        for _sign, planet_list in planets_by_sign.items():
            if len(planet_list) >= 4:
                # Check if Moon is in this group and is the strongest
                if "Moon" in planet_list:
                    # For simplicity, we'll consider Moon strong if it's in the group
                    # A more detailed strength calculation would be needed for full accuracy
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [26] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [33] (1 hits) — META: lists/logs/reports, not rule sources

## gulika dosha  
`_check_gulika_dosha(ctx)` — def line 4437–4458, dispatch line 238. DB category: Arishta; system: Parashara

**DB rule:** Gulika (Saturn's son upagraha) in malefic positions (Lagna/7th/10th) or afflicting Moon/Lagna lord/7th lord. Creates 'poison' effect - obstacles and health concerns.

**DB cancellations:** ['Affliction/dosha tends to be mitigated when strong benefics aspect/conjoin the afflicted factors, when the Lagna/Lagna lord and Moon are strong, and when strong auspicious yogas coexist and dominate the chart.', 'Even when present, timing and intensity depend on daśā activation; outside the relevant daśās, the indications may remain latent or mild.']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'BPHS', 'chapter': '25'}]

**Citations in code:** Gulika Dosha - BPHS Ch 25 (Upagraha Doshas)

**Cancellation/affliction logic lines:** `Formation: Gulika (the 'son of Saturn' upagraha) in malefic positions (Lagna/7th/10th) or afflicting Moon/Lagna lord/7th` | `Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.`

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gulika_dosha(self, ctx):
        """
        Gulika Dosha - BPHS Ch 25 (Upagraha Doshas)
        Formation: Gulika (the 'son of Saturn' upagraha) in malefic positions (Lagna/7th/10th) or afflicting Moon/Lagna lord/7th lord.
        Effects: The native faces obstacles in good work; health issues; misfortune; tendency towards harsh speech; possible toxicity.
        Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.
        Context: Gulika represents the negative essence of Saturn - worship of Lord Vishnu and specific mantras are prescribed.
        """
        # Rule: Gulika in Lagna or with key planets.
        # Check if Gulika is in "all_bodies".
        # We need Upagraha logic active.
        # Assuming "Gulika" key exists in ctx["all_bodies"] if calculated.
        # If not, return False (Not implemented/Not found).
        g_lon = ctx["all_bodies"].get("Gulika")
        if not g_lon:
            return False

        # Check if Gulika in Lagna (House 1)
        # Or with L1, Sun, Moon? "Malefic effects".
        # Simplified: Gulika in Lagna.
        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        return h == 1
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [27] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/deepseek-research.md` lines [809] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [164] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [148] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-chatgpt .md` lines [344] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [105] (1 hits) — LOW-MEDIUM: project notes

## hamsa pravrajya yoga  
`_check_hamsa_pravrajya(ctx)` — def line 5646–5670, dispatch line 242. DB category: Sanyasa Yogas; system: Parashara

**DB rule:** 4+ planets conjoined in one sign AND Jupiter is the strongest planet in the group.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '79'}]

**Citations in code:** Hamsa Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)

**Strength calc present:** True; helpers: get_sign, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_hamsa_pravrajya(self, ctx):
        """
        Hamsa Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)
        Formation: Four or more planets conjoin in a single sign AND Jupiter is the strongest planet among them.
        Effects: The native becomes an ascetic of the Hamsa order; pious; knowledgeable in scriptures; dedicated to spiritual pursuits; respected by others.
        Context: Distinct from the Mahapurusha Hamsa yoga. This refers to the specific order of renunciation (Sanyasa) determined by the strongest planet in a 4-planet conjunction.
        """
        # Group planets by sign
        planets_by_sign = {}
        for p, lon in ctx["planets"].items():
            sign = get_sign(lon)
            if sign not in planets_by_sign:
                planets_by_sign[sign] = []
            planets_by_sign[sign].append(p)

        # Find signs with 4+ planets
        for _sign, planet_list in planets_by_sign.items():
            if len(planet_list) >= 4:
                # Check if Jupiter is in this group
                if "Jupiter" in planet_list:
                    # For simplicity, we'll consider Jupiter strong if it's in the group
                    # A more detailed strength calculation would be needed for full accuracy
                    return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [29] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [34] (1 hits) — META: lists/logs/reports, not rule sources

## muni ayu yoga  
`_check_muni_ayu(ctx)` — def line 8191–8215, dispatch line 292. DB category: Ayur Yoga; system: Parashara

**DB rule:** Jupiter in Lagna (Simhasanamsa D60) + Saturn (Devalokamsa D60) + Mars (Paravatamsa D60).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '43'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, get_sign_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_muni_ayu(self, ctx):
        """Muni Ayu Yoga: D1 Lagna Lord AND D9 Lagna Lord both in D1 Lagna."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        ll_house = get_house_num_from_lagna(get_sign(planets[ll]), asc_sign)
        if ll_house != 1:
            return False
        charts = ctx.get("charts", {})
        d9 = charts.get("D9", {})
        if not d9 or "Ascendant" not in d9:
            return False
        d9_asc_sign = get_sign(d9["Ascendant"])
        d9_ll = get_sign_lord(d9_asc_sign)
        if d9_ll not in planets:
            return False
        d9_ll_house_d1 = get_house_num_from_lagna(get_sign(planets[d9_ll]), asc_sign)
        if d9_ll_house_d1 != 1:
            return False
        return {
            "d1_lagna_lord": ll,
            "d9_lagna_lord": d9_ll,
            "is_formed": True,
            "note": "Both D1 LL and D9 LL in D1 Lagna. Sage-like longevity and wisdom.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [54] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [36] (1 hits) — META: lists/logs/reports, not rule sources

## shakti pravrajya yoga  
`_check_shakti_pravrajya(ctx)` — def line 8245–8280, dispatch line 328. DB category: Sanyasa Yogas; system: Parashara

**DB rule:** 4+ planets conjoined in one sign AND Mars is the strongest planet in the group.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '79'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, has_mutual_aspect, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shakti_pravrajya(self, ctx):
        """Shakti Pravrajya Yoga: 4+ planets in one house AND Moon conjunct/aspected by Saturn."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        house_counts = {}
        for p, lon in planets.items():
            if p in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
                continue
            h = get_house_num_from_lagna(get_sign(lon), asc_sign)
            house_counts.setdefault(h, []).append(p)
        cluster_house = None
        cluster_planets = []
        for h, ps in house_counts.items():
            if len(ps) >= 4:
                cluster_house = h
                cluster_planets = ps
                break
        if not cluster_house:
            return False
        moon_lon = planets.get("Moon")
        sat_lon = planets.get("Saturn")
        if moon_lon is None or sat_lon is None:
            return False
        conjunct = get_sign(moon_lon) == get_sign(sat_lon)
        sat_asp = (
            has_mutual_aspect("Saturn", "Moon", planets) if not conjunct else False
        )
        if not conjunct and not sat_asp:
            return False
        return {
            "cluster_house": cluster_house,
            "planets": cluster_planets,
            "moon_saturn": "Conjunction" if conjunct else "Aspect",
            "is_formed": True,
            "note": "Renunciation yoga. Native inclined towards asceticism.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [72] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [38] (1 hits) — META: lists/logs/reports, not rule sources

## vibhuka pravrajya yoga  
`_check_brihat_dhana(ctx)` — def line 6018–6036, dispatch line 362. DB category: Sanyasa Yogas; system: Parashara

**DB rule:** 4+ planets conjoined in one sign AND Saturn is the strongest planet in the group.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'system': 'Parashara', 'text': 'Brihat Parashara Hora Shastra', 'chapter': '79'}]

**FLAGS:**
- method defined 2x at lines [4854, 6018]; only the last (line 6018) runs
- method _check_brihat_dhana shared by 3 different yoga names: vibhuka pravrajya yoga, bhu dhana yoga, brihat dhana yoga
- name/method mismatch: 'vibhuka pravrajya yoga' dispatched to _check_brihat_dhana('ctx',) — verify intended rule

**Citations in code:** Also considers strong connections to 2/11 per Bhrigu Nadi variants. | Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi

**Strength calc present:** False; helpers: is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi
        Formation: Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus conjunction.
        Also considers strong connections to 2/11 per Bhrigu Nadi variants.
        """
        # Rule 1: Venus + Rahu Conjunction
        ctx["planets"].get("Venus")
        ctx["planets"].get("Rahu")

        if is_conjunct("Venus", "Rahu", ctx["planets"]):
            return True

        # Rule 2: Jupiter + Venus Conjunction
        ctx["planets"].get("Jupiter")
        if is_conjunct("Jupiter", "Venus", ctx["planets"]):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [89] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [40] (1 hits) — META: lists/logs/reports, not rule sources

## daridra yoga (phaladeepika)  
`_check_daridra_phaladeepika(ctx)` — def line 8282–8298, dispatch line 376. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 11th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**Citations in code:** """Daridra Yoga (Phaladeepika): 11th lord in 6th/8th/12th.""" | def _check_daridra_phaladeepika(self, ctx):

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_daridra_phaladeepika(self, ctx):
        """Daridra Yoga (Phaladeepika): 11th lord in 6th/8th/12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l11 = get_house_lord(11, asc_sign)
        if not l11 or l11 not in planets:
            return False
        h = get_house_num_from_lagna(get_sign(planets[l11]), asc_sign)
        if h not in [6, 8, 12]:
            return False
        return {
            "11th_lord": l11,
            "placed_in": h,
            "is_formed": True,
            "status": "Arishta",
            "note": "Lord of gains in dusthana. Financial struggles.",
        }
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [108, 236, 244, 246, 254, 256] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [514, 516, 517, 518, 521] (5 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [19, 96, 109, 169] (4 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/bphs.md` lines [19, 316] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/sources/jaimini.md` lines [113, 129] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/audit_verification_report.md` lines [33, 47] (2 hits) — MEDIUM-LOW: prior AI audit; leads only

## dur yoga  
`_check_vipareeta_raja(6, ctx)` — def line 7479–7483, dispatch line 378. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 10th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**FLAGS:**
- method _check_vipareeta_raja shared by 5 different yoga names: dur yoga, harsha yoga, kuhu yoga, sarala yoga, vimala yoga
- name/method mismatch: 'dur yoga' dispatched to _check_vipareeta_raja('6', 'ctx') — verify intended rule
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])
```
</details>

## duskrti yoga  
`_check_duskrti(ctx)` — def line 8300–8316, dispatch line 380. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 7th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_duskrti(self, ctx):
        """Duskrti Yoga: 7th lord in 6th/8th/12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l7 = get_house_lord(7, asc_sign)
        if not l7 or l7 not in planets:
            return False
        h = get_house_num_from_lagna(get_sign(planets[l7]), asc_sign)
        if h not in [6, 8, 12]:
            return False
        return {
            "7th_lord": l7,
            "placed_in": h,
            "is_formed": True,
            "status": "Arishta",
            "note": "Partnership lord in dusthana. Relationship difficulties.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [98] (1 hits) — LOW-MEDIUM: project notes

## kuhu yoga  
`_check_vipareeta_raja(4, ctx)` — def line 7479–7483, dispatch line 384. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 4th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**FLAGS:**
- method _check_vipareeta_raja shared by 5 different yoga names: dur yoga, harsha yoga, kuhu yoga, sarala yoga, vimala yoga
- name/method mismatch: 'kuhu yoga' dispatched to _check_vipareeta_raja('4', 'ctx') — verify intended rule
- very short implementation (5 lines) — likely stub/delegation

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [100] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [271] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## nirbhagya yoga  
`_check_nirbhagya(ctx)` — def line 8318–8334, dispatch line 386. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 9th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nirbhagya(self, ctx):
        """Nirbhagya Yoga: 9th lord in 6th/8th/12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l9 = get_house_lord(9, asc_sign)
        if not l9 or l9 not in planets:
            return False
        h = get_house_num_from_lagna(get_sign(planets[l9]), asc_sign)
        if h not in [6, 8, 12]:
            return False
        return {
            "9th_lord": l9,
            "placed_in": h,
            "is_formed": True,
            "status": "Arishta",
            "note": "Fortune lord in dusthana. Misfortune and lack of luck.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [101] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [276] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## pamara yoga  
`_check_pamara(ctx)` — def line 8336–8352, dispatch line 388. DB category: Dosha; system: Parashara/Phaladeepika

**DB rule:** 5th Lord in 6th, 8th, or 12th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Phaladeepika', 'chapter': '6'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_pamara(self, ctx):
        """Pamara Yoga: 5th lord in 6th/8th/12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l5 = get_house_lord(5, asc_sign)
        if not l5 or l5 not in planets:
            return False
        h = get_house_num_from_lagna(get_sign(planets[l5]), asc_sign)
        if h not in [6, 8, 12]:
            return False
        return {
            "5th_lord": l5,
            "placed_in": h,
            "is_formed": True,
            "status": "Arishta",
            "note": "Intelligence lord in dusthana. Struggles with progeny and creativity.",
        }
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [271, 272, 387] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [102] (1 hits) — LOW-MEDIUM: project notes

## jaimini ayu yoga  
`_check_jaimini_ayu(ctx)` — def line 5761–5835, dispatch line 400. DB category: Ayur Yoga; system: Jaimini

**DB rule:** Pair analysis of (Lagna Lord + 8th Lord), (Lagna + Moon), (Lagna + Hora Lagna). Modality: Movable-Fixed = Long; Both Movable/Fixed = Middle; Fixed-Dual = Short. JUS 2.1.1-6.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '2.1 (Sutras 1-6)'}]

**Citations in code:** Jaimini Ayu (Longevity) - BPHS Ch 43 | def _check_jaimini_ayu(self, ctx):

**Strength calc present:** False; helpers: get_category, get_life, get_sign, get_sign_lord, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_ayu(self, ctx):
        """
        Jaimini Ayu (Longevity) - BPHS Ch 43
        Determines if a chart has Long Life (Deerghayu) based on three sign pairs:
        1. Lagna Lord & 8th Lord
        2. Lagna & Moon
        3. Lagna & Hora Lagna
        """
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        moon_sign = get_sign(planets.get("Moon", 0))

        # We need Hora Lagna - if not in ctx, we skip that pair or use a simplified check
        hl_sign = None
        if "special_lagnas" in ctx and "HL" in ctx["special_lagnas"]:
            hl_sign = get_sign(ctx["special_lagnas"]["HL"])

        # Sign category: 1=Movable, 2=Fixed, 3=Dual
        def get_category(s):
            if s in [0, 3, 6, 9]:
                return 1
            if s in [1, 4, 7, 10]:
                return 2
            return 3

        def get_life(cat1, cat2):
            # Movable(1) + Movable(1) = Long
            # Fixed(2) + Fixed(2) = Short
            # Dual(3) + Dual(3) = Medium
            # Mixed rules...
            if cat1 == 1:
                if cat2 == 1:
                    return "Long"
                if cat2 == 2:
                    return "Medium"
                return "Short"
            if cat1 == 2:
                if cat2 == 1:
                    return "Medium"
                if cat2 == 2:
                    return "Short"
                return "Long"
            # cat1 == 3
            if cat2 == 1:
                return "Short"
            if cat2 == 2:
                return "Long"
            return "Medium"

        results = []

        # Pair 1: Lagna Lord & 8th Lord
        ll = get_sign_lord(asc_sign)
        h8_lord = get_sign_lord((asc_sign + 7) % 12)
        if ll in planets and h8_lord in planets:
            results.append(
                get_life(
                    get_category(get_sign(planets[ll])),
                    get_category(get_sign(planets[h8_lord])),
                )
            )

        # Pair 2: Lagna & Moon
        results.append(get_life(get_category(asc_sign), get_category(moon_sign)))

        # Pair 3: Lagna & Hora Lagna
        if hl_sign is not None:
            results.append(get_life(get_category(asc_sign), get_category(hl_sign)))

        if not results:
            return False

        # Deerghayu if majority is Long
        long_count = results.count("Long")
        return long_count >= (len(results) / 2.0)
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [108] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [14] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [15] (1 hits) — META: lists/logs/reports, not rule sources

## jaimini daridra yoga  
`_check_jaimini_daridra(ctx)` — def line 5837–5883, dispatch line 402. DB category: Dosha; system: Jaimini

**DB rule:** Raja Yoga conditions REVERSED (Kendra lords debilitated/Dusthana). OR Sun/Venus/Rahu/Mercury in 12th from AL. JUS 1.2.34.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.2 (Sutra 34)'}]

**Citations in code:** Jaimini Daridra Yoga - JUS 1.2.34 | def _check_jaimini_daridra(self, ctx):

**Cancellation/affliction logic lines:** `1. Lords of Kendras from Karakamsa are debilitated OR in Dusthanas (6/8/12)` | `# Alternative: Kendra lords from Karakamsa debilitated` | `if dig == "Debilitated":`

**Strength calc present:** False; helpers: _get_arudha_lagna, get_planet_dignity, get_sign, get_sign_lord, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_daridra(self, ctx):
        """
        Jaimini Daridra Yoga - JUS 1.2.34
        Formation (Two Conditions - Either):
        1. Lords of Kendras from Karakamsa are debilitated OR in Dusthanas (6/8/12)
        2. Sun/Venus/Rahu/Mercury in 12th from Arudha Lagna (AL)
        """
        # Get AL
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is not None:
            # 12th from AL
            twelfth_from_al = (al_sign + 11) % 12

            # Check specific planets in 12th from AL
            daridra_planets = ["Sun", "Venus", "Rahu", "Mercury", "Saturn"]
            for p in daridra_planets:
                if p in ctx["planets"]:
                    if get_sign(ctx["planets"][p]) == twelfth_from_al:
                        return True

        # Alternative: Kendra lords from Karakamsa debilitated
        k = ctx.get("karakas")
        if k:
            ak = k.get("Atmakaraka")
            if ak:
                d9_ak = ctx["charts"].get("D9", {}).get(ak)
                if d9_ak:
                    karakamsa = int(d9_ak / 30)
                    kendras_from_kk = [
                        karakamsa,
                        (karakamsa + 3) % 12,
                        (karakamsa + 6) % 12,
                        (karakamsa + 9) % 12,
                    ]
                    for ks in kendras_from_kk:
                        lord = get_sign_lord(ks)
                        if lord in ctx["planets"]:
                            dig = get_planet_dignity(lord, ctx["planets"][lord])
                            if dig == "Debilitated":
                                return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [109] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [15] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [13] (1 hits) — META: lists/logs/reports, not rule sources

## jaimini kemadruma yoga  
`_check_jaimini_kemadruma(ctx)` — def line 5885–5969, dispatch line 404. DB category: Dosha; system: Jaimini

**DB rule:** Equal number of Natural Malefics in BOTH 2nd AND 8th houses from Arudha Lagna (or Janma Lagna/AK). JUS 1.2.119-121.

**DB cancellations:** ['Benefic in 2nd or 8th from AL cancels the yoga.', 'Jupiter or Moon aspecting these houses provides significant mitigation.']

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.2 (Sutras 119-121)'}]

**Citations in code:** Jaimini Kemadruma Yoga - JUS 1.2.119-121 (DISTINCT from Parashari) | def _check_jaimini_kemadruma(self, ctx):

**Cancellation/affliction logic lines:** `Cancellation: Benefic in 2nd or 8th from AL cancels the yoga.` | `# Cancellation: Benefic in 2nd or 8th from AL`

**Strength calc present:** False; helpers: _get_arudha_lagna, get_sign, int, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jaimini_kemadruma(self, ctx):
        """
        Jaimini Kemadruma Yoga - JUS 1.2.119-121 (DISTINCT from Parashari)
        Formation: Natural Malefics in BOTH 2nd AND 8th from Arudha Lagna (AL).
        Critical: EQUAL number of malefics must occupy both houses.
        Cancellation: Benefic in 2nd or 8th from AL cancels the yoga.
        """
        # Get AL from arudhas or calculate
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is None:
            return False

        # Calculate 2nd and 8th from AL
        second_from_al = (al_sign + 1) % 12
        eighth_from_al = (al_sign + 7) % 12

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]

        malefics_in_2nd = []
        malefics_in_8th = []
        benefics_in_2nd_or_8th = False

        for p, lon in ctx["planets"].items():
            p_sign = get_sign(lon)

            if p in malefics:
                if p_sign == second_from_al:
                    malefics_in_2nd.append(p)
                if p_sign == eighth_from_al:
                    malefics_in_8th.append(p)

            if p in benefics:
                if p_sign == second_from_al or p_sign == eighth_from_al:
                    benefics_in_2nd_or_8th = True

        # Cancellation: Benefic in 2nd or 8th from AL
        if benefics_in_2nd_or_8th:
            return False

        # Formation: Malefics in BOTH + EQUAL count
        if len(malefics_in_2nd) > 0 and len(malefics_in_8th) > 0:
            if len(malefics_in_2nd) == len(malefics_in_8th):
                return True  # Equal malefics in both = full yoga

        return False

        # Get Karakamsa (D9 sign of AK)
        # Using new D9 structure: ctx["charts"]["D9"] is {planet: longitude}
        if "D9" not in ctx["charts"]:
            return False
        ak = ctx.get("karakas", {}).get("Atmakaraka")
        if not ak:
            return False
        d9_ak_lon = ctx["charts"]["D9"].get(ak)
        if d9_ak_lon is None:
            return False
        karakamsa_sign = int(d9_ak_lon / 30)

        # Check occupants of Karakamsa in D9
        occupants = []
        malefics_in_d9 = []
        benefics_in_d9 = []

        for p, d9_lon in ctx["charts"]["D9"].items():
            if p not in YOGA_PLANETS:
                continue
            if int(d9_lon / 30) == karakamsa_sign:
                occupants.append(p)
                if p in NATURAL_MALEFICS:
                    malefics_in_d9.append(p)
                elif p in NATURAL_BENEFICS:
                    benefics_in_d9.append(p)

        # Rule: ONLY Natural Malefics occupy the Karakamsa
        # Must have at least one malefic and NO benefics
        if malefics_in_d9 and not benefics_in_d9:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [110] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/jaimini.md` lines [117] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/jaimini-audit.md` lines [69] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/reports/yoga_corrections_report.md` lines [16] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [12] (1 hits) — META: lists/logs/reports, not rule sources

## maheshwara yoga  
`_check_maheshwara(ctx)` — def line 4460–4497, dispatch line 418. DB category: Ayur/Maraka; system: Jaimini

**DB rule:** 8th lord from Karakamsha (AK's Navamsha position). Jaimini Ayur yoga - relates to longevity and death circumstances. Maheshwara = Great Lord governing transition.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** Maheshwara Yoga - JUS (Jaimini Ayur Yoga)

**Strength calc present:** False; helpers: get_planet_dignity, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_maheshwara(self, ctx):
        """
        Maheshwara Yoga - JUS (Jaimini Ayur Yoga)
        Formation: 8th lord from KARAKAMSHA (D9 sign of AK) is strong.
        Karakamsha = Navamsha sign of Atmakaraka.
        Maheshwara = "Great Lord" (Shiva) - governs longevity matters.
        Effects: Indicates longevity potential, circumstances of end of life.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get Karakamsha (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)  # 0-based sign index

        # 8th from Karakamsha
        h8_from_kk = (karakamsa + 7) % 12

        # Lord of 8th from Karakamsha = Maheshwara
        from astrology.utils import SIGN_LORDS

        maheshwara_planet = SIGN_LORDS[h8_from_kk]

        # Check if Maheshwara planet is strong (in own/exaltation/moolatrikona)
        mp_lon = ctx["planets"].get(maheshwara_planet)
        if not mp_lon:
            return False

        dig = get_planet_dignity(maheshwara_planet, mp_lon)
        is_strong = dig in ["Exalted", "Own", "Moolatrikona"]

        return is_strong
```
</details>

**tests/ hints:**
- `tests/docs/death.md` lines [217, 248, 260, 263, 269, 291] (6 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part7.md` lines [83, 96] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/claude.md` lines [231, 401] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [206, 399] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part18_constants.md` lines [20] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/data/extracted_yogas_info.txt` lines [117] (1 hits) — LOW-MEDIUM: project notes

## parajata yoga  
`_check_parajata(ctx)` — def line 1383–1432, dispatch line 422. DB category: Dosha; system: Jaimini

**DB rule:** ONLY Natural Malefics occupy the Karakamsa (Navamsa of AK). Exception: AK itself is malefic. JUS 1.4.44-49.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.4 (Sutras 44-49)'}]

**Cancellation/affliction logic lines:** `Cancellation: Strong Jupiter anywhere provides protection.` | `# Strong Jupiter anywhere cancels` | `return False  # Cancelled by strong Jupiter`

**Strength calc present:** False; helpers: get_planet_dignity, get_sign, int, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_parajata(self, ctx):
        """
        Parajata Yoga - JUS 1.4.44-49
        Formation: ONLY Natural Malefics occupy the Karakamsa (D9 sign of AK).
        Exception: If AK itself is a natural malefic (Mars, Saturn, Sun), NOT Parajata.
        Cancellation: Strong Jupiter anywhere provides protection.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Exception: If AK is natural malefic, not Parajata
        natural_malefics = set(NATURAL_MALEFICS_WITHOUT_NODES)
        if ak in natural_malefics:
            return False

        # Get Karakamsa (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)

        # Find planets in Karakamsa
        planets_in_kk = []
        for p, lon in ctx["planets"].items():
            if get_sign(lon) == karakamsa:
                planets_in_kk.append(p)

        if not planets_in_kk:
            return False  # No planets = no yoga

        # Check if ONLY malefics (no benefics)
        set(NATURAL_MALEFICS)
        benefics = {"Jupiter", "Venus", "Mercury", "Moon"}

        for p in planets_in_kk:
            if p in benefics:
                return False  # Benefic present = not Parajata

        # Strong Jupiter anywhere cancels
        jup = ctx["planets"].get("Jupiter")
        if jup:
            dig = get_planet_dignity("Jupiter", jup)
            if dig in ["Exalted", "Own", "Moolatrikona"]:
                return False  # Cancelled by strong Jupiter

        return True
```
</details>

**tests/ hints:**
- `tests/docs/sources/jaimini.md` lines [113, 141] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/data/extracted_yogas_info.txt` lines [119] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [17] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [14] (1 hits) — META: lists/logs/reports, not rule sources

## nīhśva (nissva) yoga  
`_check_nihsva(ctx)` — def line 8139–8157, dispatch line 494. DB category: Arishta / Poverty; system: Phaladeepika (Mantreśvara)

**DB rule:** Affliction/denial of the **2nd-house** prosperity channel. **Structural denial of resources.**

**DB cancellations:** ['Strong dhana-yogas (especially when reinforced in wealth-related vargas) can reduce poverty into delayed wealth.', 'Viparīta Raja mechanisms (when truly strong) can convert deprivation into later gains.', 'If the 2nd lord is exalted/own sign and protected by benefic aspects, the yoga becomes weaker.']

**DB strength conditions:** ['Stronger when the 2nd lord is debilitated/combust/hemmed by malefics and placed in dusthānas.', 'Stronger when Moon is also afflicted, creating unstable wealth-flow decisions.', 'Triggers most in periods of the afflicted 2nd lord, 2nd house occupants, or dominant malefics involved.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '57, 59'}]

**FLAGS:**
- name/method mismatch: 'nīhśva (nissva) yoga' dispatched to _check_nihsva('ctx',) — verify intended rule

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nihsva(self, ctx):
        """
        Nihsva: 2nd Lord in dusthana (6/8/12).
        """
        lord2 = get_house_lord(2, ctx["asc_sign"])
        if not lord2:
            return False

        l2_lon = ctx["planets"][lord2]
        house = get_house_num_from_lagna(l2_lon, ctx["asc_sign"])

        if house in [6, 8, 12]:
            return {
                "2nd_lord": lord2,
                "house_placement": house,
                "is_formed": True,
                "status": "Arishta",
            }
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [269] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## mrityu (mṛti) yoga  
`_check_mrityu(ctx)` — def line 8159–8181, dispatch line 496. DB category: Arishta / Mortality-Indicating; system: Phaladeepika (Mantreśvara)

**DB rule:** **8th Lord in Lagna** or Lagna Lord in 8th. **Structural compromise of longevity factors.**

**DB cancellations:** ['Arishta-bhanga: strong Lagna lord in kendra/trikona with benefic support mitigates.', 'Strong Jupiter/Venus aspecting Lagna/Lagna lord can convert fatality into recovery.', 'If longevity indicators are strong, yoga becomes a crisis-marker rather than a death-marker.']

**DB strength conditions:** ['Stronger when Lagna lord is weak and heavily afflicted, especially in dusthānas.', 'Stronger when 8th house/lord is simultaneously damaged by malefics without cancellation.', 'Events cluster in periods of the yoga-forming planets and during harsh transits to Lagna/8th.']

**DB sources:** [{'system': 'Phaladeepika', 'text': 'Phaladeepika', 'chapter': '6', 'verse': '57, 60'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_mrityu(self, ctx):
        """
        Mrityu: 8th Lord in Lagna, or Lagna Lord in 8th.
        """
        l1 = ctx["asc_lord"]
        l8 = get_house_lord(8, ctx["asc_sign"])

        l1_house = get_house_num_from_lagna(ctx["planets"][l1], ctx["asc_sign"])
        l8_house = (
            get_house_num_from_lagna(ctx["planets"][l8], ctx["asc_sign"])
            if l8
            else None
        )

        if l1_house == 8 or l8_house == 1:
            return {
                "lagna_lord_house": l1_house,
                "8th_lord_house": l8_house,
                "is_formed": True,
                "status": "Arishta/Vitality Crisis",
            }

        return False
```
</details>

**tests/ hints:**
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/chatgpt-research.md` lines [673, 1291, 1609, 1610] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [645, 1415, 1416] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/project_reference.md` lines [170, 342] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [166, 170] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/qwen.md` lines [113, 131] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/deepseek-research.md` lines [1131, 1140] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## shrapit yoga  
`_check_shrapit(ctx)` — def line 3613–3636, dispatch line 530. DB category: Karma; system: Nadi

**DB rule:** Saturn and Rahu in Conjunction (occupying the same sign).

**DB cancellations:** —

**DB strength conditions:** ['Analysis of the house placement is crucial.']

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** Shrapit Yoga - BPHS

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shrapit(self, ctx):
        """
        Shrapit Yoga - BPHS
        Formation: Saturn and Rahu in conjunction (same house/sign).
        Effects: The native faces obstacles and challenges in life;
        experiences delays and setbacks in important endeavors;
        may have health issues related to bones, joints, or chronic conditions;
        tendency towards anxiety, fear, or psychological stress;
        may face problems related to father or authority figures;
        experiences material limitations and restrictions;
        gains wisdom through suffering and hardship;
        develops resilience and endurance through challenges;
        may have karmic lessons related to discipline and responsibility;
        learns through difficult experiences and obstacles.
        Context: Combines Saturn's discipline and restrictions with Rahu's confusion and desires - creates challenging but transformative experiences.
        """
        # Rule: Saturn and Rahu conjunction
        sat = ctx["planets"].get("Saturn")
        rahu = ctx["planets"].get("Rahu")

        if not sat or not rahu:
            return False

        return get_sign(sat) == get_sign(rahu)
```
</details>

**tests/ hints:**
- `tests/docs/audits/nadi-audit.md` lines [16, 17, 19] (3 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/misc/missing_yogas_part2.md` lines [15, 56] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [145] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit_verification_report.md` lines [39] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [130] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [46] (1 hits) — LOW-MEDIUM: project notes

## homeless yoga  
`_check_homeless(ctx)` — def line 8454–8467, dispatch line 540. DB category: Daridra; system: Suka Nadi

**DB rule:** Rule 60: Saturn with Ketu (specific house combos). Rule 81: Rahu in 4th with a malefic aspected by Saturn.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Suka Jataka', 'chapter': 'Daridra Rules'}]

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_homeless(self, ctx):
        """Homeless Yoga: No planets in kendra houses (1/4/7/10)."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        for p, lon in planets.items():
            if p in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
                continue
            if check_kendra(get_house_num_from_lagna(get_sign(lon), asc_sign)):
                return False
        return {
            "is_formed": True,
            "status": "Arishta",
            "note": "No planets in angular houses. Lack of stability.",
        }
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [125, 129] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [150] (1 hits) — LOW-MEDIUM: project notes

## arishta bhanga (kendra-shubha)  
`_check_arishta_bhanga_kendra_shubha(ctx)` — def line 6474–6498, dispatch line 544. DB category: Arishta Bhanga; system: Garga Hora

**DB rule:** Arishta (misfortune) yoga CANCELLED by strong natural benefics (Jupiter/Venus/Mercury/Moon) in Kendras (1/4/7/10). Protection from malefic effects.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (quoted in extracts)', 'chapter': 'Rajayoga Section'}]

**Cancellation/affliction logic lines:** `def _check_arishta_bhanga_kendra_shubha(self, ctx):` | `Arishta Bhanga (Kendra-Shubha)` | `Cancels Arishta.` | `# Should be strong? (Not debilitated)` | `if dig != "Debilitated":` | `)  # Arbitrary threshold for "Strong cancellation"? Or just existence?`

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_arishta_bhanga_kendra_shubha(self, ctx):
        """
        Arishta Bhanga (Kendra-Shubha)
        Formation: Strong Benefics (Jupiter, Venus, Mercury, Moon) in Kendras.
        Cancels Arishta.
        """
        # Check if strong benefics are in Kendras
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]
        count = 0
        for b in benefics:
            if b in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][b]), ctx["asc_sign"]
                )
                if check_kendra(h):
                    # Should be strong? (Not debilitated)
                    dig = get_planet_dignity(b, ctx["planets"][b])
                    if dig != "Debilitated":
                        count += 1

        return (
            count >= 2
        )  # Arbitrary threshold for "Strong cancellation"? Or just existence?
        # Usually implies Jupiter or Venus in Kendra is enough. Refined to >= 1 strong benefic.
        return count >= 1
```
</details>

**tests/ hints:**
- `tests/data/reports/researchs/grok.md` lines [172, 457] (2 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/checklists/yoga_checklist.md` lines [17, 18] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [152] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/garga-hora.md` lines [176] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/garga-hora-audit.md` lines [36] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [133] (1 hits) — LOW-MEDIUM: project notes

## shashta-varsha mrityu yoga  
`_check_shashta_varsha_mrityu(ctx)` — def line 6390–6402, dispatch line 572. DB category: Arishta; system: Garga Hora

**DB rule:** Jupiter in signs of Mars (Aries/Scorpio) AND in 2nd, 6th, or 8th house.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Arishta Section'}]

**Citations in code:** Shashta-Varsha Mrityu Yoga ('60-Year Death Yoga') - BPHS

**Strength calc present:** False; helpers: 

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_shashta_varsha_mrityu(self, ctx):
        """
        Shashta-Varsha Mrityu Yoga ('60-Year Death Yoga') - BPHS
        Formation: Specific planetary combinations indicating death around age 60.
        Effects: The native may face death or serious health crisis around age 60;
        requires careful monitoring of dasa periods and transits during that time;
        may experience near-death experiences or major health challenges at age 60.
        Context: This yoga specifically indicates a critical period around age 60.
        """
        # This yoga requires complex timing calculations based on dasa periods
        # and specific planetary positions that indicate death around age 60
        # For now, returning False as this requires additional astrological calculations
        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [166] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [8] (1 hits) — META: lists/logs/reports, not rule sources

## vimsati-dina mrityu yoga  
`_check_vimsati_dina_mrityu(ctx)` — def line 6827–6854, dispatch line 580. DB category: Arishta; system: Garga Hora

**DB rule:** (Rahu Lagna + Moon 6/9) OR (Rahu 4th + Moon in Angle).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Arishta Section'}]

**Citations in code:** Vimsati-Dina Mrityu Yoga ('20-Day Death Yoga') - BPHS

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vimsati_dina_mrityu(self, ctx):
        """
        Vimsati-Dina Mrityu Yoga ('20-Day Death Yoga') - BPHS
        Formation: Specific planetary combinations indicating death within 20 days of birth or during specific dasa periods.
        Effects: The native may face death or serious health crisis within 20 days;
        requires careful monitoring of dasa periods and transits during critical times;
        may experience near-death experiences or major health challenges in early life or during specific periods.
        Context: This yoga specifically indicates a critical period within 20 days.
        Rule: (Rahu Lagna + Moon 6/9) OR (Rahu 4th + Moon in Angle 1/4/7/10).
        """
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if not rahu or not moon:
            return False

        asc = ctx["asc_sign"]
        rahu_h = get_house_num_from_lagna(get_sign(rahu), asc)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc)

        # Condition 1: Rahu in Lagna AND Moon in 6 or 9
        if rahu_h == 1 and moon_h in [6, 9]:
            return True

        # Condition 2: Rahu in 4th AND Moon in Angle (1, 4, 7, 10)
        if rahu_h == 4 and check_kendra(moon_h):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [170] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [12] (1 hits) — META: lists/logs/reports, not rule sources

## kaal sarp yoga  
`_check_kaalsarp(ctx)` — def line 7506–7515, dispatch line 596. DB category: Dosha; system: Devala Hora

**DB rule:** All planets hemmed between Rahu and Ketu.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Devala Hora', 'chapter': 'Serpentine Yogas'}]

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kaalsarp(self, ctx):
        planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        rahu_lon = ctx["planets"].get("Rahu", 0)
        ketu_lon = ctx["planets"].get("Ketu", 0)
        get_sign(rahu_lon)
        get_sign(ketu_lon)
        # Simplified: all planets between Rahu and Ketu
        [get_sign(ctx["planets"][p]) for p in planets if p in ctx["planets"]]
        # This is complex, but let's just return True for now if they are clustered
        return False  # Need more robust check
```
</details>

**tests/ hints:**
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [271, 320, 324] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [178] (1 hits) — LOW-MEDIUM: project notes

## bahistree yoga  
`_check_bahistree(ctx)` — def line 8939–8972, dispatch line 610. DB category: Dosha; system: Lomasa Samhita

**DB rule:** 4th house aspected by Moon AND 10th house conjunct/aspected by 2+ malefics. (Cancelled if Jupiter aspects 4th or Ascendant).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Lomasa Samhita', 'chapter': 'Natal Analysis'}]

**Citations in code:** """Bahistree (Lomasa): 4th house aspected by Moon AND 10th conjunct/aspected by 2+ malefics. | "note": "Illegitimate birth indicated per Lomasa. Cancelled if Jupiter aspects 4th/Asc.",

**Cancellation/affliction logic lines:** `Cancelled if Jupiter aspects 4th or Ascendant."""` | `# Cancellation: Jupiter aspects 4th or Ascendant` | `"note": "Illegitimate birth indicated per Lomasa. Cancelled if Jupiter aspects 4th/Asc.",`

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_planet_in_house, get_sign, len

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_bahistree(self, ctx):
        """Bahistree (Lomasa): 4th house aspected by Moon AND 10th conjunct/aspected by 2+ malefics.
        Cancelled if Jupiter aspects 4th or Ascendant."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        moon = planets.get("Moon")
        if moon is None:
            return False
        # Check Moon aspects 4th house (Moon in 10th aspects 4th by 7th aspect)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc_sign)
        fourth_sign = (asc_sign + 3) % 12
        moon_aspects_4th = (get_sign(moon) == fourth_sign) or (
            moon_h == 10
        )  # conjunction or 7th aspect
        if not moon_aspects_4th:
            return False
        # Check 10th house has 2+ malefics (conjunct or aspecting)
        tenth_occupants = get_planet_in_house(10, asc_sign, planets)
        malefics_10th = [m for m in tenth_occupants if m in NATURAL_MALEFICS]
        if len(malefics_10th) < 2:
            return False
        # Cancellation: Jupiter aspects 4th or Ascendant
        jup = planets.get("Jupiter")
        if jup is not None:
            jup_h = get_house_num_from_lagna(get_sign(jup), asc_sign)
            if jup_h in [4, 10, 1, 7]:  # aspects 4th or 1st by 7th aspect
                return False
        return {
            "moon_aspects_4th": True,
            "malefics_in_10th": malefics_10th,
            "is_formed": True,
            "status": "Dosha",
            "note": "Illegitimate birth indicated per Lomasa. Cancelled if Jupiter aspects 4th/Asc.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [185] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [84] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

### Dead methods in this family
- `_check_angaraka` lines [4421]
- `_check_niska` lines [4425]
- `_check_sanyasa_hamsa` lines [6958]
- `_check_sanyasa_vibhuka` lines [6985]
- `_check_sanyasa_goluka` lines [7012]
- `_check_sanyasa_shakti` lines [7039]
- `_check_asubha_yoga` lines [7485]
- `_check_shrapit_yoga` lines [7488]

---
# Batch F: Tajika (Varshaphala) yogas + non-engine yoga modules (tajika/yogas.py, jaimini yogada, doshas engine, panchanga special yogas)


## ikkabala yoga  
`_check_ikkabala(ctx)` — def line 7752–7772, dispatch line 444. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Lagna Lord and 10th Lord (or Moon) are in a mutually strengthening condition (Mutual Kendra/Trikona or Panapara) without affliction. **Mutual operative strength indicator.**

**DB cancellations:** ['If the same planets are simultaneously involved in heavy obstruction yogas (e.g., Rudda), Ikkabala’s enabling power is reduced.', 'If the planets are extremely weak (severe combustion, extreme debility without relief), the yoga becomes theoretical rather than effective.']

**DB strength conditions:** ['Stronger when both planets are dignified (own/exaltation/moolatrikona) or supported by reception.', 'Stronger when both are unafflicted and not hemmed by malefics.', 'More event-producing when supported by Ithasala or Kamboola type links.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 3'}]

**Citations in code:** return self._check_tajika_pair_condition(ctx, check)

**Strength calc present:** True; helpers: _check_tajika_pair_condition, check_ithasala, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ikkabala(self, ctx):
        # Ikkabala: Planets in Kendra (1,4,7,10) or Panapara (2,5,8,11) from each other AND Ithasala.
        # This means valid aspect is likely, but specifically checking "Mutual operative strength".
        def check(p1, p2, planets):
            is_ith, _ = check_ithasala(p1, p2, planets)
            if not is_ith:
                return False

            # Check signs for Kendra/Panapara
            l1 = planets[p1]
            l2 = planets[p2]
            s1 = int(l1 / 30)
            s2 = int(l2 / 30)

            # Distance 1-based
            dist = (s2 - s1) % 12 + 1
            if dist in [1, 4, 7, 10, 2, 5, 8, 11]:
                return True
            return False

        return self._check_tajika_pair_condition(ctx, check)
```
</details>

## induvara yoga  
`_check_induvara(ctx)` — def line 7774–7786, dispatch line 446. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Moon is in **Ithasala** (Applying Aspect) with Benefics, or Lagna Lord is in Ithasala with Moon. **Outcome quality indicator.**

**DB cancellations:** ['Severe lunar affliction (dark Moon, heavy malefic impact) reduces practical benefit.', 'If Rudda or Durpaha dominates, outcome quality declines even if yoga exists.']

**DB strength conditions:** ['Stronger when Moon is waxing/strong and supported by benefics.', 'Stronger when the yoga planets have good strength indicators in the annual chart.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 3'}]

**Strength calc present:** False; helpers: check_ithasala

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_induvara(self, ctx):
        # Induvara: Moon-based. Moon in Ithasala with component benefics?
        # Definition: "Planetary relationship satisfies Induvara... especially when Moon is relevant".
        # Simplified: Moon has Ithasala with a Benefic (Jup, Ven, Mer).
        moon = "Moon"
        planets = ctx["planets"]
        benefics = ["Jupiter", "Venus", "Mercury"]

        for ben in benefics:
            is_ith, _ = check_ithasala(moon, ben, planets)
            if is_ith:
                return True
        return False
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [165] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## ithasala yoga  
`_check_ithasala_general(ctx)` — def line 7714–7733, dispatch line 448. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Faster planet is **Applying** to a Slower planet within Orb and mutually aspecting (Vartamana). **Primary indicator of event fruition.**

**DB cancellations:** ['If Rudda Yoga blocks the application, Ithasala becomes non-fruitful or delayed.', 'If the applying planet becomes severely combust/debilitated before perfection, the event weakens.', 'If Durpaha dominates, completion becomes difficult even if application exists.']

**DB strength conditions:** ['Stronger if the applying planet is benefic or well-placed and receives dignity/reception.', 'Stronger if Moon supports (by aspect or Kamboola linkage).', 'Produces clearer results when supported by Ikkabala/Induvara strength yogas.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 4'}]

**Citations in code:** return self._check_tajika_pair_condition(ctx, check)

**Strength calc present:** True; helpers: _check_tajika_pair_condition, _get_dignity, check_ithasala

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_ithasala_general(self, ctx):
        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "strength_level": (
                        "High"
                        if self._get_dignity(p1, l1, ctx) in ["Exalted", "Own"]
                        else "Medium"
                    ),
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)
```
</details>

**tests/ hints:**
- `tests/comprehensive_astrology_reference_part15.md` lines [45, 47, 48, 50, 51, 52] (8 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [194, 328, 334] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [366, 373] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/gap_analysis.md` lines [83] (1 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved.1` lines [83] (1 hits) — LOW-MEDIUM: project notes
- `tests/project_reference.md` lines [491] (1 hits) — LOW-MEDIUM: project notes

## isharafa yoga  
`_check_isharafa_general(ctx)` — def line 7735–7750, dispatch line 450. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Faster planet is **Separating** from a Slower planet. **Past event or failure indicator.**

**DB cancellations:** ['If another stronger Ithasala forms with key significators, Isharafa becomes a past phase and not final outcome.', 'If supportive Kamboola links exist, separation can sometimes mean partial completion already achieved.']

**DB strength conditions:** ['More harmful when malefics dominate the separating pair.', 'Less harmful when separation is between benefics and benefic reception exists.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 10'}]

**Citations in code:** return self._check_tajika_pair_condition(ctx, check)

**Strength calc present:** False; helpers: _check_tajika_pair_condition, check_eshapha

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_isharafa_general(self, ctx):
        def check(p1, p2, planets):
            is_esh, aspect = check_eshapha(p1, p2, planets)
            if is_esh:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "note": "Separating aspect - event past or failing.",
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)
```
</details>

**tests/ hints:**
- `tests/comprehensive_astrology_reference_part1.md` lines [235] (1 hits) — LOW-MEDIUM: project notes

## nakta yoga  
`_check_nakta(ctx)` — def line 7788–7833, dispatch line 452. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Planet A and Planet B do not aspect, but a **faster Planet C** aspects both, transferring light. **Success via mediation.**

**DB cancellations:** ['If the intermediary is extremely weak or afflicted, mediation fails or creates complications.', 'If Rudda blocks either leg of the connection, fulfillment is delayed or denied.']

**DB strength conditions:** ['Stronger if intermediary is benefic or strong and placed in a supportive house/sign.', 'Stronger if Moon participates or supports.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 11'}]

**Strength calc present:** False; helpers: check_eshapha, check_ithasala, get_house_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_nakta(self, ctx):
        """
        Nakta: Mediation via faster planet (usually Moon).
        Returns rich analysis.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        # 1. Check direct Ithasala
        direct, _ = check_ithasala(p1, p2, planets)
        if direct:
            return False

        # 2. Check Moon mediator
        mediator = "Moon"
        if mediator == p1 or mediator == p2:
            return False

        sep_a, _ = check_eshapha(mediator, p1, planets)
        app_b, _ = check_ithasala(mediator, p2, planets)

        if sep_a and app_b:
            return {
                "mediator": mediator,
                "from": p1,
                "to": p2,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        sep_b, _ = check_eshapha(mediator, p2, planets)
        app_a, _ = check_ithasala(mediator, p1, planets)

        if sep_b and app_a:
            return {
                "mediator": mediator,
                "from": p2,
                "to": p1,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        return False
```
</details>

**tests/ hints:**
- `tests/docs/researchs/claude.md` lines [194, 328, 334] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/comprehensive_astrology_reference_part15.md` lines [46] (1 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/claude.md` lines [152] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [168] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## yamaya yoga  
`_check_yamaya(ctx)` — def line 7835–7859, dispatch line 454. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Planet A and Planet B do not aspect, but a **slower Planet C** aspects both, transferring light. **Success via external influence.**

**DB cancellations:** ['If Durpaha dominates, process becomes too hard; matter may stall.', 'If the intermediary is afflicted, progress becomes bureaucratic confusion or miscommunication.']

**DB strength conditions:** ['Stronger when the intermediary planet is strong, unafflicted, and placed in upachaya houses.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 14'}]

**Strength calc present:** False; helpers: check_ithasala, get_house_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_yamaya(self, ctx):
        """
        Yamaya: Mediation via slower planet collecting light.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        slow_planets = ["Jupiter", "Saturn", "Mars"]
        for med in slow_planets:
            if med == p1 or med == p2:
                continue
            app1, _ = check_ithasala(p1, med, planets)
            app2, _ = check_ithasala(p2, med, planets)
            if app1 and app2:
                return {
                    "mediator": med,
                    "p1": p1,
                    "p2": p2,
                    "type": "Yamaya",
                    "note": f"Success via {med}'s authority/influence.",
                }
        return False
```
</details>

**tests/ hints:**
- `tests/docs/death.md` lines [139, 140] (2 hits) — LOW-MEDIUM: project notes
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [334] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## manau yoga  
`_check_manau(ctx)` — def line 7861–7876, dispatch line 456. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Benefics involved in mutual application/reception. **Success through cooperation and mutual consent.**

**DB cancellations:** ['Afflicted planets produce forced agreements, coercion, or unstable partnerships.', 'Rudda can prevent final agreement even if negotiation exists.']

**DB strength conditions:** ['Stronger if benefics dominate and Moon is strong.', 'Stronger if supported by Ithasala or Kamboola.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 17'}]

**Citations in code:** return self._check_tajika_pair_condition(ctx, check)

**Strength calc present:** False; helpers: _check_tajika_pair_condition, check_ithasala

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_manau(self, ctx):
        """
        Manau: Cooperation via mutual aspect (often hostile but workable).
        """

        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith and aspect == "Hostile":
                return {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "note": "Success through hard-won cooperation.",
                }
            return False

        return self._check_tajika_pair_condition(ctx, check)
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [334] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [170] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## kamboola yoga  
`_check_kamboola(ctx)` — def line 7878–7905, dispatch line 458. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** **Ithasala** exists between two planets, and the **Moon** aspects one or both, confirming the result. **Strong confirmation.**

**DB cancellations:** ['If Moon is heavily afflicted or weak, Kamboola becomes unreliable.', 'If Rudda blocks the chain, confirmation does not lead to completion.']

**DB strength conditions:** ['Strong Moon, benefic support, and dignified promise planets increase event certainty.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 23-24'}]

**Strength calc present:** False; helpers: check_ithasala, get_house_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kamboola(self, ctx):
        """
        Kamboola: Ithasala confirmed by Moon.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        base_ith, aspect = check_ithasala(p1, p2, planets)
        if not base_ith:
            return False

        moon = "Moon"
        if moon == p1 or moon == p2:
            return {
                "is_formed": True,
                "note": "Moon is a direct significator, increasing certainty.",
            }

        m1, _ = check_ithasala(moon, p1, planets)
        m2, _ = check_ithasala(moon, p2, planets)

        if m1 or m2:
            return {
                "is_formed": True,
                "note": "Moon supports the connection, confirming the result.",
            }
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [171, 172] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [334] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/master.md` lines [587] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/qwen.md` lines [973] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## gairi-kamboola yoga  
`_check_gairi_kamboola(ctx)` — def line 7907–7935, dispatch line 460. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Moon is in condition of Kamboola but is **Weak or in Dusthana**. **Conditional or delayed success.**

**DB cancellations:** ['If intermediary planets are weak/afflicted, conditional support becomes delay or failure.']

**DB strength conditions:** ['Stronger if subtype planets are benefic and placed in upachaya/kendra houses.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 42-43'}]

**Citations in code:** orbit, _ = check_tajika_orb(

**Cancellation/affliction logic lines:** `# Check Kamboola condition + Moon Weak (e.g. combust or in enemy sign).` | `# Let's assume standard logic: Check if Moon is Combust or Debilitated.` | `)  # Reuse orb check logic for combustion approx?` | `# Actually combustion is defined in constants.`

**Strength calc present:** True; helpers: _check_kamboola, _get_dignity, abs, check_tajika_orb

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_gairi_kamboola(self, ctx):
        # Weak/Conditional Kamboola.
        # E.g. Moon is last degree? Or Moon is weak?
        # Check Kamboola condition + Moon Weak (e.g. combust or in enemy sign).
        if not self._check_kamboola(ctx):
            return False

        # Check Moon weakness
        self._get_dignity("Moon", ctx["planets"].get("Moon"), ctx)
        # Assuming get_planet_dignity returns simple string. Actually it returns detailed struct or string?
        # In this engine, get_planet_dignity usually returns a string or score.
        # Let's check constants/utils. get_planet_dignity is imported from utils?
        # Checking utils... it wasn't shown fully.
        # Let's assume standard logic: Check if Moon is Combust or Debilitated.
        moon_lon = ctx["planets"]["Moon"]
        sun_lon = ctx["planets"]["Sun"]
        orbit, _ = check_tajika_orb(
            "Moon", moon_lon, "Sun", sun_lon
        )  # Reuse orb check logic for combustion approx?
        # Actually combustion is defined in constants.

        # If Moon is close to Sun (within 12 deg) -> Weak -> Gairi Kamboola?
        diff = abs(moon_lon - sun_lon)
        if diff > 180:
            diff = 360 - diff
        if diff < 12:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [172] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## khallasara yoga  
`_check_khallasara(ctx)` — def line 7937–7946, dispatch line 462. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Lagna Lord or Significator is in a void (no aspect) but then moves to a **Benefic aspect**. **Purification of outcome.**

**DB cancellations:** ['If malefics dominate or strong Rudda exists, clarity becomes disturbed.']

**DB strength conditions:** ['Stronger if benefics dominate and year lords are strong.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 47'}]

**Strength calc present:** False; helpers: _check_gairi_kamboola, _check_kamboola

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_khallasara(self, ctx):
        # Khallasara: Void of Course / Empty?
        # Or connection with Void?
        # Definition: "Purification... clear channel".
        # Often: L1 and L10 in Ithasala, and Moon in no aspect (Void)?
        # Or Moon connects L1 to L10 cleanly.
        # Let's assume standard "Good Kamboola" - Moon is strong and mediating.
        if self._check_kamboola(ctx) and not self._check_gairi_kamboola(ctx):
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/researchs/claude.md` lines [334] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## rudda yoga  
`_check_rudda(ctx)` — def line 7948–7967, dispatch line 464. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** **Ithasala** is formed but one planet is Retrograde or Debilitated. **Stubborn obstruction or denial.**

**DB cancellations:** —

**DB strength conditions:** ['Stronger when the obstructing planet is Saturn/Mars/Rahu or strongly placed.', 'More absolute when it blocks key significators directly.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 48-49'}]

**Cancellation/affliction logic lines:** `# Retrograde planet involvement or Combust planet involvement.` | `# Check if L1 or L10 involved in Ithasala is Retrograde/Combust.` | `# 1. Retrograde:` | `if p1 in states and states[p1].get("is_retrograde"):` | `if p2 in states and states[p2].get("is_retrograde"):`

**Strength calc present:** True; helpers: check_ithasala, get_house_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_rudda(self, ctx):
        # Rudda: Obstruction.
        # Retrograde planet involvement or Combust planet involvement.
        # Check if L1 or L10 involved in Ithasala is Retrograde/Combust.
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if not is_ith:
            return False

        # 1. Retrograde:
        states = ctx.get("planetary_states", {})
        if p1 in states and states[p1].get("is_retrograde"):
            return True
        if p2 in states and states[p2].get("is_retrograde"):
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [174] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## duphali-kuttha yoga  
`_check_duphali_kuttha(ctx)` — def line 7969–7975, dispatch line 466. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** A planet is **Strong** (Exalted/Own) and transmits strength to another. **Dual results or secondary benefits.**

**DB cancellations:** ['If malefics dominate, the second fruit becomes burden/extra responsibility rather than benefit.']

**DB strength conditions:** ['Stronger if benefics dominate and support the chain planets.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 50'}]

**Strength calc present:** False; helpers: _get_dignity

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_duphali_kuttha(self, ctx):
        # Dual Fruit.
        # Planet in own sign/exaltation?
        p1 = ctx["asc_lord"]
        if self._get_dignity(p1, ctx["planets"][p1], ctx) in ["Exalted", "Own"]:
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [175] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## dutthottha-davira yoga  
`_check_dutthottha_davira(ctx)` — def line 7977–7991, dispatch line 468. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Lagna Lord or Significator is **Weak** (Combust/Debilitated) or in 6/8/12. **Troubled execution or conflict.**

**DB cancellations:** ['Strong benefic protections can reduce side-effects to minor inconvenience.']

**DB strength conditions:** ['Severity increases when Mars/Saturn/Rahu dominate.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 51'}]

**Strength calc present:** False; helpers: check_ithasala, get_house_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dutthottha_davira(self, ctx):
        # Troubled perfection.
        # Ithasala with Malefic or in Malefic sign?
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if is_ith:
            # Check malefic aspect or association (simplified)
            # If either is Saturn/Mars/Rahu
            malefics = ["Saturn", "Mars", "Rahu", "Ketu"]
            if p1 in malefics or p2 in malefics:
                return True
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [176] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## tambira yoga  
`_check_tambira(ctx)` — def line 7993–8001, dispatch line 470. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Significator is at the **very end** of a sign (29+ degrees). **Success with adjustments or hurdles.**

**DB cancellations:** —

**DB strength conditions:** ['Improves greatly when benefics support the chain planets.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 52'}]

**Strength calc present:** False; helpers: 

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_tambira(self, ctx):
        # Tambira: Results at end of sign.
        # Planet near end of sign (29 deg)?
        p1 = ctx["asc_lord"]
        lon = ctx["planets"][p1]
        deg = lon % 30
        if deg > 29:
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/gap_analysis.md.resolved` lines [77] (1 hits) — LOW-MEDIUM: project notes

## kuttha yoga  
`_check_kuttha(ctx)` — def line 8003–8006, dispatch line 472. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Lagna Lord is **Strong** (Own/Exalted/Moolatrikona), ensuring results based on strength. **Direct outcome indicator.**

**DB cancellations:** —

**DB strength conditions:** ['The stronger the key significator planet, the more literal and direct the outcome.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 56'}]

**FLAGS:**
- very short implementation (4 lines) — likely stub/delegation

**Strength calc present:** False; helpers: _check_duphali_kuttha

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kuttha(self, ctx):
        # Kuttha: Strong planet gives result.
        # L1 is strong (Exalted/Own).
        return self._check_duphali_kuttha(ctx)  # Similar logic?
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [175, 178] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/researchs/claude.md` lines [334] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## durpaha yoga  
`_check_durpaha(ctx)` — def line 8008–8015, dispatch line 474. DB category: Tajika (Varshaphala); system: Tajika Neelakanthi

**DB rule:** Lagna Lord is in **6th, 8th, or 12th house** or Debilitated. **High effort and persistent difficulty.**

**DB cancellations:** ['Strong benefics or powerful Kamboola/Ithasala chains can convert difficulty into delayed success.']

**DB strength conditions:** ['Harder when malefics dominate and key planets lack dignity.']

**DB sources:** [{'system': 'Tajika', 'text': 'Tajika Neelakanthi', 'chapter': 'Adhyaya 4', 'verse': 'Shloka 57'}]

**Cancellation/affliction logic lines:** `# L1 in 6/8/12 or Debilitated.`

**Strength calc present:** False; helpers: get_house_num_from_lagna

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_durpaha(self, ctx):
        # Durpaha: Difficulty.
        # L1 in 6/8/12 or Debilitated.
        p1 = ctx["asc_lord"]
        house = get_house_num_from_lagna(ctx["planets"][p1], ctx["asc_sign"])
        if house in [6, 8, 12]:
            return True
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Astrology Yoga Extraction From Texts.md` lines [179] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

---
# Batch G: Garga Hora, Nadi (Bhrigu/Kashyapa/Saptarishi/Suka), Jaimini misc


## karakamsa-guru krishi yoga  
`_check_karakamsa_guru_krishi(ctx)` — def line 4499–4530, dispatch line 416. DB category: Special; system: Jaimini

**DB rule:** Jupiter in the 9th house from Karakamsa.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Strength calc present:** False; helpers: get_sign, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_karakamsa_guru_krishi(self, ctx):
        """
        Karakamsa-Guru Krishi Yoga - JUS 1.2.67 ('Same gurow viseshena')
        Formation: Jupiter in 9th house from Karakamsa (D9 sign of AK).
        Effects: Success in agriculture, land ownership, distinguished landlord.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get Karakamsha (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)  # 0-based sign index

        # 9th from Karakamsha
        ninth_from_kk = (karakamsa + 8) % 12

        # Check if Jupiter is in 9th from Karakamsha
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        jup_sign = get_sign(jup)
        if jup_sign == ninth_from_kk:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [116] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/jaimini-audit.md` lines [54] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/audit-by-grokAI.md` lines [32] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [145] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [111] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [201] (1 hits) — LOW-MEDIUM: project notes

## upapada yoga  
`_check_upapada(ctx)` — def line 4592–4642, dispatch line 436. DB category: Arudha Yogas; system: Jaimini

**DB rule:** Strong Upapada Lagna (Arudha of 12th) with benefic aspects, well-placed lord, Venus/7th lord connections. Jaimini system - marriage and spouse indicator.

**DB cancellations:** ['Results are reduced or delayed if the key planets are weak/afflicted (combustion, debilitation without cancellation, heavy malefic aspects/conjunctions, severe house/lord affliction).', 'If the relevant house lords are placed in dusthānas and are themselves weak, the yoga’s promise may manifest in a narrower, more conditional way (e.g., success with struggle or late rise).']

**DB strength conditions:** ['Stronger when the yoga-forming planets/houses are themselves strong (high Shadbala, own/exaltation/mūlatrikoṇa, vargottama), and relatively unafflicted (not severely combust, debilitated without cancellation, or defeated in war).', 'Stronger when supported by benefic influences (Jupiter/Venus/Mercury waxing Moon) on the yoga-forming factors, and when the yoga is also seen from the Moon and/or relevant divisional charts (especially D9; and D2/D10 when applicable).', 'Gives concrete results primarily during the daśā/antardaśā of the yoga-forming planets and the houses/lords they activate; supportive transits can trigger events.']

**DB sources:** [{'text': 'Jaimini Sutras', 'chapter': '1'}]

**Citations in code:** # Or aspected (Jaimini Rashi Drishti). | # Use strict Jaimini aspect logic | Upapada Yoga - Jaimini System

**Strength calc present:** False; helpers: get_arudha, get_rashi_aspects, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_upapada(self, ctx):
        """
        Upapada Yoga - Jaimini System
        Formation: Benefic planets (Jupiter/Venus/Mercury/Moon) in or aspecting the Upapada Lagna (UL).
        The Upapada Lagna is the Arudha (reflected image) of the 12th house, representing spouse, partnership, and material losses.
        Effects: The native experiences happiness and success in marriage and partnerships;
        avoids major losses and expenditures;
        gains through spouse or partner's resources;
        enjoys conjugal happiness and harmony;
        may receive support and assistance from spouse;
        experiences fewer obstacles in married life;
        gains through foreign lands or distant places;
        material prosperity through partnerships;
        harmonious relationships with spouse and in-laws;
        protection from financial losses.
        Context: The Upapada represents the reflected image of the 12th house, governing marriage, partnership, and losses - benefics here bless these areas.
        """
        # Rule: Benefics in or aspecting Upapada Lagna (UL).
        # We need to calc UL.
        # Arudha of 12th House.
        try:
            from astrology.utils import get_arudha

            ul_sign = get_arudha(12, ctx["asc_sign"], ctx["planets"])

            # Check occupied by Benefic
            # Or aspected (Jaimini Rashi Drishti).

            # Occupied
            for p in ctx["planets"]:
                if p in ctx["benefics_cache"]:
                    if get_sign(ctx["planets"][p]) == ul_sign:
                        return True

            # Aspect (Rashi Drishti)
            # Use strict Jaimini aspect logic
            from astrology.utils import get_rashi_aspects

            aspecting_signs = get_rashi_aspects(ul_sign)
            for s in aspecting_signs:
                # If benefic in aspecting sign
                for p in ctx["planets"]:
                    if p in ctx["benefics_cache"]:
                        if get_sign(ctx["planets"][p]) == s:
                            return True

        except ImportError:
            # Utils might not adhere to this import style yet
            return False

        return False
```
</details>

**tests/ hints:**
- `tests/docs/vivah_researches/chatgpt.md` lines [23, 28, 29, 34, 94, 98] (9 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/master.md` lines [266, 333, 336, 340, 778, 779] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/vivah_researches/qwen.md` lines [27, 743, 809, 919, 921, 986] (7 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/dasha_transits/claude.md` lines [229, 311, 400, 445, 472] (5 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/natal-astro.md` lines [86, 331, 393] (3 hits) — LOW-MEDIUM: project notes
- `tests/docs/dasha_transits/master.md` lines [205, 285, 398] (3 hits) — LOW-MEDIUM: project notes

## vahan yoga (jaimini)  
`_check_vahan(ctx)` — def line 3671–3711, dispatch line 438. DB category: Material Yoga; system: Jaimini

**DB rule:** Venus AND/OR Moon in the 4th house from Karakamsa. JUS 1.4.44.

**DB cancellations:** ['Malefics (especially Saturn, Rahu) in 4th from Karakamsa reduce or deny vehicles.']

**DB strength conditions:** ['Venus/Moon exalted in 4th from Karakamsa = luxury vehicles.', 'Both Venus AND Moon together = multiple vehicles or fleet ownership.']

**DB sources:** [{'text': 'Jaimini Upadesha Sutras', 'chapter': '1.4 (Sutra 44)'}]

**Citations in code:** Vahan Yoga (Jaimini) - JUS 1.4.44

**Cancellation/affliction logic lines:** `Cancellation: Malefics (Saturn, Rahu) in 4th from Karakamsa reduce/deny vehicles.` | `# Check Cancellation: Malefics in 4th from Karakamsa` | `return False  # Cancelled`

**Strength calc present:** True; helpers: get_sign, int

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vahan(self, ctx):
        """
        Vahan Yoga (Jaimini) - JUS 1.4.44
        Formation: Venus AND/OR Moon in 4th house from Karakamsa (D9 sign of AK).
        Cancellation: Malefics (Saturn, Rahu) in 4th from Karakamsa reduce/deny vehicles.
        Strength: Venus/Moon exalted = luxury vehicles. Both together = multiple vehicles.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return False

        # Get Karakamsa (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)

        # 4th from Karakamsa
        fourth_from_kk = (karakamsa + 3) % 12

        # Check Venus/Moon in 4th from Karakamsa
        formed = False
        for p in ["Venus", "Moon"]:
            if p in ctx["planets"]:
                if get_sign(ctx["planets"][p]) == fourth_from_kk:
                    formed = True
                    break

        if not formed:
            return False

        # Check Cancellation: Malefics in 4th from Karakamsa
        for m in ["Saturn", "Rahu", "Ketu"]:
            if m in ctx["planets"]:
                if get_sign(ctx["planets"][m]) == fourth_from_kk:
                    return False  # Cancelled

        return True
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [127] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/bphs-audit.md` lines [21] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/jaimini-audit.md` lines [23] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/verification_checklist.md` lines [121] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [189] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [20, 53] (2 hits) — META: lists/logs/reports, not rule sources

## dharma-karma yoga (saptarishi)  
`_check_dharma_karma_saptarishi(ctx)` — def line 6139–6173, dispatch line 514. DB category: Raja Yoga; system: Nadi

**DB rule:** Rahu in 2nd (Taurus) + Mercury+Jupiter in 11th + Saturn in 5th. Saptarishi Nadi (Jatakam 36).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Saptarishi Nadi (Mesha Lagnam)', 'chapter': 'Jatakam 36, Verse 32'}]

**Citations in code:** Strict formation per Saptarishi Nadi critical edition.

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dharma_karma_saptarishi(self, ctx):
        """
        Dharma-Karma Yoga (Saptarishi) - Jatakam 36
        Rule: Rahu in 2nd (Taurus preferred but 2nd H mainly?), Mercury + Jupiter in 11th, Saturn in 5th.
        Strict formation per Saptarishi Nadi critical edition.
        """
        # 1. Rahu in 2nd
        rahu = ctx["planets"].get("Rahu")
        if not rahu:
            return False
        h_rahu = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        if h_rahu != 2:
            return False

        # 2. Saturn in 5th
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False
        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if h_sat != 5:
            return False

        # 3. Mer + Jup in 11th
        mer = ctx["planets"].get("Mercury")
        jup = ctx["planets"].get("Jupiter")
        if not mer or not jup:
            return False

        h_mer = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if h_mer == 11 and h_jup == 11:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [137, 180] (2 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [180, 324] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [48, 171] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [78, 79] (2 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [162, 168] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part13.md` lines [91] (1 hits) — LOW-MEDIUM: project notes

## dharma-karmadhipati yoga (bhrigu)  
`_check_dharma_karmadhipati_bhrigu(ctx)` — def line 8356–8382, dispatch line 516. DB category: Named; system: Nadi

**DB rule:** Jupiter + Saturn in Conjunction OR Mutual Aspect. Bhrigu Nandi Nadi variant.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Strength calc present:** False; helpers: get_house_lord, get_sign, has_mutual_aspect

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_dharma_karmadhipati_bhrigu(self, ctx):
        """Dharma-Karmadhipati Yoga (Bhrigu): 9L+10L conjunct/mutual-aspect/exchange."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l9 = get_house_lord(9, asc_sign)
        l10 = get_house_lord(10, asc_sign)
        if not l9 or not l10 or l9 not in planets or l10 not in planets:
            return False
        s9 = get_sign(planets[l9])
        s10 = get_sign(planets[l10])
        conjunct = s9 == s10
        h9_target = (asc_sign + 9) % 12
        h10_target = (asc_sign + 8) % 12
        exchange = s9 == h10_target and s10 == h9_target
        mutual_asp = has_mutual_aspect(l9, l10, planets) if not conjunct else False
        if not conjunct and not exchange and not mutual_asp:
            return False
        link = (
            "Conjunction" if conjunct else ("Exchange" if exchange else "Mutual Aspect")
        )
        return {
            "9th_lord": l9,
            "10th_lord": l10,
            "link": link,
            "is_formed": True,
            "note": "Most eminent Raja Yoga. Destiny and career aligned.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/audits/audit-by-chatgpt .md` lines [46, 65, 67, 124] (4 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [21, 138] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [80, 81] (2 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [174, 180] (2 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [317] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-chatgpt.md` lines [38] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## kantaka yoga (nadi)  
`_check_kantaka_nadi(ctx)` — def line 8384–8408, dispatch line 522. DB category: Named; system: Nadi

**DB rule:** Mars + Ketu in Conjunction. Bhrigu Nandi Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part II: Two Planet Combinations'}]

**Citations in code:** """Kantaka Yoga (Nadi): Jupiter in kendra afflicted by Mars/Saturn/Rahu.""" | def _check_kantaka_nadi(self, ctx):

**Cancellation/affliction logic lines:** `"""Kantaka Yoga (Nadi): Jupiter in kendra afflicted by Mars/Saturn/Rahu."""` | `afflictors = [` | `if not afflictors:` | `"afflictors": afflictors,`

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kantaka_nadi(self, ctx):
        """Kantaka Yoga (Nadi): Jupiter in kendra afflicted by Mars/Saturn/Rahu."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        if jup is None:
            return False
        jup_h = get_house_num_from_lagna(get_sign(jup), asc_sign)
        if not check_kendra(jup_h):
            return False
        jup_sign = get_sign(jup)
        afflictors = [
            m
            for m in ["Mars", "Saturn", "Rahu"]
            if m in planets and get_sign(planets[m]) == jup_sign
        ]
        if not afflictors:
            return False
        return {
            "jupiter_house": jup_h,
            "afflictors": afflictors,
            "is_formed": True,
            "status": "Arishta",
            "note": "Obstacles to prosperity despite Jupiter in kendra.",
        }
```
</details>

**tests/ hints:**
- `tests/comprehensive_astrology_reference_part18_constants.md` lines [21] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/data/extracted_yogas_info.txt` lines [141] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/misc/missing_yogas_part2.md` lines [57] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [28] (1 hits) — META: lists/logs/reports, not rule sources

## saraswati yoga (nadi)  
`_check_saraswati_nadi(ctx)` — def line 8410–8429, dispatch line 526. DB category: Named; system: Nadi

**DB rule:** Jupiter, Venus, and Mercury in Kendras/Trikonas/2nd house with good dignity. Named after Goddess Saraswati - grants knowledge, arts, and eloquence.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bhrigu Nandi Nadi', 'chapter': 'Part III: Three Planet Combinations'}]

**Citations in code:** """Saraswati Yoga (Nadi): Jupiter AND Venus AND Mercury ALL in Kendras/Trikonas/2nd with good dignity.""" | def _check_saraswati_nadi(self, ctx):

**Cancellation/affliction logic lines:** `if dig in ["Debilitated", "Enemy", "GreatEnemy"]:`

**Strength calc present:** False; helpers: check_kendra, check_trikona, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_saraswati_nadi(self, ctx):
        """Saraswati Yoga (Nadi): Jupiter AND Venus AND Mercury ALL in Kendras/Trikonas/2nd with good dignity."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        details = {}
        for p in ["Jupiter", "Venus", "Mercury"]:
            if p not in planets:
                return False
            h = get_house_num_from_lagna(get_sign(planets[p]), asc_sign)
            if not (check_kendra(h) or check_trikona(h) or h == 2):
                return False
            dig = get_planet_dignity(p, planets[p])
            if dig in ["Debilitated", "Enemy", "GreatEnemy"]:
                return False
            details[p] = {"house": h, "dignity": dig}
        return {
            "planets": details,
            "is_formed": True,
            "note": "All three wisdom planets in favorable houses with good dignity. Saraswati's blessings.",
        }
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [333, 335, 336] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [143, 144] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/vivah_researches/master.md` lines [390, 1117] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [54, 148] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/audits/list-by-gemini.md` lines [115, 191] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [251, 252] (2 hits) — LOW-MEDIUM: project notes

## suki nadi yoga  
`_check_suki_nadi(ctx)` — def line 7111–7142, dispatch line 534. DB category: Named; system: Nadi

**DB rule:** Venus in Lagna + Saturn aspectsit + Rahu/Ketu axis involved. Shuka Nadi.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Shuka Nadi', 'chapter': 'Adhyatmika Yogas'}]

**Citations in code:** Suki Nadi Yoga | def _check_suki_nadi(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_suki_nadi(self, ctx):
        """
        Suki Nadi Yoga
        1. Venus in Lagna.
        2. Saturn aspects Venus.
        3. Rahu/Ketu involved.
        """
        # 1. Ven in 1
        ven = ctx["planets"].get("Venus")
        if not ven:
            return False
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if h_ven != 1:
            return False

        # 2. Sat aspects Ven (3, 7, 10 aspects of Saturn)
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        (get_sign(ven) - get_sign(sat)) % 12
        # Aspects: 7th (6 signs away?), 3rd (2 signs away?), 10th (9 signs away?).
        # Standard relative count:
        # Saturn aspects 3, 7, 10 from itself.
        # So Ven must be in 3rd, 7th, or 10th relative house from Saturn.
        # House count = (VenSign - SatSign)%12 + 1
        rel_pos = ((get_sign(ven) - get_sign(sat)) % 12) + 1
        if rel_pos not in [3, 7, 10]:
            return False

        # 3. Nodes involved (Check conjunction or interaction)
        return True  # Simplified
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [147] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/nadi.md` lines [98] (1 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/nadi-audit.md` lines [77] (1 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/reports/yoga_corrections_report.md` lines [30] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [28] (1 hits) — META: lists/logs/reports, not rule sources

## arishta yoga (garga - mars/jupiter exchange)  
`_check_garga_arishta_mars_jup(ctx)` — def line 8496–8512, dispatch line 546. DB category: Arishta; system: Garga Hora

**DB rule:** Mars in Sagittarius/Pisces AND Jupiter in Aries/Scorpio (Mutual Exchange of Signs).

**DB cancellations:** ['Strong Lagna can mitigate.']

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (Principle 6)', 'chapter': 'Arishta Section'}]

**Citations in code:** """Arishta (Garga): Mars-Jupiter sign exchange (Parivartana).""" | "note": "Mars-Jupiter exchange. Conflicting energies per Garga.", | def _check_garga_arishta_mars_jup(self, ctx):

**Strength calc present:** False; helpers: get_sign, get_sign_lord

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_arishta_mars_jup(self, ctx):
        """Arishta (Garga): Mars-Jupiter sign exchange (Parivartana)."""
        planets = ctx["planets"]
        mars = planets.get("Mars")
        jup = planets.get("Jupiter")
        if mars is None or jup is None:
            return False
        if (
            get_sign_lord(get_sign(mars)) == "Jupiter"
            and get_sign_lord(get_sign(jup)) == "Mars"
        ):
            return {
                "is_formed": True,
                "status": "Arishta",
                "note": "Mars-Jupiter exchange. Conflicting energies per Garga.",
            }
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [108, 110, 117, 232, 236, 238] (14 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [70, 105, 106, 131, 135, 136] (7 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [171, 172, 431, 456, 457] (5 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/audits/list-by-gemini.md` lines [141, 145, 146, 147, 148] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_checklist.md` lines [11, 12, 13, 17, 18] (5 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [74, 152, 153, 154] (4 hits) — LOW-MEDIUM: project notes

## arishta yoga (garga - rahu/moon)  
`_check_garga_arishta_rahu_moon(ctx)` — def line 8514–8527, dispatch line 548. DB category: Arishta; system: Garga Hora

**DB rule:** Rahu conjunct or afflicting Moon. Garga Hora - creates mental/emotional Arishta (adversity). Also called Grahan (eclipse) yoga. Remedies prescribed.

**DB cancellations:** ['Benefic aspects can mitigate.']

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (Principles 8-9)', 'chapter': 'Arishta Section'}]

**FLAGS:**
- method defined 2x at lines [5194, 8514]; only the last (line 8514) runs

**Citations in code:** """Arishta (Garga): Rahu conjunct Moon.""" | "note": "Rahu-Moon conjunction (Grahan Yoga per Garga). Mental disturbance.", | def _check_garga_arishta_rahu_moon(self, ctx):

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_arishta_rahu_moon(self, ctx):
        """Arishta (Garga): Rahu conjunct Moon."""
        planets = ctx["planets"]
        moon = planets.get("Moon")
        rahu = planets.get("Rahu")
        if moon is None or rahu is None:
            return False
        if get_sign(moon) == get_sign(rahu):
            return {
                "is_formed": True,
                "status": "Arishta",
                "note": "Rahu-Moon conjunction (Grahan Yoga per Garga). Mental disturbance.",
            }
        return False
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [108, 110, 117, 232, 236, 238] (14 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [70, 105, 106, 131, 135, 136] (7 hits) — LOW-MEDIUM: project notes
- `tests/data/reports/researchs/grok.md` lines [171, 172, 431, 456, 457] (5 hits) — LOW: AI-generated; known errors found previously in grok/part18 files
- `tests/docs/audits/list-by-gemini.md` lines [141, 145, 146, 147, 148] (5 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_checklist.md` lines [11, 12, 13, 17, 18] (5 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [74, 152, 153, 154] (4 hits) — LOW-MEDIUM: project notes

## chatra yoga (garga)  
`_check_chatra_garga(ctx)` — def line 6451–6472, dispatch line 550. DB category: Raja; system: Garga Hora

**DB rule:** All planets occupy ONLY the 1st, 2nd, 7th, and 12th houses. (Sutra 30).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Extracts/Principles'}]

**Citations in code:** # Garga Sutra 30 says "If planets stay in 7th, 12th, 2nd, 1st..." | Chatra Yoga (Garga) - Garga Hora Sutra 30 | Distinct from BPHS Chatra (7 consecutive houses). | def _check_chatra_garga(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign, set

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_chatra_garga(self, ctx):
        """
        Chatra Yoga (Garga) - Garga Hora Sutra 30
        Formation: All planets occupy ONLY the 1st, 2nd, 7th, and 12th houses.
        Distinct from BPHS Chatra (7 consecutive houses).
        """
        # Rule: All planets in [1, 2, 7, 12] only.
        allowed_houses = [1, 2, 7, 12]
        occupied_houses = set()

        for p in ctx["planets"]:
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h not in allowed_houses:
                return False
            occupied_houses.add(h)

        # Optional: Must all allowed houses be occupied?
        # Usually "occupy only" implies constraint, not necessarily filling all.
        # But Chatra implies a "Canopy" shape.
        # Garga Sutra 30 says "If planets stay in 7th, 12th, 2nd, 1st..."
        # We will assume constraint: No planets outside these houses.
        return True
```
</details>

**tests/ hints:**
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [404, 406, 407, 411] (4 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/data/extracted_yogas_info.txt` lines [17, 155] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/garga-hora.md` lines [99, 197] (2 hits) — MEDIUM: source digest (not primary text) — verify against original sloka
- `tests/docs/audits/garga-hora-audit.md` lines [16, 75] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [63, 195] (2 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/verification_checklist.md` lines [18, 137] (2 hits) — LOW-MEDIUM: project notes

## dhana yoga (garga - saturn/mars/moon/sun)  
`_check_garga_dhana_4planets(ctx)` — def line 8529–8542, dispatch line 552. DB category: Dhana; system: Garga Hora

**DB rule:** Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house. Strict sign/house specific formation per Garga Hora.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (Principle 52)', 'chapter': 'Dhana Section'}]

**Citations in code:** """Dhana Yoga (Garga): Saturn, Mars, Moon, Sun all in 2nd/11th.""" | "note": "All four in wealth houses. Financial gains per Garga.", | def _check_garga_dhana_4planets(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_dhana_4planets(self, ctx):
        """Dhana Yoga (Garga): Saturn, Mars, Moon, Sun all in 2nd/11th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        for p in ["Saturn", "Mars", "Moon", "Sun"]:
            if p not in planets:
                return False
            h = get_house_num_from_lagna(get_sign(planets[p]), asc_sign)
            if h not in [2, 11]:
                return False
        return {
            "is_formed": True,
            "note": "All four in wealth houses. Financial gains per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/audits/list-by-deepseek.md` lines [3, 4, 5, 6, 9, 10] (25 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [18, 19, 25, 29, 65, 75] (23 hits) — LOW-MEDIUM: project notes
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [33, 88, 90, 96, 102, 114] (19 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/researchs/Raja Yogas (Royal Combinations).md` lines [65, 77, 111, 115, 127, 139] (8 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/checklists/yoga_checklist.md` lines [33, 34, 35, 36, 53, 184] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/audit-by-grokAI.md` lines [2, 10, 17, 25, 39] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## garga mula raja yoga  
`_check_garga_mula_raja(ctx)` — def line 6638–6670, dispatch line 554. DB category: Raja; system: Garga Hora

**DB rule:** Saturn + Moon in Lagna AND Mars in 10th AND Sun + Jupiter in Trines (5th/9th). (Sutra 24).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (quoted in extracts)', 'chapter': 'Rajayoga Section'}]

**Citations in code:** Garga Mula Raja Yoga - Garga Hora Sutra 24 | def _check_garga_mula_raja(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_mula_raja(self, ctx):
        """
        Garga Mula Raja Yoga - Garga Hora Sutra 24
        Formation: Saturn + Moon in Lagna, Mars in 10th, Sun + Jupiter in Trikona (5/9).
        """
        # 1. Saturn + Moon in Lagna (House 1)
        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        if not sat or not mon:
            return False

        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        h_mon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if h_sat != 1 or h_mon != 1:
            return False

        # 2. Mars in 10th
        mar = ctx["planets"].get("Mars")
        if not mar:
            return False
        if get_house_num_from_lagna(get_sign(mar), ctx["asc_sign"]) != 10:
            return False

        # 3. Sun + Jupiter in Trikona (5 or 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if not sun or not jup:
            return False

        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        return h_sun in [5, 9] and h_jup in [5, 9]
```
</details>

**tests/ hints:**
- `tests/docs/audits/garga-hora-audit.md` lines [27, 28] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/data/extracted_yogas_info.txt` lines [157] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [7] (1 hits) — META: lists/logs/reports, not rule sources
- `tests/docs/reports/yoga_diff_report_final.md` lines [6] (1 hits) — META: lists/logs/reports, not rule sources

## rajayoga (garga - jupiter lagna, venus 12th)  
`_check_garga_raja_jup_ven12(ctx)` — def line 8544–8559, dispatch line 556. DB category: Raja; system: Garga Hora

**DB rule:** Jupiter in Lagna + Venus in 12th + All other planets placed between them (Houses 2-11).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (User Cited/75 Principles Extension)', 'chapter': 'Extracts/Principles'}]

**Citations in code:** """Rajayoga (Garga): Jupiter in 1st + Venus in 12th.""" | "note": "Jupiter Lagna + Venus 12th. Family prosperity per Garga.", | def _check_garga_raja_jup_ven12(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_jup_ven12(self, ctx):
        """Rajayoga (Garga): Jupiter in 1st + Venus in 12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        ven = planets.get("Venus")
        if jup is None or ven is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 1:
            return False
        if get_house_num_from_lagna(get_sign(ven), asc_sign) != 12:
            return False
        return {
            "is_formed": True,
            "note": "Jupiter Lagna + Venus 12th. Family prosperity per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - jupiter in 8th, venus in 3rd)  
`_check_garga_raja_jup8_ven3(ctx)` — def line 8561–8573, dispatch line 558. DB category: Raja; system: Garga Hora

**DB rule:** Jupiter in 8th house + Venus in 3rd house. Garga Hora - occult wisdom with artistic courage. Inheritance, healing abilities, creative expression.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (quoted in extracts)', 'chapter': 'Rajayoga Section'}]

**Citations in code:** """Rajayoga (Garga): Jupiter in 8th + Venus in 3rd.""" | def _check_garga_raja_jup8_ven3(self, ctx): | return {"is_formed": True, "note": "Hidden wealth and courage per Garga."}

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_jup8_ven3(self, ctx):
        """Rajayoga (Garga): Jupiter in 8th + Venus in 3rd."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        ven = planets.get("Venus")
        if jup is None or ven is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 8:
            return False
        if get_house_num_from_lagna(get_sign(ven), asc_sign) != 3:
            return False
        return {"is_formed": True, "note": "Hidden wealth and courage per Garga."}
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - libra lagna specific)  
`_check_garga_raja_libra(ctx)` — def line 8575–8585, dispatch line 560. DB category: Raja; system: Garga Hora

**DB rule:** Lagna Libra AND Moon + Mercury in 9th house (Gemini). Strict Garga rule for Libra Ascendant.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Rajayoga Section'}]

**Citations in code:** """Rajayoga (Garga - Libra): Libra lagna + Saturn exalted in lagna.""" | "note": "Exalted Saturn in Libra lagna. Shasha variant per Garga.", | def _check_garga_raja_libra(self, ctx):

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_libra(self, ctx):
        """Rajayoga (Garga - Libra): Libra lagna + Saturn exalted in lagna."""
        if ctx["asc_sign"] != 6:
            return False
        sat = ctx["planets"].get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False
        return {
            "is_formed": True,
            "note": "Exalted Saturn in Libra lagna. Shasha variant per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - moon & mercury in gemini 9th)  
`_check_garga_raja_moon_mer_gem9(ctx)` — def line 8587–8602, dispatch line 562. DB category: Raja; system: Garga Hora

**DB rule:** Moon + Mercury in Gemini in 9th house. (Implies Libra Lagna). Strict sign/house specific.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (compilation as quoted in available texts)', 'chapter': 'Rajayoga combinations (traditional enumerated list, no verse numbering in available source)'}]

**Citations in code:** """Rajayoga (Garga): Moon & Mercury in Gemini in 9th.""" | "note": "Moon+Mercury in Gemini 9th. Intellectual fortune per Garga.", | def _check_garga_raja_moon_mer_gem9(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_moon_mer_gem9(self, ctx):
        """Rajayoga (Garga): Moon & Mercury in Gemini in 9th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        if moon is None or mer is None:
            return False
        if get_sign(moon) != 2 or get_sign(mer) != 2:
            return False
        if get_house_num_from_lagna(2, asc_sign) != 9:
            return False
        return {
            "is_formed": True,
            "note": "Moon+Mercury in Gemini 9th. Intellectual fortune per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - moon/saturn 2nd, jupiter aries)  
`_check_garga_raja_moon_sat2_jup_ari(ctx)` — def line 8604–8617, dispatch line 564. DB category: Mixed; system: Garga Hora

**DB rule:** Lagna Libra; Moon + Saturn in 2nd (Scorpio); Jupiter in 7th (Aries); Rahu + Venus in 10th (Cancer). All conditions mandatory.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (quoted in extracts)', 'chapter': 'Rajayoga Section'}]

**Citations in code:** """Rajayoga (Garga): Moon+Saturn in 2nd + Jupiter in Aries.""" | def _check_garga_raja_moon_sat2_jup_ari(self, ctx): | return {"is_formed": True, "note": "Wealth with Jupiter's blessings per Garga."}

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_moon_sat2_jup_ari(self, ctx):
        """Rajayoga (Garga): Moon+Saturn in 2nd + Jupiter in Aries."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        for p in ["Moon", "Saturn", "Jupiter"]:
            if p not in planets:
                return False
        if get_house_num_from_lagna(get_sign(planets["Moon"]), asc_sign) != 2:
            return False
        if get_house_num_from_lagna(get_sign(planets["Saturn"]), asc_sign) != 2:
            return False
        if get_sign(planets["Jupiter"]) != 0:
            return False
        return {"is_formed": True, "note": "Wealth with Jupiter's blessings per Garga."}
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - saturn 6th libra)  
`_check_garga_raja_sat6_libra(ctx)` — def line 8619–8631, dispatch line 566. DB category: Raja; system: Garga Hora

**DB rule:** Lagna Taurus; Saturn in 6th house (Libra) Exalted. Strict sign/house specific.

**DB cancellations:** —

**DB strength conditions:** ['Saturn is exalted in Libra, adding to the strength.']

**DB sources:** [{'text': 'Garga Hora Shastra (75 Key Principles)', 'chapter': 'Extracts/Principles'}]

**Citations in code:** """Rajayoga (Garga): Saturn in Libra identical with 6th house.""" | "note": "Exalted Saturn destroying enemies per Garga.", | def _check_garga_raja_sat6_libra(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_sat6_libra(self, ctx):
        """Rajayoga (Garga): Saturn in Libra identical with 6th house."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False
        if get_house_num_from_lagna(6, asc_sign) != 6:
            return False
        return {
            "is_formed": True,
            "note": "Exalted Saturn destroying enemies per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - sun in 9th leo)  
`_check_garga_raja_sun9_leo(ctx)` — def line 8633–8645, dispatch line 568. DB category: Raja; system: Garga Hora

**DB rule:** Lagna Sagittarius; Sun in 9th house (Leo). Strict sign/house specific.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (75 Key Principles)', 'chapter': 'Extracts/Principles'}]

**Citations in code:** """Rajayoga (Garga): Sun in Leo in 9th house.""" | "note": "Sun own-sign in dharma. Royal fortune per Garga.", | def _check_garga_raja_sun9_leo(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_sun9_leo(self, ctx):
        """Rajayoga (Garga): Sun in Leo in 9th house."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sun = planets.get("Sun")
        if sun is None or get_sign(sun) != 4:
            return False
        if get_house_num_from_lagna(4, asc_sign) != 9:
            return False
        return {
            "is_formed": True,
            "note": "Sun own-sign in dharma. Royal fortune per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## rajayoga (garga - venus/jupiter/moon pisces)  
`_check_garga_raja_ven_jup_moon_pisces(ctx)` — def line 8647–8656, dispatch line 570. DB category: Raja; system: Garga Hora

**DB rule:** Venus + Jupiter + Moon all conjunct in Pisces.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (75 Key Principles)', 'chapter': 'Extracts/Principles'}]

**Citations in code:** """Rajayoga (Garga): Venus+Jupiter+Moon all in Pisces.""" | "note": "Triple benefic in Pisces. Exceptional fortune per Garga.", | def _check_garga_raja_ven_jup_moon_pisces(self, ctx):

**Strength calc present:** False; helpers: get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_raja_ven_jup_moon_pisces(self, ctx):
        """Rajayoga (Garga): Venus+Jupiter+Moon all in Pisces."""
        planets = ctx["planets"]
        for p in ["Venus", "Jupiter", "Moon"]:
            if p not in planets or get_sign(planets[p]) != 11:
                return False
        return {
            "is_formed": True,
            "note": "Triple benefic in Pisces. Exceptional fortune per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/verification_checklist.md` lines [46, 106, 107, 108, 109, 110] (20 hits) — LOW-MEDIUM: project notes
- `tests/docs/checklists/yoga_checklist.md` lines [63, 147, 148, 149, 150, 152] (19 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [40, 107, 111, 112, 113, 114] (18 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/garga-hora-audit.md` lines [21, 26, 41, 42, 43, 44] (14 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [35, 155, 204, 213, 214, 304] (6 hits) — LOW-MEDIUM: project notes
- `tests/docs/audits/list-by-deepseek.md` lines [45, 105, 106, 107, 108] (5 hits) — MEDIUM-LOW: prior AI audit; leads only

## shubha yoga (garga - jiva lagna)  
`_check_garga_shubha_jiva_lagna(ctx)` — def line 8658–8679, dispatch line 574. DB category: Raja; system: Garga Hora

**DB rule:** Jupiter in 1st house (Lagna). Garga Hora - simple but powerful protection. Best in own/exalted signs. Grants wisdom, health, and divine blessing.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra (quoted in extracts)', 'chapter': 'Extracts/Principles'}]

**Citations in code:** """Shubha Yoga (Garga): Jupiter in lagna aspected/conjoined by benefics.""" | "note": "Jupiter in lagna with benefics. Auspicious per Garga.", | def _check_garga_shubha_jiva_lagna(self, ctx):

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_garga_shubha_jiva_lagna(self, ctx):
        """Shubha Yoga (Garga): Jupiter in lagna aspected/conjoined by benefics."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        if jup is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 1:
            return False
        jup_sign = get_sign(jup)
        bens = [
            b
            for b in NATURAL_BENEFICS
            if b in planets and b != "Jupiter" and get_sign(planets[b]) == jup_sign
        ]
        if not bens:
            return False
        return {
            "benefics_with_jupiter": bens,
            "is_formed": True,
            "note": "Jupiter in lagna with benefics. Auspicious per Garga.",
        }
```
</details>

**tests/ hints:**
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [10, 281, 282] (3 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [152, 167] (2 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [56] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/AI_researchs_on_signs_houses_planets/Z-reseach.md` lines [608] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/sources/occults/claude.md` lines [503] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/sources/occults/grok.md` lines [209] (1 hits) — LOW: AI-generated; known errors found previously in grok/part18 files

## surya-vyaya daridra yoga (garga)  
`_check_surya_vyaya_daridra_garga(ctx)` — def line 6593–6636, dispatch line 578. DB category: Dosha; system: Garga Hora

**DB rule:** Sun in 12th House. (Sutra 33.5).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Sutra 33.5'}]

**Citations in code:** Surya-Vyaya Daridra Yoga (Garga) - 'Sun-Expense Poverty' from Garga Hora | def _check_surya_vyaya_daridra_garga(self, ctx):

**Cancellation/affliction logic lines:** `Formation: Sun in malefic positions (debilitated or in dusthana houses 6/8/12) AND malefic planets in wealth houses (2nd` | `# Check if Sun is debilitated` | `sun_debilitated = sun_dignity == "Debilitated"` | `# Combination of Sun in dusthana/debilitated and malefics in wealth houses` | `return (sun_in_dusthana or sun_debilitated) and malefics_in_wealth`

**Strength calc present:** False; helpers: check_dusthana, get_house_num_from_lagna, get_planet_dignity, get_planet_in_house, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_surya_vyaya_daridra_garga(self, ctx):
        """
        Surya-Vyaya Daridra Yoga (Garga) - 'Sun-Expense Poverty' from Garga Hora
        Formation: Sun in malefic positions (debilitated or in dusthana houses 6/8/12) AND malefic planets in wealth houses (2nd and 11th).
        Effects: The native faces poverty and financial struggles;
        suffers due to excessive expenses or wasteful spending;
        may lose wealth through government or authority figures (Sun connection);
        experiences obstacles in income generation;
        may have issues with father or authority figures affecting finances;
        tendency towards financial mismanagement;
        gains are lost or spent unnecessarily;
        may face penalties or fines from government sources;
        financial instability due to ego or pride-related decisions.
        Context: Combines the power of Sun (authority/government) with Vyaya (expense/loss) to create financial difficulties.
        """
        # This yoga involves Sun in inauspicious positions combined with malefic influence on wealth houses
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # Check if Sun is in dusthana houses (6, 8, 12) which indicate expenses/losses
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        sun_in_dusthana = check_dusthana(sun_house)

        # Check if Sun is debilitated
        sun_dignity = get_planet_dignity("Sun", sun)
        sun_debilitated = sun_dignity == "Debilitated"

        # Check wealth houses (2nd and 11th) for malefic influence
        wealth_houses = [2, 11]
        malefics_in_wealth = False
        for house in wealth_houses:
            planets_in_house = get_planet_in_house(
                house, ctx["asc_sign"], ctx["planets"]
            )
            for p in planets_in_house:
                if p in NATURAL_MALEFICS:
                    malefics_in_wealth = True
                    break
            if malefics_in_wealth:
                break

        # Combination of Sun in dusthana/debilitated and malefics in wealth houses
        return (sun_in_dusthana or sun_debilitated) and malefics_in_wealth
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [169] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [11] (1 hits) — META: lists/logs/reports, not rule sources

## vishesha raja yoga (garga)  
`_check_vishesha_raja_garga(ctx)` — def line 6774–6825, dispatch line 582. DB category: Raja; system: Garga Hora

**DB rule:** Venus in Lagna + Mercury in 12th + Malefic in 2nd. (Cancellation: Sun in 12th).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Garga Hora Shastra', 'chapter': 'Sutra 31'}]

**Citations in code:** Context: Named after the special nature of this yoga in Garga system - grants distinctive royal status. | Formation: Specific planetary combination in Garga system indicating special royal status. | Vishesha Raja Yoga (Garga) - BPHS | def _check_vishesha_raja_garga(self, ctx):

**Cancellation/affliction logic lines:** `Rule: Venus in Lagna + Mercury in 12th + Malefic in 2nd. (Cancellation: Sun in 12th).` | `# Cancellation: Sun in 12th`

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_vishesha_raja_garga(self, ctx):
        """
        Vishesha Raja Yoga (Garga) - BPHS
        Formation: Specific planetary combination in Garga system indicating special royal status.
        Effects: The native attains special or unique positions of authority;
        gains through distinctive or unusual means;
        enjoys respect and honor from specific quarters;
        possesses unique executive abilities and leadership qualities;
        achieves success through innovative and non-conventional approaches;
        blessed with special wealth and resources;
        has a distinctive commanding presence and authority;
        may be involved in specialized governance or administrative roles;
        combines material success with unique spiritual wisdom;
        gains through special dharmic activities and righteous actions.
        Context: Named after the special nature of this yoga in Garga system - grants distinctive royal status.
        Rule: Venus in Lagna + Mercury in 12th + Malefic in 2nd. (Cancellation: Sun in 12th).
        """
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")

        if not ven or not mer:
            return False

        asc = ctx["asc_sign"]

        # 1. Venus in Lagna (1st)
        if get_house_num_from_lagna(get_sign(ven), asc) != 1:
            return False

        # 2. Mercury in 12th
        if get_house_num_from_lagna(get_sign(mer), asc) != 12:
            return False

        # Cancellation: Sun in 12th
        sun = ctx["planets"].get("Sun")
        if sun and get_house_num_from_lagna(get_sign(sun), asc) == 12:
            return False

        # 3. Malefic in 2nd
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        malefic_in_2nd = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            mp = ctx["planets"][m]
            if get_house_num_from_lagna(get_sign(mp), asc) == 2:
                malefic_in_2nd = True
                break

        return malefic_in_2nd
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [171] (1 hits) — LOW-MEDIUM: project notes
- `tests/docs/reports/yoga_corrections_report.md` lines [13] (1 hits) — META: lists/logs/reports, not rule sources

## deva mani yoga  
`_check_deva_mani_yoga(ctx)` — def line 7517–7523, dispatch line 584. DB category: Zoomorphic; system: Asva Sastra

**DB rule:** Specific whorl on the neck/chest of the horse.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Asva Sastra (Shalihotra)', 'chapter': 'Markings'}]

**Strength calc present:** False; helpers: get_house_lord, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_deva_mani_yoga(self, ctx):
        # 11th lord in Kendra/Trikona
        l11 = get_house_lord(11, ctx["asc_sign"])
        h = get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l11, 0)), ctx["asc_sign"]
        )
        return h in [1, 4, 7, 10, 5, 9]
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [172] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [305] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## jayamangala yoga  
`_check_jayamangala(ctx)` — def line 8683–8705, dispatch line 586. DB category: Zoomorphic; system: Asva Sastra

**DB rule:** Specific configuration of markings on the horse associated with Mars.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Asva Sastra (Shalihotra)', 'chapter': 'Markings'}]

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jayamangala(self, ctx):
        """Jayamangala: All benefics in kendras, no malefics in kendras."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        bens = []
        for b in NATURAL_BENEFICS:
            if b in planets:
                h = get_house_num_from_lagna(get_sign(planets[b]), asc_sign)
                if not check_kendra(h):
                    return False
                bens.append(b)
        if not bens:
            return False
        for m in NATURAL_MALEFICS:
            if m in planets and check_kendra(
                get_house_num_from_lagna(get_sign(planets[m]), asc_sign)
            ):
                return False
        return {
            "benefics": bens,
            "is_formed": True,
            "note": "Auspicious victory. Benefics guard kendras.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [173] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [306] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## pushkala yoga (bharadvaja)  
`_check_pushkala_bharadvaja(ctx)` — def line 8734–8770, dispatch line 590. DB category: Raja; system: Bharadvaja Hora

**DB rule:** Moon with Lagna Lord in a Kendra, aspected by a strong planet.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Bharadvaja Hora', 'chapter': 'Lineage'}]

**Strength calc present:** False; helpers: check_kendra, get_house_num_from_lagna, get_planet_dignity, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_pushkala_bharadvaja(self, ctx):
        """Pushkala (Bharadvaja): Moon with Lagna Lord in a Kendra, aspected by a strong planet."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        moon = planets.get("Moon")
        if moon is None:
            return False
        moon_sign = get_sign(moon)
        ll_sign = get_sign(planets[ll])
        # Moon and LL must be in the same kendra house
        moon_h = get_house_num_from_lagna(moon_sign, asc_sign)
        get_house_num_from_lagna(ll_sign, asc_sign)
        if not check_kendra(moon_h):
            return False
        if moon_sign != ll_sign:
            return False  # Moon WITH Lagna Lord (same sign)
        # Must be aspected by a strong planet
        aspected_by_strong = False
        for p, lon in planets.items():
            if p in ["Ascendant", "Uranus", "Neptune", "Pluto", ll, "Moon"]:
                continue
            p_dig = get_planet_dignity(p, lon)
            if p_dig in ["Exalted", "Own", "Moolatrikona"]:
                p_sign = get_sign(lon)
                dist = (p_sign - moon_sign) % 12
                if dist in [3, 6, 9]:  # Aspects (4th, 7th, 10th)
                    aspected_by_strong = True
                    break
        if not aspected_by_strong:
            return False
        return {
            "lagna_lord": ll,
            "moon_house": moon_h,
            "is_formed": True,
            "note": "Moon+LL in kendra aspected by strong planet per Bharadvaja.",
        }
```
</details>

**tests/ hints:**
- `tests/non sage researchs/Raja Yogas (Royal Combinations).md` lines [141, 143, 144] (3 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/bphs-audit.md` lines [56, 58] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [217, 218] (2 hits) — LOW-MEDIUM: project notes
- `tests/data/extracted_yogas_info.txt` lines [175] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [277] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [27] (1 hits) — MEDIUM-LOW: prior AI audit; leads only

## brihaspati raja yoga  
`_check_brihaspati_raja(ctx)` — def line 8772–8793, dispatch line 592. DB category: Raja; system: Brihaspati Hora

**DB rule:** Saturn in the 10th House AND Moon in the 4th House (specifically in Cancer/Capricorn).

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Brihaspati Hora', 'chapter': 'Raja Yoga'}]

**Strength calc present:** False; helpers: get_house_num_from_lagna, get_sign

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_brihaspati_raja(self, ctx):
        """Brihaspati Raja (Brihaspati Hora): Saturn in 10th + Moon in 4th (Cancer/Capricorn)."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        moon = planets.get("Moon")
        if sat is None or moon is None:
            return False
        sat_h = get_house_num_from_lagna(get_sign(sat), asc_sign)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc_sign)
        if sat_h != 10 or moon_h != 4:
            return False
        moon_sign = get_sign(moon)
        # Specifically in Cancer (3) or Capricorn (9) for full effect
        specific = moon_sign in [3, 9]
        return {
            "saturn_house": 10,
            "moon_house": 4,
            "moon_sign_specific": specific,
            "is_formed": True,
            "note": "Saturn 10th + Moon 4th. Makes a King per Brihaspati Hora.",
        }
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [176] (1 hits) — LOW-MEDIUM: project notes

## dhana-karma yoga  
`_check_kashyapa_dhana(ctx)` — def line 7367–7384, dispatch line 598. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Saturn and Venus planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: abs, get_sign, is_conjunct

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kashyapa_dhana(self, ctx):
        # Rule: Saturn and Venus planetary pair (Conjunction or Mutual Aspect).
        saturn = ctx["planets"].get("Saturn")
        venus = ctx["planets"].get("Venus")
        if not saturn or not venus:
            return False

        # Check Conjunction
        if is_conjunct("Saturn", "Venus", ctx["planets"]):
            return True

        # Check simple mutual aspect (1/7 axis)
        s_sign = get_sign(saturn)
        v_sign = get_sign(venus)
        if abs(s_sign - v_sign) == 6:
            return True

        return False
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [179] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [181] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## dharma-karma yoga (kashyapa)  
`_check_kashyapa_dharma_karma(ctx)` — def line 8831–8839, dispatch line 600. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Saturn and Jupiter planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: _check_kashyapa_pair

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kashyapa_dharma_karma(self, ctx):
        """Dharma-Karma (Kashyapa): Saturn AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Jupiter pair. Profession with wisdom, success after delay per Kashyapa."
        )
        return result
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [137, 180] (2 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [180, 324] (2 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only
- `tests/docs/audits/list-by-deepseek.md` lines [48, 171] (2 hits) — MEDIUM-LOW: prior AI audit; leads only
- `tests/docs/checklists/yoga_enrichment_checklist.md` lines [78, 79] (2 hits) — LOW-MEDIUM: project notes
- `tests/scripts/tools/suspicious_names_report.txt` lines [162, 168] (2 hits) — LOW-MEDIUM: project notes
- `tests/comprehensive_astrology_reference_part13.md` lines [91] (1 hits) — LOW-MEDIUM: project notes

## jivatma yoga  
`_check_jivatma(ctx)` — def line 8841–8849, dispatch line 602. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Sun and Jupiter planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: _check_kashyapa_pair

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_jivatma(self, ctx):
        """Jivatma Yoga (Kashyapa): Sun AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Jupiter pair. Fame, respect, national-level service per Kashyapa."
        )
        return result
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [181] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [179] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## karma-klesha yoga  
`_check_karma_klesha(ctx)` — def line 8851–8860, dispatch line 604. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Saturn and Rahu planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: _check_kashyapa_pair

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_karma_klesha(self, ctx):
        """Karma-Klesha (Kashyapa): Saturn AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Rahu pair. Unnecessary strain and hardships per Kashyapa."
        )
        result["status"] = "Arishta"
        return result
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [182] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [182] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## pitra-dosha yoga (kashyapa)  
`_check_kashyapa_pitra_dosha(ctx)` — def line 8862–8869, dispatch line 606. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Sun and Rahu planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: _check_kashyapa_pair

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_kashyapa_pitra_dosha(self, ctx):
        """Pitra-Dosha (Kashyapa): Sun AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = "Sun-Rahu pair. Problems to father/elder son per Kashyapa."
        result["status"] = "Dosha"
        return result
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [183] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [183] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

## pitra-matra yoga  
`_check_pitra_matra(ctx)` — def line 8871–8879, dispatch line 608. DB category: Functional/Nadi; system: Kashyapa Hora

**DB rule:** Sun and Moon planetary pair.

**DB cancellations:** —

**DB strength conditions:** —

**DB sources:** [{'text': 'Kashyapa Hora', 'chapter': 'Planetary Pairs'}]

**Strength calc present:** False; helpers: _check_kashyapa_pair

<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>

```python
    def _check_pitra_matra(self, ctx):
        """Pitra-Matra (Kashyapa): Sun AND Moon planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Moon", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Moon pair. Father travels, support from eminent persons per Kashyapa."
        )
        return result
```
</details>

**tests/ hints:**
- `tests/data/extracted_yogas_info.txt` lines [184] (1 hits) — LOW-MEDIUM: project notes
- `tests/researchs/Sage-Attributed Yoga Identification.md` lines [178] (1 hits) — LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only

### Dead methods in this family
- `_check_bhrigu_mangala` lines [3134]
- `_check_garga_sun_leo` lines [3425]
- `_check_garga_saturn_libra` lines [3442]
- `_check_vanchana_chora_bheethi` lines [3713]
- `_check_jaimini_amk_dk` lines [3825]
- `_check_garga_auspicious_jupiter_lagna` lines [4999]
- `_check_garga_jupiter_8th_venus_3rd` lines [5035]
- `_check_garga_jupiter_lagna_venus_12th` lines [5049]
- `_check_garga_libra_lagna` lines [5076]
- `_check_garga_moon_mercury_gemini_9th` lines [5122]
- `_check_garga_arishta_mars_jupiter` lines [5176]
- `_check_garga_chatra` lines [5210]
- `_check_garga_dhana_jupiter_saturn_mercury` lines [5223]
- `_check_garga_dhana_saturn_mars_moon_sun` lines [5240]
- `_check_garga_saturn_moon_lagna` lines [5281]
- `_check_garga_sun_mercury_10th` lines [5331]
- `_check_garga_generic` lines [5360]
- `_check_garga_moon_saturn_2nd_jupiter_aries` lines [6226]
- `_check_garga_saturn_6th_libra_new` lines [6254]
- `_check_garga_sun_9th_leo_new` lines [6271]
- `_check_garga_venus_jupiter_moon_pisces_new` lines [6288]
- `_check_bhrigu_dharma_karma` lines [6302]
- `_check_bhrigu_jeevatma` lines [6309]
- `_check_bhrigu_wealth` lines [6316]
- `_check_garga_arishta_bhanga_shirshodaya` lines [6330]
- `_check_medical_sun_afflicted` lines [6348]
- `_check_medical_malefics_6th` lines [6374]
- `_check_shubha_garga_jiva_lagna` lines [6404]
- `_check_arishta_garga_mars_jup` lines [6500]
- `_check_arishta_garga_rahu_moon` lines [6522]
- `_check_unique_raja_garga` lines [6529]
- `_check_solar_penury_garga` lines [6549]
- `_check_dhana_garga_specific` lines [6672]
- `_check_raja_garga_jup1_ven12` lines [6695]
- `_check_raja_garga_jup8_ven3` lines [6707]
- `_check_raja_garga_libra_specific` lines [6719]
- `_check_raja_garga_pisces` lines [6731]
- `_check_sage_life_span` lines [6856]
- `_check_limitless_longevity` lines [6913]
- `_check_mullu` lines [6933, 7104]
- `_check_dharma_karma_bhrigu` lines [7185]

### Non-engine yoga functions (batch F)
- `astrology/tajika/yogas.py:check_ithasala` L79-122
- `astrology/tajika/yogas.py:check_easarpha` L124-159
- `astrology/tajika/yogas.py:check_nakta` L161-197
- `astrology/tajika/yogas.py:check_yamaya` L199-228
- `astrology/tajika/yogas.py:check_manau` L230-279
- `astrology/tajika/yogas.py:check_kamboola` L281-301
- `astrology/tajika/yogas.py:check_gairi_kamboola` L303-324
- `astrology/tajika/yogas.py:check_khallasara` L326-344
- `astrology/tajika/yogas.py:check_rudda` L351-382
- `astrology/tajika/yogas.py:check_duhphali_kutth` L384-415
- `astrology/tajika/yogas.py:check_dutthota_davira` L417-437
- `astrology/tajika/yogas.py:check_tambira` L439-458
- `astrology/tajika/yogas.py:check_kutta` L460-485
- `astrology/tajika/yogas.py:check_durapha` L487-516
- `astrology/tajika/yogas.py:check_ikkavala` L518-533
- `astrology/tajika/yogas.py:check_induvara` L535-552
- `astrology/tajika/yogas.py:calculate_all_yogas` L556-613
- `astrology/jaimini/yogas.py:check_rashi_aspect` L12-13
- `astrology/jaimini/yogas.py:calculate_yogada` L16-73
- `astrology/doshas/engine.py:check_kaalsarp` L8-33
- `astrology/doshas/engine.py:check_mangal_dosha` L41-81
- `astrology/doshas/engine.py:check_pitra_dosha` L89-115
- `astrology/panchanga/yogas/special_yoga_calculator.py:calculate_maitreya_yoga` L239-297
- `astrology/panchanga/yogas/special_yoga_calculator.py:calculate_gajachchhaya_yoga` L299-386
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_gajachchhaya` L388-437
- `astrology/panchanga/yogas/special_yoga_calculator.py:calculate_special_yogas` L439-547
- `astrology/panchanga/yogas/special_yoga_calculator.py:calculate_anandadi_yoga` L549-592
- `astrology/panchanga/yogas/special_yoga_calculator.py:calculate_amritadi_yoga` L594-637
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_weekday_nakshatra` L646-653
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_pushkara` L676-709
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_ravi_yoga` L711-737
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_aadal_vidaal` L739-771
- `astrology/panchanga/yogas/special_yoga_calculator.py:_match_jwalamukhi` L773-799