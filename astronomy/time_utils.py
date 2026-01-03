import datetime
import pytz
import swisseph as swe

def to_jd_utc(birth):
    """
    Convert birth time dictionary to Julian Day in UTC.
    Returns (jd_ut, 0) tuple to match unpacking expectations.
    """
    local_dt = datetime.datetime(
        birth["year"], 
        birth["month"], 
        birth["day"],
        birth["hour"], 
        birth["minute"], 
        birth["second"]
    )
    
    # Handle timezone
    tz = pytz.timezone(birth["timezone"])
    try:
        local_dt = tz.localize(local_dt)
    except ValueError:
        # If already timezone aware or error, fallback to assuming input is correct or basic verify
        pass
        
    utc_dt = local_dt.astimezone(pytz.UTC)
    
    # Calculate decimal hour for swisseph
    hour_decimal = utc_dt.hour + utc_dt.minute/60.0 + utc_dt.second/3600.0
    
    # Calculate JD
    jd = swe.julday(utc_dt.year, utc_dt.month, utc_dt.day, hour_decimal)
    
    return jd, 0
