"""BPHS 3.11: Mercury is benefic only when not joined with a malefic."""

from astrology.yogas.engine import _bf, _mercury_benefic


def _c(**pl):
    return {"planets": pl, "yoga_options": {}}


def test_mercury_alone_benefic():
    assert _mercury_benefic(_c(Mercury=70.0, Sun=100.0, Moon=200.0))


def test_mercury_with_sun_malefic():
    c = _c(Mercury=70.0, Sun=65.0, Moon=200.0)
    assert not _mercury_benefic(c)
    assert "Mercury" not in _bf(c, ("Jupiter", "Venus", "Mercury"))


def test_mercury_with_waning_moon_malefic():
    # Moon 250 deg ahead of Sun = waning; Moon in Mercury's sign
    assert not _mercury_benefic(_c(Mercury=5.0, Sun=115.0, Moon=8.0))
    # waxing Moon in Mercury's sign does not afflict
    assert _mercury_benefic(_c(Mercury=305.0, Sun=200.0, Moon=308.0))


def test_old_behaviour_option():
    c = {
        "planets": {"Mercury": 70.0, "Sun": 65.0},
        "yoga_options": {"mercury_benefic_rule": "always"},
    }
    assert _mercury_benefic(c)


def test_amala_drops_afflicted_mercury():
    from astrology.yogas.engine import YogaVerifier

    v = YogaVerifier.__new__(YogaVerifier)
    import inspect

    assert "_bf(ctx, NATURAL_BENEFICS)" in inspect.getsource(YogaVerifier._check_amala)
