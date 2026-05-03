"""Compatibility surface for the app's old ``swisseph`` imports.

The project now uses ``swisseph-ffi`` underneath. This module only adapts the
small legacy call shape already used by this codebase.
"""

from __future__ import annotations

import sys
from ctypes import byref, c_double, c_int, create_string_buffer
from pathlib import Path
from typing import Sequence

try:
    import swisseph_ffi as ffi
except ModuleNotFoundError:
    sibling_src = Path(__file__).resolve().parents[2] / "Swiss-Ephemeris-Python" / "src"
    if sibling_src.exists():
        sys.path.insert(0, str(sibling_src))
        import swisseph_ffi as ffi
    else:
        raise

_swe = ffi.SwissEph()
_sid_mode = (ffi.SE_SIDM_FAGAN_BRADLEY, 0.0, 0.0)

GREG_CAL = ffi.SE_GREG_CAL
JUL_CAL = ffi.SE_JUL_CAL

SUN = ffi.SE_SUN
MOON = ffi.SE_MOON
MERCURY = ffi.SE_MERCURY
VENUS = ffi.SE_VENUS
MARS = ffi.SE_MARS
JUPITER = ffi.SE_JUPITER
SATURN = ffi.SE_SATURN
MEAN_NODE = ffi.SE_MEAN_NODE

FLG_SWIEPH = ffi.SEFLG_SWIEPH
FLG_SIDEREAL = ffi.SEFLG_SIDEREAL
FLG_SPEED = ffi.SEFLG_SPEED
FLG_HELCTR = ffi.SEFLG_HELCTR
FLG_EQUATORIAL = ffi.SEFLG_EQUATORIAL
HELIO = ffi.SEFLG_HELCTR

SIDM_FAGAN_BRADLEY = ffi.SE_SIDM_FAGAN_BRADLEY
SIDM_LAHIRI = ffi.SE_SIDM_LAHIRI
SIDM_RAMAN = ffi.SE_SIDM_RAMAN
SIDM_KRISHNAMURTI = ffi.SE_SIDM_KRISHNAMURTI
SIDM_USER = ffi.SE_SIDM_USER

CALC_RISE = ffi.SE_CALC_RISE
CALC_SET = ffi.SE_CALC_SET
BIT_DISC_CENTER = ffi.SE_BIT_DISC_CENTER


def _serr():
    return create_string_buffer(256)


def _geopos(values: Sequence[float]):
    lon, lat = values[0], values[1]
    altitude = values[2] if len(values) > 2 else 0.0
    return (c_double * 3)(float(lon), float(lat), float(altitude))


def _house_system(value: bytes | str | int = b"P") -> int:
    if isinstance(value, bytes):
        return value[0]
    if isinstance(value, str):
        return ord(value[0])
    return int(value)


def julday(
    year: int,
    month: int,
    day: int,
    hour: float,
    gregflag: int = GREG_CAL,
) -> float:
    return float(_swe.swe_julday(year, month, day, float(hour), gregflag))


def revjul(jd: float, gregflag: int = GREG_CAL) -> tuple[int, int, int, float]:
    year = c_int()
    month = c_int()
    day = c_int()
    hour = c_double()
    _swe.swe_revjul(float(jd), gregflag, byref(year), byref(month), byref(day), byref(hour))
    return year.value, month.value, day.value, hour.value


def set_sid_mode(mode: int, t0: float = 0.0, ayan_t0: float = 0.0) -> None:
    global _sid_mode
    _sid_mode = (int(mode), float(t0), float(ayan_t0))
    _swe.swe_set_sid_mode(int(mode), float(t0), float(ayan_t0))


def get_sid_mode() -> tuple[int, float, float]:
    return _sid_mode


def get_ayanamsa_ut(jd: float) -> float:
    return float(_swe.swe_get_ayanamsa_ut(float(jd)))


def calc_ut(jd: float, planet: int, flags: int = FLG_SWIEPH):
    values = (c_double * 6)()
    retflag = _swe.swe_calc_ut(float(jd), int(planet), int(flags), values, _serr())
    return tuple(float(values[i]) for i in range(6)), int(retflag)


def houses(
    jd: float,
    latitude: float,
    longitude: float,
    hsys: bytes | str | int = b"P",
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    cusps = (c_double * 13)()
    ascmc = (c_double * 10)()
    _swe.swe_houses(
        float(jd),
        float(latitude),
        float(longitude),
        _house_system(hsys),
        cusps,
        ascmc,
    )
    return tuple(float(cusps[i]) for i in range(1, 13)), tuple(float(ascmc[i]) for i in range(10))


def rise_trans(
    jd: float,
    body: int,
    rsmi: int,
    geopos: Sequence[float],
    atpress: float = 0.0,
    attemp: float = 0.0,
    flags: int = FLG_SWIEPH,
):
    tret = (c_double * 10)()
    retflag = _swe.swe_rise_trans(
        float(jd),
        int(body),
        None,
        int(flags),
        int(rsmi),
        _geopos(geopos),
        float(atpress),
        float(attemp),
        tret,
        _serr(),
    )
    return int(retflag), tuple(float(tret[i]) for i in range(10))


def time_equ(jd: float) -> float:
    value = c_double()
    _swe.swe_time_equ(float(jd), byref(value), _serr())
    return float(value.value)


def day_of_week(jd: float) -> int:
    return int(_swe.swe_day_of_week(float(jd)))
