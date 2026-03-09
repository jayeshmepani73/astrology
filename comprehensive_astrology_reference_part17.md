# Comprehensive Codebase Reference - Part 18: Panchanga Module

This section provides a complete, line-by-line breakdown of the Panchanga (5 limbs of time) and Muhurta (Electional Astrology) modules, covering all functions in the `astrology/panchanga` directory.

---

## File: `astrology/panchanga/panchanga.py`
- **Purpose**: Calculates the 5 core limbs of the Hindu Calendar (Tithi, Vara, Nakshatra, Yoga, Karana), calendar logic (Ayana, Ritu, Samvat), and Muhurta mathematical checks.
- **Imports**: `normalize`, `get_planets`, `get_sunrise_sunset`.

### Element Calculators
- **`get_nakshatra_info(longitude)`**: Converts longitude into minutes (`lon * 60`). Finds the index `(minutes // 800)`. Returns the Nakshatra name, Pada (quarter, 1-4), and ruling lord.
- **`get_karana(sun_lon, moon_lon)`**: Half of a Tithi. Computes `(moon - sun)`. Modulo math assigns names from `STHIRA_KARANAS` (fixed) or `CHARA_KARANAS` (moving).
- **`calculate_tithi(sun_lon, moon_lon)`**: `diff = (moon - sun)`. Index = `int(diff / 12) + 1`. Paksha is Shukla (1-15) or Krishna (16-30). Also computes exact fraction remaining.
- **`calculate_yoga(sun_lon, moon_lon)`**: Sums the longitudes. Divides by `13.333...`. Returns name from `YOGA_NAMES`.
- **`calculate_vara(birth_data)`**: Weekday at sunrise. Modifies the Python `.weekday()` by decrementing the day if the actual birth time was *before* the local sunrise.

### Calendar Logic
- **`get_ayana(sun_lon)`**: Uttarayana (Northern course, Sun 270-90) vs Dakshinayana (Southern course, Sun 90-270).
- **`get_ritu(sun_lon)`**: Maps the Sun's current sign index strictly to the 6 Hindu seasons.
- **`get_samvat(year, month)`**: Computes Vikram Samvat (+57 years) and Saka Samvat (-78 years). Adjusts based on month (Chaitra start).
- **`get_samvatsara(v_samvat)`**: Modulo 60 cycle to get the Jovian Year name.
- **`get_hindu_month(sun_lon, moon_lon, paksha)`**: Defines Amanta (ends on new moon) and Purnimanta (ends on full moon) month names based on Sun's sign.

### Function: `get_panchanga(...)`
- **Logic**: Master aggregator. Calls all above functions. Calculates precise sunrise/sunset times, `Ishtkaal` (elapsed time since sunrise in Ghati:Pala:Vipala format), and the planetary positions precisely at the moment of sunrise (needed for Sree Lagna).

### Muhurta Mathematics
- **`calculate_panchaka_rahita(tithi, vara, nak, lagna)`**: Auspicious time check. Sums the 4 values. Calculates `remainder = sum % 9`. Remainders 1,2,4,6,7 map to specific severe Doshas (Mrityu, Agni, Raja, Chora, Roga). 0,3,5,8 are auspicious.
- **`check_21_mahadoshas(t_planets, asc_lon, asc_sign)`**: Implements a subset of classical severe flaws:
  - *Bhrigu Shatka*: Venus explicitly in 6th house (disastrous for marriage).
  - *Kujasthama*: Mars explicitly in 8th house.
  - *Karthari Dosha*: Lagna hemmed by malefics exactly in 2nd and 12th houses.
  - *Sagraha Chandra*: Moon conjoined with any planet.
  - *Udayasta Shuddhi*: Any malefic in the 1st or 7th house.
- **`calculate_kunda_lagna(asc_lon)`**: Exact birth time rectification tool. Formula: `(Ascendant * 81.0) % 360.0`.

---

## File: `astrology/panchanga/muhurta.py`
- **Purpose**: Computes smaller time divisions for auspicious planning.

### Function: `calculate_hora(...)`
- **Logic**: Divides Day (Sunrise to Sunset) and Night into 12 unequal parts. Evaluates elapsed time to find the current interval index. Uses the Surya Siddhanta Lord Sequence (Sun, Ven, Mer, Mon, Sat, Jup, Mar) starting from the current Weekday Lord.

### Function: `calculate_chogadiya(...)`
- **Logic**: Divides Day and Night into 8 equal parts. Uses hardcoded sequences based on the Weekday (e.g. Sunday Day = Udveg, Chal, Labh, Amrit, Kaal, Shubh, Rog, Udveg). Returns current interval and auspiciousness flag.

### Function: `calculate_bad_times(...)`
- **Logic**: Calculates Rahu Kaal, Gulika, and Yamaganda. Divides the day into exactly 8 parts. Uses specific index maps for each day of the week to identify which of the 8 parts is afflicted.

### Function: `calculate_tarabala(birth_nak_idx, transit_nak_idx)`
- **Logic**: Star strength. Distance = `(transit - birth) % 27 + 1`. Tara number = `distance % 9`. 
  - Auspicious Taras: 2(Sampat), 4(Kshema), 6(Sadhaka), 8(Mitra), 9(Ati-Mitra).
  - Applies strict Paryaya (Cycle) rejection rules: Janma Tara is rejected in 1st cycle, Vipat in 2nd, Pratyak in 3rd.

### Function: `calculate_chandrabala(birth_moon_sign, transit_moon_sign)`
- **Logic**: Lunar strength. Distance = `(transit - birth) % 12 + 1`. Good houses: 1, 3, 6, 7, 10, 11. Bad houses: 2, 4, 5, 8 (Ashtama Chandra - highly dangerous), 9, 12.

### Function: `calculate_abhijit_muhurta(sunrise_dt, sunset_dt)`
- **Logic**: The universally auspicious time. Divides the day into 15 equal parts. The 8th part (centered around true solar noon) is Abhijit Muhurta.

---

## File: `astrology/panchanga/muhurta_chintamani.py`
- **Purpose**: Ashtakoota (36-point) marriage compatibility and Hemadri Remedial mapping.

### Class: `AshtakootaEngine`
- **Logic**: 8 strict Boolean rules matching bride and groom:
  - **Varna (1)**: Groom's spiritual caste must be >= Bride's.
  - **Vashya (2)**: Dominance classification (e.g. Chatushpada vs Manava).
  - **Tara (3)**: Nakshatra distance mod 9.
  - **Yoni (4)**: Sexual compatibility based on animal mapping (Same=4, Friendly=3, Neutral=2, Enemy=0).
  - **Graha Maitri (5)**: Rashi Lord friendship.
  - **Gana (6)**: Temperament (Deva, Manushya, Rakshasa).
  - **Bhakoot (7)**: Relative Rashi distance. 2/12, 5/9, and 6/8 are severe Doshas (score 0).
  - **Nadi (8)**: Physiological pulse. Must NOT be the same. Same Nadi = Dosha = 0.
- **`calculate_ashtakoota()`**: Master aggregator. Threshold logic: Total >= 18 AND No Nadi Dosha AND No Bhakoot Dosha = Excellent. Handles edge cases.

### Class: `HemadriRemedialEngine`
- **Logic**: Recommends classical Dana (Donation) and Vrata (Observance).
- Evaluates Shadbala < Threshold AND Placement in Dusthana (6,8,12) to classify severity (Severe, Moderate, Mild). Maps to exact `DANA_PRESCRIPTIONS` (e.g. Mars = Red Lentils/Copper on Tuesday).

---

## File: `astrology/panchanga/dharma_sindhu.py`
- **Purpose**: Kala Nirnaya (Time Resolution) engine from Dharma Sindhu / Nirnaya Sindhu.

### Class: `KalaNirnayaEngine`
- **`determine_viddha_tithi(...)`**: Resolves Tithi overlap. Evaluates exact JD boundaries against Sunrise. If the previous Tithi crosses into the post-sunrise window, the current Tithi is "Viddha" (pierced).
- **`determine_ekadashi(...)`**: Smarta vs Vaishnava logic. Smarta considers sunrise. Vaishnava strict rule: Dashami must NOT pierce the Arunodaya window (96 minutes before sunrise). If it does, Ekadashi is Viddha and fasting moves to Mahadvadashi.
- **`calculate_punya_kaal(...)`**: Defines the auspicious window around a Sankranti. Shifts based on Day vs Night occurrence.
- **`resolve_festival_date(...)`**: Uses `karmakala_type`. Festivals like Rama Navami require the tithi to exist at `madhyahna` (noon). Janmashtami requires it at `nishitha` (midnight). Searches exact limits to declare the observance day.

---

## File: `astrology/panchanga/sankranti.py`
- **Purpose**: Calculates Makar Sankranti Ingress and characteristics.

### Functions:
- **`find_makar_sankranti_ingress()`**: Binary search algorithm iterating through days, hours, and minutes to find the exact UTC minute the Sun's sidereal longitude crosses 270.0 degrees.
- **`calculate_sankranti_phala()`**: Predicts the 15 qualities of the Sankranti Purusha based on the exact moment of ingress. Maps the Ingress Vara, Karana, Nakshatra, and Navamsha to predict Name, Vehicle, Clothes, Weapon, Caste, Posture, and Direction.