"""
Dasha-Transit Integration Engine
Comprehensive convergence analysis combining Dasha and Transit systems

Source: Classical Vedic Astrology principles integrated from:
- Brihat Parashara Hora Shastra (BPHS)
- Phaladeepika (Mantreswara)
- Jaimini Upadesa Sutras
- Modern research (K.N. Rao, Sanjay Rath, etc.)

This engine provides:
1. Multi-system convergence analysis
2. Event timing with precision
3. Strength assessment of predictions
4. Remedial measure recommendations
"""

from typing import Dict, List, Tuple, Optional, Any
from astrology.constants import (
    ZODIAC_SIGNS,
    PLANETS_LIST,
    NATURAL_BENEFICS,
    NATURAL_MALEFICS,
    PARASHARA_RELATIONSHIPS,
)


"""
Dasha-Transit Integration Engine
Comprehensive convergence analysis combining Dasha and Transit systems

Source: Classical Vedic Astrology principles integrated from:
- Brihat Parashara Hora Shastra (BPHS)
- Phaladeepika (Mantreswara)
- Saravali (Kalyana Varma)
- Jaimini Upadesa Sutras

This engine provides:
1. Master Integration Matrix
2. Activation Principle
3. Enhancement Principle
4. Saravali Directive (Moon Imprint)
"""

from typing import Dict, List, Tuple, Optional, Any
from astrology.constants import (
    ZODIAC_SIGNS,
    PLANETS_LIST,
    NATURAL_BENEFICS,
    NATURAL_MALEFICS,
)
from astrology.utils import get_sign, get_house_num_from_lagna

class DashaTransitIntegrationEngine:
    
    def __init__(self, birth_chart: Dict[str, Any]):
        self.birth_chart = birth_chart
        self.lagna_idx = birth_chart.get("lagna_idx", 0)
        self.planet_positions = birth_chart.get("planet_positions", {})
        
    def check_activation_principle(self, dasha_lord: str, transit_planets: Dict[str, float], target_house: int) -> Dict[str, Any]:
        """
        1. Activation Principle
        High-level logic linking Dasha permission + Transit trigger.
        A transit only triggers an event if the running Dasha lord permits it 
        by having a connection to the target house in the natal chart.
        """
        # Step 1: Check Dasha Permission
        dl_natal_lon = self.planet_positions.get(dasha_lord, 0.0)
        dl_natal_sign = int(dl_natal_lon / 30)
        dl_house_from_lagna = (dl_natal_sign - self.lagna_idx) % 12 + 1
        
        # Simple permission: DL in target house or aspects it (simplification)
        dasha_permits = (dl_house_from_lagna == target_house) or (self._check_general_aspect(dl_house_from_lagna, target_house))
        
        # Step 2: Check Transit Trigger
        target_sign = (self.lagna_idx + target_house - 1) % 12
        transit_trigger = False
        triggering_planets = []
        
        for p, t_lon in transit_planets.items():
            t_sign = int(t_lon / 30)
            if t_sign == target_sign:
                transit_trigger = True
                triggering_planets.append(p)
                
        is_activated = dasha_permits and transit_trigger
        
        return {
            "principle": "Activation Principle",
            "dasha_lord": dasha_lord,
            "dasha_permits": dasha_permits,
            "target_house": target_house,
            "transit_trigger": transit_trigger,
            "triggering_planets": triggering_planets,
            "is_activated": is_activated,
            "logic": "Transit triggers event only if Dasha lord is connected to the target house."
        }

    def check_enhancement_principle(self, dasha_lord: str, transit_planets: Dict[str, float]) -> Dict[str, Any]:
        """
        2. Enhancement Principle
        Dasha + Transit strength synthesis logic.
        If the transit is strong and the Dasha is strong, the event is enhanced.
        """
        dl_natal_lon = self.planet_positions.get(dasha_lord, 0.0)
        dl_natal_sign = int(dl_natal_lon / 30)
        
        dl_transit_lon = transit_planets.get(dasha_lord, -1.0)
        
        enhancement_score = 0.0
        reasons = []
        
        if dl_transit_lon >= 0:
            dl_transit_sign = int(dl_transit_lon / 30)
            
            # Check if Dasha lord is transiting its natal sign
            if dl_transit_sign == dl_natal_sign:
                enhancement_score += 0.5
                reasons.append(f"{dasha_lord} transiting its natal sign (Dasha return).")
                
            # Check if Dasha lord is transiting Lagna or Kendras
            house_from_lagna = (dl_transit_sign - self.lagna_idx) % 12 + 1
            if house_from_lagna in [1, 4, 7, 10]:
                enhancement_score += 0.5
                reasons.append(f"{dasha_lord} transiting Kendra ({house_from_lagna}H).")
                
        # Check Jupiter transit enhancement
        jup_t_lon = transit_planets.get("Jupiter", -1)
        if jup_t_lon >= 0:
            jup_t_sign = int(jup_t_lon / 30)
            if jup_t_sign == dl_natal_sign or self._check_jupiter_aspect((jup_t_sign - self.lagna_idx)%12+1, (dl_natal_sign - self.lagna_idx)%12+1):
                enhancement_score += 0.5
                reasons.append(f"Jupiter transiting/aspecting natal Dasha Lord {dasha_lord}.")
                
        return {
            "principle": "Enhancement Principle",
            "dasha_lord": dasha_lord,
            "enhancement_score": min(enhancement_score, 1.0),
            "reasons": reasons,
            "status": "Enhanced" if enhancement_score > 0 else "Neutral/Weak"
        }

    def evaluate_saravali_directive(self, dasha_lord: str, dasha_start_moon_lon: float) -> Dict[str, Any]:
        """
        3. Saravali Directive (Moon)
        Logic for Moon transit imprint at Dasha start.
        Saravali Chapter 42, Verse 1: The sign occupied by the Moon at the start of a Mahadasha 
        acts as the "seed" or secondary Lagna for that entire period.
        """
        dl_natal_lon = self.planet_positions.get(dasha_lord, 0.0)
        dl_natal_sign = int(dl_natal_lon / 30)
        
        moon_start_sign = int(dasha_start_moon_lon / 30)
        
        # Calculate house of Moon relative to Dasha Lord's natal position
        house_from_dl = (moon_start_sign - dl_natal_sign) % 12 + 1
        
        # Benefic placements: 3, 6, 10, 11 (Upachayas) or trines 1, 5, 9
        favorable_houses = [1, 3, 5, 6, 9, 10, 11]
        challenging_houses = [8, 12]
        
        is_favorable = house_from_dl in favorable_houses
        is_challenging = house_from_dl in challenging_houses
        
        effects = ""
        if is_favorable:
            effects = f"Moon at Dasha start in {house_from_dl}H from Dasha Lord: Auspicious, successful period."
        elif is_challenging:
            effects = f"Moon at Dasha start in {house_from_dl}H from Dasha Lord: Period of struggles or transformations."
        else:
            effects = f"Moon at Dasha start in {house_from_dl}H from Dasha Lord: Neutral/mixed results."
            
        return {
            "principle": "Saravali Directive",
            "dasha_lord": dasha_lord,
            "moon_start_sign": ZODIAC_SIGNS[moon_start_sign],
            "house_from_dl": house_from_dl,
            "is_favorable": is_favorable,
            "effects": effects
        }

    def master_integration_matrix(self, dasha_lord: str, transit_planets: Dict[str, float], dasha_start_moon_lon: float, target_house: int) -> Dict[str, Any]:
        """
        4. Master Integration Matrix
        Unified function combining Dasha + Transit systems into a final verdict.
        Combines Activation, Enhancement, and Saravali imprints.
        """
        activation = self.check_activation_principle(dasha_lord, transit_planets, target_house)
        enhancement = self.check_enhancement_principle(dasha_lord, transit_planets)
        saravali = self.evaluate_saravali_directive(dasha_lord, dasha_start_moon_lon)
        
        # Calculate overall score out of 100
        score = 0
        if activation["is_activated"]:
            score += 40
        if enhancement["enhancement_score"] > 0:
            score += 30 * enhancement["enhancement_score"]
        if saravali["is_favorable"]:
            score += 30
            
        verdict = "Very Strong" if score >= 80 else "Strong" if score >= 60 else "Moderate" if score >= 40 else "Weak"
        
        return {
            "matrix_name": "Master Integration Matrix",
            "target_house": target_house,
            "dasha_lord": dasha_lord,
            "components": {
                "activation": activation,
                "enhancement": enhancement,
                "saravali_imprint": saravali
            },
            "overall_score": score,
            "verdict": verdict,
            "summary": f"Integration Score: {score}/100. Verdict: {verdict} indication for events related to house {target_house}."
        }

    def _check_general_aspect(self, from_house: int, to_house: int) -> bool:
        diff = (to_house - from_house + 12) % 12
        return diff == 6  # 7th aspect

    def _check_jupiter_aspect(self, from_house: int, to_house: int) -> bool:
        diff = (to_house - from_house + 12) % 12
        return diff in [0, 4, 6, 8]  # 1st, 5th, 7th, 9th
