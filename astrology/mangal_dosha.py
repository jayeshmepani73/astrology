
"""
Mangal Dosha (Kuya Dosha) Calculator.
Checks Mars placement in 1, 2, 4, 7, 8, 12 from Lagna, Moon, and Venus.
"""

def check_mangal_dosha(planets, asc_deg):
    """
    Checks for Mangal Dosha.
    Returns details string or boolean.
    """
    mars_lon = planets["Mars"]
    moon_lon = planets["Moon"]
    venus_lon = planets["Venus"]
    
    mars_sign = int(mars_lon / 30)
    moon_sign = int(moon_lon / 30)
    venus_sign = int(venus_lon / 30)
    asc_sign = int(asc_deg / 30)
    
    # Houses (0-indexed delta)
    # 1(0), 2(1), 4(3), 7(6), 8(7), 12(11)
    dosha_houses = [0, 1, 3, 6, 7, 11]
    
    # From Lagna
    mars_house_lagna = (mars_sign - asc_sign) % 12
    dosha_lagna = mars_house_lagna in dosha_houses
    
    # From Moon
    mars_house_moon = (mars_sign - moon_sign) % 12
    dosha_moon = mars_house_moon in dosha_houses
    
    # From Venus
    mars_house_venus = (mars_sign - venus_sign) % 12
    dosha_venus = mars_house_venus in dosha_houses
    
    # Authentic Vedic Exceptions
    exceptions = []
    
    # 1. Mars in Own Signs (Aries, Scorpio) or Exalted (Capricorn)
    if mars_sign in [0, 7]:
        exceptions.append("Mars in Own Sign")
    elif mars_sign == 9:
        exceptions.append("Mars Exalted")
        
    # 2. Mars in Friend's House (Leo - Sun, Pisces/Sag - Jup)
    # Research says Leo is specific exception.
    if mars_sign == 4:
        exceptions.append("Mars in Leo")
        
    # 3. Mars in 2nd House in Gemini (2) or Virgo (5)
    if mars_house_lagna == 1 and mars_sign in [2, 5]:
        exceptions.append("Mars in 2nd House (Gemini/Virgo)")
        
    # 4. Mars in 12th House in Taurus (1) or Libra (6)
    if mars_house_lagna == 11 and mars_sign in [1, 6]:
        exceptions.append("Mars in 12th House (Venus Sign)")
        
    # 5. Mars in 4th House in Aries (0) or Scorpio (7)
    if mars_house_lagna == 3 and mars_sign in [0, 7]:
        exceptions.append("Mars in 4th House (Own Sign)")
        
    # 6. Mars in 7th House in Cancer (3) or Capricorn (9)
    if mars_house_lagna == 6 and mars_sign in [3, 9]:
        exceptions.append("Mars in 7th House (Cancer/Capricorn)")
        
    # 7. Mars in 8th House in Sagittarius (8) or Pisces (11)
    if mars_house_lagna == 7 and mars_sign in [8, 11]:
        exceptions.append("Mars in 8th House (Jupiter Sign)")
    
    has_dosha = dosha_lagna or dosha_moon
    
    status = "NONE"
    if has_dosha:
        if exceptions:
            status = "LESS_EFFECTIVE" # Exception mitigates it
        else:
            status = "EFFECTIVE"
            
    remedies = {
        "Simple": "Feed red lentils and jaggery to cows on Tuesdays. Recite Hanuman Chalisa.",
        "Mantra": "Om Kram Krim Krom Sah Bhomayay Namah. \nRecite Batuk Bhairav Mantra: 'Om Hreen Bum Batu-Kaye Apad-Uddha-Ranaye Kuru Kuru Batu-Kaye Hreen Om Namah Shivaye'",
        "Pooja": "Kumbh Vivah is a ritual incase of High Mangal Dosha."
    }
    
    desc_str = "No Mangal Dosha"
    if has_dosha:
        desc_src = []
        if dosha_lagna: desc_src.append("Lagna")
        if dosha_moon: desc_src.append("Moon")
        desc_str = f"Present (from {', '.join(desc_src)})"
        
    return {
        "Has_Dosha": has_dosha,
        "Status": status,
        "Description": desc_str,
        "Exceptions": ", ".join(exceptions) if exceptions else "None",
        "Remedies": remedies if has_dosha else {}
    }

