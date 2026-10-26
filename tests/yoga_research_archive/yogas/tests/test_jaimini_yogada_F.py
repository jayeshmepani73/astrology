import pytest

pytest.importorskip("jpl_moshier_ephemeris")
from astrology.jaimini.yogas import calculate_yogada


def test_all_types_reported_and_hl_gl():
    # Aries lagna; Jupiter in Aries joins lagna; Moon in Aries; HL Leo (Aries aspects? movable->fixed except adjacent)
    planets = {"Moon": 5.0, "Mars": 10.0, "Jupiter": 15.0, "Ascendant": 0.0}
    charts = {"D9": {"Ascendant": 0.0, "Jupiter": 1.0}}
    r = calculate_yogada(
        planets, 0.5, charts, {"Hora Lagna": 2.0, "Ghatika Lagna": 3.0}
    )
    jt = {x["type"] for x in r if x["planet"] == "Jupiter"}
    assert {
        "Lagna + HL + GL (Maha Yogada)",
        "Lagna + Moon (D1)",
        "Lagna(D1) + Lagna (D9)",
    } <= jt
    assert not any(x["planet"] == "Ascendant" for x in r)
    assert [x for x in r if x["planet"] == "Mars" and x["type"] == "Lagna + Moon (D1)"][
        0
    ]["moon_sign_lord"]
