
try:
    from astrology.dasha.vimsottari import get_dasha_balance
    print("Import successful")
    
    moon_lon = 275.0 # Approx U.Ashadha
    res = get_dasha_balance(moon_lon)
    print("Call successful:", res)
    
except Exception as e:
    print("Error:", e)
    import traceback
    traceback.print_exc()
