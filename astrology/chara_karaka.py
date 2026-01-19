def chara_karakas(planets, scheme="7"):
    """
    Calculates Chara Karakas based on planetary longitudes.
    
    Args:
        planets (dict): {Name: Longitude}
        scheme (str): "7" (default) or "8".
                      "7": Excludes Rahu/Ketu. Order: Atma, Amatya, Bhratri, Matri, Putra, Gnati, Dara.
                      "8": Includes Rahu. Order: Atma, Amatya, Bhratri, Matri, Pitri, Putra, Gnati, Dara.
                      
    Returns:
        dict: {KarakaName: PlanetName}
    """
    # 1. Filter Planets
    grahas_to_consider = []
    
    for p, lon in planets.items():
        if p == "Ketu": continue # Ketu never CK in standard schemes (Moksha karaka)
        
        if scheme == "7" and p == "Rahu": continue
        
        # Longitude in Sign (0-30)
        deg = lon % 30
        
        if p == "Rahu":
            # 2. Rahu Exception: Traverses backwards?
            # Some traditions (e.g. Rath) say for Chara Karaka ranking, 
            # calculate Rahu from END of sign? i.e. 30 - deg?
            # Or use raw degree?
            # Standard Jaimini software (JH) often uses: 30 - deg for Rahu ranking.
            # Let's apply this standard distinction for Rahu.
            effective_deg = 30.0 - deg
        else:
            effective_deg = deg
            
        grahas_to_consider.append((p, effective_deg))
        
    # 3. Sort by Degree (Descending)
    # Tie-breaking rules exist (Atma/Amatya ties), but for standard impl we use simple sort.
    # Logic: Higher degree = Higher status.
    ordered = sorted(grahas_to_consider, key=lambda x: x[1], reverse=True)
    
    # 4. Define Names
    if scheme == "8":
        names = [
            "Atmakaraka", "Amatyakaraka", "Bhratrikaraka", "Matrikaraka",
            "Pitrikaraka", "Putrakaraka", "Gnatikaraka", "Darakaraka"
        ]
    else:
        names = [
            "Atmakaraka", "Amatyakaraka", "Bhratrikaraka",
            "Matrikaraka", "Putrakaraka", "Gnatikaraka", "Darakaraka"
        ]
        
    # Handle mismatch if planet count < expected (e.g. partial data)
    limit = min(len(ordered), len(names))
    
    result = {}
    for i in range(limit):
        result[names[i]] = ordered[i][0]
        
    return result
