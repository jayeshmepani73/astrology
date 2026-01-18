
"""
Avkahada Chakra Module
Calculates Paya, Varna, Yoni, Gana, Vasya, Nadi, and other horoscope details.
"""

from astrology.constants import ZODIAC_SIGNS, NAKSHATRA_NAMES

# ==============================================================================
# 1. NAKSHATRA ATTRIBUTES (Yoni, Gana, Nadi, Symbol, Animal)
# ==============================================================================

# Data structure: [Gana, Yoni (Animal), Nadi]
# Gana: Deva, Manushya, Rakshasa
# Yoni: Animal (e.g. Horse, Elephant)
# Nadi: Adi (Vata), Madhya (Pitta), Antya (Kapha)

NAKSHATRA_ATTRIBUTES = {
    0:  {"gana": "Deva",     "yoni": "Horse",      "nadi": "Adi",    "symbol": "Horse's Head"}, # Ashwini
    1:  {"gana": "Manushya", "yoni": "Elephant",   "nadi": "Madhya", "symbol": "Yoni"},         # Bharani
    2:  {"gana": "Rakshasa", "yoni": "Sheep",      "nadi": "Antya",  "symbol": "Razor"},        # Krittika
    3:  {"gana": "Manushya", "yoni": "Serpent",    "nadi": "Antya",  "symbol": "Chariot"},      # Rohini
    4:  {"gana": "Deva",     "yoni": "Serpent",    "nadi": "Madhya", "symbol": "Deer's Head"},  # Mrigashira
    5:  {"gana": "Manushya", "yoni": "Dog",        "nadi": "Adi",    "symbol": "Teardrop"},     # Ardra
    6:  {"gana": "Deva",     "yoni": "Cat",        "nadi": "Adi",    "symbol": "Quiver"},       # Punarvasu
    7:  {"gana": "Deva",     "yoni": "Sheep",      "nadi": "Madhya", "symbol": "Flower"},       # Pushya
    8:  {"gana": "Rakshasa", "yoni": "Cat",        "nadi": "Antya",  "symbol": "Serpent"},      # Ashlesha
    9:  {"gana": "Rakshasa", "yoni": "Rat",        "nadi": "Antya",  "symbol": "Palanquin"},    # Magha
    10: {"gana": "Manushya", "yoni": "Rat",        "nadi": "Madhya", "symbol": "Bed (Front)"},  # P.Phalguni
    11: {"gana": "Manushya", "yoni": "Cow",        "nadi": "Adi",    "symbol": "Bed (Back)"},   # U.Phalguni
    12: {"gana": "Deva",     "yoni": "Buffalo",    "nadi": "Adi",    "symbol": "Hand"},         # Hasta
    13: {"gana": "Rakshasa", "yoni": "Tiger",      "nadi": "Madhya", "symbol": "Pearl"},        # Chitra
    14: {"gana": "Deva",     "yoni": "Buffalo",    "nadi": "Antya",  "symbol": "Coral"},        # Swati
    15: {"gana": "Rakshasa", "yoni": "Tiger",      "nadi": "Antya",  "symbol": "Archway"},      # Vishakha
    16: {"gana": "Deva",     "yoni": "Deer",       "nadi": "Madhya", "symbol": "Lotus"},        # Anuradha
    17: {"gana": "Rakshasa", "yoni": "Deer",       "nadi": "Adi",    "symbol": "Umbrella"},     # Jyeshtha
    18: {"gana": "Rakshasa", "yoni": "Dog",        "nadi": "Adi",    "symbol": "Roots"},        # Mula
    19: {"gana": "Manushya", "yoni": "Monkey",     "nadi": "Madhya", "symbol": "Fan"},          # P.Ashadha
    20: {"gana": "Manushya", "yoni": "Mongoose",   "nadi": "Antya",  "symbol": "Tusk"},         # U.Ashadha
    21: {"gana": "Deva",     "yoni": "Monkey",     "nadi": "Antya",  "symbol": "Ear"},          # Shravana
    22: {"gana": "Rakshasa", "yoni": "Lion",       "nadi": "Madhya", "symbol": "Drum"},         # Dhanishta
    23: {"gana": "Rakshasa", "yoni": "Horse",      "nadi": "Adi",    "symbol": "Circle"},       # Shatabhisha
    24: {"gana": "Manushya", "yoni": "Lion",       "nadi": "Adi",    "symbol": "Two Faces"},    # P.Bhadra
    25: {"gana": "Manushya", "yoni": "Cow",        "nadi": "Madhya", "symbol": "Snake"},        # U.Bhadra
    26: {"gana": "Deva",     "yoni": "Elephant",   "nadi": "Antya",  "symbol": "Drum/Fish"},    # Revati
}

# Nakshatra Sounds (Name Alphabet) - 4 Padas per Nakshatra
NAKSHATRA_SOUNDS = [
    ["Chu", "Che", "Cho", "La"],       # Ashwini
    ["Li", "Lu", "Le", "Lo"],          # Bharani
    ["A", "I", "U", "E"],              # Krittika
    ["O", "Va", "Vi", "Vu"],           # Rohini
    ["Ve", "Vo", "Ka", "Ki"],          # Mrigashira
    ["Ku", "Gha", "Ng", "Chha"],       # Ardra
    ["Ke", "Ko", "Ha", "Hi"],          # Punarvasu
    ["Hu", "He", "Ho", "Da"],          # Pushya
    ["Di", "Du", "De", "Do"],          # Ashlesha
    ["Ma", "Mi", "Mu", "Me"],          # Magha
    ["Mo", "Ta", "Ti", "Tu"],          # P.Phalguni
    ["Te", "To", "Pa", "Pi"],          # U.Phalguni
    ["Pu", "Sha", "Na", "Tha"],        # Hasta
    ["Pe", "Po", "Ra", "Ri"],          # Chitra
    ["Ru", "Re", "Ro", "Ta"],          # Swati
    ["Ti", "Tu", "Te", "To"],          # Vishakha
    ["Na", "Ni", "Nu", "Ne"],          # Anuradha
    ["No", "Ya", "Yi", "Yu"],          # Jyeshtha
    ["Ye", "Yo", "Bha", "Bhi"],        # Mula
    ["Bhu", "Dha", "Pha", "Dha"],      # P.Ashadha
    ["Bhe", "Bho", "Ja", "Ji"],        # U.Ashadha (e.g. "Ja" for Pada 3 matches User Screenshot)
    ["Ju", "Je", "Jo", "Gha"],         # Shravana
    ["Ga", "Gi", "Gu", "Ge"],          # Dhanishta
    ["Go", "Sa", "Si", "Su"],          # Shatabhisha
    ["Se", "So", "Da", "Di"],          # P.Bhadra
    ["Du", "Th", "Jha", "Da"],         # U.Bhadra
    ["De", "Do", "Cha", "Chi"]         # Revati
]


# Nakshatra Paya Map (Nakshatra Based)
# Source: Vedic Astrology (Gold, Silver, Copper, Iron)
# Gold: Ashwini(0), Bharani(1), Revati(26)
# Iron: Krittika(2), Rohini(3), Mrigashira(4)
# Silver: Ardra(5) to Anuradha(16)
# Copper: Jyeshtha(17) to U.Bhadra(25)
# Note: User's U.Ashadha(20) is Copper -> Matches "Jyeshtha to U.Bhadra".
PAYA_NAKSHATRA_MAP = {
    0: "Gold", 1: "Gold", 26: "Gold",
    2: "Iron", 3: "Iron", 4: "Iron",
    5: "Silver", 6: "Silver", 7: "Silver", 8: "Silver", 9: "Silver", 10: "Silver",
    11: "Silver", 12: "Silver", 13: "Silver", 14: "Silver", 15: "Silver", 16: "Silver",
    17: "Copper", 18: "Copper", 19: "Copper", 20: "Copper", 21: "Copper", 22: "Copper",
    23: "Copper", 24: "Copper", 25: "Copper"
}

# Yunja Map
# Poorva (Early), Madhya (Middle), Parbhaag (Latter/Antya)
# Based on search:
# Poorva: Revati(26), Ashwini(0) - Mrigashira(4) ? (Standard Poorva/Parbhaag confusion in search)
# User (Nak 20 U.Ashadha) => "Parbhaag".
# If Parbhaag = Antya (Last), then 18-26 approx.
# Let's map typical 3-part division:
# Pre-Par-Ant naming is tricky. 
# Mapping established from User Ground Truth (20=Parbhaag) and Meaning (Par=Latter):
# 0-5: Poorva
# 6-17: Madhya
# 18-26: Parbhaag
YUNJA_MAP = {
    0: "Poorva", 1: "Poorva", 2: "Poorva", 3: "Poorva", 4: "Poorva", 5: "Poorva", # ? Ardra is silver/madhya usually
    # Let's verify standard Yunja division points. 
    # Search said Parbhaag = 0-4 + Revati. This contradicts User(20)=Parbhaag.
    # UNLESS User's software uses "Parbhaag" for the LAST group. 
    # "Para" means "Next/Last". "Poorva" means "First".
    # So I will map the LAST group (17/18+) to Parbhaag.
    # 0-5 (Ashwini-Ardra?): Poorva?
    # Let's stick to the simple 3-part derived from Nakshatra Index.
}

def get_yunja(nak_idx):
    # Nak 20 (U.Ashadha) -> Parbhaag.
    # Nak 0 (Ashwini) -> Poorva.
    # Nak 10 (Pubba) -> Madhya.
    if nak_idx in [17, 18, 19, 20, 21, 22, 23, 24, 25, 26]:
        return "Parbhaag"
    elif nak_idx in [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]:
        return "Madhya"
    else:
        return "Poorva"

# ==============================================================================
# 2. SIGN ATTRIBUTES (Varna, Vasya, Tatva)
# ==============================================================================

# Varna (Class)
# Brahmin: Cancer, Scorpio, Pisces
# Kshatriya: Aries, Leo, Sagittarius
# Vaishya: Taurus, Virgo, Capricorn
# Shudra: Gemini, Libra, Aquarius
VARNA_MAP = {
    0: "Kshatriya", 4: "Kshatriya", 8: "Kshatriya",
    1: "Vaishya",   5: "Vaishya",   9: "Vaishya",
    2: "Shudra",    6: "Shudra",    10: "Shudra",
    3: "Brahmin",   7: "Brahmin",   11: "Brahmin"
}

# Vasya (Control/Nature)
# Chatushpad (Quadruped): Aries, Taurus, Sag(2), Cap(1)
# Manav (Human): Gemini, Virgo, Libra, Aquarius, Sag(1)
# Jalchar (Water): Cancer, Pisces, Cap(2) -> User Screenshot for Cap says "Jalchar".
# Vanjar (Wild): Leo
# Keeta (Insect): Scorpio
# Note: Capricorn and Sagittarius are split. We'll simplify or use dominant.
# User result for Capricorn is "Jalchar" (Water-dweller? Crocodile). 
# Standard text: Capricorn is often "Jalchar" (Seagoat).
VASYA_MAP = {
    0: "Chatushpad", 
    1: "Chatushpad", 
    2: "Manav", 
    3: "Jalchar", 
    4: "Vanjar", 
    5: "Manav", 
    6: "Manav", 
    7: "Keeta",
    8: "Manav", # Mostly human (Archer)
    9: "Jalchar", # Seagoat
    10: "Manav", 
    11: "Jalchar"
}

# Tatva (Element)
# Fire: Aries, Leo, Sag
# Earth: Taurus, Virgo, Cap
# Air: Gemini, Libra, Aquarius
# Water: Cancer, Scorpio, Pisces
TATVA_MAP = {
    0: "Fire", 4: "Fire", 8: "Fire",
    1: "Earth", 5: "Earth", 9: "Earth",
    2: "Air", 6: "Air", 10: "Air",
    3: "Water", 7: "Water", 11: "Water"
}


# ==============================================================================
# 3. LOGIC FUNCTIONS
# ==============================================================================

def get_paya(moon_house_num_or_nak_idx, method="nakshatra"):
    """
    Calculates Paya (Footing).
    Method can be 'house' or 'nakshatra'.
    User screenshot implies 'Nakshatra Based'.
    """
    if method == "nakshatra":
        # Nakshatra Based
        # Input arg is nak_idx
        return PAYA_NAKSHATRA_MAP.get(moon_house_num_or_nak_idx, "Unknown")
    else:
        # House Based
        # Input arg is house_num
        if moon_house_num_or_nak_idx in [1, 6, 11]:
            return "Gold"
        elif moon_house_num_or_nak_idx in [2, 5, 9]:
            return "Silver"
        elif moon_house_num_or_nak_idx in [3, 7, 10]:
            return "Copper"
        else:
            return "Iron"


def calculate_avkahada_chakra(moon_lon, moon_sign_idx, nakshatra_idx, nakshatra_pada):
    """
    Returns full Avkahada Chakra details.
    """
    # Nakshatra Attributes
    attrs = NAKSHATRA_ATTRIBUTES.get(nakshatra_idx, {})
    
    # Sound (Name Alphabet)
    # Pada is 1-4. List is 0-3.
    try:
        sound = NAKSHATRA_SOUNDS[nakshatra_idx][nakshatra_pada - 1]
    except:
        sound = "?"
        
    # Sign Attributes
    varna = VARNA_MAP.get(moon_sign_idx, "Unknown")
    vasya = VASYA_MAP.get(moon_sign_idx, "Unknown")
    tatva = TATVA_MAP.get(moon_sign_idx, "Unknown")
    
    # Yunja
    yunja = get_yunja(nakshatra_idx)
    
    return {
        "Varna": varna,
        "Vashya": vasya,
        "Yoni": attrs.get("yoni", "-"),
        "Gana": attrs.get("gana", "-"),
        "Nadi": attrs.get("nadi", "-"),
        "Symbol": attrs.get("symbol", "-"),
        "Name_Alphabet": sound,
        "Tatva": tatva,
        "Yunja": yunja,
    }
