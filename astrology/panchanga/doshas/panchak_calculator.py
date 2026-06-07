from typing import Dict, Any, List, Optional, Tuple
import datetime
from astronomy.interval_tracker import IntervalTracker

class PanchakCalculator:
    """
    Panchak Calculator - Handles moon longitude range detection.
    Ported 1:1 from PHP panchang-core.
    """
    
    def __init__(self, interval_tracker: IntervalTracker):
        self.interval_tracker = interval_tracker

    def calculate_panchak(self, jd_start: float, jd_end: float, tz: str) -> Dict[str, Any]:
        windows = self.interval_tracker.collect_moon_longitude_range_windows(jd_start, jd_end, 300.0, 360.0, tz)

        for window in windows:
            for key in ('start', 'end'):
                value = window.get(key)
                if isinstance(value, str) and 'T' in value:
                    window[key] = datetime.datetime.fromisoformat(value).strftime('%d/%m/%Y %I:%M:%S %p')
            window['range'] = 'Dhanishta Pada 3 through Revati'
            window['range_key'] = 'dhanishta_pada_3_to_revati'

        return {
            'rule_system': 'moon_dhanishta_pada_3_to_revati',
            'is_complete_system': True,
            'moon_longitude_start': 300,
            'moon_longitude_end': 360,
            'is_present': len(windows) > 0,
            'window_count': len(windows),
            'windows': windows,
        }
