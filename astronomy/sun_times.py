import datetime

import pytz

from astronomy import jme_compat as jme
from astronomy.ephemeris import get_tzinfo


def _local_midnight_jd(date, tz):
    local_midnight = datetime.datetime(date.year, date.month, date.day)
    try:
        local_midnight = tz.localize(local_midnight)
    except AttributeError:
        local_midnight = local_midnight.replace(tzinfo=tz)
    utc_dt = local_midnight.astimezone(pytz.UTC)
    hour_decimal = utc_dt.hour + utc_dt.minute / 60.0 + utc_dt.second / 3600.0
    return jme.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour_decimal)


def _jd_ut_to_datetime(jd_ut, tz):
    year, month, day, hour = jme.revjul(jd_ut, jme.GREG_CAL)
    whole_hour = int(hour)
    minute_float = (hour - whole_hour) * 60.0
    minute = int(minute_float)
    second_float = (minute_float - minute) * 60.0
    second = int(second_float)
    microsecond = int((second_float - second) * 1_000_000.0)
    if microsecond >= 1_000_000:
        second += 1
        microsecond -= 1_000_000
    utc_dt = datetime.datetime(
        year,
        month,
        day,
        whole_hour,
        minute,
        second,
        microsecond,
        tzinfo=pytz.UTC,
    )
    return utc_dt.astimezone(tz)


def _sun_event_for_date(date, tz, latitude, longitude, event_flag, altitude=0.0):
    geopos = (longitude, latitude, altitude)
    local_start_jd = _local_midnight_jd(date, tz)
    candidates = []

    for offset in (-0.5, 0.0, 0.5):
        retflag, tret = jme.rise_trans(
            local_start_jd + offset,
            jme.SUN,
            event_flag,
            geopos,
            0.0,
            0.0,
            jme.FLG_JME,
        )
        if retflag < 0:
            continue
        event_dt = _jd_ut_to_datetime(tret[0], tz)
        candidates.append(event_dt)

    same_day = [event_dt for event_dt in candidates if event_dt.date() == date]
    if same_day:
        return min(same_day)
    if candidates:
        return min(candidates, key=lambda event_dt: abs((event_dt.date() - date).days))
    raise RuntimeError(
        "JPL Moshier Ephemeris could not calculate the requested Sun event."
    )


def get_sunrise_sunset(birth):
    """
    Calculate sunrise and sunset times for the birth date and location.
    Returns (sunrise, sunset) as timezone-aware datetime objects.
    """
    tz = get_tzinfo(birth)
    date = datetime.date(birth["year"], birth["month"], birth["day"])
    altitude = float(birth.get("altitude", birth.get("elevation", 0.0)))

    sunrise = _sun_event_for_date(
        date,
        tz,
        float(birth["latitude"]),
        float(birth["longitude"]),
        jme.CALC_RISE,
        altitude,
    )
    sunset = _sun_event_for_date(
        date,
        tz,
        float(birth["latitude"]),
        float(birth["longitude"]),
        jme.CALC_SET,
        altitude,
    )
    return sunrise, sunset


def get_birth_datetime(birth):
    """
    Get birth time as a timezone-aware datetime.
    """
    tz = get_tzinfo(birth)
    dt = datetime.datetime(
        birth["year"],
        birth["month"],
        birth["day"],
        birth["hour"],
        birth["minute"],
        birth["second"],
    )
    try:
        return tz.localize(dt)
    except AttributeError:
        return dt.replace(tzinfo=tz)


def is_day_birth(birth):
    """
    Determine if birth occurred during daytime (between sunrise and sunset).
    """
    sunrise, sunset = get_sunrise_sunset(birth)
    birth_dt = get_birth_datetime(birth)
    return sunrise <= birth_dt < sunset


def get_interval_and_start(birth):
    """
    Get the day/night interval duration and start time.
    For day birth: interval = sunset - sunrise, start = sunrise
    For night birth: interval = next_sunrise - sunset, start = sunset
    """
    sunrise, sunset = get_sunrise_sunset(birth)
    birth_dt = get_birth_datetime(birth)

    if sunrise <= birth_dt < sunset:
        # Day birth
        interval = (sunset - sunrise).total_seconds()
        start = sunrise
    else:
        # Night birth - need next day's sunrise
        next_day = datetime.date(
            birth["year"], birth["month"], birth["day"]
        ) + datetime.timedelta(days=1)
        tz = get_tzinfo(birth)
        next_sunrise = _sun_event_for_date(
            next_day,
            tz,
            float(birth["latitude"]),
            float(birth["longitude"]),
            jme.CALC_RISE,
            float(birth.get("altitude", birth.get("elevation", 0.0))),
        )

        interval = (next_sunrise - sunset).total_seconds()
        start = sunset

    return interval, start, is_day_birth(birth)
