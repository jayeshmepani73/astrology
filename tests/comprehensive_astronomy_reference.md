# Comprehensive Codebase Reference - Part 1: Astronomy

This section provides a complete, line-by-line, and entirely comprehensive breakdown of every Python file in the `astronomy` directory.

## File: `astronomy/__init__.py`
- **Purpose**: Marks the `astronomy` directory as a Python package.
- **Content**: Empty file.

---

## File: `astronomy/ephemeris.py`
- **Purpose**: Core wrapper for the JPL Moshier Ephemeris (`jme_compat`). Translates local birth coordinates and times into precise sidereal planetary matrices.
- **Imports**:
  - `from astronomy import jme_compat as swe`
  - `datetime`, `pytz`
  - Constants from `astrology.constants`: `PLANETS_LIST`, `SIDM_MAP`, `JME_PLANET_IDS as PLANETS`
  - Core utilities from `astrology.core`: `normalize`, `to_dms`

### Function: `to_jd_utc(birth)`
- **Parameters**: `birth` (dict containing year, month, day, hour, minute, second, timezone).
- **Line-by-line Logic**:
  1. Creates a naive `datetime` object (`local_dt`) from the `birth` dict.
  2. Creates a `pytz` timezone object from `birth["timezone"]`.
  3. Uses a `try-except` block to localize `local_dt` with `tz.localize(local_dt)`. Catches `ValueError` silently (likely to handle edge cases in timezone transitions).
  4. Converts `local_dt` to UTC using `.astimezone(pytz.UTC)`.
  5. Computes `hour_decimal` by adding `utc_dt.hour`, `utc_dt.minute / 60.0`, and `utc_dt.second / 3600.0`.
  6. Calls `swe.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour_decimal)` to get the Julian Day.
- **Returns**: A tuple `(Julian Day, 0)`.

### Function: `_set_ayanamsa(jd)`
- **Parameters**: `jd` (Julian Day).
- **Line-by-line Logic**:
  1. Dynamically imports `AYANAMSA` and `AYANAMSA_DEG` from `config` module.
  2. If `AYANAMSA_DEG` is not `None`, calls `swe.set_sid_mode(swe.SIDM_USER, jd, AYANAMSA_DEG)` to set a custom fixed ayanamsa offset and returns immediately.
  3. Otherwise, calls `swe.set_sid_mode` using the mapped value from `SIDM_MAP` based on `AYANAMSA.upper()`, defaulting to `swe.SIDM_LAHIRI`.

### Function: `get_planets(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Extracts Julian Day `jd` by calling `to_jd_utc(birth)`.
  2. Sets the appropriate Ayanamsa for the `jd` by calling `_set_ayanamsa(jd)`.
  3. Initializes an empty dictionary `out`.
  4. Sets `flags` to `swe.FLG_SWIEPH | swe.FLG_SIDEREAL`.
  5. Iterates through the imported `PLANETS` dictionary (name `p`, id `pid`).
  6. For each planet, calls `swe.calc_ut(jd, pid, flags)` to get coordinate results `res`.
  7. Stores the normalized primary longitude (`res[0]`) in `out[p]`.
  8. Computes `Ketu`'s longitude as exactly 180 degrees opposite to `Rahu` (`out["Rahu"] + 180`), normalizes it, and adds it to `out`.
- **Returns**: Dictionary mapping planet names to their normalized sidereal longitudes.

### Function: `get_full_orbital_data(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Gets Julian Day and sets Ayanamsa.
  2. Initializes three dictionaries: `longs`, `lats`, `speeds`.
  3. Defines ephemeris flags `swe.FLG_SWIEPH | swe.FLG_SIDEREAL`.
  4. Iterates over standard `PLANETS`.
  5. Extracts longitude `res[0]`, latitude `res[1]`, and speed `res[3]` from `swe.calc_ut`.
  6. Normalizes the longitude and stores them in respective dictionaries.
  7. Explicitly handles `Ketu`: Longitude is `Rahu + 180` (normalized). Latitude is `-lats["Rahu"]` (exact opposite mirror). Speed is `speeds["Rahu"]` (nodes move together).
- **Returns**: Tuple of dictionaries `(longs, lats, speeds)`.

### Function: `get_ascendant(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Computes Julian Day and sets Ayanamsa.
  2. Queries current exact ayanamsa offset using `swe.get_ayanamsa_ut(jd)`.
  3. Generates house cusps and angles by calling `swe.houses(jd, birth["latitude"], birth["longitude"])`.
  4. Extracts the tropical Ascendant from `ascmc[0]`.
  5. Normalizes and subtracts the `ayanamsa` to return the sidereal Ascendant.
- **Returns**: Float representing normalized sidereal ascendant degree.

### Function: `get_julian_day(birth)`
- **Returns**: The Julian Day component from `to_jd_utc(birth)`.

### Function: `get_ayanamsa(jd)`
- **Returns**: Sets the sidereal mode then returns the exact ayanamsa degree via `swe.get_ayanamsa_ut(jd)`.

### Function: `calculate_planets(dt, lat, lon)`
- **Parameters**: `dt` (datetime), `lat` (float), `lon` (float).
- **Line-by-line Logic**:
  1. Directly synthesizes Julian Day `jd` from the python `datetime` object (`dt`).
  2. Sets Ayanamsa.
  3. Initializes `out` dictionary.
  4. Uses standard flags `swe.FLG_SWIEPH | swe.FLG_SIDEREAL`.
  5. Computes normalized longitudes for all standard planets using `swe.calc_ut`.
  6. Calculates `Ketu`'s longitude as `Rahu + 180`.
- **Returns**: Dictionary of planet longitudes.

### Function: `calculate_houses(dt, lat, lon)`
- **Parameters**: `dt` (datetime), `lat` (float), `lon` (float).
- **Line-by-line Logic**:
  1. Generates Julian Day from `dt`.
  2. Sets Ayanamsa.
  3. Retrieves `ayan` offset.
  4. Calculates tropical house `cusps` and `ascmc` arrays via `swe.houses`.
  5. Iterates through both arrays, subtracting the `ayan` offset and normalizing each to convert to sidereal.
- **Returns**: Tuple of two arrays `([sidereal house cusps], [sidereal angles])`.

---

## File: `astronomy/retro_combust.py`
- **Purpose**: Identifies classical Vedic planetary states: Retrograde (Vakri), Stationary pausing, and Combustion (Astangata).
- **Imports**: `from astronomy import jme_compat as swe`, `normalize`, `COMBUSTION_ORBS`, `COMBUSTION_ORBS_RETRO`, `JME_PLANET_IDS`.
- **Global Objects**:
  - `PLANET_IDS`: A filtered dict of `JME_PLANET_IDS` explicitly omitting the 'Sun' because combustion is measured relative to the Sun.

### Function: `minimal_angular_separation(a, b)`
- **Parameters**: `a`, `b` (longitude degrees).
- **Line-by-line Logic**:
  1. Normalizes both `a` and `b`.
  2. Calculates the absolute difference `d = abs(normalize(a) - normalize(b))`.
  3. Returns the minimum of `d` and `360.0 - d`.
- **Returns**: Float (shortest arc between two points, capped at 180 degrees).

### Function: `compute_retrograde_and_combust(jd_ut, use_nodes='mean', station_tol=1e-6, flags=None)`
- **Parameters**: 
  - `jd_ut`: Julian Day float.
  - `use_nodes`: String ('mean' or 'true').
  - `station_tol`: Float threshold for determining stationary speed.
  - `flags`: Ephemeris flags.
- **Line-by-line Logic**:
  1. Defaults `flags` to `swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED`.
  2. Initializes empty `out` dict.
  3. Computes the Sun's position and normalizes its longitude into `sun_lon`.
  4. Iterates through `PLANET_IDS`.
  5. Computes current planet's array `xx`. Extracts `lon = normalize(xx[0])` and `speed = xx[3]`.
  6. **Retrograde Check**:
     - `Moon`: Always `False`.
     - `Rahu`: If `use_nodes` is 'mean', forces `True`. Else evaluates `speed < 0.0`.
     - Others: `True` if `speed < 0.0`.
  7. **Stationary Check**: `is_stationary = abs(speed) <= station_tol`.
  8. **Combustion Check**:
     - Calculates separation `sep` from `sun_lon`.
     - Selects orb from `COMBUST_ORBS`.
     - Overrides orb with `COMBUST_ORBS_RETRO` if planet `is_retro`.
     - *Classical Outer Planet Exception*: If planet is 'Mars', 'Jupiter', or 'Saturn' AND is retrograde, forces `is_combust = False` and sets a specific explanatory note.
     - Otherwise, `is_combust` is `True` if `sep <= orb`. Sets explanatory note showing orb math.
  9. **Ketu Logic**:
     - Triggers when processing 'Rahu'.
     - Calculates `ketu_lon` (`lon + 180`), `ketu_sep` from Sun.
     - Forces `ketu_is_combust` to `False` (nodes are shadow planets).
     - Inverts speed (`-speed`).
     - Appends Ketu's block to `out`.
  10. Appends the current planet's block to `out`.
- **Returns**: A complex nested dictionary mapping planet names to their physical states.

---

## File: `astronomy/sun_times.py`
- **Purpose**: Geographical and temporal local atmospheric calculations using the `astral` topological database. Used for day/night evaluations.
- **Imports**: `datetime`, `pytz`, `Observer`, `sun` from `astral`.

### Function: `get_sunrise_sunset(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Generates `pytz.timezone` from `birth["timezone"]`.
  2. Constructs an astral `Observer` object using birth `latitude` and `longitude`.
  3. Creates a `datetime.date` native object from birth year, month, day.
  4. Calls `astral.sun.sun(observer, date=date, tzinfo=tz)` to retrieve daily timings.
  5. Returns the `sunrise` and `sunset` standard Python `datetime` matrices.

### Function: `get_birth_datetime(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Instantiates `pytz.timezone`.
  2. Uses `tz.localize` on a `datetime.datetime` object constructed entirely from the `birth` dict components.
- **Returns**: Localized timezone-aware datetime object.

### Function: `is_day_birth(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Calls `get_sunrise_sunset`.
  2. Calls `get_birth_datetime`.
  3. Evaluates and returns whether the birth datetime is greater than or equal to `sunrise` AND strictly less than `sunset`.
- **Returns**: Boolean.

### Function: `get_interval_and_start(birth)`
- **Parameters**: `birth` (dict).
- **Line-by-line Logic**:
  1. Fetches `sunrise`, `sunset`, and `birth_dt`.
  2. Evaluates if it is a day birth.
     - **If Day**: `interval` is the total seconds between `sunset` and `sunrise`. `start` is set to `sunrise`.
     - **If Night**: Creates an `Observer` again. Computes the date for the `next_day` by adding `datetime.timedelta(days=1)`. Calls `sun()` on `next_day` to find `next_sunrise`. `interval` is total seconds between `next_sunrise` and `sunset`. `start` is set to `sunset`.
- **Returns**: Tuple `(interval_float, start_datetime, is_day_bool)`.
