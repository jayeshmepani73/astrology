"""Panchang facts for the activity-rule engine, computed with the repo's JME stack.

Only facts that are astronomical computations at the evaluation instant are
derived here (the spec's endpoint note for panchang checks is
"CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints
NOT_STATED_IN_TEXTS"). Facts whose reckoning the texts do not state are never
filled with a default: they are derived only when the caller names the
convention, otherwise they are reported in ``not_derived`` and stay missing,
so the engine returns UNKNOWN / MISSING_FACT for the checks that need them.

Derived from the ephemeris (sidereal, the repo's configured ayanamsa):

* ``tithi.ordinal`` (1-15 within the paksha), ``paksha``,
  ``tithi.is_purnima`` / ``tithi.is_amavasya`` – converted from the panchang
  tithi number n (1..30) exactly as input_fields.json ``tithi_input`` states
  (spec RULESPEC-1.0.2): n<=15 Shukla ordinal n, else Krishna ordinal n-15;
  is_purnima = n==15, is_amavasya = n==30;
  ``nakshatra.name``, ``yoga.name``, ``karana.name`` – element indices are
  computed with exact rational arithmetic on the ephemeris longitudes
  (``fractions.Fraction`` of the returned doubles), the names come from the
  repo tables;
* ``vara`` – repo ``calculate_vara`` (weekday counted from local sunrise);
* ``lagna.sign``, ``navamsha.sign`` – repo ``get_ascendant`` with the exact
  ``zodiac_division`` helpers;
* ``lagna.degree_in_sign`` – exact rational ``Fraction(ascendant) - 30 * sign``
  (input_fields.json: 30-bhaga sign basis, pinned since spec RULESPEC-1.0.1),
  passed as ``{"numerator", "denominator"}`` strings, never as a float.

Derived only on request:

* ``masa.name`` – ``masa_system="amanta"`` or ``"purnimanta"`` (repo
  ``PanchangService.get_true_hindu_month``); left missing in an adhika
  month, because the spec's month enum has no adhika value and the texts'
  treatment of adhika masa is a separate factor;
* ``sun.sign``, ``ayana``, ``ritu`` – ``solar_reckoning="sidereal"`` (repo
  sidereal Sun, ``get_ayana`` and ``get_ritu``).

Never derived (caller-declared in the spec, or boundaries NOT_STATED):
``lagna.category`` (the Raman records read the caller's category, note 29; the
corpus sign-category table is already compiled into the rule models, which
read ``lagna.sign`` / ``navamsha.sign``), the civil dates of the day-count
records (``candidate.civil_date``, ``birth.civil_date``,
``travel.*_civil_date``: day boundary NOT_STATED_IN_TEXTS, so the caller
declares both dates under one boundary of its choice),
``time.named_segments``, ``time.day_or_night``, ``abhijit.active``,
``godhuli.active``, ``day.is_surya_sankranti`` and every ``scope.*``,
``pregnancy.*``, ``birth.*``, ``travel.*``, ``circumstance.*`` field.
"""

from fractions import Fraction
from typing import Any

from astrology.constants import CHARA_KARANAS, STHIRA_KARANAS, YOGA_NAMES
from astrology.enums import Tithi
from astrology.panchanga.panchanga import calculate_vara, get_ayana, get_ritu
from astrology.zodiac_division import nakshatra_index, navamsa_sign, rashi_index
from astronomy.ephemeris import get_ascendant, get_julian_day, get_planets

from .engine import SAFE_INT
from .spec_data import FIELDS

_CIRCLE = Fraction(360)
MASA_SYSTEMS = ("amanta", "purnimanta")
SOLAR_RECKONINGS = ("sidereal",)

# Repo spellings that differ from the spec's referenced value of the same
# element (input_fields.json yoga.name referenced_values: "Vishkambha").
_YOGA_SPELLING = {"Vishkumbha": "Vishkambha"}
# Repo get_ayana / get_ritu labels -> spec enum (input_fields.json order).
_AYANA = {"Northward Course": "Uttarayana", "Southward Course": "Dakshinayana"}
_RITU_ORDER = ["Spring", "Summer", "Monsoon", "Autumn", "Pre-winter", "Winter"]

NEVER_DERIVED = {
    "lagna.category": "caller-declared; Raman records keep the caller's category (note 29)",
    "candidate.civil_date": "day boundary NOT_STATED_IN_TEXTS; caller-declared",
    "birth.civil_date": "caller-declared event date",
    "travel.previous_departure_civil_date": "caller-declared event date",
    "travel.return_entry_civil_date": "caller-declared event date",
    "time.named_segments": "segment boundaries NOT_STATED_IN_TEXTS",
    "time.day_or_night": "night boundaries NOT_STATED_IN_TEXTS",
    "abhijit.active": "Abhijit span NOT_STATED",
    "godhuli.active": "caller-declared window",
    "day.is_surya_sankranti": "caller-declared day",
}


def _exact_angle(x: Fraction) -> Fraction:
    return x % _CIRCLE


def _segment(angle: Fraction, size: Fraction) -> int:
    return int(angle / size)


def panchang_facts(
    birth: dict[str, Any],
    masa_system: str | None = None,
    solar_reckoning: str | None = None,
    panchang_service: Any = None,
) -> dict[str, Any]:
    """Compute panchang facts at ``birth`` (repo birth dict: date, time, tz, lat, lon).

    Returns ``{"facts", "derivation", "not_derived"}``; ``facts`` can be
    passed (merged with the caller's own facts) to the engine.
    """
    if masa_system is not None and masa_system not in MASA_SYSTEMS:
        raise ValueError(f"masa_system must be one of {MASA_SYSTEMS} or None")
    if solar_reckoning is not None and solar_reckoning not in SOLAR_RECKONINGS:
        raise ValueError(f"solar_reckoning must be one of {SOLAR_RECKONINGS} or None")
    planets = get_planets(birth)
    sun, moon = planets["Sun"], planets["Moon"]
    sun_q, moon_q = Fraction(sun), Fraction(moon)
    facts: dict[str, Any] = {}
    derivation: dict[str, str] = {}
    not_derived: dict[str, str] = dict(NEVER_DERIVED)

    elong = _exact_angle(moon_q - sun_q)
    tithi_index = _segment(elong, Fraction(12)) + 1  # 1..30
    tithi = Tithi(tithi_index)
    facts["paksha"] = "Shukla" if tithi_index <= 15 else "Krishna"
    facts["tithi.ordinal"] = (tithi_index - 1) % 15 + 1
    facts["tithi.is_purnima"] = tithi_index == 15
    facts["tithi.is_amavasya"] = tithi_index == 30
    derivation["tithi.ordinal"] = (
        f"exact (Moon-Sun) mod 360 / 12 -> tithi {tithi_index} ({tithi.name})"
    )
    derivation["paksha"] = derivation["tithi.ordinal"]
    derivation["tithi.is_purnima"] = "input_fields.json tithi_input: n == 15"
    derivation["tithi.is_amavasya"] = "input_fields.json tithi_input: n == 30"

    nak_enum = FIELDS["nakshatra.name"]["enum"]
    nak_idx = nakshatra_index(moon)
    facts["nakshatra.name"] = nak_enum[nak_idx]
    derivation["nakshatra.name"] = f"exact Moon / (360/27) -> index {nak_idx}"

    yoga_idx = _segment(_exact_angle(sun_q + moon_q), Fraction(360, 27))
    yoga = YOGA_NAMES[yoga_idx]
    facts["yoga.name"] = _YOGA_SPELLING.get(yoga, yoga)
    derivation["yoga.name"] = f"exact (Sun+Moon) mod 360 / (360/27) -> {yoga}"

    karana_num = _segment(elong, Fraction(6)) + 1  # 1..60
    facts["karana.name"] = (
        STHIRA_KARANAS[karana_num]
        if karana_num in STHIRA_KARANAS
        else CHARA_KARANAS[(karana_num - 2) % 7]
    )
    derivation["karana.name"] = f"exact (Moon-Sun) mod 360 / 6 -> karana {karana_num}"

    vara = calculate_vara(birth)
    facts["vara"] = FIELDS["vara"]["enum"][vara["index"]]
    derivation["vara"] = "repo calculate_vara (weekday from local sunrise)"

    asc = get_ascendant(birth)
    sign_enum = FIELDS["lagna.sign"]["enum"]
    facts["lagna.sign"] = sign_enum[rashi_index(asc)]
    facts["navamsha.sign"] = FIELDS["navamsha.sign"]["enum"][navamsa_sign(asc)]
    degree = Fraction(asc) % _CIRCLE - 30 * rashi_index(asc)
    if max(abs(degree.numerator), degree.denominator) <= SAFE_INT:
        facts["lagna.degree_in_sign"] = {
            "numerator": str(degree.numerator),
            "denominator": str(degree.denominator),
        }
        derivation["lagna.degree_in_sign"] = (
            "exact Fraction(ascendant) - 30 * sign index (30-bhaga sign)"
        )
    else:
        # The exact value of the ephemeris double does not fit the spec's
        # rational bounds; it is left missing rather than rounded.
        not_derived["lagna.degree_in_sign"] = (
            "exact value exceeds the spec's safe-integer rational bound"
        )
    derivation["lagna.sign"] = "repo get_ascendant (sidereal), exact sign index"
    derivation["navamsha.sign"] = "repo get_ascendant, exact navamsa_sign"

    if masa_system is None:
        not_derived["masa.name"] = "month system NOT_STATED_IN_TEXTS; pass masa_system"
    else:
        if panchang_service is None:
            from astrology.panchanga.panchang_service import PanchangService
            from astronomy import jme_compat as jme

            panchang_service = PanchangService(jme)
        month = panchang_service.get_true_hindu_month(get_julian_day(birth))
        key = "Amanta_Index" if masa_system == "amanta" else "Purnimanta_Index"
        is_adhika = bool(month["Is_Adhika"]) and (
            masa_system == "amanta" or facts["paksha"] == "Shukla"
        )
        if is_adhika:
            not_derived["masa.name"] = (
                "adhika month: the spec's masa.name enum has no adhika value"
            )
        else:
            facts["masa.name"] = FIELDS["masa.name"]["enum"][month[key]]
            derivation["masa.name"] = f"repo get_true_hindu_month ({masa_system})"

    if solar_reckoning is None:
        for f in ("sun.sign", "ayana", "ritu"):
            not_derived[f] = "solar reckoning NOT_STATED; pass solar_reckoning"
    else:
        facts["sun.sign"] = FIELDS["sun.sign"]["enum"][rashi_index(sun)]
        facts["ayana"] = _AYANA[get_ayana(sun)]
        facts["ritu"] = FIELDS["ritu"]["enum"][_RITU_ORDER.index(get_ritu(sun))]
        derivation["sun.sign"] = "repo sidereal Sun, exact sign index"
        derivation["ayana"] = "repo get_ayana (sidereal Sun)"
        derivation["ritu"] = "repo get_ritu (sidereal Sun)"

    return {"facts": facts, "derivation": derivation, "not_derived": not_derived}


def facts_for_instant(
    birth: dict[str, Any],
    caller_facts: dict[str, Any] | None = None,
    masa_system: str | None = None,
    solar_reckoning: str | None = None,
    panchang_service: Any = None,
) -> dict[str, Any]:
    """Computed panchang facts merged with the caller's declared facts.

    A caller fact that contradicts a computed one raises ``ValueError``
    rather than silently overriding the ephemeris.
    """
    computed = panchang_facts(birth, masa_system, solar_reckoning, panchang_service)
    merged = dict(computed["facts"])
    for k, v in (caller_facts or {}).items():
        if k in merged and merged[k] != v:
            raise ValueError(
                f"caller fact {k}={v!r} contradicts computed {merged[k]!r}"
            )
        merged[k] = v
    return {**computed, "facts": merged}
