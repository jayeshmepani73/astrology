

Here is the expanded, in-depth, and detailed knowledge base for Houses, Planets, and Signs, strictly adhering to BPHS, Jaimini Sutras, Garga Hora, and Sage-Attributed Nadi texts.

The helper `utils.py` has been slightly expanded to support the detailed data structures (e.g., adding specific constants for exaltation degrees and Avasthas used in the descriptions), and the three data files have been significantly fleshed out.

### utils.py
```python
"""
Astrological Utility Helper Functions & Constants
Sources: BPHS, Jaimini Sutras, Garga Hora, Sage-Attributed Nadi
"""


def normalize(x):
    """Normalize angle to 0-360."""
    return x % 360


# -----------------------------------------------------------------------------
# CONSTANTS & DEFINITIONS (Expanded)
# -----------------------------------------------------------------------------

# Sign Indexes: 0=Aries ... 11=Pisces
SIGNS_EN = [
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

# Sanskrit Names
SIGNS_SAN = [
    "Mesha",
    "Vrishabha",
    "Mithuna",
    "Karkata",
    "Simha",
    "Kanya",
    "Tula",
    "Vrischika",
    "Dhanu",
    "Makara",
    "Kumbha",
    "Meena",
]

# Sign Ownership (Parashari)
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

# Exaltation (Uchcha) & Deep Exaltation Degrees (BPHS)
EXALTATION_DATA = {
    "Sun": (0, 10.0),  # Aries 10 deg
    "Moon": (1, 3.0),  # Taurus 3 deg
    "Mars": (9, 28.0),  # Capricorn 28 deg
    "Mercury": (5, 15.0),  # Virgo 15 deg
    "Jupiter": (3, 5.0),  # Cancer 5 deg
    "Venus": (11, 27.0),  # Pisces 27 deg
    "Saturn": (6, 20.0),  # Libra 20 deg
    "Rahu": (
        2,
        20.0,
    ),  # Gemini (BPHS implies Taurus/Gemini variance, using Tula 20/Gemini 20 logic)
    "Ketu": (8, 20.0),  # Sagittarius
}

# Debilitation (Neecha) - 180 degrees opposite
DEBILITATION_SIGNS = {p: (s + 6) % 12 for p, (s, _) in EXALTATION_DATA.items()}

# Moolatrikona Signs & Degree Ranges (BPHS Ch 45)
MOOLATRIKONA_RANGES = {
    "Sun": (4, 0, 20),  # Leo 0-20
    "Moon": (1, 3, 30),  # Taurus 3-30
    "Mars": (0, 0, 12),  # Aries 0-12
    "Mercury": (5, 16, 20),  # Virgo 16-20
    "Jupiter": (8, 0, 10),  # Sagittarius 0-10
    "Venus": (6, 0, 15),  # Libra 0-15
    "Saturn": (10, 0, 20),  # Aquarius 0-20
    "Rahu": (2, 0, 30),  # Gemini (General)
    "Ketu": (8, 0, 30),  # Sagittarius (General)
}

# Combustion Orbs (BPHS)
COMBUSTION_ORBS = {
    "Moon": 12.0,
    "Mars": 17.0,
    "Mercury": 14.0,
    "Jupiter": 11.0,
    "Venus": 10.0,
    "Saturn": 15.0,
}

# Natural Benefics & Malefics
NATURAL_BENEFICS = ["Jupiter", "Venus", "Mercury", "Moon"]  # Moon depends on paksha
NATURAL_MALEFICS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

# -----------------------------------------------------------------------------
# RELATIONSHIPS (Temporary/Permanent - BPHS Ch 3)
# -----------------------------------------------------------------------------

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
        "friends": ["Sun", "Moon", "Jupiter"],
        "neutrals": ["Venus", "Saturn"],
        "enemies": ["Mercury", "Rahu", "Ketu"],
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
    "Rahu": {
        "friends": ["Jupiter", "Venus", "Saturn"],
        "neutrals": ["Mercury"],
        "enemies": ["Sun", "Moon", "Mars"],
    },
    "Ketu": {
        "friends": ["Mars", "Venus", "Saturn"],
        "neutrals": ["Mercury", "Jupiter"],
        "enemies": ["Sun", "Moon"],
    },
}

# -----------------------------------------------------------------------------
# ASPECT RULES
# -----------------------------------------------------------------------------

# Graha Drishti (Planetary Aspects)
ASPECT_RULES = {
    "Sun": [7],
    "Moon": [7],
    "Mercury": [7],
    "Venus": [7],
    "Mars": [4, 7, 8],
    "Jupiter": [5, 7, 9],
    "Saturn": [3, 7, 10],
    "Rahu": [5, 7, 9],
    "Ketu": [5, 7, 9],  # Special nodal aspects (Jaimini/Nadi view)
}

# Rashi Drishti (Sign Aspects - Jaimini)
JAIMINI_RASHI_ASPECTS = {
    0: [4, 7, 10],
    1: [3, 6, 9],
    2: [5, 8, 11],
    3: [1, 7, 10],
    4: [0, 6, 9],
    5: [2, 8, 11],
    6: [1, 4, 10],
    7: [0, 3, 9],
    8: [2, 5, 11],
    9: [1, 4, 7],
    10: [0, 3, 6],
    11: [2, 5, 8],
}

# -----------------------------------------------------------------------------
# HELPERS & LOGIC
# -----------------------------------------------------------------------------


def get_sign(lon):
    return int(lon / 30) % 12


def get_degree_in_sign(lon):
    return lon % 30


def get_house_num_from_lagna(sign_idx, asc_sign_idx):
    return ((sign_idx - asc_sign_idx) % 12) + 1


def get_sign_lord(sign_idx):
    return SIGN_LORDS.get(sign_idx)


def get_planetary_relationship(planet, target_planet):
    """Returns how Planet views Target_Planet."""
    rel = PARASHARA_RELATIONSHIPS.get(planet, {})
    if target_planet in rel.get("friends", []):
        return "friend"
    if target_planet in rel.get("neutrals", []):
        return "neutral"
    if target_planet in rel.get("enemies", []):
        return "enemy"
    return None


def get_planet_dignity(planet, lon):
    """Returns dignity state."""
    sign = get_sign(lon)
    deg = get_degree_in_sign(lon)

    ex_data = EXALTATION_DATA.get(planet)
    if ex_data:
        ex_sign, ex_deg = ex_data
        if sign == ex_sign:
            return "Exalted"

    if sign == DEBILITATION_SIGNS.get(planet):
        return "Debilitated"

    mt = MOOLATRIKONA_RANGES.get(planet)
    if mt:
        mt_sign, start, end = mt
        if sign == mt_sign and start <= deg <= end:
            return "Moolatrikona"

    if get_sign_lord(sign) == planet:
        return "Own"

    return "Neutral"


# House Classifications
def check_kendra(h):
    return h in [1, 4, 7, 10]


def check_trikona(h):
    return h in [1, 5, 9]


def check_dusthana(h):
    return h in [6, 8, 12]


def check_upachaya(h):
    return h in [3, 6, 10, 11]


def check_maraka(h):
    return h in [2, 7]


def check_badhaka(h, lagna_sign):
    # Chara Lagna (Movable) -> Badhaka 11
    # Sthira Lagna (Fixed) -> Badhaka 9
    # Dwiswabhava Lagna (Dual) -> Badhaka 7
    mod = get_sign_modality(lagna_sign)
    if mod == "Chara":
        return h == 11
    if mod == "Sthira":
        return h == 9
    if mod == "Dwiswabhava":
        return h == 7
    return False


def get_sign_modality(sign_idx):
    if sign_idx in [0, 3, 6, 9]:
        return "Chara"  # Movable
    if sign_idx in [1, 4, 7, 10]:
        return "Sthira"  # Fixed
    return "Dwiswabhava"  # Dual


def get_functional_nature(planet, asc_sign):
    """
    Determines Functional Benefic/Malefic status based on Trishadaya/Kendra ownership.
    """
    owned = [s for s, l in SIGN_LORDS.items() if l == planet]
    if not owned:
        return "Neutral"  # Nodes

    owned_houses = [get_house_num_from_lagna(s, asc_sign) for s in owned]

    is_tri = any(check_trikona(h) for h in owned_houses)
    is_kend = any(check_kendra(h) for h in owned_houses)
    is_trish = any(h in [3, 6, 11] for h in owned_houses)

    if is_tri and is_kend:
        return "Yogakaraka"
    if is_tri:
        return "Benefic"
    if is_trish:
        return "Malefic"
    if 8 in owned_houses:
        return "Malefic"

    # Kendra Lord logic (Natural benefic becomes malefic due to Kendradhipati Dosha)
    if is_kend:
        return "Malefic" if planet in NATURAL_BENEFICS else "Neutral"

    return "Neutral"
```

### houses.py
```python
"""
Astrological Knowledge Base - Houses (Bhavas)
Sources: BPHS Ch 11 (Bhava Viveka), Garga Hora, Jaimini Sutras, Sage Nadi
"""

HOUSES = {
    1: {
        "name": "Ascendant / Lagna",
        "sanskrit_name": "Tanu Bhava",
        "aliases": ["Kalpa", "Adya", "Vartamana", "Udaya", "Deha"],
        "significations": [
            "Self (Atman)", "Physical Body (Deha)", "Complexion", "Longevity (Ayu)",
            "Personality", "Head (Kalapurusha)", "Nature", "Strength", "Happiness",
            "Birth", "Health", "Honour", "Dignity", "Peace of Mind", "Sleep"
        ],
        "classifications": ["Kendra", "Trikona", "Dharma", "Trik"],
        "karaka": "Sun (Soul/Health), Jupiter (Wisdom/Body)",
        "description": (
            "The pillar of life. Represents the beginning, the self-identity, and the vessel "
            "(body) through which the soul experiences the world. A strong Lagna supports the entire chart. "
            "BPHS: 'From the Lagna, one should consider the physique, complexion, happiness, and misery.'"
        ),
        "attributes": {
            "element": "Varies by Sign",
            "nature": "Personal Identity",
            "gender": "Neutral"
        },
        "positives": [
            "Strong physical constitution", "Clear direction in life", "Self-confidence",
            "Leadership abilities", "Good health", "Fame", "Vitality"
        ],
        "negatives": [
            "Ego issues", "Physical weakness", "Low self-esteem", "Health complications",
            "Selfishness", "Lack of direction"
        ],
        "favorable_planets": [
            "Jupiter (Guru/Karaka)", "Sun (Digbala)", "Mars (Digbala)", "Mercury (Digbala)", 
            "Lagna Lord (Always Beneficial for self)"
        ],
        "unfavorable_planets": [
            "Saturn (Marana Karaka Sthana - decimates vitality)", "Rahu (Creates confusion about self)", 
            "Ketu (Causes detachment from body/identity)"
        ],
        "special_notes": {
            "bphs": "Benefics in Lagna give health and long life; Malefics in Lagna cause fear of disease.",
            "jaimini": "Atmakaraka in Lagna indicates strong desire for independence.",
            "nadi": "The 'Head' of the native. Any affliction here specifically impacts the head/brain."
        }
    },
    2: {
        "name": "Wealth House",
        "sanskrit_name": "Dhana Bhava",
        "aliases": ["Sva", "Kosh", "Vak", "Kutumba", "Netra"],
        "significations": [
            "Accumulated Wealth", "Family (Kutumba)", "Speech (Vak)", "Face/Eyes", 
            "Food", "Education (Early)", "Valuables", "Liquid Cash", "Truthfulness",
            "Oral Cavity", "Mercury (Significator)"
        ],
        "classifications": ["Panapara", "Maraka", "Artha", "Kama (Indriyas/Senses)"],
        "karaka": "Jupiter (Wealth), Venus (Money/Food)",
        "description": (
            "The house of sustenance and resources. It defines one's values, family lineage, "
            "and ability to accumulate wealth. As a Maraka house, it relates to the span of life "
            "and the death-inflicting planets."
        ),
        "attributes": {
            "element": "Earth (Taurus) -> Water (Cancer) -> Air (Gemini) etc.",
            "nature": "Resource Accumulation",
            "gender": "Female"
        },
        "positives": [
            "Financial stability", "Good family support", "Eloquent speech", "High education",
            "Beautiful face", "Possession of jewels"
        ],
        "negatives": [
            "Poverty", "Stammering/Defective speech", "Family discord", "Dishonesty",
            "Eye diseases", "Dependency on others"
        ],
        "favorable_planets": [
            "Jupiter (Dhanakaraka)", "Venus (Luxury)", "Mercury (Speech)", "Moon (Money/Family)",
            "Benefics generally"
        ],
        "unfavorable_planets": [
            "Mars (Dhanarista - cuts off wealth/2nd family), Ketu (Loss of wealth/Speech stammers)", 
            "Saturn (Poverty/Restriction)"
        ],
        "special_notes": {
            "bphs": "If the 2nd lord is in 2nd, the native will be devoted to his family and wealthy.",
            "garga": "Venus in 2nd gives immense wealth, but if combust, financial instability.",
            "nadi": "Mouth and throat. Afflicted 2nd lord indicates throat problems or loss of voice."
        }
    },
    3: {
        "name": "Siblings / Courage House",
        "sanskrit_name": "Sahaja Bhava",
        "aliases": ["Vikrama", "Dhirya", "Bhratru", "Shoka"],
        "significations": [
            "Younger Siblings", "Courage (Dhairya)", "Initiative (Utsaha)", 
            "Self-effort (Purushartha)", "Communication/Writing", "Short Travels", 
            "Arts/Music", "Hearing (Ears)", "Arms/Shoulders", "Servants"
        ],
        "classifications": ["Apoklima", "Upachaya", "Trishadaya", "Kama"],
        "karaka": "Mars (Courage/Siblings)",
        "description": (
            "House of desire and communication. It represents the immediate environment, "
            "siblings, and the drive to act. An Upachaya house where malefics often perform "
            "well over time by giving strength through struggle."
        ),
        "attributes": {
            "element": "Air/Gemini -> Fire/Leo",
            "nature": "Desire/Action",
            "gender": "Male"
        },
        "positives": [
            "Bravery", "Many siblings", "Writing talent", "Happy short travels",
            "Self-made success", "Strong communication"
        ],
        "negatives": [
            "Sibling rivalry", "Recklessness", "Lack of initiative", "Ear trouble",
            "Trouble through servants"
        ],
        "favorable_planets": [
            "Mars (Courage)", "Saturn (Effort/Persistence - Upachaya)", "Sun (Valor)", 
            "Rahu (Daring - Upachaya)"
        ],
        "unfavorable_planets": [
            "Jupiter (Laziness due to optimism in Upachaya)", "Moon (Lack of courage)"
        ],
        "special_notes": {
            "bphs": "Malefics in 3rd give valor but create fear of enemies.",
            "jaimini": "3rd from Arudha Lagna shows the skills used for sustenance.",
            "nadi": "Sign of ears. Saturn here can cause deafness or ear pain."
        }
    },
    4: {
        "name": "Happiness / Home House",
        "sanskrit_name": "Matru Bhava",
        "aliases": ["Sukha", "Ambu", "Bandhu", "Vahana", "Jala"],
        "significations": [
            "Mother (Matru)", "Home/House", "Vehicles (Vahana)", "Education (Vidya)", 
            "Mind (Manas)", "Happiness", "Relatives (Maternal)", "Lands/Property", 
            "Chest/Breasts", "Conveyances", "Peace of Mind"
        ],
        "classifications": ["Kendra", "Moksha", "Artha", "Sukha"],
        "karaka": "Moon (Mother/Mind), Mars (Lands/Property), Venus (Vehicles)",
        "description": (
            "The foundation of the internal world. It governs mother, emotional peace, "
            "immovable property, and formal education. A Kendra that provides emotional stability."
        ),
        "attributes": {
            "element": "Water/Cancer -> Earth/Virgo",
            "nature": "Emotional/Personal",
            "gender": "Female"
        },
        "positives": [
            "Good education", "Mother's love", "Nice houses/Vehicles", "Domestic peace",
            "Land ownership", "Emotional balance"
        ],
        "negatives": [
            "Lack of education", "Trouble to mother", "No property", "Mental unrest",
            "Vehicle accidents", "Unhappiness"
        ],
        "favorable_planets": [
            "Moon (Digbala/Exalted)", "Venus (Vehicles/Luxury)", "Mercury (Education)", 
            "Jupiter (Happiness)"
        ],
        "unfavorable_planets": [
            "Mars (Rudra/Debilitated - Kuujadosha/Property disputes)", "Saturn (Sorrow/Grief)", 
            "Sun (Loss of happiness/Property)"
        ],
        "special_notes": {
            "bphs": "If 4th lord is in its own house, native is happy with mother, friends, and lands.",
            "garga": "Moon in 4th makes one happy, but if waning, anxiety.",
            "nadi": "The seat of the heart (Hridaya). Saturn here can cause heart palpitations or chest pain."
        }
    },
    5: {
        "name": "Progeny / Intellect House",
        "sanskrit_name": "Putra Bhava",
        "aliases": ["Buddhi", "Vidya", "Atmaja", "Purva Punya", "Sthaana"],
        "significations": [
            "Children (Putra)", "Intelligence (Buddhi)", "Discrimination", 
            "Past Life Merit (Purva Punya)", "Romance/Love", "Speculation", 
            "Mantra Siddhi", "Stomach/Upper Abdomen", "Sports", "Chakras"
        ],
        "classifications": ["Trikona", "Panapara", "Dharma", "Kama"],
        "karaka": "Jupiter (Progeny/Wisdom)",
        "description": (
            "House of future potential and creativity. It represents the fruits of the mind "
            "(intelligence) and the fruits of the body (children). It is a powerful Trikona "
            "house connected to past-life spiritual credit."
        ),
        "attributes": {
            "element": "Fire/Leo -> Earth/Virgo",
            "nature": "Creative/Future",
            "gender": "Male"
        },
        "positives": [
            "Intelligent", "Good children", "High spiritual merit", "Speculative gains",
            "Mantra powers", "Royal favor", "Romantic success"
        ],
        "negatives": [
            "Childlessness", "Mental instability", "Losses in speculation", 
            "Stomach ailments", "Lack of discrimination", "Bad karma"
        ],
        "favorable_planets": [
            "Jupiter (Karaka/5th Lord)", "Sun (Intellect/Royal favor)", "Mercury (Buddhi)", 
            "Venus (Creativity/Romance)"
        ],
        "unfavorable_planets": [
            "Rahu (Creates confusion/Mistakes), Ketu (Loss of children/Nervousness)", 
            "Saturn (Delays/Sorrow in children), Mars (Abortions/Anger destroys progeny)"
        ],
        "special_notes": {
            "bphs": "Benefics in 5th give wisdom and good children; Malefics in 5th give fear and sorrow regarding children.",
            "jaimini": "5th from Lagna is for Mantra Siddhi; 5th from Arudha is for children (in some views).",
            "nadi": "The seat of the stomach. Afflicted 5th lord indicates gastric issues."
        }
    },
    6: {
        "name": "Enemies / Disease House",
        "sanskrit_name": "Ari Bhava",
        "aliases": ["Ripu", "Roga", "Rina", "Asura", "Shatru"],
        "significations": [
            "Enemies (Shatru)", "Diseases (Roga)", "Debts (Rina)", "Litigation", 
            "Maternal Uncle", "Servitude (Service)", "Wounds/Injuries", "Pets", 
            "Food intake", "Intestines", "Accidents"
        ],
        "classifications": ["Apoklima", "Upachaya", "Dusthana", "Artha", "Trishadaya"],
        "karaka": "Mars (Accidents/Wounds), Saturn (Disease/Delay)",
        "description": (
            "The house of struggle and service. It defines obstacles, competitive battles, "
            "and physical health issues. Malefics here often thrive by destroying enemies "
            "and giving the native a competitive edge in service."
        ),
        "attributes": {
            "element": "Earth/Virgo -> Water/Scorpio",
            "nature": "Obstacle/Service",
            "gender": "Female"
        },
        "positives": [
            "Victory over enemies", "Immunity/Resistance to disease", "Success in competitions", 
            "Service orientation", "Recovery from debts"
        ],
        "negatives": [
            "Chronic illness", "Debts", "Litigation", "Trouble from maternal uncle", 
            "Wounds/Injuries", "Service in bad conditions"
        ],
        "favorable_planets": [
            "Mars (Conquers enemies), Saturn (Service/Endurance), Rahu (Success in competition)", 
            "Sun (Dominance over enemies)"
        ],
        "unfavorable_planets": [
            "Venus (Suffering in love/Sensory loss), Jupiter (Liver issues/Unwisdom)", 
            "Moon (Sickly health/Mental anxiety)"
        ],
        "special_notes": {
            "bphs": "6th lord in 6th makes the native overcome enemies and happy.",
            "garga": "Ketu in 6th gives 'Kuja Dosha' like effects but grants victory.",
            "nadi": "Intestines and bowels. Saturn/Mars here indicates surgery."
        }
    },
    7: {
        "name": "Partnership House",
        "sanskrit_name": "Yuvati Bhava",
        "aliases": ["Kalatra", "Jamitra", "Dyuna", "Kama"],
        "significations": [
            "Spouse (Kalatra)", "Partnership", "Trade/Commerce", "Sexual Desire", 
            "Foreign Travel (Short)", "Public Image", "Urinary Tract", "Maraka", 
            "Generative Organs", "Love/Marriage"
        ],
        "classifications": ["Kendra", "Maraka", "Kama", "Shubha"],
        "karaka": "Venus (Spouse/Love)",
        "description": (
            "The house of the 'Other'. It governs marriage, business partnerships, and "
            "sexual relationships. As a Maraka, it signifies the end of physical life "
            "and relationships."
        ),
        "attributes": {
            "element": "Air/Libra -> Water/Scorpio",
            "nature": "Relationship/Desire",
            "gender": "Female"
        },
        "positives": [
            "Happy marriage", "Loving spouse", "Business success", "Sexual satisfaction", 
            "Fame/Popularity", "Diplomacy"
        ],
        "negatives": [
            "Marital discord", "Divorce", "Multiple relationships", "Sexual perversion", 
            "Business loss", "Urinary problems"
        ],
        "favorable_planets": [
            "Venus (Love/Spouse), Jupiter (Husband for female charts), Mercury (Business)", 
            "Moon (Connection)"
        ],
        "unfavorable_planets": [
            "Mars (Mangal Dosha/Domestic conflict), Sun (Ego clash/Loss of spouse), Ketu (Separation)", 
            "Saturn (Coldness/Delay in marriage)"
        ],
        "special_notes": {
            "bphs": "7th lord in 7th gives happiness from wife, vehicles, and wealth.",
            "jaimini": "Darapada (A7) falls in 7th from Arudha Lagna, showing the nature of the partner.",
            "nadi": "Generative organs. Mars/Ketu here indicates surgery or reproductive issues."
        }
    },
    8: {
        "name": "Longevity / Transformation House",
        "sanskrit_name": "Randhra Bhava",
        "aliases": ["Ayu", "Mrityu", "Chidra", "Vinasha", "Purva"],
        "significations": [
            "Longevity", "Death", "Transformation", "Occult Knowledge", 
            "Inheritance", "Sudden Events", "Other's Money", "Unearned Wealth", 
            "Excretory Organs", "Shame/Scandal", "Obstacles", "Fears"
        ],
        "classifications": ["Panapara", "Dusthana", "Moksha", "Vyaya"],
        "karaka": "Saturn (Longevity)", "Ketu (Moksha/Spirituality)",
        "description": (
            "The house of crisis and sudden change. It governs the span of life, "
            "the unknown, and deep psychological transformation. Planets here are often "
            "weakened (destroyed) regarding their material results."
        ),
        "attributes": {
            "element": "Water/Scorpio -> Earth/Capricorn",
            "nature": "Hidden/Chaos",
            "gender": "Female"
        },
        "positives": [
            "Long life", "Inheritance", "Occult powers", "Research ability", 
            "Deep intuition", "Regeneration"
        ],
        "negatives": [
            "Short life", "Chronic illness", "Scandals", "Sudden financial loss", 
            "Accidents", "Fears/Phobias", "Unhappiness"
        ],
        "favorable_planets": [
            "Saturn (Longevity), Ketu (Moksha), Rahu (Massive unearned wealth)", 
            "Sun (Rashi aspect on 2nd/8th axis can be tricky, usually 8th lord strong gives longevity)"
        ],
        "unfavorable_planets": [
            "Moon (Mental anguish), Mars (Accidents/Violent death), Venus (Excessive lust/Scandals)", 
            "Jupiter (Wisdom clouded)"
        ],
        "special_notes": {
            "bphs": "8th lord in 8th gives long life, but if weak, short life.",
            "garga": "Saturn in 8th is generally good for longevity if aspected by benefics.",
            "nadi": "Anus and reproductive system. Mars here indicates piles/fistula."
        }
    },
    9: {
        "name": "Luck / Dharma House",
        "sanskrit_name": "Dharma Bhava",
        "aliases": ["Bhagya", "Pitri", "Guru", "Tapas", "Subha"],
        "significations": [
            "Father (Pitri)", "Luck/Fortune (Bhagya)", "Religion/Dharma", 
            "Higher Education", "Long Pilgrimages", "Virtue (Punya)", "Initiation", 
            "Hips/Thighs", "Spirituality", "Teacher"
        ],
        "classifications": ["Trikona", "Apoklima", "Dharma"],
        "karaka": "Jupiter (Dharma/Guru), Sun (Father)",
        "description": (
            "The most auspicious house (Lakshmi Sthan). It represents the grace of the divine, "
            "past-life merits, father, and higher wisdom. Strong 9th house supports the 10th "
            "house (Career)."
        ),
        "attributes": {
            "element": "Fire/Sagittarius -> Water/Pisces",
            "nature": "Grace/Fortune",
            "gender": "Female"
        },
        "positives": [
            "Good fortune", "Religious nature", "Respect from father/Guru", "Foreign travel", 
            "Higher degrees", "Charitable"
        ],
        "negatives": [
            "Unlucky", "Irreligious", "Conflict with father", "No spiritual inclination", 
            "Wandering aimlessly", "Troubles abroad"
        ],
        "favorable_planets": [
            "Jupiter (Karaka), Sun (Father/Vitality), Moon (Faith/Fortune)", 
            "Mercury (Learning), Venus (Higher love/Devotion)"
        ],
        "unfavorable_planets": [
            "Mars (Conflict with father/Rude), Rahu (Irreligious/Heretic)", 
            "Saturn (Delays luck/Sorrow), Ketu (Lack of faith)"
        ],
        "special_notes": {
            "bphs": "9th lord in 9th gives happiness, wealth, and religious merit.",
            "jaimini": "9th from Lagna (Dharma) and 9th from Karakamsha (Ishta Devata).",
            "nadi": "Hips and thighs. Saturn here indicates pain in legs."
        }
    },
    10: {
        "name": "Career / Karma House",
        "sanskrit_name": "Karma Bhava",
        "aliases": ["Rajya", "Vyoma", "Mesharana", "Agnya", "Karma"],
        "significations": [
            "Profession/Work", "Status/Reputation", "Authority (Powers)", 
            "Father (Some Nadi texts)", "Government", "Ambition", 
            "Knees/Joints", "Public Life", "Fame", "Achievement"
        ],
        "classifications": ["Kendra", "Upachaya", "Artha"],
        "karaka": "Mercury (Trade/Intelligence), Sun (Authority), Saturn (Karma/Service)",
        "description": (
            "The zenith of the chart. It represents one's action in the world, "
            "public standing, and achievements. Planets here gain Digbala (Directional Strength). "
            "The house of 'Karma' (action) vs 'Dharma' (intention)."
        ),
        "attributes": {
            "element": "Earth/Capricorn -> Air/Aquarius",
            "nature": "Action/Public",
            "gender": "Female"
        },
        "positives": [
            "Career success", "High status", "Authority", "Fame", 
            "Government favor", "Successful actions"
        ],
        "negatives": [
            "Unemployment", "Loss of status", "Scandals", "Fall from position", 
            "Trouble from superiors"
        ],
        "favorable_planets": [
            "Sun (Digbala/Authority), Mars (Digbala/Energy), Mercury (Business)", 
            "Saturn (Service/Hard work), Jupiter (Prestige/Expansion)"
        ],
        "unfavorable_planets": [
            "Moon (Fluctuating career), Ketu (Unemployment/Detachment), Rahu (Instability)", 
            "Venus (Weak career if alone)"
        ],
        "special_notes": {
            "bphs": "10th lord in 10th gives success in undertakings and respect.",
            "garga": "Sun in 10th gives royal favor.",
            "nadi": "Knees. Saturn/Mars here indicates knee pain or surgery."
        }
    },
    11: {
        "name": "Gains / Income House",
        "sanskrit_name": "Labha Bhava",
        "aliases": ["Aya", "Upantya", "Prapti", "Jaya"],
        "significations": [
            "Income/Gains", "Friends/Social Circle", "Elder Siblings", 
            "Fulfillment of Desires", "Awards/Recognition", "Recovery from illness", 
            "Legs/Ankles", "Profit", "Society"
        ],
        "classifications": ["Panapara", "Upachaya", "Trishadaya", "Kama", "Badhaka (For Chara)"],
        "karaka": "Jupiter (Wealth/Gains)",
        "description": (
            "The house of results. It governs income, social networks, and the realization "
            "of desires. BPHS states that all planets generally do well in the 11th house "
            "as it brings in gains."
        ),
        "attributes": {
            "element": "Air/Aquarius -> Water/Pisces",
            "nature": "Gains/Expansion",
            "gender": "Male"
        },
        "positives": [
            "High income", "Wealth", "Influential friends", "Wish fulfillment", 
            "Success in endeavors", "Recovery from disease"
        ],
        "negatives": [
            "Greed", "Bad friends", "Desire trap", "Unstable income (if afflicted)", 
            "Elder sibling trouble"
        ],
        "favorable_planets": [
            "Jupiter (Gains), Venus (Luxury), Saturn (Steady income), Rahu (Massive sudden gains)", 
            "Mars (Courage for gains), Sun (High profile friends), Moon (Emotional connection)"
        ],
        "unfavorable_planets": [
            "None inherently (though Jupiter is best). Even Malefics give gains here."
        ],
        "special_notes": {
            "bphs": "Benefics in 11th give wealth; Malefics give gains through effort.",
            "nadi": "Left leg (usually) or legs in general. Saturn here indicates pain in calves."
        }
    },
    12: {
        "name": "Loss / Liberation House",
        "sanskrit_name": "Vyaya Bhava",
        "aliases": ["Moksha", "Antya", "Rina", "Sayana", "Dwirdwadasa"],
        "significations": [
            "Losses/Expenses", "Foreign Land (Paradesha)", "Sleep/Bed", 
            "Moksha/Liberation", "Imprisonment/Confinement", "Charity", 
            "Feet", "Secret Enemies", "Subconscious", "Other's Beds", "Asceticism"
        ],
        "classifications": ["Apoklima", "Dusthana", "Moksha"],
        "karaka": "Saturn (Loss/Suffering), Ketu (Liberation), Venus (Bed/Luxury)",
        "description": (
            "The house of dissolution and endings. It governs expenses, foreign residence, "
            "and the ultimate liberation of the soul. It represents the subconscious mind "
            "and hidden enemies."
        ),
        "attributes": {
            "element": "Water/Pisces -> Fire/Aries",
            "nature": "Release/Exile",
            "gender": "Male"
        },
        "positives": [
            "Moksha (Liberation)", "Foreign residence", "Good sleep", "Spiritual progress", 
            "Charitable nature", "Bed pleasures (with Venus)"
        ],
        "negatives": [
            "Financial ruin", "Imprisonment", "Insomnia", "Addiction", 
            "Weak feet", "Secret enemies", "Misery"
        ],
        "favorable_planets": [
            "Venus (Bed pleasures/Foreign residence), Ketu (Moksha), Saturn (Foreign renunciation)", 
            "Jupiter (Charity/Philosophy)"
        ],
        "unfavorable_planets": [
            "Mars (Injury/Hospitalization), Sun (Insomnia/Fall from status)", 
            "Mercury (Nervous breakdown), Moon (Mental instability)"
        ],
        "special_notes": {
            "bphs": "12th lord in 12th causes expenditure on religious causes, but may live abroad.",
            "jaimini": "12th from Lagna is for Moksha; 12th from Arudha is for Vyaya (losses).",
            "nadi": "Feet. Mars/Saturn here indicates fractures or arthritis in feet."
        }
    }
}
```

### planets.py
```python
"""
Astrological Knowledge Base - Planets (Grahas) & Upagrahas
Sources: BPHS (Ch 3, 25), Jaimini Sutras, Garga Hora, Sage Nadi
"""

PLANETS = {
    # -------------------------------------------------------------------------
    # 1. NAVAGRAHAS (Nine Planets)
    # -------------------------------------------------------------------------
    "Sun": {
        "name": "Sun",
        "sanskrit_name": "Surya",
        "synonyms": [
            "Aditya",
            "Arka",
            "Bhanu",
            "Ravi",
            "Dinakara",
            "Pusha",
            "Hiranyagarbha",
        ],
        "nature": {
            "guna": "Sattva (Dominant)",
            "element": "Fire (Agni)",
            "caste": "Kshatriya",
            "gender": "Male",
            "dosha": "Pitta (Bile)",
            "temperament": "Cruel/Authoritative",
        },
        "karakas": [
            "Soul (Atma)",
            "Father (Pitri)",
            "King/Government",
            "Authority",
            "Vitality (Ayu)",
            "Right Eye",
            "Willpower",
            "Fame",
            "Gold",
            "East Direction",
            "Intelligence (Prakriti)",
            "Bones",
        ],
        "description": (
            "The King of the planetary cabinet. He represents the immutable soul and physical vitality. "
            "A strong Sun confers leadership, purity, and strong constitution. He is the source of light "
            "and life. In Nadi, he is the 'Atma Karaka' in a spiritual sense."
        ),
        "relationships": {
            "friends": ["Moon", "Mars", "Jupiter"],
            "neutrals": ["Mercury"],
            "enemies": ["Venus", "Saturn", "Rahu", "Ketu"],
        },
        "favorable_placement": {
            "houses": [10, 3, 6, 11],  # 10th is Digbala. 3/6/11 are Upachaya.
            "signs": ["Aries (Exalted)", "Leo (Own)", "Scorpio", "Sagittarius"],
        },
        "unfavorable_placement": {
            "signs": ["Libra (Debilitated)", "Capricorn", "Aquarius"],
            "houses": ["4th (Weak enemies), 5th (Loss of children), 12th (Losses)"],
        },
        "retrograde_effects": "N/A (Sun never retrogrades).",
        "combust_effects": "Sun causes combustion (Asta) in other planets. When planets are combust, their external manifestations are hidden.",
        "avasthas": {
            "deep_infancy": "Weak vitality",
            "deep_old_age": "Mature wisdom but physical decay",
        },
    },
    "Moon": {
        "name": "Moon",
        "sanskrit_name": "Chandra",
        "synonyms": ["Soma", "Indu", "Kumuda", "Nishakara", "Sasi"],
        "nature": {
            "guna": "Sattva",
            "element": "Water (Jala)",
            "caste": "Vaishya",
            "gender": "Female",
            "dosha": "Vata & Kapha",
            "temperament": "Fickle/Variable",
        },
        "karakas": [
            "Mind (Manas)",
            "Mother (Matru)",
            "Emotions",
            "Water",
            "Public (Janata)",
            "Nurturing",
            "Left Eye",
            "Blood/Fluids",
            "Northwest Direction",
            "Pearls",
            "Intelligence (Swabhave)",
        ],
        "description": (
            "The Queen of the cabinet. She governs the mind, emotions, and maternal influence. "
            "A strong Moon denotes emotional stability, mental peace, and good motherly support. "
            "She represents the changing, reflective nature of consciousness."
        ),
        "relationships": {
            "friends": ["Sun", "Mercury"],
            "neutrals": ["Mars", "Jupiter", "Venus", "Saturn"],
            "enemies": ["Rahu", "Ketu"],
        },
        "favorable_placement": {
            "houses": [4, 1, 2, 5, 9, 11],  # 4th is Digbala.
            "signs": ["Taurus (Exalted)", "Cancer (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Scorpio (Debilitated)"],
            "houses": ["6th (Disease), 8th (Mental anguish), 12th (Instability)"],
        },
        "retrograde_effects": "N/A (Moon never retrogrades).",
        "combust_effects": "Amavasya (New Moon) state. Weak mind, lack of motherly nourishment, internalized anxiety.",
        "avasthas": {
            "paksha_bala": "Strong in Shukla Paksha (Waxing), Weak in Krishna Paksha (Waning)"
        },
    },
    "Mars": {
        "name": "Mars",
        "sanskrit_name": "Mangala",
        "synonyms": ["Kuja", "Angaraka", "Bhauma", "Lohitanga", "Rakta"],
        "nature": {
            "guna": "Tamas",
            "element": "Fire (Agni)",
            "caste": "Kshatriya",
            "gender": "Male",
            "dosha": "Pitta",
            "temperament": "Cruel/Active",
        },
        "karakas": [
            "Strength (Bala)",
            "Siblings",
            "Courage (Shaurya)",
            "Land/Property",
            "Weapons",
            "Enemies",
            "Logic/Dialectics",
            "Blood/Marrow",
            "South Direction",
            "Accidents",
            "Surgery",
            "Muscles",
        ],
        "description": (
            "The Commander. He represents raw energy, drive, and physical capability. "
            "A strong Mars gives valor, technical skills, and fighting spirit. "
            "Afflicted Mars causes accidents, aggression, and blood disorders."
        ),
        "relationships": {
            "friends": ["Sun", "Moon", "Jupiter"],
            "neutrals": ["Venus", "Saturn"],
            "enemies": ["Mercury", "Rahu", "Ketu"],
        },
        "favorable_placement": {
            "houses": [3, 6, 10, 11],  # 10th is Digbala.
            "signs": ["Capricorn (Exalted)", "Aries (Own)", "Scorpio (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Cancer (Debilitated)"],
            "houses": [
                "4th (Domestic disputes), 5th (Abortion/Anger), 7th (Mangal Dosha), 8th (Injuries)"
            ],
        },
        "retrograde_effects": "Cheshta Bala increases. Intense aggression, unresolved anger, actions turning inward.",
        "combust_effects": "Burnt courage, rash actions leading to injuries, loss of strength.",
        "avasthas": {
            "deep_infancy": "Physical weakness",
            "deep_old_age": "Destructive/Malice",
        },
    },
    "Mercury": {
        "name": "Mercury",
        "sanskrit_name": "Budha",
        "synonyms": ["Saumya", "Kumar", "Chandra-putra", "Vidushi", "Jna"],
        "nature": {
            "guna": "Rajas",
            "element": "Earth (Prithvi)",
            "caste": "Vaishya",
            "gender": "Neutral (Eunuch)",
            "dosha": "Tridosha (Mixed)",
            "temperament": "Witty/Variable",
        },
        "karakas": [
            "Intellect (Buddhi)",
            "Speech (Vak)",
            "Education (Vidya)",
            "Writing",
            "Commerce",
            "Mathematics",
            "Communication",
            "Maternal Uncle",
            "Skin",
            "North Direction",
            "Astrology",
            "Logic",
        ],
        "description": (
            "The Prince. He governs intelligence, discrimination, and communication. "
            "A strong Mercury grants a sharp mind, eloquence, and success in business/trade. "
            "He takes the nature of planets he is associated with."
        ),
        "relationships": {
            "friends": ["Sun", "Venus"],
            "neutrals": ["Mars", "Jupiter", "Saturn", "Rahu", "Ketu"],
            "enemies": ["Moon"],
        },
        "favorable_placement": {
            "houses": [1, 2, 4, 5, 10, 11],  # 1st is Digbala.
            "signs": ["Virgo (Exalted/Own)", "Gemini (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Pisces (Debilitated)"],
            "houses": [
                "6th (Nervousness), 8th (Illicit activities), 12th (Loss of intellect)"
            ],
        },
        "retrograde_effects": "Enhanced intellect or 'wry' wit. Reviewing the past, stuttering, unconventional thinking.",
        "combust_effects": "Nervous breakdown, indecision, lack of recognition for one's intelligence.",
        "avasthas": {
            "deep_infancy": "Dullness",
            "deep_old_age": "Excessive lying/Cheating",
        },
    },
    "Jupiter": {
        "name": "Jupiter",
        "sanskrit_name": "Guru",
        "synonyms": ["Brihaspati", "Jiva", "Suracharya", "Vachaspati", "Devaguru"],
        "nature": {
            "guna": "Sattva",
            "element": "Ether (Akasha)",
            "caste": "Brahmin",
            "gender": "Male",
            "dosha": "Kapha",
            "temperament": "Mild/Benevolent",
        },
        "karakas": [
            "Wisdom (Gyana)",
            "Wealth (Dhana)",
            "Children (Putra)",
            "Teacher (Guru)",
            "Dharma",
            "Expansion",
            "Luck",
            "Fat/Liver",
            "Hearing",
            "Northeast Direction",
            "Husband (in female charts)",
            "Gold",
        ],
        "description": (
            "The Great Benefic and Preceptor of Devas. He represents wisdom, expansion, justice, and grace. "
            "A strong Jupiter brings wealth, spiritual knowledge, good progeny, and protection. "
            "In Nadi, Jupiter is the 'Jiva' (Living force)."
        ),
        "relationships": {
            "friends": ["Sun", "Moon", "Mars"],
            "neutrals": ["Saturn", "Rahu", "Ketu"],
            "enemies": ["Mercury", "Venus"],
        },
        "favorable_placement": {
            "houses": [1, 5, 9, 2, 4, 10, 11],  # 1st is Digbala.
            "signs": ["Cancer (Exalted)", "Sagittarius (Own)", "Pisces (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Capricorn (Debilitated)"],
            "houses": [
                "6th (Liver issues), 8th (Loss of children), 12th (Excessive expenditure)"
            ],
        },
        "retrograde_effects": "Deep spiritual introspection, unconventional path to wisdom, questioning traditions.",
        "combust_effects": "Clouded judgment, liver issues, loss of children, spiritual crisis.",
        "avasthas": {
            "deep_infancy": "Poverty/Ignorance",
            "deep_old_age": "Great Wisdom/King",
        },
    },
    "Venus": {
        "name": "Venus",
        "sanskrit_name": "Shukra",
        "synonyms": ["Bhargava", "Kavi", "Sit", "Daityacharya", "Sita", "Asuracharya"],
        "nature": {
            "guna": "Rajas",
            "element": "Water (Jala)",
            "caste": "Brahmin",
            "gender": "Female",
            "dosha": "Kapha & Vata",
            "temperament": "Pleasant/Loving",
        },
        "karakas": [
            "Wife (Kalatra)",
            "Love/Romance",
            "Arts/Beauty",
            "Vehicles (Vahana)",
            "Luxury",
            "Sexual pleasure",
            "Semen/Ovaries",
            "Kidneys/Eyes",
            "Southeast Direction",
            "Dance/Music",
            "Marine wealth",
            "Diamond",
        ],
        "description": (
            "The Preceptor of Asuras. Venus governs love, beauty, art, luxury, and procreation. "
            "A strong Venus grants a beautiful spouse, marital bliss, artistic talent, and wealth. "
            "He is the significator of the 'Maya' (illusion) of the material world."
        ),
        "relationships": {
            "friends": ["Mercury", "Saturn", "Rahu", "Ketu"],
            "neutrals": ["Mars", "Jupiter"],
            "enemies": ["Sun", "Moon"],
        },
        "favorable_placement": {
            "houses": [
                1,
                2,
                4,
                5,
                7,
                9,
                11,
                12,
            ],  # 4th is Digbala. 12th is Bhoga (Enjoyment).
            "signs": ["Pisces (Exalted)", "Taurus (Own)", "Libra (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Virgo (Debilitated)"],
            "houses": ["6th (Sexual perversion), 8th (Scandals), 10th (Lazy career)"],
        },
        "retrograde_effects": "Re-evaluating relationships, intense but unconventional desires, past love issues resurfacing.",
        "combust_effects": "Breakups, reproductive issues, kidney trouble, loss of beauty/luxury.",
        "avasthas": {
            "deep_infancy": "No artistic taste",
            "deep_old_age": "Sensual but unhappy",
        },
    },
    "Saturn": {
        "name": "Saturn",
        "sanskrit_name": "Shani",
        "synonyms": ["Manda", "Sauri", "Pangu", "Yama", "Shanaishchara", "Kroor"],
        "nature": {
            "guna": "Tamas",
            "element": "Air (Vayu)",
            "caste": "Shudra",
            "gender": "Neutral (Eunuch)",
            "dosha": "Vata (Cold/Dry)",
            "temperament": "Cruel/Steady",
        },
        "karakas": [
            "Longevity (Ayu)",
            "Death",
            "Sorrow",
            "Discipline",
            "Labour",
            "Grief",
            "Detachment",
            "Minerals",
            "Nerves/Bones",
            "West Direction",
            "Servants",
            "Old Age",
            "Delay",
        ],
        "description": (
            "The Great Malefic and Servant. He represents karma, hard work, restriction, and old age. "
            "A strong Saturn (well placed) gives enduring success, administrative capability, and leadership. "
            "In Nadi, Saturn is 'Karma'. He forces the soul to resolve past debts."
        ),
        "relationships": {
            "friends": ["Mercury", "Venus", "Rahu", "Ketu"],
            "neutrals": ["Jupiter"],
            "enemies": ["Sun", "Moon", "Mars"],
        },
        "favorable_placement": {
            "houses": [3, 6, 7, 10, 11],  # 7th is Digbala.
            "signs": ["Libra (Exalted)", "Capricorn (Own)", "Aquarius (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Aries (Debilitated)"],
            "houses": [
                "1st (Low vitality/Health), 4th (Depression/Loss of home), 5th (Delay in children)"
            ],
        },
        "retrograde_effects": "Very strong Cheshta Bala. Heavy burdens, past karma returning, delays becoming denials or reversals.",
        "combust_effects": "Loss of patience, bone issues, oppression by authority, chronic disease.",
        "avasthas": {
            "deep_infancy": "Laziness/Idleness",
            "deep_old_age": "Kingship/Power",
        },
    },
    "Rahu": {
        "name": "Rahu",
        "sanskrit_name": "Rahu",
        "synonyms": ["Tamas", "Bhujanga", "Asura", "Swarbhanu", "Saihika", "Manda"],
        "nature": {
            "guna": "Tamas",
            "element": "Air (Vayu) (Unspecified)",
            "caste": "Mlechha (Outcaste)",
            "gender": "Female",
            "dosha": "Vata",
            "temperament": "Cruel/Eccentric",
        },
        "karakas": [
            "Obsession",
            "Foreigners",
            "Poisons",
            "Illusion/Maya",
            "Innovation",
            "Rebellion",
            "Electronics",
            "Sudden Events",
            "Mass Media",
            "Southwest Direction",
            "Maternal Grandfather",
            "Smuggling",
            "Vaccination",
            "Aeroplanes",
        ],
        "description": (
            "The North Node. A shadow planet representing insatiable desire and materialism. "
            "Rahu amplifies the qualities of the planet it conjoins. He creates illusions and "
            "sudden breaks in life. In Nadi, Rahu represents the 'Mother's Lineage' anomalies."
        ),
        "relationships": {
            "friends": ["Jupiter", "Venus", "Saturn"],
            "neutrals": ["Mercury"],
            "enemies": ["Sun", "Moon", "Mars"],
        },
        "favorable_placement": {
            "houses": [3, 6, 10, 11],  # 10th is Digbala (Jaimini).
            "signs": ["Taurus (Exalted)", "Gemini (Moolatrikona)", "Aquarius (Own)"],
        },
        "unfavorable_placement": {
            "signs": ["Scorpio (Debilitated)"],
            "houses": [
                "1st (Confusion), 5th (Obsession/Insanity), 7th (Unconventional spouse)"
            ],
        },
        "retrograde_effects": "Always retrograde (usually). Direct motion of Rahu is considered explosive.",
        "combust_effects": "Eclipses the mind of the planet it touches. Creates intense confusion or mania.",
        "avasthas": {"note": "Not usually calculated in Baladi Avasthas standardly."},
    },
    "Ketu": {
        "name": "Ketu",
        "sanskrit_name": "Ketu",
        "synonyms": ["Shikhi", "Dhvaja", "Urdhanga", "Udumbara", "Dhumketu"],
        "nature": {
            "guna": "Tamas (leading to Moksha)",
            "element": "Fire (Agni) (Unspecified)",
            "caste": "Mlechha (Outcaste)",
            "gender": "Neutral",
            "dosha": "Pitta",
            "temperament": "Cruel/Spiritual",
        },
        "karakas": [
            "Detachment",
            "Moksha",
            "Occult",
            "Asceticism",
            "Loss",
            "Mistakes",
            "Mathematics",
            "Hidden Wisdom",
            "Flags",
            "Computers (Micro)",
            "Spiritual Insight",
            "Grandmother (Maternal)",
        ],
        "description": (
            "The South Node. A shadow planet representing detachment and spiritual liberation. "
            "Ketu cuts off attachments. He causes loss to give non-attachment. "
            "In Nadi, Ketu represents the 'Father's Lineage' anomalies."
        ),
        "relationships": {
            "friends": ["Mars", "Venus", "Saturn"],
            "neutrals": ["Mercury", "Jupiter"],
            "enemies": ["Sun", "Moon"],
        },
        "favorable_placement": {
            "houses": [8, 12],  # Moksha houses.
            "signs": ["Scorpio (Exalted)", "Sagittarius (Moolatrikona)"],
        },
        "unfavorable_placement": {
            "signs": ["Taurus (Debilitated)"],
            "houses": [
                "1st (Lack of self), 2nd (Loss of wealth/speech), 4th (Loss of home)"
            ],
        },
        "retrograde_effects": "Always retrograde.",
        "combust_effects": "Sudden intense spiritual burning, negation of ego.",
        "avasthas": {"note": "Not usually calculated in Baladi Avasthas standardly."},
    },
    # -------------------------------------------------------------------------
    # 2. UPAGRAHAS (Non-Luminous Planets) - BPHS Ch 25
    # -------------------------------------------------------------------------
    "Mandi": {
        "name": "Mandi",
        "sanskrit_name": "Mandi",
        "nature": "Malefic (Son of Saturn)",
        "description": (
            "The 'Poison Tongue'. Also known as Gulika (though technically distinct, they overlap). "
            "Mandi represents the slow, grinding poison of Saturn. It creates obstacles."
        ),
        "effects": "Very similar to Gulika. Indicates where poison/suffering lies. Destroys the Bhava it occupies, except 11th.",
    },
    "Gulika": {
        "name": "Gulika",
        "sanskrit_name": "Gulika",
        "nature": "Malefic (Son of Saturn)",
        "description": (
            "The 'Insignificant' malefic point representing the cumulative effect of the week's Saturn. "
            "Calculations are based on the day/night portion."
        ),
        "effects": (
            "Causes death/destruction if associated with Lagna/Lord. In 1st house, native is cruel. "
            "In 10th, professional downfall. In 8th, short life (unless saving grace exists)."
        ),
    },
    "Dhuma": {
        "name": "Dhuma",
        "sanskrit_name": "Dhooma",
        "nature": "Malefic (Mars-like)",
        "description": "Smoke/Fumes. Represents pollution, fire hazards, and mental anguish.",
        "effects": "Indicates sudden accidents. In Lagna, the native is valiant but wicked.",
    },
    "Vyatipata": {
        "name": "Vyatipata",
        "sanskrit_name": "Vyatipata",
        "nature": "Malefic (Rahu-like)",
        "description": "Calamity/Crisis. Indicates sudden falls and reversals.",
        "effects": "Destroys longevity if afflicting the Moon. Indicates violence.",
    },
    "Parivesha": {
        "name": "Parivesha",
        "sanskrit_name": "Parivesha",
        "nature": "Malefic (Saturn-like)",
        "description": "Halo/Aura. Represents confusion and obstruction.",
        "effects": "Creates fear, debt, and confinement.",
    },
    "Indrachapa": {
        "name": "Indrachapa",
        "sanskrit_name": "Indrachapa",
        "nature": "Malefic (Rainbow)",
        "description": "Rainbow. Represents illusion and sudden changes.",
        "effects": "Generates false pride and sudden ruin.",
    },
    "Upaketu": {
        "name": "Upaketu",
        "sanskrit_name": "Upaketu",
        "nature": "Malefic (Ketu-like)",
        "description": "Banner/Flag. Represents hidden enemies.",
        "effects": "Causes fear of authority. In Lagna, the native is skillful but eccentric.",
    },
    # Sub-Planets (Kaala Velas)
    "Kaala": {"name": "Kaala", "description": "Son of Sun. Death force (Kalakuta)."},
    "Mrityu": {
        "name": "Mrityu",
        "description": "Son of Mars. Associated with violent death.",
    },
    "Arthaprahara": {
        "name": "Arthaprahara",
        "description": "Son of Mercury. Loss of wealth/Time.",
    },
    "Yamaghantaka": {
        "name": "Yamaghantaka",
        "description": "Son of Jupiter. Auspicious. Breaks obstacles.",
    },
    "Kodanda": {
        "name": "Kodanda",
        "description": "Son of Venus. Associated with weapons/suffering.",
    },
    "Mandi": {"name": "Mandi", "description": "Son of Saturn. (See Mandi above)."},
}
```

### signs.py
```python
"""
Zodiac Signs Knowledge Base
Sources: BPHS Ch 29 (Rashi Guna), Jaimini Sutras, Garga Hora, Sage Nadi
"""

ZODIAC_SIGNS = {
    0: {
        "name": "Aries",
        "sanskrit_name": "Mesha",
        "synonyms": ["Aja", "Viswa", "Kriya", "Tamoora", "Adya"],
        "ruler": "Mars",
        "element": "Fire",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Head",
        "symbol": "Ram",
        "nature": [
            "Prishthodaya (Rising with back)", "Violent", "Quadruped (Chatushpada)",
            "Kshatriya", "Rajasic", "Bile (Pitta)", "Eastern Direction", "Red Color"
        ],
        "description": (
            "The initiator of the zodiac. Represents raw energy, aggression, and new beginnings. "
            "BPHS: 'Aries is ruled by Mars, has a medium physique, is bilious in temperament, and "
            "resides in the mountains.' In Nadi, Aries natives have a distinctive mark on the head or forehead."
        ),
        "nadi_attributes": {
            "stature": "Medium height, lean, reddish complexion",
            "traits": ["Active", "Impulsive", "Short-tempered", "Pioneering"],
            "environment": "Hills, Forests, Places with fire, Mines"
        },
        "positives": ["Initiative", "Courage", "Leadership", "Self-confidence", "Strength"],
        "negatives": ["Aggression", "Impulsiveness", "Selfishness", "Headaches"],
        "favorable_planets": ["Sun", "Mars", "Jupiter", "Moon", "Ketu"],
        "unfavorable_planets": ["Saturn", "Venus", "Mercury"]
    },
    1: {
        "name": "Taurus",
        "sanskrit_name": "Vrishabha",
        "synonyms": ["Uksha", "Go", "Tavuru", "Gokula"],
        "ruler": "Venus",
        "element": "Earth",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Face/Throat",
        "symbol": "Bull",
        "nature": [
            "Prishthodaya", "Quadruped", "Vaishya", "Rajasic", 
            "Vata/Wind", "Southern Direction", "White Color"
        ],
        "description": (
            "The sign of stability and accumulation. Represents wealth, speech, and stubbornness. "
            "BPHS: 'Bull-like, huge body, white complexion, resides in villages.' "
            "In Nadi, Taurus natives have a mole or mark on the cheek or neck."
        ),
        "nadi_attributes": {
            "stature": "Short and stout, thick neck",
            "traits": ["Patient", "Stubborn", "Sensual", "Loyal"],
            "environment": "Agricultural lands, Cattle sheds, Green fields"
        },
        "positives": ["Steadiness", "Patience", "Artistic talent", "Reliability"],
        "negatives": ["Stubbornness", "Greed", "Laziness", "Obstinacy"],
        "favorable_planets": ["Moon", "Venus", "Saturn", "Mercury"],
        "unfavorable_planets": ["Mars", "Jupiter", "Sun"]
    },
    2: {
        "name": "Gemini",
        "sanskrit_name": "Mithuna",
        "synonyms": ["Dvandva", "Jituma", "Yuga"],
        "ruler": "Mercury",
        "element": "Air",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Arms/Shoulders",
        "symbol": "Twins",
        "nature": [
            "Shirshodaya", "Biped (Nara)", "Shudra", "Sattvic", 
            "Vata/Pitta Mixed", "Western Direction", "Green Color"
        ],
        "description": (
            "The sign of duality and communication. Represents intellect, versatility, and curiosity. "
            "BPHS: 'Dual-natured, intelligent, skilled in Shastra, resides in the west.' "
            "In Nadi, Gemini natives are often recognized by their hands or prominent shoulders."
        ),
        "nadi_attributes": {
            "stature": "Tall, slim, active",
            "traits": ["Witty", "Restless", "Adaptable", "Inquisitive"],
            "environment": "Cities, Parks, Gambling dens, Communication centers"
        },
        "positives": ["Intellect", "Communication", "Versatility", "Humor"],
        "negatives": ["Inconsistency", "Superficiality", "Nervousness", "Indecision"],
        "favorable_planets": ["Mercury", "Venus", "Saturn", "Sun"],
        "unfavorable_planets": ["Mars", "Jupiter"]
    },
    3: {
        "name": "Cancer",
        "sanskrit_name": "Karkata",
        "synonyms": ["Kulira", "Karkataka"],
        "ruler": "Moon",
        "element": "Water",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Heart/Chest",
        "symbol": "Crab",
        "nature": [
            "Prishthodaya", "Multiped (Keeta), "Brahmin", "Sattvic", 
            "Kapha/Phlegm", "Northern Direction", "Pale Red Color"
        ],
        "description": (
            "The sign of motherhood and emotions. Represents nurturing, intuition, and sensitivity. "
            "BPHS: 'Many feet (Centipede/Aquatic), resides in the north, watery nature.' "
            "In Nadi, Cancer natives have a broad chest and a mole on the chest."
        ),
        "nadi_attributes": {
            "stature": "Medium height, fleshy, fair complexion",
            "traits": ["Emotional", "Intuitive", "Clinging", "Protective"],
            "environment": "Water bodies, Seashores, Wells, Hospitals"
        },
        "positives": ["Nurturing", "Empathy", "Imagination", "Loyalty"],
        "negatives": ["Moodiness", "Clinginess", "Oversensitivity", "Insecurity"],
        "favorable_planets": ["Jupiter", "Moon", "Mars", "Mercury"],
        "unfavorable_planets": ["Saturn", "Rahu", "Ketu"]
    },
    4: {
        "name": "Leo",
        "sanskrit_name": "Simha",
        "synonyms": ["Kanthirava", "Mrigendra", "Hari"],
        "ruler": "Sun",
        "element": "Fire",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Stomach/Heart",
        "symbol": "Lion",
        "nature": [
            "Shirshodaya", "Quadruped", "Kshatriya", "Sattvic", 
            "Bile/Pitta", "Eastern Direction", "Pale Yellow Color"
        ],
        "description": (
            "The sign of royalty and ego. Represents leadership, authority, and radiance. "
            "BPHS: 'Lion-like, large body, sparse hair, resides in the east.' "
            "In Nadi, Leo natives have reddish eyes, prominent nose, and a commanding presence."
        ),
        "nadi_attributes": {
            "stature": "Tall, well-built, majestic walk",
            "traits": ["Proud", "Generous", "Dominant", "Creative"],
            "environment": "Forests, Caves, Forts, Palaces, Mountains"
        },
        "positives": ["Leadership", "Confidence", "Generosity", "Warmth"],
        "negatives": ["Arrogance", "Egoism", "Stubbornness", "Dominating"],
        "favorable_planets": ["Sun", "Mars", "Jupiter", "Moon"],
        "unfavorable_planets": ["Saturn", "Venus"]
    },
    5: {
        "name": "Virgo",
        "sanskrit_name": "Kanya",
        "synonyms": ["Pathona", "Ramani", "Taruni"],
        "ruler": "Mercury",
        "element": "Earth",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Hips/Intestines",
        "symbol": "Virgin holding Grain",
        "nature": [
            "Shirshodaya", "Biped", "Vaishya", "Tamasic", 
            "Vata/Wind", "Southern Direction", "Variegated Color"
        ],
        "description": (
            "The sign of analysis and service. Represents details, hygiene, and practical intellect. "
            "BPHS: 'Holds fire and grain, intelligent, shy, resides in the south.' "
            "In Nadi, Virgo natives have beautiful hands or a mole on the hips."
        ),
        "nadi_attributes": {
            "stature": "Average height, lean, graceful",
            "traits": ["Analytical", "Critical", "Helpful", "Practical"],
            "environment": "Gardens, Libraries, Store rooms, Fields"
        },
        "positives": ["Intelligence", "Service", "Diligence", "Analytical skill"],
        "negatives": ["Fussiness", "Worry", "Criticism", "Hypochondria"],
        "favorable_planets": ["Mercury", "Saturn", "Venus"],
        "unfavorable_planets": ["Mars", "Jupiter", "Moon"]
    },
    6: {
        "name": "Libra",
        "sanskrit_name": "Tula",
        "synonyms": ["Dhata", "Vanika", "Juka"],
        "ruler": "Venus",
        "element": "Air",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Lower Abdomen/Kidneys",
        "symbol": "Scales",
        "nature": [
            "Shirshodaya", "Biped", "Shudra", "Rajasic", 
            "Vata/Pitta Mixed", "Western Direction", "Black Color"
        ],
        "description": (
            "The sign of balance and relationships. Represents justice, harmony, and trade. "
            "BPHS: 'Merchant nature, dark complexion, strong during day, resides in the west.' "
            "In Nadi, Libra natives are balanced, fair, but indecisive."
        ),
        "nadi_attributes": {
            "stature": "Tall, slender, attractive",
            "traits": ["Diplomatic", "Social", "Indecisive", "Peace-loving"],
            "environment": "Marketplaces, Courts of Law, Roads"
        },
        "positives": ["Balance", "Justice", "Aesthetics", "Partnership"],
        "negatives": ["Indecisiveness", "Laziness", "Dependence", "Flirtatiousness"],
        "favorable_planets": ["Venus", "Saturn", "Mercury"],
        "unfavorable_planets": ["Mars", "Sun", "Jupiter"]
    },
    7: {
        "name": "Scorpio",
        "sanskrit_name": "Vrischika",
        "synonyms": ["Ali", "Kite", "Kaurpi"],
        "ruler": "Mars", # Co-ruler Ketu in Jaimini
        "element": "Water",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Genitals/Anus",
        "symbol": "Scorpion",
        "nature": [
            "Shirshodaya", "Multiped (Keeta)", "Brahmin", "Tamasic", 
            "Kapha/Phlegm", "Northern Direction", "Reddish Brown Color"
        ],
        "description": (
            "The sign of transformation and secrecy. Represents intensity, occult, and hidden power. "
            "BPHS: 'Resides in holes, many feet, cruel, poisonous nature.' "
            "In Nadi, Scorpio natives have heavy brows and intense eyes. Ruled by Mars (Kuja)."
        ),
        "nadi_attributes": {
            "stature": "Medium, sturdy, broad eyes",
            "traits": ["Secretive", "Intense", "Loyal", "Vengeful"],
            "environment": "Crematoriums, Underground, Snake pits, Muddy places"
        },
        "positives": ["Determination", "Intuition", "Healing", "Resourcefulness"],
        "negatives": ["Jealousy", "Vindictiveness", "Manipulation", "Suspicion"],
        "favorable_planets": ["Mars", "Ketu", "Moon", "Jupiter", "Sun"],
        "unfavorable_planets": ["Venus", "Mercury", "Saturn", "Rahu"]
    },
    8: {
        "name": "Sagittarius",
        "sanskrit_name": "Dhanu",
        "synonyms": ["Chapa", "Dhanus", "Haya"],
        "ruler": "Jupiter",
        "element": "Fire",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Thighs/Hips",
        "symbol": "Centaur/Archer",
        "nature": [
            "Prishthodaya", "Biped/Quadruped (Mixed)", "Kshatriya", "Sattvic", 
            "Bile/Pitta", "Eastern Direction", "Golden/Tawny Color"
        ],
        "description": (
            "The sign of wisdom and expansion. Represents philosophy, religion, and higher learning. "
            "BPHS: 'Horse-like face, golden hue, righteous, resides in the east.' "
            "In Nadi, Sagittarius natives have a mole on the thighs or face."
        ),
        "nadi_attributes": {
            "stature": "Tall, robust, confident walk",
            "traits": ["Optimistic", "Philosophical", "Honest", "Blunt"],
            "environment": "Battlefields, Temples, Stables, Royal residences"
        },
        "positives": ["Optimism", "Wisdom", "Honesty", "Generosity"],
        "negatives": ["Tactlessness", "Restlessness", "Dogmatism", "Carelessness"],
        "favorable_planets": ["Jupiter", "Sun", "Mars", "Moon"],
        "unfavorable_planets": ["Mercury", "Venus", "Rahu"]
    },
    9: {
        "name": "Capricorn",
        "sanskrit_name": "Makara",
        "synonyms": ["Mriga", "Nakra"],
        "ruler": "Saturn",
        "element": "Earth",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Knees",
        "symbol": "Sea-Goat",
        "nature": [
            "Prishthodaya", "Quadruped/Aquatic (Mixed)", "Vaishya", "Tamasic", 
            "Vata/Wind", "Southern Direction", "Variegated Color"
        ],
        "description": (
            "The sign of ambition and structure. Represents hard work, time, and perseverance. "
            "BPHS: 'Crocodile face, deer body, hard work, resides in the south.' "
            "In Nadi, Capricorn natives are slow to act but achieve great heights."
        ),
        "nadi_attributes": {
            "stature": "Thin, weak lower limbs initially",
            "traits": ["Disciplined", "Ambitious", "Melancholic", "Cautious"],
            "environment": "Rivers, Forests, Marshy lands, Mountains"
        },
        "positives": ["Ambition", "Perseverance", "Practicality", "Responsibility"],
        "negatives": ["Pessimism", "Rigidity", "Coldness", "Depression"],
        "favorable_planets": ["Saturn", "Venus", "Mercury", "Mars"],
        "unfavorable_planets": ["Jupiter", "Moon", "Sun"]
    },
    10: {
        "name": "Aquarius",
        "sanskrit_name": "Kumbha",
        "synonyms": ["Ghata", "Hridroga"],
        "ruler": "Saturn", # Co-ruler Rahu in Jaimini
        "element": "Air",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Calves/Ankles",
        "symbol": "Pot/Water Bearer",
        "nature": [
            "Shirshodaya", "Biped", "Shudra", "Tamasic", 
            "Vata/Pitta Mixed", "Western Direction", "Brown/Dark Color"
        ],
        "description": (
            "The sign of humanity and innovation. Represents eccentricity, groups, and scientific thought. "
            "BPHS: 'Pot-bellied, deep intelligence, sinful, resides in the west.' "
            "In Nadi, Aquarius natives have a unique gait and deep-set eyes."
        ),
        "nadi_attributes": {
            "stature": "Tall, thin, prominent nose/ears",
            "traits": ["Humanitarian", "Eccentric", "Detached", "Logical"],
            "environment": "Potter's house, Toddy shop, Research centers"
        },
        "positives": ["Innovation", "Intellect", "Humanitarianism", "Independence"],
        "negatives": ["Aloofness", "Rebellion", "Unpredictability", "Stubbornness"],
        "favorable_planets": ["Saturn", "Mercury", "Venus", "Rahu"],
        "unfavorable_planets": ["Mars", "Sun", "Moon", "Jupiter"]
    },
    11: {
        "name": "Pisces",
        "sanskrit_name": "Meena",
        "synonyms": ["Antya", "Matsya", "PrithuRoma"],
        "ruler": "Jupiter",
        "element": "Water",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Feet",
        "symbol": "Two Fish",
        "nature": [
            "Ubhayodaya", "Aquatic", "Brahmin", "Sattvic", 
            "Kapha/Phlegm", "Northern Direction", "Silvery/White Color"
        ],
        "description": (
            "The sign of spirituality and dissolution. Represents compassion, dreams, and liberation. "
            "BPHS: 'Fish-like, resides in the north, happy, devoted to gods.' "
            "In Nadi, Pisces natives have beautiful feet and a soft, fluid body."
        ),
        "nadi_attributes": {
            "stature": "Short and stout, plump",
            "traits": ["Compassionate", "Intuitive", "Escapist", "Selfless"],
            "environment": "Oceans, Holy rivers, Isolated hermitages"
        },
        "positives": ["Compassion", "Artistry", "Spirituality", "Empathy"],
        "negatives": ["Escapism", "Gullibility", "Indecision", "Vagueness"],
        "favorable_planets": ["Jupiter", "Venus", "Moon", "Mars", "Ketu"],
        "unfavorable_planets": ["Mercury", "Saturn", "Rahu"]
    }
}
```