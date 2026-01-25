This document serves as a master synthesis of Sage-Attributed Natal Astrology. It merges the algorithmic rigor of the **Parashari Shadbala** system (from *Bṛhat Parāśara Horā Śāstra*), the sign-based dynamics of the **Jaimini** system, the geometric logic of **Nadi** astrology, and the omenology of the **Samhita** tradition.

All formulas, constants, conditional logic, and theoretical frameworks from the provided source files have been integrated below.

---

# **MASTER ENCYCLOPEDIA OF SAGE-ATTRIBUTED ASTROLOGY**
## **Technical Analysis, Calculation Architectures, and Predictive Logic**

### **1. Epistemological Framework**
The astrological tradition of the subcontinent (*Jyotish Shastra*) is a federation of distinct systems. One must not mix these methodologies indiscriminately.
*   **Parashari:** Focuses on **Planetary Potency** (*Shadbala*) and states (*Avasthas*).
*   **Jaimini:** Focuses on **Sign-Based Dynamics** (*Rashi Drishti*), variable significators (*Chara Karakas*), and Arudhas.
*   **Nadi:** Focuses on **Orbital Geometry**, trinal linking, and time-progression cycles.
*   **Samhita:** Focuses on **Mundane Omenology** (*Nimitta*) and terrestrial mapping.

---

### **2. THE PARASHARI PARADIGM: SHADBALA (Six-Fold Strength)**
*Source: Bṛhat Parāśara Horā Śāstra (BPHS), Chapter 27.*

**Definition:** A quantitative assessment of a planet's potential to deliver results.
**Units:** **Virupa** (Primary unit). **Rupa** (1 Rupa = 60 Virupas).
**Formula:** `Total Shadbala = Sthana + Dig + Kala + Chesta + Naisargika + Drik`

#### **I. STHANA BALA (Positional Strength)**
*Sum of 5 sub-components.*

**1. Uccha Bala (Exaltation Strength)**
Strength based on distance from the Deep Debilitation point.
*   **Deep Exaltation Points:** Sun 10° Ar, Moon 3° Ta, Mars 28° Cp, Merc 15° Vi, Jup 5° Cn, Ven 27° Pi, Sat 20° Li.
*   **Deep Debilitation:** Exactly 180° opposite Exaltation.
*   **Algorithm:**
    1.  `Diff = |Planet_Longitude - Deep_Debilitation|`
    2.  If `Diff > 180`, then `Effective_Arc = 360 - Diff`. Else `Effective_Arc = Diff`.
    3.  `Uccha Bala = Effective_Arc / 3`
    4.  *Constraint:* Max 60 (at Exaltation), Min 0 (at Debilitation).

**2. Saptavargaja Bala (Divisional Strength)**
Strength derived from dignity in 7 Vargas: D1, D2, D3, D7, D9, D12, D30.
*   **Priority Logic:** Check Moolatrikona status first. If not Moolatrikona, calculate **Panchadha Maitri** (Natural + Temporary relationship with the Dispositor of the planet in that Varga).
*   **Scoring Table (Per Varga):**
    *   **Moolatrikona:** 45 Virupas (Highest Priority)
    *   **Swakshetra (Own Sign):** 30 Virupas
    *   **Pramudita (Great Friend):** 20 Virupas
    *   **Shanta (Friend):** 15 Virupas
    *   **Dina (Neutral):** 10 Virupas
    *   **Dukhita (Enemy):** 4 Virupas
    *   **Khal (Great Enemy):** 2 Virupas
*   *Calculation:* Sum scores across all 7 Vargas. (Max theoretical ~315).

**3. Ojayugma Bala (Odd/Even Sign Strength)**
Gender alignment in D1 (Rashi) and D9 (Navamsa).
*   **Classification:**
    *   **Male Planets:** Sun, Mars, Jupiter, Mercury, Saturn.
    *   **Female Planets:** Moon, Venus.
    *   **Odd Signs:** Ar, Ge, Le, Li, Sg, Aq.
    *   **Even Signs:** Ta, Cn, Vi, Sc, Cp, Pi.
*   **Algorithm:**
    *   If Planet is **Female** AND in **Even** Sign (in D1 or D9): +15 Virupas per chart.
    *   If Planet is **Male** AND in **Odd** Sign (in D1 or D9): +15 Virupas per chart.
    *   *Max:* 30 Virupas.

**4. Kendradi Bala (Angular Strength)**
Based on House placement from Lagna (Ascendant).
*   **Kendra** (1, 4, 7, 10): 60 Virupas.
*   **Panapara** (2, 5, 8, 11): 30 Virupas.
*   **Apoklima** (3, 6, 9, 12): 15 Virupas.

**5. Drekkana Bala (Decanate Strength)**
Based on placement in the 1st (0-10°), 2nd (10-20°), or 3rd (20-30°) Drekkana of a sign.
*   **Male Planets** (Sun, Jup, Mar): Strong in **1st** Drekkana (+15).
*   **Female Planets** (Moon, Ven): Strong in **2nd** Drekkana (+15).
*   **Neuter Planets** (Sat, Merc): Strong in **3rd** Drekkana (+15).
*   *Else:* 0 Virupas.

---

#### **II. DIG BALA (Directional Strength)**
Based on proximity to the "Power Cusp."
*   **Power Directions:**
    *   **East (1st House Cusp):** Mercury, Jupiter.
    *   **South (10th House Cusp):** Sun, Mars.
    *   **West (7th House Cusp):** Saturn.
    *   **North (4th House Cusp):** Moon, Venus.
*   **Algorithm:**
    1.  `Arc = |Planet_Long - Power_Cusp_Long|`
    2.  If `Arc > 180`, `Effective_Arc = 360 - Arc`.
    3.  `Dig Bala = Effective_Arc / 3`
    4.  *Max:* 60 Virupas (at Cusp). *Min:* 0 (at opposition).

---

#### **III. KALA BALA (Temporal Strength)**
*Sum of 6 sub-components.*

**1. Nathonnatha Bala (Day/Night)**
*   **Mercury:** Always 60 Virupas.
*   **Day Birth:**
    *   Sun, Jup, Ven (Day Strong): Calculate distance from **Midnight**. Max 60 at Noon.
    *   Moon, Mars, Sat (Night Strong): Calculate distance from **Noon**. Max 60 at Midnight.
*   **Night Birth:**
    *   Sun, Jup, Ven: Weak (calc distance from Midnight).
    *   Moon, Mars, Sat: Strong (calc distance from Noon).
*   *Formula:* `(Time_Difference_From_Weakest_Point / 12_Hours) * 60`.

**2. Paksha Bala (Lunar Phase)**
*   **Angle:** `Moon_Long - Sun_Long`. Normalize to 0-180°.
*   **Base Score:** `Angle / 3`.
*   **Benefic/Malefic Logic:**
    *   **Benefics** (Jup, Ven, Moon): `Score = Base Score`.
    *   **Malefics** (Sun, Mars, Sat): `Score = 60 - Base Score`.
    *   **Mercury Special Rule:** If conjunct a Benefic, treat as Benefic. If isolated or with Malefics, treat as Malefic.

**3. Tribhaga Bala (Day/Night Thirds)**
Divide Day (Sunrise-Sunset) and Night (Sunset-Sunrise) into 3 equal parts.
*   **Jupiter:** Always 60.
*   **Day:** Part 1 (Merc), Part 2 (Sun), Part 3 (Sat).
*   **Night:** Part 1 (Moon), Part 2 (Ven), Part 3 (Mars).
*   *Score:* 60 if born in planet's part, else 0.

**4. Lords Strength (Abda, Masa, Vara, Hora)**
*   **Hora Lord** (Planetary Hour of birth): 60 Virupas.
*   **Vara Lord** (Day of Week Lord): 45 Virupas.
*   **Masa Lord** (Lord of Solar Month/Sankranti day): 30 Virupas.
*   **Abda Lord** (Lord of Solar Year start day): 15 Virupas.

**5. Ayana Bala (Declination Strength)**
*   **Formula:** `Ayana = 60 * (23°27' ± Declination) / 46°54'` (Approx factor: 1.2793).
*   **Direction Logic:**
    *   Sun, Mars, Jup, Ven: Add Declination if **North**, Subtract if **South**.
    *   Moon, Sat: Add Declination if **South**, Subtract if **North**.
    *   Mercury: **Always Add** Declination (Strong in both).
*   **Sun Special Rule:** Multiply Sun's final Ayana score by **2**.

**6. Yuddha Bala (Planetary War)**
*   **Condition:** Two *Tara Grahas* (Mars, Merc, Jup, Ven, Sat) within **1°** longitude. (Sun/Moon do not participate).
*   **Bimba Mana (Diameters in Angulas):** Jup (190.4) > Sat (158.0) > Ven (16.6) > Mars (9.4) > Merc (6.6).
*   **Algorithm:**
    1.  Calculate Total Shadbala (excluding Yuddha) for both.
    2.  `Strength_Diff = |Bala_A - Bala_B|`.
    3.  `Diameter_Diff = |Diameter_A - Diameter_B|`.
    4.  `War_Value = Strength_Diff / Diameter_Diff`.
    5.  **Victor:** Usually planet with Northern declination or earlier longitude.
    6.  **Adjustment:** Victor `+ War_Value`; Loser `- War_Value`.

---

#### **IV. CHESTA BALA (Motional Strength)**
*   **Sun:** = Ayana Bala.
*   **Moon:** = Paksha Bala.
*   **Others:** Based on **Seeghra Kendra** (Position relative to Aphelion/Sun).
*   **Simplified States (Virupas):**
    *   Vakra (Retrograde): 60
    *   Anuvakra (Entering Retro): 30-50
    *   Vikala (Stationary): 15
    *   Manda (Slow): 30
    *   Chara (Fast): 45

#### **V. NAISARGIKA BALA (Natural Strength)**
Fixed values based on luminosity.
*   Sun: 60.00
*   Moon: 51.43
*   Venus: 42.85
*   Jupiter: 34.28
*   Mercury: 25.71
*   Mars: 17.14
*   Saturn: 8.57

#### **VI. DRIK BALA (Aspectual Strength)**
*   **Aspect Angle:** `Aspecting_Planet - Aspected_Planet`.
*   **Raw Value Calculation:**
    *   30°-60°: `(Angle-30)/2`
    *   60°-90°: `(Angle-60)+15`
    *   90°-120°: `45 - (Angle-90)/2`
    *   120°-150°: `30 - (Angle-120)`
    *   150°-180°: `(Angle-150)*2`
*   **Special Full Aspects (Override to 60):** Mars (4th/8th), Jupiter (5th/9th), Saturn (3rd/10th).
*   **Application Logic:**
    *   **Benefic Aspect:** Add `Raw_Value / 4`.
    *   **Malefic Aspect:** Subtract `Raw_Value / 4`.
    *   **"Super-Add" Rule:** If aspecting planet is **Mercury or Jupiter**, Add `Raw_Value` (Full value, do not divide by 4).

---

#### **VII. SHADBALA SUMMARY & REQUIREMENTS**
**Minimum Virupas for "Strong" Status:**
*   Mercury: 420 (7.0 Rupas)
*   Jupiter: 390 (6.5 Rupas)
*   Sun: 390 (6.5 Rupas)
*   Moon: 360 (6.0 Rupas)
*   Venus: 330 (5.5 Rupas)
*   Mars: 300 (5.0 Rupas)
*   Saturn: 300 (5.0 Rupas)

**Derived Metrics:**
*   **Ishta Phala** (Good Results): `sqrt(Uccha_Bala * Chesta_Bala)`
*   **Kashta Phala** (Bad Results): `sqrt((60-Uccha) * (60-Chesta))`
    *   *Note:* For Ishta/Kashta, use Sun's Ayana and Moon's Paksha as their Chesta.

---

### **3. THE JAIMINI SYSTEM**
*Source: Jaimini Upadeśa Sūtras.*

#### **3.1 Chara Karakas (Variable Significators)**
Planets sorted by degree (descending) within their sign.
1.  **Atmakaraka (AK):** Highest degree (Self).
2.  **Amatyakaraka (AmK):** 2nd highest (Career).
3.  **Bhratrukaraka (BK):** 3rd highest (Siblings).
4.  **Matrukaraka (MK):** 4th highest (Mother).
5.  **Putrakaraka (PK):** 5th highest (Children).
6.  **Gnatikaraka (GK):** 6th highest (Rivals).
7.  **Darakaraka (DK):** Lowest degree (Spouse).
*   *Note:* The 7-Karaka scheme is standard. The 8-Karaka scheme includes Rahu if its degree fits.

#### **3.2 Arudha Pada (Projected Image)**
1.  Count signs from House to Lord (`n`).
2.  Count `n` signs from Lord to find Arudha.
3.  **Exceptions:**
    *   If Arudha falls in 1st House (Same sign), move to **10th**.
    *   If Arudha falls in 7th House (Opposite), move to **4th**.

#### **3.3 Jaimini Graha Bala (Distinct from Shadbala)**
A simplified point system:
*   **Moolatrikona Bala:** Exalted (70), Moolatrikona (60), Own (50), Friend (40), Neutral (30), Enemy (20), Debilitated (10).
*   **Amsa Bala:** AK (60), AmK (60), BK (50), MK (40), PK (30), GK (20), DK (10).
*   **Kendra Bala:** Based on position from Atmakaraka (AK). Kendra (60), Panapara (40), Apoklima (20).

#### **3.4 Jaimini Rashi Bala (Sign Strength)**
Used for Chara Dasha duration.
1.  **Chara Bala:** Dual Signs (60) > Fixed (40) > Movable (20).
2.  **Sthira Bala:** +10 for every planet in the sign.
3.  **Drishti Bala:** +60 if aspected by Own Lord, Jupiter, or Mercury.

#### **3.5 Rashi Drishti (Sign Aspects)**
*   **Movable** signs aspect all **Fixed** signs (except adjacent).
*   **Fixed** signs aspect all **Movable** signs (except adjacent).
*   **Dual** signs aspect all other **Dual** signs.

---

### **4. THE NADI METHODOLOGY**
*Sources: Bhrigu Nandi Nadi, Bhrigu Chakra Paddhati.*

#### **4.1 Trinal Linking**
Planets are connected by geometry, not just conjunction.
*   **Directional Triplicities:**
    *   **East:** 1, 5, 9 (Ar, Le, Sg)
    *   **South:** 2, 6, 10 (Ta, Vi, Cp)
    *   **West:** 3, 7, 11 (Ge, Li, Aq)
    *   **North:** 4, 8, 12 (Cn, Sc, Pi)
*   **Connection Rules:** Planets in the same Direction (e.g., Aries and Sagittarius) are linked.
*   **2/12 Connection:** Planet influenced by the one behind it (12th) and in front of it (2nd).

#### **4.2 Bhrigu Chakra Paddhati (BCP)**
A 12-year cycle of consciousness progression.
*   **Cycle:** Age 1 = 1st House, Age 12 = 12th House, Age 13 = 1st House.
*   **Cycle Rulers:**
    *   0-12 Years: Moon
    *   12-24: Mercury
    *   24-36: Venus
    *   36-48: Sun
    *   48-60: Mars
    *   60-72: Jupiter
    *   72-84: Saturn
    *   84-96: Rahu

#### **4.3 Agastya Nadi (Transits)**
Predictive Rule: The transit of Jupiter activates the natal potential of the planets it crosses (e.g., Jupiter transiting natal Mars triggers engineering or conflict).

---

### **5. SAMHITA & MUNDANE ASTROLOGY**

#### **5.1 Kurma Chakra (Tortoise Geography)**
Mapping Nakshatras to geography (Directions) over a tortoise shape.
*   **Logic:** If a Malefic transits a Nakshatra in the "South" group, the southern geographical regions suffer calamity.

#### **5.2 Shakuna Shastra (Omens)**
Based on involuntary twitching (*Spandana*).
*   **Male:** Right side twitch = Auspicious; Left side = Inauspicious.
*   **Female:** Left side twitch = Auspicious; Right side = Inauspicious.

---

### **6. LOMASA & HORA SHASTRAS**

#### **6.1 Lomasa Samhita (Degree-Based Age)**
*   **Logic:** `Age of Event = Planet's Degree (Integer)`.
*   *Example:* Venus at 25°30' -> Significant Venus event at age 25 or 26.
*   **Longevity Modifiers:** Exalted (+7 years), Own (+4), Enemy (-3), 8th House (-13).

#### **6.2 Kashyapa Hora (Planetary Hours)**
*   **Order:** Slowest to Fastest (Saturn -> Jupiter -> Mars -> Sun -> Venus -> Mercury -> Moon).
*   **Predictive Matrix:**
    *   **Sun Hora:** Government work.
    *   **Mars Hora:** Litigation/War (Avoid marriage).
    *   **Jupiter Hora:** Marriage/Finance (Best for all).

---

### **7. IMPLEMENTATION CHECKLIST**
For accurate calculation:
1.  **Ayanamsa:** Use Sidereal (Vedic) Ayanamsa (e.g., Lahiri/Chitrapaksha).
2.  **Coordinates:** Use Geocentric Ecliptic Longitude.
3.  **Cusps:** For Dig Bala, use exact House Cusps (Bhava Chalit), not just Rashi centers.
4.  **Moolatrikona:** In Saptavargaja, always check Moolatrikona status *before* calculating friendship scores.
5.  **Mercury:** Implement dynamic Benefic/Malefic status for Paksha and Drik Bala logic.
6.  **Sun:** Ensure Ayana Bala is doubled.
7.  **Yuddha:** Only calculate for Tara Grahas within 1°. Ensure correct diameter constants are used.