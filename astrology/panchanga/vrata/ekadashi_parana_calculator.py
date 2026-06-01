from typing import Dict, Any, List, Optional, Tuple
from astronomy.transit import TransitEngine
from astronomy.sun_service import SunService
from astrology.panchanga.kala_nirnaya import KalaNirnayaEngine

class EkadashiParanaCalculator:
    """
    Ekadashi Parana Calculator - Handles fasting observance logic.
    Ported 1:1 from PHP panchang-core.
    """
    
    def __init__(self, transit_engine: TransitEngine, sun_service: SunService):
        self.transit_engine = transit_engine
        self.sun_service = sun_service

    def build_ekadashi_observance(
        self, tithi_number: int, tithi_start_jd: float, tithi_end_jd: float,
        sunrise_jd: float, sunset_jd: float, next_sunrise_jd: float,
        tz: str, lat: float, lon: float
    ) -> Optional[Dict[str, Any]]:
        phase_tithi = ((tithi_number - 1) % 15) + 1
        if phase_tithi not in [11, 12]:
            return None

        kala_engine = KalaNirnayaEngine(lat, lon)
        report = kala_engine.generate_kala_nirnaya_report(
            tithi_number, tithi_start_jd, tithi_end_jd, tithi_start_jd,
            sunrise_jd, sunset_jd, next_sunrise_jd
        )

        payload = {
            'phase_tithi_number': phase_tithi,
            'phase_tithi_name': 'Ekadashi' if phase_tithi == 11 else 'Dwadashi',
            'phase_tithi_name_key': 'Ekadashi' if phase_tithi == 11 else 'Dwadashi',
            'viddha_tithi_analysis': report.get('viddha_tithi_analysis'),
            'ekadashi_smarta': report.get('ekadashi_smarta'),
            'ekadashi_vaishnava': report.get('ekadashi_vaishnava'),
        }

        if phase_tithi == 11:
            dvadashi_end_angle = (tithi_number + 1) * 12.0
            dvadashi_end_jd = self.transit_engine.find_angle_crossing(
                tithi_end_jd + 0.000001, dvadashi_end_angle, 1,
                self.transit_engine.get_moon_sun_angle
            )
            payload['parana'] = self.build_parana_payload(tithi_end_jd, dvadashi_end_jd, next_sunrise_jd, tz, True)
        else:
            payload['parana'] = self.build_parana_payload(tithi_start_jd, tithi_end_jd, sunrise_jd, tz, False)

        return payload

    def build_parana_payload(
        self, dvadashi_start_jd: float, dvadashi_end_jd: float, sunrise_jd: float,
        tz: str, starts_tomorrow: bool
    ) -> Dict[str, Any]:
        hari_vasara_end_jd = dvadashi_start_jd + ((dvadashi_end_jd - dvadashi_start_jd) / 4.0)
        parana_start_jd = max(sunrise_jd, hari_vasara_end_jd)
        available = parana_start_jd < dvadashi_end_jd

        def format_dt(jd):
            return self.sun_service._jd_to_datetime(jd, tz).strftime('%d/%m/%Y %I:%M:%S %p')

        return {
            'hari_vasara_start': format_dt(dvadashi_start_jd),
            'hari_vasara_end': format_dt(hari_vasara_end_jd),
            'hari_vasara_start_jd': dvadashi_start_jd,
            'hari_vasara_end_jd': hari_vasara_end_jd,
            'parana_day': 'Next Day' if starts_tomorrow else 'Today',
            'parana_day_key': 'next_day' if starts_tomorrow else 'today',
            'parana_available': available,
            'parana_start': format_dt(parana_start_jd) if available else None,
            'parana_end': format_dt(dvadashi_end_jd) if available else None,
            'parana_start_jd': parana_start_jd if available else None,
            'parana_end_jd': dvadashi_end_jd if available else None,
        }
