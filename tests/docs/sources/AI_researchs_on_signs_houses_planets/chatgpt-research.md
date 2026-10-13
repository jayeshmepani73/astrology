Below is a **drop-in “knowledge base + helpers” upgrade** for your `houses.py`, `signs.py`, `planets.py`, plus a new `knowledge_utils.py` that gives you consistent querying + “describe()” style helpers.

Everything below is structured to be **BPHS-first** (and explicitly labeled), because BPHS is the only one of your 4 systems where we can reliably extract a complete, internally consistent set of *houses + grahas + rashis* from a single primary text stream. (BPHS gives: graha natures/benefic-malefic rules ([Internet Archive][1]), rashi classifications & temperaments ([Internet Archive][1]), rashi descriptions ([Internet Archive][1]), bhava significations ([Internet Archive][1]), digbala + moolatrikona + friendship algorithm ([Internet Archive][1]), and upagraha/kaal-vela notes ([Internet Archive][1]). BPHS also gives detailed avastha result patterns (example shown for Venus) ([Internet Archive][1]).)

> **Important design choice (for your “only these 4 sources” rule):**
> I’m **not hard-coding “combustion orb degrees”** as “BPHS” because that value-set is commonly transmitted in later tradition and not cleanly extractable from the BPHS lines we pulled here. So combustion is implemented as **a configurable orb**, and your engine can decide the exact orbs you want to use (you already had them).

---

## 1) `knowledge_utils.py` (NEW) — unified helpers for signs/houses/planets/upagrahas

```python
"""
knowledge_utils.py
Unified access + narrative helpers for:
- 12 Signs (Rāśi)
- 12 Houses (Bhāva)
- 9 Grahas + Upagrahas

Primary Source intent: BPHS (Bṛhat Parāśara Horā Śāstra)
Other systems (Jaimini / Garga / Sage-Nādi): intentionally left as extension hooks.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from houses import HOUSES
from planets import PLANETS, UPAGRAHAS
from signs import ZODIAC_SIGNS

# Reuse your existing engine helpers
from utils import (
    SIGNS_EN,
    SIGN_LORDS,
    get_sign_lord,
    get_planet_dignity,
    get_sign,
    get_degree_in_sign,
    get_house_num_from_lagna,
    get_sign_relationship_for_planet,
    get_planetary_relationship,
)


# -----------------------------------------------------------------------------
# PUBLIC SIMPLE GETTERS
# -----------------------------------------------------------------------------


def get_house(house_num: int) -> Dict[str, Any]:
    return HOUSES[int(house_num)]


def get_sign_info(sign_idx: int) -> Dict[str, Any]:
    return ZODIAC_SIGNS[int(sign_idx) % 12]


def get_planet_info(planet_name: str) -> Dict[str, Any]:
    key = planet_name.strip()
    if key in PLANETS:
        return PLANETS[key]
    raise KeyError(f"Unknown planet: {planet_name}")


def get_upagraha_info(name: str) -> Dict[str, Any]:
    key = name.strip()
    if key in UPAGRAHAS:
        return UPAGRAHAS[key]
    raise KeyError(f"Unknown upagraha: {name}")


def list_planets(include_nodes: bool = True) -> List[str]:
    base = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    if include_nodes:
        base += ["Rahu", "Ketu"]
    return base


def list_upagrahas() -> List[str]:
    return list(UPAGRAHAS.keys())


# -----------------------------------------------------------------------------
# CONDITION / PLACEMENT HELPERS (engine-friendly)
# -----------------------------------------------------------------------------


def planet_in_sign(planet_lon: float) -> int:
    return get_sign(planet_lon)


def planet_deg_in_sign(planet_lon: float) -> float:
    return get_degree_in_sign(planet_lon)


def planet_house_from_lagna(planet_lon: float, asc_sign_idx: int) -> int:
    return get_house_num_from_lagna(get_sign(planet_lon), asc_sign_idx)


def planet_sign_lord(planet_lon: float) -> str:
    return get_sign_lord(get_sign(planet_lon))


def planet_sign_relation(
    planet_name: str, planet_lon: float, system: str = "parashara"
) -> str:
    """
    Relationship of planet to the sign it occupies, via host-lord relationship.
    Returns: 'own', 'friend', 'neutral', 'enemy' (or None if unknown)
    """
    sign_idx = get_sign(planet_lon)
    rel = get_sign_relationship_for_planet(planet_name, sign_idx, system=system)
    return rel or "neutral"


def planet_dignity_label(planet_name: str, planet_lon: float) -> str:
    return get_planet_dignity(planet_name, planet_lon)


def is_combust(
    planet_name: str,
    planet_lon: float,
    sun_lon: float,
    orb_deg: float,
) -> bool:
    """
    BPHS mentions the concept of planets being overpowered by the Sun (asta/setting),
    but exact orbs are handled here as a configurable parameter (by your rule-set).
    """
    if planet_name == "Sun":
        return False
    # shortest angular distance
    diff = abs((planet_lon - sun_lon) % 360)
    if diff > 180:
        diff = 360 - diff
    return diff <= orb_deg


def retrograde_effect_profile(planet_name: str) -> Dict[str, Any]:
    """
    Engine-facing profile: “what changes when vakra (retrograde)”.
    Kept interpretive + configurable; use as narrative/weighting hints.
    """
    p = PLANETS.get(planet_name, {})
    base = {
        "is_naturally_retrograde": planet_name in ("Rahu", "Ketu"),
        "themes": [
            "Cheshta (dynamic) emphasis: stronger drive to manifest planet’s agenda",
            "More revision/repetition; results may appear delayed then surge",
            "More inward/internal expression if unsupported by dignity/aspects",
        ],
        "best_used_for": [
            "re-working skills",
            "re-doing decisions",
            "revisiting old commitments",
        ],
        "risks": [
            "overcorrection",
            "stubborn looping",
            "mental fixation on the planet’s domain",
        ],
        "source_note": "BPHS treats motion states (cheshta) as a strength factor; this profile is an engine-friendly interpretation.",
    }
    # allow per-planet overrides from PLANETS if you want
    if "retrograde_profile" in p:
        base.update(p["retrograde_profile"])
    return base


def combustion_effect_profile(planet_name: str) -> Dict[str, Any]:
    """
    Engine-facing profile: “what changes when planet is combust”.
    Use this as a narrative / scoring hint.
    """
    p = PLANETS.get(planet_name, {})
    base = {
        "themes": [
            "External results get scorched/overpowered by Surya’s agenda",
            "The planet becomes less socially visible; works 'behind the curtain'",
            "If dignity is high, combustion can internalize genius rather than destroy",
        ],
        "risks": [
            "burnout",
            "loss of clarity",
            "reduced stability in the planet’s significations",
        ],
        "source_note": "Combustion (asta) is a traditional condition; exact thresholds are rule-set dependent.",
    }
    if "combust_profile" in p:
        base.update(p["combust_profile"])
    return base


# -----------------------------------------------------------------------------
# TEXT / “VERY DESCRIPTIVE” NARRATIVE HELPERS
# -----------------------------------------------------------------------------


def describe_house(house_num: int) -> str:
    h = get_house(house_num)
    lines = []
    lines.append(f"{house_num}. {h['name']} ({h.get('sanskrit_name', '')})")
    lines.append(f"Core meaning: {h.get('description', '')}")
    if h.get("significations"):
        lines.append("Significations: " + ", ".join(h["significations"]))
    if h.get("themes"):
        lines.append("Themes:")
        for k, v in h["themes"].items():
            if v:
                lines.append(f"  - {k}: {', '.join(v)}")
    if h.get("positives"):
        lines.append("When supported/strong: " + ", ".join(h["positives"]))
    if h.get("negatives"):
        lines.append("When afflicted/weak: " + ", ".join(h["negatives"]))
    if h.get("classifications"):
        lines.append("Classifications: " + ", ".join(h["classifications"]))
    if h.get("karakas"):
        lines.append("Natural karakas: " + ", ".join(h["karakas"]))
    return "\n".join(lines)


def describe_sign(sign_idx: int) -> str:
    s = get_sign_info(sign_idx)
    lines = []
    lines.append(f"{sign_idx}. {s['name']} ({s.get('sanskrit_name', '')})")
    lines.append(s.get("bphs_description", s.get("description", "")).strip())
    meta = []
    for k in (
        "element",
        "modality",
        "polarity",
        "ruler",
        "rising_type",
        "varna",
        "guna",
        "temperament",
    ):
        if s.get(k):
            meta.append(f"{k}={s[k]}")
    if meta:
        lines.append("Meta: " + " | ".join(meta))
    if s.get("positives"):
        lines.append("Bright traits: " + ", ".join(s["positives"]))
    if s.get("negatives"):
        lines.append("Shadow traits: " + ", ".join(s["negatives"]))
    if s.get("habitat"):
        lines.append("Habitats/images: " + ", ".join(s["habitat"]))
    return "\n".join(lines)


def describe_planet(
    planet_name: str,
    lon: Optional[float] = None,
    sun_lon: Optional[float] = None,
    asc_sign_idx: Optional[int] = None,
    is_retrograde: Optional[bool] = None,
    combustion_orb: float = 0.0,
) -> str:
    p = get_planet_info(planet_name)
    lines = []
    lines.append(f"{p['name']} ({p.get('sanskrit_name', '')})")
    if p.get("bphs_profile", {}).get("short_description"):
        lines.append(p["bphs_profile"]["short_description"])
    elif p.get("description"):
        lines.append(p["description"])

    if p.get("nature"):
        n = p["nature"]
        nature_bits = []
        for k in ("guna", "element", "varna", "gender", "temperament"):
            if n.get(k):
                nature_bits.append(f"{k}={n[k]}")
        if nature_bits:
            lines.append("Nature: " + " | ".join(nature_bits))

    if p.get("karakas"):
        lines.append("Karakas: " + ", ".join(p["karakas"]))

    # Placement-specific narrative (optional)
    if lon is not None:
        sign_idx = get_sign(lon)
        deg = get_degree_in_sign(lon)
        lines.append(f"Placement: {SIGNS_EN[sign_idx]} {deg:.2f}°")
        lines.append(f"Dignity: {planet_dignity_label(planet_name, lon)}")
        lines.append(
            f"Sign relationship (host-based): {planet_sign_relation(planet_name, lon)}"
        )

        if asc_sign_idx is not None:
            hnum = get_house_num_from_lagna(sign_idx, asc_sign_idx)
            lines.append(f"House from Lagna: {hnum} ({HOUSES[hnum]['name']})")

    # Retrograde / combust flags
    if is_retrograde is not None:
        lines.append(f"Retrograde: {is_retrograde}")
        if is_retrograde:
            prof = retrograde_effect_profile(planet_name)
            lines.append("Retrograde emphasis: " + "; ".join(prof["themes"]))

    if lon is not None and sun_lon is not None and combustion_orb > 0:
        combust = is_combust(planet_name, lon, sun_lon, combustion_orb)
        lines.append(f"Combust (orb={combustion_orb}°): {combust}")
        if combust:
            prof = combustion_effect_profile(planet_name)
            lines.append("Combust emphasis: " + "; ".join(prof["themes"]))

    return "\n".join(lines)
```

---

## 2) `houses.py` (REPLACEMENT) — BPHS bhava significations + deeper structured themes

```python
"""
houses.py
Astrological Knowledge Base - Houses (Bhāvas)

Primary Source: BPHS (Bṛhat Parāśara Horā Śāstra) — “Judgement of Bhavas”
Other systems are intentionally reserved as extension hooks.

Design goals:
- Keep your previous fields for backward compatibility
- Add deep, structured themes usable by UI + interpretation engine
"""

HOUSES = {
    1: {
        "name": "Ascendant / Lagna",
        "sanskrit_name": "Tanu Bhava",
        "aliases": ["Lagna", "Udaya", "Adya"],
        # BPHS: physique/appearance/intellect/complexion/vigour/weakness/happiness/grief/innate nature
        "significations": [
            "Physique",
            "Appearance",
            "Intellect/Brain",
            "Complexion",
            "Vigour",
            "Weakness",
            "Happiness",
            "Grief",
            "Innate Nature",
        ],
        "themes": {
            "identity": [
                "Selfhood",
                "Ego-structure",
                "Life orientation",
                "Personal direction",
            ],
            "body": [
                "Constitution",
                "Vital force",
                "Health baseline",
                "Head (Kāla-puruṣa limb logic)",
            ],
            "psychology": ["Temperament", "Instinctive reactions", "Self-confidence"],
            "life_axis": ["Beginning of all bhavas; how the whole chart 'walks'"],
        },
        "classifications": ["Kendra", "Trikona", "Dharma"],
        "karakas": ["Sun (Atma-vitality)"],
        "description": (
            "The embodied self: how life expresses through body, temperament, and orientation. "
            "Primary entry-point for reading all houses and the native’s general fortune."
        ),
        "positives": [
            "Clear identity",
            "Strong vitality",
            "Resilience",
            "Confidence",
            "Self-direction",
        ],
        "negatives": [
            "Ego rigidity",
            "Identity confusion",
            "Health instability",
            "Over-attachment to self-image",
        ],
        "strength_notes": {
            "when_strong": [
                "Stable health and presence",
                "More control over life direction",
                "Better ability to use other yogas",
            ],
            "when_afflicted": [
                "Confusion in purpose",
                "Weak vitality",
                "Distorted self-image",
                "Chart’s promises become harder to materialize",
            ],
        },
        "source_systems": ["BPHS"],
    },
    2: {
        "name": "Wealth / Family / Speech",
        "sanskrit_name": "Dhana Bhava",
        "aliases": ["Kutumba", "Vāk", "Kosha"],
        # BPHS: wealth, grains/food, family, death, enemies, metals, precious stones
        "significations": [
            "Wealth/Accumulated assets",
            "Food/Grains",
            "Family",
            "Death (Maraka axis)",
            "Enemies (secondary)",
            "Metals",
            "Precious Stones",
        ],
        "themes": {
            "resources": ["Savings", "Stored wealth", "Capacity to sustain life"],
            "speech": ["Voice", "Truth/falsehood tendency", "Harshness vs sweetness"],
            "family": ["Family line", "Early conditioning", "Values transmitted"],
            "intake": ["Food habits", "Material consumption patterns"],
        },
        "classifications": ["Panapara", "Maraka", "Artha"],
        "karakas": ["Jupiter (Dhana)", "Mercury (Vāk/learning)"],
        "description": (
            "What is gathered and stored: wealth, family continuity, and the power (and karma) of speech."
        ),
        "positives": [
            "Stable savings",
            "Nourishment",
            "Good family support",
            "Eloquent speech",
        ],
        "negatives": [
            "Greed",
            "Family disputes",
            "Speech causing harm",
            "Resource anxiety",
        ],
        "strength_notes": {
            "when_strong": [
                "Steady accumulation",
                "Speech builds respect",
                "Family stability",
            ],
            "when_afflicted": [
                "Loss through speech/choices",
                "Family tensions",
                "Instability in finances",
            ],
        },
        "source_systems": ["BPHS"],
    },
    3: {
        "name": "Courage / Siblings / Effort",
        "sanskrit_name": "Sahaja Bhava",
        "aliases": ["Vikrama", "Bhratru"],
        # BPHS: valour, servants, brothers/sisters, upadesha, journey, parent's death
        "significations": [
            "Valour/Courage",
            "Servants/assistants",
            "Siblings",
            "Upadeśa (initiatory instruction)",
            "Journey (short travel)",
            "Parent’s death (as a stated topic)",
        ],
        "themes": {
            "agency": ["Initiative", "Drive to act", "Risk appetite"],
            "skills": ["Hands/arms symbolism", "Competence through practice"],
            "communications": ["Messaging", "Writing", "Negotiation style"],
            "siblings": ["Peer karma", "Support/rivalry dynamics"],
        },
        "classifications": ["Apoklima", "Upachaya", "Kama"],
        "karakas": ["Mars (Vikrama/initiative)"],
        "description": (
            "Effort and initiative: the house where willpower meets repeated practice. "
            "Upachaya: improves through action and time."
        ),
        "positives": [
            "Bravery",
            "Skill acquisition",
            "Effective communication",
            "Healthy initiative",
        ],
        "negatives": [
            "Impulsiveness",
            "Sibling conflict",
            "Restlessness",
            "Reckless courage",
        ],
        "strength_notes": {
            "when_strong": [
                "Strong self-effort; wins through persistence",
                "Skills compound over time",
            ],
            "when_afflicted": [
                "Energy wasted in quarrels",
                "Courage collapses into fear or rashness",
            ],
        },
        "source_systems": ["BPHS"],
    },
    4: {
        "name": "Mother / Home / Happiness",
        "sanskrit_name": "Bandhu (Matru/Sukha) Bhava",
        "aliases": ["Sukha", "Matru", "Griha"],
        # BPHS: conveyances, relatives, mother, happiness, treasure, lands, buildings
        "significations": [
            "Conveyances/Vehicles",
            "Relatives",
            "Mother",
            "Happiness/Comfort",
            "Treasure",
            "Lands",
            "Buildings/Home",
        ],
        "themes": {
            "inner_stability": [
                "Emotional grounding",
                "Private peace",
                "Sense of safety",
            ],
            "home": ["Property", "Domestic environment", "Roots and homeland"],
            "mother": ["Nurture", "Care patterns", "Maternal karma"],
            "education": ["Foundational learning (as lived experience)"],
        },
        "classifications": ["Kendra", "Moksha"],
        "karakas": ["Moon (Matru/mind)", "Venus (comforts/vehicles)"],
        "description": "The inner world: home, comfort, mother, and the stability that supports outer success.",
        "positives": [
            "Domestic peace",
            "Property gains",
            "Emotional steadiness",
            "Supportive mother",
        ],
        "negatives": [
            "Domestic unrest",
            "Property disputes",
            "Emotional insecurity",
            "Strained maternal bond",
        ],
        "strength_notes": {
            "when_strong": ["Stable inner life; supports career and relationships"],
            "when_afflicted": [
                "Restlessness at home; inner turbulence leaks into life decisions"
            ],
        },
        "source_systems": ["BPHS"],
    },
    5: {
        "name": "Children / Intellect / Merit",
        "sanskrit_name": "Putra Bhava",
        "aliases": ["Buddhi", "Purva Punya"],
        # BPHS: progeny, learning, mantra, counsel
        "significations": [
            "Progeny/Children",
            "Learning/Knowledge",
            "Mantra/Spiritual intelligence",
            "Counsel/Advice",
        ],
        "themes": {
            "intellect": [
                "Creative intelligence",
                "Pattern-recognition",
                "Higher learning",
            ],
            "merit": ["Purva punya (stored merit)", "Grace that ripens later"],
            "children": ["Parenting karma", "Continuity of lineage"],
            "devotion": ["Mantra capacity", "Faith applied intelligently"],
        },
        "classifications": ["Trikona", "Dharma"],
        "karakas": ["Jupiter (Putra/gyāna)"],
        "description": "Merit + intelligence: the house of children and refined understanding (buddhi).",
        "positives": ["Intelligence", "Good progeny", "Wise counsel", "Mantra success"],
        "negatives": [
            "Poor judgment",
            "Issues with children",
            "Speculation errors",
            "Misuse of intelligence",
        ],
        "strength_notes": {
            "when_strong": ["Good learning and constructive creativity"],
            "when_afflicted": [
                "Intelligence becomes anxiety or arrogance; trouble with children/education"
            ],
        },
        "source_systems": ["BPHS"],
    },
    6: {
        "name": "Disease / Enemies / Debt",
        "sanskrit_name": "Ari Bhava",
        "aliases": ["Rina", "Roga", "Shatru"],
        # BPHS: enemies, diseases, ulcers, maternal relatives (varies), etc.
        "significations": [
            "Enemies",
            "Diseases",
            "Debts",
            "Obstacles/Conflicts",
            "Competition/Disputes",
        ],
        "themes": {
            "struggle": [
                "Conflicts that train discipline",
                "Tests that refine character",
            ],
            "service": ["Daily work", "Problem-solving labor", "Overcoming adversity"],
            "health": ["Illness patterns", "Ability to fight disease"],
            "competition": ["Rivals and the battlefield of life"],
        },
        "classifications": ["Dusthana", "Upachaya", "Artha"],
        "karakas": ["Saturn (toil/service)", "Mars (conflict)"],
        "description": "The arena of conflict: debts, disease, enemies—also where endurance is forged (Upachaya).",
        "positives": [
            "Ability to defeat enemies",
            "Work capacity",
            "Resilience",
            "Competitive success",
        ],
        "negatives": [
            "Chronic conflicts",
            "Debt traps",
            "Illness cycles",
            "Legal disputes",
        ],
        "strength_notes": {
            "when_strong": ["Wins over obstacles; better immunity and discipline"],
            "when_afflicted": [
                "Life feels like constant firefighting; health/finance stress loops"
            ],
        },
        "source_systems": ["BPHS"],
    },
    7: {
        "name": "Marriage / Partnerships",
        "sanskrit_name": "Yuvati Bhava",
        "aliases": ["Kalatra", "Jamitra"],
        # BPHS: wife, trade, genital organs etc (BPHS has more in later chapters)
        "significations": [
            "Spouse/Marriage",
            "Partnerships",
            "Trade/Commerce",
            "Public dealings",
        ],
        "themes": {
            "mirror": [
                "The 'other' as reflection of self",
                "How you negotiate and commit",
            ],
            "contracts": ["Agreements", "Business partnerships", "Social alliances"],
            "desire": ["Relational desire", "Intimacy patterns"],
        },
        "classifications": ["Kendra", "Kama", "Maraka"],
        "karakas": ["Venus (relationships/desire)"],
        "description": "The axis of relationship: marriage, business partnerships, and social contract.",
        "positives": [
            "Stable marriage",
            "Successful partnerships",
            "Diplomacy",
            "Strong public support",
        ],
        "negatives": [
            "Conflict in marriage",
            "Betrayal",
            "Unstable partnerships",
            "Public controversy",
        ],
        "strength_notes": {
            "when_strong": [
                "Alliances become power; relationships support life direction"
            ],
            "when_afflicted": [
                "Partnership becomes battlefield; commitments break down"
            ],
        },
        "source_systems": ["BPHS"],
    },
    8: {
        "name": "Longevity / Transformation",
        "sanskrit_name": "Randhra Bhava",
        "aliases": ["Ayu", "Mrityu", "Chidra"],
        "significations": [
            "Longevity",
            "Death matters",
            "Hidden things",
            "Sudden events",
            "Transformation",
        ],
        "themes": {
            "depth": ["Secrets", "Occult investigation", "Inner transformation"],
            "crisis": ["Shocks that change life direction", "Rebirth after losses"],
            "inheritance": ["Other people’s resources", "Legacies and endings"],
        },
        "classifications": ["Dusthana", "Moksha"],
        "karakas": ["Saturn (Ayu/longevity)"],
        "description": "The house of depth and change: longevity, sudden events, hidden matters, and transformation.",
        "positives": [
            "Capacity for rebirth",
            "Occult insight",
            "Survival through crises",
        ],
        "negatives": ["Accidents", "Fear", "Scandals", "Chronic troubles"],
        "strength_notes": {
            "when_strong": ["Can master crises and extract wisdom"],
            "when_afflicted": ["Life becomes unstable; repeated shocks and losses"],
        },
        "source_systems": ["BPHS"],
    },
    9: {
        "name": "Dharma / Fortune / Guru",
        "sanskrit_name": "Dharma Bhava",
        "aliases": ["Bhagya", "Guru", "Pitri"],
        "significations": [
            "Fortune/Luck",
            "Dharma/ethics",
            "Guru/Teacher",
            "Higher learning",
            "Pilgrimage/long travel",
        ],
        "themes": {
            "meaning": ["Belief system", "Ethics", "Life philosophy"],
            "grace": ["Fortune that arrives through merit", "Protection"],
            "teachers": ["Guides", "Mentors", "Transmission of knowledge"],
        },
        "classifications": ["Trikona", "Dharma"],
        "karakas": ["Jupiter (dharma/guru)", "Sun (authority/father axis)"],
        "description": "The house of dharma: higher knowledge, teachers, fortune, and the moral compass.",
        "positives": [
            "Good fortune",
            "Wise mentors",
            "Strong ethics",
            "Higher learning success",
        ],
        "negatives": [
            "Dogmatism",
            "Misguided belief",
            "Conflict with teachers",
            "Loss of faith",
        ],
        "strength_notes": {
            "when_strong": ["Life gains meaning; protection from major falls"],
            "when_afflicted": ["Misbelief; luck dries; guidance becomes confusing"],
        },
        "source_systems": ["BPHS"],
    },
    10: {
        "name": "Karma / Career / Status",
        "sanskrit_name": "Karma Bhava",
        "aliases": ["Rajya", "Vyoma"],
        "significations": [
            "Profession/Career",
            "Status/Reputation",
            "Authority",
            "Public life",
            "Actions (karma)",
        ],
        "themes": {
            "work": ["Livelihood", "Responsibility", "Achievement"],
            "authority": ["Leadership", "Government/public dealings"],
            "visibility": ["How the world recognizes you"],
        },
        "classifications": ["Kendra", "Upachaya", "Artha"],
        "karakas": ["Sun (authority)", "Saturn (karma/toil)", "Mercury (trade/skills)"],
        "description": "The zenith: public work, duty, status and measurable achievement (Upachaya).",
        "positives": [
            "Career success",
            "Recognition",
            "Leadership",
            "Legacy through work",
        ],
        "negatives": [
            "Status loss",
            "Career instability",
            "Misuse of authority",
            "Public scandal",
        ],
        "strength_notes": {
            "when_strong": ["Steady rise and authority through merit/work"],
            "when_afflicted": ["Work becomes burden; reputation suffers"],
        },
        "source_systems": ["BPHS"],
    },
    11: {
        "name": "Gains / Networks / Fulfillment",
        "sanskrit_name": "Labha Bhava",
        "aliases": ["Aya"],
        "significations": [
            "Gains/Income",
            "Friends/Networks",
            "Elder siblings",
            "Fulfillment of desires",
        ],
        "themes": {
            "results": ["Harvest of efforts", "Income streams", "Rewards"],
            "networks": ["Allies", "Communities", "Audience and reach"],
            "desires": ["Wishes and what it costs to fulfill them"],
        },
        "classifications": ["Upachaya", "Kama"],
        "karakas": ["Jupiter (labha/gains)"],
        "description": "The house of gains: fulfillment, networks, and the return on karma.",
        "positives": ["Strong income", "Helpful friends", "Wish fulfillment"],
        "negatives": ["Greed trap", "Bad company", "Unending desire", "Volatile gains"],
        "strength_notes": {
            "when_strong": ["Efforts pay; allies appear; gains stabilize"],
            "when_afflicted": ["Gains become unstable; friends become liabilities"],
        },
        "source_systems": ["BPHS"],
    },
    12: {
        "name": "Loss / Release / Moksha",
        "sanskrit_name": "Vyaya Bhava",
        "aliases": ["Moksha", "Antya"],
        "significations": [
            "Expenses/Losses",
            "Sleep",
            "Isolation/Confinement",
            "Foreign places",
            "Liberation/Moksha",
        ],
        "themes": {
            "release": [
                "Letting go",
                "Dissolution of ego attachment",
                "Moksha impulse",
            ],
            "expenditure": ["Costs, bills, unavoidable drains", "Charity"],
            "isolation": ["Retreat, ashram, hospitals, prisons", "Deep rest/sleep"],
        },
        "classifications": ["Dusthana", "Moksha"],
        "karakas": ["Saturn (loss/renunciation)", "Venus (bed pleasures)"],
        "description": "The end of the cycle: losses, sleep, foreignness, isolation, and liberation.",
        "positives": [
            "Spiritual release",
            "Charity",
            "Foreign settlement",
            "Deep rest",
        ],
        "negatives": ["Wasteful expense", "Addictions", "Insomnia", "Isolation pain"],
        "strength_notes": {
            "when_strong": ["Healthy release: charity/retreat yields wisdom"],
            "when_afflicted": ["Loss without meaning: waste, escapism, mental strain"],
        },
        "source_systems": ["BPHS"],
    },
}
```

---

## 3) `signs.py` (REPLACEMENT) — BPHS rashi structure + “very descriptive” traits

```python
"""
signs.py
Zodiac Signs Knowledge Base (Rāśi)

Primary Source: BPHS Ch.4 “Zodiacal Rasis Described”
BPHS gives: classification (movable/fixed/dual), male/female, benefic/malefic sequence,
temperaments (bilious/windy/mixed/phlegmatic), body-limb mapping, strength (day/night),
habitats, varna hints, and descriptive imagery.
"""

ZODIAC_SIGNS = {
    0: {
        "name": "Aries",
        "sanskrit_name": "Mesha",
        "ruler": "Mars",
        "element": "Fire",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "rising_type": "Prishthodaya (rises with back)",
        "varna": "Kshatriya (royal association)",
        "guna": "Rajas (activity-dominant)",
        "temperament": "Bilious (Pitta tendency)",
        "body_part": "Head (Kāla-puruṣa limb mapping)",
        "strength": "Strong at night",
        "direction": "East",
        "habitat": ["Hills", "Wandering/mountain imagery"],
        "bphs_description": (
            "Blood-red complexion; prominent physique; quadruped; strong at night; denotes courage; "
            "resides in the East; related to kings; wanders in hills; rajo-guṇa dominant; rises with back."
        ),
        "positives": [
            "Initiative",
            "Courage",
            "Direct action",
            "Pioneering drive",
            "Leadership through boldness",
        ],
        "negatives": [
            "Impulsiveness",
            "Reactivity",
            "Impatience",
            "Aggressive speech/action",
            "Ego battles",
        ],
        "source_systems": ["BPHS"],
    },
    1: {
        "name": "Taurus",
        "sanskrit_name": "Vrishabha",
        "ruler": "Venus",
        "element": "Earth",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "rising_type": "Prishthodaya (rises with back)",
        "varna": "Vaishya (businessmen imagery)",
        "guna": "Rajas (steadily acquisitive)",
        "temperament": "Windy (Vata tendency)",
        "body_part": "Face",
        "strength": "Strong at night",
        "direction": "South",
        "habitat": ["Villages", "Agricultural/business imagery"],
        "bphs_description": (
            "White complexion; ruled by Venus; long; quadruped; strong at night; resides in the South; "
            "represents villages and businessmen; earthy; rises with back."
        ),
        "positives": [
            "Stability",
            "Endurance",
            "Practical building",
            "Loyalty",
            "Material mastery with patience",
        ],
        "negatives": [
            "Stubbornness",
            "Possessiveness",
            "Inertia",
            "Over-attachment",
            "Resistance to change",
        ],
        "source_systems": ["BPHS"],
    },
    2: {
        "name": "Gemini",
        "sanskrit_name": "Mithuna",
        "ruler": "Mercury",
        "element": "Air",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Human/biped imagery",
        "guna": "Mixed (quick adaptability)",
        "temperament": "Mixed",
        "body_part": "Arms",
        "strength": "Strong at night",
        "direction": "West",
        "habitat": ["Villages", "Social/playful settings"],
        "bphs_description": (
            "Rises with head; represents male and female holding mace and lute; lives in West; airy; biped; "
            "strong at night; lives in villages; windy temperament; even body with green hue; ruled by Mercury."
        ),
        "positives": [
            "Learning speed",
            "Communication",
            "Adaptability",
            "Humor",
            "Versatile intelligence",
        ],
        "negatives": [
            "Restlessness",
            "Scattered focus",
            "Superficiality",
            "Indecision",
            "Overtalking",
        ],
        "source_systems": ["BPHS"],
    },
    3: {
        "name": "Cancer",
        "sanskrit_name": "Karkata",
        "ruler": "Moon",
        "element": "Water",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "rising_type": "Prishthodaya (rises with back)",
        "varna": "Brahmin imagery",
        "guna": "Sattva (gods-like disposition)",
        "temperament": "Phlegmatic",
        "body_part": "Heart",
        "strength": "Strong at night",
        "direction": "North",
        "habitat": ["Forests", "Water-linked symbolism"],
        "bphs_description": (
            "Pale-red; resorts to forests; represents Brahmins; strong at night; many feet; bulky body; "
            "sattvic; watery; rises with back; ruled by Moon."
        ),
        "positives": [
            "Nurturing",
            "Emotional intelligence",
            "Protectiveness",
            "Memory",
            "Caregiving strength",
        ],
        "negatives": [
            "Mood swings",
            "Clinging",
            "Fearfulness",
            "Over-sensitivity",
            "Emotional manipulation",
        ],
        "source_systems": ["BPHS"],
    },
    4: {
        "name": "Leo",
        "sanskrit_name": "Simha",
        "ruler": "Sun",
        "element": "Fire",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Royal (explicit)",
        "guna": "Sattva",
        "temperament": "Bilious (per sign grouping)",
        "body_part": "Stomach",
        "strength": "Strong during daytime",
        "direction": "East",
        "habitat": ["Forests", "Regal/kingly imagery"],
        "bphs_description": (
            "Ruled by Sun; sattvic; quadruped; royal sign; resorts to forests; rises with head; "
            "large white body; resides in East; strong by day."
        ),
        "positives": [
            "Authority",
            "Generosity",
            "Confidence",
            "Leadership",
            "Creative pride",
        ],
        "negatives": [
            "Arrogance",
            "Domination",
            "Pride injuries",
            "Stubborn ego",
            "Need for applause",
        ],
        "source_systems": ["BPHS"],
    },
    5: {
        "name": "Virgo",
        "sanskrit_name": "Kanya",
        "ruler": "Mercury",
        "element": "Earth",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Business community imagery",
        "guna": "Tamas (demonic disposition note in text)",
        "temperament": "Windy",
        "body_part": "Hip",
        "strength": "Strong during daytime",
        "direction": "South",
        "habitat": ["Hills", "Grains and fire in hands imagery"],
        "bphs_description": (
            "Hill-resorter; strong by day; rises with head; medium build; biped; resides in South; "
            "grains and fire in hands; business community; variegated; virgin; tamasic; ruled by Mercury."
        ),
        "positives": [
            "Analysis",
            "Skillfulness",
            "Service ethic",
            "Precision",
            "Practical intelligence",
        ],
        "negatives": [
            "Over-criticism",
            "Anxiety",
            "Perfectionism",
            "Nitpicking",
            "Nervous overwork",
        ],
        "source_systems": ["BPHS"],
    },
    6: {
        "name": "Libra",
        "sanskrit_name": "Tula",
        "ruler": "Venus",
        "element": "Air",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Sudra (explicit)",
        "guna": "Rajas",
        "temperament": "Mixed",
        "body_part": "Space below navel",
        "strength": "Strong during daytime",
        "direction": "West",
        "habitat": ["Land-resorter"],
        "bphs_description": (
            "Shirshodaya; strong by day; black complexion; rajo-guṇa dominant; west direction; "
            "land-resorter; mischievous/destructive; represents Sudras; medium build; biped; ruled by Venus."
        ),
        "positives": [
            "Diplomacy",
            "Harmony-making",
            "Aesthetics",
            "Justice sense",
            "Social intelligence",
        ],
        "negatives": [
            "Indecision",
            "People-pleasing",
            "Avoids conflict",
            "Surface charm over depth",
            "Dependency",
        ],
        "source_systems": ["BPHS"],
    },
    7: {
        "name": "Scorpio",
        "sanskrit_name": "Vrischika",
        "ruler": "Mars",
        "element": "Water",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "rising_type": "Shirshodaya (implied in BPHS style)",
        "varna": "Brahmin (explicit)",
        "guna": "Tamas/Intensity (sharp/passionate note)",
        "temperament": "Phlegmatic",
        "body_part": "Privities",
        "strength": "Strong during daytime",
        "direction": "North",
        "habitat": ["Holes", "Water and land", "Hidden places"],
        "bphs_description": (
            "Slender physique; centipede sign; denotes Brahmins; resides in holes; north direction; "
            "strong by day; reddish-brown; resorts to water and land; hairy physique; very sharp/passionate; ruled by Mars."
        ),
        "positives": [
            "Depth",
            "Transformative power",
            "Investigative mind",
            "Resilience",
            "Loyal intensity",
        ],
        "negatives": [
            "Jealousy",
            "Secrecy",
            "Vindictiveness",
            "Obsession",
            "Destructive impulses",
        ],
        "source_systems": ["BPHS"],
    },
    8: {
        "name": "Sagittarius",
        "sanskrit_name": "Dhanu",
        "ruler": "Jupiter",
        "element": "Fire",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Royal sign (explicit)",
        "guna": "Sattva",
        "temperament": "Bilious",
        "body_part": "Thighs",
        "strength": "Strong at night",
        "direction": "East",
        "habitat": ["Land-resorter", "Splendour imagery"],
        "bphs_description": (
            "Rises with head; ruled by Jupiter; sattvic; tawny hue; strong at night; fiery; royal sign; "
            "first half biped, second half quadruped; even build; adores an arch; resides in East; land-resorter; splendourous."
        ),
        "positives": [
            "Dharma focus",
            "Optimism",
            "Teaching impulse",
            "Big-picture wisdom",
            "Adventure",
        ],
        "negatives": [
            "Dogmatism",
            "Tactlessness",
            "Overconfidence",
            "Restlessness",
            "Moral superiority",
        ],
        "source_systems": ["BPHS"],
    },
    9: {
        "name": "Capricorn",
        "sanskrit_name": "Makara",
        "ruler": "Saturn",
        "element": "Earth",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "rising_type": "Prishthodaya (rises with back)",
        "varna": "Work/structure imagery",
        "guna": "Tamas",
        "temperament": "Windy",
        "body_part": "Knees",
        "strength": "Strong at night",
        "direction": "South",
        "habitat": ["Forests and lands", "Water motion (second half footless)"],
        "bphs_description": (
            "Ruled by Saturn; tamasic; earthy; southern direction; strong at night; rises with back; large body; "
            "variegated complexion; resorts to forests and lands; first half quadruped, second half footless moving in water."
        ),
        "positives": [
            "Discipline",
            "Ambition",
            "Endurance",
            "Structure-building",
            "Long-term planning",
        ],
        "negatives": [
            "Pessimism",
            "Rigidity",
            "Coldness",
            "Overwork",
            "Status anxiety",
        ],
        "source_systems": ["BPHS"],
    },
    10: {
        "name": "Aquarius",
        "sanskrit_name": "Kumbha",
        "ruler": "Saturn",
        "element": "Air",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "rising_type": "Shirshodaya (rises with head)",
        "varna": "Sudra (explicit)",
        "guna": "Tamas",
        "temperament": "Mixed",
        "body_part": "Ankles",
        "strength": "Very strong in daytime",
        "direction": "West",
        "habitat": ["Deep water", "Pot-bearing man imagery"],
        "bphs_description": (
            "Man holding a pot; deep-brown complexion; medium build; biped; very strong by day; resorts to deep water; "
            "airy; rises with head; tamasic; rules Sudras; rules West; ruled by Saturn."
        ),
        "positives": [
            "Systems thinking",
            "Innovation",
            "Detachment for objectivity",
            "Social reform impulse",
            "Scientific temperament",
        ],
        "negatives": [
            "Aloofness",
            "Rebelliousness",
            "Emotional distance",
            "Stubborn ideology",
            "Unpredictable breaks",
        ],
        "source_systems": ["BPHS"],
    },
    11: {
        "name": "Pisces",
        "sanskrit_name": "Meena",
        "ruler": "Jupiter",
        "element": "Water",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "rising_type": "Ubhayodaya (rises with head and back)",
        "varna": "Spiritual/watery imagery",
        "guna": "Sattva",
        "temperament": "Phlegmatic",
        "body_part": "Feet",
        "strength": "Strong at night",
        "direction": "North",
        "habitat": ["Water-resorter"],
        "bphs_description": (
            "Pair of fish; strong at night; watery; sattva dominant; denotes resoluteness; water-resorter; "
            "footless; medium build; rules North; rises with head and back; ruled by Jupiter."
        ),
        "positives": [
            "Compassion",
            "Spiritual depth",
            "Imagination",
            "Healing presence",
            "Faith",
        ],
        "negatives": [
            "Escapism",
            "Vagueness",
            "Over-idealization",
            "Boundary weakness",
            "Gullibility",
        ],
        "source_systems": ["BPHS"],
    },
}
```

---

## 4) `planets.py` (REPLACEMENT) — BPHS graha profiles + configurable retro/combust + upagrahas

```python
"""
planets.py
Astrological Knowledge Base - Grahas + Upagrahas

Primary Source intent:
- BPHS: graha names, benefic/malefic rule (waxing/waning Moon nuance), and core dispositions. :contentReference[oaicite:7]{index=7}
- BPHS: digbala placements + moolatrikona ranges + friendship algorithm. :contentReference[oaicite:8]{index=8}
- BPHS: Kaal-vela own-rāśi notes for Gulika/Yamaghantaka/Arthaprahara/Mrityu. :contentReference[oaicite:9]{index=9}
- BPHS: Avasthā-based result patterns exist (example shown for Venus). :contentReference[oaicite:10]{index=10}

Other systems (Jaimini/Garga/Nādi) are extension hooks — do not populate unless you load verified primary text.
"""

# -----------------------------------------------------------------------------
# 9 GRAHAS
# -----------------------------------------------------------------------------

PLANETS = {
    "Sun": {
        "name": "Sun",
        "sanskrit_name": "Surya",
        "synonyms": ["Aditya", "Ravi", "Arka", "Bhanu"],
        "nature": {
            "guna": "Sattva (illumination, clarity)",
            "element": "Fire",
            "varna": "Kshatriya (royal)",
            "gender": "Male",
            "temperament": "Bilious/heat",
        },
        "bphs_profile": {
            "short_description": "Center of authority, vitality, and visibility; the 'king' principle."
        },
        "karakas": [
            "Authority",
            "Government/kingliness",
            "Vitality",
            "Fame",
            "Willpower",
            "Soul-focus",
        ],
        "dignity": {
            "digbala_house": 10,  # BPHS: Sun gains directional strength in 10th :contentReference[oaicite:11]{index=11}
            "moolatrikona": {
                "sign": "Leo",
                "range_deg": [0, 20],
            },  # BPHS :contentReference[oaicite:12]{index=12}
            "own_signs": ["Leo"],
            "notes": [
                "Exaltation/debilitation points are handled in utils.py constants."
            ],
        },
        "relationships": {
            "source_method": "BPHS natural friendship algorithm (based on moolatrikona adjacency).",
            "notes": [
                "Prefer computing via utils rather than hard-coding (to avoid mismatch)."
            ],
        },
        "condition_modifiers": {
            "retrograde": "N/A (Sun is not retrograde).",
            "combust": "Sun combusts others; if Sun is heavily afflicted, authority/vitality becomes unstable.",
        },
    },
    "Moon": {
        "name": "Moon",
        "sanskrit_name": "Chandra",
        "synonyms": ["Soma", "Indu"],
        "nature": {
            "guna": "Sattva (reflective mind)",
            "element": "Water",
            "varna": "Vaishya (social/commerce imagery)",
            "gender": "Female",
            "temperament": "Phlegmatic; waxing/waning strength nuance",
        },
        "bphs_profile": {
            "short_description": "Mind, receptivity, and fluctuation; nourishment and public-facing feeling life."
        },
        "karakas": ["Mind", "Mother", "Emotions", "Nourishment", "Public response"],
        "dignity": {
            "digbala_house": 4,  # BPHS: Moon gets digbala in 4th :contentReference[oaicite:13]{index=13}
            "moolatrikona": {
                "sign": "Taurus",
                "range_deg": [3, 30],
            },  # BPHS :contentReference[oaicite:14]{index=14}
            "own_signs": ["Cancer"],
        },
        "condition_modifiers": {
            "retrograde": "N/A (Moon not retrograde).",
            "combust": "Near Sun, mind/feelings become overpowered; external comfort reduces, inner sensitivity rises.",
        },
    },
    "Mars": {
        "name": "Mars",
        "sanskrit_name": "Mangala",
        "synonyms": ["Kuja", "Angaraka"],
        "nature": {
            "guna": "Tamas-Rajas (force/action)",
            "element": "Fire",
            "varna": "Kshatriya",
            "gender": "Male",
            "temperament": "Bilious/heat",
        },
        "bphs_profile": {
            "short_description": "Force, courage, severing, and conquest; the weapon principle."
        },
        "karakas": ["Courage", "Force", "Conflict", "Severing action", "Initiative"],
        "dignity": {
            "digbala_house": 10,  # BPHS: Mars digbala in 10th :contentReference[oaicite:15]{index=15}
            "moolatrikona": {
                "sign": "Aries",
                "range_deg": [0, 12],
            },  # BPHS :contentReference[oaicite:16]{index=16}
            "own_signs": ["Aries", "Scorpio"],
        },
        "retrograde_profile": {
            "themes": [
                "Action becomes self-directed: revisiting conflicts, refining courage",
                "High force output; can either master technique or re-open battles",
            ],
            "risks": [
                "Explosive anger",
                "Revenge looping",
                "Body heat/inflammation patterns",
            ],
        },
    },
    "Mercury": {
        "name": "Mercury",
        "sanskrit_name": "Budha",
        "synonyms": ["Saumya"],
        "nature": {
            "guna": "Rajas (adaptable intelligence)",
            "element": "Earth/Air (practical + communicative blend)",
            "varna": "Vaishya (skill/commerce)",
            "gender": "Neutral",
            "temperament": "Mixed; takes color from association",
        },
        "bphs_profile": {
            "short_description": "Intellect, language, calculation, and trade; the connector principle."
        },
        "karakas": [
            "Intellect",
            "Speech",
            "Learning",
            "Trade",
            "Writing",
            "Computation",
        ],
        "dignity": {
            "digbala_house": 1,  # BPHS: Mercury digbala in 1st :contentReference[oaicite:17]{index=17}
            "moolatrikona": {
                "sign": "Virgo",
                "range_deg": [16, 20],
            },  # BPHS :contentReference[oaicite:18]{index=18}
            "own_signs": ["Gemini", "Virgo"],
        },
        "retrograde_profile": {
            "themes": [
                "Re-thinking and re-framing decisions",
                "Sharper pattern-detection; more revision cycles",
                "Communication becomes recursive (review, edit, re-negotiate)",
            ],
            "risks": [
                "Over-analysis paralysis",
                "Communication misunderstandings if dignity/support is low",
            ],
        },
        "combust_profile": {
            "themes": [
                "Intelligence goes inward: private strategizing, hidden calculations",
                "Speech becomes careful or constrained; genius may be unrecognized publicly",
            ],
            "risks": [
                "Nervous strain",
                "Overheated mind",
                "Reduced public credit for ideas",
            ],
        },
    },
    "Jupiter": {
        "name": "Jupiter",
        "sanskrit_name": "Guru",
        "synonyms": ["Brihaspati"],
        "nature": {
            "guna": "Sattva (wisdom)",
            "element": "Ether (expansion)",
            "varna": "Brahmin (teacher/priest)",
            "gender": "Male",
            "temperament": "Phlegmatic/steady",
        },
        "bphs_profile": {
            "short_description": "Wisdom, counsel, dharma, and expansion; the teacher principle."
        },
        "karakas": ["Wisdom", "Dharma", "Teaching", "Counsel", "Grace/fortune"],
        "dignity": {
            "digbala_house": 1,  # BPHS: Jupiter digbala in 1st :contentReference[oaicite:19]{index=19}
            "moolatrikona": {
                "sign": "Sagittarius",
                "range_deg": [0, 10],
            },  # BPHS :contentReference[oaicite:20]{index=20}
            "own_signs": ["Sagittarius", "Pisces"],
        },
    },
    "Venus": {
        "name": "Venus",
        "sanskrit_name": "Shukra",
        "synonyms": ["Bhargava", "Kavi"],
        "nature": {
            "guna": "Rajas (desire/arts)",
            "element": "Water",
            "varna": "Brahmin (refined arts)",
            "gender": "Female",
            "temperament": "Phlegmatic/pleasure-seeking tendency",
        },
        "bphs_profile": {
            "short_description": "Desire, harmony, beauty, and relationship glue; the enjoyment/union principle."
        },
        "karakas": ["Love", "Harmony", "Arts/beauty", "Union", "Pleasures"],
        "dignity": {
            "digbala_house": 4,  # BPHS: Venus digbala in 4th :contentReference[oaicite:21]{index=21}
            "moolatrikona": {
                "sign": "Libra",
                "range_deg": [0, 15],
            },  # BPHS :contentReference[oaicite:22]{index=22}
            "own_signs": ["Taurus", "Libra"],
        },
        # BPHS explicitly demonstrates avastha-based outcome patterns for Venus :contentReference[oaicite:23]{index=23}
        "bphs_avastha_hint": {
            "note": "BPHS gives detailed avastha result changes; you can map them into your UI as condition layers."
        },
    },
    "Saturn": {
        "name": "Saturn",
        "sanskrit_name": "Shani",
        "synonyms": ["Manda", "Sauri"],
        "nature": {
            "guna": "Tamas (inertia/discipline)",
            "element": "Air",
            "varna": "Shudra (labor)",
            "gender": "Neutral",
            "temperament": "Windy/cold-dry",
        },
        "bphs_profile": {
            "short_description": "Discipline, delay, endurance, and karmic weight; the time/pressure principle."
        },
        "karakas": [
            "Labor",
            "Discipline",
            "Delay",
            "Endurance",
            "Sorrow (as purifier)",
        ],
        "dignity": {
            "digbala_house": 7,  # BPHS: Saturn digbala in 7th :contentReference[oaicite:24]{index=24}
            "moolatrikona": {
                "sign": "Aquarius",
                "range_deg": [0, 20],
            },  # BPHS :contentReference[oaicite:25]{index=25}
            "own_signs": ["Capricorn", "Aquarius"],
        },
    },
    "Rahu": {
        "name": "Rahu",
        "sanskrit_name": "Rahu",
        "synonyms": ["Swarbhanu"],
        # BPHS: Rahu is malefic (shadow graha) :contentReference[oaicite:26]{index=26}
        "nature": {
            "guna": "Tamas (obscuration/obsession)",
            "element": "Air/Shadow",
            "varna": "Outcaste (shadow principle)",
            "gender": "Variable (traditions differ)",
            "temperament": "Windy/erratic",
        },
        "bphs_profile": {
            "short_description": "Obsession, foreignness, disruption, eclipsing impulses; shadow appetite."
        },
        "karakas": [
            "Obsession",
            "Foreignness",
            "Irregular events",
            "Eclipsing/confusion",
        ],
        "dignity": {"digbala_house": None, "moolatrikona": None, "own_signs": []},
        "condition_modifiers": {"retrograde": "Naturally retrograde (node)."},
    },
    "Ketu": {
        "name": "Ketu",
        "sanskrit_name": "Ketu",
        "synonyms": ["Shikhi"],
        # BPHS: Ketu is malefic (shadow graha) :contentReference[oaicite:27]{index=27}
        "nature": {
            "guna": "Tamas leading to detachment",
            "element": "Fire/Shadow",
            "varna": "Outcaste (shadow principle)",
            "gender": "Neutral/variable",
            "temperament": "Sharp/detaching",
        },
        "bphs_profile": {
            "short_description": "Detachment, severing, inner penetration; the 'cutting off' shadow."
        },
        "karakas": [
            "Detachment",
            "Severing",
            "Inner insight",
            "Spiritual dis-identification",
        ],
        "dignity": {"digbala_house": None, "moolatrikona": None, "own_signs": []},
        "condition_modifiers": {"retrograde": "Naturally retrograde (node)."},
    },
}

# -----------------------------------------------------------------------------
# UPAGRAHAS / KAAL-VELAS (BPHS mentions nomenclature + certain own-rāśi notes)
# -----------------------------------------------------------------------------

UPAGRAHAS = {
    # Sons / Kaal-velas (named in BPHS tradition; own-rāśi notes appear in BPHS stream) :contentReference[oaicite:28]{index=28}
    "Kaala": {
        "name": "Kaala",
        "group": "Kaal-vela",
        "parent": "Sun",
        "nature": "Malefic time-force",
        "bphs_notes": [
            "Counted among Kaal-velas; special handling varies by rule-set."
        ],
    },
    "Mrityu": {
        "name": "Mrityu",
        "group": "Kaal-vela",
        "parent": "Mars",
        "nature": "Malefic death-tone",
        "bphs_notes": [
            "Own-rāśi note: Vrischika (Scorpio) appears in BPHS stream."
        ],  # :contentReference[oaicite:29]{index=29}
    },
    "Arthaprahara": {
        "name": "Arthaprahara",
        "group": "Kaal-vela",
        "parent": "Mercury",
        "nature": "Loss/obstruction in wealth themes",
        "bphs_notes": [
            "Own-rāśi note: Mithuna (Gemini) appears in BPHS stream."
        ],  # :contentReference[oaicite:30]{index=30}
    },
    "Yamaghantaka": {
        "name": "Yamaghantaka",
        "group": "Kaal-vela",
        "parent": "Jupiter",
        "nature": "Mixed; can protect when supported",
        "bphs_notes": [
            "Own-rāśi note: Dhanu (Sagittarius) appears in BPHS stream."
        ],  # :contentReference[oaicite:31]{index=31}
    },
    "Gulika": {
        "name": "Gulika",
        "group": "Kaal-vela",
        "parent": "Saturn",
        "nature": "Strong malefic indicator",
        "bphs_notes": [
            "Own-rāśi note: Kumbha (Aquarius) appears in BPHS stream."
        ],  # :contentReference[oaicite:32]{index=32}
    },
    # Dhooma-etc group (often computed points; keep formulas as strings for your engine)
    "Dhuma": {
        "name": "Dhuma",
        "group": "Upagraha (computed)",
        "nature": "Fiery malefic haze",
        "formula": "Sun_lon + 133°20'",
        "notes": ["Keep as computed point; interpretation should be rule-set driven."],
    },
    "Vyatipata": {
        "name": "Vyatipata",
        "group": "Upagraha (computed)",
        "nature": "Sudden reversals",
        "formula": "360° - Dhuma",
    },
    "Parivesha": {
        "name": "Parivesha",
        "group": "Upagraha (computed)",
        "nature": "Halo/encirclement themes",
        "formula": "Vyatipata + 180°",
    },
    "Indrachapa": {
        "name": "Indrachapa",
        "group": "Upagraha (computed)",
        "nature": "Rainbow/arc themes",
        "formula": "360° - Parivesha",
    },
    "Upaketu": {
        "name": "Upaketu",
        "group": "Upagraha (computed)",
        "nature": "Comet/banner themes",
        "formula": "Indrachapa + 16°40'",
    },
    # Optional placeholder if you differentiate Mandi vs Gulika
    "Mandi": {
        "name": "Mandi",
        "group": "Upagraha (often paired with Gulika)",
        "nature": "Severe obstruction marker",
        "notes": [
            "If your system treats Mandi != Gulika, compute separately; else alias to Gulika."
        ],
    },
}
```

---

### What you get immediately from this upgrade

* **Structured, UI-friendly sign/house/planet data** that stays compatible with your current dict style.
* **Narrative helpers**: `describe_house()`, `describe_sign()`, `describe_planet()` you can show in UI.
* **Engine hooks**: dignity, host-sign relationship, house-from-lagna, combustion/retrograde profiles (combust orb configurable).
* **BPHS-grounded**: benefic/malefic rule baseline ([Internet Archive][1]), rashi classification/temperaments ([Internet Archive][1]), rashi descriptions ([Internet Archive][1]), bhava significations ([Internet Archive][1]), digbala + moolatrikona + friendship method ([Internet Archive][1]), kaal-vela own-sign notes ([Internet Archive][1]), avastha layering concept ([Internet Archive][1]).

---

If you want, next message I can generate a **single `knowledge_export.json` builder** (from these dicts) + a **FastAPI endpoint** like `/kb/house/1`, `/kb/sign/10`, `/kb/planet/Mercury?lon=...&retro=1&sun_lon=...` (no extra research needed).

[1]: https://archive.org/stream/ParasharaHoraSastra/BrihatParasharaHoraSastraVedicAstrologyEbook_djvu.txt "Full text of \"Parashara Hora Sastra\""
