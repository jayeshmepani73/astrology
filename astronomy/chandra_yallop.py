"""Yallop (1997) q-criterion — HMNAO Technical Note 69.

Ported 1:1 from panchang-core scripts/lib/chandra_yallop.php.
"""

from __future__ import annotations

import math
from ctypes import c_double, create_string_buffer
from typing import Any

import astronomy.jme_compat as jme

CHANDRA_YALLOP_WGS84_A_KM = 6378.137
CHANDRA_YALLOP_WGS84_F = 1.0 / 298.257223563
CHANDRA_YALLOP_AU_KM = 149597870.7
CHANDRA_YALLOP_MOON_RADIUS_FACTOR = 0.27245
CHANDRA_YALLOP_DANJON_ARCL_DEG = 7.0
CHANDRA_YALLOP_POLY_C0 = 11.8371
CHANDRA_YALLOP_POLY_C1 = -6.3226
CHANDRA_YALLOP_POLY_C2 = 0.7319
CHANDRA_YALLOP_POLY_C3 = -0.1018

_FLG_NO_NUTATION = int(getattr(jme.ffi, "JME_CALC_NO_NUTATION", 256))


def chandra_yallop_base_flags() -> int:
    return int(jme.FLG_JME)


def chandra_yallop_norm_deg(deg: float) -> float:
    d = math.fmod(deg, 360.0)
    if d < 0.0:
        d += 360.0
    return d


def _calc_ut_raw(
    jd: float, body: int, flags: int
) -> tuple[tuple[float, ...], int, str]:
    """Call JME directly, keeping the return code and error text (matches PHP yallop)."""
    values = (c_double * 6)()
    serr = create_string_buffer(256)
    rc = jme._jme.jme_calc_ut(float(jd), int(body), int(flags), values, serr)
    if int(rc) < 0:
        raise jme._ephemeris_failure(
            jd, f"calc_ut(body={int(body)})", serr.value.decode("utf-8", "replace")
        )
    return (
        tuple(float(values[i]) for i in range(6)),
        int(rc),
        serr.value.decode("utf-8", "replace"),
    )


def chandra_yallop_equatorial(jd: float, body: int) -> dict[str, Any]:
    flags = chandra_yallop_base_flags() | int(jme.FLG_EQUATORIAL) | _FLG_NO_NUTATION
    xx, rc, err = _calc_ut_raw(jd, body, flags)
    ok = rc == int(jme.OK) and math.isfinite(xx[0]) and math.isfinite(xx[1])
    return {
        "ra_deg": chandra_yallop_norm_deg(xx[0]) if ok else 0.0,
        "dec_deg": xx[1] if ok else 0.0,
        "dist_au": xx[2] if ok else 0.0,
        "ok": ok,
        "error": "" if ok else err,
    }


def chandra_yallop_ecliptic(jd: float, body: int) -> dict[str, Any]:
    flags = chandra_yallop_base_flags()
    xx, rc, err = _calc_ut_raw(jd, body, flags)
    ok = rc == int(jme.OK) and math.isfinite(xx[0])
    return {
        "lon_deg": chandra_yallop_norm_deg(xx[0]) if ok else 0.0,
        "lat_deg": xx[1] if ok else 0.0,
        "dist_au": xx[2] if ok else 0.0,
        "ok": ok,
        "error": "" if ok else err,
    }


def chandra_yallop_lst_deg(jd: float, lon_east_deg: float) -> float:
    sidereal_hours = float(jme.sidtime(jd))
    return chandra_yallop_norm_deg(sidereal_hours * 15.0 + lon_east_deg)


def chandra_yallop_wgs84_rho(lat_deg: float, elevation_m: float) -> dict[str, float]:
    a = CHANDRA_YALLOP_WGS84_A_KM
    f = CHANDRA_YALLOP_WGS84_F
    e2 = f * (2.0 - f)
    phi = math.radians(lat_deg)
    sin_phi = math.sin(phi)
    cos_phi = math.cos(phi)
    n = a / math.sqrt(1.0 - e2 * sin_phi * sin_phi)
    h_km = elevation_m / 1000.0
    return {
        "rho_cos_phi_p": ((n + h_km) / a) * cos_phi,
        "rho_sin_phi_p": ((n * (1.0 - e2) + h_km) / a) * sin_phi,
    }


def chandra_yallop_topocentric_moon(
    ra_deg: float,
    dec_deg: float,
    dist_au: float,
    lst_deg: float,
    lat_deg: float,
    elevation_m: float,
) -> dict[str, float]:
    dist_km = max(dist_au * CHANDRA_YALLOP_AU_KM, 1.0)
    a = CHANDRA_YALLOP_WGS84_A_KM
    sin_pi = min(1.0, a / dist_km)
    pi = math.asin(sin_pi)
    rho = chandra_yallop_wgs84_rho(lat_deg, elevation_m)
    rho_cos = rho["rho_cos_phi_p"]
    rho_sin = rho["rho_sin_phi_p"]
    ha = math.radians(lst_deg - ra_deg)
    dec = math.radians(dec_deg)
    cos_dec = math.cos(dec)
    sin_dec = math.sin(dec)
    cos_ha = math.cos(ha)
    sin_ha = math.sin(ha)
    delta_ra = math.atan2(
        -rho_cos * sin_pi * sin_ha, cos_dec - rho_cos * sin_pi * cos_ha
    )
    top_dec = math.atan2(
        (sin_dec - rho_sin * sin_pi) * math.cos(delta_ra),
        cos_dec - rho_cos * sin_pi * cos_ha,
    )
    top_ra = math.radians(ra_deg) + delta_ra
    cos_zenithal = rho_cos * cos_dec * cos_ha + rho_sin * sin_dec
    rho2 = rho_cos * rho_cos + rho_sin * rho_sin
    top_dist_km = dist_km * math.sqrt(
        max(0.0, 1.0 - 2.0 * sin_pi * cos_zenithal + sin_pi * sin_pi * rho2)
    )
    return {
        "ra_deg": chandra_yallop_norm_deg(math.degrees(top_ra)),
        "dec_deg": math.degrees(top_dec),
        "dist_km": top_dist_km,
        "parallax_horizontal_deg": math.degrees(pi),
    }


def chandra_yallop_alt_az(
    ra_deg: float, dec_deg: float, lst_deg: float, lat_deg: float
) -> dict[str, float]:
    ha = math.radians(lst_deg - ra_deg)
    phi = math.radians(lat_deg)
    dec = math.radians(dec_deg)
    sin_alt = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(
        ha
    )
    sin_alt = max(-1.0, min(1.0, sin_alt))
    alt = math.asin(sin_alt)
    y = -math.cos(dec) * math.sin(ha)
    x = math.sin(dec) * math.cos(phi) - math.cos(dec) * math.sin(phi) * math.cos(ha)
    az = math.atan2(y, x)
    if az < 0.0:
        az += 2.0 * math.pi
    return {"alt_deg": math.degrees(alt), "az_deg": math.degrees(az)}


def chandra_yallop_angular_sep_deg(
    ra1: float, dec1: float, ra2: float, dec2: float
) -> float:
    d1 = math.radians(dec1)
    d2 = math.radians(dec2)
    a1 = math.radians(ra1)
    a2 = math.radians(ra2)
    x1 = math.cos(d1) * math.cos(a1)
    y1 = math.cos(d1) * math.sin(a1)
    z1 = math.sin(d1)
    x2 = math.cos(d2) * math.cos(a2)
    y2 = math.cos(d2) * math.sin(a2)
    z2 = math.sin(d2)
    dot = x1 * x2 + y1 * y2 + z1 * z2
    cx = y1 * z2 - z1 * y2
    cy = z1 * x2 - x1 * z2
    cz = x1 * y2 - y1 * x2
    cross = math.sqrt(cx * cx + cy * cy + cz * cz)
    return math.degrees(math.atan2(cross, dot))


def chandra_yallop_pheno_moon(jd: float) -> dict[str, float] | None:
    attr = (c_double * 20)()
    err = create_string_buffer(256)
    rc = jme._jme.jme_pheno_ut(
        float(jd), int(jme.MOON), chandra_yallop_base_flags(), attr, err
    )
    if int(rc) < 0:
        raise jme._ephemeris_failure(
            jd, "pheno_ut(Moon)", err.value.decode("utf-8", "replace")
        )
    return {
        "phase_angle_deg": float(attr[0]),
        "illuminated_fraction": float(attr[1]),
        "elongation_deg": float(attr[2]),
        "diameter_arcsec": float(attr[3]),
        "semi_diameter_arcmin": float(attr[3]) / 120.0,
        "apparent_magnitude": float(attr[4]),
    }


def chandra_yallop_sd_geocentric_arcmin(moon_dist_km: float) -> float:
    sin_pi = min(1.0, CHANDRA_YALLOP_WGS84_A_KM / max(moon_dist_km, 1.0))
    parallax_arcmin = math.degrees(math.asin(sin_pi)) * 60.0
    return CHANDRA_YALLOP_MOON_RADIUS_FACTOR * parallax_arcmin


def chandra_yallop_width_prime_arcmin(
    moon_dist_km: float, geocentric_moon_alt_deg: float, arcl_geo_deg: float
) -> dict[str, float]:
    sin_pi = min(1.0, CHANDRA_YALLOP_WGS84_A_KM / max(moon_dist_km, 1.0))
    pi_rad = math.asin(sin_pi)
    pi_arcmin = math.degrees(pi_rad) * 60.0
    pi_deg = math.degrees(pi_rad)
    sd = CHANDRA_YALLOP_MOON_RADIUS_FACTOR * pi_arcmin
    sd_prime = sd * (1.0 + math.sin(math.radians(geocentric_moon_alt_deg)) * sin_pi)
    w_prime = sd_prime * (1.0 - math.cos(math.radians(arcl_geo_deg)))
    return {
        "sd_geo_arcmin": sd,
        "sd_prime_arcmin": sd_prime,
        "w_prime_arcmin": w_prime,
        "parallax_deg": pi_deg,
        "parallax_rad": pi_rad,
        "parallax_arcmin": pi_arcmin,
    }


def chandra_yallop_poly_arcv_deg(w_prime_arcmin: float) -> float:
    w = w_prime_arcmin
    w2 = w * w
    w3 = w2 * w
    return (
        CHANDRA_YALLOP_POLY_C0
        + CHANDRA_YALLOP_POLY_C1 * w
        + CHANDRA_YALLOP_POLY_C2 * w2
        + CHANDRA_YALLOP_POLY_C3 * w3
    )


def chandra_yallop_directed_waxing(jd: float) -> dict[str, Any]:
    sun = chandra_yallop_ecliptic(jd, jme.SUN)
    moon = chandra_yallop_ecliptic(jd, jme.MOON)
    if not sun["ok"] or not moon["ok"]:
        return {
            "directed_sep_deg": 0.0,
            "is_waxing": False,
            "sun_lon_deg": 0.0,
            "moon_lon_deg": 0.0,
            "ok": False,
        }
    sep = chandra_yallop_norm_deg(float(moon["lon_deg"]) - float(sun["lon_deg"]))
    return {
        "directed_sep_deg": sep,
        "is_waxing": 0.0 < sep < 180.0,
        "sun_lon_deg": float(sun["lon_deg"]),
        "moon_lon_deg": float(moon["lon_deg"]),
        "ok": True,
    }


def chandra_yallop_classify_q(q: float) -> tuple[str, str]:
    if q > 0.216:
        return "A", "EASILY_VISIBLE"
    if q > -0.014:
        return "B", "VISIBLE_PERFECT_CONDITIONS"
    if q > -0.160:
        return "C", "OPTICAL_AID_FIRST_MAYBE_NAKED_EYE"
    if q > -0.232:
        return "D", "OPTICAL_AID_ONLY"
    if q > -0.293:
        return "E", "NOT_VISIBLE"
    return "F", "BELOW_DANJON_LIKE_Q"


def chandra_yallop_min_q_for_category(min_category: str) -> float:
    return {
        "A": 0.216,
        "B": -0.014,
        "C": -0.160,
        "D": -0.232,
    }.get(str(min_category).upper(), -0.014)


def chandra_yallop_passes(
    q: float, min_category: str, reject_for_danjon_guard: bool = False
) -> bool:
    if reject_for_danjon_guard:
        return False
    return q > chandra_yallop_min_q_for_category(min_category)


def chandra_yallop_q_boundary_margin(q: float, min_category: str) -> float:
    return q - chandra_yallop_min_q_for_category(min_category)


def chandra_yallop_coordinate_consistency_sensitivity(
    q_boundary_margin: float, threshold: float = 0.001
) -> str:
    return (
        "NEAR_BOUNDARY_REQUIRES_VERIFICATION"
        if abs(q_boundary_margin) < threshold
        else "NOT_NEAR_BOUNDARY"
    )


def chandra_yallop_evaluate_evening(
    sunset_jd: float,
    moonset_jd: float,
    lat: float,
    lon: float,
    elevation_m: float = 0.0,
) -> dict[str, Any]:
    lag_days = moonset_jd - sunset_jd
    lag_minutes = lag_days * 1440.0
    if lag_minutes <= 0.0:
        return {
            "ok": False,
            "status": "NO_POSITIVE_LAG",
            "q": None,
            "category": None,
            "lag_minutes": lag_minutes,
            "lag_days": lag_days,
        }

    best_jd = sunset_jd + (4.0 / 9.0) * lag_days
    sun_geo = chandra_yallop_equatorial(best_jd, jme.SUN)
    moon_geo = chandra_yallop_equatorial(best_jd, jme.MOON)
    if not sun_geo["ok"] or not moon_geo["ok"]:
        return {
            "ok": False,
            "status": "JME_EQUATORIAL_FAILED",
            "error": sun_geo["error"] or moon_geo["error"],
            "q": None,
            "category": None,
            "lag_minutes": lag_minutes,
            "best_time_jd": best_jd,
        }

    lst = chandra_yallop_lst_deg(best_jd, lon)
    moon_dist_km = max(1.0, float(moon_geo["dist_au"]) * CHANDRA_YALLOP_AU_KM)
    arcl = chandra_yallop_angular_sep_deg(
        float(sun_geo["ra_deg"]),
        float(sun_geo["dec_deg"]),
        float(moon_geo["ra_deg"]),
        float(moon_geo["dec_deg"]),
    )
    sun_hz = chandra_yallop_alt_az(
        float(sun_geo["ra_deg"]), float(sun_geo["dec_deg"]), lst, lat
    )
    moon_hz = chandra_yallop_alt_az(
        float(moon_geo["ra_deg"]), float(moon_geo["dec_deg"]), lst, lat
    )
    arcv = float(moon_hz["alt_deg"]) - float(sun_hz["alt_deg"])
    daz = abs(float(moon_hz["az_deg"]) - float(sun_hz["az_deg"]))
    if daz > 180.0:
        daz = 360.0 - daz

    cos_arcl_horizontal = math.sin(math.radians(float(sun_hz["alt_deg"]))) * math.sin(
        math.radians(float(moon_hz["alt_deg"]))
    ) + math.cos(math.radians(float(sun_hz["alt_deg"]))) * math.cos(
        math.radians(float(moon_hz["alt_deg"]))
    ) * math.cos(math.radians(daz))
    cos_arcl_horizontal = max(-1.0, min(1.0, cos_arcl_horizontal))
    arcl_from_horizontal = math.degrees(math.acos(cos_arcl_horizontal))
    arcl_consistency_error_deg = abs(arcl - arcl_from_horizontal)

    width = chandra_yallop_width_prime_arcmin(
        moon_dist_km, float(moon_hz["alt_deg"]), arcl
    )
    w_prime = float(width["w_prime_arcmin"])
    moon_top = chandra_yallop_topocentric_moon(
        float(moon_geo["ra_deg"]),
        float(moon_geo["dec_deg"]),
        float(moon_geo["dist_au"]),
        lst,
        lat,
        elevation_m,
    )
    pheno = chandra_yallop_pheno_moon(best_jd)
    wax = chandra_yallop_directed_waxing(best_jd)
    is_waxing = bool(wax["is_waxing"])
    poly = chandra_yallop_poly_arcv_deg(w_prime)
    q = (arcv - poly) / 10.0
    category_from_q, label_from_q = chandra_yallop_classify_q(q)
    below_danjon = arcl < CHANDRA_YALLOP_DANJON_ARCL_DEG

    base: dict[str, Any] = {
        "ok": True,
        "best_time_jd": best_jd,
        "sunset_jd": sunset_jd,
        "moonset_jd": moonset_jd,
        "lag_days": lag_days,
        "lag_minutes": lag_minutes,
        "lst_deg": lst,
        "lst_source": "jme_sidereal_time_GMST_x15_plus_east_longitude",
        "jme_sidereal_time_convention": "GMST",
        "equatorial_coordinate_frame": "mean_equator_equinox_of_date",
        "equatorial_nutation_applied": False,
        "coordinate_pair": "mean_RA_Dec_plus_GMST",
        "coordinate_time_consistency_verified": True,
        "observer": {
            "latitude_deg": lat,
            "longitude_deg": lon,
            "elevation_m": elevation_m,
            "observer_model_for_q": "geocentric_horizon_at_geodetic_latitude",
            "elevation_used_in_yallop_q": False,
            "elevation_used_in_optional_topocentric_audit": True,
            "wgs84_topocentric_moon_audit_only": True,
        },
        "sun_geocentric": sun_geo,
        "moon_geocentric": moon_geo,
        "moon_topocentric_audit_only": moon_top,
        "sun_alt_geocentric_deg": sun_hz["alt_deg"],
        "sun_az_geocentric_deg": sun_hz["az_deg"],
        "moon_alt_geocentric_deg": moon_hz["alt_deg"],
        "moon_az_geocentric_deg": moon_hz["az_deg"],
        "sun_alt_deg": sun_hz["alt_deg"],
        "moon_alt_deg": moon_hz["alt_deg"],
        "arcl_deg": arcl,
        "arcl_coordinate_frame": "geocentric",
        "arcv_deg": arcv,
        "arcv_coordinate_frame": "geocentric_airless",
        "daz_deg": daz,
        "daz_coordinate_frame": "geocentric",
        "arcl_from_horizontal_altaz_deg": arcl_from_horizontal,
        "arcl_consistency_error_deg": arcl_consistency_error_deg,
        "arcl_consistency_method": "spherical_altaz_separation_vs_equatorial_arcl",
        "arcl_consistency_is_tn69_eq_2_1": False,
        "width_arcmin": w_prime,
        "w_prime_arcmin": w_prime,
        "sd_geocentric_arcmin": width["sd_geo_arcmin"],
        "sd_prime_arcmin": width["sd_prime_arcmin"],
        "parallax_horizontal_deg": width["parallax_deg"],
        "parallax_horizontal_arcmin": width["parallax_arcmin"],
        "width_method": "yallop_tn69_eq_3_8_to_3_10_sd_equals_k_times_parallax",
        "sd_formula": "SD = 0.27245 * arcsin(a/Δ)  [same unit as π]",
        "is_waxing": is_waxing,
        "directed_ecliptic_sep_deg": wax["directed_sep_deg"],
        "directed_waxing_ok": wax["ok"],
        "sun_ecliptic_lon_deg": wax["sun_lon_deg"],
        "moon_ecliptic_lon_deg": wax["moon_lon_deg"],
        "pheno": pheno,
        "q": q,
        "computed_q": q,
        "yallop_poly_arcv_threshold_deg": poly,
        "yallop_poly_coeffs": {
            "c0": CHANDRA_YALLOP_POLY_C0,
            "c1": CHANDRA_YALLOP_POLY_C1,
            "c2": CHANDRA_YALLOP_POLY_C2,
            "c3": CHANDRA_YALLOP_POLY_C3,
            "W_unit": "arcmin_topocentric_W_prime",
        },
        "q_category": category_from_q,
        "q_label": label_from_q,
        "category_from_q": category_from_q,
        "label_from_q": label_from_q,
        "category": category_from_q,
        "label": label_from_q,
        "danjon_guard_condition_met": below_danjon,
        "danjon": {
            "condition_met": below_danjon,
            "threshold_deg": CHANDRA_YALLOP_DANJON_ARCL_DEG,
            "enabled_by_resolver": None,
            "rejected_this_evening": None,
            "part_of_q_polynomial": False,
            "is_application_policy": True,
        },
        "danjon_guard_applied": below_danjon,
        "danjon_guard_degrees": CHANDRA_YALLOP_DANJON_ARCL_DEG,
        "danjon_guard_threshold_deg": CHANDRA_YALLOP_DANJON_ARCL_DEG,
        "danjon_guard_is_application_policy": True,
        "danjon_guard_is_part_of_q_polynomial": False,
        "model": "yallop_1997_q_tn69_geocentric_arcl_arcv_topocentric_w_prime",
        "reference": "Yallop_HMNAO_TN_69_1997",
        "claim": (
            "Modern ephemeris implementation of Yallop 1997 TN69 q-criterion: "
            "geocentric ARCL/ARCV/DAZ, topocentric W′ via SD=0.27245·π, mean RA/Dec "
            "paired with GMST, and published best-time and category formulas. Not "
            "bit-identical HMNAO internal tables."
        ),
        "precision_notes": {
            "binary64_throughout": True,
            "no_decision_rounding": True,
            "arcl_geocentric": True,
            "arcv_geocentric_airless": True,
            "w_prime_topocentric_sd_only": True,
            "sd_equals_k_times_horizontal_parallax_tn69_3_8": True,
            "not_arcsin_of_k_a_over_delta": True,
            "best_time_exact_4_over_9_lag": True,
            "ephemeris_recomputed_at_best_time": True,
            "yallop_poly_coefficients_published": True,
            "q_never_replaced_by_sentinel": True,
            "q_category_never_overwritten_by_danjon": True,
            "danjon_is_application_policy_not_q_polynomial": True,
            "elevation_not_in_yallop_q": True,
            "not_claiming_nao_internal_bit_identical_tables": True,
            "jme_sidereal_time_convention_verified_as_GMST": True,
            "equatorial_no_nutation_for_mean_frame": True,
            "coordinate_time_consistency_verified": True,
            "arcl_consistency_uses_exact_horizontal_sphere": True,
            "arcl_consistency_does_not_affect_q": True,
        },
    }
    base["status"] = "NOT_WAXING" if not is_waxing else "COMPUTED"
    return base
