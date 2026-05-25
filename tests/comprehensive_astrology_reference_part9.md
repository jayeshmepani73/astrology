# Comprehensive Codebase Reference - Part 10: Signs Knowledge Base & KP System

This section provides a breakdown of the structural schema used in the Zodiac Signs knowledge base and a line-by-line detailed logic explanation of the Krishnamurti Paddhati (KP) astrological engine.

---

## File: `astrology/knowledge/signs.py`
- **Purpose**: Exhaustive encyclopedic database for the 12 Zodiac Signs (Rashis).
- **Structure**: A dictionary `ZODIAC_SIGNS` keyed by integers `0` to `11` (Aries to Pisces).
- **Components Tracked for EVERY Sign (0-11 without skipping)**:
  - `name`, `sanskrit_name`, `synonyms` (Extensive list of classical names like Aja, Viswa for Aries).
  - `ruler`: Primary planetary lord and citations.
  - `element` (Agni, Prithvi, Vayu, Jala), `modality` (Chara, Sthira, Dvisvabhava), `polarity` (Odd/Male vs Even/Female).
  - `body_part`: Specific physiological correlation (e.g., Head, Knees) and Nadi notes on physical manifestations.
  - `symbol` & `nature`: Detailed array of classical classifications (e.g., Prishthodaya/Shirshodaya, Biped/Quadruped, Varna, Guna, Direction, Color, Strength Time, Barren/Fruitful).
  - `purushartha`: Primary life goal (Dharma, Artha, Kama, Moksha).
  - `guna_breakdown`: Primary and Secondary Gunas (e.g., Rajas + Sattva).
  - `deities`: Associated Rishi, Devata, and Shrestha Deity (e.g., Atri, Skanda).
  - `internal_organs`: Extensive medical array listing exact physiological components (e.g., Brain, Pituitary gland, Aorta).
  - `residence`: Environmental mapping (e.g., Mountains, Forests, Markets).
  - `descriptive_traditions`: Literal text summaries from classical texts (BPHS, Jaimini, Garga Hora, Lomasa Samhita, Vyasa Hora, Kasyapa Hora, Nadi texts).
  - `attributes`: 
    - `physical`: Stature, face, complexion, marks, Ayurvedic constitution.
    - `diseases`: Specific pathological vulnerabilities.
    - `psychological`: Detailed arrays of Strengths and Weaknesses, mental style, emotional pattern.
    - `spiritual`: Karmic lesson, path, and Nadi past-life insight.
  - `destiny_patterns`: General life themes, environments, specific professions, and marriage/compatibility dynamics.
  - `planetary_nuances`: Exaltation, Debilitation, and Moolatrikona boundaries and effects. Friendly, Neutral, and Enemy planets.
  - `drekkanas`: Literal descriptive text for the First, Second, and Third Drekkanas (10-degree segments) sourced from Brihat Jataka Ch. 27.
  - `symbolic_associations`: Direction, Color, Time Strength, Guna, Varna, Rising Type, and exact Udaya Kala (Rising time in Vighatikas).

---

## File: `astrology/kp/__init__.py`
- **Purpose**: Exposes the Krishnamurti Paddhati (KP) module directory.
- **Content**: Exports functions from `engine.py` (e.g., `kp_sub_and_sublord`, `calculate_all_kp_significators`, `get_node_agents`).

---

## File: `astrology/kp/aspects.py`
- **Purpose**: Calculates custom planetary and house cusp aspects utilizing Western geometric orbs specifically calibrated for the KP System.
- **Imports**: `get_western_aspect_type` from standard aspects, `KP_ASPECTS`.

### Function: `calculate_planetary_aspects(planets, max_orb=6.0)`
- **Logic**:
  1. Extracts a sorted list of planet names to avoid random ordering.
  2. Iterates over all `p1` (source) and `p2` (target) pairs. Excludes self-comparison.
  3. Computes the absolute shortest angular distance `diff = get_angle_diff(lon1, lon2)`.
  4. Passes `diff` to `get_aspect_type` which evaluates against standard KP orbs (Conjunction, Sextile, Square, Trine, Opposition).
  5. If an aspect is found within the `max_orb`, appends a dictionary object `{"Planet": p1, "Type": name, "Target": p2, "Orb": orb}`.
- **Returns**: A list of valid aspect dictionaries. Note: It purposefully generates permutations (A->B and B->A) to allow easy filtering by subject planet.

### Function: `calculate_house_aspects(cusps, planets, max_orb=6.0)`
- **Logic**:
  1. Computes aspects cast BY Planets ONTO specific House Cusps.
  2. Iterates over sorted planets.
  3. Iterates over the 12 `cusps` longitudes.
  4. Calculates distance `diff`.
  5. If aspect exists, appends dictionary `{"Planet": p, "Type": name, "House": h_num, "Orb": orb}`.

---

## File: `astrology/kp/engine.py`
- **Purpose**: The core Krishnamurti Paddhati computational engine. It accurately divides the zodiac down to the Sub and Sub-Sub lord level using exact Vimshottari proportional math, calculates hierarchical significators (A,B,C,D levels), evaluates Ruling Planets, and generates specific 1-249 Horary charts.

### Function: `kp_sub_and_sublord(lon_deg)`
- **Logic**:
  1. **Star Lord**: Normalizes longitude. Finds the exact Nakshatra index. Extracts the `star_lord` (ruler of the Nakshatra).
  2. Computes exactly how many minutes have elapsed inside the current 13°20' Nakshatra span (`min_in_nak`).
  3. **Sub Lord**: The Nakshatra is divided into 9 unequal sub-parts. Their sizes are strictly proportional to the planet's Vimshottari Dasha years (e.g., Venus sub is largest, Sun is smallest). 
  4. The sequence of sub-lords starts with the `star_lord` itself and proceeds in standard Vimshottari order.
  5. Iterates through the 9 proportional spans, accumulating `cur` until `cur + span` exceeds the `min_in_nak`. Sets `sub_lord`.
  6. Computes exactly how many minutes have elapsed inside this specific Sub-lord's span (`min_into_sub`).
  7. **Sub-Sub Lord**: Takes the identified `sub_span` and divides it into 9 further microscopic sub-sub-parts, again proportionally starting with the `sub_lord` itself.
  8. Iterates to find the `sub_sub_lord`.
- **Returns**: Dictionary with Sign Lord, Star Lord, Nakshatra, Sub Lord, Sub-Sub Lord, and exact minute metrics.

### Function: `get_node_agents(planets, h_map)`
- **Logic**: Implements KP node-proxy rules.
  1. Nodes (Rahu/Ketu) act as powerful agents for the planets they represent.
  2. Identifies the Sign Lord of the sign the Node occupies. Adds to agent set.
  3. Iterates over all other planets. If a planet is closely conjunct the Node (same sign + orb check), it is added to the agent set.
- **Returns**: Dictionary mapping `"Rahu"` and `"Ketu"` to lists of the planets they act as proxies for.

### Function: `calculate_all_kp_significators(planets, cusps, h_map)`
- **Logic**: Evaluates the 4 hierarchical grades of KP significators for every house.
  1. Pre-calculates the Star Lord (Nakshatra lord) for every planet.
  2. **Level A (Strongest)**: Planets situated in the stars of occupants of the house.
  3. **Level B**: Planets physically occupying the house.
  4. **Level C**: Planets situated in the stars of the owner (lord) of the house.
  5. **Level D (Weakest)**: The owner (lord) of the house itself.
- **Returns**: Dictionary keyed by house number (1-12), containing lists for A, B, C, D levels.

### Function: `get_day_lord(dt, lat, lon)`
- **Logic**: Fetches sunrise for the location. If birth is before sunrise, subtracts 1 day. Returns the astrological ruler of the weekday.

### Function: `calculate_kp_ruling_planets(...)`
- **Logic**: 
  1. Identifies the 5 Primary RPs: Ascendant Star Lord, Ascendant Sign Lord, Moon Star Lord, Moon Sign Lord, and Day Lord.
  2. Identifies Node Proxies: If Rahu/Ketu are conjoined with an RP, aspected by an RP, or sit in the sign of an RP, the Node mathematically REPLACES/ACCOMPANIES the RP.
- **Returns**: Detailed report isolating Primary RPs, Active Node Agents, and a unified ordered list.

### Function: `generate_kp_horary_table()`
- **Logic**: Generates the standard KP 1-249 seed table. It iterates over the 27 Nakshatras and divides each into 9 Sub-lords. If a sub-lord's mathematical span crosses a 30-degree Zodiac sign boundary, it is split into two separate seeds, resulting in exactly 249 seeds.

### Function: `calculate_kp_horary_chart(seed, dt, lat, lon)`
- **Logic**:
  1. Looks up the target starting longitude from the `generate_kp_horary_table`.
  2. Implements the specific **KP New Ayanamsa (Balachandran Formula)** which slightly differs from standard Lahiri.
  3. Configures JPL Moshier Ephemeris with the custom Ayanamsa.
  4. Performs a time-search iterating through hours of the day to find the exact moment the local Ascendant reaches the target longitude.
- **Returns**: The generated horary chart data.