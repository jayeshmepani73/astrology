"""Build matchmaking inputs from chart longitudes (sidereal degrees)."""

from fractions import Fraction

from astrology.core import normalize
from astrology.matchmaking.engine import R


def get_sign(lon: float) -> int:
    """Sign index 0..11 computed exactly from the binary value of ``lon``."""
    return int(Fraction(lon) / 30) % 12


def _house_from(sign_idx: int, ref_sign_idx: int) -> int:
    return (sign_idx - ref_sign_idx) % 12 + 1


def person_from_chart(
    planets: dict[str, float],
    asc_lon: float | None = None,
    *,
    benefic_aspect_on_mars: bool | None = None,
    navamsha_lord_strong: bool | None = None,
    mutual_love: bool | None = None,
) -> dict:
    """Return one person's matchmaking input from sidereal longitudes.

    ``planets`` maps planet names ("Moon", "Mars", "Venus", "Jupiter") to sidereal
    longitudes in degrees. The Moon is required; Kuja inputs are built only when
    Mars is present. Houses are counted sign to sign from the Lagna, the Moon and
    Venus. Inputs that have no computable definition in the sources
    (benefic aspect on Mars, navamsha-lord strength, mutual love) are passed
    through only when supplied.
    """
    if "Moon" not in planets:
        raise ValueError("Moon longitude is required for matchmaking")
    moon = normalize(planets["Moon"])
    # exact rational arithmetic on the binary value of the longitude, so a Moon
    # on a pada boundary always lands in the pada that starts there
    gpada = int(Fraction(moon) * 108 / 360)
    person: dict = {"nakshatra": gpada // 4 + 1, "pada": gpada % 4 + 1}
    if navamsha_lord_strong is not None:
        person["navamsha_lord_strong"] = navamsha_lord_strong
    if mutual_love is not None:
        person["mutual_love"] = mutual_love
    if "Mars" in planets:
        mars_sign = get_sign(normalize(planets["Mars"]))
        moon_sign = get_sign(moon)
        kuja: dict = {
            "mars_sign": R[mars_sign],
            "house_from_moon": _house_from(mars_sign, moon_sign),
            "conj_moon": mars_sign == moon_sign,
        }
        if asc_lon is not None:
            kuja["house_from_lagna"] = _house_from(
                mars_sign, get_sign(normalize(asc_lon))
            )
        if "Venus" in planets:
            kuja["house_from_venus"] = _house_from(
                mars_sign, get_sign(normalize(planets["Venus"]))
            )
        if "Jupiter" in planets:
            kuja["conj_jupiter"] = mars_sign == get_sign(normalize(planets["Jupiter"]))
        if benefic_aspect_on_mars is not None:
            kuja["benefic_aspect"] = benefic_aspect_on_mars
        person["kuja"] = kuja
    return person
