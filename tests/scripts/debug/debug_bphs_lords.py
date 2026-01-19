from astronomy.ephemeris import get_julian_day
from tests.scripts.debug.config import BIRTH

jd = get_julian_day(BIRTH)
print(f"JD: {jd}")

# Kali Yuga Start (Approx Feb 17, 3102 BC)
# JD = 588465.5 (Commonly used in BPHS engines)
KALI_START = 588465.5

days = jd - KALI_START
print(f"Days since Kali: {days}")

# Abda Lord (Year Lord)
# Years = Days / 360
years = int(days / 360)
abda_lord_idx = (years * 3 + 1) % 7
# 0-Sun, 1-Mon, 2-Mar, 3-Mer, 4-Jup, 5-Ven, 6-Sat
day_lords = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
print(f"Abda Lord Index: {abda_lord_idx} ({day_lords[abda_lord_idx]})")

# Masa Lord (Month Lord)
# Months = Days / 30
months = int(days / 30)
masa_lord_idx = (months * 2 + 1) % 7
print(f"Masa Lord Index: {masa_lord_idx} ({day_lords[masa_lord_idx]})")
