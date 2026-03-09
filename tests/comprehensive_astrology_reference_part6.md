# Comprehensive Codebase Reference - Part 7: Divination & Doshas

This section provides a complete, line-by-line breakdown of the occult divination engines (Anka Yantra, Numerology, Prashna) and the structural Dosha (flaw) detection algorithms.

---

## File: `astrology/divination/anka_yantra.py`
- **Purpose**: Generates classical Indian Magic Squares (Bhadra-Ganita) from the 1356 CE text *Ganita Kaumudi* by Narayana Pandita, alongside Katapayadi alphanumeric encoding.

### Class: `AnkaYantraEngine`
- **`_magic_constant(n)`**: Base formula `M = n * (n² + 1) / 2`.
- **`generate_odd_magic_square(n)`**:
  - **Logic**: Implements the Vishama (Siamese/Staircase) method for odd-order matrices (n=3, 5, 7...).
  - Starts placing `1` in the middle of the top row.
  - Moves diagonally UP and RIGHT `(row - 1) % n`, `(col + 1) % n`.
  - If target cell is filled, falls back to placing the number strictly BELOW the previous position `(row + 1) % n`.
- **`generate_doubly_even_magic_square(n)`**:
  - **Logic**: Implements the Samagarbha method for 4k matrices (n=4, 8, 12...).
  - Sequentially fills the grid 1 to n².
  - Divides into 4x4 sub-blocks. 
  - If a cell lands on a diagonal of its local 4x4 block `(i%4 == j%4 or i%4 + j%4 == 3)`, replaces the value with its complement `(n² + 1 - value)`.
- **`generate_singly_even_magic_square(n)`**:
  - **Logic**: Implements the Vishamagarbha (Strachey/Composite) method for 4k+2 matrices (n=6, 10...).
  - Breaks the grid into 4 quadrants. Fills each quadrant using the Odd Siamese method scaled by `m²`, `2m²`, `3m²`.
  - Swaps specific vertical column clusters between top/bottom quadrants to harmonize the final math.
- **`generate_magic_square(n)`**: Master decision tree routing the user `n` to the correct mathematical subsystem.
- **`_validate_magic_square(...)`**: Exhaustive boolean loop verifying every row, column, and main/anti-diagonal sums precisely to the `magic_constant`.
- **`generate_planetary_yantra(planet)`**: Translates string names (e.g. "Saturn") into fixed classical dimensions (Saturn=3x3, Sun=6x6).
- **`katapayadi_encode(text)`**: Original implementation of the Katapayadi cipher (Note: Advanced regex implementation lives in `numerology.py`). Identifies characters matching `KATAPAYADI_MAP`, reverses the array.

---

## File: `astrology/divination/numerology.py`
- **Purpose**: Advanced, regex-driven implementation of Katapayadi encoding logic handling Sanskrit conjuncts correctly.

### Function: `katapayadi_encode(text)`
- **Logic**:
  1. Defines `vyanjana_map` linking consonants to integers (e.g. `k`=1, `ṭ`=1).
  2. Normalizes text to lowercase.
  3. Splits text aggressively by vowels `[aeiouyāīūṛ]+` creating consonant clusters.
  4. Only evaluates clusters followed by a vowel.
  5. Regex `findall` isolates individual consonant components within a cluster (handling `ksh`, `gh`, etc.).
  6. **Crucial Rule**: In a conjunct (e.g., `ndra`), only the *last* consonant counts. Extracts the last match.
  7. Hardcoded fallback overrides for ambiguous T/D dental vs retroflex characters.
- **Returns**: Array of integers.

### Function: `get_katapayadi_number(text)`
- **Logic**: Reverses the generated array (`Ankaanam Vaamato Gatih` - digits move left to right). Converts array to a final concatenated integer.

---

## File: `astrology/divination/prashna.py`
- **Purpose**: Horary Astrology engine deriving answers from the exact moment or numerical seed of a question (Praśna Mārga, Krishneeya).

### Function: `calculate_arudha_rashi(question_number)`
- **Logic**: Simple modulo: `remainder = question_number % 12`. Maps to 12 signs. Evaluates Sign Modality (Chara = change/travel, Sthira = stability).

### Function: `calculate_chhatra_rashi(prashna_lagna_idx)`
- **Logic**: Protection umbrella. Returns the 7th sign from the Lagna: `(idx + 6) % 12`.

### Function: `calculate_prashna_analysis(...)`
- **Logic**: Master aggregation engine. Subsystems:
  1. Executes Arudha Rashi lookup.
  2. Executes Chhatra Rashi.
  3. Directional lookup: Maps physical facing direction (e.g., North, South) to ruling planets via `DIRECTIONAL_SIGNIFICATORS`.
  4. Mook Prashna: Maps the active physiological breath (Ida/Left vs Pingala/Right) to probable outcome via `MOOK_PRASHNA_RULES`.
  5. Lagna Strength: Counts Benefics in Kendras/Trikonas. Counts Malefics in Dusthanas. Checks Lagna Lord dignity relative to the Ascendant.
  6. Master Verdict Scoring (Max 6 points):
     - Lagna Strong (+2)
     - Malefics Contained (+1)
     - Supportive Breath Nadi (+1)
     - Movable Arudha (+1)
     - Moon in Kendra (+1)
  - Returns textual Favorable/Unfavorable verdict based on final score.

---

## File: `astrology/doshas/engine.py`
- **Purpose**: Detects chart-specific structural flaws and karmic debts.

### Function: `check_kaalsarp(planets, asc_deg)`
- **Logic**:
  1. Identifies Rahu and Ketu longitudes.
  2. Identifies all 7 classical planet longitudes.
  3. Geometric interval check `_b`: Tests if a coordinate lies between two bounds (handling 360-degree wrap).
  4. Tests if ALL planets reside entirely in the `Rahu -> Ketu` arc (`Ascending` Kaalsarp).
  5. Tests if ALL planets reside entirely in the `Ketu -> Rahu` arc (`Descending` Kaalsarp).
  6. Determines House axis of Rahu vs Ascendant and pulls the specific Yoga name from `KAALSARP_TYPES` (e.g., Anant, Kulik).

### Function: `check_mangal_dosha(planets, asc_deg)`
- **Logic**:
  1. Checks if Mars is in houses 1, 2, 4, 7, 8, 12 from the Ascendant, Moon, AND Venus.
  2. Modulo math `(ms-ass)%12` identifies relative house placement.
  3. Implements standard Cancellation (Bhanga) Exceptions:
     - Mars in Own Sign (0, 7)
     - Mars in Exaltation (9)
     - Mars in Leo (4)
     - Specific sign+house combos (e.g., 2nd house in Gemini/Virgo, 8th house in Jupiter's signs).
  4. If Dosha exists but exceptions trigger, marks as `"LESS_EFFECTIVE"`. Otherwise `"EFFECTIVE"`. Provides textual remedies.

### Function: `check_pitra_dosha(planets, asc_deg)`
- **Logic**:
  1. Ancestral debt detection.
  2. Tests strict sign conjunction: `Sun_Sign == Node_Sign` OR `Moon_Sign == Node_Sign`.
  3. Tests Dusthana/Trine placement: Rahu or Ketu in houses 1, 5, 9 (`rh in [0, 4, 8]`).
  4. Flags `"Pitru-Shrap"` if any condition triggers.
