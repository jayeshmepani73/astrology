from astronomy.ephemeris import normalize, to_dms

def calculate_sphutas(planets, asc_lon, gulika_lon):
    """
    Calculate Sphutas (Sensitive Points).
    
    Beeja Sphuta (Male): Sun + Venus + Jupiter
    Kshetra Sphuta (Female): Moon + Mars + Jupiter
    Tithi Sphuta: Moon - Sun
    Yoga Sphuta: Sun + Moon
    TriSphuta: Lagna + Moon + Gulika
    ChatusSphuta: TriSphuta + Sun
    PanchaSphuta: ChatusSphuta + Rahu
    """
    
    # Needs: Sun, Moon, Mars, Jupiter, Venus, Rahu, Asc, Gulika.
    # Assumes 'planets' dict has standard keys 'Sun', 'Moon', etc.
    # Note: Case sensitivity check. Our PLANETS dict uses 'Sun', 'Moon'...
    
    sun = planets.get('Sun', 0.0)
    moon = planets.get('Moon', 0.0)
    mars = planets.get('Mars', 0.0)
    mercury = planets.get('Mercury', 0.0)
    jupiter = planets.get('Jupiter', 0.0)
    venus = planets.get('Venus', 0.0)
    saturn = planets.get('Saturn', 0.0)
    rahu = planets.get('Rahu', 0.0)
    ketu = planets.get('Ketu', 0.0)
    
    beeja = normalize(sun + venus + jupiter)
    kshetra = normalize(moon + mars + jupiter)
    tithi = normalize(moon - sun)
    yoga = normalize(sun + moon)
    
    # TriSphuta (Lagna + Moon + Gulika)
    # Check if Gulika is present. If typically calculated separately.
    tri = normalize(asc_lon + moon + gulika_lon)
    
    chatus = normalize(tri + sun)
    
    pancha = normalize(chatus + rahu)
    
    return {
        "Beeja Sphuta": beeja,
        "Kshetra Sphuta": kshetra,
        "Tithi Sphuta": tithi,
        "Yoga Sphuta": yoga,
        "TriSphuta": tri,
        "ChatusSphuta": chatus,
        "PanchaSphuta": pancha
    }

def get_formatted_sphutas(planets, asc_lon, gulika_lon):
    """Return Sphutas with DMS formatting."""
    raw = calculate_sphutas(planets, asc_lon, gulika_lon)
    return {k: to_dms(v) for k, v in raw.items()}
