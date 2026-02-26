"""
Centralized constants for the Astrology & Astronomy Engine.
"""

import swisseph as swe

# ==============================================================================
# BASIC LISTS
# ==============================================================================

ZODIAC_SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

ODD_SIGNS = [0, 2, 4, 6, 8, 10]
EVEN_SIGNS = [1, 3, 5, 7, 9, 11]

MOVABLE_SIGNS = [0, 3, 6, 9]
FIXED_SIGNS = [1, 4, 7, 10]
DUAL_SIGNS = [2, 5, 8, 11]

PLANETS_LIST = [
    "Sun",
    "Moon",
    "Mars",
    "Mercury",
    "Jupiter",
    "Venus",
    "Saturn",
    "Rahu",
    "Ketu",
]

# Nakshatra Lords (Nadi/Vimshottari order)
# 0: Ashwini (Ketu), 1: Bharani (Venus)...
NAKSHATRA_LORDS = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
] * 3

# 28 Nakshatras (Used in Sarvatobhadra, Kota Chakra, etc.)
# Abhijit is inserted between Uttarashada and Shravana
NAKSHATRAS_28 = [
    "Ashvini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashirsha",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "Purvashadha",
    "Uttarashadha",
    "Abhijit",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]

# Aksaras / Vowels for Sarvatobhadra Chakra Corners
SBC_VOWELS = {"NE": "A", "SE": "I", "SW": "U", "NW": "E"}

# SBC Consonants mapped roughly to direction paths
SBC_CONSONANTS = {
    "East": ["Bha", "Ma", "Da", "Tha", "Ta"],
    "South": ["Na", "Ya", "Ra", "La", "Va"],
    "West": ["Sha", "Sa", "Sa", "Ha", "Sa"],
    "North": ["Ksha", "Tra", "Gya", "Gha", "Nya"],
}

# Sign Ownership
# 0=Ar(Mar), 1=Ta(Ven), 2=Ge(Mer), 3=Cn(Mo), 4=Le(Su), 5=Vi(Mer)
# 6=Li(Ven), 7=Sc(Mar), 8=Sg(Jup), 9=Cp(Sat), 10=Aq(Sat), 11=Pi(Jup)
SIGN_LORDS = {
    0: "Mars",
    1: "Venus",
    2: "Mercury",
    3: "Moon",
    4: "Sun",
    5: "Mercury",
    6: "Venus",
    7: "Mars",
    8: "Jupiter",
    9: "Saturn",
    10: "Saturn",
    11: "Jupiter",
}

# ==============================================================================
# PLANETARY ATTRIBUTES
# ==============================================================================

NATURAL_BENEFICS = ["Jupiter", "Venus", "Moon", "Mercury"]
NATURAL_MALEFICS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
NATURAL_MALEFICS_WITHOUT_NODES = ["Sun", "Mars", "Saturn"]

# Rays (Kalas) for Indu Lagna etc.
PLANETARY_RAYS = {
    "Sun": 30,
    "Moon": 16,
    "Mars": 6,
    "Mercury": 8,
    "Jupiter": 10,
    "Venus": 12,
    "Saturn": 1,
}

# Combustion Degrees (BPHS/Standard)
COMBUSTION_ORBS = {
    "Moon": 12.0,
    "Mars": 17.0,
    "Mercury": 14.0,  # 12 if retrograde (handled in logic)
    "Jupiter": 11.0,
    "Venus": 10.0,  # 8 if retrograde (handled in logic)
    "Saturn": 15.0,
}

# Retrograde-specific orbs for inner planets
COMBUSTION_ORBS_RETRO = {"Mercury": 12.0, "Venus": 8.0}

# ==============================================================================
# DIGNITIES & RELATIONSHIPS
# ==============================================================================

# Exaltation Signs (Uchcha)
EXALTATION_SIGNS = {
    "Sun": 0,  # Aries
    "Moon": 1,  # Taurus
    "Mars": 9,  # Capricorn
    "Mercury": 5,  # Virgo
    "Jupiter": 3,  # Cancer
    "Venus": 11,  # Pisces
    "Saturn": 6,  # Libra
    "Rahu": 2,  # Gemini
    "Ketu": 8,  # Sagittarius
}

DEBILITATION_SIGNS = {
    "Sun": 6,
    "Moon": 7,
    "Mars": 3,
    "Mercury": 11,
    "Jupiter": 9,
    "Venus": 5,
    "Saturn": 0,
    "Rahu": 7,
    "Ketu": 1,
}

# Moolatrikona Ranges (BPHS)
# Format: Planet: (Sign Index, Start Deg, End Deg)
# Sun: Leo 0-20, Moon: Taurus 3-30 (after exaltation deg)
# Mars: Aries 0-12 (rest is Own), Mercury: Virgo 16-20 (15 is Exalt)
# Jupiter: Sagittarius 0-10, Venus: Libra 0-15, Saturn: Aquarius 0-20
MOOLATRIKONA_RANGES = {
    "Sun": (4, 0, 20),
    "Moon": (1, 3, 30),
    "Mars": (0, 0, 12),
    "Mercury": (5, 16, 20),
    "Jupiter": (8, 0, 10),
    "Venus": (6, 0, 15),
    "Saturn": (10, 0, 20),
}

MOOLATRIKONA_SIGNS = [4, 1, 0, 5, 8, 6, 10]

# Planetary Aspects (Graha Drishti)
# Each planet aspects the 7th house. Mars/Jupiter/Saturn have special aspects.
# Rahu/Ketu aspects are debated; 5,7,9 is common in practice.
ASPECT_RULES = {
    "Sun": [7],
    "Moon": [7],
    "Mercury": [7],
    "Venus": [7],
    "Mars": [4, 7, 8],
    "Jupiter": [5, 7, 9],
    "Saturn": [3, 7, 10],
    "Rahu": [5, 7, 9],
    "Ketu": [5, 7, 9],
}

# BPHS (naisargika maitri)
PARASHARA_RELATIONSHIPS = {
    "Sun": {
        "friends": ["Moon", "Mars", "Jupiter"],
        "neutrals": ["Mercury"],
        "enemies": ["Venus", "Saturn", "Rahu", "Ketu"],
    },
    "Moon": {
        "friends": ["Sun", "Mercury"],
        "neutrals": ["Mars", "Jupiter", "Venus", "Saturn"],
        "enemies": ["Rahu", "Ketu"],
    },
    "Mars": {
        "friends": ["Sun", "Moon", "Jupiter", "Ketu"],
        "neutrals": ["Venus", "Saturn"],
        "enemies": ["Mercury", "Rahu"],
    },
    "Mercury": {
        "friends": ["Sun", "Venus"],
        "neutrals": ["Mars", "Jupiter", "Saturn", "Rahu", "Ketu"],
        "enemies": ["Moon"],
    },
    "Jupiter": {
        "friends": ["Sun", "Moon", "Mars"],
        "neutrals": ["Saturn", "Rahu", "Ketu"],
        "enemies": ["Mercury", "Venus"],
    },
    "Venus": {
        "friends": ["Mercury", "Saturn", "Rahu", "Ketu"],
        "neutrals": ["Mars", "Jupiter"],
        "enemies": ["Sun", "Moon"],
    },
    "Saturn": {
        "friends": ["Mercury", "Venus", "Rahu", "Ketu"],
        "neutrals": ["Jupiter"],
        "enemies": ["Sun", "Moon", "Mars"],
    },
}

# Nodes: Consensus of Garga Hora, Jaimini, and Nadi texts.
NODE_RELATIONSHIPS = {
    "Rahu": {
        "friends": ["Jupiter", "Venus", "Saturn"],
        "neutrals": ["Mercury"],
        "enemies": ["Sun", "Moon", "Mars"],
        "source": "Garga Hora / Jaimini / Nadi Consensus",
    },
    "Ketu": {
        "friends": ["Mars", "Venus", "Saturn"],
        "neutrals": ["Mercury", "Jupiter"],
        "enemies": ["Sun", "Moon"],
        "source": "Garga Hora / Jaimini / Nadi Consensus",
    },
}

# Jaimini Rashi Drishti (Sign Aspects)
# Chara (Movable) signs aspect Sthira (Fixed) signs, excluding adjacent.
# Sthira (Fixed) signs aspect Chara (Movable) signs, excluding adjacent.
# Dwiswabhava (Dual) signs aspect other Dwiswabhava (Dual) signs.
JAIMINI_RASHI_ASPECTS = {
    0: [4, 7, 10],  # Aries aspects Leo, Scorpio, Aquarius
    1: [3, 6, 9],  # Taurus aspects Cancer, Libra, Capricorn
    2: [5, 8, 11],  # Gemini aspects Virgo, Sagittarius, Pisces
    3: [1, 7, 10],  # Cancer aspects Scorpio, Aquarius, Taurus
    4: [0, 6, 9],  # Leo aspects Libra, Capricorn, Aries
    5: [2, 8, 11],  # Virgo aspects Sagittarius, Pisces, Gemini
    6: [1, 4, 10],  # Libra aspects Aquarius, Taurus, Leo
    7: [0, 3, 9],  # Scorpio aspects Capricorn, Aries, Cancer
    8: [2, 5, 11],  # Sagittarius aspects Pisces, Gemini, Virgo
    9: [1, 4, 7],  # Capricorn aspects Taurus, Leo, Scorpio
    10: [0, 3, 6],  # Aquarius aspects Aries, Cancer, Libra
    11: [2, 5, 8],  # Pisces aspects Gemini, Virgo, Sagittarius
}

# ==============================================================================
# NAKSHATRA & DASHA CONSTANTS
# ==============================================================================

NAKSHATRA_NAMES = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashirsha",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshta",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]

NAKSHATRAS = NAKSHATRA_NAMES

VIMSHOTTARI_ORDER = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
]

DASHA_YEARS = {
    "Ketu": 7,
    "Venus": 20,
    "Sun": 6,
    "Moon": 10,
    "Mars": 7,
    "Rahu": 18,
    "Jupiter": 16,
    "Saturn": 19,
    "Mercury": 17,
}

# ==============================================================================
# SIGN & HOUSE GROUPS
# ==============================================================================

MOVABLE_SIGNS = [0, 3, 6, 9]  # Chara
FIXED_SIGNS = [1, 4, 7, 10]  # Sthira
DUAL_SIGNS = [2, 5, 8, 11]  # Dwiswabhava

KENDRA_HOUSES = [1, 4, 7, 10]
TRIKONA_HOUSES = [1, 5, 9]
PANAPARA_HOUSES = [2, 5, 8, 11]
APOKLIMA_HOUSES = [3, 6, 9, 12]
DUSTHANA_HOUSES = [6, 8, 12]
UPACHAYA_HOUSES = [3, 6, 10, 11]
TRISHADAYA_HOUSES = [3, 6, 11]
MARAKA_HOUSES = [2, 7]

# ==============================================================================
# UPAGRAHA CONSTANTS
# ==============================================================================

# Mandi Rising Ghatis (Weekday Index 0=Sun ... 6=Sat)
MANDI_GHATI_DAY = {0: 26, 1: 22, 2: 18, 3: 14, 4: 10, 5: 6, 6: 2}

MANDI_GHATI_NIGHT = {0: 10, 1: 6, 2: 2, 3: 26, 4: 22, 5: 18, 6: 14}

# BPHS Rahu/Ketu Dignities
RAHU_KETU_DIGNITIES_BPHS = {
    "Rahu": {
        "exaltation_sign": 1,  # Taurus
        "moolatrikona_sign": 2,  # Gemini
        "own_signs": [10],  # Aquarius
        "alt_own_signs_some_sages": [5],  # Virgo
        "debilitation_sign_inferred": 7,  # Scorpio
    },
    "Ketu": {
        "exaltation_sign": 7,  # Scorpio
        "moolatrikona_sign": 8,  # Sagittarius
        "own_signs": [7],  # Scorpio
        "alt_own_signs_some_sages": [11],  # Pisces
        "debilitation_sign_inferred": 1,  # Taurus
    },
}

# ==============================================================================
# ASTRONOMICAL / SWISSEPH CONSTANTS
# ==============================================================================

SIDM_MAP = {
    "LAHIRI": swe.SIDM_LAHIRI,
    "KP": swe.SIDM_KRISHNAMURTI,
    "RAMAN": swe.SIDM_RAMAN,
    "FAGAN": swe.SIDM_FAGAN_BRADLEY,
}

SWISSEPH_PLANET_IDS = {
    "Sun": swe.SUN,
    "Moon": swe.MOON,
    "Mars": swe.MARS,
    "Mercury": swe.MERCURY,
    "Jupiter": swe.JUPITER,
    "Venus": swe.VENUS,
    "Saturn": swe.SATURN,
    "Rahu": swe.MEAN_NODE,
}

# ==============================================================================
# KARANA CONSTANTS
# ==============================================================================

CHARA_KARANAS = ["Bava", "Balava", "Kaulava", "Taitila", "Gara", "Vanija", "Vishti"]

STHIRA_KARANAS = {
    1: "Kimstughna",
    57: "Shakuni",
    58: "Chatushpada",
    59: "Naga",
    60: "Kimstughna",
}

# ==============================================================================
# KP SYSTEM CONSTANTS
# ==============================================================================

NAK_SPAN_DEG = 13 + 20 / 60.0  # 13.333333333333334 deg
NAK_SPAN_MIN = 800.0  # 13°20' = 800 arc-minutes
TOTAL_DASHA_YEARS = 120.0
KP_EPS = 1e-9  # Renamed from EPS to avoid conflict

# ==============================================================================
# YOGA & LOGIC RULES
# ==============================================================================

ENEMY_HOUSES = [6, 8, 12]  # Dusthanas
CONJUNCTION_ORB_STRICT = 8.0

RAHU_KETU_4RASI_OWNERSHIP_BPHS = {"Rahu": [10, 11, 0, 1], "Ketu": [7, 8, 9, 10]}

# ==============================================================================
# SHADBALA CONSTANTS (BPHS)
# ==============================================================================

# ==============================================================================
# SHADBALA CONSTANTS (BPHS)
# ==============================================================================

# 1. Naisargika Bala (Natural Strength) - Precise Values (In Virupas)
# BPHS Rule of Proportion: (N/7) * 60
NAISARGIKA_BALA_VALUES = {
    "Sun": 60.000000000,  # 60 * 7/7
    "Moon": 51.428571429,  # 60 * 6/7
    "Venus": 42.857142857,  # 60 * 5/7
    "Jupiter": 34.285714286,  # 60 * 4/7
    "Mercury": 25.714285714,  # 60 * 3/7
    "Mars": 17.142857143,  # 60 * 2/7
    "Saturn": 8.571428571,  # 60 * 1/7
    "Rahu": 8.571428571,  # Like Saturn
    "Ketu": 17.142857143,  # Like Mars
}

# Minimum Shadbala Requirements (BPHS Standard - in Virupas)
# A planet meeting or exceeding these values is considered strong.
MINIMUM_SHADBALA_REQUIREMENTS = {
    "Sun": 390.0,
    "Moon": 360.0,
    "Mars": 300.0,
    "Mercury": 420.0,
    "Jupiter": 390.0,
    "Venus": 330.0,
    "Saturn": 300.0,
}

# 2. Dig Bala (Directional Strength)
# Strongest Cardinal Points (Angles)
DIG_BALA_ANGLES = {
    "Sun": 270.0,  # Meridian (10th/South)
    "Mars": 270.0,  # Meridian (10th/South)
    "Moon": 90.0,  # Nadir (4th/North)
    "Venus": 90.0,  # Nadir (4th/North)
    "Mercury": 0.0,  # Ascendant (1st/East)
    "Jupiter": 0.0,  # Ascendant (1st/East)
    "Saturn": 180.0,  # Descendant (7th/West)
    "Rahu": 270.0,  # South
    "Ketu": 90.0,  # North
}

# 3. Saptavargaja Bala Points (BPHS Ch 27 V5-7)
# Precise Geometric Scale
STHANA_BALA_POINTS = {
    "Moolatrikona": 45.0,
    "Own": 30.0,
    "GreatFriend": 20.0,  # Adhi Mitra (BPHS exact)
    "Friend": 15.0,  # Mitra
    "Neutral": 10.0,  # Sama
    "Enemy": 4.0,  # Satru
    "GreatEnemy": 2.0,  # Adhi Satru
    "Debilitated": 0.0,  # BPHS Ch 27: Neecha gets 0
}

# Refined Scale (Deprecated, use STHANA_BALA_POINTS)
VARGA_BALA_SCORE = STHANA_BALA_POINTS

# 4. Mean Daily Motion (Degrees/Day)
# Based on Standard Astrological Values (D/M/S converted to 9 decimals)
# Sun/Mer/Ven: 0d 59m 08s = 0.985555556
# Moon: 13d 10m 36s = 13.176666667
# Mars: 0d 31m 27s = 0.524166667
# Jupiter: 0d 04m 59s = 0.083055556
# Saturn: 0d 02m 00s = 0.033333333
MEAN_DAILY_MOTION = {
    "Sun": 0.985555556,
    "Moon": 13.176666667,
    "Mars": 0.524166667,
    "Mercury": 0.985555556,
    "Jupiter": 0.083055556,
    "Venus": 0.985555556,
    "Saturn": 0.033333333,
    "Rahu": 0.052992484,  # Approx 3m 10.7s
    "Ketu": 0.052992484,
}

# ==============================================================================
# D60 (SHASHTYAMSA) DEITIES
# ==============================================================================
# 60 Deities list (Standard Parashara).
# Usage:
# Odd Signs: Count Direct (1 to 60).
# Even Signs: Count Reverse (60 to 1). (i.e. if part is 1, deity is #60).
D60_DEITIES = [
    "Ghora",
    "Rakshasa",
    "Deva",
    "Kubera",
    "Yaksha",
    "Kinnara",
    "Bhrashta",
    "Kulaghna",
    "Garala",
    "Agni",
    "Maya",
    "Purishaka",
    "Apampati",
    "Marut",
    "Kaala",
    "Sarpa",
    "Amrita",
    "Indu",
    "Mridu",
    "Komala",
    "Heramba",
    "Brahma",
    "Vishnu",
    "Maheshwara",
    "Deva",
    "Ardra",
    "Kalinasha",
    "Kshitish",
    "Kamalakara",
    "Gulika",
    "Mrityu",
    "Kaala",
    "Daavagni",
    "Ghora",
    "Yama",
    "Kantaka",
    "Sudha",
    "Amrita",
    "Poornachandra",
    "Vishadagdha",
    "Kulnash",
    "Vamshakshaya",
    "Utpata",
    "Kaala",
    "Saumya",
    "Komala",
    "Sheetala",
    "Karaladamshtra",
    "Chandramukha",
    "Praveena",
    "Kaalpavaka",
    "Dandayudha",
    "Nirmala",
    "Saumya",
    "Krura",
    "Atisheetala",
    "Amrita",
    "Payodhi",
    "Bhramana",
    "Chandrarekha",
]

# ==============================================================================
# TAJIKA TRI-RASHI LORDS (VARSHEWARA CANDIDATES)
# ==============================================================================
# Rule: Fire (1,5,9) -> Day: Sun, Night: Jupiter
#       Earth (2,6,10) -> Day: Venus, Night: Moon
#       Air (3,7,11) -> Day: Saturn, Night: Mercury
#       Water (4,8,12) -> Day: Venus, Night: Mars

DAY_TRI_RASHI_LORDS = {
    0: "Sun",
    4: "Sun",
    8: "Sun",  # Fire (Aries, Leo, Sag)
    1: "Venus",
    5: "Venus",
    9: "Venus",  # Earth (Tau, Vir, Cap)
    2: "Saturn",
    6: "Saturn",
    10: "Saturn",  # Air (Gem, Lib, Aqu)
    3: "Venus",
    7: "Venus",
    11: "Venus",  # Water (Can, Sco, Pis)
}

NIGHT_TRI_RASHI_LORDS = {
    0: "Jupiter",
    4: "Jupiter",
    8: "Jupiter",
    1: "Moon",
    5: "Moon",
    9: "Moon",
    2: "Mercury",
    6: "Mercury",
    10: "Mercury",
    3: "Mars",
    7: "Mars",
    11: "Mars",
}


# ==============================================================================
# TAJIKA (VARSHAPHAL) CONSTANTS
# ==============================================================================

# HADDA (TERMS) - LIMITS (Degrees)
HADDA_TERMS = {
    0: [
        (6, "Mars"),
        (12, "Venus"),
        (20, "Mercury"),
        (25, "Jupiter"),
        (30, "Saturn"),
    ],  # Aries
    1: [
        (8, "Venus"),
        (14, "Mercury"),
        (22, "Jupiter"),
        (27, "Saturn"),
        (30, "Mars"),
    ],  # Taurus
    2: [
        (6, "Mercury"),
        (12, "Jupiter"),
        (17, "Venus"),
        (24, "Mars"),
        (30, "Saturn"),
    ],  # Gemini
    3: [
        (7, "Moon"),
        (13, "Mars"),
        (19, "Mercury"),
        (26, "Venus"),
        (30, "Saturn"),
    ],  # Cancer
    4: [
        (6, "Jupiter"),
        (12, "Venus"),
        (18, "Saturn"),
        (24, "Mercury"),
        (30, "Mars"),
    ],  # Leo
    5: [
        (7, "Mercury"),
        (13, "Venus"),
        (18, "Jupiter"),
        (24, "Mars"),
        (30, "Saturn"),
    ],  # Virgo
    6: [
        (6, "Saturn"),
        (14, "Mercury"),
        (21, "Jupiter"),
        (28, "Venus"),
        (30, "Mars"),
    ],  # Libra
    7: [
        (7, "Mars"),
        (11, "Venus"),
        (19, "Mercury"),
        (24, "Jupiter"),
        (30, "Saturn"),
    ],  # Scorpio
    8: [
        (12, "Jupiter"),
        (17, "Venus"),
        (21, "Mercury"),
        (26, "Saturn"),
        (30, "Mars"),
    ],  # Sagittarius
    9: [
        (7, "Mercury"),
        (14, "Jupiter"),
        (22, "Venus"),
        (26, "Saturn"),
        (30, "Mars"),
    ],  # Capricorn
    10: [
        (7, "Venus"),
        (13, "Mercury"),
        (20, "Jupiter"),
        (25, "Saturn"),
        (30, "Mars"),
    ],  # Aquarius
    11: [
        (12, "Jupiter"),
        (16, "Venus"),
        (19, "Mercury"),
        (28, "Mars"),
        (30, "Saturn"),
    ],  # Pisces
}

# TAJIKA ASPECTS (Drishti)
TAJIKA_ASPECTS = {
    "Friendly": [3, 5, 9, 11],  # Mitradrishti
    "Hostile": [1, 4, 7, 10],  # Shatrudrishti
    "Neutral": [2, 6, 8, 12],  # Samadrishti
}

# SAHAM FORMULAS
SAHAMS = {
    "Punya": {
        "Day": ("Moon", "Sun", "Ascendant"),
        "Night": ("Sun", "Moon", "Ascendant"),
    },  # Fortune
    "Vidya": {
        "Day": ("Sun", "Moon", "Ascendant"),
        "Night": ("Moon", "Sun", "Ascendant"),
    },  # Education/Knowledge
    "Yashas": {
        "Day": ("Jupiter", "Punya", "Ascendant"),
        "Night": ("Punya", "Jupiter", "Ascendant"),
    },  # Fame
    "Mitra": {
        "Day": ("Jupiter", "Punya", "Venus"),
        "Night": ("Punya", "Jupiter", "Venus"),
    },  # Friends
    "Mahatmya": {
        "Day": ("Punya", "Mars", "Ascendant"),
        "Night": ("Mars", "Punya", "Ascendant"),
    },  # Greatness
    "Asha": {
        "Day": ("Saturn", "Mars", "Ascendant"),
        "Night": ("Mars", "Saturn", "Ascendant"),
    },  # Hopes/Desires
    "Samartha": {
        "Day": ("Mars", "Ascendant", "Jupiter"),
        "Night": ("Ascendant", "Mars", "Jupiter"),
    },  # Ability
    "Bhratri": {
        "Day": ("Jupiter", "Saturn", "Ascendant"),
        "Night": ("Saturn", "Jupiter", "Ascendant"),
    },  # Siblings
    "Gaurava": {
        "Day": ("Jupiter", "Moon", "Sun"),
        "Night": ("Moon", "Jupiter", "Sun"),
    },  # Respect
    "Pitri": {
        "Day": ("Saturn", "Sun", "Ascendant"),
        "Night": ("Sun", "Saturn", "Ascendant"),
    },  # Father
    "Matri": {
        "Day": ("Moon", "Venus", "Ascendant"),
        "Night": ("Venus", "Moon", "Ascendant"),
    },  # Mother
    "Putra": {
        "Day": ("Jupiter", "Moon", "Ascendant"),
        "Night": ("Moon", "Jupiter", "Ascendant"),
    },  # Children
    "Jivana": {
        "Day": ("Saturn", "Jupiter", "Ascendant"),
        "Night": ("Jupiter", "Saturn", "Ascendant"),
    },  # Life/Vocation
    "Karma": {
        "Day": ("Mars", "Mercury", "Ascendant"),
        "Night": ("Mercury", "Mars", "Ascendant"),
    },  # Action/Work
    "Roga": {
        "Day": ("Ascendant", "Moon", "Ascendant"),
        "Night": ("Ascendant", "Moon", "Ascendant"),
    },  # Disease (Inv?)
    "Kali": {
        "Day": ("Jupiter", "Mars", "Ascendant"),
        "Night": ("Mars", "Jupiter", "Ascendant"),
    },  # Strife
    "Shastra": {
        "Day": ("Jupiter", "Saturn", "Mercury"),
        "Night": ("Saturn", "Jupiter", "Mercury"),
    },  # Science
    "Bandhu": {
        "Day": ("Mercury", "Moon", "Ascendant"),
        "Night": ("Moon", "Mercury", "Ascendant"),
    },  # Relatives
    "Mrityu": {
        "Day": ("Saturn", "Moon", "Ascendant"),
        "Night": ("Moon", "Saturn", "Ascendant"),
    },  # Death
    "Paradesha": {
        "Day": ("9th", "9th Lord", "Ascendant"),
        "Night": ("9th Lord", "9th", "Ascendant"),
    },  # Foreign Travel
    "Artha": {
        "Day": ("2nd", "2nd Lord", "Ascendant"),
        "Night": ("2nd Lord", "2nd", "Ascendant"),
    },  # Finance
    "Vanik": {
        "Day": ("Moon", "Mercury", "Ascendant"),
        "Night": ("Mercury", "Moon", "Ascendant"),
    },  # Commerce
}

# ORBS of PLANETS for TAJIKA YOGAS (Deepatamsa)
DEEPATAMSA = {
    "Sun": 15,
    "Moon": 12,
    "Mars": 8,
    "Mercury": 7,
    "Jupiter": 9,
    "Venus": 7,
    "Saturn": 9,
    "Rahu": 0,
    "Ketu": 0,
}

# TRI-RASHI LORDS (Tajika)
# Source: Dr. B.V. Raman / Standard Tajika Texts
DAY_TRI_RASHI_LORDS = {
    0: "Sun",
    1: "Venus",
    2: "Mercury",
    3: "Venus",
    4: "Jupiter",
    5: "Moon",
    6: "Jupiter",
    7: "Mars",
    8: "Sun",
    9: "Mars",
    10: "Saturn",
    11: "Saturn",
}

NIGHT_TRI_RASHI_LORDS = {
    0: "Jupiter",
    1: "Moon",
    2: "Venus",
    3: "Mars",
    4: "Sun",
    5: "Jupiter",
    6: "Mercury",
    7: "Venus",
    8: "Saturn",
    9: "Saturn",
    10: "Mars",
    11: "Sun",
}

# ==============================================================================
# LAL KITAB CONSTANTS

# ==============================================================================

# ARTIFICIAL PLANETS (Masnui Grah)
ARTIFICIAL_PLANETS = {
    ("Sun", "Venus"): "Moon",
    ("Mercury", "Venus"): "Sun",
    ("Sun", "Jupiter"): "Moon",
    ("Rahu", "Ketu"): "Venus",
    ("Sun", "Mercury"): "Mars",
    ("Sun", "Saturn"): "Mars",
    ("Jupiter", "Rahu"): "Mercury",
    ("Venus", "Jupiter"): "Saturn",
    ("Mars", "Mercury"): "Saturn",
    ("Mars", "Saturn"): "Rahu",
    ("Venus", "Saturn"): "Ketu",
    ("Moon", "Saturn"): "Ketu",
}

# HOUSE SIGNIFICATORS (Kalapurusha Fixed)
HOUSE_SIGNIFICATORS_LK = {
    1: ["Mars", "Sun"],
    2: ["Venus", "Jupiter"],
    3: ["Mercury", "Mars"],
    4: ["Moon"],
    5: ["Sun", "Jupiter"],
    6: ["Ketu", "Mercury"],
    7: ["Venus", "Mercury"],
    8: ["Mars", "Saturn"],
    9: ["Jupiter"],
    10: ["Saturn"],
    11: ["Saturn", "Jupiter"],
    12: ["Jupiter", "Rahu"],
}

# ==============================================================================
# ASHTAKAVARGA CONSTANTS
# ==============================================================================

BAV_POINTS = {
    "Sun": {
        "Sun": [1, 2, 4, 7, 8, 9, 10, 11],
        "Moon": [3, 6, 10, 11],
        "Mars": [1, 2, 4, 7, 8, 9, 10, 11],
        "Mercury": [3, 5, 6, 9, 10, 11, 12],
        "Jupiter": [5, 6, 9, 11],
        "Venus": [6, 7, 12],
        "Saturn": [1, 2, 4, 7, 8, 9, 10, 11],
        "Ascendant": [3, 4, 6, 10, 11, 12],
    },
    "Moon": {
        "Sun": [3, 6, 7, 8, 10, 11],
        "Moon": [1, 3, 6, 7, 10, 11],
        "Mars": [2, 3, 5, 6, 9, 10, 11],
        "Mercury": [1, 3, 4, 5, 7, 8, 10, 11],
        "Jupiter": [1, 4, 7, 8, 10, 11, 12],
        "Venus": [3, 4, 5, 7, 9, 10, 11],
        "Saturn": [3, 5, 6, 11],
        "Ascendant": [3, 6, 10, 11],
    },
    "Mars": {
        "Sun": [3, 5, 6, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [3, 5, 6, 11],
        "Jupiter": [6, 10, 11, 12],
        "Venus": [6, 8, 11, 12],
        "Saturn": [1, 4, 7, 8, 9, 10, 11],
        "Ascendant": [1, 3, 6, 10, 11],
    },
    "Mercury": {
        "Sun": [5, 6, 9, 11, 12],
        "Moon": [2, 4, 6, 8, 10, 11],
        "Mars": [1, 2, 4, 7, 8, 9, 10, 11],
        "Mercury": [1, 3, 5, 6, 9, 10, 11, 12],
        "Jupiter": [6, 8, 11, 12],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 11],
        "Saturn": [1, 2, 4, 7, 8, 9, 10, 11],
        "Ascendant": [1, 2, 4, 6, 8, 10, 11],
    },
    "Jupiter": {
        "Sun": [1, 2, 3, 4, 7, 8, 9, 10, 11],
        "Moon": [2, 5, 7, 9, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [1, 2, 4, 5, 6, 9, 10, 11],
        "Jupiter": [1, 2, 3, 4, 7, 8, 10, 11],
        "Venus": [2, 5, 6, 9, 10, 11],
        "Saturn": [3, 5, 6, 12],
        "Ascendant": [1, 2, 4, 5, 6, 7, 9, 10, 11],
    },
    "Venus": {
        "Sun": [8, 11, 12],
        "Moon": [1, 2, 3, 4, 5, 8, 9, 11, 12],
        "Mars": [3, 5, 6, 9, 11, 12],
        "Mercury": [3, 5, 6, 9, 10, 11],
        "Jupiter": [5, 8, 9, 10, 11, 12],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 10, 11],
        "Saturn": [3, 4, 5, 8, 9, 10, 11],
        "Ascendant": [1, 2, 3, 4, 5, 8, 9, 11],
    },
    "Saturn": {
        "Sun": [1, 2, 4, 7, 8, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [3, 5, 6, 10, 11, 12],
        "Mercury": [6, 8, 9, 10, 11, 12],
        "Jupiter": [5, 6, 11, 12],
        "Venus": [6, 11, 12],
        "Saturn": [3, 5, 6, 11],
        "Ascendant": [1, 3, 4, 6, 10, 11],
    },
}


# ==============================================================================
# PANCHANGA CONSTANTS (Tithi, Yoga, Vara, Ritu, Month, Samvat)
# ==============================================================================

TITHI_NAMES = [
    "Pratipada",
    "Dwitiya",
    "Tritiya",
    "Chaturthi",
    "Panchami",
    "Shashti",
    "Saptami",
    "Ashtami",
    "Navami",
    "Dashami",
    "Ekadashi",
    "Dwadashi",
    "Trayodashi",
    "Chaturdashi",
    "Purnima",
    "Pratipada",
    "Dwitiya",
    "Tritiya",
    "Chaturthi",
    "Panchami",
    "Shashti",
    "Saptami",
    "Ashtami",
    "Navami",
    "Dashami",
    "Ekadashi",
    "Dwadashi",
    "Trayodashi",
    "Chaturdashi",
    "Amavasya",
]

YOGA_NAMES = [
    "Vishkumbha",
    "Priti",
    "Ayushman",
    "Saubhagya",
    "Shobhana",
    "Atiganda",
    "Sukarma",
    "Dhriti",
    "Shula",
    "Ganda",
    "Vriddhi",
    "Dhruva",
    "Vyaghata",
    "Harshana",
    "Vajra",
    "Siddhi",
    "Vyatipata",
    "Variyan",
    "Parigha",
    "Shiva",
    "Siddha",
    "Sadhya",
    "Shubha",
    "Shukla",
    "Brahma",
    "Indra",
    "Vaidhriti",
]

VARA_NAMES = [
    "Ravivara",
    "Somavara",
    "Mangalvara",
    "Budhavara",
    "Guruvara",
    "Shukravara",
    "Shanivara",
]

RITU_NAMES = [
    "Vasant (Spring)",
    "Grishma (Summer)",
    "Varsha (Monsoon)",
    "Sharad (Autumn)",
    "Hemant (Pre-Winter)",
    "Shishir (Winter)",
]

HINDU_MONTHS = [
    "Chaitra",
    "Vaisakha",
    "Jyeshtha",
    "Ashadha",
    "Shravana",
    "Bhadrapada",
    "Ashvina",
    "Kartika",
    "Margashirsha",
    "Pausha",
    "Magha",
    "Phalguna",
]

SAMVATSARA_NAMES = [
    "Prabhava",
    "Vibhava",
    "Shukla",
    "Pramoda",
    "Prajapati",
    "Angirasa",
    "Srimukha",
    "Bhava",
    "Yuva",
    "Dhatri",
    "Ishvara",
    "Bahudhanya",
    "Pramathi",
    "Vikrama",
    "Vrishaprajapati",
    "Chitrabhanu",
    "Subhanu",
    "Tarana",
    "Parthiva",
    "Vyaya",
    "Sarvajit",
    "Sarvadhari",
    "Virodhi",
    "Vikriti",
    "Khara",
    "Nandana",
    "Vijaya",
    "Jaya",
    "Manmatha",
    "Durmukhi",
    "Hemalamba",
    "Vilambi",
    "Vikari",
    "Sharvari",
    "Plava",
    "Shubhakrit",
    "Shobhakrit",
    "Krodhi",
    "Vishvavasu",
    "Parabhava",
    "Plavanga",
    "Kilaka",
    "Saumya",
    "Sadharana",
    "Virodhikrit",
    "Paridhavi",
    "Pramadi",
    "Ananda",
    "Rakshasa",
    "Nala",
    "Pingala",
    "Kalayukta",
    "Siddharthi",
    "Raudra",
    "Durmati",
    "Dundubhi",
    "Rudhirodgari",
    "Raktakshi",
    "Krodhana",
    "Kshaya",
]


# ==============================================================================
# AVKAHADA DATA (Nakshatra Attributes & Sounds)
# ==============================================================================

NAKSHATRA_ATTRS = {
    0: {"gana": "Deva", "yoni": "Horse", "nadi": "Adi", "symbol": "Horse's Head"},
    1: {"gana": "Manushya", "yoni": "Elephant", "nadi": "Madhya", "symbol": "Yoni"},
    2: {"gana": "Rakshasa", "yoni": "Sheep", "nadi": "Antya", "symbol": "Razor"},
    3: {"gana": "Manushya", "yoni": "Serpent", "nadi": "Antya", "symbol": "Chariot"},
    4: {"gana": "Deva", "yoni": "Serpent", "nadi": "Madhya", "symbol": "Deer's Head"},
    5: {"gana": "Manushya", "yoni": "Dog", "nadi": "Adi", "symbol": "Teardrop"},
    6: {"gana": "Deva", "yoni": "Cat", "nadi": "Adi", "symbol": "Quiver"},
    7: {"gana": "Deva", "yoni": "Sheep", "nadi": "Madhya", "symbol": "Flower"},
    8: {"gana": "Rakshasa", "yoni": "Cat", "nadi": "Antya", "symbol": "Serpent"},
    9: {"gana": "Rakshasa", "yoni": "Rat", "nadi": "Antya", "symbol": "Palanquin"},
    10: {"gana": "Manushya", "yoni": "Rat", "nadi": "Madhya", "symbol": "Bed (Front)"},
    11: {"gana": "Manushya", "yoni": "Cow", "nadi": "Adi", "symbol": "Bed (Back)"},
    12: {"gana": "Deva", "yoni": "Buffalo", "nadi": "Adi", "symbol": "Hand"},
    13: {"gana": "Rakshasa", "yoni": "Tiger", "nadi": "Madhya", "symbol": "Pearl"},
    14: {"gana": "Deva", "yoni": "Buffalo", "nadi": "Antya", "symbol": "Coral"},
    15: {"gana": "Rakshasa", "yoni": "Tiger", "nadi": "Antya", "symbol": "Archway"},
    16: {"gana": "Deva", "yoni": "Deer", "nadi": "Madhya", "symbol": "Lotus"},
    17: {"gana": "Rakshasa", "yoni": "Deer", "nadi": "Adi", "symbol": "Umbrella"},
    18: {"gana": "Rakshasa", "yoni": "Dog", "nadi": "Adi", "symbol": "Roots"},
    19: {"gana": "Manushya", "yoni": "Monkey", "nadi": "Madhya", "symbol": "Fan"},
    20: {"gana": "Manushya", "yoni": "Mongoose", "nadi": "Antya", "symbol": "Tusk"},
    21: {"gana": "Deva", "yoni": "Monkey", "nadi": "Antya", "symbol": "Ear"},
    22: {"gana": "Rakshasa", "yoni": "Lion", "nadi": "Madhya", "symbol": "Drum"},
    23: {"gana": "Rakshasa", "yoni": "Horse", "nadi": "Adi", "symbol": "Circle"},
    24: {"gana": "Manushya", "yoni": "Lion", "nadi": "Adi", "symbol": "Two Faces"},
    25: {"gana": "Manushya", "yoni": "Cow", "nadi": "Madhya", "symbol": "Snake"},
    26: {"gana": "Deva", "yoni": "Elephant", "nadi": "Antya", "symbol": "Drum/Fish"},
}

NAKSHATRA_SOUNDS = [
    ["Chu", "Che", "Cho", "La"],
    ["Li", "Lu", "Le", "Lo"],
    ["A", "I", "U", "E"],
    ["O", "Va", "Vi", "Vu"],
    ["Ve", "Vo", "Ka", "Ki"],
    ["Ku", "Gha", "Ng", "Chha"],
    ["Ke", "Ko", "Ha", "Hi"],
    ["Hu", "He", "Ho", "Da"],
    ["Di", "Du", "De", "Do"],
    ["Ma", "Mi", "Mu", "Me"],
    ["Mo", "Ta", "Ti", "Tu"],
    ["Te", "To", "Pa", "Pi"],
    ["Pu", "Sha", "Na", "Tha"],
    ["Pe", "Po", "Ra", "Ri"],
    ["Ru", "Re", "Ro", "Ta"],
    ["Ti", "Tu", "Te", "To"],
    ["Na", "Ni", "Nu", "Ne"],
    ["No", "Ya", "Yi", "Yu"],
    ["Ye", "Yo", "Bha", "Bhi"],
    ["Bhu", "Dha", "Pha", "Dha"],
    ["Bhe", "Bho", "Ja", "Ji"],
    ["Ju", "Je", "Jo", "Gha"],
    ["Ga", "Gi", "Gu", "Ge"],
    ["Go", "Sa", "Si", "Su"],
    ["Se", "So", "Da", "Di"],
    ["Du", "Th", "Jha", "Da"],
    ["De", "Do", "Cha", "Chi"],
]


# ==============================================================================
# GHATAK CHAKRA DATA
# ==============================================================================

GHATAK_TABLE = {
    0: {
        "Bad_Month": "Kartik",
        "Bad_Tithi": "1, 6, 11",
        "Bad_Day": "Sunday",
        "Bad_Nakshatra": "Magha",
        "Bad_Yoga": "Vishkumbha",
        "Bad_Karan": "Bava",
        "Bad_Prahar": "1",
        "Bad_Lagna": "Aries",
        "Bad_Rasi": "Leo",
    },
    1: {
        "Bad_Month": "Margashirsha",
        "Bad_Tithi": "5, 10, 15",
        "Bad_Day": "Saturday",
        "Bad_Nakshatra": "Hasta",
        "Bad_Yoga": "Atiganda",
        "Bad_Karan": "Shakuni",
        "Bad_Prahar": "2",
        "Bad_Lagna": "Taurus",
        "Bad_Rasi": "Libra",
    },
    2: {
        "Bad_Month": "Pausha",
        "Bad_Tithi": "2, 7, 12",
        "Bad_Day": "Monday",
        "Bad_Nakshatra": "Swati",
        "Bad_Yoga": "Sukarma",
        "Bad_Karan": "Kaulava",
        "Bad_Prahar": "3",
        "Bad_Lagna": "Gemini",
        "Bad_Rasi": "Cancer",
    },
    3: {
        "Bad_Month": "Magha",
        "Bad_Tithi": "2, 7, 12",
        "Bad_Day": "Wednesday",
        "Bad_Nakshatra": "Anuradha",
        "Bad_Yoga": "Dhriti",
        "Bad_Karan": "Taitila",
        "Bad_Prahar": "4",
        "Bad_Lagna": "Cancer",
        "Bad_Rasi": "Aquarius",
    },
    4: {
        "Bad_Month": "Phalguna",
        "Bad_Tithi": "3, 8, 13",
        "Bad_Day": "Saturday",
        "Bad_Nakshatra": "Mula",
        "Bad_Yoga": "Shula",
        "Bad_Karan": "Gara",
        "Bad_Prahar": "1",
        "Bad_Lagna": "Leo",
        "Bad_Rasi": "Capricorn",
    },
    5: {
        "Bad_Month": "Chaitra",
        "Bad_Tithi": "1, 6, 11",
        "Bad_Day": "Saturday",
        "Bad_Nakshatra": "Shravana",
        "Bad_Yoga": "Ganda",
        "Bad_Karan": "Vanija",
        "Bad_Prahar": "2",
        "Bad_Lagna": "Virgo",
        "Bad_Rasi": "Pisces",
    },
    6: {
        "Bad_Month": "Vaisakha",
        "Bad_Tithi": "4, 9, 14",
        "Bad_Day": "Thursday",
        "Bad_Nakshatra": "P.Bhadra",
        "Bad_Yoga": "Vyaghata",
        "Bad_Karan": "Vishti",
        "Bad_Prahar": "3",
        "Bad_Lagna": "Libra",
        "Bad_Rasi": "Aries",
    },
    7: {
        "Bad_Month": "Jyeshtha",
        "Bad_Tithi": "5, 10, 15",
        "Bad_Day": "Friday",
        "Bad_Nakshatra": "Revati",
        "Bad_Yoga": "Vajra",
        "Bad_Karan": "Bava",
        "Bad_Prahar": "4",
        "Bad_Lagna": "Scorpio",
        "Bad_Rasi": "Taurus",
    },
    8: {
        "Bad_Month": "Ashadha",
        "Bad_Tithi": "3, 8, 13",
        "Bad_Day": "Friday",
        "Bad_Nakshatra": "Bharani",
        "Bad_Yoga": "Vyatipata",
        "Bad_Karan": "Kaulava",
        "Bad_Prahar": "1",
        "Bad_Lagna": "Sagittarius",
        "Bad_Rasi": "Gemini",
    },
    9: {
        "Bad_Month": "Baisakh",
        "Bad_Tithi": "4, 9, 14",
        "Bad_Day": "Tuesday",
        "Bad_Nakshatra": "Rohini",
        "Bad_Yoga": "Ganda",
        "Bad_Karan": "Shakuni",
        "Bad_Prahar": "4",
        "Bad_Lagna": "Aquarius",
        "Bad_Rasi": "Singh",
    },
    10: {
        "Bad_Month": "Bhadrapada",
        "Bad_Tithi": "4, 9, 14",
        "Bad_Day": "Thursday",
        "Bad_Nakshatra": "Ardra",
        "Bad_Yoga": "Shiva",
        "Bad_Karan": "Gara",
        "Bad_Prahar": "3",
        "Bad_Lagna": "Pisces",
        "Bad_Rasi": "Virgo",
    },
    11: {
        "Bad_Month": "Ashvina",
        "Bad_Tithi": "5, 10, 15",
        "Bad_Day": "Friday",
        "Bad_Nakshatra": "Ashlesha",
        "Bad_Yoga": "Sadhya",
        "Bad_Karan": "Vanija",
        "Bad_Prahar": "4",
        "Bad_Lagna": "Aquarius",
        "Bad_Rasi": "Libra",
    },
}


# ==============================================================================
# FAVOURABLE POINTS & NUMEROLOGY
# ==============================================================================

GEMSTONE_MAPPING = {
    "Sun": "Ruby",
    "Moon": "Pearl",
    "Mars": "Red Coral",
    "Mercury": "Emerald",
    "Jupiter": "Yellow Sapphire",
    "Venus": "Diamond",
    "Saturn": "Blue Sapphire",
    "Rahu": "Hessonite",
    "Ketu": "Cat's Eye",
}
METAL_MAPPING = {
    "Sun": "Gold",
    "Moon": "Silver",
    "Mars": "Copper",
    "Mercury": "Gold",
    "Jupiter": "Gold",
    "Venus": "Silver",
    "Saturn": "Iron",
    "Rahu": "Lead",
    "Ketu": "Lead",
}
FINGER_MAPPING = {
    "Sun": "Ring Finger",
    "Moon": "Little Finger",
    "Mars": "Ring Finger",
    "Mercury": "Little Finger",
    "Jupiter": "Index Finger",
    "Venus": "Middle Finger",
    "Saturn": "Middle Finger",
}
YOGAKARAKA_MAPPING = {
    1: "Saturn",
    3: "Mars",
    4: "Mars",
    6: "Saturn",
    9: "Venus",
    10: "Venus",
    11: ["Mars", "Moon"],
}
FUNCTIONAL_BENEFICS_MAPPING = {0: "Sun", 2: "Venus", 5: "Venus", 7: "Jupiter", 8: "Sun"}

# Vedic Friendly/Enemy Table (Sankhya Sastra)
VEDIC_NUMEROLOGY_RELATIONSHIPS = {
    1: {"Friends": "1, 2, 3, 9", "Neutral": "5", "Enemy": "4, 6, 7, 8"},  # Sun
    2: {"Friends": "1, 5", "Neutral": "3, 6, 8, 9", "Enemy": "4, 7"},  # Moon
    3: {"Friends": "1, 2, 9", "Neutral": "8", "Enemy": "4, 5, 6, 7"},  # Jupiter
    4: {"Friends": "5, 6, 8", "Neutral": "3, 7", "Enemy": "1, 2, 9"},  # Rahu
    5: {"Friends": "1, 6", "Neutral": "4, 8, 9", "Enemy": "2, 3, 7"},  # Mercury
    6: {"Friends": "4, 5, 8", "Neutral": "3, 9", "Enemy": "1, 2, 7"},  # Venus
    7: {"Friends": "5, 6, 8", "Neutral": "3, 4", "Enemy": "1, 2, 9"},  # Ketu
    8: {"Friends": "4, 5, 6", "Neutral": "3, 7", "Enemy": "1, 2, 9"},  # Saturn
    9: {"Friends": "1, 2, 3", "Neutral": "6, 8", "Enemy": "4, 5, 7"},  # Mars
}

# Chaldean: A=1, B=2, C=3, D=4, E=5, F=8, G=3, H=5, I=1, J=1, K=2, L=3, M=4, N=5, O=7, P=8, Q=1, R=2, S=3, T=4, U=6, V=6, W=6, X=5, Y=1, Z=7
CHALDEAN_CHARMAP = {
    "A": 1,
    "I": 1,
    "J": 1,
    "Q": 1,
    "Y": 1,
    "B": 2,
    "K": 2,
    "R": 2,
    "C": 3,
    "G": 3,
    "L": 3,
    "S": 3,
    "D": 4,
    "M": 4,
    "T": 4,
    "E": 5,
    "H": 5,
    "N": 5,
    "X": 5,
    "U": 6,
    "V": 6,
    "W": 6,
    "O": 7,
    "Z": 7,
    "F": 8,
    "P": 8,
}

# ==============================================================================
# INTERNAL MAPPINGS (Refactored from Modules)
# ==============================================================================

# From horoscope.py (Avkahada)
VARNA_MAPPING = {
    0: "Kshatriya",
    4: "Kshatriya",
    8: "Kshatriya",
    1: "Vaishya",
    5: "Vaishya",
    9: "Vaishya",
    2: "Shudra",
    6: "Shudra",
    10: "Shudra",
    3: "Brahmin",
    7: "Brahmin",
    11: "Brahmin",
}
VASHYA_MAPPING = {
    0: "Chatushpad",
    1: "Chatushpad",
    2: "Manav",
    3: "Jalchar",
    4: "Vanjar",
    5: "Manav",
    6: "Manav",
    7: "Keeta",
    8: "Manav",
    9: "Jalchar",
    10: "Manav",
    11: "Jalchar",
}
TATVA_MAPPING = {
    0: "Fire",
    4: "Fire",
    8: "Fire",
    1: "Earth",
    5: "Earth",
    9: "Earth",
    2: "Air",
    6: "Air",
    10: "Air",
    3: "Water",
    7: "Water",
    11: "Water",
}
PAYA_NAKSHATRA_MAPPING = {
    0: "Gold",
    1: "Gold",
    26: "Gold",
    2: "Iron",
    3: "Iron",
    4: "Iron",
}

# From horoscope.py (Favourable Points)
LUCKY_NUMBERS_MAPPING = {
    0: "1, 9, 18, 27",
    1: "6, 15, 24, 33",
    2: "5, 14, 23, 6",
    3: "2, 1, 9",
    4: "1, 9, 5",
    5: "5, 14, 23, 6",
    6: "6, 15, 24, 33",
    7: "9, 1, 4, 7",
    8: "3, 12, 21, 9",
    9: "6, 8, 5",
    10: "8, 6, 5",
    11: "3, 12, 21, 7",
}
FRIENDLY_SIGNS_MAPPING = {
    0: "Ari,Sco,Leo,Sag,Pis,Cap,Aqu",
    1: "Cap,Aqu,Tau,Lib,Gem,Vir,Can,Leo",
    2: "Gem,Vir,Tau,Lib,Sag,Pis,Cap,Aqu",
    3: "Ari,Sco,Sag,Pis",
    4: "Ari,Sco,Leo,Sag,Pis",
    5: "Gem,Vir,Tau,Lib",
    6: "Cap,Aqu,Tau,Lib,Gem,Vir",
    7: "Sag,Pis,Leo,Can",
    8: "Ari,Sco,Leo,Gem,Vir",
    9: "Tau,Lib,Cap,Aqu,Gem,Vir",
    10: "Tau,Lib,Cap,Aqu,Sag,Pis,Can",
    11: "Sag,Pis,Ari,Sco,Can",
}
PYTHAGOREAN_CHARMAP = {chr(i + 65): (i % 9) + 1 for i in range(26)}

# From panchanga.py
RITU_MONTH_MAPPING = {
    11: 0,
    0: 0,
    1: 1,
    2: 1,
    3: 2,
    4: 2,
    5: 3,
    6: 3,
    7: 4,
    8: 4,
    9: 5,
    10: 5,
}

# Alias for backwards compatibility if needed (SIGNS_EN was used locally)
SIGNS_EN = ZODIAC_SIGNS

# From doshas/engine.py
KAALSARP_TYPES = {
    1: "Anant",
    2: "Kulik",
    3: "Vasuki",
    4: "Shankhpal",
    5: "Padma",
    6: "Mahapadma",
    7: "Takshak",
    8: "Karkotak",
    9: "Shankhchud",
    10: "Ghatak",
    11: "Vishdhar",
    12: "Sheshnag",
}

# ==============================================================================
# ASHTAKAVARGA CONSTANTS
# ==============================================================================

RASHI_GUNAKARAS = {
    0: 7,
    1: 10,
    2: 8,
    3: 4,
    4: 10,
    5: 5,
    6: 7,
    7: 8,
    8: 9,
    9: 5,
    10: 11,
    11: 12,
}

GRAHA_GUNAKARAS = {
    "Sun": 5,
    "Moon": 5,
    "Mars": 8,
    "Mercury": 5,
    "Jupiter": 10,
    "Venus": 7,
    "Saturn": 5,
}

# ==============================================================================
# AVASTHAS CONSTANTS
# ==============================================================================

SAYANAADI_AVASTHAS_LIST = [
    "Sayana (Lying Down)",  # 1
    "Upavesana (Sitting)",  # 2
    "Netrapani (Hand on Eye)",  # 3
    "Prakasana (Shining)",  # 4
    "Gamana (Going)",  # 5
    "Agamana (Coming)",  # 6
    "Sabha (Assembly)",  # 7
    "Agama (Acquiring)",  # 8
    "Bhojana (Eating)",  # 9
    "Nrityalipsa (Desire to Dance)",  # 10
    "Kautuka (Eager/Curious)",  # 11
    "Nidra (Sleeping)",  # 12 / 0
]

PLANET_INDICES = {
    "Sun": 1,
    "Moon": 2,
    "Mars": 3,
    "Mercury": 4,
    "Jupiter": 5,
    "Venus": 6,
    "Saturn": 7,
    "Rahu": 8,
    "Ketu": 9,
}

# Additive constants for Sub-state
PLANET_ADD_CONSTANTS = {
    "Sun": 5,
    "Moon": 2,
    "Mars": 2,
    "Mercury": 3,
    "Jupiter": 5,
    "Venus": 3,
    "Saturn": 3,
    "Rahu": 4,
    "Ketu": 4,
}

# ==============================================================================
# DASHA ENGINE CONSTANTS
# ==============================================================================

YOGINI_ORDER = [
    "Mangala",
    "Pingala",
    "Dhanya",
    "Bhramari",
    "Bhadrika",
    "Ulka",
    "Siddha",
    "Sankata",
]

YOGINI_YEARS = {
    "Mangala": 1,
    "Pingala": 2,
    "Dhanya": 3,
    "Bhramari": 4,
    "Bhadrika": 5,
    "Ulka": 6,
    "Siddha": 7,
    "Sankata": 8,
}

KALACHAKRA_DUAL_LORDS = {
    0: ["Mars", "Venus"],
    1: ["Mercury", "Saturn"],
    2: ["Jupiter", "Mercury"],
    3: ["Venus", "Mars"],
    4: ["Saturn", "Jupiter"],
    5: ["Mars", "Venus"],
    6: ["Jupiter", "Mercury"],
    7: ["Venus", "Mars"],
    8: ["Saturn", "Jupiter"],
    9: ["Mars", "Venus"],
    10: ["Mercury", "Saturn"],
    11: ["Jupiter", "Mercury"],
}

ODD_FOOTED = [0, 1, 2, 6, 7, 8]

KCD_YEARS = {
    0: 7,
    1: 16,
    2: 9,
    3: 21,
    4: 5,
    5: 9,
    6: 16,
    7: 7,
    8: 10,
    9: 4,
    10: 4,
    11: 10,
}

SAVYA_NAKS = [0, 1, 2, 6, 7, 8, 12, 13, 14, 18, 19, 20, 24, 25, 26]

SAVYA_SEQS = {
    1: [0, 1, 2, 3, 4, 5, 6, 7, 8],
    2: [9, 10, 11, 7, 6, 5, 3, 4, 2],
    3: [1, 0, 11, 10, 9, 8, 0, 1, 2],
    4: [3, 4, 5, 6, 7, 8, 9, 10, 11],
}

AP_SEQS = {
    1: [8, 7, 6, 5, 4, 3, 2, 1, 0],
    2: [2, 4, 3, 5, 6, 7, 11, 10, 9],
    3: [2, 1, 0, 8, 9, 10, 11, 0, 1],
    4: [11, 10, 9, 8, 7, 6, 5, 4, 3],
}

# ==============================================================================
# TAJIKA ENGINE CONSTANTS
# ==============================================================================


TAJIKA_DEEPTAMSHA = {
    "Sun": 15.0,
    "Moon": 12.0,
    "Mars": 8.0,
    "Mercury": 7.0,
    "Jupiter": 9.0,
    "Venus": 7.0,
    "Saturn": 9.0,
    "Rahu": 0.0,
    "Ketu": 0.0,
}

# Tajika Aspects
# 1/7: Hostile (Pratyak)
# 4/10: Hostile (Gupta/Kendra) - Sometimes treated as secret enmity
# 5/9: Friendly (Mitra)
# 3/11: Friendly (Upachaya/Mitra)
# 2/12: Neutral (Sama) - Usually no aspect, but sometimes considered weak
# 6/8: Neutral (Sama) - Usually no aspect
TAJIKA_ASPECTS = {
    "Friendly": [5, 9, 3, 11],
    "Hostile": [1, 7, 4, 10],
    "Neutral": [2, 12, 6, 8],
}

TAJIKA_SPEED_ORDER = ["Moon", "Mercury", "Venus", "Sun", "Mars", "Jupiter", "Saturn"]

# ==============================================================================
# LAL KITAB CONSTANTS
# ==============================================================================

LK_DASHA_SEQ = [
    ("Jupiter", 6),
    ("Sun", 2),
    ("Moon", 1),
    ("Venus", 3),
    ("Mars", 6),
    ("Mercury", 2),
    ("Saturn", 6),
    ("Rahu", 6),
    ("Ketu", 3),
]

# ==============================================================================
# KP SYSTEM CONSTANTS (continued)
# ==============================================================================

KP_ASPECTS = {
    "Conjunction": 0,
    "Opposition": 180,
    "Trine": 120,
    "Square": 90,
    "Sextile": 60,
    "Semi Sextile": 30,
    "Quincunx": 150,
    "Semi Square": 45,
    "Sesquiquadrate": 135,
    "Quintile": 72,
    "Biquintile": 144,
}

# ==============================================================================
# SHADBALA CONSTANTS
# ==============================================================================

SHADBALA_GRAHAS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

CHALDEAN_ORDER = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]

# Planetary Discs (Bimba Mana) in Arc-minutes (for Yuddha Bala)
# Source: Surya Siddhanta / BPHS
BIMBA_MANA = {
    "Jupiter": 190.4,
    "Saturn": 158.0,
    "Venus": 16.6,
    "Mars": 9.4,
    "Mercury": 6.6,
}

# Deep Exaltation Degrees (Paramochcha)
DEEP_EXALTATION_DEGREES = {
    "Sun": 10.0,
    "Moon": 3.0,
    "Mars": 28.0,
    "Mercury": 15.0,
    "Jupiter": 5.0,
    "Venus": 27.0,
    "Saturn": 20.0,
}


# -----------------------------------------------------------------------------
# LAL KITAB DEBT REMEDIES (Rin)
# -----------------------------------------------------------------------------
LAL_KITAB_DEBT_REMEDIES = {
    "Pitra Rin": "Collect money from all family members (blood relatives) and donate the sum to a temple/religious place on the same day.",
    "Matru Rin": "Collect silver from family members and flow it in running water.",
    "Bhratri Rin": "Collect money from family members and donate to noble causes or charity.",
    "Stri Rin": "Collect money from family members and feed 100 cows at once.",
    "Putra Rin": "Tie a yellow thread/turban (or donate yellow cloth) in a temple.",
    "Swa Rin": "Observe fasts or perform Surya Yagna/Havan.",
    "Daiva Rin": "Throw a coconut in running water or donate to a temple.",
    "Nirdayata Rin": "Feed fish/ants or serve the physically distinct/disabled.",
    "Ajanma Rin": "Donate a coconut in a temple or running water on behalf of others.",
}


# ==============================================================================
# VIMSHOPAKA BALA CONSTANTS (BPHS)
# ==============================================================================

# Varga Viswa (Dignity Points)
VARGA_VISWA_POINTS = {
    "Own": 20,
    "GreatFriend": 18,
    "Friend": 15,
    "Neutral": 10,
    "Enemy": 7,
    "GreatEnemy": 5,
    "Debilitated": 5,  # Treated same as Great Enemy or floor
}

# Swaviswa (Weights) for different schemes
VIMSHOPAKA_WEIGHTS = {
    "Shadvarga": {1: 6, 2: 2, 3: 4, 9: 5, 12: 2, 30: 1},
    "Saptavarga": {1: 5, 2: 2, 3: 3, 7: 1, 9: 2.5, 12: 4.5, 30: 2},
    "Dashavarga": {
        1: 3,
        2: 1.5,
        3: 1.5,
        7: 1.5,
        9: 1.5,
        10: 1.5,
        12: 1.5,
        16: 1.5,
        30: 1.5,
        60: 5,
    },
    "Shodashavarga": {
        1: 3.5,
        2: 1,
        3: 1,
        4: 0.5,
        7: 0.5,
        9: 3,
        10: 0.5,
        12: 0.5,
        16: 2,
        20: 0.5,
        24: 0.5,
        27: 0.5,
        30: 1,
        40: 0.5,
        45: 0.5,
        60: 4,
    },
}

# ==============================================================================
# CONDITIONAL DASHA CONSTANTS
# ==============================================================================

ASHTOTTARI_ORDER = [
    ("Sun", 6),
    ("Moon", 15),
    ("Mars", 8),
    ("Mercury", 17),
    ("Saturn", 10),
    ("Jupiter", 19),
    ("Rahu", 12),
    ("Venus", 21),
]  # Total 108

SHODASHOTTARI_ORDER = [
    ("Sun", 11),
    ("Mars", 12),
    ("Jupiter", 13),
    ("Saturn", 14),
    ("Ketu", 15),
    ("Moon", 16),
    ("Mercury", 17),
    ("Venus", 18),
]  # Total 116

DWISAPTATI_ORDER = [
    ("Sun", 9),
    ("Moon", 9),
    ("Mars", 9),
    ("Mercury", 9),
    ("Jupiter", 9),
    ("Venus", 9),
    ("Saturn", 9),
    ("Rahu", 9),
]  # Total 72

DWADASHOTTARI_ORDER = [
    ("Sun", 7),
    ("Jupiter", 9),
    ("Ketu", 11),
    ("Mercury", 13),
    ("Rahu", 15),
    ("Mars", 17),
    ("Saturn", 19),
    ("Moon", 21),
]  # Total 112

SHAT_TRIMSHAT_ORDER = [
    ("Moon", 1),
    ("Sun", 2),
    ("Jupiter", 3),
    ("Mars", 4),
    ("Mercury", 5),
    ("Saturn", 6),
    ("Venus", 7),
    ("Rahu", 8),
]  # Total 36

PANCHOTTARI_ORDER = [
    ("Sun", 12),
    ("Mercury", 13),
    ("Saturn", 14),
    ("Mars", 15),
    ("Venus", 16),
    ("Moon", 17),
    ("Jupiter", 18),
]  # Total 105

SHATABDIKA_ORDER = [
    ("Sun", 5),
    ("Moon", 5),
    ("Venus", 10),
    ("Mercury", 10),
    ("Jupiter", 20),
    ("Mars", 20),
    ("Saturn", 30),
]  # Total 100

CHATURASHITI_ORDER = [
    ("Sun", 12),
    ("Moon", 12),
    ("Mars", 12),
    ("Mercury", 12),
    ("Jupiter", 12),
    ("Venus", 12),
    ("Saturn", 12),
]  # Total 84

# ==============================================================================
# VARGA DEITIES (BPHS Ch 6)
# ==============================================================================

VARGA_DEITIES = {
    "D2": ["Deva", "Pitri"],  # Odd: Deva, Pitri; Even: Pitri, Deva? (Or fixed?)
    "D3": ["Narada", "Agastya", "Durvasa"],
    "D4": [
        "Vishnu",
        "Chandra",
        "Marichi",
        "Tvashta",
        "Dhata",
        "Shiva",
        "Ravi",
        "Yama",
        "Yaksha",
        "Gandharva",
        "Kaala",
        "Varuna",
    ],
    "D7": ["Kshara", "Ksheera", "Dadhi", "Ghrita", "Ikshu", "Madhu", "Suddha Jala"],
    "D9": ["Deva", "Manushya", "Rakshasa"],
    "D10": [
        "Indra",
        "Agni",
        "Yama",
        "Rakshasa",
        "Varuna",
        "Vayu",
        "Kubera",
        "Isana",
        "Brahma",
        "Ananta",
    ],
    "D12": ["Ganesha", "Ashvini Kumar", "Yama", "Sarpa"],
    "D16": ["Brahma", "Vishnu", "Shiva", "Surya"],
    "D20": ["Kali", "Gauri", "Jaya", "Lakshmi"],
    "D24": [
        "Skanda",
        "Parashudhara",
        "Anala",
        "Vishwakarma",
        "Bhaga",
        "Mitra",
        "Maya",
        "Antaka",
        "Vrishadhwaja",
        "Govinda",
        "Madana",
        "Bhima",
    ],
    "D27": [
        "Dasra",
        "Yama",
        "Vahni",
        "Brahma",
        "Chandra",
        "Isa",
        "Aditi",
        "Jiva",
        "Ahi",
        "Pitra",
        "Bhaga",
        "Aryama",
        "Savita",
        "Tvashta",
        "Vayu",
        "Indragni",
        "Mitra",
        "Indra",
        "Nirriti",
        "Apah",
        "Viswadeva",
        "Vishnu",
        "Vasu",
        "Varuna",
        "Ajaikapata",
        "Ahirbudhnya",
        "Pusha",
    ],
    "D30": ["Agni", "Vayu", "Indra", "Kubera", "Isana"],  # Approx elements
    "D40": ["Vishnu", "Chandra"],  # Alternating?
    "D45": ["Brahma", "Shiva", "Vishnu"],
    "D60": D60_DEITIES,
}

# ==============================================================================
# BPHS DEEP RESEARCH CONSTANTS
# ==============================================================================

# Mrityu Bhaga (Fatal Degrees) - Ch 3 / Traditions
# Format: {SignIndex: {PlanetName: Degree}}
MRITYU_BHAGA_TABLE = {
    0: {
        "Lagna": 1,
        "Sun": 20,
        "Moon": 26,
        "Mars": 19,
        "Mercury": 15,
        "Jupiter": 19,
        "Venus": 28,
        "Saturn": 10,
        "Rahu": 14,
        "Ketu": 8,
        "Gulika": 23,
    },
    1: {
        "Lagna": 9,
        "Sun": 9,
        "Moon": 12,
        "Mars": 18,
        "Mercury": 14,
        "Jupiter": 29,
        "Venus": 15,
        "Saturn": 4,
        "Rahu": 13,
        "Ketu": 18,
        "Gulika": 24,
    },
    2: {
        "Lagna": 21,
        "Sun": 12,
        "Moon": 13,
        "Mars": 25,
        "Mercury": 13,
        "Jupiter": 12,
        "Venus": 11,
        "Saturn": 7,
        "Rahu": 12,
        "Ketu": 20,
        "Gulika": 11,
    },
    3: {
        "Lagna": 22,
        "Sun": 6,
        "Moon": 25,
        "Mars": 23,
        "Mercury": 12,
        "Jupiter": 27,
        "Venus": 17,
        "Saturn": 9,
        "Rahu": 11,
        "Ketu": 12,
        "Gulika": 12,
    },
    4: {
        "Lagna": 25,
        "Sun": 8,
        "Moon": 24,
        "Mars": 29,
        "Mercury": 8,
        "Jupiter": 6,
        "Venus": 10,
        "Saturn": 12,
        "Rahu": 24,
        "Ketu": 21,
        "Gulika": 13,
    },
    5: {
        "Lagna": 2,
        "Sun": 24,
        "Moon": 11,
        "Mars": 28,
        "Mercury": 18,
        "Jupiter": 4,
        "Venus": 23,
        "Saturn": 16,
        "Rahu": 23,
        "Ketu": 22,
        "Gulika": 14,
    },
    6: {
        "Lagna": 4,
        "Sun": 16,
        "Moon": 26,
        "Mars": 14,
        "Mercury": 20,
        "Jupiter": 23,
        "Venus": 4,
        "Saturn": 3,
        "Rahu": 22,
        "Ketu": 23,
        "Gulika": 8,
    },
    7: {
        "Lagna": 23,
        "Sun": 17,
        "Moon": 14,
        "Mars": 21,
        "Mercury": 10,
        "Jupiter": 10,
        "Venus": 6,
        "Saturn": 18,
        "Rahu": 21,
        "Ketu": 24,
        "Gulika": 18,
    },
    8: {
        "Lagna": 18,
        "Sun": 22,
        "Moon": 13,
        "Mars": 2,
        "Mercury": 21,
        "Jupiter": 17,
        "Venus": 27,
        "Saturn": 28,
        "Rahu": 12,
        "Ketu": 11,
        "Gulika": 22,
    },
    9: {
        "Lagna": 20,
        "Sun": 2,
        "Moon": 25,
        "Mars": 15,
        "Mercury": 22,
        "Jupiter": 11,
        "Venus": 12,
        "Saturn": 14,
        "Rahu": 20,
        "Ketu": 12,
        "Gulika": 12,
    },
    10: {
        "Lagna": 24,
        "Sun": 3,
        "Moon": 5,
        "Mars": 11,
        "Mercury": 7,
        "Jupiter": 15,
        "Venus": 29,
        "Saturn": 13,
        "Rahu": 18,
        "Ketu": 13,
        "Gulika": 21,
    },
    11: {
        "Lagna": 10,
        "Sun": 23,
        "Moon": 12,
        "Mars": 6,
        "Mercury": 5,
        "Jupiter": 28,
        "Venus": 19,
        "Saturn": 15,
        "Rahu": 8,
        "Ketu": 14,
        "Gulika": 22,
    },
}

# Pushkara Bhaga
PUSHKARA_BHAGA_SIGNS = {
    0: 21,
    1: 14,
    2: 24,
    3: 7,
    4: 16,
    5: 19,
    6: 20,
    7: 3,
    8: 14,
    9: 7,
    10: 24,
    11: 27,
}

# Pushkara Navamsa (Parts 1-9)
PUSHKARA_NAVAMSA_PARTS = {
    "Fire": [7, 9],  # Aries, Leo, Sag
    "Earth": [3, 5],  # Tau, Vir, Cap
    "Air": [6, 8],  # Gem, Lib, Aqu
    "Water": [1, 3],  # Can, Sco, Pis
}

GRAHA_SAMAYA_NAMES = [
    "Snana",
    "Vastradharana",
    "Pundradharana",
    "Japa",
    "Pooja",
    "Agnihotra",
    "Upasana",
    "Bhojana",
    "Bhramana",
    "Rathasthita",
    "Rajyasthita",
    "Sabha",
    "Nidra",
    "Madhya",
    "Krodha",
    "Vyasana",
    "Dukha",
    "Peeda",
    "Mara",
    "Vyadhi",
    "Bandhana",
    "Kalaha",
    "Parihasa",
    "Sukha",
    "Hasya",
    "Kirti",
    "Santosha",
]

# ==============================================================================
# NADI SYSTEM CONSTANTS
# ==============================================================================

# Standard 150 Nadi Amsa Names (Deva Keralam / Chandra Kala Nadi)
NADI_AMSA_NAMES = [
    "Vasudha",
    "Vaishnavi",
    "Brahmi",
    "Kaalakoota",
    "Shaankari",
    "Sudhaakari",
    "Samaa",
    "Saumyaa",
    "Surah",
    "Maya",
    "Manohara",
    "Maadhavi",
    "Manjuswanaa",
    "Ghoraa",
    "Kumbhini",
    "Kutilaa",
    "Prabhaa",
    "Para",
    "Payaswini",
    "Maalaa",
    "Jagati",
    "Jarjharaa",
    "Dhruvaa",
    "Musalaa",
    "Mudgaraa",
    "Paashaa",
    "Champakaa",
    "Daamakaa",
    "Mahi",
    "Kalusha",
    "Kamala",
    "Kaantaa",
    "Kaalaa",
    "Karikaraa",
    "Kshamaa",
    "Durdharaa",
    "Durbhaga",
    "Vishwaa",
    "Visheernaa",
    "Vicata",
    "Avila",
    "Vibhramaa",
    "Sukhadaa",
    "Snigdhaa",
    "Sodaraa",
    "Surasundari",
    "Amritaplaavini",
    "Kaaraa",
    "Kaamadhruk",
    "Dundubhi",  # 50 corrected
    "Gahvaraa",
    "Kundini",
    "Raudraa",
    "Vishaakhyaa",
    "Vishanaashini",
    "Nirmadaa",
    "Sheetalaa",
    "Nimnaa",
    "Preeta",
    "Priyavardhini",
    "Maanaghnaa",
    "Durbhaga",
    "Chitra",
    "Chitrini",
    "Chiranjeevi",
    "Bhoopaa",
    "Gadaharaa",
    "Naalaa",
    "Nalini",
    "Nirmala",
    "Nadi",
    "Sudhaamritaamshu",
    "Kalushankuraa",
    "Trailokyamohankari",
    "Mahaamaari",
    "Susheetalaa",
    "Sukhadaa",
    "Suprabhaa",
    "Shobhaa",
    "Shobhanaa",
    "Shivadaa",
    "Shiva",
    "Balaa",
    "Jwaalaa",
    "Kaala",  # 85 corrected
    "Gaadhaa",
    "Nootanaa",
    "Sumanoharaa",
    "Somavalli",
    "Somali",
    "Mangala",
    "Medha",
    "Shudhaa",
    "Mokshaapavargaa",
    "Valayaa",  # 92 corrected
    "Navaneetha",
    "Nishaachari",
    "Nivrutti",
    "Nigadaa",
    "Sarah",
    "Sangeeta",
    "Saamadaa",
    "Samaa",
    "Vishwambharaa",
    "Kumari",
    "Kokilaa",
    "Kunjaraakriti",
    "Aindraa",
    "Swaahaa",
    "Swaraa",
    "Brahmi",
    "Preeta",
    "Rakshajalaaplavaa",
    "Vaaruni",
    "Madira",  # 115 corrected
    "Maitri",
    "Haarini",
    "Harini",
    "Marut",
    "Dhananjyaa",
    "Dhanakari",
    "Dhanadaa",
    "Kachchhapa",
    "Ambuja",
    "Maanshani",
    "Shoolini",
    "Raudri",
    "Shiva",
    "Shivakari",
    "Kalaa",
    "Kundaa",
    "Mukunda",
    "Bharata",
    "Hasitaa",
    "Kadalee",
    "Smara",
    "Kandalaa",
    "Kokilaa",
    "Paapaa",
    "Kaamini",
    "Kalashodbhavaa",
    "Veeraprasoo",
    "Sangara",
    "Shatayagnaa",
    "Shatavari",
    "Pravihaa",
    "Patalini",
    "Naagaa",
    "Pankajaa",
    "Parameshwari",  # 146 corrected
]

# Comprehensive Nadi Systems List (from occult.md)
SAGE_NADI_LIST = [
    "Agastya",
    "Angirasa",
    "Atri",
    "Bharadvaja",
    "Bhrigu",
    "Bhargava",
    "Gautama",
    "Jamadagni",
    "Kakabhushundi",
    "Kaushika",
    "Visvamitra",
    "Kratu",
    "Pulastya",
    "Shuka",
    "Valmiki",
    "Vasistha",
    "Vyasa",
    "Kasyapa",
    "Saptarishi",
    "Narada",
    "Markandeya",
    "Kapila",
    "Garga",
    "Parasara",
    "Arundhati",
    "Durvasa",
]

NON_SAGE_NADI_LIST = [
    "Shiva",
    "Ganesha",
    "Skanda",
    "Meenakshi",
    "Nandi",
    "Brahma",
    "Surya",
    "Chandra",
    "Kuja",
    "Budha",
    "Guru",
    "Shukra",
    "Shani",
    "Jiva",
    "Bhogar",
    "Dhruva",
    "Chandra_Kala",
]

from .tajika.sahams import SAHAMS


# --- MIGRATED CONSTANTS ---

# Wearing Rituals — Source: BPHS (Ch. 34), Ratna Pariksha, Phaladeepika
WEARING_RITUALS = {
    "Sun": {
        "Day": "Sunday",
        "Metal": "Gold or Copper",
        "Finger": "Ring Finger",
        "Mantra": "Om Ghrini Suryaya Namah",
    },
    "Moon": {
        "Day": "Monday",
        "Metal": "Silver",
        "Finger": "Little or Ring Finger",
        "Mantra": "Om Som Somaya Namah",
    },
    "Mars": {
        "Day": "Tuesday",
        "Metal": "Gold or Copper",
        "Finger": "Ring Finger",
        "Mantra": "Om Ang Angarakaya Namah",
    },
    "Mercury": {
        "Day": "Wednesday",
        "Metal": "Gold or Silver",
        "Finger": "Little Finger",
        "Mantra": "Om Bum Budhaya Namah",
    },
    "Jupiter": {
        "Day": "Thursday",
        "Metal": "Gold",
        "Finger": "Index Finger",
        "Mantra": "Om Brim Brihaspataye Namah",
    },
    "Venus": {
        "Day": "Friday",
        "Metal": "Silver or Platinum",
        "Finger": "Middle or Little Finger",
        "Mantra": "Om Shum Shukraya Namah",
    },
    "Saturn": {
        "Day": "Saturday",
        "Metal": "Silver, Iron, or Panchdhatu",
        "Finger": "Middle Finger",
        "Mantra": "Om Sham Shanaischaraya Namah",
    },
    "Rahu": {
        "Day": "Saturday or Wednesday",
        "Metal": "Ashtadhatu or Silver",
        "Finger": "Middle Finger",
        "Mantra": "Om Ram Rahave Namah",
    },
    "Ketu": {
        "Day": "Tuesday",
        "Metal": "Panchdhatu or Silver",
        "Finger": "Middle or Ring Finger",
        "Mantra": "Om Kem Ketave Namah",
    },
}

# Uparatnas (Substitute Stones) — Affordable alternatives per Garuda Purana & Ratna Pariksha
UPARATNAS = {
    "Sun": ["Red Spinel", "Red Garnet", "Rubellite"],
    "Moon": ["Moonstone", "Cultured Pearl", "White Coral"],
    "Mars": ["Red Agate", "Carnelian", "Bloodstone"],
    "Mercury": ["Peridot", "Green Tourmaline", "Tsavorite", "Green Jade"],
    "Jupiter": ["Citrine", "Yellow Topaz", "Golden Beryl"],
    "Venus": ["White Zircon", "White Topaz", "Opal", "White Quartz"],
    "Saturn": ["Amethyst", "Iolite", "Blue Tourmaline", "Lapis Lazuli"],
    "Rahu": ["Orange Zircon", "Spessartite", "Brown Tourmaline"],
    "Ketu": ["Tiger's Eye", "Turquoise", "Chrysoberyl"],
}

# Classical Planetary Friendships for Gemstones
# Source: BPHS (Ch. 34), Garuda Purana, Ratna Pariksha
# NEVER wear antagonistic stones together (e.g. Venus [Diamond] and Sun [Ruby])
# Group 1 (Deva/Divine): Sun, Moon, Mars, Jupiter
# Group 2 (Daitya/Demon): Venus, Saturn, Mercury, Rahu, Ketu
# Mixing stones across groups creates energetic discord.
ANTAGONISTIC_GEMS = {
    "Ruby (Manikya)": [
        "Diamond (Heera) or White Sapphire",
        "Blue Sapphire (Neelam)",
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
    ],
    "Natural Pearl (Moti)": [
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
        "Blue Sapphire (Neelam)",
    ],
    "Red Coral (Moonga)": [
        "Emerald (Panna)",
        "Diamond (Heera) or White Sapphire",
        "Blue Sapphire (Neelam)",
        "Hessonite (Gomed)",
        "Cat's Eye (Lehsuniya)",
    ],
    "Emerald (Panna)": ["Natural Pearl (Moti)", "Red Coral (Moonga)"],
    "Yellow Sapphire (Pukhraj)": [
        "Diamond (Heera) or White Sapphire",
        "Emerald (Panna)",
    ],
    "Diamond (Heera) or White Sapphire": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
        "Yellow Sapphire (Pukhraj)",
    ],
    "Blue Sapphire (Neelam)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
    ],
    "Hessonite (Gomed)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
        "Yellow Sapphire (Pukhraj)",
    ],
    "Cat's Eye (Lehsuniya)": [
        "Ruby (Manikya)",
        "Natural Pearl (Moti)",
        "Red Coral (Moonga)",
    ],
}

# Core Gemology Matrix (Ratna Shastra)
# Source: Ratna Pariksha (Buddhabatta), Garuda Purana (Ratna Chapters),
#         Agni Purana (Ch. 246), BPHS (Ch. 34 — Ratna Adhyaya)
# Each planet is associated with a primary gemstone (Navaratna).
GEMSTONES = {
    "Sun": "Ruby (Manikya)",
    "Moon": "Natural Pearl (Moti)",
    "Mars": "Red Coral (Moonga)",
    "Mercury": "Emerald (Panna)",
    "Jupiter": "Yellow Sapphire (Pukhraj)",
    "Venus": "Diamond (Heera) or White Sapphire",
    "Saturn": "Blue Sapphire (Neelam)",
    "Rahu": "Hessonite (Gomed)",
    "Ketu": "Cat's Eye (Lehsuniya)",
}

# =============================================================================
# CHANDRABALA — Lunar Strength for Muhurta
# Source: Muhūrta Chintāmaṇi, Kālaprakāśikā
# =============================================================================
CHANDRABALA_HOUSES = {
    1: {"nature": "Auspicious", "effect": "Happiness & satisfaction", "good": True},
    2: {"nature": "Inauspicious", "effect": "Financial loss", "good": False},
    3: {"nature": "Auspicious", "effect": "Courage & victory", "good": True},
    4: {"nature": "Inauspicious", "effect": "Fear & anxiety", "good": False},
    5: {"nature": "Inauspicious", "effect": "Loss of position", "good": False},
    6: {"nature": "Auspicious", "effect": "Defeat of enemies", "good": True},
    7: {"nature": "Auspicious", "effect": "Success & fulfillment", "good": True},
    8: {
        "nature": "Very Inauspicious",
        "effect": "Ashtama Chandra — danger, illness, emotional instability",
        "good": False,
    },
    9: {"nature": "Inauspicious", "effect": "Mental disturbance", "good": False},
    10: {
        "nature": "Auspicious",
        "effect": "Success in career & endeavors",
        "good": True,
    },
    11: {"nature": "Auspicious", "effect": "Gains & profits", "good": True},
    12: {"nature": "Inauspicious", "effect": "Expenditure & loss", "good": False},
}

# =============================================================================
# NAVATARA (Nine Stars) — Tarabala System
# Source: Muhūrta Chintāmaṇi, Nārada Saṁhitā, Kālaprakāśikā
# =============================================================================
NAVATARA_NAMES = {
    1: {
        "name": "Janma",
        "english": "Birth Star",
        "nature": "Neutral",
        "auspicious": False,
    },
    2: {
        "name": "Sampat",
        "english": "Wealth Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    3: {
        "name": "Vipat",
        "english": "Danger Star",
        "nature": "Inauspicious",
        "auspicious": False,
    },
    4: {
        "name": "Kshema",
        "english": "Well-being Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    5: {
        "name": "Pratyak",
        "english": "Obstruction Star",
        "nature": "Inauspicious",
        "auspicious": False,
    },
    6: {
        "name": "Sadhana",
        "english": "Achievement Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    7: {
        "name": "Naidhana",
        "english": "Destruction Star",
        "nature": "Very Inauspicious",
        "auspicious": False,
    },
    8: {
        "name": "Mitra",
        "english": "Friendly Star",
        "nature": "Auspicious",
        "auspicious": True,
    },
    9: {
        "name": "Parama Mitra",
        "english": "Best Friend Star",
        "nature": "Most Auspicious",
        "auspicious": True,
    },
}

# =============================================================================
# Prashna House Significations
# Source: Praśna Mārga (Ch. 8-20)
# =============================================================================
PRASHNA_HOUSE_MEANINGS = {
    1: "Self, body, health, appearance, character of querent",
    2: "Wealth, family, speech, food, possessions",
    3: "Siblings, courage, communication, short travel",
    4: "Mother, land, vehicles, home, happiness, education",
    5: "Children, intelligence, mantras, past merit (purva punya)",
    6: "Enemies, disease, debts, obstacles, servants, litigation",
    7: "Spouse, business partner, trade, missing person, war",
    8: "Death, longevity, hidden things, inheritance, occult",
    9: "Father, guru, dharma, fortune, long-distance travel, pilgrimage",
    10: "Career, karma, authority, government, public life",
    11: "Gains, fulfillment, elder siblings, income, desires",
    12: "Loss, expenditure, imprisonment, moksha, foreign lands",
}

# =============================================================================
# Prashna Dosha (Flaws in Question Timing)
# Source: Praśna Mārga (Ch. 5-6)
# =============================================================================
PRASHNA_TIMING_DOSHAS = {
    "rahu_kaal": "Question asked during Rahu Kaal — answer unreliable",
    "gulika_kaal": "Question asked during Gulika Kaal — inauspicious, deceived",
    "yamaganda": "Question asked during Yamaganda — delays & obstacles in result",
    "ashtama_chandra": "Moon in 8th from natal — mental confusion, wrong question",
    "naidhana_tara": "Transit in Naidhana Tara — destructive forces active",
}

# =============================================================================
# Mook Prashna (Silent Question) Rules
# Source: Praśna Mārga (Ch. 2), Shiva Svarodaya (cross-reference)
# When querent doesn't speak — use breath/Svara state
# =============================================================================
MOOK_PRASHNA_RULES = {
    "Left (Ida)": {
        "answer_tendency": "YES — favorable outcome",
        "querent_condition": "Querent is calm, question relates to gentle/creative matters",
        "success_probability": "High for constructive queries",
    },
    "Right (Pingala)": {
        "answer_tendency": "YES with effort — outcome requires action",
        "querent_condition": "Querent is agitated, question relates to conflict/competition",
        "success_probability": "High for aggressive/assertive queries",
    },
    "Sushumna (Both)": {
        "answer_tendency": "VOID — question dismissed",
        "querent_condition": "Question is invalid or the querent is not serious",
        "success_probability": "None — rephrase or re-time the question",
    },
}

# =============================================================================
# Directional Significators — Planets associated with question direction
# Source: Praśna Mārga (Ch. 4), Praśna Tantra
# =============================================================================
DIRECTIONAL_SIGNIFICATORS = {
    "E": {
        "planet": "Sun",
        "nature": "Royal authority, father, government",
        "element": "Fire",
    },
    "SE": {
        "planet": "Venus",
        "nature": "Romance, luxury, women, art",
        "element": "Fire",
    },
    "S": {
        "planet": "Mars",
        "nature": "Conflict, surgery, land, brothers",
        "element": "Fire",
    },
    "SW": {
        "planet": "Rahu",
        "nature": "Hidden forces, foreign, unconventional",
        "element": "Earth",
    },
    "W": {
        "planet": "Saturn",
        "nature": "Labor, servants, delays, longevity",
        "element": "Air",
    },
    "NW": {
        "planet": "Moon",
        "nature": "Mind, mother, travel, fluids",
        "element": "Air",
    },
    "N": {
        "planet": "Mercury",
        "nature": "Commerce, speech, intellect, youth",
        "element": "Water",
    },
    "NE": {
        "planet": "Jupiter",
        "nature": "Wisdom, dharma, children, guru",
        "element": "Water",
    },
}

# Nature classification per Rashi for Prashna interpretation
RASHI_NATURE = {
    0: {"mobility": "Chara (Movable)", "element": "Fire", "gender": "Male"},
    1: {"mobility": "Sthira (Fixed)", "element": "Earth", "gender": "Female"},
    2: {"mobility": "Dvisvabhava (Dual)", "element": "Air", "gender": "Male"},
    3: {"mobility": "Chara (Movable)", "element": "Water", "gender": "Female"},
    4: {"mobility": "Sthira (Fixed)", "element": "Fire", "gender": "Male"},
    5: {"mobility": "Dvisvabhava (Dual)", "element": "Earth", "gender": "Female"},
    6: {"mobility": "Chara (Movable)", "element": "Air", "gender": "Male"},
    7: {"mobility": "Sthira (Fixed)", "element": "Water", "gender": "Female"},
    8: {"mobility": "Dvisvabhava (Dual)", "element": "Fire", "gender": "Male"},
    9: {"mobility": "Chara (Movable)", "element": "Earth", "gender": "Female"},
    10: {"mobility": "Sthira (Fixed)", "element": "Air", "gender": "Male"},
    11: {"mobility": "Dvisvabhava (Dual)", "element": "Water", "gender": "Female"},
}

# =============================================================================
# Arūḍha Rāśi Table — Maps question number to zodiac sign
# Source: Praśna Mārga (Ch. 1-3), Krishneeya
# Formula: question_number mod 12 → Rashi (0 = 12th sign = Pisces)
# =============================================================================
RASHI_NAMES = [
    "Mesha (Aries)",
    "Vrishabha (Taurus)",
    "Mithuna (Gemini)",
    "Karka (Cancer)",
    "Simha (Leo)",
    "Kanya (Virgo)",
    "Tula (Libra)",
    "Vrischika (Scorpio)",
    "Dhanu (Sagittarius)",
    "Makara (Capricorn)",
    "Kumbha (Aquarius)",
    "Meena (Pisces)",
]

MALEFIC_TITHIS = [4, 9, 14, 19, 24, 29]  # Rikta + Amavasya roughly

# Directional Omen Rules (Brihat Samhita)
# Format: (Good Omens Keywords, Bad Omens Keywords)
DIRECTIONAL_OMENS = {
    "East": (["horse", "white", "flower", "umbrella"], ["dog", "net", "hunter"]),
    "South": (["corpse", "flesh", "fire"], ["weapon", "torture", "crying"]),
    "West": (["virgin", "curd", "milk"], ["liquor", "hermaphrodite", "weapon"]),
    "North": (["cow", "brahmana", "sadhu", "bell"], ["plough", "wicked", "seat"]),
    "Left": (["jackal", "cuckoo", "mongoose", "peacock"], ["snake", "cat"]),
    "Right": (["snake", "cat"], ["jackal", "mongoose"]),
}

# BS Ch. 42: Arghya-Kāṇḍa (Commodities/Teji-Mandi)
# Expanded to 22+ articles
COMMODITY_RULES = {
    "Gold": {
        "rulers": ["Sun", "Jupiter"],
        "teji_trigger": "Malefics in Leo/Sagittarius",
    },
    "Silver": {"rulers": ["Moon", "Venus"], "teji_trigger": "Venus in Cancer/Taurus"},
    "Copper": {"rulers": ["Mars"], "teji_trigger": "Mars in Aries/Scorpio"},
    "Iron": {"rulers": ["Saturn"], "teji_trigger": "Saturn retro/in Aquarius"},
    "Lead/Zinc": {"rulers": ["Rahu"], "teji_trigger": "Rahu in Gemini"},
    "Grains (Wheat/Rice)": {
        "rulers": ["Jupiter", "Moon"],
        "teji_trigger": "Jupiter in 1/4/7/10",
    },
    "Pulses": {"rulers": ["Mars"], "teji_trigger": "Mars in Taurus"},
    "Oil/Gas": {"rulers": ["Saturn", "Rahu"], "teji_trigger": "Saturn in Air signs"},
    "Silk/Textiles": {"rulers": ["Venus"], "teji_trigger": "Venus in Pisces"},
    "Sugar/Sweets": {
        "rulers": ["Venus", "Jupiter"],
        "teji_trigger": "Benefics in Gemini",
    },
    "Spices": {"rulers": ["Mars", "Sun"], "teji_trigger": "Sun in Virgo"},
    "Gems": {
        "rulers": ["Sun", "Venus"],
        "teji_trigger": "Sun in Libra (Mandi) or Leo (Teji)",
    },
    "Chemicals": {"rulers": ["Rahu", "Mars"], "teji_trigger": "Rahu in Aries"},
    "Cattle": {"rulers": ["Moon", "Venus"], "teji_trigger": "Moon in Taurus"},
    "Horses": {"rulers": ["Mars", "Jupiter"], "teji_trigger": "Mars in Dhanu"},
    "Flowers": {"rulers": ["Venus"], "teji_trigger": "Venus in Pushya"},
    "Medicines": {"rulers": ["Sun", "Moon"], "teji_trigger": "Sun in Aquarius"},
    "Perfumes": {"rulers": ["Venus"], "teji_trigger": "Venus in Karka"},
    "Sandalwood": {"rulers": ["Jupiter"], "teji_trigger": "Jupiter in Scorpio"},
    "Ivory": {"rulers": ["Sun", "Mercury"], "teji_trigger": "Mercury in Leo"},
    "Slaves/Labor": {"rulers": ["Saturn"], "teji_trigger": "Saturn in Makara"},
    "Salt": {"rulers": ["Moon"], "teji_trigger": "Moon in Scorpio"},
}

# BS Ch. 32: Bhūkampa (Earthquake) Mandalas
BHUKAMPA_MANDALAS = {
    "Vāyu": {
        "nak_indices": [0, 5, 7, 12, 13, 14, 15],
        "omens": "Dust storms, violent winds, dim sun",
        "effect": "Crop failure, breathing issues, famine",
    },
    "Agni": {
        "nak_indices": [1, 2, 8, 10, 11, 16, 25],
        "omens": "Fiery skies, meteors, glowing horizons",
        "effect": "Fires, drought, military conflict, royal unrest",
    },
    "Indra": {
        "nak_indices": [3, 17, 18, 21, 22, 23, 27],
        "omens": "Thunder without rain, rainbow at night",
        "effect": "Destruction of elitist structures, harm to leaders",
    },
    "Varuṇa": {
        "nak_indices": [6, 9, 19, 20, 24, 26, 27],
        "omens": "Rainbows, sea turbulence, unusual cloud shapes",
        "effect": "Heavy floods, oceanic prosperity, health of people",
    },
}

# BS Ch. 14: Kūrma Vibhāga (Nakshatra-based Geopolitical Mapping)
# Each of 9 divisions maps to 3 Nakshatras
KURMA_CHAKRA_MAPPINGS = {
    "Central (Madhyadeśa)": {
        "nak_indices": [17, 18, 19],  # Krittika, Rohini, Mrigashira
        "global_regions": "Central parts of continents, Middle East, Central Africa",
        "national_regions": "Central Asia, Egypt, Iraq, Saudi Arabia",
        "local_regions": "Central India, Madhya Pradesh, Uttar Pradesh (partial), Delhi-NCR",
    },
    "East (Pūrva)": {
        "nak_indices": [20, 21, 22],  # Ardra, Punarvasu, Pushya
        "global_regions": "Eastern Hemisphere, East Asia, Far East",
        "national_regions": "China, Japan, Koreas, Eastern Russia",
        "local_regions": "Bengal, Odisha, Assam, Bihar, Eastern UP",
    },
    "South-East (Āgneya)": {
        "nak_indices": [23, 24, 25],  # Ashlesha, Magha, Purva Phalguni
        "global_regions": "South-East Asia, Oceania, Australia/New Zealand",
        "national_regions": "Indonesia, Philippines, Malaysia, Thailand, Australia",
        "local_regions": "Andhra Pradesh, Coastal Odisha, Andaman Islands",
    },
    "South (Dakṣiṇa)": {
        "nak_indices": [26, 0, 1],  # Uttara Phalguni, Hasta, Chitra
        "global_regions": "Southern Hemisphere, South America, Southern Africa",
        "national_regions": "Peru, Chile, Ecuador, South Africa, Sri Lanka",
        "local_regions": "Tamil Nadu, Kerala, Karnataka",
    },
    "South-West (Nairṛtha)": {
        "nak_indices": [2, 3, 4],  # Swati, Vishakha, Anuradha
        "global_regions": "South-Western borders, South-West Africa",
        "national_regions": "Brazil, Argentina, West African nations",
        "local_regions": "Maharashtra, Goa, Konkan coast, Gujarat (South)",
    },
    "West (Paśchima)": {
        "nak_indices": [5, 6, 7],  # Jyeshtha, Mula, Purva Ashadha
        "global_regions": "Western Hemisphere, North America, Western Europe",
        "national_regions": "USA, Canada, UK, France, Spain, Iran, Pakistan",
        "local_regions": "Gujarat (West), Rajasthan (West), Punjab (West)",
    },
    "North-West (Vāyavya)": {
        "nak_indices": [8, 9, 10],  # Uttara Ashadha, Shravana, Dhanishta
        "global_regions": "North-Western vast lands, Northern Europe, Greenland",
        "national_regions": "Afghanistan, Central Asian 'Stans', Scandinavia",
        "local_regions": "Punjab (North), Haryana, Kashmir borders",
    },
    "North (Uttara)": {
        "nak_indices": [11, 12, 13],  # Shatabhisha, Purva Bhadrapada, Uttara Bhadrapada
        "global_regions": "Arctic/Sub-Arctic regions, Northern Asia",
        "national_regions": "Russia (North), Northern China, Mongolia",
        "local_regions": "Himalayan belt, Kashmir, Ladakh, Tibet",
    },
    "North-East (Aiśānya)": {
        "nak_indices": [14, 15, 16],  # Revati, Ashwini, Bharani
        "global_regions": "North-Eastern Eurasia",
        "national_regions": "Nepal, Bhutan, Tibet (East)",
        "local_regions": "Sikkim, North-East India, Arunachal Pradesh",
    },
}

KURMA_CHAKRA_PLANETARY_EFFECTS = {
    "Malefics": {
        "planets": ["Saturn", "Mars", "Rahu", "Ketu", "Sun"],
        "impact_descriptors": [
            "Severe destruction and hardship",
            "Political instability and leadership crises",
            "High risk of natural disasters (earthquakes, tremors, tsunamis)",
            "War, border conflicts, or military tension",
            "Economic downturn and disruption of trade",
            "Famine or agricultural failure",
        ],
    },
    "Benefics": {
        "planets": ["Jupiter", "Venus", "Mercury", "Moon"],
        "impact_descriptors": [
            "Economic growth and prosperity",
            "Agricultural success and food abundance",
            "Peaceful relations and diplomatic success",
            "Heavy but auspicious rainfall",
            "Stability in leadership and public contentment",
            "Flourishing of arts and culture",
        ],
    },
}

# BS Ch. 5: Eclipse Effects by Rashi
ECLIPSE_EFFECTS_BY_SIGN = {
    0: {
        "sign": "Mesha",
        "affected_regions": ["Pañchāla", "Kaliṅga", "Kāśmīra"],
        "peoples": ["Warriors", "Hunters"],
        "crops": ["Wheat", "Barley"],
        "general_effect": "Fire disasters, suffering for warriors",
    },
    1: {
        "sign": "Vṛṣabha",
        "affected_regions": ["Kuru", "Pañchāla"],
        "peoples": ["Shepherds", "Traders"],
        "crops": ["Rice", "Sugarcane"],
        "general_effect": "Loss of cattle, agricultural hardship",
    },
    2: {
        "sign": "Mithuna",
        "affected_regions": ["Yamunā banks", "Virāṭa"],
        "peoples": ["Artists", "Royalty"],
        "crops": ["Cotton"],
        "general_effect": "Harm to royalty and artists",
    },
    3: {
        "sign": "Karka",
        "affected_regions": ["Vaṅga", "Kosala"],
        "peoples": ["Fishermen", "Wrestlers"],
        "crops": ["Paddy"],
        "general_effect": "Food grain threats, regional affliction",
    },
    4: {
        "sign": "Siṃha",
        "affected_regions": ["Vidarbha", "Kaliṅga"],
        "peoples": ["Kings", "Forest dwellers"],
        "crops": ["Wild herbs"],
        "general_effect": "General destruction, royal suffering",
    },
    5: {
        "sign": "Kanyā",
        "affected_regions": ["Sindhu", "Sauvīra"],
        "peoples": ["Women", "Artisans", "Scribes"],
        "crops": ["Sesame"],
        "general_effect": "Harm to women and artisans",
    },
    6: {
        "sign": "Tulā",
        "affected_regions": ["Avantī", "Maru"],
        "peoples": ["Merchants", "Weavers"],
        "crops": ["Flowers"],
        "general_effect": "Trading class suffering",
    },
    7: {
        "sign": "Vṛśchika",
        "affected_regions": ["Madra", "Choḷa"],
        "peoples": ["Soldiers", "Poison-dealers"],
        "crops": ["Medicinals"],
        "general_effect": "Venomous threats, military conflicts",
    },
    8: {
        "sign": "Dhanu",
        "affected_regions": ["Pārata", "Śaka"],
        "peoples": ["Horse-riders", "Priests"],
        "crops": ["Fruits"],
        "general_effect": "Affliction for travelers and archers",
    },
    9: {
        "sign": "Makara",
        "affected_regions": ["Madra", "Kulūta"],
        "peoples": ["Laborers", "Farmers"],
        "crops": ["Roots"],
        "general_effect": "Agricultural hardship, labor suffering",
    },
    10: {
        "sign": "Kumbha",
        "affected_regions": ["Māṇḍavya", "Tuṣāra"],
        "peoples": ["Water-men", "Foreigners"],
        "crops": ["Sugarcane"],
        "general_effect": "Flooding, foreigner suffering",
    },
    11: {
        "sign": "Mīna",
        "affected_regions": ["Kāśmīra", "Cīna"],
        "peoples": ["Fishermen", "Ascetics"],
        "crops": ["Aquatic produce"],
        "general_effect": "Maritime disasters, ascetic suffering",
    },
}

# Samudrika Shastra: Measurements are traditionally in "Angulas" (finger widths)
# Ideal proportions according to classical texts (e.g., face length = 12 angulas, forehead = 4, nose = 4)
IDEAL_PROPORTIONS = {
    "face_length_angulas": 12.0,
    "forehead_height_angulas": 4.0,
    "nose_length_angulas": 4.0,
    "chin_to_nose_angulas": 4.0,  # Lower face
    "ear_length_angulas": 4.0,
    "eye_length_angulas": 2.0,
    "mouth_width_angulas": 4.0,
}

# System 10: Death Sign Rules (Reference Data)
# Source: Shiva Svarodaya — Mrityu Lakshana (Signs of Death)
DEATH_SIGNS = {
    "cannot_see_eyebrow_shadow": "Death predicted in 9 days",
    "cannot_hear_sound_when_ears_closed": "Death predicted in 7 days",
    "tongue_appears_black": "Death predicted in 6 months",
    "note": "These are observational signs, not chart-computed",
}

# System 9: Gender Prediction at Conception (Reference Data)
# Source: Shiva Svarodaya — Fertilization section
GENDER_PREDICTION = {
    "ida_dominant": "Female child predicted",
    "pingala_dominant": "Male child predicted",
    "sushumna_dominant": "Indeterminate / Napumsaka (neither) / miscarriage risk",
    "note": "Requires observation of active Nadi at the exact moment of conception",
}

# System 7: Longevity Prediction via Continuous Nadi Flow (Reference Data)
# Source: Shiva Svarodaya — Signs of forthcoming death
# NOTE: These require real-time breath observation, not chart computation.
# Included here as reference constants per classical text.
LONGEVITY_RULES = {
    "continuous_pingala_16_prahars": "Life expectancy: approximately 2 more years",
    "continuous_pingala_3_days_nights": "Life expectancy: approximately 1 more year",
    "continuous_pingala_1_month": "Life expectancy: approximately 2 more days",
    "continuous_sushumna_5_ghatis": "Indicates immediate death / extremely critical condition",
    "ideal_pattern": "Left (Ida) flows during day, Right (Pingala) at night → long life",
    "daily_breath_count": "21,600 breaths per 24 hours (15 per minute) is the ideal rate",
    "note": "These rules require real-time breath observation and cannot be computed from a birth chart",
}

# System 6: Prashna (Question Answering) via Svara
# Source: Shiva Svarodaya — Divination section
PRASHNA_RULES = {
    "question_from_active_side": "YES — The desired object/outcome will be attained (Siddhi)",
    "question_from_inactive_side": "NO — The desired outcome will not be fulfilled",
    "question_during_sushumna": "VOID — There is no valid question; the query itself is empty",
    "question_direction_match": {
        "Left (Ida)": ["South", "West"],
        "Right (Pingala)": ["East", "North"],
    },
}

# System 5b: Nadi-Activity Compatibility
# Source: Shiva Svarodaya Verses 113, 123
NADI_ACTIVITY_MATRIX = {
    "Left (Ida)": {
        "nature": "Lunar/Chandra Swara — gentle, creative, nurturing",
        "suitable_activities": [
            "Meditation & spiritual pursuits",
            "Charity & acts of service",
            "Healing & administering medicine",
            "Learning, study & teaching",
            "Long-distance travel",
            "Wearing new ornaments/clothes",
            "Treaty signing & peace-making",
            "Marriage & auspicious rites",
            "Building temples & religious works",
            "Cultivating land & agriculture",
            "Singing, music & art",
            "Emotional conversations",
        ],
        "unsuitable_for": "Warfare, confrontation, harsh or cruel tasks",
        "verse_ref": "Verse 113: All works performed during lunar swara are successful",
    },
    "Right (Pingala)": {
        "nature": "Solar/Surya Swara — active, assertive, physical",
        "suitable_activities": [
            "Warfare & combat",
            "Physical exercise & sports",
            "Studying scriptures (intensive study)",
            "Hunting & controlling animals",
            "Debate & argumentation",
            "Short-distance travel",
            "Eating & drinking",
            "Harsh or difficult tasks",
            "Gambling & competitive ventures",
            "Administrative & governmental work",
        ],
        "unsuitable_for": "Gentle activities, healing, peace-making, spiritual rites",
        "verse_ref": "Verse 123: Cruel, harsh, and dynamic works succeed during solar swara",
    },
    "Sushumna (Both)": {
        "nature": "Transition/Void — highly spiritual, worldly-inactive",
        "suitable_activities": [
            "Worship & devotion only",
            "Meditation & Yoga",
        ],
        "unsuitable_for": "ALL worldly activities — will not succeed",
        "verse_ref": "Sushumna flow occurs briefly during Nadi transitions; avoid all mundane work",
    },
}

# System 5: Activity-Tattva Compatibility Matrix
# Source: Shiva Svarodaya Verses 152-153, and commentarial tradition
TATTVA_ACTIVITY_MATRIX = {
    "Vayu (Air)": {
        "nature": "Inauspicious for material work",
        "suitable_activities": [
            "Uchatan (driving away/separation)",
            "Physical exercise & training",
            "Movement & short travel",
            "Mantra for protection",
        ],
        "unsuitable_for": "Stable endeavors, new beginnings, financial transactions",
        "general_outcome": "More negative than positive results expected",
        "special_rule": "If Air flows in Ida Nadi, it becomes auspicious",
    },
    "Tejas (Fire)": {
        "nature": "Mixed — sharp/destructive work",
        "suitable_activities": [
            "Warfare & competition",
            "Difficult tasks requiring aggression",
            "Fire oblations (specific Homas)",
            "Metallurgy & forge work",
            "Debate & confrontation",
            "Administration of poison/medicine",
        ],
        "unsuitable_for": "Peaceful work, charity, marriage, new ventures",
        "general_outcome": "Loss or damage likely for peaceful activities; success for sharp work",
        "special_rule": "If Fire flows in Ida (Left) Nadi, it is auspicious; otherwise destructive",
    },
    "Prithvi (Earth)": {
        "nature": "Most Auspicious — stable & grounding",
        "suitable_activities": [
            "Long-distance travel",
            "Charity & donations",
            "Marriage & auspicious ceremonies",
            "Installing deities (Murti Pratishtha)",
            "Starting education & study",
            "Entering new homes/cities/villages",
            "Agriculture (sowing seeds, land purchase)",
            "Trade & business dealings",
            "Treaty agreements & friendships",
            "Wearing new clothes/ornaments",
            "Coronation & meeting officials",
            "Singing, dancing, music",
            "Collecting wealth & grains",
            "Starting construction (wells, tanks, buildings)",
        ],
        "unsuitable_for": "Nothing — all work undertaken is fruitful",
        "general_outcome": "All works expected to succeed",
        "special_rule": "Most positive and optimistic Tattva; favorable in both Nadis",
    },
    "Aap (Water)": {
        "nature": "Auspicious — growth & movement",
        "suitable_activities": [
            "Short-term activities yielding quick results",
            "Mental work & creative projects",
            "Healing & cleansing rituals",
            "Peaceful negotiations",
            "Water-related ceremonies",
            "Administering medicine & treatment",
            "Planting & nurturing growth",
        ],
        "unsuitable_for": "May yield mediocre results for long-term material ventures",
        "general_outcome": "Auspicious; traveler will return safely",
        "special_rule": "If Water flows in Ida Nadi → abundant rains & good crops predicted",
    },
    "Akasha (Ether)": {
        "nature": "Inauspicious for all material work",
        "suitable_activities": [
            "Meditation & spiritual practice",
            "Worship & devotion",
            "Yoga & Pranayama",
            "Contemplation of Brahman",
        ],
        "unsuitable_for": "ALL material ventures — will not bring any material gain",
        "general_outcome": "Ordinary or nil results for worldly activities",
        "special_rule": "In Prashna (questioning): if Akasha flows, 'there is NO question at all'",
    },
}

# System 4: Directional Travel Prediction
# Source: Shiva Svarodaya Verses 75-76, 113, 123
# Ida (Left/Lunar) = East, North directions
# Pingala (Right/Solar) = West, South directions
NADI_AUSPICIOUS_DIRECTIONS = {
    "Left (Ida)": {
        "auspicious": ["South", "West"],
        "inauspicious": ["North", "East"],
        "travel_note": "Long-distance travel is auspicious during Ida flow (Verse 113).",
    },
    "Right (Pingala)": {
        "auspicious": ["East", "North"],
        "inauspicious": ["South", "West"],
        "travel_note": "Short-distance travel and assertive journeys are auspicious during Pingala flow (Verse 123).",
    },
}

# System 3: Breath Length per Tattva (measured in finger-widths from nose tip)
# Source: Shiva Svarodaya Verse 71-72
TATTVA_BREATH_LENGTH = {
    "Vayu (Air)": {
        "fingers": 8,
        "inches": 6,
        "quality": "Acidic/Sour taste, Blue/Grey, Circular shape on mirror",
    },
    "Tejas (Fire)": {
        "fingers": 4,
        "inches": 3,
        "quality": "Pungent/Hot taste, Red, Triangular shape on mirror",
    },
    "Prithvi (Earth)": {
        "fingers": 12,
        "inches": 9,
        "quality": "Sweet taste, Yellow, Square shape on mirror",
    },
    "Aap (Water)": {
        "fingers": 16,
        "inches": 12,
        "quality": "Salty taste, White, Half-moon shape on mirror",
    },
    "Akasha (Ether)": {
        "fingers": 0,
        "inches": 0,
        "quality": "Bitter taste, Black/Indistinct, Scattered dots on mirror",
    },
}

# Direction mapping for entrance analysis
ENTRANCE_AUSPICIOUSNESS = {
    "N": {"overall": "Auspicious", "best_padas": [4, 5], "deity": "Kubera (Wealth)"},
    "NE": {
        "overall": "Most Auspicious",
        "best_padas": [1],
        "deity": "Isha (Divine Grace)",
    },
    "E": {"overall": "Auspicious", "best_padas": [4, 5], "deity": "Indra (Power)"},
    "SE": {"overall": "Neutral/Caution", "best_padas": [4], "deity": "Agni (Fire)"},
    "S": {
        "overall": "Inauspicious (mostly)",
        "best_padas": [4],
        "deity": "Yama (Death)",
    },
    "SW": {
        "overall": "Inauspicious",
        "best_padas": [],
        "deity": "Nirrti (Destruction)",
    },
    "W": {"overall": "Neutral", "best_padas": [4, 5], "deity": "Varuna (Water)"},
    "NW": {"overall": "Neutral/Caution", "best_padas": [4], "deity": "Vayu (Wind)"},
}

# Classical Room Placement Rules — Source: Mānasāra, Viśvakarmā Prakāśa, Mayamata
ROOM_PLACEMENT_RULES = {
    "NE (Ishanya)": {
        "recommended": ["Puja Room / Temple", "Meditation Room", "Water Tank / Well"],
        "avoid": ["Toilet", "Kitchen", "Heavy Storage"],
        "reason": "Most sacred direction — abode of Isha; water element zone",
    },
    "N (Uttara)": {
        "recommended": ["Treasury / Vault", "Living Room", "Open Space"],
        "avoid": ["Kitchen", "Toilet"],
        "reason": "Kubera's direction — keep open for wealth flow",
    },
    "NW (Vayavya)": {
        "recommended": ["Guest Room", "Granary / Storage", "Garage / Vehicle Storage"],
        "avoid": ["Master Bedroom", "Puja Room"],
        "reason": "Vayu (Wind) zone — transient occupancy, storage",
    },
    "E (Purva)": {
        "recommended": ["Main Entrance", "Study / Library", "Bath / Washroom"],
        "avoid": ["Toilet (septic)"],
        "reason": "Surya/Indra direction — morning sunlight, knowledge, vitality",
    },
    "Center (Brahma)": {
        "recommended": ["Open Courtyard (Chowk)", "Brahmasthan — keep open & clear"],
        "avoid": ["ANY construction — pillars, walls, stairs, toilets"],
        "reason": "Brahmasthan must remain unobstructed — cosmic navel",
    },
    "W (Paschima)": {
        "recommended": ["Dining Room", "Children's Room", "Study"],
        "avoid": ["Main Entrance"],
        "reason": "Varuna's direction — evening calm, moderation",
    },
    "SE (Agneya)": {
        "recommended": ["Kitchen", "Fire Pit / Havan Kund", "Electrical Room"],
        "avoid": ["Water Tank", "Bedroom", "Puja Room"],
        "reason": "Agni (Fire) direction — cooking, transformation",
    },
    "S (Dakshina)": {
        "recommended": ["Bedroom", "Store Room", "Heavy Furniture"],
        "avoid": ["Main Entrance", "Water Tank"],
        "reason": "Yama's direction — rest, heaviness, stability",
    },
    "SW (Nairutya)": {
        "recommended": ["Master Bedroom", "Owner's Study", "Heavy Storage"],
        "avoid": ["Kitchen", "Main Entrance", "Children's Room"],
        "reason": "Nirrti's direction — stability, authority, heaviest construction here",
    },
}

# 9 Marma (Vulnerable) Points — Source: Mānasāra, Mayamata
# These are sensitive intersection points where NO construction/piercing should occur
MARMA_POINTS = {
    "Brahma_Marma": {
        "location": "Center of plot",
        "fraction": (0.5, 0.5),
        "severity": "Most critical — never obstruct",
    },
    "NE_Marma": {
        "location": "NE corner junction",
        "fraction": (0.0, 0.0),
        "severity": "Highly sensitive — keep open/water",
    },
    "NW_Marma": {
        "location": "NW corner junction",
        "fraction": (0.0, 1.0),
        "severity": "Sensitive — air element zone",
    },
    "SE_Marma": {
        "location": "SE corner junction",
        "fraction": (1.0, 0.0),
        "severity": "Sensitive — fire element zone",
    },
    "SW_Marma": {
        "location": "SW corner junction",
        "fraction": (1.0, 1.0),
        "severity": "Sensitive — earth element zone",
    },
    "N_Marma": {
        "location": "Center of North wall",
        "fraction": (0.0, 0.5),
        "severity": "Moderate",
    },
    "S_Marma": {
        "location": "Center of South wall",
        "fraction": (1.0, 0.5),
        "severity": "Moderate",
    },
    "E_Marma": {
        "location": "Center of East wall",
        "fraction": (0.5, 0.0),
        "severity": "Moderate",
    },
    "W_Marma": {
        "location": "Center of West wall",
        "fraction": (0.5, 1.0),
        "severity": "Moderate",
    },
}

# 9×9 Grid layout (simplified — deity assignment per direction zone)
VASTU_PURUSHA_GRID_ZONES = {
    "NE (Ishanya)": {
        "deity": "Isha / Parjanya",
        "element": "Water",
        "planet": "Jupiter",
    },
    "N (Uttara)": {"deity": "Kubera / Soma", "element": "Water", "planet": "Mercury"},
    "NW (Vayavya)": {"deity": "Vayu / Antariksha", "element": "Air", "planet": "Moon"},
    "E (Purva)": {"deity": "Indra / Surya", "element": "Fire", "planet": "Sun"},
    "Center (Brahma)": {
        "deity": "Brahma (9 padas)",
        "element": "Akasha",
        "planet": "None",
    },
    "W (Paschima)": {"deity": "Varuna", "element": "Water", "planet": "Saturn"},
    "SE (Agneya)": {"deity": "Agni / Vithi", "element": "Fire", "planet": "Venus"},
    "S (Dakshina)": {"deity": "Yama / Gandharva", "element": "Earth", "planet": "Mars"},
    "SW (Nairutya)": {"deity": "Nirrti / Pitri", "element": "Earth", "planet": "Rahu"},
}

# Brahma — center 9 padas (3×3 in the center of 9×9)
BRAHMA_CENTER = "Brahma (Brahmasthan — 9 central padas)"

# Inner 13 Deities (Antara Devatas / Devika Vithi) — within the 32 outer ring
# Source: Matsya Purāṇa, Mānasāra
INNER_DEITIES_13 = [
    "Apa (Water)",
    "Apavatsa",
    "Savitra",
    "Savitri",
    "Vivasvan",
    "Aryama",
    "Mitra",
    "Rajyakshma",
    "Prithvidhara",
    "Indra (Inner)",
    "Jaya",
    "Rudra",
    "Isha (Inner)",
]

# 32 Outer Deities (Paishacha Vithi / Parivara Devatas) — clockwise from NE
# Source: Matsya Purāṇa (Ch. 252-270), Kamakoti.org verified canonical list
OUTER_DEITIES_32 = [
    # NE to East (positions 1-8):
    "Shikhi (Isha)",
    "Parjanya",
    "Jayanta",
    "Mahendra (Indra)",
    "Surya",
    "Satya",
    "Bhrisha",
    "Antariksha (Akash)",
    # East to SE (positions 9-16):
    "Vayu",
    "Pusha",
    "Vitatha",
    "Brihatsakshatha",
    "Yama",
    "Gandharva",
    "Bhringiraja",
    "Mriga",
    # SE to SW (positions 17-24):
    "Pitrugana (Pitra)",
    "Dauvarika",
    "Sugreeva",
    "Pushpadanta",
    "Jalaadhusha (Varuna)",
    "Asura",
    "Shosha (Sesha)",
    "Papayakshma (Paapa)",
    # SW to NW (positions 25-32):
    "Roga",
    "Ahi (Naga)",
    "Mukhya",
    "Bhallata",
    "Soma (Kubera)",
    "Sarpa (Bhujanga)",
    "Aditi",
    "Diti",
]

# ==============================================================================
# SANKRANTI PHALA (MUHURTA CHINTAMANI)
# ==============================================================================
# ==============================================================================
# SANKRANTI PHALA (MUHURTA CHINTAMANI / DHARMASINDHU)
# Fully precise implementation reflecting Nakshatra, Karana, Tithi, and Vara logic.
# ==============================================================================

# 1. Names based on Weekday (Sun=0 to Sat=6)
SANKRANTI_NAMES_VARA = {
    0: {
        "name": "Ghora",
        "prediction": "Extremely harsh and severe. Unyielding leadership, strict and oppressive laws, potential droughts, and an overall difficult survival year for the common masses. Leaders exhibit a lack of empathy, focusing entirely on state power and militarization over public welfare.",
    },
    1: {
        "name": "Dhvankshi",
        "prediction": "A period marked by deception, shadows, and mental instability among the populace. Increased crime rates, widespread confusion regarding government policies, and potential scandals involving high-ranking officials. The public sphere is clouded by misinformation and lack of clarity.",
    },
    2: {
        "name": "Mahodari",
        "prediction": "Translates to 'large-bellied', symbolizing insatiable greed. This indicates rampant inflation, corporate hoarding of essential resources, and severe economic disparities. While billionaires and massive corporations prosper greatly, the working class struggles to meet daily nutritional and financial needs.",
    },
    3: {
        "name": "Manda",
        "prediction": "Signifies a highly sluggish, delayed, but ultimately stable period. Bureaucracy moves at a glacial pace, and economic growth is extremely slow. However, this slowness prevents major catastrophic collisions, requiring immense patience from the public. Long-term investments fare better than short-term trading.",
    },
    4: {
        "name": "Mandakini",
        "prediction": "Represents a soft, gentle, and steadily flowing energy similar to a calm, holy river. It brings a slow spreading of auspiciousness, spiritual awakening, and steady, sustainable economic growth. The period favors scholars, religious leaders, and those involved in traditional healing and education.",
    },
    5: {
        "name": "Mishra",
        "prediction": "A highly mixed and fluctuating bag of results. The year brings a blend of sudden economic windfalls and unexpected diplomatic crises. Weather patterns will be highly unpredictable, affecting agriculture. Geopolitically, there will be a heavy reliance on compromises and constantly shifting alliances.",
    },
    6: {
        "name": "Rakshasi",
        "prediction": "A fiercely demonic and destructive energy warning of intense, aggressive warfare and widespread cruelty. Warns of major geographical and political upheavals, violent border clashes, and a surge in dictatorial power grabs. It brings immense suffering to the masses and a complete breakdown of diplomatic relations.",
    },
}

# 2. Principal Vehicle (Vahana) based on KARANA (1 to 11 recurring sequence)
SANKRANTI_VEHICLE_KARANA = {
    "Bava": {
        "name": "Simha (Lion)",
        "prediction": "The lion embodies fierce, apex-predator royalty and absolute power. As a Sankranti vehicle, it strongly indicates that geopolitical leaders will roar with authority, displaying aggressive war-mongering tendencies and refusing to back down from border disputes. National defense budgets will skyrocket, and draconian laws may be enacted to maintain strict order. While the state appears unbreakably strong to external enemies, the internal populace may feel the heavy, uncompromising paw of their rulers.",
    },
    "Balava": {
        "name": "Vyaghra (Tiger)",
        "prediction": "The tiger symbolizes stealth, solitary power, and sudden, devastating strikes. In mundane astrology, this warns of unpredictable terrorist attacks, unannounced economic sanctions, and sudden diplomatic betrayals. The market forces become wild and untamed, with fierce competition leading to corporate takeovers. The political climate becomes highly volatile, where sudden actions replace planned, diplomatic discourse.",
    },
    "Kaulava": {
        "name": "Varaaha (Boar)",
        "prediction": "The boar represents the unearthing of deep-rooted issues and the aggressive pursuit of hidden wealth. It signifies a period of massive infrastructural digging, unearthing of historical scandals, and a heavy focus on mining and oil exploration. Agriculturally, root crops will see immense yields. However, it also indicates stubborn, head-down geopolitical standoffs where parties refuse to negotiate, much like a charging boar.",
    },
    "Taitila": {
        "name": "Gardabha (Donkey)",
        "prediction": "The donkey symbolizes extreme burden, slow movement, and a lack of refinement. When it is the Sankranti vehicle, it foreshadows an incredibly difficult year for the working class and daily wage laborers, who will bear the heavy brunt of economic downturns. Societal progress completely stalls, and there is a pervasive atmosphere of laziness and bureaucratic apathy among the ruling elite. It points towards a general economic slowdown and a lack of significant national achievements.",
    },
    "Gara": {
        "name": "Gaja (Elephant)",
        "prediction": "The elephant is the classic symbol of majestic royal procession, immense strength, and long-term memory. It acts as an incredibly auspicious sign for the nation, promising massive, though slow-moving, economic growth and unparalleled structural stability. It brings abundant, timely rainfall ensuring excellent agricultural harvests. Governance, guided by deep wisdom and long-term planning, leads to prosperity and satisfaction among the general public.",
    },
    "Vanija": {
        "name": "Vrisha (Bull)",
        "prediction": "The bull signifies raw agricultural power, fertility, and a stubborn adherence to traditional societal structures. It indicates a massive boom in the stock market (bullish trends) and substantial prosperity for the farming and dairy sectors. Politically, conservative and orthodox values will dominate the national narrative. The workforce becomes highly productive, driving steady, reliable GDP growth with a focus on tangible assets rather than speculative investments.",
    },
    "Vishti": {
        "name": "Ashwa (Horse)",
        "prediction": "The horse represents incredible speed, stamina, and swift transportation. As a vehicle, it dictates a year defined by very rapid technological advancements, booming aerospace industries, and high-speed infrastructural developments. Geopolitically, it warns of extremely swift military deployments and fast-paced, highly volatile trade negotiations. The pace of life accelerates dramatically, bringing prosperity but also high societal stress and burnout.",
    },
    "Shakuni": {
        "name": "Kaka (Crow)",
        "prediction": "The crow is a classic omen of scavenging, illness, and communication from the underworld. It is a highly inauspicious vehicle that warns of the widespread transmission of diseases, pestilence affecting crops, and public dissatisfaction. Political scavenging becomes the norm, with leaders capitalizing on tragedies. It indicates an atmosphere of paranoia, espionage, and the spread of dark, malicious rumors across the continent.",
    },
    "Chatushpada": {
        "name": "Vrisha (Bull)",
        "prediction": "The bull signifies raw agricultural power, fertility, and a stubborn adherence to traditional societal structures. It indicates a massive boom in the stock market (bullish trends) and substantial prosperity for the farming and dairy sectors. Politically, conservative and orthodox values will dominate the national narrative. The workforce becomes highly productive, driving steady, reliable GDP growth with a focus on tangible assets rather than speculative investments.",
    },
    "Naga": {
        "name": "Sarpa (Serpent)",
        "prediction": "The serpent points to hidden agendas, underground wealth, poison, and shedding of the old. It symbolizes a period rife with international espionage, state-sponsored assassinations, and secret diplomatic treaties. Economically, it can bring sudden discoveries of underground wealth like oil or rare earth minerals. However, it also warns of biological hazards, toxic leaks, and a general atmosphere of political deceit and betrayal.",
    },
    "Kintughna": {
        "name": "Ashwa (Horse)",
        "prediction": "The horse represents incredible speed, stamina, and swift transportation. As a vehicle, it dictates a year defined by very rapid technological advancements, booming aerospace industries, and high-speed infrastructural developments. Geopolitically, it warns of extremely swift military deployments and fast-paced, highly volatile trade negotiations. The pace of life accelerates dramatically, bringing prosperity but also high societal stress and burnout.",
    },
}

# 3. Clothes (Vastra) based on Day of Week ruling planet color
SANKRANTI_VASTRA_VARA = {
    0: {
        "name": "Rakta (Red)",
        "prediction": "Red symbolizes surging energy, celebration, but primarily intense passion and aggression. In mundane terms, a Red Vastra year warns of literal bloodshed, heightened military conflicts, surgical strikes, and a sharp spike in fatal accidents. Inflation rates will aggressively rise. Societally, it signifies a highly spiritual yet volatile period where the energy of the masses is easily ignited into protests or revolutions.",
    },
    1: {
        "name": "Shukla (White)",
        "prediction": "White strongly signifies peace, purity, and diplomatic resolutions. When Sankranti dons white, nations will actively pursue de-escalation of conflicts and sign historic peace treaties. Economically, it promises massive prosperity in the dairy, silver, and educational sectors. The general public mood leans towards spiritual balance, devotion, and a cooling of previously heated political rhetorics.",
    },
    2: {
        "name": "Rakta (Red)",
        "prediction": "Red symbolizes surging energy, celebration, but primarily intense passion and aggression. In mundane terms, a Red Vastra year warns of literal bloodshed, heightened military conflicts, surgical strikes, and a sharp spike in fatal accidents. Inflation rates will aggressively rise. Societally, it signifies a highly spiritual yet volatile period where the energy of the masses is easily ignited into protests or revolutions.",
    },
    3: {
        "name": "Pita/Harita (Yellow/Green)",
        "prediction": "A dual-colored attire representing both the Sun's bright warmth and the Earth's fertility. Yellow is considered extremely auspicious, symbolizing an abundant agricultural harvest, environmental focus, and a major revival of Dharmic and cultural traditions. It attracts the blessings of nature, resulting in overflowing granaries, highly positive economic indicators, and a general aura of natural abundance.",
    },
    4: {
        "name": "Pita (Yellow)",
        "prediction": "Pure yellow signifies the unbridled grace of Jupiter and the Sun. This is an incredibly auspicious period indicating a massive boom in gold, banking, and financial markets. It strongly favors scholars, universities, and religious institutions. The government will enact beneficial educational frameworks, and there will be an overarching atmosphere of societal contentment and intellectual growth.",
    },
    5: {
        "name": "Shukla/Chitra (White/Multicolor)",
        "prediction": "A dazzling, multicolored appearance focuses strongly on the arts, entertainment, luxury, and fashion industries. There will be a massive surge in female empowerment movements and leadership. Diplomatic relations will be handled with high elegance and cultural exchange. It indicates a wealthy society deeply immersed in artistic pursuit, glamorous events, and the acquisition of luxury goods.",
    },
    6: {
        "name": "Krishna (Black/Blue)",
        "prediction": "Black is a highly nuanced color in Sankranti lore. While traditionally warning of sorrow, disease, and the unearthing of dark political secrets, it also acts as a powerful shield that absorbs the harshness of the elements. It indicates a booming demand for deep-earth commodities like iron, coal, and oil. The period demands immense practicality, endurance, and grounding to survive cold, harsh economic realities.",
    },
}

# 4. Food (Bhakshana) based on Nakshatra Category
# 1=Fixed(Dhruva), 2=Soft(Mridu), 3=Swift(Kshipra), 4=Cruel(Ugra), 5=Movable(Chara), 6=Sharp(Tikshna), 7=Mixed(Mishra)
SANKRANTI_BHAKSHANA_NAK_CATEGORY = {
    1: {
        "name": "Apupa (Pua/Sweets)",
        "prediction": "Signifies a society indulging in extreme luxury, celebration, and culinary delights. Sugarcane and bakery industries will see unprecedented economic booms. The general populace will experience a joyous, stable period marked by continuous festivity, weddings, and high consumer spending on non-essential, comforting goods.",
    },
    2: {
        "name": "Paayasa (Kheer)",
        "prediction": "Represents the ultimate traditional offering of sweetness and dairy. It promises incredible abundance for dairy farmers and the widespread availability of pure nourishment. The healthcare sector shifts focus towards wellness, Ayurveda, and preventative healing. A societal sweetness prevails, smoothing over past political or communal frictions.",
    },
    3: {
        "name": "Dugdha (Milk)",
        "prediction": "Milk signifies raw, liquid vitality and foundation. A year of milk indicates major national programs aimed at child nourishment, maternal health, and rapid transportation of essential goods. While dairy prospers immensely, it also implies a society that needs nurturing and tender care from its leadership.",
    },
    4: {
        "name": "Dahi (Curd)",
        "prediction": "Curd symbolizes the fermentation, cooling, and solidifying of elements. It points to a necessary cooling off of previously red-hot international geopolitical tensions. While some domestic relationships or trade pacts may 'sour' slightly during the transition, the ultimate result is a satisfying stability and settling of the domestic economy.",
    },
    5: {
        "name": "Odana (Rice/Khichdi)",
        "prediction": "A mixed dish of rice and lentils highlights a survivalist yet nourishing period. The nation's primary focus will shift intensely toward agricultural output, food security, and combating seasonal viral shifts through traditional Ayurvedic healing. The government will likely prioritize staple grain production and distribution to ensure no citizen goes hungry.",
    },
    6: {
        "name": "Mamsa (Meat/Spicy)",
        "prediction": "A harsh, purely survival-driven indicator. It acts as a severe warning of potential famine conditions, severe droughts affecting crop yields, and possible loss of national livestock due to disease. The economy shifts to a stark, bare-minimum survival mode, and martial law or military rationing of resources is a distinct possibility.",
    },
    7: {
        "name": "Ghrita (Ghee)",
        "prediction": "Ghee is the fuel of sacred fires and supreme wealth. This points to a year of massive religious spending, the performance of enormous national Yagnas (rituals), and unbridled wealth accumulation at the very top of society. It also heralds a highly fertile period, both demographically and agriculturally, though it may trigger lipid-related health crises among the elite.",
    },
}

# 5. Caste (Varna/Jati) based on Navamsha Sign of the Moon (Nakshatra Pada)
# Water=Brahmin, Fire=Kshatriya, Earth=Vaishya, Air=Shudra
SANKRANTI_CASTE_NAVAMSHA = {
    "Water": {
        "name": "Brahmin",
        "prediction": "The ruling intellectual class—scientists, supreme court judges, religious leaders, and leading scholars—will completely dictate national policy. Laws passed this year will focus heavily on educational reform, ethical frameworks, and scientific research. However, it risks creating an overly theoretical governance that ignores practical implementation.",
    },
    "Fire": {
        "name": "Kshatriya",
        "prediction": "Military generals, defense contractors, and bold, aggressive political leaders will take absolute center stage. The nation's budget will heavily pivot towards defense, border security, and law enforcement. The executive branch will wield immense power, often choosing swift, forceful action over prolonged democratic debate.",
    },
    "Earth": {
        "name": "Vaishya",
        "prediction": "Corporate billionaires, stock market manipulators, merchant guilds, and central bankers are the true rulers of the year. Every major national decision will be weighed entirely on its GDP impact. Trade treaties dominate foreign policy. While this creates massive wealth generation, it completely subjugates environmental and labor concerns.",
    },
    "Air": {
        "name": "Shudra",
        "prediction": "The working class, labor unions, gig-economy workers, and the general foundational masses will rise to become the most impactful voice in the nation. Mass strikes, unionization efforts, and populist political movements will dictate the terms for the elites. It is a year of the common people demanding their rightful share of the nation's progress.",
    },
}

# 6. Posture (Avastha) based on Tithi Category
# As per texts, Rikta=Standing, Purna=Sitting.
SANKRANTI_AVASTHA_TITHI = {
    "Nanda": {
        "name": "Sitting (Upavishta)",
        "prediction": "A state of deliberation, consolidation of power, and stable, seated governance.",
    },
    "Bhadra": {
        "name": "Sitting (Upavishta)",
        "prediction": "Focus on public welfare, judicial stability, and seating new legislation.",
    },
    "Jaya": {
        "name": "Sitting (Upavishta)",
        "prediction": "Completion of major projects and a resting phase of satisfaction and review.",
    },
    "Rikta": {
        "name": "Standing (Urdhwa)",
        "prediction": "The ruling forces are hyper-alert, active, and ready for immediate action or confrontation.",
    },
    "Purna": {
        "name": "Sitting (Upavishta)",
        "prediction": "A state of fulfilled treasury, total consolidation, and deep economic stability.",
    },
}

# Minor Attributes mapped to Weekday (0:Sun to 6:Sat)
SANKRANTI_AYUDHA_VARA = {
    0: {
        "name": "Khadga (Sword)",
        "prediction": "Open combat, cutting of diplomatic ties, and decisive, sharp governmental actions.",
    },
    1: {
        "name": "Paasha (Noose)",
        "prediction": "Entrapment, secret arrests, political scandals, and economic strangulation/sanctions.",
    },
    2: {
        "name": "Shula (Spear)",
        "prediction": "Piercing pain, border skirmishes, and definitive strikes against enemies.",
    },
    3: {
        "name": "Gada (Club)",
        "prediction": "Stronger national defense, upholding honor against border conflicts, inflation in heavy machinery.",
    },
    4: {
        "name": "Dhanush (Bow)",
        "prediction": "Long-range planning, aerospace/missile defense focus, and achieving goals from a distance.",
    },
    5: {
        "name": "Vajra (Thunderbolt)",
        "prediction": "Sudden, shocking events, electrical/technological breakthroughs, and unpredictable weather.",
    },
    6: {
        "name": "Parigha (Iron Mace)",
        "prediction": "Blunt force trauma, destruction of property, crushing of rebellions, and harsh realities.",
    },
}

SANKRANTI_LEPANA_VARA = {
    0: {
        "name": "Raktachandana (Red Sandal)",
        "prediction": "Rising medical costs, intense passions, and high activity in defense sectors.",
    },
    1: {
        "name": "Kasturi (Musk)",
        "prediction": "A pervasive focus on luxury, arts, emotional ties, and sensual satisfaction.",
    },
    2: {
        "name": "Kunkuma (Saffron)",
        "prediction": "Rapid spread of orthodox religious sentiments and nationalistic fervor.",
    },
    3: {
        "name": "Gorochana (Yellow Pigment)",
        "prediction": "Creation of a protective aura, boom in Ayurvedic healing, and widespread auspicious events.",
    },
    4: {
        "name": "Chandana (Sandalwood)",
        "prediction": "A spread of peace, spiritual calm, and cooling appeasement policies to settle unrest.",
    },
    5: {
        "name": "Kasturi (Musk)",
        "prediction": "High society indulgence, growth in cosmetic industries, and pleasure-seeking trends.",
    },
    6: {
        "name": "Kajjala (Collyrium)",
        "prediction": "Spread of dark secrets, espionage, focus on the occult, and rise in pollution.",
    },
}

SANKRANTI_BHUSHANA_VARA = {
    0: {
        "name": "Manikya (Ruby)",
        "prediction": "Strong focus on restoring royal prestige and strengthening central government authority.",
    },
    1: {
        "name": "Mukta (Pearl)",
        "prediction": "Emphasis on water resources, mass emotional wellbeing, and soft foreign policy.",
    },
    2: {
        "name": "Pravala (Coral)",
        "prediction": "Surge in military expenditure, real estate deals, and heavy infrastructure development.",
    },
    3: {
        "name": "Marakata (Emerald)",
        "prediction": "Massive boom in financial markets, trade, journalism, and sweeping educational reforms.",
    },
    4: {
        "name": "Pushparaga (Topaz)",
        "prediction": "Expansion of religion and spirituality, banking sector prosperity, and demand for ethics.",
    },
    5: {
        "name": "Vajra (Diamond)",
        "prediction": "Boom in the luxury sector, entertainment, women's empowerment, and cinema industries.",
    },
    6: {
        "name": "Nila (Sapphire)",
        "prediction": "Focus on strict labor laws, mining, heavy industries, and highly structured progress.",
    },
}

SANKRANTI_PUSHPA_VARA = {
    0: {
        "name": "Padma (Lotus)",
        "prediction": "Symbolizes the rise of national glory, purity amidst geopolitical mud, and spiritual awakening.",
    },
    1: {
        "name": "Kumuda (White Lily)",
        "prediction": "Represents purity, lunar calm, and a period where night-time economies prosper.",
    },
    2: {
        "name": "Japa (Hibiscus)",
        "prediction": "Indicates the worshipping of fierce deities, aggressive nationalism, and forceful assertions.",
    },
    3: {
        "name": "Champaka (Champa)",
        "prediction": "Brings sweetness in diplomatic ties, focus on perfumery aesthetics, and joyful alliances.",
    },
    4: {
        "name": "Malti (Jasmine)",
        "prediction": "Highlights traditional celebrations, gentle economic progress, and a peaceful societal mood.",
    },
    5: {
        "name": "Mendhi",
        "prediction": "A surge in marriages, auspicious ceremonies, and a booming event-planning industry.",
    },
    6: {
        "name": "Neelkamal (Blue Lotus)",
        "prediction": "Focus turns to the occult, philosophical studies, and slow-blooming scientific results.",
    },
}

SANKRANTI_PATRA_VARA = {
    0: {
        "name": "Tamra (Copper)",
        "prediction": "Signifies a strict focus on public health, traditional medicine, and enduring foundational strength.",
    },
    1: {
        "name": "Rajata (Silver)",
        "prediction": "Indicates an increase in cash liquidity, dairy surplus, and general economic fairness.",
    },
    2: {
        "name": "Tamra (Copper)",
        "prediction": "Strict focus on public health, traditional medicine, and enduring foundational strength.",
    },
    3: {
        "name": "Kamsya (Bronze)",
        "prediction": "Represents middle-class stability, balanced economic growth, and practical utility.",
    },
    4: {
        "name": "Suvarna (Gold)",
        "prediction": "Extreme wealth accumulation at the top, high inflation for luxury goods, and an elite economy.",
    },
    5: {
        "name": "Rajata (Silver)",
        "prediction": "Increase in cash liquidity, dairy surplus, and general economic fairness.",
    },
    6: {
        "name": "Lauha (Iron/Earthen)",
        "prediction": "Focus shifts to heavy machinery, dealing with labor shortages, and surviving struggles.",
    },
}

SANKRANTI_PAANA_VARA = {
    0: {
        "name": "Jala (Water)",
        "prediction": "Focus on basic hydration, potential water scarcity issues or heavy floods depending on location.",
    },
    1: {
        "name": "Ikshurasa (Sugarcane Juice)",
        "prediction": "Sweetness in society, excellent agricultural yield of cash crops, and general satisfaction.",
    },
    2: {
        "name": "Madya (Wine/Liquor)",
        "prediction": "Rise in intoxication, moral decline, potential pharmaceutical growth but societal stress.",
    },
    3: {
        "name": "Dugdha (Milk)",
        "prediction": "Prosperity for dairy farmers, focus on children's health, and pure nourishment for the masses.",
    },
    4: {
        "name": "Madhu (Honey)",
        "prediction": "High medicinal focus, natural wealth, sweetness in diplomatic speech, and healing.",
    },
    5: {
        "name": "Takra (Buttermilk)",
        "prediction": "Cooling off of international tempers, agricultural satisfaction, and easy policies.",
    },
    6: {
        "name": "Taila (Oil)",
        "prediction": "Extremely high demand and prices for crude oil and edible oils. Potential international oil crises.",
    },
}

SANKRANTI_CHATRA_VARA = {
    0: {
        "name": "Tamra (Copper)",
        "prediction": "A protective shield of traditional medicine and aggressive law enforcement covering the state.",
    },
    1: {
        "name": "Mukti (Pearl)",
        "prediction": "Protection from oceanic storms and a general emotional safety net for the public.",
    },
    2: {
        "name": "Rakta (Red)",
        "prediction": "A shield of war-footing militarization, aggressive defensive postures, and martial law.",
    },
    3: {
        "name": "Suvarna (Gold)",
        "prediction": "The ruling class consolidates power and wealth, providing an elitist protective economic umbrella.",
    },
    4: {
        "name": "Pushpa (Floral)",
        "prediction": "Environmental protection policies and soft-power diplomacy act as the state's main defense.",
    },
    5: {
        "name": "Rajata (Silver)",
        "prediction": "Economic protectionism, focus on liquidity, and social welfare programs shielding the poor.",
    },
    6: {
        "name": "Krishna (Black)",
        "prediction": "Dark times requiring severe rationing, protection against famine, and a focus on bare survival.",
    },
}

SANKRANTI_GAMAN_VARA = {
    0: {
        "name": "East",
        "prediction": "Geopolitical shifts occur where the entity travels. The Eastern regions will face turmoil or sudden loss.",
    },
    1: {
        "name": "South-West",
        "prediction": "Turmoil or forced changes will impact the South-Western territories or borders.",
    },
    2: {
        "name": "South",
        "prediction": "Major destructive changes or upheavals will concentrate in the Southern hemisphere or states.",
    },
    3: {
        "name": "West",
        "prediction": "Geopolitical tension, struggles, and significant transformative pressure will fall upon Western nations.",
    },
    4: {
        "name": "North",
        "prediction": "Changes and potential turmoil will be focused on Northern border regions and geopolitical entities.",
    },
    5: {
        "name": "South-East",
        "prediction": "Focus of disruption and forced change shifts to South-Eastern nations and territories.",
    },
    6: {
        "name": "North-West",
        "prediction": "Heavy turmoil, border clashes, or political instability expected in the North-Western regions.",
    },
}

SANKRANTI_DRISHTI_VARA = {
    0: {
        "name": "North-West",
        "prediction": "The North-Western regions will experience relative peace, happiness, and targeted development.",
    },
    1: {
        "name": "North-East",
        "prediction": "The North-Eastern lands will see spiritual awakening and financial prosperity.",
    },
    2: {
        "name": "North",
        "prediction": "Northern border regions and states will experience a period of happiness, calm, and economic focus.",
    },
    3: {
        "name": "East",
        "prediction": "The Eastern nations and states will benefit from structural stability and economic treaties.",
    },
    4: {
        "name": "South",
        "prediction": "The Southern hemisphere and southern states will see increased focus and prosperity.",
    },
    5: {
        "name": "North-West",
        "prediction": "The North-Western areas will enjoy artistic and agricultural booming.",
    },
    6: {
        "name": "South-East",
        "prediction": "The South-Eastern regions will see heavy industrial and infrastructural investments.",
    },
}
