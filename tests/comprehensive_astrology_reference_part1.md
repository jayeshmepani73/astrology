# Comprehensive Codebase Reference - Part 2: Astrology Core & Utils

This section provides a complete, line-by-line breakdown of the foundational utility files in the `astrology` directory.

## File: `astrology/__init__.py`
- **Purpose**: Marks the `astrology` directory as a Python package.
- **Content**: Empty file.

---

## File: `astrology/core.py`
- **Purpose**: Foundational mathematical helper functions utilized universally across the entire system.
- **Imports**: `math`.

### Function: `normalize(x)`
- **Parameters**: `x` (number representing an angle).
- **Line-by-line Logic**: Returns `x % 360`, mathematically constraining any boundless degree float strictly to a circle mapping.
- **Returns**: Float `0 <= val < 360`.

### Function: `get_angular_distance(a, b)`
- **Parameters**: `a`, `b` (number representing angles).
- **Line-by-line Logic**:
  1. Computes absolute difference `diff = abs(a - b)`.
  2. If `diff > 180`, it re-calculates `diff = 360 - diff` to ensure it returns the *shortest* interior arc distance on the circle.
- **Returns**: Float `0 <= val <= 180`.

### Function: `get_sign(lon)`
- **Parameters**: `lon` (longitude in degrees).
- **Line-by-line Logic**: 
  1. Divides the longitude by 30 to get the absolute sign index.
  2. Casts to integer.
  3. Modulos by 12 to ensure it maps to `0-11` (Aries to Pisces).
- **Returns**: Integer `0 <= index <= 11`.

### Function: `get_sign_lon(lon)`
- **Parameters**: `lon` (longitude).
- **Line-by-line Logic**: Calculates `lon % 30`.
- **Returns**: Float representing exact degrees traversed *within* the current specific 30-degree sign block.

### Function: `get_house_num_from_lagna(sign_idx, asc_sign_idx)`
- **Parameters**: `sign_idx`, `asc_sign_idx` (integers 0-11).
- **Line-by-line Logic**: Immediately proxies to `count_signs(sign_idx, asc_sign_idx)`.
- **Returns**: Integer (1-12) representing the geometric whole-sign house position.

### Function: `count_signs(target_sign: int, start_sign: int, forward: bool = True)`
- **Parameters**: `target_sign`, `start_sign`, `forward` boolean.
- **Line-by-line Logic**:
  1. Evaluates `forward`.
  2. If True, executes inclusive forward geometric count: `((target_sign - start_sign) % 12) + 1`.
  3. If False, executes inclusive reverse geometric count: `((start_sign - target_sign) % 12) + 1`.
- **Returns**: Integer distance (1-12).

### Function: `get_time_diff_minutes_precise(target_dt, reference_dt)`
- **Parameters**: `target_dt`, `reference_dt` (datetime objects).
- **Line-by-line Logic**:
  1. Calls `.total_seconds()` on the difference `(target_dt - reference_dt)`.
  2. If negative (signaling wraparound midnight/previous day context), manually adds `86400.0` seconds to shift forward to a valid positive interval.
  3. Divides total valid seconds by `60.0`.
- **Returns**: Float (exact minutes passed).

### Function: `r9(x)`
- **Parameters**: `x` (number).
- **Line-by-line Logic**: Casts input to `float`, then runs Python's built in `round(..., 9)` to lock floating-point precision to exactly 9 decimal places. This stabilizes mathematical drift across systems.
- **Returns**: Float.

### Function: `to_dms(deg)`
- **Parameters**: `deg` (decimal degrees).
- **Line-by-line Logic**:
  1. Extracts pure integer Degree: `d = int(deg)`.
  2. Computes pure integer Minute: `m = int((deg - d) * 60)`.
  3. Computes fractional Second: `s = round((deg - d - m / 60) * 3600, 2)`.
  4. Returns an f-string formatted precisely as `d° m' s"`.
- **Returns**: String representation.

---

## File: `astrology/utils.py`
- **Purpose**: Mid-level logic orchestration layer. It applies static planetary rule tables imported from `constants.py` using positional math from `core.py`.
- **Imports**: 
  - `core.py` functions: `normalize`, `get_sign`, `get_house_num_from_lagna`, `get_degree_in_sign`.
  - Massive list of dictionaries and arrays directly extracted from `astrology.constants`.

### Function: `get_planetary_relationship(planet, target_planet, system="parashara")`
- **Logic**: 
  1. Checks if `system` strictly matches "parashara".
  2. Pulls relationship dictionary for `planet` from `PARASHARA_RELATIONSHIPS`.
  3. Checks `friends` list -> returns `"friend"`.
  4. Checks `neutrals` list -> returns `"neutral"`.
  5. Checks `enemies` list -> returns `"enemy"`.
  6. Otherwise returns `None`.

### Function: `get_node_sign_quality_bphs(node, sign_idx, use_some_sages=False)`
- **Logic**:
  1. Verifies node is in `RAHU_KETU_DIGNITIES_BPHS`. Returns `Neutral/Unspecified` if missing.
  2. Extracts dictionary `d` for that node.
  3. Compares `sign_idx` to `d["exaltation_sign"]` -> returns `"Exalted"`.
  4. Compares `sign_idx` to `d["moolatrikona_sign"]` -> returns `"Moolatrikona"`.
  5. Checks if `sign_idx` exists in `d["own_signs"]` array -> returns `"Own"`.
  6. If `use_some_sages` is True, checks `d["alt_own_signs_some_sages"]` -> returns `"Own (Some Sages)"`.
  7. Checks `d["debilitation_sign_inferred"]` -> returns `"Debilitated"`.
  8. Fallback is `"Neutral/Unspecified"`.

### Function: `is_enemy_sign(planet, sign_idx, text="BPHS")`
- **Logic**: Implements "Host-Centric Asymmetric Logic".
  1. Uses `internal_is_node` block to bypass. Nodes don't use standard relation checks; returns `False` immediately.
  2. Resolves `host_name` by looking up the ruling planet of `sign_idx` via `SIGN_LORDS`. Returns `False` if not found.
  3. Calls `get_planetary_relationship(planet, host_name, system="parashara")`. (This asks: "Does the guest planet view the host lord as an enemy?").
  4. Returns `True` if relation is strictly `"enemy"`.

### Function: `is_enemy_house(house_num)`
- **Logic**: Simply returns `True` if `house_num` is in `ENEMY_HOUSES` list.

### Function: `check_yoga_condition(planet, sign_idx, house_num, text="BPHS")`
- **Logic**: Composite verification returning `False` if either `is_enemy_sign` or `is_enemy_house` evaluates True. Otherwise `True`.

### Function: `internal_is_node(planet)`
- **Logic**: Checks if planet string is precisely "Rahu" or "Ketu". Returns boolean.

### Function: `get_sign_relationship_for_planet(planet, sign_idx, system="parashara")`
- **Logic**:
  1. Retrieves `sign_lord` from `SIGN_LORDS`.
  2. Compiles list of `owned_signs` by scanning `SIGN_LORDS` values matching `planet`.
  3. If `sign_idx` is in `owned_signs`, returns `"own"`.
  4. Otherwise, calls `get_planetary_relationship(sign_lord, planet, system)` and returns standard `friend/neutral/enemy` string.

### Functions: House Classifications
All simply return a boolean checking if `house_num` sits inside the imported `constants.py` arrays:
- `check_kendra()`: `KENDRA_HOUSES`
- `check_trikona()`: `TRIKONA_HOUSES`
- `check_panapara()`: `PANAPARA_HOUSES`
- `check_apoklima()`: `APOKLIMA_HOUSES`
- `check_dusthana()`, `check_trik()`: `DUSTHANA_HOUSES`
- `check_upachaya()`: `UPACHAYA_HOUSES`
- `check_trishadaya()`: `TRISHADAYA_HOUSES`
- `check_maraka()`: `MARAKA_HOUSES`

### Function: `check_badhaka(house_num, lagna_sign_idx)`
- **Logic**: Dynamic badhaka evaluation depending on Ascendant (lagna) modality:
  1. If `check_chara_rashi` (Movable), returns `True` if `house_num == 11`.
  2. If `check_sthira_rashi` (Fixed), returns `True` if `house_num == 9`.
  3. If `check_dwiswabhava_rashi` (Dual), returns `True` if `house_num == 7`.

### Functions: Sign Modalities
Simply return boolean testing `sign_idx` membership in arrays:
- `check_chara_rashi()` / `check_cardinal()` / `check_movable()`: `MOVABLE_SIGNS`
- `check_sthira_rashi()` / `check_fixed()`: `FIXED_SIGNS`
- `check_dwiswabhava_rashi()` / `check_mutable()` / `check_dual()`: `DUAL_SIGNS`

### Function: `check_purushartha(house_num)`
- **Logic**: Maps houses to spiritual goals. 1,5,9="Dharma"; 2,6,10="Artha"; 3,7,11="Kama"; 4,8,12="Moksha".

### Function: `get_sign_lord(sign_idx)`
- **Logic**: Direct dictionary fetch from `SIGN_LORDS.get(sign_idx)`.

### Function: `get_nakshatra(lon)`
- **Logic**: Divides normalized longitude by 13.333333 (13 + 20/60) to determine integer position (0-26).

### Function: `get_nakshatra_lord(lon)`
- **Logic**: Queries `get_nakshatra`. Validates bounds `0 <= idx < 27`. Looks up and returns planet name from `NAKSHATRA_LORDS[idx]`.

### Function: `get_dispositor(planet_name, planets, system="parashari")`
- **Logic**: Massive ruler resolution function handling complex edge cases.
  1. If `system == "nadi"`, directly executes `get_nakshatra_lord`.
  2. If `system == "jaimini"`, invokes internal BPHS Chapter 46 conflict-resolution engine for signs 7 (Scorpio) and 10 (Aquarius).
     - Resolves "Mars vs Ketu" or "Saturn vs Rahu" by counting the number of other planets placed in the respective signs of the lords, or comparing exact degree coordinates, selecting the mathematically stronger ruler as the dispositor.
  3. Default Parashari behavior: Extracts the exact sign index from `lon`, looks up the lord via `get_sign_lord`.

### Function: `get_planet_dignity(planet, lon, is_retro=False)`
- **Logic**: 
  1. If `is_retro` is True, instantly bypasses to return `"Exalted"` according to strict Phaladeepika rules.
  2. Extracts sign and exact degree blocks.
  3. Sequential hierarchical tests: Exaltation table -> Debilitation table -> Moolatrikona degree ranges (`get_moolatrikona_status`) -> Own Sign ownership lists -> Relationship (`friend`/`enemy`).
  4. Returns the matched string level. Default `"Neutral"`.

### Function: `is_conjunct(planet1, planet2, planets, orb_deg=None, strict=False)`
- **Logic**: 
  1. Default behavior checks if both planets reside in exactly the same 30-degree sign block.
  2. If `strict` is flagged, enforces a rigid floating point orb (`CONJUNCTION_ORB_STRICT`).
  3. If `orb_deg` is explicitly passed, executes precision circular boundary math via `normalize(a - b)` mapped across 180 degrees. Returns `True` if difference `<=` `orb_deg`.

### Function: `get_planet_in_house(house_num, asc_sign, planets)`
- **Logic**: Locates target sign index relative to `asc_sign`. Iterates through all keys in `planets` mapping their longitudes. Returns list of planet string names occupying that sign.

### Function: `get_moolatrikona_status(planet_name, lon)`
- **Logic**: Extracts strict boundary tuples `(sign_id, start_degree, end_degree)` from `MOOLATRIKONA_RANGES`. Returns `True` only if the planet occupies the exact geometric window.

### Function: `get_functional_nature(planet_name, asc_sign_idx)`
- **Logic**: Lookups up `planet_name` inside `BPHS_FUNCTIONAL_NATURE[asc_sign_idx]`. Forces "Rahu" and "Ketu" directly to `"Neutral"`.

### Function: `get_dispositor_chain(start_planet, planets, system="parashari")`
- **Logic**: Critical loop-tracing algorithm.
  1. Builds a tracing array `chain` and tracks visits via `visited_map`.
  2. Looks up current planet, computes dignity, appends node to chain.
  3. Analyzes if `curr` is inside `visited_map`. If yes, cycle detected -> identifies if it is a 2-planet mutual reception (`"Parivartana"`) or larger (`"Loop"`), returning exact array slice.
  4. Calls `get_dispositor(curr)`.
  5. If dispositor equals `curr` itself, chain ends cleanly at its `"Own"` or `"Final"` ruler.
  6. Caps iterations at 15 to prevent `"Infinite"` geometric errors from hanging the system.

### Function: `get_house_lord(house_num, asc_sign)`
- **Logic**: `target_sign = (asc_sign + house_num - 1) % 12`. Returns `get_sign_lord(target_sign)`.

### Function: `get_rashi_aspects(sign_idx)`
- **Logic**: Direct fetch returning the target index array from `JAIMINI_RASHI_ASPECTS`.

### Function: `is_vargottama(planet_name, d1_planets, d9_planets)`
- **Logic**: Extracts D1 sign index and D9 sign index. Returns `True` if completely identical.

### Function: `get_navamsa_sign(lon)`
- **Logic**: Calls the master divisional framework `divisional(lon, 9)`. Returns integer sign index.

### Function: `check_aspect_by_planet(source, p_source, target, p_target)`
- **Logic**: Triggers `get_aspects_to_planet`. Returns boolean if `source` is inside the parsed aspecting array.

### Function: `check_nadi_trine_connection(planet1, planet2, planets)`
- **Logic**: Nadi specific logic evaluating if two planets share an Element. Element is derived mathematically by modulo 4 (`s1 % 4 == s2 % 4`). Returns boolean.

### Function: `check_nadi_opposition(planet1, planet2, planets)`
- **Logic**: Computes `(s1 - s2) % 12 == 6` to establish exact 7th house geometry.

### Function: `get_tajika_aspect(lon1, lon2)`
- **Logic**: Measures sign distance `dist = (s2 - s1) % 12 + 1`. Maps distances to Tajika Strings: 5/9/3/11 = `"Friendly"`, 7/4/10 = `"Hostile"`, 2/12/6/8 = `"Neutral"`.

### Function: `check_tajika_orb(...)` & `check_tajika_orb_diff(...)`
- **Logic**: Fetches defined `TAJIKA_DEEPTAMSHA` orbs for both planets, averages them, and returns boolean true if the exact longitude circular distance is strictly `<=` the averaged orb.

### Function: `get_faster_planet(p1, p2)`
- **Logic**: Scans `TAJIKA_SPEED_ORDER`. Returns whichever planet has a lower index value (meaning functionally faster moving).

### Function: `check_ithasala(p1, p2, planets_lon)`
- **Logic**: Evaluates Ithasala Yoga (Application).
  1. Determines which planet is geometrically faster.
  2. Ensures aspect exists (Not "Neutral").
  3. Evaluates if the faster planet has strictly lesser degrees traversed within the sign (`f_deg < s_deg`).
  4. Tests if the distance is within the average allowed orb. Returns Tuple `(Boolean, Aspect Type)`.

### Function: `check_eshapha(p1, p2, planets_lon)`
- **Logic**: Evaluates Isharafa Yoga (Separation).
  1. Identifies faster planet and validates aspect.
  2. Evaluates if the faster planet has bypassed the slower one within the sign boundaries (`f_deg > s_deg`).
  3. Tests orb limit. Returns Tuple `(Boolean, Aspect Type)`.
