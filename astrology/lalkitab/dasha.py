
# Lal Kitab 35-Year Cycle Dasha
# Sequence and Duration (Years)
LK_DASHA_SEQ = [
    ("Jupiter", 6),
    ("Sun", 2),
    ("Moon", 1),
    ("Venus", 3),
    ("Mars", 6),
    ("Mercury", 2),
    ("Saturn", 6),
    ("Rahu", 6),
    ("Ketu", 3)
]
# Total = 35 Years.

def calculate_lk_35_year_cycle(current_age_years):
    """
    Calculates the detailed Lal Kitab 35-Year Dasha status for a given age.
    The cycle repeats every 35 years.
    
    Args:
        current_age_years (float): Age of native in years.
        
    Returns:
        dict: Detailed dasha info.
    """
    cycle_num = int(current_age_years // 35) + 1
    age_in_cycle = current_age_years % 35
    
    accum = 0.0
    current_dasha = None
    
    # 1. Maha Dasha (Planet)
    for planet, dur in LK_DASHA_SEQ:
        if accum <= age_in_cycle < (accum + dur):
            current_dasha = {
                "system": "Lal Kitab 35-Year Cycle",
                "cycle_number": cycle_num,
                "maha_dasha": planet,
                "duration": dur,
                "start_age": cycle_num * 35 - 35 + accum,
                "end_age": cycle_num * 35 - 35 + accum + dur,
                "balance_remaining": (accum + dur) - age_in_cycle
            }
            break
        accum += dur
        
    # 2. Antara (Sub-Period)
    # Lal Kitab Antara Logic:
    # usually 3 sub-periods in each Mahadasha?
    # Or equal distribution?
    # Common rule: The planet's own period is first?
    # "Ketu comes in Jupiter, Jupiter in Sun..." (Grammar is complex).
    # Simplified approach for "Core System": Just return Mahadasha.
    
    return current_dasha
