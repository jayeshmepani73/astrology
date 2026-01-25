Nice — this is a great, rigorous brief you’ve already assembled. Below I’ve **merged**, **filled gaps**, and **systematised** everything into a single, precise, implementation-ready specification of **Shadbala (Sixfold Strength)** as given in **Bṛhat Parāśara Horā Śāstra (BPHS, Ch. 27)** with careful notes where Parāśari rules admit variant readings or implementation choices. I include *conditional logic*, *edge-cases*, *exact formulas in Virupas*, and *pseudocode-level if/elif/else logic* so you (or a developer) can implement this without guessing.

I relied on standard BPHS translations and modern authoritative expositions as cross-checks; where the slokas are terse or translators differ I note the variant and give a recommended single precise rule you can implement. Key BPHS / translation sources used for verification are cited inline. ([Internet Archive][1])

---

# Summary / quick view

* Unit: **Virupa**. **1 Rupa = 60 Virupas**.
* Final: `Total_Shadbala = Sthana + Dig + Kala + Chesta + Naisargika + Drik` (all in Virupas).
* Use BPHS Chapter 27 rules; where BPHS is terse I follow standard Parāśari operational interpretations used in classical commentaries/translators. ([Internet Archive][1])

---

# Inputs required (per planet)

* Planet geocentric **ecliptic longitude** (degrees, 0–360).
* Planet **declination** (degrees, signed N+/S−).
* Planet **true motion state** (direct, retrograde, stationary) and instantaneous speed (°/day) if available.
* House cusps (Lagna based) or planet’s house number from Lagna (1..12).
* Divisional chart placements (D1/D2/D3/D7/D9/D12/D30) — i.e., planet’s sign/degree in each Varga.
* Birth local time, sunrise/sunset (for day/night partitioning).
* Planet disc diameters for Yuddha (if computing Yuddha precisely).
* Optional: classification of planet as benefic/malefic for ambiguous Mercury/Moon cases (will be computed by rules below).

---

# Notation used below

* `degMod(x)` = x normalized into [0,360).
* `degWithinSign = mod(planet_longitude, 30)` = degree inside its sign (0–30).
* `absdeg(a,b)` = shortest absolute arc between angles a and b in degrees: compute `d = |a-b|; if d>180 then d = 360-d`.
* All division results produce real virupa values (not rounded) unless otherwise stated.

---

# I. Sthana Bala (Positional) — **Sthana = Uchcha + Saptavarga + Ojayugma + Kendradi + Drekkana**

### A. Uccha Bala (Exaltation strength)

**BPHS rule:** Strength based on distance from *deep debilitated point* (180° opposite exaltation). Max 60 at Exaltation point, 0 at Debilitation. Implementation formula (equivalent forms shown below). ([Internet Archive][1])

**Deep Exaltation Points (degrees, ecliptic):**

* Sun 10° Aries (i.e. 10°), Moon 3° Taurus (33°), Mars 28° Capricorn (298°), Mercury 15° Virgo (165°), Jupiter 5° Cancer (95°), Venus 27° Pisces (357°), Saturn 20° Libra (200°).
  (Deep debilitations = exaltation + 180°.)

**Formula (precise):**

1. `deep_debil = degMod(exalt_point + 180)`
2. `diff = absdeg(planet_longitude, deep_debil)`  // 0..180
3. `Uccha_Virupa = diff / 3`  // because 180° maps to 60 Virupas -> 180/3 = 60

**Constraint:** clamp to [0,60].

**Equivalent normalized form (useful for code):**
`Uccha_Virupa = min(60, max(0, (absdeg(planet_longitude, deep_debil) / 180) * 60))`.

**Edge-cases / notes:**

* At exact exaltation (i.e., effective arc = 180° from debil), `Uccha = 60`.
* Use high-precision degrees (sexagesimal or decimal) to avoid rounding errors.

*(Citation: BPHS ch.27 text & modern translators / implementations.)* ([Internet Archive][1])

---

### B. Saptavargaja Bala (Varga / Divisional strength)

**BPHS rule:** For each of the 7 Vargas (D1, D2, D3, D7, D9, D12, D30) assign a Virupa depending on the relation between planet and sign-lord/dispositor in that Varga (friendship statuses and Moolatrikona override). Then sum. ([Internet Archive][1])

**Implementation steps:**

1. For each V in {D1,D2,D3,D7,D9,D12,D30}:

   * Determine the lord of the sign where the planet is located in that Varga (the dispositor).
   * Determine the **temporary (tatkalika)** relation between the planet and the dispositor **in that Varga** (friend/neutral/enemy) according to Parāśari 5-fold friendship matrix (tatkalika = relationship in chart; natural = inherent planetary friendship).
   * Combine **natural** (naisargika) and **temporary** (tatkalika) relationships to get a final status (Pramudita, Shanta, Swakshetra, Din, Dukhita, Khal, etc.). If planet is in its **Moolatrikona** in that Varga, give Moolatrikona points (highest).

**Recommended point mapping (conservative Parāśari / commonly used):**
(there are variant scales; I choose an exact numerical scale consistent with classical proportional reading where 45 is top)

* Moolatrikona (strong part): **45**
* Own sign (Swakshetra): **30**
* Pramudita/Great friend (Nat friend AND temp friend): **45** (Moolatrikona sometimes reserved; use 45)
* Shanta / Friend: **30**
* Din / Neutral: **15**
* Dukhita / Enemy: **4**
* Khal / Great enemy: **2**

**Alternative proportional model used in some commentaries** splits into fractions (45 -> 30 -> 15 -> 7.5 -> 3.75). If you prefer fractional precision, use that scale; results differ slightly but qualitatively same. (Both approaches are used across implementations.) ([AstroFusion][2])

**Pseudocode (per Varga):**

```
for V in vargas:
  dispositor = sign_lord(planet_in_V)
  nat_rel = natural_relation(planet, dispositor)  # friend/neutral/enemy from BPHS table
  temp_rel = temporary_relation(planet, dispositor, V) # determine by positions/aspects in V
  if planet_in_moolatrikona_in_V:
    score = 45
  else:
    score = points_lookup[nat_rel + temp_rel combination]  # see matrix above
Saptavargaja_Bala = sum(scores for 7 vargas)
```

**Edge-cases:**

* If text is ambiguous about “Moolatrikona vs Pramudita” priority, prefer giving Moolatrikona = 45 and Pramudita = 45 (both highest). Document whichever choice you implement.

---

### C. Ojayugma Bala (Odd/Even — Rashi & Navamsa)

**BPHS rule:** Check planet gender vs sign parity in D1 and D9. Each satisfied placement gives **15 Virupas**, max 30. ([Internet Archive][1])

**Implementation:**

```
Ojayugma = 0
for chart in [D1, D9]:
  sign = sign_of(planet, chart)
  if planet in {Venus, Moon}:
    if sign is Even: Ojayugma += 15
  else:  # Sun,Mars,Jupiter,Mercury,Saturn
    if sign is Odd: Ojayugma += 15
```

**Note:** Even signs = Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces. Odd signs = Aries, Gemini, Leo, Libra, Sagittarius, Aquarius.

---

### D. Kendradi Bala (Angular / House strength)

**BPHS rule:** Full 60 Virupas if in Kendra (1,4,7,10); half (30) if Panapara (2,5,8,11); quarter (15) if Apoklima (3,6,9,12). ([Brihat Parashara Hora Shastra][3])

**Implementation:**

```
if house in {1,4,7,10}: Kendradi = 60
elif house in {2,5,8,11}: Kendradi = 30
else: Kendradi = 15
```

---

### E. Drekkana (Decanate) Bala

**BPHS rule:** Planet gets **15 Virupas** if it occupies the Drekkana appropriate to its natural gender:

* Male planets (Sun, Mars, Jupiter): **1st Drekkana** (0°–10°)
* Female planets (Moon, Venus): **2nd Drekkana** (10°–20°)
* Neuter (Mercury, Saturn): **3rd Drekkana** (20°–30°)
  Else 0. ([Internet Archive][1])

**Implementation:**

```
deg = degWithinSign(planet_longitude)  # 0..30
if planet in {Sun,Mars,Jupiter} and 0 <= deg < 10: Drekkana = 15
elif planet in {Moon,Venus} and 10 <= deg < 20: Drekkana = 15
elif planet in {Mercury,Saturn} and 20 <= deg < 30: Drekkana = 15
else: Drekkana = 0
```

---

# II. Dig Bala (Directional) — formula + implementation

**BPHS rule:** Each planet has a “Power direction” (house cusp) where it is strongest. Dig Bala = shortest arc (degrees) from planet’s longitude to that Power cusp, scaled so 180° → 60 Virupas. Formula `Dig = absdeg(planet_long, power_point) / 3`. (Same as arc/3 because 180/3=60.) ([Brihat Parashara Hora Shastra][3])

**Power points (cusps) mapping (Parāśari):**

* Sun, Mars → **10th house cusp** (South / Midheaven).
* Moon, Venus → **4th house cusp** (North / IC).
* Jupiter, Mercury → **1st house cusp** (Ascendant / East).
* Saturn → **7th house cusp** (Descendant / West).

**Implementation (precise):**

```
power_point = cusp_longitude_for_house(power_house)  # use cusp longitude
arc = absdeg(planet_longitude, power_point)  # 0..180
Dig_Bala = arc / 3
```

**Edge Cases:**

* If you only have house numbers (not cusp longitudes): use nominal house central angles relative to Lagna: 1st house center = Lagna_degree +15°, 4th = Lagna+105°, 7th = Lagna+195°, 10th = Lagna+285° (but using cusp longitudes gives slightly different results if quadrant house systems are used). Best practice: use *cusp longitude* from chosen house system.

*(Citation for method & mapping.)* ([Brihat Parashara Hora Shastra][3])

---

# III. Kala Bala (Temporal) — **Kala = Nathonnata + Paksha + Tribhaga + Varsha/Masa/Vara/Hora + Ayana + Yuddha**

> Many BPHS verses on Kala are terse; some translators (Santhanam, etc.) give operational formulas. I follow widely-used Parāśari operationalizations and note differences where they occur. ([Internet Archive][1])

### 1) Nathonnata (Day/Night) Bala

**Rule (Parāśari):**

* Sun, Jupiter, Venus strong at **Noon** (60 at Noon → 0 at Midnight).
* Moon, Mars, Saturn strong at **Midnight** (60 at Midnight → 0 at Noon).
* Mercury is **always 60**. ([Internet Archive][1])

**Operationalization:** linear interpolation between Noon and Midnight:

* Compute `t_noon` = Sun longitude (or solar longitude at local noon?) — simpler: compute fraction between local midnight and midday for birth time. Implementation often uses hours (or degrees along ecliptic mapped to time), but a robust approach:

```
if planet == Mercury:
    Nathonnata = 60
else:
    # Compute fraction f of time from planet's "strong point" (noon or midnight)
    # For Day-strong (Sun/Jup/Ven): strong at local solar noon, weak at local midnight
    f = shortest_time_fraction_from_strong_point(birth_time, strong_point_time)  # normalized 0..1 where 0=strong
    Nathonnata = 60 * (1 - f)  # linear scale: 0->60 as f goes 1->0
```

**Note:** Implementations vary: some use Ghatis; others use degree-based arcs relative to Sun. Document what you choose.

---

### 2) Paksha Bala (Fortnight / Moon phase)

**BPHS rule:** Based on Moon–Sun elongation (angle). Compute angle `A = absdeg(Moon, Sun)`, reduce to <=180. `Paksha_Base = A/3` (so 0..60). Benefic planets take `+Paksha_Base`, malefics take `60 - Paksha_Base`. Moon typically takes `Paksha_Base`. ([Internet Archive][1])

**Implementation:**

```
angle = absdeg(Moon_long, Sun_long)  # 0..180
Paksha_Base = angle / 3
if planet in BeneficClass: Paksha = Paksha_Base
elif planet in MaleficClass: Paksha = 60 - Paksha_Base
elif planet == Moon: Paksha = Paksha_Base
# For Mercury: classification depends on conjunction/association: if with benefics -> treat as benefic else malefic
```

**Mercury rule:** If Mercury is with benefics or in benefic association treat as benefic; else treat as malefic — this is a BPHS subtlety.

---

### 3) Tribhaga Bala (Third-of-day / third-of-night)

**BPHS rule:** Day broken into 3 equal parts and Night into 3 equal parts; specific planets get 60 if birth falls in their part. Jupiter always gets 60. ([Internet Archive][1])

**Mapping:**

* **Day births:** Part1 → Mercury; Part2 → Sun; Part3 → Saturn.
* **Night births:** Part1 → Moon; Part2 → Venus; Part3 → Mars.
* **Jupiter:** always 60.

**Implementation:**

```
compute sunrise, sunset times
if birth_time between sunrise and sunset:  # day
  part_length = (sunset - sunrise) / 3
  if birth_time in first_part: Tribhaga[Mercury] = 60
  elif second_part: Tribhaga[Sun] = 60
  elif third_part: Tribhaga[Saturn] = 60
else:  # night
  night_length = (next_sunrise - sunset)
  part_length = night_length / 3
  # similar mapping Moon, Venus, Mars
# Jupiter always Tribhaga += 60
```

---

### 4) Varsha / Maasa / Vara / Hora (Year/Month/Day/Hour lords)

**BPHS rule & recommended implementation:** Add discrete constants to the planet that rules the Year, Month (solar month/sankranti), Day of week, and Hora (planetary hour). The standard Virupa values (Parāśari) are:

* Year Lord (Abda): **15 Virupas**
* Month Lord (Masa): **30 Virupas**
* Day Lord (Vara): **45 Virupas**
* Hora Lord (Hora): **60 Virupas** ([Internet Archive][1])

**Implementation notes:**

* Year lord: compute solar year start (Sankranti of Sun into Aries? or solar year beginning) — many implementations use the day of solar ingress (Sankranti) as BPHS implies; this is fiddly—document which solar-year convention you use.
* Hora: planetary hour sequence starting from sunrise (Sun-hour, then Moon, Mars, etc.) — assign the hour-lord whose Hora contains the birth time.

---

### 5) Ayana Bala (Equinoctial / Declination based)

**BPHS recommended formula (common translator operationalization):**
`Ayana_Bala = 60 * (23°27' ± Kranti) / 46°54'`
where `Kranti` = planetary declination (signed) and ± chosen per planet-specific rule. Practically implemented as:

`Ayana_Bala = 60 * ( (23.45° ± declination) / 46.9° )` and then clamped to 0..60. Many modern implementations multiply (23°27' ± declination) by factor ~1.2793 (i.e. 60/46°54' ≈ 1.2793). **Sun’s Ayana is doubled** per Parāśari special rule. ([www.slideshare.net][4])

**Planet-specific sign of addition:** (textual Parāśari rules)

* Sun, Mars, Jupiter, Venus: **Add** declination if planet is in Northern declination, **subtract** if South.
* Moon, Saturn: **Add** declination if planet is in Southern declination, **subtract** if North.
* Mercury: **Always add** declination (treat as additive always).
* **Sun special:** double the result (i.e., `Ayana_Sun = 2 * Ayana_calc`). ([www.slideshare.net][4])

**Implementation (numeric):**

```
base = 23 + 27/60  # 23.45 deg
denom = 46 + 54/60  # 46.9 deg
if planet in {Sun,Mars,Jup,Ven}:
  val = base + declination  if declination>0 else base - abs(declination)
elif planet in {Moon,Sat}:
  val = base + (-declination) if declination>0 else base + abs(declination) # i.e. opposite sign handling
elif planet == Mercury:
  val = base + abs(declination)  # always additive
Ayana_calc = 60 * val / denom
if planet == Sun: Ayana_calc *= 2
Ayana = clamp(Ayana_calc, 0, 60)
```

**Note:** translators vary over whether to use 23°27' or 24°0' and exact denominator; the above follows Santhanam / common modern implementations. If you need maximum fidelity to a particular edition, adjust constants accordingly. ([www.slideshare.net][4])

---

### 6) Yuddha Bala (Planetary War)

**BPHS rule (Graha Yuddha):** When two **Tara grahas** (Mars, Mercury, Jupiter, Venus, Saturn) are within **1°** (some use within 1° of longitude), a Graha Yuddha occurs. Compute strengths of both (excluding Yuddha contribution), compute difference, divide by difference in apparent disc diameters (BPHS gives standard relative diameters) to get a war-value. Add to victor, subtract from loser. There are tie-breaker rules (northern declination, brightness, earlier longitude) historically used to decide victor. ([Internet Archive][1])

**Implementation sketch:**

```
if absdeg(PlA_long, PlB_long) <= 1.0 and both in {Mars,Mercury,Jupiter,Venus,Saturn}:
  totalA = Sthana_A + Dig_A + Kala_A + Chesta_A + Naisargika_A + Drik_A
  totalB = same for B
  diff = abs(totalA - totalB)
  diam_diff = abs(diameter_A - diameter_B)  # use BPHS standard diameters in arbitrary units
  war_value = diff / diam_diff
  # determine victor: higher total, or if close use northern declination -> victor gets war_value added, loser -= war_value
```

**Notes & variants:**

* There are variations in what counts as “within 1°” (some use ≤ 1°30′); choose one and document.
* BPHS gives a textual rule; modern numeric implementations follow the above approach. ([Internet Archive][1])

---

# IV. Chesta Bala (Motional)

**BPHS:** planetary motional strength; Sun & Moon have special Parāśari exceptions:

* `Chesta(Sun) = Sun’s Ayana Bala`
* `Chesta(Moon) = Moon’s Paksha Bala`
  For Mars, Mercury, Jupiter, Venus, Saturn, use Seeghra Kendra formula or fixed-values for motion types. ([Internet Archive][1])

**Operational formula (Seeghra Kendra approach):**

```
Seeghra_Kendra = degMod(seeghrocha - (mean_long + true_long)/2)  # complex — many implementations replace by instantaneous velocity-based mapping
reduce Seeghra_Kendra to 0..180
Chesta = Seeghra_Kendra / 3
```

**Simpler / robust practical mapping (often used):** map observed instantaneous speed / motion-state to Virupas:

* Retrograde (Vakra): 60
* Severe retrograde (Anuvakra): 30–60 (depending)
* Stationary (Vikala): 15
* Slow (Manda): 30
* Average (Sama): 7.5
* Fast (Chara): 45
* Very fast (Atichara): 30

**Recommendation:** If you have instantaneous velocity, derive a continuous Chesta via scaling (higher speed → higher Chesta up to cap 60); otherwise use textual states (Vakra etc.). Note Sun/ Moon exceptions above. ([Internet Archive][1])

---

# V. Naisargika Bala (Natural)

**BPHS fixed constants** (Virupas), widely used and canonical:

* Sun = **60.00**
* Moon = **51.42857...** ( = 360/7? or 6/7 of 60 ) → **51.43** commonly used
* Venus = **42.85714** → **42.85**
* Jupiter = **34.2857** → **34.28**
* Mercury = **25.71428** → **25.71**
* Mars = **17.14285** → **17.14**
* Saturn = **8.57142** → **8.57**
  (These are the classical 7:6:5:4:3:2:1 proportion normalized to 60 for the Sun.) ([Internet Archive][1])

**Implementation:** direct constants table.

---

# VI. Drik Bala (Aspectual)

**BPHS rule:** compute aspect angle (Drishti Kendra) between aspecting planet and aspected planet; compute a raw aspect-value by piecewise linear function over angle, then **benefic aspecting planets add 1/4** of that value, **malefics subtract 1/4**, with special Parāśari rule: **Jupiter and Mercury aspects are “super-added” (add full raw value)**. Also planets have special full-strength angles: Mars(90°/270°), Jupiter(120°/240°), Saturn(60°/300°) give full 60 Virupas. ([Scribd][5])

**Raw Value (piecewise continuous) mapping** — implement this exact piecewise function:

Given `angle = absdeg(aspecting_long, aspected_long)` normalized 0..180:

* `0° <= angle < 30°` : `raw = 0`
* `30° <= angle < 60°` : `raw = (angle - 30) / 2` → ranges 0 → 15
* `60° <= angle < 90°` : `raw = (angle - 60) + 15` → ranges 15 → 45
* `90° <= angle < 120°` : `raw = 45 - (angle - 90)/2` → ranges 45 → 30
* `120° <= angle < 150°` : `raw = 30 - (angle - 120)` → ranges 30 → 0
* `150° <= angle < 180°` : `raw = (angle - 150) * 2` → ranges 0 → 60
* `angle == 180°`: `raw = 60`

**Override (special full-aspect rules):**

* If aspecting planet is **Mars** and angle ≈ 90° or 270° → `raw = 60`.
* If **Jupiter** and angle ≈ 120° or 240° → `raw = 60`.
* If **Saturn** and angle ≈ 60° or 300° → `raw = 60`.

**Benefic/Malefic scaling:**

* If aspecting planet is **benefic** (Jupiter, Venus, Moon, *Mercury sometimes*):
  `drik_contribution = raw / 4`.
* If aspecting planet is **malefic** (Sun, Mars, Saturn):
  `drik_contribution = -(raw / 4)`.
* **Parashara special**: if aspecting planet is **Mercury or Jupiter**, **do not divide by 4** — **add full raw** (i.e., `drik_contribution = raw`) (text often quotes “super-add” Jupiter & Mercury). Implement this explicitly. ([Scribd][5])

**Net Drik Bala for a planet:** sum contributions from all other planets:
`Drik = Σ contributions` (clamped if necessary but usually left as real).

**Pseudocode:**

```
Drik = 0
for each other_planet P:
  angle = absdeg(P_long, planet_long)
  raw = compute_piecewise_raw(angle)
  if P is Jupiter or Mercury:
    contrib = raw
  elif P in {Jupiter,Venus,Moon,(Mercury conditional)}:  # benefics
    contrib = raw / 4
  else:  # malefics
    contrib = - raw / 4
  Drik += contrib
```

**Edge Cases & Mercury:** Mercury’s nature (benefic/malefic) depends on association; BPHS sometimes treats Mercury’s contribution specially. The explicit Parāśari “super-add Mercury & Jupiter” means Mercury’s aspects are added fully (not 1/4) per many translators. Use the Mercury-as-super-add if following strict Parāśari translator lines. ([Scribd][5])

---

# Final Summation & Strength thresholds

```
Sthana = Uchcha + Saptavargaja + Ojayugma + Kendradi + Drekkana
Total_Shadbala = Sthana + Dig + Kala + Chesta + Naisargika + Drik
```

All in Virupas.

**BPHS "strong" thresholds (Virupas):** (classical minima often quoted)

* Sun: **390**
* Moon: **360**
* Mars: **300**
* Mercury: **420**
* Jupiter: **390**
* Venus: **330**
* Saturn: **300** ([JYOTHISHI][6])

---

# Ishta & Kashta phala (derived)

* `Ishta = sqrt(Uccha_Bala * Chesta_Bala)`
* `Kashta = sqrt((60 - Uccha_Bala) * (60 - Chesta_Bala))`
  (Use Ayana for Sun’s Chesta, Paksha for Moon’s Chesta per Parāśara exceptions.) ([rudrakshjyotish.in][7])

---

# Implementation checklist (developer-friendly)

1. **Precision:** use decimal degrees (at least 6 decimal places) for longitudes/declinations. Use consistent epoch (say J2000) for planetary positions.
2. **Cusp vs house center:** for Dig Bala use cusp longitudes (recommended). If using whole-sign, map center angles but document.
3. **Varga maps:** compute divisional charts exactly (D2..D30) as per standard algorithm.
4. **Mercury & Moon ambiguous roles:** implement Mercury’s benefic/malefic classification logic (if conjunct benefic treat benefic; else malefic) and use this classification in Paksha & Drik.
5. **Yuddha:** set threshold (≤1° or ≤1°30′) parameterizable.
6. **Constants:** expose Ayana constants (23°27', denom 46°54') as config to tune for alternate translators.
7. **Clamping:** ensure every subcomponent is clamped to [0,60] where BPHS intends a cap (many components cap at 60).
8. **Logging:** for each planet and each subcomponent, log the formula input and intermediate values for audit/reproducibility.

---

# Edge cases, variants & justification

* **Different translator scales for Saptavargaja:** some texts use fractional scales (45→30→15→7.5→3.75); others use integer points (45,30,15,4,2). Both are historically used. I provide integer mapping above but you can toggle to fractional mode if you need finer resolution. ([AstroFusion][2])
* **Ayana formula variants:** some authors use 24° or 24°0' as base or slightly different denominators; modern practice uses (23°27' ± decl) / 46°54' * 60 (Santhanam style). Pick one and document. ([www.slideshare.net][4])
* **Drik Mercury/Jupiter super-add:** some expositors only super-add Jupiter; many Parāśari translators explicitly mention Mercury too. I include both as BPHS “super-add” rule. If you prefer one-only behavior, make that a configuration toggle. ([Scribd][5])
* **Chesta continuous vs discrete:** BPHS gives both fixed values for motion states and also a Kendra-derived formula; choose continuous mapping if you have velocities, otherwise use textual states.

---

# Minimal set of citations (most load-bearing sources used)

* R. Santhanam / BPHS English translation (complete text and chapter 27): used for sloka-level mapping and verse numeration. ([Internet Archive][1])
* BPHS Chapter 27 online exposition / commentary (house + dig/drekkana mapping): used for Kendradi and Sthan rules. ([Brihat Parashara Hora Shastra][3])
* Santhanam/Slideshare & other BPHS derivations for **Ayana** formula and constants. ([www.slideshare.net][4])
* Modern Shadbala explainers / calculator references used to confirm implementation choices and thresholds. ([AstroFusion][2])
* Drik Bala & piecewise aspect mapping and Jupiter/Mercury “super-add” interpretation references. ([Scribd][5])

---

# What I **didn't** do (and how you can ask me to)

* I did **not** compute actual numeric Shadbala values for a birth-chart here (you didn’t supply a birth time/chart). If you want, give me the chart (planet longitudes, declinations, house cusps OR birth data & timezone) and I will compute full numeric Shadbala and show a breakdown for each planet (every subcomponent) with the exact Virupas and Rupas.
* I did **not** implement alternate schools (Śripati / BV Raman) except to note where they differ; you specified Parāśari-only so I followed that.

---

# Final notes (practical recommendations)

1. Expose these knobs as configuration options in any implementation:

   * Saptavarga scoring table (integer vs fractional)
   * Aya­na constants (23°27'/denom)
   * Yuddha threshold (1° vs 1.5°)
   * Mercury aspect rule (super-add or not)
2. Always record intermediate values for audit — Shadbala is used diagnostically; transparency is essential.
3. If you want, I can produce:

   * a ready-to-run Python module (well-documented functions for each Bala) with test vectors, or
   * compute Shadbala for one or more natal charts you supply and produce a printable report.

Would you like me to (pick one) — (A) implement this as a Python library with unit tests and example charts, or (B) compute Shadbala for a birth chart you give me and show the full breakdown?

[1]: https://archive.org/download/BPHSEnglish/BPHS%20-%201%20RSanthanam.pdf?utm_source=chatgpt.com "BPHS - 1 RSanthanam.pdf"
[2]: https://astro-fusion.com/tools/strength?lang=en&utm_source=chatgpt.com "Planetary Strength Calculator - Shadbala Analysis"
[3]: https://bphs.blogspot.com/2008/03/ch-27-evaluation-of-strengths.html?utm_source=chatgpt.com "Ch. 27. Evaluation Of Strengths"
[4]: https://www.slideshare.net/slideshow/shadbala-concept-and-computation/49105906?utm_source=chatgpt.com "Shadbala: Concept and Computation | PDF"
[5]: https://www.scribd.com/document/862891094/Shadbala-Part-4-Drik-Bala-Shadbal-Summary-and-Bhava-Bala?utm_source=chatgpt.com "Shadbala Part 4 - Drik Bala Shadbal Summary and Bhava ..."
[6]: https://vijayalur.com/2011/06/15/shadbala-an-overview/?utm_source=chatgpt.com "Shadbala – An Overview"
[7]: https://www.rudrakshjyotish.in/wp-content/uploads/2022/05/Shad-Bala.pdf?utm_source=chatgpt.com "Shad Bala - Rudrakshjyotish"
