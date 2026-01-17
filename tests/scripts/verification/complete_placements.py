import sys
import os
import re

sys.path.append(os.getcwd())
from astrology.yogas.utils import PARASHARA_RELATIONSHIPS, NODE_RELATIONSHIPS, SIGN_LORDS

# Map for Exalted/Debilitated to override simple Friend/Enemy logic
EXALTED_DEBILITATED = {
    "Sun": {"exalted": ["Aries"], "debilitated": ["Libra"]},
    "Moon": {"exalted": ["Taurus"], "debilitated": ["Scorpio"]},
    "Mars": {"exalted": ["Capricorn"], "debilitated": ["Cancer"]},
    "Mercury": {"exalted": ["Virgo"], "debilitated": ["Pisces"]},
    "Jupiter": {"exalted": ["Cancer"], "debilitated": ["Capricorn"]},
    "Venus": {"exalted": ["Pisces"], "debilitated": ["Virgo"]},
    "Saturn": {"exalted": ["Libra"], "debilitated": ["Aries"]},
    "Rahu": {"exalted": ["Taurus", "Gemini"], "debilitated": ["Scorpio", "Sagittarius"]}, 
    # Rahu Ex: Tau/Gem usually accepted.
    "Ketu": {"exalted": ["Scorpio", "Sagittarius"], "debilitated": ["Taurus", "Gemini"]}
}

HOUSE_LOGIC = {
    "Sun": { "fav": [1, 3, 5, 6, 9, 10, 11], "unf": [4, 7, 8, 12], "neu": [2] },
    "Moon": { "fav": [1, 2, 3, 4, 5, 9, 11], "unf": [6, 8, 12], "neu": [7, 10] },
    "Mars": { "fav": [1, 3, 6, 10, 11], "unf": [2, 4, 7, 8, 12], "neu": [5, 9] },
    "Mercury": { "fav": [1, 2, 4, 5, 9, 10, 11], "unf": [6, 8, 12], "neu": [3, 7] },
    "Jupiter": { "fav": [1, 2, 4, 5, 9, 10, 11], "unf": [6, 8, 12], "neu": [3, 7] },
    "Venus": { "fav": [1, 2, 3, 4, 5, 7, 9, 11, 12], "unf": [6], "neu": [8, 10] },
    "Saturn": { "fav": [3, 6, 7, 10, 11, 12], "unf": [1, 4, 5, 8, 9], "neu": [2] },
    "Rahu": { "fav": [3, 6, 10, 11], "unf": [1, 2, 4, 5, 7, 8, 9, 12], "neu": [] },
    "Ketu": { "fav": [3, 6, 8, 11, 12], "unf": [1, 2, 4, 5, 7, 9, 10], "neu": [] }
}

PLANETS_LIST = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
ZODIAC_SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", 
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

def get_sign_lists(planet):
    fav = []
    neu = []
    unf = []
    
    # Get Relationships
    if planet in PARASHARA_RELATIONSHIPS:
        rels = PARASHARA_RELATIONSHIPS[planet]
    elif planet in NODE_RELATIONSHIPS:
        rels = NODE_RELATIONSHIPS[planet]
    else:
        return [], [], []
        
    exalted_signs = EXALTED_DEBILITATED.get(planet, {}).get("exalted", [])
    debilitated_signs = EXALTED_DEBILITATED.get(planet, {}).get("debilitated", [])
        
    for i, sign in enumerate(ZODIAC_SIGNS):
        lord_name = SIGN_LORDS.get(i, "Unknown")
        sign_name = sign
        label = ""
        
        # Priority 1: Exalted/Debilitated
        if sign_name in exalted_signs:
            label = f"{sign_name} (Exalted)"
            fav.append(label)
        elif sign_name in debilitated_signs:
            label = f"{sign_name} (Debilitated)"
            unf.append(label)
        # Priority 2: Own Sign
        elif lord_name == planet:
            label = f"{sign_name} (Own)"
            fav.append(label)
        # Priority 3: Friend/Enemy
        elif lord_name in rels.get("friends", []):
            label = f"{sign_name} (Friend)"
            fav.append(label)
        elif lord_name in rels.get("enemies", []):
            label = f"{sign_name} (Enemy)"
            unf.append(label)
        else:
            label = f"{sign_name} (Neutral)"
            neu.append(label)
            
    return fav, neu, unf

def update_planets_file():
    filepath = "astrology/knowledge/planets.py"
    with open(filepath, "r") as f:
        lines = f.readlines()
        
    new_lines = []
    current_planet = None
    
    # Robust Regex allowing for spaces or single quotes
    planet_start = re.compile(r'^\s*[\'"](\w+)[\'"]:\s*\{')
    
    iterator = iter(lines)
    
    while True:
        try:
            line = next(iterator)
        except StopIteration:
            break
            
        match = planet_start.match(line)
        if match:
            current_planet = match.group(1)
            new_lines.append(line)
            continue
            
        # Check for start of blocks
        clean_line = line.strip()
        
        if current_planet and (clean_line.startswith('"favorable_placement": {') or clean_line.startswith("'favorable_placement': {")):
            new_lines.append(line) 
            
            fav_s, neu_s, unf_s = get_sign_lists(current_planet)
            fav_h = HOUSE_LOGIC.get(current_planet, {}).get("fav", [])
            
            indent = "            "
            new_lines.append(f'{indent}"houses": {str(fav_h)},\n')
            new_lines.append(f'{indent}"signs": {str(fav_s)}\n')
            
            # Skip old lines until }
            while True:
                sub = next(iterator)
                if "}" in sub and "{" not in sub:
                     new_lines.append(sub)
                     break
        
        elif current_planet and (clean_line.startswith('"unfavorable_placement": {') or clean_line.startswith("'unfavorable_placement': {")):
            new_lines.append(line)
            
            fav_s, neu_s, unf_s = get_sign_lists(current_planet)
            unf_h = HOUSE_LOGIC.get(current_planet, {}).get("unf", [])
            
            indent = "            "
            new_lines.append(f'{indent}"signs": {str(unf_s)},\n')
            new_lines.append(f'{indent}"houses": {str(unf_h)}\n')
            
            while True:
                sub = next(iterator)
                if "}" in sub and "{" not in sub:
                     new_lines.append(sub)
                     break

        elif current_planet and (clean_line.startswith('"neutral_placement": {') or clean_line.startswith("'neutral_placement': {")):
            new_lines.append(line)
            
            fav_s, neu_s, unf_s = get_sign_lists(current_planet)
            neu_h = HOUSE_LOGIC.get(current_planet, {}).get("neu", [])
            
            indent = "            "
            new_lines.append(f'{indent}"signs": {str(neu_s)},\n')
            new_lines.append(f'{indent}"houses": {str(neu_h)}\n')
            
            while True:
                sub = next(iterator)
                if "}" in sub and "{" not in sub:
                     new_lines.append(sub)
                     break
        else:
            new_lines.append(line)
            
    with open(filepath, "w") as f:
        f.writelines(new_lines)
    print("Updated planets.py with Exalted/Debilitated coverage.")

if __name__ == "__main__":
    update_planets_file()
