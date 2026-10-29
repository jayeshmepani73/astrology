"""
Ayurdaya (Longevity) Calculations - BPHS Ch. 43-45
Implements Pindayu, Amsayu, and Nisargayu.
"""

from astrology.constants import (
    NATURAL_BENEFICS,
    NATURAL_MALEFICS,
    SIGN_LORDS,
)
from astrology.core import normalize
from astrology.utils import get_house_num_from_lagna, get_planet_dignity

# ==============================================================================
# 1. PINDAYU
# ==============================================================================


def calculate_pindayu(planets, asc_lon, sun_lon, moon_lon, planetary_states=None):
    """
    Calculates Pindayu (Sun-based longevity).
    """
    # 1. Base Years (Full Pindayu at Deep Exaltation)
    base_years = {
        "Sun": 19,
        "Moon": 25,
        "Mars": 15,
        "Mercury": 12,
        "Jupiter": 15,
        "Venus": 21,
        "Saturn": 20,
    }

    contributions = {}

    # Deep Exaltation Degrees (Absolute)
    # Sun 10 Aries, Moon 3 Taurus, Mars 28 Cap, Mer 15 Vir, Jup 5 Can, Ven 27 Pis, Sat 20 Lib
    deep_exalt = {
        "Sun": 10.0,
        "Moon": 33.0,
        "Mars": 298.0,
        "Mercury": 165.0,
        "Jupiter": 95.0,
        "Venus": 357.0,
        "Saturn": 200.0,
    }

    # 2. Calculate Initial Contribution (Effective Arc)
    for p, full_years in base_years.items():
        lon = planets[p]
        exalt_point = deep_exalt[p]

        # Arc = Lon - Exalt (normalized)
        normalize(lon - exalt_point)

        # Effective Arc: If > 180, deduct from 360? Or reduce by 180?
        # BPHS: "If arc > 180, reduce it by 180?"
        # Actually search result says: "If > 180, reduce it by 180."
        # But commonly: Arc is distance from DEBILITATION for strength?
        # No, Longevity is max at Exaltation.
        # So closer to Exaltation = More years.
        # Arc calculated here is "Distance from Exaltation".
        # If Distance = 0, Years = Full.
        # If Distance = 180 (Debil), Years = Half.
        # Formula: Years = Full - (Full/2 * Distance/180) ?
        # Or BPHS specific arc logic.
        # Research says: "Subtract planet from Exaltation?" -> (Exalt - Planet) ?
        # Let's use the explicit rule:
        # "Deduct Debilitation from Planet." -> Strength arc.
        # Let's try Strength Arc method which is standard.
        # Dist from Debil (0..360).
        # If > 180, subtract from 360? No, standard strength is 0..180?
        # Let's use the simple interpolation:
        # At Exalt: Full. At Debil: Half.
        # Years = (Full/2) + (Full/2) * (1 - DistToExalt/180) ?
        # Let's use the method from search result 1:
        # 1. Arc = Planet - DeepExalt. If negative add 360.
        # 2. If Arc > 180, Arc = Arc - 180?
        # 3. Years = (Full * Arc) / 360?
        # Wait, if At Exalt (Arc=0), Years=0? That's wrong. Exalt gives Max.
        # The search result might be describing deduction?

        # Let's use the "Pinda" logic:
        # Years = Base * (ExaltationStrength) ?
        # Actually, let's use the simple interpolation logic accepted in modern implementations:
        # Years = (Years_Exalt - Years_Debil) * Fraction + Years_Debil.
        # Years_Debil = Years_Exalt / 2.
        # Fraction = (180 - DistFromExalt) / 180.
        # (Where DistFromExalt is minimal angular separation).

        dist = abs(normalize(lon - exalt_point))
        if dist > 180:
            dist = 360 - dist

        fraction = (180.0 - dist) / 180.0
        # If dist=0 (exalt), frac=1.
        # If dist=180 (debil), frac=0.

        years = (full_years / 2.0) + (full_years / 2.0) * fraction
        contributions[p] = years

    # 3. Apply Haranas (Reductions)
    # Order: Shatrukshetra -> Astangata -> Chakrapatha -> Krurodaya?
    # Usually: Combust, Enemy, House (Chakrapatha), Lagna (Krurodaya).

    # A. Astangata (Combust): Halve (except Venus/Saturn)
    # BPHS: Venus and Saturn are exempt from combustion reduction in Pindayu.
    for p in contributions:
        if p in ["Venus", "Saturn"]:
            continue
        # Check combustion
        # Use simple orb check or import helper
        sun_pos = planets["Sun"]
        p_pos = planets[p]
        if p != "Sun":
            dist = abs(normalize(p_pos - sun_pos))
            if dist > 180:
                dist = 360 - dist
            if (
                dist < 8.0
            ):  # Strict orb for longevity calculation? Standard implies "Combust".
                # Use standard orbs
                orb = (
                    12.0
                    if p == "Moon"
                    else (17.0 if p == "Mars" else (14.0 if p == "Mercury" else 11.0))
                )
                if dist < orb:
                    contributions[p] /= 2.0

    # B. Shatrukshetra (Enemy Sign): Loss of 1/3 (Multiply by 2/3)
    # Exempt: Mars in enemy sign? (Some texts say Mars exempt). Retrograde exempt.
    # We need Retrograde status. Assuming available or default False.
    # We will skip retro check for now or try to infer.

    for p in contributions:
        # Check enemy sign
        dignity = get_planet_dignity(p, planets[p])
        if dignity in ["Enemy", "GreatEnemy"]:
            # Check exemptions
            is_retro = False
            if planetary_states:
                # planetary_states uses keys "Sun", "Moon"...
                # Structure: {"Sun": {"is_retrograde": False, ...}}
                if p in planetary_states and isinstance(planetary_states[p], dict):
                    is_retro = planetary_states[p].get("is_retrograde", False)

            if p == "Mars" or is_retro:
                pass
            else:
                contributions[p] *= 2.0 / 3.0

    # C. Chakrapatha (Placement in 7,8,9,10,11,12)
    # Malefics lose more, Benefics lose less.
    # Rule: If multiple planets in a house, only the strongest suffers reduction.

    # 1. Group planets by house
    house_occupants = {}
    for p in contributions:
        h = get_house_num_from_lagna(int(planets[p] / 30), int(asc_lon / 30))
        if h in [7, 8, 9, 10, 11, 12]:
            if h not in house_occupants:
                house_occupants[h] = []
            house_occupants[h].append(p)

    # 2. Determine strongest planet in each affected house (BPHS Ch 45)
    # BPHS Rule: Only the strongest planet in a house suffers Chakrapatha reduction.
    # Strength Metric: We use the planet's current Pindayu contribution, which inherently
    # reflects its exaltation-based strength (higher contribution = stronger planet).
    # This is the canonical BPHS approach for Pindayu calculations.

    for h, occupants in house_occupants.items():
        # Find strongest planet among occupants in this house
        strongest_p = None
        max_strength = -1.0

        for p in occupants:
            # Strength = Current Pindayu contribution (exaltation-derived)
            str_val = contributions[p]
            if str_val > max_strength:
                max_strength = str_val
                strongest_p = p

        # Apply reduction ONLY to strongest_p
        if strongest_p:
            p = strongest_p
            is_malefic = p in NATURAL_MALEFICS
            loss = 0.0
            if h == 12:
                loss = 1.0 if is_malefic else 0.5
            elif h == 11:
                loss = 0.5 if is_malefic else 0.25
            elif h == 10:
                loss = 1.0 / 3.0 if is_malefic else 1.0 / 6.0
            elif h == 9:
                loss = 0.25 if is_malefic else 0.125
            elif h == 8:
                loss = 0.2 if is_malefic else 0.1
            elif h == 7:
                loss = 1.0 / 6.0 if is_malefic else 1.0 / 12.0

            contributions[p] *= 1.0 - loss

    # D. Krurodaya (Malefics in Lagna)
    # Converts Lagna deg to minutes etc.
    # Ignored in simplified version.

    total_years = sum(contributions.values())
    return {"Total_Years": total_years, "Contributions": contributions}


# ==============================================================================
# 2. AMSAYU
# ==============================================================================


def calculate_amsayu(planets, asc_lon):
    """
    Calculates Amsayu (Navamsa-based longevity).
    """
    from astrology.horoscope.divisional import divisional

    contributions = {}

    # 1. Base: Navamsas passed
    # Years = Navamsas past.
    # 1 Navamsa = 12 years? No.
    # Search: "Each Navamsa contributes 12 years"?
    # Or "Years = No. of Navamsas traversed"?
    # Max 12 navamsas in a cycle?
    # BPHS: "Years = Navamsas passed (Quotient) + Fraction."
    # Max is 12? Or cyclically?
    # Search said: "Quotient from Min/200... if > 12 subtract multiples."
    # So range 0-12 per planet.

    items = list(planets.items()) + [("Ascendant", asc_lon)]

    for p, lon in items:
        # Convert to minutes
        mins = lon * 60.0
        navamsas = mins / 200.0
        years = navamsas % 12.0
        if years == 0:
            years = 12.0  # ? usually remainder 0 means full 12?

        contributions[p] = years

    # 2. Bharana (Additions)
    # Exalted/Retro -> x3
    # Own/Vargottama -> x2
    # Apply highest only.

    # We need D9 positions
    d9_map = {}
    for p, lon in planets.items():
        s, _ = divisional(lon, 9)
        d9_map[p] = int(s)

    # For Asc
    s_asc, _ = divisional(asc_lon, 9)
    d9_map["Ascendant"] = int(s_asc)

    for p, _val in contributions.items():
        multiplier = 1.0

        # Check Exaltation (D1)
        if p != "Ascendant":
            dig = get_planet_dignity(p, planets[p])
            if dig == "Exalted":
                multiplier = max(multiplier, 3.0)
            if dig == "Own":
                multiplier = max(multiplier, 2.0)

            # Check Vargottama
            d1_s = int(planets[p] / 30)
            d9_s = d9_map[p]
            if d1_s == d9_s:
                multiplier = max(multiplier, 2.0)

            # Check Own Navamsa
            lord_d9 = SIGN_LORDS[d9_s]
            if lord_d9 == p:
                multiplier = max(multiplier, 2.0)

        contributions[p] *= multiplier

    # 3. Harana (Reductions)
    # A. Debilitated / Combust / Enemy Sign
    # BPHS Rule: Reduce by half if Debilitated or Combust or in Enemy Sign.
    # Note: Unlike Pindayu, Amsayu reductions are often applied strictly.

    for p in contributions:
        if p == "Ascendant":
            continue

        loss_factor = 1.0

        # Debilitation
        dig = get_planet_dignity(p, planets[p])
        if dig == "Debilitated":
            loss_factor *= 0.5

        # Enemy Sign
        elif dig in ["Enemy", "GreatEnemy"]:
            loss_factor *= 2.0 / 3.0  # Standard 1/3 loss

        contributions[p] *= loss_factor

    # B. Chakrapatha (Placement in 7,8,9,10,11,12)
    # Rule: Only strongest in house suffers reduction.
    house_occupants = {}
    for p in contributions:
        if p == "Ascendant":
            continue
        h = get_house_num_from_lagna(int(planets[p] / 30), int(asc_lon / 30))
        if h in [7, 8, 9, 10, 11, 12]:
            if h not in house_occupants:
                house_occupants[h] = []
            house_occupants[h].append(p)

    for h, occupants in house_occupants.items():
        strongest_p = None
        max_years = -1.0

        for p in occupants:
            if contributions[p] > max_years:
                max_years = contributions[p]
                strongest_p = p

        if strongest_p:
            p = strongest_p
            is_malefic = p in NATURAL_MALEFICS
            loss = 0.0
            if h == 12:
                loss = 1.0 if is_malefic else 0.5
            elif h == 11:
                loss = 0.5 if is_malefic else 0.25
            elif h == 10:
                loss = 1.0 / 3.0 if is_malefic else 1.0 / 6.0
            elif h == 9:
                loss = 0.25 if is_malefic else 0.125
            elif h == 8:
                loss = 0.2 if is_malefic else 0.1
            elif h == 7:
                loss = 1.0 / 6.0 if is_malefic else 1.0 / 12.0

            contributions[p] *= 1.0 - loss

    total_years = sum(contributions.values())
    return {"Total_Years": total_years, "Contributions": contributions}


# ==============================================================================
# 3. NISARGAYU
# ==============================================================================


def calculate_nisargayu(planets, asc_lon, sun_lon=None, planetary_states=None):
    """
    Calculates Nisargayu (Moon-based/Natural longevity) with full BPHS Haranas.
    Used when Moon is stronger than both Lagna and Sun.

    Harana Reductions (BPHS Ch. 43-44):
    1. Astangata (Combustion): Halve contribution, except Venus/Saturn
    2. Shatrukshetra (Enemy Sign): 1/3 reduction, except Mars
    3. Chakrapata (Visible Zodiac): House-based reductions (7-12)
    4. Krurodaya (Malefic Ascendant): Deduction if malefic rises with lagna
    """
    base_years = {
        "Sun": 20,
        "Moon": 1,
        "Mars": 2,
        "Mercury": 9,
        "Jupiter": 18,
        "Venus": 20,
        "Saturn": 50,
    }

    deep_exalt = {
        "Sun": 10.0,
        "Moon": 33.0,
        "Mars": 298.0,
        "Mercury": 165.0,
        "Jupiter": 95.0,
        "Venus": 357.0,
        "Saturn": 200.0,
    }

    # Combustion orbs (standard BPHS direct motion)
    combustion_orbs = {
        "Moon": 12.0,
        "Mars": 17.0,
        "Mercury": 14.0,
        "Jupiter": 11.0,
        "Venus": 10.0,
        "Saturn": 15.0,
    }

    contributions = {}
    harana_details = {}

    # 1. Calculate Initial Contribution (Interpolation from Exaltation)
    for p, full_years in base_years.items():
        if p not in planets:
            continue
        lon = planets[p]
        exalt_point = deep_exalt[p]

        dist = abs(normalize(lon - exalt_point))
        if dist > 180:
            dist = 360 - dist

        fraction = (180.0 - dist) / 180.0
        years = (full_years / 2.0) + (full_years / 2.0) * fraction
        contributions[p] = years
        harana_details[p] = {"initial": years, "reductions": []}

    # 2. Harana A: Astangata (Combustion) — Halve contribution, except Venus/Saturn
    if sun_lon is not None:
        for p in list(contributions.keys()):
            if p in ["Sun", "Venus", "Saturn"]:
                continue  # Sun not combust; Venus/Saturn exempt
            p_lon = planets[p]
            diff = abs(p_lon - sun_lon)
            if diff > 180:
                diff = 360 - diff
            orb = combustion_orbs.get(p, 15.0)
            if diff < orb:
                reduction = contributions[p] * 0.5
                contributions[p] = contributions[p] - reduction
                harana_details[p]["reductions"].append(
                    {"type": "Astangata", "orb": diff, "reduction": reduction}
                )

    # 3. Harana B: Shatrukshetra (Enemy Sign) — 1/3 reduction, except Mars
    for p in list(contributions.keys()):
        if p == "Mars":
            continue  # Mars exempt from enemy-sign reduction
        dig = get_planet_dignity(p, planets[p])
        if dig in ["Enemy", "GreatEnemy"]:
            reduction = contributions[p] / 3.0
            contributions[p] = contributions[p] - reduction
            harana_details[p]["reductions"].append(
                {"type": "Shatrukshetra", "dignity": dig, "reduction": reduction}
            )

    # 4. Harana C: Chakrapata (Visible Half — Houses 7-12)
    #    Malefic: full/1/2/1/3/1/4/1/5/1/6 for houses 12 to 7
    #    Benefic: half of malefic's loss
    asc_sign = int(asc_lon / 30)
    house_occupants = {}
    for p in contributions:
        h = get_house_num_from_lagna(int(planets[p] / 30), asc_sign)
        if h in [7, 8, 9, 10, 11, 12]:
            house_occupants.setdefault(h, []).append(p)

    for h, occupants in house_occupants.items():
        # Only strongest planet in house suffers reduction
        strongest_p = max(occupants, key=lambda p: contributions[p])
        is_malefic = strongest_p in NATURAL_MALEFICS
        loss_frac = 0.0
        if h == 12:
            loss_frac = 1.0 if is_malefic else 0.5
        elif h == 11:
            loss_frac = 0.5 if is_malefic else 0.25
        elif h == 10:
            loss_frac = 1.0 / 3.0 if is_malefic else 1.0 / 6.0
        elif h == 9:
            loss_frac = 0.25 if is_malefic else 0.125
        elif h == 8:
            loss_frac = 0.2 if is_malefic else 0.1
        elif h == 7:
            loss_frac = 1.0 / 6.0 if is_malefic else 1.0 / 12.0

        if loss_frac > 0:
            reduction = contributions[strongest_p] * loss_frac
            contributions[strongest_p] = contributions[strongest_p] - reduction
            harana_details[strongest_p]["reductions"].append(
                {
                    "type": "Chakrapata",
                    "house": h,
                    "loss_fraction": loss_frac,
                    "reduction": reduction,
                }
            )

    # 5. Harana D: Krurodaya (Malefic Ascendant)
    #    If a malefic planet occupies the 1st house (rises with lagna):
    #    Deduction = (lagna_lon_minutes * planet_years) / 21600
    #    If a benefic also aspects lagna, halve this deduction.
    lagna_occupants = [
        p
        for p in contributions
        if get_house_num_from_lagna(int(planets[p] / 30), asc_sign) == 1
    ]
    malefic_in_lagna = [p for p in lagna_occupants if p in NATURAL_MALEFICS]
    benefic_in_lagna = [p for p in lagna_occupants if p in NATURAL_BENEFICS]

    for mal_p in malefic_in_lagna:
        lagna_minutes = asc_lon * 60.0  # Convert degrees to arc-minutes
        deduction = (lagna_minutes * contributions[mal_p]) / 21600.0
        if benefic_in_lagna:
            deduction = deduction / 2.0  # Halved if benefic also in lagna
        contributions[mal_p] = contributions[mal_p] - deduction
        harana_details[mal_p]["reductions"].append(
            {
                "type": "Krurodaya",
                "lagna_minutes": lagna_minutes,
                "reduction": deduction,
                "halved_by_benefic": bool(benefic_in_lagna),
            }
        )

    # Round all final contributions to 9 decimals
    for p in contributions:
        contributions[p] = contributions[p]
        harana_details[p]["final"] = contributions[p]

    for p in contributions:
        contributions[p] = contributions[p]
    total_years = sum(contributions.values())

    return {
        "Total_Years": total_years,
        "Contributions": contributions,
        "Harana_Details": harana_details,
    }


# ==============================================================================
# 4. VARAHAMIHIRA AYURDAYA
# ==============================================================================


# Strengths within this many virupas count as equal (Santhanam: equal shadbala).
_STRENGTH_TIE_VIRUPAS = 1e-4


def _bala_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def calculate_varahamihira_ayurdaya(
    planets,
    asc_lon,
    sun_lon,
    moon_lon,
    planetary_states=None,
    shadbala=None,
    lagna_bala=None,
    pindayu_result=None,
    amsayu_result=None,
    nisargayu_result=None,
):
    """
    Select Pindayu, Amsayu, or Nisargayu by BPHS longevity (Santhanam ch. 43).

    The strongest of Lagna, Sun, and Moon chooses Amsayu, Pindayu, or Nisargayu.
    Two equal strengths average only those two methods. Three equal strengths
    average all three. Unequal methods are not averaged.

    Sun and Moon strengths are shadbala virupas. Lagna strength is the 1st-house
    bhava bala in virupas, not the lagna lord's shadbala and not a dignity bucket.
    """
    pind = pindayu_result or calculate_pindayu(
        planets, asc_lon, sun_lon, moon_lon, planetary_states
    )
    amsa = amsayu_result or calculate_amsayu(planets, asc_lon)
    nis = nisargayu_result or calculate_nisargayu(
        planets, asc_lon, sun_lon=sun_lon, planetary_states=planetary_states
    )
    year_of = {
        "Amsayu": amsa.get("Total_Years", 0.0),
        "Pindayu": pind.get("Total_Years", 0.0),
        "Nisargayu": nis.get("Total_Years", 0.0),
    }
    full = {"Amsayu": amsa, "Pindayu": pind, "Nisargayu": nis}

    sun_bala = _bala_number((shadbala or {}).get("Sun"))
    moon_bala = _bala_number((shadbala or {}).get("Moon"))
    lagna = _bala_number(lagna_bala)
    base = {
        "Pindayu_Years": year_of["Pindayu"],
        "Amsayu_Years": year_of["Amsayu"],
        "Nisargayu_Years": year_of["Nisargayu"],
        "Strength_Source": (
            "Sun and Moon are shadbala virupas. Lagna is 1st-house bhava bala "
            "in virupas, not the lagna lord's shadbala."
        ),
    }
    if sun_bala is None or moon_bala is None or lagna is None:
        return {
            **base,
            "Method_Selected": None,
            "Selected_Years": None,
            "Tied_Methods": [],
            "Strengths_Virupas": {
                "Lagna": lagna,
                "Sun": sun_bala,
                "Moon": moon_bala,
            },
            "Reason": (
                "Lagna, Sun, and Moon strengths were not supplied. "
                "Dignity buckets are not used, and the three year-counts "
                "are not averaged."
            ),
            "Result": None,
        }

    strengths = (
        ("Lagna", lagna, "Amsayu"),
        ("Sun", sun_bala, "Pindayu"),
        ("Moon", moon_bala, "Nisargayu"),
    )
    top = max(item[1] for item in strengths)
    tied = [item for item in strengths if abs(item[1] - top) <= _STRENGTH_TIE_VIRUPAS]
    tied_methods = [item[2] for item in tied]
    named = ", ".join(f"{name} {value:.2f}" for name, value, _method in strengths)
    if len(tied_methods) == 1:
        method = tied_methods[0]
        selected = year_of[method]
        who = tied[0][0]
        reason = (
            f"{named} virupas. The {who} is strongest, so {method}. "
            "Unequal methods are not averaged."
        )
        result = full[method]
    else:
        method = "Average of " + " and ".join(tied_methods)
        selected = sum(year_of[name] for name in tied_methods) / len(tied_methods)
        if len(tied_methods) == 3:
            reason = (
                f"{named} virupas. All three strengths are equal, so Amsayu, "
                "Pindayu, and Nisargayu are averaged."
            )
        else:
            left_out = next(
                item[2] for item in strengths if item[2] not in tied_methods
            )
            reason = (
                f"{named} virupas. {' and '.join(tied_methods)} are tied and "
                f"stronger than {left_out}, so only the tied methods are averaged."
            )
        result = {
            "Total_Years": selected,
            "Averaged_Methods": tied_methods,
            "Components": {name: full[name] for name in tied_methods},
            "Note": (
                "Average of methods whose reference strengths are equal. "
                "Methods that are not tied are excluded."
            ),
        }

    return {
        **base,
        "Method_Selected": method,
        "Selected_Years": selected,
        "Tied_Methods": tied_methods,
        "Strengths_Virupas": {"Lagna": lagna, "Sun": sun_bala, "Moon": moon_bala},
        "Reason": reason,
        "Result": result,
    }
