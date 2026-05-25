from astronomy import jme_compat as swe
from astrology.shadbala import ShadbalaCalculator
from astronomy.ephemeris import get_planets, get_ascendant
from astronomy.time_utils import to_jd_utc

def verify_1978():
    # Hypothesis: Images are for 1978
    BIRTH_1978 = {
        "year": 1978,
        "month": 9,
        "day": 16,
        "hour": 23,
        "minute": 37,
        "second": 0,
        "timezone": "Asia/Kolkata",
        "latitude": 23.250000,
        "longitude": 69.666667
    }
    
    swe.set_ephe_path('/usr/share/libswe/ephe')
    jd, _ = to_jd_utc(BIRTH_1978)
    
    # Check Planets
    p = get_planets(BIRTH_1978)
    print("1978 Planets:")
    for k, v in p.items():
        s = int(v / 30) + 1
        d = v % 30
        print(f"{k}: Sign {s} Deg {d:.2f}")

    # Check Ascendant
    asc = get_ascendant(BIRTH_1978)
    print(f"Ascendant: {asc}")

    # Check Abda Bala
    calc = ShadbalaCalculator(p, asc, jd, BIRTH_1978)
    
    print("\n--- 1978 Ingress Check ---")
    ingress_jd = calc.get_sun_ingress(0.0, jd)
    y, m, d, h_decimal = swe.revjul(ingress_jd, swe.GREG_CAL)
    # Weekday
    # Check Sunrise
    import math
    wd_utc = int((ingress_jd + 1.5) % 7)
    
    # Approximate Sunrise check
    lat = BIRTH_1978['latitude']
    lon = BIRTH_1978['longitude']
    
    try:
        res = swe.rise_trans(ingress_jd - 1.0, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 0, 0, swe.FLG_SWIEPH)
        sunrise_jd = res[1][0]
        if ingress_jd < sunrise_jd:
            wd_idx = int((ingress_jd + 0.5) % 7)
            print(f"Ingress ({h_decimal:.2f}) BEFORE Sunrise. Prev Day.")
        else:
            wd_idx = int((ingress_jd + 1.5) % 7)
            print(f"Ingress ({h_decimal:.2f}) AFTER Sunrise. Current Day.")
    except:
        wd_idx = wd_utc
        
    day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    print(f"1978 Year Lord: {day_lords[wd_idx]}")

if __name__ == "__main__":
    verify_1978()
