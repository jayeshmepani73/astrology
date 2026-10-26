"""0 deg is a valid longitude and must not be treated as missing."""

import inspect

from astrology.relationship import master_engine


def test_master_engine_moon_lon_zero_not_falsy():
    src = inspect.getsource(master_engine.MasterMarriageEngine.__init__)
    assert 'kwargs.get("moon_lon") or' not in src
    assert "_ml if _ml is not None" in src


def test_vimsati_rahu_at_zero():
    from tests.test_batch_a import AR, LE, ctx, lib

    # Rahu at 0 deg Aries in the lagna, Moon in the 6th
    c = ctx(AR, Rahu=AR, Moon=5, Ketu=6)
    c["planets"]["Rahu"] = 0.0
    from astrology.yogas.engine import YogaVerifier

    assert YogaVerifier()._check_vimsati_dina_mrityu(c)
