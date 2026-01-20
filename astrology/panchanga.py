
import datetime
from astronomy.ephemeris import normalize
from astronomy.sun_times import get_sunrise_sunset, get_birth_datetime
from astrology.constants import (
    CHARA_KARANAS, STHIRA_KARANAS, NAKSHATRA_NAMES, 
    VIMSHOTTARI_ORDER, NAK_SPAN_DEG, NAK_SPAN_MIN
)

# ==============================================================================
# CONSTANTS
# ==============================================================================

TITHI_NAMES = [
    "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashti",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Purnima",
    "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashti",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Amavasya"
]

YOGA_NAMES = [
    "Vishkumbha", "Priti", "Ayushman", "Saubhagya", "Shobhana", "Atiganda",
    "Sukarma", "Dhriti", "Shula", "Ganda", "Vriddhi", "Dhruva",
    "Vyaghata", "Harshana", "Vajra", "Siddhi", "Vyatipata", "Variyan",
    "Parigha", "Shiva", "Siddha", "Sadhya", "Shubha", "Shukla",
    "Brahma", "Indra", "Vaidhriti"
]

VARA_NAMES = ["Ravivara", "Somavara", "Mangalvara", "Budhavara", "Guruvara", "Shukravara", "Shanivara"]

RITU_NAMES = ["Vasant (Spring)", "Grishma (Summer)", "Varsha (Monsoon)", "Sharad (Autumn)", "Hemant (Pre-Winter)", "Shishir (Winter)"]

HINDU_MONTHS = ["Chaitra", "Vaisakha", "Jyeshtha", "Ashadha", "Shravana", "Bhadrapada", "Ashvina", "Kartika", "Margashirsha", "Pausha", "Magha", "Phalguna"]

SAMVATSARA_NAMES = [
    "Prabhava", "Vibhava", "Shukla", "Pramoda", "Prajapati", "Angirasa", "Srimukha", "Bhava", "Yuva", "Dhatri", "Ishvara", "Bahudhanya",
    "Pramathi", "Vikrama", "Vrishaprajapati", "Chitrabhanu", "Subhanu", "Tarana", "Parthiva", "Vyaya", "Sarvajit", "Sarvadhari", "Virodhi", "Vikriti",
    "Khara", "Nandana", "Vijaya", "Jaya", "Manmatha", "Durmukhi", "Hemalamba", "Vilambi", "Vikari", "Sharvari", "Plava", "Shubhakrit",
    "Shobhakrit", "Krodhi", "Vishvavasu", "Parabhava", "Plavanga", "Kilaka", "Saumya", "Sadharana", "Virodhikrit", "Paridhavi", "Pramadi", "Ananda",
    "Rakshasa", "Nala", "Pingala", "Kalayukta", "Siddharthi", "Raudra", "Durmati", "Dundubhi", "Rudhirodgari", "Raktakshi", "Krodhana", "Kshaya"
]

# ==============================================================================
# ELEMENT CALCULATORS
# ==============================================================================

def get_nakshatra_info(longitude):
    total_minutes = longitude * 60
    nak_idx = int(total_minutes // 800)
    return NAKSHATRA_NAMES[nak_idx % 27], int((total_minutes % 800) // 200) + 1, VIMSHOTTARI_ORDER[nak_idx % 9]

def get_karana(sun_lon, moon_lon):
    t_angle = normalize(moon_lon - sun_lon)
    num = min(60, int(t_angle / 6) + 1)
    return (STHIRA_KARANAS[num] if num in STHIRA_KARANAS else CHARA_KARANAS[(num - 2) % 7]), num

def calculate_tithi(sun_lon, moon_lon):
    diff = normalize(moon_lon - sun_lon)
    num = int(diff / 12) + 1
    return {"index": num, "name": TITHI_NAMES[num - 1], "paksha": "Shukla" if num <= 15 else "Krishna", "fraction_left": 1.0 - ((diff % 12) / 12.0)}

def calculate_yoga(sun_lon, moon_lon):
    idx = min(26, int(normalize(sun_lon + moon_lon) / 13.3333333333))
    return {"index": idx + 1, "name": YOGA_NAMES[idx]}

def calculate_vara(birth_data):
    sr, ss = get_sunrise_sunset(birth_data)
    dt = get_birth_datetime(birth_data)
    actual = dt + datetime.timedelta(days=(-1 if dt < sr else 0))
    v_idx = (actual.weekday() + 1) % 7
    return {"index": v_idx, "name": VARA_NAMES[v_idx]}

# ==============================================================================
# CALENDAR LOGIC
# ==============================================================================

def get_ayana(sun_lon):
    return "Dakshinayana" if 90 <= sun_lon < 270 else "Uttarayana"

def get_ritu(sun_lon):
    s_idx = int(sun_lon / 30)
    m = {11:0, 0:0, 1:1, 2:1, 3:2, 4:2, 5:3, 6:3, 7:4, 8:4, 9:5, 10:5}
    return RITU_NAMES[m.get(s_idx, 0)]

def get_samvat(year, month):
    adj = 0 if month >= 4 else -1
    return {"Vikram_Samvat": year + 57 + adj, "Saka_Samvat": year - 78 + adj}

def get_samvatsara(v_samvat):
    return SAMVATSARA_NAMES[(v_samvat - 135 + 11) % 60]

def get_hindu_month(sun_lon, moon_lon, paksha="Shukla"):
    base = (int(sun_lon / 30) + 1) % 12
    am = base if paksha == "Shukla" else (base - 1) % 12
    return {"Amanta": HINDU_MONTHS[am], "Purnimanta": HINDU_MONTHS[base], "Amanta_Index": am, "Purnimanta_Index": base}

def get_kali_samvat(v_samvat): return v_samvat + 3044
def get_gujarati_samvat(v_samvat, m_idx): return v_samvat - 1 if m_idx < 7 else v_samvat

def get_samvatsara_north(v_samvat): return SAMVATSARA_NAMES[(v_samvat + 9) % 60]

# ==============================================================================
# MAIN PANCHANGA
# ==============================================================================

def get_panchanga(sun_lon, moon_lon, birth_data):
    tithi, vara, yoga, karana = calculate_tithi(sun_lon, moon_lon), calculate_vara(birth_data), calculate_yoga(sun_lon, moon_lon), get_karana(sun_lon, moon_lon)
    nak = get_nakshatra_info(moon_lon)
    sr, ss = get_sunrise_sunset(birth_data)
    dt = get_birth_datetime(birth_data)
    rel_sr = sr
    if dt < sr:
        prev = birth_data.copy()
        prev["day"] -= 1 # Simple day decrement for sr lookup
        # (Assuming get_sunrise_sunset handles date wraparound if we pass birth_data object correctly)
        # Actually sun_times.py might need a real datetime object.
        rel_sr, _ = get_sunrise_sunset({"year":dt.year, "month":dt.month, "day":dt.day-1, "timezone":birth_data["timezone"], "latitude":birth_data["latitude"], "longitude":birth_data["longitude"]})
    
    sec = (dt - rel_sr).total_seconds()
    gh, pl, vp = int(sec//1440), int((sec%1440)//24), int(((sec%1440)%24)//0.4)
    
    return {
        "Tithi": tithi, "Vara": vara, "Nakshatra": {"name": nak[0], "pada": nak[1], "lord": nak[2]},
        "Yoga": yoga, "Karana": {"name": karana[0], "index": karana[1]},
        "Sunrise": rel_sr.strftime("%H:%M:%S"), "Sunset": ss.strftime("%H:%M:%S"), "Ishtkaal": f"{gh:02d}:{pl:02d}:{vp:02d}"
    }
