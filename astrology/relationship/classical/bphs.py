"""
Bṛhat Parāśara Horā Śāstra (BPHS) Engine

Covers marriage predictions from:
- Chapters 21-24: Bhava Adhyaya (House Effects)
- Chapters 34-37: Graha Chara (Planetary Movements)
- Chapters 38-45: Dasha Adhyaya, Vesi/Vosi Yogas
- Chapters 44-45: Marriage timing, Vimshottari Dasha
- Chapter 18: Specific marriage rules
"""

from typing import Dict, Any, List, Optional
from astrology.core import get_sign, get_sign_lon, get_house_num_from_lagna, normalize, get_angular_distance
from astrology.constants import (
    PLANETS_LIST, SIGN_LORDS, ZODIAC_SIGNS, NATURAL_MALEFICS, NATURAL_BENEFICS,
    MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS, NAKSHATRAS, NAKSHATRA_LORDS,
    EXALTATION_SIGNS, DEBILITATION_SIGNS, MOOLATRIKONA_RANGES, ASPECT_RULES,
    KENDRA_HOUSES, TRIKONA_HOUSES, DUSTHANA_HOUSES, UPACHAYA_HOUSES,
)


class BPHSEngine:
    """
    BPHS Marriage Prediction Engine
    
    Implements all marriage-related rules from Bṛhat Parāśara Horā Śāstra.
    """
    
    def __init__(
        self,
        planets: Dict[str, float],
        asc_lon: float,
        moon_lon: float,
        planetary_states: Optional[Dict] = None,
        dasha_data: Optional[Dict] = None,
    ):
        self.planets = planets
        self.asc_lon = asc_lon
        self.moon_lon = moon_lon
        self.asc_sign = get_sign(asc_lon)
        self.moon_sign = get_sign(moon_lon)
        self.planetary_states = planetary_states or {}
        self.dasha_data = dasha_data or {}
        
        # Calculate key points
        self.seventh_sign = (self.asc_sign + 6) % 12
        self.seventh_lord = SIGN_LORDS[self.seventh_sign]
        
    def analyze_spouse_traits(self) -> Dict[str, Any]:
        """
        BPHS Chapter 18: Spouse Traits & Characteristics
        
        Returns:
            Dict with spouse trait analysis per BPHS
        """
        traits = {}
        
        # 1. 7th Lord Dignity (BPHS Ch 18)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            sl_deg = get_sign_lon(sl_lon)
            
            # Check exaltation
            if EXALTATION_SIGNS.get(self.seventh_lord) == sl_sign:
                traits["Seventh_Lord_Exalted"] = {
                    "Effect": "Full happiness through spouse, virtuous partner",
                    "Source": "BPHS Chapter 18"
                }
            
            # Check debilitation
            if DEBILITATION_SIGNS.get(self.seventh_lord) == sl_sign:
                traits["Seventh_Lord_Debilitated"] = {
                    "Effect": "Sickly spouse, marital troubles",
                    "Source": "BPHS Chapter 18"
                }
            
            # Check Moolatrikona
            if self.seventh_lord in MOOLATRIKONA_RANGES:
                mt_sign, mt_start, mt_end = MOOLATRIKONA_RANGES[self.seventh_lord]
                if sl_sign == mt_sign and mt_start <= sl_deg <= mt_end:
                    traits["Seventh_Lord_Moolatrikona"] = {
                        "Effect": "Excellent marriage, high-status spouse",
                        "Source": "BPHS Chapter 18"
                    }
            
            # Check own sign
            owned_signs = [s for s, l in SIGN_LORDS.items() if l == self.seventh_lord]
            if sl_sign in owned_signs:
                traits["Seventh_Lord_Own_Sign"] = {
                    "Effect": "Happy marriage, compatible spouse",
                    "Source": "BPHS Chapter 18"
                }
        
        # 2. 7th Lord House Placement (BPHS Ch 18)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            sl_house = get_house_num_from_lagna(sl_sign, self.asc_sign)
            
            house_effects = {
                1: "Spouse comes through self/social circle, known from childhood",
                2: "Spouse from wealthy family, focused on family values",
                3: "Spouse is neighbor or met through siblings/short travels",
                4: "Spouse met through mother's side, nurturing and stable",
                5: "Love marriage indicator, creative/met in recreational settings",
                6: "Sickly spouse, met through service/work, possible disputes",
                7: "Spouse from similar background, strong mutual attraction",
                8: "Spouse brings transformation, hidden wealth, secretive nature",
                9: "Spouse met through higher learning/long travel, spiritual",
                10: "Spouse provides career support, status-oriented",
                11: "Spouse met through friends, brings gains and fulfillment",
                12: "Spouse from foreign land or met in isolation/spiritual retreat"
            }
            
            traits["Seventh_Lord_House_Placement"] = {
                "House": sl_house,
                "Effect": house_effects.get(sl_house, "General placement"),
                "Source": "BPHS Chapter 18"
            }
            
            # Special BPHS rule: 7L in 6th/8th/12th
            if sl_house in [6, 8, 12]:
                traits["Seventh_Lord_Dusthana"] = {
                    "Effect": "Sickly wife, marital troubles, possible widowhood",
                    "Severity": "High" if sl_house == 8 else "Medium",
                    "Source": "BPHS Chapter 18"
                }
        
        # 3. Planets in 7th House (BPHS Ch 18)
        seventh_house_planets = self._get_planets_in_house(7)
        if seventh_house_planets:
            planet_effects = []
            for p in seventh_house_planets:
                effect = self._get_planet_in_seventh_effect(p)
                planet_effects.append({
                    "Planet": p,
                    "Effect": effect,
                    "Source": "BPHS Chapter 18"
                })
            traits["Planets_In_Seventh_House"] = planet_effects
        
        # 4. Venus Placement (BPHS Ch 18)
        if "Venus" in self.planets:
            ven_lon = self.planets["Venus"]
            ven_sign = get_sign(ven_lon)
            ven_house = get_house_num_from_lagna(ven_sign, self.asc_sign)
            
            traits["Venus_Placement"] = {
                "House": ven_house,
                "Sign": ZODIAC_SIGNS[ven_sign],
                "Effect": "Spouse beauty, attractiveness, marital happiness",
                "Source": "Phaladīpikā / BPHS"
            }
            
            # Venus in 7th = exceedingly libidinous/passionate
            if ven_house == 7:
                traits["Venus_In_Seventh"] = {
                    "Effect": "Exceedingly passionate spouse, strong physical attraction",
                    "Source": "BPHS Chapter 18"
                }
        
        return traits
    
    def analyze_marriage_timing(self) -> Dict[str, Any]:
        """
        BPHS Chapters 44-45: Marriage Timing via Vimshottari Dasha
        
        Returns:
            Dict with timing analysis
        """
        timing = {}
        
        # 1. Identify Dasha Lords for Marriage
        marriage_lords = set()
        marriage_lords.add(self.seventh_lord)  # 7L
        marriage_lords.add("Venus")  # Karaka
        
        # 2L (family formation)
        second_sign = (self.asc_sign + 1) % 12
        marriage_lords.add(SIGN_LORDS[second_sign])
        
        # 11L (fulfillment)
        eleventh_sign = (self.asc_sign + 10) % 12
        marriage_lords.add(SIGN_LORDS[eleventh_sign])
        
        timing["Marriage_Dasha_Lords"] = list(marriage_lords)
        
        # 2. Check Current Dasha Period
        if self.dasha_data:
            current_period = self._get_current_dasha_period()
            if current_period:
                dasha_lord = current_period.get("dasha_lord")
                antardasha_lord = current_period.get("antardasha_lord")
                
                is_marriage_period = (
                    dasha_lord in marriage_lords or
                    antardasha_lord in marriage_lords
                )
                
                timing["Current_Period"] = {
                    "Dasha_Lord": dasha_lord,
                    "Antardasha_Lord": antardasha_lord,
                    "Is_Marriage_Period": is_marriage_period,
                    "Source": "BPHS Chapters 44-45"
                }
        
        # 3. Horā Sāra Rule: Saturn-Venus-Rahu bhukti
        timing["Special_Combinations"] = {
            "Saturn_Venus_Rahu_Bhukti": "Marriage periods (Horā Sāra)",
            "Source": "Horā Sāra"
        }
        
        return timing
    
    def analyze_multiple_marriages(self) -> Dict[str, Any]:
        """
        BPHS Chapter 18: Multiple Marriages & Second Marriage
        
        Returns:
            Dict with multiple marriage analysis
        """
        indicators = []
        
        # 1. 7L in Saturn/Venus sign + benefic aspect (BPHS 18.6-21)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            
            # Saturn signs: Capricorn (9), Aquarius (10)
            # Venus signs: Taurus (1), Libra (6)
            if sl_sign in [1, 6, 9, 10]:
                # Check for benefic aspect
                benefic_aspect = self._check_benefic_aspect_to_7l()
                if benefic_aspect:
                    indicators.append({
                        "Indicator": "7L in Saturn/Venus sign + benefic aspect",
                        "Effect": "Many wives/partners",
                        "Source": "BPHS 18.6-21"
                    })
        
        # 2. 7L debilitated + malefic + eunuch Navamsa (BPHS 18.6-21)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            sl_deg = get_sign_lon(sl_lon)
            
            is_debilitated = DEBILITATION_SIGNS.get(self.seventh_lord) == sl_sign
            
            if is_debilitated:
                # Check conjunction with malefic
                malefics_in_sign = self._get_malefics_in_sign(sl_sign)
                if malefics_in_sign:
                    # Check Navamsa (eunuch planets: Moon, Saturn)
                    d9_sign = self._get_navamsa_sign(sl_lon)
                    eunuch_in_d9 = self._check_eunuch_planets_in_d9(d9_sign)
                    
                    if eunuch_in_d9:
                        indicators.append({
                            "Indicator": "7L debilitated + malefic + eunuch Navamsa",
                            "Effect": "Two wives (exact BPHS rule)",
                            "Source": "BPHS 18.6-21"
                        })
        
        # 3. Mixed benefics/malefics in 7H (BPHS)
        seventh_planets = self._get_planets_in_house(7)
        if seventh_planets:
            benefics_in_7 = [p for p in seventh_planets if p in NATURAL_BENEFICS]
            malefics_in_7 = [p for p in seventh_planets if p in NATURAL_MALEFICS]
            
            if benefics_in_7 and malefics_in_7:
                indicators.append({
                    "Indicator": "Mixed benefics/malefics in 7H",
                    "Effect": "More than one marriage",
                    "Source": "BPHS"
                })
        
        return {
            "Indicators": indicators if indicators else ["No strong indicators for multiple marriages"],
            "Total_Count": len(indicators)
        }
    
    def analyze_extra_marital_affairs(self) -> Dict[str, Any]:
        """
        BPHS Chapter 18: Extra-Marital Affairs & Illicit Relations
        
        Returns:
            Dict with affair analysis
        """
        indicators = []
        
        # 1. Venus + Saturn conjunction (BPHS)
        if "Venus" in self.planets and "Saturn" in self.planets:
            ven_lon = self.planets["Venus"]
            sat_lon = self.planets["Saturn"]
            
            if get_sign(ven_lon) == get_sign(sat_lon):
                indicators.append({
                    "Indicator": "Venus + Saturn conjunction",
                    "Effect": "Extra-marital affairs, cold/duty-bound relationships",
                    "Source": "BPHS"
                })
        
        # 2. Venus + malefics in 7H (BPHS Ch 18)
        seventh_planets = self._get_planets_in_house(7)
        if "Venus" in seventh_planets:
            malefics_with_venus = [p for p in seventh_planets if p in NATURAL_MALEFICS and p != "Venus"]
            if malefics_with_venus:
                indicators.append({
                    "Indicator": f"Venus + malefics ({', '.join(malefics_with_venus)}) in 7H",
                    "Effect": "Illicit relations, spouse incurs evils",
                    "Source": "BPHS Chapter 18"
                })
        
        # 3. 7L with malefics (BPHS)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            malefics_with_7l = self._get_malefics_in_sign(sl_sign)
            if malefics_with_7l:
                indicators.append({
                    "Indicator": f"7L with malefics ({', '.join(malefics_with_7l)})",
                    "Effect": "Spouse incurs evils, possible affairs",
                    "Source": "BPHS"
                })
        
        # 4. 5H affliction + Venus (Phaladeepika)
        fifth_planets = self._get_planets_in_house(5)
        malefics_in_5 = [p for p in fifth_planets if p in NATURAL_MALEFICS]
        if "Venus" in fifth_planets and malefics_in_5:
            indicators.append({
                "Indicator": "Venus + malefics in 5H",
                "Effect": "Secret love affairs, illicit romance",
                "Source": "Phaladeepika"
            })
        
        # 5. 8H activation + Venus (Deva Keralam)
        eighth_planets = self._get_planets_in_house(8)
        if "Venus" in eighth_planets or ("Venus" in self.planets and get_sign(self.planets["Venus"]) == (self.asc_sign + 7) % 12):
            if "Rahu" in eighth_planets:
                indicators.append({
                    "Indicator": "Venus + Rahu in 8H",
                    "Effect": "Hidden relationships, transformation through affairs",
                    "Source": "Deva Keralam Book 3"
                })
        
        return {
            "Indicators": indicators if indicators else ["No strong indicators for extra-marital affairs"],
            "Total_Count": len(indicators)
        }
    
    def analyze_past_life_karma(self) -> Dict[str, Any]:
        """
        BPHS Chapters 38-45: Past Life Karma & Relationships
        
        Returns:
            Dict with past life karma analysis
        """
        karma = {}
        
        # 1. 8th House Afflictions (BPHS Ch 38-45)
        eighth_planets = self._get_planets_in_house(8)
        if eighth_planets:
            malefics_in_8 = [p for p in eighth_planets if p in NATURAL_MALEFICS]
            karma["Eighth_House_Afflictions"] = {
                "Planets": eighth_planets,
                "Malefics": malefics_in_8,
                "Effect": "Past life curses affecting marriage, transformation",
                "Source": "BPHS Chapters 38-45"
            }
        
        # 2. 12th House from 7H (BPHS Ch 21-24)
        twelfth_from_7th = (self.seventh_sign + 11) % 12
        planets_in_12th_from_7th = self._get_planets_in_sign(twelfth_from_7th)
        if planets_in_12th_from_7th:
            karma["Twelfth_From_Seventh"] = {
                "Sign": ZODIAC_SIGNS[twelfth_from_7th],
                "Planets": planets_in_12th_from_7th,
                "Effect": "Past relationship karma, bed pleasures from previous births",
                "Source": "BPHS Chapters 21-24"
            }
        
        # 3. Rahu in 7H (BPHS Ch 34-37)
        rahu_in_7 = "Rahu" in self._get_planets_in_house(7)
        if rahu_in_7:
            karma["Rahu_In_Seventh"] = {
                "Effect": "Karmic relationship from past birth, unconventional/foreign spouse",
                "Source": "BPHS Chapters 34-37"
            }
        
        # 4. Ketu in 7H (BPHS)
        ketu_in_7 = "Ketu" in self._get_planets_in_house(7)
        if ketu_in_7:
            karma["Ketu_In_Seventh"] = {
                "Effect": "Detachment from spouse, past-life karma, Moksha-oriented",
                "Source": "BPHS"
            }
        
        # 5. Malefics in 7H + Afflicted Venus (BPHS Ch 44-45)
        seventh_planets = self._get_planets_in_house(7)
        malefics_in_7 = [p for p in seventh_planets if p in NATURAL_MALEFICS]
        venus_afflicted = self._is_venus_afflicted()
        
        if malefics_in_7 and venus_afflicted:
            karma["Past_Life_Continuing_Marriage"] = {
                "Malefics_in_7H": malefics_in_7,
                "Venus_Afflicted": venus_afflicted,
                "Effect": "Marriage from past life continuing into this birth",
                "Source": "BPHS Chapters 44-45"
            }
        
        return karma
    
    def analyze_spouse_death_widowhood(self) -> Dict[str, Any]:
        """
        Brihat Jātaka Chapter 8: Spouse Death & Widowhood
        
        Returns:
            Dict with widowhood analysis
        """
        indicators = []
        
        # 1. 7L in 6th/8th/12th (BPHS Ch 18)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            sl_house = get_house_num_from_lagna(sl_sign, self.asc_sign)
            
            if sl_house in [6, 8, 12]:
                indicators.append({
                    "Indicator": "7th Lord in 6th/8th/12th house",
                    "Effect": "Sickly wife, death of spouse, widowhood",
                    "Severity": "High" if sl_house == 8 else "Medium",
                    "Source": "BPHS Chapter 18"
                })
        
        # 2. Malefic aspects on 7L/7H (Brihat Jātaka Ch 8)
        malefic_aspect_to_7l = self._check_malefic_aspect_to_7l()
        if malefic_aspect_to_7l:
            indicators.append({
                "Indicator": "Malefic aspects to 7th Lord",
                "Effect": "Widowhood, loss of spouse",
                "Source": "Brihat Jātaka Chapter 8"
            })
        
        # 3. Dhuma in 7H (Jātaka Pārijāta)
        # Dhuma = Sun + 133° 20' (approximate)
        if "Sun" in self.planets:
            dhuma_lon = normalize(self.planets["Sun"] + 133.33)
            dhuma_sign = get_sign(dhuma_lon)
            if dhuma_sign == self.seventh_sign:
                indicators.append({
                    "Indicator": "Dhuma (upagraha) in 7H",
                    "Effect": "No marriage or spouse death",
                    "Source": "Jātaka Pārijāta"
                })
        
        return {
            "Indicators": indicators if indicators else ["No strong indicators for widowhood"],
            "Total_Count": len(indicators)
        }
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    def _get_planets_in_house(self, house_num: int) -> List[str]:
        """Get list of planets in a specific house."""
        planets_in_house = []
        for p_name, p_lon in self.planets.items():
            p_sign = get_sign(p_lon)
            p_house = get_house_num_from_lagna(p_sign, self.asc_sign)
            if p_house == house_num:
                planets_in_house.append(p_name)
        return planets_in_house
    
    def _get_planets_in_sign(self, sign_idx: int) -> List[str]:
        """Get list of planets in a specific sign."""
        planets_in_sign = []
        for p_name, p_lon in self.planets.items():
            if get_sign(p_lon) == sign_idx:
                planets_in_sign.append(p_name)
        return planets_in_sign
    
    def _get_malefics_in_sign(self, sign_idx: int) -> List[str]:
        """Get malefic planets in a sign."""
        planets_in_sign = self._get_planets_in_sign(sign_idx)
        return [p for p in planets_in_sign if p in NATURAL_MALEFICS]
    
    def _get_planet_in_seventh_effect(self, planet: str) -> str:
        """Get BPHS effect for planet in 7th house."""
        effects = {
            "Sun": "Proud, authoritative, royal. Potential delay in marriage.",
            "Moon": "Emotional, nurturing, beautiful, but changeable partner.",
            "Mars": "Bold, aggressive, passionate (Kuja Dosha). Intense union.",
            "Mercury": "Intelligent, witty, young-looking, excellent communicator.",
            "Jupiter": "Wise, virtuous, spiritual, mature. Ideal partner.",
            "Venus": "Exceedingly beautiful, artistic, luxurious, highly passionate.",
            "Saturn": "Delayed marriage, older/serious spouse, stable but cold union.",
            "Rahu": "Unconventional, foreign, sudden, karmic past-life bond.",
            "Ketu": "Spiritual, detached, past-life connection, potential isolation."
        }
        return effects.get(planet, "General influence.")
    
    def _is_venus_afflicted(self) -> bool:
        """Check if Venus is afflicted."""
        if "Venus" not in self.planets:
            return False
        
        ven_lon = self.planets["Venus"]
        ven_sign = get_sign(ven_lon)
        ven_dignity = self._get_dignity("Venus", ven_lon)
        
        # Check debilitation/enemy
        if ven_dignity in ["Debilitated", "Enemy"]:
            return True
        
        # Check combustion
        if self.planetary_states.get("Venus", {}).get("is_combust", False):
            return True
        
        # Check malefic conjunction
        malefics_with_venus = self._get_malefics_in_sign(ven_sign)
        if malefics_with_venus:
            return True
        
        return False
    
    def _get_dignity(self, planet: str, lon: float) -> str:
        """Get planet dignity."""
        sign = get_sign(lon)
        deg = get_sign_lon(lon)
        
        # Exaltation
        if EXALTATION_SIGNS.get(planet) == sign:
            return "Exalted"
        
        # Debilitation
        if DEBILITATION_SIGNS.get(planet) == sign:
            return "Debilitated"
        
        # Moolatrikona
        if planet in MOOLATRIKONA_RANGES:
            mt_sign, mt_start, mt_end = MOOLATRIKONA_RANGES[planet]
            if sign == mt_sign and mt_start <= deg <= mt_end:
                return "Moolatrikona"
        
        # Own sign
        owned_signs = [s for s, l in SIGN_LORDS.items() if l == planet]
        if sign in owned_signs:
            return "Own"
        
        return "Neutral"
    
    def _check_benefic_aspect_to_7l(self) -> bool:
        """Check if 7L receives benefic aspect."""
        if self.seventh_lord not in self.planets:
            return False
        
        sl_lon = self.planets[self.seventh_lord]
        sl_sign = get_sign(sl_lon)
        
        # Check aspects from benefics
        for p in NATURAL_BENEFICS:
            if p not in self.planets:
                continue
            
            p_lon = self.planets[p]
            p_sign = get_sign(p_lon)
            
            # Check 7th aspect
            if (p_sign + 6) % 12 == sl_sign:
                return True
            
            # Check special aspects for Jupiter (5th, 9th)
            if p == "Jupiter":
                if (p_sign + 4) % 12 == sl_sign or (p_sign + 8) % 12 == sl_sign:
                    return True
        
        return False
    
    def _check_malefic_aspect_to_7l(self) -> bool:
        """Check if 7L receives malefic aspect."""
        if self.seventh_lord not in self.planets:
            return False
        
        sl_lon = self.planets[self.seventh_lord]
        sl_sign = get_sign(sl_lon)
        
        # Check aspects from malefics
        for p in NATURAL_MALEFICS:
            if p not in self.planets:
                continue
            
            p_lon = self.planets[p]
            p_sign = get_sign(p_lon)
            
            # Check 7th aspect
            if (p_sign + 6) % 12 == sl_sign:
                return True
            
            # Check special aspects for Mars (4th, 8th) and Saturn (3rd, 10th)
            if p == "Mars":
                if (p_sign + 3) % 12 == sl_sign or (p_sign + 7) % 12 == sl_sign:
                    return True
            if p == "Saturn":
                if (p_sign + 2) % 12 == sl_sign or (p_sign + 9) % 12 == sl_sign:
                    return True
        
        return False
    
    def _get_navamsa_sign(self, lon: float) -> int:
        """Get Navamsa sign from longitude."""
        from astrology.horoscope.divisional import divisional
        sign_idx, _ = divisional(lon, 9)
        return int(sign_idx)
    
    def _check_eunuch_planets_in_d9(self, d9_sign: int) -> bool:
        """Check if eunuch planets (Moon, Saturn) are in D9 sign."""
        # Simplified check - in real implementation, check actual D9 chart
        eunuch_planets = ["Moon", "Saturn"]
        for p in eunuch_planets:
            if p in self.planets:
                p_d9_sign = self._get_navamsa_sign(self.planets[p])
                if p_d9_sign == d9_sign:
                    return True
        return False
    
    def _get_current_dasha_period(self) -> Optional[Dict]:
        """Get current dasha period from dasha data."""
        # Simplified - in real implementation, parse dasha timeline
        if self.dasha_data and isinstance(self.dasha_data, list) and len(self.dasha_data) > 0:
            return self.dasha_data[0]
        return None
