# Comprehensive Codebase Reference - Part 8: Jaimini System

This section provides a complete, line-by-line breakdown of the unique Jaimini astrology algorithms, including Karakas, Arudhas, Argala, specialized Lagnas, and Jaimini Longevity math.

---

## File: `astrology/jaimini/engine.py`
- **Purpose**: Computes core Jaimini metrics: Chara (Movable) Karakas, Sthira (Fixed) Karakas, Arudha Padas, Argala (Intervention), and Karakamsha logic.
- **Imports**: `normalize`, `to_dms` (from astronomy), `SIGN_LORDS`, `ZODIAC_SIGNS`, `get_planet_dignity`.

### Function: `chara_karakas(planets, scheme="7")`
- **Logic**:
  1. Computes the variable significators based on degrees traveled within a sign.
  2. Iterates over planets. Skips Ketu entirely. Skips Rahu if `scheme == "7"`.
  3. Extracts degree: `deg = lon % 30`.
  4. Node inversion: Rahu's degree is measured from the end of the sign `eff = 30.0 - deg`.
  5. Sorts the array descending by `eff`.
  6. Maps sorted array to Atmakaraka (Highest), Amatyakaraka, Bhratrikaraka, Matrikaraka, Pitrikaraka (omitted in 7-scheme), Putrakaraka, Gnatikaraka, Darakaraka (Lowest).

### Function: `sthira_karakas(planets)`
- **Logic**:
  1. Evaluates fixed significators by comparing planetary strength (`_strength` helper).
  2. Dignity is scored numerically: Exalted=5, Moolatrikona=4... Debilitated=-1. Degree fraction added as tie-breaker.
  3. Father = Stronger of Sun vs Venus. Mother = Stronger of Moon vs Venus.
  4. Returns dictionary mapping standard fixed Karakas (Mars=Sibling, Mercury=Relatives, Jupiter=Children, Saturn=Longevity).

### Function: `calculate_arudha(house_num, asc_lon, planets)`
- **Logic**:
  1. Identifies the base house sign `h_sign = (asc_sign + (house_num - 1)) % 12`.
  2. Identifies the Lord of the sign. Finds the sign occupied by the Lord `l_sign`.
  3. Counts distance `dist = (l_sign - h_sign) % 12`.
  4. Projects the distance forward from the Lord: `ar_sign = (l_sign + dist) % 12`.
  5. **BPHS Exceptions**: 
     - If the projected sign is the original sign (`ar_dist == 0`), it jumps 10th house forward `+9`.
     - If the projected sign is the 7th from original (`ar_dist == 6`), it jumps 4th house forward `+3`.

### Function: `calculate_argala(house_planet_map, sign_idx)`
- **Logic**:
  1. Evaluates planetary intervention on a sign. Reverses counting direction if Ketu occupies the sign.
  2. Evaluates specific house pairs `(Primary, Obstruction)`: `(2, 12)`, `(4, 10)`, `(11, 3)`, `(5, 9)`.
  3. Checks occupants. If Primary has planets, creates "Argala". If Obstruction has planets, creates "Virodhargala".
  4. Net Argala exists if `len(Primary) > len(Obstruction)`. Returns full report dictionary.

### Function: `get_karakamsha_info(planets, d9_planets)`
- **Logic**:
  1. Triggers `chara_karakas` to find the Atmakaraka (AK).
  2. Identifies the sign the AK occupies in the D9 Navamsa chart (`Swamsha`).
  3. Maps the D9 sign index back into the D1 Rashi chart context (`Karakamsha`).

---

## File: `astrology/jaimini/lagnas.py`
- **Purpose**: Computes mathematical Jaimini and Time-based ascendants.

### Helpers
- **`is_odd_sign(sign_idx)`**: Evaluates parity (0, 2, 4 are considered Odd signs).

### Function: `get_varnada_lagna_sign(lagna_sign, hora_lagna_sign)`
- **Logic**:
  1. Executes the Jaimini counting rule (different from BPHS text version in `points.py`).
  2. If Lagna is odd, counts forward from Aries(0). If even, counts backward from Pisces(11).
  3. Does the same for Hora Lagna.
  4. If parity matches (`l_odd == hl_odd`), adds counts. Else subtracts.
  5. Projects the resulting number forward from Aries (if L_odd) or backward from Pisces (if L_even).

### Functions: Time Based Lagnas
- **`calculate_time_based_lagna(start_lon, diff_min, rate_deg_per_min)`**: Base formula `Start + (TimeDiff * Rate)`.
  - **Hora Lagna (HL)**: Rate = `0.5` deg/min.
  - **Ghatika Lagna (GL)**: Rate = `1.25` deg/min.
  - **Vighati Lagna (VGL)**: Rate = `75.0` deg/min.
  - **Bhava Lagna (BL)**: Rate = `0.25` deg/min.
  - **Pranapada Lagna (PP)**: Rate = `5.0` deg/min. Includes modality adjustment (+0, +240, +120).

### Function: `calculate_sree_lagna_proportional(...)`
- **Logic**: `SL = Ascendant + ((Moon's remainder in Nakshatra / 13.333) * 360)`.

### Function: `calculate_indu_lagna(asc_lon, moon_lon)`
- **Logic**: Sums `PLANETARY_RAYS` of the 9th lord from Ascendant and 9th lord from Moon. `remainder = sum % 12`. Counts `remainder - 1` signs forward from the Moon.

---

## File: `astrology/jaimini/longevity.py`
- **Purpose**: Implements Jaimini Ayurdaya indicators (Brahma, Maheshwara, Rudra) and the 3-Pairs methodology.

### Function: `calculate_brahma(planets, asc_lon, gender, karakas)`
- **Logic**:
  1. Determines the stronger base between Ascendant and 7th house (using `find_stronger_sign`).
  2. Identifies lords of the 6th, 8th, and 12th houses from that base.
  3. Implements exclusions: Saturn, Rahu, Ketu cannot be Brahma. They are replaced by Mars, Mercury, and Jupiter respectively.
  4. Filters by gender requirement: Males require the candidate to be in an Odd sign. Females require an Even sign.
  5. In case of ties, delegates back to `find_stronger_sign` and degree fraction.

### Function: `calculate_maheshwara(planets, karakas)`
- **Logic**:
  1. Default: Lord of the 8th house from the Atmakaraka.
  2. Exception: If AK is conjunct Rahu or Ketu, Maheshwara defaults to the lord of the 6th house from the Sun.

### Function: `calculate_rudra(planets, asc_lon, karakas)`
- **Logic**: 
  1. Identifies the Lord of the 2nd house and Lord of the 8th house from Ascendant.
  2. Evaluates the signs occupied by these lords using `find_stronger_sign`. The stronger planet acts as Prani Rudra.

### Function: `calculate_jaimini_3pair_longevity(...)`
- **Logic**:
  1. Evaluates three specific planetary pairs: [Lagna Lord vs 8th Lord], [Moon vs Saturn], [Lagna vs Hora Lagna].
  2. Classifies their signs as Movable, Fixed, or Dual.
  3. Runs pairs through the specific Jaimini matrix:
     - Movable+Movable = Long
     - Fixed+Movable = Middle
     - Dual+Movable = Short
     - Fixed+Fixed = Short
     - Dual+Fixed = Long
     - Dual+Dual = Middle
  4. Applies 2/3 majority rule to issue final verdict. Evaluates specific tie-breakers (Lagna vs HL wins tie unless Moon is in 1 or 7).

---

## File: `astrology/jaimini/strength.py`
- **Purpose**: Executes the highly specific Jaimini Sign Strength (Bala) rules.

### Function: `get_sign_strength_details(sign_idx, planets, karakas)`
- **Logic**: Calculates 5 tiers of strength for a sign.
  1. Number of occupants (excluding nodes).
  2. Sum of dignity scores of all occupants (Exalted=5 to Debilitated=-1).
  3. Natural Modality Strength (Dual(3) > Fixed(2) > Movable(1)).
  4. Dignity score of the Sign's Lord.
  5. Sum of Chara Karaka rank of occupants (AK=8, DK=1).

### Function: `find_stronger_sign(s1, s2, planets, karakas)`
- **Logic**: Sequential Boolean Decision Tree comparing two signs.
  1. Wins if it has more planetary occupants.
  2. Tie? Wins if sum of planetary dignities is higher.
  3. Tie? Wins if Natural Modality is stronger.
  4. Tie? Wins if Lord's Dignity is stronger.
  5. Tie? Wins if Chara Karaka sum is higher.
  6. Tie? Wins via "Prativeshika" (Odd sign with Lord in Even > Odd with Lord in Odd).
  7. Final Fallback: Returns the first sign.
