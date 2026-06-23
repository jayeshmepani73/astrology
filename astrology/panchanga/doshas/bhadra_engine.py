import math
from typing import Any, Optional

from astrology.core import normalize
from astrology.enums import Tithi


class BhadraEngine:
    """
    Bhadra (Vishti Karana) Engine.
    Ported 1:1 from PHP panchang-core.
    """

    MUKHA_GHATIS = 5.0
    PUCHHA_GHATIS = 3.0

    def calculate_bhadra(
        self,
        sunrise_jd: float,
        vishti_start_jd: float,
        vishti_end_jd: float,
        moon_rasi_index: int,
        tithi_index: int,
        paksha: str,
    ) -> dict[str, Any]:
        duration_jd = vishti_end_jd - vishti_start_jd
        duration_ghatis = duration_jd * 60.0

        ghati_to_jd = 1.0 / 60.0
        mukha_end_jd = min(
            vishti_start_jd + (self.MUKHA_GHATIS * ghati_to_jd), vishti_end_jd
        )
        puchha_start_jd = max(
            vishti_end_jd - (self.PUCHHA_GHATIS * ghati_to_jd), vishti_start_jd
        )

        has_puchha = puchha_start_jd > mukha_end_jd

        def jd_to_time(jd: float) -> str:
            seconds = (jd - sunrise_jd) * 86400.0
            abs_sec = abs(seconds)
            return f"{'-' if seconds < 0 else ''}{int(abs_sec // 3600):02d}:{int((abs_sec % 3600) // 60):02d}:{int(abs_sec % 60):02d}"

        def normalize_ghatis(value: float):
            rounded = round(value, 2)
            return int(rounded) if float(rounded).is_integer() else rounded

        lok = self._get_bhadra_lok(moon_rasi_index)
        parts = {
            "mukha": {
                "start_time": jd_to_time(vishti_start_jd),
                "end_time": jd_to_time(mukha_end_jd),
                "ghatis": normalize_ghatis(min(self.MUKHA_GHATIS, duration_ghatis)),
                "status": "Extremely Inauspicious",
            }
        }
        if has_puchha:
            parts["madhya"] = {
                "start_time": jd_to_time(mukha_end_jd),
                "end_time": jd_to_time(puchha_start_jd),
                "ghatis": normalize_ghatis((puchha_start_jd - mukha_end_jd) * 60.0),
                "status": "Inauspicious",
            }
            parts["puchha"] = {
                "start_time": jd_to_time(puchha_start_jd),
                "end_time": jd_to_time(vishti_end_jd),
                "ghatis": normalize_ghatis(self.PUCHHA_GHATIS),
                "status": "Auspicious/Safe",
            }

        return {
            "has_bhadra": True,
            "lok": lok["name"],
            "lok_description": lok["description"],
            "impact_on_earth": lok["impact"],
            "start_jd": vishti_start_jd,
            "end_jd": vishti_end_jd,
            "start_time": jd_to_time(vishti_start_jd),
            "end_time": jd_to_time(vishti_end_jd),
            "duration_ghatis": normalize_ghatis(duration_ghatis),
            "tithi": tithi_index,
            "paksha": paksha,
            "parts": parts,
        }

    def _get_bhadra_lok(self, rasi: int) -> dict[str, str]:
        if rasi in [0, 1, 2, 7]:
            return {
                "name": "Svargaloka",
                "description": "Bhadra resides in Heaven",
                "impact": "Neutral — no direct harm on Earth",
            }
        if rasi in [5, 6, 8, 9]:
            return {
                "name": "Patalaloka",
                "description": "Bhadra resides in the Underworld",
                "impact": "Positive for Earth",
            }
        return {
            "name": "Mrityuloka",
            "description": "Bhadra resides on Earth",
            "impact": "Strictly Inauspicious — avoid all auspicious work",
        }
