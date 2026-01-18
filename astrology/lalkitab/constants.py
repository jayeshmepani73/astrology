
# -----------------------------------------------------------------------------
# LAL KITAB CONSTANTS
# -----------------------------------------------------------------------------

# ARTIFICIAL PLANETS (Masnui Grah)
# Combinations that act as a single planet.
# Ref: Lal Kitab (Pt. Roop Chand Joshi)
ARTIFICIAL_PLANETS = {
    # PAIR : RESULT
    ("Sun", "Venus"): "Moon", # Masnui Moon
    ("Mercury", "Venus"): "Sun", # Masnui Sun
    ("Sun", "Jupiter"): "Moon", # Alternate Mask (Blood relations)
    ("Rahu", "Ketu"): "Venus", # Masnui Venus (Khali Hawai)
    ("Sun", "Mercury"): "Mars", # Masnui Mars (Nek/Good)
    ("Sun", "Saturn"): "Mars", # Masnui Mars (Bad) - Or Mercury? Wait. Mars Bad is usually Sun+Saturn.
    ("Jupiter", "Rahu"): "Mercury", # Masnui Mercury
    ("Venus", "Jupiter"): "Saturn", # Masnui Saturn (Ketu-like/Health)
    ("Mars", "Mercury"): "Saturn", # Masnui Saturn (Rahu-like)
    ("Mars", "Saturn"): "Rahu", # Masnui Rahu (High)
    # ("Sun", "Saturn"): "Rahu", # Debilitated Rahu? (Conflict with Mars Bad above. Priority: Mars Bad).
    ("Venus", "Saturn"): "Ketu", # Masnui Ketu (High)
    ("Moon", "Saturn"): "Ketu", # Masnui Ketu (Low)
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
    12: ["Jupiter", "Rahu"]
}
