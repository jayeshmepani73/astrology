import os
import sys

# Patch Path for Config FIRST
sys.path.append(os.path.abspath("tests/scripts/debug"))
# Add project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    import config as user_config

    print(f"DEBUG: Loaded config from {user_config.__file__}")
except ImportError:
    print("CRITICAL: User config not found found in tests/scripts/debug")
    sys.exit(1)

from astrology.constants import PLANETS_LIST
from astrology.shadbala import ShadbalaCalculator
from astronomy.ephemeris import get_ascendant, get_julian_day, get_planets


def verify_shadbala():
    print("--- Verifying Shadbala Logic ---")

    birth_data = user_config.BIRTH
    jd = get_julian_day(birth_data)
    planets = get_planets(birth_data)
    asc = get_ascendant(birth_data)

    print(f"Planets for: {user_config.NAME}")
    print(f"Ascendant: {asc:.2f}")

    # 1. Calculate Shadbala
    calc = ShadbalaCalculator(planets, asc, jd, birth_data)
    total, breakdown = calc.calculate_all()

    # --- TABLE 1 & 3: SHADBALA BREAKDOWN ---
    print("\n" + "=" * 40 + " || SHADBALA BREAKDOWN || " + "=" * 40)
    # Header
    headers = [
        "Planet",
        "Uchcha",
        "Varga",
        "Ojayu",
        "Kendra",
        "Drek",
        "TotalSthana",
        "Dig",
        "Nat",
        "Paksha",
        "Tri",
        "Abda",
        "Masa",
        "Vara",
        "Hora",
        "Ayana",
        "Yudh",
        "TotalKala",
        "Chesta",
        "Nais",
        "Drik",
        "TOTAL",
    ]
    # Format string
    fmt = "{:<8} | {:<6} | {:<6} | {:<6} | {:<6} | {:<5} | {:<10} | {:<6} | {:<5} | {:<6} | {:<5} | {:<5} | {:<5} | {:<5} | {:<5} | {:<6} | {:<5} | {:<10} | {:<6} | {:<6} | {:<6} | {:<8}"

    print(fmt.format(*headers))
    print("-" * 180)

    for p in PLANETS_LIST:
        if p not in breakdown:
            continue

        b = breakdown[p]
        if "Sthana" not in b:
            continue  # Skip if incomplete

        sthana_b = b.get("Sthana_Breakdown", {})
        kala_b = b.get("Kala_Breakdown", {})

        row = [
            p,
            f"{sthana_b.get('Uchcha', 0):.2f}",
            f"{sthana_b.get('Saptavargaja', 0):.2f}",
            f"{sthana_b.get('Ojayugma', 0):.2f}",
            f"{sthana_b.get('Kendra', 0):.2f}",
            f"{sthana_b.get('Drekkana', 0):.2f}",
            f"{b['Sthana']:.2f}",
            f"{b['Dig']:.2f}",
            f"{kala_b.get('Natannat', 0):.2f}",
            f"{kala_b.get('Paksha', 0):.2f}",
            f"{kala_b.get('Tribhaga', 0):.2f}",
            f"{kala_b.get('Abda', 0):.2f}",
            f"{kala_b.get('Masa', 0):.2f}",
            f"{kala_b.get('Vara', 0):.2f}",
            f"{kala_b.get('Hora', 0):.2f}",
            f"{kala_b.get('Ayana', 0):.2f}",
            f"{kala_b.get('Yuddha', 0):.2f}",
            f"{b['Kala']:.2f}",
            f"{b['Chesta']:.2f}",
            f"{b['Naisargika']:.2f}",
            f"{b['Drik']:.2f}",
            f"{total[p]:.2f}",
        ]
        print(fmt.format(*row))

    print("-" * 180)

    # --- TABLE 4: SHODASHVARGA TABLE ---
    print("\n" + "=" * 40 + " || SHODASHVARGA TABLE || " + "=" * 40)
    # Columns: Chart Name, then Planet Signs
    # Charts: D1, D2, D3, D4, D7, D9, D10, D12, D16, D20, D24, D27, D30, D40, D45, D60
    charts = [
        (1, "Lagna"),
        (2, "Hora"),
        (3, "Drekkana"),
        (4, "Chaturth"),
        (7, "Saptamam"),
        (9, "Navamsha"),
        (10, "Dashamam"),
        (12, "Dwadash"),
        (16, "Shodash"),
        (20, "Vimsham"),
        (24, "ChaturVim"),
        (27, "SaptaVim"),
        (30, "Trimsham"),
        (40, "Khavedam"),
        (45, "Akshaved"),
        (60, "Shashtiam"),
    ]

    # Header: Chart | Asc | Sun | Moon | ...
    pl_cols = ["Chart", "Asc"] + [
        p[:3]
        for p in PLANETS_LIST
        if p
        in [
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
    ]
    fmt_sv = "{:<12}" + " | {:<4}" * (len(pl_cols) - 1)

    print(fmt_sv.format(*pl_cols))
    print("-" * 80)

    from astrology.divisional import divisional

    for div_id, name in charts:
        row_vals = [name]

        # Calculate Ascendant Sign in Division
        # divisional returns (sign_idx, deg). We need Sign Number (1-12).
        asc_sign, _ = divisional(asc, div_id)
        row_vals.append(asc_sign + 1)

        for p in PLANETS_LIST:
            if p not in planets:
                continue
            ds, _ = divisional(planets[p], div_id)
            row_vals.append(ds + 1)

        print(fmt_sv.format(*row_vals))

    print("-" * 80)

    # --- TABLE 2: FRIENDSHIP TABLE (COMPOUND) ---
    print("\n" + "=" * 40 + " || FIVE-FOLD FRIENDSHIP || " + "=" * 40)
    print("Relationship of Planets (Owner) -> Towards listed Planet")
    # Row: Planet. Col: Other Planets. Cell: Relationship.

    pl_list_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    header_fr = "{:<8} | " + " | ".join([f"{p:<8}" for p in pl_list_7])
    print(header_fr.format("PLANET", *pl_list_7))
    print("-" * 90)

    for p_row in pl_list_7:
        cells = [p_row]
        for p_col in pl_list_7:
            if p_row == p_col:
                cells.append("---")
            else:
                rel = calc.get_compound_relationship(
                    p_row, p_col
                )  # p_row's attitude to p_col?
                # Actually Shadbala uses: Planet's relationship to the OWNER of its sign.
                # The Table 2 shows inter-planetary relationships.
                # "Friend", "Neutral", "Enemy", "Intimat", "Bitter".
                # calc.get_compound_relationship returns text.
                cells.append(rel[:8])  # Truncate

        fmt_row = "{:<8} | " + " | ".join(["{:<8}"] * 7)
        print(fmt_row.format(*cells))


if __name__ == "__main__":
    verify_shadbala()
