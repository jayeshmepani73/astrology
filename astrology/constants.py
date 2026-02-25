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

from .sahams import SAHAMS
