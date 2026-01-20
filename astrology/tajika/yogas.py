from astrology.utils import get_angular_distance

# Tajika Orbs (Virupa/Deegrees)
TAJIKA_ORBS = {
    "Sun": 15, "Moon": 12, "Mars": 8, "Mercury": 7, 
    "Jupiter": 9, "Venus": 7, "Saturn": 9
}

# Average Daily Motion (to determine fast/slow)
# Can simply hardcode order: Moon > Merc > Ven > Sun > Mars > Jup > Sat
SPEED_ORDER = ["Moon", "Mercury", "Venus", "Sun", "Mars", "Jupiter", "Saturn"]

def get_tajika_aspect(p1_lon, p2_lon):
    """
    Returns the type of Tajika aspect:
    PK (Pratyak) - Enemy: 1 (Conj), 4, 7, 10
    PT (Pratyak) - Enemy: but Conj is 1.
    Wait, Tajika nomenclature:
    1 (Conj): Vartamana? 
    3, 11: Mitra (Friendly) -> Pratyak? No.
    5, 9: Mitra (Very Friendly)
    4, 10: Kendra (Enemy/Hard)
    1, 7: Kendra (Enemy/Hard)
    
    Returns standard ID: 1, 3, 4, 5, 7, 9, 10, 11 or None.
    """
    # 1-based house distance
    h1 = int(p1_lon / 30)
    h2 = int(p2_lon / 30)
    dist = (h2 - h1) % 12 + 1
    
    if dist in [1, 3, 4, 5, 7, 9, 10, 11]:
        return dist
    return None

def check_ithashala(p_fast, p_slow, p_fast_lon, p_slow_lon, orb_avg):
    """
    Ithashala (Muthashila): Fast planet behind Slow planet, within orb, applying.
    """
    # Check if aspect exists
    asp = get_tajika_aspect(p_fast_lon, p_slow_lon)
    if not asp: return False, None
    
    # Applying check
    # In Tajika, we look at the exact degrees.
    # Fast planet degree must be LESS than Slow planet degree (in the sign).
    # i.e. It is "chasing" the slow planet.
    # But this is rigorous logic. 
    # For aspects (say trine):
    # Fast at 10 deg Aries, Slow at 15 deg Leo.
    # 10 < 15, and they are in trine. Fast is applying to trine (moving to 15).
    # So condition: deg(Fast) < deg(Slow).
    
    deg_fast = p_fast_lon % 30
    deg_slow = p_slow_lon % 30
    
    if deg_fast < deg_slow:
        # Check Orb
        # Orb is average of both orbs (Deeptamsa)
        # distance
        diff = deg_slow - deg_fast
        if diff <= orb_avg:
             return True, "Purna" if diff < 1 else "Ithashala"
             
    return False, None

def check_easarpha(p_fast, p_slow, p_fast_lon, p_slow_lon, orb_avg):
    """
    Easarpha (Musaripha): Fast planet ahead of Slow planet, separating.
    """
    asp = get_tajika_aspect(p_fast_lon, p_slow_lon)
    if not asp: return False
    
    deg_fast = p_fast_lon % 30
    deg_slow = p_slow_lon % 30
    
    if deg_fast > deg_slow:
        diff = deg_fast - deg_slow
        if diff <= orb_avg:
            return True
    return False

def calculate_tajika_yogas(planets):
    """
    Calculates primary Tajika Yogas between all pairs.
    """
    yogas = []
    
    # Sort planets by speed for easier pairs
    # Note: dict iteration is arbitrary order.
    # We explicitly pair names.
    planet_names = [p for p in SPEED_ORDER if p in planets]
    
    for i in range(len(planet_names)):
        for j in range(i+1, len(planet_names)):
            fast = planet_names[i]
            slow = planet_names[j]
            
            l_fast = planets[fast]
            l_slow = planets[slow]
            
            avg_orb = (TAJIKA_ORBS[fast] + TAJIKA_ORBS[slow]) / 2.0
            
            # 1. Ithashala
            is_itha, label = check_ithashala(fast, slow, l_fast, l_slow, avg_orb)
            if is_itha:
                yogas.append({
                    "type": "Ithashala", 
                    "subtype": label,
                    "planets": [fast, slow],
                    "desc": f"{fast} applying to {slow} within orb."
                })
                
            # 2. Easarpha
            is_easa = check_easarpha(fast, slow, l_fast, l_slow, avg_orb)
            if is_easa:
                yogas.append({
                    "type": "Easarpha",
                    "planets": [fast, slow],
                    "desc": f"{fast} separating from {slow}."
                })
                
            # 3. Nakta (Transfer of Light)
            # Needs 3 planets. Harder to loop in pairwise.
            # We skip multi-planet yogas in this basic pairwise loop.
            
    # Post-Loop Check for Nakta / Yamaya (3 Planet Combos)
    # Nakta: Fast(A) no aspect with Slow(C). But Fast(A) aspects Medium(B), and Medium(B) aspects Slow(C).
    # Actually: A (Fast) -> B (Fast) -> C (Slow). 
    # Usually: A and C no aspect. B is faster than A? 
    # Definition: A (Fast) and C (Slow) have no aspect. But B (in between speed) aspects both?
    # Or B is faster than both? "Nakta" usually means a faster planet connects two non-aspecting ones.
    
    return yogas
