# Comprehensive Codebase Reference - Part 6: Dasha Systems Engine

This section provides a complete, line-by-line breakdown of the comprehensive Dasha (Planetary Period) engines found in the `astrology/dasha/` directory.

---

## File: `astrology/dasha/engine.py`
- **Purpose**: Generates dynamic structural timelines for nearly 20 distinct classical Dasha systems. Includes recursive sub-period generation.

### Common Helpers
- **`get_duration_ymd(total_years, fraction_of_120=1.0)`**: Converts a float of years into exact Years, Months, and Days. `days = rem_m * 30`.
- **`add_period(start_dt, y, m, d_float)`**: Appends a calculated YMD span to a starting `datetime` object. Uses `calendar.monthrange` to safely clamp day boundaries (e.g. Feb 29).
- **`subtract_period(birth_date, y, m, d)`**: Exact inverse of `add_period` used to trace backward to the theoretical "start date" of a Mahadasha before birth.

### 1. Vimshottari Dasha (120 Years)
- **`get_dasha_balance(moon_lon, birth_date)`**: Calculates Nakshatra traversal fraction. Identifies the starting lord. Subtracts elapsed years from birth date to find the absolute starting epoch.
- **`generate_vimsottari_sub_periods(...)`**: Recursive function. Calculates proportional duration `(Sub_Base / 120.0) * Parent_Duration`. Recursively generates Antardasha, Pratyantardasha, Sookshma, and Pranadasha depending on `max_depth`.
- **`generate_vimsottari_sequence(birth_data, depth)`**: Generates the top-level 120-year sequence sequentially triggering recursive sub-periods.

### 2. Yogini Dasha (36 Years)
- **`get_yogini_balance(...)`**: Formula: `(Nakshatra_Index + 3) % 8`. Total years cycle is 36.
- **`generate_yogini_sub_periods(...)`**: Proportional sub-period calculation: `(YOGINI_YEARS[sl] / 36.0) * parent_dur`.
- **`generate_yogini_sequence(...)`**: Top-level 36-year repeating generator loop.

### 3. Chara Dasha (Jaimini)
- **`get_planet_strength_score(...)`**: Dual-lordship resolver. Scores `(Conjunction Count * 100) + exact_degrees`.
- **`get_stronger_lord_sign(...)`**: Evaluates Scorpio (Mars/Ketu) and Aquarius (Saturn/Rahu) dual rulerships using the strength score.
- **`calculate_chara_years(...)`**: Determines Dasha duration by counting signs from the target sign to its Lord's sign. Odd signs count forward, Even backward (with exceptions for Taurus, Scorpio, Aquarius). Max duration 12 years.
- **`generate_chara_sub_periods(...)`**: Splits parent year into 12 equal months, generating the sub-sequence based on Odd/Even nature of the parent sign.
- **`get_chara_dasha_sequence(...)`**: Maps the 12-sign sequence starting from the Ascendant.

### 4. Narayana Dasha
- **`get_narayana_period(...)`**: Maps distance from sign to lord with (+1) exception for exalted lords and (-1) for debilitated lords.
- **`calculate_narayana_dasha(...)`**: Starts from Ascendant or 7th (whichever is stronger). Progresses based on Odd-Footed sign directionality.

### 5. Drig Dasha
- **`calculate_drig_dasha(...)`**: Derives timeline exclusively from Jaimini Rashi Aspects, grouping trines.

### 6. Shoola Dasha
- **`calculate_shoola_dasha(...)`**: Death-inflicting Dasha. Fixed 9-year duration per sign. Starts from Ascendant or 7th.

### 7. Kaalachakra Dasha
- **`calculate_kaala_chakra_dasha(...)`**: 
  1. Identifies if the Nakshatra Pada maps to the "Savya" (Forward) or "Apsavya" (Reverse) cycle sequences.
  2. Calculates proportional balance.
  3. Traces the Gatis (Movement Jumps): "Normal", "Atichara" (Fast), "Mandagati" (Slow), "Stambhana" (Stopped).

### 8. Conditional Dashas (Verification Engine)
- **`check_condition_dashas(...)`**: Evaluates specific birth conditions (Shukla/Krishna Paksha, Sun/Moon Hora, Day/Night birth, Vargottama Lagna) to flag which specific conditional dashas are mathematically valid for the native.

### Conditional Dashas 9-20 (The Implementations)
Each function identifies the starting Nakshatra (or sign), calculates the modulus offset, extracts the specific duration order from `constants.py`, and spins up a proportional timeline via `generate_conditional_sub_periods`.
- **`get_sthira_dasha`**: Evaluates lords of 6, 8, 12. Fixed years based on Modality.
- **`calculate_navamsha_dasha`**: Count from Sign to Lord in D9 Navamsa chart.
- **`calculate_mandooka_dasha`**: "Frog Jump" sequences skipping 3 signs.
- **`calculate_ashtottari_dasha`**: 108 years. Uses Ardra-adi specific mappings spanning 28 nakshatras.
- **`calculate_shodashottari_dasha`**: 116 years.
- **`calculate_dwisaptati_dasha`**: 72 years (All lords 9 years).
- **`calculate_dwadashottari_dasha`**: 112 years.
- **`calculate_shat_trimshat_dasha`**: 36 years.
- **`calculate_panchottari_dasha`**: 105 years.
- **`calculate_shatabdika_dasha`**: 100 years.
- **`calculate_chaturashiti_dasha`**: 84 years (All lords 12 years).
- **`calculate_varnada_dasha`**: Sign based progression starting from Varnada Lagna.

---

## File: `astrology/dasha/mudda.py`
- **Purpose**: Tajika (Annual) Dasha system compressing the 120-year Vimshottari cycle into a single year.
- **Function**: `calculate_mudda_dasha(moon_lon, start_date, years_duration)`
- **Logic**:
  1. Locates the active Nakshatra Lord at the exact moment of the Varsha Pravesh (Solar Return).
  2. Calculates the fractional completion of that Nakshatra.
  3. Uses Neelakanthi scaling: Compresses 120 years into `365.242199` days. (`days_per_vim_year = total_days / 120.0`).
  4. Generates a 1-year timeline stepping sequentially through the 9 Vimshottari lords.
