"""Vibhuka (Gada 7/10, BJ 12.6) and Vimsati-dina arishta (Garga Hora 1.6-7)."""

import pytest

import astrology.yogas.engine as engine
from astrology.yogas.engine import YogaVerifier

P = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
V = YogaVerifier()


def y(n, c):
    return bool(V.check_library(n, c))


def chart(rahu=None, **houses):
    pl = {p: (houses.get(p, 3) - 1) * 30 + 15.0 for p in P}
    if rahu is not None:
        pl["Rahu"] = (rahu - 1) * 30 + 15.0
        pl["Ketu"] = (pl["Rahu"] + 180) % 360
    return {"asc_sign": 0, "planets": pl}


def from_houses(*hs):
    return chart(**dict(zip(P, hs, strict=False)))


def test_vibhuka_is_gada_7_10():
    c = from_houses(7, 7, 7, 10, 10, 10, 10)
    assert y("vibhuka", c) and y("gada", c)
    assert not y("vibhuka", from_houses(1, 1, 1, 4, 4, 4, 4))
    assert not y("vibhuka", from_houses(7, 7, 7, 7, 7, 7, 7))


def test_vibhuka_pravrajya_removed():
    assert V.check_library(
        "vibhuka pravrajya yoga", from_houses(1, 1, 1, 1, 2, 2, 2)
    ) in (
        None,
        False,
    )
    assert not hasattr(V, "_check_sanyasa_vibhuka")


@pytest.mark.parametrize("m,exp", [(6, True), (8, True), (9, False), (5, False)])
def test_garga_v6_default(m, exp):
    assert y("vimsati-dina mrityu yoga", chart(rahu=1, Moon=m, Sun=3)) is exp


@pytest.mark.parametrize(
    "m,exp", [(1, True), (4, True), (7, True), (10, True), (6, False)]
)
def test_garga_v7(m, exp):
    assert y("vimsati-dina mrityu yoga", chart(rahu=4, Moon=m, Sun=3)) is exp


def test_english_edition_option(monkeypatch):
    monkeypatch.setattr(engine, "VIMSATI_GARGA_MOON_HOUSES", (6, 9))
    assert y("vimsati-dina mrityu yoga", chart(rahu=1, Moon=9, Sun=3))
    assert not y("vimsati-dina mrityu yoga", chart(rahu=1, Moon=8, Sun=3))


def test_manasagari_option(monkeypatch):
    c = chart(rahu=4, Moon=8, Sun=3)
    assert not y("vimsati-dina mrityu yoga", c)
    monkeypatch.setattr(engine, "VIMSATI_MANASAGARI", True)
    assert y("vimsati-dina mrityu yoga", c)


def test_saravali_10_81_option(monkeypatch):
    c = chart(rahu=2, Moon=1, Sun=5)  # Sun 5th from Moon
    same = chart(rahu=2, Moon=1, Sun=1)
    assert not y("vimsati-dina mrityu yoga", c)
    monkeypatch.setattr(engine, "VIMSATI_SARAVALI_10_81", True)
    assert y("vimsati-dina mrityu yoga", c)
    assert y("vimsati-dina mrityu yoga", chart(rahu=2, Moon=1, Sun=9))
    assert not y("vimsati-dina mrityu yoga", same)
    monkeypatch.setattr(engine, "VIMSATI_SARAVALI_TRINE_INCLUDES_1", True)
    assert y("vimsati-dina mrityu yoga", same)
