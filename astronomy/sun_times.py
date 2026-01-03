import datetime
import pytz
from astral import Observer
from astral.sun import sun

def get_sunrise_sunset(birth):
    """
    Calculate sunrise and sunset times for the birth date and location.
    Returns (sunrise, sunset) as timezone-aware datetime objects.
    """
    tz = pytz.timezone(birth["timezone"])
    observer = Observer(latitude=birth["latitude"], longitude=birth["longitude"])
    date = datetime.date(birth["year"], birth["month"], birth["day"])
    
    s = sun(observer, date=date, tzinfo=tz)
    return s["sunrise"], s["sunset"]

def get_birth_datetime(birth):
    """
    Get birth time as a timezone-aware datetime.
    """
    tz = pytz.timezone(birth["timezone"])
    return tz.localize(datetime.datetime(
        birth["year"], birth["month"], birth["day"],
        birth["hour"], birth["minute"], birth["second"]
    ))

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
        tz = pytz.timezone(birth["timezone"])
        observer = Observer(latitude=birth["latitude"], longitude=birth["longitude"])
        next_day = datetime.date(birth["year"], birth["month"], birth["day"]) + datetime.timedelta(days=1)
        next_sunrise = sun(observer, date=next_day, tzinfo=tz)["sunrise"]
        
        interval = (next_sunrise - sunset).total_seconds()
        start = sunset
    
    return interval, start, is_day_birth(birth)
