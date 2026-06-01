from typing import Dict, Any, List, Optional, Tuple
from astrology.enums import Vara
from astronomy.sun_service import SunService

class ShoolaCalculator:
    """
    Shoola Calculator - Handles directional inauspiciousness (Disha Shool, Nakshatra Shool).
    Ported 1:1 from PHP panchang-core.
    """
    
    NAKSHATRA_SHOOL_DIRECTIONS = {
        'East': [18, 21, 17],
        'West': [3, 7],
        'North': [12, 11],
        'South': [24, 0, 5, 22],
    }

    def __init__(self, sun_service: SunService):
        self.sun_service = sun_service

    def calculate_disha_shool(self, weekday_index: int) -> Dict[str, Any]:
        direction_map = {
            0: 'West',
            1: 'East',
            2: 'North',
            3: 'North',
            4: 'South',
            5: 'West',
            6: 'East',
        }
        direction = direction_map.get(weekday_index, 'None')
        has_disha_shool = direction != 'None'

        return {
            'weekday': Vara(weekday_index).get_name(),
            'direction_to_avoid': direction,
            'direction_to_avoid_key': direction,
            'has_disha_shool': has_disha_shool,
            'is_safe_for_all_directions': not has_disha_shool,
            'guidance': 'Avoid travel in the indicated direction if possible.' if has_disha_shool else 'No Disha Shool for this weekday.',
            'remedies': [
                'Consume or carry jaggery, curd, or barley before travel.',
                'Begin travel in an auspicious muhurta if direction cannot be changed.',
                'Offer prayer to Ganesha or Ishta Devata before departure.',
            ] if has_disha_shool else [],
        }

    def calculate_nakshatra_shool(self, nakshatra_intervals: List[Dict[str, Any]], tz: str) -> Dict[str, Any]:
        windows = []
        for interval in nakshatra_intervals:
            direction = self._nakshatra_shool_direction(int(interval['index']))
            if direction is None:
                continue

            windows.append({
                'direction': direction,
                'direction_key': direction,
                'nakshatra': interval['name'],
                'start_jd': interval['start_jd'],
                'end_jd': interval['end_jd'],
                'start': self.sun_service._jd_to_datetime(float(interval['start_jd']), tz).strftime('%d/%m/%Y %I:%M:%S %p'),
                'end': self.sun_service._jd_to_datetime(float(interval['end_jd']), tz).strftime('%d/%m/%Y %I:%M:%S %p'),
            })

        return {
            'rule_system': 'simple_travel_nakshatra_direction_table',
            'source_family': 'popular_travel_muhurta_panchang_table',
            'is_complete_system': True,
            'is_present': len(windows) > 0,
            'current': windows[0] if windows else None,
            'window_count': len(windows),
            'windows': windows,
        }

    def _nakshatra_shool_direction(self, nakshatra_index: int) -> Optional[str]:
        for direction, naks in self.NAKSHATRA_SHOOL_DIRECTIONS.items():
            if nakshatra_index in naks:
                return direction
        return None
