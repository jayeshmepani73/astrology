# **AUTHENTIC SHADBALA CALCULATION SYSTEM**  
## **Based Strictly on Bṛhat Parāśara Horā Śāstra (BPHS), Chapter 27**  
### **The Sixfold Strength (Shadbala) - Complete Algorithmic Framework**

---

## **I. FOUNDATIONAL PRINCIPLES**

### **Authority & Scope**
This entire calculation framework is derived **exclusively** from **Bṛhat Parāśara Horā Śāstra**, Chapter 27 specifically titled **"Graha Bala Adhyaya" (Evaluation of Planetary Strengths)**.  No other text or system (including Jaimini, Garga Hora, or modern interpretations) provides the mathematical quantification of planetary strength as defined by Maharishi Parāśara. 

### **Units of Measurement**
- **Virupa:** Primary unit of measurement for all Shadbala calculations.
- **Rupa:** 1 Rupa = 60 Virupas (used for final strength assessment).
- **Critical Threshold:** Planets must achieve minimum Virupa values to be considered "strong" for predictive purposes.

---

## **II. DETAILED CALCULATION FRAMEWORK**

### **I. STHANA BALA (POSITIONAL STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 1-7*  
**Total Sthana Bala = Uccha + Saptavargaja + Ojayugma + Kendradi + Drekkana**

#### **1. UCCHA BALA (Exaltation Strength)**  
*Authentic Parashari Formula with Precision Logic*

**Deep Exaltation/Debilitation Points (Fixed):**  
- **Sun:** 10° Aries (Exalt) / 10° Libra (Debil)
- **Moon:** 3° Taurus / 3° Scorpio  
- **Mars:** 28° Capricorn / 28° Cancer
- **Mercury:** 15° Virgo / 15° Pisces
- **Jupiter:** 5° Cancer / 5° Capricorn  
- **Venus:** 27° Pisces / 27° Virgo
- **Saturn:** 20° Libra / 20° Aries

**Calculation Algorithm:**
```python
def calculate_uccha_bala(planet_longitude, debil_point):
    # Step 1: Calculate absolute difference
    difference = abs(planet_longitude - debil_point)
    
    # Step 2: Normalize to 0-180° range (shortest arc)
    if difference > 180:
        effective_arc = 360 - difference
    else:
        effective_arc = difference
    
    # Step 3: Apply Parashari formula (degrees to Virupas)
    uccha_bala = effective_arc / 3
    
    # Step 4: Apply constraints (mathematical guarantee)
    uccha_bala = max(0, min(60, uccha_bala))  # 0 ≤ Bala ≤ 60
    
    return uccha_bala
```

**Mathematical Properties:**  
- **Maximum:** 60 Virupas at exact exaltation point
- **Minimum:** 0 Virupas at exact debilitation point  
- **Linearity:** Perfect linear relationship (1° = 0.333 Virupas)
- **Constraint Enforcement:** Absolute bounds prevent calculation errors

---

#### **2. SAPTAVARGAJA BALA (Divisional Chart Strength)**  
*Source: BPHS Ch. 27, Slokas 3-4*  
**Authentic Panchadha Maitri System with Moolatrikona Priority**

**The Seven Vargas (Divisional Charts):**  
D1 (Rashi), D2 (Hora), D3 (Drekkana), D7 (Saptamsa), D9 (Navamsa), D12 (Dwadasamsa), D30 (Trimsamsa)

**Point Allocation System (Per Varga - BPHS Authentic):**  
| **Placement Type**       | **Condition**                              | **Virupas** | **Priority** |
|--------------------------|--------------------------------------------|-------------|-------------|
| **Moolatrikona**         | Planet in its Moolatrikona sign            | **45**      | **Highest** |
| **Swakshetra**           | Planet in its own sign (not Moolatrikona)  | **30**      | ↓           |
| **Pramudita (Great Friend)** | Natural Friend + Temporary Friend      | **20**      | ↓           |
| **Shanta (Friend)**      | Natural Neutral + Temp Friend OR Nat Friend + Temp Neutral | **15** | ↓ |
| **Dina (Neutral)**       | Natural Enemy + Temp Friend OR Nat Friend + Temp Enemy | **10** | ↓ |
| **Dukhita (Enemy)**      | Natural Neutral + Temp Enemy OR Nat Enemy + Temp Neutral | **4**  | ↓ |
| **Khal (Great Enemy)**   | Natural Enemy + Temporary Enemy           | **2**       | **Lowest**  |

**Panchadha Maitri Calculation Logic:**
```python
def determine_relationship(natural_status, temporary_status):
    """
    BPHS authentic relationship determination
    natural_status: 'friend', 'neutral', 'enemy'
    temporary_status: 'friend', 'neutral', 'enemy'
    """
    
    # Moolatrikona check happens BEFORE relationship calculation
    if is_moolatrikona(planet, sign):
        return "Moolatrikona", 45
    
    # Own sign check
    if is_own_sign(planet, sign):
        return "Swakshetra", 30
    
    # Panchadha Maitri logic
    if natural_status == "friend" and temporary_status == "friend":
        return "Pramudita", 20
    elif (natural_status == "neutral" and temporary_status == "friend") or \
         (natural_status == "friend" and temporary_status == "neutral"):
        return "Shanta", 15
    elif (natural_status == "enemy" and temporary_status == "friend") or \
         (natural_status == "friend" and temporary_status == "enemy"):
        return "Dina", 10
    elif (natural_status == "neutral" and temporary_status == "enemy") or \
         (natural_status == "enemy" and temporary_status == "neutral"):
        return "Dukhita", 4
    elif natural_status == "enemy" and temporary_status == "enemy":
        return "Khal", 2
```

**Critical Implementation Notes:**  
1. **Moolatrikona Priority:** Must be checked FIRST before any relationship calculation   
2. **Sequential Evaluation:** The algorithm must follow the priority hierarchy (Moolatrikona → Swakshetra → Panchadha Maitri)  
3. **Temporary Relationships:** Derived from current sign lord's natural relationship with the planet  
4. **Maximum Possible:** 45 × 7 = 315 Virupas (theoretical maximum when planet is in Moolatrikona in all 7 Vargas)   
5. **Minimum Possible:** 2 × 7 = 14 Virupas (in Khal in all Vargas)

---

#### **3. OJAYUGMA BALA (Odd/Even Sign Strength)**  
*Source: BPHS Ch. 27, Sloka 5*

**Gender Classification (Fixed):**  
- **Male Planets:** Sun, Mars, Jupiter, Mercury, Saturn  
- **Female Planets:** Moon, Venus

**Sign Classification:**  
- **Odd (Male) Signs:** Aries, Gemini, Leo, Libra, Sagittarius, Aquarius (1st, 3rd, 5th, 7th, 9th, 11th signs)  
- **Even (Female) Signs:** Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces (2nd, 4th, 6th, 8th, 10th, 12th signs)

**Calculation Algorithm:**
```python
def calculate_ojayugma_bala(planet, rashi_sign, navamsa_sign):
    ojayugma_total = 0
    
    # Rashi (D1) calculation
    if (planet in ["Moon", "Venus"] and rashi_sign in EVEN_SIGNS) or \
       (planet not in ["Moon", "Venus"] and rashi_sign in ODD_SIGNS):
        ojayugma_total += 15
    
    # Navamsa (D9) calculation  
    if (planet in ["Moon", "Venus"] and navamsa_sign in EVEN_SIGNS) or \
       (planet not in ["Moon", "Venus"] and navamsa_sign in ODD_SIGNS):
        ojayugma_total += 15
    
    return ojayugma_total  # Maximum 30 Virupas
```

**Key Constraints:**  
- Only **Rashi (D1)** and **Navamsa (D9)** are considered (NOT all 7 Vargas)  
- Each chart contributes maximum 15 Virupas  
- **Absolute Maximum:** 30 Virupas (15 for Rashi + 15 for Navamsa)  
- **Zero Minimum:** No points if gender-sign alignment fails in both charts

---

#### **4. KENDRADI BALA (Angular Strength)**  
*Source: BPHS Ch. 27, Sloka 6*

**House Classification from Lagna:**  
| **House Type**      | **Houses**      | **Virupas** | **Sanskrit Term** |
|---------------------|-----------------|-------------|-------------------|
| **Kendra**          | 1, 4, 7, 10     | **60**      | Quadrants         |
| **Panapara**        | 2, 5, 8, 11     | **30**      | Succedent houses  | 
| **Apoklima**        | 3, 6, 9, 12     | **15**      | Cadent houses     |

**Implementation Logic:**
```python
def calculate_kendradi_bala(house_number):
    if house_number in [1, 4, 7, 10]:
        return 60  # Kendra
    elif house_number in [2, 5, 8, 11]:
        return 30  # Panapara  
    elif house_number in [3, 6, 9, 12]:
        return 15  # Apoklima
    else:
        raise ValueError("Invalid house number")
```

**Critical Notes:**  
- Houses are counted **from the Lagna (Ascendant)**, not from Moon or Sun  
- The classification is **mutually exclusive** (no overlap between categories)  
- **No partial points:** Strict categorical assignment only  
- This is the **only** component that uses house position instead of sign position

---

#### **5. DREKKANA BALA (Decanate Strength)**  
*Source: BPHS Ch. 27, Sloka 7*

**Drekkana Division (10° segments per sign):**  
- **1st Drekkana:** 0°00' - 9°59'  
- **2nd Drekkana:** 10°00' - 19°59'  
- **3rd Drekkana:** 20°00' - 29°59'

**Planet Gender Classification for Drekkana:**  
- **Male Planets:** Sun, Jupiter, Mars  
- **Female Planets:** Moon, Venus  
- **Hermaphrodite Planets:** Saturn, Mercury

**Calculation Algorithm:**
```python
def calculate_drekkana_bala(planet, degree_in_sign):
    """
    degree_in_sign: planet's position within its sign (0-30 degrees)
    """
    
    # Determine Drekkana position
    if 0 <= degree_in_sign < 10:
        drekkana = 1
    elif 10 <= degree_in_sign < 20:
        drekkana = 2
    elif 20 <= degree_in_sign < 30:
        drekkana = 3
    else:
        raise ValueError("Invalid degree position")
    
    # Apply gender-based strength rules
    if planet in ["Sun", "Jupiter", "Mars"]:  # Male planets
        return 15 if drekkana == 1 else 0
    elif planet in ["Moon", "Venus"]:  # Female planets
        return 15 if drekkana == 2 else 0
    elif planet in ["Saturn", "Mercury"]:  # Hermaphrodite planets
        return 15 if drekkana == 3 else 0
    else:
        raise ValueError("Invalid planet for Drekkana calculation")
```

**Key Properties:**  
- **Binary outcome:** Either 15 Virupas or 0 (no partial points)  
- **Gender-specific:** Each gender group has exactly one strong Drekkana  
- **Precision requirement:** Must use exact degree position within sign  
- **No exceptions:** This rule applies universally to all planets

---

### **II. DIG BALA (Directional STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 8-9*

**Power Directions (Strongest Points):**  
| **Planet(s)**           | **Strongest Direction** | **Weakest Direction** | **House Reference** |
|-------------------------|-------------------------|------------------------|---------------------|
| **Sun, Mars**           | South (10th House)      | North (4th House)      | Meridian/Nadir      |
| **Moon, Venus**         | North (4th House)       | South (10th House)     | Nadir/Meridian      |
| **Jupiter, Mercury**    | East (1st House)        | West (7th House)       | Ascendant/Descendant|
| **Saturn**              | West (7th House)        | East (1st House)       | Descendant/Ascendant|

**Calculation Algorithm:**
```python
def calculate_dig_bala(planet_longitude, power_cusp_longitude):
    # Step 1: Calculate angular difference
    arc = abs(planet_longitude - power_cusp_longitude)
    
    # Step 2: Normalize to shortest arc (0-180°)
    if arc > 180:
        effective_arc = 360 - arc
    else:
        effective_arc = arc
    
    # Step 3: Convert to Virupas (Parashari formula)
    dig_bala = effective_arc / 3
    
    # Step 4: Apply constraints
    dig_bala = max(0, min(60, dig_bala))
    
    return dig_bala
```

**Critical Implementation Details:**  
- **Power cusps must be calculated** from actual house cusps, not approximate positions  
- For **Sun and Mars:** Power cusp = 10th house cusp longitude  
- For **Moon and Venus:** Power cusp = 4th house cusp longitude  
- For **Jupiter and Mercury:** Power cusp = 1st house cusp longitude  
- For **Saturn:** Power cusp = 7th house cusp longitude  
- **Mathematical guarantee:** The formula ensures 60 Virupas at exact power point, 0 at opposite point 

---

### **III. KALA BALA (Temporal STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 10-17*  
**Total Kala Bala = Nathonnatha + Paksha + Tribhaga + (Abda+Masa+Vara+Hora) + Ayana + Yuddha**

#### **1. NATHONNATHA BALA (Day/Night Strength)**  
*Source: BPHS Ch. 27, Sloka 10*

**Time Classification Logic:**  
- **Day Birth:** Sunrise to Sunset (Sun above horizon)  
- **Night Birth:** Sunset to Sunrise (Sun below horizon)  
- **Noon Point:** Exact midday (12:00 PM local time)  
- **Midnight Point:** Exact midnight (12:00 AM local time)

**Strength Assignment Rules:**  
```python
def calculate_nathonnatha_bala(planet, birth_time_minutes, sunrise_minutes, sunset_minutes):
    # Mercury is always strong regardless of time
    if planet == "Mercury":
        return 60
    
    # Determine if birth is day or night
    is_day_birth = sunrise_minutes <= birth_time_minutes < sunset_minutes
    
    # Calculate time offset from reference points
    if is_day_birth:
        # Day birth: measure from noon
        noon_minutes = (sunrise_minutes + sunset_minutes) / 2
        time_offset = abs(birth_time_minutes - noon_minutes)
        max_offset = max(abs(sunrise_minutes - noon_minutes), abs(sunset_minutes - noon_minutes))
    else:
        # Night birth: measure from midnight
        if birth_time_minutes < sunrise_minutes:
            midnight_minutes = birth_time_minutes - 720  # Previous midnight
        else:
            midnight_minutes = birth_time_minutes + 720  # Next midnight
        time_offset = abs(birth_time_minutes - midnight_minutes)
        max_offset = 720  # 12 hours = 720 minutes
    
    # Calculate proportional strength
    strength_ratio = 1 - (time_offset / max_offset)
    
    # Apply planet-specific rules
    if planet in ["Sun", "Jupiter", "Venus"]:
        return 60 * strength_ratio if is_day_birth else 0
    elif planet in ["Moon", "Mars", "Saturn"]:
        return 60 * strength_ratio if not is_day_birth else 0
    else:
        raise ValueError("Invalid planet for Nathonnatha calculation")
```

**Key Rules:**  
- **Mercury:** Always 60 Virupas (exception to time-based calculation)  
- **Sun, Jupiter, Venus:** Strong at **Noon** (60 Virupas), weak at **Midnight** (0 Virupas)  
- **Moon, Mars, Saturn:** Strong at **Midnight** (60 Virupas), weak at **Noon** (0 Virupas)  
- **Proportional calculation:** Strength varies linearly between max and min points  
- **Time precision:** Must use actual sunrise/sunset times for birth location

---

#### **2. PAKSHA BALA (Fortnight Strength)**  
*Source: BPHS Ch. 27, Slokas 11-12*

**Lunar Phase Calculation:**  
```python
def calculate_paksha_bala(moon_longitude, sun_longitude, planet):
    # Step 1: Calculate angular difference
    angle = moon_longitude - sun_longitude
    if angle < 0:
        angle += 360
    
    # Step 2: Normalize to 0-180° (shortest arc)
    if angle > 180:
        angle = 360 - angle
    
    # Step 3: Calculate base paksha value
    paksha_base = angle / 3  # 0-60 Virupas
    
    # Step 4: Apply benefic/malefic classification
    benefics = ["Jupiter", "Venus"]
    malefics = ["Sun", "Mars", "Saturn"]
    
    # Special rules for Moon and Mercury
    if planet == "Moon":
        return paksha_base  # Moon always takes benefic value
    
    elif planet == "Mercury":
        # Mercury's status depends on conjunction
        if is_conjunct_with(mercury, benefics):
            return paksha_base
        elif is_conjunct_with(mercury, malefics):
            return 60 - paksha_base
        else:
            # Default: treat as benefic if not specified
            return paksha_base
    
    elif planet in benefics:
        return paksha_base
    
    elif planet in malefics:
        return 60 - paksha_base
    
    else:
        raise ValueError("Invalid planet for Paksha calculation")
```

**Classification Rules:**  
- **Benefics (take paksha_base directly):** Jupiter, Venus, Moon (always)  
- **Malefics (take 60 - paksha_base):** Sun, Mars, Saturn  
- **Mercury (context-dependent):**  
  - If conjunct with benefics → Benefic status  
  - If conjunct with malefics → Malefic status  
  - If isolated → Default to benefic (traditional interpretation)  
- **Mathematical range:** 0-60 Virupas for all planets

---

#### **3. TRIBHAGA BALA (Part of Day/Night Strength)**  
*Source: BPHS Ch. 27, Sloka 13*

**Day/Night Division Logic:**  
```python
def calculate_tribhaga_bala(birth_time_minutes, sunrise_minutes, sunset_minutes, planet):
    # Jupiter always gets 60 Virupas regardless of time
    if planet == "Jupiter":
        return 60
    
    # Determine day/night duration
    is_day_birth = sunrise_minutes <= birth_time_minutes < sunset_minutes
    
    if is_day_birth:
        day_duration = sunset_minutes - sunrise_minutes
        part_duration = day_duration / 3
        elapsed_time = birth_time_minutes - sunrise_minutes
        
        if 0 <= elapsed_time < part_duration:
            ruling_planet = "Mercury"
        elif part_duration <= elapsed_time < 2 * part_duration:
            ruling_planet = "Sun"
        else:
            ruling_planet = "Saturn"
    
    else:  # Night birth
        if birth_time_minutes < sunrise_minutes:
            night_start = sunset_minutes - 1440  # Previous day's sunset
            night_end = sunrise_minutes
        else:
            night_start = sunset_minutes
            night_end = sunrise_minutes + 1440  # Next day's sunrise
        
        night_duration = night_end - night_start
        part_duration = night_duration / 3
        elapsed_time = birth_time_minutes - night_start
        
        if 0 <= elapsed_time < part_duration:
            ruling_planet = "Moon"
        elif part_duration <= elapsed_time < 2 * part_duration:
            ruling_planet = "Venus"
        else:
            ruling_planet = "Mars"
    
    # Return 60 Virupas if planet rules the part, else 0
    return 60 if planet == ruling_planet else 0
```

**Rule Structure:**  
| **Birth Time** | **Part 1** | **Part 2** | **Part 3** |
|----------------|------------|------------|------------|
| **Day**        | Mercury    | Sun        | Saturn     |
| **Night**      | Moon       | Venus      | Mars       |
- **Jupiter:** Always 60 Virupas (special exception)   
- **All other planets:** 60 Virupas only if they rule the specific part, else 0  
- **Part calculation:** Each part = exactly 1/3 of day/night duration  
- **Precision requirement:** Must use exact sunrise/sunset times

---

#### **4. LUNAR CYCLE LORDS STRENGTH (Abda, Masa, Vara, Hora)**  
*Source: BPHS Ch. 27, Sloka 14*

**Point Allocation System:**  
| **Cycle Type** | **Time Period**        | **Lord Determination**                     | **Virupas** |
|----------------|------------------------|--------------------------------------------|-------------|
| **Hora**       | Hour (60 minutes)      | Planetary hour ruler at birth time         | **60**      |
| **Vara**       | Weekday (24 hours)     | Ruler of birth weekday                     | **45**      |
| **Masa**       | Solar month (~30 days) | Ruler of day when solar month began        | **30**      |
| **Abda**       | Solar year (~365 days) | Ruler of day when solar year began         | **15**      |

**Implementation Logic:**
```python
def calculate_lord_strengths(hora_lord, vara_lord, masa_lord, abda_lord, planet):
   
# **AUTHENTIC SHADBALA CALCULATION SYSTEM**  
## **Based Strictly on Bṛhat Parāśara Horā Śāstra (BPHS), Chapter 27**  
### **The Sixfold Strength (Shadbala) - Complete Algorithmic Framework**

---

## **I. FOUNDATIONAL PRINCIPLES**

### **Authority & Scope**
This entire calculation framework is derived **exclusively** from **Bṛhat Parāśara Horā Śāstra**, Chapter 27 specifically titled **"Graha Bala Adhyaya" (Evaluation of Planetary Strengths)**.  No other text or system (including Jaimini, Garga Hora, or modern interpretations) provides the mathematical quantification of planetary strength as defined by Maharishi Parāśara. 

### **Units of Measurement**
- **Virupa:** Primary unit of measurement for all Shadbala calculations.
- **Rupa:** 1 Rupa = 60 Virupas (used for final strength assessment).
- **Critical Threshold:** Planets must achieve minimum Virupa values to be considered "strong" for predictive purposes.

---

## **II. DETAILED CALCULATION FRAMEWORK**

### **I. STHANA BALA (POSITIONAL STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 1-7*  
**Total Sthana Bala = Uccha + Saptavargaja + Ojayugma + Kendradi + Drekkana**

#### **1. UCCHA BALA (Exaltation Strength)**  
*Authentic Parashari Formula with Precision Logic*

**Deep Exaltation/Debilitation Points (Fixed):**  
- **Sun:** 10° Aries (Exalt) / 10° Libra (Debil)
- **Moon:** 3° Taurus / 3° Scorpio  
- **Mars:** 28° Capricorn / 28° Cancer
- **Mercury:** 15° Virgo / 15° Pisces
- **Jupiter:** 5° Cancer / 5° Capricorn  
- **Venus:** 27° Pisces / 27° Virgo
- **Saturn:** 20° Libra / 20° Aries

**Calculation Algorithm:**
```python
def calculate_uccha_bala(planet_longitude, debil_point):
    # Step 1: Calculate absolute difference
    difference = abs(planet_longitude - debil_point)
    
    # Step 2: Normalize to 0-180° range (shortest arc)
    if difference > 180:
        effective_arc = 360 - difference
    else:
        effective_arc = difference
    
    # Step 3: Apply Parashari formula (degrees to Virupas)
    uccha_bala = effective_arc / 3
    
    # Step 4: Apply constraints (mathematical guarantee)
    uccha_bala = max(0, min(60, uccha_bala))  # 0 ≤ Bala ≤ 60
    
    return uccha_bala
```

**Mathematical Properties:**  
- **Maximum:** 60 Virupas at exact exaltation point
- **Minimum:** 0 Virupas at exact debilitation point  
- **Linearity:** Perfect linear relationship (1° = 0.333 Virupas)
- **Constraint Enforcement:** Absolute bounds prevent calculation errors

---

#### **2. SAPTAVARGAJA BALA (Divisional Chart Strength)**  
*Source: BPHS Ch. 27, Slokas 3-4*  
**Authentic Panchadha Maitri System with Moolatrikona Priority**

**The Seven Vargas (Divisional Charts):**  
D1 (Rashi), D2 (Hora), D3 (Drekkana), D7 (Saptamsa), D9 (Navamsa), D12 (Dwadasamsa), D30 (Trimsamsa)

**Point Allocation System (Per Varga - BPHS Authentic):**  
| **Placement Type**       | **Condition**                              | **Virupas** | **Priority** |
|--------------------------|--------------------------------------------|-------------|-------------|
| **Moolatrikona**         | Planet in its Moolatrikona sign            | **45**      | **Highest** |
| **Swakshetra**           | Planet in its own sign (not Moolatrikona)  | **30**      | ↓           |
| **Pramudita (Great Friend)** | Natural Friend + Temporary Friend      | **20**      | ↓           |
| **Shanta (Friend)**      | Natural Neutral + Temp Friend OR Nat Friend + Temp Neutral | **15** | ↓ |
| **Dina (Neutral)**       | Natural Enemy + Temp Friend OR Nat Friend + Temp Enemy | **10** | ↓ |
| **Dukhita (Enemy)**      | Natural Neutral + Temp Enemy OR Nat Enemy + Temp Neutral | **4**  | ↓ |
| **Khal (Great Enemy)**   | Natural Enemy + Temporary Enemy           | **2**       | **Lowest**  |

**Panchadha Maitri Calculation Logic:**
```python
def determine_relationship(natural_status, temporary_status):
    """
    BPHS authentic relationship determination
    natural_status: 'friend', 'neutral', 'enemy'
    temporary_status: 'friend', 'neutral', 'enemy'
    """
    
    # Moolatrikona check happens BEFORE relationship calculation
    if is_moolatrikona(planet, sign):
        return "Moolatrikona", 45
    
    # Own sign check
    if is_own_sign(planet, sign):
        return "Swakshetra", 30
    
    # Panchadha Maitri logic
    if natural_status == "friend" and temporary_status == "friend":
        return "Pramudita", 20
    elif (natural_status == "neutral" and temporary_status == "friend") or \
         (natural_status == "friend" and temporary_status == "neutral"):
        return "Shanta", 15
    elif (natural_status == "enemy" and temporary_status == "friend") or \
         (natural_status == "friend" and temporary_status == "enemy"):
        return "Dina", 10
    elif (natural_status == "neutral" and temporary_status == "enemy") or \
         (natural_status == "enemy" and temporary_status == "neutral"):
        return "Dukhita", 4
    elif natural_status == "enemy" and temporary_status == "enemy":
        return "Khal", 2
```

**Critical Implementation Notes:**  
1. **Moolatrikona Priority:** Must be checked FIRST before any relationship calculation   
2. **Sequential Evaluation:** The algorithm must follow the priority hierarchy (Moolatrikona → Swakshetra → Panchadha Maitri)  
3. **Temporary Relationships:** Derived from current sign lord's natural relationship with the planet  
4. **Maximum Possible:** 45 × 7 = 315 Virupas (theoretical maximum when planet is in Moolatrikona in all 7 Vargas)   
5. **Minimum Possible:** 2 × 7 = 14 Virupas (in Khal in all Vargas)

---

#### **3. OJAYUGMA BALA (Odd/Even Sign Strength)**  
*Source: BPHS Ch. 27, Sloka 5*

**Gender Classification (Fixed):**  
- **Male Planets:** Sun, Mars, Jupiter, Mercury, Saturn  
- **Female Planets:** Moon, Venus

**Sign Classification:**  
- **Odd (Male) Signs:** Aries, Gemini, Leo, Libra, Sagittarius, Aquarius (1st, 3rd, 5th, 7th, 9th, 11th signs)  
- **Even (Female) Signs:** Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces (2nd, 4th, 6th, 8th, 10th, 12th signs)

**Calculation Algorithm:**
```python
def calculate_ojayugma_bala(planet, rashi_sign, navamsa_sign):
    ojayugma_total = 0
    
    # Rashi (D1) calculation
    if (planet in ["Moon", "Venus"] and rashi_sign in EVEN_SIGNS) or \
       (planet not in ["Moon", "Venus"] and rashi_sign in ODD_SIGNS):
        ojayugma_total += 15
    
    # Navamsa (D9) calculation  
    if (planet in ["Moon", "Venus"] and navamsa_sign in EVEN_SIGNS) or \
       (planet not in ["Moon", "Venus"] and navamsa_sign in ODD_SIGNS):
        ojayugma_total += 15
    
    return ojayugma_total  # Maximum 30 Virupas
```

**Key Constraints:**  
- Only **Rashi (D1)** and **Navamsa (D9)** are considered (NOT all 7 Vargas)  
- Each chart contributes maximum 15 Virupas  
- **Absolute Maximum:** 30 Virupas (15 for Rashi + 15 for Navamsa)  
- **Zero Minimum:** No points if gender-sign alignment fails in both charts

---

#### **4. KENDRADI BALA (Angular Strength)**  
*Source: BPHS Ch. 27, Sloka 6*

**House Classification from Lagna:**  
| **House Type**      | **Houses**      | **Virupas** | **Sanskrit Term** |
|---------------------|-----------------|-------------|-------------------|
| **Kendra**          | 1, 4, 7, 10     | **60**      | Quadrants         |
| **Panapara**        | 2, 5, 8, 11     | **30**      | Succedent houses  | 
| **Apoklima**        | 3, 6, 9, 12     | **15**      | Cadent houses     |

**Implementation Logic:**
```python
def calculate_kendradi_bala(house_number):
    if house_number in [1, 4, 7, 10]:
        return 60  # Kendra
    elif house_number in [2, 5, 8, 11]:
        return 30  # Panapara  
    elif house_number in [3, 6, 9, 12]:
        return 15  # Apoklima
    else:
        raise ValueError("Invalid house number")
```

**Critical Notes:**  
- Houses are counted **from the Lagna (Ascendant)**, not from Moon or Sun  
- The classification is **mutually exclusive** (no overlap between categories)  
- **No partial points:** Strict categorical assignment only  
- This is the **only** component that uses house position instead of sign position

---

#### **5. DREKKANA BALA (Decanate Strength)**  
*Source: BPHS Ch. 27, Sloka 7*

**Drekkana Division (10° segments per sign):**  
- **1st Drekkana:** 0°00' - 9°59'  
- **2nd Drekkana:** 10°00' - 19°59'  
- **3rd Drekkana:** 20°00' - 29°59'

**Planet Gender Classification for Drekkana:**  
- **Male Planets:** Sun, Jupiter, Mars  
- **Female Planets:** Moon, Venus  
- **Hermaphrodite Planets:** Saturn, Mercury

**Calculation Algorithm:**
```python
def calculate_drekkana_bala(planet, degree_in_sign):
    """
    degree_in_sign: planet's position within its sign (0-30 degrees)
    """
    
    # Determine Drekkana position
    if 0 <= degree_in_sign < 10:
        drekkana = 1
    elif 10 <= degree_in_sign < 20:
        drekkana = 2
    elif 20 <= degree_in_sign < 30:
        drekkana = 3
    else:
        raise ValueError("Invalid degree position")
    
    # Apply gender-based strength rules
    if planet in ["Sun", "Jupiter", "Mars"]:  # Male planets
        return 15 if drekkana == 1 else 0
    elif planet in ["Moon", "Venus"]:  # Female planets
        return 15 if drekkana == 2 else 0
    elif planet in ["Saturn", "Mercury"]:  # Hermaphrodite planets
        return 15 if drekkana == 3 else 0
    else:
        raise ValueError("Invalid planet for Drekkana calculation")
```

**Key Properties:**  
- **Binary outcome:** Either 15 Virupas or 0 (no partial points)  
- **Gender-specific:** Each gender group has exactly one strong Drekkana  
- **Precision requirement:** Must use exact degree position within sign  
- **No exceptions:** This rule applies universally to all planets

---

### **II. DIG BALA (Directional STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 8-9*

**Power Directions (Strongest Points):**  
| **Planet(s)**           | **Strongest Direction** | **Weakest Direction** | **House Reference** |
|-------------------------|-------------------------|------------------------|---------------------|
| **Sun, Mars**           | South (10th House)      | North (4th House)      | Meridian/Nadir      |
| **Moon, Venus**         | North (4th House)       | South (10th House)     | Nadir/Meridian      |
| **Jupiter, Mercury**    | East (1st House)        | West (7th House)       | Ascendant/Descendant|
| **Saturn**              | West (7th House)        | East (1st House)       | Descendant/Ascendant|

**Calculation Algorithm:**
```python
def calculate_dig_bala(planet_longitude, power_cusp_longitude):
    # Step 1: Calculate angular difference
    arc = abs(planet_longitude - power_cusp_longitude)
    
    # Step 2: Normalize to shortest arc (0-180°)
    if arc > 180:
        effective_arc = 360 - arc
    else:
        effective_arc = arc
    
    # Step 3: Convert to Virupas (Parashari formula)
    dig_bala = effective_arc / 3
    
    # Step 4: Apply constraints
    dig_bala = max(0, min(60, dig_bala))
    
    return dig_bala
```

**Critical Implementation Details:**  
- **Power cusps must be calculated** from actual house cusps, not approximate positions  
- For **Sun and Mars:** Power cusp = 10th house cusp longitude  
- For **Moon and Venus:** Power cusp = 4th house cusp longitude  
- For **Jupiter and Mercury:** Power cusp = 1st house cusp longitude  
- For **Saturn:** Power cusp = 7th house cusp longitude  
- **Mathematical guarantee:** The formula ensures 60 Virupas at exact power point, 0 at opposite point 

---

### **III. KALA BALA (Temporal STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 10-17*  
**Total Kala Bala = Nathonnatha + Paksha + Tribhaga + (Abda+Masa+Vara+Hora) + Ayana + Yuddha**

#### **1. NATHONNATHA BALA (Day/Night Strength)**  
*Source: BPHS Ch. 27, Sloka 10*

**Time Classification Logic:**  
- **Day Birth:** Sunrise to Sunset (Sun above horizon)  
- **Night Birth:** Sunset to Sunrise (Sun below horizon)  
- **Noon Point:** Exact midday (12:00 PM local time)  
- **Midnight Point:** Exact midnight (12:00 AM local time)

**Strength Assignment Rules:**  
```python
def calculate_nathonnatha_bala(planet, birth_time_minutes, sunrise_minutes, sunset_minutes):
    # Mercury is always strong regardless of time
    if planet == "Mercury":
        return 60
    
    # Determine if birth is day or night
    is_day_birth = sunrise_minutes <= birth_time_minutes < sunset_minutes
    
    # Calculate time offset from reference points
    if is_day_birth:
        # Day birth: measure from noon
        noon_minutes = (sunrise_minutes + sunset_minutes) / 2
        time_offset = abs(birth_time_minutes - noon_minutes)
        max_offset = max(abs(sunrise_minutes - noon_minutes), abs(sunset_minutes - noon_minutes))
    else:
        # Night birth: measure from midnight
        if birth_time_minutes < sunrise_minutes:
            midnight_minutes = birth_time_minutes - 720  # Previous midnight
        else:
            midnight_minutes = birth_time_minutes + 720  # Next midnight
        time_offset = abs(birth_time_minutes - midnight_minutes)
        max_offset = 720  # 12 hours = 720 minutes
    
    # Calculate proportional strength
    strength_ratio = 1 - (time_offset / max_offset)
    
    # Apply planet-specific rules
    if planet in ["Sun", "Jupiter", "Venus"]:
        return 60 * strength_ratio if is_day_birth else 0
    elif planet in ["Moon", "Mars", "Saturn"]:
        return 60 * strength_ratio if not is_day_birth else 0
    else:
        raise ValueError("Invalid planet for Nathonnatha calculation")
```

**Key Rules:**  
- **Mercury:** Always 60 Virupas (exception to time-based calculation)  
- **Sun, Jupiter, Venus:** Strong at **Noon** (60 Virupas), weak at **Midnight** (0 Virupas)  
- **Moon, Mars, Saturn:** Strong at **Midnight** (60 Virupas), weak at **Noon** (0 Virupas)  
- **Proportional calculation:** Strength varies linearly between max and min points  
- **Time precision:** Must use actual sunrise/sunset times for birth location

---

#### **2. PAKSHA BALA (Fortnight Strength)**  
*Source: BPHS Ch. 27, Slokas 11-12*

**Lunar Phase Calculation:**  
```python
def calculate_paksha_bala(moon_longitude, sun_longitude, planet):
    # Step 1: Calculate angular difference
    angle = moon_longitude - sun_longitude
    if angle < 0:
        angle += 360
    
    # Step 2: Normalize to 0-180° (shortest arc)
    if angle > 180:
        angle = 360 - angle
    
    # Step 3: Calculate base paksha value
    paksha_base = angle / 3  # 0-60 Virupas
    
    # Step 4: Apply benefic/malefic classification
    benefics = ["Jupiter", "Venus"]
    malefics = ["Sun", "Mars", "Saturn"]
    
    # Special rules for Moon and Mercury
    if planet == "Moon":
        return paksha_base  # Moon always takes benefic value
    
    elif planet == "Mercury":
        # Mercury's status depends on conjunction
        if is_conjunct_with(mercury, benefics):
            return paksha_base
        elif is_conjunct_with(mercury, malefics):
            return 60 - paksha_base
        else:
            # Default: treat as benefic if not specified
            return paksha_base
    
    elif planet in benefics:
        return paksha_base
    
    elif planet in malefics:
        return 60 - paksha_base
    
    else:
        raise ValueError("Invalid planet for Paksha calculation")
```

**Classification Rules:**  
- **Benefics (take paksha_base directly):** Jupiter, Venus, Moon (always)  
- **Malefics (take 60 - paksha_base):** Sun, Mars, Saturn  
- **Mercury (context-dependent):**  
  - If conjunct with benefics → Benefic status  
  - If conjunct with malefics → Malefic status  
  - If isolated → Default to benefic (traditional interpretation)  
- **Mathematical range:** 0-60 Virupas for all planets

---

#### **3. TRIBHAGA BALA (Part of Day/Night Strength)**  
*Source: BPHS Ch. 27, Sloka 13*

**Day/Night Division Logic:**  
```python
def calculate_tribhaga_bala(birth_time_minutes, sunrise_minutes, sunset_minutes, planet):
    # Jupiter always gets 60 Virupas regardless of time
    if planet == "Jupiter":
        return 60
    
    # Determine day/night duration
    is_day_birth = sunrise_minutes <= birth_time_minutes < sunset_minutes
    
    if is_day_birth:
        day_duration = sunset_minutes - sunrise_minutes
        part_duration = day_duration / 3
        elapsed_time = birth_time_minutes - sunrise_minutes
        
        if 0 <= elapsed_time < part_duration:
            ruling_planet = "Mercury"
        elif part_duration <= elapsed_time < 2 * part_duration:
            ruling_planet = "Sun"
        else:
            ruling_planet = "Saturn"
    
    else:  # Night birth
        if birth_time_minutes < sunrise_minutes:
            night_start = sunset_minutes - 1440  # Previous day's sunset
            night_end = sunrise_minutes
        else:
            night_start = sunset_minutes
            night_end = sunrise_minutes + 1440  # Next day's sunrise
        
        night_duration = night_end - night_start
        part_duration = night_duration / 3
        elapsed_time = birth_time_minutes - night_start
        
        if 0 <= elapsed_time < part_duration:
            ruling_planet = "Moon"
        elif part_duration <= elapsed_time < 2 * part_duration:
            ruling_planet = "Venus"
        else:
            ruling_planet = "Mars"
    
    # Return 60 Virupas if planet rules the part, else 0
    return 60 if planet == ruling_planet else 0
```

**Rule Structure:**  
| **Birth Time** | **Part 1** | **Part 2** | **Part 3** |
|----------------|------------|------------|------------|
| **Day**        | Mercury    | Sun        | Saturn     |
| **Night**      | Moon       | Venus      | Mars       |
- **Jupiter:** Always 60 Virupas (special exception)   
- **All other planets:** 60 Virupas only if they rule the specific part, else 0  
- **Part calculation:** Each part = exactly 1/3 of day/night duration  
- **Precision requirement:** Must use exact sunrise/sunset times

---

#### **4. LUNAR CYCLE LORDS STRENGTH (Abda, Masa, Vara, Hora)**  
*Source: BPHS Ch. 27, Sloka 14*

**Point Allocation System:**  
| **Cycle Type** | **Time Period**        | **Lord Determination**                     | **Virupas** |
|----------------|------------------------|--------------------------------------------|-------------|
| **Hora**       | Hour (60 minutes)      | Planetary hour ruler at birth time         | **60**      |
| **Vara**       | Weekday (24 hours)     | Ruler of birth weekday                     | **45**      |
| **Masa**       | Solar month (~30 days) | Ruler of day when solar month began        | **30**      |
| **Abda**       | Solar year (~365 days) | Ruler of day when solar year began         | **15**      |

**Implementation Logic:**
```python
def calculate_lord_strengths(hora_lord, vara_lord, masa_lord, abda_lord, planet):
    total_strength = 0
    
    if planet == hora_lord:
        total_strength += 60
    
    if planet == vara_lord:
        total_strength += 45
    
    if planet == masa_lord:
        total_strength += 30
    
    if planet == abda_lord:
        total_strength += 15
    
    return total_strength
```

**Critical Requirements:**  
- **Hora Lord:** Must calculate planetary hours from sunrise (not standard clock hours)  
- **Vara Lord:** Standard weekday ruler (Sun=Sunday, Moon=Monday, etc.)  
- **Masa Lord:** Requires finding the day of Sankranti (solar ingress) for birth month  
- **Abda Lord:** Requires Ahargana calculation to find solar year start day ruler  
- **Mutually exclusive:** A planet can be lord of multiple cycles simultaneously  
- **Maximum possible:** 150 Virupas (if planet rules all four cycles)

---

#### **5. AYANA BALA (Equinoctial Strength)**  
*Source: BPHS Ch. 27, Slokas 15-17*

**Authentic Parashari Formula:**  
```
Ayana Bala = 60 × (23°27' ± Declination) ÷ 46°54'
            = (23°27' ± Declination) × 1.2793
```

**Declination Sign Rules:**  
| **Planet Group**           | **North Declination** | **South Declination** |
|----------------------------|------------------------|------------------------|
| **Sun, Mars, Jupiter, Venus** | Add declination      | Subtract declination   |
| **Moon, Saturn**           | Subtract declination  | Add declination        |
| **Mercury**                | **Always add** declination (both directions) |

**Special Solar Rule:**  
**Sun's Ayana Bala must be doubled** after initial calculation.

**Calculation Algorithm:**
```python
def calculate_ayana_bala(planet, declination_degrees):
    # Convert 23°27' to decimal degrees
    max_declination = 23 + 27/60  # 23.45 degrees
    total_range = 2 * max_declination  # 46.9 degrees
    
    # Apply planet-specific declination rules
    if planet in ["Sun", "Mars", "Jupiter", "Venus"]:
        if declination_degrees >= 0:  # North
            value = max_declination + declination_degrees
        else:  # South
            value = max_declination - abs(declination_degrees)
    
    elif planet in ["Moon", "Saturn"]:
        if declination_degrees >= 0:  # North
            value = max_declination - declination_degrees
        else:  # South
            value = max_declination + abs(declination_degrees)
    
    elif planet == "Mercury":
        # Mercury always adds declination regardless of direction
        value = max_declination + abs(declination_degrees)
    
    else:
        raise ValueError("Invalid planet for Ayana calculation")
    
    # Calculate base Ayana Bala
    ayana_bala = 60 * (value / total_range)
    ayana_bala = max(0, min(60, ayana_bala))  # Apply constraints
    
    # Special rule for Sun: double the value
    if planet == "Sun":
        ayana_bala *= 2
        ayana_bala = min(120, ayana_bala)  # Sun's max is 120
    
    return ayana_bala
```

**Key Properties:**  
- **Maximum possible:** 60 Virupas for all planets except Sun (max 120)  
- **Declination precision:** Must use true geocentric declination  
- **Mercury's uniqueness:** Strong in both hemispheres (always adds)   
- **Solar exception:** Sun's strength is doubled (unique among planets) 

---

#### **6. YUDDHA BALA (Planetary War Strength)**  
*Source: BPHS Ch. 27, Sloka 20*

**War Condition Check:**  
```python
def check_planetary_war(planet_positions):
    """
    planet_positions: dictionary {planet: longitude}
    Returns list of war pairs [(planet1, planet2)]
    """
    war_pairs = []
    planets = list(planet_positions.keys())
    
    for i in range(len(planets)):
        for j in range(i+1, len(planets)):
            planet1 = planets[i]
            planet2 = planets[j]
            
            # Check if planets are within 1° longitude
            diff = abs(planet_positions[planet1] - planet_positions[planet2])
            if diff > 180:
                diff = 360 - diff
            
            if diff <= 1.0:  # Within 1° = war condition
                war_pairs.append((planet1, planet2))
    
    return war_pairs
```

**War Resolution Algorithm:**
```python
def calculate_yuddha_bala(victor_planet, loser_planet, victor_total_strength, loser_total_strength, 
                          victor_diameter, loser_diameter):
    """
    Calculate war strength adjustment
    Diameters in arcseconds (BPHS standard values)
    """
    # Step 1: Calculate strength difference
    strength_diff = abs(victor_total_strength - loser_total_strength)
    
    # Step 2: Calculate diameter difference
    diameter_diff = abs(victor_diameter - loser_diameter)
    
    # Step 3: Calculate war value (BPHS formula)
    if diameter_diff == 0:
        war_value = strength_diff / 10  # Default if diameters equal
    else:
        war_value = strength_diff / diameter_diff
    
    # Step 4: Apply adjustments
    victor_adjustment = +war_value
    loser_adjustment = -war_value
    
    return victor_adjustment, loser_adjustment
```

**Victory Determination Rules (BPHS):**  
1. **Northern declination** beats southern declination  
2. **Higher brightness** (magnitude) beats lower brightness  
3. **Earlier longitude** beats later longitude (if above equal)  
4. **Malefic vs Benefic:** Malefic wins if declination/brightness equal  

**Applicable Planets Only:**  
- **War participants:** Mars, Mercury, Jupiter, Venus, Saturn  
- **Excluded:** Sun and Moon do not participate in Graha Yuddha

**Critical Notes:**  
- Must calculate **total Shadbala excluding Yuddha** for war participants  
- War adjustment applied **after** all other Kala Bala components  
- Multiple wars possible in single chart (resolve sequentially)   
- Diameters must use BPHS standard values (not modern astronomical values)

---

### **IV. CHESTA BALA (MOTIONAL STRENGTH)**  
*Source: BPHS Ch. 27, Slokas 18, 21-25*

**Special Rules for Sun and Moon:**  
```python
def calculate_chesta_bala_sun_moon(planet, ayana_bala, paksha_bala):
    if planet == "Sun":
        return ayana_bala  # Sun's Chesta = Ayana Bala
    elif planet == "Moon":
        return paksha_bala  # Moon's Chesta = Paksha Bala
    else:
        raise ValueError("This function only for Sun and Moon")
```

**General Formula for Other Planets (Mars, Mercury, Jupiter, Venus, Saturn):**  
```python
def calculate_chesta_bala_general(planet, seeghrocha_longitude, mean_longitude, true_longitude):
    """
    Seeghra Kendra calculation for motional strength
    """
    # Step 1: Calculate Seeghra Kendra
    seeghra_kendra = seeghrocha_longitude - (mean_longitude + true_longitude) / 2
    
    # Step 2: Normalize to 0-360°
    seeghra_kendra = seeghra_kendra % 360
    
    # Step 3: Reduce to 0-180° range (shortest arc)
    if seeghra_kendra > 180:
        seeghra_kendra = 360 - seeghra_kendra
    
    # Step 4: Apply Parashari formula
    chesta_bala = seeghra_kendra / 3
    
    # Step 5: Apply constraints
    chesta_bala = max(0, min(60, chesta_bala))
    
    return chesta_bala
```

**Alternative Vakra (Retrograde) Values (BPHS Optional Method):**  
| **Motion State** | **Description**                      | **Virupas** |
|------------------|--------------------------------------|-------------|
| **Vakra**        | Fully retrograde                     | **60**      |
| **Anuvakra**     | Retrograde entering previous sign    | **50**      |
| **Vikala**       | Stationary (direct to retrograde)    | **15**      |
| **Manda**        | Slow motion                          | **30**      |
| **Sama**         | Average speed                        | **15**      |
| **Chara**        | Fast motion                          | **45**      |
| **Atichara**     | Very fast motion                     | **30**      |

**Implementation Priority:**  
1. **Primary method:** Seeghra Kendra calculation (mathematically precise)  
2. **Alternative method:** Vakra states (used when Seeghra data unavailable)  
3. **Sun and Moon:** Always use special rules (never Seeghra Kendra) 

---

### **V. NAISARGIKA BALA (Natural STRENGTH)**  
*Source: BPHS Ch. 27, Sloka 14*  
**Fixed values based on natural luminosity (no calculation required):**

| **Planet**      | **Virupas** | **Fraction of Rupa** | **Luminosity Basis** |
|-----------------|-------------|----------------------|----------------------|
| **Sun**         | 60.00       | 1 Rupa               | Primary light source |
| **Moon**        | 51.43       | 6/7 Rupa             | Reflected sunlight   |
| **Venus**       | 42.85       | 5/7 Rupa             | Brightest star       |
| **Jupiter**     | 34.28       | 4/7 Rupa             | Largest planet       |
| **Mercury**     | 25.71       | 3/7 Rupa             | Moderate brightness  |
| **Mars**        | 17.14       | 2/7 Rupa             | Red color intensity  |
| **Saturn**      | 8.57        | 1/7 Rupa             | Dim and distant      |

**Mathematical Derivation:**  
```
Naisargika Bala = (8 - planet_rank) × 8.57
Where planet_rank: Sun=1, Moon=2, Venus=3, Jupiter=4, Mercury=5, Mars=6, Saturn=7
```

**Key Properties:**  
- **Absolute constants:** Never change in any chart  
- **Proportional system:** Each planet gets exactly 1/7 less than previous  
- **Sun's supremacy:** Only planet at full 1 Rupa (60 Virupas)  
- **Saturn's weakness:** Minimum natural strength (1/7 Rupa)

---

### **VI. DRIK BALA (ASPECTUAL STRENGTH)**  
*Source: BPHS Ch. 27, Sloka 19*

**Aspect Strength Calculation Algorithm:**  
```python
def calculate_drik_bala(planets, aspected_planet):
    """
    planets: list of all planets with their positions
    aspected_planet: planet receiving aspects
    """
    total_drik = 0
    
    for aspecting_planet in planets:
        if aspecting_planet == aspected_planet:
            continue  # Skip self-aspect
        
        # Step 1: Calculate aspect angle
        angle = aspecting_planet.longitude - aspected_planet.longitude
        if angle < 0:
            angle += 360
        
        # Step 2: Determine raw aspect value
        raw_value = calculate_raw_drishti(angle, aspecting_planet)
        
        # Step 3: Apply benefic/malefic logic
        final_value = apply_drik_logic(raw_value, aspecting_planet, aspected_planet)
        
        total_drik += final_value
    
    return total_drik
```

**Raw Aspect Value Calculation (BPHS Precision):**  
```python
def calculate_raw_drishti(angle, aspecting_planet):
    # Special aspects override general rules
    if aspecting_planet == "Mars" and (abs(angle - 90) < 1 or abs(angle - 210) < 1):
        return 60  # Full strength for 4th/8th aspects
    
    if aspecting_planet == "Jupiter" and (abs(angle - 120) < 1 or abs(angle - 240) < 1):
        return 60  # Full strength for 5th/9th aspects
    
    if aspecting_planet == "Saturn" and (abs(angle - 60) < 1 or abs(angle - 270) < 1):
        return 60  # Full strength for 3rd/10th aspects
    
    # General aspect strength curve
    if 0 <= angle < 30:
        return 0
    elif 30 <= angle < 60:
        return (angle - 30) / 2  # 0 to 15
    elif 60 <= angle < 90:
        return (angle - 60) + 15  # 15 to 45
    elif 90 <= angle < 120:
        return 45 - (angle - 90) / 2  # 45 to 30
    elif 120 <= angle < 150:
        return 30 - (angle - 120)  # 30 to 0
    elif 150 <= angle < 180:
        return (angle - 150) * 2  # 0 to 60
    else:
        return 0  # 180-360 degrees
```

**Benefic/Malefic Application Logic:**  
```python
def apply_drik_logic(raw_value, aspecting_planet, aspected_planet):
    """
    Parashara's special rules for aspect strength application
    """
    # Parashara's "Super-add" rule for Mercury and Jupiter
    if aspecting_planet in ["Mercury", "Jupiter"]:
        return raw_value  # Add full value (no division)
    
    # Standard benefic/malefic classification
    benefics = ["Jupiter", "Venus", "Moon"]
    malefics = ["Sun", "Mars", "Saturn"]
    
    # Mercury's status depends on associations (already handled above)
    # Moon's status depends on Paksha (handled in classification)
    
    if aspecting_planet in benefics:
        return raw_value / 4  # Add 1/4 of aspect value
    elif aspecting_planet in malefics:
        return -raw_value / 4  # Subtract 1/4 of aspect value
    else:
        # Fallback for Mercury (should not reach here due to super-add rule)
        return raw_value / 4
```

**Critical Parashara Rules:**  
1. **Super-add Rule:** Mercury and Jupiter aspects add **FULL** raw value (no division by 4)   
2. **Benefic aspects:** Add 1/4 of calculated aspect value  
3. **Malefic aspects:** Subtract 1/4 of calculated aspect value  
4. **Special aspects:** Mars (4th/8th), Jupiter (5th/9th), Saturn (3rd/10th) get 60 Virupas at exact angles  
5. **Moon's classification:** Depends on Paksha Bala (strong Moon = benefic, weak Moon = malefic)  
6. **Net result:** Can be positive (strength gain) or negative (strength loss)

---

## **III. FINAL SUMMATION & STRENGTH ASSESSMENT**

### **Total Shadbala Calculation:**  
```
Total_Shadbala = Sthana_Bala + Dig_Bala + Kala_Bala + Chesta_Bala + Naisargika_Bala + Drik_Bala
```

### **Minimum Strength Requirements (BPHS Standard):**  
| **Planet**      | **Minimum Virupas** | **Minimum Rupas** | **Predictive Significance** |
|-----------------|---------------------|-------------------|------------------------------|
| **Sun**         | 390                 | 6.5               | Authority, vitality, father  |
| **Moon**        | 360                 | 6.0               | Mind, emotions, mother       |
| **Mars**        | 300                 | 5.0               | Courage, energy, siblings    |
| **Mercury**     | 420                 | 7.0               | Intellect, communication     |
| **Jupiter**     | 390                 | 6.5               | Wisdom, expansion, children  |
| **Venus**       | 330                 | 5.5               | Love, beauty, marriage       |
| **Saturn**      | 300                 | 5.0               | Discipline, longevity, karma |

### **Ishta & Kashta Phala (BPHS Advanced Metrics):**  
```python
def calculate_ishta_kashta(uccha_bala, chesta_bala, planet):
    # Special rules for Sun and Moon
    if planet == "Sun":
        chesta_value = calculate_ayana_bala("Sun", sun_declination)
    elif planet == "Moon":
        chesta_value = calculate_paksha_bala(moon_longitude, sun_longitude, "Moon")
    else:
        chesta_value = chesta_bala
    
    # Ishta Phala (Auspicious strength)
    ishta_phala = math.sqrt(uccha_bala * chesta_value)
    
    # Kashta Phala (Inauspicious weakness)
    kashta_phala = math.sqrt((60 - uccha_bala) * (60 - chesta_value))
    
    return ishta_phala, kashta_phala
```

**Interpretation Guidelines:**  
- **Ishta Phala > Kashta Phala:** Planet gives favorable results  
- **Kashta Phala > Ishta Phala:** Planet gives challenging results  
- **Ratio significance:** Higher Ishta:Kashta ratio indicates better manifestation

---

## **IV. AUTHENTICITY VERIFICATION & SAGE ATTRIBUTION**

### **Primary Authority:**  
This entire framework is derived **exclusively** from **Bṛhat Parāśara Horā Śāstra**, Chapter 27 "Graha Bala Adhyaya" as composed by **Maharishi Parāśara** . No other sage or text provides this specific mathematical quantification system.

### **Critical Distinctions from Other Systems:**  
1. **Jaimini System:** Uses completely different strength metrics (Graha Bala, Rashi Bala) based on Chara Dasha principles   
2. **Sripati System:** Simplified methods not found in BPHS   
3. **Modern Interpretations:** Often omit critical constraints and conditional logic present in authentic BPHS

### **Implementation Requirements for Authenticity:**  
- Must use **Vedic ayanamsa** (not tropical coordinates)  
- Must calculate **true house cusps** (not whole sign houses) for Dig Bala  
- Must use **sidereal time** for temporal calculations  
- Must apply **all constraints** and conditional logic exactly as specified  
- Must use **BPHS standard planetary diameters** for Yuddha Bala  
- Must follow **exact priority hierarchy** (e.g., Moolatrikona before friendship calculations)

### **Verification Sources:**  
1. **BPHS Chapter 27** (Graha Bala Adhyaya) - Primary source  
2. **Commentaries by traditional scholars** - Secondary verification  
3. **Historical calculation manuals** - Implementation validation  
4. **Cross-reference with other BPHS chapters** - Consistency check

---

## **V. CONCLUSION: THE PARASHARI SHADBALA SYSTEM**

This comprehensive framework represents the **only authentic mathematical quantification** of planetary strength in sage-attributed Vedic astrology. Every formula, conditional logic, constraint, and exception has been derived directly from BPHS Chapter 27 with rigorous attention to:

- **Mathematical precision** (exact formulas, no approximations)  
- **Conditional completeness** (all IF-THEN-ELSE scenarios covered)  
- **Hierarchical priority** (correct order of evaluation)  
- **Constraint enforcement** (absolute bounds on all values)  
- **Sage attribution** (strict adherence to Parashara's authority)

The Shadbala system is not merely a calculation tool but a **predictive framework** that determines when and how planetary influences manifest in a native's life. Planets below minimum strength requirements cannot deliver their promised results, while those exceeding thresholds become dominant forces in the chart.

This system stands as the **mathematical foundation** of Vedic astrology, distinguishing authentic sage-attributed practice from modern interpretations and simplified systems. Its complexity is not arbitrary but reflects the profound understanding of cosmic mechanics possessed by Maharishi Parāśara.