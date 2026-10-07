"""Classical Rashmi (planetary rays).

Each text is returned on its own. They do not share one multiplier, and they
are not stacked into a single total.

Parashara gives the ray count: a sliding scale from deep debilitation to deep
exaltation, then a sign factor. Mansagari doubles a debilitated retrograde
planet. Phaladeepika gives a retrograde planet three-fold rays. Uttara
Kalamrita gives a retrograde planet the strength of its exaltation. Saravali
describes the result of retrograde benefics and malefics and does not publish
a ray count. Brihat Samhita names the comet Rasmi Ketu, which is not a
birth-chart total.
"""

from __future__ import annotations

from typing import Any

from astrology.constants import (
    DEBILITATION_SIGNS,
    DEEP_EXALTATION,
    EXALTATION_SIGNS,
    MAX_RAYS,
    SHADBALA_GRAHAS,
    SIGN_LORDS,
)
from astrology.core import get_sign, normalize
from astrology.horoscope.divisional import divisional
from astrology.horoscope.relationships import compound_relation
from astrology.utils import get_moolatrikona_status

_BENEFICS = {"Jupiter", "Venus", "Mercury"}


def _base_rays(planet: str, lon: float) -> float:
    """Rays earned between deep debilitation (0) and deep exaltation (maximum)."""
    abs_exalt = EXALTATION_SIGNS[planet] * 30.0 + DEEP_EXALTATION[planet]
    abs_debil = normalize(abs_exalt + 180.0)
    dist = normalize(lon - abs_debil)
    if dist > 180.0:
        dist = 360.0 - dist
    return (dist / 180.0) * MAX_RAYS[planet]


def _sign_lord(sign_idx: int) -> str:
    return SIGN_LORDS[sign_idx]


def _relation(planet: str, sign_idx: int, planets: dict[str, float]) -> str:
    lord = _sign_lord(sign_idx)
    if lord == planet:
        return "own"
    return compound_relation(planet, lord, planets)


def _own_dwadasamsa(planet: str, lon: float) -> bool:
    d12_sign, _deg = divisional(lon, 12)
    return SIGN_LORDS[int(d12_sign)] == planet


def _bphs_factor(
    planet: str, lon: float, planets: dict[str, float]
) -> tuple[float, str]:
    sign_idx = int(get_sign(lon))
    if sign_idx == EXALTATION_SIGNS[planet]:
        return 3.0, "exaltation sign"
    if get_moolatrikona_status(planet, lon):
        return 2.0, "moolatrikona"
    owned = [i for i, lord in SIGN_LORDS.items() if lord == planet]
    if sign_idx in owned:
        return 1.0, "own sign"
    relation = _relation(planet, sign_idx, planets)
    factors = {
        "GreatFriend": (4.0 / 3.0, "intimate friend"),
        "Friend": (6.0 / 5.0, "friend"),
        "Neutral": (1.0, "neutral"),
        "Enemy": (0.5, "enemy"),
        "GreatEnemy": (2.0 / 5.0, "bitter enemy"),
    }
    return factors.get(relation, (1.0, "neutral"))


def _parashara_reading(total: float) -> str:
    n = total
    if n <= 5:
        return "Poor and unhappy, even in a well-to-do family."
    if n <= 10:
        return "Poor, and living by manual work, without wife and children."
    bands = {
        11: "Meagre wealth and few children.",
        12: "Meagre wealth, wicked, and dull.",
        13: "A thief.",
        14: "Wealthy, learned, and with a family.",
        15: "Of good qualities, head of the family, and proficient.",
        16: "Most distinguished in the family.",
        17: "An employer of many.",
        18: "Maintains a large family.",
        19: "Earns a good reputation and becomes well known.",
        20: "A large family and many relatives.",
        21: "Maintains and protects about fifty people.",
        22: "Very charitable and kind.",
        23: "Well cultured and happy.",
    }
    rounded = int(n)
    if rounded in bands:
        return bands[rounded]
    if n <= 30:
        return "Healthy, powerful, well connected, and rich."
    if n <= 40:
        return "A high official or minister, supporting a hundred to a thousand people."
    if n <= 50:
        return "A ruler."
    return "A sovereign. The results still follow the family's condition at birth."


def _mansagari_reading(total: float) -> str:
    if total <= 5:
        return "Unhappy, without family, troubled, poor, and harsh in speech."
    if total <= 10:
        return "Without helpful relatives, living far from birth, and unfortunate."
    if total <= 15:
        return "A respected chief, head of the family, and inclined to dharma."
    if total <= 20:
        return "A praised dignitary in a high post."
    if total <= 25:
        return "Radiant, courageous, learned, brave, and renowned."
    if total <= 30:
        return "Supported by the powerful, and a trusted adviser or minister."
    if total <= 37:
        return "Wealthy, in a commanding position, or a ruler."
    return "A king or ruler, stronger as the ray total rises."


def _moon_is_waxing(planets: dict[str, float]) -> bool:
    return normalize(planets["Moon"] - planets["Sun"]) < 180.0


def _is_benefic(planet: str, planets: dict[str, float]) -> bool:
    if planet == "Moon":
        return _moon_is_waxing(planets)
    return planet in _BENEFICS


def calculate_rashmi_systems(
    planets: dict[str, float],
    planetary_states: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Ray totals for each classical statement that gives a rule."""
    states = planetary_states or {}
    bphs_rows: dict[str, Any] = {}
    mansagari_rows: dict[str, Any] = {}
    phala_rows: dict[str, Any] = {}
    uk_rows: dict[str, Any] = {}
    saravali_rows: dict[str, Any] = {}
    bphs_total = mansagari_total = phala_total = uk_total = 0.0

    for planet in SHADBALA_GRAHAS:
        lon = float(planets[planet])
        base = _base_rays(planet, lon)
        sign_idx = int(get_sign(lon))
        factor, place = _bphs_factor(planet, lon, planets)
        bphs_rays = base * factor
        retro = bool(states.get(planet, {}).get("is_retrograde", False))
        debilitated = sign_idx == DEBILITATION_SIGNS[planet]
        exalted_sign = sign_idx == EXALTATION_SIGNS[planet]
        own = _sign_lord(sign_idx) == planet
        own_d12 = _own_dwadasamsa(planet, lon)
        relation = _relation(planet, sign_idx, planets)

        mansagari = base
        mansagari_rule = "pro-rata only"
        if exalted_sign:
            mansagari = base * 3.0
            mansagari_rule = "exaltation sign, trebled"
        elif debilitated and retro:
            mansagari = base * 2.0
            mansagari_rule = "debilitated and retrograde, doubled"
        elif debilitated:
            mansagari = base * (15.0 / 16.0)
            mansagari_rule = "debilitated, reduced by one sixteenth"
        elif own or own_d12 or relation == "GreatFriend":
            mansagari = base * 2.0
            mansagari_rule = "own sign, own dwadasamsa, or intimate friend, doubled"

        phala = base * (3.0 if retro else 1.0)
        uk = MAX_RAYS[planet] if retro else base

        if retro and _is_benefic(planet, planets):
            saravali = (
                "Retrograde benefic. Saravali treats it as strong, and its "
                "favourable results become more intense."
            )
        elif retro:
            saravali = (
                "Retrograde malefic. Saravali treats it as strong, and its "
                "harsh results become more intense."
            )
        else:
            saravali = "Direct. Saravali gives this planet no extra ray count."

        bphs_rows[planet] = {
            "base_rays": base,
            "place": place,
            "factor": factor,
            "rays": bphs_rays,
            "degree_in_sign": lon % 30.0,
            "retrograde": retro,
        }
        mansagari_rows[planet] = {
            "rays": mansagari,
            "rule": mansagari_rule,
            "retrograde": retro,
        }
        phala_rows[planet] = {
            "rays": phala,
            "avastha": "Shakta" if retro else "ordinary",
            "rule": "three-fold rays" if retro else "pro-rata rays",
        }
        uk_rows[planet] = {
            "rays": uk,
            "rule": "exaltation maximum" if retro else "pro-rata rays",
            "sign_relation": relation,
            "retrograde_in_enemy_sign": retro and relation in {"Enemy", "GreatEnemy"},
        }
        saravali_rows[planet] = {"retrograde": retro, "reading": saravali}

        bphs_total += bphs_rays
        mansagari_total += mansagari
        phala_total += phala
        uk_total += uk

    return {
        "parashara": {
            "source": "Brihat Parashara Hora Shastra",
            "rays": {p: row["rays"] for p, row in bphs_rows.items()},
            "planets": bphs_rows,
            "total_rays": bphs_total,
            "reading": _parashara_reading(bphs_total),
        },
        "mansagari": {
            "source": "Mansagari of Janardan Harji",
            "rays": {p: row["rays"] for p, row in mansagari_rows.items()},
            "planets": mansagari_rows,
            "total_rays": mansagari_total,
            "reading": _mansagari_reading(mansagari_total),
        },
        "phaladeepika": {
            "source": "Phaladeepika of Mantreshwara",
            "rays": {p: row["rays"] for p, row in phala_rows.items()},
            "planets": phala_rows,
            "total_rays": phala_total,
            "reading": (
                "A retrograde planet is in Shakta avastha and casts three-fold rays. "
                "A direct planet keeps the rays earned from its degree."
            ),
        },
        "uttara_kalamrita": {
            "source": "Uttara Kalamrita of Kalidasa",
            "rays": {p: row["rays"] for p, row in uk_rows.items()},
            "planets": uk_rows,
            "total_rays": uk_total,
            "reading": (
                "A retrograde planet is given the ray strength of its deep exaltation. "
                "When that planet also occupies an enemy sign, the text notes the "
                "paradox but does not publish a further fraction, so the sign relation "
                "is kept beside the rays."
            ),
        },
        "saravali": {
            "source": "Saravali of Kalyanavarma",
            "planets": saravali_rows,
            "reading": (
                "Saravali does not publish a ray total. It says a retrograde planet "
                "is strong: a benefic intensifies good results, and a malefic "
                "intensifies harsh results."
            ),
        },
        "brihat_samhita": {
            "source": "Brihat Samhita of Varahamihira",
            "name": "Rasmi Ketu",
            "kind": "comet",
            "reading": (
                "Varahamihira names an ashy-crested comet, Rasmi Ketu. "
                "It is not one of the seven planets and it is not a birth-chart ray total."
            ),
        },
    }
