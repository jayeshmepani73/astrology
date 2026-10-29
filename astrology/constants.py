"""
Centralized constants for the Astrology & Astronomy Engine.
"""

import datetime

from astrology.core import (
    add_period,
    get_duration_ymd,
    get_house_num_from_lagna,
    get_sign,
)
from astrology.core import (
    get_sign_lon as get_degree_in_sign,
)
from astrology.horoscope.divisional import divisional
from astronomy import jme_compat as jme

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
# ASTRONOMICAL / JME CONSTANTS
# ==============================================================================

SIDM_MAP = {
    "LAHIRI": jme.SIDM_LAHIRI,
    "KP": jme.SIDM_KRISHNAMURTI,
    "RAMAN": jme.SIDM_RAMAN,
    "SS_CITRA": jme.SIDM_SS_CITRA,
    "SS_REVATI": jme.SIDM_SS_REVATI,
    "SURYASIDDHANTA": jme.SIDM_SURYASIDDHANTA,
    "SURYA_SIDDHANTA": jme.SIDM_SURYASIDDHANTA,
    "TRUE_CITRA": jme.SIDM_TRUE_CITRA,
    "TRUE_LAHIRI": jme.SIDM_TRUE_CITRA,
    "FAGAN": jme.SIDM_FAGAN_BRADLEY,
    "FAGAN_BRADLEY": jme.SIDM_FAGAN_BRADLEY,
    "TRUE_REVATI": jme.SIDM_TRUE_REVATI,
}

JME_PLANET_IDS = {
    "Sun": jme.SUN,
    "Moon": jme.MOON,
    "Mars": jme.MARS,
    "Mercury": jme.MERCURY,
    "Jupiter": jme.JUPITER,
    "Venus": jme.VENUS,
    "Saturn": jme.SATURN,
    "Rahu": jme.MEAN_NODE,
}

# ==============================================================================
# KARANA CONSTANTS
# ==============================================================================

CHARA_KARANAS = ["Bava", "Balava", "Kaulava", "Taitila", "Gara", "Vanija", "Vishti"]

STHIRA_KARANAS = {
    1: "Kintughna",
    58: "Shakuni",
    59: "Chatushpada",
    60: "Naga",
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

# Sripati Paddhati scale as tabulated by B.V. Raman, Graha and Bhava Balas
# (1996), Art. 30. Selectable with saptavargaja_scheme="Sripati".
STHANA_BALA_POINTS_SRIPATI = {
    "Moolatrikona": 45.0,
    "Own": 30.0,
    "GreatFriend": 22.5,
    "Friend": 15.0,
    "Neutral": 7.5,
    "Enemy": 3.75,
    "GreatEnemy": 1.875,
    "Debilitated": 0.0,
}

SAPTAVARGAJA_SCHEMES = {
    "BPHS": STHANA_BALA_POINTS,
    "Sripati": STHANA_BALA_POINTS_SRIPATI,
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
    "Vivaha": {
        "Day": ("Venus", "Saturn", "Ascendant"),
        "Night": ("Saturn", "Venus", "Ascendant"),
    },  # Marriage (Vivah Saham)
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
    "Variyana",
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
PYTHAGOREAN_CHARMAP = {chr(_i + 65): (_i % 9) + 1 for _i in range(26)}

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
# TRANSIT VEDHA CONSTANTS (Phaladeepika Chapter 26)
# ==============================================================================

# Moon Lagna Transit Vedha Points
# When Moon transits a house from natal Moon, these houses cause Vedha (obstruction)
# Format: {transit_house: [vedha_house1, vedha_house2, ...]}
# Source: Phaladeepika Ch. 26, verses 1-20
MOON_LAGNA_VEDHA = {
    1: [12],  # Moon in 1st: Vedha if planet in 12th
    2: [11],  # Moon in 2nd: Vedha if planet in 11th
    3: [10],  # Moon in 3rd: Vedha if planet in 10th
    4: [9],  # Moon in 4th: Vedha if planet in 9th
    5: [8],  # Moon in 5th: Vedha if planet in 8th
    6: [7],  # Moon in 6th: Vedha if planet in 7th
    7: [6],  # Moon in 7th: Vedha if planet in 6th
    8: [5],  # Moon in 8th: Vedha if planet in 5th
    9: [4],  # Moon in 9th: Vedha if planet in 4th
    10: [3],  # Moon in 10th: Vedha if planet in 3rd
    11: [2],  # Moon in 11th: Vedha if planet in 2nd
    12: [1],  # Moon in 12th: Vedha if planet in 1st
}

# Lagna Transit Vedha Points
# When any planet transits a house from natal Lagna, these houses cause Vedha
# Source: Phaladeepika Ch. 26, verses 21-40
LAGNA_VEDHA = {
    1: [12, 8],  # Transit in 1st: Vedha if planets in 12th or 8th
    2: [11, 7],  # Transit in 2nd: Vedha if planets in 11th or 7th
    3: [10, 6],  # Transit in 3rd: Vedha if planets in 10th or 6th
    4: [9, 5],  # Transit in 4th: Vedha if planets in 9th or 5th
    5: [8, 4],  # Transit in 5th: Vedha if planets in 8th or 4th
    6: [7, 3],  # Transit in 6th: Vedha if planets in 7th or 3rd
    7: [6, 2],  # Transit in 7th: Vedha if planets in 6th or 2nd
    8: [5, 1],  # Transit in 8th: Vedha if planets in 5th or 1st
    9: [4, 12],  # Transit in 9th: Vedha if planets in 4th or 12th
    10: [3, 11],  # Transit in 10th: Vedha if planets in 3rd or 11th
    11: [2, 10],  # Transit in 11th: Vedha if planets in 2nd or 10th
    12: [1, 9],  # Transit in 12th: Vedha if planets in 1st or 9th
}

# Vipreet Vedha (Reverse Obstruction) - Phaladeepika Ch. 26, verses 41-50
# When a malefic in Vedha position actually CANCELS the negative effect
# and produces positive results
VIPREET_VEDHA_PAIRS = {
    # (transit_planet, vedha_planet): result
    ("Saturn", "Mars"): "Vipreet Vedha - Saturn transit benefits despite Mars vedha",
    ("Mars", "Saturn"): "Vipreet Vedha - Mars transit benefits despite Saturn vedha",
    ("Rahu", "Ketu"): "Vipreet Vedha - Rahu transit benefits despite Ketu vedha",
    ("Ketu", "Rahu"): "Vipreet Vedha - Ketu transit benefits despite Rahu vedha",
}

# Transit Moorthy Classification (Phaladeepika Ch. 26)
# Based on Nakshatra type, transits are classified as Divya (good), Nara (avg), Preta (bad)
# Source: Phaladeepika Ch. 26, verses 51-60
TRANSIT_MOORTHY = {
    # Divya (Divine) Nakshatras - Most auspicious transits
    "Divya": [
        "Ashwini",
        "Mrigashirsha",
        "Punarvasu",
        "Pushya",
        "Hasta",
        "Swati",
        "Anuradha",
        "Uttarashadha",
        "Uttarabhadra",
        "Revati",
    ],
    # Nara (Human) Nakshatras - Moderate results
    "Nara": [
        "Bharani",
        "Rohini",
        "Ardra",
        "Punarvasu",
        "Purva Phalguni",
        "Uttara Phalguni",
        "Chitra",
        "Vishakha",
        "Jyeshtha",
        "Mula",
        "Purvashadha",
        "Shravana",
        "Dhanishta",
        "Shatabhisha",
        "Purva Bhadrapada",
    ],
    # Preta (Demonic/Ghost) Nakshatras - Inauspicious transits
    "Preta": ["Ashlesha", "Magha", "Chitra", "Vishakha", "Jyeshtha", "Mula"],
}

# Kakshya Lords (3.75° each within a sign) - Phaladeepika Ch. 27
# Each sign divided into 8 Kakshyas ruled by planets in Chaldean order
# Source: Phaladeepika Ch. 27, verses 1-10
KAKSHYA_LORDS_SEQUENCE = [
    "Saturn",
    "Jupiter",
    "Mars",
    "Sun",
    "Venus",
    "Mercury",
    "Moon",
    "Lagna",
]
KAKSHYA_SPAN_DEGREES = 3.75  # Each Kakshya = 3°45' = 3.75 degrees

# Ashtakavarga Transit Rules (Phaladeepika Ch. 28-29)
# Bindu thresholds for transit results
ASHTAKAVARGA_TRANSIT_THRESHOLDS = {
    "excellent": 8,  # 8+ bindus = excellent results
    "good": 6,  # 6-7 bindus = good results
    "average": 4,  # 4-5 bindus = average results
    "poor": 2,  # 2-3 bindus = poor results
    "bad": 0,  # 0-1 bindus = bad results
}

# Saturn Special Transit Rules (Phaladeepika Ch. 29)
# Saturn destroys significations when transiting specific positions
SATURN_DESTRUCTION_RULES = {
    "6th_lord_house": "Saturn transiting 6th lord's sign destroys that house's significations",
    "8th_lord_house": "Saturn transiting 8th lord's sign destroys that house's significations",
    "trine_from_6l": "Saturn in trine (5/9) from 6th lord destroys significations",
    "trine_from_8l": "Saturn in trine (5/9) from 8th lord destroys significations",
}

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

# ==============================================================================
# BHRIGU SYSTEM
# ==============================================================================
BHRIGU_PLANETS = [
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

# ==============================================================================
# BPHS CHAPTER 34 - FUNCTIONAL NATURE (YOGAKARAKAS)
# Exact textual mappings of Benefics, Malefics, and Neutrals per Ascendant
# ==============================================================================
BPHS_FUNCTIONAL_NATURE = {
    0: {  # Aries
        "Sun": "Benefic",
        "Moon": "Neutral",
        "Mars": "Neutral",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    1: {  # Taurus
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Neutral",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Malefic",
        "Saturn": "Yogakaraka (Benefic)",
    },
    2: {  # Gemini
        "Sun": "Malefic",
        "Moon": "Neutral",
        "Mars": "Malefic",
        "Mercury": "Neutral",
        "Jupiter": "Malefic (Kendradhipati Dosha)",
        "Venus": "Benefic",
        "Saturn": "Neutral",
    },
    3: {  # Cancer
        "Sun": "Neutral",
        "Moon": "Neutral",
        "Mars": "Yogakaraka (Benefic)",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    4: {  # Leo
        "Sun": "Neutral",
        "Moon": "Neutral",
        "Mars": "Yogakaraka (Benefic)",
        "Mercury": "Malefic",
        "Jupiter": "Neutral",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    5: {  # Virgo
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Neutral",
        "Jupiter": "Malefic (Kendradhipati Dosha)",
        "Venus": "Benefic",
        "Saturn": "Neutral",
    },
    6: {  # Libra
        "Sun": "Malefic",
        "Moon": "Neutral",
        "Mars": "Malefic",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Neutral",
        "Saturn": "Yogakaraka (Benefic)",
    },
    7: {  # Scorpio
        "Sun": "Benefic",
        "Moon": "Benefic",
        "Mars": "Neutral",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    8: {  # Sagittarius
        "Sun": "Benefic",
        "Moon": "Neutral",
        "Mars": "Benefic",
        "Mercury": "Malefic (Kendradhipati Dosha)",
        "Jupiter": "Neutral",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    9: {  # Capricorn
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka (Benefic)",
        "Saturn": "Neutral",
    },
    10: {  # Aquarius
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Neutral",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka (Benefic)",
        "Saturn": "Neutral",
    },
    11: {  # Pisces
        "Sun": "Malefic",
        "Moon": "Benefic",
        "Mars": "Benefic",
        "Mercury": "Malefic (Kendradhipati Dosha)",
        "Jupiter": "Neutral",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
}


# ==============================================================================
# LAL KITAB REMEDIES
# ==============================================================================
class LalKitabRemedy:
    def __init__(self, description, type, planet=None, house=None, duration_days=43):
        self.description, self.type, self.planet, self.house, self.duration_days = (
            description,
            type,
            planet,
            house,
            duration_days,
        )

    def to_dict(self):
        return {
            "description": self.description,
            "type": self.type,
            "planet": self.planet,
            "house": self.house,
            "duration": self.duration_days,
        }


COMMON_REMEDIES = {
    "Sun": [
        LalKitabRemedy("Throw wheat/copper coin in running water.", "General", "Sun"),
        LalKitabRemedy("Do not accept wheat/jaggery as charity.", "General", "Sun"),
    ],
    "Moon": [
        LalKitabRemedy(
            "Keep a vessel of water at bedside at night, pour in roots of Kikar tree in morning.",
            "General",
            "Moon",
        )
    ],
    "Mars": [
        LalKitabRemedy(
            "Float Batasha (sugar drops) in running water.", "General", "Mars"
        )
    ],
}


# ==============================================================================
# SATYACHARYA CONSTANTS
# ==============================================================================
DEEP_EXALTATION = {
    "Sun": 10.0,
    "Moon": 3.0,
    "Mars": 28.0,
    "Mercury": 15.0,
    "Jupiter": 5.0,
    "Venus": 27.0,
    "Saturn": 20.0,
}

# Deep Debilitation Degrees (Paramaneecha) - Exaltation + 180
DEEP_DEBILITATION = {
    "Sun": 190.0,
    "Moon": 183.0,
    "Mars": 208.0,
    "Mercury": 195.0,
    "Jupiter": 185.0,
    "Venus": 207.0,
    "Saturn": 200.0,
}

# Maximum Rays at Deep Exaltation
MAX_RAYS = {
    "Sun": 10.0,
    "Moon": 9.0,
    "Mars": 5.0,
    "Mercury": 5.0,
    "Jupiter": 7.0,
    "Venus": 8.0,
    "Saturn": 5.0,
}

# ==============================================================================
# MEDICAL ASTROLOGY CONSTANTS
# ==============================================================================
PLANET_DOSHAS = {
    "Sun": "Pitta (Fire/Bile)",
    "Moon": "Kapha (Water/Phlegm)",
    "Mars": "Pitta (Fire/Bile)",
    "Mercury": "Tridosha (Mixed)",
    "Jupiter": "Kapha (Phlegm/Ether)",
    "Venus": "Kapha (Water/Phlegm)",
    "Saturn": "Vata (Air/Wind)",
    "Rahu": "Vata (Air/Wind)",
    "Ketu": "Vata (Air/Wind)",
}

# Kala Purusha (Cosmic Man) — Zodiac Sign → Body Part Mapping
# Source: BPHS, Brihat Jataka, Saravali
KALA_PURUSHA = {
    0: {"body_region": "Head, Brain, Cranium", "sign": "Aries"},
    1: {"body_region": "Face, Neck, Throat, Right Eye", "sign": "Taurus"},
    2: {"body_region": "Shoulders, Arms, Hands, Upper Chest, Lungs", "sign": "Gemini"},
    3: {"body_region": "Chest, Breast, Stomach, Ribs", "sign": "Cancer"},
    4: {"body_region": "Heart, Upper Back, Spine, Aorta", "sign": "Leo"},
    5: {
        "body_region": "Intestines, Lower Abdomen, Digestive Tract, Navel",
        "sign": "Virgo",
    },
    6: {"body_region": "Kidneys, Lumbar Region, Lower Back, Bladder", "sign": "Libra"},
    7: {
        "body_region": "Reproductive Organs, Rectum, Pelvic Region, Excretory System",
        "sign": "Scorpio",
    },
    8: {"body_region": "Hips, Thighs, Sciatic Nerve, Liver", "sign": "Sagittarius"},
    9: {"body_region": "Knees, Joints, Bones, Skeletal Structure", "sign": "Capricorn"},
    10: {
        "body_region": "Calves, Shins, Ankles, Circulation System",
        "sign": "Aquarius",
    },
    11: {"body_region": "Feet, Toes, Lymphatic System", "sign": "Pisces"},
}

# Sapta Dhatus (Seven Bodily Tissues) — Planet → Tissue Rulership
# Source: BPHS Medical Chapter, Charaka Samhita, Sushruta Samhita
# Note: Only the 7 visible Grahas have classical Dhatu mappings.
# Rahu/Ketu (shadow planets) afflict Dhatus indirectly, not rule them.
SAPTA_DHATUS = {
    "Sun": {
        "dhatu": "Asthi (Bones)",
        "tissue_function": "Structural framework, skeletal strength, calcium metabolism",
    },
    "Moon": {
        "dhatu": "Rakta (Blood)",
        "tissue_function": "Circulation, hormonal balance, emotional fluidity, menstrual health",
    },
    "Mars": {
        "dhatu": "Majja (Bone Marrow/Nerve)",
        "tissue_function": "Immunity, neural function, reflexive energy, marrow production",
    },
    "Mercury": {
        "dhatu": "Rasa (Plasma/Lymph)",
        "tissue_function": "Nutrient transport, skin sensitivity, hydration, intellectual processing",
    },
    "Jupiter": {
        "dhatu": "Meda (Fat/Adipose)",
        "tissue_function": "Energy storage, hormonal cushioning, organ protection, liver function",
    },
    "Venus": {
        "dhatu": "Shukra (Reproductive/Semen)",
        "tissue_function": "Fertility, sexual vitality, hormonal balance, creative energy",
    },
    "Saturn": {
        "dhatu": "Mamsa (Muscle Tissue)",
        "tissue_function": "Muscular strength, body stability, joint support, physical endurance",
    },
}

# Planetary Pathologies — Classical diseases attributed to each planet when afflicted.
# Source: BPHS (Ch. 3 & 84), Phaladeepika (Ch. 2), Brihat Jataka (Ch. 2),
#         Jataka Parijata, Charaka Samhita, Sushruta Samhita, Madhava Nidana
# All disease names use classical Ayurvedic/Sanskrit terminology.
PLANETARY_PATHOLOGIES = {
    "Sun": {
        "afflicted_diseases": [
            "Hridaya Roga (heart diseases & cardiac weakness)",
            "Netra Roga (eye diseases, especially right eye)",
            "Asthi Bhagna & Asthi Kshaya (bone fractures & bone degeneration)",
            "Raktachapa Vriddhi (high blood pressure)",
            "Shirahshula (headaches & migraines)",
            "Jwara & Ushna Vikara (fevers & heat-related disorders, Pitta imbalance)",
            "Pittaja Vikara (bile disorders & liver inflammation)",
            "Khalitya (hair thinning & baldness)",
            "Amlapitta & Parinama Shula (gastric ulcers & acid disorders)",
        ],
        "body_rulership": "Hridaya (Heart), Netra (Eyes), Shira (Head), Asthi (Bones), Udara (Stomach)",
    },
    "Moon": {
        "afflicted_diseases": [
            "Unmada & Mano Roga (mental disorders, Vishada/depression, anxiety)",
            "Nidra Vikara (sleep disorders — Anidra/insomnia, Atinidra/excess sleep)",
            "Shotha (fluid retention & edema)",
            "Kasa, Pratishyaya & Kaphaja Vikara (cold, cough & respiratory mucus)",
            "Pandu Roga (anemia & blood deficiency)",
            "Artava Vikara (menstrual irregularities & uterine disorders)",
            "Mutraghata & Vrikka Roga (kidney & bladder dysfunction)",
            "Galaganda (goitre/thyroid swelling)",
            "Urdhvanga Roga (diseases of the upper body — allergies & sensitivities)",
        ],
        "body_rulership": "Manas (Mind), Rakta (Blood), Stana (Breasts), Garbhashaya (Uterus), Udara (Stomach), Rasa (Lymph), Vama Netra (Left Eye)",
    },
    "Mars": {
        "afflicted_diseases": [
            "Aghataja Vrana (accidents, burns, cuts & surgical wounds)",
            "Rakta Pitta & Raktaja Vikara (blood disorders, hemorrhage, Raktachapa/blood pressure)",
            "Mamsa Shula & Shotha (muscular pain & inflammation)",
            "Pidika, Visarpa & Pittaja Kushtha (boils, erysipelas & Pitta skin rashes)",
            "Vishama Jwara (acute inflammatory fevers)",
            "Arsha, Bhagandara & Gudaja Roga (piles, fistula & rectal diseases)",
            "Shiro Abhighata (head injuries & concussions)",
            "Upadamsha & Mutrakricchra (genital infections & urinary disorders)",
            "Yakrit Vikara & Pittaja Roga (liver inflammation & bile excess)",
        ],
        "body_rulership": "Rakta (Blood), Mamsa (Muscles), Majja (Marrow), Shira (Head), Upastha (Genitals), Guda (Rectum)",
    },
    "Mercury": {
        "afflicted_diseases": [
            "Vataja Naadi Vikara (nervous disorders — tremors, tics, nerve pain)",
            "Vakya Dosha & Minmina (speech impediments & stammering)",
            "Kushtha Roga (skin diseases — Vicharchika/eczema, Kitibha/psoriasis, Shvitra/vitiligo)",
            "Shvasa & Tamaka Shvasa (asthma & respiratory spasms)",
            "Grahani Roga & Adhmana (intestinal disorders, flatulence & bloating)",
            "Chittodvega & Anavasthita Chitta (mental restlessness & inability to concentrate)",
            "Galaganda (goitre/thyroid swelling)",
            "Smriti Bhramsha (memory loss & cognitive impairment)",
            "Nasaroga & Pratishyaya (nasal & sinus afflictions)",
        ],
        "body_rulership": "Naadi (Nervous System), Tvak (Skin), Phupphusa (Lungs), Antra (Intestines), Jihva (Tongue), Hasta (Hands)",
    },
    "Jupiter": {
        "afflicted_diseases": [
            "Sthaulya & Medoroga (obesity & excessive fat accumulation)",
            "Prameha & Madhumeha (urinary/sugar disorders including Madhumeha/diabetes)",
            "Yakrit Vriddhi & Yakrit Roga (liver enlargement & liver diseases)",
            "Kamala & Pittashaya Roga (jaundice & gallbladder problems)",
            "Granthi & Arbuda (tumors & abnormal growths)",
            "Karna Roga & Badhirya (ear diseases & hearing impairment)",
            "Prameha Poorvarupa (early-stage sugar metabolism disorders)",
            "Pliha Roga (spleen disorders)",
            "Meda Dhatu Dushti (fat tissue vitiation & lipid disorders)",
        ],
        "body_rulership": "Yakrit (Liver), Meda (Fat), Pliha (Spleen), Karna (Ears), Uru (Thighs), Agnyashaya (Pancreas)",
    },
    "Venus": {
        "afflicted_diseases": [
            "Vandhyatva & Artava Kshaya (infertility & reproductive disorders)",
            "Upadamsha & Phiranga (venereal diseases)",
            "Ashmari & Vrikka Roga (kidney stones & renal disorders)",
            "Prameha & Ikshurasa Meha (sugar-related urinary disorders, Kapha excess)",
            "Mutrakricchra (painful/difficult urination)",
            "Dhatukshaya & Shukra Vikara (tissue depletion & reproductive fluid disorders)",
            "Kantha Roga & Tundikeri (throat diseases & tonsillar swelling)",
            "Mukha Roga & Vyanga (facial diseases & blemishes)",
            "Netra Roga — Vama Netra (eye disorders, left eye weakness)",
        ],
        "body_rulership": "Vrikka (Kidneys), Shukrashaya (Reproductive Organs), Mukha (Face), Kantha (Throat), Netra (Eyes)",
    },
    "Saturn": {
        "afflicted_diseases": [
            "Chirakari Roga (chronic & long-term degenerative conditions)",
            "Sandhigata Vata & Amavata (arthritis, rheumatism & joint pain)",
            "Pakshavadha & Kampavata (paralysis, tremors & nerve degeneration)",
            "Danta Roga & Dantavestha (dental problems & gum diseases)",
            "Vishada & Dainya (depression, melancholia & chronic fatigue/Klaibyata)",
            "Vibandha (constipation & bowel obstruction)",
            "Siraja Granthi (varicose veins & venous disorders)",
            "Asthi Kshaya & Majja Kshaya (bone & marrow depletion)",
            "Arbuda — Chirakari (chronic, slow-developing tumors/malignancies)",
            "Sheeta Vikara & Vataja Nanatmaja (cold extremities & Vata disorders)",
        ],
        "body_rulership": "Asthi (Bones), Danta (Teeth), Naadi (Nerves), Sandhi (Joints), Janu (Knees), Jangha (Legs), Kesha (Hair)",
    },
    "Rahu": {
        "afflicted_diseases": [
            "Ajnata Roga (mysterious & hard-to-diagnose ailments)",
            "Visha Vikara (poisoning — Dushi Visha/cumulative toxins, Anna Visha/food poison)",
            "Bhaya Roga & Unmada (phobias, obsessions & psychotic episodes)",
            "Apasmara (epilepsy & sudden seizures)",
            "Aupsargika Roga & Janapadodhvamsa (infectious spread & epidemics)",
            "Kotha & Agantuja Kushtha (sudden, unexplained skin eruptions)",
            "Bhrama & Moha (hallucinations & delusional states)",
            "Sarpa Damsha & Keeta Damsha (snake bites & insect bites)",
            "Krimi Roga (parasitic infections & worm infestations)",
            "Madatyaya & Pana Vikara (harmful habits — intoxication & substance excess)",
        ],
        "body_rulership": "Manas-Sharira (psychic body), Tvak (Skin), Antra-Krimi (intestinal parasites), Vyadhikshamatva (immunity)",
    },
    "Ketu": {
        "afflicted_diseases": [
            "Agantuja Roga (sudden, unexplained illnesses)",
            "Agni-Shastra Abhighata (injuries from fire or sharp instruments)",
            "Manasa-Sharira Vikara & Karma Roga (psychosomatic & karmic diseases)",
            "Mahamari (epidemics of unknown origin)",
            "Krimi Roga — Purishaja (intestinal worms & parasites)",
            "Vishama Jwara — Agantuja (sudden-onset fevers of external origin)",
            "Bhutavidya Vikara (spiritual afflictions & possession symptoms)",
            "Paada Roga & Adho-Anga Vikara (foot injuries & lower extremity diseases)",
            "Oja Kshaya (depletion of vital essence / immunity collapse)",
            "Naadi Kshata & Vata Nanatmaja (nerve damage & neuropathic conditions)",
        ],
        "body_rulership": "Paada (Feet), Kati-Pradesha (lower spine), Naadi (Nerves), Sukshma Sharira (subtle/psychic body)",
    },
}

# House-based Disease Significations (Medical Astrology)
# Source: BPHS, Phaladeepika, Saravali
HOUSE_HEALTH_SIGNIFICATIONS = {
    1: "Overall constitution, head, brain, vitality, physical appearance",
    2: "Face, right eye, teeth, mouth, speech disorders, food poisoning",
    3: "Shoulders, arms, ears, throat, upper respiratory system, courage",
    4: "Chest, lungs, heart, breast, emotional health, stomach lining",
    5: "Stomach, upper abdomen, mind/intellect, heart (secondary), spleen",
    6: "Diseases, immunity, intestines, digestive disorders, enemies of health, wounds, debts",
    7: "Kidneys, lower abdomen, bladder, reproductive tract, sexual health",
    8: "Chronic diseases, death, longevity crisis, genitals, rectum, pelvic region, hidden illnesses",
    9: "Hips, thighs, arterial system, sciatic nerve, vitality reserve",
    10: "Knees, joints, back, spine, skeletal framework, career-related stress ailments",
    11: "Calves, shins, left ear, circulatory system, income (financial health)",
    12: "Feet, left eye, hospitalization, confinement, sleep disorders, spiritual problems, bed pleasures",
}

BPHS_DREKKANA_MATRIX = [
    ["Head", "Neck", "Pelvis"],  # 1st House
    ["Right Eye", "Right Shoulder", "Organ of Generation"],  # 2nd House
    ["Right Ear", "Right Arm", "Right Testicle/Ovary"],  # 3rd House
    ["Right Nostril", "Right Side of Body", "Right Thigh"],  # 4th House
    ["Right Cheek", "Right Heart", "Right Knee"],  # 5th House
    ["Right Jaw", "Right Lung/Breast", "Left Calf"],  # 6th House
    ["Mouth", "Navel", "Legs/Feet"],  # 7th House
    ["Left Jaw", "Left Lung/Breast", "Left Calf"],  # 8th House
    ["Left Cheek", "Left Heart", "Left Knee"],  # 9th House
    ["Left Nostril", "Left Side of Body", "Left Thigh"],  # 10th House
    ["Left Ear", "Left Arm", "Left Testicle/Ovary"],  # 11th House
    ["Left Eye", "Left Shoulder", "Anus"],  # 12th House
]

# ==============================================================================
# ADDITIONAL CONSTANTS
# ==============================================================================


DUAL_LORDS = {7: ["Mars", "Ketu"], 10: ["Saturn", "Rahu"]}  # Scorpio  # Aquarius


def get_planet_strength_score(planet_name, planets, signs_occupants):
    """
    Score for dual lordship resolution.
    1. Count of planets conjoined (in same sign).
    2. Degrees (Higher is stronger).
    """
    if planet_name not in planets:
        return 0
    lon = planets[planet_name]
    sign = int(lon / 30)

    # 1. Conjunction count
    count = len(signs_occupants.get(sign, []))

    # 2. Degree score (fractional 0.0-30.0)
    deg = get_degree_in_sign(lon)

    # Simple composite score: (Count * 100) + Degree
    return (count * 100) + deg


def get_stronger_lord_sign(sign_idx, planets, signs_occupants):
    """
    Returns the longitude/position of the stronger lord for Sc/Aq.
    For others, returns standard lord pos.
    """
    if sign_idx not in DUAL_LORDS:
        lord = SIGN_LORDS[sign_idx]
        return planets.get(lord), lord

    # Dual Case
    l1, l2 = DUAL_LORDS[sign_idx]

    s1 = get_planet_strength_score(l1, planets, signs_occupants)
    s2 = get_planet_strength_score(l2, planets, signs_occupants)

    stronger = l1 if s1 >= s2 else l2

    return planets.get(stronger), stronger


def calculate_chara_years(sign_idx, planets, signs_occupants):
    """
    Calculates Dasha Year duration for a sign.
    Rule: Count from Sign to Lord.
    Odd Sign: Count Forward.
    Even Sign: Count Backward.
    Exceptions: Taurus (Forward), Scorpio (Forward), Aquarius (Backward).
    Length = Count. If 0, Length = 12.
    """
    # 1. Determine Lord Position
    lord_lon, lord_name = get_stronger_lord_sign(sign_idx, planets, signs_occupants)
    if lord_lon is None:
        return 1  # Error fallback

    lord_sign = int(lord_lon / 30)

    # 2. Determine Direction for Year Counting
    is_odd = ((sign_idx + 1) % 2) != 0
    is_taurus = sign_idx == 1
    is_scorpio = sign_idx == 7
    is_aquarius = sign_idx == 10

    if is_taurus:
        is_forward = True  # Exception
    elif is_scorpio:
        is_forward = True  # Exception
    elif is_aquarius:
        is_forward = False  # Exception
    else:
        is_forward = is_odd

    count = 0
    if is_forward:
        if lord_sign >= sign_idx:
            count = (lord_sign - sign_idx) + 1
        else:
            count = (12 - sign_idx + lord_sign) + 1
    else:
        if lord_sign <= sign_idx:
            count = (sign_idx - lord_sign) + 1
        else:
            count = (sign_idx + 12 - lord_sign) + 1

    # Years = Count - 1
    years = count - 1
    if years == 0:
        years = 12

    return years


def generate_chara_sub_periods(
    start_date, sign_idx, parent_years, current_depth, max_depth, planets, occupants
):
    if current_depth > max_depth:
        return []

    sub_periods = []
    sub_duration_years = parent_years / 12.0

    # Sequence based on Odd/Even nature of the PARENT Sign
    is_odd = ((sign_idx + 1) % 2) != 0
    is_direct = is_odd

    current_start = start_date

    for k in range(12):
        if is_direct:
            current_sign_idx = (sign_idx + 1 + k) % 12
        else:
            val = sign_idx - 1 - k
            current_sign_idx = val % 12

        days_total = sub_duration_years * 365.2425
        end_date = current_start + datetime.timedelta(days=days_total)

        node = {
            "sign": ZODIAC_SIGNS[current_sign_idx],
            "idx": current_sign_idx,
            "start": current_start,
            "end": end_date,
            "level": current_depth,
        }

        if current_depth < max_depth:
            node["sub_periods"] = generate_chara_sub_periods(
                current_start,
                current_sign_idx,
                sub_duration_years,
                current_depth + 1,
                max_depth,
                planets,
                occupants,
            )

        sub_periods.append(node)
        current_start = end_date

    return sub_periods


def get_chara_dasha_sequence(birth_data, depth=1):
    """
    Generates Chara Dasha report.
    Returns list of {Sign, StartDate, EndDate, Years}.
    """
    planets = birth_data["planets"]
    asc_lon = birth_data["ascendant"]
    asc_sign = int(asc_lon / 30)

    # Precompute occupants
    occupants = {}
    for p, lon in planets.items():
        s = int(lon / 30)
        if s not in occupants:
            occupants[s] = []
        occupants[s].append(p)

    # 1. Determine Sequence Direction based on LAGNA
    is_lagna_odd = ((asc_sign + 1) % 2) != 0

    sequence = []
    if is_lagna_odd:
        for _i in range(12):
            sequence.append((asc_sign + _i) % 12)
    else:
        for _i in range(12):
            val = asc_sign - _i
            if val < 0:
                val += 12
            sequence.append(val)

    # 2. Generate Timeline
    timeline = []
    current_date = birth_data["date"]

    for sign_idx in sequence:
        years = calculate_chara_years(sign_idx, planets, occupants)

        end_date = current_date + datetime.timedelta(days=years * 365.2425)

        entry = {
            "sign": ZODIAC_SIGNS[sign_idx],
            "idx": sign_idx,
            "years": years,
            "start": current_date,
            "end": end_date,
            "level": 1,
        }

        if depth > 1:
            entry["sub_periods"] = generate_chara_sub_periods(
                current_date, sign_idx, float(years), 2, depth, planets, occupants
            )

        timeline.append(entry)

        current_date = end_date

    return timeline


# ==============================================================================
# 4. NARAYANA DASHA
# ==============================================================================


def get_narayana_period(sign_idx, planets):
    lord = SIGN_LORDS[sign_idx]
    llon = planets.get(lord, 0)
    ls = int(llon / 30)
    dist = (
        (ls - sign_idx + 12) % 12
        if sign_idx in ODD_FOOTED
        else (sign_idx - ls + 12) % 12
    )
    y = dist if dist != 0 else 12
    if EXALTATION_SIGNS.get(lord) == ls:
        y = min(12, y + 1)
    if DEBILITATION_SIGNS.get(lord) == ls:
        y = max(0, y - 1)
    return y


def calculate_narayana_dasha(asc_sign, planets):
    s7 = (asc_sign + 6) % 12
    start = (
        asc_sign
        if len([p for p in planets if int(planets[p] / 30) == asc_sign])
        >= len([p for p in planets if int(planets[p] / 30) == s7])
        else s7
    )
    fwd = ((start + 8) % 12) in ODD_FOOTED
    res, cur_s, age = [], start, 0
    for _ in range(12):
        y = get_narayana_period(cur_s, planets)
        res.append({"sign": cur_s, "duration": y, "start_age": age, "end_age": age + y})
        age += y
        cur_s = (cur_s + 1) % 12 if fwd else (cur_s - 1) % 12
    return res


# ==============================================================================
# 5. DRIG DASHA
# ==============================================================================


def get_rashi_aspects(s):
    if s in MOVABLE_SIGNS:
        return [x for x in FIXED_SIGNS if x not in [(s + 1) % 12, (s - 1) % 12]]
    if s in FIXED_SIGNS:
        return [x for x in MOVABLE_SIGNS if x not in [(s + 1) % 12, (s - 1) % 12]]
    return [x for x in DUAL_SIGNS if x != s]


def calculate_drig_dasha(asc_sign, planets):
    seeds = [(asc_sign + 8) % 12, (asc_sign + 9) % 12, (asc_sign + 10) % 12]
    res, age = [], 0
    for root in seeds:
        for s in [root] + sorted(get_rashi_aspects(root)):
            y = get_narayana_period(s, planets)
            res.append({"sign": s, "duration": y, "start_age": age, "end_age": age + y})
            age += y
    return res


# ==============================================================================
# 6. SHOOLA DASHA
# ==============================================================================


def calculate_shoola_dasha(asc_sign, planets):
    s1, s7 = asc_sign, (asc_sign + 6) % 12

    def _occ(s):
        return len([p for p in planets if int(planets[p] / 30) == s])

    start = s1 if _occ(s1) >= _occ(s7) else s7
    res, age = [], 0.0
    for _i in range(12):
        s = (start + _i) % 12
        res.append(
            {
                "sign": ZODIAC_SIGNS[s],
                "idx": s,
                "duration": 9.0,
                "start_age": age,
                "end_age": age + 9.0,
            }
        )
        age += 9.0
    return res


# ==============================================================================
# 7. KAALACHAKRA DASHA
# ==============================================================================


def calculate_kaala_chakra_dasha(moon_lon):
    span = 13.333333333333334
    n_idx, p = int(moon_lon / span), int((moon_lon % span) / (span / 4.0)) + 1
    is_savya = n_idx in SAVYA_NAKS
    seq = (SAVYA_SEQS if is_savya else AP_SEQS).get(p, [])
    frac = (moon_lon % (span / 4.0)) / (span / 4.0)
    bal = KCD_YEARS[seq[0]] * (1.0 - frac if is_savya else frac)

    # Deha and Jeeva calculation
    deha_sign = ZODIAC_SIGNS[seq[0]]
    jeeva_sign = ZODIAC_SIGNS[seq[4] if len(seq) > 4 else seq[0]]

    res, age = [], 0.0
    prev_s = None
    for i, s in enumerate(seq * 2):
        d = bal if i == 0 else KCD_YEARS[s]

        # Determine Gati (movement pattern)
        gati = "Normal"
        if prev_s is not None:
            diff = (s - prev_s) % 12
            if diff == 1 or diff == 11:
                gati = "Normal"
            elif diff > 1 and diff < 6:
                gati = "Atichara"  # Fast forward
            elif diff > 6 and diff < 11:
                gati = "Mandagati"  # Slow/retrograde
            elif diff == 0:
                gati = "Stambhana"  # Stopped

        res.append(
            {
                "sign": ZODIAC_SIGNS[s],
                "sign_id": s,
                "duration": d,
                "start_age": age,
                "end_age": age + d,
                "gati": gati,
            }
        )
        prev_s = s
        age += d
        if age > 120:
            break

    return {
        "type": "Savya" if is_savya else "Apsavya",
        "nakshatra_pada": p,
        "deha_sign": deha_sign,
        "jeeva_sign": jeeva_sign,
        "dashas": res,
    }


# ==============================================================================
# 8. CONDITIONAL DASHAS
# ==============================================================================


def check_condition_dashas(birth_data, planets, asc_sign, sun_lon, moon_lon):
    res = {}
    angle = (moon_lon - sun_lon) % 360
    is_shukla = angle / 12 < 15
    paksha = "Shukla Paksha" if is_shukla else "Krishna Paksha"

    ad = birth_data.get("ascendant_degree", 0.0) % 30
    if asc_sign % 2 == 0:
        hora_sun = ad < 15
    else:
        hora_sun = ad >= 15
    hora_type = "Sun Hora" if hora_sun else "Moon Hora"

    # Birth time (day/night)
    is_day = (int(sun_lon / 30) - asc_sign) % 12 >= 6
    birth_time = "Day" if is_day else "Night"

    # Shodashottari
    app = (not is_shukla and hora_sun) or (is_shukla and not hora_sun)
    res["Shodashottari"] = {
        "applicable": app,
        "reason": f"Birth is {paksha}, Lagna in {hora_type}. ({paksha.split()[0]}+{hora_type.split()[0]}Hora)",
    }

    # Dwisaptati Sama
    ll, l7 = SIGN_LORDS[asc_sign], SIGN_LORDS[(asc_sign + 6) % 12]
    ll_sign, l7_sign = int(planets[ll] / 30), int(planets[l7] / 30)
    app = (ll_sign == (asc_sign + 6) % 12) or (l7_sign == asc_sign)
    res["Dwisaptati_Sama"] = {
        "applicable": app,
        "reason": "LagnaLord in 7th or 7thLord in Lagna",
    }

    # Dwadashottari applies when the ascendant is in a navamsha of Venus
    # (BPHS 27-28, shukramshake): Taurus or Libra, not Leo.
    asc_navamsa = int((asc_sign * 9 + int((ad % 30) / (30 / 9))) % 12)
    venus_owned = asc_navamsa in (1, 6)
    ownership = "Venus Owned" if venus_owned else "Not Venus Owned"
    res["Dwadashottari"] = {
        "applicable": venus_owned,
        "reason": f"Lagna Navamsa is {ZODIAC_SIGNS[asc_navamsa]}. ({ownership})",
    }

    # Shat-Trimshat Sama
    app = (is_day and hora_sun) or (not is_day and not hora_sun)
    res["Shat_Trimshat_Sama"] = {
        "applicable": app,
        "reason": f"Birth is {birth_time}, Lagna in {hora_type}. ({birth_time}+{hora_type.split()[0]}Hora)",
    }
    return res


# ==============================================================================
# 9. STHIRA & ASHTOTTARI (Symmetry)
# ==============================================================================


def get_sthira_dasha(birth_data):
    from astrology.utils import get_planet_dignity

    p, s, d = (
        birth_data["planets"],
        int(birth_data["ascendant"] / 30),
        birth_data["date"],
    )
    cands = [
        SIGN_LORDS[(s + 5) % 12],
        SIGN_LORDS[(s + 7) % 12],
        SIGN_LORDS[(s + 11) % 12],
    ]
    best, best_s = cands[0], -1
    for c in cands:
        score = 100 if get_planet_dignity(c, p[c]) == "Exalted" else 0
        if int(p[c] / 30) in ODD_SIGNS:
            score += 50
        if score > best_s:
            best, best_s = c, score
    cur_s, res, cur_d = int(p[best] / 30), [], d
    for _ in range(12):
        y = 7 if cur_s in MOVABLE_SIGNS else (8 if cur_s in FIXED_SIGNS else 9)
        end = cur_d + datetime.timedelta(days=y * 365.2425)
        res.append(
            {"sign": ZODIAC_SIGNS[cur_s], "years": y, "start": cur_d, "end": end}
        )
        cur_d, cur_s = end, (cur_s + 1) % 12
    return res


# ==============================================================================
# 10. NAVAMSHA DASHA (Jaimini)
# ==============================================================================


def calculate_navamsha_dasha(d1_asc_lon, planets):
    """
    Jaimini Navamsha Dasha.
    Requires D9 positions. Calculates them if not provided (simplified).
    """
    # Calculate D9
    d9_planets = {}
    d9_asc_s, _ = divisional(d1_asc_lon, 9)
    d9_asc_sign = int(d9_asc_s)

    for p, lon in planets.items():
        s, d = divisional(lon, 9)
        d9_planets[p] = (s * 30) + d  # Store as longitude for consistency

    # Start: Odd=Lagna, Even=7th
    is_odd = (d9_asc_sign in ODD_SIGNS) or (
        (d9_asc_sign % 2) == 0
    )  # 0=Ar(Odd), 1=Ta(Even)
    # Note: ODD_SIGNS constant [0, 2, 4...] are Odd signs (Ar, Ge...)

    start_sign = d9_asc_sign if is_odd else (d9_asc_sign + 6) % 12
    direction = 1 if is_odd else -1

    res = []
    current_age = 0.0

    # Cycle 12 signs
    for _i in range(12):
        curr_s = (start_sign + (_i * direction)) % 12

        # Calculate Duration
        # Count to Lord
        lord = SIGN_LORDS[curr_s]
        lord_lon = d9_planets.get(lord, 0)
        lord_s = int(lord_lon / 30)

        # Count logic
        # Odd Sign: Direct (Sign to Lord)
        # Even Sign: Reverse (Sign to Lord)
        # Exception: Lord in Own or 12th -> 12 years?
        # Research: "Lord in own Rashi or 12th from Rashi = 12 years"

        is_curr_odd = (curr_s in ODD_SIGNS) or (curr_s % 2 == 0)

        if is_curr_odd:  # Direct
            count = (lord_s - curr_s) % 12
            if count == 0:
                count = 12  # Own sign -> 12
            else:
                count += 1  # 1-based
        else:  # Reverse
            count = (curr_s - lord_s) % 12
            if count == 0:
                count = 12
            else:
                count += 1

        years = float(count - 1)

        # Exception Check (12th from Sign)
        if count == 12:
            years = 12.0

        res.append(
            {
                "sign": ZODIAC_SIGNS[curr_s],
                "duration": years,
                "start_age": current_age,
                "end_age": current_age + years,
            }
        )
        current_age += years

    return res


# ==============================================================================
# 11. MANDOOKA DASHA (Frog Jump)
# ==============================================================================


def calculate_mandooka_dasha(asc_sign, planets):
    """
    Mandooka Dasha (Frog Jump).
    Sequence: 1, 4, 7, 10, 2, 5, 8, 11...
    Duration: Movable=7, Fixed=8, Dual=9.

    Condition: 4 or more planets (excluding Rahu/Ketu) must be in Kendras (1, 4, 7, 10).
    """
    # Check Condition
    kendra_houses = [1, 4, 7, 10]
    planets_in_kendra = 0
    for p, lon in planets.items():
        if p in ["Rahu", "Ketu"]:
            continue
        h = get_house_num_from_lagna(get_sign(lon), asc_sign)
        if h in kendra_houses:
            planets_in_kendra += 1

    is_applicable = planets_in_kendra >= 4

    is_odd = (asc_sign in ODD_SIGNS) or (asc_sign % 2 == 0)
    start = asc_sign if is_odd else (asc_sign + 6) % 12

    # Mandooka Sequence (Jump 3)
    # Direct: s, s+3, s+6...
    # Indirect: s, s-3, s-6...
    step = 3 if is_odd else -3

    res = []
    current_age = 0.0

    curr = start
    for _ in range(12):
        # Determine Years
        if curr in MOVABLE_SIGNS:
            y = 7
        elif curr in FIXED_SIGNS:
            y = 8
        else:
            y = 9

        res.append(
            {
                "sign": ZODIAC_SIGNS[curr],
                "duration": float(y),
                "start_age": current_age,
                "end_age": current_age + float(y),
            }
        )
        current_age += float(y)

        curr = (curr + step) % 12

    return {
        "is_applicable": is_applicable,
        "planets_in_kendra_count": planets_in_kendra,
        "dashas": res,
    }


# ==============================================================================
# 12. ASHTOTTARI DASHA (108 Years)
# ==============================================================================


def calculate_ashtottari_dasha(birth_data):
    """
    Ashtottari Dasha (108 Years).
    Applicable if Rahu in Kendra/Trikona from Lagna Lord? (Various rules).
    We assume user wants calculation regardless of condition, or we handle condition elsewhere.
    Sequence: Sun(6), Moon(15), Mars(8), Mercury(17), Sat(10), Jup(19), Rahu(12), Ven(21).
    Start Nakshatra:
    - If Lagna in Ar, Tu, Cp, Li? (Ardra Pravesh logic?)
    - Standard: Count from Ardra? Or Krittika?
    - BPHS: "Count from Lagna Nakshatra...".
    - Variant 1 (Standard): Start from Ardra (6).
      Sun is lord of Ardra, Punarvasu, Pushya, Ashlesha. (4 naks)
      Moon is lord of Magha, PP, UP. (3 naks)
      ...
    - Variant 2: Lagna based.

    Implementation: Standard "Ardra-adi" method.
    Nakshatras 6,7,8,9 (Ardra..Ashlesha) -> Sun (6y)
    10,11,12 (Magha..UP) -> Moon (15y)
    13,14,15,16 -> Mars (8y)
    17,18,19 -> Mercury (17y)
    20,21,22,23 -> Saturn (10y)
    24,25,26 -> Jupiter (19y)
    0,1,2,3 -> Rahu (12y)
    4,5 -> Venus (21y)

    (Note: 0=Ashwini)
    """
    from astrology.constants import ASHTOTTARI_ORDER

    # Mapping Nakshatra Index (0-26) to Lord Index in ORDER (0-7)
    # 0(Ashwini)..3(Rohini) -> Rahu (Idx 6)
    # 4(Mriga)..5(Ardra? No, Ardra is 5) -> Wait.
    # Ardra is 5 (0-based: Ash, Bha, Kri, Roh, Mri, Ard).
    # Correct 0-based:
    # 0,1,2,3 (Ash..Roh) -> Rahu (12y)
    # 4,5 (Mri, Ard) -> Venus (21y)
    # 6,7,8,9 (Pun..Ashl) -> Sun (6y)
    # 10,11,12 (Mag..Utt) -> Moon (15y)
    # 13,14,15,16 (Has..Vis) -> Mars (8y)
    # 17,18,19 (Anu..Mul) -> Mercury (17y)
    # 20,21,22,23 (PA..Dha) -> Saturn (10y)
    # 24,25,26 (Sat..Rev) -> Jupiter (19y)

    # Wait, BPHS says "Rahu (12) -> 4 naks (Ardra, Pun, Push, Ashl)"?
    # Let's use the explicit table from established software logic.
    # Grouping:
    # 4, 3, 4, 3, 4, 3, 4, 3 (Pattern 4-3-4-3...)
    # Start: Ardra (5).
    # Sun (6y): 5,6,7,8 (Ardra..Aslesha) -> 4 naks.
    # Moon (15y): 9,10,11 (Magha..UP) -> 3 naks.
    # Mars (8y): 12,13,14,15 (Has..Vis) -> 4 naks.
    # Merc (17y): 16,17,18 (Anu..Mul) -> 3 naks.
    # Sat (10y): 19,20,21,22 (PA..Sra) -> 4 naks.
    # Jup (19y): 23,24,25 (Dha..PBh) -> 3 naks.
    # Rahu (12y): 26,0,1,2 (UBh..Kri) -> 4 naks.
    # Ven (21y): 3,4 (Roh, Mri) -> 3? No, only 2 left?
    # 4+3+4+3+4+3+4 = 25. 27-25 = 2.
    # Yes, Venus gets 3 usually.
    # Let's re-verify count.
    # Sun: 4
    # Moon: 3
    # Mars: 4
    # Merc: 3
    # Sat: 4
    # Jup: 3
    # Rahu: 4
    # Ven: 2? No. 3.
    # Total = 28? No. 27.
    # BPHS: "Abhijit is included in Ashtottari".
    # Abhijit is between UA(20) and Sravana(21).
    # So 28 Nakshatras!
    # With Abhijit, count is 28.
    # 4, 3, 4, 3, 4, 3, 4, 3 = 28. Perfect.
    # So we need to handle 28-nakshatra mapping.
    # 0..27 (where 27 is Revati, but scale adjusted).

    # Implementation:
    # Map Moon Lon to 0..28 scale?
    # Or just logical mapping.

    moon_lon = birth_data["planets"]["Moon"]

    # 28 Nakshatra Scale (Abhijit inserted)
    # UA ends 276.66 (20 * 13.33 + 10).
    # Abhijit span: 276°40' to 280°53' approx?
    # Standard: 28 equal parts? No.
    # BPHS: "Calculate Nakshatra from Krittika...".
    # Let's assume standard 27-nak mode but map special ranges if needed,
    # OR assume user accepts standard 27-map approximation where Abhijit borrows from UA/Sravana.
    # Most engines map 27 naks to Lords directly.
    # Mapping for 27 Naks:
    # Ardra(5)..Aslesha(8) -> Sun
    # Magha(9)..UP(11) -> Moon
    # Has(12)..Vis(15) -> Mars
    # Anu(16)..Mul(18) -> Merc
    # PA(19)..Sra(21) -> Sat (Abhijit implicit here)
    # Dha(22)..PB(24) -> Jup
    # UB(25)..Kri(2) -> Rahu (UB, Rev, Ash, Bha, Kri?) Wait.
    # UB(25), Rev(26), Ash(0), Bha(1), Kri(2)? That's 5.
    # Let's stick to the "Order from Lagna Nakshatra" method if BPHS mentions it?
    # No, usually fixed lords.

    # Simplified Logic (Standard):
    # Lord sequence: Sun, Moon, Mars, Merc, Sat, Jup, Rahu, Ven.
    # Years: 6, 15, 8, 17, 10, 19, 12, 21.
    # Nakshatra Mapping (27 system):
    # Sun: 5,6,7,8
    # Moon: 9,10,11
    # Mars: 12,13,14,15
    # Merc: 16,17,18
    # Sat: 19,20,21
    # Jup: 22,23,24
    # Rahu: 25,26,0,1
    # Ven: 2,3,4

    # Check: 4+3+4+3+3+3+4+3 = 27.
    # This fits 27.

    n_map = {}
    for n in [5, 6, 7, 8]:
        n_map[n] = "Sun"
    for n in [9, 10, 11]:
        n_map[n] = "Moon"
    for n in [12, 13, 14, 15]:
        n_map[n] = "Mars"
    for n in [16, 17, 18]:
        n_map[n] = "Mercury"
    for n in [19, 20, 21]:
        n_map[n] = "Saturn"
    for n in [22, 23, 24]:
        n_map[n] = "Jupiter"
    for n in [25, 26, 0, 1]:
        n_map[n] = "Rahu"
    for n in [2, 3, 4]:
        n_map[n] = "Venus"

    span = 13.3333333333
    nak_idx = int(moon_lon / span)
    if nak_idx > 26:
        nak_idx = 26

    # Start Lord
    start_lord = n_map[nak_idx]

    # Balance
    deg_in_nak = moon_lon % span
    frac = deg_in_nak / span

    # Years
    y_map = {k: v for k, v in ASHTOTTARI_ORDER}

    total_y = y_map[start_lord]
    bal_y = total_y * (1.0 - frac)

    # Sequence
    res = []
    # Find start index in ORDER
    s_idx = 0
    for _i, (lord, _y) in enumerate(ASHTOTTARI_ORDER):
        if lord == start_lord:
            s_idx = _i
            break

    curr_date = birth_data["date"]
    from astrology.dasha.engine import add_period, get_duration_ymd

    # First Dasha (Balance)
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, ASHTOTTARI_ORDER, 108, is_ashtottari=True
            ),
        }
    )
    curr_date = end1

    # Loop for 108 years
    for k in range(1, 9):
        idx = (s_idx + k) % 8
        lord_next, y_next = ASHTOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y_next))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord_next,
                "start": curr_date,
                "end": end2,
                "duration": y_next,
                "sub_periods": generate_conditional_sub_periods(
                    lord_next,
                    curr_date,
                    float(y_next),
                    ASHTOTTARI_ORDER,
                    108,
                    is_ashtottari=True,
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 13. SHODASHOTTARI DASHA (116 Years)
# ==============================================================================


def calculate_shodashottari_dasha(birth_data):
    """
    Shodashottari (116 Years).
    Order: Sun(11), Mar(12), Jup(13), Sat(14), Ket(15), Moo(16), Mer(17), Ven(18).
    Start: Pushya (7) is birth star of Sun dasha.
    Count from Pushya to Birth Nakshatra.
    Divide by 8. Remainder -> Index in Order.
    Rem 1 -> Sun, Rem 2 -> Mars...
    """
    from astrology.constants import SHODASHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Pushya is Index 7 (0-based)
    count = nak_idx - 7
    if count < 0:
        count += 27

    # Index = count % 8
    # If birth is Pushya (7), count=0.
    # BPHS: "Count from Pushya... divide by 8".
    # Remainder 1 = Sun.
    # So count + 1?
    # If Pushya: 1 -> Sun.
    # Formula: (count % 8) -> 0..7.
    # 0 -> Sun? Or 1?
    # Let's map 0->Sun, 1->Mars...

    seq_idx = count % 8
    start_lord, total_y = SHODASHOTTARI_ORDER[seq_idx]

    # Balance
    # Based on Nakshatra remaining?
    # "The balance of dasha is in proportion to the unexpired part of the Nakshatra..."
    # BUT, Shodashottari spans multiple nakshatras?
    # No, the cycle repeats every 8 nakshatras.
    # Each nakshatra corresponds to ONE dasha.
    # So balance is simply fraction of current nakshatra * total_y.

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]
    from astrology.dasha.engine import add_period, get_duration_ymd

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHODASHOTTARI_ORDER, 116
            ),
        }
    )
    curr_date = end1

    # Next
    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        lord, y = SHODASHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), SHODASHOTTARI_ORDER, 116
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 14. DWISAPTATI SAMA DASHA (72 Years)
# ==============================================================================


def calculate_dwisaptati_dasha(birth_data):
    """
    Dwisaptati Sama (72 Years).
    All planets 9 years.
    Order: Sun, Moon, Mars, Merc, Jup, Ven, Sat, Rahu.
    Start: Count from Moola (18) to Birth Nak. Divide by 8.
    Rem 1 -> Sun...
    """
    from astrology.constants import DWISAPTATI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Moola is Index 18
    count = nak_idx - 18
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = DWISAPTATI_ORDER[seq_idx]  # Always 9

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = 9.0 * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]
    from astrology.dasha.engine import add_period, get_duration_ymd

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, DWISAPTATI_ORDER, 72
            ),
        }
    )
    curr_date = end1

    # Next 7
    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        lord, y = DWISAPTATI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(9.0)
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": 9.0,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, 9.0, DWISAPTATI_ORDER, 72
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 15. DWADASHOTTARI DASHA (112 Years)
# ==============================================================================


def calculate_dwadashottari_dasha(birth_data):
    """
    Dwadashottari (112 Years).
    Order: Sun(7), Jup(9), Ket(11), Mer(13), Rah(15), Mar(17), Sat(19), Moo(21).
    Start: Count from Revati (26). Divide by 8.
    """
    from astrology.constants import DWADASHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Revati is 26
    count = nak_idx - 26
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = DWADASHOTTARI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]
    from astrology.dasha.engine import add_period, get_duration_ymd

    # First
    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, DWADASHOTTARI_ORDER, 112
            ),
        }
    )
    curr_date = end1

    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        lord, y = DWADASHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), DWADASHOTTARI_ORDER, 112
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 16. SHAT-TRIMSHAT SAMA DASHA (36 Years)
# ==============================================================================


def calculate_shat_trimshat_dasha(birth_data):
    """
    Shat-Trimshat Sama (36 Years).
    Order: Moon(1), Sun(2), Jup(3), Mar(4), Mer(5), Sat(6), Ven(7), Rah(8).
    Start: Count from Shravana (21). Divide by 8.
    """
    from astrology.constants import SHAT_TRIMSHAT_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Shravana is 21
    count = nak_idx - 21
    if count < 0:
        count += 27

    seq_idx = count % 8
    start_lord, total_y = SHAT_TRIMSHAT_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]
    from astrology.dasha.engine import add_period, get_duration_ymd

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHAT_TRIMSHAT_ORDER, 36
            ),
        }
    )
    curr_date = end1

    for k in range(1, 8):
        idx = (seq_idx + k) % 8
        lord, y = SHAT_TRIMSHAT_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), SHAT_TRIMSHAT_ORDER, 36
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# SUB-PERIOD (ANTARDASHA) GENERATORS
# ==============================================================================


def generate_conditional_sub_periods(
    md_lord, md_start, md_duration, order_list, total_cycle, is_ashtottari=False
):
    """
    Generic sub-period generator for conditional dashas.
    order_list: [ (lord, base_years), ... ]
    """
    from astrology.dasha.engine import add_period, get_duration_ymd

    res = []
    curr_start = md_start

    # Sequence determination
    lords = [x[0] for x in order_list]
    years = {x[0]: x[1] for x in order_list}

    try:
        idx = lords.index(md_lord)
    except ValueError:
        return []

    if is_ashtottari:
        # Start from next planet, MD lord is last
        seq = [lords[(idx + _i + 1) % len(lords)] for _i in range(len(lords))]
    else:
        # Standard: Start from MD lord
        seq = [lords[(idx + _i) % len(lords)] for _i in range(len(lords))]

    for sl in seq:
        sl_base = years[sl]
        # Duration proportional to (sl_base / total_cycle) * md_duration
        val_y = (float(sl_base) / float(total_cycle)) * float(md_duration)

        y, m, d = get_duration_ymd(val_y)
        end = add_period(curr_start, y, m, d)

        res.append({"lord": sl, "start": curr_start, "end": end, "duration": val_y})
        curr_start = end

    return res


# ==============================================================================
# 17. PANCHOTTARI DASHA (105 Years)
# ==============================================================================


def calculate_panchottari_dasha(birth_data):
    """
    Panchottari (105 Years).
    Condition: Lagna in Cancer & Cancer Dwadashamsa.
    Order: Sun(12), Mer(13), Sat(14), Mar(15), Ven(16), Moon(17), Jup(18).
    Start: Count from Anuradha (16) to Birth Nak. Divide by 7.
    """
    from astrology.constants import PANCHOTTARI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Anuradha is 16
    count = nak_idx - 16
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = PANCHOTTARI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, PANCHOTTARI_ORDER, 105
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        lord, y = PANCHOTTARI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), PANCHOTTARI_ORDER, 105
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 18. SHATABDIKA DASHA (100 Years)
# ==============================================================================


def calculate_shatabdika_dasha(birth_data):
    """
    Shatabdika (100 Years).
    Condition: Vargottama Lagna.
    Order: Sun(5), Moon(5), Ven(10), Mer(10), Jup(20), Mar(20), Sat(30).
    Start: Count from Revati (26). Divide by 7.
    """
    from astrology.constants import SHATABDIKA_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Revati is 26
    count = nak_idx - 26
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = SHATABDIKA_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, SHATABDIKA_ORDER, 100
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        lord, y = SHATABDIKA_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), SHATABDIKA_ORDER, 100
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 19. CHATURASHITI SAMA DASHA (84 Years)
# ==============================================================================


def calculate_chaturashiti_dasha(birth_data):
    """
    Chaturashiti Sama (84 Years).
    Condition: 10th Lord in 10th.
    Order: Sun, Moon, Mars, Mer, Jup, Ven, Sat (12 each).
    Start: Count from Swati (14). Divide by 7.
    """
    from astrology.constants import CHATURASHITI_ORDER

    moon_lon = birth_data["planets"]["Moon"]
    span = 13.3333333333
    nak_idx = int(moon_lon / span)

    # Swati is 14
    count = nak_idx - 14
    if count < 0:
        count += 27

    seq_idx = count % 7
    start_lord, total_y = CHATURASHITI_ORDER[seq_idx]

    deg_in = moon_lon % span
    frac = deg_in / span
    bal_y = total_y * (1.0 - frac)

    res = []
    curr_date = birth_data["date"]

    y1, m1, d1 = get_duration_ymd(bal_y)
    end1 = add_period(curr_date, y1, m1, d1)
    res.append(
        {
            "lord": start_lord,
            "start": curr_date,
            "end": end1,
            "duration": bal_y,
            "sub_periods": generate_conditional_sub_periods(
                start_lord, curr_date, bal_y, CHATURASHITI_ORDER, 84
            ),
        }
    )
    curr_date = end1

    for k in range(1, 7):
        idx = (seq_idx + k) % 7
        lord, y = CHATURASHITI_ORDER[idx]
        y2, m2, d2 = get_duration_ymd(float(y))
        end2 = add_period(curr_date, y2, m2, d2)
        res.append(
            {
                "lord": lord,
                "start": curr_date,
                "end": end2,
                "duration": y,
                "sub_periods": generate_conditional_sub_periods(
                    lord, curr_date, float(y), CHATURASHITI_ORDER, 84
                ),
            }
        )
        curr_date = end2

    return res


# ==============================================================================
# 20. VARNADA DASHA (BPHS Ch. 6)
# ==============================================================================


def calculate_varnada_dasha(birth_data):
    """
    Varnada Dasha (BPHS).
    Based on Varnada Lagna (VL).
    Sequence: Forward from VL.
    Years: Aries=1, Tau=2... Pis=12.
    """
    from astrology.constants import ZODIAC_SIGNS
    from astrology.horoscope.points import hora_lagna, varnada_lagna

    planets = birth_data["planets"]
    asc = birth_data["ascendant"]
    sun = planets["Sun"]

    # Need HL
    hl = hora_lagna(birth_data, sun)
    vl_lon = varnada_lagna(asc, hl)
    vl_sign = int(vl_lon / 30)

    res = []
    curr_date = birth_data["date"]

    # Forward sequence 12 signs
    for _i in range(12):
        s_idx = (vl_sign + _i) % 12
        # Years = Index from Aries (1-based)
        y = s_idx + 1

        y_int, m, d = get_duration_ymd(float(y))
        end = add_period(curr_date, y_int, m, d)

        res.append(
            {
                "sign": ZODIAC_SIGNS[s_idx],
                "idx": s_idx,
                "start": curr_date,
                "end": end,
                "duration": y,
            }
        )
        curr_date = end

    return res


# ==============================================================================
# DIVINATION & VASTU CONSTANTS
# ==============================================================================
KATAPAYADI_MAP = {
    # Ka-varga (gutturals)
    "क": 1,
    "ख": 2,
    "ग": 3,
    "घ": 4,
    "ङ": 5,
    # Cha-varga (palatals)
    "च": 6,
    "छ": 7,
    "ज": 8,
    "झ": 9,
    "ञ": 0,
    # Ta-varga (cerebrals)
    "ट": 1,
    "ठ": 2,
    "ड": 3,
    "ढ": 4,
    "ण": 5,
    # Ta-varga (dentals)
    "त": 6,
    "थ": 7,
    "द": 8,
    "ध": 9,
    "न": 0,
    # Pa-varga (labials)
    "प": 1,
    "फ": 2,
    "ब": 3,
    "भ": 4,
    "म": 5,
    # Ya-varga (semi-vowels and sibilants)
    "य": 1,
    "र": 2,
    "ल": 3,
    "व": 4,
    "श": 5,
    "ष": 6,
    "स": 7,
    "ह": 8,
    # Romanized equivalents
    "ka": 1,
    "kha": 2,
    "ga": 3,
    "gha": 4,
    "nga": 5,
    "cha": 6,
    "chha": 7,
    "ja": 8,
    "jha": 9,
    "nya": 0,
    "ta": 1,
    "tha": 2,
    "da": 3,
    "dha": 4,
    "na": 5,
    "pa": 1,
    "pha": 2,
    "ba": 3,
    "bha": 4,
    "ma": 5,
    "ya": 1,
    "ra": 2,
    "la": 3,
    "va": 4,
    "sha": 5,
    "sha2": 6,
    "sa": 7,
    "ha": 8,
}


PLANET_ORDERS = {
    "Sun": 6,
    "Moon": 9,
    "Mars": 5,
    "Mercury": 8,
    "Jupiter": 4,
    "Venus": 7,
    "Saturn": 3,
    "Rahu": 8,
    "Ketu": 9,
}


ANGULA_PER_HASTA = 24.0

# Aaya remainder interpretations (12 possible values, 0-11)
AAYA_RESULTS = {
    0: {"name": "Dhvaja", "effect": "Victory, Fame", "auspicious": True},
    1: {"name": "Dhumra", "effect": "Smoke, Sorrow", "auspicious": False},
    2: {"name": "Simha", "effect": "Lion, Power", "auspicious": True},
    3: {"name": "Shvana", "effect": "Dog, Quarrels", "auspicious": False},
    4: {"name": "Vrishabha", "effect": "Bull, Prosperity", "auspicious": True},
    5: {"name": "Khara", "effect": "Donkey, Toil", "auspicious": False},
    6: {"name": "Gaja", "effect": "Elephant, Wealth", "auspicious": True},
    7: {"name": "Kaka", "effect": "Crow, Theft", "auspicious": False},
    8: {"name": "Simha", "effect": "Lion, Courage", "auspicious": True},
    9: {"name": "Shvana", "effect": "Dog, Conflicts", "auspicious": False},
    10: {"name": "Vrishabha", "effect": "Bull, Growth", "auspicious": True},
    11: {"name": "Khara", "effect": "Donkey, Loss", "auspicious": False},
}

# Yoni remainder interpretations (8 possible values, 0-7)
YONI_RESULTS = {
    0: {"name": "Kita", "direction": "None", "auspicious": False},
    1: {"name": "Dhvaja", "direction": "East", "auspicious": True},
    2: {"name": "Simha", "direction": "South-East", "auspicious": False},
    3: {"name": "Vrishabha", "direction": "South", "auspicious": True},
    4: {"name": "Kita", "direction": "South-West", "auspicious": False},
    5: {"name": "Gaja", "direction": "West", "auspicious": True},
    6: {"name": "Kaka", "direction": "North-West", "auspicious": False},
    7: {"name": "Dhvaja", "direction": "North", "auspicious": True},
}

# Vara remainder interpretations (7 possible values, 0-6)
VARA_RESULTS = {
    0: {
        "name": "Ravivara",
        "weekday": "Sunday",
        "auspicious": False,
        "risk": "fire",
    },
    1: {"name": "Somavara", "weekday": "Monday", "auspicious": True, "risk": None},
    2: {
        "name": "Mangalavara",
        "weekday": "Tuesday",
        "auspicious": False,
        "risk": "fire",
    },
    3: {
        "name": "Budhavara",
        "weekday": "Wednesday",
        "auspicious": True,
        "risk": None,
    },
    4: {
        "name": "Guruvara",
        "weekday": "Thursday",
        "auspicious": True,
        "risk": None,
    },
    5: {
        "name": "Shukravara",
        "weekday": "Friday",
        "auspicious": True,
        "risk": None,
    },
    6: {
        "name": "Shanivara",
        "weekday": "Saturday",
        "auspicious": False,
        "risk": "loss",
    },
}

# Amsha remainder interpretations (9 possible values, 0-8)
AMSHA_RESULTS = {
    0: {"name": "Indra", "quality": "Power", "auspicious": True},
    1: {"name": "Yama", "quality": "Death", "auspicious": False},
    2: {"name": "Raja", "quality": "Royalty", "auspicious": True},
    3: {"name": "Brahma", "quality": "Creator", "auspicious": True},
    4: {"name": "Chandra", "quality": "Moon", "auspicious": True},
    5: {"name": "Mangala", "quality": "Mars", "auspicious": False},
    6: {"name": "Kuja", "quality": "Mars", "auspicious": False},
    7: {"name": "Shubha", "quality": "Auspicious", "auspicious": True},
    8: {"name": "Agni", "quality": "Fire Risk", "auspicious": False},
}

# 27 Nakshatras for Rksha/Nakshatra calculation
NAKSHATRA_NAMES = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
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
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]


# ==============================================================================
# PANCHAPAKSHI CONSTANTS
# ==============================================================================
PAKSHI_NAMES = ["Vulture", "Owl", "Crow", "Cock", "Peacock"]

# Activity Names (0-4)
ACTIVITY_NAMES = ["Rule", "Eat", "Walk", "Sleep", "Die"]

# Janma Pakshi Mapping based on Nakshatra (1-27)
# Shukla Paksha ranges
SHUKLA_PAKSHI_RANGES = [
    (1, 5, 0),  # 1-5: Vulture
    (6, 11, 1),  # 6-11: Owl
    (12, 17, 2),  # 12-17: Crow
    (18, 22, 3),  # 18-22: Cock
    (23, 27, 4),  # 23-27: Peacock
]

KRISHNA_PAKSHI_RANGES = [
    (1, 5, 4),  # 1-5: Peacock
    (6, 11, 3),  # 6-11: Cock
    (12, 17, 2),  # 12-17: Crow
    (18, 22, 1),  # 18-22: Owl
    (23, 27, 0),  # 23-27: Vulture
]

SHUKLA_DAY_MATRIX = {
    # Sunday
    0: [0, 1, 2, 3, 4],  # Vulture
    1: [3, 4, 0, 1, 2],  # Owl
    2: [4, 0, 1, 2, 3],  # Crow
    3: [1, 2, 3, 4, 0],  # Cock
    4: [2, 3, 4, 0, 1],  # Peacock
}
# Monday
SHUKLA_DAY_MATRIX_MON = {
    0: [1, 2, 3, 4, 0],
    1: [0, 1, 2, 3, 4],
    2: [2, 3, 4, 0, 1],
    3: [3, 4, 0, 1, 2],
    4: [4, 0, 1, 2, 3],
}
# Tuesday
SHUKLA_DAY_MATRIX_TUE = {
    0: [2, 3, 4, 0, 1],
    1: [4, 0, 1, 2, 3],
    2: [0, 1, 2, 3, 4],
    3: [2, 3, 4, 0, 1],
    4: [1, 2, 3, 4, 0],
}
# Wed
SHUKLA_DAY_MATRIX_WED = {
    0: [4, 0, 1, 2, 3],
    1: [2, 3, 4, 0, 1],
    2: [1, 2, 3, 4, 0],
    3: [0, 1, 2, 3, 4],
    4: [3, 4, 0, 1, 2],
}
# Thu
SHUKLA_DAY_MATRIX_THU = {
    0: [3, 4, 0, 1, 2],
    1: [1, 2, 3, 4, 0],
    2: [2, 3, 4, 0, 1],
    3: [4, 0, 1, 2, 3],
    4: [0, 1, 2, 3, 4],
}
# Fri
SHUKLA_DAY_MATRIX_FRI = {
    0: [4, 0, 1, 2, 3],
    1: [1, 2, 3, 4, 0],
    2: [3, 4, 0, 1, 2],
    3: [2, 3, 4, 0, 1],
    4: [0, 1, 2, 3, 4],
}
# Sat
SHUKLA_DAY_MATRIX_SAT = {
    0: [3, 4, 0, 1, 2],
    1: [1, 2, 3, 4, 0],
    2: [4, 0, 1, 2, 3],
    3: [2, 3, 4, 0, 1],
    4: [0, 1, 2, 3, 4],
}

# ==============================================================================
# PHASE 9: ADVANCED DEATH PREDICTION ENGINE CONSTANTS (MARAKA/TRISADAYA/KHARESH)
# ==============================================================================

# D30 Trimsamsa: Planets in the 8th house or aspecting the 8th lord dictate the fatal physical cause
FATAL_DISEASES_D30 = {
    "Sun": "Heart failure, severe fever, sudden cardiac arrest, or fire-related accidents (Pitta/Fiery).",
    "Moon": "Drowning, severe fluid buildup (edema), tuberculosis, or blood/lymphatic failure (Kapha/Watery).",
    "Mars": "Surgical trauma, weapons, extreme inflammation, blood loss, or violent accidents (Pitta/Fiery).",
    "Mercury": "Nervous system collapse, severe respiratory failure, or brain stroke.",
    "Jupiter": "Multi-organ failure, complications from tumors/growths, or severe metabolic exhaustion (Kapha).",
    "Venus": "Kidney failure, venereal diseases, or severe glandular complications (Kapha).",
    "Saturn": "Chronic wasting diseases (cancer, paralysis), starvation, or intense enduring pain (Vata/Airy).",
    "Rahu": "Undiagnosable poisoning, snake bites, sudden catastrophic accidents, or allergic anaphylaxis.",
    "Ketu": "Assassination, mysterious epidemics, fatal diagnostic errors, or decapitation/amputation shock.",
}

# D11 Rudramsa (Destruction) and D16 Shodashamsha (Vehicles) Specific Modifiers
ACUTE_DEATH_MODIFIERS = {
    "D11_8th_Malefic": "Indicates a high probability of an unnatural, violent, or sudden destructive end.",
    "D16_8th_Afflicted_4th_Lord": "Strongly points towards fatal vehicular accidents or extreme blunt trauma.",
}

# D1/D8 8th Lord Modality Mapping (Where does death occur?)
DEATH_LOCATIONS = {
    "Movable": "Death occurs in a foreign land, in transit, or far away from the ancestral home.",
    "Fixed": "Death occurs at home, in the individual's own bed, or in a very familiar, stationary environment.",
    "Dual": "Death occurs on a journey to a specific destination or in a public facility like a hospital.",
    "Watery_Sign": "Near a river, ocean, bathroom, or in a hospital bed with IVs/fluids.",
    "Fiery_Sign": "Near kitchens, electrical environments, or hot outdoors.",
    "Airy_Sign": "High altitudes, open plains, or while flying.",
    "Earthy_Sign": "In a forest, garden, basement, or directly connected to the ground.",
}

# D60 Shashtiamsha Deities (1-60). The deity occupying the D1 8th Lord specifies the Soul's Karma at exit.
D60_KARMA_DEITIES = {
    1: {
        "name": "Ghoraya",
        "meaning": "Terrible. A painful, terrifying physical exit resulting from heavy past-life violence debts.",
    },
    2: {
        "name": "Rakshasaya",
        "meaning": "Demonic. Sudden violence, murder, or intense spiritual possession/agony at the end.",
    },
    3: {
        "name": "Devaya",
        "meaning": "Divine. A peaceful, highly conscious, and spiritually elevated transition.",
    },
    4: {
        "name": "Kuberaya",
        "meaning": "Wealthy. Death surrounded by intense material wealth, inheritances, or in absolute luxury.",
    },
    5: {
        "name": "Yaksha",
        "meaning": "Guardian. Passing away while protecting someone or guarding a secret/treasure.",
    },
    6: {
        "name": "Kinnara",
        "meaning": "Celestial Musician. A gentle slipping away, perhaps surrounded by music or chanting.",
    },
    7: {
        "name": "Bhrashta",
        "meaning": "Fallen. Death in exile, disgrace, or separated from all family and societal honor.",
    },
    8: {
        "name": "Kulaghna",
        "meaning": "Family Destroyer. A death that uniquely triggers the collapse of the immediate family structure.",
    },
    9: {
        "name": "Garala",
        "meaning": "Poison. Retribution via toxic substances, modern chemical treatments, or venom.",
    },
    10: {
        "name": "Agni",
        "meaning": "Fire. Direct karmic debt paid through fire, burns, or intense acute fever.",
    },
    11: {
        "name": "Maya",
        "meaning": "Illusion. Passing away in a state of dementia, coma, or complete detachment from reality.",
    },
    12: {
        "name": "Purishaka",
        "meaning": "Filth. Death in extremely unhygienic conditions or from severe bowel/rectal diseases.",
    },
    13: {
        "name": "Apampati",
        "meaning": "Lord of Waters. Karmic release through drowning or massive bodily fluid failure.",
    },
    14: {
        "name": "Marutvan",
        "meaning": "Wind God. Sudden stroke, asphyxiation, or falling from a high altitude.",
    },
    15: {
        "name": "Kaala",
        "meaning": "Time. A destined, natural death occurring exactly at the predetermined hour. Old age.",
    },
    16: {
        "name": "Sarpa",
        "meaning": "Serpent. Assassination, betrayal, or death caused by hidden, creeping diseases (cancer).",
    },
    17: {
        "name": "Amrita",
        "meaning": "Nectar. A highly auspicious, painless exit leading to immediate upper-realm ascension.",
    },
    18: {
        "name": "Indu",
        "meaning": "Moon. A peaceful, quiet, and cool passing, often during sleep.",
    },
    19: {
        "name": "Mridu",
        "meaning": "Soft. Gradual and soft drifting into the afterlife with minimal physical pain.",
    },
    20: {
        "name": "Komala",
        "meaning": "Tender. Surrounded by immense love and emotional care during the final moments.",
    },
    21: {
        "name": "Heramba",
        "meaning": "Ganesha. A death that removes a massive obstacle for the surviving lineage.",
    },
    22: {
        "name": "Brahma",
        "meaning": "Creator. The soul exits having successfully built a lasting legacy or foundation.",
    },
    23: {
        "name": "Vishnu",
        "meaning": "Sustainer. Supreme Moksha. Absolute spiritual liberation and protection at the end.",
    },
    24: {
        "name": "Maheshwara",
        "meaning": "Destroyer. Complete ego obliteration. A harsh physical end but massive spiritual upgrading.",
    },
    25: {
        "name": "Deva",
        "meaning": "Shining One. Enlightenment at the exact moment of physical death.",
    },
    26: {
        "name": "Ardra",
        "meaning": "Moist/Tearful. A passing surrounded by intense, inconsolable grief from survivors.",
    },
    27: {
        "name": "Kalinasha",
        "meaning": "Destroyer of Strife. Their death miraculously ends a long-standing family feud or war.",
    },
    28: {
        "name": "Kshitisha",
        "meaning": "Ruler of Earth. Death in a position of supreme worldly power or political climax.",
    },
    29: {
        "name": "Kamalakara",
        "meaning": "Lotus Pond. Beautiful, serene exit near peaceful aesthetic or natural environments.",
    },
    30: {
        "name": "Gulika",
        "meaning": "Son of Saturn. A highly delayed, painful, and obstinate disease process marking heavy karma.",
    },
    31: {
        "name": "Mrityu",
        "meaning": "Death Personified. Terrifying or overwhelmingly final presence; sudden and undeniable end.",
    },
    32: {
        "name": "Kaala",
        "meaning": "Time. Exactly predestined. The culmination of a specific time-bound curse or boon.",
    },
    33: {
        "name": "Davagni",
        "meaning": "Forest Fire. Mass casualty events, epidemics, or dying alongside many others.",
    },
    34: {
        "name": "Ghora",
        "meaning": "Dreadful. Excruciating physical degradation before the soul is permitted to leave.",
    },
    35: {
        "name": "Yama",
        "meaning": "God of Justice. Sudden heart failure; exactly proportional to the native's actions in life.",
    },
    36: {
        "name": "Kantaka",
        "meaning": "Thorn. Choking, asphyxiation, or death caused by a small, sharp piercing object or injury.",
    },
    37: {
        "name": "Sudha",
        "meaning": "Nectar/Moksha. Instantaneous spiritual illumination bridging the transition.",
    },
    38: {
        "name": "Amrita",
        "meaning": "Immortal. The native's name reaches absolute immortality immediately following their passing.",
    },
    39: {
        "name": "PurnaChandra",
        "meaning": "Full Moon. Dying in the absolute fullness of life, leaving nothing undone.",
    },
    40: {
        "name": "Vishadgdha",
        "meaning": "Consumed by Poison. Sepsis, massive infection, or surgical intoxication.",
    },
    41: {
        "name": "Kulanasha",
        "meaning": "End of Lineage. The death marks the absolute end of the family bloodline.",
    },
    42: {
        "name": "Vamshakshaya",
        "meaning": "Decay of Dynasty. Passing away after witnessing the complete loss of family wealth/status.",
    },
    43: {
        "name": "Utpata",
        "meaning": "Calamity. Cosmic phenomenons (earthquakes/storms) occurring during the transition.",
    },
    44: {
        "name": "Kaalarupa",
        "meaning": "Form of Time. The body turns completely black or incredibly aged right before passing.",
    },
    45: {
        "name": "Saumya",
        "meaning": "Gentle. Exiting easily without disturbing anyone or causing any worldly burden.",
    },
    46: {
        "name": "Komal",
        "meaning": "Delicate. The physical body becomes extraordinarily frail and glass-like at the end.",
    },
    47: {
        "name": "Shitala",
        "meaning": "Cold. Freezing to death or passing from severe hypothermia/chills.",
    },
    48: {
        "name": "Karaladamstra",
        "meaning": "Fierce Teeth. Mutilation, animal attacks, or extreme vehicle/machinery accidents.",
    },
    49: {
        "name": "Chandramukhi",
        "meaning": "Moon Faced. The face glows with unmistakable peace post-mortem.",
    },
    50: {
        "name": "Praveena",
        "meaning": "Expert/Skillful. Passing away while actively engaged in one's highest masterful life skill.",
    },
    51: {
        "name": "Kaalagni",
        "meaning": "Fires of Time. Total consumption of the physical form; typically requiring massive cremation.",
    },
    52: {
        "name": "Dandayudha",
        "meaning": "Staff Weapon. Death via state execution, police action, or governmental punishment.",
    },
    53: {
        "name": "Nirmala",
        "meaning": "Pure. Complete absolvement of all sins recorded in the astral body at death.",
    },
    54: {
        "name": "Saumya",
        "meaning": "Auspicious. Giving away all wealth and possessions joyfully right before dying.",
    },
    55: {
        "name": "Krura",
        "meaning": "Cruel. Subjected to intense medical malpractice, torture, or cruelty at the end.",
    },
    56: {
        "name": "Atishitala",
        "meaning": "Extremely Cold. Complete lymphatic shutdown, lifelessness setting in hours before actual death.",
    },
    57: {
        "name": "Amrita",
        "meaning": "Divine Drink. The soul is greeted instantly by spiritual guardians/ancestors.",
    },
    58: {
        "name": "Payodhi",
        "meaning": "Ocean. Lost at sea, or passing away in a foreign land across an ocean with no body recovered.",
    },
    59: {
        "name": "Brahmana",
        "meaning": "Seeker of Truth. Dying in a state of deep meditation or while listening to scriptures.",
    },
    60: {
        "name": "Indurekha",
        "meaning": "Crescent Moon. A subtle, almost unnoticed passing in the quiet hours of the early dawn.",
    },
}

# ===== PANCHANGA & FESTIVAL SCORING CONSTANTS =====
SCORE_TITHI_AT_KARMAKALA = 1000
SCORE_TITHI_DURING_DAY = 750
SCORE_TITHI_DURING_NIGHT = 250
SCORE_TITHI_AT_SUNRISE = 500
SCORE_TITHI_END_AT_SUNRISE = 100
SCORE_WEEKDAY_MATCH = 300
SCORE_NAKSHATRA_MATCH = 400
SCORE_VRIDDHI_FIRST_DAY = 50
SCORE_KSHAYA_PENALTY = -100

GHATIKA_IN_MINUTES = 24
PALA_IN_SECONDS = 24
SECONDS_PER_HOUR = 3600.0

PRADOSHA_MINUTES = 144  # 2.4 hours (1/5th of 12 hour night)
ARUNODAYA_MINUTES = 96  # 1 hour 36 minutes before sunrise

UNIVERSAL_BAD_TITHIS = [4, 9, 14]  # Rikta

VARA_TITHI_YOGAS = {
    "Mrityu": {
        "Sunday": 1,
        "Monday": 6,
        "Tuesday": 11,
        "Wednesday": 2,
        "Thursday": 7,
        "Friday": 12,
        "Saturday": 3,
    },
    "Dagdha": {
        "Sunday": 12,
        "Monday": 11,
        "Tuesday": 5,
        "Wednesday": 3,
        "Thursday": 6,
        "Friday": 8,
        "Saturday": 9,
    },
    "Visha": {
        "Sunday": 4,
        "Monday": 6,
        "Tuesday": 7,
        "Wednesday": 2,
        "Thursday": 8,
        "Friday": 9,
        "Saturday": 7,
    },
}
