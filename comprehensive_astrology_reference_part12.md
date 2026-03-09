# Comprehensive Codebase Reference - Part 13: Mundane Astrology (Sakuna, Samhita, Vastu)

This section provides a complete breakdown of the Mundane (Global/Macro) astrology engines, covering Omens (Nimitta), Global Events (Samhita), and Occult Geometry (Vastu).

---

## File: `astrology/mundane/sakuna.py`
- **Purpose**: Evaluates omens (Nimitta) based on the observed object, direction, and exactly synchronistic astrological weather (Deva-Dipta principle).
- **Imports**: `get_panchanga`, `calculate_hora`, `get_sunrise_sunset`, `DIRECTIONAL_OMENS`, `MALEFIC_TITHIS`.

### Function: `evaluate_omen(omen_keyword, direction, current_snapshot)`
- **Logic**:
  1. **Baseline Directional Check**: Looks up the `direction` in `DIRECTIONAL_OMENS` (e.g. "East"). Checks if the `omen_keyword` exists in the `good_list` (+1 score) or `bad_list` (-1 score).
  2. **Generic Fallback**: If the omen isn't in the specific direction's list, scans all directions to find if it is generally auspicious or inauspicious.
  3. **Deva-Dipta (Weather Amplification)**:
     - Fetches exact current planetary positions based on the `current_snapshot` (Time of occurrence).
     - Computes the active `Tithi` and `Nakshatra`.
     - *Malefic Tithi Check*: +1 Malefic factor if Tithi is in `MALEFIC_TITHIS` (Rikta/Harsh).
     - *Malefic Nakshatra Check*: +1 Malefic factor if Nakshatra is Krittika, Ashlesha, Magha, Jyeshtha, Mula, Ardra, or Bharani.
  4. **Hora Lord Calculation**:
     - Determines the weekday to find the starting day lord.
     - Calculates if the event is Day or Night.
     - Maps the elapsed time into exactly 1/12th unequal hour blocks.
     - Iterates through the standard Hora sequence (Sun, Ven, Mer, Mon, Sat, Jup, Mar) to find the current active `current_hora_lord`.
     - *Malefic Hora Check*: +1 Malefic factor if the Hora lord is a Natural Malefic.
  5. **Final Aggregation**:
     - **Intensely Evil**: If the base omen was bad (-1) AND malefic factors are >= 2, the omen is amplified negatively.
     - **Highly Auspicious**: If base omen was good (+1) AND malefic factors = 0, the omen's blessing is secured.
- **Returns**: A structured dictionary detailing the base omen, the exact astrological weather, and the final amplified interpretation.

---

## File: `astrology/mundane/samhita.py`
- **Purpose**: A massive engine implementing Brihat Samhita (6th CE) rules for evaluating global events, eclipses, earthquakes, planetary wars, and economic trends.
- **Imports**: `ECLIPSE_EFFECTS_BY_SIGN`, `KURMA_CHAKRA_MAPPINGS`, `KURMA_CHAKRA_PLANETARY_EFFECTS`, `BHUKAMPA_MANDALAS`, `COMMODITY_RULES`.

### Function: `calculate_advanced_eclipse_severity(sign_idx, planets, is_total)`
- **Logic**:
  1. Fetches specific geographic and crop targets from `ECLIPSE_EFFECTS_BY_SIGN`.
  2. Evaluates Malefic Stress: Checks if Saturn, Mars, or Rahu cast a tight 10-degree Conjunction (0), Square (90), or Opposition (180) to the Sun during the eclipse.
  3. Computes severity: Total Eclipse + 2 Malefic Aspects = `Catastrophic`. Partial + 1 Malefic = `Severe`.
- **Returns**: Dictionary of affected regions, peoples, crops, and remedy recommendations.

### Function: `calculate_precise_graha_yuddha(p1, p2, long1, long2, lat1, lat2, speed1, speed2)`
- **Logic**: Planetary War (distance < 5 degrees).
  1. Venus always wins (Nitya-Jayi).
  2. Otherwise, the planet with the higher Northern Latitude (Vikshepa) wins.
  3. Classifies War Type: `Bheda` (<0.5 deg), `Ullekha` (<1.0 deg), `Amsumardana` (>1.0 deg).
  4. Modifies to `Apasavya` (Retrograde clash) if either speed is negative. Maps each type to specific global consequences (Famine, Rebellion, War).

### Function: `calculate_kurma_chakra_analysis(planets)`
- **Logic**: Maps transiting planets to specific geographic directions by correlating their occupied Nakshatras against the `KURMA_CHAKRA_MAPPINGS` (Global, National, Local regions). Applies specific destructive or prosperous effects based on Malefic/Benefic status.

### Function: `calculate_bhukampa_refined(moon_long, planets)`
- **Logic**: Earthquake prediction.
  1. Maps the Moon's Nakshatra to one of four `BHUKAMPA_MANDALAS` (Vayu, Agni, Indra, Varuna).
  2. Calculates planetary pressure: +1 point for every malefic in an Earthy sign (Ta, Vi, Cp). +0.5 point for every malefic in an Airy sign (Ge, Li, Aq).
  3. Pressure >= 3 triggers `High (Critical BS Trigger)`.

### Function: `calculate_megha_garbha_markers(planets)`
- **Logic**: Evaluates rainfall "conception". Assesses Venus placement in Hasta Nakshatra, close proximity of Mercury-Venus, and destructive dry-wind potentials caused by Saturn in Airy signs. Notes delivery expected in 195 days.

### Function: `calculate_advanced_teji_mandi(planets)`
- **Logic**: Commodity price trends. Checks `COMMODITY_RULES` rulers. Malefics ruling a commodity raise prices (Teji) via scarcity. Benefics lower them (Mandi). Evaluates total market sentiment (Bullish vs Bearish).

### Function: `calculate_global_world_status(...)`
- **Logic**: The master aggregator. Runs Planetary War checks for all combinations. Checks for close Sun-Rahu conjunctions to trigger Eclipse logic. Evaluates Jupiter-Saturn ~20-year era conjunctions.
- **Returns**: Complete snapshot encompassing Kurma Vibhaga, Earthquakes, Rainfall, Commodities, and Wars.

---

## File: `astrology/mundane/vastu.py`
- **Purpose**: Calculates mathematical architectural harmony (Ayadi Shadvarga) and maps the 9x9 Vastu Purusha Mandala for building plots.
- **Imports**: `OUTER_DEITIES_32`, `INNER_DEITIES_13`, `BRAHMA_CENTER`, `MARMA_POINTS`.

### Function: `calculate_ayadi_vargas(length, width)`
- **Logic**: Executes 7 exact mathematical modulus operations on the Motherwall Perimeter (up to 9 decimal places precision).
  1. `Aaya` (Income): `(Perim * 8) % 12`
  2. `Vyaya` (Expense): `(Perim * 9) % 10`
  3. `Yoni` (Energy): `(Perim * 3) % 8` (Odd = Auspicious)
  4. `Riksa` (Nakshatra): `(Perim * 8) % 27`
  5. `Vara` (Weekday): `(Perim * 9) % 7`
  6. `Tithi` (Lunar Day): `(Perim * 9) % 30`
  7. `Amsa` (Quality): `(Perim * 6) % 9`
- **Returns**: Analyzes if Aaya > Vyaya, determines Yoni status, and returns a final `overall_suitability` verdict.

### Function: `calculate_vastu_purusha_analysis(plot_width, plot_length, entrance_direction)`
- **Logic**:
  1. Divides the plot into 81 grids (9x9 Padas).
  2. Maps the exact coordinates of the `Brahmasthan` (the center 3x3 Padas). Requires it to remain open.
  3. Maps physical `x/y` coordinates for `MARMA_POINTS` (vulnerable intersections) using fractional math across the plot dimensions.
  4. Evaluates `entrance_direction` against `ENTRANCE_AUSPICIOUSNESS` to define presiding deities and recommended Padas.
- **Returns**: A massive dict detailing the grid size, Brahmasthan dimensions, 45 deities, Marma coordinates, and Vastu Purusha orientation.