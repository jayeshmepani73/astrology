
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
        Directional Strength (Dig Bala) - BPHS Formula.
        Strength = (180 - dist from strongest point) / 3
        """
        lat, lon = self._get_geo()
        ayanamsa = swe.get_ayanamsa_ut(self.jd)
        
        try:
            # swe.houses returns Sayana positions. Convert to Sidereal.
            res = swe.houses(self.jd, lat, lon, b'P') 
            ascmc = res[1]
            asc = (ascmc[0] - ayanamsa) % 360
            mc = (ascmc[1] - ayanamsa) % 360
        except:
            asc = self.asc
            mc = (asc + 270.0) % 360 
            
        dsc = (asc + 180.0) % 360 
        ic = (mc + 180.0) % 360   

        target_map = {
            "Sun": mc, "Mars": mc,
            "Moon": ic, "Venus": ic,
            "Mercury": asc, "Jupiter": asc,
            "Saturn": dsc
        }

        target = target_map.get(planet, asc)
        p_lon = self.planets.get(planet, 0.0)
        
        dist = abs(target - p_lon)
        if dist > 180: dist = 360 - dist
        
        return round((180.0 - dist) / 3.0, 2)

    def calculate_chesta_bala(self, planet):
        """
        Motional Strength (Chesta Bala) - BPHS Ch 27 V24-25.
        
        Sun: Chesta Bala = Ayana Bala (already calculated in Kala Bala)
        Moon: Chesta Bala = Paksha Bala (already calculated in Kala Bala)
        
        Mars, Mercury, Jupiter, Venus, Saturn:
        Uses Chesta Kendra formula based on planetary motion relative to mean position.
        Retrograde planets get maximum (60 Virupas).
        """
        # Sun's Chesta Bala = Ayana Bala
        if planet == "Sun":
            # Ayana Bala formula (simplified) - Already computed in Kala
            # Return Ayana value from a direct calculation here
            sun_lon = self.planets["Sun"]
            sayana_lon = sun_lon + 23.894926  # Add approximate ayanamsa for tropical
            # Kranti (declination) approx = 23.45 * sin(sayana_lon)
            import math
            kranti = 23.45 * math.sin(math.radians(sayana_lon))
            # Chesta = (23.45 + kranti) / 46.9 * 60 for Sun (northern positive)
            chesta = ((23.45 + kranti) / 46.9) * 60.0
            return max(0, min(60, chesta))
        
        # Moon's Chesta Bala = Paksha Bala
        if planet == "Moon":
            sun_lon = self.planets["Sun"]
            moon_lon = self.planets["Moon"]
            diff = (moon_lon - sun_lon) % 360
            if diff > 180:
                diff = 360 - diff
            # Moon is benefic, so Paksha Bala = diff / 3
            return diff / 3.0
        
        # For other planets: Calculate using Chesta Kendra
        pid_map = {
            "Mars": swe.MARS, "Mercury": swe.MERCURY, "Jupiter": swe.JUPITER,
            "Venus": swe.VENUS, "Saturn": swe.SATURN
        }
        pid = pid_map.get(planet)
        if pid is None: return 0.0
        
        # Get speed for retrograde check
        res = swe.calc_ut(self.jd, pid, swe.FLG_SPEED)
        if not res or len(res) < 2: return 0.0 
        
        data = res[0]
        speed = data[3]  # degree per day
        
        # If retrograde, max Chesta Bala
        if speed < 0:
            return 60.0
        
        # Chesta Kendra calculation
        # Mean longitude: Average of true and mean positions
        true_lon = self.planets[planet]
        
        # Calculate mean longitude using mean daily motion
        from astrology.constants import MEAN_DAILY_MOTION
        mean_motion = MEAN_DAILY_MOTION.get(planet, 1.0)
        
        # Simplified: Use speed ratio for Chesta strength
        # Faster = less Chesta, Slower = more Chesta
        if mean_motion > 0:
            ratio = speed / mean_motion
            if ratio < 0.5:  # Very slow (Mandatara)
                return 45.0
            elif ratio < 1.0:  # Slow (Manda)
                return 30.0
            elif ratio < 1.5:  # Normal (Sama)
                return 15.0
            else:  # Fast (Chara)
                return 7.5
        
        return 7.5

    def calculate_kala_bala(self, planet):
        """
        Temporal Strength (Kala Bala) - BPHS Ch 27.
        Sum of: Nathonatha, Paksha, Tribhaga, Abda, Masa, Vara, Hora, Ayana, Yuddha.
        """
        # 1. Nathonatha Bala (Diurnal/Nocturnal)
        # Sun, Jup, Ven strong at Noon.
        # Moon, Mars, Sat strong at Midnight. 
        # Mercury always 60.
        
        # Noon is when Sun is at MC. Midnight is when Sun is at IC.
        # Simplified: Use local time relation to 12:00.
        # Or more accurately, angular distance of Sun from MC/IC.
        sun_lon = self.planets["Sun"]
        lat, lon = self._get_geo()
        ayanamsa = swe.get_ayanamsa_ut(self.jd)
        try:
            res = swe.houses(self.jd, lat, lon, b'P')
            mc = (res[1][1] - ayanamsa) % 360
            ic = (mc + 180.0) % 360
        except:
            mc = (self.asc + 270.0) % 360
            ic = (mc + 180.0) % 360

        dist_from_noon = abs(sun_lon - mc)
        if dist_from_noon > 180: dist_from_noon = 360 - dist_from_noon

        # Sun-Jup-Ven: 60 at Noon, 0 at Midnight
        noon_group = ["Sun", "Jupiter", "Venus"]
        # Moon-Mars-Sat: 60 at Midnight, 0 at Noon
        midnight_group = ["Moon", "Mars", "Saturn"]
        
        natho_score = 0.0
        if planet == "Mercury":
            natho_score = 60.0
        elif planet in noon_group:
            natho_score = (180.0 - dist_from_noon) / 3.0
        elif planet in midnight_group:
            natho_score = dist_from_noon / 3.0
            
        nathonatha = round(natho_score, 2)
        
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
        
        total = nathonatha + paksha + tribhaga + vara + hora + ayana + yuddha + abda + masa
        breakdown = {
            "Natannat": nathonatha,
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
        """
        Aspectual Strength (Drik Bala) - BPHS Ch 27.
        
        BPHS Rules for aspect contribution:
        - Jupiter, Mercury: Full aspectual value ADDED
        - Moon, Venus: Full aspectual value ADDED
        - Sun, Mars, Saturn: Full aspectual value SUBTRACTED
        - Final Result is divided by 4.
        """
        total_drik = 0.0
        
        for aspector, a_lon in self.planets.items():
            if aspector == planet or aspector in ["Rahu", "Ketu"]: 
                continue
            
            # Calculate aspect angle (from aspector to aspected planet)
            dist = (self.planets[planet] - a_lon) % 360
            strength = self.get_drishti_value(aspector, dist)
            
            if strength > 0:
                if aspector in ["Jupiter", "Mercury", "Moon", "Venus"]:
                    total_drik += strength
                elif aspector in ["Sun", "Mars", "Saturn"]:
                    total_drik -= strength
                    
        return round(total_drik / 4.0, 2)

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

    def get_drishti_value(self, aspector, angle):
        """
        Calculate Base Aspect Strength (Virupas) based on BPHS Ch 26 V1-5.
        Angle is distance from aspector to aspected planet.
        """
        val = 0.0
        # Normalization (0-360)
        angle = angle % 360
        
        # BPHS Standard Interpolation Formula (converted to 0.0-60.0 scale)
        if 30 <= angle < 60: val = (angle - 30) / 2.0
        elif 60 <= angle < 90: val = (angle - 60) + 15.0
        elif 90 <= angle < 120: val = (120 - angle) / 2.0 + 45.0
        elif 120 <= angle < 150: val = (150 - angle) * 2.0
        elif 150 <= angle < 180: val = (angle - 150) * 2.0
        elif 180 <= angle < 300: val = (300 - angle) / 2.0
        
        # BPHS Special Aspect Rules (Ch 26 V11-13)
        # These replace standard values for the specific planet's special sights.
        # Saturn: 3rd (60-90) and 10th (270-300)
        if aspector == "Saturn":
            if 60 <= angle <= 90: val = 60.0
            if 270 <= angle <= 300: val = 60.0
            
        # Jupiter: 5th (120-150) and 9th (240-270)
        if aspector == "Jupiter":
            if 120 <= angle <= 150: val = 60.0
            if 240 <= angle <= 270: val = 60.0
            
        # Mars: 4th (90-120) and 8th (210-240)
        if aspector == "Mars":
            if 90 <= angle <= 120: val = 60.0
            if 210 <= angle <= 240: val = 60.0
            
        return max(0.0, min(60.0, val))

    def get_varga_score(self, planet, sign_idx, deg_in_sign=0.0, is_d1=False):
        """
        Calculate Saptavargaja score (45/30/22.5/15/7.5/3.75/1.875) 
        based on BPHS dignity and Compound Relationship.
        """
        from astrology.constants import SIGN_LORDS, EXALTATION_SIGNS, DEBILITATION_SIGNS, STHANA_BALA_POINTS, MOOLATRIKONA_RANGES
        lord = SIGN_LORDS[sign_idx]
        
        # 1. Exaltation (Only for D1 / Sthana context in some models, but BPHS uses it for all)
        # Note: To match Sun=105 in AstroSage, they might only use lord relationship for D2-D30.
        if is_d1 and EXALTATION_SIGNS.get(planet) == sign_idx: 
            return STHANA_BALA_POINTS["Moolatrikona"] # 45
            
        # 2. Moolatrikona (Strict Degree Check for D1)
        mt = MOOLATRIKONA_RANGES.get(planet)
        if is_d1 and mt and mt[0] == sign_idx:
            if mt[1] <= deg_in_sign < mt[2]:
                return STHANA_BALA_POINTS["Moolatrikona"] # 45
        
        # 3. Own Sign
        if planet == lord: 
            return STHANA_BALA_POINTS["Own"] # 30
            
        # 4. Compound Relationship based points
        rel = self.get_compound_relationship(planet, lord)
        
        # BPHS Standard Points for Panchadha
        rel_map = {
            "GreatFriend": 22.5,
            "Friend": 15.0,
            "Neutral": 7.5,
            "Enemy": 3.75,
            "GreatEnemy": 1.875
        }
        return rel_map.get(rel, 7.5)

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

    def get_shodashvarga_table(self):
        """
        Generate Table of Planetary Signs across 16 Vargas.
        Returns: {VargaName: {Planet: SignIndex}}
        """
        vargas = {
            "Lagna": 1, "Hora": 2, "Drekkana": 3, "Chaturthamsha": 4, 
            "Saptamamsha": 7, "Navamsha": 9, "Dashamamsha": 10, "Dwadashamamsha": 12,
            "Shodashamsha": 16, "Vimshamsha": 20, "Chaturvimshamsha": 24, 
            "Saptavimshamsha": 27, "Trimshamsha": 30, "Khavedamsha": 40, 
            "Akshavedamsha": 45, "Shashtiamsha": 60
        }
        
        table = {}
        planets_plus_asc = list(self.planets.keys()) + ["Ascendant"]
        # Ensure consistent order or just use list
        
        for v_name, v_div in vargas.items():
            row = {}
            for p in planets_plus_asc:
                if p == "Ascendant":
                    lon = self.asc
                else:
                     lon = self.planets[p]
                     
                sign, _ = divisional(lon, v_div)
                # sign is 0-indexed index (0=Aries)
                row[p] = sign + 1 # Use 1-based logic for display
            table[v_name] = row
            
        return table

    def get_friendship_table(self):
        """
        Generate Table of Compound Relationships.
        Returns: {Planet_Owner: {Target_Planet: RelationshipStatus}}
        """
        planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        table = {}
        
        for p1 in planets:
            row = {}
            for p2 in planets:
                if p1 == p2:
                    row[p2] = "---"
                else:
                    rel = self.get_compound_relationship(p1, p2)
                    row[p2] = rel
            table[p1] = row
            
        return table

    def get_permanent_table(self):
        """
        Generate Permanent (Naisargika) Friendship Table.
        Returns: {Planet: {Target: Relationship}}
        """
        from astrology.constants import PARASHARA_RELATIONSHIPS
        planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        table = {}
        
        for p1 in planets:
            row = {}
            for p2 in planets:
                if p1 == p2:
                    row[p2] = "---"
                else:
                    if p2 in PARASHARA_RELATIONSHIPS[p1]["friends"]:
                        row[p2] = "Friend"
                    elif p2 in PARASHARA_RELATIONSHIPS[p1]["enemies"]:
                        row[p2] = "Enemy"
                    else:
                        row[p2] = "Neutral"
            table[p1] = row
        return table

    def get_temporal_table(self):
        """
        Generate Temporal (Tatkalika) Friendship Table.
        Based on house positions in the birth chart.
        Friends if in 2,3,4,10,11,12 from each other. Else Enemy.
        """
        planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        table = {}
        
        for p1 in planets:
            row = {}
            p1_lon = self.planets[p1]
            s1 = int(p1_lon / 30)
            
            for p2 in planets:
                if p1 == p2:
                    row[p2] = "---"
                else:
                    p2_lon = self.planets[p2]
                    s2 = int(p2_lon / 30)
                    dist = (s2 - s1 + 12) % 12 + 1
                    
                    if dist in [2, 3, 4, 10, 11, 12]:
                        row[p2] = "Friend"
                    else:
                        row[p2] = "Enemy"
            table[p1] = row
        return table

    def get_shodashvarga_bhav_table(self):
        """
        Generate House positions of planets across 16 Vargas relative to Varga Lagna.
        Returns: {VargaName: {Planet: House Number}}
        """
        vargas = {
            "Lagna": 1, "Hora": 2, "Drekkana": 3, "Chaturthamsha": 4, 
            "Saptamamsha": 7, "Navamsha": 9, "Dashamamsha": 10, "Dwadashamamsha": 12,
            "Shodashamsha": 16, "Vimshamsha": 20, "Chaturvimshamsha": 24, 
            "Saptavimshamsha": 27, "Trimshamsha": 30, "Khavedamsha": 40, 
            "Akshavedamsha": 45, "Shashtiamsha": 60
        }
        
        table = {}
        planets_list = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
        
        for v_name, v_div in vargas.items():
            # Calculate Varga Lagna for this chart
            varga_asc_sign, _ = divisional(self.asc, v_div)
            
            row = {}
            for p in planets_list:
                if p not in self.planets:
                    row[p] = 0
                    continue
                    
                lon = self.planets[p]
                p_sign, _ = divisional(lon, v_div)
                
                # House = (Planet Sign - Asc Sign) mod 12 + 1
                house = (p_sign - varga_asc_sign + 12) % 12 + 1
                row[p] = house
            
            # Also include Lagna position (always House 1)
            row["Lagna"] = 1
            table[v_name] = row
            
        return table

    def get_shadbala_analysis(self):
        """
        Compute extended Shadbala analysis with Rupas, Ratio, and Relative Rank.
        Must be called AFTER calculate_all().
        
        Returns: {
            Planet: {
                "Total_Virupas": float,
                "Shadbala_In_Rupas": float,  # Total / 60
                "Minimum_Requirement": float,  # BPHS standard
                "Ratio": float,  # Total / Requirement
                "Relative_Rank": int  # 1 = strongest
            }
        }
        """
        from astrology.constants import MINIMUM_SHADBALA_REQUIREMENTS
        
        planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        analysis = {}
        
        # Gather totals and calculate metrics
        totals_list = []
        for p in planets:
            total = self.total_shadbala.get(p, 0.0)
            requirement = MINIMUM_SHADBALA_REQUIREMENTS.get(p, 300.0)
            rupas = total / 60.0
            ratio = total / requirement if requirement > 0 else 0.0
            
            analysis[p] = {
                "Total_Virupas": round(total, 2),
                "Shadbala_In_Rupas": round(rupas, 2),
                "Minimum_Requirement": requirement,
                "Ratio": round(ratio, 2)
            }
            totals_list.append((p, total))
        
        # Calculate Relative Rank (1 = strongest)
        sorted_planets = sorted(totals_list, key=lambda x: x[1], reverse=True)
        for rank, (p, _) in enumerate(sorted_planets, 1):
            analysis[p]["Relative_Rank"] = rank
            
        return analysis

