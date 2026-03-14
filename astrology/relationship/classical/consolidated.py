"""
Classical Texts Engine - Consolidated

Covers:
- Brihat Jātaka (Varāhamihira, 6th Century)
- Sārāvalī (Kalyāṇavarman, 10th Century)
- Phaladīpikā (Mantreśvara, 13th-15th Century)
- Jātaka Pārijāta (Vaidyanātha Dīkṣita, 15th Century)
- Uttarā Kālāmṛta (Kālidāsa, post-16th Century)
- Chamatkāra Cintāmaṇi (Bhatta Narayana)
"""

from typing import Dict, Any, List
from astrology.core import get_sign, get_sign_lon, get_house_num_from_lagna
from astrology.constants import (
    SIGN_LORDS, ZODIAC_SIGNS, NATURAL_MALEFICS, MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS,
    EXALTATION_SIGNS, DEBILITATION_SIGNS,
)


class BrihatJatakaEngine:
    """Brihat Jātaka (Varāhamihira, 6th Century CE)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int):
        self.planets = planets
        self.asc_sign = asc_sign
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """Chapter 1, 3, 7, 8: Marriage analysis"""
        results = {}
        
        # Chapter 1: 7H functions
        seventh_planets = self._get_planets_in_house(7)
        if seventh_planets:
            results["Seventh_House_Functions"] = {
                "Planets": seventh_planets,
                "Effect": "Wife, generosity, respect - modified by planets present"
            }
        
        # Chapter 3: Navamsa for marriage strength
        results["Navamsa_Importance"] = {
            "Note": "Always check D9 for marriage strength confirmation",
            "Source": "Brihat Jātaka Chapter 3"
        }
        
        # Chapter 7: Multiple marriages
        mixed_planets = self._check_mixed_planets_in_7h()
        if mixed_planets:
            results["Multiple_Marriages"] = {
                "Indicator": "Mixed planets in 7H",
                "Effect": "More than one marriage",
                "Source": "Brihat Jātaka Chapter 7"
            }
        
        # Chapter 8: Spouse death, widowhood
        malefic_aspect = self._check_malefic_aspect_to_7l()
        if malefic_aspect:
            results["Widowhood_Indicator"] = {
                "Indicator": "Malefic aspects on 7L",
                "Effect": "Widowhood, loss of spouse",
                "Source": "Brihat Jātaka Chapter 8"
            }
        
        return results
    
    def _get_planets_in_house(self, house: int) -> List[str]:
        planets = []
        for p, lon in self.planets.items():
            sign = get_sign(lon)
            h = get_house_num_from_lagna(sign, self.asc_sign)
            if h == house:
                planets.append(p)
        return planets
    
    def _check_mixed_planets_in_7h(self) -> bool:
        seventh = self._get_planets_in_house(7)
        if not seventh:
            return False
        benefics = [p for p in seventh if p in ["Jupiter", "Venus", "Moon", "Mercury"]]
        malefics = [p for p in seventh if p in NATURAL_MALEFICS]
        return bool(benefics) and bool(malefics)
    
    def _check_malefic_aspect_to_7l(self) -> bool:
        # Simplified check
        return False


class SaravaliEngine:
    """Sārāvalī (Kalyāṇavarman, 10th Century CE)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int):
        self.planets = planets
        self.asc_sign = asc_sign
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """Marriage yogas and timing rules"""
        results = {}
        
        # Venus in dual sign = two marriages
        if "Venus" in self.planets:
            ven_sign = get_sign(self.planets["Venus"])
            if ven_sign in DUAL_SIGNS:
                results["Venus_In_Dual_Sign"] = {
                    "Effect": "Multiple marriages or complex relationships",
                    "Source": "Sārāvalī"
                }
        
        # Trimsamsa rules: woman given as second wife
        results["Trimsamsa_Rules"] = {
            "Note": "Check D30 for second wife indicators",
            "Source": "Sārāvalī"
        }
        
        return results


class PhaladipikaEngine:
    """Phaladīpikā (Mantreśvara, 13th-15th Century CE)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int):
        self.planets = planets
        self.asc_sign = asc_sign
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """Practical manual - 865 slokas across 28 chapters"""
        results = {}
        
        # Chapter 9, Sloka 10: Capricorn ascendant
        if self.asc_sign == 9:  # Capricorn
            results["Capricorn_Ascendant"] = {
                "Effect": "May become involved with older woman",
                "Source": "Phaladīpikā Chapter 9, Sloka 10"
            }
        
        # Venus placement = spouse beauty
        if "Venus" in self.planets:
            ven_sign = get_sign(self.planets["Venus"])
            ven_dignity = self._get_dignity("Venus", self.planets["Venus"])
            results["Venus_For_Spouse_Beauty"] = {
                "Sign": ZODIAC_SIGNS[ven_sign],
                "Dignity": ven_dignity,
                "Effect": "Spouse beauty and attractiveness",
                "Source": "Phaladīpikā"
            }
        
        # Rahu/Ketu chapters show karmic marriage patterns
        if "Rahu" in self.planets or "Ketu" in self.planets:
            results["Nodes_Karmic_Patterns"] = {
                "Note": "Rahu/Ketu placement shows karmic marriage patterns",
                "Source": "Phaladīpikā"
            }
        
        return results
    
    def _get_dignity(self, planet: str, lon: float) -> str:
        sign = get_sign(lon)
        if EXALTATION_SIGNS.get(planet) == sign:
            return "Exalted"
        if DEBILITATION_SIGNS.get(planet) == sign:
            return "Debilitated"
        return "Neutral"


class JatakaParijataEngine:
    """Jātaka Pārijāta (Vaidyanātha Dīkṣita, 15th Century CE)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int):
        self.planets = planets
        self.asc_sign = asc_sign
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """7H analysis, no-marriage yogas, conception timing"""
        results = {}
        
        # No-marriage yogas
        dhuma_in_7 = self._check_dhuma_in_7h()
        if dhuma_in_7:
            results["No_Marriage_Yoga"] = {
                "Indicator": "Dhuma in 7H",
                "Effect": "No marriage or spouse death",
                "Source": "Jātaka Pārijāta"
            }
        
        # Conception timing
        results["Conception_Timing"] = {
            "Note": "Check 5H lord and Jupiter for conception timing",
            "Source": "Jātaka Pārijāta"
        }
        
        return results
    
    def _check_dhuma_in_7h(self) -> bool:
        # Dhuma = Sun + 133° 20'
        if "Sun" not in self.planets:
            return False
        from astrology.core import normalize
        dhuma_lon = normalize(self.planets["Sun"] + 133.33)
        dhuma_sign = get_sign(dhuma_lon)
        seventh_sign = (self.asc_sign + 6) % 12
        return dhuma_sign == seventh_sign


class UttaraKalamritaEngine:
    """Uttarā Kālāmṛta (Kālidāsa, post-16th Century)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int, planetary_states: Dict = None):
        self.planets = planets
        self.asc_sign = asc_sign
        self.planetary_states = planetary_states or {}
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """Chapter 7: 7H investigation, marriage days, retrograde Jupiter"""
        results = {}
        
        # Chapter 7: 7th House Investigation
        results["Seventh_House_Investigation"] = {
            "Topics": ["Marriage", "unchastity", "winning love", "enemies"],
            "Source": "Uttarā Kālāmṛta Chapter 7"
        }
        
        # Marriage days: Monday, Wednesday, Thursday, Friday
        results["Auspicious_Marriage_Days"] = {
            "Days": ["Monday", "Wednesday", "Thursday", "Friday"],
            "Source": "Uttarā Kālāmṛta"
        }
        
        # Retrograde Jupiter delays marriage
        if "Jupiter" in self.planetary_states:
            if self.planetary_states["Jupiter"].get("is_retrograde", False):
                results["Retrograde_Jupiter"] = {
                    "Effect": "Delays marriage, guidance, or expansion",
                    "Source": "Uttarā Kālāmṛta"
                }
        
        # Chapter 34.26-38: If Upapada is exalted, second marriage
        results["Upapada_Exalted"] = {
            "Rule": "If Upapada is exalted, second marriage is bound to be there",
            "Source": "Uttarā Kālāmṛta Chapter 34.26-38"
        }
        
        return results


class ChamatkaraCintamaniEngine:
    """Chamatkāra Cintāmaṇi (Bhatta Narayana, 108 Shlokas)"""
    
    def __init__(self, planets: Dict[str, float], asc_sign: int):
        self.planets = planets
        self.asc_sign = asc_sign
    
    def analyze_marriage(self) -> Dict[str, Any]:
        """7H love/marriage, two marriages for fire signs, Moon in houses"""
        results = {}
        
        # Fire sign ascendants = two marriages
        if self.asc_sign in [0, 4, 8]:  # Aries, Leo, Sagittarius
            results["Fire_Sign_Ascendant"] = {
                "Sign": ZODIAC_SIGNS[self.asc_sign],
                "Effect": "Classic indicator for potentially two marriages",
                "Source": "Chamatkāra Cintāmaṇi"
            }
        
        # Moon in houses: Material gains, enjoyment from women
        if "Moon" in self.planets:
            moon_sign = get_sign(self.planets["Moon"])
            moon_house = get_house_num_from_lagna(moon_sign, self.asc_sign)
            results["Moon_In_Houses"] = {
                "House": moon_house,
                "Effect": "Material gains, enjoyment from women",
                "Source": "Chamatkāra Cintāmaṇi"
            }
        
        # Difficulty + loves independence = late marriage
        results["Late_Marriage_Indicator"] = {
            "Rule": "Difficulty + loves independence = late marriage",
            "Source": "Chamatkāra Cintāmaṇi"
        }
        
        return results
