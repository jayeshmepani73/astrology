# Comprehensive Codebase Reference - Part 12: Medical & Physical Astrology (Gemology, Longevity, Samudrika, Svara)

This section provides a complete, line-by-line breakdown of the systems for prescribing Gemstones, calculating exact lifespan, evaluating physiological traits, and utilizing breath analysis.

---

## File: `astrology/medical/gemology.py`
- **Purpose**: A comprehensive Ratna Shastra (Gemstone) engine. Categorizes the 9 planetary stones strictly based on functional nature, dignity, combustion, and house placement to determine absolute safety.
- **Imports**: Core utilities, `get_functional_nature`, `is_combust`, `get_planet_dignity`. Constants: `GEMSTONES`, `ANTAGONISTIC_GEMS`, `UPARATNAS`, `WEARING_RITUALS`.

### Function: `calculate_comprehensive_gemstones(...)`
- **Logic**:
  1. Sets up categorization bins: Life Stone, Auspicious, Neutral/Conditional, Destructive.
  2. Iterates through the 9 planets. Extracts base `gemstone`.
  3. **Evaluates 5 distinct Afflictions/Factors**:
     - *Functional Nature Check*: Checks if the planet acts as a "Malefic" for the specific Ascendant.
     - *Dusthana Check*: Verifies if the planet occupies the 6th, 8th, or 12th house.
     - *Dignity Check*: Verifies if the planet is "Debilitated".
     - *Combustion Check*: Verifies if the planet is "Combust" by the Sun.
     - *Aspectual Check*: Verifies if the planet is aspected by Natural Malefics.
  4. **Master Decision Tree (Ratna Shastra Rules)**:
     - If the planet is the **Lagna Lord** (Ascendant Lord), it is the "Life Stone" and generally safe unless severely afflicted.
     - If the planet is a **Functional Malefic**, it is immediately flagged as `Destructive (DO NOT WEAR)` (unless it is the Lagna Lord).
     - If placed in a **Dusthana**, it is flagged `Destructive` (amplifies suffering).
     - If **Debilitated**, it is flagged `Destructive` (amplifies flaws).
     - If **Combust**, but otherwise safe, the stone is *highly recommended* to restore vitality burned by the Sun.
     - **Nodes (Rahu/Ketu)**: Explicitly flagged as `Destructive` unless they possess exceptional dignity (Exalted/Moolatrikona/Own).
  5. **Antagonistic Safety Check**: Iterates through the list of *recommended* safe stones. Cross-references the pairs against the `ANTAGONISTIC_GEMS` dictionary (e.g., Ruby vs Diamond). Triggers a `CRITICAL WARNING` if conflicting stones are recommended.
- **Returns**: A massive dictionary splitting the stones into 4 safety tiers, complete with Uparatnas (substitute stones) and precise Wearing Rituals (metal, finger, day, mantra).

---

## File: `astrology/medical/longevity.py`
- **Purpose**: Implements classical mathematical Ayurdaya (Lifespan) models from BPHS Chapters 43-45: Pindayu, Amsayu, and Nisargayu.

### Function: `calculate_pindayu(planets, asc_lon, sun_lon, moon_lon, ...)`
- **Logic**: Sun-based longevity model.
  1. **Base Years**: Defines the maximum years each planet can grant at exact Deep Exaltation (e.g. Venus=21, Saturn=20).
  2. **Effective Arc**: Computes the absolute angular distance from the planet's Deep Exaltation degree. Scales the Base Years via linear interpolation: Full years at Exaltation, Half years at Debilitation (180 degrees away).
  3. **Haranas (Reductions)**:
     - *Astangata (Combust)*: Halves the years. (Exempts Venus and Saturn per BPHS).
     - *Shatrukshetra (Enemy Sign)*: Reduces years by 1/3. (Exempts Mars and retrograde planets).
     - *Chakrapatha (Visible Zodiac)*: Reduces years based on placement in houses 7,8,9,10,11,12. Malefics lose up to 100% (in 12th), Benefics lose up to 50%. *Crucial Rule:* If multiple planets occupy a house, only the mathematically strongest planet suffers this reduction.
- **Returns**: Exact fractional years contributed per planet and the Total Pindayu.

### Function: `calculate_amsayu(planets, asc_lon)`
- **Logic**: Navamsa-based longevity model.
  1. **Base Years**: Converts longitude to minutes, divides by 200 (Navamsa arc), taking the remainder modulo 12.
  2. **Bharana (Additions)**: Identifies Exalted planets (x3 multiplier) and Own-Sign/Vargottama planets (x2 multiplier) in the D1 and D9 charts. Applies highest multiplier.
  3. **Haranas (Reductions)**:
     - Reduces by half for Debilitation.
     - Reduces by 1/3 for Enemy Sign.
     - Executes identical *Chakrapatha* reduction logic as Pindayu (houses 7-12, strongest planet only).

### Function: `calculate_nisargayu(planets, asc_lon, sun_lon, ...)`
- **Logic**: Moon-based/Natural longevity model.
  1. Base years are the "Natural Years" (Sun=20, Moon=1, Mars=2, Saturn=50).
  2. Arc interpolation identical to Pindayu.
  3. Executes all standard Haranas, plus **Krurodaya**: If a malefic rises in the Ascendant, it deducts years proportional to the Ascendant's minute degree. (Halved if a benefic is also present).

### Function: `calculate_varahamihira_ayurdaya(...)`
- **Logic**: The Brihat Jataka selector logic. Evaluates the dignity/strength of the Sun vs the Ascendant Lord. If Sun is stronger, forces `Pindayu`. If Ascendant is stronger, forces `Amsayu`.

---

## File: `astrology/medical/samudrika.py`
- **Purpose**: Evaluates physical dimensions and qualitative traits against classical Samudrika Shastra ideals to determine auspiciousness and planetary correlations.

### Function: `evaluate_samudrika_traits(physical_measurements, traits)`
- **Logic**:
  1. **Measurement Analysis (Unmana)**: Compares passed physical measurements (in Angulas/finger-widths) against `IDEAL_PROPORTIONS` (e.g. face=12.5). 
     - Variance <= 5% = Perfect (+1 pt).
     - Actual > Ideal = Elongated (+0.5 pt).
     - Actual < Ideal = Diminished (+0 pt).
  2. **Tri-bhaga Symmetry**: Checks if Face length is exactly 3x Nose length. Perfect symmetry grants +1.5 pts.
  3. **Qualitative Trait Analysis (Gati, Varna, Swara)**:
     - *Gait (Gati)*: Elephant/Lion/Swan = Auspicious. Fast/Erratic = Inauspicious.
     - *Complexion (Varna)*: Golden/Glowing = Auspicious. Dull/Pale = Inauspicious.
     - *Voice (Swara)*: Deep/Resonant = Auspicious. Broken/Shrill = Inauspicious.
  4. **Astrological Correlation**: Connects specific physical overdevelopments to planetary dominance (e.g., prominent forehead = Jupiter, extended nose = Mars/Sun).
- **Returns**: A Harmony Percentage and an Overall Verdict (Raja Yoga, Madhyama, Alpa).

---

## File: `astrology/medical/svara.py`
- **Purpose**: Complete Shiva Svarodaya (Breath Occultism) Engine implementing 395 verses of timing and predictive breath logic.

### Function: `calculate_svara_shastra(sunrise_dt, current_dt, tithi_num, paksha, query_direction)`
- **Logic**: 
  1. **Nadi Dominance**: Maps the 15 lunar Tithis into 3-day blocks. Determines if the day should start with the Left (Ida/Lunar) or Right (Pingala/Solar) breath based on the Paksha (Shukla/Krishna).
  2. **Swara Alternation**: Calculates elapsed minutes since sunrise. Swaps the active Nadi every 60 minutes.
  3. **Sushumna Detection**: If the minute is >= 58 within the hour, triggers the "Sushumna" transition state.
  4. **Tattva Cycle**: Divides the 60-minute Swara hour into 5 elemental blocks: Prithvi (20m), Aap (16m), Tejas (12m), Vayu (8m), Akasha (4m).
  5. **Breath Length & Travel**: Fetches physiological exhalation lengths (in fingers) and directional travel safety matrices from constants.
  6. **Prashna (Horary) Engine**: If a `query_direction` is passed, checks if the direction matches the currently active Nadi. Matching = `YES (Siddhi)`. Opposite = `NO`. Sushumna = `VOID`.
  7. **Overall Auspiciousness**: Earth/Water Tattvas are globally auspicious. Fire/Air are auspicious only in the Left Nadi.
- **Returns**: A complex, multi-system dictionary detailing exactly what breath is flowing, its elemental nature, and its predictive capability at the given minute.