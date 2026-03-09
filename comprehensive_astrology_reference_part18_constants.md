# Comprehensive Codebase Reference - Part 19: Constants Data Dictionary

This section provides a complete breakdown of `astrology/constants.py`, explicitly addressing the comprehensive coverage of Shadbala, D60 Deities, Tajika, Vimshopaka, Conditional Dashas, KP, Panchanga, Avkahada, Numerology, and Lal Kitab.

---

## File: `astrology/constants.py`
- **Purpose**: A massive (6,200+ line) static repository housing all astronomical, astrological, and mathematical lookup tables.

### 1. SHADBALA CONSTANTS
- **`NAISARGIKA_BALA_VALUES`**: Pre-calculated static natural strengths. Sun=60.0, Moon=51.428571429, Venus=42.857142857, Jupiter=34.285714286, Mercury=25.714285714, Mars=17.142857143, Saturn=8.571428571.
- **`DIG_BALA_ANGLES`**: The peak directional strength (in degrees). Sun/Mars=180 (10th house), Moon/Venus=0 (4th), Jupiter/Mercury=90 (1st), Saturn=270 (7th).
- **`STHANA_BALA_POINTS`**: Positional dignity points mapped precisely: Moolatrikona=45.0, Own=30.0, GreatFriend=22.5, Friend=15.0, Neutral=10.0, Enemy=4.0, GreatEnemy=2.0, Debilitated=0.0.
- **`MINIMUM_SHADBALA_REQUIREMENTS`**: Rupa thresholds required to be considered "strong". Sun=6.5, Moon=6.0, Mars=5.0, Mercury=7.0, Jupiter=6.5, Venus=5.5, Saturn=5.0.

### 2. D60 (SHASHTYAMSA) DEITIES
- **`D60_DEITIES`**: The complete sequential list of 60 presiding deities determining karmic root causes.
  - 1-10: Ghora, Rakshasa, Deva, Kubera, Yaksha, Kinnara, Bhrashta, Kulaghna, Garala, Vahni
  - 11-20: Maya, Purishaka, Apampati, Marutwan, Kaala, Sarpa, Amrita, Indu, Mridu, Komala
  - 21-30: Heramba, Brahma, Vishnu, Maheshwara, Deva, Ardra, Kalinasha, Kshiteesha, Kamalakar, Mandagul
  - 31-40: Mrityu, Kaala, Dava, Ghora, Yama, Kantaka, Sudha, Amrita, PurnaChandra, Vishadagdha
  - 41-50: Kulanasha, Vamshakshaya, Utpata, Kaalarupa, Saumya, Komala, Sheetala, Karaladamshtra, Chandramukhi, Praveena
  - 51-60: Kaalapavaka, Dandayudha, Nirmala, Saumya, Krura, Atisheetala, Amrita, Payodhi, Bhramana, Chandrarekha

### 3. TAJIKA CONSTANTS (VARSHPHAL)
- **`TAJIKA_DEEPTAMSHA` (Orbs)**: Sun=15, Moon=12, Mars=8, Mercury=7, Jupiter=9, Venus=7, Saturn=9.
- **`HADDA_TERMS`**: Persian mathematical bounds (Hudud) dividing each 30-degree sign into 5 unequal parts ruled by Jupiter, Venus, Mercury, Mars, Saturn.
- **`SAHAMS`**: The 50 Arabic Parts (e.g. Punya, Vidya, Yasha, Karma) mapped with distinct `Day` and `Night` `(A - B) + C` formulas.

### 4. VIMSHOPAKA BALA
- **`VARGA_VISWA_POINTS`**: Own=20, GreatFriend=18, Friend=15, Neutral=10, Enemy=7, GreatEnemy=5.
- **`VIMSHOPAKA_WEIGHTS`**: Array defining the distribution of the 20 total points across Shadvarga, Saptavarga, Dashavarga, and Shodashavarga schemes.

### 5. CONDITIONAL DASHAS
- **`ASHTOTTARI`**: 108 Years (Sun, Moon, Mars, Mer, Sat, Jup, Rah, Ven).
- **`SHODASHOTTARI`**: 116 Years (Sun, Mar, Jup, Sat, Ket, Moo, Mer, Ven).
- **`DWISAPTATI SAMA`**: 72 Years (Sun, Moo, Mar, Mer, Jup, Ven, Sat, Rah - all strictly 9 years).
- **`DWADASHOTTARI`**: 112 Years (Sun, Jup, Ket, Mer, Rah, Mar, Sat, Moo).
- **`SHAT-TRIMSHAT SAMA`**: 36 Years (Moo, Sun, Jup, Mar, Mer, Sat, Ven, Rah).
- **`PANCHOTTARI`**: 105 Years (Sun, Mer, Sat, Mar, Ven, Moo, Jup).
- **`SHATABDIKA`**: 100 Years (Sun=5, Moo=5, Ven=10, Mer=10, Jup=20, Mar=20, Sat=30).
- **`CHATURASHITI SAMA`**: 84 Years (Sun, Moo, Mar, Mer, Jup, Ven, Sat - all exactly 12 years).

### 6. KRISHNAMURTI PADDHATI (KP)
- **`NAK_SPAN_DEG` / `NAK_SPAN_MIN`**: 13°20' / 800 minutes.
- **`KP_ASPECTS`**: Conjunction (0), Sextile (60), Square (90), Trine (120), Opposition (180).
- **`TOTAL_DASHA_YEARS`**: 120. Used for dividing the Sub-lord fractional spans.

### 7. PANCHANGA CONSTANTS
- **`TITHI_NAMES`**: 30 Lunar days mapped across Shukla and Krishna Paksha.
- **`YOGA_NAMES`**: 27 mathematical sum combinations (Vishkumbha to Vaidhriti).
- **`VARA_NAMES`**: 7 Weekdays.
- **`RITU_NAMES`**: 6 Seasons (Vasanta, Grishma, Varsha, Sharad, Hemanta, Shishira).
- **`HINDU_MONTHS`**: 12 Sidereal Months (Chaitra to Phalguna).
- **`SAMVATSARA_NAMES`**: The 60 Jovian years (Prabhava to Kshaya).

### 8. AVKAHADA DATA & CHAKRAS
- **`NAKSHATRA_ATTRS`**: Complete array mapping every Nakshatra to its Gana, Yoni, Nadi, Symbol, Deity, and Tatva.
- **`NAKSHATRA_SOUNDS`**: The 4 distinct Nama Akshara (naming syllables) for all 27 stars.
- **`GHATAK_TABLE`**: The matrix of inauspicious months, days, tithis, and nakshatras mapped to every Moon Sign.
- **`SBC_VOWELS` & `SBC_CONSONANTS`**: Vowel/Consonant mappings used strictly for generating the Sarvatobhadra Chakra.

### 9. NUMEROLOGY
- **`CHALDEAN_CHARMAP`**: A=1, B=2, C=3, D=4, E=5, U=6, O=7, F=8 (Note: 9 is omitted in Chaldean).
- **`PYTHAGOREAN_CHARMAP`**: Continuous 1-9 mapping standard alphabet A-Z.
- **`VEDIC_NUMEROLOGY_RELATIONSHIPS`**: Maps numeric rulers (1=Sun to 9=Mars) and lists their friendly/neutral/enemy numbers based on planetary alignments.

### 10. LAL KITAB CONSTANTS
- **`ARTIFICIAL_PLANETS` (Masnui Grahas)**:
  - Sun + Venus = Jupiter
  - Sun + Saturn = Mars (Negative)
  - Sun + Mercury = Venus
  - Mars + Saturn = Rahu
  - Venus + Saturn = Ketu
- **`HOUSE_SIGNIFICATORS_LK`**: Specific Lal Kitab overrides for house ownership and Karakas.
- **`LK_DASHA_SEQ`**: 35-Year planetary progression sequence.
- **`LAL_KITAB_DEBT_REMEDIES`**: Text descriptions for pacifying all 9 karmic Rins (e.g. Pitra Rin, Matru Rin).