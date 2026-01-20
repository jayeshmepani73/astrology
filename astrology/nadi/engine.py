
from astrology.constants import MOVABLE_SIGNS, FIXED_SIGNS, DUAL_SIGNS, ZODIAC_SIGNS

# ==============================================================================
# PROGRESSIONS
# ==============================================================================

def calculate_nadi_progression(name, natal_lon, age):
    movement = age * (30.0 if name == "Jupiter" else 12.0) if name in ["Jupiter", "Saturn"] else 0.0
    return (natal_lon + movement) % 360

# ==============================================================================
# NADIAMSA (D-150)
# ==============================================================================

def calculate_d150_nadiamsa(lon):
    ps = 0.2
    sid, deg = int(lon / 30), lon % 30
    if sid in MOVABLE_SIGNS: num = int(deg / ps) + 1
    elif sid in FIXED_SIGNS: num = 150 - min(149, int(deg / ps))
    else: num = (int((deg - 15.0) / ps) + 1) if deg >= 15.0 else (76 + int(deg / ps))
    num = max(1, min(150, num))
    return {"sign_index": sid, "d150_number": num, "note": "Nadi Amsa Number (1-150)"}

# ==============================================================================
# TRANSITS (BNN)
# ==============================================================================

class BhriguTransitEngine:
    def __init__(self, natal, transit): self.natal, self.transit = natal, transit
    def analyze(self):
        res = {}
        slow_planets = ["Jupiter", "Saturn", "Rahu", "Ketu"]
        for t_p, t_lon in self.transit.items():
            if t_p in ["Ascendant", "Uranus", "Neptune", "Pluto"]: continue
            ts = int(t_lon / 30)
            links = []
            t_type = "slow" if t_p in slow_planets else "fast"
            for n_p, n_lon in self.natal.items():
                if n_p in ["Ascendant", "Uranus", "Neptune", "Pluto"]: continue
                ns = int(n_lon / 30)
                diff = (ns - ts) % 12
                # Detailed descriptions
                if ts == ns: links.append({"type": "Conjunction (1)", "natal_planet": n_p, "sign": ZODIAC_SIGNS[ts], "desc": f"Transit {t_p} is with Natal {n_p}."})
                elif diff in [4, 8]: links.append({"type": "Trine (5/9)", "natal_planet": n_p, "sign": ZODIAC_SIGNS[ns], "desc": f"Transit {t_p} connects to Natal {n_p}."})
                elif diff == 6: links.append({"type": "Opposition (7)", "natal_planet": n_p, "sign": ZODIAC_SIGNS[ns], "desc": f"Transit {t_p} aspects Natal {n_p}."})
                elif diff == 1: links.append({"type": "2nd House (Next)", "natal_planet": n_p, "sign": ZODIAC_SIGNS[ns], "desc": f"Transit {t_p} is moving towards Natal {n_p}."})
                elif diff == 11: links.append({"type": "12th House (Prev)", "natal_planet": n_p, "sign": ZODIAC_SIGNS[ns], "desc": f"Transit {t_p} is supported by/leaving Natal {n_p}."})
            if links: res[t_p] = {"transit_sign": ZODIAC_SIGNS[ts], "transit_type": t_type, "links": links}
        return res

def calculate_bnn_transits(n_chart, t_chart): return BhriguTransitEngine(n_chart, t_chart).analyze()
