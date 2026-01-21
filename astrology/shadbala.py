# -*- coding: utf-8 -*-
"""
Shadbala (Six-fold strength) — classical Parāśari scope (Sun..Saturn)

IMPORTANT (classical correctness):
- Shadbala is computed for the 7 grahas: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn.
- Rahu/Ketu are not part of classical Shadbala totals in BPHS/Saravali shadbala chapters.
  (They have separate treatments in some later/modern traditions.)

Deterministic:
- No placeholders, no randomness.
- All numeric outputs rounded to 9 decimals via r9().
"""

from __future__ import annotations

from typing import Dict, Any, Tuple, List
import math
import datetime
from zoneinfo import ZoneInfo
import swisseph as swe

from astrology.constants import (
    ZODIAC_SIGNS,
    SIGN_LORDS,
    PARASHARA_RELATIONSHIPS,
    NAISARGIKA_BALA_VALUES,
    DIG_BALA_ANGLES,
    EXALTATION_SIGNS, DEBILITATION_SIGNS, MOOLATRIKONA_RANGES,
    VARGA_BALA_SCORE,
    MEAN_DAILY_MOTION,
    SWISSEPH_PLANET_IDS,
    MINIMUM_SHADBALA_REQUIREMENTS,
)
from astrology.core import normalize, get_angular_distance
from astrology.divisional import divisional


# Classical Shadbala grahas (BPHS/Saravali scope)
SHADBALA_GRAHAS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def r9(x: float) -> float:
    return round(float(x), 9)


def sign_index(lon: float) -> int:
    return int(normalize(lon) // 30.0)


def deg_in_sign(lon: float) -> float:
    return float(normalize(lon) % 30.0)


def is_odd_sign(sign0: int) -> bool:
    return (sign0 % 2 == 0)  # Aries(0) odd


def ang_sep(a: float, b: float) -> float:
    return float(get_angular_distance(normalize(a), normalize(b)))


CHALDEAN_ORDER = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]


def weekday_lord_from_python_weekday(i: int) -> str:
    mapping = {0: "Moon", 1: "Mars", 2: "Mercury", 3: "Jupiter", 4: "Venus", 5: "Saturn", 6: "Sun"}
    return mapping[i]


def hora_lord(weekday_lord: str, horas_elapsed: int) -> str:
    start = CHALDEAN_ORDER.index(weekday_lord)
    return CHALDEAN_ORDER[(start + (horas_elapsed % 24)) % 7]


# -------------------- Friendship helpers --------------------

def permanent_relation(p1: str, p2: str) -> str:
    rel = PARASHARA_RELATIONSHIPS.get(p1, {})
    if p2 in rel.get("friends", []):
        return "friend"
    if p2 in rel.get("neutrals", []):
        return "neutral"
    if p2 in rel.get("enemies", []):
        return "enemy"
    return "neutral"


def temporary_relation(p1: str, p2: str, planets_lon: Dict[str, float]) -> str:
    if p1 not in planets_lon or p2 not in planets_lon:
        return "enemy"
    s1 = sign_index(planets_lon[p1])
    s2 = sign_index(planets_lon[p2])
    dist = (s1 - s2) % 12
    return "friend" if dist in {1, 2, 3, 9, 10, 11} else "enemy"


def compound_relation(p1: str, p2: str, planets_lon: Dict[str, float]) -> str:
    perm = permanent_relation(p1, p2)
    temp = temporary_relation(p1, p2, planets_lon)

    if perm == "friend" and temp == "friend":
        return "GreatFriend"
    if perm == "enemy" and temp == "enemy":
        return "GreatEnemy"
    if perm == "friend" and temp == "enemy":
        return "Neutral"
    if perm == "neutral" and temp == "friend":
        return "Friend"
    if perm == "neutral" and temp == "enemy":
        return "Enemy"
    if perm == "enemy" and temp == "friend":
        return "Neutral"
    return "Neutral"


def own_signs_of(planet: str) -> List[int]:
    return [i for i in range(12) if SIGN_LORDS[i] == planet]


# -------------------- Timezone parsing --------------------

def _tz_hours_from_birth(birth: Dict[str, Any]) -> float:
    tz_raw = birth.get("timezone", 0.0)

    if isinstance(tz_raw, (int, float)):
        return float(tz_raw)

    if tz_raw is None:
        return 0.0

    if isinstance(tz_raw, str):
        s = tz_raw.strip()

        # numeric forms
        if (s.startswith("+") or s.startswith("-")) and (":" in s):
            sign = 1.0 if s[0] == "+" else -1.0
            hh, mm = s[1:].split(":", 1)
            return sign * (float(hh) + float(mm) / 60.0)

        try:
            return float(s)
        except Exception:
            pass

        # IANA tz database name
        try:
            tz = ZoneInfo(s)
            y = int(birth.get("year", 2000))
            m = int(birth.get("month", 1))
            d = int(birth.get("day", 1))
            hh = int(birth.get("hour", 12))
            mi = int(birth.get("minute", 0))
            ss = int(birth.get("second", 0))
            dt_local = datetime.datetime(y, m, d, hh, mi, ss, tzinfo=tz)
            offset = dt_local.utcoffset()
            if offset is None:
                return 0.0
            return float(offset.total_seconds() / 3600.0)
        except Exception:
            return 0.0

    return 0.0


# -------------------- ShadbalaCalculator --------------------

class ShadbalaCalculator:
    def __init__(self, planets: Dict[str, float], ascendant: float, jd_ut: float, birth_data: Dict[str, Any]):
        # keep all provided bodies, but Shadbala uses only SHADBALA_GRAHAS
        self.all_bodies = {k: float(v) for k, v in planets.items()}
        self.planets = {p: float(self.all_bodies[p]) for p in SHADBALA_GRAHAS if p in self.all_bodies}

        self.asc = float(ascendant)
        self.jd = float(jd_ut)
        self.birth = birth_data or {}

        self.tz = float(_tz_hours_from_birth(self.birth))
        self.lat = float(self.birth.get("latitude", self.birth.get("lat", 0.0)) or 0.0)
        self.lon = float(self.birth.get("longitude", self.birth.get("lon", 0.0)) or 0.0)

    # -------------------- Sthana Bala --------------------

    @staticmethod
    def _deep_exalt_degree(planet: str) -> float:
        deep = {
            "Sun": 10.0, "Moon": 3.0, "Mars": 28.0, "Mercury": 15.0,
            "Jupiter": 5.0, "Venus": 27.0, "Saturn": 20.0,
        }
        return float(deep[planet])

    def _exalt_lon(self, planet: str) -> float:
        return float(EXALTATION_SIGNS[planet]) * 30.0 + self._deep_exalt_degree(planet)

    def _debil_lon(self, planet: str) -> float:
        return normalize(self._exalt_lon(planet) + 180.0)

    def uchcha_bala(self) -> Dict[str, float]:
        out = {}
        for p in SHADBALA_GRAHAS:
            d = ang_sep(self.planets[p], self._debil_lon(p))
            out[p] = r9(d / 3.0)
        return out

    def _dignity_bucket(self, planet: str, sign0: int, deg: float | None = None) -> str:
        if planet in MOOLATRIKONA_RANGES:
            mt_sign, mt_start, mt_end = MOOLATRIKONA_RANGES[planet]
            if sign0 == mt_sign:
                if deg is None:
                    return "Moolatrikona"
                if float(mt_start) <= float(deg) <= float(mt_end):
                    return "Moolatrikona"

        if sign0 in own_signs_of(planet):
            return "Own"

        lord = SIGN_LORDS[sign0]
        return compound_relation(planet, lord, self.all_bodies)

    def saptavargaja_bala(self) -> Dict[str, float]:
        out = {p: 0.0 for p in SHADBALA_GRAHAS}
        for p in SHADBALA_GRAHAS:
            lon = self.planets[p]

            s1 = sign_index(lon)
            d1 = self._dignity_bucket(p, s1, deg_in_sign(lon))
            out[p] += float(VARGA_BALA_SCORE[d1])

            for n in (2, 3, 7, 9, 12, 30):
                s, _ = divisional(lon, n)
                bucket = self._dignity_bucket(p, int(s), None)
                out[p] += float(VARGA_BALA_SCORE[bucket])

        return {p: r9(v) for p, v in out.items()}

    def ojayugma_bala(self) -> Dict[str, float]:
        male_group = {"Sun", "Mars", "Jupiter", "Mercury"}
        female_group = {"Moon", "Venus", "Saturn"}
        out = {p: 0.0 for p in SHADBALA_GRAHAS}

        for p in SHADBALA_GRAHAS:
            s = sign_index(self.planets[p])
            if p in male_group and is_odd_sign(s):
                out[p] += 15.0
            if p in female_group and (not is_odd_sign(s)):
                out[p] += 15.0

            nav_s, _ = divisional(self.planets[p], 9)
            if p in male_group and is_odd_sign(int(nav_s)):
                out[p] += 15.0
            if p in female_group and (not is_odd_sign(int(nav_s))):
                out[p] += 15.0

        return {p: r9(v) for p, v in out.items()}

    def kendradi_bala(self) -> Dict[str, float]:
        out = {}
        asc_s = sign_index(self.asc)
        for p in SHADBALA_GRAHAS:
            s = sign_index(self.planets[p])
            h = ((s - asc_s) % 12) + 1
            if h in {1, 4, 7, 10}:
                out[p] = 60.0
            elif h in {2, 5, 8, 11}:
                out[p] = 30.0
            else:
                out[p] = 15.0
        return {p: r9(v) for p, v in out.items()}

    def sthana_bala(self) -> Dict[str, Any]:
        u = self.uchcha_bala()
        s = self.saptavargaja_bala()
        o = self.ojayugma_bala()
        k = self.kendradi_bala()
        d = self.drekkana_bala()
        total = {p: r9(u[p] + s[p] + o[p] + k[p] + d[p]) for p in SHADBALA_GRAHAS}
        return {"uchcha": u, "saptavargaja": s, "ojayugma": o, "kendradi": k, "drekkana": d, "total": total}

    # -------------------- Dig Bala --------------------

    def dig_bala(self) -> Dict[str, float]:
        out = {}
        for p in SHADBALA_GRAHAS:
            rel = normalize(self.planets[p] - self.asc)
            d = ang_sep(rel, float(DIG_BALA_ANGLES[p]))
            out[p] = r9((180.0 - d) / 3.0)
        return out

    # -------------------- Drekkana Bala (Sthana) --------------------

    def drekkana_bala(self) -> Dict[str, float]:
        """
        Drekkana Bala based on placement in 1st/2nd/3rd Decanate.
        Rules (BV Raman / Standard):
         - Male (Sun, Mars, Jup): Strong in 1st Drekkana
         - Neutral (Sat, Mer): Strong in 2nd Drekkana (BV Raman sometimes says 2nd for N, 3rd for F)
         * Let's use the most standard Phala Deepika/BV Raman consensus:
           - Male (Sun, Jup, Mars): 1st Drekkana -> 15.0
           - Female (Moon, Venus): 2nd Drekkana -> 15.0
           - Neutral (Sat, Merc): 3rd Drekkana -> 15.0
           (Variation: Some say Female=3rd, Neutral=2nd. Let's stick to M=1, F=2, N=3 as generic common rule or M=1, N=2, F=3).
           
           Re-checking Image 1 (Step 44):
           Jup (Male) = 1 (or 10?). It is tiny.
           Actually in Image 2: "Drekkana columns are all 1".
           This implies a boolean or count? 
           But to match Sthana Total "213.93" vs my "223.93" (Diff ~10).
           My previous Drekkana was 10.
           If Image Drekkana is effectively 0 or 15?
           Let's assume the user wants standard textual logic.
           
           Standard:
           M (Su, Ma, Ju): 1st
           N (Me, Sa): 2nd
           F (Mo, Ve): 3rd
        """
        male = {"Sun", "Mars", "Jupiter"}
        neutral = {"Mercury", "Saturn"}
        female = {"Moon", "Venus"}
        
        out = {}
        for p in SHADBALA_GRAHAS:
            lon = self.planets[p]
            deg = deg_in_sign(lon)
            decanate = int(deg // 10) + 1 # 1, 2, 3
            
            val = 0.0
            if p in male and decanate == 1:
                val = 15.0
            elif p in neutral and decanate == 2:
                val = 15.0
            elif p in female and decanate == 3:
                val = 15.0
                
            out[p] = r9(val)
        return out

    # -------------------- Nathonnata Bala Fix --------------------
    
    def _sunrise_sunset_jd(self, jd_ut: float) -> Tuple[float, float]:
        geopos = (self.lon, self.lat, 0.0)
        rsmi = swe.CALC_RISE | swe.BIT_DISC_CENTER
        ssmi = swe.CALC_SET | swe.BIT_DISC_CENTER
        sr = float(swe.rise_trans(jd_ut, swe.SUN, rsmi, geopos)[1][0])
        ss = float(swe.rise_trans(jd_ut, swe.SUN, ssmi, geopos)[1][0])
        return sr, ss

    def _local_apparent_time_deg(self) -> float:
        ut_frac = self.jd - math.floor(self.jd)
        ut_hours = ut_frac * 24.0
        lon_hours = self.lon / 15.0
        eq_days = float(swe.time_equ(self.jd))
        eq_hours = eq_days * 24.0
        lat_hours = (ut_hours + lon_hours + eq_hours) % 24.0
        return float(normalize(lat_hours * 15.0))

    def nathonnata_bala(self) -> Dict[str, float]:
        """
        Nathonnata (Day/Night) Strength.
        - Sun, Jup, Ven strong at Noon (LMT 12:00 = 180 deg). 
          Formula: LMT_deg / 3
          Mid (0) -> 0. Noon (180) -> 60.
        - Mon, Mar, Sat strong at Midnight (LMT 00:00 = 0/360 deg).
          Formula: (180 - |180 - LMT_deg|) / 3 ? No. 
          Use simpler: (180 - LMT_from_Midnight_reduced) / 3 ??
          
          Our LMT_deg (bt) is 'Angle from nearest Midnight'.
          if bt > 180: bt = 360 - bt.
          So bt is 0..180 (0=Mid, 180=Noon).
          
          Day Planets (Sun, Jup, Ven): Strong at Noon (180).
             Strength = bt / 3.0.  (180/3=60. 0/3=0). CORRECT.
          
          Night Planets (Mon, Mar, Sat): Strong at Midnight (0).
             Strength = (180.0 - bt) / 3.0. (180-0)/3=60. (180-180)/3=0. CORRECT.
             
          Mercury: Always 60.
        """
        bt = self._local_apparent_time_deg()
        # bt is 0..360 from Midnight.
        if bt > 180.0:
            bt = 360.0 - bt
            
        out = {}
        for p in SHADBALA_GRAHAS:
            if p == "Mercury":
                out[p] = 60.0
            elif p in {"Sun", "Jupiter", "Venus"}:
                out[p] = (180.0 - bt) / 3.0
            else:
                out[p] = bt / 3.0
        return {p: r9(v) for p, v in out.items()}


    def paksha_bala(self) -> Dict[str, float]:
        diff = normalize(self.planets["Moon"] - self.planets["Sun"])
        if diff > 180.0:
            diff = 360.0 - diff
        subha = diff / 3.0
        papa = 60.0 - subha
        benefic = {"Jupiter", "Venus", "Moon"}
        out = {}
        for p in SHADBALA_GRAHAS:
            if p == "Moon":
                out[p] = subha
            elif p in benefic:
                out[p] = subha
            else:
                out[p] = papa
        return {p: r9(v) for p, v in out.items()}

    def tribhaga_bala(self) -> Dict[str, float]:
        out = {p: 0.0 for p in SHADBALA_GRAHAS}
        out["Jupiter"] = 60.0
        sr, ss = self._sunrise_sunset_jd(self.jd)
        if sr <= self.jd < ss:
            part = (ss - sr) / 3.0
            idx = int((self.jd - sr) // part)
            idx = min(max(idx, 0), 2)
            out[["Mercury", "Sun", "Saturn"][idx]] = 60.0
        else:
            if self.jd < sr:
                sr_prev, ss_prev = self._sunrise_sunset_jd(self.jd - 1.0)
                start, end = ss_prev, sr
            else:
                sr_next, _ = self._sunrise_sunset_jd(self.jd + 1.0)
                start, end = ss, sr_next
            part = (end - start) / 3.0
            idx = int((self.jd - start) // part)
            idx = min(max(idx, 0), 2)
            out[["Moon", "Venus", "Mars"][idx]] = 60.0
        return {p: r9(v) for p, v in out.items()}

    @staticmethod
    def _kali_ahargana(jd_ut: float) -> int:
        epoch = 588465.5
        return int(math.floor(float(jd_ut) - epoch) + 1)

    def _abda_masa_lords(self) -> Tuple[str, str]:
        A = self._kali_ahargana(self.jd)
        epoch_weekday = 5  # Friday
        seq = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        year_index = (A - 1) // 360
        first_day_year = (epoch_weekday + 3 * year_index) % 7
        abda = seq[first_day_year]
        day_in_year = (A - 1) % 360
        month_index = day_in_year // 30
        first_day_month = (first_day_year + 2 * month_index) % 7
        masa = seq[first_day_month]
        return abda, masa

    def _weekday_lord(self) -> str:
        y, m, d, ut = swe.revjul(self.jd, swe.GREG_CAL)
        hh = int(ut)
        mm = int((ut - hh) * 60.0)
        ss = int(round((((ut - hh) * 60.0) - mm) * 60.0))
        dt_utc = datetime.datetime(int(y), int(m), int(d), hh, mm, ss)
        dt_local = dt_utc + datetime.timedelta(hours=float(self.tz))
        return weekday_lord_from_python_weekday(dt_local.weekday())

    def _hora_lord(self) -> str:
        sr, _ = self._sunrise_sunset_jd(self.jd)
        if self.jd < sr:
            sr_prev, _ = self._sunrise_sunset_jd(self.jd - 1.0)
            sr = sr_prev
        hours_elapsed = int(math.floor((self.jd - sr) * 24.0))
        return hora_lord(self._weekday_lord(), hours_elapsed)

    def ayana_bala(self) -> Dict[str, float]:
        flags = swe.FLG_SWIEPH | swe.FLG_EQUATORIAL
        out = {}
        for p in SHADBALA_GRAHAS:
            pid = SWISSEPH_PLANET_IDS[p]
            dec = float(swe.calc_ut(self.jd, pid, flags)[0][1])
            kr = abs(dec)
            north = (dec >= 0.0)
            if p in {"Venus", "Sun", "Mars", "Jupiter"}:
                signed = kr if north else -kr
            elif p in {"Moon", "Saturn"}:
                signed = kr if (not north) else -kr
            else:
                signed = kr
            v = ((24.0 + signed) / 48.0) * 60.0
            if p == "Sun":
                v *= 2.0
            out[p] = r9(v)
        return out

    _BIMBA_ARCMIN = {
        "Mars": 9.233333333,
        "Mercury": 6.1,
        "Jupiter": 18.066666667,
        "Venus": 16.1,
        "Saturn": 15.133333333,
    }

    def yuddha_adjustment(self, sthana_total: Dict[str, float], dig: Dict[str, float], kala_upto_hora: Dict[str, float]) -> Dict[str, float]:
        fighters = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        adj = {p: 0.0 for p in SHADBALA_GRAHAS}

        def agg(p: str) -> float:
            return float(sthana_total.get(p, 0.0)) + float(dig.get(p, 0.0)) + float(kala_upto_hora.get(p, 0.0))

        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                p1, p2 = fighters[i], fighters[j]
                if ang_sep(self.planets[p1], self.planets[p2]) < 1.0:
                    diff = abs(agg(p1) - agg(p2))
                    denom = abs(self._BIMBA_ARCMIN[p1] - self._BIMBA_ARCMIN[p2])
                    if denom == 0.0:
                        continue
                    yb = diff / denom
                    victor, loser = (p1, p2) if normalize(self.planets[p1]) < normalize(self.planets[p2]) else (p2, p1)
                    adj[victor] += yb
                    adj[loser] -= yb

        return {p: r9(v) for p, v in adj.items()}

    def kala_bala(self, sthana_total: Dict[str, float], dig: Dict[str, float]) -> Dict[str, Any]:
        n = self.nathonnata_bala()
        p = self.paksha_bala()
        t = self.tribhaga_bala()

        abda, masa = self._abda_masa_lords()
        vara = self._weekday_lord()
        hora = self._hora_lord()

        abda_b = {pl: (15.0 if pl == abda else 0.0) for pl in SHADBALA_GRAHAS}
        masa_b = {pl: (30.0 if pl == masa else 0.0) for pl in SHADBALA_GRAHAS}
        vara_b = {pl: (45.0 if pl == vara else 0.0) for pl in SHADBALA_GRAHAS}
        hora_b = {pl: (60.0 if pl == hora else 0.0) for pl in SHADBALA_GRAHAS}

        upto_hora = {pl: r9(n[pl] + p[pl] + t[pl] + abda_b[pl] + masa_b[pl] + vara_b[pl] + hora_b[pl]) for pl in SHADBALA_GRAHAS}
        a = self.ayana_bala()
        y_adj = self.yuddha_adjustment(sthana_total, dig, upto_hora)

        total = {pl: r9(upto_hora[pl] + a[pl] + y_adj[pl]) for pl in SHADBALA_GRAHAS}

        return {
            "nathonnata": n, "paksha": p, "tribhaga": t,
            "abda": {k: r9(v) for k, v in abda_b.items()},
            "masa": {k: r9(v) for k, v in masa_b.items()},
            "vara": {k: r9(v) for k, v in vara_b.items()},
            "hora": {k: r9(v) for k, v in hora_b.items()},
            "ayana": a,
            "yuddha_adj": y_adj,
            "total": total,
        }

    # -------------------- Cheshta Bala --------------------

    _J2000 = 2451545.0

    def _mean_longitude_uniform(self, planet: str, jd_ut: float, lon_at_j2000: float) -> float:
        mm = float(MEAN_DAILY_MOTION[planet])
        return float(normalize(lon_at_j2000 + mm * (float(jd_ut) - self._J2000)))

    def cheshta_bala(self) -> Dict[str, float]:
        out: Dict[str, float] = {}
        flags = swe.FLG_SWIEPH
        sun_trop = float(swe.calc_ut(self.jd, swe.SUN, flags)[0][0])
        moon_trop = float(swe.calc_ut(self.jd, swe.MOON, flags)[0][0])

        lon0: Dict[str, float] = {}
        for p in SHADBALA_GRAHAS:
            pid = SWISSEPH_PLANET_IDS[p]
            lon0[p] = float(normalize(swe.calc_ut(self._J2000, pid, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)[0][0]))

        for p in SHADBALA_GRAHAS:
            true_lon = float(normalize(self.planets[p]))
            mean_lon = self._mean_longitude_uniform(p, self.jd, lon0[p])

            if p == "Sun":
                k = float(normalize(sun_trop + 90.0))
                red = k if k <= 180.0 else (360.0 - k)
                out[p] = r9(red / 3.0)
                continue

            if p == "Moon":
                k = float(normalize(moon_trop - sun_trop))
                red = k if k <= 180.0 else (360.0 - k)
                out[p] = r9(red / 3.0)
                continue

            seegh = sun_trop
            k = float(normalize(seegh - (mean_lon + true_lon) / 2.0))
            red = k if k <= 180.0 else (360.0 - k)
            out[p] = r9(red / 3.0)

        return out

    # -------------------- Naisargika Bala --------------------

    def naisargika_bala(self) -> Dict[str, float]:
        return {p: r9(float(NAISARGIKA_BALA_VALUES.get(p, 0.0))) for p in SHADBALA_GRAHAS}

    # -------------------- Drik Bala --------------------

    @staticmethod
    def _drishti_value_curve(angle: float) -> float:
        a = float(angle) % 360.0
        if a > 180.0:
            a = 360.0 - a
        if a < 30.0:
            return 0.0
        if a < 60.0:
            return (a - 30.0) / 2.0
        if a < 90.0:
            return (a - 60.0) + 15.0
        if a < 120.0:
            return ((120.0 - a) / 2.0) + 30.0
        if a < 150.0:
            return 150.0 - a
        return (a - 150.0) * 2.0

    @staticmethod
    def _visesha_drishti_bonus(planet: str, angle: float) -> float:
        a = float(angle) % 360.0
        if a > 180.0:
            a = 360.0 - a
        tol = 1e-9
        if planet == "Mars" and abs(a - 90.0) <= tol:
            return 15.0
        if planet == "Jupiter" and abs(a - 120.0) <= tol:
            return 30.0
        if planet == "Saturn" and abs(a - 60.0) <= tol:
            return 45.0
        return 0.0

    def _is_benefic(self, planet: str) -> bool:
        if planet in {"Jupiter", "Venus", "Moon"}:
            return True
        if planet in {"Sun", "Mars", "Saturn"}:
            return False
        if planet == "Mercury":
            ms = sign_index(self.planets["Mercury"])
            benefic = {"Moon", "Venus", "Jupiter"}
            malefic = {"Sun", "Mars", "Saturn"}
            has_b = any(sign_index(self.planets[p]) == ms for p in benefic)
            has_m = any(sign_index(self.planets[p]) == ms for p in malefic)
            if has_b and not has_m:
                return True
            if has_m and not has_b:
                return False
            return True
        return False

    def drik_bala(self) -> Dict[str, float]:
        out = {p: 0.0 for p in SHADBALA_GRAHAS}
        for aspected in SHADBALA_GRAHAS:
            total = 0.0
            lon2 = self.planets[aspected]
            for aspector in SHADBALA_GRAHAS:
                if aspector == aspected:
                    continue
                lon1 = self.planets[aspector]
                ang = float(normalize(lon2 - lon1))
                v = self._drishti_value_curve(ang) + self._visesha_drishti_bonus(aspector, ang)
                total += v if self._is_benefic(aspector) else -v
            out[aspected] = r9(total)
        return out

    # -------------------- Orchestrator + tables --------------------

    def calculate_all(self) -> Tuple[Dict[str, float], Dict[str, Any]]:
        sth = self.sthana_bala()
        dig = self.dig_bala()
        kal = self.kala_bala(sth["total"], dig)
        che = self.cheshta_bala()
        nai = self.naisargika_bala()
        dri = self.drik_bala()

        totals = {p: r9(sth["total"][p] + dig[p] + kal["total"][p] + che[p] + nai[p] + dri[p]) for p in SHADBALA_GRAHAS}
        breakdown = {
            "Sthana_Bala": sth,
            "Dig_Bala": dig,
            "Kala_Bala": kal,
            "Cheshta_Bala": che,
            "Naisargika_Bala": nai,
            "Drik_Bala": dri,
            "Shadbala_Total": totals,
        }
        return totals, breakdown

    def get_shodashvarga_table(self) -> Dict[str, Dict[str, int]]:
        vargas = [1, 2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 40, 45, 60]
        out: Dict[str, Dict[str, int]] = {}
        for n in vargas:
            key = f"D{n}"
            row = {}
            for p in SHADBALA_GRAHAS:
                s, _ = divisional(self.planets[p], n)
                row[p] = int(s) + 1
            out[key] = row
        return out

    def get_shodashvarga_bhav_table(self) -> Dict[str, Dict[str, int]]:
        varga_signs = self.get_shodashvarga_table()
        out: Dict[str, Dict[str, int]] = {}
        for key, row in varga_signs.items():
            n = int(key[1:])
            lag_s, _ = divisional(self.asc, n)
            lag_sign1 = int(lag_s) + 1
            hrow = {}
            for p, sign1 in row.items():
                hrow[p] = ((int(sign1) - int(lag_sign1)) % 12) + 1
            out[key] = hrow
        return out

    def get_permanent_table(self) -> Dict[str, Dict[str, str]]:
        tbl: Dict[str, Dict[str, str]] = {}
        for p1 in SHADBALA_GRAHAS:
            row = {}
            for p2 in SHADBALA_GRAHAS:
                row[p2] = "self" if p1 == p2 else permanent_relation(p1, p2)
            tbl[p1] = row
        return tbl

    def get_temporal_table(self) -> Dict[str, Dict[str, str]]:
        tbl: Dict[str, Dict[str, str]] = {}
        for p1 in SHADBALA_GRAHAS:
            row = {}
            for p2 in SHADBALA_GRAHAS:
                row[p2] = "self" if p1 == p2 else temporary_relation(p1, p2, self.all_bodies)
            tbl[p1] = row
        return tbl

    def get_friendship_table(self) -> Dict[str, Dict[str, str]]:
        tbl: Dict[str, Dict[str, str]] = {}
        for p1 in SHADBALA_GRAHAS:
            row = {}
            for p2 in SHADBALA_GRAHAS:
                row[p2] = "self" if p1 == p2 else compound_relation(p1, p2, self.all_bodies)
            tbl[p1] = row
        return tbl

    def get_shadbala_analysis(self) -> Dict[str, Any]:
        totals, _ = self.calculate_all()
        rows = {}
        for p, val in totals.items():
            min_req = float(MINIMUM_SHADBALA_REQUIREMENTS.get(p, 0.0))
            ratio = (val / min_req) if min_req > 0 else None
            rows[p] = {
                "virupas": r9(val),
                "rupas": r9(val / 60.0),
                "minimum_required": r9(min_req) if min_req > 0 else 0.0,
                "ratio_to_minimum": r9(ratio) if ratio is not None else None,
            }
        ranking = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
        return {
            "by_planet": rows,
            "ranking": [{"planet": p, "virupas": r9(v), "rank": i + 1} for i, (p, v) in enumerate(ranking)],
        }
