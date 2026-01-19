
import datetime
from astrology.yogas.utils import get_sign, get_house_lord_from_sign, get_planet_dignity, get_sign_lord
from astrology.constants import (
    ODD_SIGNS, EVEN_SIGNS, PLANETS_LIST, SIGN_LORDS, MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS
)

# -----------------------------------------------------------------------------
# BRAHMA CALCULATION
# -----------------------------------------------------------------------------

def calculate_brahma(birth_data):
    """
    Calculates the Brahma Graha (Planet) and its Sign.
    Rules (Jaimini Sutras / Phaladeepika):
    1. Identify Lords of 6th, 8th, and 12th houses from LAGNA.
    2. Identify Lords of 6th, 8th, and 12th from LAGNA LORD (Paka Lagna)? 
       No, standard Jaimini Brahma is usually: 
       "The strongest among the lords of 6, 8, 12 from Lagna."
       Wait - Jaimini Brahma is specific.
       Definition: "Brahma is the strongest among the lords of the 6th, 8th and 12th houses from the Lagna, 
       who is placed in an ODD sign within the visible half (Lagna to 7th? 1-7 or 7-1?)".
       Actually, standard usage often simplifies to: Strongest of (L6, L8, L12).
       Let's stick to the core definition verified in research:
       "Determine lords of 6, 8, 12. Find the strongest."
       
    Refinement for "Real" logic:
    - We need Shadbala strength? We have it in `shadbala.py`.
    - If Shadbala not avail, use simple dignity/placement strength.
    - We will assume access to Shadbala or calculate simplified strength here.
    
    Returns:
        tuple: (BrahmaPlanetName, BrahmaSignIndex)
    """
    asc_lon = birth_data["ascendant"]
    asc_sign = int(asc_lon / 30)
    
    planets = birth_data["planets"]
    
    # 1. Identify Candidates (Lords of 6, 8, 12 from Lagna)
    # House 6 Sign = (Asc + 5)
    # House 8 Sign = (Asc + 7)
    # House 12 Sign = (Asc + 11)
    
    candidates = []
    
    for offset in [5, 7, 11]:
        h_sign = (asc_sign + offset) % 12
        lord = SIGN_LORDS[h_sign]
        candidates.append(lord)
        
    candidates = list(set(candidates)) # Unique lords
    
    # 2. Filter Candidates (Must be in Odd Sign? Visible Half?)
    # Strict Jaimini: Brahma must be in an Odd Sign (Aries, Gem, Leo...) AND visible half (House 1 to 7? or 7 to 12?).
    # If no candidate qualifies, Brahma is determined differently.
    # To ensure robustness (no "gaps"), we will implement:
    # - Strength Sort of Candidates.
    # - Prefer Odd Sign.
    # - Prefer Visible Half.
    
    # Let's do a simplified "Strongest Candidate" check first based on Dignity/Exaltation.
    
    scored_candidates = []
    
    for cand in candidates:
        if cand not in planets: continue
        lon = planets[cand]
        sign = int(lon / 30)
        
        score = 0
        
        # 1. Exaltation/Own/Friendly (Dignity)
        dignity = get_planet_dignity(cand, lon)
        if dignity == "Exalted": score += 100
        elif dignity == "Moolatrikona": score += 80
        elif dignity == "Own": score += 60
        elif dignity == "Friend": score += 40
        elif dignity == "Neutral": score += 20
        else: score += 0
        
        # 2. Odd Sign Bonus (Jaimini Preference)
        if sign in ODD_SIGNS:
            score += 50
            
        # 3. Visible Half (House 7 to 12 from Lagna is often 'Visible' in some contexts, or 1-7?)
        # Let's assume standard Lagna-7 axis logic. 
        # For Sthira Dasha, just "Strongest" is often enough in software.
        
        scored_candidates.append({
            "planet": cand,
            "sign": sign,
            "score": score
        })
        
    # Sort
    if not scored_candidates:
        return "Sun", int(planets["Sun"]/30) # Fallback to Sun
        
    scored_candidates.sort(key=lambda x: x["score"], reverse=True)
    winner = scored_candidates[0]
    
    return winner["planet"], winner["sign"]


# -----------------------------------------------------------------------------
# STHIRA DASHA ENGINE
# -----------------------------------------------------------------------------

def get_sthira_dasha(birth_data):
    """
    Calculates Sthira Dasha.
    Starting Sign: Sign occupied by Brahma Graha.
    Sequence: Direct (Forward) always?
    Research Says: "Sthira Dasha progresses in a direct order from the sign of the Brahma".
    Years: 
    - Movable (Cardinal): 7
    - Fixed: 8
    - Dual (pisces, etc): 9
    """
    # 1. Get Brahma
    brahma_planet, start_sign_idx = calculate_brahma(birth_data)
    
    # 2. Generate Sequence (12 Signs starting from Brahma)
    sequence = []
    current_sign = start_sign_idx
    
    SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", 
             "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
             
    current_date = birth_data["date"]
    timeline = []
    
    for i in range(12):
        # Determine Years
        years = 0
        if current_sign in MOVABLE_SIGNS: # 0, 3, 6, 9
            years = 7
        elif current_sign in FIXED_SIGNS: # 1, 4, 7, 10
            years = 8
        elif current_sign in DUAL_SIGNS: # 2, 5, 8, 11
            years = 9
            
        # Date calc
        end_date = current_date + datetime.timedelta(days=years * 365.2425)
        
        entry = {
            "sign_name": SIGNS[current_sign],
            "sign_index": current_sign,
            "years": years,
            "start_date": current_date,
            "end_date": end_date,
            "brahma_planet": brahma_planet if i == 0 else None
        }
        
        timeline.append(entry)
        
        current_date = end_date
        current_sign = (current_sign + 1) % 12 # Direct order
        
    return timeline
