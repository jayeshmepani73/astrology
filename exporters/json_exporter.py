import datetime
import json
import logging
import os

from astrology.constants import ZODIAC_SIGNS as SIGNS
from astrology.planetary_status import build_chart_planetary_states, get_planet_status

logger = logging.getLogger(__name__)
from astrology.horoscope.divisional import divisional
from astrology.knowledge.planets import PLANETS
from astrology.panchanga.panchanga import get_nakshatra_info
from astronomy.ephemeris import to_dms
from config import AYANAMSA


def export_chart(
    division,
    planets,
    asc,
    planetary_states=None,
    d1_planets=None,
    d9_planets=None,
    yogas=None,
    out_dir="output",
    yogas_not_evaluated=None,
    filename=None,
    chart_name=None,
):
    houses_data = {i: [] for i in range(12)}

    # Use passed planets dictionary directly
    # Assumes caller has merged Upagrahas if needed (like in D1)
    all_bodies = planets
    chart_bodies = {}
    divisional_parts = {}

    for p, lon in all_bodies.items():
        s, d = divisional(lon, division)
        chart_lon = (s * 30.0) + d
        chart_bodies[p] = chart_lon
        divisional_parts[p] = (s, d)

    chart_states = build_chart_planetary_states(chart_bodies, planetary_states)

    for p, chart_lon in chart_bodies.items():
        s, d = divisional_parts[p]
        nak_name, pada, nak_lord = get_nakshatra_info(chart_lon)

        planet_entry = {
            "planet": p,
            # "rashi": SIGNS[s],  # Redundant: house-level `rashi` is the schema source.
            "longitude": to_dms(chart_lon),
            "degree": to_dms(d),
            "nakshatra": nak_name,
            "pada": pada,
            "nakshalord": nak_lord,
        }

        # Inject Synonyms (Navagrahas) or Aliases (Upagrahas)
        if p in PLANETS:
            # It's a main planet
            if "synonyms" in PLANETS[p]:
                planet_entry["synonyms"] = PLANETS[p]["synonyms"]
        elif p in PLANETS.get("Upagrahas", {}):
            # It's an Upagraha
            up_data = PLANETS["Upagrahas"][p]
            if "aliases" in up_data:
                planet_entry["aliases"] = up_data["aliases"]

        # Add Jataka Parijata aliases (Legacy/Specific Override if needed,
        # though now covered by general aliases, we keep for backward compat/emphasis)
        if p == "Parivesha":
            planet_entry["alias"] = "Paridhi"
        elif p == "Indrachapa":
            planet_entry["alias"] = "Kodanda"

        planet_entry.update(
            get_planet_status(
                p,
                chart_lon,
                planetary_states=chart_states,
                d1_planets=d1_planets,
                d9_planets=d9_planets,
            )
        )

        houses_data[s].append(planet_entry)

    # Determine Ascendant Sign for the chosen division
    asc_sign, d = divisional(asc, division)
    asc_chart_lon = (asc_sign * 30.0) + d
    nak_name, pada, nak_lord = get_nakshatra_info(asc_chart_lon)
    houses_data[asc_sign].append(
        {
            "planet": "Asc",
            # "rashi": SIGNS[asc_sign],
            "longitude": to_dms(asc_chart_lon),
            "degree": to_dms(d),
            "nakshatra": nak_name,
            "pada": pada,
            "nakshalord": nak_lord,
        }
    )

    # Order houses starting from the sign containing the Ascendant (House 1)
    chart_houses = []
    for h in range(1, 13):
        rashi_idx = (asc_sign + h - 1) % 12
        # Sort planets in house for better readability (Asc first, then others)
        sorted_planets = sorted(
            houses_data[rashi_idx], key=lambda x: x["planet"] != "Asc"
        )

        chart_houses.append(
            {
                "house": h,
                "rashi": SIGNS[rashi_idx],
                "planetary_positions": sorted_planets,
            }
        )

    final_filename = filename if filename else f"Divisional_Charts/D{division}"
    final_chartname = chart_name if chart_name else f"D{division}"

    chart = {
        "chart": final_chartname,
        "system": "Parashari",
        "ayanamsa": AYANAMSA,
        "source": "Derived from D1" if division > 1 else "Direct Calculation",
        "houses": chart_houses,
    }

    if yogas:
        chart["yogas"] = yogas
    if yogas_not_evaluated:
        chart["yogas_not_evaluated"] = yogas_not_evaluated

    out_path = os.path.join(out_dir, f"{final_filename}.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(chart, f, indent=2)


from astrology.horoscope.bhava_chalit import calculate_bhava_bala


def export_bhava_chart(
    cusps, planet_mapping, planets, midpoints=None, out_dir="output"
):
    """Export Bhava Chalit in a chart-like format relative to Houses."""
    # cusps is list of 12 degrees (Sandhis - House Starts)

    houses_data = []  # 1-12

    # Organize planets by house
    p_by_h = {i: [] for i in range(1, 13)}
    for p, h_num in planet_mapping.items():
        if h_num != -1:
            p_by_h[h_num].append(p)

    # Lookup Sign Names for Cusp Start
    for i in range(12):
        h_num = i + 1
        cusp_deg = cusps[i]
        mid_deg = midpoints[i] if midpoints else None

        # Sign of the cusp
        sign_idx = int(cusp_deg / 30)
        sign_name = SIGNS[sign_idx]

        # Planets in this house
        p_list = []
        for p_name in p_by_h[h_num]:
            lon = planets[p_name]
            nak, pad, lord = get_nakshatra_info(lon)

            # Calculate Strength if midpoints available
            bala_val = None
            if midpoints:
                bala_val = calculate_bhava_bala(lon, h_num, cusps, midpoints)

            p_obj = {
                "planet": p_name,
                "longitude": to_dms(lon),
                "nakshatra": nak,
                "pada": pad,
                "nakshalord": lord,
            }
            if bala_val is not None:
                p_obj["bhava_bala"] = bala_val
                p_obj["strength_desc"] = f"{bala_val:.1f}%"

            p_list.append(p_obj)

        h_obj = {
            "house": h_num,
            "cusp_longitude": to_dms(cusp_deg),
            "cusp_sign": sign_name,
            "planetary_positions": p_list,
        }
        if mid_deg is not None:
            h_obj["midpoint_longitude"] = to_dms(mid_deg)

        houses_data.append(h_obj)

    chart = {
        "chart": "Bhava Chalit (Sripati)",
        "system": "Sripati Paddhati (Manual)",
        "ayanamsa": AYANAMSA,
        "houses": houses_data,
    }

    out_path = os.path.join(out_dir, "Core_Horoscope", "Bhava_Chalit_Chart.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(chart, f, indent=2)


def export_shadbala(shadbala_data, out_dir="output"):
    """
    Export Shadbala, Shodashvarga, Friendship, Prasthara, and Bhava Bala data.
    """
    base_dir = os.path.join(out_dir, "Shadbala_Avasthas")
    os.makedirs(base_dir, exist_ok=True)

    # 1. Shadbala Breakdown
    if "Breakdown" in shadbala_data:
        with open(f"{base_dir}/Shadbala_Breakdown.json", "w") as f:
            json.dump(shadbala_data["Breakdown"], f, indent=2)

    # 2. Shadbala Totals
    if "Totals" in shadbala_data:
        with open(f"{base_dir}/Shadbala_Totals.json", "w") as f:
            json.dump(shadbala_data["Totals"], f, indent=2)

    # 2a. Shadbala Analysis (Rupas, Ratio, Rank)
    if "Analysis" in shadbala_data:
        with open(f"{base_dir}/Shadbala_Analysis.json", "w") as f:
            json.dump(shadbala_data["Analysis"], f, indent=2)

    # 3. Shodashvarga Table (Sign positions - converted to names)
    if "Shodashvarga" in shadbala_data:
        raw_table = shadbala_data["Shodashvarga"]
        readable_table = {}
        for varga, rows in raw_table.items():
            readable_row = {}
            for p, sign_idx in rows.items():
                if 1 <= sign_idx <= 12:
                    readable_row[p] = SIGNS[sign_idx - 1]
                else:
                    readable_row[p] = str(sign_idx)
            readable_table[varga] = readable_row
        with open(f"{base_dir}/Shodashvarga_Table.json", "w") as f:
            json.dump(readable_table, f, indent=2)

    # 4. Shodashvarga Bhav Table (House positions)
    if "Shodashvarga_Bhav" in shadbala_data:
        with open(f"{base_dir}/Shodashvarga_Bhav_Table.json", "w") as f:
            json.dump(shadbala_data["Shodashvarga_Bhav"], f, indent=2)

    # 5. Friendship Tables (Compound, Permanent, Temporal)
    if "Friendship_Compound" in shadbala_data:
        with open(f"{base_dir}/Friendship_Compound.json", "w") as f:
            json.dump(shadbala_data["Friendship_Compound"], f, indent=2)
    if "Friendship_Permanent" in shadbala_data:
        with open(f"{base_dir}/Friendship_Permanent.json", "w") as f:
            json.dump(shadbala_data["Friendship_Permanent"], f, indent=2)
    if "Friendship_Temporal" in shadbala_data:
        with open(f"{base_dir}/Friendship_Temporal.json", "w") as f:
            json.dump(shadbala_data["Friendship_Temporal"], f, indent=2)

    # Legacy support for old key
    if "Friendship" in shadbala_data and "Friendship_Compound" not in shadbala_data:
        with open(f"{base_dir}/Friendship_Table.json", "w") as f:
            json.dump(shadbala_data["Friendship"], f, indent=2)

    # 7. Bhava Bala (House Strengths)
    if "Bhava_Bala" in shadbala_data:
        with open(f"{base_dir}/Bhava_Bala.json", "w") as f:
            json.dump(shadbala_data["Bhava_Bala"], f, indent=2)


def export_dasha_timeline(timeline, filename="Vimsottari_Dasha", out_dir="output"):
    """Export Dasha Timeline with Date Handling."""
    from pathlib import Path

    # helper for recursive date serialization
    def serialize(obj):
        if isinstance(obj, (datetime.date, datetime.datetime)):
            return obj.isoformat()
        if isinstance(obj, dict):
            return {k: serialize(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [serialize(i) for i in obj]
        return obj

    serialized_data = serialize(timeline)

    def sanitize_filename(name):
        return "".join(
            [c for c in name if c.isalnum() or c in (" ", ".", "_", "-")]
        ).strip()

    # Build reliable path with pathlib
    base = Path(out_dir).resolve()

    if "/" in filename or "\\" in filename:
        parts = filename.replace("\\", "/").split("/")
        safe_parts = [sanitize_filename(p) for p in parts if p]
        out_path = base.joinpath(*safe_parts).with_suffix(".json")
    else:
        out_path = base / "Dashas" / f"{sanitize_filename(filename)}.json"

    print(f"DEBUG: Exporting Dasha Timeline to {out_path}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(serialized_data, f, indent=2)


def export_generic_data(filename, data, out_dir="output"):
    """Export arbitrary dictionary data to JSON."""
    from pathlib import Path

    # Enhanced serializer for datetime
    def default_serializer(obj):
        if isinstance(obj, (datetime.date, datetime.datetime)):
            return obj.isoformat()
        return str(obj)

    def sanitize_filename(name):
        return "".join(
            [c for c in name if c.isalnum() or c in (" ", ".", "_", "-")]
        ).strip()

    base = Path(out_dir).resolve()

    if "/" in filename or "\\" in filename:
        parts = filename.replace("\\", "/").split("/")
        safe_parts = [sanitize_filename(p) for p in parts if p]
        out_path = base.joinpath(*safe_parts).with_suffix(".json")
    else:
        out_path = base / f"{sanitize_filename(filename)}.json"

    logger = logging.getLogger("exporter")
    logger.debug("Exporting Generic Data to %s", out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=default_serializer)


def export_sudarshana(sudarshana_data, out_dir="output"):
    """Export Sudarshana Chakra data."""
    out_path = os.path.abspath(
        os.path.join(out_dir, "Esoteric_Mystic", "Sudarshana_Chakra.json")
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(sudarshana_data, f, indent=2)


def export_tripataki(tripataki_data, out_dir="output"):
    """Export Tri-Pataki Chakra data."""
    out_path = os.path.abspath(
        os.path.join(out_dir, "Esoteric_Mystic", "TriPataki_Chakra.json")
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(tripataki_data, f, indent=2)


def export_argala(argala_data, out_dir="output"):
    """Export Jaimini Argala report."""
    out_path = os.path.abspath(os.path.join(out_dir, "Jaimini", "Jaimini_Argala.json"))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(argala_data, f, indent=2)


def export_marriage_analysis(marriage_data, out_dir="output"):
    """
    Export comprehensive marriage analysis from Master Marriage Engine.

    Covers 100% of vivah_researches/master.md (1209 lines):
    - Parāśari & Classical (BPHS, Brihat Jātaka, Sārāvalī, etc.)
    - Jaimini (DK, UL, Chara Dasha)
    - Nāḍī (Bhṛgu, Agastya, Garga, Chandra Kalā Nāḍī)
    - Prasna (Prasna Marga Chapter 17)
    - Tajika (Varshaphal, Vivah Saham)
    - KP (Sub-lord theory)
    - Medical/Gemological (Ayurveda, Ratna Śāstra)
    - Tantra (Vashikaran, Lal Kitab)
    - Dharma/Smṛti (Manu, Nārada, Parāśara)
    - Sāmudrika (Body marks, palmistry)
    """
    out_path = os.path.join(out_dir, "Relationship", "Master_Marriage_Analysis.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(marriage_data, f, indent=2, default=str)

    # Also export summary for quick reference
    summary = {
        "Metadata": marriage_data.get("Metadata", {}),
        "Master_Synthesis": marriage_data.get("Part_12_Master_Synthesis", {}),
    }
    summary_path = os.path.join(out_dir, "Relationship", "Marriage_Summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=str)
