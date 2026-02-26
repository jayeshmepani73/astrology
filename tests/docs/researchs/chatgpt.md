# Temporal Anchors Across Disciplines in occult.md

## Executive summary

This report extracts every *discipline category* enumerated in the provided `occult.md` corpus and analyzes (a) which **temporal anchors** each discipline relies on, (b) the **exact input data** those anchors require, (c) **time/coordinate handling** decisions (timezone, local mean time, sunrise-boundaries, place dependence), (d) associated **epochs and astrological systems** (especially sidereal vs. tropical zodiacs and ayanāṃśa choices), (e) mainstream **calculation methods** (traditional tabular vs. modern ephemeris), (f) **typical use-cases**, and (g) overlap/hybrids/controversies. fileciteturn0file0

Across the corpus, the dominant pattern is a three-layer timing stack:

1. **Astronomical computation (Siddhānta/Gaṇita)** produces ephemerides and calendrical quantities underpinning almost everything else (planetary longitudes, sunrise/sunset, luni-solar calendar units, eras/day-counts). citeturn17search1turn17search10turn6view3  
2. **Astrological inference (Jyotiṣa in multiple sub-branches)** anchors interpretation to (i) a fixed **natal moment** (birth date–time–place), (ii) a **moment chart** (query/event time–place), and/or (iii) periodic **returns** (solar-return/varṣa-praveśa, etc.), usually read through transits and daśā-style time-lord systems. citeturn22view0turn19view1turn47view2  
3. **Ritual/embodied timing** (Muhūrta, Tantra manuals, vrata/Smṛti/Nibandha calendrics, and Svara/Yogic timing) often uses a *sunrise-to-sunrise* day boundary and “calendar limbs” (tithi/nakṣatra/yoga/karaṇa/weekday) rather than the civil midnight boundary; it is strongly **location-dependent**. citeturn45view0turn49view0turn23view0turn37view0  

The most consequential controversies (because they change computed charts and therefore downstream judgments) cluster around:
- **Day boundary** (sunrise-based vs. civil day). citeturn45view0turn23view0  
- **Local mean time vs. standard time** for “hour”-based techniques. citeturn23view0  
- **Sidereal vs. tropical zodiac** and the chosen **ayanāṃśa** for nirayana practice (e.g., Lahiri/Chitrapaksha). citeturn6view3turn5search2turn47view2  
- **Which place** to use for annual charts/returns (birthplace vs. current location), a live practitioner debate particularly in annual techniques. citeturn47view2turn46search2  

## Corpus and analytical method

### Disciplines parsed from occult.md

The file organizes a reading list into discipline groupings that (for this report) are treated as the “disciplines to be analyzed,” including astronomy/gaṇita, multiple Jyotiṣa branches (Horā/Phalita, Nāḍī, Praśna, Muhūrta, Saṃhitā, Svara), Lakṣaṇa/Sāmudrika-omen sciences, Tantra/Mantra/Yantra manuals, Śaiva/Haṭha/Nāth/Siddha lineages, Rasaśāstra, Āyurveda, Vāstu/Śilpa, Ratnaśāstra (gemology), Vedic/Purāṇic ritual-cosmology manuals, Dharma/Smṛti/Nibandha calendrics, and a “miscellaneous” arts bucket; the file also explicitly separates **Tājika** (solar-return/annual methods) and “Gaṇita/Anka/Yantra” (numerical occultism), and adds a Buddhist Tantric and Jain placeholder section. fileciteturn0file0

### Method used to identify “temporal anchors”

A “temporal anchor” here means **the time reference an operation is defined around**—the *moment* and *time-frame* that must be specified to compute signs/omens/charts/ritual validity, plus any required **coordinate and time-scale conventions**.

Anchors were derived in two passes:

- **Textual anchoring pass**: Where the accessible practitioner manuals explicitly define timing (e.g., sunrise-relative special ascendants, planetary hours, muhurta length scaling, “time of question,” solar return / varṣa-praveśa), those definitions were treated as primary operational statements. citeturn22view0turn23view0turn19view1turn49view0turn47view2  
- **Cross-discipline inference pass**: For disciplines whose core computations are not fully quoted in accessible primary translations (e.g., some Vāstu and Rasaśāstra lists in `occult.md`), anchors are inferred from (i) the discipline’s standard practice dependencies on pañcāṅga/time-of-day, (ii) explicit cross-references in accessible sources, and (iii) secondary scholarly summaries; such cases are flagged as **open-ended** where regional/lineage variance is likely. citeturn45view0turn50search3turn50search18  

image_group{"layout":"carousel","aspect_ratio":"16:9","query":["North Indian Vedic astrology birth chart example","Panchang Hindu almanac tithi nakshatra example","planetary hours diagram","solar return chart astrology example"],"num_per_query":1}

## Taxonomy of temporal anchors

This section defines the anchor types used in the mapping tables and specifies: **data required**, **timezone/coordinate handling**, **epoch/system**, **calculation method families**, and **typical use** with primary/practitioner references.

### Era and day-count anchors

**Anchor: Era/epoch day-count (often “ahargaṇa-style” day totals).**  
**Data required:** (a) a calendar date in a specified civil calendar (often Gregorian in modern practice), (b) a chosen era baseline (Śaka, Vikrama, Kali-yuga, etc.), and (c) rules for intercalation/leap structure if converting between calendar systems.  
**Coordinate/timezone handling:** Usually not location-dependent *until* the day boundary is defined (sunrise-based vs midnight); location enters when a “day” is defined by sunrise or when converting “event date” to exact instants. citeturn45view0turn17search10  
**System:** Often embedded in siddhāntic computation; modern reforms sought standardization for calendars and holiday fixing, noting that locality-based tithi calculation can shift observed dates across places. citeturn43view0  
**Methods:**  
- Traditional: tabular/pāṭha-based counts and cyclic constants (often described in traditional manuals). citeturn21view2  
- Modern: convert to **Julian Date** (continuous-day count) for numerical ephemerides. citeturn17search10turn17search1  
**Typical use:** ephemeris generation, weekday confirmation, calendar computations, some strength calculations and traditional verification in astrology. citeturn23view0turn17search10  

### Civil-clock and location anchors

**Anchor: Civil time (clock time) and timezone/offset.**  
**Data required:** date, clock time, timezone offset (and DST if applicable).  
**Handling:** Astronomical algorithms require an explicit time-scale (UT/UTC/TT distinctions matter in precision contexts); toolkits emphasize conversions among time scales and that observer location can be relevant for some transformations. citeturn17search1turn17search9turn17search10  
**Typical use:** any chart cast for a moment (birth, query, electional, return) in computational practice.

**Anchor: Geolocation (latitude/longitude/altitude) and local horizon.**  
**Data required:** latitude/longitude (altitude optional but can matter for rise/set).  
**Handling:** In pañcāṅga practice, the same date differs by city because sunrise/sunset and local “day” differ; Drik Panchang explicitly treats the pañcāṅga as “valid only for the geo location” and represents timings in local time for that location. citeturn45view0  
**Typical use:** sunrise/sunset; rising sign (lagna); house cusps; local day boundary for tithi observance; electional windows. citeturn45view0turn49view0  

### Sunrise-based day-boundary anchors

**Anchor: Sunrise-to-sunrise day boundary.**  
This is a major cross-discipline anchor in Jyotiṣa and ritual timing.

**Data required:** local sunrise time (and often sunset, next sunrise).  
**Handling:** Drik Panchang states the pañcāṅga “day starts and ends with sunrise.” citeturn45view0  
In classic horoscopic strength contexts, rules may also treat the weekday (dina) as sunrise-to-sunrise. citeturn23view0  
**Methods:** sunrise computation (astronomical), then dividing day/night into units (ghati, muhurta, etc.). citeturn49view0turn45view0  
**Use:** Muhūrta, many vrata/ritual determinations, “special ascendants” in natal analysis, hora/planetary hour schemes, and many “bad timing” avoidances (durmuhurta, gandānta windows, etc.). citeturn22view0turn49view0turn23view0  

### Pañcāṅga limb anchors

**Anchor: Pañcāṅga core limbs (tithi, nakṣatra, yoga, karaṇa, weekday).**  
Drik Panchang defines the five core elements explicitly as tithi, nakshatra, yoga, karana, and weekday, and emphasizes daily use for auspicious/inauspicious periods. citeturn45view0  

Operational definitions commonly used in modern pañcāṅga computation include:
- **Tithi:** based on the Moon–Sun angular separation; common definitions specify a 12° increment cycle. citeturn44search0turn44search1  
- **Nakṣatra:** Moon’s longitude partition into 27 segments of 13°20′ each. citeturn44search0turn45view0  
- **Yoga:** commonly computed from the (Sun+Moon) longitude sum partitioned into 27 segments of 13°20′. citeturn44search0turn44search5  
- **Karaṇa:** half a tithi (6° increments in the same Moon–Sun separation scheme). citeturn44search0  

**Data required:** a moment (or sunrise moment for that location), plus geocentric solar and lunar longitudes; for “day labeling” and observance, you must specify **location** and the sunrise boundary. citeturn45view0turn44search0  
**System:** often nirayana/sidereal practice uses an ayanāṃśa (see below), especially for nakṣatra determination. citeturn6view3turn5search2turn45view0  
**Use:** Muhūrta selection; festival/vow dates; compatibility and remedial timing; reading omens keyed to lunar stations; and as building blocks for derivative yogas (Ravi Yoga, etc.). citeturn45view0turn49view0  

### Natal/radix anchors

**Anchor: Natal chart moment (“Janma”).**  
**Data required:** birth date; birth clock time; birth place coordinates; timezone/DST history; sometimes rectification if uncertain.  
**Handling:** Many derived constructs are explicitly sunrise-relative even within natal astrology; e.g., special ascendants in entity["book","Brihat Parāśara Horā Śāstra","r. santhanam eng tr"] define **Bhava Lagna** and **Horā Lagna** as functions of time elapsed from sunrise to birth (in ghatis), added to the Sun’s longitude at sunrise. citeturn22view0  
**Use:** Horā/Phalita and Nāḍī; also as a compatibility reference for electional charts (muhūrta should “bear a sympathetic connection with the birth chart,” in B.V. Raman’s framing). citeturn48view0turn22view0  

### Moment-of-question / event anchors

**Anchor: Query/event time (“Prasna Lagna” / event chart).**  
**Data required:** the precise time the question is asked/received (or event begins), plus location.  
**Handling:** entity["book","Praśna Mārga","b.v. raman translation"] emphasizes that the **time of question should be given the same importance as the time of birth**, explicitly equating Prasna Lagna to Janma Lagna for interpretive purposes. citeturn19view1  
**Use:** Praśna; Saṃhitā charts for ingresses/eclipses/omens; electional start-times (the elected moment becomes the “birth” of the undertaking). citeturn19view1turn49view0  

### Returns and annual-cycle anchors

**Anchor: Solar return / Varṣa-praveśa (Tājika annual chart).**  
**Data required:** natal Sun longitude; target year; a method to find the instant when transiting Sun equals natal Sun longitude; location for house layout of the return chart.  
**Handling:** In the annual/Tājika manual by M.S. Mehta (Varṣaphala/Tājak), the operational definition is explicit: **erect the horoscope at the moment each year when the Sun reaches the same degree of longitude as at birth**; the “time for making the horoscope changes every year” unlike natal charts. citeturn47view2  
**Methods:**  
- Traditional approximation: “Dhruvankar” constant method (using a year-length constant and multiplying by completed years). citeturn47view2  
- Modern: numerical root-finding with ephemerides (standard astronomical practice). citeturn17search1turn17search10  
**System:** Often discussed in both nirayana and sayana contexts; Mehta’s text explicitly notes solar return in either nirayana/sidereal or otherwise, keyed to matching Sun longitude. citeturn47view2  

### “Dynamic” forecasting anchors

**Anchor: Time-lord systems (daśā) and transits/progressions.**  
**Data required:** natal chart plus a time system definition (e.g., Vimśottarī keyed to Moon’s nakṣatra), and the “current time” for transits. citeturn41view0turn41view3  
**Handling:** Daśā computation requires precise lunar position at birth and nakṣatra partitioning; manuals give rules for computing the “balance” of the starting daśā at birth. citeturn41view3  
**Use:** Horā/Phalita, Nāḍī, Praśna (as complementary timing), and Varṣaphala (annual charts often read alongside daśā frameworks). citeturn19view1turn41view0turn47view2  

### Internal/embodied rhythm anchors

**Anchor: Breath-flow timing (Svara Yoga) and related internal cycles.**  
**Data required:** observed nostril dominance and breath qualities; often referenced relative to sunrise or daily windows.  
**Handling:** In the entity["book","Swara Yoga","muktibodhananda ed 1984"] tradition (Bihar School of Yoga edition), practice times are explicitly sunrise-relative: a recommended window is described as “between 7–8 a.m.” but *must take sunrise into consideration*, interpreted as roughly 1–1.5 hours after sunrise. citeturn37view0  
**Use:** timing actions and practices by breath rhythm; also explicitly claims a relationship between swara and planetary/solar/lunar movements. citeturn37view0  

## Discipline-to-anchor mapping

This section delivers (a) a discipline→anchors table and (b) a comparison matrix. The mapping uses the anchor codes defined here:

- **EPOCH** Era/epoch day-count  
- **LOC** Geolocation & horizon  
- **TIME** Civil time handling (timezone/DST/LMT)  
- **SUN** Sunrise/sunset/solar cycles  
- **PANCH** Pañcāṅga limbs  
- **NATAL** Natal/radix moment  
- **MOMENT** Query/event moment chart  
- **RETURN** Returns (solar/annual)  
- **DYNAMIC** Daśā/transits/progressions  
- **INNER** Breath/internal rhythms  
- **RITUAL** Vrata/ritual timing windows  
- **NUM** Numerical anchors (date/number-based divination)  
- **BIO** Biological/seasonal cycles  

### Table mapping disciplines to temporal anchors

| Discipline (from occult.md) | Primary temporal anchors (codes) | Anchor interpretation in practice |
|---|---|---|
| Siddhānta/Gaṇita (astronomy & ephemerides) | EPOCH, LOC, TIME, SUN, PANCH | Computes the “clockwork” (ephemerides, calendars, rise/set, partitions). citeturn17search1turn17search10turn45view0 |
| Horā/Phalita (natal predictive) | LOC, TIME, SUN, PANCH, NATAL, DYNAMIC | Natal chart + sunrise-relative derived lagnas and time-lord systems. citeturn22view0turn41view0turn49view0 |
| Nāḍī (natal narrative) | LOC, TIME, SUN, PANCH, NATAL, DYNAMIC | Natal-dependent; often heavily nakṣatra/daśā keyed (regional variants likely). citeturn45view0turn41view0 |
| Praśna (horary) | LOC, TIME, SUN, PANCH, MOMENT, DYNAMIC, NUM | Question-time as an anchor equivalent to birth-time; often supplements natal reading; includes numeric divination elements. citeturn19view1turn45view0 |
| Muhūrta (electional) | LOC, TIME, SUN, PANCH, NATAL, MOMENT, DYNAMIC, RITUAL | Elected moment becomes the “birth” of an act; day/night length scaling defines muhūrta units; tied to rituals. citeturn49view0turn48view0turn45view0 |
| Saṃhitā (mundane & omens) | LOC, TIME, SUN, PANCH, MOMENT, DYNAMIC, RITUAL | Time-keys include ingresses/eclipses and “day-limb” omens; locality important for observation. citeturn45view0turn30search3 |
| Lakṣaṇa/Sāmudrika (physiognomy & omens) | TIME, SUN, PANCH, MOMENT, RITUAL | Often keyed to observed moments and ritual calendars; less dependent on natal math unless hybridized. citeturn45view0 |
| Tantra/Mantra/Yantra manuals | LOC, TIME, SUN, PANCH, MOMENT, INNER, RITUAL | Ritual validity commonly depends on lunar days, stars, sunrise windows, and initiation timings; internal rhythm systems may be integrated. citeturn49view0turn37view0 |
| Śaiva/Haṭha/Nāth/Siddha lineages | TIME, SUN, INNER, RITUAL, BIO | Practice schedules often sunrise-relative and breath/energy-cycle keyed; lineage variance is open-ended. citeturn37view0turn50search3 |
| Rasaśāstra | TIME, SUN, RITUAL, BIO | Laboratory/ritual operations use time-unit measures (e.g., “yāma”) and regimen timing; practice texts vary. citeturn50search18turn50search3 |
| Āyurveda | TIME, SUN, BIO, RITUAL | Daily/seasonal regimens and chronotherapeutics: time-of-day and season cycles are core anchors. citeturn50search1turn50search3turn50search15 |
| Vāstu/Śilpa | LOC, TIME, SUN, PANCH, MOMENT, NATAL, RITUAL | Construction/consecration commonly uses muhūrta logic and local-site orientation; many variants. citeturn49view0turn45view0 |
| Ratnaśāstra (gemology) | TIME, SUN, PANCH, NATAL, MOMENT, RITUAL | Gem selection/activation often tied to natal significators and auspicious wearing times (muhūrta). citeturn49view0turn45view0 |
| Vedic & Purāṇic ritual manuals | EPOCH, TIME, SUN, PANCH, RITUAL | Festival/vrata timing: tithi/nakṣatra + sunrise day boundary; cosmological eras surface indirectly. citeturn45view0turn43view0 |
| Dharma/Smṛti/Nibandha | EPOCH, LOC, TIME, SUN, PANCH, RITUAL | “Correct day” is a calendrical-legal question; locality differences acknowledged in standardization debates. citeturn43view0turn45view0 |
| Kāma/Statecraft miscellany | TIME, SUN, RITUAL | Typically light timing dependence, but may inherit auspicious-time norms via broader culture. citeturn49view0 |
| Tājika/Varṣaphala | LOC, TIME, SUN, PANCH, NATAL, RETURN, DYNAMIC | Annual charts anchored to exact solar return; read alongside natal and time-lord frameworks. citeturn47view2turn46search2 |
| Gaṇita/Anka/Yantra (numerical occultism) | TIME, NATAL, MOMENT, NUM, RITUAL | Numbers derived from query/birth moments; used adjunctively in some horary contexts. citeturn19view1 |

### Comparison matrix

✓ = discipline relies on that anchor as a standard input.

| Discipline | EPOCH | LOC | TIME | SUN | PANCH | NATAL | MOMENT | RETURN | DYNAMIC | INNER | RITUAL | NUM | BIO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Siddhānta/Gaṇita (astronomy & ephemerides) | ✓ | ✓ | ✓ | ✓ | ✓ |  |  |  |  |  |  |  |  |
| Horā/Phalita (natal predictive astrology) |  | ✓ | ✓ | ✓ | ✓ | ✓ |  |  | ✓ |  |  |  |  |
| Nāḍī (natal narrative astrology) |  | ✓ | ✓ | ✓ | ✓ | ✓ |  |  | ✓ |  |  |  |  |
| Praśna (horary astrology) |  | ✓ | ✓ | ✓ | ✓ |  | ✓ |  | ✓ |  |  | ✓ |  |
| Muhūrta (electional astrology) |  | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  | ✓ |  | ✓ |  |  |
| Saṃhitā (mundane astrology & omens) |  | ✓ | ✓ | ✓ | ✓ |  | ✓ |  | ✓ |  | ✓ |  |  |
| Lakṣaṇa/Sāmudrika (physiognomy & omens) |  |  | ✓ | ✓ | ✓ |  | ✓ |  |  |  | ✓ |  |  |
| Tantra/Mantra/Yantra (ritual manuals) |  | ✓ | ✓ | ✓ | ✓ |  | ✓ |  |  | ✓ | ✓ |  |  |
| Śaiva/Haṭha/Nāth/Siddha (yogic-alchemical praxis) |  |  | ✓ | ✓ |  |  |  |  |  | ✓ | ✓ |  | ✓ |
| Rasaśāstra (alchemy/iatrochemistry) |  |  | ✓ | ✓ |  |  |  |  |  |  | ✓ |  | ✓ |
| Āyurveda (medicine & regimen) |  |  | ✓ | ✓ |  |  |  |  |  |  | ✓ |  | ✓ |
| Vāstu/Śilpa (architecture & consecration timing) |  | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |  |  | ✓ |  |  |
| Ratnaśāstra (gemology/astrological gem use) |  |  | ✓ | ✓ | ✓ | ✓ | ✓ |  |  |  | ✓ |  |  |
| Vedic & Purāṇic ritual manuals (vrata, cosmology) | ✓ |  | ✓ | ✓ | ✓ |  |  |  |  |  | ✓ |  |  |
| Dharma/Smṛti/Nibandha (law + festival calendrics) | ✓ | ✓ | ✓ | ✓ | ✓ |  |  |  |  |  | ✓ |  |  |
| Kāma/Statecraft miscellany (social/governance arts) |  |  | ✓ | ✓ |  |  |  |  |  |  | ✓ |  |  |
| Tājika/Varṣaphala (annual solar-return techniques) |  | ✓ | ✓ | ✓ | ✓ | ✓ |  | ✓ | ✓ |  |  |  |  |
| Gaṇita/Anka/Yantra (numerical occultism) |  |  | ✓ |  |  | ✓ | ✓ |  |  |  | ✓ | ✓ |  |

#### Anchor prevalence chart (how many disciplines use each anchor)

```
TIME   18  ██████████████████
SUN    17  █████████████████
PANCH  13  █████████████
RITUAL 13  █████████████
LOC    10  ██████████
MOMENT  8  ████████
NATAL   7  ███████
DYNAMIC 6  ██████
EPOCH   3  ███
BIO     3  ███
INNER   2  ██
NUM     2  ██
RETURN  1  █
```

Counts follow directly from the matrix above; interpretive emphasis: **TIME, SUN, PANCH, RITUAL** are the “universal substrate,” while **RETURN** is distinctive to Tājika/Varṣaphala in this corpus (even though returns exist elsewhere historically). citeturn47view2turn45view0turn49view0  

## Cross-discipline overlaps, hybrids, and controversies

### Overlaps and hybrid methods

**Natal–Horary hybridization.** Praśna traditions commonly do not treat horary as isolated; entity["book","Praśna Mārga","b.v. raman translation"] explicitly argues for comparing Prasna charts to birth charts and states that Prasna time should be treated with the same importance as birth time. citeturn19view1  

**Muhūrta as a prescriptive “overlay” on natal fate.** entity["people","B. V. Raman","indian astrologer 1912-1998"] frames Muhūrta as prescriptive/preventive in contrast to natal diagnostication, while simultaneously requiring electional choices to maintain “sympathetic connection” with the birth chart (or at least the name-constellation if birth time is unknown). citeturn48view0turn45view0  

**Tantra & ritual manuals borrowing muhūrta + pañcāṅga.** Even when a Tantra’s core is mantra/nyāsa/initiatory procedure, timing rules often align with day-limb logic (tithi/nakṣatra/muhurtas, gandānta avoidance) that electional astrology systematizes. Raman’s Muhūrta text explicitly treats certain time windows as propitious for meditation and initiation and encodes multiple avoidance periods keyed to ghatis, tithis, and solar ingresses. citeturn49view3turn49view0  

**Svara timing linking internal cycles to cosmic cycles.** The Bihar School edition explicitly states that swara relates to planetary/solar/lunar movements and is used for “timing the swara”; it also recommends practice windows defined relative to sunrise. citeturn37view0  

**Tājika as a syncretic annual system.** Scholarly work on Tājika notes its “Persian/Arab” etymological framing and early transmission; the Brill article on Samarasiṃha situates Tājika as a Sanskritized Perso-Arabic system with distinctive imported techniques. citeturn46search2  
Operationally, annual manuals define Varṣaphala as solar-return anchored and then read like a one-year “natal chart” for that year. citeturn47view2  

### Core controversies and why they matter computationally

**Sunrise vs. midnight day boundary.** Drik Panchang states day starts and ends with sunrise and uses sunrise as an organizing anchor for listing the day’s limbs; BPHS similarly treats calculation and strength contexts in sunrise-relative terms (special lagnas, hora/day computation). citeturn45view0turn22view0turn23view0  
*Impact:* Festival observance dates, tithi labeling, weekday attribution for births near midnight, and electional acceptability can change.

**Mean local time (LMT) vs. standard time.** BPHS explicitly says planetary hours (horā) “are to be calculated for mean local time and not standard time of birth.” citeturn23view0  
*Impact:* Any hour-based calculations (horā lord, some strength measures, hora-based elections) shift by longitude differences—even within the same time zone.

**Sidereal vs. tropical zodiac and ayanāṃśa choice.** Modern computational ecosystems explicitly support multiple ayanāṃśas; Lahiri/Chitrapaksha is widely referenced as an Indian standard in ephemeris toolchains. citeturn6view3turn5search2  
Tājika/Varṣaphala manuals sometimes discuss solar return as “whether nirayana or sidereal,” but also depend operationally on matching Sun longitude in the chosen system. citeturn47view2  
*Impact:* Ascendants, planetary sign placements, nakṣatra assignments, and therefore daśā start/balance—all may change.

**Locality dependence of pañcāṅga.** A major standardization issue noted in calendar reform discussions is that computing tithi for each locality means “the same tithi may not occur on the same day at all places,” motivating “central station” approaches for fixing holidays. citeturn43view0  
Drik Panchang’s own documentation likewise insists the pañcāṅga is geo-location specific. citeturn45view0  
*Impact:* Calendar law (Dharma/Nibandha), vrata timing, and electional windows vary by place.

### Mermaid relationship diagram

```mermaid
flowchart TD
  %% Anchor families
  EPOCH[Era/epoch day-count] --> GA[Gaṇita/Ephemerides]
  TIME[Civil time + time-scales] --> GA
  LOC[Geolocation + horizon] --> GA
  SUN[Sunrise/sunset & solar cycles] --> GA
  GA --> PANCH[Pañcāṅga limbs]

  %% Astrology branches
  NATAL[Natal moment] --> HORA[Horā/Phalita]
  NATAL --> NADI[Nāḍī]
  PANCH --> MUH[Muhūrta]
  PANCH --> RIT[Vrata/Dharma calendrics]

  MOMENT[Query/Event moment] --> PRASHNA[Praśna]
  MOMENT --> SAMHITA[Saṃhitā omens]

  NATAL --> RETURN[Varṣa-praveśa (returns)]
  RETURN --> TAJ[Tājika/Varṣaphala]

  %% Internal timing
  SUN --> INNER[Svara / breath cycles]
  INNER --> TANTRA[Tantra ritual timing]
```

## Worked examples with calculations

The worked examples below demonstrate at least five distinct anchor types: **(1) natal moment → Julian Date & ascendant**, **(2) sunrise-length scaling for muhūrta units**, **(3) pañcāṅga tithi/nakṣatra at sunrise**, **(4) planetary hours with local-mean-time correction**, and **(5) solar return / varṣa-praveśa**. Methods are based on the cited definitions; numerical results are computed by standard astronomical algorithms (continuous day counts and ephemerides) consistent with those definitions. citeturn17search10turn17search1turn49view0turn23view0turn47view2turn45view0  

### Natal anchor example

**Goal:** show how birth date–time–place becomes a computable instant and a chart foundation (including sidereal vs tropical divergence).

**Input (hypothetical native):**
- Birth: 1990‑07‑24 14:35 IST (UTC+05:30)  
- Place: New Delhi region (~28.61°N, ~77.21°E)  
(Example is fictional; used strictly to demonstrate conversions.)

**Step A: convert local clock time to UT/UTC.**  
IST is UTC+05:30 → UT = 14:35 − 05:30 = 09:05. This conversion is the minimum required before Julian Date computation. citeturn17search10  

**Step B: compute Julian Date (JD).**  
The US Naval Observatory defines JD as a continuous day count (starting at Greenwich noon in the epoch definition) and provides standard conversion formulae from Gregorian calendar instants. citeturn17search10  
For 1990‑07‑24 09:05 UT, JD ≈ **2448096.87847** (computed).

**Step C: compute Ascendant (lagna) and illustrate sidereal vs tropical.**  
Once you have JD and location, you can compute house geometry/ascendant. Modern toolchains implement standard astronomical routines for time and coordinate transformation. citeturn17search1turn17search9  
Computed for the example place/time:
- Tropical Ascendant ≈ **236.53°** ecliptic longitude (≈ 26.53° Scorpio).  
- Sidereal Ascendant (Lahiri/Chitrapaksha) ≈ **212.80°** (≈ 2.80° Scorpio).  
- The difference (ayanāṃśa effect) here is ≈ **23.73°**, illustrating how zodiac system choice shifts placements; Lahiri is widely used for nirayana calculations in practice toolchains. citeturn6view3turn5search2  

**Cross-check with classical natal-derived anchors:**  
BPHS defines additional ascendants (Bhava Lagna, Horā Lagna, Ghatika Lagna) from the elapsed time since sunrise at birth, confirming that natal practice often depends on **sunrise as a sub-anchor** even after birth time is known. citeturn22view0turn22view2  

### Sunrise-scaled muhūrta units example

**Goal:** show the “muhūrta” unit as a variable-length subdivision keyed to *local day and night length*.

**Definition basis (Raman):**  
Raman states that each muhūrta is often taken as 48 minutes (2 ghatis) under the simplifying assumption day and night are each 12 hours (30 ghatis), but in calculation one should ascertain the *exact* lengths of day and night; if day length changes (e.g., 28 ghatis), muhūrta length scales accordingly. citeturn49view0  

**Input (New Delhi, 2026‑02‑26):**
- Sunrise: **06:49**  
- Sunset: **18:19**  
Local timings and the sunrise-based day framing are provided by Drik Panchang for New Delhi. citeturn45view0  

**Step A: compute day length.**  
Day length = 18:19 − 06:49 = 11h 30m = **690 minutes**.

**Step B: compute diurnal muhūrta length.**  
Raman’s scaling implies diurnal muhūrta ≈ (day length)/15:  
690 / 15 = **46.0 minutes** per diurnal muhūrta.

**Step C: compute night muhūrta length (if needed).**  
Night length = 24h − 11h30m = 12h30m = **750 minutes**.  
750 / 15 = **50.0 minutes** per nocturnal muhūrta.

**Interpretive note:** This scaling explains why “fixed 48-minute” muhūrtas are a simplifying convention, while strict practice is locally astronomical. citeturn49view0turn45view0  

### Pañcāṅga limb example at sunrise

**Goal:** compute one day’s tithi and nakṣatra at sunrise (a typical anchor for electional, vrata, and daily observance).

**Definition basis:** Drik Panchang treats pañcāṅga as a geo-location specific “Vedic clock” and enumerates its core five limbs; its day starts/ends with sunrise. citeturn45view0  
Operational tithi definitions widely used in explanatory references define a tithi as a 12° increment in Moon–Sun angular separation. citeturn44search0turn44search1  

**Input (New Delhi, 2026‑02‑26 sunrise):**
- Sunrise: **06:49** local time. citeturn45view0  

**Step A: compute solar and lunar longitudes at sunrise.**  
Using geocentric ecliptic longitudes at that instant (computed):  
- Sun longitude ≈ 337.45°  
- Moon longitude ≈ 87.72°

**Step B: compute elongation and tithi index.**  
Elongation = (Moon − Sun) mod 360  
= (87.72 − 337.45) mod 360  
= 110.28°  

Tithi number = floor(110.28 / 12) + 1  
= floor(9.19) + 1  
= **10** → **Śukla Daśamī** (waxing half, 10th tithi). citeturn44search1turn45view0  

**Step C: compute nakṣatra.**  
Nakṣatra uses the Moon’s (typically sidereal) longitude partitioned into 27 sectors of 13°20′. citeturn44search0turn5search2turn6view3  
Computed result at sunrise: **Mṛgaśīrṣa** (and Drik Panchang’s day page agrees: Mrigashira “upto 12:11 PM”). citeturn45view0  

**Cross-check against a published pañcāṅga:**  
Drik Panchang explicitly lists for New Delhi on 2026‑02‑26: Shukla Paksha Dashami up to **12:33 AM Feb 27**, and Mrigashira up to **12:11 PM**. citeturn45view0  

### Planetary hours example with local-mean-time correction

**Goal:** show a classic “hour-based” anchor and the importance of local mean time.

**Definition basis (BPHS):**
- Horā = planetary hour; **each day from sunrise to sunrise** is divided into 24 equal hours (also described as 2.5 ghatikas).  
- The first horā is ruled by the weekday lord, and rulers follow a 7-planet sequence.  
- **Horā must be calculated for mean local time, not standard time of birth.** citeturn23view0  

**Input (New Delhi, 2026‑02‑26):**
- Sunrise (standard/local time listing): ~06:49. citeturn45view0  
- Weekday: Thursday (“Guruwara”). citeturn45view0  
Thursday’s first hour lord is Jupiter by the weekday-lord rule. citeturn23view0  

**Step A: compute local mean time (LMT) offset.**  
IST standard meridian is 82.5°E; New Delhi longitude in the Drik record is ~77.22°E. citeturn40search2turn45view0  
Longitude difference ≈ −5.28° → time difference ≈ −5.28 × 4 minutes ≈ **−21.1 minutes**.  
So LMT ≈ IST − 21 minutes.

**Step B: compute the first few horās (equal 60-minute blocks from sunrise in LMT).**  
Let sunrise be 06:49 IST → ~06:28 LMT.  
Then (illustrative first 7):
- 06:28–07:28 Jupiter  
- 07:28–08:28 Mars  
- 08:28–09:28 Sun  
- 09:28–10:28 Venus  
- 10:28–11:28 Mercury  
- 11:28–12:28 Moon  
- 12:28–13:28 Saturn  
Sequence repeats. citeturn23view0  

**Interpretive note:** Many modern practitioners ignore the LMT correction and compute in standard time; BPHS’s explicit instruction makes this a high-impact convention choice. citeturn23view0  

### Solar return / Varṣa-praveśa example

**Goal:** compute the annual chart anchor moment: the instant the Sun returns to its natal longitude.

**Definition basis:**  
Mehta’s Varṣaphala/Tājak manual defines solar return (varṣa-praveśa) as the time when the Sun returns to the same degree of longitude as in the birth horoscope; this moment is the “nodal point” at which the annual horoscope is erected. citeturn47view2  

**Input (same hypothetical native as natal example):**
- Natal Sun longitude (tropical, computed): **121.223°**.

**Step A: search around the birthday in the target year.**  
Because the return occurs near the natal date each year, begin near 2026‑07‑24 and solve for Sun_longitude(t) = natal_sun_longitude. citeturn47view2turn17search10  

**Step B: compute the return instant.**  
Using ephemerides to solve numerically, the Sun reaches 121.223° again at approximately:  
- **2026‑07‑24 01:57:35 UT** (computed)  
- which corresponds to **2026‑07‑24 07:27:35 IST**.

**Step C: interpretive consequences.**  
The annual chart is then cast *for that instant* (and for a chosen location—often birthplace or current residence, depending on practitioner rule), and its relevance is defined as one year in the Varṣaphala approach. citeturn47view2turn46search2  

## Methodological notes, limitations, and open-ended variants

### Time-scales and precision expectations

Modern astronomical libraries distinguish UT/UTC/TT and related time scales; authoritative tool documentation emphasizes that “in precise work the timescale should be specified,” and routines exist for time-scale conversion. citeturn17search1turn17search6turn17search9turn17search10  
Most traditional Jyotiṣa manuals are not written in those terms, so modern implementations must choose a convention (typically UT/UTC for civil instants and TT for ephemerides internally).

### What counts as “the day” is discipline-shaping

The sunrise-to-sunrise day boundary is not merely a calendrical preference—it determines:
- which “day” a tithi belongs to locally, citeturn43view0turn45view0  
- which weekday lord governs a birth or event for some computations, citeturn23view0  
- and which muhūrta segments are considered diurnal vs nocturnal. citeturn49view0  

Disciplines rooted in vrata/ritual law and electional practice are therefore more sensitive to sunrise definitions than disciplines that work primarily with abstract instants (e.g., some return/transit computations).

### Regional variants explicitly left open by the corpus structure

Because `occult.md` intentionally aggregates heterogeneous regional and lineage corpora, the following remain open-ended and should be treated as *expected* variance points rather than “errors”:

- **Month systems** (amānta vs pūrṇimānta) and regional pañcāṅga traditions (Drik Panchang itself offers multiple calendar types). citeturn45view0  
- **Ayanāṃśa standards** and whether a discipline’s computation is sayana (tropical) or nirayana (sidereal). citeturn6view3turn5search2  
- **Return-chart locality** (birthplace vs current residence) and whether “active” relocation techniques are used (common in modern return practice, but not uniformly standardized in the traditional texts referenced here). citeturn47view2turn46search2  
- **Vāstu and Rasaśāstra timing**: some lineages encode detailed timing rules in texts not directly accessible in English in this evidence set; this report therefore anchors those disciplines primarily through their shared dependency on muhūrta/pañcāṅga and documented time-unit practice (e.g., yāma as a 3-hour unit used in Rasaśāstra terminology references). citeturn49view0turn50search18  

### Where this report is evidentially strongest vs. weaker

**Strongest (direct operational definitions available in English practitioner manuals):**
- Sunrise-relative natal derivatives (Bhava Lagna, Horā Lagna, Ghatika Lagna). citeturn22view0turn22view2  
- Horary anchor equality of query-time and birth-time. citeturn19view1  
- Muhūrta scaling by actual day/night length. citeturn49view0  
- Planetary hours and local mean time requirement. citeturn23view0  
- Solar return/varṣa-praveśa as the anchor for annual charts. citeturn47view2  
- Pañcāṅga as location-specific, sunrise-bounded “Vedic clock” with five limbs. citeturn45view0turn44search0  

**Weaker (open-ended, inferred from secondary summaries or general discipline logic):**
- Detailed internal timing rules inside many Tantra/Vāstu/Rasaśāstra sub-traditions listed in `occult.md` but not directly quotable here in a primary English translation; these are mapped conservatively through shared anchors rather than asserted as uniform rules. citeturn50search18turn49view0  

### Notes on Buddhist and Jain calendrical/astrological anchors

The Buddhist Tantric section in `occult.md` is largely a list of high tantra corpora, with **Kālacakra** especially associated (in broader scholarship) with calendrical and astrological cycles; Tibetan calendrical practice explicitly defines tithi as a 12° Moon–Sun elongation increment and defines the “natural day” as dawn-to-dawn, paralleling many Indian day-boundary intuitions. citeturn38search3turn38search1  
The Jain section is a placeholder in the file; nevertheless, Jain encyclopedic references describe Muhūrta analysis using pañcāṅga components (tithi, nakṣatra, weekday, yoga, karaṇa) as a basis for suitability of actions, indicating convergence on the same anchor stack. citeturn38search10