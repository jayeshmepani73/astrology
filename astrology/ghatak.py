
"""
Ghatak Chakra Module.
Determination of inauspicious time periods based on Moon Sign (Rasi).
"""

# GHATAK TABLE
# Keys: Moon Sign Index (0=Aries, 1=Taurus...)
# Source: Standard Vedic Texts + User Verification for Capricorn

GHATAK_TABLE = {
    0: { # Aries
        "Bad_Month": "Kartik", "Bad_Tithi": "1, 6, 11", "Bad_Day": "Sunday", 
        "Bad_Nakshatra": "Magha", "Bad_Yoga": "Vishkumbha", "Bad_Karan": "Bava", 
        "Bad_Prahar": "1", "Bad_Lagna": "Aries", "Bad_Rasi": "Leo" # Inferred
    },
    1: { # Taurus
        "Bad_Month": "Margashirsha", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Saturday", 
        "Bad_Nakshatra": "Hasta", "Bad_Yoga": "Atiganda", "Bad_Karan": "Shakuni", 
        "Bad_Prahar": "2", "Bad_Lagna": "Taurus", "Bad_Rasi": "Libra"
    },
    2: { # Gemini
        "Bad_Month": "Pausha", "Bad_Tithi": "2, 7, 12", "Bad_Day": "Monday", 
        "Bad_Nakshatra": "Swati", "Bad_Yoga": "Sukarma", "Bad_Karan": "Kaulava", 
        "Bad_Prahar": "3", "Bad_Lagna": "Gemini", "Bad_Rasi": "Cancer"
    },
    3: { # Cancer
        "Bad_Month": "Magha", "Bad_Tithi": "2, 7, 12", "Bad_Day": "Wednesday", 
        "Bad_Nakshatra": "Anuradha", "Bad_Yoga": "Dhriti", "Bad_Karan": "Taitila", 
        "Bad_Prahar": "4", "Bad_Lagna": "Cancer", "Bad_Rasi": "Aquarius"
    },
    4: { # Leo
        "Bad_Month": "Phalguna", "Bad_Tithi": "3, 8, 13", "Bad_Day": "Saturday", 
        "Bad_Nakshatra": "Mula", "Bad_Yoga": "Shula", "Bad_Karan": "Gara", 
        "Bad_Prahar": "1", "Bad_Lagna": "Leo", "Bad_Rasi": "Capricorn"
    },
    5: { # Virgo
        "Bad_Month": "Chaitra", "Bad_Tithi": "1, 6, 11", "Bad_Day": "Saturday", 
        "Bad_Nakshatra": "Shravana", "Bad_Yoga": "Ganda", "Bad_Karan": "Vanija", 
        "Bad_Prahar": "2", "Bad_Lagna": "Virgo", "Bad_Rasi": "Pisces"
    },
    6: { # Libra
        "Bad_Month": "Vaisakha", "Bad_Tithi": "4, 9, 14", "Bad_Day": "Thursday", 
        "Bad_Nakshatra": "P.Bhadra", "Bad_Yoga": "Vyaghata", "Bad_Karan": "Vishti", 
        "Bad_Prahar": "3", "Bad_Lagna": "Libra", "Bad_Rasi": "Aries"
    },
    7: { # Scorpio
        "Bad_Month": "Jyeshtha", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Friday", 
        "Bad_Nakshatra": "Revati", "Bad_Yoga": "Vajra", "Bad_Karan": "Bava", 
        "Bad_Prahar": "4", "Bad_Lagna": "Scorpio", "Bad_Rasi": "Taurus"
    },
    8: { # Sagittarius
        "Bad_Month": "Ashadha", "Bad_Tithi": "3, 8, 13", "Bad_Day": "Friday", 
        "Bad_Nakshatra": "Bharani", "Bad_Yoga": "Vyatipata", "Bad_Karan": "Kaulava", 
        "Bad_Prahar": "1", "Bad_Lagna": "Sagittarius", "Bad_Rasi": "Gemini"
    },
    9: { # Capricorn (Verified from Deep Research)
        "Bad_Month": "Baisakh", # Some say Jyeshtha/Vaisakha. Vaisakha (Baisakh) is common.
        "Bad_Tithi": "4, 9, 14", # Rikta
        "Bad_Day": "Thursday", # Deep Research: Thursday (Guruvar)
        "Bad_Nakshatra": "Rohini", 
        "Bad_Yoga": "Ganda", 
        "Bad_Karan": "Naga", # Research: Naga
        "Bad_Prahar": "4", # Evening
        "Bad_Lagna": "Virgo", # Kanya
        "Bad_Rasi": "Singh", # Leo
        "Bad_Planets": "Mars, Moon, Jupiter" # Functional Malefics
    },
    10: { # Aquarius
        "Bad_Month": "Bhadrapada", "Bad_Tithi": "4, 9, 14", "Bad_Day": "Thursday", 
        "Bad_Nakshatra": "Ardra", "Bad_Yoga": "Shiva", "Bad_Karan": "Gara", 
        "Bad_Prahar": "3", "Bad_Lagna": "Pisces", "Bad_Rasi": "Virgo"
    },
    11: { # Pisces
        "Bad_Month": "Ashvina", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Friday", 
        "Bad_Nakshatra": "Ashlesha", "Bad_Yoga": "Sadhya", "Bad_Karan": "Vanija", 
        "Bad_Prahar": "4", "Bad_Lagna": "Aquarius", "Bad_Rasi": "Libra"
    }
}

def get_ghatak_details(moon_sign_idx):
    """
    Returns Ghatak Chakra details for the given Moon Sign.
    """
    details = GHATAK_TABLE.get(moon_sign_idx, {})
    
    # Dynamic Bad Planets Calculation
    # User Request: Use authentic calculation-based logic.
    # We treat Moon Sign as Lagna to find Functional Malefics for the Rashi.
    try:
        from astrology.yogas.utils import get_functional_nature
        from astrology.constants import PLANETS_LIST
        
        bad_planets = []
        for p in PLANETS_LIST:
            if p in ["Rahu", "Ketu"]: continue # Utils usually tracks 7 planets
            nature = get_functional_nature(p, moon_sign_idx)
            # Ghatak/Bad Planets are Functional Malefics
            if "Malefic" in nature:
                bad_planets.append(p)
        
        if bad_planets:
            details = details.copy() # Don't mutate global const
            details["Bad_Planets"] = ", ".join(bad_planets) + " (Calc)"
            
    except ImportError:
        pass # Fallback to static table
        
    return details
