import os
import sys

# Ensure project root is in path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

from astrology.utils import (
    SIGNS_EN,
    check_dusthana,
    check_kendra,
    check_trikona,
    check_upachaya,
    get_degree_in_sign,
    get_dispositor_chain,
    get_functional_nature,
    get_house_num_from_lagna,
    get_nakshatra,
    get_nakshatra_lord,
    get_planet_dignity,
    get_rashi_aspects,
    get_sign,
)
from astronomy.ephemeris import get_ascendant, get_planets
from config import BIRTH

# Constants for Nakshatra Names
NAKSHATRAS = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]


def format_chain(chain_data):
    if not chain_data:
        return "N/A"
    type_ = chain_data.get("type")
    chain_list = chain_data.get("chain", [])

    # Format: Mars(Db) -> Moon(Nu)
    formatted = " -> ".join([f"{n['planet']}({n['dignity'][:2]})" for n in chain_list])

    extras = ""
    if type_ == "Parivartana":
        extras = f" [PARIVARTANA: {chain_data['loop_planets']}]"
    if type_ == "Loop":
        extras = f" [LOOP: {chain_data['loop_planets']}]"
    if type_ == "Final":
        extras = f" [FINAL: {chain_data['final_lord']}]"

    return f"{type_} | {formatted}{extras}"


def main():
    print("======================================================================")
    print("                   VEDIC ASTROLOGY D1 COMPREHENSIVE REPORT            ")
    print("======================================================================")
    print(f"Birth Data: {BIRTH}\n")

    planets = get_planets(BIRTH)
    asc_lon = get_ascendant(BIRTH)
    asc_sign = get_sign(asc_lon)

    print(
        f"LAGNA (Ascendant): {SIGNS_EN[asc_sign]} ({get_degree_in_sign(asc_lon):.2f}°)"
    )
    print("-" * 70)
    print(
        f"{'Planet':<10} | {'Sign':<12} | {'Deg':<6} | {'Nakshatra':<15} | {'Lord':<6} | {'H':<3} | {'Nature':<12} | {'Dignity':<10}"
    )
    print("-" * 70)

    # Sort planets logic if needed, but dict order usually ok or define list
    ordered_planets = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]

    for p in ordered_planets:
        if p not in planets:
            continue
        lon = planets[p]
        sign_idx = get_sign(lon)
        deg = get_degree_in_sign(lon)
        sign_name = SIGNS_EN[sign_idx]

        # Nakshatra
        nak_idx = get_nakshatra(lon)
        nak_name = NAKSHATRAS[nak_idx] if 0 <= nak_idx < 27 else "Unknown"
        nak_lord = get_nakshatra_lord(lon)

        # House
        h_num = get_house_num_from_lagna(sign_idx, asc_sign)

        # Determine Functional Nature
        nature = get_functional_nature(p, asc_sign)
        # Simplify Nature string
        nature_simple = nature.split("(")[0].strip()

        # Dignity
        dignity = get_planet_dignity(p, lon)

        print(
            f"{p:<10} | {sign_name:<12} | {deg:05.2f} | {nak_name:<15} | {nak_lord:<6} | {h_num:<3} | {nature_simple:<12} | {dignity:<10}"
        )

    print("-" * 70)
    print("\n[DETAILED DISPOSITOR CHAINS & CLASSIFICATIONS]")

    for p in ordered_planets:
        if p not in planets:
            continue
        lon = planets[p]
        sign_idx = get_sign(lon)
        h_num = get_house_num_from_lagna(sign_idx, asc_sign)

        print(f"\n>> {p.upper()} in {h_num}th House ({SIGNS_EN[sign_idx]})")

        # House Classifications
        classes = []
        if check_kendra(h_num):
            classes.append("Kendra")
        if check_trikona(h_num):
            classes.append("Trikona")
        if check_dusthana(h_num):
            classes.append("Dusthana")
        if check_upachaya(h_num):
            classes.append("Upachaya")
        print(f"   Classifications: {', '.join(classes)}")

        # Dispositor Chains
        para_chain = get_dispositor_chain(p, planets, system="parashari")
        nadi_chain = get_dispositor_chain(p, planets, system="nadi")
        jai_chain = get_dispositor_chain(p, planets, system="jaimini")

        print(f"   Parashari Chain: {format_chain(para_chain)}")
        print(f"   Nadi Chain     : {format_chain(nadi_chain)}")
        print(f"   Jaimini Chain  : {format_chain(jai_chain)}")

        # Jaimini Aspects
        aspects = get_rashi_aspects(sign_idx)
        aspect_names = [SIGNS_EN[s] for s in aspects]
        print(f"   Jaimini Aspects: {', '.join(aspect_names)}")


if __name__ == "__main__":
    main()
