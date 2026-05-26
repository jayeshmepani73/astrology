import datetime
from astronomy.sun_times import get_sunrise_sunset
from astrology.upagraha import get_upagraha_part_index, time_based_upagrahas, GULIKA_DAY_PART_IDX, GULIKA_NIGHT_PART_IDX, MANDI_GHATI_DAY, MANDI_GHATI_NIGHT
from astronomy.ephemeris import normalize, to_dms, get_ascendant
from config import BIRTH
from astronomy import jme_compat as jme

def debug_upagrahas():
    print("--- Debug Upagraha Details ---")
    
    # 1. Sunrise/Sunset
    # Manually recreate interval logic
    rise, set_ = get_sunrise_sunset(BIRTH)
    print(f"Sunrise: {rise}")
    print(f"Sunset:  {set_}")
    
    # Birth Time
    bd = BIRTH
    birth_dt = datetime.datetime(bd["year"], bd["month"], bd["day"], bd["hour"], bd["minute"], bd["second"], 
                                 tzinfo=datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
                                 
    print(f"Birth:   {birth_dt}")
    
    is_day = rise <= birth_dt < set_
    print(f"Is Day:  {is_day}")
    
    start = rise if is_day else set_
    end_time = set_ if is_day else (rise + datetime.timedelta(days=1))
    interval = (end_time - start).total_seconds()
    print(f"Start:   {start}")
    print(f"End:     {end_time}")
    print(f"Duration: {interval/3600:.2f} hours")
    
    # Weekday
    wd_py = birth_dt.weekday() # Mon=0
    wd_vedic = (wd_py + 1) % 7 # Sun=0
    print(f"Weekday Py: {wd_py} (Fri=4)")
    print(f"Weekday Vec: {wd_vedic} (Fri=5)")
    
    # Kaala Analysis
    # Kaala is Sun's Part. Target=0.
    target = 0 # Sun
    part_idx = get_upagraha_part_index(target, wd_vedic, is_day)
    print(f"\n[Kaala - Sun's Part]")
    print(f"Part Index (1-8): {part_idx}")
    
    # Calculate Time
    # Time = Start + (Duration/8)*(Part-1)
    offset = (interval / 8.0) * (part_idx - 1)
    calc_time = start + datetime.timedelta(seconds=offset)
    print(f"Calculated Time: {calc_time}")
    
    # Calculate Ascendant for this time
    # (Need specific format for get_ascendant helper or direct call)
    # Re-using the _upagraha_longitude logic roughly
    # But just calling get_ascendant with a dummy "birth" dict representing that time
    
    # Let's inspect get_mandi too
    print(f"\n[Mandi]")
    ghati_dict = MANDI_GHATI_DAY if is_day else MANDI_GHATI_NIGHT
    ghati = ghati_dict[wd_vedic]
    print(f"Ghati Lookup: {ghati}")
    
    mandi_offset = interval * (ghati / 30.0)
    mandi_time = start + datetime.timedelta(seconds=mandi_offset)
    print(f"Calculated Time: {mandi_time}")

if __name__ == "__main__":
    debug_upagrahas()
