# Comprehensive Codebase Reference - Part 15: Nadi Overrides, Satyacharya, & Planetary States (Avasthas, Combustion)

This section provides a complete, line-by-line breakdown of the non-sage Nadi systems, Sage Satyacharya's unique engine, and the comprehensive BPHS Chapter 45 planetary states (Avasthas and Combustion).

---

## File: `astrology/nadi_systems/non_sage_nadi.py`
- **Purpose**: Implements historical or structure-based Nadi systems that do not rely on standard Sage logic.
- **Imports**: `NadiSystem` core, `to_dms`, `ZODIAC_SIGNS`.

### Class: `NonSageNadi(NadiSystem)`
- **`calculate_chandra_kala_nadi(birth_data)`**: Implements the *Deva Keralam* method. Derives the precise 1/150th D150 Nadi Amsa based on Movable/Fixed/Dual sign constraints.
- **`calculate_planetary_nadi(planet_name, birth_data)`**:
  - **Logic**: Implements "Guru Nadi", "Budha Nadi", etc. 
  - Entirely reorients the astrological chart. Sets the target `planet_name` as the new Ascendant (Lagna) point.
  - Recalculates the 12 houses relative to the new pivot planet's sign index. Maps all other occupants into these shifted houses.

---

## File: `astrology/satyacharya/engine.py`
- **Purpose**: Computes algorithms attributed to Sage Satyacharya (Satya Jatakam), primarily overriding standard Dasha seed logic and calculating absolute Planetary Rays (Rashmi) for predicting wealth/status.
- **Imports**: Shadbala components, `DEEP_EXALTATION`, `DEEP_DEBILITATION`, `MAX_RAYS`.

### Function: `determine_satyacharya_birth_star(planets, ascendant, shadbala_calc)`
- **Logic**:
  1. Computes full Shadbala for the Moon and the Lagna Lord.
  2. Compares the two totals.
  3. The mathematically stronger entity dictates the "Birth Star".
  4. If the Moon wins, the standard Janma Nakshatra is used. If the Lagna Lord wins, the Lagna's Nakshatra overrides the Moon for Dasha calculations.

### Function: `calculate_rashmi(planets, ascendant, planetary_states)`
- **Logic**:
  1. Calculates continuous "Rays" indicating a planet's luminous power.
  2. Finds the exact Deep Debilitation degree for the planet `(Deep_Exalt_Sign * 30 + Deep_Exalt_Deg + 180)`.
  3. Calculates distance from this lowest point: `dist = (lon - abs_debil)`. Maxes at 180 (Deep Exaltation).
  4. Base Rays = `(dist / 180.0) * Max_Rays`. (E.g., Sun's max is 10).
  5. **Modifiers**:
     - *Retrograde*: Multiplies final rays by `2.0` (treated akin to exaltation).
     - *Combust*: Reduces final rays exactly to `0.0`.
- **Returns**: Dictionary of exact ray counts (to 9 decimals) and a textual interpretation of the `total_rays` (e.g., <10 = "Very Poor", >50 = "Supreme Ruler").

### Function: `calculate_satyacharya_longevity(planets, ascendant, ...)`
- **Logic**:
  1. Base Ayurdaya Years = `Planet_Longitude_in_Minutes / 200.0`.
  2. Applies Satyacharya's specific multipliers (Bharana).
  3. If Exalted or Retrograde: `Base_Years * 3.0`.
  4. Else if Vargottama, Own Sign (D1), Own Navamsa (D9), or Own Drekkana (D3): `Base_Years * 2.0`.
  5. Calculates Gross Years prior to reductions.

---

## File: `astrology/strengths/avasthas.py`
- **Purpose**: Computes 5 distinct BPHS (Ch. 45) psychological, physical, and behavioral states for the planets.
- **Imports**: Sign/Navamsa utilities, `PLANET_ADD_CONSTANTS`, `SAYANAADI_AVASTHAS_LIST`.

### Function: `get_baaladi_avastha(planet, lon)`
- **Logic**: Age State. Splits the 30-degree sign into 5 parts of 6 degrees.
  - Odd signs map forward: Infant, Adolescent, Youth, Old, Dead.
  - Even signs map backward: Dead, Old, Youth, Adolescent, Infant.

### Function: `get_jagradadi_avastha(planet, lon, planets)`
- **Logic**: Alertness State based on dignity.
  - Awake (Jagrata): Exalted, Moolatrikona, Own Sign.
  - Dreaming (Swapna): Friend, Neutral.
  - Sleeping (Nidra): Enemy, Debilitated.

### Function: `get_sayanaadi_avastha(...)`
- **Logic**: The most complex Activity/Mood state.
  1. Formula: `(C * P * A + M + G + L) % 12`.
     - C = Planet's Nakshatra Index.
     - P = Planet's numeric Index (Sun=1).
     - A = Planet's Navamsa Sign Index (1-12).
     - M = Moon's Nakshatra Index.
     - G = Birth time converted to integer Ghatis since Sunrise.
     - L = Lagna Sign Index.
  2. Maps remainder 1-12 to states like Lying Down, Coming, Dancing, etc.
  3. **Sub-State**: `(Remainder² + Name_Syllable_Value) % 12`. Then `(Result + Planet_Constant) % 3`. Maps to Sight (1), Vigour/Full (2), Deprived (0).

### Function: `get_lajjitadi_avasthas(planet, lon, planets, asc_lon)`
- **Logic**: Emotional States based on conjunctions/aspects.
  - *Lajjita (Ashamed)*: 5th house + Malefics.
  - *Garvita (Proud)*: Exalted / Moolatrikona.
  - *Kshudhita (Starved)*: Enemy sign, with/aspected by Enemy, or with Saturn.
  - *Trishita (Thirsty)*: Watery sign (Cancer/Scorpio/Pisces) + Aspected by Malefic only.
  - *Mudita (Delighted)*: Friend sign, with/aspected by Friend, or with Jupiter.
  - *Kshobhita (Agitated)*: With Sun + Enemy/Malefic associations.

### Function: `get_deeptadi_avastha(...)`
- **Logic**: Radiance State directly mapped to dignity overrides.
  - Exalted = Radiant (Deepta). Own = Content (Svastha). Great Friend = Delighted (Pramudita). Combust = Angry (Kopi). Conjoined Malefic = Impaired (Vikala). Debilitated = Wicked (Khala).

---

## File: `astrology/strengths/combustion.py`
- **Purpose**: The centralized combustion (Astangata) detection engine. Measures proximity to the Sun.
- **Imports**: `normalize`, `get_angular_distance`, `COMBUSTION_ORBS`, `COMBUSTION_ORBS_RETRO`.

### Function: `is_combust(planet, planet_lon, sun_lon, is_retrograde)`
- **Logic**:
  1. Returns `False` instantly if the planet is the Sun.
  2. Calculates shortest circular arc distance `sep = minimal_angular_separation(planet_lon, sun_lon)`.
  3. Fetches the designated combustion orb. Uses `COMBUSTION_ORBS_RETRO` (tighter orb) if `is_retrograde` is True.
  4. **Classical Exception**: Explicitly forces `False` if the planet is Mars, Jupiter, or Saturn AND is moving Retrograde (Outer planets are immune to combustion when retrograde as they are technically in opposition to the Sun).
  5. Returns `(Boolean_Status, Separation_Distance, Orb_Used)`.