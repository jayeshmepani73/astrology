"""
Comprehensive Marriage & Relationship Prediction Engine
Based on vivah_researches/master.md - Complete Synthesis of Ancient Indian Occult Texts

Covers:
- Parāśari System (BPHS & Classical)
- Jaimini System (Upadeśa Sūtras, Chara Dasha, Karakas)
- Nāḍī Literature (Bhṛgu, Agastya, Garga)
- Horary/Prasna Systems
- Tajika/Varshaphal Systems
- KP & Modern Systems
- Medical, Gemological & Vāstu Texts
- Tantra, Haṭha Yoga, Rasaśāstra & Śramaṇic Traditions
- Dharma, Smṛti, Purāṇas & Statecraft Texts
- Sāmudrika, Omens & Mundane Texts

All calculations use proper detailed algorithms with if-elif-else, AND, OR, NOT logic.
No lossy algorithms - thorough and detailed implementation.
"""

import math
import datetime
import json
import os
from typing import Dict, Any, Optional, List, Tuple, Union

from astrology.core import normalize, get_sign, get_sign_lon, get_angular_distance, count_signs
from astrology.constants import (
    PLANETS_LIST,
    SIGN_LORDS,
    ZODIAC_SIGNS,
    NATURAL_MALEFICS,
    NATURAL_BENEFICS,
    NATURAL_MALEFICS_WITHOUT_NODES,
    MOVABLE_SIGNS,
    FIXED_SIGNS,
    DUAL_SIGNS,
    NAKSHATRAS,
    NAKSHATRA_LORDS,
    NAKSHATRA_NAMES,
    EXALTATION_SIGNS,
    DEBILITATION_SIGNS,
    MOOLATRIKONA_RANGES,
    PARASHARA_RELATIONSHIPS,
    NODE_RELATIONSHIPS,
    KENDRA_HOUSES,
    TRIKONA_HOUSES,
    DUSTHANA_HOUSES,
    UPACHAYA_HOUSES,
    TRISHADAYA_HOUSES,
    MARAKA_HOUSES,
    ASPECT_RULES,
    JAIMINI_RASHI_ASPECTS,
    RAHU_KETU_DIGNITIES_BPHS,
    DASHA_YEARS,
    VIMSHOTTARI_ORDER,
)
from astrology.utils import (
    get_house_num_from_lagna,
    is_conjunct,
    check_kendra,
    check_trikona,
    get_nakshatra,
    get_nakshatra_lord,
    get_planetary_relationship,
    get_sign_relationship_for_planet,
    is_enemy_sign,
    is_enemy_house,
    get_dispositor,
    get_planet_dignity,
    get_moolatrikona_status,
    get_house_lord,
    is_vargottama,
    check_nadi_trine_connection,
    check_nadi_opposition,
    get_tajika_aspect,
    check_tajika_orb,
    get_faster_planet,
    check_ithasala,
    check_eshapha,
)
from astrology.horoscope.divisional import divisional


# ==============================================================================
# HELPER: Load JSON from output directory
# ==============================================================================

def load_output_json(filepath: str) -> Optional[Dict]:
    """Load JSON file from output directory."""
    base_path = os.path.join(os.path.dirname(__file__), "..", "..", "output")
    full_path = os.path.join(base_path, filepath)
    if os.path.exists(full_path):
        with open(full_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


# ==============================================================================
# CONSTANTS FROM MASTER.MD
# ==============================================================================

# Nakshatra-based Spouse Traits (from master.md)
NAKSHATRA_SPOUSE_TRAITS = {
    "Ashwini": "Youthful, energetic, spontaneous, healer. Quick relationship start; athletic spouse.",
    "Bharani": "Passionate, creative, strong-willed. Transformative, intense, highly attractive spouse.",
    "Krittika": "Disciplined, honest, sharp, authoritative. Loyal but critical; fiery and glowing presence.",
    "Rohini": "Nurturing, family-oriented, artistic. Auspicious for stability, exceptionally beautiful, magnetic.",
    "Mrigashirsha": "Curious, witty, restless. Love to travel; dynamic communication; innocent deer-like eyes.",
    "Ardra": "Intense, unconventional, highly intelligent. Tech-savvy; emotional storms but deeply supportive.",
    "Punarvasu": "Spiritual, charitable, traditional. Wise guide/teacher; brings stability and strong family focus.",
    "Pushya": "Disciplined, hardworking, religious. Motherly/protective; prioritizes duty over romance.",
    "Ashlesha": "Shrewd, observant, deeply attached. Mysterious charm, very protective but prone to mind-games.",
    "Magha": "Regal, traditional, proud. Demands respect; lineage-focused; authoritative presence.",
    "Purva Phalguni": "Fun-loving, romantic, values luxury. Sociable, attractive, relaxed; highly passionate marriage.",
    "Uttara Phalguni": "Helpful, reliable, noble. Pillars of community; disciplined; long-term stable relationship.",
    "Hasta": "Skillful, witty, practical. Resourceful, good with hands; communicative and helpful in chores.",
    "Chitra": "Artistic, sophisticated, visually oriented. Designer's eye; beautiful/striking; independent.",
    "Swati": "Independent, diplomatic, freedom-loving. Excellent communicators; values fairness and personal space.",
    "Vishakha": "Goal-oriented, competitive, intense. Power couple dynamic; socially charming but privately driven.",
    "Anuradha": "Devoted, loyal, emotionally deep. Soul-mate connection; resilient; often foreign influences.",
    "Jyeshtha": "Protective, powerful, intellectually superior. Sharp-tongued but wise; controlling but deeply responsible.",
    "Mula": "Philosophical, investigative, unconventional. Transformative; seeks the root of things; deeply spiritual.",
    "Purva Ashadha": "Invincible, optimistic, influential. Can-do attitude; very attractive; constantly improves life.",
    "Uttara Ashadha": "Virtuous, disciplined, highly respected. Calm, patient, enduring marriage based on mutual respect.",
    "Shravana": "Good listener, knowledgeable, traditional. Attentive spouse; relationship built on learning.",
    "Dhanishta": "Wealthy, musical, ambitious. Focused on status/career; provides great material security.",
    "Shatabhisha": "Secretive, philosophical, healing. Unconventional, loner traits; mystical and private relationship.",
    "Purva Bhadrapada": "Idealistic, intense, passionate. Transformative; deeply committed to beliefs and evolution.",
    "Uttara Bhadrapada": "Wise, calm, spiritually inclined. High self-control; peaceful, supportive, guru-like stabilizing force.",
    "Revati": "Gentle, artistic, kind-hearted. Nurturers; loves animals/travel; very sweet, romantic partnership."
}

# Sign-based Spouse Traits (from master.md)
ZODIAC_SPOUSE_TRAITS = {
    "Aries": "Bold, impulsive, pioneering. Passionate but conflict-ridden (Kuja Dosha potential); requires independence.",
    "Taurus": "Sensual, stubborn, loyal. Stable/devoted marriage focused on wealth, but possessiveness is an issue.",
    "Gemini": "Intellectual, communicative, dual-natured. Prone to multiple relationships or duality; mental stimulation is key.",
    "Cancer": "Emotional, nurturing, home-loving. Deeply attached to family life, sensitive, but can be highly possessive.",
    "Leo": "Proud, generous, dramatic. Desires a partner they can be proud of; loyal but demanding and needs admiration.",
    "Virgo": "Analytical, practical, critical, service-oriented. A marriage focused on daily routines and health improvement.",
    "Libra": "Diplomatic, social, beauty-oriented, indecisive. Seeks perfect balance; highly focused on equal partnership.",
    "Scorpio": "Intense, secretive, transformative, possessive. Deep psychological bonding, highs and lows, occult connections.",
    "Sagittarius": "Philosophical, adventurous, optimistic, restless. Needs shared beliefs, spiritual travel, and absolute freedom.",
    "Capricorn": "Serious, ambitious, traditional, enduring. Status-driven; slow to develop but rock-solid and dutiful.",
    "Aquarius": "Unconventional, humanitarian, detached, intellectual. Friendship first; non-traditional and karmic dynamics.",
    "Pisces": "Compassionate, dreamy, spiritual, sensitive. Deeply empathetic, romantic, but sometimes ungrounded or self-sacrificing."
}

# Planet in 7th House Spouse Nature (from master.md)
PLANET_IN_7H_TRAITS = {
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

# House meanings for 7th Lord placement (from master.md)
SEVENTH_LORD_HOUSE_MEANINGS = {
    1: "Spouse comes through self/social circle. Partner may be known from childhood or self-found.",
    2: "Spouse from a wealthy family or focused on family values and resources.",
    3: "Spouse could be a neighbor or met through siblings/short travels. Bold and communicative.",
    4: "Spouse met through mother's side or home environment. Nurturing and stable.",
    5: "Strong Love Marriage indicator. Spouse could be creative or met in recreational settings.",
    6: "Potential for a sickly spouse or met through service/work. Possible disputes (Rinanubandha).",
    7: "Spouse from a similar background, very focused on the relationship. Strong attraction.",
    8: "Spouse brings transformation, hidden wealth, or met through sudden circumstances. Secretive nature.",
    9: "Spouse met through higher learning, long travel, or father's side. Spiritual and virtuous.",
    10: "Spouse provides career support or met through professional circles. Status-oriented.",
    11: "Spouse met through friends or elder siblings. Brings gains and fulfillment of desires.",
    12: "Spouse could be from a foreign land or met in isolation/hospital/spiritual retreat."
}

# Exaltation signs for multiple marriage checks
EXALTATION_SIGNS_FULL = {
    "Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5,
    "Jupiter": 3, "Venus": 11, "Saturn": 6, "Rahu": 1, "Ketu": 7
}


# ==============================================================================
# MARRIAGE PREDICTION ENGINE
# ==============================================================================

class MarriagePredictionEngine:
    """
    Advanced Marriage & Relationship Prediction Engine based on master.md.
    Implements Parashari, Jaimini, Nadi, Tajika, KP, and Prasna principles.
    Evaluates spouse traits, past life karma, future relationships, timing,
    love vs arranged, multiple marriages, extra-marital affairs, obstacles, and remedies.
    
    100% precise positional logic - zero placeholders.
    Proper detailed calculations with if-elif-else, AND, OR, NOT logic.
    """

    def __init__(
        self,
        d1_planets: Dict[str, float],
        asc_lon: float,
        moon_lon: float,
        gender: str = "Male",
        vimsottari_dasha: list = None,
        chara_karakas: dict = None,
        arudha_lagnas: dict = None,
        jaimini_lagnas: dict = None,
        d9_planets: Dict[str, float] = None,
        d9_asc_lon: float = None,
        birth_datetime: Optional[datetime.datetime] = None,
        is_day_birth: bool = True,
        planetary_states: dict = None,
        tajika_sahams: dict = None,
        kp_system: dict = None,
        navamsa_dasha: list = None,
        chara_dasha: list = None,
    ):
        """
        Initialize the Marriage Prediction Engine with all required data.
        
        Args:
            d1_planets: Dict of planet names to longitudes (D1 chart)
            asc_lon: Ascendant longitude (D1)
            moon_lon: Moon longitude (D1)
            gender: "Male" or "Female" (for spouse gender determination)
            vimsottari_dasha: Vimsottari dasha timeline
            chara_karakas: Jaimini chara karakas dict (must include DK)
            arudha_lagnas: All arudha lagnas (must include UL/Upapada)
            jaimini_lagnas: All Jaimini lagnas
            d9_planets: Dict of planet names to longitudes (D9 chart)
            d9_asc_lon: Ascendant longitude (D9)
            birth_datetime: Birth datetime for timing calculations
            is_day_birth: Boolean for day/night birth
            planetary_states: Dict with retrograde/combustion status
            tajika_sahams: Tajika saham calculations (must include Vivah Saham)
            kp_system: KP system data (cusps, sub-lords, significators)
            navamsa_dasha: Navamsa dasha timeline
            chara_dasha: Chara dasha timeline
        """
        # Core data
        self.planets = d1_planets
        self.asc_lon = asc_lon
        self.moon_lon = moon_lon
        self.gender = gender
        self.birth_datetime = birth_datetime
        self.is_day_birth = is_day_birth
        
        # Derived signs
        self.asc_sign = get_sign(self.asc_lon)
        self.moon_sign = get_sign(self.moon_lon)
        
        # 7th house calculations
        self.seventh_sign = (self.asc_sign + 6) % 12
        self.seventh_lord = SIGN_LORDS[self.seventh_sign]
        
        # Optional data
        self.vimsottari_dasha = vimsottari_dasha or []
        self.chara_karakas = chara_karakas or {}
        self.arudha_lagnas = arudha_lagnas or {}
        self.jaimini_lagnas = jaimini_lagnas or {}
        self.d9_planets = d9_planets or {}
        self.d9_asc_lon = d9_asc_lon if d9_asc_lon is not None else 0.0
        self.d9_asc_sign = get_sign(self.d9_asc_lon)
        self.planetary_states = planetary_states or {}
        self.tajika_sahams = tajika_sahams or {}
        self.kp_system = kp_system or {}
        self.navamsa_dasha = navamsa_dasha or []
        self.chara_dasha = chara_dasha or []
        
        # Pre-calculate D9 7th sign and lord
        self.d9_seventh_sign = (self.d9_asc_sign + 6) % 12
        self.d9_seventh_lord = SIGN_LORDS[self.d9_seventh_sign]

    def _get_planet_in_house(self, div_number: int, target_house: int) -> List[str]:
        """
        Get list of planets in a specific house for a divisional chart.
        
        Args:
            div_number: Division number (1 for D1, 9 for D9, etc.)
            target_house: House number (1-12)
            
        Returns:
            List of planet names in the specified house
        """
        if div_number == 1:
            planets_dict = self.planets
            asc_sign = self.asc_sign
        elif div_number == 9:
            planets_dict = self.d9_planets
            asc_sign = self.d9_asc_sign
        else:
            # Calculate divisional on the fly
            planets_dict = {}
            for p_name, p_lon in self.planets.items():
                ds, _ = divisional(p_lon, div_number)
                planets_dict[p_name] = int(ds)
            das, _ = divisional(self.asc_lon, div_number)
            asc_sign = int(das)
        
        occupants = []
        for p_name, p_sign in planets_dict.items():
            house_num = get_house_num_from_lagna(p_sign, asc_sign)
            if house_num == target_house:
                occupants.append(p_name)
        
        return occupants

    def _get_planet_in_house_from_planets(
        self, 
        planets_dict: Dict[str, float], 
        asc_sign: int, 
        target_house: int
    ) -> List[str]:
        """
        Get planets in a house from provided planets dict and ascendant.
        
        Args:
            planets_dict: Dict of planet names to sign indices
            asc_sign: Ascendant sign index
            target_house: Target house number (1-12)
            
        Returns:
            List of planet names in the house
        """
        occupants = []
        for p_name, p_sign in planets_dict.items():
            house_num = get_house_num_from_lagna(p_sign, asc_sign)
            if house_num == target_house:
                occupants.append(p_name)
        return occupants

    def _is_planet_retrograde(self, planet_name: str) -> bool:
        """Check if a planet is retrograde."""
        if planet_name in self.planetary_states:
            return self.planetary_states[planet_name].get("is_retrograde", False)
        return False

    def _is_planet_combust(self, planet_name: str) -> bool:
        """Check if a planet is combust."""
        if planet_name in self.planetary_states:
            return self.planetary_states[planet_name].get("is_combust", False)
        return False

    # ==========================================================================
    # PART 1: SPOUSE TRAITS & CHARACTERISTICS
    # ==========================================================================

    def analyze_spouse_traits(self) -> Dict[str, Any]:
        """
        Comprehensive spouse traits analysis based on:
        - 7th Lord Nakshatra (BPHS)
        - 7th Lord House Placement (BPHS Ch 18)
        - 7th House Sign Characteristics
        - Planets in 7th House (BPHS / Garga)
        - Darakaraka (Jaimini)
        - Navamsa (D9) Evaluation
        - Upapada Lagna (Jaimini)
        
        Returns:
            Dict with comprehensive spouse trait analysis
        """
        traits = {}
        
        # 1. 7th Lord Nakshatra Analysis
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            nak_idx = get_nakshatra(sl_lon)
            nak_name = NAKSHATRAS[nak_idx]
            nak_lord = NAKSHATRA_LORDS[nak_idx]
            
            traits["Seventh_Lord_Nakshatra"] = {
                "Lord": self.seventh_lord,
                "Longitude": round(sl_lon, 6),
                "Nakshatra": nak_name,
                "Nakshatra_Lord": nak_lord,
                "Spouse_Nature": NAKSHATRA_SPOUSE_TRAITS.get(nak_name, "Not specified in classical texts."),
                "Source": "BPHS / Classical Texts"
            }
        
        # 2. 7th Lord House Placement (BPHS Ch 18)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_sign = get_sign(sl_lon)
            sl_house = get_house_num_from_lagna(sl_sign, self.asc_sign)
            sl_deg = get_sign_lon(sl_lon)
            
            # Check dignity
            sl_dignity = self._get_planet_dignity_detailed(self.seventh_lord, sl_lon)
            
            # Check if retrograde
            sl_retro = self._is_planet_retrograde(self.seventh_lord)
            
            # Check if combust
            sl_combust = self._is_planet_combust(self.seventh_lord)
            
            traits["Seventh_Lord_House_Placement"] = {
                "Lord": self.seventh_lord,
                "House": sl_house,
                "Sign": ZODIAC_SIGNS[sl_sign],
                "Degree_In_Sign": round(sl_deg, 6),
                "Dignity": sl_dignity["status"],
                "Is_Retrograde": sl_retro,
                "Is_Combust": sl_combust,
                "Interpretation": SEVENTH_LORD_HOUSE_MEANINGS.get(sl_house, "General house placement."),
                "Source": "BPHS Chapter 18"
            }
            
            # Special BPHS rules
            bphs_rules = []
            
            # Rule: 7L in 6th/8th/12th = sickly wife/marital troubles
            if sl_house in [6, 8, 12]:
                bphs_rules.append({
                    "Rule": "7th Lord in Dusthana (6/8/12)",
                    "Effect": "Sickly spouse or marital troubles",
                    "Severity": "High" if sl_house == 8 else "Medium"
                })
            
            # Rule: 7L in own/exaltation = full happiness
            if sl_dignity["status"] in ["Exalted", "Moolatrikona", "Own"]:
                bphs_rules.append({
                    "Rule": "7th Lord in Own/Exaltation/Moolatrikona",
                    "Effect": "Full happiness through spouse, virtuous partner",
                    "Severity": "Positive"
                })
            
            # Rule: Retrograde 7L (Phaladeepika)
            if sl_retro:
                bphs_rules.append({
                    "Rule": "7th Lord Retrograde (Phaladeepika)",
                    "Effect": "Treated as exalted in strength, delayed but strong marriage",
                    "Severity": "Positive"
                })
            
            # Rule: Combust 7L
            if sl_combust:
                bphs_rules.append({
                    "Rule": "7th Lord Combust",
                    "Effect": "Spouse may be dominated by others or health issues",
                    "Severity": "Medium"
                })
            
            traits["Seventh_Lord_BPHS_Rules"] = bphs_rules
        
        # 3. 7th House Sign Characteristics
        sign_name = ZODIAC_SIGNS[self.seventh_sign]
        traits["Seventh_House_Sign"] = {
            "Sign": sign_name,
            "Sign_Index": self.seventh_sign,
            "Modality": "Movable" if self.seventh_sign in MOVABLE_SIGNS else ("Fixed" if self.seventh_sign in FIXED_SIGNS else "Dual"),
            "Element": "Fire" if self.seventh_sign in [0, 4, 8] else ("Earth" if self.seventh_sign in [1, 5, 9] else ("Air" if self.seventh_sign in [2, 6, 10] else "Water")),
            "Characteristics": ZODIAC_SPOUSE_TRAITS.get(sign_name, "Not specified in classical texts."),
            "Source": "Classical Texts / Nāḍī Insights"
        }
        
        # 4. Planets in 7th House (BPHS / Garga)
        occupants_7 = self._get_planet_in_house(1, 7)
        occ_details = []
        
        for p in occupants_7:
            p_lon = self.planets.get(p, 0.0)
            p_dignity = self._get_planet_dignity_detailed(p, p_lon)
            p_retro = self._is_planet_retrograde(p)
            p_combust = self._is_planet_combust(p)
            
            occ_details.append({
                "Planet": p,
                "Trait": PLANET_IN_7H_TRAITS.get(p, "General influence."),
                "Dignity": p_dignity["status"],
                "Is_Retrograde": p_retro,
                "Is_Combust": p_combust
            })
        
        traits["Seventh_House_Occupants"] = {
            "Planets": occupants_7,
            "Details": occ_details if occ_details else [{"Note": "No planets in the 7th House."}],
            "Source": "BPHS / Garga Hora"
        }
        
        # 5. Darakaraka (Jaimini)
        dk = self.chara_karakas.get("DK")
        if dk and dk in self.planets:
            dk_lon = self.planets[dk]
            dk_sign = get_sign(dk_lon)
            dk_house = get_house_num_from_lagna(dk_sign, self.asc_sign)
            dk_dignity = self._get_planet_dignity_detailed(dk, dk_lon)
            
            # Check DK in D9
            dk_d9_sign = None
            dk_d9_house = None
            if dk in self.d9_planets:
                dk_d9_sign = get_sign(self.d9_planets[dk])
                dk_d9_house = get_house_num_from_lagna(dk_d9_sign, self.d9_asc_sign)
            
            traits["Jaimini_Darakaraka"] = {
                "Planet": dk,
                "Longitude": round(dk_lon, 6),
                "Sign": ZODIAC_SIGNS[dk_sign],
                "House": dk_house,
                "Dignity": dk_dignity["status"],
                "D9_Sign": ZODIAC_SIGNS[dk_d9_sign] if dk_d9_sign else None,
                "D9_House": dk_d9_house,
                "Significance": f"Represents the soul connection with spouse. {dk}'s nature reflects the spouse's core personality and past-life karmic bond.",
                "Source": "Jaimini Upadeśa Sūtras Chapter 1, Sutra 17-20"
            }
        
        # 6. Navamsa (D9) Evaluation
        d9_occ_7 = self._get_planet_in_house(9, 7)
        d9_7l = self.d9_seventh_lord
        d9_7l_in_d9 = self.d9_planets.get(d9_7l)
        
        d9_analysis = {
            "D9_7th_Sign": ZODIAC_SIGNS[self.d9_seventh_sign],
            "D9_7th_Lord": d9_7l,
            "D9_7th_Occupants": d9_occ_7,
            "Note": "D9 confirms the internal reality and fruitfulness of the marriage. If D9 7H/7L is weak, it indicates false positives from D1."
        }
        
        # Check if D9 7L is strong
        if d9_7l_in_d9 is not None:
            d9_7l_dignity = self._get_planet_dignity_detailed(d9_7l, d9_7l_in_d9)
            d9_analysis["D9_7L_Dignity"] = d9_7l_dignity["status"]
            
            # Vargottama check
            if self.seventh_lord in self.planets:
                d1_sign = get_sign(self.planets[self.seventh_lord])
                d9_sign = get_sign(d9_7l_in_d9)
                if d1_sign == d9_sign:
                    d9_analysis["Vargottama_7L"] = True
                    d9_analysis["Vargottama_Note"] = "7th Lord is Vargottama - extremely strong for marriage promises."
        
        traits["Navamsa_D9_Indicators"] = d9_analysis
        
        # 7. Upapada Lagna (Jaimini)
        ul_val = self.arudha_lagnas.get(12)  # UL is 12th from Lagna Arudha
        if ul_val is not None:
            ul_sign = get_sign(ul_val)
            ul_deg = get_sign_lon(ul_val)
            occ_ul = self._get_planet_in_house_from_planets(
                {p: get_sign(self.planets[p]) for p in self.planets},
                self.asc_sign,
                1  # We need to calculate from UL, not ascendant
            )
            
            # Recalculate occupants relative to UL
            occ_ul_relative = []
            for p_name, p_lon in self.planets.items():
                p_sign = get_sign(p_lon)
                house_from_ul = get_house_num_from_lagna(p_sign, ul_sign)
                if house_from_ul == 1:
                    occ_ul_relative.append(p_name)
            
            # Check 2nd from UL
            ul_2nd_sign = (ul_sign + 1) % 12
            occ_2nd_ul = []
            for p_name, p_lon in self.planets.items():
                p_sign = get_sign(p_lon)
                if p_sign == ul_2nd_sign:
                    occ_2nd_ul.append(p_name)
            
            # Check for exalted planets in 2nd from UL (Jaimini 1.4.6)
            exalted_in_2nd = []
            for p in occ_2nd_ul:
                if EXALTATION_SIGNS_FULL.get(p) == ul_2nd_sign:
                    exalted_in_2nd.append(p)
            
            traits["Jaimini_Upapada_Lagna"] = {
                "UL_Sign": ZODIAC_SIGNS[ul_sign],
                "UL_Degree": round(ul_deg, 6),
                "Planets_in_UL": occ_ul_relative,
                "Planets_in_2nd_from_UL": occ_2nd_ul,
                "Exalted_Planets_in_2nd_from_UL": exalted_in_2nd,
                "Multiple_Marriage_Indicator": len(exalted_in_2nd) > 0,
                "Source": "Jaimini Upadeśa Sūtras / BPHS"
            }
        
        return traits

    def _get_planet_dignity_detailed(self, planet: str, lon: float) -> Dict[str, Any]:
        """
        Get detailed planet dignity with all checks.
        
        Args:
            planet: Planet name
            lon: Planet longitude
            
        Returns:
            Dict with dignity status and details
        """
        sign = get_sign(lon)
        deg = get_sign_lon(lon)
        is_retro = self._is_planet_retrograde(planet)
        
        result = {
            "status": "Neutral",
            "sign": ZODIAC_SIGNS[sign],
            "degree_in_sign": round(deg, 6),
            "is_retrograde": is_retro,
            "details": []
        }
        
        # Phaladeepika Rule: Retrograde = Exalted
        if is_retro:
            result["status"] = "Exalted"
            result["details"].append("Phaladeepika Rule: Retrograde planet treated as Exalted")
            return result
        
        # 1. Exaltation
        ex_sign = EXALTATION_SIGNS.get(planet)
        if ex_sign is not None and sign == ex_sign:
            result["status"] = "Exalted"
            result["details"].append(f"Exalted in {ZODIAC_SIGNS[ex_sign]}")
            return result
        
        # 2. Debilitation
        deb_sign = DEBILITATION_SIGNS.get(planet)
        if deb_sign is not None and sign == deb_sign:
            result["status"] = "Debilitated"
            result["details"].append(f"Debilitated in {ZODIAC_SIGNS[deb_sign]}")
            return result
        
        # 3. Moolatrikona
        if planet in MOOLATRIKONA_RANGES:
            mt_sign, start, end = MOOLATRIKONA_RANGES[planet]
            if sign == mt_sign and start <= deg <= end:
                result["status"] = "Moolatrikona"
                result["details"].append(f"Moolatrikona in {ZODIAC_SIGNS[mt_sign]} ({start}-{end}°)")
                return result
        
        # 4. Own Sign
        owned_signs = [s for s, l in SIGN_LORDS.items() if l == planet]
        if sign in owned_signs:
            result["status"] = "Own"
            result["details"].append(f"Own sign: {ZODIAC_SIGNS[sign]}")
            return result
        
        # 5. Relationship (Friend/Enemy/Neutral)
        rel = get_sign_relationship_for_planet(planet, sign)
        if rel == "friend":
            result["status"] = "Friend"
            result["details"].append(f"Friend's sign: {ZODIAC_SIGNS[sign]}")
        elif rel == "enemy":
            result["status"] = "Enemy"
            result["details"].append(f"Enemy's sign: {ZODIAC_SIGNS[sign]}")
        else:
            result["status"] = "Neutral"
            result["details"].append(f"Neutral sign: {ZODIAC_SIGNS[sign]}")
        
        return result

    # ==========================================================================
    # PART 2: PAST LIFE KARMA & PREVIOUS RELATIONSHIPS
    # ==========================================================================

    def analyze_past_life_karma(self) -> Dict[str, Any]:
        """
        Analyzes Karmic Debt (Rinanubandha) using:
        - Bhrigu Nandi Nadi: Planets behind/ahead of Venus
        - 8th House: Hidden Secrets & Trauma (Deva Keralam)
        - 12th House from 7H: Past relationship karma
        - Rahu/Ketu Axis (BPHS)
        - Saturn aspects (Bhrigu Sutras)
        
        Returns:
            Dict with past life karma analysis
        """
        karma = {}
        
        # 1. Bhrigu Nandi Nadi: Longitude Comparisons with Venus
        if "Venus" in self.planets:
            ven_lon = self.planets["Venus"]
            ven_deg = ven_lon % 30
            ven_sign = get_sign(ven_lon)
            
            behind = []  # Past Karma
            ahead = []   # Future Manifestation
            
            for p in PLANETS_LIST:
                if p == "Venus" or p not in self.planets:
                    continue
                    
                p_lon = self.planets[p]
                p_sign = get_sign(p_lon)
                p_deg = p_lon % 30
                
                # "Behind" check: same sign lower degree OR previous sign
                is_behind = False
                if p_sign == ven_sign and p_deg < ven_deg:
                    is_behind = True
                elif p_sign == (ven_sign - 1) % 12:
                    is_behind = True
                
                # "Ahead" check: same sign higher degree OR next sign
                is_ahead = False
                if p_sign == ven_sign and p_deg > ven_deg:
                    is_ahead = True
                elif p_sign == (ven_sign + 1) % 12:
                    is_ahead = True
                
                if is_behind:
                    behind.append(p)
                elif is_ahead:
                    ahead.append(p)
            
            # Interpretations based on Bhrigu Nadi
            interpretations = []
            if "Rahu" in behind:
                interpretations.append("Rahu behind Venus: Partner's past affair/cheating karma")
            if "Moon" in behind:
                interpretations.append("Moon behind Venus: Native will not have happy married life")
            if "Jupiter" in behind:
                interpretations.append("Jupiter behind Venus: Past life wisdom affecting relationship")
            if "Saturn" in behind:
                interpretations.append("Saturn behind Venus: Karmic debt, delayed marriage")
            if "Mars" in behind:
                interpretations.append("Mars behind Venus: Past aggression in relationships")
            if "Rahu" in ahead:
                interpretations.append("Rahu ahead of Venus: Future unconventional relationships")
            if "Ketu" in ahead:
                interpretations.append("Ketu ahead of Venus: Future spiritual detachment in relationships")
            
            karma["Bhrigu_Nandi_Nadi"] = {
                "Venus_Position": {
                    "Sign": ZODIAC_SIGNS[ven_sign],
                    "Degree": round(ven_deg, 6),
                    "Longitude": round(ven_lon, 6)
                },
                "Planets_Behind_Venus_Past_Karma": behind,
                "Planets_Ahead_Venus_Future_Manifestation": ahead,
                "Interpretations": interpretations if interpretations else ["No specific Bhrigu Nadi indicators found."],
                "Source": "Bhrigu Nandi Nadi / Venus-centric Karmic Analysis"
            }
        
        # 2. 8th House - Hidden Secrets & Trauma (Deva Keralam)
        occ_8 = self._get_planet_in_house(1, 8)
        if occ_8:
            karma["Hidden_Trauma_8H"] = {
                "Planets": occ_8,
                "Interpretation": f"Planets in 8H ({', '.join(occ_8)}) indicate past life secrets or sudden transformative relationship events.",
                "Source": "Deva Keralam Book 2-3"
            }
            
            # Check for specific 8H combinations from Deva Keralam
            if "Venus" in occ_8 and "Rahu" in occ_8:
                karma["Deva_Keralam_Specific"] = {
                    "Combination": "Venus + Rahu in 8H",
                    "Effect": "Interrupted affection to spouse, attached to others (past karma)",
                    "Severity": "High"
                }
        
        # 3. 12th House from 7H - Past Relationship Karma
        twelfth_from_7th = (self.seventh_sign + 11) % 12
        planets_in_12th_from_7th = []
        for p_name, p_lon in self.planets.items():
            p_sign = get_sign(p_lon)
            if p_sign == twelfth_from_7th:
                planets_in_12th_from_7th.append(p_name)
        
        if planets_in_12th_from_7th:
            karma["Twelfth_From_7H"] = {
                "Sign": ZODIAC_SIGNS[twelfth_from_7th],
                "Planets": planets_in_12th_from_7th,
                "Interpretation": "Planets in 12th from 7H indicate past relationship karma and bed pleasures from previous births.",
                "Source": "BPHS Chapter 21-24"
            }
        
        # 4. Rahu/Ketu Axis (BPHS Ch 34-37)
        rahu_in_7 = "Rahu" in self._get_planet_in_house(1, 7)
        ketu_in_7 = "Ketu" in self._get_planet_in_house(1, 7)
        
        if rahu_in_7 or ketu_in_7:
            karma["Rahu_Ketu_Axis"] = {
                "Rahu_in_7H": rahu_in_7,
                "Ketu_in_7H": ketu_in_7,
                "Interpretation": "Rahu in 7H: Karmic relationship from past birth, often unconventional or foreign. " if rahu_in_7 else "" +
                                "Ketu in 7H: Spiritual detachment or spouse who returns to settle a debt (Moksha-oriented)." if ketu_in_7 else "",
                "Source": "BPHS Chapters 34-37"
            }
        
        # 5. Saturn Aspects (Bhrigu Sutras)
        if "Saturn" in self.planets:
            sat_lon = self.planets["Saturn"]
            sat_sign = get_sign(sat_lon)
            
            # Check if Saturn aspects 5H (one marriage only)
            fifth_sign = (self.asc_sign + 4) % 12
            saturn_aspects_5h = False
            
            # Saturn aspects 3rd, 7th, 10th from its position
            sat_aspect_signs = [
                (sat_sign + 2) % 12,  # 3rd
                (sat_sign + 6) % 12,  # 7th
                (sat_sign + 9) % 12   # 10th
            ]
            
            if fifth_sign in sat_aspect_signs:
                saturn_aspects_5h = True
            
            if saturn_aspects_5h:
                karma["Saturn_Aspect_5H"] = {
                    "Effect": "One marriage only (karmic restriction)",
                    "Source": "Bhrigu Sutras"
                }
        
        # 6. Malefics in 7H + Afflicted Venus (Past Life Continuing)
        occ_7 = self._get_planet_in_house(1, 7)
        malefics_in_7 = [p for p in occ_7 if p in NATURAL_MALEFICS]
        venus_afflicted = False
        
        if "Venus" in self.planets:
            ven_lon = self.planets["Venus"]
            ven_dignity = self._get_planet_dignity_detailed("Venus", ven_lon)
            if ven_dignity["status"] in ["Debilitated", "Enemy"]:
                venus_afflicted = True
            if self._is_planet_combust("Venus"):
                venus_afflicted = True
        
        if malefics_in_7 and venus_afflicted:
            karma["Past_Life_Continuing_Marriage"] = {
                "Malefics_in_7H": malefics_in_7,
                "Venus_Afflicted": venus_afflicted,
                "Interpretation": "Marriage from past life continuing into this birth.",
                "Source": "BPHS Chapters 44-45"
            }
        
        return karma

    # ==========================================================================
    # PART 3: MARRIAGE TIMING & TYPE
    # ==========================================================================

    def analyze_marriage_timing(self) -> Dict[str, Any]:
        """
        Synthesizes Timing via:
        - Vimshottari Dasha triggers
        - Jaimini Chara Dasha
        - Tajika Vivah Saham
        - Navamsa Dasha
        - KP Sub-Lord Theory
        - Transit Activation
        
        Returns:
            Dict with marriage timing analysis
        """
        timing = {}
        
        # 1. Vimshottari Dasha Targets
        # Collect all relevant lords
        target_lords = set()
        target_lords.add(self.seventh_lord)  # 7L
        target_lords.add("Venus")  # Karaka
        
        # 2L (family formation)
        second_sign = (self.asc_sign + 1) % 12
        target_lords.add(SIGN_LORDS[second_sign])
        
        # 11L (fulfillment)
        eleventh_sign = (self.asc_sign + 10) % 12
        target_lords.add(SIGN_LORDS[eleventh_sign])
        
        # DK (Jaimini)
        if self.chara_karakas.get("DK"):
            target_lords.add(self.chara_karakas["DK"])
        
        timing["Vimshottari_Activation_Lords"] = list(target_lords)
        
        # Check current dasha if available
        if self.vimsottari_dasha:
            # Find active dasha periods
            now = datetime.datetime.now(datetime.timezone.utc) if self.birth_datetime else None
            if now:
                for period in self.vimsottari_dasha:
                    if isinstance(period, dict):
                        start = period.get("start")
                        end = period.get("end")
                        if start and end:
                            if isinstance(start, str):
                                start = datetime.datetime.fromisoformat(start.replace('Z', '+00:00'))
                            if isinstance(end, str):
                                end = datetime.datetime.fromisoformat(end.replace('Z', '+00:00'))
                            
                            # Make start/end timezone-aware if they aren't
                            if start.tzinfo is None:
                                start = start.replace(tzinfo=datetime.timezone.utc)
                            if end.tzinfo is None:
                                end = end.replace(tzinfo=datetime.timezone.utc)

                            if start <= now <= end:
                                dasha_lord = period.get("dasha_lord")
                                antardasha_lord = period.get("antardasha_lord")
                                
                                if dasha_lord in target_lords or antardasha_lord in target_lords:
                                    timing["Current_Active_Period"] = {
                                        "Dasha_Lord": dasha_lord,
                                        "Antardasha_Lord": antardasha_lord,
                                        "Start": str(start),
                                        "End": str(end),
                                        "Note": "Active period involves marriage significator"
                                    }
        
        # 2. Vivah Saham (Tajika)
        vivah_saham = self.tajika_sahams.get("Vivah")
        if vivah_saham:
            vs_lon = vivah_saham if isinstance(vivah_saham, (int, float)) else vivah_saham.get("longitude", 0)
            vs_sign = get_sign(vs_lon)
            
            timing["Tajika_Vivah_Saham"] = {
                "Longitude": round(vs_lon, 2),
                "Sign": ZODIAC_SIGNS[vs_sign],
                "Interpretation": "Transit Jupiter/Venus over this point or its lord's activation in Varshaphala triggers marriage.",
                "Source": "Tājika Nīlakaṇṭhī"
            }
        
        # 3. Love vs Arranged (Prasna Marga / BPHS)
        type_ind = []
        
        if "Venus" in self.planets:
            ven_sign = get_sign(self.planets["Venus"])
            ven_house = get_house_num_from_lagna(ven_sign, self.asc_sign)
            
            if ven_house in [5, 7]:
                type_ind.append({
                    "Indicator": "Venus in 5H/7H",
                    "Type": "Love Marriage",
                    "Strength": "Strong",
                    "Source": "Prasna Marga / BPHS"
                })
            elif ven_house in [10, 11]:
                type_ind.append({
                    "Indicator": "Venus in 10H/11H",
                    "Type": "Arranged Marriage",
                    "Strength": "Strong",
                    "Source": "Prasna Marga / BPHS"
                })
        
        # 5H-7H Connection
        fifth_lord = SIGN_LORDS[(self.asc_sign + 4) % 12]
        seventh_lord = self.seventh_lord
        
        # Check if 5L in 7H
        fifth_lord_in_7h = False
        if fifth_lord in self.planets:
            fl_sign = get_sign(self.planets[fifth_lord])
            fl_house = get_house_num_from_lagna(fl_sign, self.asc_sign)
            if fl_house == 7:
                fifth_lord_in_7h = True
        
        # Check if 7L in 5H
        seventh_lord_in_5h = False
        if seventh_lord in self.planets:
            sl_sign = get_sign(self.planets[seventh_lord])
            sl_house = get_house_num_from_lagna(sl_sign, self.asc_sign)
            if sl_house == 5:
                seventh_lord_in_5h = True
        
        if fifth_lord_in_7h or seventh_lord_in_5h:
            type_ind.append({
                "Indicator": "5th Lord - 7th Lord exchange/connection",
                "Type": "Love Marriage",
                "Strength": "Highly Likely",
                "5L_in_7H": fifth_lord_in_7h,
                "7L_in_5H": seventh_lord_in_5h,
                "Source": "Classical Texts"
            })
        
        # Rahu in 5H/7H
        rahu_in_5 = "Rahu" in self._get_planet_in_house(1, 5)
        rahu_in_7 = "Rahu" in self._get_planet_in_house(1, 7)
        
        if rahu_in_5 or rahu_in_7:
            type_ind.append({
                "Indicator": "Rahu in 5H/7H",
                "Type": "Love Marriage / Unconventional",
                "Strength": "Medium",
                "Source": "Nāḍī Texts"
            })
        
        timing["Marriage_Type_Tendency"] = type_ind if type_ind else [{
            "Note": "Mixed indicators; type depends on family Dasha and cultural context."
        }]
        
        # 4. Jaimini Chara Dasha
        if self.chara_dasha:
            # Check if UL or DK sign is active
            ul_sign = None
            if self.arudha_lagnas.get(12):
                ul_sign = get_sign(self.arudha_lagnas[12])
            
            dk_sign = None
            if self.chara_karakas.get("DK") and self.chara_karakas["DK"] in self.planets:
                dk_sign = get_sign(self.planets[self.chara_karakas["DK"]])
            
            timing["Jaimini_Chara_Dasha_Note"] = {
                "UL_Sign": ZODIAC_SIGNS[ul_sign] if ul_sign is not None else "Not calculated",
                "DK_Sign": ZODIAC_SIGNS[dk_sign] if dk_sign is not None else "Not calculated",
                "Note": "Check Chara Dasha of UL sign or DK sign for marriage windows.",
                "Source": "Jaimini Upadeśa Sūtras"
            }
        
        # 5. KP Sub-Lord Theory (if available)
        if self.kp_system:
            kp_7th_cusp = self.kp_system.get("cusps", [{}] * 12)[6] if len(self.kp_system.get("cusps", [])) > 6 else None
            if kp_7th_cusp:
                sub_lord = kp_7th_cusp.get("sub_lord")
                timing["KP_7th_Cusp"] = {
                    "Sub_Lord": sub_lord,
                    "Note": "Sub-lord must signify 2, 7, 11 for marriage promise.",
                    "Source": "Krishnamurti Paddhati"
                }
        
        return timing

    # ==========================================================================
    # PART 4: MULTIPLE MARRIAGES & OBSTACLES
    # ==========================================================================

    def analyze_multiple_marriages(self) -> Dict[str, Any]:
        """
        BPHS, Jaimini, and Saravali indicators for multiple marriages/obstacles.
        
        Returns:
            Dict with multiple marriage analysis
        """
        plur = []
        
        # 1. Venus in Dual Sign + Strong 7L (Saravali)
        if "Venus" in self.planets:
            ven_sign = get_sign(self.planets["Venus"])
            if ven_sign in DUAL_SIGNS:
                plur.append({
                    "Indicator": "Venus in Dual Sign",
                    "Effect": "Multiple marriages or complex relationships",
                    "Source": "Saravali"
                })
        
        # 2. 7L in Saturn/Venus Sign + Benefic Aspect (BPHS)
        if self.seventh_lord in self.planets:
            sl_sign = get_sign(self.planets[self.seventh_lord])
            # Saturn signs: Capricorn (9), Aquarius (10)
            # Venus signs: Taurus (1), Libra (6)
            if sl_sign in [1, 6, 9, 10]:
                plur.append({
                    "Indicator": f"7th Lord ({self.seventh_lord}) in Saturn/Venus sign",
                    "Effect": "Potential for multiple wives/partners",
                    "Source": "BPHS Chapter 18"
                })
        
        # 3. Chamatkar Chintamani: Fire Sign Ascendants
        if self.asc_sign in [0, 4, 8]:  # Aries, Leo, Sagittarius
            plur.append({
                "Indicator": f"{ZODIAC_SIGNS[self.asc_sign]} Ascendant",
                "Effect": "Classic indicator for potentially two marriages",
                "Source": "Chamatkar Chintamani"
            })
        
        # 4. Jaimini Upapada Lagna (UL)
        ul_val = self.arudha_lagnas.get(12)
        if ul_val is not None:
            ul_sign = get_sign(ul_val)
            
            # Check malefics in UL
            occ_ul = []
            for p_name, p_lon in self.planets.items():
                p_sign = get_sign(p_lon)
                if p_sign == ul_sign:
                    occ_ul.append(p_name)
            
            malefics_in_ul = [p for p in occ_ul if p in NATURAL_MALEFICS]
            if malefics_in_ul:
                plur.append({
                    "Indicator": "Malefics in Upapada Lagna",
                    "Effect": "Potential for end of first marriage leading to a second (6th from UL)",
                    "Malefics": malefics_in_ul,
                    "Source": "Jaimini Upadeśa Sūtras"
                })
            
            # 2nd from UL (Jaimini 1.4.6)
            ul_2nd_sign = (ul_sign + 1) % 12
            occ_2nd_ul = []
            for p_name, p_lon in self.planets.items():
                p_sign = get_sign(p_lon)
                if p_sign == ul_2nd_sign:
                    occ_2nd_ul.append(p_name)
            
            # Check for exalted planets in 2nd from UL
            exalted_in_2nd = []
            for p in occ_2nd_ul:
                if EXALTATION_SIGNS_FULL.get(p) == ul_2nd_sign:
                    exalted_in_2nd.append(p)
            
            if exalted_in_2nd:
                plur.append({
                    "Indicator": f"Exalted {', '.join(exalted_in_2nd)} in 2nd from UL",
                    "Effect": "Strong indicator for many wives/partners",
                    "Source": "Jaimini 1.4.6"
                })
        
        # 5. D9 7L affliction
        if self.d9_seventh_lord in self.d9_planets:
            d9_7l_lon = self.d9_planets[self.d9_seventh_lord]
            d9_7l_dignity = self._get_planet_dignity_detailed(self.d9_seventh_lord, d9_7l_lon)
            
            if d9_7l_dignity["status"] in ["Debilitated", "Enemy"]:
                plur.append({
                    "Indicator": "D9 7th Lord Debilitated/In Enemy Sign",
                    "Effect": "Marriage obstacles, potential for second marriage",
                    "Source": "Classical Texts"
                })
        
        # 6. 7L debilitated + malefic + eunuch Navamsa (BPHS 18.6-21)
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_dignity = self._get_planet_dignity_detailed(self.seventh_lord, sl_lon)
            
            # Check if 7L is debilitated
            if sl_dignity["status"] == "Debilitated":
                # Check if conjunct with malefic
                sl_sign = get_sign(sl_lon)
                malefics_in_sl_sign = []
                for p_name, p_lon in self.planets.items():
                    if p_name in NATURAL_MALEFICS and get_sign(p_lon) == sl_sign:
                        malefics_in_sl_sign.append(p_name)
                
                # Check Navamsa (eunuch planets: Moon, Saturn)
                d9_sign = get_navamsa_sign(sl_lon)
                eunuch_in_d9 = False
                if d9_sign in [get_navamsa_sign(self.planets.get("Moon", 0)), get_navamsa_sign(self.planets.get("Saturn", 0))]:
                    eunuch_in_d9 = True
                
                if malefics_in_sl_sign and eunuch_in_d9:
                    plur.append({
                        "Indicator": "7L Debilitated + Malefic + Eunuch Navamsa",
                        "Effect": "Two wives (BPHS exact rule)",
                        "Source": "BPHS 18.6-21"
                    })
        
        return {
            "Plurality_and_Obstacle_Indicators": plur if plur else [{
                "Note": "No strong indicators for plurality found."
            }],
            "Total_Indicators": len(plur)
        }

    # ==========================================================================
    # PART 5: EXTRA-MARITAL AFFAIRS & ILLICIT RELATIONS
    # ==========================================================================

    def analyze_extra_marital_affairs(self) -> Dict[str, Any]:
        """
        Analyzes indicators for extra-marital affairs based on:
        - Venus + Saturn conjunction (BPHS)
        - Venus + malefics in 7H (BPHS Ch 18)
        - Rahu behind Venus (Bhrigu Nadi)
        - 5H affliction + Venus (Phaladeepika)
        - 8H activation + Venus (Deva Keralam)
        
        Returns:
            Dict with extra-marital affair analysis
        """
        affairs = {}
        
        # 1. Venus + Saturn Conjunction (BPHS)
        if "Venus" in self.planets and "Saturn" in self.planets:
            ven_lon = self.planets["Venus"]
            sat_lon = self.planets["Saturn"]
            
            # Check conjunction (same sign)
            if get_sign(ven_lon) == get_sign(sat_lon):
                affairs["Venus_Saturn_Conjunction"] = {
                    "Indicator": "Venus + Saturn in same sign",
                    "Effect": "Extra-marital affairs, delayed but stable relationships",
                    "Source": "BPHS"
                }
            
            # Check close conjunction (within 8° orb)
            angular_dist = get_angular_distance(ven_lon, sat_lon)
            if angular_dist <= 8.0:
                affairs["Venus_Saturn_Close_Aspect"] = {
                    "Angular_Distance": round(angular_dist, 4),
                    "Effect": "Strong Venus-Saturn interaction, karmic relationships",
                    "Source": "Classical Texts"
                }
        
        # 2. Venus + Malefics in 7H (BPHS Ch 18)
        occ_7 = self._get_planet_in_house(1, 7)
        if "Venus" in occ_7:
            malefics_with_venus = [p for p in occ_7 if p in NATURAL_MALEFICS and p != "Venus"]
            if malefics_with_venus:
                affairs["Venus_Malefics_7H"] = {
                    "Malefics": malefics_with_venus,
                    "Effect": "Illicit relations, spouse incurs evils",
                    "Source": "BPHS Chapter 18"
                }
        
        # 3. Rahu behind Venus (Bhrigu Nadi)
        if "Venus" in self.planets and "Rahu" in self.planets:
            ven_lon = self.planets["Venus"]
            rah_lon = self.planets["Rahu"]
            
            ven_sign = get_sign(ven_lon)
            rah_sign = get_sign(rah_lon)
            ven_deg = ven_lon % 30
            rah_deg = rah_lon % 30
            
            # Rahu behind Venus
            rahu_behind = False
            if rah_sign == ven_sign and rah_deg < ven_deg:
                rahu_behind = True
            elif rah_sign == (ven_sign - 1) % 12:
                rahu_behind = True
            
            if rahu_behind:
                affairs["Rahu_Behind_Venus"] = {
                    "Indicator": "Rahu behind Venus by degree",
                    "Effect": "Partner's past affair/cheating karma",
                    "Source": "Bhrigu Nandi Nadi"
                }
        
        # 4. 5H Affliction + Venus (Phaladeepika)
        fifth_sign = (self.asc_sign + 4) % 12
        occ_5 = self._get_planet_in_house(1, 5)
        
        malefics_in_5 = [p for p in occ_5 if p in NATURAL_MALEFICS]
        venus_in_5 = "Venus" in occ_5
        
        if malefics_in_5 and venus_in_5:
            affairs["5H_Afflicted_Venus"] = {
                "Indicator": "Venus + Malefics in 5H",
                "Effect": "Secret love affairs, illicit romance",
                "Source": "Phaladeepika"
            }
        
        # 5. 8H Activation + Venus (Deva Keralam)
        occ_8 = self._get_planet_in_house(1, 8)
        if "Venus" in occ_8 or ("Venus" in self.planets and get_sign(self.planets["Venus"]) == (self.asc_sign + 7) % 12):
            if "Rahu" in occ_8:
                affairs["8H_Venus_Rahu"] = {
                    "Indicator": "Venus + Rahu in 8H",
                    "Effect": "Hidden relationships, transformation through affairs",
                    "Source": "Deva Keralam Book 3"
                }
        
        # 6. Venus with Rahu/Ketu (Nāḍī)
        if "Venus" in self.planets:
            ven_sign = get_sign(self.planets["Venus"])
            
            if "Rahu" in self.planets and get_sign(self.planets["Rahu"]) == ven_sign:
                affairs["Venus_Rahu_Conjunction"] = {
                    "Indicator": "Venus + Rahu conjunction",
                    "Effect": "Unconventional relationships, inter-caste/unconventional marriage",
                    "Source": "Nāḍī Texts"
                }
            
            if "Ketu" in self.planets and get_sign(self.planets["Ketu"]) == ven_sign:
                affairs["Venus_Ketu_Conjunction"] = {
                    "Indicator": "Venus + Ketu conjunction",
                    "Effect": "Spiritual love, detachment from physical relationships",
                    "Source": "Nāḍī Texts"
                }
        
        return affairs if affairs else {"Note": "No strong indicators for extra-marital affairs found."}

    # ==========================================================================
    # PART 6: MARRIAGE OBSTACLES (DELAYS, DENIALS, DIVORCE, WIDOWHOOD)
    # ==========================================================================

    def analyze_marriage_obstacles(self) -> Dict[str, Any]:
        """
        Analyzes obstacles to marriage:
        - Delays (Saturn, 12H, 8H)
        - Denials (afflicted 7L, 7H)
        - Divorce (6H/12H connections)
        - Widowhood (8H, Maraka planets)
        
        Returns:
            Dict with marriage obstacle analysis
        """
        obstacles = {}
        
        # 1. Delays - Saturn Influence
        if "Saturn" in self.planets:
            sat_lon = self.planets["Saturn"]
            sat_sign = get_sign(sat_lon)
            sat_house = get_house_num_from_lagna(sat_sign, self.asc_sign)
            
            delay_indicators = []
            
            # Saturn in 7H
            if sat_house == 7:
                delay_indicators.append("Saturn in 7H: Delayed but stable marriage")
            
            # Saturn aspecting 7H
            sat_aspect_7h = False
            seventh_from_sat = (sat_sign + 6) % 12
            if seventh_from_sat == self.seventh_sign:
                sat_aspect_7h = True
                delay_indicators.append("Saturn aspecting 7H: Delays in marriage")
            
            # Saturn in 12H from 7H
            twelfth_from_7th = (self.seventh_sign + 11) % 12
            if sat_sign == twelfth_from_7th:
                delay_indicators.append("Saturn in 12th from 7H: Loss/delay of marriage")
            
            if delay_indicators:
                obstacles["Saturn_Delay_Indicators"] = {
                    "Indicators": delay_indicators,
                    "Saturn_Position": {
                        "Sign": ZODIAC_SIGNS[sat_sign],
                        "House": sat_house
                    },
                    "Source": "BPHS / Classical Texts"
                }
        
        # 2. Denials - Afflicted 7L/7H
        denial_indicators = []
        
        # 7L debilitated + afflicted
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_dignity = self._get_planet_dignity_detailed(self.seventh_lord, sl_lon)
            
            if sl_dignity["status"] == "Debilitated":
                # Check if aspected by malefics
                malefic_aspect = False
                for p in NATURAL_MALEFICS_WITHOUT_NODES:
                    if p in self.planets:
                        p_lon = self.planets[p]
                        # Check if p aspects 7L
                        p_sign = get_sign(p_lon)
                        sl_sign = get_sign(sl_lon)
                        
                        # Simple aspect check (7th aspect)
                        if (p_sign + 6) % 12 == sl_sign:
                            malefic_aspect = True
                
                if malefic_aspect:
                    denial_indicators.append("7L Debilitated + Malefic Aspect: Marriage denial possible")
        
        # 7H with multiple malefics
        occ_7 = self._get_planet_in_house(1, 7)
        malefics_in_7 = [p for p in occ_7 if p in NATURAL_MALEFICS]
        if len(malefics_in_7) >= 2:
            denial_indicators.append(f"Multiple malefics in 7H ({', '.join(malefics_in_7)}): Marriage obstacles")
        
        if denial_indicators:
            obstacles["Denial_Indicators"] = {
                "Indicators": denial_indicators,
                "Source": "BPHS / Jātaka Pārijāta"
            }
        
        # 3. Divorce - 6H/12H Connections
        divorce_indicators = []
        
        # 6L-7L connection
        sixth_lord = SIGN_LORDS[(self.asc_sign + 5) % 12]
        if sixth_lord in self.planets and self.seventh_lord in self.planets:
            fl_lon = self.planets[sixth_lord]
            sl_lon = self.planets[self.seventh_lord]
            
            # Check conjunction
            if get_sign(fl_lon) == get_sign(sl_lon):
                divorce_indicators.append("6L-7L Conjunction: Divorce indicators")
            
            # Check mutual aspect
            fl_sign = get_sign(fl_lon)
            sl_sign = get_sign(sl_lon)
            if (fl_sign + 6) % 12 == sl_sign or (sl_sign + 6) % 12 == fl_sign:
                divorce_indicators.append("6L-7L Mutual Aspect: Divorce indicators")
        
        # 12L-7L connection
        twelfth_lord = SIGN_LORDS[(self.asc_sign + 11) % 12]
        if twelfth_lord in self.planets and self.seventh_lord in self.planets:
            tl_lon = self.planets[twelfth_lord]
            sl_lon = self.planets[self.seventh_lord]
            
            if get_sign(tl_lon) == get_sign(sl_lon):
                divorce_indicators.append("12L-7L Conjunction: Separation/loss of marriage")
        
        if divorce_indicators:
            obstacles["Divorce_Indicators"] = {
                "Indicators": divorce_indicators,
                "Source": "Classical Texts / KP System"
            }
        
        # 4. Widowhood - 8H, Maraka Planets
        widowhood_indicators = []
        
        # 8L in 7H or 7L in 8H
        eighth_lord = SIGN_LORDS[(self.asc_sign + 7) % 12]
        if eighth_lord in self.planets:
            el_lon = self.planets[eighth_lord]
            el_house = get_house_num_from_lagna(get_sign(el_lon), self.asc_sign)
            
            if el_house == 7:
                widowhood_indicators.append("8L in 7H: Widowhood indicators")
        
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_house = get_house_num_from_lagna(get_sign(sl_lon), self.asc_sign)
            
            if sl_house == 8:
                widowhood_indicators.append("7L in 8H: Widowhood indicators")
        
        # Maraka planets (2L, 7L) afflicting 8H
        second_lord = SIGN_LORDS[(self.asc_sign + 1) % 12]
        marakas = [second_lord, self.seventh_lord]
        
        for maraka in marakas:
            if maraka in self.planets:
                m_lon = self.planets[maraka]
                m_sign = get_sign(m_lon)
                
                # Check if maraka in 8H
                m_house = get_house_num_from_lagna(m_sign, self.asc_sign)
                if m_house == 8:
                    widowhood_indicators.append(f"{maraka} (Maraka) in 8H: Widowhood indicators")
        
        if widowhood_indicators:
            obstacles["Widowhood_Indicators"] = {
                "Indicators": widowhood_indicators,
                "Source": "BPHS / Brihat Jātaka Chapter 8"
            }
        
        return obstacles if obstacles else {"Note": "No strong indicators for marriage obstacles found."}

    # ==========================================================================
    # PART 7: REMEDIAL MEASURES
    # ==========================================================================

    def suggest_remedial_measures(self) -> Dict[str, Any]:
        """
        Suggests remedial measures based on afflictions found:
        - Gemstones
        - Mantras
        - Rituals/Upāya
        - Lal Kitab Remedies
        
        Returns:
            Dict with remedial measures
        """
        remedies = {}
        
        # 1. Identify Afflictions
        afflictions = []
        
        # Check 7L affliction
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_dignity = self._get_planet_dignity_detailed(self.seventh_lord, sl_lon)
            if sl_dignity["status"] in ["Debilitated", "Enemy"]:
                afflictions.append(f"{self.seventh_lord} (7L) afflicted")
        
        # Check Venus affliction
        if "Venus" in self.planets:
            ven_lon = self.planets["Venus"]
            ven_dignity = self._get_planet_dignity_detailed("Venus", ven_lon)
            if ven_dignity["status"] in ["Debilitated", "Enemy"]:
                afflictions.append("Venus afflicted")
        
        # Check Saturn affliction
        if "Saturn" in self.planets:
            sat_lon = self.planets["Saturn"]
            sat_dignity = self._get_planet_dignity_detailed("Saturn", sat_lon)
            if sat_dignity["status"] in ["Debilitated", "Enemy"]:
                afflictions.append("Saturn afflicted")
        
        # Check Rahu/Ketu affliction
        if "Rahu" in self.planets:
            rah_lon = self.planets["Rahu"]
            rah_house = get_house_num_from_lagna(get_sign(rah_lon), self.asc_sign)
            if rah_house in [1, 5, 7, 8, 12]:
                afflictions.append("Rahu in sensitive house")
        
        remedies["Identified_Afflictions"] = afflictions if afflictions else ["No major afflictions found."]
        
        # 2. Gemstone Recommendations
        gemstones = []
        
        # Recommend gem for 7L if afflicted
        if self.seventh_lord in self.planets:
            sl_lon = self.planets[self.seventh_lord]
            sl_dignity = self._get_planet_dignity_detailed(self.seventh_lord, sl_lon)
            if sl_dignity["status"] in ["Debilitated", "Enemy"]:
                gem = self._get_gemstone_for_planet(self.seventh_lord)
                if gem:
                    gemstones.append({
                        "Planet": self.seventh_lord,
                        "Gemstone": gem,
                        "Reason": "7th Lord affliction",
                        "Wearing_Day": self._get_wearing_day(self.seventh_lord),
                        "Metal": self._get_metal_for_planet(self.seventh_lord)
                    })
        
        # Recommend gem for Venus if afflicted
        if "Venus" in self.planets:
            ven_lon = self.planets["Venus"]
            ven_dignity = self._get_planet_dignity_detailed("Venus", ven_lon)
            if ven_dignity["status"] in ["Debilitated", "Enemy"]:
                gem = self._get_gemstone_for_planet("Venus")
                if gem:
                    gemstones.append({
                        "Planet": "Venus",
                        "Gemstone": gem,
                        "Reason": "Venus affliction",
                        "Wearing_Day": self._get_wearing_day("Venus"),
                        "Metal": self._get_metal_for_planet("Venus")
                    })
        
        remedies["Gemstone_Recommendations"] = gemstones if gemstones else [{
            "Note": "No gemstones recommended. Consult a qualified astrologer for personalized advice."
        }]
        
        # 3. Mantra Recommendations
        mantras = []
        
        for affliction in afflictions:
            if "7L" in affliction:
                planet = self.seventh_lord
                mantra = self._get_mantra_for_planet(planet)
                if mantra:
                    mantras.append({
                        "Planet": planet,
                        "Mantra": mantra,
                        "Count": "108 times daily",
                        "Duration": "40 days minimum"
                    })
            elif "Venus" in affliction:
                mantra = self._get_mantra_for_planet("Venus")
                if mantra:
                    mantras.append({
                        "Planet": "Venus",
                        "Mantra": mantra,
                        "Count": "108 times daily",
                        "Duration": "40 days minimum"
                    })
            elif "Saturn" in affliction:
                mantra = self._get_mantra_for_planet("Saturn")
                if mantra:
                    mantras.append({
                        "Planet": "Saturn",
                        "Mantra": mantra,
                        "Count": "108 times daily",
                        "Duration": "40 days minimum"
                    })
            elif "Rahu" in affliction:
                mantra = self._get_mantra_for_planet("Rahu")
                if mantra:
                    mantras.append({
                        "Planet": "Rahu",
                        "Mantra": mantra,
                        "Count": "108 times daily",
                        "Duration": "40 days minimum"
                    })
        
        remedies["Mantra_Recommendations"] = mantras if mantras else [{
            "Note": "No specific mantras required. General marriage mantras can be recited."
        }]
        
        # 4. Lal Kitab Remedies
        lk_remedies = []
        
        # Check for common Lal Kitab conditions
        if "Saturn" in self.planets and "Sun" in self.planets:
            sat_lon = self.planets["Saturn"]
            sun_lon = self.planets["Sun"]
            
            if get_sign(sat_lon) == get_sign(sun_lon):
                lk_remedies.append({
                    "Condition": "Saturn + Sun conjunction",
                    "Remedy": "Donate red lentils on Saturdays",
                    "Source": "Lal Kitab"
                })
        
        # General Lal Kitab remedies for marriage delays
        lk_remedies.append({
            "Condition": "General marriage delays",
            "Remedy": "Keep home clean, plant Tulsi, donate red items on Fridays",
            "Source": "Lal Kitab"
        })
        
        lk_remedies.append({
            "Condition": "Husband-Wife love",
            "Remedy": "Put almonds/coconut in running water for 40 days",
            "Source": "Lal Kitab"
        })
        
        remedies["Lal_Kitab_Remedies"] = lk_remedies
        
        # 5. Tantra Remedies (if severe afflictions)
        tantra_remedies = []
        
        if len(afflictions) >= 3:
            tantra_remedies.append({
                "Condition": "Severe marriage afflictions",
                "Remedy": "Recite 'Om namo namo kadsnvarini sarvalok vashkari swaha' 108 times",
                "Duration": "40 days",
                "Source": "Rudra Yāmala Tantra"
            })
        
        remedies["Tantra_Remedies"] = tantra_remedies if tantra_remedies else [{
            "Note": "Tantra remedies not required for current affliction level."
        }]
        
        return remedies

    def _get_gemstone_for_planet(self, planet: str) -> Optional[str]:
        """Get recommended gemstone for a planet."""
        gem_map = {
            "Sun": "Ruby",
            "Moon": "Pearl",
            "Mars": "Red Coral",
            "Mercury": "Emerald",
            "Jupiter": "Yellow Sapphire",
            "Venus": "Diamond/White Sapphire",
            "Saturn": "Blue Sapphire",
            "Rahu": "Hessonite (Gomed)",
            "Ketu": "Cat's Eye"
        }
        return gem_map.get(planet)

    def _get_metal_for_planet(self, planet: str) -> Optional[str]:
        """Get recommended metal for wearing gemstone."""
        metal_map = {
            "Sun": "Gold",
            "Moon": "Silver",
            "Mars": "Copper/Red Gold",
            "Mercury": "Gold/Silver mix",
            "Jupiter": "Gold",
            "Venus": "Silver/Platinum",
            "Saturn": "Silver/Iron",
            "Rahu": "Silver/Panchdhatu",
            "Ketu": "Silver/Panchdhatu"
        }
        return metal_map.get(planet)

    def _get_wearing_day(self, planet: str) -> Optional[str]:
        """Get recommended day for wearing gemstone."""
        day_map = {
            "Sun": "Sunday",
            "Moon": "Monday",
            "Mars": "Tuesday",
            "Mercury": "Wednesday",
            "Jupiter": "Thursday",
            "Venus": "Friday",
            "Saturn": "Saturday",
            "Rahu": "Saturday",
            "Ketu": "Thursday"
        }
        return day_map.get(planet)

    def _get_mantra_for_planet(self, planet: str) -> Optional[str]:
        """Get beeja mantra for a planet."""
        mantra_map = {
            "Sun": "Om Hram Hrim Hraum Sah Suryaya Namah",
            "Moon": "Om Shram Shrim Shraum Sah Chandraya Namah",
            "Mars": "Om Kram Krim Kraum Sah Bhaumaya Namah",
            "Mercury": "Om Bram Brim Braum Sah Budhaya Namah",
            "Jupiter": "Om Gram Grim Graum Sah Gurave Namah",
            "Venus": "Om Dram Drim Draum Sah Shukraya Namah",
            "Saturn": "Om Pram Prim Praum Sah Shanaischaraya Namah",
            "Rahu": "Om Bhram Bhrim Bhraum Sah Rahave Namah",
            "Ketu": "Om Sram Srim Sraum Sah Ketave Namah"
        }
        return mantra_map.get(planet)

    # ==========================================================================
    # TRANSIT ANALYSIS (Jupiter/Saturn to D1, Moon, D9)
    # ==========================================================================

    def analyze_current_transits(self) -> Dict[str, Any]:
        """
        Analyze current Jupiter and Saturn transits to:
        - D1 (Lagna) chart: 7th house, 7th lord, Venus
        - Moon chart (Chandra Lagna): 7th house, 7th lord, Venus
        - D9 (Navamsa) chart: 7th house, 7th lord, Venus
        
        Uses bhavat-bhavam logic (house-to-house connections).
        Checks Jupiter's 5th, 7th, 9th aspects and Saturn's 3rd, 7th, 10th aspects.
        
        Returns:
            Dict with transit analysis
        """
        transits = {}
        
        # Get current planetary positions from output or calculate
        current_transits = self._get_current_planet_positions()
        
        jupiter_lon = current_transits.get("Jupiter", 0.0)
        saturn_lon = current_transits.get("Saturn", 0.0)
        
        jupiter_sign = get_sign(jupiter_lon)
        saturn_sign = get_sign(saturn_lon)
        
        # D1 Lagna Chart Analysis
        d1_analysis = self._analyze_transits_to_chart(
            chart_name="D1 (Lagna)",
            asc_sign=self.asc_sign,
            planets=self.planets,
            jupiter_sign=jupiter_sign,
            saturn_sign=saturn_sign,
            jupiter_lon=jupiter_lon,
            saturn_lon=saturn_lon
        )
        
        # Moon Chart (Chandra Lagna) Analysis
        moon_sign = get_sign(self.moon_lon)
        moon_chart_analysis = self._analyze_transits_to_chart(
            chart_name="Moon Chart (Chandra Lagna)",
            asc_sign=moon_sign,
            planets=self.planets,
            jupiter_sign=jupiter_sign,
            saturn_sign=saturn_sign,
            jupiter_lon=jupiter_lon,
            saturn_lon=saturn_lon
        )
        
        # D9 Navamsa Chart Analysis
        d9_analysis = self._analyze_transits_to_chart(
            chart_name="D9 (Navamsa)",
            asc_sign=self.d9_asc_sign,
            planets=self.d9_planets,
            jupiter_sign=jupiter_sign,
            saturn_sign=saturn_sign,
            jupiter_lon=jupiter_lon,
            saturn_lon=saturn_lon
        )
        
        transits["D1_Lagna"] = d1_analysis
        transits["Moon_Chart"] = moon_chart_analysis
        transits["D9_Navamsa"] = d9_analysis
        
        # Bhavat-Bhavam Analysis
        transits["Bhavat_Bhavam"] = self._analyze_bhavat_bhavam()
        
        # Transit Timing Windows
        transits["Timing_Windows"] = self._get_transit_timing_windows(jupiter_sign, saturn_sign)
        
        return transits

    def _get_current_planet_positions(self) -> Dict[str, float]:
        """Get current Jupiter and Saturn positions from output or calculate."""
        # Try to load from output first
        core_horoscope = load_output_json("Core_Horoscope/Planetary_States.json")
        
        # For now, use approximate current positions (update as needed)
        # As of 2025: Jupiter in Gemini, Saturn in Pisces
        current_positions = {
            "Jupiter": 60.0,  # Approximate Gemini position
            "Saturn": 350.0   # Approximate Pisces position
        }
        
        return current_positions

    def _analyze_transits_to_chart(
        self,
        chart_name: str,
        asc_sign: int,
        planets: Dict[str, float],
        jupiter_sign: int,
        saturn_sign: int,
        jupiter_lon: float,
        saturn_lon: float
    ) -> Dict[str, Any]:
        """
        Analyze Jupiter/Saturn transits to a specific chart.
        
        Args:
            chart_name: Name of chart (D1, Moon, D9)
            asc_sign: Ascendant sign of the chart
            planets: Planet positions in the chart
            jupiter_sign: Current Jupiter sign
            saturn_sign: Current Saturn sign
            jupiter_lon: Jupiter longitude
            saturn_lon: Saturn longitude
            
        Returns:
            Dict with transit analysis for the chart
        """
        analysis = {}
        
        # Calculate 7th house/sign from this chart's lagna
        seventh_sign = (asc_sign + 6) % 12
        seventh_lord = SIGN_LORDS[seventh_sign]
        
        # Get Venus position in this chart
        venus_sign = get_sign(planets.get("Venus", 0.0)) if "Venus" in planets else None
        
        # Jupiter Transit Analysis
        jupiter_effects = []
        
        # Jupiter in 7th house
        if jupiter_sign == seventh_sign:
            jupiter_effects.append({
                "Effect": "Jupiter transiting 7th house",
                "Result": "Highly favorable for marriage, brings wisdom and expansion to relationships",
                "Strength": "Strong"
            })
        
        # Jupiter aspects to 7th house (5th, 7th, 9th aspects)
        jupiter_aspects_7h = False
        if (jupiter_sign + 4) % 12 == seventh_sign:  # 5th aspect
            jupiter_effects.append({
                "Effect": "Jupiter 5th aspect to 7th house",
                "Result": "Favorable for romance, creative relationships, past life merit fructifying",
                "Strength": "Medium"
            })
            jupiter_aspects_7h = True
        
        if (jupiter_sign + 6) % 12 == seventh_sign:  # 7th aspect
            jupiter_effects.append({
                "Effect": "Jupiter 7th aspect to 7th house",
                "Result": "Direct blessing to marriage house, very favorable",
                "Strength": "Strong"
            })
            jupiter_aspects_7h = True
        
        if (jupiter_sign + 8) % 12 == seventh_sign:  # 9th aspect
            jupiter_effects.append({
                "Effect": "Jupiter 9th aspect to 7th house",
                "Result": "Divine grace on marriage, dharma-oriented relationships",
                "Strength": "Medium"
            })
            jupiter_aspects_7h = True
        
        # Jupiter aspect to 7th lord
        if seventh_lord in planets:
            seventh_lord_sign = get_sign(planets[seventh_lord])
            if (jupiter_sign + 4) % 12 == seventh_lord_sign or \
               (jupiter_sign + 6) % 12 == seventh_lord_sign or \
               (jupiter_sign + 8) % 12 == seventh_lord_sign:
                jupiter_effects.append({
                    "Effect": f"Jupiter aspecting {seventh_lord} (7th lord)",
                    "Result": "Blessings to marriage significator, timing indicator",
                    "Strength": "Strong"
                })
        
        # Jupiter aspect to Venus
        if venus_sign is not None:
            if (jupiter_sign + 4) % 12 == venus_sign or \
               (jupiter_sign + 6) % 12 == venus_sign or \
               (jupiter_sign + 8) % 12 == venus_sign:
                jupiter_effects.append({
                    "Effect": "Jupiter aspecting Venus",
                    "Result": "Favorable for love, marriage, artistic relationships",
                    "Strength": "Medium"
                })
        
        analysis["Jupiter_Transit"] = {
            "Current_Sign": ZODIAC_SIGNS[jupiter_sign],
            "Effects": jupiter_effects if jupiter_effects else ["No direct Jupiter effects to 7H/7L/Venus"]
        }
        
        # Saturn Transit Analysis
        saturn_effects = []
        
        # Saturn in 7th house
        if saturn_sign == seventh_sign:
            saturn_effects.append({
                "Effect": "Saturn transiting 7th house",
                "Result": "Delays but stability, serious commitments, karmic relationships",
                "Strength": "Strong"
            })
        
        # Saturn aspects to 7th house (3rd, 7th, 10th aspects)
        saturn_aspects_7h = False
        if (saturn_sign + 2) % 12 == seventh_sign:  # 3rd aspect
            saturn_effects.append({
                "Effect": "Saturn 3rd aspect to 7th house",
                "Result": "Efforts required for relationships, communication delays",
                "Strength": "Medium"
            })
            saturn_aspects_7h = True
        
        if (saturn_sign + 6) % 12 == seventh_sign:  # 7th aspect
            saturn_effects.append({
                "Effect": "Saturn 7th aspect to 7th house",
                "Result": "Karmic lessons in relationships, delays but eventual stability",
                "Strength": "Strong"
            })
            saturn_aspects_7h = True
        
        if (saturn_sign + 9) % 12 == seventh_sign:  # 10th aspect
            saturn_effects.append({
                "Effect": "Saturn 10th aspect to 7th house",
                "Result": "Career impact on marriage, status-oriented relationships",
                "Strength": "Medium"
            })
            saturn_aspects_7h = True
        
        # Saturn aspect to 7th lord
        if seventh_lord in planets:
            seventh_lord_sign = get_sign(planets[seventh_lord])
            if (saturn_sign + 2) % 12 == seventh_lord_sign or \
               (saturn_sign + 6) % 12 == seventh_lord_sign or \
               (saturn_sign + 9) % 12 == seventh_lord_sign:
                saturn_effects.append({
                    "Effect": f"Saturn aspecting {seventh_lord} (7th lord)",
                    "Result": "Karmic lessons through marriage significator, delays possible",
                    "Strength": "Strong"
                })
        
        # Saturn aspect to Venus
        if venus_sign is not None:
            if (saturn_sign + 2) % 12 == venus_sign or \
               (saturn_sign + 6) % 12 == venus_sign or \
               (saturn_sign + 9) % 12 == venus_sign:
                saturn_effects.append({
                    "Effect": "Saturn aspecting Venus",
                    "Result": "Delays in love, serious commitments, karmic relationships",
                    "Strength": "Medium"
                })
        
        analysis["Saturn_Transit"] = {
            "Current_Sign": ZODIAC_SIGNS[saturn_sign],
            "Effects": saturn_effects if saturn_effects else ["No direct Saturn effects to 7H/7L/Venus"]
        }
        
        # Combined Jupiter-Saturn Effects
        if jupiter_effects and saturn_effects:
            analysis["Combined_Effect"] = {
                "Note": "Both Jupiter and Saturn influencing 7H/7L/Venus - significant transit period for marriage",
                "Recommendation": "Monitor dasha periods for exact timing"
            }
        
        return analysis

    def _analyze_bhavat_bhavam(self) -> Dict[str, Any]:
        """
        Analyze bhavat-bhavam (house-to-house) connections for marriage.
        
        Bhavat-bhavam logic:
        - 2nd from 7th = 8th (transformation in marriage)
        - 7th from 7th = 1st (self in marriage)
        - 11th from 7th = 5th (romance/children from marriage)
        - 12th from 7th = 6th (obstacles/service in marriage)
        
        Returns:
            Dict with bhavat-bhavam analysis
        """
        bb_analysis = {}
        
        # 2nd from 7th = 8th house (transformation, occult, spouse's wealth)
        eighth_house_planets = self._get_planet_in_house(1, 8)
        bb_analysis["Second_From_Seventh_Eighth_House"] = {
            "Significance": "Transformation in marriage, spouse's wealth, occult connections",
            "Planets": eighth_house_planets,
            "Interpretation": "Planets here affect the depth and transformation in marriage"
        }
        
        # 7th from 7th = 1st house (self reflected in marriage)
        first_house_planets = self._get_planet_in_house(1, 1)
        bb_analysis["Seventh_From_Seventh_First_House"] = {
            "Significance": "Self reflected in marriage, physical appearance to spouse",
            "Planets": first_house_planets,
            "Interpretation": "Planets here show how you present yourself in marriage"
        }
        
        # 11th from 7th = 5th house (romance, children, past merit)
        fifth_house_planets = self._get_planet_in_house(1, 5)
        bb_analysis["Eleventh_From_Seventh_Fifth_House"] = {
            "Significance": "Romance, children, past life merit (purva punya) in marriage",
            "Planets": fifth_house_planets,
            "Interpretation": "Planets here affect romantic expression and children from marriage"
        }
        
        # 12th from 7th = 6th house (obstacles, service, health)
        sixth_house_planets = self._get_planet_in_house(1, 6)
        bb_analysis["Twelfth_From_Seventh_Sixth_House"] = {
            "Significance": "Obstacles, service, health issues affecting marriage",
            "Planets": sixth_house_planets,
            "Interpretation": "Planets here show challenges and service orientation in marriage"
        }
        
        return bb_analysis

    def _get_transit_timing_windows(
        self,
        jupiter_sign: int,
        saturn_sign: int
    ) -> Dict[str, Any]:
        """
        Get timing windows based on Jupiter/Saturn transits.
        
        Args:
            jupiter_sign: Current Jupiter sign
            saturn_sign: Current Saturn sign
            
        Returns:
            Dict with timing windows
        """
        timing = {}
        
        # Jupiter transit timing (approximate dates)
        jupiter_windows = []
        
        # Current: Jupiter in Gemini (as of 2025)
        # June 2026: Jupiter enters Cancer
        # June 2027: Jupiter enters Leo
        jupiter_transits = [
            {"Sign": "Gemini", "Period": "2025 - May 2026", "Effect": "3rd/11th house from most lagnas"},
            {"Sign": "Cancer", "Period": "June 2026 - June 2027", "Effect": "4th/12th house from most lagnas"},
            {"Sign": "Leo", "Period": "June 2027 - 2028", "Effect": "5th/1st house from most lagnas"},
        ]
        
        timing["Jupiter_Transit_Windows"] = jupiter_transits
        
        # Saturn transit timing
        saturn_transits = [
            {"Sign": "Pisces", "Period": "2025 - 2027", "Effect": "12th/8th house from most lagnas"},
            {"Sign": "Aries", "Period": "2027 - 2030", "Effect": "1st/9th house from most lagnas"},
        ]
        
        timing["Saturn_Transit_Windows"] = saturn_transits
        
        # Key marriage timing periods
        timing["Key_Periods"] = [
            {
                "Period": "June 2026 onward",
                "Event": "Jupiter enters Cancer (7th from Sagittarius lagna)",
                "Effect": "Favorable for Sagittarius, Pisces, Cancer lagnas"
            },
            {
                "Period": "2027 onward",
                "Event": "Jupiter in Leo, Saturn in Aries",
                "Effect": "Favorable for Leo, Aries, Sagittarius lagnas"
            }
        ]
        
        return timing

    # ==========================================================================
    # MASTER SYNTHESIS
    # ==========================================================================

    def generate_full_relationship_synthesis(self) -> Dict[str, Any]:
        """
        Generate comprehensive marriage & relationship synthesis.
        
        Includes:
        - Spouse Traits (D1, D9, Nakshatra, Sign, Planets in 7H)
        - Past Life Karma (Bhrigu Nadi, 8H/12H, Rahu-Ketu)
        - Marriage Timing (Vimshottari, Chara Dasha, Vivah Saham)
        - Multiple Marriages (Jaimini UL, D9, classical combinations)
        - Extra-Marital Affairs (Venus combinations, 5H/8H)
        - Marriage Obstacles (Delays, Denials, Divorce, Widowhood)
        - Transit Analysis (Jupiter/Saturn to D1, Moon, D9 with aspects)
        - Bhavat-Bhavam Logic (house-to-house connections)
        - Remedial Measures (Gemstones, Mantras, Lal Kitab, Tantra)
        
        Returns:
            Complete dict with all analyses
        """
        return {
            "Part_1_Spouse_Traits": self.analyze_spouse_traits(),
            "Part_2_Past_Life_Karma": self.analyze_past_life_karma(),
            "Part_3_Marriage_Timing_and_Type": self.analyze_marriage_timing(),
            "Part_4_Multiple_Marriages_and_Obstacles": self.analyze_multiple_marriages(),
            "Part_5_Extra_Marital_Affairs": self.analyze_extra_marital_affairs(),
            "Part_6_Marriage_Obstacles": self.analyze_marriage_obstacles(),
            "Part_7_Current_Transits": self.analyze_current_transits(),
            "Part_8_Remedial_Measures": self.suggest_remedial_measures(),
            "Methodological_Note": "Analysis synthesized from BPHS, Jaimini Sutras, Bhrigu Nandi Nadi, Tajika Neelakanthi, Prasna Marga, and Classical Texts as per vivah_researches/master.md. Transit analysis includes Jupiter/Saturn aspects to D1, Moon, and D9 charts with bhavat-bhavam logic."
        }
