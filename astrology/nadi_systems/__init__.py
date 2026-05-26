from astrology.constants import NON_SAGE_NADI_LIST, SAGE_NADI_LIST

from .non_sage_nadi import NonSageNadi
from .sage_nadi import SageNadi


def calculate_all_nadi_systems(birth_data):
    """
    Facade to calculate all Sage and Non-Sage Nadi systems.
    Drastically flattened output for systems sharing the Standard Nadi Amsa methodology.
    """
    sage = SageNadi()
    non_sage = NonSageNadi()

    results = {}

    # 1. Specialized Systems (Unique logic/output structure)
    # These cannot be merged because their JSON schema is different
    results["Agastya_Nadi"] = sage.calculate_agastya_nadi(birth_data)
    results["Bhrigu_Nandi_Nadi"] = sage.calculate_bhrigu_nadi(birth_data)
    results["Saptarishi_Nadi"] = sage.calculate_saptarishi_nadi(birth_data)
    results["Dhruva_Nadi"] = sage.calculate_dhruva_nadi(birth_data)
    results["Kaushika_Nadi"] = sage.calculate_kaushika_nadi(birth_data)

    # Planetary Nadis (Chart Rotation) - Unique per planet
    planet_map = {
        "Surya": "Sun",
        "Chandra": "Moon",
        "Kuja": "Mars",
        "Budha": "Mercury",
        "Guru": "Jupiter",
        "Shukra": "Venus",
        "Shani": "Saturn",
    }

    planetary_nadis = {}
    for name, p_name in planet_map.items():
        if name in NON_SAGE_NADI_LIST:
            planetary_nadis[name] = non_sage.calculate_planetary_nadi(
                p_name, birth_data
            )
    results["Planetary_Nadis"] = planetary_nadis

    # 2. Standard Systems (Shared Nadi Amsa + Navamsa methodology)
    # Collect all names that fall into this category
    standard_systems_list = []

    # A. Sage Nadis (excluding the specialized ones handled above)
    specialized_sages = ["Agastya", "Bhrigu", "Saptarishi", "Dhruva", "Kaushika"]

    for name in SAGE_NADI_LIST:
        if name not in specialized_sages:
            standard_systems_list.append(f"{name} Nadi")

    # B. Non-Sage Nadis (Deities/Temple) - Excluding Planetary & Chandra Kala (handled below/merged)
    # Actually, Chandra Kala IS the standard definition, so it belongs here.

    for name in NON_SAGE_NADI_LIST:
        if name in planet_map:
            continue  # Already handled
        if name == "Chandra_Kala":
            standard_systems_list.append("Chandra Kala Nadi (Deva Keralam)")
        elif (
            name == "Dhruva"
        ):  # Dhruva is in Sage list? No, usually separate. Check constants.
            # In constants, Dhruva is in NON_SAGE_NADI_LIST?
            # If so, it was handled in specialized_sages block if sage.calculate_dhruva exists.
            # Sage class HAS calculate_dhruva_nadi.
            pass
        else:
            standard_systems_list.append(f"{name} Nadi")

    # Calculate Data ONCE
    # We use the generic handler to get the data
    base_data = sage.calculate_generic_sage_nadi("Standard", birth_data)

    # Construct the Consolidated Block
    results["Standard_Nadi_Systems"] = {
        "description": "Systems using Nadi Amsa (D150) and Navamsa (D9) indexing.",
        "systems_covered": sorted(standard_systems_list),
        "nadi_amsa": base_data["nadi_amsa"],
        "navamsa_positions": base_data["navamsa_positions"],
    }

    return results
