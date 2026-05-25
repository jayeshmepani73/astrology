# Comprehensive Codebase Reference - Part 17: Shadbala & Tajika Engines

This section provides a complete, line-by-line breakdown of the Shadbala (Six-fold strength) calculator and the core Tajika Varshphal engine.

---

## File: `astrology/strengths/shadbala.py`
- **Purpose**: Computes the exact planetary strengths (Shadbala) according to Brihat Parashara Hora Shastra (Ch. 27). Returns precise Virupa and Rupa scores.
- **Imports**: JPL Moshier Ephemeris (`swe`), `normalize`, `get_angular_distance`, Divisional charts, and `get_moolatrikona_status`.

### Class: `ShadbalaCalculator`
- **`__init__`**: Initializes with planetary longitudes, ascendant, Julian Day (`jd_ut`), and birth location/timezone to compute localized time factors.
- **`uchcha_bala()`**: Evaluates Sthana Bala based on proximity to Deep Exaltation. 
  - Formula: `diff = get_angular_distance(planet, deep_debil_lon)`. Score = `diff / 3.0` (Max 60).
- **`saptavargaja_bala()`**: Evaluates 7 divisional charts (D1, D2, D3, D7, D9, D12, D30).
  - Assigns strict scores based on dignity in each chart: Moolatrikona (45), Own (30), Friend (15-20), Neutral (10), Enemy (2-4), Debilitated (0). Accumulates total.
- **`ojayugma_bala()`**: Points for Odd/Even sign placement in D1 and D9. 
  - Male planets (Sun, Mar, Jup, Mer, Sat) get 15 pts in Odd signs.
  - Female planets (Moon, Ven) get 15 pts in Even signs.
- **`kendradi_bala()`**: Points for house placement. Kendras (60), Panapara (30), Apoklima (15).
- **`drekkana_bala()`**: Divides signs into 3 decanates. Assigns 15 pts to Male planets in 1st Drekkana, Females in 2nd, Neuters (Mer, Sat) in 3rd.
- **`sthana_bala()`**: Aggregates the 5 sub-balas above into the total Positional Strength.
- **`dig_bala()`**: Directional strength based on proximity to the planet's optimal angle (e.g., Sun at 180°/Midheaven). Score = `(180 - diff) / 3.0`.
- **`_local_apparent_time_deg()`**: Advanced calculation converting Julian Day to Local Apparent Time in degrees, considering the Equation of Time.
- **`nathonnata_bala()`**: Time strength. Evaluates birth time relative to Midnight/Noon. Mercury always gets 60.
- **`paksha_bala()`**: Lunar phase strength. `diff = get_angular_distance(Moon, Sun)`. Base = `diff / 3.0`. Benefics get `base`, Malefics get `60 - base`.
- **`tribhaga_bala()`**: Divides Day and Night into 3 equal parts. Assigns 60 points to the specific ruling planet of that exact temporal part.
- **`_get_abda_masa_lords_accurate()`**: Reverses the Sun's transit to find the exact day it crossed 0° Aries (Abda Lord) and the start of the current sign (Masa Lord).
- **`lords_strength_detailed()`**: Calculates Vara (Weekday) and Hora (Hour) lords. Applies strict scoring: Abda (15), Masa (30), Vara (45), Hora (60).
- **`ayana_bala()`**: Declination strength. Uses Equatorial coordinates `swe.FLG_EQUATORIAL`. Computes relative to 24° obliquity. Sun's score is doubled.
- **`yuddha_bala_adj()`**: Planetary War adjustment. If two planets are within 1°, calculates difference in total bala and adjusts scores proportionally based on their disk diameters (`BIMBA_MANA`). Winner takes points from Loser.
- **`cheshta_bala()`**: Retrogression strength. Uses Heliocentric coordinates for inferior planets and Sun for superior planets to compute the Seeghra Kendra (anomaly). Score = `Kendra / 3.0`.
- **`naisargika_bala()`**: Assigns static natural strength values (Sun=60.0, Moon=51.42... Saturn=8.57).
- **`drik_bala()`**: Advanced visual aspect strength. Computes full 360° sightlines. Applies specific BPHS Visesha (Special) aspects for Mars (4/8), Jupiter (5/9), and Saturn (3/10) with exact degree-based decay curves.
- **`calculate_all()`**: Master aggregator summing Sthana, Dig, Kala, Cheshta, Naisargika, and Drik balas.
- **`get_shadbala_analysis()`**: Compares calculated Virupas to the `MINIMUM_SHADBALA_REQUIREMENTS` and provides a ranked assessment.

### Class: `VimshopakaCalculator`
- **`get_vimsopaka_breakdown()`**: Calculates the 20-point dignity scaling across 16 Divisional charts using `VIMSHOPAKA_WEIGHTS` and `VARGA_VISWA_POINTS`.

### Function: `calculate_ishta_kashta_phala()`
- **Logic**: Calculates the Auspicious (Ishta) and Inauspicious (Kashta) fruit of a planet using the geometric mean of its Uchcha Bala and Cheshta Bala.

---

## File: `astrology/tajika/engine.py`
- **Purpose**: Core engine for generating Tajika Varshphal (Annual Return) charts.
- **Imports**: `HADDA_TERMS`, `SAHAMS`, `DEEPATAMSA`, `PARASHARA_RELATIONSHIPS`, `TAJIKA_SPEED_ORDER`.

### Helper Functions
- **`get_temporal_relationship()`**: Evaluates 2nd, 3rd, 4th, 10th, 11th, 12th house placement to grant "Friend" status.
- **`get_compound_relationship()`**: Merges natural and temporal relations specific to Tajika.

### Function: `calculate_panchavargiya_bala(planets, asc_lon)`
- **Logic**:
  1. Computes the 5-fold strength for the 7 classical planets.
  2. **Kshetra**: Sign placement (Max 30).
  3. **Uchcha**: Proximity to deep exaltation (Max 20).
  4. **Hadda**: Placement within specific Persian bounds mapped in `HADDA_TERMS` (Max 15).
  5. **Drekkana**: Decanate ruler mapping (Max 10).
  6. **Navamsa**: 1/9th division ruler mapping (Max 5).
  7. Sums and categorizes into "Weak", "Medium", "Full", or "Extraordinary".

### Function: `calculate_sahams(planets, asc_lon, is_day)`
- **Logic**: Master generator for the 50 Arabic Parts defined in `SAHAMS`. Safely evaluates string components (e.g. "Cusp8", "Asc_Lord") and applies `A - B + C` logic dynamically based on Day/Night birth conditions. Evaluates dependencies (like Punya) sequentially.

### Function: `calculate_varshpravesh(birth_data, target_year)`
- **Logic**: High-precision binary search. Iterates through days, hours, and minutes to find the exact epoch when the transiting Sun's sidereal longitude exactly matches the natal Sun's sidereal longitude.

### Function: `calculate_muntha(birth_asc_sign, age)`
- **Logic**: `(birth_asc_sign + age) % 12`.

### Function: `calculate_tripataki_vedha(by, cy, natal, annual_lagna)`
- **Logic**: Predicts markers by shifting planets through specific modulus age rules (e.g., Moon shifts by 9, Sun by 4, Mars by 6). Evaluates if the shifted points fall on specific Vedha (obstruction) angles relative to the Lagna and Moon.

### Function: `determine_year_lord(varsha_data, natal_asc_lord, muntha_sign)`
- **Logic**:
  1. Identifies 5 candidates: Munthesh, Janma Lagnesh, Varsha Lagnesh, Pati (Day/Night Lord), and TriRashi Lord.
  2. Filters candidates: They must aspect the Varsha Lagna (Friendly, Hostile, or Conjunction).
  3. Evaluates the Panchavargiya Bala of all valid candidates. The planet with the highest score is crowned the Year Lord.

### Function: `calculate_harsha_bala(planets, asc_lon, is_day)`
- **Logic**: Calculates 4-fold happiness strength (Max 4 pts).
  1. **Sthana**: Placement in specific optimal houses.
  2. **Swavarga**: Placement in Own Sign.
  3. **Dina-Ratri**: Placement of specific planets in Day vs Night charts.
  4. **Sex/Sign**: Masculine planets in Masculine signs, Feminine planets in Feminine signs.