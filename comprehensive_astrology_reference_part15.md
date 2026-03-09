# Comprehensive Codebase Reference - Part 16: Tajika (Varshphal) & Classic Yogas

This section provides a complete breakdown of the Tajika Varshphal (Annual Horoscope) components and the massive 9,000-line Classic Yogas engine.

---

## File: `astrology/tajika/patyayini.py`
- **Purpose**: Calculates the Patyayini Dasha sequence, a specific mathematical Dasha system used exclusively for Tajika Varshphal (annual charts) based on the proportional degrees of planets.
- **Imports**: `ZODIAC_SIGNS`, `normalize`.

### Function: `calculate_patyayini_dasha(planets, ascendant)`
- **Logic**:
  1. Identifies the 8 crucial points: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, and Ascendant.
  2. Extracts the "Krishnamsha" for each point: The absolute degree traversed within its current sign (`longitude % 30.0`).
  3. Sums the total Krishnamsha degrees across all 8 points (`total_deg`).
  4. Applies proportional scaling: A theoretical maximum of 1 Sidereal Year (365.256 days) is distributed.
  5. Formula per planet: `(Planet_Krishnamsha_Deg / total_deg) * 365.256`.
- **Returns**: A sequence list of dictionaries detailing the lord, exact Krishnamsha degree, and calculated duration in days.

---

## File: `astrology/tajika/sahams.py`
- **Purpose**: Defines the 50 classical Tajika Arabic Parts (Sahams) sourced from the Neelakanthi text.
- **Structure**: A fixed dictionary `SAHAMS` mapping 50 distinct Saham names (e.g., Punya, Vidya, Yasha, Vivaha) to their mathematical formulas.
- **Formulas**:
  - Encoded as `{"Day": (A, B, C), "Night": (A, B, C)}`.
  - The standard mathematical evaluation executed elsewhere is: `Longitude(A) - Longitude(B) + Longitude(C)`.
  - Day/Night conditions reverse the `A` and `B` components.
  - `C` is almost universally the Ascendant.
  - Example: `Punya` (Fortune). Day = `(Moon, Sun, Ascendant)`. Night = `(Sun, Moon, Ascendant)`.

---

## File: `astrology/tajika/yogas.py`
- **Purpose**: A comprehensive engine evaluating the 16 unique Tajika Yogas heavily dependent on planetary speed and extremely tight orbs (Deeptamsha).
- **Imports**: `TAJIKA_DEEPTAMSHA`, `TAJIKA_ASPECTS`, `TAJIKA_SPEED_ORDER`.

### Class: `TajikaYogaEngine`
- **Speed Handling**: Initializes a fixed index `planet_speed_index` (Moon is fastest=0, Saturn is slowest=6).
- **Helper `get_mean_deeptamsha(p1, p2)`**: Averages the classical Tajika orbs for the two planets to find the maximum interaction boundary.
- **Helper `get_tajika_aspect(s1, s2)`**: Returns "Friendly" (3/5/9/11), "Hostile" (1/4/7/10), or "Neutral" (2/6/8/12).
- **Yoga Implementations**:
  - `check_ithasala`: (Applying) Planets must be in Friendly/Hostile aspect. Fast planet must be numerically *behind* the Slow planet in the sign. The difference must be `<= mean_orb`.
  - `check_easarpha`: (Separating) Fast planet has just passed the Slow planet `deg_f > deg_s`, but remains within the `mean_orb`.
  - `check_nakta`: No direct Ithasala. A faster planet (e.g., Moon) sits between them and forms Ithasala with BOTH, transferring light.
  - `check_yamaya`: Similar to Nakta, but a SLOWER planet sits between and receives the light of both.
  - `check_manau`: Ithasala exists, but a Malefic (Mars/Saturn) aspects the faster planet within orb, confiscating the result.
  - `check_kamboola`: Ithasala exists, AND the Moon also forms Ithasala with one or both, dramatically strengthening the outcome.
  - `check_gairi_kamboola`: Moon is at the very end of a sign (29+ deg) but connects with a strong planet in the adjacent sign.
  - `check_khallasara`: "Void of Course" Moon. Moon forms zero Ithasala yogas with any planet.
  - `check_rudda`: Ithasala exists, but one participant is Retrograde, Combust, or Debilitated.
  - `check_duhphali_kutth`: Ithasala exists, but one planet is highly dignified (Own/Exalt) while the other is weak.
  - `check_dutthota_davira`: Ithasala exists, but BOTH planets are weak/afflicted.
  - `check_tambira`: Fast planet is at the absolute end of a sign (29+), Slow planet is at the absolute beginning (0-1). Imminent success.
  - `check_kutta`: Planets occupy Kendras/Panaparas, but NO aspect exists between them.
  - `check_durapha`: Ithasala exists but is afflicted by Mars/Saturn.
  - `check_ikkavala`: Every single planet in the chart is in a Kendra (1,4,7,10) or Panapara (2,5,8,11). Massive strength.
  - `check_induvara`: Every single planet is trapped in an Apoklima (3,6,9,12). Severe weakness.

---

## File: `astrology/yogas/engine.py`
- **Purpose**: The most massive file in the codebase (9000+ lines). A master evaluator class (`YogaVerifier`) that dynamically assesses hundreds of planetary combinations, Nabhasa patterns, and esoteric yogas from Parashara, Jaimini, Garga, and Nadi texts.
- **Imports**: Complete suite of utilities (`check_kendra`, `is_conjunct`, `get_dispositor`, `divisional`, etc.).

### Class: `YogaVerifier`
- **`verify_chart(...)`**: 
  - The master entry point. Accepts the planetary array, Ascendant, Upagrahas, Arudha Padas, and external divisional charts (or computes them on the fly if missing: D2, D3, D4, D7, D9, D10, D12, D16, D20, D24, D27, D30, D60).
  - Iterates through a massive `yoga_db` (or internal library) and triggers the `check_library` dispatcher.
- **`check_library(name, ctx)`**: 
  - A gigantic switchboard routing over 150 string yoga names to their specific internal checking functions.
- **Notable Core Yoga Implementations (Samples from the massive list)**:
  - **Pancha Mahapurusha**: `_check_bhadra` (Mercury), `_check_hamsa` (Jupiter), `_check_malavya` (Venus), `_check_sasa` (Saturn), `_check_ruchaka` (Mars). Checks if the planet is in a Kendra AND in Exaltation/Own sign AND completely free from Combustion.
  - **Lunar Yogas**: `_check_sunapha` (Planets in 2nd from Moon), `_check_anapha` (12th from Moon), `_check_durudhara` (Both), `_check_kemadruma` (Moon isolated).
  - **Solar Yogas**: `_check_vesi`, `_check_vasi`, `_check_ubhayachari`.
  - **Nabhasa Dala Yogas**: `_check_nabhasa_dala` (Mala = Only benefics in Kendras; Sarpa = Only malefics in Kendras).
  - **Nabhasa Akriti Yogas**: Shape yogas. E.g., `Gada` (All planets in adjacent Kendras), `Sakata` (Planets in 1 and 7 only), `Nauka` (Continuous chain from 1 to 7).
  - **Parivartana (Exchange) Yogas**: Identifies mutual reception. Categorizes into `Maha` (Good houses), `Dainya` (Involving Dusthanas), and `Khala` (Involving 3rd house).
  - **Gaja-Kesari**: Jupiter in Kendra from Moon, checking strict debilitation exclusions.
  - **Amala**: Natural benefic completely alone in the 10th house from Ascendant or Moon.
  - **Harihara Brahma**: The ultimate composite yoga requiring Benefics in 2/8/12 from 2nd Lord (Hari), 4/8/9 from 7th Lord (Hara), and 4/10/11 from 1st Lord (Brahma).
  - **Jaimini Exclusives**: Evaluates `_check_senadhipa` (Malefics in 3/6 from Arudha Lagna), `_check_parajata` (Only malefics in the Karakamsa).