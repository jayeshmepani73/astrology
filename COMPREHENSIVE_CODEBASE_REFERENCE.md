# Comprehensive Vedic Astrology Codebase Reference

**Complete Line-by-Line Documentation of Astronomy & Astrology Modules**

---

## Table of Contents

1. [Astronomy Module](#1-astronomy-module)
2. [Astrology Core & Utils](#2-astrology-core--utils)
3. [Horoscope Generation & Predictive Points](#3-horoscope-generation--predictive-points)
4. [Strengths & Knowledge Base](#4-strengths--knowledge-base)
5. [Dashas, Tajika & Yogas](#5-dashas-tajika--yogas)
6. [Jaimini Astrology & KP System](#6-jaimini-astrology--kp-system)
7. [Nadi Systems & Bhrigu](#7-nadi-systems--bhrigu)
8. [Medical & Divination Systems](#8-medical--divination-systems)
9. [Constants Data Dictionary](#9-constants-data-dictionary)
10. [Panchanga Port](#10-panchanga-port)
11. [Rashmi and Satyacharya](#11-rashmi-and-satyacharya)
12. [Lal Kitab, Mundane, Marriage, and the Export](#12-lal-kitab-mundane-marriage-and-the-export)

---

JPL access goes through `astronomy/jme_compat.py` (`jpl-moshier-ephemeris-python`). Outside `tests/`, `output/`, `__pycache__/`, `venv`, and `scripts/`, the code uses 18 functions and 45 constants on that module.

Functions:

- `calc_ut`
- `day_of_week`
- `get_ayanamsa_ut`
- `get_sid_mode`
- `houses`
- `jd_to_utc`
- `julday`
- `lun_eclipse_how`
- `lun_eclipse_when`
- `lun_eclipse_when_loc`
- `revjul`
- `rise_trans`
- `set_sid_mode`
- `sidtime`
- `sol_eclipse_how`
- `sol_eclipse_when_glob`
- `sol_eclipse_when_loc`
- `time_equ`

Constants:

- `BIT_ASTRO_TWILIGHT`
- `BIT_CIVIL_TWILIGHT`
- `BIT_DISC_CENTER`
- `BIT_NAUTIC_TWILIGHT`
- `CALC_HIGH_PRECISION`
- `CALC_ITRANSIT`
- `CALC_MTRANSIT`
- `CALC_RISE`
- `CALC_SET`
- `CALENDAR_GREGORIAN`
- `ECLIPSE_LUNAR_PARTIAL`
- `ECLIPSE_LUNAR_TOTAL`
- `ECLIPSE_SOLAR_ANNULAR`
- `ECLIPSE_SOLAR_HYBRID`
- `ECLIPSE_SOLAR_TOTAL`
- `ECLIPSE_VISIBLE`
- `FLG_EQUATORIAL`
- `FLG_HELCTR`
- `FLG_JME`
- `FLG_NO_ABERRATION`
- `FLG_SIDEREAL`
- `FLG_SPEED`
- `FLG_TRUE_POSITION`
- `GREG_CAL`
- `HELIO`
- `JME_CALC_NO_NUTATION` (read from `jme.ffi` in `astronomy/chandra_yallop.py`)
- `JUPITER`
- `MARS`
- `MEAN_NODE`
- `MERCURY`
- `MOON`
- `OK`
- `SATURN`
- `SIDM_KRISHNAMURTI`
- `SIDM_LAHIRI`
- `SIDM_RAMAN`
- `SIDM_SS_CITRA`
- `SIDM_SS_REVATI`
- `SIDM_SURYASIDDHANTA`
- `SIDM_TRUE_CITRA`
- `SIDM_TRUE_REVATI`
- `SIDM_USER`
- `SUN`
- `TRUE_NODE`
- `VENUS`

`astronomy/jme_compat.py` also reads these FFI constants while serving `houses`, the Julian calendar, the default sidereal mode, and the JPL probe: `JME_CALC_BARYCENTRIC`, `JME_CALC_NONE`, `JME_CALENDAR_JULIAN`, `JME_HOUSE_ALCABITIUS`, `JME_HOUSE_AZIMUTHAL`, `JME_HOUSE_CAMPANUS`, `JME_HOUSE_EQUAL`, `JME_HOUSE_GAUQUELIN`, `JME_HOUSE_KOCH`, `JME_HOUSE_KRUSINSKI`, `JME_HOUSE_MERIDIAN`, `JME_HOUSE_MORINUS`, `JME_HOUSE_PLACIDUS`, `JME_HOUSE_POLICH_PAGE`, `JME_HOUSE_PORPHYRIUS`, `JME_HOUSE_REGIOMONTANUS`, `JME_HOUSE_VEHLOW_EQUAL`, `JME_HOUSE_WHOLE_SIGN`, `JME_SIDEREAL_FAGAN_BRADLEY`.

---

## 1. Astronomy Module

The `astronomy` module handles fundamental astronomical interactions, acting as the primary bridge to the JPL Moshier Ephemeris (`jme_compat`) for planetary positions and `astral` for geographical sun timings.

### 1.1 `astronomy/__init__.py`
- **File Size:** 0 bytes
- **Description:** Empty initialization file ensuring Python treats the directory as a package.

### 1.2 `astronomy/ephemeris.py`
- **Purpose:** Core wrapper for JPL Moshier Ephemeris (`jme_compat`). Translates local birth coordinates and times into precise sidereal planetary matrices.
- **Imports:**
  - Third-party: `from astronomy import jme_compat as jme`, `datetime`, `pytz`.
  - Internal Constants: `PLANETS_LIST`, `SIDM_MAP`, `JME_PLANET_IDS` (aliased as `PLANETS`).
  - Internal Core: `normalize`, `to_dms`.

#### Functions:

##### `to_jd_utc(birth)`
- **Parameters:** `birth` (dict containing year, month, day, hour, minute, second, timezone).
- **Logic:** 
  1. Creates a naive `datetime` object (`local_dt`) from the `birth` dict.
  2. Creates a `pytz` timezone object from `birth["timezone"]`.
  3. Uses a `try-except` block to localize `local_dt` with `tz.localize(local_dt)`. Catches `ValueError` silently (likely to handle edge cases in timezone transitions).
  4. Converts `local_dt` to UTC using `.astimezone(pytz.UTC)`.
  5. Computes `hour_decimal` by adding `utc_dt.hour`, `utc_dt.minute / 60.0`, and `utc_dt.second / 3600.0`.
  6. Calls `jme.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour_decimal)` to get the Julian Day.
- **Returns:** Tuple of `(Julian Day in UTC via jme.julday, 0)`.

##### `_set_ayanamsa(jd)`
- **Parameters:** `jd` (Julian Day).
- **Logic:**
  1. Dynamically imports `AYANAMSA` and `AYANAMSA_DEG` from `config` module.
  2. If `AYANAMSA_DEG` is not `None`, calls `jme.set_sid_mode(jme.SIDM_USER, jd, AYANAMSA_DEG)` to set a custom fixed ayanamsa offset and returns immediately.
  3. Otherwise, calls `jme.set_sid_mode` using the mapped value from `SIDM_MAP` based on `AYANAMSA.upper()`, defaulting to `jme.SIDM_LAHIRI`.

##### `get_planets(birth)`
- **Parameters:** `birth` (dict).
- **Logic:**
  1. Extracts Julian Day `jd` by calling `to_jd_utc(birth)`.
  2. Sets the appropriate Ayanamsa for the `jd` by calling `_set_ayanamsa(jd)`.
  3. Initializes an empty dictionary `out`.
  4. Sets `flags` to `jme.FLG_JME | jme.FLG_SIDEREAL`.
  5. Iterates through the imported `PLANETS` dictionary (name `p`, id `pid`).
  6. For each planet, calls `jme.calc_ut(jd, pid, flags)` to get coordinate results `res`.
  7. Stores the normalized primary longitude (`res[0]`) in `out[p]`.
  8. Computes `Ketu`'s longitude as exactly 180 degrees opposite to `Rahu` (`out["Rahu"] + 180`), normalizes it, and adds it to `out`.
- **Returns:** A hashmap of planet string keys mapped to their normalized float longitudes.

##### `get_full_orbital_data(birth)`
- **Parameters:** `birth` (dict).
- **Logic:**
  1. Retrieves Julian Day and sets Ayanamsa.
  2. Uses the same ephemeris flags.
  3. Fetches and saves the full results matrix.
  4. **Storage Matrix:** `longs` (longitude, `res[0]`), `lats` (latitude, `res[1]`), `speeds` (velocity in deg/day, `res[3]`).
  5. **Node Handling:** Computes Ketu explicitly. Longitude = Rahu + 180. Latitude = Negative of Rahu's latitude (exact opposite). Speed = Identical to Rahu's speed magnitude and direction.
- **Returns:** Three identical-keyed dictionaries `(longs, lats, speeds)`.

##### `get_ascendant(birth)`
- **Parameters:** `birth` (dict).
- **Logic:**
  1. Secures Julian Day and configures Ayanamsa.
  2. Explicitly queries the current Ayanamsa degree offset via `jme.get_ayanamsa_ut(jd)`.
  3. Generates house cusps and angles calling `jme.houses(jd, birth["latitude"], birth["longitude"])`.
  4. The ascendant is the first angle in the `ascmc` array.
  5. Returns the normalized ascendant degree (`ascmc[0] - ayanamsa`).
- **Note:** `jme.houses` returns tropical ascendants, requiring manual subtraction of the sidereal ayanamsa.
- **Returns:** The normalized ascendant degree.

##### `get_julian_day(birth)`
- **Logic:** Convenience wrapper to just return the Julian Day via `to_jd_utc`.

##### `get_ayanamsa(jd)`
- **Logic:** Convenience wrapper to configure the ayanamsa mode, then retrieve and return the exact offset degree offset manually.

##### `calculate_planets(dt, lat, lon)`
- **Parameters:** `dt` (datetime), `lat` (float), `lon` (float).
- **Logic:**
  1. Directly synthesizes a Julian Day.
  2. Configures Ayanamsa.
  3. Computes positional longitudes of the 9 Grahas.
  4. Appends calculated Ketu.
- **Returns:** Normalized planet longitudes dict.

##### `calculate_houses(dt, lat, lon)`
- **Parameters:** `dt` (datetime), `lat` (float), `lon` (float).
- **Logic:**
  1. Generates Julian Day from `dt`.
  2. Sets Ayanamsa.
  3. Retrieves `ayan` offset.
  4. Calculates tropical house `cusps` and `ascmc` arrays via `jme.houses`.
  5. Iterates through both arrays, subtracting the `ayan` offset and normalizing each to convert to sidereal.
- **Returns:** Tuple of arrays: `([12 house cusps sidereal], [10 fundamental axes sidereal])`.

### 1.3 `astronomy/retro_combust.py`
- **Purpose:** Identifies intricate states of planetary movement including Retrograde (Vakri), Stationary pausing, and Combustion (Astangata / Burning).
- **Dependencies:** `jme_compat`, `normalize` (from `astronomy.ephemeris`), internal constants `COMBUSTION_ORBS`, `COMBUSTION_ORBS_RETRO`, `JME_PLANET_IDS`.
- **Global Objects:**
  - `PLANET_IDS`: A filtered planetary dictionary explicitly excluding the 'Sun', as combustion tests the relationship *against* the Sun.

#### Functions:

##### `minimal_angular_separation(a, b)`
- **Parameters:** `a`, `b` (longitude degrees).
- **Logic:** 
  1. Normalizes both `a` and `b`.
  2. Calculates the absolute difference `d = abs(normalize(a) - normalize(b))`.
  3. Returns the minimum of `d` and `360.0 - d`.
- **Returns:** Float (shortest arc between two points, capped at 180 degrees).

##### `compute_retrograde_and_combust(jd_ut, use_nodes='mean', station_tol=1e-6, flags=None)`
- **Parameters:**
  - `jd_ut`: Julian Day float.
  - `use_nodes`: String ('mean' or 'true').
  - `station_tol`: Float threshold for determining stationary speed.
  - `flags`: Ephemeris flags.
- **Logic:**
  1. **Configuration:** Flags default to `jme.FLG_JME | jme.FLG_SIDEREAL | jme.FLG_SPEED`.
  2. **Sun Matrix:** Identifies tracking target by querying `jme.SUN` and normalizing the result to `sun_lon`.
  3. **Iteration Logic:** Loops through every planet in `PLANET_IDS`. Collects generic position `xx[0]` and daily travel speed `xx[3]`.
  4. **Retrograde Detection (`is_retrograde`):**
     - The 'Moon' is explicitly forced to `False` (never retrograde).
     - 'Rahu' check respects the `use_nodes` parameter: if `'mean'`, locked to `True` (mean nodes always move backwards). If `'true'`, evaluates mathematically if `speed < 0.0` (true nodes can sometimes be stationary or slightly direct).
     - All other planets: `True` if `speed < 0.0`.
  5. **Stationary Detection (`is_stationary`):** `True` if the absolute speed is less than or equal to `station_tol` (defaults to `1e-6`).
  6. **Combustion Detection (`is_combust`):**
     - Computes distance from the Sun utilizing `minimal_angular_separation(lon, sun_lon)`.
     - Identifies the correct Orb radius from `COMBUSTION_ORBS`. Overrides this orb via `COMBUSTION_ORBS_RETRO` if the planet is currently evaluated as `is_retro`.
     - **Classical Exception implementation:** Enforces the strict rule that the Outer Planets (`Mars`, `Jupiter`, `Saturn`) cannot be considered combust when traversing retrogradely. Manually bypasses to `is_combust = False` and logs a note explaining the bypass if these conditions are met.
     - Standard Application: Marks `True` if the angular separation is strictly `<= orb`. Generates human-readable algebraic explanation to attach to the `notes` property.
  7. **Ketu Implementation:** Computes 'Ketu' separately by extracting Rahu's data. Normalizes `lon + 180.0`. Inverts the speed (`-speed`). Locks `is_combust` to `False` (Nodes are shadow planets and classically immune to light burning).
- **Returns:** A composite mapping structured as string `Planet Name` -> dictionary payload with keys: `lon`, `speed_deg_per_day`, `is_retrograde`, `is_stationary`, `is_combust`, `separation_from_sun`, `orb_used`, `notes`.

### 1.4 `astronomy/sun_times.py`
- **Purpose:** Solves highly precise geographic and temporal local atmospheric interactions relying heavily on the external `astral` topological database. Critical for Day/Night evaluations within astrological modules.
- **Imports:** `datetime`, `pytz`, `Observer` and `sun` from `astral`.

#### Functions:

##### `get_sunrise_sunset(birth)`
- **Parameters:** `birth` (dict).
- **Logic:**
  1. Extracts mapping. Prepares a `pytz` timezone object map.
  2. Constructs an astral `Observer` utilizing native physical coordinates (`latitude` and `longitude`).
  3. Compiles a Python `datetime.date` native map using year, month, and day components.
  4. Feeds the observer, date, and tzinfo into `astral.sun.sun`.
- **Returns:** Extracted tuple of timezone-aware `sunrise` and `sunset` standard Python `datetime` matrices.

##### `get_birth_datetime(birth)`
- **Parameters:** `birth` (dict).
- **Logic:** Converts the dictionary configuration strictly into a `pytz` timezone-aware localized `datetime.datetime` map.

##### `is_day_birth(birth)`
- **Parameters:** `birth` (dict).
- **Logic:** Synthesizes `get_sunrise_sunset` and `get_birth_datetime`. Evaluates if the exact birth coordinate sits concurrently equal to or after `sunrise`, but strictly before `sunset`.
- **Returns:** Boolean.

##### `get_interval_and_start(birth)`
- **Parameters:** `birth` (dict).
- **Purpose:** Extracts exactly the temporal length map of the applicable Day or Night hemisphere that the native was birthed into. Essential for computing Hora (Hour) increments, Kala, and Choghadiya calculations.
- **Logic:**
  1. Collects sunrise, sunset, and birth datetime mapping.
  2. **Evaluating Day:** If diurnal (`is_day_birth`), calculating length is purely `(sunset - sunrise).total_seconds()`. Start time resolves precisely to `sunrise`.
  3. **Evaluating Night:** If nocturnal, the local interval overlaps past midnight into the *subsequent sunrise*. Generates `next_day` map by adding `datetime.timedelta(days=1)` to the primary date. Reinvokes `astral.sun.sun` targeting the newly shifted `next_day` value to derive `next_sunrise`. Time interval is accurately measured via `(next_sunrise - sunset).total_seconds()`. Start time evaluates exactly to actual `sunset`.
- **Returns:** A tuple of three discrete components `(interval_seconds, start_datetime, is_day_bool)`.

### 1.5 `astrology/astronomy/surya_siddhanta.py`
- **Purpose:** A standalone implementation of the ancient `Surya Siddhanta` and `Vedanga Jyotisha` manual astronomical calculations, independent of the JPL Moshier ephemeris.

#### Class: `SuryaSiddhantaEngine`
- **Constants:** Native matrices mapping 4,320,000 Earth year periods (`REVOLUTIONS_MAHAYUGA`), 3102 BCE epoch apogees (`MANDOCCA`), Sine lookup table `JYA_TABLE`, Epicycle perimeters `MANDA_PARIDHI` and `SHIGHRA_PARIDHI`.
- **Methods:**
  - `__init__()`: Initializes the Kali Yuga JD Epoch.
  - `_get_jya(angle_deg)`: A linear interpolation function reconstructing the ancient Sine function spanning 0-3438 based on the 24-step Jya table.
  - `calculate_ahargana(jd_utc)`: Computes civil days elapsed since start of Kali Yuga relative to the Ujjain meridian.
  - `calculate_mean_longitude(planet, ahargana)`: Standard planetary position relative strictly to days passed vs. revolution constants.
  - `_interpolate_paridhi(...)`: Morphing epicycle mathematical limits scaling dynamically based on orbital true anomaly quadrant (Using Jya values).
  - `_manda_equation(...)`: Derives the Equation of Center correction factor in degrees representing orbital elliptical eccentricity (Manda Phala).
  - `_shighra_equation(...)`: Extremely complex epicyclic calculation using Bhujajya, Kotijya, computing Equation of Conjunction (Shighra Phala) modeling geocentric optical lag.
  - `calculate_true_longitude(planet, ahargana)`: Assembles the entire process mimicking modern spashta graha operations: Iterates Base Mean -> Shighra 1 (Half) -> Manda 1 (Half) -> Manda 2 (Full) -> Shighra 2 (Full) for all 5 visual planets. Exact classical trigonometric replication. Sun and Moon only require a single Manda correction.

#### Class: `VedangaJyotishaEngine`
- **Constants:** 5-year cyclical definitions for Civil Days, Synodic Months, Nakshatra occurrences (`SOLAR_YEARS_PER_YUGA`, etc.).
- **Methods:**
  - `calculate_yuga_status(ahargana)`: Returns exact Samvatsara, Parivatsara sequence position.
  - `calculate_tithi(ahargana)`: Computes ongoing Tithi out of 30, Moon Phase (Shukla/Krishna). Highly advanced fractions trigger `is_kshaya_tithi` (missing days) and `is_adhika_masa` (intercalary inserted months).
  - `calculate_nakshatra(ahargana)`: Tracks lunar passing through 27 sectors based on exact fractional ratios relative to civil days remaining in the 5-year cycle.
  - `generate_full_report(ahargana)`: Master assembly of the ancient structural data points.

#### Function: `generate_ancient_ephemeris(date_utc)`
- **Purpose:** Main execution hook converting arbitrary Python datetimes into a nested report populated strictly via these ancient algorithms, without the JPL Moshier ephemeris.

### 1.6 `astronomy/jme_compat.py`
- **Purpose:** Import surface for the JPL Moshier library (`jpl-moshier-ephemeris-python`). The functions and constants listed above are the ones the rest of the code calls.
- **Kernel:** Reads the DE440 kernel path from the environment. Longitudes are the ephemeris floats.

### 1.7 `astronomy/sun_service.py`
- **Purpose:** Sunrise, sunset, and Julian-day conversion for the panchanga day, which runs from one sunrise to the next. Used by `IntervalTracker`, `EclipseService`, and `PanchangService`. Distinct from `sun_times.py`, which answers the birth-chart day-or-night question through astral.

### 1.8 `astronomy/eclipse_service.py`
- **Class `EclipseService`:** Solar and lunar eclipses for a place and a year span, including sutak. Lunar eclipses below one-sixteenth magnitude are dropped (`NIRNAY_LUNAR_ECLIPSE_MINIMUM_MAGNITUDE`). Local circumstances come from `sol_eclipse_when_loc` and `lun_eclipse_when_loc`.

### 1.9 `astronomy/interval_tracker.py`
- **Class `IntervalTracker`:** Walks a Julian-day span and returns the tithi, nakshatra, yoga, karana, and solar-nakshatra windows that cover it. Festival rules, Gajachchhaya, Tripushkar, and the Panchaka Rahita day list all consume these windows. Each window carries `start_jd`, `end_jd`, `index`, and `name`. Nakshatra indexes here are 0-based (Ashwini = 0). Tithi indexes are 1 through 30.

### 1.10 `astronomy/transit.py`
- **Class `TransitEngine`:** Finds the Julian day at which the Sun, Moon, or their sum or difference crosses a target angle. Sankranti, tithi boundaries, and nakshatra boundaries are solved here rather than by stepping a clock.

### 1.11 `astronomy/chandra_yallop.py`
- **Purpose:** Yallop (1997) q-criterion for the thin crescent, ported from the panchang-core Chandra Darshana helper. Uses WGS84, the Danjon arc limit, and the published polynomial. The result is a visibility class, not a rounded longitude.

### 1.12 `astronomy/service.py`
- **Purpose:** Shared astronomy object the panchanga layer holds so sunrise, transit, and ephemeris calls share one configured engine.

---

## 2. Astrology Core & Utils

The `astrology` module holds the bulk of the computational logic and interpretative rules for Vedic astrology.

### 2.1 `astrology/__init__.py`
- **Description:** Re-exports the helpers in `core.py` (`normalize`, `get_sign`, `get_house_num_from_lagna`, `to_dms`, the period helpers, and the formatters) so `import astrology` can reach them.

### 2.2 `astrology/core.py`
- **Purpose:** Foundational and hyper-optimized mathematical helper functions utilized universally across the entire system.
- **Imports:** `math`.

#### Functions:

##### `normalize(x)`
- **Parameters:** `x` (number representing an angle).
- **Logic:** Returns `x % 360`, mathematically constraining any boundless degree float strictly to a circle mapping.
- **Returns:** Float `0 <= val < 360`.

##### `get_angular_distance(a, b)`
- **Parameters:** `a`, `b` (number representing angles).
- **Logic:**
  1. Computes absolute difference `diff = abs(a - b)`.
  2. If `diff > 180`, it re-calculates `diff = 360 - diff` to ensure it returns the *shortest* interior arc distance on the circle.
- **Returns:** Float `0 <= val <= 180`.

##### `get_sign(lon)`
- **Parameters:** `lon` (longitude in degrees).
- **Logic:**
  1. Divides the longitude by 30 to get the absolute sign index.
  2. Casts to integer.
  3. Modulos by 12 to ensure it maps to `0-11` (Aries to Pisces).
- **Returns:** Integer `0 <= index <= 11`.

##### `get_sign_lon(lon)`
- **Parameters:** `lon` (longitude).
- **Logic:** Calculates `lon % 30`.
- **Returns:** Float representing exact degrees traversed *within* the current specific 30-degree sign block.

##### `get_house_num_from_lagna(sign_idx, asc_sign_idx)`
- **Parameters:** `sign_idx`, `asc_sign_idx` (integers 0-11).
- **Logic:** Immediately proxies to `count_signs(sign_idx, asc_sign_idx)`.
- **Returns:** Integer (1-12) representing the geometric whole-sign house position.

##### `count_signs(target_sign: int, start_sign: int, forward: bool = True)`
- **Parameters:** `target_sign`, `start_sign`, `forward` boolean.
- **Logic:**
  1. Evaluates `forward`.
  2. If True, executes inclusive forward geometric count: `((target_sign - start_sign) % 12) + 1`.
  3. If False, executes inclusive reverse geometric count: `((start_sign - target_sign) % 12) + 1`.
- **Returns:** Integer distance (1-12).

##### `get_time_diff_minutes_precise(dt1, dt2)`
- **Parameters:** `dt1`, `dt2` (datetime objects). The difference is `dt1 - dt2`.
- **Logic:** `(dt1 - dt2).total_seconds() / 60.0`. A negative result stays negative.
- **Returns:** Float minutes.

##### `to_dms(deg)`
- **Parameters:** `deg` (decimal degrees).
- **Logic:**
  1. Degree is `int(deg)`.
  2. Minute is the integer part of the remaining fraction times 60.
  3. Second is the leftover fraction times 60, kept as a float.
- **Returns:** The tuple `(degree, minute, second)`. `format_angle(angle, unit="dms")` is what prints `d° m' s"`. The printed second uses two decimal places. The stored second does not.

### 2.5 Names, dignity, and chart assembly
- **`astrology/enums.py`:** `Vara` (Sunday = 0), `Tithi`, `Paksha`, `Nakshatra`, `Yoga`, `Karana`, `Masa`, `Ritu`, `Samvatsara`, `Muhurta`, `Hora`, `Choghadiya`, `Rasi`, `CalendarType`. Each carries `get_name`. Tithi and nakshatra can be built from a longitude.
- **`astrology/planetary_status.py`:** `build_chart_planetary_states` fills retrograde and combustion for a chart. `get_sign_dignity` and `get_planet_status` read exaltation, moolatrikona, own sign, debilitation, friend, and enemy. A retrograde planet is reported as exalted in strength by `get_planet_dignity` in `utils.py`.
- **`astrology/chart_generation.py`:** `generate_main_equivalent_charts` builds the chart set `main.py` uses after the ephemeris step.

### 2.3 `astrology/constants.py`
- **Purpose:** Ultimate centralized repository for all constants, classifications, structural dictionaries, and orbital physics values. About 6,650 lines.

#### Basic Lists & Sets:
- `ZODIAC_SIGNS`: Names of 12 signs (Aries to Pisces).
- `ODD_SIGNS` (0, 2, 4, 6, 8, 10), `EVEN_SIGNS` (1, 3, 5, 7, 9, 11).
- `MOVABLE_SIGNS` (0, 3, 6, 9), `FIXED_SIGNS` (1, 4, 7, 10), `DUAL_SIGNS` (2, 5, 8, 11).
- `PLANETS_LIST`: Base list of 9 Grahas.
- `NAKSHATRA_LORDS`: Repeating pattern of 9 planetary lords for 27 nakshatras in Vimshottari order (Ketu to Mercury).
- `NAKSHATRAS_28`: 28-nakshatra model including 'Abhijit', used in Chakras.
- `SBC_VOWELS` (NE: A, SE: I, SW: U, NW: E), `SBC_CONSONANTS` (Directional mappings): Character mappings for Narapatijayacharya Sarvatobhadra Chakra Grids.
- `SIGN_LORDS`: Sign indices mapped to owning planets.

#### Planetary Attributes:
- `NATURAL_BENEFICS` (Jup, Ven, Moon, Mer), `NATURAL_MALEFICS` (Sun, Mar, Sat, Rahu, Ketu).
- `PLANETARY_RAYS`: Numeric Kalas assigned to planets (Sun: 30, Moon: 16, Mars: 6, Mercury: 8, Jupiter: 10, Venus: 12, Saturn: 1).
- `COMBUSTION_ORBS`: Moon: 12.0, Mars: 17.0, Mer: 14.0, Jup: 11.0, Ven: 10.0, Sat: 15.0.
- `COMBUSTION_ORBS_RETRO`: Mer: 12.0, Ven: 8.0.

#### Dignities & Relationships:
- `EXALTATION_SIGNS`, `DEBILITATION_SIGNS`: Exact numerical sign indexes for each planet (e.g., Sun exalted in 0/Aries, Rahu in 2/Gemini).
- `MOOLATRIKONA_RANGES`: Highly granular tuple logic `(Sign Index, Start Deg, End Deg)` (e.g., Sun: (4, 0, 20), Moon: (1, 3, 30)).
- `ASPECT_RULES`: Special Parashari visual aspects for Mars (4, 7, 8), Jupiter (5, 7, 9), Saturn (3, 7, 10). Nodes also mapped to 5, 7, 9.
- `PARASHARA_RELATIONSHIPS`: Strict Naisargika Maitri (natural friendship) mapping (friends, neutrals, enemies) matrix for the 7 classical planets.
- `NODE_RELATIONSHIPS`: Independent consensus mapping for Rahu/Ketu (Garga/Jaimini/Nadi).
- `JAIMINI_RASHI_ASPECTS`: Dictionary mapping index to array of index aspects according to strict Jaimini sign-aspect rules (Movable aspects Fixed except adjacent, etc.).

#### Dasha & Nakshatra Meta:
- `NAKSHATRA_NAMES` / `NAKSHATRAS`, `VIMSHOTTARI_ORDER`, `DASHA_YEARS`.

#### Sign & House Groupings:
- Arrays for `KENDRA` (1, 4, 7, 10), `TRIKONA` (1, 5, 9), `PANAPARA`, `APOKLIMA`, `DUSTHANA` (6, 8, 12), `UPACHAYA` (3, 6, 10, 11), `TRISHADAYA` (3, 6, 11), `MARAKA` (2, 7).

#### Upagrahas (Sub-planets):
- `MANDI_GHATI_DAY`, `MANDI_GHATI_NIGHT`: Ghatis for Mandi calculating derived from day of the week.
- `RAHU_KETU_DIGNITIES_BPHS`: Complex fallback specific dignity dictionary for Nodes (Exaltation, Moolatrikona, Own, Alt-Own).

#### Astronomical:
- `SIDM_MAP`: Preconfigured Ayanamsas (Lahiri, KP, Raman, Fagan).
- `JME_PLANET_IDS`: JME body ID values mapped.

#### Shadbala Logic Vectors (BPHS):
- `NAISARGIKA_BALA_VALUES`: Pre-calculated 9-decimal literal Virupa values (Sun: 60.0 to Sat/Rahu: 8.57).
- `MINIMUM_SHADBALA_REQUIREMENTS`: Virupa targets (Sun: 390 to Sat: 300).
- `DIG_BALA_ANGLES`: The exact geometric degree (0, 90, 180, 270) where each planet finds maximum directional strength.
- `STHANA_BALA_POINTS`: Positional geometric scale (Moolatrikona: 45 to Enemy: 4).
- `MEAN_DAILY_MOTION`: Degree/day float constants for comparison (Moon: 13.17, Sun: 0.985).

#### Advanced Divisional / Tajika Rules:
- `D60_DEITIES`: 60 deities mapped (Ghora to Chandrarekha).
- `DAY_TRI_RASHI_LORDS`, `NIGHT_TRI_RASHI_LORDS`: Matrices tracking Tri-Rashi lords by element (Fire: Sun/Jup, Earth: Ven/Moon, Air: Sat/Mer, Water: Ven/Mars).
- `HADDA_TERMS`: Persian boundary system defined exact to degree blocks for each sign.
- `TAJIKA_ASPECTS`: Aspect definitions (Friendly: 3, 5, 9, 11; Hostile: 1, 4, 7, 10).
- `SAHAMS`: Dictionary of 50 Arabic Parts formulas (e.g., Punya, Vidya, Yashas) with Day/Night variations.
- `TAJIKA_DEEPTAMSHA`: Planetary orbs (Sun: 15, Moon: 12, Mars: 8, etc.).
- `TAJIKA_SPEED_ORDER`: Mo > Me > Ve > Su > Ma > Ju > Sa.

#### Vimshopaka Bala (BPHS):
- `VARGA_VISWA_POINTS`: Dignity points (Own: 20 to Debilitated: 5).
- `VIMSHOPAKA_WEIGHTS`: Weightage schemes for Shadvarga, Saptavarga, Dashavarga, and Shodashavarga.

#### Conditional Dasha Constants:
- Orders and years for `ASHTOTTARI` (108), `SHODASHOTTARI` (116), `DWISAPTATI` (72), `DWADASHOTTARI` (112), `SHAT_TRIMSHAT` (36), `PANCHOTTARI` (105), `SHATABDIKA` (100), `CHATURASHITI` (84).

#### Avkahada & Panchanga Data:
- `TITHI_NAMES` (30), `YOGA_NAMES` (27), `VARA_NAMES` (7), `RITU_NAMES` (6), `HINDU_MONTHS` (12), `SAMVATSARA_NAMES` (60).
- `NAKSHATRA_ATTRS`: Gana, Yoni, Nadi, Symbol for 27 stars.
- `NAKSHATRA_SOUNDS`: 4 Padas for 27 stars.
- `VARNA_MAPPING`, `VASHYA_MAPPING`, `TATVA_MAPPING`, `PAYA_NAKSHATRA_MAPPING`.

#### Ghatak Chakra & Mrityu Bhaga:
- `GHATAK_TABLE`: Bad Month, Tithi, Day, etc., for each Moon sign.
- `MRITYU_BHAGA_TABLE`: Fatal degrees for Lagna and 9 planets in each sign.
- `PUSHKARA_BHAGA_SIGNS`, `PUSHKARA_NAVAMSA_PARTS`.

#### Numerology:
- `CHALDEAN_CHARMAP`, `PYTHAGOREAN_CHARMAP`.
- `VEDIC_NUMEROLOGY_RELATIONSHIPS`: Friends/Neutral/Enemy numbers for 1-9.

#### Lal Kitab Constants:
- `ARTIFICIAL_PLANETS` (Masnui Grah), `HOUSE_SIGNIFICATORS_LK`, `LK_DASHA_SEQ`.
- `LAL_KITAB_DEBT_REMEDIES`: Descriptions for Pitra Rin, Matru Rin, etc.

#### Nadi Constants:
- `NADI_AMSA_NAMES`: 150 names for 1/150th divisions.
- `SAGE_NADI_LIST`, `NON_SAGE_NADI_LIST`.

#### Medical & Gemology:
- `GEMSTONES`, `UPARATNAS`, `METAL_MAPPING`, `ANTAGONISTIC_GEMS`, `WEARING_RITUALS`.
- `PLANET_DOSHAS`, `KALA_PURUSHA` (Body parts), `SAPTA_DHATUS` (Tissues), `PLANETARY_PATHOLOGIES`, `HOUSE_HEALTH_SIGNIFICATIONS`.

#### Muhurta & Prashna:
- `CHANDRABALA_HOUSES`, `NAVATARA_NAMES`.
- `PRASHNA_HOUSE_MEANINGS`, `PRASHNA_TIMING_DOSHAS`, `MOOK_PRASHNA_RULES`, `DIRECTIONAL_SIGNIFICATORS`.
- `RASHI_NATURE`, `DIRECTIONAL_OMENS`, `COMMODITY_RULES`, `BHUKAMPA_MANDALAS`, `KURMA_CHAKRA_MAPPINGS`.

### 2.4 `astrology/utils.py`
- **Purpose:** Mid-level logic orchestration layer. Applies rules from `constants.py` utilizing the math from `core.py`.

#### Functions:

##### `get_planetary_relationship(planet, target_planet, system="parashara")`
- **Logic:** Queries `PARASHARA_RELATIONSHIPS` to determine how the `planet` views the `target_planet`.
- **Returns:** String 'friend', 'neutral', 'enemy', or `None`.

##### `get_node_sign_quality_bphs(node, sign_idx, use_some_sages=False)`
- **Logic:** Checks if the node (Rahu/Ketu) is in its Exaltation, Moolatrikona, Own, or Debilitated sign according to `RAHU_KETU_DIGNITIES_BPHS`.
- **Returns:** String description of dignity.

##### `is_enemy_sign(planet, sign_idx, text="BPHS")`
- **Logic:** Determines if the lord of `sign_idx` is an enemy of `planet`. Implements Host-Centric logic (does the guest planet view the host sign-lord as an enemy?).
- **Returns:** Boolean.

##### `is_enemy_house(house_num)`
- **Logic:** Checks if the house is a Dusthana (6, 8, 12).
- **Returns:** Boolean.

##### `check_yoga_condition(planet, sign_idx, house_num, text="BPHS")`
- **Logic:** Composite check ensuring a planet is NOT in an enemy sign or enemy house.
- **Returns:** Boolean (True if condition is favorable).

##### `get_sign_relationship_for_planet(planet, sign_idx, system="parashara")`
- **Logic:** Combines sign ownership check with `get_planetary_relationship` between the sign lord and the planet.
- **Returns:** String 'own', 'friend', 'neutral', or 'enemy'.

##### House Classification Functions
All simply return a boolean checking if `house_num` sits inside the imported `constants.py` arrays:
- `check_kendra()`: `KENDRA_HOUSES`
- `check_trikona()`: `TRIKONA_HOUSES`
- `check_panapara()`: `PANAPARA_HOUSES`
- `check_apoklima()`: `APOKLIMA_HOUSES`
- `check_dusthana()`, `check_trik()`: `DUSTHANA_HOUSES`
- `check_upachaya()`: `UPACHAYA_HOUSES`
- `check_trishadaya()`: `TRISHADAYA_HOUSES`
- `check_maraka()`: `MARAKA_HOUSES`

##### `check_badhaka(house_num, lagna_sign_idx)`
- **Logic:** Identifies the Badhaka (Obstruction) house based on Lagna modality: 11th for Movable, 9th for Fixed, 7th for Dual.
- **Returns:** Boolean.

##### Sign Modality Functions
Simply return boolean testing `sign_idx` membership in arrays:
- `check_chara_rashi()` / `check_cardinal()` / `check_movable()`: `MOVABLE_SIGNS`
- `check_sthira_rashi()` / `check_fixed()`: `FIXED_SIGNS`
- `check_dwiswabhava_rashi()` / `check_mutable()` / `check_dual()`: `DUAL_SIGNS`

##### `check_purushartha(house_num)`
- **Logic:** Maps house to Dharma (1,5,9), Artha (2,6,10), Kama (3,7,11), or Moksha (4,8,12).
- **Returns:** String.

##### `get_sign_lord(sign_idx)`
- **Logic:** Direct lookup in `SIGN_LORDS`.
- **Returns:** Planet name.

##### `get_nakshatra(lon)`
- **Logic:** Divides longitude by 13.333... to find the 0-26 index.
- **Returns:** Integer index.

##### `get_nakshatra_lord(lon)`
- **Logic:** Retrieves the planetary lord from `NAKSHATRA_LORDS` based on nakshatra index.
- **Returns:** Planet name.

##### `get_dispositor(planet_name, planets, system="parashari")`
- **Logic:**
  - `parashari`: Returns the Sign Lord.
  - `nadi`: Returns the Nakshatra Lord.
  - `jaimini`: Resolves co-lordship for Scorpio (Mars/Ketu) and Aquarius (Saturn/Rahu) by comparing occupancy count and sign degrees.
- **Returns:** Planet name.

##### `get_planet_dignity(planet, lon, is_retro=False)`
- **Logic:** Hierarchical check: 1. Retrograde -> Exalted (Phaladeepika rule), 2. Exaltation Sign, 3. Debilitation Sign, 4. Moolatrikona Range, 5. Own Sign, 6. Relationship.
- **Returns:** String 'Exalted', 'Moolatrikona', 'Own', 'Debilitated', 'Friend', 'Enemy', or 'Neutral'.

##### `is_conjunct(planet1, planet2, planets, orb_deg=None, strict=False)`
- **Logic:** Checks if planets are in the same sign (default) or within a specified `orb_deg`. If `strict`, uses 8 degrees.
- **Returns:** Boolean.

##### `get_planet_in_house(house_num, asc_sign, planets)`
- **Logic:** Identifies which planets are located in the sign corresponding to the 1-based `house_num` relative to `asc_sign`.
- **Returns:** List of planet names.

##### `get_moolatrikona_status(planet_name, lon)`
- **Logic:** Verifies if the planet's longitude falls within the specific degree range of its Moolatrikona sign.
- **Returns:** Boolean.

##### `get_functional_nature(planet_name, asc_sign_idx)`
- **Logic:** Look up the planet's role (Benefic/Malefic/Neutral) for the given Lagna in `BPHS_FUNCTIONAL_NATURE`.
- **Returns:** String.

##### `get_dispositor_chain(start_planet, planets, system="parashari")`
- **Logic:** Graph traversal following dispositors until an Own sign (Final), a loop (Parivartana/Loop), or a broken link is found.
- **Returns:** Dictionary with `type`, `chain`, `final_lord`, and `loop_planets`.

##### `get_house_lord(house_num, asc_sign)`
- **Logic:** Finds the sign lord of the sign at `house_num` from `asc_sign`.
- **Returns:** Planet name.

##### `get_rashi_aspects(sign_idx)`
- **Logic:** Retrieves Jaimini sign aspects from `JAIMINI_RASHI_ASPECTS`.
- **Returns:** List of sign indices.

##### `is_vargottama(planet_name, d1_planets, d9_planets)`
- **Logic:** Compares sign index of the planet in D1 and D9.
- **Returns:** Boolean.

##### `check_nadi_trine_connection(planet1, planet2, planets)`
- **Logic:** Checks if planets are in signs of the same element (trine connection).
- **Returns:** Boolean.

##### `check_nadi_opposition(planet1, planet2, planets)`
- **Logic:** Checks if planets are 180 degrees apart (7th house axis).
- **Returns:** Boolean.

##### `get_tajika_aspect(lon1, lon2)`
- **Logic:** Categorizes the distance between signs as 'Friendly', 'Hostile', or 'Neutral' according to Tajika rules.
- **Returns:** String aspect type.

##### `check_tajika_orb(p1_name, p1_lon, p2_name, p2_lon)`
- **Logic:** Checks if the shortest distance is within the average Deeptamsha of the two planets.
- **Returns:** Tuple (Boolean, float diff).

##### `get_faster_planet(p1, p2)`
- **Logic:** Compares planets against `TAJIKA_SPEED_ORDER`.
- **Returns:** Faster planet name.

##### `check_ithasala(p1, p2, planets_lon)`
- **Logic:** Checks for Application (Faster planet has lower degree in sign than Slower planet, and within orb).
- **Returns:** Tuple (Boolean, String aspect).

##### `check_eshapha(p1, p2, planets_lon)`
- **Logic:** Checks for Separation (Faster planet has higher degree in sign than Slower planet, and within orb).
- **Returns:** Tuple (Boolean, String aspect).

---

## 3. Horoscope Generation & Predictive Points

The `astrology/horoscope` subsystem manages the compilation of high-level astrological concepts including divisional charts, geometric aspects, specific mathematical points (Sahams, Upagrahas), and general predictive rule implementations.

### 3.1 `astrology/horoscope/horoscope.py`
- **Purpose:** Compiles high-level predictive texts, classical groupings, Numerology logic, and Prasna (Horary) routines.

#### Functions:

##### `calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada)`
- **Logic:** Generates foundational attributes including Varna, Vashya, Yoni, Gana, Nadi, Tatva, Paya. Includes precise Capricorn split logic where 0-15 degrees is Chatushpad and 15-30 is Jalchar. Determines Yunja based on nakshatra range.
- **Returns:** Dictionary of attributes (Varna, Vashya, Yoni, Gana, Nadi, Symbol, Name_Alphabet, Tatva, Yunja, Paya).

##### `get_paya(idx, method="nakshatra")`
- **Logic:** Determines the classical Gold, Silver, Copper, or Iron paya. `nakshatra` method uses `PAYA_NAKSHATRA_MAPPING`; `house` method uses a fixed 1,6,11 (Gold), 2,5,9 (Silver), 3,7,10 (Copper), 4,8,12 (Iron) mapping.
- **Returns:** String (e.g., "Gold").

##### `get_ghatak_details(moon_sig)`
- **Logic:** Extracts inauspicious dates/elements (Ghatak) for a given moon sign from `GHATAK_TABLE`. Dynamically calculates 'Bad_Planets' by identifying functional malefics for the moon sign.
- **Returns:** Dictionary of Ghatak attributes.

##### `get_favourable_points(lagna_sig, moon_sig, name_str="User", birth_date=None)`
- **Logic:** Generates highly detailed profiles computing Life Stone, Lucky Stone, and Benefic Stone. Incorporates advanced Sankhya Sastra (Vedic Numerology) utilizing Chaldean and Pythagorean mappings against planetary friendship grids if `birth_date` is provided. Identifies Lucky Days, Friendly Signs, and Good Planets based on Lagna.
- **Returns:** Dictionary containing Numerology, Gemstones, and Astrological_Points.

##### `get_panchanga_predictions(panchanga_data)`
- **Logic:** Classical predictive text rules modeled on Jataka Bharanam / Phaladeepika assessing birth Tithi, Vara, Nakshatra, Yoga, and Karana.
- **Returns:** Dictionary of predictions for each limb.

##### `generate_ashtamangala_number(pile1, pile2, pile3)`
- **Logic:** Complex Prasna mathematics utilizing 108 cowries divided into 3 piles. Identifies remainders mod 8 (using 8 if 0) for each pile to form a 3-digit number representing Past, Present, and Future.
- **Returns:** Dictionary with the number, breakdown of auspiciousness (Odd=Good, Even=Bad), and overall verdict.

##### `calculate_navamsa_prasna_degree(number)`
- **Logic:** Accurately converts chosen horary numbers (1-108) into specific 3.33-degree Navamsa divisions spanning the Zodiac. Formula: `(number - 1) * (30/9)`.
- **Returns:** Float (starting longitude of the chosen Navamsa).

### 3.2 `astrology/horoscope/points.py`
- **Purpose:** Mathematical derivations of various esoteric Lagnas, Upagrahas (sub-planets), and sophisticated Chakras.

#### Special Lagnas:
- `hora_lagna`, `ghati_lagna`, `vighati_lagna`, `bhava_lagna`, `sree_lagna`, `indu_lagna`, `varnada_lagna`: Fully implements all mathematically derived Jaimini and Parashari alternate ascendants.
- `compute_pranapada()`: Models the rapidly shifting degree point mapping to individual breaths via Sunrise or Natal Sun.
- `get_ishta_ghati()`: Calculates the exact Ishta Ghati (time passed since sunrise in Ghatis).
- `get_all_special_lagnas()`: Aggregated engine returning formatted coordinates for all sensitive points.

#### Upagrahas:
- `compute_all_upagrahas()`: Executes classical logic for 11 invisible/mathematical nodes. Divides Day/Night spans into exact 1/8th increments and traces day-lords to define Gulika, Mrityu, Yama Ghantaka, etc.

#### Bhrigu Bindu & Sphutas:
- `calculate_bhrigu_bindu()`: Highly precise formulation aligning with core BNN rules measuring the exact midpoint of the forward lunar arc originating from Rahu.
- `calculate_sphutas()`: Calculates sensitive fertility metrics including TriSphuta, ChatusSphuta, Beeja/Kshetra Sphuta.
- `get_formatted_sphutas()`: Returns human-readable sign/degree strings for all computed sphutas.

#### Advanced Dignities:
- `check_mrityu_bhaga()`: Validates planetary coordinates against an array of known dangerous degrees (<1 degree orb).
- `check_pushkara_status()`: Validates auspicious placement tracking Pushkara Bhagas and Element-based Pushkara Navamsas.

#### Complex Chakras / Yantras:
- `get_28_nakshatra()`: Alters coordinate mappings to integrate the 'Abhijit' span for Chakras utilizing 28 Nakshatras.
- `calculate_sarvatobhadra_chakra()`: Maps coordinates into SBC. Features mapping models for Forward, Hind, and Across Vedhas.
- `calculate_kota_chakra()`: Evaluates 'Durga' fortress zones (Stambha, Madhya, Prakaara, Bahya) mapping Transiting planets against the Janma Nakshatra and defines Ingress/Egress tracking danger levels.
- `get_sudarshana_chakra()`: Generates the three-layered Sudarshana wheel (Lagna, Moon, Sun) for integrated house analysis.
- `generate_navagraha_yantra()`: Programmatically crafts functional 3x3 Bhadra Ganita magic squares producing invariant row/column sums targeting specific planets (e.g. 15 for Sun, 33 for Saturn).

### 3.3 `astrology/advanced_transit_dasha.py`
- **Purpose:** High-level integration engine for advanced transit analysis and specialized dasha systems.

#### Classes:
- `SarvatobhadraChakra`: Advanced Vedha (aspect) analyzer for the 81-square grid incorporating vowels, consonants, and tithis.
- `KotaChakra`: Evaluates the "Fortress" of the native against transiting malefics, identifying Ingress (entry) and Egress (exit) dangers.
- `SudarshanaChakraDasha`: Implements the 12-year cyclic dasha progressing simultaneously from Lagna, Moon, and Sun.
- `NiryanaShoolaDasha`: A specialized Jaimini dasha used for timing critical health events and longevity.
- `DoubleTransitAnalyzer`: Focuses on the "Saturn-Jupiter" double transit rule for timing significant life events.

### 3.4 `astrology/transit_vedha.py`
- **Purpose:** Specialized module for checking obstructions (Vedha) and sensitive transit points.

#### Functions:
- `check_moon_lagna_vedha()`, `check_lagna_vedha()`: Calculates the Gochara (Transit) house and checks for neutralizing Vedha from other transiting planets.
- `calculate_saptashalaka_chakra()`: A 7x7 grid system used to identify "piercing" transits against natal nakshatras.
- `check_prasna_gochara()`: Evaluates the transit of planets relative to the Prashna (Horary) Lagna.
- `get_transit_moorthy()`: Determines the "Moorthy" status (Gold, Silver, Copper, Iron) of a transiting planet based on Moon's position.
- `check_kakshya_transit()`: Implements the 8-fold division of signs (Kakshyas) used in Ashtakavarga transit analysis.
- `check_saturn_destruction_transit()`: Specifically monitors Saturn's transit over the 6th or 8th lord for potential "Arishta" (misfortune).

### 3.5 `astrology/horoscope/aspects.py`
- **Purpose:** Engine responsible for evaluating "Drishti" (Aspects / Sight) rules connecting planets or signs.

#### Functions:
- `get_graha_drishti_houses()`, `get_aspects_to_house()`, `get_aspects_to_planet()`: Evaluates Parashari Sight lines. Includes the default 7th aspect alongside specialized asymmetrical bounds applied to Mars, Jupiter, and Saturn.
- `has_mutual_aspect()`, `check_aspect_by_planet()`: Direct boolean evaluation hooks for quick logical checks.
- `get_rashi_aspects()`: Employs strict Jaimini geometry identifying optical sightlines between whole signs based on Modality classifications.
- `calculate_western_aspects()`: Processes geometric relationships using strict numerical orbs implementing Konas/Kendras using traditional western angles (Conjunction, Sextile, Square, Trine, Opposition).

### 3.6 `astrology/horoscope/divisional.py`
- **Purpose:** Master harmonic framework capable of parsing exact ecliptic longitude into over 25 unique Varga (Divisional) formats.

#### Divisional Implementations:
- `division_harmonic(lon, n)`: Generic fallback using `(lon * n) % 360` logic.
- `d1_rasi(lon)`: Standard Rashi chart (D1).
- `d2_hora(lon)`: BPHS Parashara Hora. Odd sign: 0-15 Sun(4), 15-30 Moon(3). Even sign: 0-15 Moon(3), 15-30 Sun(4).
- `d3_drekkana(lon)`: 1-5-9 rule. 0-10 same, 10-20 5th, 20-30 9th.
- `d4_chaturthamsa(lon)`: 1-4-7-10 rule. 0-7.5 same, 7.5-15 4th, 15-22.5 7th, 22.5-30 10th.
- `d5_panchamsa(lon)`: Authentic Vedic D5. Segments of 6 deg. Odd: [Ar, Aq, Sg, Li, Ge]. Even: [Ta, Vi, Pi, Cp, Sc].
- `d6_shasthamsa(lon)`: Segments of 5 deg. Odd: Start Aries(0). Even: Start Libra(6).
- `d7_saptamsa(lon)`: Segments of 4.28 deg. Odd: Start from Sign. Even: Start from 7th.
- `d8_ashtamsa(lon)`: Segments of 3.75 deg. Movable: Start Aries(0). Fixed: Start Sag(8). Dual: Start Leo(4).
- `d9_navamsa(lon)`: Standard 3.33 deg segments. Movable: Start from Sign. Fixed: Start from 9th. Dual: Start from 5th.
- `d10_dasamsa(lon)`: Segments of 3 deg. Odd: Start from Sign. Even: Start from 9th.
- `d11_rudramsa(lon)`: Anti-zodiacal count from Aries to Sign to find start sign, then count forward.
- `d12_dwadasamsa(lon)`: Continuous zodiacal count (1-12) starting from the sign itself.
- `d16_shodasamsa(lon)`: Movable: Start Aries(0). Fixed: Start Leo(4). Dual: Start Sag(8).
- `d20_vimsamsa(lon)`: Movable: Start Aries(0). Fixed: Start Sag(8). Dual: Start Leo(4).
- `d24_siddhamsa(lon)`: Odd: Start Leo(4). Even: Start Cancer(3).
- `d27_nakshatramsa(lon)`: Starts based on element: Fiery: Ar(0), Earthy: Cn(3), Airy: Li(6), Watery: Cp(9).
- `d30_trimsamsa(lon)`: Specific degree blocks assigned to planets: Mars, Saturn, Jupiter, Mercury, Venus (Odd/Even variations).
- `d40_khavedamsa(lon)`: Odd: Start Aries(0). Even: Start Libra(6).
- `d45_akshavedamsa(lon)`: Movable: Ar(0), Fixed: Le(4), Dual: Sg(8).
- `d60_shashtyamsa(lon)`: (Lon * 2) % 12. Continuous 0.5-degree segments from Aries.
- `d72_ashta_navamsa(lon)`: Movable: Ar(0), Fixed: Ta(1), Dual: Ge(2).
- `d81_nav_navamsa(lon)`: D9 of D9.
- `d108_ashtottaramsa(lon)`: D9 of D12.
- `d144_dwadasha_dwadashamsa(lon)`: D12 of D12.
- `d150_nadi_amsha(lon)`: 0.2 deg segments. Movable: 1..150. Fixed: 150..1. Dual: 76..150 then 1..75.
- `d300_ardha_nadi_amsha(lon)`: 0.1 deg segments. Movable: 1..300. Fixed: 300..1. Dual: 151..300 then 1..150.

#### Dispatch Mechanism:
`DISPATCH` dictionary maps `n` to functions; `divisional(lon, n)` is the primary entry point.

### 3.7 `astrology/horoscope/bhava_chalit.py`
- **Purpose:** Implements the intricate Sripati (Porphyry) house system and computes structural Bhava strength (Bhava Bala).

#### Functions:
- `bhava_chalit_cusps()`: Employs JPL Moshier Ephemeris outputs to calculate exact Bhava Sandhis (boundaries) and Midpoints.
- `get_house_planet_mapping()`: Geometrically assigns planetary longitudes to Sripati houses.
- `calculate_bhava_bala()`: Calculates a percentage strength map based linearly on distance between a planet and the Bhava's midpoint.
- `calculate_bhava_dig_bala()`: Computes directional strength referencing specific signs (Keeta, Chatushpada, Nara, Jalachara) according to B.V. Raman definitions.
- `calculate_bhava_drishti_bala()`: Models classical Drishti values dynamically via exact geometric sight-curves incorporating Visesha Drishti additions for Mars, Jupiter, and Saturn.
- `calculate_bhava_bala_breakdown()`: Composes the final Shadbala-compatible aggregate Bhava Bala out of Bhavadhipati, Dig, and Drishti balas.

### 3.8 `astrology/horoscope/relationships.py`
- **Purpose:** Centralized logic governing fluid planetary affinities.

#### Functions:
- `permanent_relation()`: Evaluates static Naisargika (natural) relationships.
- `temporary_relation()`: Evaluates dynamic Tatkalika (temporary) relationships analyzing planets positioned in houses 2, 3, 4, 10, 11, 12 from one another.
- `compound_relation()`: Synthesizes both vectors into the 5-tiered Panchadha Maitri scale (Great Friend, Friend, Neutral, Enemy, Great Enemy).

### 3.9 `astrology/horoscope/varga_deities.py`
- **Purpose:** Orchestrates mapping longitudes to complex cycles of divine hierarchies across the 16 primary Divisional charts (Shodashavargas).

#### Functions:
- `get_varga_deity()`, `calculate_all_varga_deities()`: Employs intricate counting rules (Direct, Reverse, Displacement by Elements/Modality) to isolate precise subdivisions spanning Hora to Shashtyamsa identifying ruling deities (e.g., Brahma, Vishnu, Shiva matrices; Digpalas; 60 Shashtyamsa deities).

### 3.10 `astrology/horoscope/vastu_math.py`
- **Purpose:** Implements Ayadi Shadvarga, 6 modulus-based architectural harmony formulas from Manasara and Mayamata.

#### Functions:
Computes Aaya (Income), Vyaya (Expenditure), Yoni (Energy Flow), Rksha (Nakshatra), Vara (Weekday), and Amsha (Quality) using strict mathematical fractional thresholds. Tests if Aaya > Vyaya for a master compliance verdict.

---

## 4. Strengths & Knowledge Base

### 4.1 Planetary Strengths (`astrology/strengths/shadbala.py`)
- **Purpose:** Epic implementation (800+ lines) of BPHS Chapter 27 Shadbala.

#### Class: `ShadbalaCalculator`
- **Logic:** Initializes with planetary longitudes, ascendant, Julian Day, and birth data. Calculates six fundamental strengths in Virupas.
- **Methods:**
  - `uchcha_bala()`: Calculates strength based on distance from deep debilitation point (0 at debilitation, 60 at exaltation). Formula: `dist_from_deep_debil / 3.0`.
  - `saptavargaja_bala()`: Aggregates dignity points across 7 vargas (D1, D2, D3, D7, D9, D12, D30) using Panchadha Maitri.
  - `ojayugma_bala()`: Points for being in odd/even signs and navamsas matching planetary gender (15 points per match).
  - `kendradi_bala()`: Points for placement in Kendra (60), Panapara (30), or Apoklima (15) houses.
  - `drekkana_bala()`: Points based on the decanate (first, second, third 10 degrees) matching planetary gender.
  - `dig_bala()`: Directional strength based on proximity to specific skypoints (e.g., Sun/Mars at Noon/10th house).
  - `nathonnata_bala()`: Strength based on birth time (Midnight vs Noon).
  - `paksha_bala()`: Strength based on lunar phase (benefics stronger in Shukla Paksha).
  - `tribhaga_bala()`: Strength based on dividing day/night into 3 parts and assigning lords.
  - `ayana_bala()`: Strength based on planetary declination (Kranti) relative to the equator.
  - `yuddha_bala_adj()`: Adjusts scores for planets in "Planetary War" (within 1 degree).
  - `cheshta_bala()`: Calculates retrogression intensity using heliocentric Seeghra Kendra physics.
  - `naisargika_bala()`: Fixed natural strength points (Sun is strongest, Saturn weakest).
  - `drik_bala()`: Dynamic geometric sight curves considering exact angles and special Visesha Drishti for Mars, Jupiter, and Saturn.
  - `calculate_all()`: Returns a tuple of `(totals_dict, detailed_breakdown_dict)`.

#### Class: `VimshopakaCalculator`
- `get_vimsopaka_breakdown(scheme)`: Calculates weightage-based dignity points across 16 vargas (Shodashavarga).

#### Function: `calculate_ishta_kashta_phala()`
- **Purpose:** Derives the "Desired" and "Inauspicious" fruit of planets based on Uchcha and Cheshta balas.

### 4.2 Planetary States (`astrology/strengths/avasthas.py`)
- **Purpose:** Computes 5 distinct BPHS (Ch. 45) psychological, physical, and behavioral states for the planets.

#### Functions:
- `get_baaladi_avastha(planet, lon)`: Age State. Splits the 30-degree sign into 5 parts of 6 degrees. Odd signs map forward: Infant, Adolescent, Youth, Old, Dead. Even signs map backward: Dead, Old, Youth, Adolescent, Infant.
- `get_jagradadi_avastha(planet, lon, planets)`: Alertness State based on dignity. Awake (Jagrata): Exalted, Moolatrikona, Own Sign. Dreaming (Swapna): Friend, Neutral. Sleeping (Nidra): Enemy, Debilitated.
- `get_sayanaadi_avastha(...)`: The most complex Activity/Mood state. Formula: `(C * P * A + M + G + L) % 12`. Maps remainder 1-12 to states like Lying Down, Coming, Dancing, etc.
- `get_lajjitadi_avasthas(planet, lon, planets, asc_lon)`: Emotional States based on conjunctions/aspects. Lajjita (Ashamed): 5th house + Malefics. Garvita (Proud): Exalted / Moolatrikona. Kshudhita (Starved): Enemy sign, with/aspected by Enemy, or with Saturn. Trishita (Thirsty): Watery sign + Aspected by Malefic only. Mudita (Delighted): Friend sign, with/aspected by Friend, or with Jupiter. Kshobhita (Agitated): With Sun + Enemy/Malefic associations.
- `get_deeptadi_avastha(...)`: Radiance State directly mapped to dignity overrides. Exalted = Radiant (Deepta). Own = Content (Svastha). Great Friend = Delighted (Pramudita). Combust = Angry (Kopi). Conjoined Malefic = Impaired (Vikala). Debilitated = Wicked (Khala).

### 4.3 Combustion (`astrology/strengths/combustion.py`)
- **Purpose:** The centralized combustion (Astangata) detection engine. Measures proximity to the Sun.

#### Function: `is_combust(planet, planet_lon, sun_lon, is_retrograde)`
- **Logic:**
  1. Returns `False` instantly if the planet is the Sun.
  2. Calculates shortest circular arc distance `sep = minimal_angular_separation(planet_lon, sun_lon)`.
  3. Fetches the designated combustion orb. Uses `COMBUSTION_ORBS_RETRO` (tighter orb) if `is_retrograde` is True.
  4. **Classical Exception:** Explicitly forces `False` if the planet is Mars, Jupiter, or Saturn AND is moving Retrograde (Outer planets are immune to combustion when retrograde as they are technically in opposition to the Sun).
  5. Returns `(Boolean_Status, Separation_Distance, Orb_Used)`.

---

## 5. Dashas, Tajika & Yogas

### 5.1 Dasha Systems (`astrology/dasha/engine.py`)
- **Purpose:** Comprehensive module implementing all major Parashari and Jaimini Dasha systems.

#### Functions:
- `generate_vimsottari_sequence(birth_data, depth)`: Calculates balance based on Moon's nakshatra position. Generates 120-year cycle. Returns Nested list of periods with start/end dates.
- `generate_yogini_sequence(birth_data, depth)`: 36-year cycle based on `(Nakshatra Index + 3) % 8`. Returns Nested list of periods.
- `get_chara_dasha_sequence(birth_data, depth)`: Jaimini Rashi dasha. Direction based on Lagna (Odd/Even). Years calculated by counting from sign to lord (resolving Sc/Aq dual lords). Returns Timeline of Rashi periods.
- `calculate_kaala_chakra_dasha(moon_lon)`: Maps Moon to 9-sign sequences (Savya/Apsavya). Detects Gatis (Mandooka, Markati, Simhaavalokana jumps) and Deha/Jeeva signs. Returns Dictionary with sequence and specific KCD metrics.
- `calculate_narayana_dasha(asc_sign, planets)`: Progression from Lagna or 7th house (whichever is stronger). Years based on lord's distance. Returns List of Rashi periods with start/end ages.
- `calculate_drig_dasha()`, `calculate_shoola_dasha()`: Implements Jaimini's aspect-based and death-inflicting dasha systems.
- `calculate_ashtakavarga_dasha()`: Computes dasha periods based on Bindu counts in each sign.
- `calculate_conditional_dashas()`: Automated check and generation for Shodashottari, Dwisaptati, Dwadashottari, Shat-Trimshat, Panchottari, Shatabdika, and Chaturashiti systems based on specific birth chart conditions.
- `calculate_shastihayani_dasha()`: 60-year cycle applicable if Sun is in Lagna.
- `calculate_saptashiti_dasha()`: 87-year cycle applicable if 10th lord is in Lagna.
- `calculate_shishu_dasha()`: Scales Vimshottari to the first 12 years (Balarishta).
- `calculate_sthira_dasha()`: Starts from Brahma Graha sign.
- `calculate_kendra_dasha()`, `calculate_karaka_dasha()`, `calculate_yogardha_dasha()`.
- `calculate_trikona_dasha()`: BPHS lord-based trine start.
- `calculate_chakra_dasha()`: 10-year house progression.
- `calculate_ayur_dasha()`: Pindayu and Amshayu timelines using calculated longevity years.
- `calculate_panchasvara_dasha()`: 5-svara phonetic cycle.
- `calculate_sandhya_dasha()`: 108-year twilight cycle with internal Pachaka sub-divisions.
- `calculate_tara_dasha()`: Nakshatra distance-based timing mapping to Vimshottari years.

### 5.2 Tajika Systems (Varshphal) (`astrology/tajika/engine.py`)
- **Purpose:** Core Varshphal engine for annual predictions.

#### Functions:
- `calculate_panchavargiya_bala(planets, asc_lon)`: Computes 5-fold strength: Kshetra (Sign), Uchcha (Exaltation), Hadda (Bounds), Drekkana, and Navamsa. Returns Dictionary of scores and classification (Weak to Extraordinary).
- `calculate_varshpravesh(birth_data, target_year)`: Performs a high-precision binary search for the exact moment the Sun returns to its natal sidereal longitude. Returns Resulting datetime and completed age.
- `calculate_sahams(planets, asc_lon, is_day)`: Calculates all 50 Sahams (Arabic Parts) using `(A - B) + C` logic with Day/Night variations. Returns Dictionary of name -> longitude.
- `determine_year_lord(varsha_data, natal_asc_lord, muntha_sign)`: Evaluates 5 candidates (Munthesh, Janma Lagnesh, Varsha Lagnesh, TriRashi Lord, Pati) based on Panchavargiya strength and aspect to Varsha Lagna. Returns The winning Year Lord.
- `calculate_harsha_bala(planets, asc_lon, is_day)`: 4-fold strength based on House placement, Swavarga, Day/Night chart type, and Gender sign match. Returns Scores out of 4 for each planet.
- `calculate_tajika_yogas(planets)`: Detects applying (Ithasala) and separating (Easarpha) relationships based on planetary speed and Deeptamsha orbs.
- `calculate_tripataki_vedha()`: Monitors annual transits against the Tripataki Chakra for identifying beneficial and harmful influences.
- `calculate_muntha()`: Tracks the progression of the "Muntha" point (Yearly Ascendant) through the signs.
- `calculate_yogini_annual_dasha(moon_lon)`: Compresses the 36-year Yogini cycle into a 360-day annual framework for Varshphal.

### 5.3 Classic Yogas (`astrology/yogas/engine.py`)
- **Purpose:** Massive execution engine for hundreds of Jyotish Yogas. (9000+ lines)

#### Class: `YogaVerifier`
- `verify_chart(...)`: Master entry point. Calculates necessary divisional charts (D2 to D60), Arudhas, and Jaimini Karakas. Iterates through a yoga database and executes specific check functions. Returns List of active yogas with descriptions and strength analysis.

#### Yoga Categories Detected:
- **Pancha Mahapurusha:** Ruchaka, Bhadra, Hamsa, Malavya, Sasa.
- **Nabhasa Yogas:** Akriti (Gada, Shakata, etc.), Dala (Mala, Sarpa), Sankhya (Gola to Veena), Ashraya.
- **Lunar Yogas:** Sunapha, Anapha, Durudhara, Kemadruma, Adhi Yoga.
- **Solar Yogas:** Vesi, Vasi, Ubhayachari.
- **Rajayogas:** Parashari (1/4/7/10 + 1/5/9 combos), Vipareeta Rajayoga (6/8/12 lords), Jaimini Rajayogas.
- **Dhana/Daridra:** Wealth and poverty combinations.
- **Special Collections:** Phaladeepika, Lomasa Samhita, Garga Hora, and Nadi-specific yogas.

---

## 6. Jaimini Astrology & KP System

### 6.1 Jaimini System (`astrology/jaimini/engine.py`)
- **Purpose:** Computes core Jaimini metrics, significators, and primary Dashas.

#### Functions:
- `chara_karakas(planets, scheme)`: Ranks 7 or 8 planets by degree (0-30) within their signs. Rahu's degree is inverted (30 - deg). Returns Dictionary mapping Atmakaraka (highest) to Darakaraka (lowest).
- `sthira_karakas(planets)`: Identifies fixed significators (Father, Mother, etc.) by comparing strength (dignity + degree) of contenders (e.g., Sun vs Venus for Father). Returns Dictionary of fixed karakas.
- `calculate_arudha(house_num, asc_lon, planets)`: Finds the Arudha Pada (reflection) of a house. Formula: `Sign_of_Lord + Distance_from_House_to_Lord`. Includes BPHS exceptions for 1st and 7th house reflections. Returns Longitude of the Arudha Pada.
- `calculate_argala(house_planet_map, sign_idx)`: Determines planetary intervention (Argala) and obstruction (Virodhargala) from houses 2, 4, 11 (Primary) and 5 (Secondary). Handles Ketu's reverse counting. Returns Dictionary of active Argalas and net strength.
- `get_karakamsha_info(planets, d9_planets)`: Locates the Atmakaraka's sign in the Navamsa chart (Swamsha) and maps it back to the Rashi chart (Karakamsha). Returns Info on Swamsha and Karakamsha signs.
- `calculate_jaimini_chara_paryaya`: Computes the Chara Paryaya Dasha sequence.
- `calculate_moola_dasha`: Computes the Lagna Kendradi Rashi (Moola) Dasha.
- `calculate_surya_dasha`: Computes the Surya Dasha starting from the Sun's sign.
- `calculate_jaimini_trikona_dasha`: Computes the Trikona Dasha based on Jaimini rules.
- `calculate_jaimini_drekkana_dasha`: Computes the Drekkana Dasha using the Parivritti Traya D3 chart.
- `calculate_moola_dasha()`, `calculate_jaimini_drekkana_dasha()`: Implements specialized Jaimini dashas based on Karaka positions and divisional strengths.

### 6.2 Jaimini Transits (`astrology/jaimini/transits.py`)
- **Purpose:** Specialized module for Jaimini-specific transit analysis.

#### Functions:
- `check_arudha_lagna_transit()`: Analyzes transits relative to the Arudha Lagna (AL) for public status and professional events.
- `check_karakamsha_transit()`: Monitors planetary movements relative to the Atmakaraka's Navamsa position (Karakamsha).
- `check_upapada_transit()`: Evaluates transits relative to the Upapada Lagna (UL) for matters of marriage and relationships.
- `check_trinity_transit()`: A specialized Jaimini technique analyzing transits of Jupiter, Saturn, and Rahu relative to sensitive points.

### 6.3 KP System (Krishnamurti Paddhati) (`astrology/kp/engine.py`)
- **Purpose:** Core algorithms for sub-lord precision and significator mapping.

#### Functions:
- `kp_sub_and_sublord(lon_deg)`: Divides nakshatras into 9 sub-lords and sub-sub-lords proportional to Vimshottari dasha years. Returns Dictionary with Nakshatra, Star Lord, Sub Lord, and Sub-Sub Lord.
- `calculate_all_kp_significators(planets, cusps, h_map)`: Maps Level A (Star Lord of occupants), B (Occupants), C (Star Lord of owners), and D (Owners) significators for all 12 houses. Returns Dictionary of 4-level significators per house.
- `calculate_kp_ruling_planets(planets, ascendant, ...)`: Identifies the 5 primary Ruling Planets (Asc Star, Asc Sign, Moon Star, Moon Sign, Day Lord) and checks if Rahu/Ketu act as agents for them. Returns Structured report of RPs and Node agents.
- `calculate_kp_horary_chart(seed, ...)`: Translates a 1-249 seed number into a specific starting longitude for the Ascendant using Balachandran's KP Ayanamsa formula. Returns Generated chart with KP-specific planetary positions.

---

## 7. Nadi Systems & Bhrigu

### 7.1 Nadi Core & Timings (`astrology/nadi/engine.py`)
- **Purpose:** Basic Nadi progressions and D150 slicing.

#### Functions:
- `calculate_nadi_progression(name, natal_lon, age)`: Progresses Jupiter (30 deg/year) and Saturn (12 deg/year) through the zodiac. Returns Progressed longitude.
- `calculate_d150_nadiamsa(lon)`: Divides each sign into 150 arcs of 12 minutes (0.2 degrees). Logic varies for Movable (1..150), Fixed (150..1), and Dual signs. Returns Nadi Amsa number (1-150).
- `calculate_nadiamsa_600_progression()`: Hyper-precise progression dividing a sign into 600 parts (3' arc each) moving at 30 degrees per year.
- `calculate_bnn_transits()`: Master hook for Bhrigu Nandi Nadi transit analysis.

### 7.2 Nadi Transits & BNN (`astrology/nadi/transits.py`)
- **Purpose:** Implementation of Bhrigu Nandi Nadi (BNN) and other Nadi transit systems.

#### Functions:
- `analyze_bnn_transits()`: Core BNN engine identifying connections between transiting and natal planets using trines (1-5-9), oppositions (1-7), and adjacent sign links.
- `check_directional_transit()`: Analyzes planetary movements relative to the four cardinal directions (East, South, West, North) in the Nadi system.
- `check_navamsa_tulya_rasi_transit()`: Implements the "Navamsa-Tulya-Rashi" technique where transits in the Rashi chart are mapped to the natal Navamsa positions.
- `check_600_amsha_transit()`: Evaluates micro-transits down to 0.05-degree precision to identify hyper-specific event triggers.
- `check_bhrigu_progression()`: Steps the Bhrigu Chakra Paddhati (BCP) moving the focus point one house per year.

### 7.3 Specific Sage Nadis (`astrology/nadi_systems/sage_nadi.py`)
- **Purpose:** Implementations of traditional Rishi Nadi logic.

#### Methods in `SageNadi`:
- `calculate_agastya_nadi()`: Focuses on the "Sub-Lord" (mathematical subdivision of nakshatra) as the primary influencer.
- `calculate_bhrigu_nadi()`: Identifies static combinations (Yogas) like Dharma-Karma (Jup+Sat) in natal trines.
- `calculate_dhruva_nadi()`: Unique system using Sayana (Tropical) positions and conjunctions with fixed stars (Regulus, Spica, etc.).
- `calculate_kaushika_nadi()`: Analyzes "Karmic Blocks" based on planets in the 12th house (expenditure/loss) from specific Karakas.

### 7.4 Bhrigu System (`astrology/bhrigu/engine.py`)
- **Purpose:** Combinatorial logic and BCP progression.

#### Functions:
- `get_bhrigu_permutation_keys(planets, ascendant)`: Generates unique string keys representing the entire chart (e.g., "Sun1-Moon4...") used to index Bhrigu Samhita readings. Returns Full and 7-planet house/sign keys.
- `calculate_bhrigu_chakra_paddhati(asc_sign_idx, age)`: Steps the "active house" by 1 every year (Age 0=1st house, Age 1=2nd house...). Returns Active house and sign for the current year.

---

## 8. Medical & Divination Systems

### 8.1 Medical Astrology (`astrology/medical/`)

#### `death_prediction.py`:
- **Class `DeathPredictionEngine`:**
  - `calculate_maraka_hierarchy()`: Identifies Maraka lords (2nd and 7th) and occupants. Applies Saturn special rule (Saturn conjoined/aspected by a Marakesh becomes a killer). Checks Rahu/Ketu in Maraka houses (1, 7, 8, 12). Returns Detailed list of Maraka planets and status.
  - `calculate_badhaka_sthana()`: Identifies the Badhaka Lord (11th for Movable, 9th for Fixed, 7th for Dual) which Prasna Marga dictates is more potent than a Maraka.

#### `ayurveda.py`:
- **Purpose:** Maps astrological placements to Ayurvedic concepts (Tridosha, Dhatus, Kala Purusha).
- `analyze_vitality_planet(planet_name, lon, asc_sign_idx, sun_lon, planets)`: Checks a given planet (like Lagna Lord or Moon) for 4 strict afflictions: Placement in Dusthana (6,8,12), Combustion, Debilitation, and Aspect by Natural Malefics. Returns array of active afflictions.
- `calculate_ayurvedic_profile(planets, asc_deg, shadbala)`: Master aggregator. Calculates Tridosha, Vitality, Khara Drekkana, 64th Navamsa, Kala Purusha body parts, Sapta Dhatus tissue weakness, Pathological Scanner, and Dusthana Analysis. Returns A massive structured dictionary comprehensively detailing the native's health profile.

#### `gemology.py`:
- **Purpose:** A comprehensive Ratna Shastra (Gemstone) engine. Categorizes the 9 planetary stones strictly based on functional nature, dignity, combustion, and house placement to determine absolute safety.
- `calculate_comprehensive_gemstones(...)`: Sets up categorization bins: Life Stone, Auspicious, Neutral/Conditional, Destructive. Evaluates 5 distinct Afflictions/Factors. Master Decision Tree (Ratna Shastra Rules). Antagonistic Safety Check. Returns A massive dictionary splitting the stones into 4 safety tiers, complete with Uparatnas (substitute stones) and precise Wearing Rituals (metal, finger, day, mantra).

#### `longevity.py`:
- **Purpose:** Implements classical mathematical Ayurdaya (Lifespan) models from BPHS Chapters 43-45: Pindayu, Amsayu, and Nisargayu.
- `calculate_pindayu(planets, asc_lon, sun_lon, moon_lon, ...)`: Sun-based longevity model. Base Years, Effective Arc, Haranas (Reductions). Returns Exact fractional years contributed per planet and the Total Pindayu.
- `calculate_amsayu(planets, asc_lon)`: Navamsa-based longevity model. Base Years, Bharana (Additions), Haranas (Reductions).
- `calculate_nisargayu(planets, asc_lon, sun_lon, ...)`: Moon-based/Natural longevity model. Base years are the "Natural Years". Arc interpolation identical to Pindayu. Executes all standard Haranas (Astangata, Shatrukshetra, Chakrapata, Krurodaya).
- `calculate_varahamihira_ayurdaya(...)`: The Brihat Jataka selector logic. Evaluates the dignity/strength of the Sun vs the Ascendant Lord. If Sun is stronger, forces `Pindayu`. If Ascendant is stronger, forces `Amsayu`.
- **Integration Note:** The fractional years generated by these mathematical models are passed directly into `calculate_ayur_dasha` in the dasha engine to construct the customized timing sequence.

#### `samudrika.py`:
- **Purpose:** Evaluates physical dimensions and qualitative traits against classical Samudrika Shastra ideals to determine auspiciousness and planetary correlations.
- `evaluate_samudrika_traits(physical_measurements, traits)`: Measurement Analysis (Unmana), Tri-bhaga Symmetry, Qualitative Trait Analysis (Gati, Varna, Swara), Astrological Correlation. Returns A Harmony Percentage and an Overall Verdict (Raja Yoga, Madhyama, Alpa).

#### `svara.py`:
- **Purpose:** Complete Shiva Svarodaya (Breath Occultism) Engine implementing 395 verses of timing and predictive breath logic.
- `calculate_svara_shastra(sunrise_dt, current_dt, tithi_num, paksha, query_direction)`: Nadi Dominance, Swara Alternation, Sushumna Detection, Tattva Cycle, Breath Length & Travel, Prashna (Horary) Engine, Overall Auspiciousness. Returns A complex, multi-system dictionary detailing exactly what breath is flowing, its elemental nature, and its predictive capability at the given minute.

### 8.2 Divination (`astrology/divination/`)

#### `anka_yantra.py`:
- **Purpose:** Generates classical Indian Magic Squares (Bhadra-Ganita) from the 1356 CE text *Ganita Kaumudi* by Narayana Pandita, alongside Katapayadi alphanumeric encoding.

#### Class: `AnkaYantraEngine`
- `_magic_constant(n)`: Base formula `M = n * (n² + 1) / 2`.
- `generate_odd_magic_square(n)`: Implements the Vishama (Siamese/Staircase) method for odd-order matrices (n=3, 5, 7...).
- `generate_doubly_even_magic_square(n)`: Implements the Samagarbha method for 4k matrices (n=4, 8, 12...).
- `generate_singly_even_magic_square(n)`: Implements the Vishamagarbha (Strachey/Composite) method for 4k+2 matrices (n=6, 10...).
- `generate_magic_square(n)`: Master decision tree routing the user `n` to the correct mathematical subsystem.
- `_validate_magic_square(...)`: Exhaustive boolean loop verifying every row, column, and main/anti-diagonal sums precisely to the `magic_constant`.
- `generate_planetary_yantra(planet)`: Translates string names (e.g. "Saturn") into fixed classical dimensions (Saturn=3x3, Sun=6x6).
- `katapayadi_encode(text)`: Original implementation of the Katapayadi cipher. Identifies characters matching `KATAPAYADI_MAP`, reverses the array.

#### `numerology.py`:
- **Purpose:** Advanced, regex-driven implementation of Katapayadi encoding logic handling Sanskrit conjuncts correctly.
- `katapayadi_encode(text)`: Defines `vyanjana_map` linking consonants to integers. Normalizes text to lowercase. Splits text aggressively by vowels. Only evaluates clusters followed by a vowel. Regex `findall` isolates individual consonant components within a cluster. Crucial Rule: In a conjunct (e.g., `ndra`), only the *last* consonant counts. Extracts the last match. Hardcoded fallback overrides for ambiguous T/D dental vs retroflex characters. Returns Array of integers.
- `get_katapayadi_number(text)`: Reverses the generated array (`Ankaanam Vaamato Gatih` - digits move left to right). Converts array to a final concatenated integer.

#### `prashna.py`:
- **Purpose:** Horary Astrology engine deriving answers from the exact moment or numerical seed of a question (Praśna Mārga, Krishneeya).
- `calculate_arudha_rashi(question_number)`: Simple modulo: `remainder = question_number % 12`. Maps to 12 signs. Evaluates Sign Modality (Chara = change/travel, Sthira = stability).
- `calculate_chhatra_rashi(prashna_lagna_idx)`: Protection umbrella. Returns the 7th sign from the Lagna: `(idx + 6) % 12`.
- `calculate_prashna_analysis(...)`: Master aggregation engine. Subsystems: Arudha Rashi lookup, Chhatra Rashi, Directional lookup, Mook Prashna, Lagna Strength, Master Verdict Scoring (Max 6 points). Returns textual Favorable/Unfavorable verdict based on final score.

---

## 9. Constants Data Dictionary

Breakdown of `astrology/constants.py`: Shadbala, D60 deities, Tajika, Vimshopaka, conditional dashas, KP, panchanga, avkahada, numerology, and Lal Kitab.

### 1. SHADBALA CONSTANTS
- **`NAISARGIKA_BALA_VALUES`**: Pre-calculated static natural strengths. Sun=60.0, Moon=51.428571429, Venus=42.857142857, Jupiter=34.285714286, Mercury=25.714285714, Mars=17.142857143, Saturn=8.571428571.
- **`DIG_BALA_ANGLES`**: The peak directional strength (in degrees). Sun/Mars=180 (10th house), Moon/Venus=0 (4th), Jupiter/Mercury=90 (1st), Saturn=270 (7th).
- **`STHANA_BALA_POINTS`**: Positional dignity points mapped precisely: Moolatrikona=45.0, Own=30.0, GreatFriend=22.5, Friend=15.0, Neutral=10.0, Enemy=4.0, GreatEnemy=2.0, Debilitated=0.0.
- **`MINIMUM_SHADBALA_REQUIREMENTS`**: Rupa thresholds required to be considered "strong". Sun=6.5, Moon=6.0, Mars=5.0, Mercury=7.0, Jupiter=6.5, Venus=5.5, Saturn=5.0.

### 2. D60 (SHASHTYAMSA) DEITIES
- **`D60_DEITIES`**: The complete sequential list of 60 presiding deities determining karmic root causes.
  - 1-10: Ghora, Rakshasa, Deva, Kubera, Yaksha, Kinnara, Bhrashta, Kulaghna, Garala, Vahni
  - 11-20: Maya, Purishaka, Apampati, Marutwan, Kaala, Sarpa, Amrita, Indu, Mridu, Komala
  - 21-30: Heramba, Brahma, Vishnu, Maheshwara, Deva, Ardra, Kalinasha, Kshiteesha, Kamalakar, Mandagul
  - 31-40: Mrityu, Kaala, Dava, Ghora, Yama, Kantaka, Sudha, Amrita, PurnaChandra, Vishadagdha
  - 41-50: Kulanasha, Vamshakshaya, Utpata, Kaalarupa, Saumya, Komala, Sheetala, Karaladamshtra, Chandramukhi, Praveena
  - 51-60: Kaalapavaka, Dandayudha, Nirmala, Saumya, Krura, Atisheetala, Amrita, Payodhi, Bhramana, Chandrarekha

### 3. TAJIKA CONSTANTS (VARSHPHAL)
- **`TAJIKA_DEEPTAMSHA` (Orbs)**: Sun=15, Moon=12, Mars=8, Mercury=7, Jupiter=9, Venus=7, Saturn=9.
- **`HADDA_TERMS`**: Persian mathematical bounds (Hudud) dividing each 30-degree sign into 5 unequal parts ruled by Jupiter, Venus, Mercury, Mars, Saturn.
- **`SAHAMS`**: The 50 Arabic Parts (e.g. Punya, Vidya, Yasha, Karma) mapped with distinct `Day` and `Night` `(A - B) + C` formulas.

### 4. VIMSHOPAKA BALA
- **`VARGA_VISWA_POINTS`**: Own=20, GreatFriend=18, Friend=15, Neutral=10, Enemy=7, GreatEnemy=5.
- **`VIMSHOPAKA_WEIGHTS`**: Array defining the distribution of the 20 total points across Shadvarga, Saptavarga, Dashavarga, and Shodashavarga schemes.

### 5. CONDITIONAL DASHAS
- **`ASHTOTTARI`**: 108 Years (Sun, Moon, Mars, Mer, Sat, Jup, Rah, Ven).
- **`SHODASHOTTARI`**: 116 Years (Sun, Mar, Jup, Sat, Ket, Moo, Mer, Ven).
- **`DWISAPTATI SAMA`**: 72 Years (Sun, Moo, Mar, Mer, Jup, Ven, Sat, Rah - all strictly 9 years).
- **`DWADASHOTTARI`**: 112 Years (Sun, Jup, Ket, Mer, Rah, Mar, Sat, Moo).
- **`SHAT-TRIMSHAT SAMA`**: 36 Years (Moo, Sun, Jup, Mar, Mer, Sat, Ven, Rah).
- **`PANCHOTTARI`**: 105 Years (Sun, Mer, Sat, Mar, Ven, Moo, Jup).
- **`SHATABDIKA`**: 100 Years (Sun=5, Moo=5, Ven=10, Mer=10, Jup=20, Mar=20, Sat=30).
- **`CHATURASHITI SAMA`**: 84 Years (Sun, Moo, Mar, Mer, Jup, Ven, Sat - all exactly 12 years).

### 6. KRISHNAMURTI PADDHATI (KP)
- **`NAK_SPAN_DEG` / `NAK_SPAN_MIN`**: 13°20' / 800 minutes.
- **`KP_ASPECTS`**: Conjunction (0), Sextile (60), Square (90), Trine (120), Opposition (180).
- **`TOTAL_DASHA_YEARS`**: 120. Used for dividing the Sub-lord fractional spans.

### 7. PANCHANGA CONSTANTS
- **`TITHI_NAMES`**: 30 Lunar days mapped across Shukla and Krishna Paksha.
- **`YOGA_NAMES`**: 27 mathematical sum combinations (Vishkumbha to Vaidhriti).
- **`VARA_NAMES`**: 7 Weekdays.
- **`RITU_NAMES`**: 6 Seasons (Vasanta, Grishma, Varsha, Sharad, Hemanta, Shishira).
- **`HINDU_MONTHS`**: 12 Sidereal Months (Chaitra to Phalguna).
- **`SAMVATSARA_NAMES`**: The 60 Jovian years (Prabhava to Kshaya).

### 8. AVKAHADA DATA & CHAKRAS
- **`NAKSHATRA_ATTRS`**: Complete array mapping every Nakshatra to its Gana, Yoni, Nadi, Symbol, Deity, and Tatva.
- **`NAKSHATRA_SOUNDS`**: The 4 distinct Nama Akshara (naming syllables) for all 27 stars.
- **`GHATAK_TABLE`**: The matrix of inauspicious months, days, tithis, and nakshatras mapped to every Moon Sign.
- **`SBC_VOWELS` & `SBC_CONSONANTS`**: Vowel/Consonant mappings used strictly for generating the Sarvatobhadra Chakra.

### 9. NUMEROLOGY
- **`CHALDEAN_CHARMAP`**: A=1, B=2, C=3, D=4, E=5, U=6, O=7, F=8 (Note: 9 is omitted in Chaldean).
- **`PYTHAGOREAN_CHARMAP`**: Continuous 1-9 mapping standard alphabet A-Z.
- **`VEDIC_NUMEROLOGY_RELATIONSHIPS`**: Maps numeric rulers (1=Sun to 9=Mars) and lists their friendly/neutral/enemy numbers based on planetary alignments.

### 10. LAL KITAB CONSTANTS
- **`ARTIFICIAL_PLANETS` (Masnui Grahas)**:
  - Sun + Venus = Jupiter
  - Sun + Saturn = Mars (Negative)
  - Sun + Mercury = Venus
  - Mars + Saturn = Rahu
  - Venus + Saturn = Ketu
- **`HOUSE_SIGNIFICATORS_LK`**: Specific Lal Kitab overrides for house ownership and Karakas.
- **`LK_DASHA_SEQ`**: 35-Year planetary progression sequence.
- **`LAL_KITAB_DEBT_REMEDIES`**: Text descriptions for pacifying all 9 karmic Rins (e.g. Pitra Rin, Matru Rin).

### 11. RASHMI CONSTANTS
- **`DEEP_EXALTATION`**: Degree inside the exaltation sign where the planet has its full ray count. Sun 10, Moon 3, Mars 28, Mercury 15, Jupiter 5, Venus 27, Saturn 20.
- **`DEEP_DEBILITATION`**: That degree plus 180°. Rays are 0 there.
- **`MAX_RAYS`**: Sun 10, Moon 9, Mars 5, Mercury 5, Jupiter 7, Venus 8, Saturn 5. Parashara's maxima at deep exaltation. A sign factor can carry a planet past that maximum.

---

## 10. Panchanga Port

This is the Python port of panchang-core. A panchang day runs from sunrise to the next sunrise. Festival and vrat identity totals follow the PHP catalog: **354** festival identities and **126** vrat identities. The nominal Shannavati list is **96** slots and is not added into those two totals.

### 10.1 `astrology/panchanga/panchang_service.py`
- **Class `PanchangService`:** The day engine.
  - `get_day_details(date, latitude, longitude, timezone)`: One full panchang day. Limbs, muhurta tables, special yogas, doshas, vaasa, and shraddha.
  - `get_festival_snapshot(...)`: The lighter day used while walking a year. One failed day is skipped rather than aborting the year.
  - `get_festival_year_calendar(...)`: The year's festivals.
  - `get_month_calendar(...)`: The month grid.
  - `get_calendar_period_windows_range(...)`: Ayana, ritu, and samvatsara windows.
  - `get_true_hindu_month(jd)`: Amanta and purnimanta month at that Julian day.
  - `get_daily_muhurta_evaluation(...)`: The electional screen for one moment.
  - `clear_caches()`: Drops the in-memory day cache.

### 10.2 `astrology/panchanga/panchanga.py`
- **Module functions and class `PanchangaEngine`:** Tithi, nakshatra, yoga, karana, vara, ayana, ritu, samvat, Kali and Gujarati samvat, and the four samvatsara names (south, north, Gujarati, mean Brihaspati). `era_years_from_hindu_calendar` and `resolve_chaitradi_vikram_samvat` keep the era year tied to the lunar month rather than to 1 January.
- `calculate_panchaka_rahita(...)`: The single-moment remainder. Sum is tithi (1–30) + weekday (Sunday = 1) + nakshatra (1–27) + lagna (Aries = 1). Remainder is the sum modulo 9. Remainders 1, 2, 4, 6, and 8 are Mrityu, Agni, Raja, Chora, and Roga. The others are free of the dosha.
- `check_21_mahadoshas(...)` and `calculate_kunda_lagna(...)` sit in the same module.

### 10.3 Festival stack
- **`festival_rules.py`:** The rule rows.
- **`festival_rule_engine.py`:** Decides the civil date of one rule, including Chandra Darshana separation and the aparahna and pradosha muhurta counts.
- **`festival_family_orchestrator.py`:** Multi-day families such as Navaratri and Pitru Paksha.
- **`festival_service.py`:** Builds the year and the day list. Weekday Amavasya names (Somavati, Bhaumavati, Shani) and the seven Pradosh names are expanded here. That expansion is why the identity total is larger than the raw rule-row count.
- **`festival_engine.py`:** Facade over the rule engine.
- **`output_generator.py`:** `OutputGeneratorService.generate_today_panchang`, `generate_month_calendar`, `generate_festivals`, `generate_festivals_only`, `generate_vrats`, `generate_eclipses`, `generate_calendar_period_windows_range`, `generate_all`.
- **`parity_outputs.py`:** Writes `today.json`, `month_YYYY_MM.json`, `festivals_YYYY.json`, `festivals_only_YYYY.json`, `vrats_YYYY.json`, and `eclipses_YYYY_YYYY.json` so they can be compared with panchang-core. `align_moon_illumination_scalars` keeps the moon-percentage field on the same scale as the PHP file.
- **`kala_nirnaya.py`:** Tradition-specific choice when two tithi rules compete.
- **`sankranti.py`:** `find_makar_sankranti_ingress`, `calculate_sankranti_phala`.
- **`mahadiksha_guidance.py`:** Eligible when the year has an adhika month and the varsha ritu condition holds. Guru and Shukra asta are not passed in.
- **`pc_string_en.py`:** English labels shared with the PHP package.
- **`dharma_sindhu.py`:** Ekadashi, sankranti punya kala, and karmakala from that text.

### 10.4 Muhurta (`astrology/panchanga/muhurta/`)
- **`hora_calculator.py` — `HoraCalculator.calculate_hora` / `calculate_hora_table`:** Twelve day horas and twelve night horas. A duration that lands on a whole number of seconds is stored as that integer.
- **`chogadiya_calculator.py` — `ChoghadiyaCalculator`:** Eight day and eight night divisions.
- **`daily_periods_calculator.py` — `DailyPeriodsCalculator`:** Abhijit, Brahma muhurta, Nishita, Vijaya, Godhuli, sandhya, prahara, fivefold day, fivefold night, and the ten kala divisions.
- **`gowri_panchangam_calculator.py` — `GowriPanchangamCalculator.calculate_gowri_panchangam` / `calculate_kala_vela`.**
- **`inauspicious_periods_calculator.py` — `InauspiciousPeriodsCalculator`:** Rahu kala, yamaganda, gulika, varjyam, and pradosha.
- **`lagna_table_calculator.py` — `LagnaTableCalculator.calculate_lagna_table`:** Udaya lagna from sunrise to the next sunrise. Each row has `lagna_number` (Aries = 1), `sign_name`, `start_jd`, `end_jd`, and the visible clip to the panchang day.
- **`panchaka_rahita_table_calculator.py` — `PanchakaRahitaTableCalculator.calculate_panchaka_rahita_table`:** The full-day timetable. Vara is fixed at the sunrise weekday. A new row starts when tithi, nakshatra, or lagna changes, even if the name stays the same. Names are Mrityu, Agni, Raja, Chora, Roga, and Shubha for the free remainders.
- **`muhurta_service.py` — `MuhurtaService`:** Facade over the calculators in `panchanga/muhurta/`. `panchanga/muhurta.py` exposes hora, choghadiya, tarabala, and chandrabala as functions. `muhurta/__init__.py` re-exports the classes.
- **`muhurta_chintamani.py`:** `AshtakootaEngine` scores varna, vashya, tara, yoni, graha maitri, gana, bhakoot, and nadi out of 36. `HemadriRemedialEngine` prescribes the remedy and the vrata.

### 10.5 Doshas, residences, vrata, shraddha, electional
- **`doshas/panchak_calculator.py`:** The five-nakshatra Panchak from Dhanishta pada 3 through Revati, with the weekday subtype (Roga, Raja, Agni, Chora, Mrityu, Shubha). This is not the Panchaka Rahita remainder.
- **`doshas/bhadra_calculator.py` and `bhadra_engine.py`:** Bhadra / Vishti.
- **`residences/shoola_calculator.py`:** Disha shool, nakshatra shool, and the yatra screen.
- **`residences/vaasa_calculator.py`:** Shiva, Agni, Chandra, Rahu, and Yogini vaasa, at the moment and at sunrise.
- **`vrata/ekadashi_parana_calculator.py`:** `build_ekadashi_observance` and `build_parana_payload`.
- **`shraddha/shannavati_catalog.py`:** The 96 nominal slots and the Manvadi and Yugadi rules. A slot may fall in both the adhika month and the nija month. `shannavati_category.py` is the category enum. `shannavati_tradition_profile.py` selects the Dharma Sindhu profile. `shraddha/__init__.py` re-exports them.
- **`shraddha/shannavati_resolver.py`:** `resolve_for_date` returns the slots that apply, with the daylight muhurta window.
- **`shraddha/shraddha_kala_calculator.py`:** Kutapa, Rauhina, aparahna, and the five shraddha muhurtas.
- **`electional_evaluator.py`:** `ElectionalEvaluator`. The point-in-time Panchaka uses the table above (remainder 8 is Roga, not a separate auspicious name). Sunrise tithi and sunrise nakshatra are kept, and the lagna is the lagna of the minute being judged.

### 10.6 Special yogas (`astrology/panchanga/yogas/special_yoga_calculator.py`)
- **Class `SpecialYogaCalculator`.**
- `calculate_special_yogas(...)`: Sarvartha Siddhi, Amrit Siddhi, Ravi Pushya, Guru Pushya, Dwipushkar, Tripushkar, Ravi Yoga, Aadal, and Vidaal. Weekday index 0 is Sunday.
- **Tripushkar** needs Dwitiya, Saptami, or Dwadashi, on Sunday, Tuesday, or Saturday, and one of Krittika, Punarvasu, Uttara Phalguni, Vishakha, Uttara Ashadha, Purva Bhadrapada. Purva Phalguni is not in that list.
- **Dwipushkar** uses the same lunar days and weekdays, with Mrigashira, Chitra, and Dhanishtha.
- `calculate_gajachchhaya_yoga(...)`: Krishna Trayodashi with the Sun in Hasta and the Moon in Magha. Krishna Amavasya with the Sun and the Moon both in Hasta. The Amavasya form cannot use Magha, because Magha and Hasta are about 40° apart and the new-moon Moon stays within 12° of the Sun.
- `calculate_maitreya_yoga(...)`: Tuesday only. Ashwini with Aries rising, or Anuradha with Scorpio rising. A window after midnight still belongs to the Tuesday panchang day.
- `calculate_anandadi_yoga` and `calculate_amritadi_yoga`: The nakshatra counted from the weekday lord.

---

## 11. Rashmi and Satyacharya

### 11.1 `astrology/rashmi/engine.py`
- **`calculate_rashmi_systems(planets, planetary_states)`:** One result per text. The texts are not added together and they are not multiplied into a single total.
- **Base rays:** Distance from deep debilitation, folded into 0–180°, divided by 180, times `MAX_RAYS`. Deep exaltation is the maximum. Deep debilitation is 0.
- **`parashara`:** That base, then the sign factor. Exaltation sign ×3. Moolatrikona ×2. Own sign is left as it is (the text's "times two, divided by two"). Intimate friend 4/3. Friend 6/5. Neutral unchanged. Enemy 1/2. Bitter enemy 2/5. The five-fold relation is `compound_relation` of the planet toward the lord of the occupied sign. The reading follows Parashara's bands from 5 rays through more than 50.
- **`mansagari`:** Trebled in the exaltation sign. Doubled in the planet's own sign, own dwadasamsa, or an intimate friend's sign. Plain debilitation keeps fifteen-sixteenths. Debilitated and retrograde is doubled, and that case is applied before the dwadasamsa doubling so a planet sitting in its debilitation sign is not reclassified by the varga.
- **`phaladeepika`:** A retrograde planet is in Shakta avastha and the base is multiplied by three. A direct planet keeps the base.
- **`uttara_kalamrita`:** A retrograde planet is given `MAX_RAYS` for that planet, the deep-exaltation strength. If it also occupies an enemy sign, `retrograde_in_enemy_sign` is true. Kalidasa does not publish a further fraction for that case.
- **`saravali`:** No ray total. A retrograde benefic intensifies favourable results. A retrograde malefic intensifies harsh results. Jupiter, Venus, and Mercury are the benefics. The Moon is a benefic only while waxing. Mars and Saturn are malefics.
- **`brihat_samhita`:** Records the name Rasmi Ketu and that it is an ashy-crested comet. No birth-chart number is produced.
- Chesta bala stays in `strengths/shadbala.py`. Combustion stays in `strengths/combustion.py`.

### 11.2 `astrology/satyacharya/engine.py`
- `determine_satyacharya_birth_star(planets, ascendant, shadbala_calc)`: Compares Moon shadbala with the lagna lord. The stronger one supplies the seed nakshatra. An exact tie uses the lagna.
- `calculate_rashmi(planets, ascendant, planetary_states)`: Calls `calculate_rashmi_systems`. `rays`, `total_rays`, and `interpretation` are the Parashara result. `systems` holds Parashara, Mansagari, Phaladeepika, Uttara Kalamrita, Saravali, and Brihat Samhita. The ray count does not use the ascendant.
- `calculate_satyacharya_longevity(...)`: Years of life, not rays. Longitude in minutes divided by 200. Exalted or retrograde triples the years. Own sign, own navamsa, own drekkana, or vargottama doubles them. The highest multiplier is kept. The figure is gross years, before harana.

---

## 12. Lal Kitab, Mundane, Marriage, and the Export

### 12.1 Lal Kitab (`astrology/lalkitab/`)
- `calculate_lk_chart(planets, asc_sign)`: House number of each planet from the Lal Kitab lagna. Aries is house 1 only when the lagna is Aries.
- `detect_artificial_planets(lk_positions)`: Masnui grahas from two planets in the same house, using `ARTIFICIAL_PLANETS`.
- `debts.py`: The nine rins and the remedy text from `LAL_KITAB_DEBT_REMEDIES`.
- The 35-year sequence is `LK_DASHA_SEQ`.

### 12.2 Mundane (`astrology/mundane/`)
- `samhita.py`: Country and weather combinations, with the separation of the two planets kept in full degrees.
- `sakuna.py`: Omen readings.
- `vastu.py`: Plot width, length, the nine-by-nine pada grid, brahmasthan, and marma points. Measures are the products themselves, not a trimmed decimal.

### 12.3 Marriage (`astrology/relationship/master_engine.py`)
- **Class `MasterMarriageEngine`:** One report that calls Parashari, Jaimini, nadi, Tajika, KP, prashna, the core classics, the additional classics, the named nadis, the sage texts, the medical reading, and the spatial reading. The eight-koota score comes from `AshtakootaEngine`.

### 12.4 Knowledge tables (`astrology/knowledge/`)
- `planets.py`, `signs.py`, `houses.py`, `nakshatras.py`: Long interpretive tables. They do not compute a longitude.

### 12.5 What `main.py` writes
Fourteen stages: ephemeris, yoga verification, divisional charts, panchanga, dashas, strengths, Jaimini, KP, Tajika, nadi, medical, Lal Kitab, transits, then the remaining classical reports. `exporters/json_exporter.py` holds `export_generic_data`. `exporters/__init__.py` re-exports that writer. Panchanga parity files are written by `generate_panchanga_parity_outputs`. `astrology/debug_set.py` intercepts a JSON dump while a write is being traced.

Rashmi is under `output/Satyacharya_Bhrigu/Satyacharya_Report.json` in `Planetary_Rays`. The top-level `rays` object is Parashara. `systems` holds Mansagari, Phaladeepika, Uttara Kalamrita, Saravali, and the Brihat Samhita comet note.

### 12.6 Jaimini, Tajika, KP, Nadi, and annual dasha files
- `jaimini/lagnas.py`: `calculate_all_jaimini_lagnas` plus hora, ghatika, vighati, bhava, pranapada, sree, indu, and varnada.
- `jaimini/longevity.py`: `calculate_brahma`, `calculate_maheshwara`, `calculate_rudra`, `calculate_jaimini_3pair_longevity`.
- `jaimini/strength.py`: `get_sign_strength_details`, `find_stronger_sign`.
- `jaimini/yogas.py`: The Jaimini yoga checks.
- `tajika/yogas.py`: `TajikaYogaEngine` for ithasala, easarpha, nakta, yamaya, manau, kamboola, gairi kamboola, and khallasara.
- `tajika/patyayini.py`: `calculate_patyayini_dasha`.
- `tajika/sahams.py`: The day and night saham formulae consumed by `calculate_sahams`.
- `kp/aspects.py`: KP aspect helpers used by the significator pass.
- `nadi/panchapakshi.py`: Yama length and the bird of the current yama.
- `nadi/timing.py`: Event timing from the nadi degree.
- `nadi_systems/core.py`: Shared degree-in-sign helper.
- `nadi_systems/non_sage_nadi.py`: The nadi set that is not attributed to a named sage.
- `dasha/mudda.py`: `calculate_mudda_dasha` for the annual chart.
- `dasha_transit_integration.py`: `DashaTransitIntegrationEngine` for activation, enhancement, and the Saravali transit directive.