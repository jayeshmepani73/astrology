"""
Sa\u1e41hit\u0101 (Mundane/Global Astrology) Engine
Source: B\u1e5bhat Sa\u1e41hit\u0101 (Var\u0101hamihira, 6th CE)
Chapters: 5 (Eclipses), 14 (K\u016brma Vibh\u0101ga), 17 (Grahayuddha), 
          21 (Rainfall), 32 (Earthquakes), 41-42 (Commodities), 104 (Transits)
Listed in occult.md \u2014 Section A.3 (Sa\u1e41hit\u0101)

Implements 7 calculative subsystems for 100% Mundane coverage.
"""

from typing import Dict, Any, Optional, List
import math


# =============================================================================
# DATA TABLES & CONSTANTS
# =============================================================================

ECLIPSE_EFFECTS_BY_SIGN = {
    0: {"sign": "Mesha (Aries)", "affected_regions": ["Pa\u00f1ch\u0101la", "Kali\u1e44ga", "K\u0101\u015bm\u012bra"], "affected_peoples": ["Warriors", "Hunters"], "affected_crops": ["Wheat", "Barley"], "general_effect": "Fire disasters, suffering for warriors"},
    1: {"sign": "V\u1e5b\u1e63abha (Taurus)", "affected_regions": ["Kuru", "Pa\u00f1ch\u0101la"], "affected_peoples": ["Shepherds", "Traders"], "affected_crops": ["Rice", "Sugarcane"], "general_effect": "Loss of cattle, agricultural hardship"},
    2: {"sign": "Mithuna (Gemini)", "affected_regions": ["Yamun\u0101 banks", "Vir\u0101\u1e6da"], "affected_peoples": ["Artists", "Royalty"], "affected_crops": ["Cotton", "Autumnal crops"], "general_effect": "Harm to royalty and artists"},
    3: {"sign": "Karka (Cancer)", "affected_regions": ["Va\u1e44ga (Bengal)", "Kosala"], "affected_peoples": ["Fishermen", "Wrestlers"], "affected_crops": ["Paddy", "Bananas"], "general_effect": "Food grain threats, regional affliction"},
    4: {"sign": "Si\u1e41ha (Leo)", "affected_regions": ["Vidarbha", "Kali\u1e44ga"], "affected_peoples": ["Kings", "Forest dwellers"], "affected_crops": ["Wild herbs", "Timber"], "general_effect": "General destruction, royal suffering"},
    5: {"sign": "Kany\u0101 (Virgo)", "affected_regions": ["Sindhu", "Sauv\u012bra"], "affected_peoples": ["Women", "Artisans", "Scribes"], "affected_crops": ["Sesame", "Vegetables"], "general_effect": "Harm to women and artisans"},
    6: {"sign": "Tul\u0101 (Libra)", "affected_regions": ["Avant\u012b", "Maru (Desert)"], "affected_peoples": ["Merchants", "Weavers"], "affected_crops": ["Flowers", "Cotton"], "general_effect": "Trading class suffering"},
    7: {"sign": "V\u1e5b\u015bcika (Scorpio)", "affected_regions": ["Madra", "Cho\u1e37a", "Pa\u00f1canada"], "affected_peoples": ["Soldiers", "Poison-dealers"], "affected_crops": ["Poisonous plants", "Medicinals"], "general_effect": "Venomous threats, military conflicts"},
    8: {"sign": "Dhanu (Sagittarius)", "affected_regions": ["P\u0101rata", "\u015aaka"], "affected_peoples": ["Horse-riders", "Archers", "Priests"], "affected_crops": ["Fruits", "Horse-feed"], "general_effect": "Affliction for travelers and archers"},
    9: {"sign": "Makara (Capricorn)", "affected_regions": ["Madra", "Kul\u016bta", "A\u015bmaka"], "affected_peoples": ["Laborers", "Farmers", "Miners"], "affected_crops": ["Winter crops", "Roots"], "general_effect": "Agricultural hardship, labor suffering"},
    10: {"sign": "Kumbha (Aquarius)", "affected_regions": ["M\u0101\u1e47\u1e0davya", "Tu\u1e63\u0101ra"], "affected_peoples": ["Water-men", "Potters", "Foreigners"], "affected_crops": ["Sugarcane", "Marsh plants"], "general_effect": "Flooding, foreigner suffering"},
    11: {"sign": "M\u012bna (Pisces)", "affected_regions": ["K\u0101\u015bm\u012bra", "C\u012bna (China)"], "affected_peoples": ["Fishermen", "Boatmen", "Ascetics"], "affected_crops": ["Aquatic produce", "Lotus"], "general_effect": "Maritime disasters, ascetic suffering"},
}

YUDDHA_TYPES = {
    "Bheda": {"description": "Planets overlap", "mundane_effect": "Drought, betrayals"},
    "Ullekha": {"description": "Paths touch", "mundane_effect": "Royal quarrels"},
    "Amsumardana": {"description": "Rays clash", "mundane_effect": "War, disease"},
    "Apasavya": {"description": "Disc coverage in retrograde", "mundane_effect": "Regional conflicts"},
}

ELEMENT_TRIGONS = {
    "Fire": {"signs": ["Aries", "Leo", "Sagittarius"], "mundane_theme": "Wars, religious movements"},
    "Earth": {"signs": ["Taurus", "Virgo", "Capricorn"], "mundane_theme": "Industry, agriculture, finance"},
    "Air": {"signs": ["Gemini", "Libra", "Aquarius"], "mundane_theme": "Tech, communication, globalization"},
    "Water": {"signs": ["Cancer", "Scorpio", "Pisces"], "mundane_theme": "Spirituality, arts, dissolution"},
}

KURMA_VIBHAGA = {
    0: {"division": "NE", "modern_approx": "Kashmir, NE India, Nepal, Tibet, China"},
    1: {"division": "NE-E", "modern_approx": "UP, Haryana, Delhi NCR, Rajasthan (E)"},
    2: {"division": "E", "modern_approx": "Yamuna basin, Bihar, Central Asia"},
    3: {"division": "SE", "modern_approx": "Bengal, Odisha, AP, Telangana"},
    4: {"division": "SE", "modern_approx": "Bengal, Odisha, Central India, Karnataka"},
    5: {"division": "S", "modern_approx": "Sindh, Malwa, Central MP"},
    6: {"division": "SW", "modern_approx": "Gujarat, Rajasthan (W), Maharashtra (W)"},
    7: {"division": "W", "modern_approx": "Punjab, West Pakistan, Afghanistan"},
    8: {"division": "W", "modern_approx": "Persia, Afghanistan, Balochistan, Arabia"},
    9: {"division": "NW", "modern_approx": "NW India, Ladakh, Central Asia"},
    10: {"division": "NW", "modern_approx": "NW India, Turkestan"},
    11: {"division": "NE", "modern_approx": "Kashmir, NE India, China"},
}

EARTHQUAKE_MANDALAS = {
    "Vayu": {"nak_indices": [0, 5, 7, 13, 14, 15, 12], "description": "Smoky skies, dust storms", "effect": "Respiration issues, crop failure"},
    "Agni": {"nak_indices": [1, 2, 8, 10, 11, 15, 25], "description": "Heatwaves, meteors", "effect": "Fires, drought, conflicts"},
    "Indra": {"nak_indices": [3, 17, 18, 27, 22, 23, 21], "description": "Thunder without rain", "effect": "Harm to elite/kings"},
    "Varuna": {"nak_indices": [6, 9, 19, 20, 24, 26, 27], "description": "Rainbows, heavy clouds", "effect": "Floods, oceanic prosperity"},
}

COMMODITY_SIGNIFICATORS = {
    "Gold/Bullion": ["Sun", "Jupiter"],
    "Silver/Liquids": ["Moon", "Venus"],
    "Copper/Electronics": ["Mars"],
    "Grains/Agri": ["Jupiter", "Mercury"],
    "Oil/Iron/Crude": ["Saturn"],
    "Chemicals/Tech": ["Rahu"],
}

# =============================================================================
# SUBSYSTEM CALCULATIONS
# =============================================================================

def calculate_eclipse_mundane_effects(sign_idx: int, etype: str = "Solar", total: bool = False, malefic: bool = False) -> Dict[str, Any]:
    data = ECLIPSE_EFFECTS_BY_SIGN.get(sign_idx, ECLIPSE_EFFECTS_BY_SIGN[0])
    severity = "Extreme" if total and malefic else "High" if total or malefic else "Moderate"
    return {
        "source": "B\u1e5bhat Sa\u1e41hit\u0101 Ch. 5",
        "type": etype, "sign": data["sign"], "severity": severity,
        "affected_regions": data["affected_regions"], "effect": data["general_effect"]
    }

def calculate_graha_yuddha(p1: str, p2: str, long1: float, long2: float, lat1: float = 0, lat2: float = 0) -> Dict[str, Any]:
    diff = abs(long1 - long2)
    if diff > 180: diff = abs(360 - diff)
    if diff > 5: return {"is_yuddha": False}
    
    ytype = "Bheda" if diff < 1 else "Ullekha" if diff < 3 else "Amsumardana"
    victor = p1 if (p1 == "Venus" or (p2 != "Venus" and lat1 > lat2)) else p2
    
    return {
        "is_yuddha": True, "type": ytype, "planets": [p1, p2], "victor": victor,
        "effect": YUDDHA_TYPES[ytype]["mundane_effect"]
    }

def calculate_jupiter_saturn_conjunction(sign_idx: int, jlong: float, slong: float) -> Dict[str, Any]:
    element = ["Fire", "Earth", "Air", "Water"][sign_idx % 4] # Simplified
    if sign_idx in [0, 4, 8]: element = "Fire"
    elif sign_idx in [1, 5, 9]: element = "Earth"
    elif sign_idx in [2, 6, 10]: element = "Air"
    else: element = "Water"
    
    return {
        "source": "B\u1e5bhat Sa\u1e41hit\u0101 Ch. 17",
        "sign": sign_idx, "element": element, "theme": ELEMENT_TRIGONS[element]["mundane_theme"],
        "brihat_samhita_effect": "Unrest and capital instability"
    }

def calculate_mundane_transit_effects(planet: str, sign_idx: int) -> Dict[str, Any]:
    region = KURMA_VIBHAGA.get(sign_idx, KURMA_VIBHAGA[0])
    effects = {
        "Saturn": "Agricultural hardship, prolonged pressure",
        "Jupiter": "Prosperity and religious expansion",
        "Mars": "Conflicts, fires, and military action",
        "Rahu": "Epidemics, hidden corruption, foreign intrigue"
    }
    return {
        "planet": planet, "direction": region["division"], "region": region["modern_approx"],
        "mundane_effect": effects.get(planet, "General transit influence")
    }

def calculate_earthquake_prediction(moon_nak: int, planets: Dict[str, float]) -> Dict[str, Any]:
    mandala = "None"
    for m, info in EARTHQUAKE_MANDALAS.items():
        if moon_nak in info["nak_indices"]:
            mandala = m; break
    
    critical_signs = [1, 5, 9, 1, 6, 10] # Earth/Air
    risk = sum(1 for p in ["Mars", "Saturn", "Rahu"] if p in planets and int(planets[p]/30) in critical_signs)
    
    return {
        "source": "B\u1e5bhat Sa\u1e41hit\u0101 Ch. 32",
        "mandala": mandala, "risk_level": "High" if risk >= 2 else "Low",
        "indicator": EARTHQUAKE_MANDALAS.get(mandala, {}).get("description", "None")
    }

def calculate_rainfall_analysis(planets: Dict[str, float]) -> Dict[str, Any]:
    indicators = []
    if "Venus" in planets and "Mercury" in planets and abs(planets["Venus"] - planets["Mercury"]) < 10:
        indicators.append("Budha-Shukra Proximity: High rainfall potential")
    if "Mars" in planets and "Ketu" in planets and int(planets["Mars"]/30) in [0, 4, 8] and abs(planets["Mars"] - planets["Ketu"]) < 10:
        indicators.append("Mars-Ketu Fire Alignment: Heatwaves and dry spells")
        
    return {
        "source": "B\u1e5bhat Sa\u1e41hit\u0101 Ch. 21",
        "weather_signatures": indicators if indicators else ["Standard seasonal cycles"]
    }

def calculate_commodity_prices(planets: Dict[str, float]) -> Dict[str, Any]:
    trends = {}
    for commodity, rulers in COMMODITY_SIGNIFICATORS.items():
        score = sum(1 if r in ["Saturn", "Mars", "Rahu"] else -1 if r in ["Jupiter", "Venus"] else 0 for r in rulers if r in planets)
        trends[commodity] = "Teji (Rise)" if score > 0 else "Mandi (Fall)" if score < 0 else "Stable"
    return {"trends": trends}

# =============================================================================
# MAIN INTEGRATION
# =============================================================================

def calculate_samhita_analysis(planets: Dict[str, float]) -> Dict[str, Any]:
    """Legacy/Aggregated analysis for general planet transits."""
    res = {"source": "B\u1e5bhat Sa\u1e41hit\u0101"}
    
    # Eclipses
    if "Sun" in planets and "Rahu" in planets and abs(planets["Sun"] - planets["Rahu"]) < 18:
        res["eclipses"] = calculate_eclipse_mundane_effects(int(planets["Sun"]/30), total=abs(planets["Sun"] - planets["Rahu"]) < 5)
    
    # War
    wars = []
    tara = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    for i, p1 in enumerate(tara):
        for p2 in tara[i+1:]:
            if p1 in planets and p2 in planets:
                w = calculate_graha_yuddha(p1, p2, planets[p1], planets[p2])
                if w["is_yuddha"]: wars.append(w)
    res["planetary_wars"] = wars
    
    # Conjunction
    if "Jupiter" in planets and "Saturn" in planets and abs(planets["Jupiter"] - planets["Saturn"]) < 15:
        res["jupiter_saturn_junction"] = calculate_jupiter_saturn_conjunction(int(planets["Jupiter"]/30), planets["Jupiter"], planets["Saturn"])
        
    # Transits
    res["major_transits"] = [calculate_mundane_transit_effects(p, int(planets.get(p, 0)/30)) for p in ["Saturn", "Jupiter", "Rahu", "Mars"] if p in planets]
    
    return res

def calculate_global_world_status(planets: Dict[str, float]) -> Dict[str, Any]:
    """Person-independent World Status report."""
    moon_long = planets.get("Moon", 0.0)
    moon_nak = int(moon_long / (360/27)) % 27
    
    return {
        "report_type": "World Status (Dynamic Samhita)",
        "timestamp_context": "Current transit positions used",
        "earthquake_risk": calculate_earthquake_prediction(moon_nak, planets),
        "weather_rainfall": calculate_rainfall_analysis(planets),
        "commodity_markets": calculate_commodity_prices(planets),
        "general_mundane_context": calculate_samhita_analysis(planets)
    }
