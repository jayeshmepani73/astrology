import json
import tempfile
from pathlib import Path

from astrology.horoscope.bhava_chalit import (
    bhava_chalit_cusps,
    get_house_planet_mapping,
)
from astrology.horoscope.divisional import divisional
from astrology.horoscope.points import (
    compute_all_upagrahas,
    compute_pranapada,
    get_all_special_lagnas_raw,
)
from astrology.planetary_status import build_chart_planetary_states
from astrology.strengths.shadbala import ShadbalaCalculator
from astrology.yogas.engine import YogaVerifier
from astronomy.ephemeris import get_ascendant, get_julian_day, get_planets
from astronomy.retro_combust import compute_retrograde_and_combust
from exporters.json_exporter import export_bhava_chart, export_chart

ROOT = Path(__file__).resolve().parents[1]
YOGA_DB_PATH = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"


def _load_yoga_rules():
    if not YOGA_DB_PATH.exists():
        return {}
    with YOGA_DB_PATH.open(encoding="utf-8") as f:
        yoga_data = json.load(f)
    if isinstance(yoga_data, dict) and "yogas" in yoga_data:
        yoga_list = yoga_data["yogas"]
    elif isinstance(yoga_data, list):
        yoga_list = yoga_data
    else:
        yoga_list = []
    return {
        yoga.get("name", ""): yoga.get("rule", "No specific rule defined")
        for yoga in yoga_list
    }


def _attach_yoga_rules(yogas, yoga_rules):
    for yoga in yogas:
        name = yoga.get("name", "")
        if name in yoga_rules:
            yoga["rule"] = yoga_rules[name]


def _read_json(path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def _chart_sort_key(item):
    key = item["key"]
    if key.startswith("D") and key[1:].isdigit():
        return (0, int(key[1:]))
    return (1, key)


def generate_main_equivalent_charts(birth, divisions):
    """
    Generate the chart JSON payloads through the same chart/export path used by main.py.

    This intentionally avoids a parallel lightweight serializer. The output is produced
    by exporters.json_exporter.export_chart/export_bhava_chart into a temporary folder
    and then loaded back for the UI.
    """
    planets = get_planets(birth)
    asc = get_ascendant(birth)
    jd = get_julian_day(birth)
    planetary_states = compute_retrograde_and_combust(jd, use_nodes="mean")

    sun_lon = planets["Sun"]
    upagrahas = compute_all_upagrahas(sun_lon, birth)
    pp_data = compute_pranapada(birth, sun_reference="natal")
    pp_lon = pp_data["pranapada_deg"]

    all_bodies_d1 = {**planets, **upagrahas}
    all_bodies_d1["Pranapada"] = pp_lon
    all_bodies_d1.update(
        get_all_special_lagnas_raw(birth, planets["Sun"], planets["Moon"], asc, pp_lon)
    )

    shadbala_totals, _sb_detail = ShadbalaCalculator(
        planets, asc, jd, birth
    ).calculate_all()
    yoga_options = {"shadbala_virupas": dict(shadbala_totals)}

    yoga_rules = _load_yoga_rules()
    verifier = YogaVerifier(str(YOGA_DB_PATH))
    d9_planets = {}

    for planet_name, planet_lon in all_bodies_d1.items():
        sign_idx, degree = divisional(planet_lon, 9)
        d9_planets[planet_name] = sign_idx * 30.0 + degree

    charts = []
    with tempfile.TemporaryDirectory(prefix="vedic_chart_ui_") as tmp:
        out_dir = Path(tmp)

        for division in divisions:
            planets_d = {}
            for planet_name, planet_lon in all_bodies_d1.items():
                sign_idx, degree = divisional(planet_lon, division)
                planets_d[planet_name] = sign_idx * 30.0 + degree

            asc_sign, asc_degree = divisional(asc, division)
            asc_d = asc_sign * 30.0 + asc_degree
            chart_states = build_chart_planetary_states(planets_d, planetary_states)

            chart_yogas = verifier.verify_chart(
                planets_d,
                asc_d,
                all_bodies=planets_d,
                planetary_states=chart_states,
                chart_type=f"D{division}",
                yoga_options=yoga_options,
            )
            _attach_yoga_rules(chart_yogas, yoga_rules)

            export_chart(
                division,
                all_bodies_d1,
                asc,
                planetary_states=planetary_states,
                d1_planets=all_bodies_d1,
                d9_planets=d9_planets,
                yogas=chart_yogas,
                yogas_not_evaluated=list(verifier.not_evaluated),
                out_dir=str(out_dir),
            )
            charts.append(
                {
                    "key": f"D{division}",
                    "type": "divisional",
                    "data": _read_json(
                        out_dir / "Divisional_Charts" / f"D{division}.json"
                    ),
                }
            )

        sun_yogas = verifier.verify_chart(
            planets,
            planets["Sun"],
            all_bodies=all_bodies_d1,
            planetary_states=build_chart_planetary_states(planets, planetary_states),
            yoga_options=yoga_options,
        )
        _attach_yoga_rules(sun_yogas, yoga_rules)
        export_chart(
            1,
            all_bodies_d1,
            planets["Sun"],
            planetary_states=planetary_states,
            d1_planets=all_bodies_d1,
            d9_planets=d9_planets,
            yogas=sun_yogas,
            yogas_not_evaluated=list(verifier.not_evaluated),
            out_dir=str(out_dir),
            filename="Divisional_Charts/Sun_Chart",
            chart_name="Surya Lagna (Sun Chart)",
        )
        charts.append(
            {
                "key": "Sun_Chart",
                "type": "non_divisional",
                "data": _read_json(out_dir / "Divisional_Charts" / "Sun_Chart.json"),
            }
        )

        moon_yogas = verifier.verify_chart(
            planets,
            planets["Moon"],
            all_bodies=all_bodies_d1,
            planetary_states=build_chart_planetary_states(planets, planetary_states),
            yoga_options=yoga_options,
        )
        _attach_yoga_rules(moon_yogas, yoga_rules)
        export_chart(
            1,
            all_bodies_d1,
            planets["Moon"],
            planetary_states=planetary_states,
            d1_planets=all_bodies_d1,
            d9_planets=d9_planets,
            yogas=moon_yogas,
            yogas_not_evaluated=list(verifier.not_evaluated),
            out_dir=str(out_dir),
            filename="Divisional_Charts/Moon_Chart",
            chart_name="Chandra Lagna (Moon Chart)",
        )
        charts.append(
            {
                "key": "Moon_Chart",
                "type": "non_divisional",
                "data": _read_json(out_dir / "Divisional_Charts" / "Moon_Chart.json"),
            }
        )

        sandhis, midpoints = bhava_chalit_cusps(
            jd, birth["latitude"], birth["longitude"]
        )
        mapping = get_house_planet_mapping(planets, (sandhis, midpoints))
        export_bhava_chart(
            sandhis, mapping, planets, midpoints=midpoints, out_dir=str(out_dir)
        )
        charts.append(
            {
                "key": "Bhava_Chalit",
                "type": "non_divisional",
                "data": _read_json(
                    out_dir / "Core_Horoscope" / "Bhava_Chalit_Chart.json"
                ),
            }
        )

    return sorted(charts, key=_chart_sort_key)
