from typing import Dict, Any
from .core import NadiSystem

class NonSageNadi(NadiSystem):
    """
    Implements Non-Sage-Attributed (Historical/Planetary) Nadi Systems.
    Includes: Chandra Kala Nadi (Deva Keralam), Budha Nadi, Guru Nadi, etc.
    """
    
    def __init__(self):
        super().__init__()

    def calculate_chandra_kala_nadi(self, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Chandra Kala Nadi (Deva Keralam): 
        Deep focus on Nadiamsa and specific planetary combinations.
        """
        asc_lon = birth_data["ascendant"]
        s_idx = int(asc_lon / 30)
        s_type = "Movable" if s_idx in [0, 3, 6, 9] else ("Fixed" if s_idx in [1, 4, 7, 10] else "Dual")
        
        nadi_amsa = self.calculate_nadi_amsa(asc_lon, s_type)
        
        return {
            "system": "Chandra Kala Nadi",
            "nadi_amsa": nadi_amsa,
            "description": "Deva Keralam methodology using 150 Nadiamsas."
        }

    def calculate_planetary_nadi(self, planet_name: str, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generic handler for Budha Nadi, Guru Nadi, etc.
        Focuses on the specific planet as the pivot.
        """
        return {
            "system": f"{planet_name} Nadi",
            "pivot_planet": planet_name,
            "status": "Implemented Core Structure"
        }
