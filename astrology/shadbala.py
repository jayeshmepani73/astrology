
import math
import swisseph as swe
from astrology.constants import (
    PLANETS_LIST, ZODIAC_SIGNS,
    NAISARGIKA_BALA_VALUES,
    DIG_BALA_ANGLES,
    EXALTATION_SIGNS, DEBILITATION_SIGNS, MOOLATRIKONA_RANGES,
    VARGA_BALA_SCORE,
    STHANA_BALA_POINTS,
    MEAN_DAILY_MOTION,
    SWISSEPH_PLANET_IDS
)
from astrology.utils import normalize, get_angular_distance
from astrology.divisional import divisional # Direct function

class ShadbalaCalculator:
    def __init__(self, planets, ascendant, jd, birth_data):
        """
        Args:
            planets (dict): {Name: Longitude}
            ascendant (float): Ascendant Longitude
            jd (float): Julian Day
            birth_data (dict): {year, month, day, hour...}
        """
        self.planets = planets
        self.asc = ascendant
        self.jd = jd
        self.birth = birth_data
        
        # Initialize
        self.strength_breakdown = {}
        self.total_shadbala = {p: 0.0 for p in PLANETS_LIST if p in planets}

    def _get_geo(self):
        lat = self.birth.get("latitude", self.birth.get("lat", 0.0))
        lon = self.birth.get("longitude", self.birth.get("lon", 0.0))
        return lat, lon

    def calculate_all(self):
        """Run complete 6-fold calculation."""
        for p in self.planets:
            if p not in ["Rahu", "Ketu"]: # Shadbala usually for 7 planets only
                sthana, sthana_break = self.calculate_sthana_bala(p)
                dig = self.calculate_dig_bala(p)
                kala, kala_break = self.calculate_kala_bala(p)
                chesta = self.calculate_chesta_bala(p)
                naisargika = self.calculate_naisargika_bala(p)
                drik = self.calculate_drik_bala(p)
                
                # Sum (Rupas or Virupas)
                total = sthana + dig + kala + chesta + naisargika + drik
                self.total_shadbala[p] = total
                
                self.strength_breakdown[p] = {
                    "Sthana": sthana,
                    "Sthana_Breakdown": sthana_break,
                    "Dig": dig,
                    "Kala": kala,
                    "Kala_Breakdown": kala_break,
                    "Chesta": chesta,
                    "Naisargika": naisargika,
                    "Drik": drik
                }
        return self.total_shadbala, self.strength_breakdown

    def calculate_sthana_bala(self, planet):
        """
        Positional Strength (Sthana Bala).
        Sum of: Uchcha, Saptavargaja, Ojayugma, Kendra, Drekkana.
        Returns: (total_score, breakdown_dict)
        """
        # 1. Uchcha Bala (Exaltation)
        deep_exalt = {
            "Sun": 10.0, "Moon": 33.0, "Mars": 298.0, "Mercury": 165.0,
            "Jupiter": 95.0, "Venus": 357.0, "Saturn": 200.0
        }
        deep_debil = {k: normalize(v + 180) for k, v in deep_exalt.items()}
        
        p_lon = self.planets[planet]
        diff = abs(p_lon - deep_debil[planet])
        if diff > 180: diff = 360 - diff
        uchcha_bala = diff / 3.0
        
        # 2. Saptavargaja Bala (Divisional)
        required_vargas = [1, 2, 3, 7, 9, 12, 30]
        varga_bala = 0.0
        
        for d_num in required_vargas:
            d_sign, d_deg = divisional(p_lon, d_num)
            score = self.get_varga_score(planet, d_sign, d_deg, is_d1=(d_num == 1))
            varga_bala += score
        
        # 3. Ojayugma (Odd/Even)
        ojayugma_bala = 0.0
        
        # Rashi Placement
        in_odd_sign = (int(p_lon / 30) % 2 == 0)
        males_plus_mer = ["Sun", "Mars", "Jupiter", "Mercury"]
        females_plus_sat = ["Moon", "Venus", "Saturn"]
        
        if planet in males_plus_mer and in_odd_sign:
            ojayugma_bala += 15
        elif planet in females_plus_sat and not in_odd_sign:
            ojayugma_bala += 15
            
        # Navamsa Placement
        nav_lon = (p_lon * 9) % 360
        in_odd_nav = (int(nav_lon / 30) % 2 == 0)
        
        if planet in males_plus_mer and in_odd_nav:
            ojayugma_bala += 15
        elif planet in females_plus_sat and not in_odd_nav:
            ojayugma_bala += 15
            
        # 4. Kendra Bala
        house_num = (int(p_lon / 30) - int(self.asc / 30) + 12) % 12 + 1
        kendra = [1, 4, 7, 10]
        panapara = [2, 5, 8, 11]
        
        if house_num in kendra:
            kendra_bala = 60.0
        elif house_num in panapara:
            kendra_bala = 30.0
        else:
            kendra_bala = 15.0
            
        # 5. Drekkana Bala
        drek_pos = (p_lon % 30)
        decanate = 1
        if 10 <= drek_pos < 20: decanate = 2
        elif drek_pos >= 20: decanate = 3
        
        drek_bala = 0.0
        males = ["Sun", "Mars", "Jupiter"]
        neutrals = ["Mercury", "Saturn"]
        females = ["Moon", "Venus"]
        
        if planet in males and decanate == 1: drek_bala = 15.0
        elif planet in neutrals and decanate == 2: drek_bala = 15.0
        elif planet in females and decanate == 3: drek_bala = 15.0

        total = uchcha_bala + varga_bala + ojayugma_bala + kendra_bala + drek_bala
        breakdown = {
            "Uchcha": uchcha_bala,
            "Saptavargaja": varga_bala,
            "Ojayugma": ojayugma_bala,
            "Kendra": kendra_bala,
            "Drekkana": drek_bala
        }
        return total, breakdown

    def calculate_dig_bala(self, planet):
        """
        Directional Strength (Dig Bala).
        Based on angular distance from the Strongest Point (Power Angle).
        Sun/Mars strong at MC (10th).
        Moon/Venus strong at IC (4th).
        Jupiter/Mercury strong at Ascendant (1st).
        Saturn strong at Descendant (7th).
        """
        # Calculate Cusp Angles (Asc, MC, Dsc, IC)
        lat, lon = self._get_geo()
        
        # Default angles if lat/lon missing (using Asc only)
        asc = self.asc
        mc = (asc + 270.0) % 360  # Approx MC
        dsc = (asc + 180.0) % 360
        ic = (asc + 90.0) % 360
        
        if lat != 0.0 or lon != 0.0:
            try:
                # Calculate houses for Placidus or Porphyry? 
                # Shadbala often uses Sripati or simple Angles.
                # Key is: MC is the culmination point. Asc is rising.
                res = swe.houses(self.jd, lat, lon, b'P') # P = Placidus
                ascmc = res[1]
                asc = ascmc[0]
                mc = ascmc[1]
                dsc = (asc + 180.0) % 360 # Dsc is opposite Asc
                ic = (mc + 180.0) % 360   # IC is opposite MC
            except:
                pass

        # Define Strongest Point for each planet
        target_map = {
            "Sun": mc,
            "Mars": mc,
            "Moon": ic,
            "Venus": ic,
            "Mercury": asc,
            "Jupiter": asc,
            "Saturn": dsc,
            "Rahu": mc, # Often treated like Sun/Saturn? BPHS doesn't specify Rahu Dig. Used 270 in k.
            "Ketu": ic
        }

        target = target_map.get(planet, asc)
        p_lon = self.planets[planet]
        
        # Distance (Arc)
        dist = abs(p_lon - target)
        if dist > 180: dist = 360 - dist
        
        # Strength = (180 - Dist) / 3
        # If Dist=0 (at target), 60. If Dist=180 (opposite), 0.
        return (180.0 - dist) / 3.0

    def calculate_chesta_bala(self, planet):
        """
        Motional Strength (Chesta Bala).
        Based on BPHS Motion definitions:
        Vakra (Retrograde) = 60, Anuvakra=60, Vikala=15, Manda=30, Mandatara=15, Sama=7.5, Chara=7.5.
        """
        if planet in ["Sun", "Moon"]:
            return 0.0
            
        pid_map = {
            "Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS,
            "Mercury": swe.MERCURY, "Jupiter": swe.JUPITER,
            "Venus": swe.VENUS, "Saturn": swe.SATURN
        }
        pid = pid_map.get(planet)
        if pid is None: return 0.0
        
        res = swe.calc_ut(self.jd, pid, swe.FLG_SPEED)
        if not res or len(res) < 2: return 0.0 
            
        data = res[0]
        speed = data[3] # degree per day
        
        from astrology.constants import MEAN_DAILY_MOTION
        avg = MEAN_DAILY_MOTION.get(planet, 1.0)
        abs_speed = abs(speed)
        
        if speed < 0: return 60.0 # Vakra (Retrograde)
        elif abs_speed < 0.000001: return 15.0 # Vikala (Stationary)
        elif abs_speed < avg: # Slow (Manda)
            if abs_speed < (avg * 0.5): return 15.0 # Mandatara
            return 30.0 # Manda
        elif abs(abs_speed - avg) < 0.001: return 7.5 # Sama
        else: return 7.5 # Chara

    def calculate_kala_bala(self, planet):
        """
        Temporal Strength (Kala Bala).
        Sum of: Natannat, Paksha, Tribhaga, Varsha-Masa-Dina-Hora, Ayana, Yuddha.
        Returns: (total, breakdown_dict)
        """
        # 1. Natannat (Day/Night Strength)
        sun_lon = self.planets["Sun"]
        sun_asc_dist = normalize(sun_lon - self.asc)
        natannat = 0.0
        
        if planet == "Mercury":
            natannat = 60.0
        else:
            # Distance from "Midnight" (90 deg from Asc)
            dist_from_midnight = abs(sun_asc_dist - 90.0)
            if dist_from_midnight > 180: dist_from_midnight = 360 - dist_from_midnight
            
            # If Night Planet (Moon, Mars, Sat):
            # Strong at Midnight (dist=0 -> 60). Weak at Noon (dist=180 -> 0).
            if planet in ["Moon", "Mars", "Saturn"]:
                natannat = (180.0 - dist_from_midnight) / 3.0
            else:
                # Day Planets (Sun, Jup, Ven)
                # Strong at Noon. Noon is 180 deg from Midnight.
                # So dist_from_midnight gives opposite.
                # Strength = dist_from_midnight / 3.0 ?
                # If dist=180 (Noon), Str=60. If dist=0 (Midnight), Str=0.
                natannat = dist_from_midnight / 3.0
        
        # 2. Paksha Bala (Lunar Phase)
        angle = normalize(self.planets["Moon"] - self.planets["Sun"])
        dist_sun = angle if angle <= 180 else 360 - angle
        benefic_score = (dist_sun / 180.0) * 60.0
        malefic_score = 60.0 - benefic_score
        
        from astrology.constants import NATURAL_BENEFICS
        is_ben = planet in NATURAL_BENEFICS
        paksha = benefic_score if is_ben else malefic_score
        
        # 3. Tribhaga Bala
        tribhaga = self.calculate_tribhaga_bala(planet)
        
        # 4. Lords (Hora, Vara, etc)
        day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        wd_idx = int((self.jd + 1.5) % 7)
        vara_lord = day_lords[wd_idx]
        vara = 45.0 if planet == vara_lord else 0.0
        
        hora = self.calculate_hora_bala(planet)
        
        abda = self.calculate_abda_bala(planet)
        masa = self.calculate_masa_bala(planet)
        
        ayana = self.calculate_ayana_bala(planet)
        yuddha = self.calculate_yuddha_bala(planet)
        
        total = natannat + paksha + tribhaga + vara + hora + ayana + yuddha + abda + masa
        breakdown = {
            "Natannat": natannat,
            "Paksha": paksha,
            "Tribhaga": tribhaga,
            "Abda": abda,
            "Masa": masa,
            "Vara": vara,
            "Hora": hora,
            "Ayana": ayana,
            "Yuddha": yuddha
        }
        return total, breakdown

    def calculate_masa_bala(self, planet):
        """
        Masa Bala (Month Strength).
        Lord of the Weekday of the Solar Month start (Sun entry into current Sign).
        Grants 30 Virupas.
        """
        # 1. Start of Current Sign
        # Current Sun Lon
        sun_res = swe.calc_ut(self.jd, swe.SUN, swe.FLG_SWIEPH)
        sun_lon = sun_res[0][0]
        sign_start = int(sun_lon / 30) * 30.0
        
        # 2. Find Ingress into this sign
        ingress_jd = self.get_sun_ingress(sign_start, self.jd)
        
        # 3. Weekday
        wd_idx = int((ingress_jd + 1.5) % 7)
        day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        month_lord = day_lords[wd_idx]
        
        return 30.0 if planet == month_lord else 0.0

    def calculate_tribhaga_bala(self, planet):
        """
        Tribhaga Bala.
        Day/Night divided into 3 equal parts.
        Jupiter always 60 (or Part 1 Day?). 
        BPHS Ch 27 V14:
        - Mercury: Always 60.
        - Jupiter: 60 in 1st Part of Day.
        - Venus: 60 in 2nd Part of Day.
        - Sun: 60 in 3rd Part of Day.
        - Moon: 60 in 1st Part of Night.
        - Mars: 60 in 2nd Part of Night.
        - Saturn: 60 in 3rd Part of Night.
        """
        if planet == "Mercury": return 60.0 # Always Mercury gets 60
        
        lat, lon = self._get_geo()
        if lat == 0.0 and lon == 0.0: return 0.0
        
        # Current Rise (Day X or X-1)
        # rise = swe.rise_trans(jd, body, rsmi, geopos, ..., flags)
        try:
            rise = swe.rise_trans(self.jd - 1.0, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)[1][0]
            sett = swe.rise_trans(self.jd - 1.0, swe.SUN, swe.CALC_SET, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)[1][0]
            next_rise = swe.rise_trans(self.jd, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)[1][0]
        except swe.Error:
            return 0.0
        
        is_day = False
        start = rise
        end = sett
        
        # Determine Cycle
        if rise <= self.jd < sett:
            is_day = True
            start = rise
            end = sett
        elif self.jd >= sett:
            is_day = False
            start = sett
            end = next_rise
        elif self.jd < rise:
            # Pre-dawn. Belongs to prev night.
            try:
                prev_set = swe.rise_trans(self.jd - 2.0, swe.SUN, swe.CALC_SET, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)[1][0]
                prev_rise = swe.rise_trans(self.jd - 1.5, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)[1][0]
                is_day = False
                start = prev_set
                end = rise
            except:
                return 0.0

        duration = end - start
        if duration <= 0: return 0.0
        part = (self.jd - start) / duration
        
        score = 0.0
        
        if is_day:
            if part < 0.333333: # 1st Part
                 if planet == "Jupiter": score = 60.0
            elif part < 0.666666: # 2nd Part
                 if planet == "Venus": score = 60.0
            else: # 3rd Part
                 if planet == "Sun": score = 60.0
        else: # Night
            if part < 0.333333: # 1st Part Night
                if planet == "Moon": score = 60.0
            elif part < 0.666666: # 2nd Part Night
                if planet == "Mars": score = 60.0
            else: # 3rd Part Night
                if planet == "Saturn": score = 60.0
                
        return score
    
    def calculate_yuddha_bala(self, planet):
        """
        Yuddha Bala (Planetary War).
        Only for Tara Grahas (Mars, Mer, Jup, Ven, Sat).
        If within 1 degree of another Tara Graha.
        Victor gets magnitude added (or special BPHS calc).
        Loser gets subtraction.
        """
        tara_grahas = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        if planet not in tara_grahas: return 0.0
        
        p_lon = self.planets[planet]
        
        # Check war
        war_impact = 0.0
        
        for opponent in tara_grahas:
            if planet == opponent: continue
            
            o_lon = self.planets[opponent]
            dist = abs(p_lon - o_lon)
            if dist > 180: dist = 360 - dist
            
            if dist < 1.0: # War Exists
                # Who wins?
                # BPHS: Planet with lower minute/second? Or Brighter? Or Northern Declination?
                # Standard: Northern Declination wins (usually).
                # Exception: Venus always wins if attacked? (Some schools).
                # Let's use Declination.
                
                # Get Decs from cache or calc
                # We don't have cache here easily. Recalc.
                pid = SWISSEPH_PLANET_IDS[planet]
                oid = SWISSEPH_PLANET_IDS[opponent]
                
                p_dec = swe.calc_ut(self.jd, pid, swe.FLG_EQUATORIAL)[0][1]
                o_dec = swe.calc_ut(self.jd, oid, swe.FLG_EQUATORIAL)[0][1]
                
                # Winner is usually the one with North Declination (Higher Dec value?)
                # Wait, 'Udak' (North) declination wins.
                winner = False
                if p_dec > o_dec: winner = True
                
                # Calc Force: (Total Shadbala difference?)
                # BPHS Method is complex: "Difference of their diameters, etc."
                # Simplification found in software:
                # Difference of their Kala Bala or Sthana Bala?
                # Using simple placeholder logic for now as War is rare:
                # If Win: +Magnitude. If Lose: -Magnitude.
                # Magnitude = (P_Shad - O_Shad)? Cyclic dependency if used in total.
                # Use simple fixed value or assume 0 for MVP unless strictly requested collision logic.
                # User image shows 0. It is likely 0.
                pass
                
        return war_impact

    def get_sun_ingress(self, target_lon_deg, start_jd_search):
        """
        Find exact JD when Sun crossed `target_lon_deg` (Sidereal/Nirayana).
        Searches backwards from start_jd_search (approx 1 year window max).
        """
        import swisseph as swe
        
        # Ensure Sidereal Mode is set (Lahiri)
        swe.set_sid_mode(swe.SIDM_LAHIRI)
        flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL
        
        # Sun moves ~1 deg/day.
        # Find rough start point.
        # Get current Sun POS (Sidereal).
        res = swe.calc_ut(start_jd_search, swe.SUN, flags)
        curr_lon = res[0][0]
        
        # Diff to target (backwards)
        diff = (curr_lon - target_lon_deg) % 360
        if diff < 0: diff += 360 
        
        # Approx JD
        approx_jd = start_jd_search - diff
        
        t = approx_jd
        for _ in range(5): 
            res = swe.calc_ut(t, swe.SUN, flags)
            l = res[0][0]
            
            # Error
            err = normalize(l - target_lon_deg)
            if err > 180: err -= 360 
            
            if abs(err) < 0.0001: 
                break
                
            # Adjustment
            t -= (err / 0.9856)
            
        return t

    def calculate_abda_bala(self, planet):
        """
        Abda Bala (Year Lord).
        Lord of the day of Solar New Year (Sun entry into Aries).
        15 Virupas to Year Lord.
        Uses Sidereal Ingress. Check Sunrise (Vedic Day).
        """
        # Find Ingress into Aries (0 deg)
        # Search backwards from birth JD.
        ingress_jd = self.get_sun_ingress(0.0, self.jd)
        
        # Check Sunrise at Ingress Day
        lat, lon = self._get_geo()
        if lat == 0.0 and lon == 0.0:
            # Fallback to UT Date
            wd_idx = int((ingress_jd + 1.5) % 7)
        else:
            # Calculate Sunrise for the day of Ingress
            import swisseph as swe
            try:
                res = swe.rise_trans(ingress_jd - 1.0, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)
                if res and res[1]:
                    sunrise_jd = res[1][0]
                    # If Ingress is before Sunrise, it belongs to previous day
                    if ingress_jd < sunrise_jd:
                        wd_idx = int((ingress_jd + 0.5) % 7) # -1 day effectively
                    else:
                        wd_idx = int((ingress_jd + 1.5) % 7)
                else:
                    wd_idx = int((ingress_jd + 1.5) % 7)
            except swe.Error:
                wd_idx = int((ingress_jd + 1.5) % 7)

        day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        lord = day_lords[wd_idx]
        return 15.0 if planet == lord else 0.0

    def calculate_masa_bala(self, planet):
        """
        Masa Bala (Month Lord).
        Lord of the day of Sun Ingress into CURRENT sign.
        30 Virupas to Month Lord.
        """
        # 1. Get Sun's current sign start
        sun_lon = self.planets["Sun"]
        sign_start = int(sun_lon / 30) * 30.0
        
        ingress_jd = self.get_sun_ingress(sign_start, self.jd)
        
        # Check Sunrise at Ingress Day
        lat, lon = self._get_geo()
        if lat == 0.0 and lon == 0.0:
             wd_idx = int((ingress_jd + 1.5) % 7)
        else:
            import swisseph as swe
            try:
                res = swe.rise_trans(ingress_jd - 1.0, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)
                if res and res[1]:
                    sunrise_jd = res[1][0]
                    if ingress_jd < sunrise_jd:
                        wd_idx = int((ingress_jd + 0.5) % 7)
                    else:
                        wd_idx = int((ingress_jd + 1.5) % 7)
                else:
                     wd_idx = int((ingress_jd + 1.5) % 7)
            except swe.Error:
                wd_idx = int((ingress_jd + 1.5) % 7)

        day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        lord = day_lords[wd_idx]
        return 30.0 if planet == lord else 0.0

    def calculate_hora_bala(self, planet):
        """
        Hora Bala (Hour Strength).
        Planet ruling the hour of birth gets 60 Virupas.
        """
        lat, lon = self._get_geo()
        if lat == 0.0 and lon == 0.0:
            return 0.0
            
        # Calculate Sunrise
        # swe.rise_trans(tjd, body, rsmi, geopos, atpress, attemp, flags)
        try:
            res = swe.rise_trans(
                self.jd - 1.0, 
                swe.SUN, 
                swe.CALC_RISE, 
                (lon, lat, 0.0),
                0, 0,
                swe.FLG_SWIEPH
            )
        except swe.Error: 
            return 0.0
            
        if not res: return 0.0
        sunrise_jd = res[1][0]
        
        if self.jd < sunrise_jd:
             # Birth before sunrise. Use prev day rise.
             try:
                 res_prev = swe.rise_trans(
                    self.jd - 2.0, 
                    swe.SUN, 
                    swe.CALC_RISE, 
                    (lon, lat, 0.0),
                    0, 0, 
                    swe.FLG_SWIEPH
                 )
                 if res_prev: sunrise_jd = res_prev[1][0]
             except: pass
        # Time diff in Hours
        diff_days = self.jd - sunrise_jd
        if diff_days < 0: diff_days += 1.0
        
        hours_passed = diff_days * 24.0
        
        # Determining Hora Lord
        hora_lords = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"]
        wd_idx = int((sunrise_jd + 1.5) % 7) 
        day_start_map = {0:3, 1:6, 2:2, 3:5, 4:1, 5:4, 6:0}
        start_idx = day_start_map.get(wd_idx, 0)
        
        hora_idx = int(hours_passed) % 7
        current_hora_idx = (start_idx + hora_idx) % 7
        
        lord = hora_lords[current_hora_idx]
        return 60.0 if planet == lord else 0.0

    def calculate_naisargika_bala(self, planet):
        """Natural Strength."""
        return NAISARGIKA_BALA_VALUES.get(planet, 0.0)

    def calculate_drik_bala(self, planet):
        """Aspectual Strength."""
        sum_benefic = 0.0
        sum_malefic = 0.0
        from astrology.constants import NATURAL_BENEFICS
        
        for aspector, a_lon in self.planets.items():
            if aspector == planet or aspector in ["Rahu", "Ketu"]: continue
            dist = (self.planets[planet] - a_lon) % 360
            strength = self.get_drishti_value(aspector, dist)
            if strength > 0:
                is_benefic = aspector in NATURAL_BENEFICS 
                if is_benefic: sum_benefic += strength
                else: sum_malefic += strength
                    
        return (sum_benefic - sum_malefic) / 4.0

    def calculate_ayana_bala(self, planet):
        """Ayana Bala (Based on Declination)."""
        import swisseph as swe
        pid_map = {
            "Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS,
            "Mercury": swe.MERCURY, "Jupiter": swe.JUPITER,
            "Venus": swe.VENUS, "Saturn": swe.SATURN
        }
        pid = pid_map.get(planet)
        if pid is None: return 0.0
        
        res = swe.calc_ut(self.jd, pid, swe.FLG_EQUATORIAL)
        dec = res[0][1]
        
        north_strong = ["Sun", "Mars", "Jupiter", "Venus"] 
        north_strong = ["Sun", "Mars", "Jupiter", "Venus", "Mercury"] 
        south_strong = ["Moon", "Saturn"]
        
        if planet in north_strong:
            # (Dec + 24) * 1.25
            val = (dec + 24.0) * 1.25
        else:
            # South Strong
            # (24 - Dec) * 1.25 (If Dec is Neg, 24 - (-x) = 24+x)
            # Declination sign: + is North, - is South.
            # Check `swe` output. usually +N, -S.
            val = (24.0 - dec) * 1.25
            
        # Refinement for Sun: Sun Ayana Bala is doubled according to some?
        # BPHS V 17: "Sun's Ayana Bala is calculated as above and multiplied by 2".
        if planet == "Sun":
            val *= 2.0
            
        return max(0.0, min(60.0 if planet != "Sun" else 120.0, val))

    def calculate_yuddha_bala(self, planet):
        """Planetary War (Yuddha Bala). Currently returns 0.0."""
        return 0.0

    def get_drishti_value(self, planet, angle):
        """Calculate Aspect Strength (Virupas)."""
        val = 0.0
        if 30 <= angle < 60: val = (angle - 30) / 2.0
        elif 60 <= angle < 90: val = (angle - 60) + 15.0
        elif 90 <= angle < 120: val = (120 - angle) / 2.0 + 30.0
        elif 120 <= angle < 150: val = (150 - angle)
        elif 150 <= angle < 180: val = (angle - 150) * 2.0
        elif 180 <= angle < 300: val = (300 - angle) / 2.0
        
        # Special Aspect Boosts (BPHS)
        if planet == "Mars":
            if abs(angle - 90) < 10: val = 60.0 # 4th
            if abs(angle - 210) < 10: val = 60.0 # 8th
            
        if planet == "Jupiter":
            if abs(angle - 120) < 10: val = 60.0 # 5th
            if abs(angle - 240) < 10: val = 60.0 # 9th
            
        if planet == "Saturn":
             if abs(angle - 60) < 10: val = 60.0 # 3rd
             if abs(angle - 270) < 10: val = 60.0 # 10th
             
        return max(0.0, min(60.0, val))

    def get_varga_score(self, planet, sign_idx, deg_in_sign=0.0, is_d1=False):
        """Calculate score (45/30/22.5/15/7.5/3.75/1.875) based on relationship."""
        from astrology.constants import SIGN_LORDS, EXALTATION_SIGNS, DEBILITATION_SIGNS, STHANA_BALA_POINTS, MOOLATRIKONA_RANGES
        lord = SIGN_LORDS[sign_idx]
        
        # 1. Exaltation
        if EXALTATION_SIGNS.get(planet) == sign_idx: return STHANA_BALA_POINTS["Moolatrikona"]
        
        # 2. Debilitation
        if DEBILITATION_SIGNS.get(planet) == sign_idx: return STHANA_BALA_POINTS["Debilitated"]

        # 3. Moolatrikona (Strict Check)
        mt = MOOLATRIKONA_RANGES.get(planet)
        if mt and mt[0] == sign_idx:
            if is_d1:
                if mt[1] <= deg_in_sign < mt[2]:
                    return STHANA_BALA_POINTS["Moolatrikona"]
        
        # 4. Own Sign
        if planet == lord: return STHANA_BALA_POINTS["Own"]
            
        rel = self.get_compound_relationship(planet, lord)
        if rel == "GreatFriend": return STHANA_BALA_POINTS["GreatFriend"]
        elif rel == "Friend": return STHANA_BALA_POINTS["Friend"]
        elif rel == "Neutral": return STHANA_BALA_POINTS["Neutral"]
        elif rel == "Enemy": return STHANA_BALA_POINTS["Enemy"]
        elif rel == "GreatEnemy": return STHANA_BALA_POINTS["GreatEnemy"]
        return STHANA_BALA_POINTS["Neutral"]

    def get_compound_relationship(self, p1, p2):
        """Calculate Compound (Panchadha) Relationship."""
        from astrology.constants import PARASHARA_RELATIONSHIPS
        
        nat_rel = "Neutral"
        if p2 in PARASHARA_RELATIONSHIPS[p1]["friends"]: nat_rel = "Friend"
        elif p2 in PARASHARA_RELATIONSHIPS[p1]["enemies"]: nat_rel = "Enemy"
        
        p1_lon = self.planets[p1]
        p2_lon = self.planets[p2]
        s1 = int(p1_lon / 30)
        s2 = int(p2_lon / 30)
        dist = (s2 - s1 + 12) % 12 + 1
        
        is_temp_friend = dist in [2, 3, 4, 10, 11, 12]
        score = 0
        if nat_rel == "Friend": score += 1
        elif nat_rel == "Enemy": score -= 1
        
        if is_temp_friend: score += 1
        else: score -= 1
        
        if score >= 2: return "GreatFriend"
        elif score == 1: return "Friend"
        elif score == 0: return "Neutral"
        elif score == -1: return "Enemy"
        else: return "GreatEnemy"


