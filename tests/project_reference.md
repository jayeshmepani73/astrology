# Vedic Astrology Codebase Reference

This document contains an exhaustively detailed, strictly comprehensive, line-by-line breakdown of every Python file, class, method, function, variable, and logical block in the entire `astronomy` and `astrology` directories.

---

## 1. Astronomy Module (`astronomy/`)
The `astronomy` module handles fundamental astronomical interactions, acting as the primary bridge to the JPL Moshier Ephemeris (`jme_compat`) for planetary positions and `astral` for geographical sun timings.

### 1.1 `astronomy/__init__.py`
- **File Size:** 0 bytes
- **Description:** Empty initialization file ensuring Python treats the directory as a package.

### 1.2 `astronomy/ephemeris.py`
- **Purpose:** Core wrapper for JPL Moshier Ephemeris (`jme_compat`). Translates local birth coordinates and times into precise sidereal planetary matrices.
- **Imports:** 
  - Third-party: `from astronomy import jme_compat as swe`, `datetime`, `pytz`.
  - Internal Constants: `PLANETS_LIST`, `SIDM_MAP`, `JME_PLANET_IDS` (aliased as `PLANETS`).
  - Internal Core: `normalize`, `to_dms`.
- **Functions:**
  - `to_jd_utc(birth)`:
    - **Logic:** Takes a `birth` dict containing `year`, `month`, `day`, `hour`, `minute`, `second`, and `timezone`. Constructs a naive `datetime` object. Uses `pytz.timezone(birth["timezone"])` to localize it. Converts to `pytz.UTC`. Computes decimal hours (`hour + minute/60 + second/3600`).
    - **Returns:** Tuple of `(Julian Day in UTC via swe.julday, 0)`.
  - `_set_ayanamsa(jd)`:
    - **Logic:** Dynamically configures the JPL Moshier Ephemeris Ayanamsa (zodiacal tracking offset). Reads `AYANAMSA` and `AYANAMSA_DEG` from `config`. If a custom fixed `AYANAMSA_DEG` is supplied, forces `swe.set_sid_mode(swe.SIDM_USER, jd, AYANAMSA_DEG)`. Otherwise, maps the text value of `AYANAMSA` using `SIDM_MAP` (defaulting to Lahiri: `swe.SIDM_LAHIRI`).
  - `get_planets(birth)`:
    - **Logic:** Computes sidereal longitudes for all standard planets. Calculates Julian Day via `to_jd_utc`. Sets the ayanamsa via `_set_ayanamsa`. Prepares standard compatibility flags: `swe.FLG_SWIEPH | swe.FLG_SIDEREAL`. Iterates over `PLANETS.items()`. Calls `swe.calc_ut` to retrieve coordinates for each planet ID. Normalizes the resulting primary longitude (`res[0]`). Explicitly computes the longitude of "Ketu" by adding exactly 180 degrees to the longitude of "Rahu" and normalizing.
    - **Returns:** A hashmap of planet string keys mapped to their normalized float longitudes.
  - `get_full_orbital_data(birth)`:
    - **Logic:** A heavily expanded version of `get_planets` needed for advanced phenomenon like Graha Yuddha (Planetary War). Retrieves Julian Day and sets Ayanamsa. Uses the same ephemeris flags. Fetches and saves the full results matrix. 
    - **Storage Matrix:** `longs` (longitude, `res[0]`), `lats` (latitude, `res[1]`), `speeds` (velocity in deg/day, `res[3]`).
    - **Node Handling:** Computes Ketu explicitly. Longitude = Rahu + 180. Latitude = Negative of Rahu's latitude (exact opposite). Speed = Identical to Rahu's speed magnitude and direction.
    - **Returns:** Three identical-keyed dictionaries `(longs, lats, speeds)`.
  - `get_ascendant(birth)`:
    - **Logic:** Calculates the sidereal Ascendant. Secures Julian Day and configures Ayanamsa. Explicitly queries the current Ayanamsa degree offset via `swe.get_ayanamsa_ut(jd)`. Generates house cusps and angles calling `swe.houses(jd, birth["latitude"], birth["longitude"])`. The ascendant is the first angle in the `ascmc` array. 
    - **Returns:** The normalized ascendant degree (`ascmc[0] - ayanamsa`). Note: `swe.houses` returns tropical ascendants, requiring manual subtraction of the sidereal ayanamsa.
  - `get_julian_day(birth)`: 
    - **Logic:** Convenience wrapper to just return the Julian Day via `to_jd_utc`.
  - `get_ayanamsa(jd)`:
    - **Logic:** Convenience wrapper to configure the ayanamsa mode, then retrieve and return the exact offset degree offset manually.
  - `calculate_planets(dt, lat, lon)`:
    - **Logic:** A structural overload designed for Generic or System triggers (like Lal Kitab Varshphal) which pass Python `datetime` objects instead of a standard `birth` dictionary. Directly synthesizes a Julian Day. Configures Ayanamsa. Computes positional longitudes of the 9 Grahas. Appends calculated Ketu.
    - **Returns:** normalized planet longitudes dict.
  - `calculate_houses(dt, lat, lon)`:
    - **Logic:** An overloaded sibling to `calculate_planets` tailored for generating 12 houses and angles using Python native `datetime` objects.
    - **Returns:** Tuple of arrays: `([12 house cusps sidereal], [10 fundamental axes sidereal])`. Note: Manually iterates and applies sidereal subtraction to the tropical `swe.houses` matrices.

### 1.3 `astronomy/retro_combust.py`
- **Purpose:** Identifies intricate states of planetary movement including Retrograde (Vakri), Stationary pausing, and Combustion (Astangata / Burning).
- **Dependencies:** `jme_compat`, `normalize` (from `astronomy.ephemeris`), internal constants `COMBUSTION_ORBS`, `COMBUSTION_ORBS_RETRO`, `JME_PLANET_IDS`.
- **Global Objects:**
  - `PLANET_IDS`: A filtered planetary dictionary explicitly excluding the 'Sun', as combustion tests the relationship *against* the Sun.
- **Functions:**
  - `minimal_angular_separation(a, b)`:
    - **Logic:** Derives the shortest geodesic arc separating two points on a 360-degree circle. Computes exact absolute difference, and returns the minimum between the raw difference and `360.0 - difference`. Caps output at a strict 180-degree scale.
  - `compute_retrograde_and_combust(jd_ut, use_nodes='mean', station_tol=1e-6, flags=None)`:
    - **Purpose:** Core analytical loop measuring daily velocity and exact separation against the Sun.
    - **Configuration:** Flags default to `swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED`.
    - **Sun Matrix:** Identifies tracking target by querying `swe.SUN` and normalizing the result to `sun_lon`.
    - **Iteration Logic:** Loops through every planet in `PLANET_IDS`. Collects generic position `xx[0]` and daily travel speed `xx[3]`.
    - **Retrograde Detection (`is_retrograde`):** 
      - The 'Moon' is explicitly forced to `False` (never retrograde). 
      - 'Rahu' check respects the `use_nodes` parameter: if `'mean'`, locked to `True` (mean nodes always move backwards). If `'true'`, evaluates mathematically if `speed < 0.0` (true nodes can sometimes be stationary or slightly direct).
      - All other planets: `True` if `speed < 0.0`.
    - **Stationary Detection (`is_stationary`):** `True` if the absolute speed is less than or equal to `station_tol` (defaults to `1e-6`).
    - **Combustion Detection (`is_combust`):** 
      - Computes distance from the Sun utilizing `minimal_angular_separation(lon, sun_lon)`.
      - Identifies the correct Orb radius from `COMBUSTION_ORBS`. Overrides this orb via `COMBUSTION_ORBS_RETRO` if the planet is currently evaluated as `is_retro`.
      - **Classical Exception implementation:** Enforces the strict rule that the Outer Planets (`Mars`, `Jupiter`, `Saturn`) cannot be considered combust when traversing retrogradely. Manually bypasses to `is_combust = False` and logs a note explaining the bypass if these conditions are met.
      - Standard Application: Marks `True` if the angular separation is strictly `<= orb`. Generates human-readable algebraic explanation to attach to the `notes` property.
    - **Ketu Implementation:** Computes 'Ketu' separately by extracting Rahu's data. Normalizes `lon + 180.0`. Inverts the speed (`-speed`). Locks `is_combust` to `False` (Nodes are shadow planets and classically immune to light burning).
    - **Returns:** A composite mapping structured as string `Planet Name` -> dictionary payload with keys: `lon`, `speed_deg_per_day`, `is_retrograde`, `is_stationary`, `is_combust`, `separation_from_sun`, `orb_used`, `notes`.

### 1.4 `astronomy/sun_times.py`
- **Purpose:** Solves highly precise geographic and temporal local atmospheric interactions relying heavily on the external `astral` topological database. Critical for Day/Night evaluations within astrological modules.
- **Imports:** `datetime`, `pytz`, `Observer` and `sun` from `astral`.
- **Functions:**
  - `get_sunrise_sunset(birth)`:
    - **Logic:** Extracts mapping. Prepares a `pytz` timezone object map. Constructs an astral `Observer` utilizing native physical coordinates (`latitude` and `longitude`). Compiles a Python `datetime.date` native map using year, month, and day components. Feeds the observer, date, and tzinfo into `astral.sun.sun`.
    - **Returns:** Extracted tuple of timezone-aware `sunrise` and `sunset` standard Python `datetime` matrices.
  - `get_birth_datetime(birth)`:
    - **Logic:** Converts the dictionary configuration strictly into a `pytz` timezone-aware localized `datetime.datetime` map. 
  - `is_day_birth(birth)`:
    - **Logic:** Synthesizes `get_sunrise_sunset` and `get_birth_datetime`. Evaluates if the exact birth coordinate sits concurrently equal to or after `sunrise`, but strictly before `sunset`.
    - **Returns:** Boolean.
  - `get_interval_and_start(birth)`:
    - **Purpose:** Extracts exactly the temporal length map of the applicable Day or Night hemisphere that the native was birthed into. Essential for computing Hora (Hour) increments, Kala, and Choghadiya calculations.
    - **Logic:** Collects sunrise, sunset, and birth datetime mapping. 
      - **Evaluating Day:** If diurnal (`is_day_birth`), calculating length is purely `(sunset - sunrise).total_seconds()`. Start time resolves precisely to `sunrise`.
      - **Evaluating Night:** If nocturnal, the local interval overlaps past midnight into the *subsequent sunrise*. Generates `next_day` map by adding `datetime.timedelta(days=1)` to the primary date. Reinvokes `astral.sun.sun` targeting the newly shifted `next_day` value to derive `next_sunrise`. Time interval is accurately measured via `(next_sunrise - sunset).total_seconds()`. Start time evaluates exactly to actual `sunset`.
    - **Returns:** A tuple of three discrete components `(interval_seconds, start_datetime, is_day_bool)`.


## 2. Astrology Core & Utils
The `astrology` module holds the bulk of the computational logic and interpretative rules for Vedic astrology.

### 2.1 `astrology/__init__.py`
- **File Size:** 0 bytes
- **Description:** Empty initialization file ensuring Python treats the directory as a package.

### 2.2 `astrology/core.py`
- **Purpose:** Foundational and hyper-optimized mathematical helper functions.
- **Functions:**
  - `normalize(x)`: Normalizes any given angle `x` modulo 360 to keep it within a circle.
  - `get_angular_distance(a, b)`: Calculates the shortest angle between two points on a 360-degree circle (0 to 180 degrees).
  - `get_sign(lon)`: Returns the Zodiac sign index (0-11) for any given longitude by integer-dividing by 30.
  - `get_sign_lon(lon)`: Returns the absolute degrees elapsed within the current sign (0-30 degrees) via modulo 30.
  - `get_house_num_from_lagna(sign_idx, asc_sign_idx)`: Convenience wrapper delegating to `count_signs` to determine the house placement (1-12) of a sign relative to the ascendant sign.
  - `count_signs(target_sign, start_sign, forward=True)`: Calculates inclusive distance between two signs (1-12). Can handle reverse counting.
  - `get_time_diff_minutes_precise(target_dt, reference_dt)`: Returns the time difference between two `datetime` objects in exact fractional minutes. Wraps properly around the 24-hour limit using 86400 seconds.
  - `r9(x)`: Universal standardization helper casting input to float and rounding to precisely 9 decimal places.
  - `to_dms(deg)`: Converts raw decimal degrees to a human-readable Degrees, Minutes, Seconds string (e.g. `14° 5' 20"`).

### 2.3 `astrology/constants.py`
- **Purpose:** Ultimate centralized repository for all constants, classifications, structural dictionaries, and orbital physics values.
- **Basic Lists & Sets:**
  - `ZODIAC_SIGNS`: Names of 12 signs (Aries to Pisces).
  - `ODD_SIGNS` (0, 2, 4, 6, 8, 10), `EVEN_SIGNS` (1, 3, 5, 7, 9, 11).
  - `MOVABLE_SIGNS` (0, 3, 6, 9), `FIXED_SIGNS` (1, 4, 7, 10), `DUAL_SIGNS` (2, 5, 8, 11).
  - `PLANETS_LIST`: Base list of 9 Grahas.
  - `NAKSHATRA_LORDS`: Repeating pattern of 9 planetary lords for 27 nakshatras in Vimshottari order (Ketu to Mercury).
  - `NAKSHATRAS_28`: 28-nakshatra model including 'Abhijit', used in Chakras.
  - `SBC_VOWELS` (NE: A, SE: I, SW: U, NW: E), `SBC_CONSONANTS` (Directional mappings): Character mappings for Narapatijayacharya Sarvatobhadra Chakra Grids.
  - `SIGN_LORDS`: Sign indices mapped to owning planets.
- **Planetary Attributes:**
  - `NATURAL_BENEFICS` (Jup, Ven, Moon, Mer), `NATURAL_MALEFICS` (Sun, Mar, Sat, Rahu, Ketu).
  - `PLANETARY_RAYS`: Numeric Kalas assigned to planets (Sun: 30, Moon: 16, Mars: 6, Mercury: 8, Jupiter: 10, Venus: 12, Saturn: 1).
  - `COMBUSTION_ORBS`: Moon: 12.0, Mars: 17.0, Mer: 14.0, Jup: 11.0, Ven: 10.0, Sat: 15.0.
  - `COMBUSTION_ORBS_RETRO`: Mer: 12.0, Ven: 8.0.
- **Dignities & Relationships:**
  - `EXALTATION_SIGNS`, `DEBILITATION_SIGNS`: Exact numerical sign indexes for each planet (e.g., Sun exalted in 0/Aries, Rahu in 2/Gemini).
  - `MOOLATRIKONA_RANGES`: Highly granular tuple logic `(Sign Index, Start Deg, End Deg)` (e.g., Sun: (4, 0, 20), Moon: (1, 3, 30)).
  - `ASPECT_RULES`: Special Parashari visual aspects for Mars (4, 7, 8), Jupiter (5, 7, 9), Saturn (3, 7, 10). Nodes also mapped to 5, 7, 9.
  - `PARASHARA_RELATIONSHIPS`: Strict Naisargika Maitri (natural friendship) mapping (friends, neutrals, enemies) matrix for the 7 classical planets.
  - `NODE_RELATIONSHIPS`: Independent consensus mapping for Rahu/Ketu (Garga/Jaimini/Nadi).
  - `JAIMINI_RASHI_ASPECTS`: Dictionary mapping index to array of index aspects according to strict Jaimini sign-aspect rules (Movable aspects Fixed except adjacent, etc.).
- **Dasha & Nakshatra Meta:** 
  - `NAKSHATRA_NAMES` / `NAKSHATRAS`, `VIMSHOTTARI_ORDER`, `DASHA_YEARS`.
- **Sign & House Groupings:**
  - Arrays for `KENDRA` (1, 4, 7, 10), `TRIKONA` (1, 5, 9), `PANAPARA`, `APOKLIMA`, `DUSTHANA` (6, 8, 12), `UPACHAYA` (3, 6, 10, 11), `TRISHADAYA` (3, 6, 11), `MARAKA` (2, 7).
- **Upagrahas (Sub-planets):**
  - `MANDI_GHATI_DAY`, `MANDI_GHATI_NIGHT`: Ghatis for Mandi calculating derived from day of the week.
  - `RAHU_KETU_DIGNITIES_BPHS`: Complex fallback specific dignity dictionary for Nodes (Exaltation, Moolatrikona, Own, Alt-Own).
- **Astronomical:**
  - `SIDM_MAP`: Preconfigured Ayanamsas (Lahiri, KP, Raman, Fagan).
  - `JME_PLANET_IDS`: JME body ID values mapped.
- **Shadbala Logic Vectors (BPHS):**
  - `NAISARGIKA_BALA_VALUES`: Pre-calculated 9-decimal literal Virupa values (Sun: 60.0 to Sat/Rahu: 8.57).
  - `MINIMUM_SHADBALA_REQUIREMENTS`: Virupa targets (Sun: 390 to Sat: 300).
  - `DIG_BALA_ANGLES`: The exact geometric degree (0, 90, 180, 270) where each planet finds maximum directional strength.
  - `STHANA_BALA_POINTS`: Positional geometric scale (Moolatrikona: 45 to Enemy: 4).
  - `MEAN_DAILY_MOTION`: Degree/day float constants for comparison (Moon: 13.17, Sun: 0.985).
- **Advanced Divisional / Tajika Rules:**
  - `D60_DEITIES`: 60 deities mapped (Ghora to Chandrarekha).
  - `DAY_TRI_RASHI_LORDS`, `NIGHT_TRI_RASHI_LORDS`: Matrices tracking Tri-Rashi lords by element (Fire: Sun/Jup, Earth: Ven/Moon, Air: Sat/Mer, Water: Ven/Mars).
  - `HADDA_TERMS`: Persian boundary system defined exact to degree blocks for each sign.
  - `TAJIKA_ASPECTS`: Aspect definitions (Friendly: 3, 5, 9, 11; Hostile: 1, 4, 7, 10).
  - `SAHAMS`: Dictionary of 50 Arabic Parts formulas (e.g., Punya, Vidya, Yashas) with Day/Night variations.
  - `TAJIKA_DEEPTAMSHA`: Planetary orbs (Sun: 15, Moon: 12, Mars: 8, etc.).
  - `TAJIKA_SPEED_ORDER`: Mo > Me > Ve > Su > Ma > Ju > Sa.
- **Vimshopaka Bala (BPHS):**
  - `VARGA_VISWA_POINTS`: Dignity points (Own: 20 to Debilitated: 5).
  - `VIMSHOPAKA_WEIGHTS`: Weightage schemes for Shadvarga, Saptavarga, Dashavarga, and Shodashavarga.
- **Conditional Dasha Constants:**
  - Orders and years for `ASHTOTTARI` (108), `SHODASHOTTARI` (116), `DWISAPTATI` (72), `DWADASHOTTARI` (112), `SHAT_TRIMSHAT` (36), `PANCHOTTARI` (105), `SHATABDIKA` (100), `CHATURASHITI` (84).
- **Avkahada & Panchanga Data:**
  - `TITHI_NAMES` (30), `YOGA_NAMES` (27), `VARA_NAMES` (7), `RITU_NAMES` (6), `HINDU_MONTHS` (12), `SAMVATSARA_NAMES` (60).
  - `NAKSHATRA_ATTRS`: Gana, Yoni, Nadi, Symbol for 27 stars.
  - `NAKSHATRA_SOUNDS`: 4 Padas for 27 stars.
  - `VARNA_MAPPING`, `VASHYA_MAPPING`, `TATVA_MAPPING`, `PAYA_NAKSHATRA_MAPPING`.
- **Ghatak Chakra & Mrityu Bhaga:**
  - `GHATAK_TABLE`: Bad Month, Tithi, Day, etc., for each Moon sign.
  - `MRITYU_BHAGA_TABLE`: Fatal degrees for Lagna and 9 planets in each sign.
  - `PUSHKARA_BHAGA_SIGNS`, `PUSHKARA_NAVAMSA_PARTS`.
- **Numerology:**
  - `CHALDEAN_CHARMAP`, `PYTHAGOREAN_CHARMAP`.
  - `VEDIC_NUMEROLOGY_RELATIONSHIPS`: Friends/Neutral/Enemy numbers for 1-9.
- **Lal Kitab Constants:**
  - `ARTIFICIAL_PLANETS` (Masnui Grah), `HOUSE_SIGNIFICATORS_LK`, `LK_DASHA_SEQ`.
  - `LAL_KITAB_DEBT_REMEDIES`: Descriptions for Pitra Rin, Matru Rin, etc.
- **Nadi Constants:**
  - `NADI_AMSA_NAMES`: 150 names for 1/150th divisions.
  - `SAGE_NADI_LIST`, `NON_SAGE_NADI_LIST`.
- **Medical & Gemology:**
  - `GEMSTONES`, `UPARATNAS`, `METAL_MAPPING`, `ANTAGONISTIC_GEMS`, `WEARING_RITUALS`.
  - `PLANET_DOSHAS`, `KALA_PURUSHA` (Body parts), `SAPTA_DHATUS` (Tissues), `PLANETARY_PATHOLOGIES`, `HOUSE_HEALTH_SIGNIFICATIONS`.
- **Muhurta & Prashna:**
  - `CHANDRABALA_HOUSES`, `NAVATARA_NAMES`.
  - `PRASHNA_HOUSE_MEANINGS`, `PRASHNA_TIMING_DOSHAS`, `MOOK_PRASHNA_RULES`, `DIRECTIONAL_SIGNIFICATORS`.
  - `RASHI_NATURE`, `DIRECTIONAL_OMENS`, `COMMODITY_RULES`, `BHUKAMPA_MANDALAS`, `KURMA_CHAKRA_MAPPINGS`.

### 2.4 `astrology/utils.py`
- **Purpose:** Mid-level logic orchestration layer. Applies rules from `constants.py` utilizing the math from `core.py`.
- **Functions:**
  - `get_planetary_relationship(planet, target_planet, system="parashara")`:
    - **Logic:** Queries `PARASHARA_RELATIONSHIPS` to determine how the `planet` views the `target_planet`.
    - **Returns:** String 'friend', 'neutral', 'enemy', or `None`.
  - `get_node_sign_quality_bphs(node, sign_idx, use_some_sages=False)`:
    - **Logic:** Checks if the node (Rahu/Ketu) is in its Exaltation, Moolatrikona, Own, or Debilitated sign according to `RAHU_KETU_DIGNITIES_BPHS`.
    - **Returns:** String description of dignity.
  - `is_enemy_sign(planet, sign_idx, text="BPHS")`:
    - **Logic:** Determines if the lord of `sign_idx` is an enemy of `planet`. Implements Host-Centric logic (does the guest planet view the host sign-lord as an enemy?).
    - **Returns:** Boolean.
  - `is_enemy_house(house_num)`:
    - **Logic:** Checks if the house is a Dusthana (6, 8, 12).
    - **Returns:** Boolean.
  - `check_yoga_condition(planet, sign_idx, house_num, text="BPHS")`:
    - **Logic:** Composite check ensuring a planet is NOT in an enemy sign or enemy house.
    - **Returns:** Boolean (True if condition is favorable).
  - `get_sign_relationship_for_planet(planet, sign_idx, system="parashara")`:
    - **Logic:** Combines sign ownership check with `get_planetary_relationship` between the sign lord and the planet.
    - **Returns:** String 'own', 'friend', 'neutral', or 'enemy'.
  - `check_kendra`, `check_trikona`, `check_panapara`, `check_apoklima`, `check_dusthana`, `check_upachaya`, `check_trishadaya`, `check_maraka`:
    - **Logic:** Simple membership checks against house category lists in `constants.py`.
    - **Returns:** Boolean.
  - `check_badhaka(house_num, lagna_sign_idx)`:
    - **Logic:** Identifies the Badhaka (Obstruction) house based on Lagna modality: 11th for Movable, 9th for Fixed, 7th for Dual.
    - **Returns:** Boolean.
  - `check_chara_rashi`, `check_sthira_rashi`, `check_dwiswabhava_rashi`:
    - **Logic:** Membership checks for sign modality.
    - **Returns:** Boolean.
  - `check_purushartha(house_num)`:
    - **Logic:** Maps house to Dharma (1,5,9), Artha (2,6,10), Kama (3,7,11), or Moksha (4,8,12).
    - **Returns:** String.
  - `get_sign_lord(sign_idx)`:
    - **Logic:** Direct lookup in `SIGN_LORDS`.
    - **Returns:** Planet name.
  - `get_nakshatra(lon)`:
    - **Logic:** Divides longitude by 13.333... to find the 0-26 index.
    - **Returns:** Integer index.
  - `get_nakshatra_lord(lon)`:
    - **Logic:** Retrieves the planetary lord from `NAKSHATRA_LORDS` based on nakshatra index.
    - **Returns:** Planet name.
  - `get_dispositor(planet_name, planets, system="parashari")`:
    - **Logic:** 
      - `parashari`: Returns the Sign Lord.
      - `nadi`: Returns the Nakshatra Lord.
      - `jaimini`: Resolves co-lordship for Scorpio (Mars/Ketu) and Aquarius (Saturn/Rahu) by comparing occupancy count and sign degrees.
    - **Returns:** Planet name.
  - `get_planet_dignity(planet, lon, is_retro=False)`:
    - **Logic:** Hierarchical check: 1. Retrograde -> Exalted (Phaladeepika rule), 2. Exaltation Sign, 3. Debilitation Sign, 4. Moolatrikona Range, 5. Own Sign, 6. Relationship.
    - **Returns:** String 'Exalted', 'Moolatrikona', 'Own', 'Debilitated', 'Friend', 'Enemy', or 'Neutral'.
  - `is_conjunct(planet1, planet2, planets, orb_deg=None, strict=False)`:
    - **Logic:** Checks if planets are in the same sign (default) or within a specified `orb_deg`. If `strict`, uses 8 degrees.
    - **Returns:** Boolean.
  - `get_planet_in_house(house_num, asc_sign, planets)`:
    - **Logic:** Identifies which planets are located in the sign corresponding to the 1-based `house_num` relative to `asc_sign`.
    - **Returns:** List of planet names.
  - `get_moolatrikona_status(planet_name, lon)`:
    - **Logic:** Verifies if the planet's longitude falls within the specific degree range of its Moolatrikona sign.
    - **Returns:** Boolean.
  - `get_functional_nature(planet_name, asc_sign_idx)`:
    - **Logic:** Look up the planet's role (Benefic/Malefic/Neutral) for the given Lagna in `BPHS_FUNCTIONAL_NATURE`.
    - **Returns:** String.
  - `get_dispositor_chain(start_planet, planets, system="parashari")`:
    - **Logic:** Graph traversal following dispositors until an Own sign (Final), a loop (Parivartana/Loop), or a broken link is found.
    - **Returns:** Dictionary with `type`, `chain`, `final_lord`, and `loop_planets`.
  - `get_house_lord(house_num, asc_sign)`:
    - **Logic:** Finds the sign lord of the sign at `house_num` from `asc_sign`.
    - **Returns:** Planet name.
  - `get_rashi_aspects(sign_idx)`:
    - **Logic:** Retrieves Jaimini sign aspects from `JAIMINI_RASHI_ASPECTS`.
    - **Returns:** List of sign indices.
  - `is_vargottama(planet_name, d1_planets, d9_planets)`:
    - **Logic:** Compares sign index of the planet in D1 and D9.
    - **Returns:** Boolean.
  - `check_nadi_trine_connection(planet1, planet2, planets)`:
    - **Logic:** Checks if planets are in signs of the same element (trine connection).
    - **Returns:** Boolean.
  - `check_nadi_opposition(planet1, planet2, planets)`:
    - **Logic:** Checks if planets are 180 degrees apart (7th house axis).
    - **Returns:** Boolean.
  - `get_tajika_aspect(lon1, lon2)`:
    - **Logic:** Categorizes the distance between signs as 'Friendly', 'Hostile', or 'Neutral' according to Tajika rules.
    - **Returns:** String aspect type.
  - `check_tajika_orb(p1_name, p1_lon, p2_name, p2_lon)`:
    - **Logic:** Checks if the shortest distance is within the average Deeptamsha of the two planets.
    - **Returns:** Tuple (Boolean, float diff).
  - `get_faster_planet(p1, p2)`:
    - **Logic:** Compares planets against `TAJIKA_SPEED_ORDER`.
    - **Returns:** Faster planet name.
  - `check_ithasala(p1, p2, planets_lon)`:
    - **Logic:** Checks for Application (Faster planet has lower degree in sign than Slower planet, and within orb).
    - **Returns:** Tuple (Boolean, String aspect).
  - `check_eshapha(p1, p2, planets_lon)`:
    - **Logic:** Checks for Separation (Faster planet has higher degree in sign than Slower planet, and within orb).
    - **Returns:** Tuple (Boolean, String aspect).

### 2.5 `astrology/astronomy/surya_siddhanta.py`
- **Purpose:** A standalone, fully-functional implementation of the ancient `Surya Siddhanta` and `Vedanga Jyotisha` manual astronomical calculations for deriving coordinates completely independently from modern JPL Moshier Ephemeris tools, exact to 9 decimal places.
- **Class `SuryaSiddhantaEngine`:** Handles complex Vedic epicycles and iterative geometry without external numerical dependencies.
  - **Constants:** Native matrices mapping 4,320,000 Earth year periods (`REVOLUTIONS_MAHAYUGA`), 3102 BCE epoch apogees (`MANDOCCA`), Sine lookup table `JYA_TABLE`, Epicycle perimeters `MANDA_PARIDHI` and `SHIGHRA_PARIDHI`.
  - `__init__()`: Initializes the Kali Yuga JD Epoch.
  - `_get_jya(angle_deg)`: A linear interpolation function reconstructing the ancient Sine function spanning 0-3438 based on a 24-step reference array.
  - `calculate_ahargana(jd_utc)`: Computes civil days elapsed since start of Kali Yuga relative to the Ujjain meridian.
  - `calculate_mean_longitude(planet, ahargana)`: Standard planetary position relative strictly to days passed vs. revolution constants.
  - `_interpolate_paridhi(...)`: Morphing epicycle mathematical limits scaling dynamically based on orbital true anomaly quadrant (Using Jya values).
  - `_manda_equation(...)`: Derives the Equation of Center correction factor in degrees representing orbital elliptical eccentricity (Manda Phala).
  - `_shighra_equation(...)`: Extremely complex epicyclic calculation using Bhujajya, Kotijya, computing Equation of Conjunction (Shighra Phala) modeling geocentric optical lag.
  - `calculate_true_longitude(planet, ahargana)`: Assembles the entire process mimicking modern spashta graha operations: Iterates Base Mean -> Shighra 1 (Half) -> Manda 1 (Half) -> Manda 2 (Full) -> Shighra 2 (Full) for all 5 visual planets. Exact classical trigonometric replication. Sun and Moon only require a single Manda correction.
- **Class `VedangaJyotishaEngine`:** Models the exact local 5-Year Yuga tracking calendar established by Sage Lagadha.
  - **Constants:** 5-year cyclical definitions for Civil Days, Synodic Months, Nakshatra occurrences (`SOLAR_YEARS_PER_YUGA`, etc.).
  - `calculate_yuga_status(ahargana)`: Returns exact Samvatsara, Parivatsara sequence position.
  - `calculate_tithi(ahargana)`: Computes ongoing Tithi out of 30, Moon Phase (Shukla/Krishna). Highly advanced fractions trigger `is_kshaya_tithi` (missing days) and `is_adhika_masa` (intercalary inserted months).
  - `calculate_nakshatra(ahargana)`: Tracks lunar passing through 27 sectors based on exact fractional ratios relative to civil days remaining in the 5-year cycle.
  - `generate_full_report(ahargana)`: Master assembly of the ancient structural data points.
- **Function `generate_ancient_ephemeris(date_utc)`:** Main execution hook converting arbitrary Python datetimes into a massive nested JSON structural dictionary populated strictly via these ancient algorithms without JPL Moshier Ephemeris.

## 3. Horoscope Generation & Predictive Points
The `astrology/horoscope` subsystem manages the compilation of high-level astrological concepts including divisional charts, geometric aspects, specific mathematical points (Sahams, Upagrahas), and general predictive rule implementations.

### 3.1 `astrology/horoscope/horoscope.py`
- **Purpose:** Compiles high-level predictive texts, classical groupings, Numerology logic, and Prasna (Horary) routines.
- **Functions:**
  - `calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada)`:
    - **Logic:** Generates foundational attributes including Varna, Vashya, Yoni, Gana, Nadi, Tatva, Paya. Includes precise Capricorn split logic where 0-15 degrees is Chatushpad and 15-30 is Jalchar. Determines Yunja based on nakshatra range.
    - **Returns:** Dictionary of attributes (Varna, Vashya, Yoni, Gana, Nadi, Symbol, Name_Alphabet, Tatva, Yunja, Paya).
  - `get_paya(idx, method="nakshatra")`:
    - **Logic:** Determines the classical Gold, Silver, Copper, or Iron paya. `nakshatra` method uses `PAYA_NAKSHATRA_MAPPING`; `house` method uses a fixed 1,6,11 (Gold), 2,5,9 (Silver), 3,7,10 (Copper), 4,8,12 (Iron) mapping.
    - **Returns:** String (e.g., "Gold").
  - `get_ghatak_details(moon_sig)`:
    - **Logic:** Extracts inauspicious dates/elements (Ghatak) for a given moon sign from `GHATAK_TABLE`. Dynamically calculates 'Bad_Planets' by identifying functional malefics for the moon sign.
    - **Returns:** Dictionary of Ghatak attributes.
  - `get_favourable_points(lagna_sig, moon_sig, name_str="User", birth_date=None)`:
    - **Logic:** Generates highly detailed profiles computing Life Stone, Lucky Stone, and Benefic Stone. Incorporates advanced Sankhya Sastra (Vedic Numerology) utilizing Chaldean and Pythagorean mappings against planetary friendship grids if `birth_date` is provided. Identifies Lucky Days, Friendly Signs, and Good Planets based on Lagna.
    - **Returns:** Dictionary containing Numerology, Gemstones, and Astrological_Points.
  - `get_panchanga_predictions(panchanga_data)`:
    - **Logic:** Classical predictive text rules modeled on Jataka Bharanam / Phaladeepika assessing birth Tithi, Vara, Nakshatra, Yoga, and Karana.
    - **Returns:** Dictionary of predictions for each limb.
  - `generate_ashtamangala_number(pile1, pile2, pile3)`:
    - **Logic:** Complex Prasna mathematics utilizing 108 cowries divided into 3 piles. Identifies remainders mod 8 (using 8 if 0) for each pile to form a 3-digit number representing Past, Present, and Future.
    - **Returns:** Dictionary with the number, breakdown of auspiciousness (Odd=Good, Even=Bad), and overall verdict.
  - `calculate_navamsa_prasna_degree(number)`:
    - **Logic:** Accurately converts chosen horary numbers (1-108) into specific 3.33-degree Navamsa divisions spanning the Zodiac. Formula: `(number - 1) * (30/9)`.
    - **Returns:** Float (starting longitude of the chosen Navamsa).

### 3.2 `astrology/horoscope/points.py`
- **Purpose:** Mathematical derivations of various esoteric Lagnas, Upagrahas (sub-planets), and sophisticated Chakras.
- **Lagnas & Special Ascendants:**
  - `hora_lagna`, `ghati_lagna`, `vighati_lagna`, `bhava_lagna`, `sree_lagna`, `indu_lagna`, `varnada_lagna`: Fully implements all mathematically derived Jaimini and Parashari alternate ascendants.
  - `compute_pranapada()`: Models the rapidly shifting degree point mapping to individual breaths via Sunrise or Natal Sun.
- **Upagrahas:**
  - `compute_all_upagrahas()`: Executes classical logic for 11 invisible/mathematical nodes. Divides Day/Night spans into exact 1/8th increments and traces day-lords to define Gulika, Mrityu, Yama Ghantaka, etc.
- **Bhrigu Bindu & Sphutas:**
  - `calculate_bhrigu_bindu()`: Highly precise formulation aligning with core BNN rules measuring the exact midpoint of the forward lunar arc originating from Rahu.
  - `calculate_sphutas()`: Calculates sensitive fertility metrics including TriSphuta, ChatusSphuta, Beeja/Kshetra Sphuta.
- **Advanced Dignities:**
  - `check_mrityu_bhaga()`: Validates planetary coordinates against an array of known dangerous degrees (<1 degree orb).
  - `check_pushkara_status()`: Validates auspicious placement tracking Pushkara Bhagas and Element-based Pushkara Navamsas.
- **Complex Chakras / Yantras:**
  - `get_28_nakshatra()`: Alters coordinate mappings to integrate the 'Abhijit' span for Chakras utilizing 28 Nakshatras.
  - `calculate_sarvatobhadra_chakra()`: Maps coordinates into SBC. Features mapping models for Forward, Hind, and Across Vedhas.
  - `calculate_kota_chakra()`: Evaluates 'Durga' fortress zones (Stambha, Madhya, Prakaara, Bahya) mapping Transiting planets against the Janma Nakshatra and defines Ingress/Egress tracking danger levels.
  - `generate_navagraha_yantra()`: Programmatically crafts functional 3x3 Bhadra Ganita magic squares producing invariant row/column sums targeting specific planets (e.g. 15 for Sun, 33 for Saturn).

### 3.3 `astrology/horoscope/aspects.py`
- **Purpose:** Engine responsible for evaluating "Drishti" (Aspects / Sight) rules connecting planets or signs.
- **Functions:**
  - `get_graha_drishti_houses()`, `get_aspects_to_house()`, `get_aspects_to_planet()`: Evaluates Parashari Sight lines. Includes the default 7th aspect alongside specialized asymmetrical bounds applied to Mars, Jupiter, and Saturn.
  - `has_mutual_aspect()`, `check_aspect_by_planet()`: Direct boolean evaluation hooks for quick logical checks.
  - `get_rashi_aspects()`: Employs strict Jaimini geometry identifying optical sightlines between whole signs based on Modality classifications.
  - `calculate_western_aspects()`: Processes geometric relationships using strict numerical orbs implementing Konas/Kendras using traditional western angles (Conjunction, Sextile, Square, Trine, Opposition).

### 3.4 `astrology/horoscope/divisional.py`
- **Purpose:** Master harmonic framework capable of parsing exact ecliptic longitude into over 25 unique Varga (Divisional) formats.
- **Divisional Implementations:**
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
- **Dispatch Mechanism:** `DISPATCH` dictionary maps `n` to functions; `divisional(lon, n)` is the primary entry point.

### 3.5 `astrology/horoscope/bhava_chalit.py`
- **Purpose:** Implements the intricate Sripati (Porphyry) house system and computes structural Bhava strength (Bhava Bala).
- **Functions:**
  - `bhava_chalit_cusps()`: Employs JPL Moshier Ephemeris outputs to calculate exact Bhava Sandhis (boundaries) and Midpoints. 
  - `get_house_planet_mapping()`: Geometrically assigns planetary longitudes to Sripati houses.
  - `calculate_bhava_bala()`: Calculates a percentage strength map based linearly on distance between a planet and the Bhava's midpoint.
  - `calculate_bhava_dig_bala()`: Computes directional strength referencing specific signs (Keeta, Chatushpada, Nara, Jalachara) according to B.V. Raman definitions.
  - `calculate_bhava_drishti_bala()`: Models classical Drishti values dynamically via exact geometric sight-curves incorporating Visesha Drishti additions for Mars, Jupiter, and Saturn.
  - `calculate_bhava_bala_breakdown()`: Composes the final Shadbala-compatible aggregate Bhava Bala out of Bhavadhipati, Dig, and Drishti balas.

### 3.6 `astrology/horoscope/relationships.py`
- **Purpose:** Centralized logic governing fluid planetary affinities.
- **Functions:**
  - `permanent_relation()`: Evaluates static Naisargika (natural) relationships.
  - `temporary_relation()`: Evaluates dynamic Tatkalika (temporary) relationships analyzing planets positioned in houses 2, 3, 4, 10, 11, 12 from one another.
  - `compound_relation()`: Synthesizes both vectors into the 5-tiered Panchadha Maitri scale (Great Friend, Friend, Neutral, Enemy, Great Enemy).

### 3.7 `astrology/horoscope/varga_deities.py`
- **Purpose:** Orchestrates mapping longitudes to complex cycles of divine hierarchies across the 16 primary Divisional charts (Shodashavargas).
- **Functions:**
  - `get_varga_deity()`, `calculate_all_varga_deities()`: Employs intricate counting rules (Direct, Reverse, Displacement by Elements/Modality) to isolate precise subdivisions spanning Hora to Shashtyamsa identifying ruling deities (e.g., Brahma, Vishnu, Shiva matrices; Digpalas; 60 Shashtyamsa deities).

### 3.8 `astrology/horoscope/vastu_math.py`
- **Purpose:** Implements Ayadi Shadvarga, 6 modulus-based architectural harmony formulas from Manasara and Mayamata.
- **Functions:** Computes Aaya (Income), Vyaya (Expenditure), Yoni (Energy Flow), Rksha (Nakshatra), Vara (Weekday), and Amsha (Quality) using strict mathematical fractional thresholds. Tests if Aaya > Vyaya for a master compliance verdict.

## Phase 4: Strengths & Knowledge Base

### 4.1 Planetary Strengths (`astrology/strengths/shadbala.py`)
- **Purpose:** Epic implementation (800+ lines) of BPHS Chapter 27 Shadbala.
- **Class `ShadbalaCalculator`:** 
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
- **Class `VimshopakaCalculator`:**
  - `get_vimsopaka_breakdown(scheme)`: Calculates weightage-based dignity points across 16 vargas (Shodashavarga).
- **Function `calculate_ishta_kashta_phala()`:** Derives the "Desired" and "Inauspicious" fruit of planets based on Uchcha and Cheshta balas.

## Phase 5: Dashas, Tajika & Yogas

### 5.1 Dasha Systems (`astrology/dasha/engine.py`)
- **Purpose:** Comprehensive module implementing all major Parashari and Jaimini Dasha systems.
- **Functions:**
  - `generate_vimsottari_sequence(birth_data, depth)`:
    - **Logic:** Calculates balance based on Moon's nakshatra position. Generates 120-year cycle.
    - **Returns:** Nested list of periods with start/end dates.
  - `generate_yogini_sequence(birth_data, depth)`:
    - **Logic:** 36-year cycle based on `(Nakshatra Index + 3) % 8`.
    - **Returns:** Nested list of periods.
  - `get_chara_dasha_sequence(birth_data, depth)`:
    - **Logic:** Jaimini Rashi dasha. Direction based on Lagna (Odd/Even). Years calculated by counting from sign to lord (resolving Sc/Aq dual lords).
    - **Returns:** Timeline of Rashi periods.
  - `calculate_kaala_chakra_dasha(moon_lon)`:
    - **Logic:** Maps Moon to 9-sign sequences (Savya/Apsavya). Detects Gatis (Atichara, Mandagati, etc.) and Deha/Jeeva signs.
    - **Returns:** Dictionary with sequence and specific KCD metrics.
  - `calculate_narayana_dasha(asc_sign, planets)`:
    - **Logic:** Progression from Lagna or 7th house (whichever is stronger). Years based on lord's distance.
    - **Returns:** List of Rashi periods with start/end ages.
  - `check_condition_dashas(birth_data, planets, ...)`:
    - **Logic:** Checks applicability for Shodashottari, Dwisaptati, Dwadashottari, and Shat-Trimshat based on Paksha, Hora, and Lagna.
    - **Returns:** Applicability report.
  - `calculate_ashtottari_dasha()`, `calculate_shodashottari_dasha()`, etc.: Dedicated generators for all 8 conditional dasha systems.

### 5.2 Tajika Systems (Varshphal) (`astrology/tajika/engine.py`)
- **Purpose:** Core Varshphal engine for annual predictions.
- **Functions:**
  - `calculate_panchavargiya_bala(planets, asc_lon)`:
    - **Logic:** Computes 5-fold strength: Kshetra (Sign), Uchcha (Exaltation), Hadda (Bounds), Drekkana, and Navamsa.
    - **Returns:** Dictionary of scores and classification (Weak to Extraordinary).
  - `calculate_varshpravesh(birth_data, target_year)`:
    - **Logic:** Performs a high-precision binary search for the exact moment the Sun returns to its natal sidereal longitude.
    - **Returns:** Resulting datetime and completed age.
  - `calculate_sahams(planets, asc_lon, is_day)`:
    - **Logic:** Calculates all 50 Sahams (Arabic Parts) using `(A - B) + C` logic with Day/Night variations.
    - **Returns:** Dictionary of name -> longitude.
  - `determine_year_lord(varsha_data, natal_asc_lord, muntha_sign)`:
    - **Logic:** Evaluates 5 candidates (Munthesh, Janma Lagnesh, Varsha Lagnesh, TriRashi Lord, Pati) based on Panchavargiya strength and aspect to Varsha Lagna.
    - **Returns:** The winning Year Lord.
  - `calculate_harsha_bala(planets, asc_lon, is_day)`:
    - **Logic:** 4-fold strength based on House placement, Swavarga, Day/Night chart type, and Gender sign match.
    - **Returns:** Scores out of 4 for each planet.
  - `calculate_tajika_yogas(planets)`:
    - **Logic:** Detects applying (Ithasala) and separating (Easarpha) relationships based on planetary speed and Deeptamsha orbs.

### 5.3 Classic Yogas (`astrology/yogas/engine.py`)
- **Purpose:** Massive execution engine for hundreds of Jyotish Yogas.
- **Class `YogaVerifier`:**
  - `verify_chart(...)`:
    - **Logic:** Master entry point. Calculates necessary divisional charts (D2 to D60), Arudhas, and Jaimini Karakas. Iterates through a yoga database and executes specific check functions.
    - **Returns:** List of active yogas with descriptions and strength analysis.
  - **Yoga Categories Detected:**
    - **Pancha Mahapurusha:** Ruchaka, Bhadra, Hamsa, Malavya, Sasa.
    - **Nabhasa Yogas:** Akriti (Gada, Shakata, etc.), Dala (Mala, Sarpa), Sankhya (Gola to Veena), Ashraya.
    - **Lunar Yogas:** Sunapha, Anapha, Durudhara, Kemadruma, Adhi Yoga.
    - **Solar Yogas:** Vesi, Vasi, Ubhayachari.
    - **Rajayogas:** Parashari (1/4/7/10 + 1/5/9 combos), Vipareeta Rajayoga (6/8/12 lords), Jaimini Rajayogas.
    - **Dhana/Daridra:** Wealth and poverty combinations.
    - **Special Collections:** Phaladeepika, Lomasa Samhita, Garga Hora, and Nadi-specific yogas.

## Phase 6: Jaimini Astrology & KP System

### 6.1 Jaimini System (`astrology/jaimini/engine.py`)
- **Purpose:** Computes core Jaimini metrics and significators.
- **Functions:**
  - `chara_karakas(planets, scheme)`:
    - **Logic:** Ranks 7 or 8 planets by degree (0-30) within their signs. Rahu's degree is inverted (30 - deg).
    - **Returns:** Dictionary mapping Atmakaraka (highest) to Darakaraka (lowest).
  - `sthira_karakas(planets)`:
    - **Logic:** Identifies fixed significators (Father, Mother, etc.) by comparing strength (dignity + degree) of contenders (e.g., Sun vs Venus for Father).
    - **Returns:** Dictionary of fixed karakas.
  - `calculate_arudha(house_num, asc_lon, planets)`:
    - **Logic:** Finds the Arudha Pada (reflection) of a house. Formula: `Sign_of_Lord + Distance_from_House_to_Lord`. Includes BPHS exceptions for 1st and 7th house reflections.
    - **Returns:** Longitude of the Arudha Pada.
  - `calculate_argala(house_planet_map, sign_idx)`:
    - **Logic:** Determines planetary intervention (Argala) and obstruction (Virodhargala) from houses 2, 4, 11 (Primary) and 5 (Secondary). Handles Ketu's reverse counting.
    - **Returns:** Dictionary of active Argalas and net strength.
  - `get_karakamsha_info(planets, d9_planets)`:
    - **Logic:** Locates the Atmakaraka's sign in the Navamsa chart (Swamsha) and maps it back to the Rashi chart (Karakamsha).
    - **Returns:** Info on Swamsha and Karakamsha signs.

### 6.2 KP System (Krishnamurti Paddhati) (`astrology/kp/engine.py`)
- **Purpose:** Core algorithms for sub-lord precision and significator mapping.
- **Functions:**
  - `kp_sub_and_sublord(lon_deg)`:
    - **Logic:** Divides nakshatras into 9 sub-lords and sub-sub-lords proportional to Vimshottari dasha years.
    - **Returns:** Dictionary with Nakshatra, Star Lord, Sub Lord, and Sub-Sub Lord.
  - `calculate_all_kp_significators(planets, cusps, h_map)`:
    - **Logic:** Maps Level A (Star Lord of occupants), B (Occupants), C (Star Lord of owners), and D (Owners) significators for all 12 houses.
    - **Returns:** Dictionary of 4-level significators per house.
  - `calculate_kp_ruling_planets(planets, ascendant, ...)`:
    - **Logic:** Identifies the 5 primary Ruling Planets (Asc Star, Asc Sign, Moon Star, Moon Sign, Day Lord) and checks if Rahu/Ketu act as agents for them.
    - **Returns:** Structured report of RPs and Node agents.
  - `calculate_kp_horary_chart(seed, ...)`:
    - **Logic:** Translates a 1-249 seed number into a specific starting longitude for the Ascendant using Balachandran's KP Ayanamsa formula.
    - **Returns:** Generated chart with KP-specific planetary positions.

## Phase 7: Nadi Systems & Bhrigu

### 7.1 Nadi Core & Timings (`astrology/nadi/engine.py`)
- **Purpose:** Basic Nadi progressions and D150 slicing.
- **Functions:**
  - `calculate_nadi_progression(name, natal_lon, age)`:
    - **Logic:** Progresses Jupiter (30 deg/year) and Saturn (12 deg/year) through the zodiac.
    - **Returns:** Progressed longitude.
  - `calculate_d150_nadiamsa(lon)`:
    - **Logic:** Divides each sign into 150 arcs of 12 minutes (0.2 degrees). Logic varies for Movable (1..150), Fixed (150..1), and Dual signs.
    - **Returns:** Nadi Amsa number (1-150).
- **Class `BhriguTransitEngine`:**
  - `analyze()`: Compares transit planets to natal planets, identifying BNN-style links (1-5-9, 1-7, and adjacent signs).

### 7.2 Specific Sage Nadis (`astrology/nadi_systems/sage_nadi.py`)
- **Purpose:** Implementations of traditional Rishi Nadi logic.
- **Methods in `SageNadi`:**
  - `calculate_agastya_nadi()`: Focuses on the "Sub-Lord" (mathematical subdivision of nakshatra) as the primary influencer.
  - `calculate_bhrigu_nadi()`: Identifies static combinations (Yogas) like Dharma-Karma (Jup+Sat) in natal trines.
  - `calculate_dhruva_nadi()`: Unique system using Sayana (Tropical) positions and conjunctions with fixed stars (Regulus, Spica, etc.).
  - `calculate_kaushika_nadi()`: Analyzes "Karmic Blocks" based on planets in the 12th house (expenditure/loss) from specific Karakas.

### 7.3 Bhrigu System (`astrology/bhrigu/engine.py`)
- **Purpose:** Combinatorial logic and BCP progression.
- **Functions:**
  - `get_bhrigu_permutation_keys(planets, ascendant)`:
    - **Logic:** Generates unique string keys representing the entire chart (e.g., "Sun1-Moon4...") used to index Bhrigu Samhita readings.
    - **Returns:** Full and 7-planet house/sign keys.
  - `calculate_bhrigu_chakra_paddhati(asc_sign_idx, age)`:
    - **Logic:** Steps the "active house" by 1 every year (Age 0=1st house, Age 1=2nd house...).
    - **Returns:** Active house and sign for the current year.
## 8. Medical & Divination Systems (`astrology/medical/` & `astrology/divination/`)

This batch covers medical astrology techniques, longevity, Ayurveda, and horary divination (Prashna).

### 8.1 Medical Astrology (`astrology/medical/`)
- **`death_prediction.py`:**
  - **Class `DeathPredictionEngine`:**
    - `calculate_maraka_hierarchy()`:
      - **Logic:** Identifies Maraka lords (2nd and 7th) and occupants. Applies Saturn special rule (Saturn conjoined/aspected by a Marakesh becomes a killer). Checks Rahu/Ketu in Maraka houses (1, 7, 8, 12).
      - **Returns:** Detailed list of Maraka planets and status.
    - `calculate_badhaka_sthana()`:
      - **Logic:** Identifies the Badhaka (Obstruction) house and its lord based on Lagna modality (11th for Movable, 9th for Fixed, 7th for Dual).
      - **Returns:** Badhaka house, sign, lord, and occupants.
    - `calculate_64th_navamsha()` and `calculate_22nd_drekkana()`:
      - **Logic:** Calculates the lord of the 4th house from Moon/Lagna in D9 (64th Navamsa) and the lord of the 8th house in D3 (22nd Drekkana). These are critical "Khara" points for timing crises.
      - **Returns:** Lords and exact activation degrees.
    - `synthesize_final_prediction()`:
      - **Logic:** Converges Dasha activation (Maraka/Trisadaya), Longevity exhaustion (Ayurdaya), and Transit triggers (Saturn/Rahu over Khara points) to rank potential death windows.
      - **Returns:** Ranked list of windows with score and confidence.
- **`longevity.py`:**
  - `calculate_pindayu()`:
    - **Logic:** Sums years contributed by planets based on distance from deep exaltation. Applies reductions (Haranas) for combustion (halve), enemy sign (1/3), and visible half placement (Chakrapatha).
    - **Returns:** Total years and individual contributions.
  - `calculate_amsayu()`:
    - **Logic:** Base years = Navamsas passed. Applies multipliers (x3 for Exalted/Retrograde, x2 for Own/Vargottama) and standard reductions.
    - **Returns:** Total years.
  - `calculate_nisargayu()`:
    - **Logic:** Moon-based longevity using natural years (Sun: 20, Moon: 1, Mars: 2, etc.) interpolated from exaltation points.
- **`ayurveda.py`:**
  - `calculate_ayurvedic_profile()`:
    - **Logic:** Determines dominant Dosha (Vata/Pitta/Kapha) from Lagna Lord, Moon Lord, and strongest planet. Maps planets in Dusthana houses (6, 8, 12) to Kala Purusha body parts and Sapta Dhatu (tissues).
    - **Returns:** Comprehensive health profile with vulnerabilities and pathological susceptibilities.

### 8.2 Divination Systems (`astrology/divination/`)
- **`prashna.py`:**
  - `calculate_arudha_rashi(number)`:
    - **Logic:** Maps a question number (1-108) to a zodiac sign (number mod 12).
    - **Returns:** Arudha sign and its nature (Chara/Sthira/Dual).
  - `calculate_chhatra_rashi(lagna)`:
    - **Logic:** Finds the "Umbrella" sign (7th from Prashna Lagna) which provides protection.
  - `calculate_prashna_analysis(...)`:
    - **Logic:** Multi-system scoring: Arudha sign, Directional Significator, Mook Prashna (breath state), and Lagna strength (benefics in Kendras).
    - **Returns:** Final verdict (Strongly Favorable to Unfavorable) with reasons.
- **`numerology.py`:**
  - `katapayadi_encode(text)`:
    - **Logic:** Implements the Sanskrit alphanumeric cipher where Ka=1, Kha=2, etc. (Gatividhi logic).
    - **Returns:** Encoded integer value.
- **`anka_yantra.py`:**
  - **Class `AnkaYantraEngine`:**
    - `generate_odd_magic_square(n)`:
      - **Logic:** Siamese/Staircase method for (2k+1) squares.
    - `generate_doubly_even_magic_square(n)`:
      - **Logic:** Narayana's exchange method for 4k squares.
    - `generate_planetary_yantra(planet)`:
      - **Logic:** Selects correct magic square size and constant for the planet (e.g., Saturn=3x3, sum 33).

## 9. Panchanga, Mundane & Remaining Systems (`astrology/panchanga/`, `astrology/mundane/`, `astrology/ashtakavarga/`, `astrology/doshas/`, `astrology/lalkitab/`, `astrology/satyacharya/`)

This final batch covers classical timekeeping, global events, and specialized regional/sage systems.

### 9.1 Panchanga & Muhurta (`astrology/panchanga/`)
- **`panchanga.py`:**
  - `calculate_tithi()`, `calculate_yoga()`, `calculate_vara()`:
    - **Logic:** Tithi = `(Moon-Sun)/12`. Yoga = `(Moon+Sun)/13.33`. Vara = Weekday adjusted for Sunrise.
    - **Returns:** Index, Name, and Paksha (for Tithi).
  - `calculate_panchaka_rahita()`:
    - **Logic:** `(Tithi + Vara + Nakshatra + Lagna) % 9`. Remainder 1, 2, 4, 6, 7 are specific Doshas.
    - **Returns:** Verdict and Dosha name.
  - `calculate_kunda_lagna()`:
    - **Logic:** `(Asc * 81) % 360`. Used for birth time rectification.
- **`muhurta.py`:**
  - `calculate_hora()`:
    - **Logic:** Divides Day/Night into 12 unequal parts. Sequence: Su, Ve, Me, Mo, Sa, Ju, Ma starting from Vara lord.
    - **Returns:** Current ruler and duration.
  - `calculate_chogadiya()`:
    - **Logic:** 8 divisions of day/night. Sequence based on Vara lord.
    - **Returns:** Name (Amrit, Shubh, etc.) and auspiciousness.
  - `calculate_tarabala()` and `calculate_chandrabala()`:
    - **Logic:** Count Nakshatras/Signs from birth Moon. Checks against favorable sets (e.g., Taras 2,4,6,8,9).
- **`muhurta_chintamani.py`:**
  - **Class `AshtakootaEngine`:**
    - `calculate_ashtakoota(bride_nak, groom_nak)`:
      - **Logic:** Computes 8 factors: Varna(1), Vashya(2), Tara(3), Yoni(4), Maitri(5), Gana(6), Bhakoot(7), Nadi(8).
      - **Returns:** Total score out of 36 and Nadi/Bhakoot dosha status.
- **`dharma_sindhu.py`:**
  - **Class `KalaNirnayaEngine`:**
    - `determine_viddha_tithi()`:
      - **Logic:** Resolves whether a Tithi overlapping sunrise is pure (Shuddha) or pierced (Viddha) by the previous one.
    - `determine_ekadashi()`:
      - **Logic:** Implements Vaishnava (Arunodaya check) vs Smarta rules for fasting days.
- **`sankranti.py`:**
  - `calculate_sankranti_phala()`:
    - **Logic:** Analyzes the moment of Sun's ingress into Capricorn. Maps 15 characteristics (Clothes, Weapon, etc.) based on Vara and Karana.

### 9.2 Mundane & Samhita (`astrology/mundane/`)
- **`samhita.py`:**
  - `calculate_advanced_eclipse_severity()`:
    - **Logic:** Evaluates eclipse sign and malefic aspects (Saturn/Mars squares/conjunctions).
  - `calculate_precise_graha_yuddha()`:
    - **Logic:** Identifies "Planetary War" (<1 deg). Venus is always victor; otherwise, higher latitude wins.
  - `calculate_kurma_chakra_analysis()`:
    - **Logic:** Maps transit planets to geographical directions (Global/National) via their Nakshatras.
  - `calculate_bhukampa_refined()`:
    - **Logic:** Earthquake risk based on Moon mandala and planets in Earth/Air signs.

### 9.3 Ashtakavarga (`astrology/ashtakavarga/engine.py`)
- **Core Engine:**
  - `calculate_bav(planet)`:
    - **Logic:** Maps bindu contributions from 8 sources (7 planets + Asc) based on BPHS tables.
    - **Returns:** Points (0-8) for each of the 12 signs.
  - `calculate_shodhya_pinda()`:
    - **Logic:** 1. Trikona Shodhana (triad reduction), 2. Ekadhipatya Shodhana (dual-lordship reduction), 3. Rashi Pinda (sign multipliers), 4. Graha Pinda (planet multipliers).
    - **Returns:** Final Shodhya Pinda score.

### 9.4 Doshas & Lal Kitab (`astrology/doshas/` & `astrology/lalkitab/`)
- **`doshas/engine.py`:**
  - `check_kaalsarp()`: Detects if all planets are between Rahu/Ketu.
  - `check_mangal_dosha()`: 3-way check (Lagna, Moon, Venus) with common exceptions (Own sign, Exalted).
- **`lalkitab/engine.py`:**
  - `calculate_lk_chart()`: Realigns houses assuming Aries is always the 1st sign.
  - `detect_artificial_planets()`: Identifies "Masnui Grah" (e.g., Sun + Mercury = Artificial Venus).
  - `check_sleeping_planets_and_houses()`: Implements unique Lal Kitab vacancy and aspect rules.

### 9.5 Satyacharya (`astrology/satyacharya/engine.py`)
- **Core Engine:**
  - `determine_satyacharya_birth_star()`:
    - **Logic:** Compares Shadbala of Moon vs Lagna Lord. The stronger one defines the seed Nakshatra for Dasha.
  - `calculate_rashmi()`:
    - **Logic:** Calculates Planetary Rays (0 to Max) based on distance from deep debilitation. Multiplies by 2 for Retrograde; 0 for Combust.
  - `calculate_satyacharya_longevity()`:
    - **Logic:** Formula: `Longitude in Minutes / 200`. Multipliers: x3 for Exalted/Retro, x2 for Vargottama/Own-Sign.
