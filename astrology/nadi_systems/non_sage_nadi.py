from typing import Any

from astrology.constants import ZODIAC_SIGNS
from astronomy.ephemeris import to_dms

from .core import NadiSystem


class NonSageNadi(NadiSystem):
    """
    Implements Non-Sage-Attributed (Historical/Planetary) Nadi Systems.
    Includes: Chandra Kala Nadi (Deva Keralam), Budha Nadi, Guru Nadi, etc.
    """

    def __init__(self):
        super().__init__()

    def calculate_chandra_kala_nadi(self, birth_data: dict[str, Any]) -> dict[str, Any]:
        """
        Chandra Kala Nadi (Deva Keralam):
        Deep focus on Nadiamsa and specific planetary combinations.
        """
        asc_lon = birth_data["ascendant"]
        s_idx = int(asc_lon / 30)
        s_type = (
            "Movable"
            if s_idx in [0, 3, 6, 9]
            else ("Fixed" if s_idx in [1, 4, 7, 10] else "Dual")
        )

        nadi_amsa = self.calculate_nadi_amsa(asc_lon, s_type)

        return {
            "system": "Chandra Kala Nadi",
            "nadi_amsa": nadi_amsa,
            "description": "Deva Keralam methodology using 150 Nadiamsas.",
        }

    def calculate_planetary_nadi(
        self, planet_name: str, birth_data: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Generic handler for Budha Nadi, Guru Nadi, etc.
        Focuses on the specific planet as the pivot (Ascendant).
        Re-orients the chart houses relative to the pivot planet.
        """
        planets = birth_data["planets"]
        if planet_name not in planets:
            return {"system": f"{planet_name} Nadi", "error": "Planet not found"}

        pivot_lon = planets[planet_name]
        pivot_sign_idx = int(pivot_lon / 30)

        # Calculate House Positions relative to Pivot
        # House 1 = Pivot Planet's Sign

        rotated_chart = []
        for i in range(12):
            h_num = i + 1
            current_sign_idx = (pivot_sign_idx + i) % 12

            # Find planets in this sign
            occupants = []
            for p, lon in planets.items():
                if int(lon / 30) == current_sign_idx:
                    # Calculate position relative to pivot?
                    # Or just list them.
                    occupants.append(p)

            rotated_chart.append(
                {
                    "house": h_num,
                    "sign": ZODIAC_SIGNS[current_sign_idx],
                    "occupants": occupants,
                }
            )

        return {
            "system": f"{planet_name} Nadi",
            "pivot_planet": planet_name,
            "pivot_longitude": to_dms(pivot_lon),
            "rotated_chart": rotated_chart,
            "note": f"Chart re-oriented with {planet_name} as Lagna.",
        }
