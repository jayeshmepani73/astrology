import datetime

from astronomy import jme_compat as jme
from astronomy.sun_times import get_sunrise_sunset
from config import BIRTH


# COPY OF LOGIC
def get_upagraha_part_index(target_planet_id, weekday_vedic, is_day):
    start_lord = weekday_vedic if is_day else (weekday_vedic + 4) % 7
    current_lord = start_lord
    for part_num in range(1, 8):
        if current_lord == target_planet_id:
            return part_num
        current_lord = (current_lord + 1) % 7
    return None


def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    return f"{d}° {m}'"


def debug():
    print("--- Standalone Kaala Check ---")
    rise, set_ = get_sunrise_sunset(BIRTH)
    print(f"Sunrise: {rise}")
    print(f"Sunset:  {set_}")

    bd = BIRTH
    tz = rise.tzinfo
    birth_dt = datetime.datetime(
        bd["year"],
        bd["month"],
        bd["day"],
        bd["hour"],
        bd["minute"],
        bd["second"],
        tzinfo=tz,
    )
    print(f"Birth: {birth_dt}")

    is_day = rise <= birth_dt < set_
    print(f"Is Day: {is_day}")

    start = rise if is_day else set_
    end_time = set_ if is_day else (rise + datetime.timedelta(days=1))
    interval = (end_time - start).total_seconds()

    wd_py = birth_dt.weekday()
    wd_vedic = (wd_py + 1) % 7
    print(f"Weekday Vedic: {wd_vedic}")

    # Kaala = Sun (0)
    part_idx = get_upagraha_part_index(0, wd_vedic, is_day)
    print(f"Kaala Part Index: {part_idx}")

    offset = (interval / 8.0) * (part_idx - 1)
    calc_time = start + datetime.timedelta(seconds=offset)
    print(f"Calculated Kaala Time: {calc_time}")

    # Calculate Ascendant at this time
    time_u = calc_time.astimezone(datetime.UTC)
    jd = jme.julday(
        time_u.year,
        time_u.month,
        time_u.day,
        time_u.hour + time_u.minute / 60 + time_u.second / 3600,
    )
    print(f"Calculated JD: {jd}")

    jme.set_sid_mode(jme.SIDM_LAHIRI)
    st = jme.sidtime(jd)
    print(f"Sidereal Time: {st:.4f}")

    ayan = jme.get_ayanamsa_ut(jd)
    _, ascmc = jme.houses(jd, bd["latitude"], bd["longitude"])
    asc = (ascmc[0] - ayan) % 360

    print(f"Ascendant at Kaala Time: {to_dms(asc)} ({asc})")

    # Birth Comparison
    birth_u = birth_dt.astimezone(datetime.UTC)
    jd_birth = jme.julday(
        birth_u.year,
        birth_u.month,
        birth_u.day,
        birth_u.hour + birth_u.minute / 60 + birth_u.second / 3600,
    )
    print(f"Birth JD: {jd_birth}")
    st_b = jme.sidtime(jd_birth)
    print(f"Birth Sidereal Time: {st_b:.4f}")

    _, ascmc_b = jme.houses(jd_birth, bd["latitude"], bd["longitude"])
    asc_b = (ascmc_b[0] - ayan) % 360
    print(f"Ascendant at Birth: {to_dms(asc_b)} ({asc_b})")


if __name__ == "__main__":
    debug()
