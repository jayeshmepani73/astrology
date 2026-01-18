
"""
Favourable Points Module.
Calculates Lucky Numbers, Stones, Days, etc. based on Lagna and Rasi.
"""

from astrology.constants import SIGN_LORDS

# Planet Constants
PLANET_NUMBERS = {
    "Sun": 1, "Moon": 2, "Jupiter": 3, "Rahu": 4, 
    "Mercury": 5, "Venus": 6, "Ketu": 7, "Saturn": 8, "Mars": 9
}

PLANET_DAYS = {
    "Sun": "Sunday", "Moon": "Monday", "Mars": "Tuesday", "Mercury": "Wednesday",
    "Jupiter": "Thursday", "Venus": "Friday", "Saturn": "Saturday"
}

PLANET_GEMS = {
    "Sun": "Ruby", "Moon": "Pearl", "Mars": "Red Coral", "Mercury": "Emerald",
    "Jupiter": "Yellow Sapphire", "Venus": "Diamond", "Saturn": "Blue Sapphire",
    "Rahu": "Hessonite", "Ketu": "Cat's Eye"
}

# Authentic Gemstone Metals (Researched from Vedic Astrology Sources)
PLANET_METALS = {
    'Sun': 'Gold',      # Ruby: Gold/Copper (Gold is primary)
    'Moon': 'Silver',   # Pearl: Silver
    'Mars': 'Copper',   # Red Coral: Gold/Copper (Copper for Mars)
    'Mercury': 'Gold',  # Emerald: Gold (primary), Silver alternative
    'Jupiter': 'Gold',  # Yellow Sapphire: Gold
    'Venus': 'Silver',  # Diamond: Platinum/White Gold/Silver
    'Saturn': 'Iron',    # Blue Sapphire: Silver/Iron/White Gold
    "Rahu": "Lead", "Ketu": "Lead" # or Multi-metal
}

# Authentic Gemstone Fingers (Researched from Vedic Astrology Sources)
PLANET_FINGERS = {
    'Sun': 'Ring Finger',       # Ring finger (Anamika)
    'Moon': 'Little Finger',    # Little finger (Kanishtha)
    'Mars': 'Ring Finger',      # Ring finger (Anamika)
    'Mercury': 'Little Finger', # Little finger (Kanishtha)
    'Jupiter': 'Index Finger',  # Index finger (Tarjani)
    'Venus': 'Middle Finger',   # Middle finger (Madhyama) - Saturn rapport
    'Saturn': 'Middle Finger'   # Middle finger (Madhyama)
}

# Authentic Lucky Days per Ascendant (Researched from Vedic Astrology)
LUCKY_DAYS_PER_ASCENDANT = {
    0: "Tuesday, Saturday",      # Aries
    1: "Wednesday, Friday",      # Taurus
    2: "Monday, Wednesday",      # Gemini
    3: "Monday, Thursday",       # Cancer
    4: "Sunday, Friday",         # Leo
    5: "Wednesday, Saturday",    # Virgo
    6: "Friday, Saturday",       # Libra
    7: "Tuesday, Thursday",      # Scorpio
    8: "Thursday, Sunday",       # Sagittarius
    9: "Saturday, Tuesday",      # Capricorn
    10: "Sunday, Wednesday",     # Aquarius
    11: "Thursday, Monday"       # Pisces
}

# Yogakaraka / Most Auspicious Planets per Ascendant (Deep Research-Verified)
# True Yogakaraka = Planet ruling BOTH Kendra (1,4,7,10) AND Trikona (1,5,9)
# If list: Multiple benefic planets | If None: No true Yogakaraka (use best benefic)
YOGAKARAKA_MAP = {
    0: None,             # Aries - NO Yogakaraka (Sun=5th, Jupiter=9th, Moon=4th benefics)
    1: "Saturn",         # Taurus - TRUE: Saturn rules 9th & 10th
    2: None,             # Gemini - NO Yogakaraka (Venus=5th best benefic)
    3: "Mars",           # Cancer - TRUE: Mars rules 5th & 10th
    4: "Mars",           # Leo - TRUE: Mars rules 4th & 9th
    5: None,             # Virgo - NO Yogakaraka (Venus=2nd&9th best benefic)
    6: "Saturn",         # Libra - TRUE: Saturn rules 4th & 5th
    7: None,             # Scorpio - NO single (Moon=9th, Sun=10th, Jupiter=5th)
    8: None,             # Sagittarius - NO Yogakaraka (Sun=9th, Mars=5th benefics)
    9: "Venus",          # Capricorn - TRUE: Venus rules 5th & 10th
    10: "Venus",         # Aquarius - TRUE: Venus rules 4th & 9th
    11: ["Mars", "Moon"] # Pisces - MULTIPLE: Mars=9th, Moon=5th lords
}

# Fallback benefics for Ascendants with no true Yogakaraka
BEST_BENEFIC_FALLBACK = {
    0: "Sun",      # Aries - Sun is 5th lord (Trikona)
    2: "Venus",    # Gemini - Venus is 5th lord (Trikona)
    5: "Venus",    # Virgo - Venus is 9th lord (Trikona)
    7: "Jupiter",  # Scorpio - Jupiter is 5th lord (Trikona)
    8: "Sun"       # Sagittarius - Sun is 9th lord (Trikona)
}

FRIENDLY_SIGNS_MAP = {
    "Saturn": ["Gemini", "Virgo", "Aquarius", "Taurus", "Libra"], # Saturn/Merc/Ven friends
    "Venus": ["Gemini", "Virgo", "Capricorn", "Aquarius", "Libra"],
    "Mars": ["Leo", "Sagittarius", "Pisces"],
    "Jupiter": ["Aries", "Leo", "Scorpio"],
    "Sun": ["Aries", "Leo", "Sagittarius"],
    "Moon": ["Cancer", "Leo"], # ?
    "Mercury": ["Taurus", "Libra", "Leo"]
}

# Chaldean Numerology Values
CHALDEAN_MAP = {
    'A': 1, 'I': 1, 'J': 1, 'Q': 1, 'Y': 1,
    'B': 2, 'K': 2, 'R': 2,
    'C': 3, 'G': 3, 'L': 3, 'S': 3,
    'D': 4, 'M': 4, 'T': 4,
    'E': 5, 'H': 5, 'N': 5, 'X': 5,
    'U': 6, 'V': 6, 'W': 6,
    'O': 7, 'Z': 7,
    'F': 8, 'P': 8
}

def get_numerology(name, day, month, year):
    """
    Calculates Numerology: Name, Radical, Destiny.
    """
    def reduce_digit(n):
        while n > 9:
            n = sum(int(d) for d in str(n))
        return n
        
    # Radical (Day)
    radical_num = reduce_digit(day)
    radical_ruler = PLANET_NUMBERS.keys() # Search manually?
    # Reverse map number to planet for Ruler
    ruler_map = {v: k for k, v in PLANET_NUMBERS.items()}
    radical_ruler = ruler_map.get(radical_num, "Unknown")

    # Destiny (Full Date)
    destiny_num = reduce_digit(day + month + year)
    
    # Name Number (Chaldean)
    name_clean = name.upper().replace(" ", "")
    name_val = 0
    for char in name_clean:
        if char in CHALDEAN_MAP:
            name_val += CHALDEAN_MAP[char]
    name_num = reduce_digit(name_val)
    
    # Real Numerology Compatibility Matrix (General Cheiro/Vedic Mix)
    # Key: Radical Number
    # Value: {Friends, Neutral, Evil}
    # Real Numerology Compatibility Matrix (Based on Planetary Relationships)
    # 1(Sun), 2(Moon), 3(Jup), 4(Rahu), 5(Mer), 6(Ven), 7(Ketu), 8(Sat), 9(Mar)
    compatibility = {
        1: {"Friends": [1, 2, 3, 9], "Evil": [6, 8], "Neutral": [4, 5, 7]},
        2: {"Friends": [1, 3, 5], "Evil": [4, 8, 9], "Neutral": [2, 6, 7]},
        3: {"Friends": [1, 2, 3, 9], "Evil": [5, 6], "Neutral": [4, 7, 8]},
        4: {"Friends": [5, 6, 7, 8], "Evil": [1, 2, 9], "Neutral": [3, 4]},
        5: {"Friends": [1, 4, 5, 6], "Evil": [2], "Neutral": [3, 7, 8, 9]},
        6: {"Friends": [4, 5, 6, 8], "Evil": [1, 2], "Neutral": [3, 7, 9]},
        7: {"Friends": [4, 5, 6, 8], "Evil": [1, 2], "Neutral": [3, 7, 9]},
        8: {"Friends": [4, 5, 6, 7], "Evil": [1, 2, 9], "Neutral": [3, 8]},
        9: {"Friends": [1, 2, 3], "Evil": [4, 5, 6], "Neutral": [7, 8, 9]}
    }
    
    comp_data = compatibility.get(radical_num, {"Friends": [], "Evil": [], "Neutral": []})
    
    return {
        "Name_Number": name_num,
        "Radical_Number": radical_num,
        "Radical_Ruler": radical_ruler,
        "Destiny_Number": destiny_num,
        "Friendly_Numbers": ", ".join(map(str, comp_data["Friends"])),
        "Evil_Numbers": ", ".join(map(str, comp_data["Evil"])),
        "Neutral_Numbers": ", ".join(map(str, comp_data["Neutral"]))
    }

def get_gemstone_details(lagna_sign_idx):
    """
    Calculates Life, Lucky, and Benefic Stones.
    Life Stone: Lagna Lord.
    Lucky Stone: 9th Lord.
    Benefic Stone: 5th Lord.
    """
    lagna_lord = SIGN_LORDS[lagna_sign_idx]
    
    # 9th House Lord
    ninth_idx = (lagna_sign_idx + 8) % 12
    ninth_lord = SIGN_LORDS[ninth_idx]
    
    # 5th House Lord
    fifth_idx = (lagna_sign_idx + 4) % 12
    fifth_lord = SIGN_LORDS[fifth_idx]
    
    def get_details(lord, type_name):
        stone = PLANET_GEMS.get(lord, "Unknown")
        metal = PLANET_METALS.get(lord, "Unknown")
        finger = PLANET_FINGERS.get(lord, "Ring Finger")  # Research-based finger
        mantra = f"Om {lord[:3]} Namah" # Simplified mantra
        return {
            "Type": type_name,
            "Stone": stone,
            "Planet": lord,
            "Metal": metal,
            "Finger": finger,
            "Mantra": mantra
        }
        
    return {
        "Life_Stone": get_details(lagna_lord, "Life Stone"),
        "Lucky_Stone": get_details(ninth_lord, "Lucky Stone"),
        "Benefic_Stone": get_details(fifth_lord, "Benefic Stone")
    }

def get_favourable_points(lagna_sign_idx, moon_sign_idx, name_str="User", birth_date=None):
    """
    Calculates favourable points based on Lagna (Ascendant) and Rasi (Moon Sign).
    And Numerology if date provided.
    """
    
    # Lords
    lagna_lord = SIGN_LORDS[lagna_sign_idx]
    rasi_lord = SIGN_LORDS[moon_sign_idx]
    
    # Yogakaraka (Best Planet for Lagna) - USE ALL MAPS
    yogakaraka_raw = YOGAKARAKA_MAP.get(lagna_sign_idx)
    
    # Handle None (use BEST_BENEFIC_FALLBACK), list, or string
    if yogakaraka_raw is None:
        yogakaraka = BEST_BENEFIC_FALLBACK.get(lagna_sign_idx, lagna_lord)
        yogakaraka_str = yogakaraka
    elif isinstance(yogakaraka_raw, list):
        yogakaraka = yogakaraka_raw[0]  # Primary for calculations
        yogakaraka_str = ", ".join(yogakaraka_raw)  # All for display
    else:
        yogakaraka = yogakaraka_raw
        yogakaraka_str = yogakaraka_raw
    
    # Lucky Number based on Yogakaraka planet
    astrological_lucky_num = PLANET_NUMBERS.get(yogakaraka, 1)
    
    # Lucky Day based on Yogakaraka planet (using PLANET_DAYS)
    yogakaraka_day = PLANET_DAYS.get(yogakaraka, "Sunday")
    
    # Numerology
    numerology = {}
    if birth_date:
        d, m, y = birth_date
        numerology = get_numerology(name_str, d, m, y)
    
    # Gemstones
    gemstones = get_gemstone_details(lagna_sign_idx)
    
    # Other Points using Yogakaraka
    lucky_stone = PLANET_GEMS.get(yogakaraka, "Unknown")
    lucky_metal = PLANET_METALS.get(yogakaraka, "Unknown")
    
    # Authentic Lucky Numbers per Ascendant Lord (Verified)
    LUCKY_NUMBERS_MAP = {
        0: "1, 9, 18, 27",      # Aries (Mars)
        1: "6, 15, 24, 33",     # Taurus (Venus)
        2: "5, 14, 23, 6",      # Gemini (Mercury)
        3: "2, 1, 9",           # Cancer (Moon)
        4: "1, 9, 5",           # Leo (Sun)
        5: "5, 14, 23, 6",      # Virgo (Mercury)
        6: "6, 15, 24, 33",     # Libra (Venus)
        7: "9, 1, 4, 7",        # Scorpio (Mars)
        8: "3, 12, 21, 9",      # Sagittarius (Jupiter)
        9: "6, 8, 5",           # Capricorn (Saturn)
        10: "8, 6, 5",          # Aquarius (Saturn)
        11: "3, 12, 21, 7"      # Pisces (Jupiter)
    }
    
    lucky_num = LUCKY_NUMBERS_MAP.get(lagna_sign_idx, "1, 9")

    # Friendly Signs (Master Table from Vedic Research)
    FRIENDLY_SIGNS_PER_ASC = {
        0: "Aries, Scorpio, Leo, Sagittarius, Pisces, Capricorn, Aquarius",
        1: "Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo, Cancer, Leo",
        2: "Gemini, Virgo, Taurus, Libra, Sagittarius, Pisces, Capricorn, Aquarius",
        3: "Aries, Scorpio, Sagittarius, Pisces",
        4: "Aries, Scorpio, Leo, Sagittarius, Pisces",
        5: "Gemini, Virgo, Taurus, Libra",
        6: "Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo",
        7: "Sagittarius, Pisces, Leo, Cancer",
        8: "Aries, Scorpio, Leo, Gemini, Virgo",
        9: "Taurus, Libra, Capricorn, Aquarius, Gemini, Virgo",
        10: "Taurus, Libra, Capricorn, Aquarius, Sagittarius, Pisces, Cancer",
        11: "Sagittarius, Pisces, Aries, Scorpio, Cancer"
    }

    friendly_signs_str = FRIENDLY_SIGNS_PER_ASC.get(lagna_sign_idx, "")
    
    # Dynamic Good Planets (Functional Benefics)
    from astrology.yogas.utils import get_functional_nature
    from astrology.constants import PLANETS_LIST
    
    good_planets = []
    for p in PLANETS_LIST:
        if p in ["Rahu", "Ketu"]: continue
        nature = get_functional_nature(p, lagna_sign_idx)
        if "Benefic" in nature or "Yogakaraka" in nature:
            good_planets.append(p)
            
    good_planets_str = ", ".join(good_planets) if good_planets else "None"
    
    # Lucky Days (Research-based per Ascendant)
    lucky_days = LUCKY_DAYS_PER_ASCENDANT.get(lagna_sign_idx, "Sunday, Monday")
    
    return {
        "Numerology": numerology,
        "Gemstones": gemstones,
        "Astrological_Points": {
             "Yogakaraka": yogakaraka_str,
             "Lucky_Numbers": lucky_num,
             "Lucky_Days": lucky_days,
             "Lucky_Stone": gemstones["Lucky_Stone"]["Stone"], 
             "Lucky_Metal": gemstones["Lucky_Stone"]["Metal"],
             "Friendly_Signs": friendly_signs_str,
             "Good_Planets": good_planets_str
        }
    }

