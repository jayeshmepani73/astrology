"""Compatibility surface for the app's JME compatibility imports.

The project now uses ``jpl-moshier-ephemeris-python`` (JPL Ephemeris / JME)
underneath. This module preserves the small legacy call shape already used by
this codebase.
"""

from __future__ import annotations

import datetime
import logging
import math
import os
import sys
import tempfile
import urllib.error
import urllib.request
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from ctypes import byref, c_double, c_int, create_string_buffer
from pathlib import Path


def _import_jme():
    try:
        import jpl_moshier_ephemeris as ffi

        return ffi
    except ModuleNotFoundError:
        candidates = [
            Path(__file__).resolve().parents[2]
            / "astro_packages"
            / "user-ffi-wrappers"
            / "jpl-moshier-ephemeris-python"
            / "src",
            Path(__file__).resolve().parents[2]
            / "jpl-moshier-ephemeris-python"
            / "src",
        ]
        for candidate in candidates:
            if candidate.exists():
                sys.path.insert(0, str(candidate))
                import jpl_moshier_ephemeris as ffi

                return ffi
        raise


ffi = _import_jme()
_jme = ffi.JmeEph()


def _serr():
    return create_string_buffer(256)


_sid_mode = (ffi.JME_SIDEREAL_TRUE_CITRA, 0.0, 0.0)
_jme.jme_set_sidereal_mode_checked(ffi.JME_SIDEREAL_TRUE_CITRA, 0.0, 0.0, _serr())

_calc_ut_buf = (c_double * 6)()
_calc_ut_serr = create_string_buffer(256)
_ayan_val = c_double()
_ayan_serr = create_string_buffer(256)

_DEFAULT_JPL_KERNEL = Path(__file__).resolve().parents[1] / "data" / "de440.bsp"
_JPL_PROBE_JD = 2451545.0
# Reject tiny/corrupt placeholders: de440.bsp is ~114 MiB, de440s.bsp ~31 MiB.
_JPL_KERNEL_MIN_BYTES = 100_000_000
_JPL_KERNEL_MIN_BYTES_BY_NAME = {
    "de440.bsp": 100_000_000,
    "de440s.bsp": 30_000_000,
}
_JPL_KERNEL_URLS = (
    "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440.bsp",
    "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440.bsp",
)

GREG_CAL = ffi.JME_CALENDAR_GREGORIAN
JUL_CAL = ffi.JME_CALENDAR_JULIAN
CALENDAR_GREGORIAN = ffi.JME_CALENDAR_GREGORIAN
CALENDAR_JULIAN = ffi.JME_CALENDAR_JULIAN

SUN = ffi.JME_BODY_SUN
MOON = ffi.JME_BODY_MOON
MERCURY = ffi.JME_BODY_MERCURY
VENUS = ffi.JME_BODY_VENUS
MARS = ffi.JME_BODY_MARS_BARYCENTER
JUPITER = ffi.JME_BODY_JUPITER_BARYCENTER
SATURN = ffi.JME_BODY_SATURN_BARYCENTER
MEAN_NODE = ffi.JME_BODY_MEAN_NODE
TRUE_NODE = ffi.JME_BODY_TRUE_NODE

FLG_JME = ffi.JME_CALC_HIGH_PRECISION
FLG_SIDEREAL = ffi.JME_CALC_SIDEREAL
FLG_SPEED = ffi.JME_CALC_SPEED
FLG_TRUE_POSITION = ffi.JME_CALC_TRUE_POSITION
FLG_NO_ABERRATION = ffi.JME_CALC_NO_ABERRATION
FLG_HELCTR = ffi.JME_CALC_HELIOCENTRIC
FLG_EQUATORIAL = ffi.JME_CALC_EQUATORIAL
HELIO = ffi.JME_CALC_HELIOCENTRIC
_FLG_BARYCENTRIC = ffi.JME_CALC_BARYCENTRIC

SIDM_LAHIRI = ffi.JME_SIDEREAL_LAHIRI
SIDM_FAGAN_BRADLEY = ffi.JME_SIDEREAL_FAGAN_BRADLEY
SIDM_RAMAN = ffi.JME_SIDEREAL_RAMAN
SIDM_KRISHNAMURTI = ffi.JME_SIDEREAL_KRISHNAMURTI
SIDM_SS_CITRA = ffi.JME_SIDEREAL_SS_CITRA
SIDM_SS_REVATI = ffi.JME_SIDEREAL_SS_REVATI
SIDM_SURYASIDDHANTA = ffi.JME_SIDEREAL_SURYASIDDHANTA
SIDM_TRUE_CITRA = ffi.JME_SIDEREAL_TRUE_CITRA
SIDM_TRUE_REVATI = ffi.JME_SIDEREAL_TRUE_REVATI
SIDM_USER = ffi.JME_SIDEREAL_USER

CALC_RISE = ffi.JME_RISE_RISE
CALC_SET = ffi.JME_RISE_SET
CALC_MTRANSIT = ffi.JME_RISE_MERIDIAN_TRANSIT
CALC_ITRANSIT = ffi.JME_RISE_ANTI_MERIDIAN_TRANSIT
BIT_DISC_CENTER = ffi.JME_RISE_DISC_CENTER
BIT_CIVIL_TWILIGHT = ffi.JME_RISE_CIVIL_TWILIGHT
BIT_NAUTIC_TWILIGHT = ffi.JME_RISE_NAUTICAL_TWILIGHT
BIT_ASTRO_TWILIGHT = ffi.JME_RISE_ASTRONOMICAL_TWILIGHT

_HOUSE_SYSTEMS = {
    "A": ffi.JME_HOUSE_EQUAL,
    "B": ffi.JME_HOUSE_ALCABITIUS,
    "C": ffi.JME_HOUSE_CAMPANUS,
    "E": ffi.JME_HOUSE_EQUAL,
    "G": ffi.JME_HOUSE_GAUQUELIN,
    "H": ffi.JME_HOUSE_AZIMUTHAL,
    "K": ffi.JME_HOUSE_KOCH,
    "M": ffi.JME_HOUSE_MORINUS,
    "O": ffi.JME_HOUSE_PORPHYRIUS,
    "P": ffi.JME_HOUSE_PLACIDUS,
    "R": ffi.JME_HOUSE_REGIOMONTANUS,
    "T": ffi.JME_HOUSE_POLICH_PAGE,
    "U": ffi.JME_HOUSE_KRUSINSKI,
    "V": ffi.JME_HOUSE_VEHLOW_EQUAL,
    "W": ffi.JME_HOUSE_WHOLE_SIGN,
    "X": ffi.JME_HOUSE_MERIDIAN,
}


def _serr():
    return create_string_buffer(256)


def _as_bytes(value: str | bytes | None) -> bytes | None:
    if value is None:
        return None
    if isinstance(value, bytes):
        return value
    return value.encode("utf-8")


def _geopos(values: Sequence[float]):
    lon, lat = values[0], values[1]
    altitude = values[2] if len(values) > 2 else 0.0
    return (c_double * 3)(float(lon), float(lat), float(altitude))


def _house_system(value: bytes | str | int = b"P") -> int:
    if isinstance(value, int):
        return value
    if isinstance(value, bytes):
        key = chr(value[0]).upper()
    else:
        key = value[0].upper()
    return _HOUSE_SYSTEMS.get(key, ffi.JME_HOUSE_PLACIDUS)


def _kernel_looks_complete(kernel_path: Path) -> bool:
    try:
        return (
            kernel_path.is_file()
            and kernel_path.stat().st_size
            >= _JPL_KERNEL_MIN_BYTES_BY_NAME.get(
                kernel_path.name.lower(), _JPL_KERNEL_MIN_BYTES
            )
        )
    except OSError:
        return False


def _download_jpl_kernel(kernel_path: Path) -> None:
    """Fetch de440.bsp when missing (e.g. Render deploy; *.bsp is gitignored)."""
    kernel_path.parent.mkdir(parents=True, exist_ok=True)
    last_error: Exception | None = None

    for url in _JPL_KERNEL_URLS:
        tmp_path: Path | None = None
        try:
            print(
                f"JPL kernel missing or incomplete; downloading from {url} ...",
                flush=True,
            )
            with tempfile.NamedTemporaryFile(
                delete=False,
                dir=str(kernel_path.parent),
                prefix=f"{kernel_path.stem}.",
                suffix=".partial",
            ) as tmp:
                tmp_path = Path(tmp.name)
                with urllib.request.urlopen(url, timeout=300) as response:
                    while True:
                        chunk = response.read(1024 * 1024)
                        if not chunk:
                            break
                        tmp.write(chunk)
            if not _kernel_looks_complete(tmp_path):
                raise RuntimeError(
                    f"Downloaded kernel is too small "
                    f"({tmp_path.stat().st_size} bytes): {url}"
                )
            os.replace(tmp_path, kernel_path)
            tmp_path = None
            print(f"JPL kernel ready: {kernel_path}", flush=True)
            return
        except (urllib.error.URLError, OSError, RuntimeError) as exc:
            last_error = exc
            if tmp_path is not None:
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError:
                    pass

    raise RuntimeError(f"Unable to download JPL kernel to {kernel_path}: {last_error}")


def _ensure_jpl_kernel(kernel_path: Path) -> Path:
    if not _kernel_looks_complete(kernel_path):
        _download_jpl_kernel(kernel_path)
    return kernel_path


def _activate_jpl_if_usable(kernel_path: Path) -> bool:
    if not _kernel_looks_complete(kernel_path):
        return False

    error = _serr()
    _jme.jme_set_ephemeris_path(str(kernel_path.parent).encode("utf-8"))
    if _jme.jme_jpl_open(str(kernel_path).encode("utf-8"), error) != ffi.JME_OK:
        return False

    # Only keep JPL active if the kernel can serve the bodies this app relies on.
    for body in (
        SUN,
        MOON,
        MERCURY,
        VENUS,
        MARS,
        JUPITER,
        SATURN,
    ):
        values = (c_double * 6)()
        if (
            _jme.jme_calc_ut(
                _JPL_PROBE_JD, int(body), ffi.JME_CALC_NONE, values, _serr()
            )
            != ffi.JME_OK
        ):
            close_fn = getattr(_jme, "jme_jpl_close", None)
            if close_fn is not None:
                close_fn()
            return False

    _set_astro_models(b"ENGINE=JPL")
    return True


def _set_astro_models(models: bytes) -> None:
    err = create_string_buffer(256)
    rc = _jme.jme_set_astro_models_checked(models, err)
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "astro models were rejected")


def _resolve_sun_moon_engine(requested: str) -> dict[str, int | str]:
    expected = {
        "JPL": ffi.JME_ENGINE_ID_JPL,
        "MOSHIER": ffi.JME_ENGINE_ID_MOSHIER,
        "VSOP_ELP_MEEUS": ffi.JME_ENGINE_ID_VSOP87_ELP82B,
    }.get(requested)
    names = {1: "JPL", 2: "MOSHIER", 3: "VSOP_ELP_MEEUS"}
    err = create_string_buffer(256)
    resolved: dict[str, int | str] = {"requested": requested}
    for label, body in (("sun", SUN), ("moon", MOON)):
        engine_id = c_int()
        substituted = c_int()
        rc = _jme.jme_calc_resolve_engine(
            _JPL_PROBE_JD, int(body), byref(engine_id), byref(substituted), err
        )
        if int(rc) != 0:
            raise RuntimeError(
                err.value.decode() or f"unable to resolve the {label} engine"
            )
        if int(substituted.value) != 0:
            raise RuntimeError(f"JME substituted a different center for the {label}")
        found = int(engine_id.value)
        if expected is not None and found != expected:
            raise RuntimeError(
                f"Configured JME engine {requested} expects id {expected}, "
                f"but the {label} resolves to id {found}"
            )
        resolved[label] = found
        resolved[f"{label}_name"] = names.get(found, str(found))
    logging.getLogger("jme").info(
        "JME engine requested=%s sun=%s moon=%s",
        requested,
        resolved["sun_name"],
        resolved["moon_name"],
    )
    return resolved


def _configure_runtime() -> None:
    requested = os.environ.get("JME_RUNTIME_ENGINE", "JPL").strip().upper()
    kernel_override = os.environ.get("JME_KERNEL_PATH", "").strip()
    kernel_path = Path(kernel_override) if kernel_override else _DEFAULT_JPL_KERNEL

    if requested == "AUTO":
        _set_astro_models(b"ENGINE=AUTO")
        return

    if requested == "VSOP_ELP_MEEUS":
        _set_astro_models(b"ENGINE=VSOP_ELP_MEEUS")
        return

    if requested == "MOSHIER":
        _set_astro_models(b"ENGINE=MOSHIER")
        return

    if requested == "JPL":
        # Keep engine=JPL only. Provision the gitignored kernel when absent
        # (local clone without data/, Render deploys, etc.).
        try:
            kernel_path = _ensure_jpl_kernel(kernel_path)
        except RuntimeError as exc:
            raise RuntimeError(
                f"ENGINE=JPL requested but kernel is unusable: {kernel_path}"
            ) from exc
        if _activate_jpl_if_usable(kernel_path):
            return
        raise RuntimeError(
            f"ENGINE=JPL requested but kernel is unusable: {kernel_path}"
        )

    _set_astro_models(b"ENGINE=MOSHIER")


_configure_runtime()
RESOLVED_ENGINE = _resolve_sun_moon_engine(
    os.environ.get("JME_RUNTIME_ENGINE", "JPL").strip().upper() or "JPL"
)


class EphemerisError(RuntimeError):
    """The engine rejected a calculation; no value is produced."""


class EphemerisRangeError(EphemerisError):
    """The requested instant lies outside the loaded ephemeris kernel."""


def kernel_coverage() -> tuple[str, float, float] | None:
    """Loaded JPL kernel name and its first/last JD (TDB), or None without JPL."""
    first, last, continuous = c_double(), c_double(), c_int()
    err = create_string_buffer(256)
    if int(_jme.jme_jpl_coverage(byref(first), byref(last), byref(continuous), err)):
        return None
    raw = _jme.jme_jpl_file()
    name = Path(raw.decode("utf-8", "replace")).name if raw else "JPL kernel"
    return name, float(first.value), float(last.value)


def _jd_label(jd: float) -> str:
    year, month, day, _ = revjul(jd)
    return f"{year:04d}-{month:02d}-{day:02d}"


def _ephemeris_failure(jd_ut: float, what: str, detail: str) -> EphemerisError:
    coverage = kernel_coverage()
    detail = detail.strip() or "no engine message"
    if coverage is not None:
        name, first, last = coverage
        jd_tdb = float(jd_ut) + float(_jme.jme_delta_t(float(jd_ut)))
        if not first <= jd_tdb <= last:
            return EphemerisRangeError(
                f"{what}: JD {jd_ut!r} UT ({_jd_label(jd_ut)}) is outside the "
                f"coverage of ephemeris kernel {name}: JD {first!r} to {last!r} "
                f"TDB ({_jd_label(first)} to {_jd_label(last)}). "
                f"Engine: {detail}"
            )
    return EphemerisError(f"{what} failed at JD {jd_ut!r} UT: {detail}")


def _require_kernel_time(jd_ut: float, what: str) -> None:
    """Raise unless the engine can serve the geocentric Sun at jd_ut."""
    values = (c_double * 6)()
    err = create_string_buffer(256)
    rc = _jme.jme_calc_ut(float(jd_ut), int(SUN), ffi.JME_CALC_NONE, values, err)
    if int(rc) < 0:
        raise _ephemeris_failure(jd_ut, what, err.value.decode("utf-8", "replace"))


def jd_from_datetime(dt: datetime.datetime) -> float:
    """Julian day UT from a datetime. Aware values are converted to UTC first."""
    if dt.tzinfo is not None:
        dt = dt.astimezone(datetime.UTC)
    hour = (
        dt.hour + dt.minute / 60.0 + (dt.second + dt.microsecond / 1_000_000.0) / 3600.0
    )
    return julday(dt.year, dt.month, dt.day, hour)


def julday(
    year: int,
    month: int,
    day: int,
    hour: float,
    gregflag: int = GREG_CAL,
) -> float:
    return float(_jme.jme_julian_day(year, month, day, float(hour), gregflag))


def revjul(jd: float, gregflag: int = GREG_CAL) -> tuple[int, int, int, float]:
    year = c_int()
    month = c_int()
    day = c_int()
    hour = c_double()
    _jme.jme_reverse_julian_day(
        float(jd),
        gregflag,
        byref(year),
        byref(month),
        byref(day),
        byref(hour),
    )
    return year.value, month.value, day.value, hour.value


def jd_to_utc(
    jd: float, gregflag: int = GREG_CAL
) -> tuple[int, int, int, int, int, float]:
    year = c_int()
    month = c_int()
    day = c_int()
    hour = c_int()
    minute = c_int()
    second = c_double()
    _jme.jme_jd_to_utc(
        float(jd),
        gregflag,
        byref(year),
        byref(month),
        byref(day),
        byref(hour),
        byref(minute),
        byref(second),
    )
    return (
        year.value,
        month.value,
        day.value,
        hour.value,
        minute.value,
        float(second.value),
    )


def set_ephe_path(path: str | bytes) -> None:
    _jme.jme_set_ephemeris_path(_as_bytes(path) or b"")


def set_sid_mode(mode: int, t0: float = 0.0, ayan_t0: float = 0.0) -> None:
    global _sid_mode
    target = (int(mode), float(t0), float(ayan_t0))
    if _sid_mode == target:
        return
    err = create_string_buffer(256)
    rc = _jme.jme_set_sidereal_mode_checked(target[0], target[1], target[2], err)
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "sidereal mode was rejected")
    _sid_mode = target


@contextmanager
def sidereal_mode(mode: int, t0: float = 0.0, ayan_t0: float = 0.0) -> Iterator[None]:
    """Set a sidereal mode for the block and restore the previous one."""
    previous = get_sid_mode()
    target = (int(mode), float(t0), float(ayan_t0))
    if previous == target:
        yield
        return
    set_sid_mode(*target)
    try:
        yield
    finally:
        set_sid_mode(*previous)


def get_sid_mode() -> tuple[int, float, float]:
    return _sid_mode


def get_ayanamsa_ut(
    jd: float, model: int | None = None, *, true_of_date: bool = True
) -> float:
    """True-of-date ayanamsa for the active sidereal model.

    The default model is the one last passed to set_sid_mode. True Citra
    (astrology's TRUE_LAHIRI) is the project model. true_of_date adds nutation
    so a hand-combined longitude matches a true-of-date place.
    """
    chosen = _sid_mode[0] if model is None else int(model)
    flags = ffi.JME_AYANAMSA_TRUE if true_of_date else ffi.JME_AYANAMSA_MEAN
    rc = _jme.jme_get_ayanamsa_ex2_ut(
        float(jd), chosen, int(flags), byref(_ayan_val), None, _ayan_serr
    )
    if int(rc) != 0:
        raise RuntimeError(_ayan_serr.value.decode() or "ayanamsa calculation failed")
    return float(_ayan_val.value)


def set_topo_checked(lon: float, lat: float, alt: float = 0.0) -> None:
    """Checked topocentric observer position. Rejects NaN and |lat| > 90."""
    err = create_string_buffer(256)
    rc = _jme.jme_set_topo_checked(float(lon), float(lat), float(alt), err)
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "topocentric position was rejected")


set_topo = set_topo_checked


def time_scale_convert(
    jd1: float, jd2: float, from_scale: int, to_scale: int
) -> tuple[float, float]:
    """Exact UTC/UT1/TAI/TT/TDB/TCG/TCB conversion on a two-part JD."""
    out1, out2 = c_double(), c_double()
    err = create_string_buffer(256)
    rc = _jme.jme_time_scale_convert(
        float(jd1),
        float(jd2),
        int(from_scale),
        int(to_scale),
        byref(out1),
        byref(out2),
        err,
    )
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "time scale conversion failed")
    return float(out1.value), float(out2.value)


def sidereal_time_ex(jd_ut: float, apparent: bool = True) -> float:
    """Mean or apparent GST in hours, with error code checked."""
    hours = c_double()
    err = create_string_buffer(256)
    rc = _jme.jme_sidereal_time_ex(
        float(jd_ut), int(1 if apparent else 0), byref(hours), err
    )
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "sidereal time failed")
    return float(hours.value)


def set_jpl_center_policy(policy: int) -> None:
    err = create_string_buffer(256)
    rc = _jme.jme_set_jpl_center_policy(int(policy), err)
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "JPL center policy was rejected")


def get_jpl_center_policy() -> int:
    return int(_jme.jme_get_jpl_center_policy())


def leap_second_table_info() -> tuple[float, float]:
    valid_until, last = c_double(), c_double()
    err = create_string_buffer(256)
    rc = _jme.jme_leap_second_table_info(byref(valid_until), byref(last), err)
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "leap second table info failed")
    return float(valid_until.value), float(last.value)


def delta_t_iers_table_info() -> tuple[float, float, float]:
    first, last_obs, last = c_double(), c_double(), c_double()
    err = create_string_buffer(256)
    rc = _jme.jme_delta_t_iers_table_info(
        byref(first), byref(last_obs), byref(last), err
    )
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "Delta-T IERS table info failed")
    return float(first.value), float(last_obs.value), float(last.value)


def resolve_engine(jd_et: float, body: int) -> tuple[int, bool]:
    """Which engine actually computes a body; substituted=True means silent fallback happened."""
    engine_id, substituted = c_int(), c_int()
    err = create_string_buffer(256)
    rc = _jme.jme_calc_resolve_engine(
        float(jd_et), int(body), byref(engine_id), byref(substituted), err
    )
    if int(rc) != 0:
        raise RuntimeError(err.value.decode() or "engine resolution failed")
    return int(engine_id.value), bool(int(substituted.value))


def calc_ut(jd: float, planet: int, flags: int = FLG_JME):
    flags = _compensate_flags_for_jpl_apparent_position(int(flags))
    retflag = _jme.jme_calc_ut(
        float(jd), int(planet), int(flags), _calc_ut_buf, _calc_ut_serr
    )
    if int(retflag) < 0:
        raise _ephemeris_failure(
            jd,
            f"calc_ut(body={int(planet)})",
            _calc_ut_serr.value.decode("utf-8", "replace"),
        )
    if not all(math.isfinite(_calc_ut_buf[i]) for i in range(6)):
        raise EphemerisError(
            f"calc_ut(body={int(planet)}) returned a non-finite value at JD {jd!r} UT"
        )
    return (
        float(_calc_ut_buf[0]),
        float(_calc_ut_buf[1]),
        float(_calc_ut_buf[2]),
        float(_calc_ut_buf[3]),
        float(_calc_ut_buf[4]),
        float(_calc_ut_buf[5]),
    ), int(retflag)


def _compensate_flags_for_jpl_apparent_position(flags: int) -> int:
    if not (flags & FLG_JME):
        return flags
    if flags & (FLG_TRUE_POSITION | FLG_HELCTR | _FLG_BARYCENTRIC):
        return flags
    return flags | FLG_NO_ABERRATION


def houses(
    jd: float,
    latitude: float,
    longitude: float,
    hsys: bytes | str | int = b"P",
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    cusps = (c_double * 13)()
    ascmc = (c_double * 10)()
    rc = _jme.jme_houses(
        float(jd),
        float(latitude),
        float(longitude),
        _house_system(hsys),
        cusps,
        ascmc,
    )
    if int(rc) < 0:
        raise EphemerisError(f"houses failed at JD {jd!r} UT (code {int(rc)})")
    return tuple(float(cusps[i]) for i in range(1, 13)), tuple(
        float(ascmc[i]) for i in range(10)
    )


def rise_trans(
    jd: float,
    body: int,
    rsmi: int,
    geopos: Sequence[float],
    atpress: float = 0.0,
    attemp: float = 0.0,
    flags: int = FLG_JME,
):
    """Rise/set/transit search from jd.

    A negative return with the kernel covering the search window means the
    event does not occur (e.g. polar day/night) and is returned to the caller.
    A window outside the kernel raises EphemerisRangeError.
    """
    tret = (c_double * 10)()
    retflag = _jme.jme_rise_trans(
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
    if int(retflag) < 0:
        _require_kernel_time(float(jd), "rise_trans")
        _require_kernel_time(float(jd) + 1.0, "rise_trans")
    return int(retflag), tuple(float(tret[i]) for i in range(10))


def time_equ(jd: float) -> float:
    value = c_double()
    err = _serr()
    rc = _jme.jme_time_equ(float(jd), byref(value), err)
    if int(rc) < 0:
        raise _ephemeris_failure(jd, "time_equ", err.value.decode("utf-8", "replace"))
    if not math.isfinite(value.value):
        raise EphemerisError(f"time_equ returned a non-finite value at JD {jd!r} UT")
    return float(value.value)


def day_of_week(jd: float) -> int:
    return int(_jme.jme_day_of_week(float(jd)))


def sidtime(jd: float) -> float:
    return float(_jme.jme_sidereal_time(float(jd)))


CALC_HIGH_PRECISION = ffi.JME_CALC_HIGH_PRECISION
OK = ffi.JME_OK
ECLIPSE_VISIBLE = ffi.JME_ECLIPSE_VISIBLE
ECLIPSE_LUNAR_TOTAL = ffi.JME_ECLIPSE_LUNAR_TOTAL
ECLIPSE_LUNAR_PARTIAL = ffi.JME_ECLIPSE_LUNAR_PARTIAL
ECLIPSE_SOLAR_TOTAL = ffi.JME_ECLIPSE_SOLAR_TOTAL
ECLIPSE_SOLAR_ANNULAR = ffi.JME_ECLIPSE_SOLAR_ANNULAR
ECLIPSE_SOLAR_HYBRID = ffi.JME_ECLIPSE_SOLAR_HYBRID


_JPL_STATE_FAILURE = "JPL body state computation failed"


def _check_eclipse(jd: float, ret: int, serr) -> None:
    """A negative return is either "no eclipse found" or an ephemeris failure.

    "No eclipse" is returned to the caller unchanged. A start outside the
    kernel, or a search that ran into a body-state failure, raises.
    """
    if ret >= 0:
        return
    _require_kernel_time(jd, "eclipse search")
    detail = serr.value.decode("utf-8", "replace")
    if _JPL_STATE_FAILURE in detail:
        raise _ephemeris_failure(jd, "eclipse search", detail)


def lun_eclipse_when(
    jd: float, flags: int, backward: bool
) -> tuple[int, tuple[float, ...], str]:
    tret = (c_double * 10)()
    serr = _serr()
    ret = _jme.jme_lun_eclipse_when(float(jd), int(flags), 0, tret, int(backward), serr)
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(tret[i]) for i in range(10)),
        serr.value.decode("utf-8"),
    )


def lun_eclipse_how(
    jd: float, flags: int, geopos: Sequence[float]
) -> tuple[int, tuple[float, ...], str]:
    attr = (c_double * 20)()
    serr = _serr()
    ret = _jme.jme_lun_eclipse_how(float(jd), int(flags), _geopos(geopos), attr, serr)
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(attr[i]) for i in range(20)),
        serr.value.decode("utf-8"),
    )


def lun_eclipse_when_loc(
    jd: float, flags: int, geopos: Sequence[float], backward: bool
) -> tuple[int, tuple[float, ...], tuple[float, ...], str]:
    tret = (c_double * 10)()
    attr = (c_double * 20)()
    serr = _serr()
    ret = _jme.jme_lun_eclipse_when_loc(
        float(jd), int(flags), _geopos(geopos), tret, attr, int(backward), serr
    )
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(tret[i]) for i in range(10)),
        tuple(float(attr[i]) for i in range(20)),
        serr.value.decode("utf-8"),
    )


def sol_eclipse_when_glob(
    jd: float, flags: int, body: int, backward: bool
) -> tuple[int, tuple[float, ...], str]:
    tret = (c_double * 10)()
    serr = _serr()
    ret = _jme.jme_sol_eclipse_when_glob(
        float(jd), int(flags), int(body), tret, int(backward), serr
    )
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(tret[i]) for i in range(10)),
        serr.value.decode("utf-8"),
    )


def sol_eclipse_how(
    jd: float, flags: int, geopos: Sequence[float]
) -> tuple[int, tuple[float, ...], str]:
    attr = (c_double * 20)()
    serr = _serr()
    ret = _jme.jme_sol_eclipse_how(float(jd), int(flags), _geopos(geopos), attr, serr)
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(attr[i]) for i in range(20)),
        serr.value.decode("utf-8"),
    )


def sol_eclipse_when_loc(
    jd: float, flags: int, geopos: Sequence[float], backward: bool
) -> tuple[int, tuple[float, ...], tuple[float, ...], str]:
    tret = (c_double * 10)()
    attr = (c_double * 20)()
    serr = _serr()
    ret = _jme.jme_sol_eclipse_when_loc(
        float(jd), int(flags), _geopos(geopos), tret, attr, int(backward), serr
    )
    _check_eclipse(jd, int(ret), serr)
    return (
        int(ret),
        tuple(float(tret[i]) for i in range(10)),
        tuple(float(attr[i]) for i in range(20)),
        serr.value.decode("utf-8"),
    )
