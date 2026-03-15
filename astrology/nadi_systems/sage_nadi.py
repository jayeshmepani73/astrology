from typing import Dict, Any, List
from .core import NadiSystem
from astrology.constants import VIMSHOTTARI_ORDER, DASHA_YEARS
from astronomy.ephemeris import to_dms
from astrology.utils import check_nadi_trine_connection, check_nadi_opposition
from astrology.panchanga.panchanga import get_nakshatra_info

class SageNadi(NadiSystem):
    """
    Implements Sage-Attributed (Arsha) Nadi Systems.
    Includes: Agastya, Bhrigu, Saptarishi, Kaushika, Dhruva, Shuka,
    and generic handlers for Atri, Garga, Vasistha, etc.
    """
    
    def __init__(self):
        super().__init__()

    def calculate_generic_sage_nadi(self, sage_name: str, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generic handler for Sage Nadis (Atri, Garga, Vasistha, etc.).
        Most Rishi Nadis rely on the precise Nadi Amsa (D150) to locate the specific leaf.
        They also heavily use Navamsa (D9) for predictive context.
        """
        # 1. Calculate Nadi Amsa (The Primary Key)
        asc_lon = birth_data["ascendant"]
        s_idx = int(asc_lon / 30)
        s_type = "Movable" if s_idx in [0, 3, 6, 9] else ("Fixed" if s_idx in [1, 4, 7, 10] else "Dual")
        nadi_amsa = self.calculate_nadi_amsa(asc_lon, s_type)
        
        # 2. Calculate Navamsa (Secondary Key)
        from astrology.horoscope.divisional import d9_navamsa
        from astrology.constants import ZODIAC_SIGNS
        planets = birth_data["planets"]
        d9_positions = {}
        for p, lon in planets.items():
            s_d9, _ = d9_navamsa(lon)
            d9_positions[p] = ZODIAC_SIGNS[s_d9]
            
        return {
            "system": f"{sage_name} Nadi",
            "methodology": "Nadi Amsa (D150) + Navamsa (D9)",
            "nadi_amsa": nadi_amsa,
            "navamsa_positions": d9_positions
        }

    def _get_sub_lord_math(self, longitude: float) -> Dict[str, Any]:
        """
        Calculates the Sub-Lord using purely mathematical subdivision of the Nakshatra.
        This is the method used in Nadi texts that employ subdivisions (like Agastya),
        applied to the input longitude (which is typically Lahiri/Vedic).
        
        Span of Nakshatra = 13deg 20min = 800 minutes.
        Sub-Lord span = (Planet_Years / 120) * 800 minutes.
        Order: Starts from the Nakshatra Lord itself.
        """
        # 1. Nakshatra Info
        # get_nakshatra_info returns (Name, Pada, Lord)
        nak_name, pada, nak_lord = get_nakshatra_info(longitude)
        
        # Calculate minutes traversed in Nakshatra
        # Nakshatra span is 13.3333... degrees
        nak_span_deg = 13.3333333333
        
        # Degree within Nakshatra
        deg_in_nak = longitude % nak_span_deg
        min_in_nak = deg_in_nak * 60.0
        
        # 2. Sub-Lord Calculation
        # Sequence starts from Nakshatra Lord
        current_min = 0.0
        sub_lord = nak_lord # Default
        
        try:
            start_v_idx = VIMSHOTTARI_ORDER.index(nak_lord)
        except ValueError:
            return {"nakshatra_lord": nak_lord, "sub_lord": "Unknown"}
        
        for i in range(9):
            idx = (start_v_idx + i) % 9
            p_name = VIMSHOTTARI_ORDER[idx]
            years = DASHA_YEARS[p_name]
            
            # span in minutes = (Years / 120) * 800
            span_min = (years / 120.0) * 800.0
            
            # Check if current position falls in this span
            # Using a small epsilon for float comparison safety
            if current_min <= min_in_nak < (current_min + span_min + 1e-9):
                sub_lord = p_name
                break
            
            current_min += span_min
            
        return {
            "nakshatra_lord": nak_lord,
            "sub_lord": sub_lord
        }

    def calculate_agastya_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Agastya Nadi: Focuses on Hierarchical Strength (Sub Lord > Nak Lord > Planet).
        Calculates Sub-Lords for all planets using the Vedic subdivision method.
        """
        planets = birth_data["planets"]
        results = {}
        
        for p, lon in planets.items():
            # Use local Vedic logic
            sl_data = self._get_sub_lord_math(lon)
            
            results[p] = {
                "longitude": to_dms(lon),
                "nakshatra_lord": sl_data["nakshatra_lord"],
                "sub_lord": sl_data["sub_lord"],
                "strength_hierarchy": f"{sl_data['sub_lord']} (Sub) > {sl_data['nakshatra_lord']} (Nak) > {p}"
            }
            
        return {
            "system": "Agastya Nadi",
            "planetary_details": results,
            "note": "Sub-Lord is the strongest influencer."
        }

    def calculate_bhrigu_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Bhrigu Nadi (BNN): Focuses on static planetary combinations (1-5-9, 3-7-11).
        Checks for specific interactions like Jupiter-Saturn (Dharma-Karma).
        """
        planets = birth_data["planets"]
        combinations = []
        
        # Check specific pairs
        pairs_to_check = [
            ("Jupiter", "Saturn", "Dharma-Karma Yoga (Profession)"),
            ("Mars", "Venus", "Passion/Relationship Intensity"),
            ("Sun", "Jupiter", "Jeevatma Yoga (Soul & Self)"),
            ("Moon", "Jupiter", "Gajakesari (Wealth/Wisdom)"),
            ("Rahu", "Jupiter", "Guru-Chandala (Unconventional Wisdom)"),
            ("Ketu", "Mars", "Technical/Spiritual Skill")
        ]
        
        for p1, p2, name in pairs_to_check:
            # Trine connection (Same element / Conjunction)
            if check_nadi_trine_connection(p1, p2, planets):
                combinations.append(f"{name}: {p1} and {p2} in Trines (1-5-9).")
            # Opposition (1-7)
            elif check_nadi_opposition(p1, p2, planets):
                combinations.append(f"{name}: {p1} and {p2} in Opposition (1-7).")

        # Special BNN 3-planet combos
        # Venus + Jupiter + Saturn (Prosperity)
        vj = check_nadi_trine_connection("Venus", "Jupiter", planets)
        vs = check_nadi_trine_connection("Venus", "Saturn", planets)
        if vj and vs:
             combinations.append("Prosperity Yoga: Venus, Jupiter, Saturn in Trines.")

        return {
            "system": "Bhrigu Nandi Nadi",
            "significant_combinations": combinations,
            "rule": "Planets in 1-5-9 and 1-7 relationships act as if conjoined."
        }

    def calculate_saptarishi_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Saptarishi Nadi: Heavily reliant on Navamsa (D9) positions.
        Calculates D9 positions.
        """
        from astrology.horoscope.divisional import d9_navamsa
        from astrology.constants import ZODIAC_SIGNS
        
        planets = birth_data["planets"]
        d9_positions = {}
        
        for p, lon in planets.items():
            s_idx, deg = d9_navamsa(lon)
            d9_positions[p] = {
                "sign": ZODIAC_SIGNS[s_idx],
                "navamsa_longitude": s_idx * 30 + deg
            }
            
        return {
            "system": "Saptarishi Nadi",
            "navamsa_chart": d9_positions,
            "note": "Predictions based on D9 planetary dispositions."
        }

    def calculate_dhruva_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Dhruva Nadi: Uses SAYANA (Tropical) positions and Fixed Stars.
        """
        ayanamsa_val = birth_data.get("ayanamsa_value")
        if ayanamsa_val is None:
            # Fallback: derive Lahiri dynamically from birth JD, not a hardcoded constant.
            try:
                from config import BIRTH
                from astronomy.ephemeris import to_jd_utc, get_ayanamsa
                jd_birth, _ = to_jd_utc(BIRTH)
                ayanamsa_val = float(get_ayanamsa(jd_birth))
            except Exception:
                raise ValueError(
                    "Dhruva_Nadi requires exact ayanamsa_value; dynamic Lahiri fallback derivation failed."
                )
        sayana_planets = {k: (v + ayanamsa_val) % 360 for k, v in birth_data["planets"].items()}
        
        # Major Fixed Stars (Tropical approx longitudes for epoch 2000, adjusted would be better)
        # Aldebaran ~ 9° Gemini (Sidereal) -> Sayana ~ 9+24 = 33° (3° Taurus)? 
        # Actually Fixed Stars are Fixed in Sidereal. 
        # Dhruva Nadi is unique: "SAYANA basis". 
        # Let's check Conjunctions with a few major stars (Sayana positions approx).
        # Spica (Chitra): ~24° Libra (Sayana)
        # Regulus (Magha): ~0° Virgo (Sayana)
        # Antares (Jyeshtha): ~10° Sagittarius (Sayana)
        # Pleiades (Krittika): ~0° Gemini (Sayana)
        
        fixed_stars = {
            "Regulus": 150.0,   # ~0 Virgo
            "Spica": 204.0,     # ~24 Libra
            "Antares": 250.0,   # ~10 Sag
            "Aldebaran": 70.0   # ~10 Gemini
        }
        
        conjunctions = []
        for p, lon in sayana_planets.items():
            for star, star_lon in fixed_stars.items():
                if abs(lon - star_lon) < 1.0: # 1 degree orb
                    conjunctions.append(f"{p} conjunct Fixed Star {star}")
        
        return {
            "system": "Dhruva Nadi",
            "basis": "Sayana (Tropical)",
            "sayana_planets": {k: to_dms(v) for k, v in sayana_planets.items()},
            "fixed_star_conjunctions": conjunctions
        }

    def calculate_kaushika_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Kaushika Nadi: Karma & Remedies.
        Logic: 12th from a House = Negation/Karma debt.
        Check 12th from Karakas.
        """
        planets = birth_data["planets"]
        asc_lon = birth_data["ascendant"]
        asc_sign = int(asc_lon / 30)
        
        # Karakas
        # Sun: Soul/Father (House 9/10)
        # Moon: Mind/Mother (House 4)
        # Venus: Spouse (House 7)
        # Jupiter: Children/Self (House 5/1)
        
        karmic_blocks = []
        
        # Helper
        def get_12th_house_planets(ref_sign):
            target_s = (ref_sign + 11) % 12 # 12th house is index + 11
            found = []
            for p, lon in planets.items():
                if int(lon/30) == target_s:
                    found.append(p)
            return found
            
        # Check Karma for Self (Lagna)
        ps_12_asc = get_12th_house_planets(asc_sign)
        if ps_12_asc:
            karmic_blocks.append(f"Self/General: Planets in 12th ({', '.join(ps_12_asc)}) indicate karmic expenditure or spiritual potential.")
            
        # Check Karma for Spouse (Venus Sign)
        ven_sign = int(planets["Venus"] / 30)
        ps_12_ven = get_12th_house_planets(ven_sign)
        if ps_12_ven:
            karmic_blocks.append(f"Relationship: Planets in 12th from Venus ({', '.join(ps_12_ven)}) indicate past karma affecting relationships.")
            
        return {
            "system": "Kaushika Nadi",
            "karmic_analysis": karmic_blocks,
            "remedial_note": "Planets in 12th from Karakas often show areas needing 'Shanti' or Pariharam."
        }

    def calculate_shuka_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Shuka Nadi: Uses Nadiamsa (150 divisions).
        """
        asc_lon = birth_data["ascendant"]
        # Determine sign type (Movable/Fixed/Dual)
        s_idx = int(asc_lon / 30)
        s_type = "Movable" if s_idx in [0, 3, 6, 9] else ("Fixed" if s_idx in [1, 4, 7, 10] else "Dual")
        
        nadi_amsa = self.calculate_nadi_amsa(asc_lon, s_type)
        return {
            "system": "Shuka Nadi",
            "nadi_amsa": nadi_amsa
        }
