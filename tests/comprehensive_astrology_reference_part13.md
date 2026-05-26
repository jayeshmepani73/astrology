# Comprehensive Codebase Reference - Part 14: Nadi Systems (Panchapakshi, Transits, Sage Nadis)

This section provides a complete breakdown of the distinct Nadi astrology engines, including Bhrigu Transits, Panchapakshi (5-Bird system), and specific Sage-attributed computational methods.

---

## File: `astrology/nadi/engine.py`
- **Purpose**: Computes mathematical progressions and standard Bhrigu Nandi Nadi (BNN) transits.
- **Imports**: `MOVABLE_SIGNS`, `FIXED_SIGNS`, `DUAL_SIGNS`, `ZODIAC_SIGNS`.

### Function: `calculate_nadi_progression(name, natal_lon, age)`
- **Logic**: Nadi predictive progression. Progresses Jupiter exactly 30 degrees per year. Progresses Saturn exactly 12 degrees per year. Adds total movement to `natal_lon` and normalizes.

### Function: `calculate_d150_nadiamsa(lon)`
- **Logic**: Slices a 30-degree sign into exactly 150 divisions of 12 minutes (0.2 degrees). 
  - **Movable signs**: Counts forward 1 to 150.
  - **Fixed signs**: Counts backward 150 to 1.
  - **Dual signs**: Complex offset. If degree < 15.0, offsets by +76. If > 15.0, offsets by +1. Limits bounds securely between 1 and 150.

### Class: `BhriguTransitEngine`
- **Function: `analyze()`**
  - **Logic**: 
    1. Distinguishes slow transiting planets (Jupiter, Saturn, Nodes) from fast planets.
    2. Iterates over all transiting planets vs all natal planets.
    3. Calculates absolute house difference: `diff = (natal_sign - transit_sign) % 12`.
    4. Identifies strict BNN links:
       - `Conjunction (1)`: `diff == 0`
       - `Trine (5/9)`: `diff == 4` or `8`
       - `Opposition (7)`: `diff == 6`
       - `2nd House (Next)`: `diff == 1`
       - `12th House (Prev)`: `diff == 11`
  - **Returns**: Dictionary grouping links by the transiting planet.

---

## File: `astrology/nadi/timing.py`
- **Purpose**: Computes future event timing by physically running the JPL Moshier Ephemeris forward to detect specific Nadi transits.
- **Imports**: `jme` (JPL Moshier Ephemeris), `datetime`, `normalize`.

### Function: `find_next_transit_hits(planet_name, target_deg, start_date, years_to_scan)`
- **Logic**:
  1. Identifies the specific ephemeris ID for the transiting planet.
  2. Creates an array of target degrees: `target_deg` (Conjunction), `target+120` (Trine), `target+240` (Trine).
  3. Defines a simulation step: 5 days for slow planets, 1 day for fast planets.
  4. Steps forward Julian Day by Julian Day for `years_to_scan`.
  5. Computes the planet's actual longitude on that specific day.
  6. Measures distance to all 3 targets. If the distance is `< 1.0` degree, registers a "Hit".
  7. Implements basic deduplication (registers only the first day of the month the hit occurs to avoid daily spam).
- **Returns**: Array of exact calendar dates where the transit occurs.

### Function: `calculate_nadi_timings(natal_planets, start_date)`
- **Logic**: Wrapper triggering `find_next_transit_hits` for major classical events:
  - Saturn transiting natal Sun (Career/Father).
  - Jupiter transiting natal Moon (Changes/Relocation).
  - Saturn transiting natal Jupiter (Career Stabilization).

---

## File: `astrology/nadi/panchapakshi.py`
- **Purpose**: A highly specific biorhythm engine from South India mapping time to 5 birds (Vulture, Owl, Crow, Cock, Peacock) and 5 activities (Rule, Eat, Walk, Sleep, Die).
- **Imports**: `PAKSHI_NAMES`, `ACTIVITY_NAMES`, `SHUKLA_PAKSHI_RANGES`, `KRISHNA_PAKSHI_RANGES`.

### Function: `get_janma_pakshi(nak_idx, is_shukla)`
- **Logic**: Maps the native's birth Nakshatra (1-27) against Paksha-specific arrays to determine their "Birth Bird".

### Function: `calculate_panchapakshi(dt, sunrise, sunset, next_sunrise, nak_idx, ...)`
- **Logic**:
  1. Determines if `dt` is Day or Night.
  2. Divides the Day/Night interval precisely into 5 equal parts (Yamas).
  3. Calculates which Yama `dt` currently falls into (1 to 5).
  4. Identifies the Birth Bird index.
  5. **Master Matrix Calculation (`get_act_idx`)**:
     - Fetches a hardcoded 7x5 matrix mapping exactly which activity each bird performs during Yama 1 on each day of the week.
     - *Shukla Paksha (Day)*: Activities cycle mathematically forward (Rule -> Eat -> Walk...). `(y1_act + yama) % 5`.
     - *Krishna Paksha (Day)*: Activities cycle mathematically backward (Die -> Sleep -> Walk...). `(y1_act - yama) % 5`.
  6. **Returns**: The exact state of the native's bird at that exact minute, the active Yama, and the exact minutes remaining.

---

## File: `astrology/nadi_systems/sage_nadi.py`
- **Purpose**: Implementations of distinct Rishi (Sage) attributed Nadi analysis techniques.

### Class: `SageNadi(NadiSystem)`
- **`calculate_generic_sage_nadi(...)`**: Calculates D150 Nadi Amsa + D9 Navamsa positions (standard for generic texts like Atri, Garga).
- **`_get_sub_lord_math(longitude)`**: 
  - Subdivides a 13°20' Nakshatra into 9 proportional parts based on Vimshottari Dasha years. 
  - Finds the exact sub-ruler the longitude falls into.
- **`calculate_agastya_nadi(...)`**: Executes `_get_sub_lord_math` for all planets. Agastya evaluates strength via `Sub Lord > Nak Lord > Planet`.
- **`calculate_bhrigu_nadi(...)`**: 
  - BNN-specific. Scans the chart for specific combinations acting via Trine (1-5-9) or Opposition (1-7).
  - Flags "Dharma-Karma" (Jup+Sat), "Jeevatma" (Sun+Jup), and "Prosperity" (Ven+Jup+Sat).
- **`calculate_saptarishi_nadi(...)`**: Solely focuses on computing exact Navamsa (D9) longitudes and signs for interpretation.
- **`calculate_dhruva_nadi(...)`**: 
  - Converts all standard Sidereal longitudes into **Sayana (Tropical)** longitudes by re-adding the Ayanamsa.
  - Checks if Tropical planets are conjoined (within 1 degree) to major Fixed Stars (Regulus, Spica, Antares, Aldebaran).
- **`calculate_kaushika_nadi(...)`**: 
  - Evaluates Karmic debts by checking the 12th house (loss) relative to specific Karakas. 
  - E.g., Planets in the 12th from Venus signify negative relationship karma.
- **`calculate_shuka_nadi(...)`**: Strictly utilizes the exact D150 Nadiamsa index.