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

# 32 Outer Deities (Paishacha Vithi / Parivara Devatas) — clockwise from NE
# Source: Matsya Purāṇa (Ch. 252-270), Kamakoti.org verified canonical list
OUTER_DEITIES_32 = [
    # NE to East (positions 1-8):
    "Shikhi (Isha)",
    "Parjanya",
    "Jayanta",
    "Mahendra (Indra)",
    "Surya",
    "Satya",
    "Bhrisha",
    "Antariksha (Akash)",
    # East to SE (positions 9-16):
    "Vayu",
    "Pusha",
    "Vitatha",
    "Brihatsakshatha",
    "Yama",
    "Gandharva",
    "Bhringiraja",
    "Mriga",
    # SE to SW (positions 17-24):
    "Pitrugana (Pitra)",
    "Dauvarika",
    "Sugreeva",
    "Pushpadanta",
    "Jalaadhusha (Varuna)",
    "Asura",
    "Shosha (Sesha)",
    "Papayakshma (Paapa)",
    # SW to NW (positions 25-32):
    "Roga",
    "Ahi (Naga)",
    "Mukhya",
    "Bhallata",
    "Soma (Kubera)",
    "Sarpa (Bhujanga)",
    "Aditi",
    "Diti",
]

# Inner 13 Deities (Antara Devatas / Devika Vithi) — within the 32 outer ring
# Source: Matsya Purāṇa, Mānasāra
INNER_DEITIES_13 = [
    "Apa (Water)",
    "Apavatsa",
    "Savitra",
    "Savitri",
    "Vivasvan",
    "Aryama",
    "Mitra",
    "Rajyakshma",
    "Prithvidhara",
    "Indra (Inner)",
    "Jaya",
    "Rudra",
    "Isha (Inner)",
]


# Brahma — center 9 padas (3×3 in the center of 9×9)
BRAHMA_CENTER = "Brahma (Brahmasthan — 9 central padas)"

# 9×9 Grid layout (simplified — deity assignment per direction zone)
VASTU_PURUSHA_GRID_ZONES = {
    "NE (Ishanya)": {
        "deity": "Isha / Parjanya",
        "element": "Water",
        "planet": "Jupiter",
    },
    "N (Uttara)": {"deity": "Kubera / Soma", "element": "Water", "planet": "Mercury"},
    "NW (Vayavya)": {"deity": "Vayu / Antariksha", "element": "Air", "planet": "Moon"},
    "E (Purva)": {"deity": "Indra / Surya", "element": "Fire", "planet": "Sun"},
    "Center (Brahma)": {
        "deity": "Brahma (9 padas)",
        "element": "Akasha",
        "planet": "None",
    },
    "W (Paschima)": {"deity": "Varuna", "element": "Water", "planet": "Saturn"},
    "SE (Agneya)": {"deity": "Agni / Vithi", "element": "Fire", "planet": "Venus"},
    "S (Dakshina)": {"deity": "Yama / Gandharva", "element": "Earth", "planet": "Mars"},
    "SW (Nairutya)": {"deity": "Nirrti / Pitri", "element": "Earth", "planet": "Rahu"},
}

# 9 Marma (Vulnerable) Points — Source: Mānasāra, Mayamata
# These are sensitive intersection points where NO construction/piercing should occur
MARMA_POINTS = {
    "Brahma_Marma": {
        "location": "Center of plot",
        "fraction": (0.5, 0.5),
        "severity": "Most critical — never obstruct",
    },
    "NE_Marma": {
        "location": "NE corner junction",
        "fraction": (0.0, 0.0),
        "severity": "Highly sensitive — keep open/water",
    },
    "NW_Marma": {
        "location": "NW corner junction",
        "fraction": (0.0, 1.0),
        "severity": "Sensitive — air element zone",
    },
    "SE_Marma": {
        "location": "SE corner junction",
        "fraction": (1.0, 0.0),
        "severity": "Sensitive — fire element zone",
    },
    "SW_Marma": {
        "location": "SW corner junction",
        "fraction": (1.0, 1.0),
        "severity": "Sensitive — earth element zone",
    },
    "N_Marma": {
        "location": "Center of North wall",
        "fraction": (0.0, 0.5),
        "severity": "Moderate",
    },
    "S_Marma": {
        "location": "Center of South wall",
        "fraction": (1.0, 0.5),
        "severity": "Moderate",
    },
    "E_Marma": {
        "location": "Center of East wall",
        "fraction": (0.5, 0.0),
        "severity": "Moderate",
    },
    "W_Marma": {
        "location": "Center of West wall",
        "fraction": (0.5, 1.0),
        "severity": "Moderate",
    },
}

# Classical Room Placement Rules — Source: Mānasāra, Viśvakarmā Prakāśa, Mayamata
ROOM_PLACEMENT_RULES = {
    "NE (Ishanya)": {
        "recommended": ["Puja Room / Temple", "Meditation Room", "Water Tank / Well"],
        "avoid": ["Toilet", "Kitchen", "Heavy Storage"],
        "reason": "Most sacred direction — abode of Isha; water element zone",
    },
    "N (Uttara)": {
        "recommended": ["Treasury / Vault", "Living Room", "Open Space"],
        "avoid": ["Kitchen", "Toilet"],
        "reason": "Kubera's direction — keep open for wealth flow",
    },
    "NW (Vayavya)": {
        "recommended": ["Guest Room", "Granary / Storage", "Garage / Vehicle Storage"],
        "avoid": ["Master Bedroom", "Puja Room"],
        "reason": "Vayu (Wind) zone — transient occupancy, storage",
    },
    "E (Purva)": {
        "recommended": ["Main Entrance", "Study / Library", "Bath / Washroom"],
        "avoid": ["Toilet (septic)"],
        "reason": "Surya/Indra direction — morning sunlight, knowledge, vitality",
    },
    "Center (Brahma)": {
        "recommended": ["Open Courtyard (Chowk)", "Brahmasthan — keep open & clear"],
        "avoid": ["ANY construction — pillars, walls, stairs, toilets"],
        "reason": "Brahmasthan must remain unobstructed — cosmic navel",
    },
    "W (Paschima)": {
        "recommended": ["Dining Room", "Children's Room", "Study"],
        "avoid": ["Main Entrance"],
        "reason": "Varuna's direction — evening calm, moderation",
    },
    "SE (Agneya)": {
        "recommended": ["Kitchen", "Fire Pit / Havan Kund", "Electrical Room"],
        "avoid": ["Water Tank", "Bedroom", "Puja Room"],
        "reason": "Agni (Fire) direction — cooking, transformation",
    },
    "S (Dakshina)": {
        "recommended": ["Bedroom", "Store Room", "Heavy Furniture"],
        "avoid": ["Main Entrance", "Water Tank"],
        "reason": "Yama's direction — rest, heaviness, stability",
    },
    "SW (Nairutya)": {
        "recommended": ["Master Bedroom", "Owner's Study", "Heavy Storage"],
        "avoid": ["Kitchen", "Main Entrance", "Children's Room"],
        "reason": "Nirrti's direction — stability, authority, heaviest construction here",
    },
}

# Direction mapping for entrance analysis
ENTRANCE_AUSPICIOUSNESS = {
    "N": {"overall": "Auspicious", "best_padas": [4, 5], "deity": "Kubera (Wealth)"},
    "NE": {
        "overall": "Most Auspicious",
        "best_padas": [1],
        "deity": "Isha (Divine Grace)",
    },
    "E": {"overall": "Auspicious", "best_padas": [4, 5], "deity": "Indra (Power)"},
    "SE": {"overall": "Neutral/Caution", "best_padas": [4], "deity": "Agni (Fire)"},
    "S": {
        "overall": "Inauspicious (mostly)",
        "best_padas": [4],
        "deity": "Yama (Death)",
    },
    "SW": {
        "overall": "Inauspicious",
        "best_padas": [],
        "deity": "Nirrti (Destruction)",
    },
    "W": {"overall": "Neutral", "best_padas": [4, 5], "deity": "Varuna (Water)"},
    "NW": {"overall": "Neutral/Caution", "best_padas": [4], "deity": "Vayu (Wind)"},
}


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
    l = round(plot_length, 9)
    pada_w = round(w / 9.0, 9)  # Width of each pada
    pada_l = round(l / 9.0, 9)  # Length of each pada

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
            "x": round(fx * l, 9),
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
            "length": l,
            "total_area": round(w * l, 9),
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
            "area_percentage": round((brahma_area / (w * l)) * 100, 2),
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
