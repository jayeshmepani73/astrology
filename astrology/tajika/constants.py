
# -----------------------------------------------------------------------------
# TAJIKA (VARSHAPHAL) CONSTANTS
# Source: Tajika Neelakantha
# -----------------------------------------------------------------------------

# HADDA (TERMS) - LIMITS (Degrees)
# Format: Sign Index (0-11): [(LimitDeg, PlanetName), ...]
# Example: 0 (Aries) -> Mars upto 6, Venus upto 12...
# Note: These differ slightly from Ptolemaic/Egyptian terms.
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
# Friendly: 3, 5, 9, 11
# Hostile: 1, 4, 7, 10 (Kendras are hostile in Tajika!)
# Neutral: 2, 6, 8, 12
TAJIKA_ASPECTS = {
    "Friendly": [3, 5, 9, 11], # Mitradrishti (Sextile/Trine equivalent roughly)
    "Hostile": [1, 4, 7, 10],  # Shatrudrishti (Square/Opposition)
    "Neutral": [2, 6, 8, 12]   # Samadrishti
}

# SAHAM FORMULAS (Day/Night logic is critical)
# Format: "Name": {"Day": (A, B, C), "Night": (A, B, C)}
# Meaning: A - B + C (Projected from C) -> Longitude
# P = Planet/Point, Asc = Ascendant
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
    "Paradesha": {"Day": ("9th", "9th Lord", "Ascendant"), "Night": ("9th Lord", "9th", "Ascendant")}, # Foreign Travel (Requires dynamic resolution)
    "Artha": {"Day": ("2nd", "2nd Lord", "Ascendant"), "Night": ("2nd Lord", "2nd", "Ascendant")}, # Finance
    "Vanik": {"Day": ("Moon", "Mercury", "Ascendant"), "Night": ("Mercury", "Moon", "Ascendant")}, # Commerce
}

# ORBS of PLANETS for TAJIKA YOGAS (Deepatamsa) in DEGREES
# Source: Tajika Neelakantha
DEEPATAMSA = {
    "Sun": 15,
    "Moon": 12,
    "Mars": 8,
    "Mercury": 7,
    "Jupiter": 9,
    "Venus": 7,
    "Saturn": 9,
    "Rahu": 0, # Usually not used in Itthasala, but if so, no orb defined
    "Ketu": 0
}
