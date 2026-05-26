# Comprehensive Codebase Reference - Part 4: Astrology Horoscope Module (Continued)

This section provides a complete, line-by-line breakdown of the remaining files in the `astrology/horoscope` directory: Bhava Chalit, Relationships, Varga Deities, and Vastu Math.

---

## File: `astrology/horoscope/bhava_chalit.py`
- **Purpose**: Generates the Sripati (Porphyry) house system charts and computes comprehensive Bhava Bala (House Strength) using classical B.V. Raman definitions (Bhavadhipati, Digbala, and Drishti Bala).
- **Imports**: `jme_compat`, core math functions (`r9`, `normalize`). Constants: `SIGN_LORDS`, `ZODIAC_SIGNS`.

### Helper Functions
- **`norm360(x)`**: Quick cast and modulo (`float(x) % 360.0`).
- **`forward_arc(a, b)`**: Circular difference `(b - a) % 360.0`.
- **`midpoint_circular(a, b)`**: Finds shortest path between `a` and `b`. Returns the geometric center.
- **`angle_in_interval(x, start, end)`**: Verifies if angle `x` falls between `start` and `end` bounds. Handles 360-degree wrap-around safely.
- **`sign_index(lon)`**, **`deg_in_sign(lon)`**: Standard 30-degree slice lookups.

### Function: `bhava_chalit_cusps(jd_ut, lat, lon, hsys=b'O')`
- **Logic**:
  1. Computes raw tropical house cusps using JPL Moshier Ephemeris (`jme.houses`) with the Porphyry system (`b'O'`).
  2. Extracts exact `ayanamsa`.
  3. Computes `midpoints` (Bhava Madhya) by subtracting ayanamsa from each tropical cusp and normalizing.
  4. Iteratively calculates the `sandhis` (junctions/boundaries) as the exact circular midpoint between consecutive Bhava Madhyas.
  5. Applies `r9` precision rounding.
- **Returns**: Tuple `(sandhis, midpoints)` representing exact degree bounds.

### Function: `get_house_planet_mapping(planets, bhava_data)`
- **Logic**: 
  1. Unpacks `sandhis` arrays.
  2. Iterates over every planet. Checks which sequential `start` and `end` interval contains the planet's longitude via `angle_in_interval`.
  3. Assigns to `1..12`. Returns dictionary mapping planet string -> integer house.

### Function: `calculate_bhava_bala(planet_lon, house_num, sandhis, midpoints)`
- **Logic**: 
  1. Determines if the planet sits in the first half or second half of the Bhava.
  2. Calculates the distance of the planet from the `Bhava Madhya` (midpoint).
  3. Uses a linear fall-off: Peak strength (100%) at the exact midpoint, degrading to 0% exactly at the Sandhi boundary. Returns float `0-100`.

### Function: `_bhava_sign_type(bhava_madhya_lon)`
- **Logic**: Classifies signs based on classical B.V. Raman Art. 127-130 logic.
  - Keeta (Scorpio)
  - Nara (Gemini, Virgo, Libra, Aquarius, Sag 0-15)
  - Jalachara (Cancer, Pisces, Capricorn 15-30)
  - Chatushpada (Aries, Taurus, Leo, Sag 15-30, Cap 0-15)

### Function: `calculate_bhava_dig_bala(midpoints)`
- **Logic**: 
  1. Assigns a reference peak directional strength Bhava based on sign type: Keeta=1, Chatushpada=4, Nara=7, Jalachara=10.
  2. Measures angular house distance: `diff = (reference - bhava_number) % 12`. Reverses count if `> 6` (`12 - diff`).
  3. Digbala score = `diff * 10.0` (max 60 virupas).

### Function: `_is_mercury_benefic(planets)`
- **Logic**: Deterministic resolution. Checks if Mercury occupies the exact same sign as Benefics (Moon, Ven, Jup) or Malefics (Sun, Mar, Sat). If mixed or isolated, defaults to Benefic for Drishti calculation.

### Function: `calculate_bhava_drishti_bala(midpoints, planets)`
- **Logic**:
  1. Calculates exact distance (`drishti_kendra`) from every planet to every Bhava Madhya.
  2. Runs distance through `_drishti_value_curve` (0-60 points).
  3. Adds `_visesha_drishti_bonus` (+15 for Mars at 90/210, +30 for Jupiter at 120/240, +45 for Saturn at 60/300).
  4. Multiplies by weight: Jupiter/Mercury * 1.0, others * 0.25.
  5. Checks Benefic/Malefic status. Adds if Benefic, Subtracts if Malefic.

### Function: `calculate_bhavadhipati_bala(midpoints, shadbala_total)`
- **Logic**: Extracts sign index of Bhava Madhya -> Finds Sign Lord -> Fetches and returns that planet's total calculated Shadbala Pinda.

### Function: `calculate_bhava_bala_breakdown(...)`
- **Logic**: Master wrapper. Calculates Bhavadhipati, Dig, and Drishti balas. Sums them. Returns highly detailed JSON dictionary of all intermediate variables.

---

## File: `astrology/horoscope/relationships.py`
- **Purpose**: Core dynamic relationship engine. Computes Naisargika (Permanent), Tatkalika (Temporary), and Panchadha (Compound) affinities.

### Function: `permanent_relation(p1, p2)`
- **Logic**: Scans `PARASHARA_RELATIONSHIPS` dict looking at `friends`, `neutrals`, and `enemies` arrays.

### Function: `temporary_relation(p1, p2, planets_lon)`
- **Logic**: Evaluates physical separation. Uses strict house counting logic: `dist = (s2 - s1) % 12`. If `dist` is 1, 2, 3, 9, 10, or 11 (meaning Houses 2, 3, 4, 10, 11, 12 relative to p1), returns `"friend"`. Otherwise `"enemy"`.

### Function: `compound_relation(p1, p2, planets_lon)`
- **Logic**: The master synthesis rule:
  - Friend + Friend = GreatFriend
  - Enemy + Enemy = GreatEnemy
  - Friend + Enemy = Neutral
  - Neutral + Friend = Friend
  - Neutral + Enemy = Enemy

---

## File: `astrology/horoscope/varga_deities.py`
- **Purpose**: Computes ruling Shodashavarga deities.

### Function: `get_varga_deity(varga_num, lon)`
- **Logic**: Master routing switch parsing `varga_num`. Evaluates `lon` to find part index and odd/even polarity. Extracts names from `VARGA_DEITIES`.
  - **D2 (Hora)**: Odd/Even swap logic between Deva/Pitri.
  - **D3 (Drekkana)**: Sequential 1, 2, 3 (Narada, Agastya, Durvasa).
  - **D4 (Chaturthamsa)**: Modulo 12 continuous mapping based on absolute partition.
  - **D7 (Saptamsa)**: Odd forward, Even reversed indexing.
  - **D9 (Navamsa)**: Cycle of 3 (Deva, Manushya, Rakshasa).
  - **D10 (Dasamsa)**: Reverse mapping for Even signs against the 10 Digpalas.
  - **D12 (Dwadashamsa)**: Cycle of 4.
  - **D16 (Shodasamsa)**: Cycle of 4, reversed for Even.
  - **D24 (Chaturvimsamsa)**: Modulo 12, reversed for Even.
  - **D30 (Trimsamsa)**: Hardcoded uneven blocks (0-5, 5-10, 10-18, etc.) reversing completely for Even signs against the 5 Elements (Agni, Vayu, Indra, Kubera, Isana).
  - **D45 (Akshavedamsa)**: Uses Sign Modality (Movable/Fixed/Dual) to define 0, 1, 2 index offset against Brahma, Shiva, Vishnu.
  - **D60 (Shashtyamsa)**: Raw iteration across 60 deities, reversed for Even signs.

### Function: `calculate_all_varga_deities(planets, asc_lon)`
- **Logic**: Wrapper executing `get_varga_deity` against the defined standard 16 Parashari arrays for every planet + ascendant.

---

## File: `astrology/horoscope/vastu_math.py`
- **Purpose**: Advanced architectural harmony engine executing Ayadi Shadvarga algorithms from Manasara and Mayamata.

### Class: `AyadiShadvargaEngine`
- **Logic**: Encapsulates 6 strict modulus-based formulas applied to building dimensions (Length, Breadth, Perimeter, Height in 'Hasta' units).
  - **`calculate_aaya()`**: `(Length * 8) mod 12`. Defines Income/Gain.
  - **`calculate_vyaya()`**: `(Breadth * 9) mod 10`. Defines Expenditure.
  - **`calculate_yoni()`**: `(Breadth * 3) mod 8`. Defines Energy Flow. Odd remainders are auspicious.
  - **`calculate_rksha()`**: `(Perimeter * 8) mod 27`. Maps perimeter directly to the 27 Nakshatras.
  - **`calculate_vara()`**: `(Height * 9) mod 7`. Maps to Weekdays. 0(Sun) and 2(Tue) are flagged inauspicious.
  - **`calculate_amsha()`**: `(Area * 6) mod 9`. Defines Character/Quality (0=Indra, 2=Raja, etc.).
- **`calculate_full_shadvarga(...)`**: 
  - **Logic**: Aggregates all 6 formulas. Executes the Master Boolean Decision Tree:
    1. Checks if `Aaya > Vyaya` (Income must strictly exceed Expenditure).
    2. Checks if Yoni, Vara, and Amsha returned `auspicious=True`.
    3. Traces the logic steps securely into an array.
    4. Issues a strict verdict (`FULLY_AUSPICIOUS`, `PARTIALLY_AUSPICIOUS`, `INAUSPICIOUS`).