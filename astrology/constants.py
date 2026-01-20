"""
Centralized constants for the Astrology & Astronomy Engine.
"""
import swisseph as swe

# ==============================================================================
# BASIC LISTS
# ==============================================================================

ZODIAC_SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

ODD_SIGNS = [0, 2, 4, 6, 8, 10]
EVEN_SIGNS = [1, 3, 5, 7, 9, 11]

MOVABLE_SIGNS = [0, 3, 6, 9]
FIXED_SIGNS = [1, 4, 7, 10]
DUAL_SIGNS = [2, 5, 8, 11]

PLANETS_LIST = [
    "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"
]

# Nakshatra Lords (Nadi/Vimshottari order)
# 0: Ashwini (Ketu), 1: Bharani (Venus)...
NAKSHATRA_LORDS = [
    "Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"
] * 3

# Sign Ownership
# 0=Ar(Mar), 1=Ta(Ven), 2=Ge(Mer), 3=Cn(Mo), 4=Le(Su), 5=Vi(Mer)
# 6=Li(Ven), 7=Sc(Mar), 8=Sg(Jup), 9=Cp(Sat), 10=Aq(Sat), 11=Pi(Jup)
SIGN_LORDS = {
    0: "Mars", 1: "Venus", 2: "Mercury", 3: "Moon", 4: "Sun", 5: "Mercury",
    6: "Venus", 7: "Mars", 8: "Jupiter", 9: "Saturn", 10: "Saturn", 11: "Jupiter"
}

# ==============================================================================
# PLANETARY ATTRIBUTES
# ==============================================================================

NATURAL_BENEFICS = ["Jupiter", "Venus", "Moon", "Mercury"] 
NATURAL_MALEFICS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
NATURAL_MALEFICS_WITHOUT_NODES = ["Sun", "Mars", "Saturn"]

# Rays (Kalas) for Indu Lagna etc.
PLANETARY_RAYS = {
    "Sun": 30, "Moon": 16, "Mars": 6, "Mercury": 8, 
    "Jupiter": 10, "Venus": 12, "Saturn": 1
}

# Combustion Degrees (BPHS/Standard)
COMBUSTION_ORBS = {
    "Moon": 12.0,
    "Mars": 17.0,
    "Mercury": 14.0,   # 12 if retrograde (handled in logic)
    "Jupiter": 11.0,
    "Venus": 10.0,     # 8 if retrograde (handled in logic)
    "Saturn": 15.0
}

# Retrograde-specific orbs for inner planets
COMBUSTION_ORBS_RETRO = {
    "Mercury": 12.0,
    "Venus": 8.0
}

# ==============================================================================
# DIGNITIES & RELATIONSHIPS
# ==============================================================================

# Exaltation Signs (Uchcha)
EXALTATION_SIGNS = {
    "Sun": 0,      # Aries
    "Moon": 1,     # Taurus
    "Mars": 9,     # Capricorn
    "Mercury": 5,  # Virgo
    "Jupiter": 3,  # Cancer
    "Venus": 11,   # Pisces
    "Saturn": 6,   # Libra
    "Rahu": 2,     # Gemini
    "Ketu": 8      # Sagittarius
}

DEBILITATION_SIGNS = {
    "Sun": 6, "Moon": 7, "Mars": 3, "Mercury": 11,
    "Jupiter": 9, "Venus": 5, "Saturn": 0,
    "Rahu": 7, "Ketu": 1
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
    "Saturn": (10, 0, 20)
}

# Planetary Aspects (Graha Drishti)
# Each planet aspects the 7th house. Mars/Jupiter/Saturn have special aspects.
# Rahu/Ketu aspects are debated; 5,7,9 is common in practice.
ASPECT_RULES = {
    "Sun": [7], "Moon": [7], "Mercury": [7], "Venus": [7],
    "Mars": [4, 7, 8],
    "Jupiter": [5, 7, 9],
    "Saturn": [3, 7, 10],
    "Rahu": [5, 7, 9],
    "Ketu": [5, 7, 9]
}

# BPHS (naisargika maitri)
PARASHARA_RELATIONSHIPS = {
    "Sun": {
        "friends": ['Moon', 'Mars', 'Jupiter'],
        "neutrals": ['Mercury'],
        "enemies": ['Venus', 'Saturn', 'Rahu', 'Ketu']
    },
    "Moon": {
        "friends": ['Sun', 'Mercury'],
        "neutrals": ['Mars', 'Jupiter', 'Venus', 'Saturn'],
        "enemies": ['Rahu', 'Ketu']
    },
    "Mars": {
        "friends": ['Sun', 'Moon', 'Jupiter', 'Ketu'],
        "neutrals": ['Venus', 'Saturn'],
        "enemies": ['Mercury', 'Rahu']
    },
    "Mercury": {
        "friends": ['Sun', 'Venus'],
        "neutrals": ['Mars', 'Jupiter', 'Saturn', 'Rahu', 'Ketu'],
        "enemies": ['Moon']
    },
    "Jupiter": {
        "friends": ['Sun', 'Moon', 'Mars'],
        "neutrals": ['Saturn', 'Rahu', 'Ketu'],
        "enemies": ['Mercury', 'Venus']
    },
    "Venus": {
        "friends": ['Mercury', 'Saturn', 'Rahu', 'Ketu'],
        "neutrals": ['Mars', 'Jupiter'],
        "enemies": ['Sun', 'Moon']
    },
    "Saturn": {
        "friends": ['Mercury', 'Venus', 'Rahu', 'Ketu'],
        "neutrals": ['Jupiter'],
        "enemies": ['Sun', 'Moon', 'Mars']
    },
}

# Nodes: Consensus of Garga Hora, Jaimini, and Nadi texts.
NODE_RELATIONSHIPS = {
    "Rahu":  {
        "friends": ["Jupiter", "Venus", "Saturn"],
        "neutrals": ["Mercury"], 
        "enemies": ["Sun", "Moon", "Mars"],
        "source": "Garga Hora / Jaimini / Nadi Consensus"
    },
    "Ketu":  {
        "friends": ["Mars", "Venus", "Saturn"],
        "neutrals": ["Mercury", "Jupiter"],
        "enemies": ["Sun", "Moon"],
        "source": "Garga Hora / Jaimini / Nadi Consensus"
    },
}

# Jaimini Rashi Drishti (Sign Aspects)
# Chara (Movable) signs aspect Sthira (Fixed) signs, excluding adjacent.
# Sthira (Fixed) signs aspect Chara (Movable) signs, excluding adjacent.
# Dwiswabhava (Dual) signs aspect other Dwiswabhava (Dual) signs.
JAIMINI_RASHI_ASPECTS = {
    0: [4, 7, 10],   # Aries aspects Leo, Scorpio, Aquarius
    1: [3, 6, 9],    # Taurus aspects Cancer, Libra, Capricorn
    2: [5, 8, 11],   # Gemini aspects Virgo, Sagittarius, Pisces
    3: [1, 7, 10],   # Cancer aspects Scorpio, Aquarius, Taurus
    4: [0, 6, 9],    # Leo aspects Libra, Capricorn, Aries
    5: [2, 8, 11],   # Virgo aspects Sagittarius, Pisces, Gemini
    6: [1, 4, 10],   # Libra aspects Aquarius, Taurus, Leo
    7: [0, 3, 9],    # Scorpio aspects Capricorn, Aries, Cancer
    8: [2, 5, 11],   # Sagittarius aspects Pisces, Gemini, Virgo
    9: [1, 4, 7],    # Capricorn aspects Taurus, Leo, Scorpio
    10: [0, 3, 6],   # Aquarius aspects Aries, Cancer, Libra
    11: [2, 5, 8]    # Pisces aspects Gemini, Virgo, Sagittarius
}

# ==============================================================================
# NAKSHATRA & DASHA CONSTANTS
# ==============================================================================

NAKSHATRA_NAMES = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashirsha", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni",
    "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshta",
    "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha",
    "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"
]

VIMSHOTTARI_ORDER = [
    'Ketu', 'Venus', 'Sun', 'Moon', 'Mars', 'Rahu', 'Jupiter', 'Saturn', 'Mercury'
]

DASHA_YEARS = {
    'Ketu': 7,
    'Venus': 20,
    'Sun': 6,
    'Moon': 10,
    'Mars': 7,
    'Rahu': 18,
    'Jupiter': 16,
    'Saturn': 19,
    'Mercury': 17
}

# ==============================================================================
# SIGN & HOUSE GROUPS
# ==============================================================================

MOVABLE_SIGNS = [0, 3, 6, 9]     # Chara
FIXED_SIGNS = [1, 4, 7, 10]      # Sthira
DUAL_SIGNS = [2, 5, 8, 11]       # Dwiswabhava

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
MANDI_GHATI_DAY = {
    0: 26, 1: 22, 2: 18, 3: 14, 4: 10, 5: 6, 6: 2
}

MANDI_GHATI_NIGHT = {
    0: 10, 1: 6, 2: 2, 3: 26, 4: 22, 5: 18, 6: 14
}

# BPHS Rahu/Ketu Dignities
RAHU_KETU_DIGNITIES_BPHS = {
    "Rahu": {
        "exaltation_sign": 1,      # Taurus
        "moolatrikona_sign": 2,    # Gemini
        "own_signs": [10],         # Aquarius
        "alt_own_signs_some_sages": [5],  # Virgo
        "debilitation_sign_inferred": 7,  # Scorpio
    },
    "Ketu": {
        "exaltation_sign": 7,      # Scorpio
        "moolatrikona_sign": 8,    # Sagittarius
        "own_signs": [7],          # Scorpio
        "alt_own_signs_some_sages": [11], # Pisces
        "debilitation_sign_inferred": 1,  # Taurus
    }
}

# ==============================================================================
# ASTRONOMICAL / SWISSEPH CONSTANTS
# ==============================================================================

SIDM_MAP = {
    "LAHIRI": swe.SIDM_LAHIRI,
    "KP": swe.SIDM_KRISHNAMURTI,
    "RAMAN": swe.SIDM_RAMAN,
    "FAGAN": swe.SIDM_FAGAN_BRADLEY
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

CHARA_KARANAS = [
    "Bava", "Balava", "Kaulava", "Taitila", "Gara", "Vanija", "Vishti"
]

STHIRA_KARANAS = {
    1: "Kimstughna",
    57: "Shakuni",
    58: "Chatushpada",
    59: "Naga",
    60: "Kimstughna"
}

# ==============================================================================
# KP SYSTEM CONSTANTS
# ==============================================================================

NAK_SPAN_DEG = 13 + 20/60.0        # 13.333333333333334 deg
NAK_SPAN_MIN = 800.0               # 13°20' = 800 arc-minutes
TOTAL_DASHA_YEARS = 120.0
KP_EPS = 1e-9                      # Renamed from EPS to avoid conflict

# ==============================================================================
# YOGA & LOGIC RULES
# ==============================================================================

ENEMY_HOUSES = [6, 8, 12]          # Dusthanas
CONJUNCTION_ORB_STRICT = 8.0

RAHU_KETU_4RASI_OWNERSHIP_BPHS = {
    "Rahu": [10, 11, 0, 1],
    "Ketu": [7, 8, 9, 10]
}

# ==============================================================================
# SHADBALA CONSTANTS (BPHS)
# ==============================================================================

# ==============================================================================
# SHADBALA CONSTANTS (BPHS)
# ==============================================================================

# 1. Naisargika Bala (Natural Strength) - Precise Values (In Virupas)
# BPHS Rule of Proportion: (N/7) * 60
NAISARGIKA_BALA_VALUES = {
    "Sun": 60.000000000,          # 60 * 7/7
    "Moon": 51.428571429,         # 60 * 6/7
    "Venus": 42.857142857,        # 60 * 5/7
    "Jupiter": 34.285714286,      # 60 * 4/7
    "Mercury": 25.714285714,      # 60 * 3/7
    "Mars": 17.142857143,         # 60 * 2/7
    "Saturn": 8.571428571,        # 60 * 1/7
    "Rahu": 8.571428571,          # Like Saturn
    "Ketu": 17.142857143          # Like Mars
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
    "Saturn": 300.0
}

# 2. Dig Bala (Directional Strength)
# Strongest Cardinal Points (Angles)
DIG_BALA_ANGLES = {
    "Sun": 270.0,      # Meridian (10th/South)
    "Mars": 270.0,     # Meridian (10th/South)
    "Moon": 90.0,      # Nadir (4th/North)
    "Venus": 90.0,     # Nadir (4th/North)
    "Mercury": 0.0,    # Ascendant (1st/East)
    "Jupiter": 0.0,    # Ascendant (1st/East)
    "Saturn": 180.0,   # Descendant (7th/West)
    "Rahu": 270.0,     # South
    "Ketu": 90.0       # North
}

# 3. Saptavargaja Bala Points (BPHS Ch 27 V5-7)
# Precise Geometric Scale
STHANA_BALA_POINTS = {
    "Moolatrikona": 45.0,
    "Own": 30.0,
    "GreatFriend": 22.5,      # Adhi Mitra
    "Friend": 15.0,           # Mitra
    "Neutral": 7.5,           # Sama
    "Enemy": 3.75,            # Satru
    "GreatEnemy": 1.875,      # Adhi Satru
    "Debilitated": 2.0        # Worst case floor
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
    "Rahu": 0.052992484, # Approx 3m 10.7s
    "Ketu": 0.052992484
}

# ==============================================================================
# D60 (SHASHTYAMSA) DEITIES
# ==============================================================================
# 60 Deities list (Standard Parashara).
# Usage:
# Odd Signs: Count Direct (1 to 60).
# Even Signs: Count Reverse (60 to 1). (i.e. if part is 1, deity is #60).
D60_DEITIES = [
    "Ghora", "Rakshasa", "Deva", "Kubera", "Yaksha", "Kinnara", "Bhrashta", "Kulaghna", "Garala", "Agni",
    "Maya", "Purishaka", "Apampati", "Marut", "Kaala", "Sarpa", "Amrita", "Indu", "Mridu", "Komala",
    "Heramba", "Brahma", "Vishnu", "Maheshwara", "Deva", "Ardra", "Kalinasha", "Kshitish", "Kamalakara", "Gulika",
    "Mrityu", "Kaala", "Daavagni", "Ghora", "Yama", "Kantaka", "Sudha", "Amrita", "Poornachandra", "Vishadagdha",
    "Kulnash", "Vamshakshaya", "Utpata", "Kaala", "Saumya", "Komala", "Sheetala", "Karaladamshtra", "Chandramukha", "Praveena",
    "Kaalpavaka", "Dandayudha", "Nirmala", "Saumya", "Krura", "Atisheetala", "Amrita", "Payodhi", "Bhramana", "Chandrarekha"
]

# ==============================================================================
# TAJIKA TRI-RASHI LORDS (VARSHEWARA CANDIDATES)
# ==============================================================================
# Rule: Fire (1,5,9) -> Day: Sun, Night: Jupiter
#       Earth (2,6,10) -> Day: Venus, Night: Moon
#       Air (3,7,11) -> Day: Saturn, Night: Mercury
#       Water (4,8,12) -> Day: Venus, Night: Mars

DAY_TRI_RASHI_LORDS = {
    0: "Sun", 4: "Sun", 8: "Sun",       # Fire (Aries, Leo, Sag)
    1: "Venus", 5: "Venus", 9: "Venus", # Earth (Tau, Vir, Cap)
    2: "Saturn", 6: "Saturn", 10: "Saturn", # Air (Gem, Lib, Aqu)
    3: "Venus", 7: "Venus", 11: "Venus" # Water (Can, Sco, Pis)
}

NIGHT_TRI_RASHI_LORDS = {
    0: "Jupiter", 4: "Jupiter", 8: "Jupiter",
    1: "Moon", 5: "Moon", 9: "Moon",
    2: "Mercury", 6: "Mercury", 10: "Mercury",
    3: "Mars", 7: "Mars", 11: "Mars"
}


# ==============================================================================
# TAJIKA (VARSHAPHAL) CONSTANTS
# ==============================================================================

# HADDA (TERMS) - LIMITS (Degrees)
HADDA_TERMS = {
    0: [(6, "Mars"), (12, "Venus"), (20, "Mercury"), (25, "Jupiter"), (30, "Saturn")], # Aries
    1: [(8, "Venus"), (14, "Mercury"), (22, "Jupiter"), (27, "Saturn"), (30, "Mars")], # Taurus
    2: [(6, "Mercury"), (12, "Jupiter"), (17, "Venus"), (24, "Mars"), (30, "Saturn")], # Gemini
    3: [(7, "Moon"), (13, "Mars"), (19, "Mercury"), (26, "Venus"), (30, "Saturn")],    # Cancer
    4: [(6, "Jupiter"), (12, "Venus"), (18, "Saturn"), (24, "Mercury"), (30, "Mars")], # Leo
    5: [(7, "Mercury"), (13, "Venus"), (18, "Jupiter"), (24, "Mars"), (30, "Saturn")], # Virgo
    6: [(6, "Saturn"), (14, "Mercury"), (21, "Jupiter"), (28, "Venus"), (30, "Mars")], # Libra
    7: [(7, "Mars"), (11, "Venus"), (19, "Mercury"), (24, "Jupiter"), (30, "Saturn")], # Scorpio
    8: [(12, "Jupiter"), (17, "Venus"), (21, "Mercury"), (26, "Saturn"), (30, "Mars")], # Sagittarius
    9: [(7, "Mercury"), (14, "Jupiter"), (22, "Venus"), (26, "Saturn"), (30, "Mars")], # Capricorn
    10: [(7, "Venus"), (13, "Mercury"), (20, "Jupiter"), (25, "Saturn"), (30, "Mars")], # Aquarius
    11: [(12, "Jupiter"), (16, "Venus"), (19, "Mercury"), (28, "Mars"), (30, "Saturn")]  # Pisces
}

# TAJIKA ASPECTS (Drishti)
TAJIKA_ASPECTS = {
    "Friendly": [3, 5, 9, 11], # Mitradrishti
    "Hostile": [1, 4, 7, 10],  # Shatrudrishti
    "Neutral": [2, 6, 8, 12]   # Samadrishti
}

# SAHAM FORMULAS
SAHAMS = {
    "Punya": {"Day": ("Moon", "Sun", "Ascendant"), "Night": ("Sun", "Moon", "Ascendant")}, # Fortune
    "Vidya": {"Day": ("Sun", "Moon", "Ascendant"), "Night": ("Moon", "Sun", "Ascendant")}, # Education/Knowledge
    "Yashas": {"Day": ("Jupiter", "Punya", "Ascendant"), "Night": ("Punya", "Jupiter", "Ascendant")}, # Fame
    "Mitra": {"Day": ("Jupiter", "Punya", "Venus"), "Night": ("Punya", "Jupiter", "Venus")}, # Friends
    "Mahatmya": {"Day": ("Punya", "Mars", "Ascendant"), "Night": ("Mars", "Punya", "Ascendant")}, # Greatness
    "Asha": {"Day": ("Saturn", "Mars", "Ascendant"), "Night": ("Mars", "Saturn", "Ascendant")}, # Hopes/Desires
    "Samartha": {"Day": ("Mars", "Ascendant", "Jupiter"), "Night": ("Ascendant", "Mars", "Jupiter")}, # Ability
    "Bhratri": {"Day": ("Jupiter", "Saturn", "Ascendant"), "Night": ("Saturn", "Jupiter", "Ascendant")}, # Siblings
    "Gaurava": {"Day": ("Jupiter", "Moon", "Sun"), "Night": ("Moon", "Jupiter", "Sun")}, # Respect
    "Pitri": {"Day": ("Saturn", "Sun", "Ascendant"), "Night": ("Sun", "Saturn", "Ascendant")}, # Father
    "Matri": {"Day": ("Moon", "Venus", "Ascendant"), "Night": ("Venus", "Moon", "Ascendant")}, # Mother
    "Putra": {"Day": ("Jupiter", "Moon", "Ascendant"), "Night": ("Moon", "Jupiter", "Ascendant")}, # Children
    "Jivana": {"Day": ("Saturn", "Jupiter", "Ascendant"), "Night": ("Jupiter", "Saturn", "Ascendant")}, # Life/Vocation
    "Karma": {"Day": ("Mars", "Mercury", "Ascendant"), "Night": ("Mercury", "Mars", "Ascendant")}, # Action/Work
    "Roga": {"Day": ("Ascendant", "Moon", "Ascendant"), "Night": ("Ascendant", "Moon", "Ascendant")}, # Disease (Inv?)
    "Kali": {"Day": ("Jupiter", "Mars", "Ascendant"), "Night": ("Mars", "Jupiter", "Ascendant")}, # Strife
    "Shastra": {"Day": ("Jupiter", "Saturn", "Mercury"), "Night": ("Saturn", "Jupiter", "Mercury")}, # Science
    "Bandhu": {"Day": ("Mercury", "Moon", "Ascendant"), "Night": ("Moon", "Mercury", "Ascendant")}, # Relatives
    "Mrityu": {"Day": ("Saturn", "Moon", "Ascendant"), "Night": ("Moon", "Saturn", "Ascendant")}, # Death
    "Paradesha": {"Day": ("9th", "9th Lord", "Ascendant"), "Night": ("9th Lord", "9th", "Ascendant")}, # Foreign Travel
    "Artha": {"Day": ("2nd", "2nd Lord", "Ascendant"), "Night": ("2nd Lord", "2nd", "Ascendant")}, # Finance
    "Vanik": {"Day": ("Moon", "Mercury", "Ascendant"), "Night": ("Mercury", "Moon", "Ascendant")}, # Commerce
}

# ORBS of PLANETS for TAJIKA YOGAS (Deepatamsa)
DEEPATAMSA = {
    "Sun": 15, "Moon": 12, "Mars": 8, "Mercury": 7,
    "Jupiter": 9, "Venus": 7, "Saturn": 9, "Rahu": 0, "Ketu": 0
}

# TRI-RASHI LORDS (Tajika)
# Source: Dr. B.V. Raman / Standard Tajika Texts
DAY_TRI_RASHI_LORDS = {
    0: "Sun", 1: "Venus", 2: "Mercury", 3: "Venus", 
    4: "Jupiter", 5: "Moon", 6: "Jupiter", 7: "Mars", 
    8: "Sun", 9: "Mars", 10: "Saturn", 11: "Saturn"
}

NIGHT_TRI_RASHI_LORDS = {
    0: "Jupiter", 1: "Moon", 2: "Venus", 3: "Mars", 
    4: "Sun", 5: "Jupiter", 6: "Mercury", 7: "Venus", 
    8: "Saturn", 9: "Saturn", 10: "Mars", 11: "Sun"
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
    1: ["Mars", "Sun"], 2: ["Venus", "Jupiter"], 3: ["Mercury", "Mars"], 4: ["Moon"],
    5: ["Sun", "Jupiter"], 6: ["Ketu", "Mercury"], 7: ["Venus", "Mercury"], 8: ["Mars", "Saturn"],
    9: ["Jupiter"], 10: ["Saturn"], 11: ["Saturn", "Jupiter"], 12: ["Jupiter", "Rahu"]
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
        "Ascendant": [3, 4, 6, 10, 11, 12]
    },
    "Moon": {
        "Sun": [3, 6, 7, 8, 10, 11],
        "Moon": [1, 3, 6, 7, 10, 11],
        "Mars": [2, 3, 5, 6, 9, 10, 11],
        "Mercury": [1, 3, 4, 5, 7, 8, 10, 11],
        "Jupiter": [1, 4, 7, 8, 10, 11, 12],
        "Venus": [3, 4, 5, 7, 9, 10, 11],
        "Saturn": [3, 5, 6, 11],
        "Ascendant": [3, 6, 10, 11]
    },
    "Mars": {
        "Sun": [3, 5, 6, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [3, 5, 6, 11],
        "Jupiter": [6, 10, 11, 12],
        "Venus": [6, 8, 11, 12],
        "Saturn": [1, 4, 7, 8, 9, 10, 11],
        "Ascendant": [1, 3, 6, 10, 11]
    },
    "Mercury": {
        "Sun": [5, 6, 9, 11, 12],
        "Moon": [2, 4, 6, 8, 10, 11],
        "Mars": [1, 2, 4, 7, 8, 9, 10, 11],
        "Mercury": [1, 3, 5, 6, 9, 10, 11, 12],
        "Jupiter": [6, 8, 11, 12],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 11],
        "Saturn": [1, 2, 4, 7, 8, 9, 10, 11],
        "Ascendant": [1, 2, 4, 6, 8, 10, 11]
    },
    "Jupiter": {
        "Sun": [1, 2, 3, 4, 7, 8, 9, 10, 11],
        "Moon": [2, 5, 7, 9, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [1, 2, 4, 5, 6, 9, 10, 11],
        "Jupiter": [1, 2, 3, 4, 7, 8, 10, 11],
        "Venus": [2, 5, 6, 9, 10, 11],
        "Saturn": [3, 5, 6, 12],
        "Ascendant": [1, 2, 4, 5, 6, 7, 9, 10, 11]
    },
    "Venus": {
        "Sun": [8, 11, 12],
        "Moon": [1, 2, 3, 4, 5, 8, 9, 11, 12],
        "Mars": [3, 5, 6, 9, 11, 12],
        "Mercury": [3, 5, 6, 9, 10, 11],
        "Jupiter": [5, 8, 9, 10, 11, 12],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 10, 11],
        "Saturn": [3, 4, 5, 8, 9, 10, 11],
        "Ascendant": [1, 2, 3, 4, 5, 8, 9, 11]
    },
    "Saturn": {
        "Sun": [1, 2, 4, 7, 8, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [3, 5, 6, 10, 11, 12],
        "Mercury": [6, 8, 9, 10, 11, 12],
        "Jupiter": [5, 6, 11, 12],
        "Venus": [6, 11, 12],
        "Saturn": [3, 5, 6, 11],
        "Ascendant": [1, 3, 4, 6, 10, 11]
    }
}

