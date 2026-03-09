# Comprehensive Codebase Reference - Part 11: Lal Kitab & Medical Astrology (Ayurveda & Death)

This section provides a line-by-line detailed logic explanation of the Lal Kitab engines and the advanced Medical Astrology systems (Ayurveda mapping and Maraka/Death Prediction).

---

## File: `astrology/lalkitab/debts.py`
- **Purpose**: Identifies the 9 specific karmic debts (Rin) defined in the Lal Kitab system and prescribes remedies based on planetary house placements.

### Class: `LalKitabDebtEngine`
- **Function: `get_debts(planets_in_houses)`**
  - **Logic**: Evaluates a passed mapping of `Planet -> House Number`. Checks for specific debt triggers:
    1. **Pitra Rin (Ancestral Debt)**: Triggered if Venus, Mercury, or Rahu (Enemies of Jupiter) are placed in Houses 2, 5, 9, or 12.
    2. **Matru Rin (Mother's Debt)**: Triggered if Ketu occupies the 4th House.
    3. **Bhratri Rin (Brother's Debt)**: Triggered if Mercury or Venus occupy the 3rd House.
    4. **Stri Rin (Wife's Debt)**: Triggered if Sun, Moon, or Rahu occupy the 2nd or 7th House.
    5. **Putra Rin (Son's Debt)**: Triggered if Sun, Moon, or Mars occupy the 5th House.
    6. **Swa Rin (Self Debt)**: Triggered if Venus, Saturn, Rahu, or Ketu occupy the 5th House.
    7. **Daiva Rin (Divine Debt)**: Triggered if Moon or Mars occupy the 6th House.
    8. **Nirdayata Rin (Cruelty Debt)**: Triggered if Sun, Moon, or Mars occupy the 10th or 11th House.
    9. **Ajanma Rin (Unborn Debt)**: Triggered if Sun, Moon, or Rahu occupy the 12th House.
  - **Returns**: A list of dictionaries detailing the active `debt`, its `description`, and the specific `remedy` pulled from `LAL_KITAB_DEBT_REMEDIES`.

---

## File: `astrology/lalkitab/engine.py`
- **Purpose**: The core Lal Kitab computational engine. Implements the fixed-Aries ascendant system, Masnui Grah (Artificial Planets), Soya Grah/Bhav (Sleeping entities), Varshphal, and the 35-year Dasha cycle.

### Function: `calculate_lk_chart(planets, asc_sign)`
- **Logic**: Converts standard Rashi coordinates into the Lal Kitab format by forcefully aligning the houses with signs (Aries always = House 1).

### Function: `detect_artificial_planets(lk_positions)`
- **Logic**: 
  1. Maps planets to their occupied houses.
  2. Iterates through all conjoined planets within the same house.
  3. Checks conjunctions against the `ARTIFICIAL_PLANETS` dictionary (e.g., Sun + Mercury = Artificial Venus).
  4. Returns a list detailing the components, result, and house location.

### Function: `check_blind_horoscope(lk_positions)`
- **Logic**: 
  1. **Blind Horoscope**: True if the 10th House has occupants but the 4th House is completely empty.
  2. **Half-Blind (Ratandha)**: True if the Sun occupies the 4th House AND Saturn occupies the 7th House simultaneously.

### Function: `check_dharmi_teva(lk_positions)`
- **Logic**: A "Pious/Righteous" chart. Triggered if Saturn and Jupiter are conjoined in any house, OR if Rahu or Ketu occupies the 4th House.

### Function: `check_sleeping_planets_and_houses(lk_positions)`
- **Logic**:
  1. **Sleeping Planets**:
     - Tests half-chart vacancies. If Houses 1-6 are empty, all planets in 7-12 are "Sleeping". If Houses 7-12 are empty, planets in 1-6 are "Sleeping".
     - Specific Rules: If House 10 is empty, House 2 planets sleep. If House 2 is empty, House 9 and 10 planets sleep.
  2. **Sleeping Houses (Soya Bhav)**:
     - A house is "Sleeping" if it is empty AND receives no aspects.
     - Evaluates Lal Kitab specific aspects: Direct 7th aspect, and the special retrograde 8th -> 2nd aspect.

### Function: `calculate_lk_varshphal(birth_data, target_year)`
- **Logic**: Generates the exact Solar Return time (Varshpravesh). Calculates new planetary positions at that moment. Maps them into the 1-12 Lal Kitab house format. Re-evaluates Masnui Grahas for the annual chart.

### Function: `calculate_lk_35_year_cycle(current_age_years)`
- **Logic**: Iterates through the `LK_DASHA_SEQ`. Computes mathematical cycles of exactly 35 years (`age % 35`). Returns the currently active Mahadasha planet and the balance remaining.

---

## File: `astrology/medical/ayurveda.py`
- **Purpose**: Maps astrological placements to Ayurvedic concepts (Tridosha, Dhatus, Kala Purusha).
- **Imports**: Divisional charts (D3, D9), core math, strengths (`is_combust`), and medical constants.

### Function: `analyze_vitality_planet(planet_name, lon, asc_sign_idx, sun_lon, planets)`
- **Logic**: Checks a given planet (like Lagna Lord or Moon) for 4 strict afflictions: Placement in Dusthana (6,8,12), Combustion, Debilitation, and Aspect by Natural Malefics. Returns array of active afflictions.

### Function: `calculate_ayurvedic_profile(planets, asc_deg, shadbala)`
- **Logic**: 
  1. **Tridosha**: Identifies dominant dosha via the strongest planet (from Shadbala) alongside the Lagna Lord and Moon Lord.
  2. **Vitality**: Evaluates Lagna Lord and Moon using `analyze_vitality_planet`.
  3. **Khara Drekkana**: Computes the exact 22nd Drekkana `(Asc + 210.0)`. Identifies the Kharesh (Lord) and the vulnerable body part mapped from `BPHS_DREKKANA_MATRIX`.
  4. **64th Navamsa**: Computes the 64th Navamsa `(Moon + 210.0)` indicating trauma.
  5. **Kala Purusha**: Scans for planets placed in Dusthanas (6,8,12). Identifies the body region ruled by that sign from `KALA_PURUSHA`.
  6. **Sapta Dhatu**: Identifies planets that are heavily afflicted (Combust, Debilitated, in Dusthana, or aspected by 2+ malefics). Maps them to the 7 bodily tissues (e.g., Sun=Bone, Moon=Blood) via `SAPTA_DHATUS` to show tissue weakness.
  7. **Pathological Scanner**: Checks afflicted planets against `PLANETARY_PATHOLOGIES` to output specific susceptible diseases.
  8. **Dusthana Analysis**: Deep inspection of the 6th, 8th, and 12th houses (Lords, Occupants, Dignities).
- **Returns**: A massive structured dictionary comprehensively detailing the native's health profile.

---

## File: `astrology/medical/death_prediction.py`
- **Purpose**: The most complex medical module. Implements Maraka (Killer) hierarchy, Ayurdaya timing, and exact BPHS rules for mode/location of death.

### Class: `DeathPredictionEngine`
- **`__init__`**: Initializes by generating exact Div-charts (D1, D3, D8, D9, D11, D16, D27, D30, D60) for all planets.
- **`calculate_maraka_hierarchy()`**:
  - Identifies 2nd and 7th Lords.
  - Gives primacy to Occupants of 2nd and 7th houses (per BPHS, occupants supersede lords).
  - Identifies planets sitting in the Signs of the 2nd/7th houses regardless of exact house boundaries.
  - Identifies Dispositors of Maraka occupants.
  - Applies **Saturn Special Rule**: If Saturn is conjoined/aspected by a Maraka, it becomes the ultimate killer.
  - Applies **Node Rule**: Rahu/Ketu in 1,7,8,12 acquire Maraka power.
- **`calculate_trisadaya_hierarchy()`**: Flags lords of 3rd, 6th, 11th as functional malefics per Laghu Parashari.
- **`calculate_badhaka_sthana()`**: Identifies the Badhaka Lord (11th for Movable, 9th for Fixed, 7th for Dual) which Prasna Marga dictates is more potent than a Maraka.
- **`analyze_protective_factors()`**: Checks Jataka Parijata/Brihat Jataka protections (Jupiter in/aspecting 8th, Benefics in Kendras, strong Lagna Lord). Evaluates Yogakaraka paradox.
- **`synthesize_ayurdaya_danger_zone()`**: Averages Pindayu, Amsayu, and Nisargayu mathematical totals to define a +/- 3 year "Danger Zone".
- **`overlay_dasha_transits()`**: Exhaustively scans Vimshottari/Yogini timelines matching Mahadasha (Maraka) -> Antardasha (Trisadaya) -> Pratyantardasha (64th Navamsa Lord/Kharesh) within the exact Danger Zone.
- **`analyze_d30_mode_of_death()`**: BPHS rule: Checks the D1 Lagna Lord's placement in the D30 chart. If in 6/8/12, or conjoined with fatal planets in D30, assigns a specific mode of death from `FATAL_DISEASES_D30`.
- **`analyze_acute_modifiers()`**: Checks D8, D11, and D16 for sudden/violent death triggers via Malefics in the 8th house.
- **`determine_location()`**: Evaluates the 8th Lord's modality/element (Movable=Foreign, Fixed=Home, Dual=Transit/Hospital).
- **`analyze_d60_karmic_exit()`**: Identifies the D60 Shashtiamsha deity of the 8th Lord to decipher the karmic reason for death.
- **`analyze_astringent_modifiers()`**: Validates exactly fatal constraints: Mrityu Bhaga (Fatal Degrees), Mrita Avastha (Dead state), Combustion, Bhrigu Bindu hits, and Kaalsarp Doshas.
- **`synthesize_final_prediction()`**: The master aggregator. Scores all identified Dasha triggers based on lethality (e.g. Maraka Occupant = +10 pts, 64th Nav Lord = +8 pts). Filters triggers to the Danger Zone. Computes the highest probability date window, exact cause (D30/Element), location, and Karmic closure reason into a final monolithic JSON output.