
# KP Fortuna Calculation
# Formula: Ascendant + Moon - Sun. (If Day birth).
# What about Night birth?
# Classical Pars Fortuna:
# Day: Asc + Moon - Sun
# Night: Asc + Sun - Moon
# KP System typically uses the Day formula universally for "Fortuna"?
# K.S. Krishnamurti (Reader 3): "Fortuna = Longitude of Ascendant + Longitude of Moon - Longitude of Sun."
# It does not explicitly differentiate Day/Night in some core KP texts, treating it as a sensitive point.
# However, traditional western usage (which KP borrows) distincts.
# We will implement the STANDARD KP FORMULA found in software (Asc + Moon - Sun).

def calculate_fortuna(asc_lon, sun_lon, moon_lon):
    """
    Calculates Pars Fortuna (KP Style).
    Formula: Asc + Moon - Sun.
    """
    f = asc_lon + moon_lon - sun_lon
    f = f % 360
    return f
