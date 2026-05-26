import datetime
from astronomy.sun_times import get_sunrise_sunset, get_interval_and_start
from astronomy.ephemeris import normalize, to_dms
from config import BIRTH
from astronomy import jme_compat as jme

# User Reference Data (from prompt)
REF_VALUES = {
    "Kaala": 60.46, # 0 Gemini 27 = 60.46
    "Mrityu": 100.16, # 10 Cancer 09 = 90 + 10.16
    "Artha Prahara": 119.80, # 29 Cancer 48 = 90 + 29.80
    "Yama Ghantaka": 139.91, # 19 Leo 54 = 120 + 19.91
    "Gulika": 359.16, # 29 Pisces 10 = 330 + 29.16
    "Mandi": 13.12, # 13 Aries 07 = 13.12
}

def analyze():
    print("--- Upagraha Lordship Analysis ---")
    interval, start, is_day = get_interval_and_start(BIRTH)
    print(f"IsDay: {is_day}, Start: {start}, Interval: {interval}")
    
    # Calculate All 8 Parts
    # Part 1 begins at Start.
    # Part time = Start + (Duration/8)*(i-1)
    
    parts = []
    for i in range(1, 9):
        offset = (interval / 8.0) * (i - 1)
        time = start + datetime.timedelta(seconds=offset)
        
        # Calc Ascendant
        time_u = time.astimezone(datetime.timezone.utc)
        jd = jme.julday(time_u.year, time_u.month, time_u.day, time_u.hour + time_u.minute/60 + time_u.second/3600)
        jme.set_sid_mode(jme.SIDM_LAHIRI)
        ayan = jme.get_ayanamsa_ut(jd)
        _, ascmc = jme.houses(jd, BIRTH["latitude"], BIRTH["longitude"])
        asc = (ascmc[0] - ayan) % 360
        
        parts.append({
            "part": i,
            "asc": asc,
            "time": time
        })
        print(f"Part {i}: {time.strftime('%H:%M')} -> Asc: {to_dms(asc)} ({asc:.2f})")

    # Match Refs to Parts
    print("\n[Matching User Refs to Parts]")
    for name, ref_deg in REF_VALUES.items():
        best_part = -1
        min_diff = 360
        
        for p in parts:
            diff = abs(ref_deg - p["asc"])
            if diff > 180: diff = 360 - diff
            if diff < min_diff:
                min_diff = diff
                best_part = p["part"]
                
        print(f"{name:<15} (Ref {to_dms(ref_deg)}) matches Part {best_part} (Diff: {to_dms(min_diff)})")

if __name__ == "__main__":
    analyze()
