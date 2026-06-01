from typing import Dict, Any, List, Optional, Tuple
from astrology.constants import ARUNODAYA_MINUTES, GHATIKA_IN_MINUTES, PALA_IN_SECONDS
from astrology.utils import determine_viddha_tithi, determine_ekadashi, calculate_punya_kaal

class KalaNirnayaEngine:
    """
    Kala Nirnaya Engine - Time Determination for Hindu Festivals.
    Ported 1:1 from PHP panchang-core.
    """
    
    GHATI_IN_MINUTES = 24.0
    PALA_IN_SECONDS = 24.0
    GHATIKA_PER_DAY = 60.0
    ARUNODAYA_GHATIKAS = 4.0
    ARUNODAYA_MINUTES = 96.0

    SANKRANTI_PUNYA_KAAL = {
        'Makara': {'before': 16, 'after': 16, 'type': 'Maha_Punya_Kaal'},
        'Karka': {'before': 16, 'after': 16, 'type': 'Maha_Punya_Kaal'},
        'Mesha': {'before': 10, 'after': 10, 'type': 'Punya_Kaal'},
        'Tula': {'before': 10, 'after': 10, 'type': 'Punya_Kaal'},
        'Vrishabha': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Mithuna': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Simha': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Kanya': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Vrischika': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Dhanu': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Kumbha': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
        'Meena': {'before': 7, 'after': 7, 'type': 'Sadharana_Punya_Kaal'},
    }

    def __init__(self, latitude: float, longitude: float):
        self.latitude = latitude
        self.longitude = longitude

    def generate_kala_nirnaya_report(
        self, tithi_number: int, tithi_start_jd: float, tithi_end_jd: float,
        prev_tithi_end_jd: float, sunrise_jd: float, sunset_jd: float, next_sunrise_jd: float
    ) -> Dict[str, Any]:
        viddha = determine_viddha_tithi(tithi_number, tithi_start_jd, tithi_end_jd, sunrise_jd, next_sunrise_jd, prev_tithi_end_jd)
        
        ek_sm, ek_va = None, None
        if ((tithi_number - 1) % 15) + 1 == 11:
            ek_sm = determine_ekadashi(tithi_start_jd, tithi_end_jd, prev_tithi_end_jd, tithi_end_jd, sunrise_jd, next_sunrise_jd, 'Smarta')
            ek_va = determine_ekadashi(tithi_start_jd, tithi_end_jd, prev_tithi_end_jd, tithi_end_jd, sunrise_jd, next_sunrise_jd, 'Vaishnava')

        return {'viddha_tithi_analysis': viddha, 'ekadashi_smarta': ek_sm, 'ekadashi_vaishnava': ek_va, 'observer_location': {'latitude': self.latitude, 'longitude': self.longitude}}

    def _minutes_to_ghati_pala(self, minutes: float) -> Dict[str, Any]:
        ghati = int(minutes // self.GHATI_IN_MINUTES)
        pala = (minutes % self.GHATI_IN_MINUTES) * (60.0 / self.PALA_IN_SECONDS)
        return {'ghati': ghati, 'pala': pala, 'total_minutes': minutes}
