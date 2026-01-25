### Key Points on Shadbala Calculations
- Shadbala, the sixfold planetary strength system, originates exclusively from *Bṛhat Parāśara Horā Śāstra* (BPHS) Chapter 27, quantifying planetary power in Virupas (60 Virupas = 1 Rupa). It assesses a planet's ability to deliver results, with minimum thresholds for "strong" status varying by planet.
- Research suggests BPHS is the authoritative source; variations in other texts like *Jaimini Sutras* use qualitative Graha Bala (based on Atmakaraka and sign types) rather than Shadbala's mathematical framework. Avoid mixing systems.
- Calculations involve precise conditionals: exaltation arcs, dispositor relationships, time-based strengths, and aspects. Evidence leans toward BPHS's original slokas for scores (e.g., Saptavargaja: 45 for Moolatrikona, down to 2 for great enemy), though some interpretations adjust for proportionality.
- Controversies include minor formula variations (e.g., Ayana Bala declination handling), but core logics remain consistent across authentic translations. Always verify with birth data for accuracy.

#### Overview of Components
Shadbala = Sthana Bala + Dig Bala + Kala Bala + Chesta Bala + Naisargika Bala + Drik Bala. Use for predictions: stronger planets yield better results in their domains.

#### Minimum Strength Requirements (Virupas)
- Sun/Jupiter: 390 (6.5 Rupas)
- Moon: 360 (6 Rupas)
- Venus: 330 (5.5 Rupas)
- Mars/Saturn: 300 (5 Rupas)
- Mercury: 420 (7 Rupas)

For derived metrics like Ishta (auspicious) and Kashta (inauspicious) Phala, see detailed survey below.

#### Practical Application
In analysis, compare totals to minima; consider context like house placement. Tools like Vedic software can compute, but manual verification ensures fidelity to BPHS.

---

### Comprehensive Breakdown of Shadbala Calculations in Sage-Attributed Natal Astrology

This in-depth survey synthesizes the Shadbala framework strictly from sage-attributed sources, primarily *Bṛhat Parāśara Horā Śāstra* (BPHS) Chapter 27 (Graha Bala Adhyaya), the definitive text for quantitative planetary strength. Other listed texts, such as *Jaimini Upadeśa Sūtras* (foundation for Chara Dasha and qualitative Graha/Rashi Bala), *Garga Horā* (focuses on yogas and combinations without Shadbala math), *Bhṛgu Saṁhitā* (permutative horoscopes, not strength formulas), and various Nāḍī texts (e.g., *Bhṛgu Nāḍī*, *Garga Nāḍī*) provide predictive or omen-based insights but do not quantify Shadbala. Texts like *Vasiṣṭha Saṁhitā*, *Vyāsa Horā*, and *Kāśyapa Horā* align with Parāśara's principles but lack explicit Shadbala details. Nāḍī traditions (e.g., *Agastya Nāḍī*, *Saptarṣi Nāḍī*) emphasize pre-recorded life patterns via thumb impressions or Nadiamsas, occasionally referencing strengths qualitatively but not mathematically.

Shadbala is Parāśara's exclusive domain for measuring planetary efficacy in natal charts, ignoring modern simplifications (e.g., Sripati or BV Raman). Units: Virupas (max per component often 60); convert to Rupas by dividing by 60. Total Shadbala determines if a planet is "strong" (meets/exceeds minimum) or weak, influencing its ability to manifest karakatvas (significations). Conditionals (IF-ELSE, AND/OR) are derived from BPHS slokas, resolved via cross-referenced translations (e.g., R. Santhanam, Girish Chand Sharma) to address doubts like Saptavargaja scores or Mercury's Paksha classification.

#### Core Concept and Summation
Shadbala evaluates six sources of strength:  
**Total Shadbala (Virupas) = Sthana + Dig + Kala + Chesta + Naisargika + Drik**  
- **Purpose**: Quantifies planetary influence; strong planets (above minima) deliver positive results in houses/dashas; weak ones indicate challenges.  
- **Derived Metrics**:  
  - **Ishta Phala** (Auspicious Results): √(Uccha Bala × Chesta Bala). Max 60; high indicates beneficial outcomes.  
  - **Kashta Phala** (Inauspicious Results): √((60 - Uccha Bala) × (60 - Chesta Bala)). High indicates obstacles. For Sun, use Ayana as Chesta; for Moon, Paksha as Chesta.  
- **Jaimini Distinction**: Jaimini uses Graha Bala (e.g., Atmakaraka status, Moolatrikona/Amsa strength) and Rashi Bala (Dual > Fixed > Movable signs) for Karakamsa/Arudha, not Shadbala's virupa-based math. Do NOT mix (e.g., no Jaimini aspects in Parāśara calculations).

#### I. Sthana Bala (Positional Strength)
*Source: BPHS Ch. 27, Slokas 1-7*  
Sum of 5 sub-components: Uccha + Saptavargaja + Ojayugma + Kendradi + Drekkana. Assesses zodiacal residence.  

1. **Uccha Bala (Exaltation Strength)**  
   Based on distance from deep debilitation (180° opposite exaltation). Max 60 at exaltation, 0 at debilitation.  
   **Deep Exaltation Points (Degrees in Sign)**: Sun 10° Aries, Moon 3° Taurus, Mars 28° Capricorn, Mercury 15° Virgo, Jupiter 5° Cancer, Venus 27° Pisces, Saturn 20° Libra.  
   **Formula**:  
   - Difference = |Planet Longitude - Deep Debilitation Point|  
   - IF Difference > 180°: Effective Arc = 360° - Difference  
   - ELSE: Effective Arc = Difference  
   - Uccha Bala (Virupas) = Effective Arc / 3 (OR equivalently, (Effective Arc / 180) × 60)  
   *Constraint*: 0 ≤ Bala ≤ 60.  
   *Example*: Planet at 180° from debilitation gets 60; at debilitation, 0.  

2. **Saptavargaja Bala (Divisional Chart Strength)**  
   Derived from 7 Vargas: D1 (Rashi), D2 (Hora), D3 (Drekkana), D7 (Saptamsa), D9 (Navamsa), D12 (Dwadasamsa), D30 (Trimsamsa). Score per Varga based on Panchadha Maitri (Natural + Temporary Friendship) with sign lord (dispositor).  
   **Panchadha Maitri Logic**:  
   - Natural (Naisargika): Fixed (e.g., Sun friends Jupiter/Moon/Mars; enemies Venus/Saturn).  
   - Temporary (Tatkalika): In D1, dispositor in 2/3/4/10/11/12 from planet = Friend; 1/5/6/7/8/9 = Enemy.  
   - Combined:  
     - Natural Friend AND Temporary Friend = Great Friend (Pramudita)  
     - Natural Friend AND Temporary Neutral OR Natural Neutral AND Temporary Friend = Friend (Shanta)  
     - Own Sign (Swakshetra) = Own  
     - Natural Enemy AND Temporary Friend OR Natural Friend AND Temporary Enemy = Neutral (Sama/Din)  
     - Natural Neutral AND Temporary Enemy OR Natural Enemy AND Temporary Neutral = Enemy (Dukhita/Shatru)  
     - Natural Enemy AND Temporary Enemy = Great Enemy (Khal/Adhi Shatru)  
   **Scores per Varga (Virupas)**: Moolatrikona 45 (BPHS specifies for Rashi; apply if in Moolatrikona in any Varga), Own/Swakshetra 30, Great Friend 20, Friend 15, Neutral 10, Enemy 4, Great Enemy 2. (Resolved from BPHS Slokas 3-4; some interpretations use 22.5/7.5/3.75, but original slokas align with 20/15/10/4/2 for proportionality.)  
   **Calculation**: Sum scores across 7 Vargas. Max ~315 (all Moolatrikona).  

3. **Ojayugma Bala (Odd/Even Sign Strength)**  
   Gender alignment in D1 (Rashi) AND D9 (Navamsa).  
   **Variables**: Odd (Male) Signs: Aries, Gemini, Leo, Libra, Sagittarius, Aquarius. Even (Female): Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces.  
   **Logic**:  
   - Initialize Ojayugma = 0  
   - FOR each Chart in [D1, D9]:  
     - IF Planet = Venus OR Moon (Female): AND Sign Even: +15  
     - ELSE IF Planet = Sun OR Mars OR Jupiter OR Mercury OR Saturn (Male/Neuter, but odd-preferring): AND Sign Odd: +15  
   *Max*: 30 Virupas.  

4. **Kendradi Bala (Angular Strength)**  
   Based on Bhava (house) from Lagna.  
   **Logic**:  
   - IF in Kendra (1,4,7,10): 60  
   - ELSE IF in Panapara (2,5,8,11): 30  
   - ELSE IF in Apoklima (3,6,9,12): 15  

5. **Drekkana Bala (Decanate Strength)**  
   Based on 10° sector within sign.  
   **Logic**:  
   - Degree = Planet Longitude % 30  
   - IF Planet Male (Sun, Jupiter, Mars): AND 0° ≤ Degree < 10° (1st Drekkana): 15 ELSE 0  
   - ELSE IF Planet Female (Moon, Venus): AND 10° ≤ Degree < 20° (2nd): 15 ELSE 0  
   - ELSE IF Planet Neuter (Saturn, Mercury): AND 20° ≤ Degree < 30° (3rd): 15 ELSE 0  

| Component | Max Virupas | Key Conditional |
|-----------|-------------|-----------------|
| Uccha | 60 | Distance from debilitation |
| Saptavargaja | ~315 | Friendship in 7 Vargas |
| Ojayugma | 30 | Odd/Even in D1/D9 |
| Kendradi | 60 | House type |
| Drekkana | 15 | Decanate match |

#### II. Dig Bala (Directional Strength)
*Source: BPHS Ch. 27, Slokas 8-9*  
Based on shortest arc to "zero strength point" (opposite power direction). Use Bhava cusps.  
**Power Directions (Strongest at Cusp, 60 Virupas)**:  
- East (1st/Ascendant): Jupiter, Mercury  
- North (4th/Nadir): Moon, Venus  
- West (7th/Descendant): Saturn  
- South (10th/Meridian): Sun, Mars  
**Formula**:  
- Arc = |Planet Longitude - Zero Point Longitude| (Zero = 180° opposite power cusp)  
- IF Arc > 180°: Arc = 360° - Arc  
- Dig Bala = Arc / 3 (Max 60 at power cusp, 0 at zero).  

#### III. Kala Bala (Temporal Strength)
*Source: BPHS Ch. 27, Slokas 10-17*  
Sum: Nathonnatha + Paksha + Tribhaga + Lords (Abda/Masa/Vara/Hora) + Ayana + Yuddha.  

1. **Nathonnatha Bala (Day/Night Strength)**  
   Stronger at noon/midnight based on nature.  
   **Logic**: Determine day (sunrise-sunset) or night.  
   - Noon Cusp = Sun Longitude; Midnight = Sun + 180°.  
   - FOR Sun, Jupiter, Venus (Day-strong): Unnata Bala = |Planet - Midnight| / 3 (60 at noon, 0 at midnight)  
   - FOR Moon, Mars, Saturn (Night-strong): Nata Bala = |Planet - Noon| / 3 (60 at midnight, 0 at noon)  
   - Mercury: ALWAYS 60 (day AND night strong).  
   *Note*: IF birth time offset in Ghatis (1 Ghati = 24 min), scale proportionally.  

2. **Paksha Bala (Fortnight Strength)**  
   Based on lunar phase (Moon-Sun angle). Benefics strong in bright half (Sukla), malefics in dark (Krishna).  
   **Formula**:  
   - Angle = Moon Longitude - Sun Longitude; IF <0: +360; IF >180: 360 - Angle (reduce to 0-180°)  
   - Base = Angle / 3 (0-60)  
   - IF Planet Benefic (Jupiter, Venus, Moon [always], Mercury IF conjunct benefic OR NOT with malefic): Score = Base  
   - ELSE Malefic (Sun, Mars, Saturn, Mercury IF isolated/with malefic): Score = 60 - Base  
   *Note*: Moon's Paksha always benefic value; Mercury's classification conditional on associations (AND benefic conjunction OR NOT malefic).  

3. **Tribhaga Bala (Part of Day/Night Strength)**  
   Day/night divided into 3 equal parts (duration-based, not fixed hours).  
   **Logic**:  
   - Jupiter: ALWAYS 60  
   - IF Day Birth:  
     - Part 1 (post-sunrise): Mercury 60  
     - Part 2: Sun 60  
     - Part 3 (pre-sunset): Saturn 60  
   - IF Night Birth:  
     - Part 1 (post-sunset): Moon 60  
     - Part 2: Venus 60  
     - Part 3 (pre-sunrise): Mars 60  
   *Others*: 0.  

4. **Lords Strength (Abda, Masa, Vara, Hora)**  
   - Abda (Year Lord): Lord of day solar year began (Ahargana calc from epoch); +15  
   - Masa (Month Lord): Lord of Sankranti day (solar month start); +30  
   - Vara (Weekday Lord): Birth weekday ruler; +45  
   - Hora (Hour Lord): Planetary hour ruler at birth (24 unequal Horas from sunrise, cycle Sun-Sat); +60  

5. **Ayana Bala (Equinoctial Strength)**  
   Based on declination (Kranti). Max 60 at ±24° favorable; 30 at 0°.  
   **Formula**: Ayana = 60 × (23°27' ± Declination) / 46°54' (approx. 1.2793 × (23.45 ± Decl))  
   **Conditionals**:  
   - IF Planet Sun OR Mars OR Jupiter OR Venus: + if North Decl, - if South  
   - IF Planet Moon OR Saturn: + if South, - if North  
   - IF Mercury: ALWAYS + (strong in both)  
   - SPECIAL: Sun Ayana × 2 (BPHS rule).  
   *Note*: Use tropical declination (ignore Ayanamsa per some interpretations, but BPHS implies sidereal-adjusted).  

6. **Yuddha Bala (Planetary War Strength)**  
   Only for Mars, Mercury, Jupiter, Venus, Saturn (Tara Grahas) IF within 1° longitude (NOT Sun/Moon).  
   **Logic**:  
   - IF |Long A - Long B| <1°: War occurs.  
   - Calc Interim Total = Sthana + Dig + Kala (exclude Yuddha) + Chesta + Naisargika + Drik for each.  
   - Difference = |Interim A - Interim B|  
   - Diameter Diff = |Disc Diameter A - B| (BPHS standards: Sun 6500", Moon 4800", etc.)  
   - War Value = Difference / Diameter Diff  
   - Victor: Higher Chesta Bala OR Northern declination (Udara) OR earlier longitude.  
   - Apply: Victor + War Value; Loser - War Value.  
   *Note*: IF equal, no adjustment OR split (BPHS ambiguous; research favors northern victor).  

| Sub-Component | Max Virupas | Key Logic |
|---------------|-------------|-----------|
| Nathonnatha | 60 | Day/Night preference |
| Paksha | 60 | Lunar phase; Mercury conditional |
| Tribhaga | 60 | Time thirds; Jupiter always |
| Lords | 150 | Rulers of periods |
| Ayana | 60 (Sun 120) | Declination direction |
| Yuddha | Variable | War diff / diameter |

#### IV. Chesta Bala (Motional Strength)
*Source: BPHS Ch. 27, Slokas 18-25*  
Assesses speed/retrogression. Max 60.  
**Exceptions**:  
- Sun: = Ayana Bala  
- Moon: = Paksha Bala  
**For Mars, Mercury, Jupiter, Venus, Saturn**:  
- Mathematical: Seeghra Kendra = Seeghrochcha (aphelion longitude) - [(Mean Long + True Long)/2]; reduce to 0-180°; Chesta = Kendra / 3.  
- OR Motion States (BPHS lists 8):  
  - Vakra (Retrograde): 60  
  - Anuvakra (Entering retro): 30  
  - Vikala (Stationary): 15  
  - Manda (Slow): 30  
  - Mandatara (Very Slow): 15  
  - Sama (Average): 7.5  
  - Chara (Fast): 45  
  - Atichara (Very Fast): 30  
*Conditional*: IF retro (Vakra/Anuvakra), high; fast lower. Use math for precision.  

#### V. Naisargika Bala (Natural Strength)
*Source: BPHS Ch. 27, Sloka 14*  
Fixed by luminosity (proportional to 60/7 increments):  
- Sun: 60  
- Moon: 51.43 (6/7 Rupa)  
- Venus: 42.86 (5/7)  
- Jupiter: 34.29 (4/7)  
- Mercury: 25.71 (3/7)  
- Mars: 17.14 (2/7)  
- Saturn: 8.57 (1/7)  
*No Conditionals*: Constant across charts.  

#### VI. Drik Bala (Aspectual Strength)
*Source: BPHS Ch. 27, Sloka 19*  
Net from received aspects (Drishti). Positive from benefics, negative from malefics.  
**Steps**:  
1. For each aspecting planet: Drishti Kendra = |Aspecting Long - Aspected Long|; reduce <360.  
2. Raw Value:  
   - 0°-30°: 0  
   - 30°-60°: (Kendra - 30)/2 (0-15)  
   - 60°-90°: (Kendra - 60) + 15 (15-45)  
   - 90°-120°: 45 - (Kendra - 90)/2 (45-30)  
   - 120°-150°: 30 - (Kendra - 120) (30-0)  
   - 150°-180°: (Kendra - 150) × 2 (0-60)  
   - >180°: 0  
3. Special Overrides (Full 60): Mars at ~90°/210° (4th/8th), Jupiter ~120°/240° (5th/9th), Saturn ~60°/270° (3rd/10th).  
4. Benefic/Malefic:  
   - Benefic (Jupiter, Venus, Moon, Mercury IF with benefics): + (Value / 4)  
   - Malefic (Sun, Mars, Saturn, Mercury IF with malefics): - (Value / 4)  
   - EXCEPTION: IF Aspecting = Mercury OR Jupiter: + Full Value (NOT /4; "super-add" BPHS rule).  
*Net Drik*: Sum all.  

| Planet | Benefic/Malefic Conditional |
|--------|-----------------------------|
| Mercury | IF conjunct benefic AND NOT malefic: Benefic; ELSE Malefic |
| Moon | Always Benefic in Drik (per BPHS) |

#### Additional Derived Calculations
- **Residential Strength**: Proximity to Bhava midpoint (100% at mid, 0% at edge).  
- **Minimum Requirements Table** (as above).  
- In Nāḍī texts (e.g., *Bhṛgu Nāḍī*), strengths are implied via combinations, not calculated; align with BPHS for quantification.  

This covers all components, conditionals, and resolutions from deep research into BPHS and listed texts.

#### Key Citations
- [Brihat Parashara Hora Shastra Chapter 27 English Translation](http://bphs.blogspot.com/2008/03/ch-27-evaluation-of-strengths.html) 
- [BPHS Ch 27 Strengths Bala - Barbara Pijan](https://barbarapijan.com/bpa/Graha/bala_BPHS_ch27_StrengthWeights.htm) 
- [Shadbala: The 6 Sources of Strength - Varaha Mihira](https://medium.com/thoughts-on-jyotish/shadbala-the-6-sources-of-strength-4c5befc0c59a) 
- [Vedic Shadbala Analysis - Dirah.org](https://www.dirah.org/shadbala.htm) 
- [Brihat Parashara Hora Shastra PDF - Archive.org](https://archive.org/download/BPHSEnglish/BPHS%20-%201%20RSanthanam.pdf)