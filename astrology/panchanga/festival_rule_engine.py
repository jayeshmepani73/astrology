import datetime
import math
import re
from typing import Dict, Any, List, Optional, Tuple, Callable
from astrology.core import format_duration
from astrology.enums import Nakshatra, Rasi, Tithi, Vara, Paksha

class FestivalRuleEngine:
    """
    Festival Rule Engine - Resolves Hindu/Sanatan observance days by karmakala precedence,
    tithi continuity, and nakshatra constraints.
    Ported 1:1 from PHP panchang-core.
    """
    
    NAKSHATRA_NUMBERS = {
        'Ashwini': 1, 'Bharani': 2, 'Krittika': 3, 'Rohini': 4, 'Mrigashira': 5,
        'Ardra': 6, 'Punarvasu': 7, 'Pushya': 8, 'Ashlesha': 9, 'Magha': 10,
        'Purva Phalguni': 11, 'Uttara Phalguni': 12, 'Hasta': 13, 'Chitra': 14,
        'Swati': 15, 'Vishakha': 16, 'Anuradha': 17, 'Jyeshtha': 18, 'Mula': 19,
        'Purva Ashadha': 20, 'Uttara Ashadha': 21, 'Shravana': 22, 'Dhanishta': 23,
        'Shatabhisha': 24, 'Purva Bhadrapada': 25, 'Uttara Bhadrapada': 26, 'Revati': 27
    }

    def resolveMajorFestival(
        self, festivalName: str, rule: Dict[str, Any], date: datetime.date,
        today: Dict[str, Any], tomorrow: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        ctxToday = today.get('Resolution_Context', {})
        ctxTomorrow = tomorrow.get('Resolution_Context', {})
        if not ctxToday or not ctxTomorrow:
            return None

        # Check if this is a nakshatra-only based festival (no tithi requirement)
        if rule.get('nakshatra_only'):
            return self.resolveNakshatraFestival(festivalName, rule, date, today, tomorrow)

        if bool(rule.get('chandra_darshana_visibility', False)):
            return self.resolveChandraDarshanaFestival(festivalName, rule, date, today, tomorrow)

        rulePaksha = rule.get('paksha', 'Shukla')
        currentPaksha = today.get('Tithi', {}).get('paksha', 'Shukla')

        if rulePaksha == 'Both':
            paksha = currentPaksha
        elif isinstance(rulePaksha, list):
            paksha = currentPaksha if currentPaksha in rulePaksha else (rulePaksha[0] if rulePaksha else 'Shukla')
        else:
            paksha = str(rulePaksha)

        requiredTithi = int(rule.get('tithi', 0))
        if requiredTithi <= 0:
            return None

        targetAbs = (15 + requiredTithi) if paksha == 'Krishna' else requiredTithi
        todayAbs = int(ctxToday.get('tithi_index_abs', 0))
        tomorrowAbs = int(ctxTomorrow.get('tithi_index_abs', 0))

        targetInterval = self.deriveTargetInterval(targetAbs, todayAbs, tomorrowAbs, ctxToday, ctxTomorrow)
        if targetInterval is None:
            return None

        karmakalaType = str(rule.get('karmakala_type', 'sunrise'))
        vriddhiPreference = str(rule.get('vriddhi_preference', 'first' if karmakalaType == 'sunrise' else 'last'))
        kshayaPreference = str(rule.get('kshaya_preference', 'first'))
        strictKarmakala = bool(rule.get('strict_karmakala', karmakalaType != 'sunrise'))
        preferFirstKarmakala = bool(rule.get('prefer_first_karmakala', False))
        preferGrowthBeforeScore = bool(rule.get('prefer_growth_before_score', False))
        preferNakshatra = bool(rule.get('prefer_nakshatra', False))
        requiredWeekday = rule.get('weekday')

        tithiAtSunriseToday = self.isTargetAtPoint(float(ctxToday.get('sunrise_jd', 0.0)), targetInterval)
        tithiAtSunriseTomorrow = self.isTargetAtPoint(float(ctxTomorrow.get('sunrise_jd', 0.0)), targetInterval)
        vriddhi = tithiAtSunriseToday and tithiAtSunriseTomorrow
        kshaya = not tithiAtSunriseToday and not tithiAtSunriseTomorrow

        candidates = [
            self.buildCandidate(date, today, targetInterval, karmakalaType, 0, rule),
            self.buildCandidate(date + datetime.timedelta(days=1), tomorrow, targetInterval, karmakalaType, 1, rule)
        ]
        specialWinner = self.resolveSpecialFestivalCandidate(rule, candidates, today, targetInterval)
        exclusiveTruthTable = self.usesExclusiveTruthTable(rule)
        if specialWinner is None and exclusiveTruthTable:
            return None
        forceEkadashiKshayaNextDay = kshaya and kshayaPreference == 'last'

        if specialWinner is not None:
            winner = specialWinner
        elif forceEkadashiKshayaNextDay:
            winner = candidates[1]
            winner['reason'] = 'kshaya_next_day'
            winner['score'] = max(int(winner.get('score', 0)), 1100)
        else:
            eligible = [c for c in candidates if c['target_during_observance']]
            if not eligible:
                return None

            filtered = eligible
            if strictKarmakala:
                atKarmakala = [c for c in filtered if c['target_at_karmakala']]
                if not atKarmakala and bool(rule.get('require_karmakala_match', False)):
                    return None
                if atKarmakala:
                    filtered = atKarmakala

            forbiddenPrevTithiKarmakala = rule.get('forbid_previous_tithi_at')
            if isinstance(forbiddenPrevTithiKarmakala, str) and forbiddenPrevTithiKarmakala:
                withoutForbiddenCarry = [c for c in filtered if not c['prev_tithi_at_forbidden_karmakala']]
                if withoutForbiddenCarry:
                    filtered = withoutForbiddenCarry

            matchingWeekday = [c for c in filtered if c['weekday_matches']]
            if matchingWeekday:
                filtered = matchingWeekday
            elif requiredWeekday is not None:
                return None

            if preferNakshatra:
                matchingNakshatra = [c for c in filtered if c['nakshatra_matches']]
                if matchingNakshatra:
                    filtered = matchingNakshatra

            filtered = [c for c in filtered if not c['rule_rejected']]
            if not filtered:
                return None

            # Sort by score desc, then fallback logic
            def sort_key(c):
                # Python sort is stable and ascending, so we return a tuple
                # We want score desc, so -score. Day offset logic depends on vriddhi/kshaya
                score = c['score']
                day_offset = c['day_offset']
                at_karmakala = 1 if c['target_at_karmakala'] else 0
                at_sunrise = 1 if c['target_at_sunrise'] else 0
                
                # We resolve comparison exactly matching PHP's compareCandidates
                # But since Python sorting needs a single key, we can write a custom comparison helper or a rich key
                return (score, at_karmakala, at_sunrise, day_offset)

            # Let's sort candidates using the logic from compareCandidates
            from functools import cmp_to_key
            def compare_candidates_func(left, right):
                if preferGrowthBeforeScore:
                    growth = self.compareGrowthPreference(left, right, vriddhi, kshaya, vriddhiPreference, kshayaPreference)
                    if growth != 0:
                        return growth

                if left['score'] != right['score']:
                    return -1 if left['score'] > right['score'] else 1
                
                if preferFirstKarmakala and left['target_at_karmakala'] and right['target_at_karmakala']:
                    return -1 if left['day_offset'] < right['day_offset'] else 1
                
                if vriddhi:
                    if vriddhiPreference == 'last':
                        return -1 if left['day_offset'] > right['day_offset'] else 1
                    return -1 if left['day_offset'] < right['day_offset'] else 1
                
                if kshaya:
                    if kshayaPreference == 'last':
                        return -1 if left['day_offset'] > right['day_offset'] else 1
                    return -1 if left['day_offset'] < right['day_offset'] else 1

                if left['target_at_karmakala'] != right['target_at_karmakala']:
                    return -1 if left['target_at_karmakala'] > right['target_at_karmakala'] else 1
                
                if left['target_at_sunrise'] != right['target_at_sunrise']:
                    return -1 if left['target_at_sunrise'] > right['target_at_sunrise'] else 1

                return -1 if left['day_offset'] < right['day_offset'] else 1

            filtered.sort(key=cmp_to_key(compare_candidates_func))
            winner = filtered[0]

        observanceNote = None
        todayStr = date.isoformat()
        tomorrowStr = (date + datetime.timedelta(days=1)).isoformat()
        standardDate = winner['date']

        localizedPaksha = self.localizedPaksha(paksha)
        localizedKarmakala = self.localizedKarmakala(karmakalaType)

        if winner['day_offset'] == 0 and not tithiAtSunriseToday and tithiAtSunriseTomorrow:
            standardDate = tomorrowStr
            observanceNote = f"Exception: Standard {localizedPaksha} tithi {requiredTithi} falls on {tomorrowStr} at sunrise, but due to tradition/ritual requiring {localizedKarmakala} presence, it is celebrated on {todayStr}."
        elif winner['day_offset'] == 1 and tithiAtSunriseToday and not tithiAtSunriseTomorrow:
            standardDate = todayStr
            observanceNote = f"Exception: Standard {localizedPaksha} tithi {requiredTithi} falls on {todayStr} at sunrise, but due to tradition/ritual requiring {localizedKarmakala} presence, observance shifts to {tomorrowStr}."
        elif kshaya:
            standardDate = todayStr
            if winner['date'] != standardDate:
                observanceNote = f"Exception: {localizedPaksha} tithi {requiredTithi} is Kshaya (no sunrise). Observance shifts to {winner['date']} due to {localizedKarmakala} rules."
        elif vriddhi:
            standardDate = todayStr
            if winner['date'] != standardDate:
                observanceNote = f"Exception: {localizedPaksha} tithi {requiredTithi} is Vriddhi (spans two sunrises). Observance shifts to {winner['date']} due to {localizedKarmakala} rules."

        return {
            'festival_name': festivalName,
            'required_tithi': requiredTithi,
            'paksha': paksha,
            'karmakala_type': karmakalaType,
            'tithi_at_karmakala_today': candidates[0]['target_at_karmakala'],
            'tithi_at_karmakala_tomorrow': candidates[1]['target_at_karmakala'],
            'tithi_coverage_seconds_today': candidates[0]['target_window_overlap_seconds'],
            'tithi_coverage_seconds_tomorrow': candidates[1]['target_window_overlap_seconds'],
            'tithi_at_sunrise_today': tithiAtSunriseToday,
            'tithi_at_sunrise_tomorrow': tithiAtSunriseTomorrow,
            'is_tithi_vriddhi': vriddhi,
            'is_tithi_kshaya': kshaya,
            'target_tithi_start_jd': targetInterval['start_jd'],
            'target_tithi_end_jd': targetInterval['end_jd'],
            'standard_date': standardDate,
            'observance_date': winner['date'],
            'observance_note': observanceNote,
            'decision': {
                'strict_karmakala': strictKarmakala,
                'require_karmakala_match': rule.get('require_karmakala_match'),
                'vriddhi_preference': vriddhiPreference,
                'kshaya_preference': kshayaPreference,
                'preferred_nakshatra': rule.get('nakshatra'),
                'winning_reason': winner['reason'],
                'winning_score': winner['score'],
                'winning_window_overlap_seconds': winner['target_window_overlap_seconds'],
                'winning_window_coverage_ratio': winner['target_window_coverage_ratio'],
                'bhadra_decision': winner['bhadra_decision'],
                'rule_rejection_reason': winner['rule_rejection_reason'],
            }
        }

    def resolveNakshatraBasedFestival(
        self, festivalName: str, rule: Dict[str, Any], date: datetime.date,
        today: Dict[str, Any], tomorrow: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        return self.resolveNakshatraFestival(festivalName, rule, date, today, tomorrow)

    def resolveNakshatraFestival(
        self, festivalName: str, rule: Dict[str, Any], date: datetime.date,
        today: Dict[str, Any], tomorrow: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        ctxToday = today.get('Resolution_Context', {})
        ctxTomorrow = tomorrow.get('Resolution_Context', {})
        if not ctxToday or not ctxTomorrow:
            return None

        requiredNakshatra = str(rule.get('nakshatra', ''))
        if not requiredNakshatra:
            return None

        requiredNakshatraNumber = self.resolveNakshatraNumber(requiredNakshatra)
        karmakalaType = str(rule.get('karmakala_type', 'sunrise'))
        todayNakshatraNumber = self.resolveSnapshotNakshatraNumber(today.get('Nakshatra', {}))
        tomorrowNakshatraNumber = self.resolveSnapshotNakshatraNumber(tomorrow.get('Nakshatra', {}))
        todayNakshatraWindow = self.nakshatraWindowOverlapSeconds(today, requiredNakshatra, karmakalaType)
        tomorrowNakshatraWindow = self.nakshatraWindowOverlapSeconds(tomorrow, requiredNakshatra, karmakalaType)
        requireNakshatraWindow = bool(rule.get('require_nakshatra_window', False))

        if requiredNakshatraNumber is not None and todayNakshatraNumber is not None and tomorrowNakshatraNumber is not None:
            nakshatraTodayMatch = todayNakshatraNumber == requiredNakshatraNumber
            nakshatraTomorrowMatch = tomorrowNakshatraNumber == requiredNakshatraNumber
        else:
            nakshatraToday = str(today.get('Nakshatra', {}).get('name', ''))
            nakshatraTomorrow = str(tomorrow.get('Nakshatra', {}).get('name', ''))
            nakshatraTodayMatch = (requiredNakshatra.lower() == nakshatraToday.lower())
            nakshatraTomorrowMatch = (requiredNakshatra.lower() == nakshatraTomorrow.lower())

        if requireNakshatraWindow:
            nakshatraTodayMatch = todayNakshatraWindow > 0.0
            nakshatraTomorrowMatch = tomorrowNakshatraWindow > 0.0
        else:
            nakshatraTodayMatch = nakshatraTodayMatch or todayNakshatraWindow > 0.0
            nakshatraTomorrowMatch = nakshatraTomorrowMatch or tomorrowNakshatraWindow > 0.0

        if not nakshatraTodayMatch and not nakshatraTomorrowMatch:
            return None

        # Check month constraint
        allowedMonths = list(rule.get('allowed_months_amanta', []))
        if allowedMonths:
            calendarToday = today.get('Hindu_Calendar', {})
            calendarTomorrow = tomorrow.get('Hindu_Calendar', {})
            monthToday = str(calendarToday.get('Month_Amanta_En', calendarToday.get('Month_Amanta', '')))
            monthTomorrow = str(calendarTomorrow.get('Month_Amanta_En', calendarTomorrow.get('Month_Amanta', '')))
            
            monthTodayNorm = self.normalizeMonthName(monthToday)
            monthTomorrowNorm = self.normalizeMonthName(monthTomorrow)
            allowedMonthsNorm = [self.normalizeMonthName(m) for m in allowedMonths]
            
            monthTodayMatch = monthTodayNorm in allowedMonthsNorm
            monthTomorrowMatch = monthTomorrowNorm in allowedMonthsNorm

            if nakshatraTodayMatch and not monthTodayMatch:
                nakshatraTodayMatch = False
            if nakshatraTomorrowMatch and not monthTomorrowMatch:
                nakshatraTomorrowMatch = False

            if not nakshatraTodayMatch and not nakshatraTomorrowMatch:
                return None

        allowedSunSigns = [int(rule['sun_sign'])] if 'sun_sign' in rule else [int(s) for s in rule.get('allowed_sun_signs', [])]
        if allowedSunSigns:
            sunSignToday = today.get('Sun_Sign_Index')
            sunSignTomorrow = tomorrow.get('Sun_Sign_Index')
            sunTodayMatch = sunSignToday is not None and int(sunSignToday) in allowedSunSigns
            sunTomorrowMatch = sunSignTomorrow is not None and int(sunSignTomorrow) in allowedSunSigns

            if nakshatraTodayMatch and not sunTodayMatch:
                nakshatraTodayMatch = False
            if nakshatraTomorrowMatch and not sunTomorrowMatch:
                nakshatraTomorrowMatch = False

            if not nakshatraTodayMatch and not nakshatraTomorrowMatch:
                return None

        requiresPurnima = bool(rule.get('requires_purnima', False))
        if requiresPurnima:
            tithiToday = today.get('Tithi', {})
            tithiTomorrow = tomorrow.get('Tithi', {})
            pakshaToday = str(tithiToday.get('paksha', ''))
            tithiIndexToday = int(tithiToday.get('index', 0))
            pakshaTomorrow = str(tithiTomorrow.get('paksha', ''))
            tithiIndexTomorrow = int(tithiTomorrow.get('index', 0))

            isPurnimaToday = (pakshaToday == 'Shukla' and tithiIndexToday == 15)
            isPurnimaTomorrow = (pakshaTomorrow == 'Shukla' and tithiIndexTomorrow == 15)

            if nakshatraTodayMatch and isPurnimaToday:
                return self.buildNakshatraResult(festivalName, rule, date, karmakalaType, requiredNakshatra, 'nakshatra_and_purnima_match', todayNakshatraWindow)
            if nakshatraTomorrowMatch and isPurnimaTomorrow:
                return self.buildNakshatraResult(festivalName, rule, date + datetime.timedelta(days=1), karmakalaType, requiredNakshatra, 'nakshatra_and_purnima_match', tomorrowNakshatraWindow)
            return None

        if nakshatraTodayMatch:
            return self.buildNakshatraResult(
                festivalName, rule, date, karmakalaType, requiredNakshatra,
                'nakshatra_overlaps_karmakala_window' if todayNakshatraWindow > 0.0 else 'nakshatra_match',
                todayNakshatraWindow
            )
        return self.buildNakshatraResult(
            festivalName, rule, date + datetime.timedelta(days=1), karmakalaType, requiredNakshatra,
            'nakshatra_overlaps_karmakala_window' if tomorrowNakshatraWindow > 0.0 else 'nakshatra_match',
            tomorrowNakshatraWindow
        )

    def buildNakshatraResult(
        self, festivalName: str, rule: Dict[str, Any], observanceDate: datetime.date,
        karmakalaType: str, nakshatraName: str, reason: str, nakshatraWindowOverlapSeconds: float = 0.0
    ) -> Dict[str, Any]:
        return {
            'festival_name': festivalName,
            'required_nakshatra': nakshatraName,
            'karmakala_type': karmakalaType,
            'standard_date': observanceDate.isoformat(),
            'observance_date': observanceDate.isoformat(),
            'observance_note': None,
            'decision': {
                'nakshatra_based': True,
                'nakshatra_name': nakshatraName,
                'winning_reason': reason,
                'winning_nakshatra_window_overlap_seconds': nakshatraWindowOverlapSeconds,
            }
        }

    def nakshatraWindowOverlapSeconds(self, details: Dict[str, Any], requiredNakshatra: str, karmakalaType: str) -> float:
        ctx = details.get('Resolution_Context', {})
        if not ctx:
            return 0.0
        window = self.karmakalaWindowJd(karmakalaType, ctx)
        maxOverlap = 0.0
        for interval in details.get('Nakshatra_Windows', []) or []:
            if not isinstance(interval, dict):
                continue
            name = str(interval.get('name') or interval.get('nakshatra') or '')
            if not name or name.lower() != requiredNakshatra.lower():
                continue
            start = self.extractJd(interval.get('start_jd') if 'start_jd' in interval else (interval.get('start') or {}))
            end = self.extractJd(interval.get('end_jd') if 'end_jd' in interval else (interval.get('end') or {}))
            if start is None or end is None or end <= start:
                continue
            maxOverlap = max(maxOverlap, self.intervalOverlapSeconds({'start_jd': start, 'end_jd': end}, window))
        return maxOverlap

    def deriveTargetInterval(self, targetAbs: int, todayAbs: int, tomorrowAbs: int, ctxToday: Dict[str, Any], ctxTomorrow: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if todayAbs == targetAbs:
            return {
                'start_jd': float(ctxToday.get('tithi_start_jd', 0.0)),
                'end_jd': float(ctxToday.get('tithi_end_jd', 0.0)),
            }
        if tomorrowAbs == targetAbs:
            return {
                'start_jd': float(ctxTomorrow.get('tithi_start_jd', 0.0)),
                'end_jd': float(ctxTomorrow.get('tithi_end_jd', 0.0)),
            }
        
        # Transition e.g., 30 -> 1
        todayPlusOne = (todayAbs % 30) + 1
        if todayPlusOne == targetAbs:
            targetEnd = float(ctxTomorrow.get('prev_tithi_end_jd', ctxTomorrow.get('tithi_start_jd', ctxTomorrow.get('tithi_end_jd', 0.0))))
            return {
                'start_jd': float(ctxToday.get('tithi_end_jd', 0.0)),
                'end_jd': targetEnd,
            }
        return None

    def resolveChandraDarshanaFestival(
        self, festivalName: str, rule: Dict[str, Any], date: datetime.date,
        today: Dict[str, Any], tomorrow: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        todayCandidate = self.buildChandraDarshanaCandidate(date, today, tomorrow, 0, rule)
        if todayCandidate is not None:
            return self.buildChandraDarshanaResult(festivalName, rule, todayCandidate)

        tomorrowCandidate = self.buildChandraDarshanaCandidate(date + datetime.timedelta(days=1), tomorrow, None, 1, rule)
        if tomorrowCandidate is not None:
            return self.buildChandraDarshanaResult(festivalName, rule, tomorrowCandidate)

        return None

    def buildChandraDarshanaCandidate(
        self, date: datetime.date, details: Dict[str, Any], nextDetails: Optional[Dict[str, Any]],
        dayOffset: int, rule: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        visibilityWindow = self.chandraDarshanaVisibilityWindow(details)
        if visibilityWindow is None:
            return None

        moonVisibilitySeconds = max(0.0, (visibilityWindow['end_jd'] - visibilityWindow['start_jd']) * 86400.0)
        visibilityAssessment = self.assessChandraDarshanaVisibility(details, moonVisibilitySeconds, rule)
        if not bool(visibilityAssessment['visible']):
            return None

        for targetTithi in (1, 2):
            targetInterval = self.deriveSnapshotTithiInterval(targetTithi, 'Shukla', details, nextDetails)
            if targetInterval is None:
                continue

            overlapSeconds = self.intervalOverlapSeconds(targetInterval, visibilityWindow)
            ctx = details.get('Resolution_Context', {})
            sunriseJd = float(ctx.get('sunrise_jd', 0.0))
            sunsetJd = float(ctx.get('sunset_jd', 0.0))
            targetAtSunrise = sunriseJd > 0.0 and self.isTargetAtPoint(sunriseJd, targetInterval)
            targetDaylightOverlapSeconds = (
                self.intervalOverlapSeconds(targetInterval, {'start_jd': sunriseJd, 'end_jd': sunsetJd})
                if sunriseJd > 0.0 and sunsetJd > sunriseJd else 0.0
            )

            if overlapSeconds <= 0.0 and targetDaylightOverlapSeconds <= 0.0:
                continue

            return {
                'date': date.isoformat(),
                'day_offset': dayOffset,
                'required_tithi': targetTithi,
                'target_interval': targetInterval,
                'visibility_window': visibilityWindow,
                'target_at_sunrise': targetAtSunrise,
                'target_at_karmakala': overlapSeconds > 0.0,
                'target_window_overlap_seconds': overlapSeconds,
                'target_daylight_overlap_seconds': targetDaylightOverlapSeconds,
                'moon_visibility_seconds': moonVisibilitySeconds,
                'visibility_assessment': visibilityAssessment,
                'reason': (
                    'chandra_darshana_pratipada_visible_after_sunset'
                    if targetTithi == 1 else 'chandra_darshana_dwitiya_visible_after_sunset'
                ),
            }

        return None

    def buildChandraDarshanaResult(self, festivalName: str, rule: Dict[str, Any], winner: Dict[str, Any]) -> Dict[str, Any]:
        targetInterval = winner['target_interval']
        visibilityWindow = winner['visibility_window']
        overlapSeconds = float(winner['target_window_overlap_seconds'])
        daylightOverlapSeconds = float(winner.get('target_daylight_overlap_seconds', 0.0))
        moonVisibilitySeconds = float(winner['moon_visibility_seconds'])
        durationMinutes = moonVisibilitySeconds / 60.0

        return {
            'festival_name': festivalName,
            'required_tithi': int(winner['required_tithi']),
            'paksha': 'Shukla',
            'karmakala_type': str(rule.get('karmakala_type', 'chandra_darshana_visibility')),
            'tithi_at_karmakala_today': winner['day_offset'] == 0 and overlapSeconds > 0.0,
            'tithi_at_karmakala_tomorrow': winner['day_offset'] == 1 and overlapSeconds > 0.0,
            'tithi_coverage_seconds_today': overlapSeconds if winner['day_offset'] == 0 else 0.0,
            'tithi_coverage_seconds_tomorrow': overlapSeconds if winner['day_offset'] == 1 else 0.0,
            'tithi_at_sunrise_today': winner['day_offset'] == 0 and bool(winner['target_at_sunrise']),
            'tithi_at_sunrise_tomorrow': winner['day_offset'] == 1 and bool(winner['target_at_sunrise']),
            'is_tithi_vriddhi': False,
            'is_tithi_kshaya': False,
            'target_tithi_start_jd': float(targetInterval['start_jd']),
            'target_tithi_end_jd': float(targetInterval['end_jd']),
            'standard_date': str(winner['date']),
            'observance_date': str(winner['date']),
            'observance_note': None,
            'decision': {
                'strict_karmakala': True,
                'require_karmakala_match': True,
                'vriddhi_preference': None,
                'kshaya_preference': None,
                'preferred_nakshatra': None,
                'winning_reason': str(winner['reason']),
                'winning_score': 1500 + min(240, int(math.floor(overlapSeconds / 60.0))),
                'winning_window_overlap_seconds': overlapSeconds,
                'winning_window_coverage_ratio': min(1.0, overlapSeconds / moonVisibilitySeconds) if moonVisibilitySeconds > 0.0 else 0.0,
                'target_tithi_daylight_overlap_seconds': daylightOverlapSeconds,
                'moon_visibility_start_jd': float(visibilityWindow['start_jd']),
                'moon_visibility_end_jd': float(visibilityWindow['end_jd']),
                'moon_visibility_seconds': moonVisibilitySeconds,
                'visibility_window': {
                    'start': visibilityWindow.get('start'),
                    'end': visibilityWindow.get('end'),
                    'start_iso': visibilityWindow.get('start_iso'),
                    'end_iso': visibilityWindow.get('end_iso'),
                    'duration_minutes': durationMinutes,
                    'duration_min': format_duration(durationMinutes),
                },
                'visibility_assessment': winner.get('visibility_assessment', {}),
                'bhadra_decision': {
                    'applicable': False,
                    'rejected': False,
                    'preferred': False,
                    'reason': None,
                },
                'rule_rejection_reason': None,
            },
        }

    def chandraDarshanaVisibilityWindow(self, details: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        ctx = details.get('Resolution_Context', {})
        sunsetJd = float(ctx.get('sunset_jd', 0.0))
        nextSunriseJd = float(ctx.get('next_sunrise_jd', 0.0))
        moonsetJd = self.extractJd(details.get('Moonset_JD', details.get('Moonset'))) or self.extractJd(ctx.get('moonset_jd'))

        if sunsetJd <= 0.0 or nextSunriseJd <= sunsetJd or moonsetJd is None or moonsetJd <= sunsetJd:
            return None

        endJd = min(moonsetJd, nextSunriseJd)
        if endJd <= sunsetJd:
            return None

        return {
            'start_jd': sunsetJd,
            'end_jd': endJd,
            'start': ctx.get('sunset_iso'),
            'end': details.get('Moonset_ISO'),
            'start_iso': ctx.get('sunset_iso'),
            'end_iso': details.get('Moonset_ISO'),
        }

    def deriveSnapshotTithiInterval(
        self, targetTithi: int, paksha: str, details: Dict[str, Any], nextDetails: Optional[Dict[str, Any]]
    ) -> Optional[Dict[str, float]]:
        targetAbs = 15 + targetTithi if paksha == 'Krishna' else targetTithi
        ctx = details.get('Resolution_Context', {})
        if not ctx:
            return None

        currentAbs = int(ctx.get('tithi_index_abs', 0))
        if currentAbs == targetAbs:
            return {'start_jd': float(ctx.get('tithi_start_jd', 0.0)), 'end_jd': float(ctx.get('tithi_end_jd', 0.0))}

        nextAbs = (currentAbs % 30) + 1
        if nextAbs != targetAbs:
            return None

        startJd = float(ctx.get('tithi_end_jd', 0.0))
        if startJd <= 0.0:
            return None

        nextCtx = nextDetails.get('Resolution_Context', {}) if isinstance(nextDetails, dict) else {}
        endJd = (
            float(nextCtx.get('tithi_end_jd', 0.0))
            if nextCtx and int(nextCtx.get('tithi_index_abs', 0)) == targetAbs
            else float(ctx.get('next_sunrise_jd', 0.0))
        )
        if endJd <= startJd:
            return None
        return {'start_jd': startJd, 'end_jd': endJd}

    def assessChandraDarshanaVisibility(
        self, details: Dict[str, Any], moonVisibilitySeconds: float, rule: Dict[str, Any]
    ) -> Dict[str, Any]:
        ctx = details.get('Resolution_Context', {})
        elongation = float(ctx.get('moon_sun_elongation_at_sunset_degrees', 0.0))
        illuminationPercent = float(ctx.get('moon_illumination_at_sunset_percent', 0.0))
        lagMinutes = moonVisibilitySeconds / 60.0

        minLagMinutes = float(rule.get('chandra_darshana_visibility_min_lag_minutes', 38.0))
        minElongationDegrees = float(rule.get('chandra_darshana_visibility_min_elongation_degrees', 9.0))
        hardElongationFloorDegrees = float(rule.get('chandra_darshana_visibility_hard_elongation_floor_degrees', 7.0))
        minIlluminationPercent = float(rule.get('chandra_darshana_visibility_min_illumination_percent', 0.8))

        passesHardElongationFloor = elongation >= hardElongationFloorDegrees
        passesLag = lagMinutes >= minLagMinutes
        passesElongation = elongation >= minElongationDegrees
        passesIllumination = illuminationPercent >= minIlluminationPercent

        return {
            'model': 'simplified_modern_crescent_visibility',
            'visible': passesHardElongationFloor and passesLag and (passesElongation or passesIllumination),
            'lag_minutes': lagMinutes,
            'elongation_degrees': elongation,
            'illumination_percent': illuminationPercent,
            'min_lag_minutes': minLagMinutes,
            'min_elongation_degrees': minElongationDegrees,
            'hard_elongation_floor_degrees': hardElongationFloorDegrees,
            'min_illumination_percent': minIlluminationPercent,
            'passes_lag': passesLag,
            'passes_elongation': passesElongation,
            'passes_hard_elongation_floor': passesHardElongationFloor,
            'passes_illumination': passesIllumination,
            'basis': 'modern_astronomical_heuristic_not_classical',
        }

    def buildCandidate(
        self, date: datetime.date, details: Dict[str, Any], targetInterval: Dict[str, Any],
        karmakalaType: str, dayOffset: int, rule: Dict[str, Any]
    ) -> Dict[str, Any]:
        ctx = details.get('Resolution_Context', {})
        karmakalaJd = self.karmakalaJd(karmakalaType, ctx)
        karmakalaWindow = self.karmakalaWindowJd(karmakalaType, ctx)
        sunriseJd = float(ctx.get('sunrise_jd', 0.0))
        nextSunriseJd = float(ctx.get('next_sunrise_jd', 0.0))
        prevTithiEndJd = float(ctx.get('prev_tithi_end_jd', 0.0))
        nakshatraName = str(details.get('Nakshatra', {}).get('name', ''))
        requiredNakshatra = str(rule.get('nakshatra', ''))
        requiredWeekday = rule.get('weekday')

        targetWindowOverlapSeconds = self.intervalOverlapSeconds(targetInterval, karmakalaWindow)
        targetAtSunrise = self.isTargetAtPoint(sunriseJd, targetInterval)
        targetAtKarmakalaPoint = targetAtSunrise if bool(rule.get('require_sunrise_vyapini', False)) else self.isTargetAtPoint(karmakalaJd, targetInterval)
        targetAtKarmakala = targetAtKarmakalaPoint or (targetWindowOverlapSeconds > 0.0 and not bool(rule.get('require_sunrise_vyapini', False)))
        targetDuringObservance = (targetInterval['start_jd'] < nextSunriseJd) and (targetInterval['end_jd'] > sunriseJd)
        forbiddenPrevTithiAt = rule.get('forbid_previous_tithi_at')
        forbiddenPrevTithiJd = self.karmakalaJd(forbiddenPrevTithiAt, ctx) if isinstance(forbiddenPrevTithiAt, str) and forbiddenPrevTithiAt else None
        prevTithiAtForbiddenPoint = isinstance(forbiddenPrevTithiJd, float) and prevTithiEndJd > forbiddenPrevTithiJd

        score = 0
        reason = 'target_during_observance'

        if targetAtKarmakala:
            score += 1000
            reason = 'target_at_karmakala'
            score += min(240, int(math.floor(targetWindowOverlapSeconds / 60.0)))
        elif targetAtSunrise:
            score += 700
            reason = 'target_at_sunrise'
        elif targetDuringObservance:
            score += 300

        if bool(rule.get('prefer_growth_before_score', False)):
            if rule.get('vriddhi_preference') == 'last':
                score += dayOffset * 500
            elif rule.get('vriddhi_preference') == 'first':
                score -= dayOffset * 500

        karmakalaWindowDurationSeconds = max(0.0, (karmakalaWindow['end_jd'] - karmakalaWindow['start_jd']) * 86400.0)
        targetWindowCoverageRatio = min(1.0, targetWindowOverlapSeconds / karmakalaWindowDurationSeconds) if karmakalaWindowDurationSeconds > 0.0 else 0.0
        if bool(rule.get('prefer_full_karmakala_coverage', False)) and targetWindowCoverageRatio >= 0.999:
            score += 300
            reason = 'target_covers_full_karmakala'

        bhadraDecision = self.bhadraDecision(details, karmakalaWindow, rule)
        if bhadraDecision['rejected']:
            score -= 10000
        elif bhadraDecision['preferred']:
            score += 180
            reason = 'bhadra_puchha_or_clear_pradosha'

        # Carbon weekday maps 0 (Mon) -> 6 (Sun). Rule weekday uses 0 (Sun) -> 6 (Sat)
        # Python weekday maps 0 (Mon) -> 6 (Sun). 
        py_weekday = date.weekday()
        carbon_weekday = (py_weekday + 1) % 7 # 0 (Sun) to 6 (Sat)

        if requiredWeekday is not None and int(requiredWeekday) == carbon_weekday:
            score += 150

        preferWeekdays = [int(w) for w in rule.get('prefer_weekdays', [])]
        preferredWeekdayMatches = bool(preferWeekdays) and carbon_weekday in preferWeekdays
        if preferredWeekdayMatches:
            score += 100

        if requiredNakshatra and requiredNakshatra.lower() == nakshatraName.lower():
            score += 125

        ruleRejectionReason = self.ruleRejectionReason(date, details, rule) or (bhadraDecision['reason'] if bhadraDecision['rejected'] else None)
        if ruleRejectionReason is not None:
            score -= 10000

        if prevTithiEndJd > karmakalaJd:
            score -= 50

        return {
            'date': date.isoformat(),
            'day_offset': dayOffset,
            'target_at_karmakala': targetAtKarmakala,
            'target_at_sunrise': targetAtSunrise,
            'target_during_observance': targetDuringObservance,
            'weekday_matches': requiredWeekday is None or int(requiredWeekday) == carbon_weekday,
            'preferred_weekday_matches': preferredWeekdayMatches,
            'nakshatra_matches': requiredNakshatra != '' and requiredNakshatra.lower() == nakshatraName.lower(),
            'prev_tithi_at_karmakala': prevTithiEndJd > karmakalaJd,
            'prev_tithi_at_forbidden_karmakala': prevTithiAtForbiddenPoint,
            'target_window_start_jd': karmakalaWindow['start_jd'],
            'target_window_end_jd': karmakalaWindow['end_jd'],
            'target_interval_start_jd': targetInterval['start_jd'],
            'target_interval_end_jd': targetInterval['end_jd'],
            'target_window_overlap_seconds': targetWindowOverlapSeconds,
            'target_window_duration_seconds': karmakalaWindowDurationSeconds,
            'target_window_coverage_ratio': targetWindowCoverageRatio,
            'bhadra_decision': bhadraDecision,
            'rule_rejected': ruleRejectionReason is not None,
            'rule_rejection_reason': ruleRejectionReason,
            'score': score,
            'reason': reason,
        }

    def isTargetAtPoint(self, jd: float, targetInterval: Dict[str, Any]) -> bool:
        return targetInterval['start_jd'] <= jd < targetInterval['end_jd']

    def karmakalaJd(self, type_str: str, ctx: Dict[str, Any]) -> float:
        window = self.karmakalaWindowJd(type_str, ctx)
        return (window['start_jd'] + window['end_jd']) / 2.0

    def karmakalaWindowJd(self, type_str: str, ctx: Dict[str, Any]) -> Dict[str, float]:
        sunrise = float(ctx.get('sunrise_jd', 0.0))
        sunset = float(ctx.get('sunset_jd', 0.0))
        nextSunrise = float(ctx.get('next_sunrise_jd', 0.0))
        dayDuration = sunset - sunrise
        nightDuration = nextSunrise - sunset
        ghati = 24.0 / 1440.0

        if type_str == 'arunodaya':
            return {'start_jd': sunrise - (4.0 * ghati), 'end_jd': sunrise}
        if type_str == 'pratah_kal':
            return {'start_jd': sunrise, 'end_jd': sunrise + (dayDuration / 5.0)}
        if type_str == 'sangava':
            return {'start_jd': sunrise + (dayDuration / 5.0), 'end_jd': sunrise + (dayDuration * 2.0 / 5.0)}
        if type_str == 'madhyahna':
            return {'start_jd': sunrise + (dayDuration * 2.0 / 5.0), 'end_jd': sunrise + (dayDuration * 3.0 / 5.0)}
        if type_str == 'abhijit':
            return {'start_jd': sunrise + (dayDuration * 7.0 / 15.0), 'end_jd': sunrise + (dayDuration * 8.0 / 15.0)}
        if type_str == 'aparahna':
            return {'start_jd': sunrise + (dayDuration * 3.0 / 5.0), 'end_jd': sunrise + (dayDuration * 4.0 / 5.0)}
        if type_str == 'vijaya_kaal':
            return {'start_jd': sunrise + (dayDuration * 4.0 / 5.0), 'end_jd': sunset + (nightDuration / 10.0)}
        if type_str in ('sayankala', 'sunset'):
            return {'start_jd': sunset, 'end_jd': sunset + (nightDuration / 5.0)}
        if type_str == 'nishitha':
            return {'start_jd': sunset + (nightDuration / 2.0) - ghati, 'end_jd': sunset + (nightDuration / 2.0) + ghati}
        if type_str == 'pradosha':
            return {'start_jd': sunset, 'end_jd': sunset + (6.0 * ghati)}
        return {'start_jd': sunrise, 'end_jd': sunrise + min(dayDuration / 5.0, 1.0 / 24.0)}

    def intervalOverlapSeconds(self, targetInterval: Dict[str, float], window: Dict[str, float]) -> float:
        start = max(float(targetInterval['start_jd']), float(window['start_jd']))
        end = min(float(targetInterval['end_jd']), float(window['end_jd']))
        return max(0.0, (end - start) * 86400.0)

    def compareGrowthPreference(
        self, left: Dict[str, Any], right: Dict[str, Any],
        vriddhi: bool, kshaya: bool, vriddhiPreference: str, kshayaPreference: str
    ) -> int:
        if vriddhi:
            if vriddhiPreference == 'last':
                return -1 if right['day_offset'] > left['day_offset'] else (1 if right['day_offset'] < left['day_offset'] else 0)
            return -1 if left['day_offset'] < right['day_offset'] else (1 if left['day_offset'] > right['day_offset'] else 0)
        if kshaya:
            if kshayaPreference == 'last':
                return -1 if right['day_offset'] > left['day_offset'] else (1 if right['day_offset'] < left['day_offset'] else 0)
            return -1 if left['day_offset'] < right['day_offset'] else (1 if left['day_offset'] > right['day_offset'] else 0)
        return 0

    def resolveSpecialFestivalCandidate(
        self, rule: Dict[str, Any], candidates: List[Dict[str, Any]],
        today: Dict[str, Any], targetInterval: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        if bool(rule.get('holika_lunar_eclipse_exception', False)):
            return self.resolveHolikaLunarEclipseException(candidates, today)
        if bool(rule.get('janmashtami_truth_table', False)):
            return self.resolveJanmashtamiTruthTable(candidates, today, targetInterval)
        if bool(rule.get('vijayadashami_truth_table', False)):
            return self.resolveVijayadashamiTruthTable(candidates)
        if bool(rule.get('govatsa_truth_table', False)):
            return self.resolveGovatsaTruthTable(candidates)
        if bool(rule.get('mahashivaratri_truth_table', False)):
            return self.resolveMahashivaratriTruthTable(candidates)
        if bool(rule.get('ashtami_viddha_rejection', False)):
            return self.resolveRamNavamiTruthTable(candidates, today, targetInterval)
        return None

    def usesExclusiveTruthTable(self, rule: Dict[str, Any]) -> bool:
        return any(bool(rule.get(flag, False)) for flag in (
            'janmashtami_truth_table',
            'vijayadashami_truth_table',
            'govatsa_truth_table',
            'mahashivaratri_truth_table',
            'ashtami_viddha_rejection',
        ))

    def resolveHolikaLunarEclipseException(self, candidates: List[Dict[str, Any]], today: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if not self.lunarEclipseOnDay(today):
            return None
        if candidates[1]['target_at_karmakala'] and not candidates[1]['rule_rejected']:
            return self.markSpecialWinner(candidates[1], 'holika_lunar_eclipse_shift_to_second_pradosha')
        if candidates[0]['target_during_observance'] and not candidates[0]['rule_rejected']:
            return self.markSpecialWinner(candidates[0], 'holika_lunar_eclipse_perform_on_first_night')
        return None

    def resolveJanmashtamiTruthTable(
        self, candidates: List[Dict[str, Any]], today: Dict[str, Any], targetInterval: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        day1, day2 = candidates[0], candidates[1]
        if day1['target_at_karmakala'] and day1['nakshatra_matches'] and day1['preferred_weekday_matches']:
            return self.markSpecialWinner(day1, 'janmashtami_jayanti_yoga_day1')
        if day2['target_at_karmakala'] and day2['nakshatra_matches'] and day2['preferred_weekday_matches']:
            return self.markSpecialWinner(day2, 'janmashtami_jayanti_yoga_day2')
        if self.previousTithiActiveAtPoint(today, targetInterval, 'sunset'):
            return self.markSpecialWinner(day2, 'janmashtami_saptami_viddha_choose_day2')
        if day1['nakshatra_matches'] and not day2['nakshatra_matches']:
            return self.markSpecialWinner(day1, 'janmashtami_shuddha_rohini_day1')
        if not day1['nakshatra_matches'] and day2['nakshatra_matches']:
            return self.markSpecialWinner(day2, 'janmashtami_shuddha_rohini_day2')
        if day1['nakshatra_matches']:
            return self.markSpecialWinner(day2, 'janmashtami_rohini_both_days_choose_day2')
        if day1['target_at_karmakala'] and not day2['target_at_karmakala']:
            return self.markSpecialWinner(day1, 'janmashtami_nishitha_only_day1')
        if day2['target_during_observance']:
            return self.markSpecialWinner(day2, 'janmashtami_nishitha_day2_or_both' if day2['target_at_karmakala'] else 'janmashtami_no_rohini_default_day2')
        return self.markSpecialWinner(day1, 'janmashtami_no_rohini_fallback_day1') if day1['target_during_observance'] else None

    def resolveVijayadashamiTruthTable(self, candidates: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        day1, day2 = candidates[0], candidates[1]
        if day1['target_at_karmakala'] and not day2['target_at_karmakala']:
            return self.markSpecialWinner(day1, 'vijayadashami_vijaya_kaal_only_day1')
        if not day1['target_at_karmakala'] and day2['target_at_karmakala']:
            return self.markSpecialWinner(day2, 'vijayadashami_vijaya_kaal_only_day2')
        if day1['target_at_karmakala']:
            if day1['nakshatra_matches']:
                return self.markSpecialWinner(day1, 'vijayadashami_both_vijaya_kaal_shravana_day1')
            if day2['nakshatra_matches']:
                return self.markSpecialWinner(day2, 'vijayadashami_both_vijaya_kaal_shravana_day2')
            return self.markSpecialWinner(day1, 'vijayadashami_both_vijaya_kaal_table_day1')
        if day1['target_during_observance'] and day1['target_interval_end_jd'] <= day1['target_window_start_jd']:
            return None
        if day1['target_during_observance'] and day1['nakshatra_matches']:
            return self.markSpecialWinner(day1, 'vijayadashami_kshaya_shravana_day1')
        if day2['target_during_observance'] and day2['nakshatra_matches']:
            return self.markSpecialWinner(day2, 'vijayadashami_kshaya_shravana_day2')
        if day2['target_during_observance']:
            return self.markSpecialWinner(day2, 'vijayadashami_kshaya_default_day2')
        return self.markSpecialWinner(day1, 'vijayadashami_kshaya_fallback_day1') if day1['target_during_observance'] else None

    def resolveGovatsaTruthTable(self, candidates: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        day1, day2 = candidates[0], candidates[1]
        if day1['target_at_karmakala'] and not day2['target_at_karmakala']:
            return self.markSpecialWinner(day1, 'govatsa_pradosha_only_day1')
        if not day1['target_at_karmakala'] and day2['target_at_karmakala']:
            return self.markSpecialWinner(day2, 'govatsa_pradosha_only_day2')
        if day1['target_at_karmakala']:
            return self.markSpecialWinner(day2, 'govatsa_equal_pradosha_choose_day2')
        return None

    def resolveMahashivaratriTruthTable(self, candidates: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        day1, day2 = candidates[0], candidates[1]
        day1Full = day1['target_window_coverage_ratio'] >= 0.999
        day2Full = day2['target_window_coverage_ratio'] >= 0.999
        if day1Full and not day2Full:
            return self.markSpecialWinner(day1, 'mahashivaratri_day1_full_over_day2_partial')
        if not day1Full and day2Full:
            return self.markSpecialWinner(day2, 'mahashivaratri_day2_full_over_day1_partial')
        if day1Full:
            return self.markSpecialWinner(day2, 'mahashivaratri_both_full_nishitha_choose_day2')
        if day1['target_window_overlap_seconds'] > day2['target_window_overlap_seconds'] and day1['target_window_overlap_seconds'] > 0:
            return self.markSpecialWinner(day1, 'mahashivaratri_day1_longer_overlap')
        if day2['target_window_overlap_seconds'] > day1['target_window_overlap_seconds'] and day2['target_window_overlap_seconds'] > 0:
            return self.markSpecialWinner(day2, 'mahashivaratri_day2_longer_overlap')
        if day1['target_at_karmakala'] and not day2['target_at_karmakala']:
            return self.markSpecialWinner(day1, 'mahashivaratri_nishitha_only_day1')
        if not day1['target_at_karmakala'] and day2['target_at_karmakala']:
            return self.markSpecialWinner(day2, 'mahashivaratri_nishitha_only_day2')
        return None

    def resolveRamNavamiTruthTable(
        self, candidates: List[Dict[str, Any]], today: Dict[str, Any], targetInterval: Dict[str, Any]
    ) -> Dict[str, Any]:
        day1, day2 = candidates[0], candidates[1]
        day1Vyapti = day1['target_window_overlap_seconds'] > 0
        day2Vyapti = day2['target_window_overlap_seconds'] > 0

        if day1Vyapti and day2Vyapti:
            if self.previousTithiActiveAtPoint(today, targetInterval, 'sunrise'):
                return self.markSpecialWinner(day2, 'ram_navami_vriddhi_ashtami_viddha_reject_day1')
            return self.markSpecialWinner(day1, 'ram_navami_vriddhi_choose_day1')

        if not day1Vyapti and not day2Vyapti:
            return self.markSpecialWinner(day1, 'ram_navami_kshaya_choose_combined_day')

        return self.markSpecialWinner(day1, 'ram_navami_shuddha_day1') if day1Vyapti else self.markSpecialWinner(day2, 'ram_navami_shuddha_day2')

    def markSpecialWinner(self, candidate: Dict[str, Any], reason: str) -> Dict[str, Any]:
        winner = dict(candidate)
        winner['reason'] = reason
        winner['score'] = max(int(winner.get('score', 0)), 20000)
        return winner

    def previousTithiActiveAtPoint(self, details: Dict[str, Any], targetInterval: Dict[str, Any], pointType: str) -> bool:
        ctx = details.get('Resolution_Context', {})
        if not ctx:
            return False
        pointJd = self.karmakalaPointJd(pointType, ctx)
        return float(targetInterval['start_jd']) > pointJd

    def karmakalaPointJd(self, type_str: str, ctx: Dict[str, Any]) -> float:
        if type_str == 'sunrise':
            return float(ctx.get('sunrise_jd', 0.0))
        if type_str == 'sunset':
            return float(ctx.get('sunset_jd', 0.0))
        return self.karmakalaJd(type_str, ctx)

    def ruleRejectionReason(self, date: datetime.date, details: Dict[str, Any], rule: Dict[str, Any]) -> Optional[str]:
        reject = rule.get('reject_weekday_nakshatra') or {}
        if isinstance(reject, dict) and reject:
            weekday = reject.get('weekday')
            nakshatra = str(reject.get('nakshatra', ''))
            current = str(details.get('Nakshatra', {}).get('name', ''))
            if weekday is not None and int(weekday) == ((date.weekday() + 1) % 7) and nakshatra.lower() == current.lower():
                return 'rejected_by_weekday_nakshatra_exception'

        if bool(rule.get('chandradarshan_nishedh', False)) and str(rule.get('chandradarshan_nishedh_mode', 'strict')) == 'strict':
            if self.moonVisibleAfterSunset(details):
                return 'rejected_by_chandradarshan_nishedh'
        return None

    def bhadraDecision(self, details: Dict[str, Any], karmakalaWindow: Dict[str, float], rule: Dict[str, Any]) -> Dict[str, Any]:
        if not bool(rule.get('avoid_bhadra_mukha', False)):
            return {'applicable': False, 'rejected': False, 'preferred': False, 'reason': None}
        bhadraPeriods = [p for p in details.get('Bhadra', []) if isinstance(p, dict)]
        if not bhadraPeriods:
            return {'applicable': True, 'rejected': False, 'preferred': True, 'reason': 'no_bhadra_in_window'}
        puchhaOverlap = False
        for period in bhadraPeriods:
            parts = period.get('parts') or {}
            for blocked in ('mukha', 'madhya'):
                if self.bhadraPartOverlapsWindow(parts.get(blocked) or {}, period, karmakalaWindow):
                    return {'applicable': True, 'rejected': True, 'preferred': False, 'reason': 'rejected_by_bhadra_' + blocked}
            if self.bhadraPartOverlapsWindow(parts.get('puchha') or {}, period, karmakalaWindow):
                puchhaOverlap = True
        return {
            'applicable': True,
            'rejected': False,
            'preferred': puchhaOverlap or bool(rule.get('prefer_bhadra_puchha', False)),
            'reason': 'preferred_bhadra_puchha' if puchhaOverlap else (
                'no_bhadra_in_window' if bool(rule.get('prefer_bhadra_puchha', False)) else 'bhadra_clear_for_karmakala'
            ),
        }

    def bhadraPartOverlapsWindow(self, part: Dict[str, Any], period: Dict[str, Any], karmakalaWindow: Dict[str, float]) -> bool:
        periodStart = float(period.get('start_jd', 0.0))
        partStart = self.extractBhadraPartBoundary(part.get('start_jd'), part.get('start_time'), periodStart)
        partEnd = self.extractBhadraPartBoundary(part.get('end_jd'), part.get('end_time'), periodStart)
        if partStart is None or partEnd is None or partEnd <= partStart:
            return False
        return min(partEnd, karmakalaWindow['end_jd']) > max(partStart, karmakalaWindow['start_jd'])

    def extractBhadraPartBoundary(self, jd: Any, relativeTime: Any, periodStartJd: float) -> Optional[float]:
        if isinstance(jd, (int, float)):
            return float(jd)
        seconds = self.bhadraRelativeSeconds(relativeTime)
        if seconds is None:
            return None
        return periodStartJd + seconds / 86400.0

    def bhadraRelativeSeconds(self, relativeTime: Any) -> Optional[float]:
        if not isinstance(relativeTime, str) or not re.match(r'^-?\d{2}:\d{2}:\d{2}$', relativeTime):
            return None
        sign = -1.0 if relativeTime.startswith('-') else 1.0
        h, m, s = [int(x) for x in relativeTime.lstrip('-').split(':')]
        return sign * ((h * 3600) + (m * 60) + s)

    def moonVisibleAfterSunset(self, details: Dict[str, Any]) -> bool:
        ctx = details.get('Resolution_Context', {})
        sunsetJd = float(ctx.get('sunset_jd', 0.0))
        nextSunriseJd = float(ctx.get('next_sunrise_jd', 0.0))
        if sunsetJd <= 0.0 or nextSunriseJd <= sunsetJd:
            return False
        moonriseJd = self.extractJd(details.get('Moonrise_JD', details.get('Moonrise')))
        moonsetJd = self.extractJd(details.get('Moonset_JD', details.get('Moonset')))
        if moonriseJd is None:
            return False
        return moonriseJd < nextSunriseJd and (moonsetJd is None or moonsetJd > sunsetJd)

    def lunarEclipseOnDay(self, details: Dict[str, Any]) -> bool:
        if bool(details.get('Lunar_Eclipse', details.get('lunar_eclipse', False))):
            return True
        for key in ('Eclipse', 'Eclipses', 'eclipse', 'eclipses'):
            for event in list(details.get(key, []) or []):
                if not isinstance(event, dict):
                    continue
                typ = str(event.get('type', event.get('grahan_type', event.get('eclipse_type', '')))).lower()
                visible = bool(event.get('visible', event.get('meets_ritual_minimum', event.get('sutak', True))))
                if 'lunar' in typ and visible:
                    return True
        return False

    def extractJd(self, value: Any) -> Optional[float]:
        if isinstance(value, dict):
            value = value.get('jd')
        if isinstance(value, (int, float)):
            return float(value)
        return None

    def normalizeMonthName(self, month: str) -> str:
        month = month.strip()
        if not month:
            return ''
        
        # Strip parenthetical suffixes
        import re
        month = re.sub(r'\s*\(.*?\)\s*', '', month)

        # Transliteration replacements
        trans = {
            'Ā': 'A', 'ā': 'a', 'Ī': 'I', 'ī': 'i', 'Ū': 'U', 'ū': 'u',
            'Ṛ': 'Ri', 'ṛ': 'ri', 'Ṝ': 'Ri', 'ṝ': 'ri', 'Ḷ': 'Li', 'ḷ': 'li',
            'Ḍ': 'D', 'ḍ': 'd', 'Ṭ': 'T', 'ṭ': 't', 'Ṅ': 'N', 'ṅ': 'n',
            'Ñ': 'N', 'ñ': 'n', 'Ṇ': 'N', 'ṇ': 'n', 'Ś': 'Sh', 'ś': 'sh',
            'Ṣ': 'Sh', 'ṣ': 'sh', 'Ḥ': 'H', 'ḥ': 'h', 'ṁ': 'm', 'ṃ': 'm'
        }
        res = []
        for char in month:
            res.append(trans.get(char, char))
        transliterated = "".join(res)
        ascii_only = re.sub(r'[^A-Za-z]', '', transliterated)
        return ascii_only.lower()

    def resolveNakshatraNumber(self, label: str) -> Optional[int]:
        labelNorm = self.normalizeLabel(label)
        if not labelNorm:
            return None
        for name, number in self.NAKSHATRA_NUMBERS.items():
            if self.normalizeLabel(name) == labelNorm:
                return number
        # We don't support multi-locale translations here because localization is not required.
        # But we check simple matching.
        for case in Nakshatra:
            if self.normalizeLabel(case.name) == labelNorm:
                return case.value + 1
        return None

    def resolveSnapshotNakshatraNumber(self, nakshatra: Dict[str, Any]) -> Optional[int]:
        explicitNumber = int(nakshatra.get('number', 0))
        if 1 <= explicitNumber <= 27:
            return explicitNumber

        explicitIndex = int(nakshatra.get('index', -1))
        if 0 <= explicitIndex <= 26:
            return explicitIndex + 1

        name = str(nakshatra.get('name', ''))
        return self.resolveNakshatraNumber(name)

    def normalizeLabel(self, label: str) -> str:
        label = label.strip()
        if not label:
            return ''
        import re
        label = re.sub(r'\s*\(.*?\)\s*', '', label)
        label = label.lower()
        # Keep letters across scripts and remove symbols
        # \p{L} is not supported directly in Python re unless regex is installed,
        # but we can filter by alphabetical/isalnum characters.
        res = [c for c in label if c.isalpha()]
        return "".join(res)

    def localizedPaksha(self, paksha: str) -> str:
        if str(paksha).lower() == 'krishna':
            return 'Dark Half (waning)'
        if str(paksha).lower() == 'shukla':
            return 'Bright Half (waxing)'
        return str(paksha)

    def localizedKarmakala(self, karmakalaType: str) -> str:
        return {
            'madhyahna': 'noon',
            'aparahna': 'afternoon',
            'pradosha': 'pradosha',
            'nishitha': 'nishitha',
            'sunset': 'sunset',
            'vijaya_kaal': 'Vijaya Kaal',
        }.get(str(karmakalaType), str(karmakalaType))

    def annotateMonthAnomalies(self, dateToDetails: Dict[str, Any]) -> Dict[str, Any]:
        dates = sorted(dateToDetails.keys())
        monthStartDates = []
        for d_str in dates:
            details = dateToDetails[d_str]
            tithi = details.get('Tithi', {})
            idx = int(tithi.get('index', 0))
            paksha = str(tithi.get('paksha', ''))
            if idx == 1 and paksha == 'Shukla':
                month = str(details.get('Hindu_Calendar', {}).get('Month_Amanta', ''))
                if month:
                    monthStartDates.append({'date': d_str, 'month': month})

        tagsByDate = {}
        monthOrder = ['Chaitra', 'Vaishakha', 'Jyeshtha', 'Ashadha', 'Shravana', 'Bhadrapada', 'Ashvina', 'Kartika', 'Margashirsha', 'Pausha', 'Magha', 'Phalguna']
        monthIndex = {m: i for i, m in enumerate(monthOrder)}
        counter = len(monthStartDates)

        for i in range(1, counter):
            prev = monthStartDates[i - 1]
            cur = monthStartDates[i]
            prevIdx = monthIndex.get(prev['month'])
            curIdx = monthIndex.get(cur['month'])
            if prevIdx is None or curIdx is None:
                continue

            if prev['month'] == cur['month']:
                tagsByDate[cur['date']] = {'month_status': 'Adhik Maas', 'month_name': cur['month']}
                continue

            expected = (prevIdx + 1) % 12
            if curIdx != expected:
                missing = monthOrder[expected]
                tagsByDate[cur['date']] = {'month_status': 'Kshaya Maas Transition', 'missing_month': missing}

        return tagsByDate
