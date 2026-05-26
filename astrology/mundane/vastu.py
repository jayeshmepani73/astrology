from astrology.constants import (
    BRAHMA_CENTER,
    ENTRANCE_AUSPICIOUSNESS,
    INNER_DEITIES_13,
    MARMA_POINTS,
    OUTER_DEITIES_32,
    ROOM_PLACEMENT_RULES,
    VASTU_PURUSHA_GRID_ZONES,
)


def calculate_ayadi_vargas(length: float, width: float) -> dict:
    """
    Calculates the Ayādi Shadvarga (Occult Geometric Formulas) for Vastu.
    Base Dimension: Perimeter (Circumference) of the Motherwall.
    Precision: 9 Decimal Places.

    Standard formulas (Sthapatya Veda):
    1. Aaya (Profit): (Perimeter * 8) / 12 -> Remainder
    2. Vyaya (Loss): (Perimeter * 9) / 10 -> Remainder
    3. Yoni (Orientation): (Perimeter * 3) / 8 -> Remainder
    4. Riksa (Nakshatra): (Perimeter * 8) / 27 -> Remainder
    5. Vara (Weekday): (Perimeter * 9) / 7 -> Remainder
    6. Tithi (Lunar Day): (Perimeter * 9) / 30 -> Remainder
    7. Amsa (Quality): (Perimeter * 6) / 9 -> Remainder
    """
    length = round(length, 9)
    width = round(width, 9)
    perimeter = round(2 * (length + width), 9)
    area = round(length * width, 9)

    def get_remainder(val, mod):
        # Precise remainder logic for floating points to 9 decimals
        res = round(val % mod, 9)
        return mod if res == 0 else res

    aya = get_remainder(perimeter * 8, 12)
    vyaya = get_remainder(perimeter * 9, 10)
    yoni = get_remainder(perimeter * 3, 8)
    nak = get_remainder(perimeter * 8, 27)
    vara = get_remainder(perimeter * 9, 7)
    tithi = get_remainder(perimeter * 9, 30)
    amsa = get_remainder(perimeter * 6, 9)

    yoni_names = {
        1: "Dhvaja (East)",
        2: "Dhuma (South-East)",
        3: "Simha (South)",
        4: "Shvana (South-West)",
        5: "Vrisha (West)",
        6: "Khara (North-West)",
        7: "Gaja (North)",
        8: "Kaka (North-East)",
    }

    vara_names = {
        1: "Sunday",
        2: "Monday",
        3: "Tuesday",
        4: "Wednesday",
        5: "Thursday",
        6: "Friday",
        7: "Saturday",
    }

    amsa_names = {
        1: "Taskara (Thief)",
        2: "Bhukti (Enjoyment)",
        3: "Shakti (Power)",
        4: "Sampat (Wealth)",
        5: "Dhana (Money)",
        6: "Vriddhi (Growth)",
        7: "Sukha (Hapiness)",
        8: "Vibhuti (Glorious)",
        9: "Labha (Gain)",
    }

    from astrology.constants import NAKSHATRA_NAMES

    return {
        "input_dimensions": {
            "length": length,
            "width": width,
            "perimeter": perimeter,
            "area": area,
        },
        "formula_results": {
            "aaya": {"value": aya, "desc": "Income/Inflow"},
            "vyaya": {"value": vyaya, "desc": "Expenditure/Outflow"},
            "yoni": {
                "index": int(yoni),
                "name": yoni_names.get(int(yoni)),
                "nature": "Auspicious" if int(yoni) in [1, 3, 5, 7] else "Inauspicious",
            },
            "nakshatra": {
                "index": int(nak),
                "name": NAKSHATRA_NAMES[int(nak - 1) % 27],
            },
            "vara": {"index": int(vara), "name": vara_names.get(int(vara))},
            "tithi": {"index": int(tithi)},
            "amsa": {"index": int(amsa), "name": amsa_names.get(int(amsa))},
        },
        "analysis": {
            "is_benefit_positive": aya > vyaya,
            "yoni_status": "Auspicious" if int(yoni) % 2 != 0 else "Inauspicious",
            "overall_suitability": (
                "High" if (aya > vyaya and int(yoni) % 2 != 0) else "Low"
            ),
        },
    }


# =============================================================================
# VASTU PURUSHA MANDALA — 9×9 Grid (Paramasaayika Mandala)
# Source: Mānasāra (Ch. 7-9), Mayamata (Ch. 7), Matsya Purāṇa (Ch. 252-270)
# 45 Deities across 81 Padas (9 Brahma center + 32 outer + 12 inner deities)
# Vastu Purusha: Head=NE, Feet=SW
# =============================================================================


def calculate_vastu_purusha_analysis(
    plot_width: float, plot_length: float, entrance_direction: str = "E"
) -> dict:
    """
    Calculates Vastu Purusha Mandala analysis for a given plot.
    Source: Mānasāra, Mayamata, Matsya Purāṇa (Ch. 252-270)

    Computes:
    1. Brahmasthan (center zone) dimensions
    2. 9-zone grid overlay with deity assignments
    3. Marma point coordinates on the actual plot
    4. Room placement recommendations per classical rules
    5. Entrance direction analysis
    """
    w = round(plot_width, 9)
    length = round(plot_length, 9)
    pada_w = round(w / 9.0, 9)  # Width of each pada
    pada_l = round(length / 9.0, 9)  # Length of each pada

    # Brahmasthan: center 3×3 padas (padas 4-6 in both dimensions)
    brahma_x_start = round(3 * pada_w, 9)
    brahma_x_end = round(6 * pada_w, 9)
    brahma_y_start = round(3 * pada_l, 9)
    brahma_y_end = round(6 * pada_l, 9)
    brahma_area = round(
        (brahma_x_end - brahma_x_start) * (brahma_y_end - brahma_y_start), 9
    )

    # Marma point actual coordinates
    marma_coords = {}
    for name, info in MARMA_POINTS.items():
        fx, fy = info["fraction"]
        marma_coords[name] = {
            "x": round(fx * length, 9),
            "y": round(fy * w, 9),
            "severity": info["severity"],
        }

    # Entrance analysis
    entrance_info = ENTRANCE_AUSPICIOUSNESS.get(
        entrance_direction, {"overall": "Unknown", "best_padas": [], "deity": "Unknown"}
    )

    return {
        "source": "Mānasāra / Mayamata / Matsya Purāṇa",
        "plot": {
            "width": w,
            "length": length,
            "total_area": round(w * length, 9),
            "pada_width": pada_w,
            "pada_length": pada_l,
            "total_padas": 81,
            "grid": "9×9 Paramasaayika Mandala",
        },
        "brahmasthan": {
            "description": BRAHMA_CENTER,
            "x_range": f"{brahma_x_start} to {brahma_x_end}",
            "y_range": f"{brahma_y_start} to {brahma_y_end}",
            "area": brahma_area,
            "area_percentage": round((brahma_area / (w * length)) * 100, 2),
            "rule": "MUST remain open — no pillars, walls, stairs, or toilets",
        },
        "deity_zones": VASTU_PURUSHA_GRID_ZONES,
        "total_deities": 45,
        "outer_deities_32": OUTER_DEITIES_32,
        "inner_deities_13": INNER_DEITIES_13,
        "marma_points": marma_coords,
        "entrance_analysis": {
            "direction": entrance_direction,
            "auspiciousness": entrance_info["overall"],
            "presiding_deity": entrance_info["deity"],
            "recommended_padas": entrance_info["best_padas"],
        },
        "room_placement": ROOM_PLACEMENT_RULES,
        "vastu_purusha_orientation": {
            "head": "NE (Ishanya)",
            "right_arm": "SE (Agneya)",
            "left_arm": "NW (Vayavya)",
            "feet": "SW (Nairutya)",
            "navel": "Center (Brahmasthan)",
        },
    }
