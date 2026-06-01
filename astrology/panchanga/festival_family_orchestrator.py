import datetime
from typing import Dict, Any, List, Optional, Tuple

class FestivalFamilyOrchestrator:
    """
    Festival Family Orchestrator - Handles multi-day festival families and celebration logic.
    Ported 1:1 from PHP panchang-core.
    """

    FESTIVAL_FAMILIES = {
        'holi': {
            'name': 'Holi Family',
            'sequence': [
                {
                    'name': 'Holika Dahan',
                    'offset': 0,
                    'rule_key': 'holika_dahan',
                    'time_of_day': 'night',
                    'tithi_requirement': 'must_be_active',
                },
                {
                    'name': 'Holi (Dhuleti)',
                    'offset': 1,
                    'rule_key': 'holi',
                    'time_of_day': 'day',
                    'tithi_requirement': 'next_day',
                },
            ],
            'exception_logic': 'holika_dahan_night_priority',
        },
        'diwali': {
            'name': 'Diwali Family',
            'sequence': [
                {
                    'name': 'Dhanteras',
                    'offset': -2,
                    'rule_key': 'dhanteras',
                    'time_of_day': 'pradosha',
                },
                {
                    'name': 'Naraka Chaturdashi',
                    'offset': -1,
                    'rule_key': 'naraka_chaturdashi',
                    'time_of_day': 'sunrise',
                },
                {
                    'name': 'Diwali / Lakshmi Puja',
                    'offset': 0,
                    'rule_key': 'diwali',
                    'time_of_day': 'pradosha',
                },
                {
                    'name': 'Govardhan Puja',
                    'offset': 1,
                    'rule_key': 'govardhan_puja',
                    'time_of_day': 'day',
                },
                {
                    'name': 'Bhai Dooj',
                    'offset': 2,
                    'rule_key': 'bhai_dooj',
                    'time_of_day': 'aparahna',
                },
            ],
            'exception_logic': 'diwali_sequence',
        },
        'janmashtami': {
            'name': 'Janmashtami Family',
            'sequence': [
                {
                    'name': 'Krishna Janmashtami',
                    'offset': 0,
                    'rule_key': 'janmashtami',
                    'time_of_day': 'nishita',
                    'tradition_variants': ['Smarta', 'Vaishnava'],
                },
                {
                    'name': 'Dahi Handi',
                    'offset': 1,
                    'rule_key': 'dahi_handi',
                    'time_of_day': 'day',
                },
            ],
            'exception_logic': 'janmashtami_tradition_split',
        },
        'navratri': {
            'name': 'Navratri Family',
            'sequence': [
                {'name': 'Ghatasthapana', 'offset': 0, 'rule_key': 'ghatasthapana', 'time_of_day': 'madhyahna'},
                {'name': 'Day 2', 'offset': 1, 'rule_key': 'navratri_day_2', 'time_of_day': 'day'},
                {'name': 'Day 3', 'offset': 2, 'rule_key': 'navratri_day_3', 'time_of_day': 'day'},
                {'name': 'Day 4', 'offset': 3, 'rule_key': 'navratri_day_4', 'time_of_day': 'day'},
                {'name': 'Day 5', 'offset': 4, 'rule_key': 'navratri_day_5', 'time_of_day': 'day'},
                {'name': 'Day 6', 'offset': 5, 'rule_key': 'navratri_day_6', 'time_of_day': 'day'},
                {'name': 'Durga Ashtami', 'offset': 6, 'rule_key': 'durga_ashtami', 'time_of_day': 'tithi_transition'},
                {'name': 'Maha Navami', 'offset': 7, 'rule_key': 'maha_navami', 'time_of_day': 'tithi_transition'},
                {'name': 'Vijayadashami', 'offset': 8, 'rule_key': 'vijayadashami', 'time_of_day': 'aparahna'},
            ],
            'exception_logic': 'navratri_sequence',
        },
        'pitru_paksha': {
            'name': 'Pitru Paksha (Shraddha)',
            'sequence': [
                {'name': 'Pratipada Shraddha', 'offset': 0, 'rule_key': 'pitru_pratipada', 'time_of_day': 'madhyahna'},
                {'name': 'Dwitiya Shraddha', 'offset': 1, 'rule_key': 'pitru_dwitiya', 'time_of_day': 'madhyahna'},
                {'name': 'Tritiya Shraddha', 'offset': 2, 'rule_key': 'pitru_tritiya', 'time_of_day': 'madhyahna'},
                {'name': 'Chaturthi Shraddha', 'offset': 3, 'rule_key': 'pitru_chaturthi', 'time_of_day': 'madhyahna'},
                {'name': 'Panchami Shraddha', 'offset': 4, 'rule_key': 'pitru_panchami', 'time_of_day': 'madhyahna'},
                {'name': 'Shashthi Shraddha', 'offset': 5, 'rule_key': 'pitru_shashthi', 'time_of_day': 'madhyahna'},
                {'name': 'Saptami Shraddha', 'offset': 6, 'rule_key': 'pitru_saptami', 'time_of_day': 'madhyahna'},
                {'name': 'Ashtami Shraddha', 'offset': 7, 'rule_key': 'pitru_ashtami', 'time_of_day': 'madhyahna'},
                {'name': 'Navami Shraddha', 'offset': 8, 'rule_key': 'pitru_navami', 'time_of_day': 'madhyahna'},
                {'name': 'Dashami Shraddha', 'offset': 9, 'rule_key': 'pitru_dashami', 'time_of_day': 'madhyahna'},
                {'name': 'Ekadashi Shraddha', 'offset': 10, 'rule_key': 'pitru_ekadashi', 'time_of_day': 'madhyahna'},
                {'name': 'Dwadashi Shraddha', 'offset': 11, 'rule_key': 'pitru_dwadashi', 'time_of_day': 'madhyahna'},
                {'name': 'Trayodashi Shraddha', 'offset': 12, 'rule_key': 'pitru_trayodashi', 'time_of_day': 'madhyahna'},
                {'name': 'Sarva Pitru Amavasya', 'offset': 13, 'rule_key': 'sarva_pitru_amavasya', 'time_of_day': 'madhyahna'},
            ],
            'exception_logic': 'pitru_paksha_sequence',
        },
        'chhath': {
            'name': 'Chhath Puja',
            'sequence': [
                {'name': 'Nahay Khay', 'offset': 0, 'rule_key': 'chhath_day1', 'time_of_day': 'day'},
                {'name': 'Kharna', 'offset': 1, 'rule_key': 'chhath_kharna', 'time_of_day': 'sunset'},
                {'name': 'Sandhya Arghya', 'offset': 2, 'rule_key': 'chhath_sandhya', 'time_of_day': 'sunset'},
                {'name': 'Usha Arghya', 'offset': 3, 'rule_key': 'chhath_usha', 'time_of_day': 'sunrise'},
            ],
            'exception_logic': 'chhath_sequence',
        },
    }

    EXCEPTION_LOGIC = {
        'holika_dahan_night_priority': {
            'description': 'Holika Dahan must occur on night when Purnima is active, even if Purnima sunrise is next day',
            'logic': 'if (purnima_active_night_day1 && purnima_not_active_night_day2) => holika_day1',
        },
        'diwali_sequence': {
            'description': 'Diwali family follows strict tithi sequence with pradosh timing',
            'logic': 'sequence_based_on_tithi',
        },
        'janmashtami_tradition_split': {
            'description': 'Smarta observes on Ashtami sunrise, Vaishnava on Ashtami+Nishita+Rohini',
            'logic': 'tradition_based_selection',
        },
        'navratri_sequence': {
            'description': 'Navratri shell is Pratipada to Navami with Dashami parana; Vijayadashami uses Dashami-in-Aparahna priority',
            'logic': 'pratipada_to_navami_with_dashami_parana',
        },
        'pitru_paksha_sequence': {
            'description': 'Pitru Paksha runs from Purnima to Amavasya with tithi-based shraddha',
            'logic': 'tithi_based_sequence',
        },
        'chhath_sequence': {
            'description': 'Chhath is 4-day sequence with specific timing for each day',
            'logic': 'fixed_sequence',
        },
    }

    def resolveFestivalFamily(
        self, familyName: str, baseDate: Dict[str, Any], panchangData: List[Dict[str, Any]],
        tradition: Optional[str] = None, region: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        tradition = tradition or 'Smarta'
        region = region or 'North'

        family = self.FESTIVAL_FAMILIES.get(familyName)
        if family is None:
            return None

        exceptionLogic = self.EXCEPTION_LOGIC[family['exception_logic']]
        resolved = []

        for event in family['sequence']:
            offset = int(event['offset'])
            eventDate = self.getPanchangForOffset(panchangData, offset)
            if eventDate is None:
                continue

            eventResolution = self.resolveSingleEvent(event, eventDate, panchangData, tradition, region)
            if eventResolution is not None:
                resolved.append(eventResolution)

        resolved = self.applyExceptionLogic(resolved, family['exception_logic'], panchangData)

        return {
            'family_name': family['name'],
            'family_key': familyName,
            'tradition': tradition,
            'region': region,
            'exception_logic': exceptionLogic,
            'events': resolved,
            'celebration_summary': self.buildCelebrationSummary(resolved),
        }

    def resolveSingleEvent(
        self, event: Dict[str, Any], eventDate: Dict[str, Any], panchangData: List[Dict[str, Any]],
        tradition: str, region: str
    ) -> Optional[Dict[str, Any]]:
        ruleKey = event['rule_key']
        timeOfDay = event.get('time_of_day', 'day')

        rule = self.getEventRule(ruleKey, tradition, region)
        if rule is None:
            return None

        if 'tradition_variants' in event and tradition not in event['tradition_variants']:
            rule = self.getDefaultRuleForTradition(ruleKey, tradition)

        if rule is None:
            return None

        ctx = eventDate.get('Resolution_Context', {})
        tithi = eventDate.get('Tithi', {})
        tithiNum = int(tithi.get('index', 0))
        paksha = str(tithi.get('paksha', 'Shukla'))

        tithiMatches = self.checkTithiMatch(rule, tithiNum, paksha)
        if not tithiMatches:
            return None

        # Resolve date
        sunrise_iso = ctx.get('sunrise_iso', '')
        if sunrise_iso:
            try:
                date_val = datetime.date.fromisoformat(sunrise_iso.split('T')[0])
                date_str = date_val.isoformat()
            except Exception:
                date_str = datetime.date.today().isoformat()
        else:
            date_str = datetime.date.today().isoformat()

        return {
            'event_name': event['name'],
            'rule_key': ruleKey,
            'observance_date': date_str,
            'observance_datetime': sunrise_iso,
            'time_of_day': timeOfDay,
            'tithi': tithi,
            'paksha': paksha,
            'tradition': tradition,
            'celebration_logic': self.buildEventCelebrationLogic(event, rule, tithi, ctx),
        }

    def applyExceptionLogic(self, events: List[Dict[str, Any]], exceptionLogic: str, panchangData: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if exceptionLogic == 'holika_dahan_night_priority':
            return self.applyHolikaDahanException(events, panchangData)
        if exceptionLogic == 'janmashtami_tradition_split':
            return self.applyJanmashtamiException(events, panchangData)
        return events

    def applyHolikaDahanException(self, events: List[Dict[str, Any]], panchangData: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        holikaIndex = None
        holiIndex = None

        for i, event in enumerate(events):
            if event['event_name'] == 'Holika Dahan':
                holikaIndex = i
            if event['event_name'] == 'Holi (Dhuleti)':
                holiIndex = i

        if holikaIndex is None or len(panchangData) < 2:
            return events

        day1 = panchangData[0]
        day2 = panchangData[1]

        if day1 is None or day2 is None:
            return events

        ctx1 = day1.get('Resolution_Context', {})
        ctx2 = day2.get('Resolution_Context', {})

        tithi1 = int(day1.get('Tithi', {}).get('index', 0))
        tithi2 = int(day2.get('Tithi', {}).get('index', 0))
        paksha1 = str(day1.get('Tithi', {}).get('paksha', 'Shukla'))

        purnimaNightDay1 = self.isPurnimaActiveDuringNight(tithi1, tithi2, paksha1, ctx1, ctx2)
        purnimaNightDay2 = self.isPurnimaActiveDuringNight(tithi2, 1, paksha1, ctx2, {})

        if purnimaNightDay1 and not purnimaNightDay2:
            events[holikaIndex]['celebration_logic']['exception_applied'] = True
            events[holikaIndex]['celebration_logic']['reason'] = 'Purnima active during night of day 1, not day 2'
            events[holikaIndex]['celebration_logic']['logic'] = 'Holika Dahan forced to night when Purnima is active'

        return events

    def isPurnimaActiveDuringNight(
        self, todayTithi: int, tomorrowTithi: int, paksha: str,
        ctxToday: Dict[str, Any], ctxTomorrow: Dict[str, Any]
    ) -> bool:
        if paksha != 'Shukla':
            return False

        isPurnimaToday = (todayTithi == 15)
        isPurnimaTomorrow = (tomorrowTithi == 15)

        tithiEndJd = float(ctxToday.get('tithi_end_jd', 0.0))
        sunsetJd = float(ctxToday.get('sunset_jd', 0.0))

        if isPurnimaToday and tithiEndJd > sunsetJd:
            return True

        if isPurnimaTomorrow:
            tithiStartJd = float(ctxTomorrow.get('tithi_start_jd', 0.0))
            nextSunsetJd = float(ctxTomorrow.get('sunset_jd', 0.0))
            if tithiStartJd < nextSunsetJd:
                return True

        return False

    def applyJanmashtamiException(self, events: List[Dict[str, Any]], panchangData: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        for i, event in enumerate(events):
            if event['event_name'] != 'Krishna Janmashtami':
                continue

            tradition = event.get('tradition', 'Smarta')
            if tradition == 'Vaishnava':
                events[i]['celebration_logic']['tradition_note'] = 'Vaishnava/ISKCON observes with Rohini preference'
                events[i]['celebration_logic']['timing'] = 'Nishita during Ashtami with Rohini'
            else:
                events[i]['celebration_logic']['tradition_note'] = 'Smarta observes on Ashtami sunrise'
                events[i]['celebration_logic']['timing'] = 'Ashtami during sunrise'

        return events

    def buildEventCelebrationLogic(self, event: Dict[str, Any], rule: Dict[str, Any], tithi: Dict[str, Any], ctx: Dict[str, Any]) -> Dict[str, Any]:
        timeOfDay = event.get('time_of_day', 'day')
        return {
            'time_of_day': timeOfDay,
            'tithi_requirement': rule.get('tithi'),
            'paksha_requirement': rule.get('paksha'),
            'karmakala_type': rule.get('karmakala_type', timeOfDay),
            'exception_applied': False,
            'reason': None,
        }

    def buildCelebrationSummary(self, events: List[Dict[str, Any]]) -> Dict[str, Any]:
        dates = [e['observance_date'] for e in events]
        names = [e['event_name'] for e in events]
        return {
            'total_events': len(events),
            'start_date': min(dates) if dates else None,
            'end_date': max(dates) if dates else None,
            'event_names': names,
            'duration_days': len(set(dates)),
        }

    def getPanchangForOffset(self, panchangData: List[Dict[str, Any]], offset: int) -> Optional[Dict[str, Any]]:
        if offset >= 0:
            index = offset
        else:
            index = len(panchangData) + offset
        if 0 <= index < len(panchangData):
            return panchangData[index]
        return None

    def getEventRule(self, ruleKey: str, tradition: str, region: str) -> Optional[Dict[str, Any]]:
        # Mapped to match PHP behavior
        return None

    def getDefaultRuleForTradition(self, ruleKey: str, tradition: str) -> Optional[Dict[str, Any]]:
        return None

    def checkTithiMatch(self, rule: Dict[str, Any], tithiNum: int, paksha: str) -> bool:
        ruleTithi = rule.get('tithi')
        rulePaksha = rule.get('paksha')

        if ruleTithi is not None and int(ruleTithi) != tithiNum:
            return False

        if rulePaksha is not None and str(rulePaksha) != paksha:
            return False

        return True
