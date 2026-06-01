import datetime
import re
from typing import Dict, Any, List, Optional, Tuple, Callable
from astrology.enums import Masa, Paksha, Nakshatra, Tithi, Vara, Rasi
from astrology.panchanga.festival_rules import TITHI_VRATAS, FESTIVALS
from astrology.panchanga.festival_rule_engine import FestivalRuleEngine

class FestivalService:
    """
    Festival Service - Handles resolution of Hindu festivals and daily observances.
    Ported 1:1 from PHP panchang-core's FestivalService.php.
    """

    def __init__(self, rule_engine: Optional[FestivalRuleEngine] = None):
        self.rule_engine = rule_engine if rule_engine else FestivalRuleEngine()
        self.FESTIVALS = FESTIVALS
        self.calendar_type = 'amanta'

    def resolve_festivals_for_date(
        self, date: datetime.date, today: Dict[str, Any], tomorrow: Dict[str, Any],
        yesterday: Optional[Dict[str, Any]] = None, fetch_historical: Optional[Callable] = None,
        include_extra_winners: bool = False
    ) -> List[Dict[str, Any]]:
        festivals = []
        added_keys = {}
        
        tithi = today.get('Tithi')
        if not tithi: return []
        tithi_num = int(tithi['index'])
        paksha = tithi['paksha']
        self.calendar_type = str(today.get('Hindu_Calendar', {}).get('Calendar_Type', self.calendar_type)).lower()

        for name, rules in self.FESTIVALS.items():
            calendar = today.get('Hindu_Calendar', {})
            is_adhika = bool(calendar.get('Is_Adhika', False))
            f_type = str(rules.get('type', 'tithi'))
            
            # Adhika Masa filtering
            adhika_allowed = rules.get('allow_adhika', False) or rules.get('allows_adhika', False)
            adhika_only = bool(rules.get('adhika_only', False))
            
            if f_type == 'tithi':
                if is_adhika and not adhika_allowed and not adhika_only: continue
                if not is_adhika and adhika_only: continue

            is_classical = self.uses_classical_resolver(rules)
            is_nakshatra = bool(rules.get('nakshatra_only', False))

            # Month match
            if ('month_amanta' in rules or 'month_purnimanta' in rules) and not self.month_rule_matches(rules, calendar):
                continue

            if is_classical:
                resolved = self.rule_engine.resolveMajorFestival(name, rules, date, today, tomorrow)
                if resolved and resolved['observance_date'] == date.isoformat() and name not in added_keys:
                    festivals.append(self.build_festival_payload(name, rules, resolved))
                    added_keys[name] = True
                elif yesterday and name not in added_keys:
                    res_yest = self.rule_engine.resolveMajorFestival(name, rules, date - datetime.timedelta(days=1), yesterday, today)
                    if res_yest and res_yest['observance_date'] == date.isoformat():
                        festivals.append(self.build_festival_payload(name, rules, res_yest))
                        added_keys[name] = True
            elif is_nakshatra:
                resolved = self.rule_engine.resolveNakshatraBasedFestival(name, rules, date, today, tomorrow)
                if resolved and resolved['observance_date'] == date.isoformat() and name not in added_keys:
                    festivals.append(self.build_festival_payload(name, rules, resolved))
                    added_keys[name] = True
                elif yesterday and name not in added_keys:
                    res_yest = self.rule_engine.resolveNakshatraBasedFestival(name, rules, date - datetime.timedelta(days=1), yesterday, today)
                    if res_yest and res_yest['observance_date'] == date.isoformat():
                        festivals.append(self.build_festival_payload(name, rules, res_yest))
                        added_keys[name] = True
            elif self.matches_festival_rules(date, rules, tithi_num, paksha, today):
                festivals.append(self.build_festival_payload(name, rules))
                added_keys[name] = True

        return self._dedupe_alias_festivals(festivals)

    def build_festival_payload(self, name: str, rules: Dict[str, Any], resolved: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        rules = dict(rules)
        if name == 'Pradosh Vrat' and resolved and resolved.get('observance_date'):
            day_of_week = (datetime.date.fromisoformat(resolved['observance_date']).weekday() + 1) % 7
            names = {
                0: 'Ravi Pradosh Vrat',
                1: 'Soma Pradosh Vrat',
                2: 'Bhauma Pradosh Vrat',
                3: 'Budha Pradosh Vrat',
                4: 'Guru Pradosh Vrat',
                5: 'Shukra Pradosh Vrat',
                6: 'Shani Pradosh Vrat',
            }
            descriptions = {
                0: 'Pradosh Vrat falling on a Sunday',
                1: 'Pradosh Vrat falling on a Monday',
                2: 'Pradosh Vrat falling on a Tuesday',
                3: 'Pradosh Vrat falling on a Wednesday',
                4: 'Pradosh Vrat falling on a Thursday',
                5: 'Pradosh Vrat falling on a Friday',
                6: 'Pradosh Vrat falling on a Saturday, highly auspicious for Lord Shiva and Shani',
            }
            name = names.get(day_of_week, 'Pradosh Vrat')
            rules['description'] = descriptions.get(day_of_week, rules.get('description', ''))
            rules['deity'] = 'Shiva/Shani' if day_of_week == 6 else 'Shiva'
            rules['aliases'] = ['Pradosh Vrat'] + (['Shani Trayodashi'] if day_of_week == 6 else [])
        out = {
            'name': name,
            'description': rules.get('description'),
            'deity': rules.get('deity'),
            'fasting': rules.get('fasting', False),
            'regions': rules.get('regions', ['Pan-India']),
            'aliases': self._alias_overrides(name, rules.get('aliases', [])),
            'observance_note': resolved.get('observance_note') if resolved else None,
            'calculation_basis': self._build_calculation_basis(rules, resolved),
        }
        if resolved:
            out['resolution'] = self._build_resolution_metadata(resolved)
            if isinstance(resolved.get('decision'), dict):
                out['rules_applied'] = self._localize_decision_metadata(resolved['decision'])
        return out

    def _alias_overrides(self, name: str, aliases: List[str]) -> List[str]:
        overrides = {
            'Goga Navami': ['गुग्गा नवमी', 'Shri Goga Navami'],
            'Subrahmanya Shashti (Champa Shashthi)': ['चंपा षष्ठी'],
        }
        return overrides.get(name, aliases)

    def _dedupe_alias_festivals(self, festivals: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        names_to_remove = set()
        for fest in festivals:
            name = fest.get('name', '')
            aliases = fest.get('aliases', []) or []
            for other in festivals:
                other_name = other.get('name', '')
                if name != other_name and other_name in aliases:
                    other_aliases = other.get('aliases', []) or []
                    if name in other_aliases:
                        if len(aliases) < len(other_aliases):
                            names_to_remove.add(other_name)
                    else:
                        names_to_remove.add(other_name)
        return [f for f in festivals if f.get('name', '') not in names_to_remove]

    def _build_calculation_basis(self, rules: Dict[str, Any], resolved: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        resolved = resolved or {}
        paksha = rules.get('paksha', resolved.get('paksha'))
        nak = rules.get('nakshatra', resolved.get('required_nakshatra'))
        basis = {
            'type': rules.get('type', 'tithi'),
            'type_name': self._localized_string(rules.get('type', 'tithi')),
            'basis': self._infer_festival_basis(rules),
            'basis_name': self._localized_string(self._infer_festival_basis(rules)),
            'resolver': rules.get('resolver'),
            'paksha': paksha,
            'paksha_name': self._localized_paksha_name(paksha),
            'karmakala_type': rules.get('karmakala_type', resolved.get('karmakala_type')),
            'karmakala_type_name': self._localized_string(rules.get('karmakala_type', resolved.get('karmakala_type'))),
            'strict_karmakala': rules.get('strict_karmakala'),
            'vriddhi_preference': rules.get('vriddhi_preference'),
            'prefer_first_karmakala': rules.get('prefer_first_karmakala'),
            'prefer_nakshatra': rules.get('prefer_nakshatra'),
            'preferred_nakshatra': self._localized_nakshatra_name(nak) if isinstance(nak, str) and nak else None,
            'preferred_nakshatra_key': rules.get('nakshatra'),
            'nakshatra_only': rules.get('nakshatra_only'),
            'adhika': self._format_adhika_rule(rules),
            'parent_festival': rules.get('parent_festival'),
            'parent_festival_key': rules.get('parent_festival'),
        }
        tithi = rules.get('tithi', resolved.get('required_tithi'))
        if tithi is not None:
            basis['tithi'] = self._format_tithi_rule(tithi, paksha)
        if 'month_amanta' in rules or 'month_purnimanta' in rules:
            calendar_type = 'purnimanta' if str(self.calendar_type).lower() == 'purnimanta' else 'amanta'
            field = 'month_purnimanta' if calendar_type == 'purnimanta' else 'month_amanta'
            fallback = 'month_amanta' if field == 'month_purnimanta' else 'month_purnimanta'
            month = rules.get(field) or rules.get(fallback)
            basis['month'] = {'calendar_type': calendar_type, 'value': month, 'value_key': month, 'name': month}
        if 'rashi' in rules:
            idx = int(rules['rashi'])
            sign = Rasi(idx)
            basis['solar_rashi'] = {'index': idx, 'number': idx + 1, 'name': sign.get_name(), 'english_name': sign.name, 'symbol': self._rasi_symbol(idx)}
        if nak:
            basis['nakshatra'] = self._localized_nakshatra_name(nak) if isinstance(nak, str) else nak
            basis['nakshatra_key'] = nak
        if 'month' in rules and 'day' in rules:
            basis['fixed_date'] = {'month': rules['month'], 'day': rules['day']}
        if 'weekday' in rules:
            number = int(rules['weekday'])
            basis['weekday'] = {'number': number, 'name': Vara(number).get_name(), 'english_name': Vara(number).get_name()}
        if rules.get('type') == 'day_after':
            basis['relative_day'] = {'days_after': rules.get('days_after', 1), 'parent_festival': rules.get('parent_festival'), 'parent_festival_key': rules.get('parent_festival'), 'parent_festival_name': rules.get('parent_festival')}
        return self._filter_empty_metadata(basis)

    def _build_resolution_metadata(self, resolved: Dict[str, Any]) -> Dict[str, Any]:
        allowed = [
            'festival_name', 'required_tithi', 'required_nakshatra', 'paksha', 'karmakala_type',
            'tithi_at_karmakala_today', 'tithi_at_karmakala_tomorrow',
            'tithi_at_sunrise_today', 'tithi_at_sunrise_tomorrow',
            'is_tithi_vriddhi', 'is_tithi_kshaya', 'target_tithi_start_jd',
            'target_tithi_end_jd', 'standard_date', 'observance_date',
            'observance_note', 'decision',
        ]
        out = {k: resolved[k] for k in allowed if k in resolved}
        if 'festival_name' in out:
            out['festival_name_key'] = str(out['festival_name'])
            out['festival_name_localized'] = out['festival_name']
        if 'paksha' in out:
            out['paksha_name'] = self._localized_paksha_name(out['paksha'])
        if 'karmakala_type' in out:
            out['karmakala_type_name'] = self._localized_string(out['karmakala_type'])
        if 'required_nakshatra' in out:
            raw = str(out['required_nakshatra'])
            out['required_nakshatra_key'] = raw
            out['required_nakshatra'] = self._localized_nakshatra_name(raw)
            out['required_nakshatra_name'] = out['required_nakshatra']
        if isinstance(out.get('decision'), dict):
            out['decision'] = self._localize_decision_metadata(out['decision'])
        return self._filter_empty_metadata(out)

    def _format_tithi_rule(self, rule_tithi: Any, paksha: Any) -> Dict[str, Any]:
        numbers = [int(x) for x in (rule_tithi if isinstance(rule_tithi, list) else [rule_tithi])]
        paksha_name = paksha if isinstance(paksha, str) and paksha else None
        absolute = [(n + 15 if paksha_name == 'Krishna' and n <= 15 else n) for n in numbers]
        return self._filter_empty_metadata({
            'numbers': numbers,
            'paksha': paksha_name,
            'paksha_name': self._localized_paksha_name(paksha_name),
            'absolute_numbers': absolute,
            'names': [Tithi(n).get_name() if 1 <= n <= 30 else None for n in absolute],
        })

    def _format_adhika_rule(self, rules: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if not any(k in rules for k in ('allow_adhika', 'allows_adhika', 'adhika_only')):
            return None
        return self._filter_empty_metadata({
            'allow_adhika': rules.get('allow_adhika'),
            'allows_adhika': rules.get('allows_adhika'),
            'adhika_only': rules.get('adhika_only'),
        })

    def _localize_decision_metadata(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        decision = dict(decision)
        if 'winning_reason' in decision:
            raw = str(decision['winning_reason'])
            decision['winning_reason_key'] = raw
            decision['winning_reason'] = self._localized_string(raw)
            decision['winning_reason_name'] = decision['winning_reason']
        if 'parent_festival' in decision:
            raw = str(decision['parent_festival'])
            decision['parent_festival_key'] = raw
            decision['parent_festival_name'] = raw
        if 'nakshatra_name' in decision:
            raw = str(decision['nakshatra_name'])
            decision['nakshatra_name_key'] = raw
            decision['nakshatra_name'] = self._localized_nakshatra_name(raw)
            decision['nakshatra_name_localized'] = decision['nakshatra_name']
        if decision.get('preferred_nakshatra') is not None:
            raw = str(decision['preferred_nakshatra'])
            decision['preferred_nakshatra_key'] = raw
            decision['preferred_nakshatra'] = self._localized_nakshatra_name(raw)
            decision['preferred_nakshatra_name'] = decision['preferred_nakshatra']
        return decision

    def _localized_paksha_name(self, paksha: Any) -> Optional[str]:
        if not isinstance(paksha, str) or not paksha:
            return None
        if paksha == 'Shukla':
            return Paksha.Shukla.get_name()
        if paksha == 'Krishna':
            return Paksha.Krishna.get_name()
        return self._localized_string(paksha)

    def _localized_nakshatra_name(self, nakshatra: str) -> str:
        return {'Dhanishtha': 'Dhanishta', 'Svati': 'Swati', 'Ashvini': 'Ashwini'}.get(nakshatra, nakshatra)

    def _localized_string(self, value: Any) -> Optional[str]:
        if not isinstance(value, str) or not value:
            return None
        return {
            'target_at_karmakala': 'target tithi at karmakala',
            'target_during_observance': 'target tithi during observance day',
            'nakshatra_match': 'nakshatra match',
            'nakshatra_and_purnima_match': 'nakshatra and Purnima match',
            'target_at_sunrise': 'target tithi at sunrise',
            'kshaya_next_day': 'kshaya tithi shifted to next day',
            'day_after_parent_festival': 'day after parent festival',
            'day_after': 'day after parent festival',
            'relative_day_after_parent_festival': 'relative day after parent festival',
            'gregorian_fixed_date': 'Gregorian fixed date',
            'fixed_date': 'fixed date',
            'solar_sankranti': 'solar sankranti',
            'weekday_in_lunar_month': 'weekday in lunar month',
            'weekday_in_month': 'weekday in lunar month',
            'weekday_and_tithi': 'weekday and tithi',
            'weekday_tithi': 'weekday and tithi',
            'moonrise': 'Moonrise',
            'midnight': 'Midnight',
        }.get(value, value)

    def _rasi_symbol(self, idx: int) -> str:
        return ['♈', '♉', '♊', '♋', '♌', '♍', '♎', '♏', '♐', '♑', '♒', '♓'][idx]

    def _filter_empty_metadata(self, data: Any) -> Any:
        if isinstance(data, dict):
            out = {}
            for key, value in data.items():
                value = self._filter_empty_metadata(value)
                if value is not None and value != 'None' and value != [] and value != {}:
                    out[key] = value
            return out
        if isinstance(data, list):
            return [self._filter_empty_metadata(v) for v in data]
        return data

    def _infer_festival_basis(self, rules: Dict[str, Any]) -> str:
        if rules.get('nakshatra_only'):
            return 'nakshatra'
        return {
            'solar_sankranti': 'solar',
            'solar': 'solar',
            'fixed_date': 'gregorian_fixed_date',
            'weekday_in_month': 'weekday_in_lunar_month',
            'weekday_tithi': 'weekday_and_tithi',
            'day_after': 'relative_day_after_parent_festival',
        }.get(str(rules.get('type', 'tithi')), 'tithi')

    def get_daily_observances(self, today: Dict[str, Any]) -> List[Dict[str, Any]]:
        obs = []
        tithi_idx = today.get('Tithi', {}).get('index', 0)
        paksha = str(today.get('Tithi', {}).get('paksha', ''))
        paksha_name = str(today.get('Tithi', {}).get('paksha_name', ''))
        phase = ((tithi_idx - 1) % 15) + 1
        if phase in TITHI_VRATAS:
            rule = TITHI_VRATAS[phase]
            benefit = rule.get('benefit', '')
            if phase == 15:
                benefit = rule.get('purnima_benefit' if paksha == 'Shukla' else 'amavasya_benefit', '')
            obs.append({
                'name': rule['vrata'],
                'deity': rule['deity'],
                'benefit': benefit,
                'paksha': paksha,
                'paksha_name': paksha_name,
            })
        return obs

    def matches_festival_rules(self, date: datetime.date, rules: Dict[str, Any], tithi_num: int, paksha: str, details: Dict[str, Any]) -> bool:
        f_type = rules.get('type', 'tithi')
        if f_type == 'day_after': return False
        
        # Adhika check
        if f_type == 'tithi':
            is_a = bool(details.get('Hindu_Calendar', {}).get('Is_Adhika', False))
            a_only = bool(rules.get('adhika_only', False))
            a_allow = rules.get('allows_adhika', False) or rules.get('allow_adhika', False)
            if is_a and not a_only and not a_allow: return False
            if not is_a and a_only: return False

        # Tithi check
        if 'tithi' in rules:
            target = rules['tithi']
            targets = target if isinstance(target, list) else [target]
            matched = False
            for t in targets:
                if tithi_num == t: matched = True; break
                if rules.get('paksha') == 'Both' and tithi_num == (t + 15): matched = True; break
            if not matched: return False

        # Paksha check
        if 'paksha' in rules:
            rp = rules['paksha']
            rps = ['Shukla', 'Krishna'] if rp == 'Both' else (rp if isinstance(rp, list) else [rp])
            if paksha not in rps: return False

        # Weekday check
        if 'weekday' in rules and (date.weekday() + 1) % 7 != rules['weekday']: return False

        # Month check
        if ('month_amanta' in rules or 'month_purnimanta' in rules) and not self.month_rule_matches(rules, details.get('Hindu_Calendar', {})):
            return False

        # Fixed Date
        if f_type in ['fixed_date', 'solar'] and 'month' in rules and 'day' in rules:
            if rules['month'] != date.month or rules['day'] != date.day: return False

        # Sankranti
        if f_type == 'solar_sankranti' and 'rashi' in rules:
            if details.get('Resolution_Context', {}).get('sankranti_rashi') != rules['rashi']: return False

        # Nakshatra
        if 'nakshatra' in rules and details.get('Nakshatra', {}).get('name') != rules['nakshatra']: return False

        return True

    def uses_classical_resolver(self, rules: Dict[str, Any]) -> bool:
        return rules.get('resolver') == 'classical'

    def normalize_month_name(self, month: str) -> str:
        month = month.strip()
        if not month: return ''
        month = re.sub(r'\s*\(.*?\)\s*', '', month)
        m = {'Ā': 'A', 'ā': 'a', 'Ī': 'I', 'ī': 'i', 'Ū': 'U', 'ū': 'u', 'Ṛ': 'Ri', 'ṛ': 'ri', 'Ṝ': 'Ri', 'ṝ': 'ri', 'Ḷ': 'Li', 'ḷ': 'li', 'Ḍ': 'D', 'ḍ': 'd', 'Ṭ': 'T', 'ṭ': 't', 'Ṅ': 'N', 'ṅ': 'n', 'Ñ': 'N', 'ñ': 'n', 'Ṇ': 'N', 'ṇ': 'n', 'Ś': 'Sh', 'ś': 'sh', 'Ṣ': 'Sh', 'ṣ': 'sh', 'Ḥ': 'H', 'ḥ': 'h', 'ṁ': 'm', 'ṃ': 'm'}
        for k, v in m.items(): month = month.replace(k, v)
        return re.sub(r'[^A-Za-z]', '', month).lower()

    def month_rule_matches(self, rules: Dict[str, Any], calendar: Dict[str, Any]) -> bool:
        amanta = self.normalize_month_name(calendar.get('Month_Amanta_En', calendar.get('Month_Amanta', '')))
        dyn_p = self.get_dynamic_purnimanta(rules, calendar)
        purnimanta = self.normalize_month_name(dyn_p)
        r_am = self.normalize_month_name(str(rules.get('month_amanta', '')))
        r_pm = self.normalize_month_name(str(rules.get('month_purnimanta', '')))
        cal_type = calendar.get('Calendar_Type', 'amanta').lower()

        if cal_type == 'purnimanta':
            if r_pm: return r_pm == purnimanta
            if r_am: return r_am == amanta
            return True
        if r_am: return r_am == amanta
        if r_pm: return r_pm == purnimanta
        return True

    def get_dynamic_purnimanta(self, rules: Dict[str, Any], calendar: Dict[str, Any]) -> str:
        base = calendar.get('Month_Purnimanta_En', calendar.get('Month_Purnimanta', ''))
        if 'paksha' in rules and 'Amanta_Index' in calendar:
            rp = rules['paksha']
            rps = [rp] if not isinstance(rp, list) else rp
            if len(rps) == 1:
                r_paksha = rps[0]
                am_idx = int(calendar['Amanta_Index'])
                p_dyn = Masa(am_idx).name if r_paksha == 'Shukla' else Masa((am_idx + 1) % 12).name
                if bool(calendar.get('Is_Adhika', False)) and r_paksha == 'Shukla': p_dyn += ' (Adhika)'
                return p_dyn
        return base

    def get_festival_count(self) -> int:
        return len(self.FESTIVALS)
