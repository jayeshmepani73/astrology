
"""
Kaalsarp Dosha Calculator.
Checks if all planets (Sun to Saturn) are hemmed between Rahu and Ketu.
"""

KAALSARP_TYPES = {
    1: "Anant",
    2: "Kulik",
    3: "Vasuki",
    4: "Shankhpal",
    5: "Padma",
    6: "Mahapadma",
    7: "Takshak",
    8: "Karkotak",
    9: "Shankhchud",
    10: "Ghatak",
    11: "Vishdhar",
    12: "Sheshnag"
}

def check_kaalsarp(planets, asc_deg):
    """
    Checks Kaalsarp Yoga.
    Returns: Is_Present, Type, Name, Direction.
    """
    rahu_lon = planets["Rahu"]
    ketu_lon = planets["Ketu"]
    
    # Normalize angles 0-360
    # Axis could be Rahu->Ketu (Ascending) or Ketu->Rahu (Descending).
    
    # We check if ALL 7 planets (Sun, Moon, Mars, Mer, Jup, Ven, Sat) 
    # are on one side of the axis.
    
    bodies = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    lons = [planets[b] for b in bodies]
    
    # Check Side 1: Rahu to Ketu (Counter-Clockwise)
    # Are all lons in (Rahu, Ketu)?
    # Need to handle wrap around 360.
    
    def is_between(lon, start, end):
        if start < end:
            return start <= lon <= end
        else:
            return (start <= lon < 360) or (0 <= lon <= end)
            
    all_between_rahu_ketu = all(is_between(l, rahu_lon, ketu_lon) for l in lons)
    all_between_ketu_rahu = all(is_between(l, ketu_lon, rahu_lon) for l in lons)
    
    has_dosha = False
    direction = "None"
    
    if all_between_rahu_ketu:
        has_dosha = True
        direction = "Ascending (Rahu to Ketu)" # Savya
    elif all_between_ketu_rahu:
        has_dosha = True
        direction = "Descending (Ketu to Rahu)" # Apasavya
        
    # Check for Partial (If Moon is outside/conjunct?)
    # For now, strict check.
    
    # Determine Type based on Rahu House
    rahu_house = (int(rahu_lon / 30) - int(asc_deg / 30)) % 12 + 1
    type_name = KAALSARP_TYPES.get(rahu_house, "Unknown")
    
    analysis = "No Kaalsarp Dosha Detected."
    if has_dosha:
        analysis = f"{type_name} Kaalsarp Yoga is formed ({direction})."
        
    return {
        "Has_Dosha": has_dosha,
        "Type": type_name if has_dosha else "None",
        "Direction": direction,
        "Description": analysis
    }
