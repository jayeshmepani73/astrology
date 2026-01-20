from astrology.constants import ZODIAC_SIGNS
import math

class BhriguTransitEngine:
    def __init__(self, natal_planets, transit_planets):
        self.natal_planets = natal_planets
        self.transit_planets = transit_planets
        
    def get_sign(self, lon):
        return int(lon / 30)

    def analyze(self):
        results = {}
        
        # Focus on Major Transits for BNN (Jup, Sat, Rah, Ket) + Others
        # BNN uses all, but slow movers are event makers.
        
        for t_planet, t_lon in self.transit_planets.items():
            if t_planet in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
                continue
                
            t_sign = self.get_sign(t_lon)
            planet_report = []
            
            for n_planet, n_lon in self.natal_planets.items():
                if n_planet in ["Ascendant", "Uranus", "Neptune", "Pluto"]:
                    continue
                    
                n_sign = self.get_sign(n_lon)
                
                # Check Relationships
                
                # 1. Conjunction (Same Sign)
                if t_sign == n_sign:
                    planet_report.append({
                        "type": "Conjunction (1)",
                        "natal_planet": n_planet,
                        "sign": ZODIAC_SIGNS[t_sign],
                        "desc": f"Transit {t_planet} is with Natal {n_planet}."
                    })
                    
                # 2. Trine (1-5-9) -> Same Element generally (Signs 0,4,8 | 1,5,9 etc)
                # But careful calculation: (n - t) % 12 ?
                # BNN Trine: T is in 5th or 9th from N? Or N in 5th/9th from T?
                # "Linking": They are in the same direction.
                # If T=1 (Ari), N=5 (Leo). T is in 9th from N? No, N is 5th from T. 
                # Mutual Trine.
                
                sign_diff = (n_sign - t_sign) % 12
                if sign_diff in [4, 8]:
                    rel_type = "Trine (5/9)"
                    if sign_diff == 4: relation = "Natal is 5th from Transit"
                    else: relation = "Natal is 9th from Transit"
                    
                    planet_report.append({
                        "type": rel_type,
                        "natal_planet": n_planet,
                        "sign": ZODIAC_SIGNS[n_sign],
                        "desc": f"Transit {t_planet} connects to Natal {n_planet} ({relation})."
                    })
                    
                # 3. Opposition (7)
                if sign_diff == 6:
                    planet_report.append({
                        "type": "Opposition (7)",
                        "natal_planet": n_planet,
                        "sign": ZODIAC_SIGNS[n_sign],
                        "desc": f"Transit {t_planet} aspects Natal {n_planet}."
                    })
                    
                # 4. Flanking (2/12)
                if sign_diff == 1: # N is 2nd from T
                    planet_report.append({
                        "type": "2nd House (Next)",
                        "natal_planet": n_planet,
                        "sign": ZODIAC_SIGNS[n_sign],
                        "desc": f"Transit {t_planet} moves towards Natal {n_planet}."
                    })
                if sign_diff == 11: # N is 12th from T (T is 2nd from N)
                    planet_report.append({
                        "type": "12th House (Prev)",
                        "natal_planet": n_planet,
                        "sign": ZODIAC_SIGNS[n_sign],
                        "desc": f"Transit {t_planet} is supported by/leaving Natal {n_planet}."
                    })
            
            if planet_report:
                results[t_planet] = {
                    "transit_sign": ZODIAC_SIGNS[t_sign],
                    "transit_type": "Slow" if t_planet in ["Jupiter", "Saturn", "Rahu", "Ketu"] else "Fast",
                    "links": planet_report
                }
                
        return results

def calculate_bnn_transits(natal_chart, transit_chart):
    engine = BhriguTransitEngine(natal_chart, transit_chart)
    return engine.analyze()
