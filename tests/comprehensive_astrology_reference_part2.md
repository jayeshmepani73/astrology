# Comprehensive Codebase Reference - Part 3: Astrology Horoscope Module

This section provides a complete, line-by-line breakdown of the horoscope calculation and predictive files in the `astrology/horoscope` directory.

---

## File: `astrology/horoscope/points.py`
- **Purpose**: Calculates mathematical points including special Lagnas (ascendants), Upagrahas (sub-planets), Sphutas (sensitive degrees), and complex mystical chakras (Sarvatobhadra, Kota).
- **Imports**: `normalize`, `to_dms`, `SIDM_MAP` from `ephemeris`. Constants from `astrology.constants`. Sun time functions from `astronomy.sun_times`.

### Function: `get_ishta_ghati(birth)`
- **Logic**: 
  1. Identifies the most recent sunrise strictly *before* the birth time (`_last_sunrise_before(birth)` handles pre-sunrise births correctly by decrementing the day).
  2. Computes the `delta_seconds` between the birth time and that sunrise.
  3. Returns `delta_seconds / 1440.0` (which converts seconds directly to Ghatis, where 1 Ghati = 24 minutes = 1440 seconds).

### Functions: Special Lagnas
- **`hora_lagna(birth, sun_lon)`**: Adds `(Ishta * 12.0)` degrees to the Sun's longitude. Normalizes.
- **`ghati_lagna(birth, sun_lon)`**: Adds `(Ishta * 30.0)` degrees to the Sun's longitude. Normalizes.
- **`vighati_lagna(birth, sun_lon)`**: Adds `(Ishta * 1800.0)` degrees to the Sun's longitude. Normalizes.
- **`bhava_lagna(birth, sun_lon)`**: Adds `(Ishta * 6.0)` degrees to the Sun's longitude. Normalizes.
- **`sree_lagna(birth, moon_lon, asc_lon=0.0)`**:
  1. Calculates the fractional progress of the Moon through its current Nakshatra (Span = 13.333333°).
  2. Adds the proportion multiplied by 360 to the `asc_lon`.
- **`indu_lagna(asc_lon, moon_lon)`**:
  1. Identifies 9th house from Ascendant and 9th house from Moon.
  2. Looks up the planetary rays (`PLANETARY_RAYS`) for both house lords and sums them.
  3. Computes `remainder = total_rays % 12` (substituting 12 if remainder is 0).
  4. Counts `remainder - 1` signs forward from the Moon's sign.
  5. Maps the exact degree of the Moon within the sign onto the new target sign.
- **`varnada_lagna(asc_lon, hora_lagna_lon)`**: 
  1. Evaluates Ascendant and Hora Lagna signs.
  2. Maps count directions (Odd signs forward from Aries, Even signs reverse from Pisces).
  3. Sums counts if parities match, subtracts if parities differ. Maps final number to sign.

### Function: `compute_pranapada(birth, sun_reference="natal")`
- **Logic**:
  1. Computes elapsed seconds from sunrise.
  2. Converts time to traversed degrees (`(elapsed_seconds / 24.0 / 15.0) * 30.0`).
  3. Determines reference Sun longitude (Natal vs specific Sunrise position).
  4. Modifies the starting point based on the Sun's sign modality (Movable +0, Fixed +240, Dual +120).
  5. Normalizes and returns exact degree, sign index, and degree in sign.

### Function: `compute_all_upagrahas(sun_lon, birth)`
- **Logic**:
  1. **Dhumadi Set (Mathematical)**: Calculates Dhuma (Sun + 133.33), Vyatipata (360 - Dhuma), Parivesha (Vyatipata + 180), Indrachapa (360 - Parivesha), and Upaketu (Indrachapa + 16.66).
  2. **Gulikadi Set (Time Division)**:
     - Splits Day/Night into 8 parts (`idx / 8.0`).
     - Maps the weekday lord sequence sequentially.
     - Projects the ascendant at the specific derived time using JPL Moshier Ephemeris `jme.houses` to find the exact longitude of Kaala, Gulika, Mrityu, Artha, Yama, and Mandi.

### Function: `calculate_bhrigu_bindu(moon_lon, rahu_lon)`
- **Logic**: Calculates exact geometric midpoint of the forward lunar arc bounded from Rahu. `normalize(rahu_lon + (forward_arc / 2.0))`.

### Function: `calculate_sphutas(planets, asc_lon, gulika_lon)`
- **Logic**: Highly esoteric BPHS fertility degree formulas.
  - Beeja (Sun+Ven+Jup), Kshetra (Moon+Mar+Jup).
  - TriSphuta (Asc+Moon+Gulika), ChatusSphuta (Tri+Sun), PanchaSphuta (Chatus+Rahu).

### Function: `get_28_nakshatra(longitude)`
- **Logic**: Evaluates precise longitude against the 28-star system which incorporates 'Abhijit' between Capricorn 6°40' and 10°54'. Adjusts subsequent indices.

### Function: `calculate_sarvatobhadra_chakra(planets)`
- **Logic**: Assigns planets to the 28 Nakshatras. Hardcodes mathematical "Vedhas" (obstructions) as geometric index skips: Across (+14), Fore (+7), Hind (-7).

### Function: `calculate_kota_chakra(natal_moon_lon, transiting_planets)`
- **Logic**: Divides the 28 Nakshatras into concentric fort boundaries (Stambha, Madhya, Prakaara, Bahya) relative to the Janma (Birth) Nakshatra. Identifies Transits as "Ingress" (entering) or "Egress" (exiting) based on odd/even group counts. Assigns "High Danger" flag to malefics entering the innermost Stambha.

### Function: `generate_navagraha_yantra(planet_name)`
- **Logic**: Constructs a Bhadra Ganita 3x3 Magic Square. The mathematical grid sums vertically, horizontally, and diagonally to the exact planetary constant (e.g. Saturn = 33). Uses center anchor (`S/3`) mapping.

---

## File: `astrology/horoscope/aspects.py`
- **Purpose**: Identifies visual sightlines (Drishti) between planets and houses.
- **Imports**: `normalize`, `get_sign`, `get_angular_distance`. Constants: `ASPECT_RULES` (Graha), `KP_ASPECTS` (Western).

### Function: `get_graha_drishti_houses(planet)`
- **Logic**: Simply fetches the aspect index array mapped to the planet in `constants.py` (e.g. Mars = [4,7,8], default = [7]).

### Function: `get_aspects_to_house(house_num, asc_sign_idx, planets)`
- **Logic**: Resolves absolute sign index of `house_num`. Iterates over `planets`, checking if the forward sign distance is mapped inside that specific planet's `GRAHA_DRISHTI_RULES`. Appends and returns valid planet names.

### Function: `get_aspects_to_planet(target_planet, planets)`
- **Logic**: Mirrors `get_aspects_to_house` but targets the specific sign occupied by the `target_planet`. Prevents self-aspecting.

### Function: `has_mutual_aspect(p1_name, p2_name, planets)`
- **Logic**: Boolean evaluating `p1` in `get_aspects_to_planet(p2)` AND `p2` in `get_aspects_to_planet(p1)`.

### Function: `check_aspect_by_planet(aspector, planets, target_planet, all_planets)`
- **Logic**: Direct boolean check evaluating if `aspector` is inside the generated list of `get_aspects_to_planet`.

### Function: `get_rashi_aspects(sign_idx)`
- **Logic**:
  1. Movable signs aspect Fixed signs (omitting adjacent).
  2. Fixed signs aspect Movable signs (omitting adjacent).
  3. Dual signs aspect all other Dual signs.
  Returns exact numerical array.

### Function: `get_western_aspect_type(diff, max_orb)`
- **Logic**: Tests linear distance against all values in `KP_ASPECTS` (Conjunction: 0, Sextile: 60, Square: 90, Trine: 120, Opposition: 180). Returns the closest match if the deviation is `<= max_orb`.

### Function: `calculate_western_aspects(planets, max_orb=6.0)`
- **Logic**: Iterates over all planetary pairs. Calculates `get_angular_distance`. Returns structured dictionary array of active geometric aspects.

---

## File: `astrology/horoscope/divisional.py`
- **Purpose**: Generates Varga (Divisional) charts splitting 30-degree signs into microscopic harmonics.
- **Framework**: `DISPATCH` dictionary dynamically maps integer `n` to the specific chart function. `divisional(longitude, n)` acts as the master trigger.

### Supported Functions & Logic:
- **`division_harmonic(lon, n)`**: Generic continuous division. Returns `(sign + part) % 12`.
- **`d1_rasi`**: Basic `/ 30`.
- **`d2_hora`**: Odd signs -> 0-15 Leo, 15-30 Cancer. Even signs -> 0-15 Cancer, 15-30 Leo.
- **`d3_drekkana`**: 1-5-9 rule mapping parts 0, 1, 2.
- **`d4_chaturthamsa`**: 1-4-7-10 rule.
- **`d5_panchamsa`**: 6-degree slices. Uses explicit 5-sign multiplex array. Odd = [Aries, Aquarius, Sagittarius, Libra, Gemini]. Even = [Taurus, Virgo, Pisces, Capricorn, Scorpio].
- **`d6_shasthamsa`**: 5-degree slices. Odd starts Aries. Even starts Libra.
- **`d7_saptamsa`**: 4.28-degree slices. Odd starts from its own sign. Even starts from 7th.
- **`d8_ashtamsa`**: 3.75-degree slices. Movable starts Aries. Fixed starts Sagittarius. Dual starts Leo.
- **`d9_navamsa`**: 3.33-degree slices. Movable starts own sign. Fixed starts from 9th. Dual starts from 5th.
- **`d10_dasamsa`**: 3-degree slices. Odd starts own sign. Even starts from 9th.
- **`d11_rudramsa`**: Triggers complex anti-zodiacal count starting point. `start = (-s) % 12`. Continues forward.
- **`d12_dwadasamsa`**: Continuous 2.5-degree slice counting.
- **`d16_shodasamsa`**: Movable starts Aries. Fixed starts Leo. Dual starts Sagittarius.
- **`d20_vimsamsa`**: Swaps fixed/dual from D16. Fixed starts Sagittarius. Dual starts Leo.
- **`d24_siddhamsa`**: Odd starts Leo. Even starts Cancer.
- **`d27_nakshatramsa`**: Slices by element. Fire starts Aries. Earth starts Cancer. Air starts Libra. Water starts Capricorn.
- **`d30_trimsamsa`**: Uneven slices defining explicit planetary boundary zones representing misfortune profiles (no Sun/Moon).
- **`d40_khavedamsa`**: Odd starts Aries. Even starts Libra.
- **`d45_akshavedamsa`**: Same start as D16.
- **`d60_shashtyamsa`**: Multiplies longitude by 2 to map 0.5 degree boundaries continuously across the zodiac.
- **`d72_ashta_navamsa`**: Movable starts Aries. Fixed starts Taurus. Dual starts Gemini.
- **`d81_nav_navamsa`**: Triggers `d9_navamsa` internally, taking the D9 of the D9.
- **`d108_ashtottaramsa`**: Triggers `d9` against `d12`.
- **`d144_dwadasha_dwadashamsa`**: Triggers `d12` against `d12`.
- **`d150_nadi_amsha`**: 0.2-degree slices. Movable goes 1-150. Fixed reverses 150-1. Dual offsets starting at 76.
- **`d300_ardha_nadi_amsha`**: 0.1-degree slices. Dual offsets starting at 151.

---

## File: `astrology/horoscope/horoscope.py`
- **Purpose**: Compiles high-level predictive text attributes spanning Avkahada Chakra, Numerology, Panchanga, and Prasna logic.

### Function: `calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada)`
- **Logic**:
  1. Maps basic indices against `constants.py` data dictionaries (Yoni, Gana, Nadi, Varna).
  2. Implements a highly specific Capricorn split for the "Vashya" attribute (0-15 deg = Chatushpad, 15-30 deg = Jalchar).
  3. Sets "Yunja" based on Nakshatra group thresholds.
  4. Returns complete text dictionary.

### Function: `get_paya(idx, method="nakshatra")`
- **Logic**: Extracts traditional Gold/Silver/Copper/Iron payload from either `PAYA_NAKSHATRA_MAPPING` or hardcoded static House groupings.

### Function: `get_ghatak_details(moon_sig)`
- **Logic**: Looks up bad elements in `GHATAK_TABLE`. Dynamically calculates temporary functionally malefic planets specific to the Moon sign.

### Function: `get_favourable_points(lagna_sig, moon_sig, name_str, birth_date)`
- **Logic**:
  1. Determines Yogakaraka (YK) and functional benefics.
  2. Maps Life, Lucky, and Benefic Gemstones by pulling Ascendant, 9th, and 5th house lords.
  3. Assigns metal and finger mappings for jewelry.
  4. Generates literal Lucky Days based on the ruling planets of the Ascendant.
  5. Implements Sankhya Sastra (Vedic Numerology):
     - Calculates Radical (Day) and Destiny (Full Date) numbers.
     - Calculates Name number via Chaldean and Pythagorean encoding tables.
     - Cross-references the Radical Ruler against `VEDIC_NUMEROLOGY_RELATIONSHIPS` to find strictly friendly/enemy numerological integers.

### Function: `get_panchanga_predictions(panchanga_data)`
- **Logic**: Hardcoded predictive string dictionaries assigning psychological profiles based on the Panchanga Tithi, Vara (Day), Nakshatra, Yoga, and Karana.

### Function: `generate_ashtamangala_number(pile1, pile2, pile3)`
- **Logic**: Horary divination logic using 108 cowries. Divides sums by 8, keeping remainder (using 8 if remainder is 0). Checks parity of the 3-digit sequence: Odd numbers evaluate as Favorable (Good), Even as Unfavorable (Bad).

### Function: `calculate_navamsa_prasna_degree(number)`
- **Logic**: Converts an integer (1-108) directly into a geometric float degree. `(number - 1) * (30 / 9.0)`.
