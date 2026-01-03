import json, os
from astronomy.ephemeris import to_dms
from astrology.divisional import divisional
from astrology.upagraha import aprakasha_upagrahas, time_based_upagrahas
from astrology.nakshatra import get_nakshatra_info
from config import AYANAMSA, BIRTH

SIGNS = [
    "Aries","Taurus","Gemini","Cancer","Leo","Virgo",
    "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"
]

def export_chart(division, planets, asc, out_dir="output"):
    houses_data = {i: [] for i in range(12)}
    
    # Aprakasha Upagrahas (Sun-based)
    sun_lon = planets["Sun"]
    aprakasha = aprakasha_upagrahas(sun_lon)
    
    # Time-based Upagrahas (Gulika, Mandi, etc.)
    time_based = time_based_upagrahas(BIRTH)
    
    # Combine all bodies: planets + aprakasha + time-based
    all_bodies = {**planets, **aprakasha, **time_based}
    
    for p, lon in all_bodies.items():
        s, d = divisional(lon, division)
        nak_name, pada, nak_lord = get_nakshatra_info(lon)
        
        houses_data[s].append({
            "planet": p,
            "longitude": to_dms(lon),
            "degree": to_dms(d),
            "nakshatra": nak_name,
            "pada": pada,
            "nakshalord": nak_lord
        })

    # Determine Ascendant Sign for the chosen division
    asc_sign, d = divisional(asc, division)
    nak_name, pada, nak_lord = get_nakshatra_info(asc)
    houses_data[asc_sign].append({
        "planet": "Asc",
        "longitude": to_dms(asc),
        "degree": to_dms(d),
        "nakshatra": nak_name,
        "pada": pada,
        "nakshalord": nak_lord
    })

    # Order houses starting from the sign containing the Ascendant (House 1)
    chart_houses = []
    for h in range(1, 13):
        rashi_idx = (asc_sign + h - 1) % 12
        # Sort planets in house for better readability (Asc first, then others)
        sorted_planets = sorted(houses_data[rashi_idx], key=lambda x: x["planet"] != "Asc")
        
        chart_houses.append({
            "house": h,
            "rashi": SIGNS[rashi_idx],
            "planetary_positions": sorted_planets
        })

    chart = {
        "chart": f"D{division}",
        "system": "Parashari",
        "ayanamsa": AYANAMSA,
        "source": "Derived from D1" if division > 1 else "Direct Calculation",
        "houses": chart_houses
    }

    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/D{division}.json", "w") as f:
        json.dump(chart, f, indent=2)

def export_generic_data(filename, data, out_dir="output"):
    """Export arbitrary dictionary data to JSON."""
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/{filename}.json", "w") as f:
        json.dump(data, f, indent=2, default=str)
