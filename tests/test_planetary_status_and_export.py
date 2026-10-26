import json

from astrology.planetary_status import build_chart_planetary_states, get_planet_status
from exporters.json_exporter import export_chart


def _load_exported_chart(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def _find_planet(chart_data, planet_name):
    for house in chart_data["houses"]:
        for position in house["planetary_positions"]:
            if position["planet"] == planet_name:
                return position
    raise AssertionError(f"{planet_name} not found in chart export")


def _house_rashi_of(chart_data, planet_name):
    """Rashi is carried by the house; planet entries do not repeat it."""
    for house in chart_data["houses"]:
        for position in house["planetary_positions"]:
            if position["planet"] == planet_name:
                return house["rashi"]
    raise AssertionError(f"{planet_name} not found in chart export")


def test_retrograde_planet_keeps_actual_sign_dignity():
    status = get_planet_status(
        "Mars",
        95.0,  # Cancer 5° -> debilitation sign
        planetary_states={"Mars": {"is_retrograde": True, "is_combust": False}},
    )

    assert status["dignity"] == "Debilitated"
    assert status["strength_dignity"] == "Exalted"
    assert status["is_debilitated"] is True
    assert status["is_exalted"] is False
    assert status["is_retrograde"] is True


def test_node_status_uses_bp_hs_dignity_table():
    status = get_planet_status("Rahu", 75.0)  # Gemini 15°

    assert status["dignity"] == "Moolatrikona"
    assert status["strength_dignity"] == "Moolatrikona"
    assert status["is_moolatrikona"] is True
    assert status["is_exalted"] is False
    assert status["is_debilitated"] is False


def test_basic_dignity_flags_are_consistent():
    exalted = get_planet_status("Sun", 15.0)  # Aries
    debilitated = get_planet_status("Sun", 195.0)  # Libra
    own_sign = get_planet_status("Jupiter", 340.0)  # Pisces 10°
    moolatrikona = get_planet_status("Venus", 185.0)  # Libra 5°

    assert exalted["dignity"] == "Exalted"
    assert exalted["is_exalted"] is True
    assert exalted["is_debilitated"] is False

    assert debilitated["dignity"] == "Debilitated"
    assert debilitated["is_debilitated"] is True
    assert debilitated["is_exalted"] is False

    assert own_sign["dignity"] == "Own"
    assert own_sign["is_own_sign"] is True
    assert own_sign["is_moolatrikona"] is False

    assert moolatrikona["dignity"] == "Moolatrikona"
    assert moolatrikona["is_moolatrikona"] is True
    assert moolatrikona["is_own_sign"] is True


def test_export_chart_includes_status_flags_and_vargottama(tmp_path):
    planets = {
        "Sun": 10.0,
        "Mars": 5.0,  # Aries 5° -> Moolatrikona
        "Mercury": 20.0,  # Aries 20° -> combust from chart Sun at 10°
    }
    d9_planets = {
        "Sun": 250.0,
        "Mars": 15.0,  # Aries again -> Vargottama
        "Mercury": 45.0,
    }
    planetary_states = {
        "Mars": {
            "is_retrograde": True,
            "is_combust": False,
            "separation_from_sun": 5.0,
            "orb_used": 17.0,
        },
        "Mercury": {
            "is_retrograde": False,
            "is_combust": True,
            "separation_from_sun": 3.0,
            "orb_used": 14.0,
        },
    }

    export_chart(
        1,
        planets,
        asc=0.0,
        planetary_states=planetary_states,
        d1_planets=planets,
        d9_planets=d9_planets,
        out_dir=str(tmp_path),
    )

    chart = _load_exported_chart(tmp_path / "Divisional_Charts" / "D1.json")
    assert "yogas_not_evaluated" not in chart
    mars = _find_planet(chart, "Mars")
    mercury = _find_planet(chart, "Mercury")

    assert _house_rashi_of(chart, "Mars") == "Aries"
    assert "rashi" not in mars
    assert mars["dignity"] == "Moolatrikona"
    assert mars["strength_dignity"] == "Exalted"
    assert mars["is_moolatrikona"] is True
    assert mars["is_own_sign"] is True
    assert mars["is_vargottama"] is True
    assert mars["is_retrograde"] is True
    assert mars["is_combust"] is False

    assert mercury["is_combust"] is True
    assert mercury["combustion_orb"] == 14.0
    assert mercury["separation_from_sun"] == 10.0


def test_divisional_chart_combustion_is_recomputed_from_chart_sun():
    chart_planets = {
        "Sun": 95.0,  # Cancer 5°
        "Mars": 310.0,  # Aquarius 10° - clearly not combust in this chart
    }
    natal_states = {
        "Mars": {
            "is_retrograde": False,
            "is_combust": True,
            "separation_from_sun": 5.0,
            "orb_used": 17.0,
        }
    }

    chart_states = build_chart_planetary_states(chart_planets, natal_states)

    assert chart_states["Mars"]["is_combust"] is False
    assert chart_states["Mars"]["separation_from_sun"] == 145.0
    assert chart_states["Mars"]["orb_used"] == 17.0


def test_nodes_do_not_become_automatically_exalted_from_retrograde_flag():
    rahu = get_planet_status(
        "Rahu",
        45.0,  # Taurus 15° -> exalted by node table
        planetary_states={"Rahu": {"is_retrograde": True}},
    )
    ketu = get_planet_status(
        "Ketu",
        45.0,  # Taurus 15° -> debilitated by node table
        planetary_states={"Ketu": {"is_retrograde": True}},
    )

    assert rahu["dignity"] == "Exalted"
    assert rahu["strength_dignity"] == "Exalted"
    assert ketu["dignity"] == "Debilitated"
    assert ketu["strength_dignity"] == "Debilitated"
