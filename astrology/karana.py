"""
Karana Calculation - BPHS Ch 88 (Gun Dosha Adhyaya)

Karanas are half-tithis (60 per lunar month, 30 tithi x 2 halves).
Each Karana spans 6 degrees of the Moon-Sun elongation.

Types:
- 4 STHIRA (Fixed) Karanas: Shakuni (57), Chatushpada (58), Naga (59), Kimstughna (60/1)
- 7 CHARA (Movable) Karanas: Bava, Balava, Kaulava, Taitila, Gara, Vanija, VISHTI
  These 7 repeat 8 times (#2-56)

VISHTI (Bhadra) Karana:
- The 7th Chara Karana in each cycle
- Considered inauspicious for most activities
- Birth during Vishti causes "Bhadra Dosha"

Sources:
- Brihat Parashara Hora Shastra Ch 88
- Surya Siddhanta (Tithi/Karana calculations)
"""

from astronomy.ephemeris import normalize

# Chara Karanas (repeat 8 times for positions 2-56)
CHARA_KARANAS = [
    "Bava",      # 1st of cycle
    "Balava",    # 2nd of cycle
    "Kaulava",   # 3rd of cycle
    "Taitila",   # 4th of cycle
    "Gara",      # 5th of cycle
    "Vanija",    # 6th of cycle
    "Vishti"     # 7th of cycle - BHADRA (inauspicious)
]

# Sthira Karanas (fixed positions)
# Position 1 = Kimstughna, 57 = Shakuni, 58 = Chatushpada, 59 = Naga, 60 = Kimstughna again
STHIRA_KARANAS = {
    1: "Kimstughna",
    57: "Shakuni",
    58: "Chatushpada",
    59: "Naga",
    60: "Kimstughna"
}


def get_karana(sun_lon, moon_lon):
    """
    Calculate the current Karana from Sun and Moon longitudes.
    
    Args:
        sun_lon: Sun's sidereal longitude (0-360)
        moon_lon: Moon's sidereal longitude (0-360)
    
    Returns:
        tuple: (karana_name, karana_number)
        - karana_name: String name of the Karana
        - karana_number: 1-60 position in the lunar month
    """
    # Calculate tithi angle (Moon - Sun), normalized to 0-360
    tithi_angle = normalize(moon_lon - sun_lon)
    
    # Each Karana = 6 degrees of separation
    # Karana number (1-60)
    karana_num = int(tithi_angle / 6) + 1
    
    # Handle edge case at exactly 360 degrees
    if karana_num > 60:
        karana_num = 60
    
    # Determine Karana name
    if karana_num in STHIRA_KARANAS:
        # Sthira (Fixed) Karana
        karana_name = STHIRA_KARANAS[karana_num]
    else:
        # Chara (Movable) Karana - cycles through positions 2-56
        # Position in the 7-karana cycle (0-6)
        cycle_pos = (karana_num - 2) % 7
        karana_name = CHARA_KARANAS[cycle_pos]
    
    return karana_name, karana_num


def is_vishti_karana(sun_lon, moon_lon):
    """
    Check if the current Karana is Vishti (Bhadra).
    
    Vishti Karana occurs 8 times per lunar month at positions:
    8, 15, 22, 29, 36, 43, 50, 57 (but 57 is actually Shakuni)
    
    Actually: In the Chara cycle, Vishti is the 7th karana.
    So positions are: 8, 15, 22, 29, 36, 43, 50, 56
    (Starting from position 2, every 7th is Vishti: 2+6=8, 9+6=15, etc.)
    
    Args:
        sun_lon: Sun's sidereal longitude
        moon_lon: Moon's sidereal longitude
    
    Returns:
        bool: True if currently in Vishti Karana
    """
    name, num = get_karana(sun_lon, moon_lon)
    return name == "Vishti"


def get_karana_info(sun_lon, moon_lon):
    """
    Get detailed Karana information.
    
    Returns:
        dict with keys:
        - name: Karana name
        - number: Position (1-60)
        - type: "Sthira" or "Chara"
        - is_vishti: Boolean
        - tithi_angle: Moon-Sun elongation in degrees
    """
    tithi_angle = normalize(moon_lon - sun_lon)
    name, num = get_karana(sun_lon, moon_lon)
    
    return {
        "name": name,
        "number": num,
        "type": "Sthira" if num in STHIRA_KARANAS else "Chara",
        "is_vishti": name == "Vishti",
        "tithi_angle": tithi_angle
    }
