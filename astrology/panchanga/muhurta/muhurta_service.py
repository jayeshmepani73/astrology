import datetime
from typing import Any, Optional

from astrology.panchanga.muhurta.chogadiya_calculator import ChogadiyaCalculator
from astrology.panchanga.muhurta.daily_periods_calculator import DailyPeriodsCalculator
from astrology.panchanga.muhurta.gowri_panchangam_calculator import (
    GowriPanchangamCalculator,
)
from astrology.panchanga.muhurta.hora_calculator import HoraCalculator
from astrology.panchanga.muhurta.inauspicious_periods_calculator import (
    InauspiciousPeriodsCalculator,
)
from astrology.panchanga.muhurta.lagna_table_calculator import LagnaTableCalculator
from astrology.panchanga.muhurta.panchaka_rahita_table_calculator import (
    PanchakaRahitaTableCalculator,
)


class MuhurtaService:
    """
    Muhurta Service - Orchestrator for various time-based astrological systems.
    Ported 1:1 from PHP panchang-core.
    """

    def __init__(self, jme_lib):
        self.hora = HoraCalculator()
        self.chogadiya = ChogadiyaCalculator()
        self.daily = DailyPeriodsCalculator()
        self.inauspicious = InauspiciousPeriodsCalculator()
        self.gowri = GowriPanchangamCalculator()
        self.lagna_table = LagnaTableCalculator(jme_lib)
        self.panchaka_table = PanchakaRahitaTableCalculator()

    def calculate_hora(self, sunrise, sunset, next_sunrise, current, vara_idx):
        return self.hora.calculate_hora(
            sunrise, sunset, next_sunrise, current, vara_idx
        )

    def calculate_chogadiya(self, sunrise, sunset, next_sunrise, current, vara_idx):
        return self.chogadiya.calculate_chogadiya(
            sunrise, sunset, next_sunrise, current, vara_idx
        )

    def calculate_bad_times(self, sunrise, sunset, vara_idx):
        return self.inauspicious.calculate_bad_times(sunrise, sunset, vara_idx)

    def calculate_abhijit_muhurta(self, sunrise, sunset):
        return self.daily.calculate_abhijit_muhurta(sunrise, sunset)

    def calculate_hora_table(self, sunrise, sunset, next_sunrise, vara_idx):
        return self.hora.calculate_hora_table(sunrise, sunset, next_sunrise, vara_idx)

    def calculate_chogadiya_table(self, sunrise, sunset, next_sunrise, vara_idx):
        return self.chogadiya.calculate_chogadiya_table(
            sunrise, sunset, next_sunrise, vara_idx
        )

    def calculate_muhurta_table(self, sunrise, sunset, next_sunrise):
        return self.daily.calculate_muhurta_table(sunrise, sunset, next_sunrise)

    def calculate_daylight_fivefold_division(self, sunrise, sunset):
        return self.daily.calculate_daylight_fivefold_division(sunrise, sunset)

    def calculate_nighttime_fivefold_division(self, sunset, next_sunrise):
        return self.daily.calculate_nighttime_fivefold_division(sunset, next_sunrise)

    def calculate_ten_kala_division(self, sunrise, sunset, next_sunrise):
        return self.daily.calculate_ten_kala_division(sunrise, sunset, next_sunrise)

    def calculate_nishita_muhurta(self, sunset, next_sunrise):
        return self.daily.calculate_nishita_muhurta(sunset, next_sunrise)

    def calculate_vijaya_muhurta(self, sunrise, sunset):
        return self.daily.calculate_vijaya_muhurta(sunrise, sunset)

    def calculate_godhuli_muhurta(self, sunset, next_sunrise):
        return self.daily.calculate_godhuli_muhurta(sunset, next_sunrise)

    def calculate_sandhya(self, sunrise, sunset, next_sunrise, solar_noon):
        return self.daily.calculate_sandhya(sunrise, sunset, next_sunrise, solar_noon)

    def calculate_gowri_panchangam(self, sunrise, sunset, next_sunrise, vara_idx):
        return self.gowri.calculate_gowri_panchangam(
            sunrise, sunset, next_sunrise, vara_idx
        )

    def calculate_kala_vela(self, sunrise, sunset, next_sunrise, vara_idx):
        return self.gowri.calculate_kala_vela(sunrise, sunset, next_sunrise, vara_idx)

    def calculate_prahara(self, sunrise, sunset, next_sunrise):
        return self.daily.calculate_prahara(sunrise, sunset, next_sunrise)

    def calculate_brahma_muhurta(self, prev_sunset, sunrise):
        return self.daily.calculate_brahma_muhurta(prev_sunset, sunrise)

    def calculate_dur_muhurta(self, sunrise, sunset, next_sunrise, vara_idx):
        return self.daily.calculate_dur_muhurta(sunrise, sunset, next_sunrise, vara_idx)

    def calculate_varjyam(self, nak_idx, start_jd, end_jd, tz):
        return self.inauspicious.calculate_varjyam(nak_idx, start_jd, end_jd, tz)

    def calculate_nakshatra_period_windows(
        self, type_str, nak_idx, start_jd, end_jd, tz, s_jd, e_jd
    ):
        return self.inauspicious.calculate_nakshatra_period_windows(
            type_str, nak_idx, start_jd, end_jd, tz, s_jd, e_jd
        )

    def calculate_pradosha_kaal(self, sunset, next_sunrise, tithi_num):
        return self.inauspicious.calculate_pradosha_kaal(
            sunset, next_sunrise, tithi_num
        )

    def calculate_lagna(self, current, ayan, lat, lon):
        return self.lagna_table.calculate_lagna(current, ayan, lat, lon)

    def calculate_lagna_table(self, sunrise, sunset, next_sunrise, ayan, lat, lon):
        return self.lagna_table.calculate_lagna_table(
            sunrise, sunset, next_sunrise, ayan, lat, lon
        )

    def calculate_panchaka_rahita_table(
        self,
        sunrise,
        sunset,
        next_sunrise,
        vara_idx,
        lagna_table,
        tithi_intervals,
        nakshatra_intervals,
        tz,
    ):
        return self.panchaka_table.calculate_panchaka_rahita_table(
            sunrise,
            sunset,
            next_sunrise,
            vara_idx,
            lagna_table,
            tithi_intervals,
            nakshatra_intervals,
            tz,
        )
