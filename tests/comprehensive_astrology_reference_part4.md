# Comprehensive Codebase Reference - Part 5: Ashtakavarga, Ancient Astronomy, & Bhrigu Engines

This section provides a complete, line-by-line breakdown of the Ashtakavarga relative transit scoring system, the ancient Surya Siddhanta algorithms, and the combinatorial Bhrigu Samhita engine.

---

## File: `astrology/ashtakavarga/engine.py`
- **Purpose**: Computes the Ashtakavarga bindu (points) matrices and performs the Shodhana (reductions) to calculate exact Pindas.
- **Imports**: Core helpers (`normalize`, `get_sign`, `get_house_num_from_lagna`). Bindu mapping tables from `constants.py` (`BAV_POINTS`, `RASHI_GUNAKARAS`, `GRAHA_GUNAKARAS`).

### Function: `calculate_bav(planet_name, planets, asc_lon)`
- **Logic**:
  1. Computes the Bhinnashtakavarga (BAV) for a single planet.
  2. Initializes an empty 12-sign integer dictionary.
  3. Iterates over the 8 classical sources (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Ascendant).
  4. Resolves the occupied sign of each source planet.
  5. Extracts the specific active target houses from `BAV_POINTS[planet_name]`.
  6. Adds 1 bindu (point) to the calculated target signs using `(source_sign + house_num - 1) % 12`.
- **Returns**: Dictionary mapping integer sign index (0-11) to total bindu points (usually 0-8).

### Function: `calculate_sav(planets, asc_lon)`
- **Logic**:
  1. Computes the Sarvashtakavarga (SAV) chart by aggregating all 7 classical planetary BAVs.
  2. Creates a cumulative 12-sign counter. Iterates over the `bav_planets` array.
- **Returns**: Tuple containing `(Total SAV Dictionary, All Individual BAV Dictionaries)`.

### Function: `get_kakshya_lord(sign_deg)`
- **Logic**:
  1. Divides the 30-degree sign into 8 equal parts (Kakshyas) of 3°45'.
  2. `idx = int(sign_deg / 3.75)`. Limits `idx` to 7 max.
  3. Maps `idx` strictly to: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, Ascendant.

### Function: `calculate_prastara_ashtakavarga(planet_name, planets, asc_lon)`
- **Logic**:
  1. Generates the full 8x12 Prastara (PAV) grid.
  2. Instantiates nested dictionary rows keyed by the 8 `kakshya_sequence` lords.
  3. Similar to BAV, iterates through `BAV_POINTS`. Instead of simply aggregating points into a sign, it places exactly `1` into the specific cell identified by `row=source_lord, col=target_sign`.
  4. Sums the columns to yield the standard BAV array.
- **Returns**: Complex nested dictionary detailing the `grid` and column `totals`.

### Function: `perform_trikona_shodhana(bav_counts)`
- **Logic**:
  1. Defines the 4 Trine groups: Fire (0,4,8), Earth (1,5,9), Air (2,6,10), Water (3,7,11).
  2. Finds the minimum bindu count within the three signs of the triad.
  3. **Exception logic**: If all three values are identical, all values are zeroed out directly.
  4. **Standard logic**: Subtracts the minimum value from all three signs in the triad.

### Function: `perform_ekadhipatya_shodhana(bav_counts, planets)`
- **Logic**:
  1. Executes the dual-lordship reduction phase, ignoring Sun and Moon.
  2. Maps physical occupancy. If any of the 7 planets (excluding nodes) occupy a sign, it is flagged as occupied.
  3. Iterates over planetary sign pairs: Mars(0,7), Mer(2,5), Jup(8,11), Ven(1,6), Sat(9,10).
  4. **Case 1 (Both Empty)**: If bindus match, both -> 0. Else, both -> minimum of the two.
  5. **Case 2 (One Empty, One Occupied)**: Reduce the empty sign. Unoccupied -> `min(Unoccupied, Occupied)`.
  6. **Case 3 (Both Occupied)**: No reduction logic executed.

### Function: `calculate_shodhya_pinda(planet_name, original_bav, planets, asc_lon)`
- **Logic**:
  1. Triggers `perform_trikona_shodhana`.
  2. Triggers `perform_ekadhipatya_shodhana` on the result.
  3. Computes **Rashi Pinda**: Iterates 12 signs, multiplying the reduced bindu count by the fixed `RASHI_GUNAKARAS` multiplier and summing the results.
  4. Computes **Graha Pinda**: Iterates through planets present in the chart, locating their occupied sign, multiplying that sign's reduced bindu count by the planet's `GRAHA_GUNAKARAS` multiplier, and summing.
  5. **Shodhya Pinda** = `Rashi Pinda + Graha Pinda`.

---

## File: `astrology/astronomy/surya_siddhanta.py`
- **Purpose**: Computes exact planetary longitudes using ancient non-geocentric mathematical epicycles. Totally independent of modern ephemeris tools. Features `VedangaJyotishaEngine` for historical time tracking.

### Class: `SuryaSiddhantaEngine`
- **Constants**: Mapped precisely from the text:
  - `REVOLUTIONS_MAHAYUGA`: Number of cycles in 4.32 million years.
  - `MANDOCCA`: Fixed apogee start degrees.
  - `DAYS_IN_MAHAYUGA`: 1577917828
  - `MANDA_PARIDHI` / `SHIGHRA_PARIDHI`: Eccentricity epicycles.
- **`__init__()`**: Sets Kali Yuga Julian Day (588465.5). Defines `JYA_TABLE`, the ancient 24-step Sine reference array.
- **`_get_jya(angle_deg)`**: Limits angle to 0-90 quadrant. Calculates exact index in `JYA_TABLE`. Uses linear interpolation `val1 + (val2 - val1) * (remainder/225)` to approximate ancient Sine output relative to a circle radius of 3438.
- **`calculate_ahargana(jd_utc)`**: Casts UTC to Ujjain Local time (+0.2104 days). Subtracts Epoch. Returns civil days elapsed.
- **`calculate_mean_longitude(planet, ahargana)`**: `(Revolutions * Ahargana) / DAYS_IN_MAHAYUGA`. Converts the fractional modulo to geometric degrees.
- **`_interpolate_paridhi(...)`**: Triggers Jya lookup. Interoplates specific shifting Epicycle boundary size.
- **`_manda_equation(...)`**: Applies the Equation of Center. Returns `arcsin((P/360) * Jya/3438)`. Modifies sign based on orbital quadrant anomaly.
- **`_shighra_equation(...)`**: The most mathematically complex operation calculating the Equation of Conjunction. Computes Bhuja-phala (Sine leg) and Koti-phala (Cosine leg) of the optical triangle. Adjusts Sphota Koti based on 4-quadrant boolean logic. Derives Shighra Karna (hypotenuse) to compute final visual lag correction.
- **`calculate_true_longitude(planet, ahargana)`**:
  - For Sun/Moon: Single-step Manda adjustment (`Base Mean + Manda Phala`).
  - For Visible Planets: Advanced 4-step sequence resolving inferior vs superior anomalies.
    1. Shighra 1 (Half correction).
    2. Manda 1 (Half correction).
    3. Manda 2 (Full correction applied to original mean).
    4. Shighra 2 (Full correction applied to Manda 2 output).
  - Yields final Spashta Graha (True Longitude) rounded to 9 decimal places.

### Class: `VedangaJyotishaEngine`
- **`calculate_yuga_status(ahargana)`**: Maps days into the 5-year cycle (Samvatsara, Parivatsara, Idavatsara, Anuvatsara, Idvatsara).
- **`calculate_tithi(ahargana)`**: Computes elapsed tithis dynamically over the 1830-day civil cycle. Performs decimal-boundary detection to mathematically trigger `is_kshaya_tithi` (missing days). Analyzes lunar month boundaries to trigger `is_adhika_masa` (intercalary inserted months).
- **`calculate_nakshatra(ahargana)`**: Tracks civil days against 1809 Nakshatra sectors in a Yuga, calculating exact fractional progression.

---

## File: `astrology/bhrigu/__init__.py`
- **Purpose**: Exposes the `bhrigu` module directory.
- **Content**: Empty.

---

## File: `astrology/bhrigu/engine.py`
- **Purpose**: Combinatorial sorting and indexing for Bhrigu Samhita queries. Computes Bhrigu Chakra Paddhati (BCP) progression.
- **Imports**: Core mapping tools, `BHRIGU_PLANETS` sequence.

### Function: `get_bhrigu_permutation_keys(planets, ascendant)`
- **Logic**:
  1. Creates arrays mapping planets to integer houses (1-12) and 3-character string signs ("Aries", etc.).
  2. Generates `house_key_full`: Iterates `BHRIGU_PLANETS`, concats Planet+House string (e.g. `Sun1-Moon4-Mars10`).
  3. Generates `house_key_7`: Identical, but excludes Rahu/Ketu.
  4. Generates `sign_key_full`: Nadi style string concating planet + 3-char sign name (`SunLeo-MoonCap`).
  5. Generates `bhrigu_nandi_key`: Creates dictionary mapping 0-11 signs. Appends planet names. Flattens into a sorted `Sign:Planet1,Planet2|...` grouped format explicitly highlighting conjunctions inside bounded signs.
- **Returns**: Dictionary of all 4 constructed keys.

### Function: `calculate_bhrigu_chakra_paddhati(asc_sign_idx, current_age_years)`
- **Logic**: Executes a strict 12-year progressive step loop.
  - `age_int = int(current_age_years)`.
  - `cycle_idx = age_int % 12`.
  - Active House = `cycle_idx + 1`.
  - Active Sign = `(asc_sign_idx + cycle_idx) % 12`.
- **Returns**: Dictionary highlighting current age, the active house mathematically hit, the active sign hit, and the number of full 12-year cycles completed.
