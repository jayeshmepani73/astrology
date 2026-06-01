import datetime
import math
from typing import Dict, Any, List, Optional, Tuple, Callable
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
        forceEkadashiKshayaNextDay = kshaya and kshayaPreference == 'last'

        if forceEkadashiKshayaNextDay:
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
                if atKarmakala:
                    filtered = atKarmakala

            matchingWeekday = [c for c in filtered if c['weekday_matches']]
            if matchingWeekday:
                filtered = matchingWeekday
            elif requiredWeekday is not None:
                return None

            if preferNakshatra:
                matchingNakshatra = [c for c in filtered if c['nakshatra_matches']]
                if matchingNakshatra:
                    filtered = matchingNakshatra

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
                'vriddhi_preference': vriddhiPreference,
                'kshaya_preference': kshayaPreference,
                'preferred_nakshatra': rule.get('nakshatra'),
                'winning_reason': winner['reason'],
                'winning_score': winner['score'],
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

        if requiredNakshatraNumber is not None and todayNakshatraNumber is not None and tomorrowNakshatraNumber is not None:
            nakshatraTodayMatch = todayNakshatraNumber == requiredNakshatraNumber
            nakshatraTomorrowMatch = tomorrowNakshatraNumber == requiredNakshatraNumber
        else:
            nakshatraToday = str(today.get('Nakshatra', {}).get('name', ''))
            nakshatraTomorrow = str(tomorrow.get('Nakshatra', {}).get('name', ''))
            nakshatraTodayMatch = (requiredNakshatra.lower() == nakshatraToday.lower())
            nakshatraTomorrowMatch = (requiredNakshatra.lower() == nakshatraTomorrow.lower())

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
                return self.buildNakshatraResult(festivalName, rule, date, karmakalaType, requiredNakshatra, 'nakshatra_and_purnima_match')
            if nakshatraTomorrowMatch and isPurnimaTomorrow:
                return self.buildNakshatraResult(festivalName, rule, date + datetime.timedelta(days=1), karmakalaType, requiredNakshatra, 'nakshatra_and_purnima_match')
            return None

        if nakshatraTodayMatch:
            return self.buildNakshatraResult(festivalName, rule, date, karmakalaType, requiredNakshatra, 'nakshatra_match')
        return self.buildNakshatraResult(festivalName, rule, date + datetime.timedelta(days=1), karmakalaType, requiredNakshatra, 'nakshatra_match')

    def buildNakshatraResult(
        self, festivalName: str, rule: Dict[str, Any], observanceDate: datetime.date,
        karmakalaType: str, nakshatraName: str, reason: str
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
            }
        }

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

    def buildCandidate(
        self, date: datetime.date, details: Dict[str, Any], targetInterval: Dict[str, Any],
        karmakalaType: str, dayOffset: int, rule: Dict[str, Any]
    ) -> Dict[str, Any]:
        ctx = details.get('Resolution_Context', {})
        karmakalaJd = self.karmakalaJd(karmakalaType, ctx)
        sunriseJd = float(ctx.get('sunrise_jd', 0.0))
        nextSunriseJd = float(ctx.get('next_sunrise_jd', 0.0))
        prevTithiEndJd = float(ctx.get('prev_tithi_end_jd', 0.0))
        nakshatraName = str(details.get('Nakshatra', {}).get('name', ''))
        requiredNakshatra = str(rule.get('nakshatra', ''))
        requiredWeekday = rule.get('weekday')

        targetAtKarmakala = self.isTargetAtPoint(karmakalaJd, targetInterval)
        targetAtSunrise = self.isTargetAtPoint(sunriseJd, targetInterval)
        targetDuringObservance = (targetInterval['start_jd'] < nextSunriseJd) and (targetInterval['end_jd'] > sunriseJd)

        score = 0
        reason = 'target_during_observance'

        if targetAtKarmakala:
            score += 1000
            reason = 'target_at_karmakala'
        elif targetAtSunrise:
            score += 700
            reason = 'target_at_sunrise'
        elif targetDuringObservance:
            score += 300

        # Carbon weekday maps 0 (Mon) -> 6 (Sun). Rule weekday uses 0 (Sun) -> 6 (Sat)
        # Python weekday maps 0 (Mon) -> 6 (Sun). 
        py_weekday = date.weekday()
        carbon_weekday = (py_weekday + 1) % 7 # 0 (Sun) to 6 (Sat)

        if requiredWeekday is not None and int(requiredWeekday) == carbon_weekday:
            score += 150

        if requiredNakshatra and requiredNakshatra.lower() == nakshatraName.lower():
            score += 125

        if prevTithiEndJd > karmakalaJd:
            score -= 50

        return {
            'date': date.isoformat(),
            'day_offset': dayOffset,
            'target_at_karmakala': targetAtKarmakala,
            'target_at_sunrise': targetAtSunrise,
            'target_during_observance': targetDuringObservance,
            'weekday_matches': requiredWeekday is None or int(requiredWeekday) == carbon_weekday,
            'nakshatra_matches': requiredNakshatra != '' and requiredNakshatra.lower() == nakshatraName.lower(),
            'prev_tithi_at_karmakala': prevTithiEndJd > karmakalaJd,
            'score': score,
            'reason': reason,
        }

    def isTargetAtPoint(self, jd: float, targetInterval: Dict[str, Any]) -> bool:
        return targetInterval['start_jd'] <= jd < targetInterval['end_jd']

    def karmakalaJd(self, type_str: str, ctx: Dict[str, Any]) -> float:
        sunrise = float(ctx.get('sunrise_jd', 0.0))
        sunset = float(ctx.get('sunset_jd', 0.0))
        nextSunrise = float(ctx.get('next_sunrise_jd', 0.0))
        dayDuration = sunset - sunrise

        if type_str == 'madhyahna':
            return sunrise + (dayDuration / 2.0)
        elif type_str == 'aparahna':
            return sunrise + (dayDuration * 3.0 / 4.0)
        elif type_str == 'nishitha':
            return sunset + ((nextSunrise - sunset) / 2.0)
        elif type_str == 'pradosha':
            return sunset + (3.0 / 24.0)
        else: # sunrise / default
            return sunrise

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
            return 'Krishna Paksha (waning)'
        if str(paksha).lower() == 'shukla':
            return 'Shukla Paksha (waxing)'
        return f"{paksha} Paksha"

    def localizedKarmakala(self, karmakalaType: str) -> str:
        return karmakalaType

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
