
import datetime
from astronomy.ephemeris import normalize
from astrology.karana import get_karana
from astrology.nakshatra import get_nakshatra_info
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime

# Constants
TITHI_NAMES = [
    "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashti",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Purnima", # Shukla 15
    "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashti",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Amavasya" # Krishna 30
]

YOGA_NAMES = [
    "Vishkumbha", "Priti", "Ayushman", "Saubhagya", "Shobhana", "Atiganda",
    "Sukarma", "Dhriti", "Shula", "Ganda", "Vriddhi", "Dhruva",
    "Vyaghata", "Harshana", "Vajra", "Siddhi", "Vyatipata", "Variyan",
    "Parigha", "Shiva", "Siddha", "Sadhya", "Shubha", "Shukla",
    "Brahma", "Indra", "Vaidhriti"
]

VARA_NAMES = [
    "Ravivara", "Somavara", "Mangalvara", "Budhavara", 
    "Guruvara", "Shukravara", "Shanivara"
]

def calculate_tithi(sun_lon, moon_lon):
    """
    Calculates Tithi (Lunar Day).
    Formula: (Moon - Sun) / 12 degrees.
    """
    diff = normalize(moon_lon - sun_lon)
    tithi_num = int(diff / 12) + 1 # 1-30
    
    # Name
    # 1-15: Shukla Paksha (Waxing)
    # 16-30: Krishna Paksha (Waning)
    paksha = "Shukla" if tithi_num <= 15 else "Krishna"
    name = TITHI_NAMES[tithi_num - 1]
    
    fraction_left = 1.0 - ((diff % 12) / 12.0)
    
    return {
        "index": tithi_num,
        "name": name,
        "paksha": paksha,
        "fraction_left": fraction_left # Indication of how much tithi remains
    }

def calculate_yoga(sun_lon, moon_lon):
    """
    Calculates Nithya Yoga.
    Formula: (Sun + Moon) / 13°20' (13.3333).
    """
    total = normalize(sun_lon + moon_lon)
    span = 13.3333333333
    yoga_idx = int(total / span) # 0-26
    
    if yoga_idx > 26: yoga_idx = 26 # Safety
    
    return {
        "index": yoga_idx + 1,
        "name": YOGA_NAMES[yoga_idx]
    }

def calculate_vara(birth_data):
    """
    Calculates Vara (Weekday) based on SUNRISE.
    If birth is before sunrise, it is the previous day.
    """
    # Get standard python weekday (0=Mon, 6=Sun)
    # We want 0=Sun, 1=Mon... per Vedic.
    # Python: Mon=0, Tue=1, Wed=2, Thu=3, Fri=4, Sat=5, Sun=6
    # Vedic: Sun=0, Mon=1...
    
    sunrise, sunset = get_sunrise_sunset(birth_data)
    birth_dt = get_birth_datetime(birth_data)
    
    # Base date
    if birth_dt < sunrise:
        # It's technically the previous Vedic day
        # e.g. Wed 4 AM (Sunrise 6 AM) -> Vedic Tuesday
        day_offset = -1
    else:
        day_offset = 0
        
    actual_date = birth_dt + datetime.timedelta(days=day_offset)
    py_weekday = actual_date.weekday() # 0=Mon
    
    # Map Py(0=Mon) to Vedic(0=Sun)
    # Py: 0(Mon)->1, 1(Tue)->2, ... 5(Sat)->6, 6(Sun)->0
    vedic_weekday_idx = (py_weekday + 1) % 7
    
    return {
        "index": vedic_weekday_idx,
        "name": VARA_NAMES[vedic_weekday_idx]
    }

def get_panchanga(sun_lon, moon_lon, birth_data):
    """
    Complete Panchanga Report.
    """
    tithi = calculate_tithi(sun_lon, moon_lon)
    vara = calculate_vara(birth_data)
    nak = get_nakshatra_info(moon_lon) # (name, pada, lord)
    yoga = calculate_yoga(sun_lon, moon_lon)
    karana = get_karana(sun_lon, moon_lon) # (name, num)
    
    # Calculate Ishtkaal (Time since sunrise)
    # Sunrise/Sunset from get_sunrise_sunset(birth_data)
    sunrise, sunset = get_sunrise_sunset(birth_data)
    birth_dt = get_birth_datetime(birth_data)
    
    # Ensure sunrise is for the same solar day
    # If birth is before sunrise, use previous day's sunrise (already handled in vara logic usually,
    # but here we need exact delta from the *relevant* sunrise).
    # Vedic Day starts at Sunrise.
    # If birth < sunrise, Ishtkaal is from Prev Day Sunrise to Birth.
    # Standard: Ishtkaal is always time elapsed since start of Vedic Day.
    
    # Re-calculate sunrise for actual date or prev date logic
    # Valid Sunrise is the one strictly before birth_dt (within 24h).
    if birth_dt < sunrise:
        # Load sunrise for prev day
        import datetime
        prev_date = birth_data["date"] - datetime.timedelta(days=1)
        # Use a temporary config for prev day
        prev_data = birth_data.copy()
        prev_data["date"] = prev_date
        sr_prev, _ = get_sunrise_sunset(prev_data)
        relevant_sunrise = sr_prev
    else:
        relevant_sunrise = sunrise
        
    delta = birth_dt - relevant_sunrise
    total_seconds = delta.total_seconds()
    
    # 24 Min = 1 Ghati. 60 Sec * 24 = 1440 Sec = 1 Ghati.
    # Ghati = Seconds / 1440.
    ghatis = int(total_seconds / 1440)
    rem_seconds = total_seconds % 1440
    # 1 Ghati = 60 Palas. 1 Pala = 24 Seconds.
    palas = int(rem_seconds / 24)
    rem_seconds_2 = rem_seconds % 24
    # 1 Pala = 60 Vipalas. 1 Vipala = 0.4 Seconds.
    vipalas = int(rem_seconds_2 / 0.4)
    
    ishtkaal_str = f"{ghatis:02d}:{palas:02d}:{vipalas:02d}"
    
    return {
        "Tithi": tithi,
        "Vara": vara,
        "Nakshatra": {
            "name": nak[0],
            "pada": nak[1],
            "lord": nak[2]
        },
        "Yoga": yoga,
        "Karana": {
            "name": karana[0],
            "index": karana[1]
        },
        "Sunrise": relevant_sunrise.strftime("%H:%M:%S"),
        "Sunset": sunset.strftime("%H:%M:%S"),
        "Ishtkaal": ishtkaal_str
    }
