"""Panditji flow helpers for the supplement unified classifier.

Buckets, default and dropped caller values, the Arsha-first default variant
selection, auto-filled facts, and the genuine-question list follow
``docs/internal/Muhurta_Panditji_Flow.md`` in nirnay. The text classifier
itself is unchanged: callers that want the pinned default must pass
``panditji_cfg()``.
"""

from __future__ import annotations

import datetime
import functools
import json
from pathlib import Path

from astronomy import jme_compat as jme

from . import rule_classifier as rc
from .sky import Sky, asc_navamsha, karana_num, nak_of, sign_of
from .windows import NAK, SIGNS, facts_at

DATA = Path(__file__).resolve().parent / "data"
BUCKETS_PATH = DATA / "panditji_field_buckets.json"

# Approximate latitudes used for the Ganga / Godavari / Bhagirathi band rules.
# The band is decided from the event coordinates, never asked.
GODAVARI_LAT = 17.0
GANGA_LAT = 25.3  # mid-Ganga (Varanasi)
BHAGIRATHI_LAT = 27.5

# Rough boxes for region.name (south, west, east, north-west, Punjab rivers).
_REGION_BOXES = (
    # (name, lat_lo, lat_hi, lon_lo, lon_hi)
    ("kalinga", 17.5, 22.5, 81.5, 87.5),
    ("gauda", 22.5, 27.2, 86.0, 89.8),
    ("magadha", 23.5, 27.0, 83.5, 86.5),
    ("gujarat", 20.0, 24.8, 68.0, 74.5),
    ("konkana", 14.0, 20.5, 72.5, 74.7),
    ("sindhu", 23.5, 28.5, 66.5, 71.5),
    ("vipasha_iravati_shutudri_tripushkara", 29.0, 33.5, 73.5, 78.5),
)

# Later rites for which "upanayana already done" is the safe default.
_LATER_SAMSKARA = frozenset({"vedarambha", "vidyarambha", "keshanta", "samavartana"})

# Activities whose opened rite already implies a trade side.
_TRADE_BUY = frozenset(
    {"gold_jewellery_purchase", "property_purchase", "vehicle_purchase"}
)

# work-rank keyword tables (lowest number = earlier / preferred)
_RANK1 = (
    "grhyasutra",
    "grhya sutra",
    "grhyasesasutra",
    "dharmasutra",
    "srauta",
    "brahmana",
    "upanisad",
    "atharvaveda parisista",
    "kausika",
)
_RANK2 = ("smrti", "smriti", "mahabharata")
_RANK3 = (
    "varahamihira",
    "brhat samhita",
    "brhadyatra",
    "yogayatra",
    "tikanikayatra",
    "vivahapatala",
    "purana",
    "agama",
    "narada samhita",
    "vasishtha samhita",
    "naradasamhita",
)
_RANK4 = (
    "muhurta chintamani",
    "nirnayasindhu",
    "dharmasindhu",
    "kaustubha",
    "muhurta ganapati",
    "muhurta martanda",
    "muhurta prakasha",
    "kalaprakasika",
    "jyotirnibandha",
    "vidyamadhaviya",
    "shighrabodha",
    "viramitrodaya",
    "chaturvarga",
    "vishvakarma",
)
_RANK5_EARLY = (
    "brahmakarmasamuccaya",
    "samskara ratnamala",
    "samskararatnamala",
)

# ---------------------------------------------------------------------------
# Load
# ---------------------------------------------------------------------------

_BUCKETS = None


def buckets() -> dict:
    global _BUCKETS
    if _BUCKETS is None:
        _BUCKETS = json.loads(BUCKETS_PATH.read_text(encoding="utf-8"))
    return _BUCKETS


def field_bucket(name: str) -> str:
    return buckets()["fields"][name]["bucket"]


def questions_for(activity: str) -> list[str]:
    """Extra life-fact questions (not including the Whose-event? person picker)."""
    for row in buckets()["activities"]:
        if row["id"] == activity:
            return list(row["questions"])
    raise KeyError(activity)


def people_for(activity: str) -> list[dict]:
    """Person slots for Whose event? Empty if the activity needs no chart."""
    for row in buckets()["activities"]:
        if row["id"] == activity:
            return [dict(p) for p in (row.get("people") or ())]
    raise KeyError(activity)


def activity_fields(activity: str) -> list[str]:
    block = rc.U["activity_fields"][activity]
    return list(block.get("core") or []) + list(block.get("extended") or [])


# ---------------------------------------------------------------------------
# Work rank and default variant selection
# ---------------------------------------------------------------------------


def work_rank(name: str | None) -> int:
    """1 Vedic/sutra, 2 smriti, 3 early jyotisha/purana, 4 medieval nibandha, 5 later."""
    n = (name or "").lower()
    if any(k in n for k in _RANK5_EARLY):
        return 5
    if any(k in n for k in _RANK1):
        return 1
    if any(k in n for k in _RANK2):
        return 2
    if any(k in n for k in _RANK3):
        return 3
    if any(k in n for k in _RANK4):
        return 4
    if "samhita" in n:
        return 3
    return 5


@functools.cache
def _clause_index() -> dict[str, dict]:
    # Built once: the rule data is loaded once and never changed.
    idx = {}
    for act in rc.U["activities"].values():
        for cl in act["clauses"]:
            idx[cl["id"]] = cl
            rec = cl.get("record")
            if rec and rec not in idx:
                idx[rec] = cl
            var = cl.get("variant") or {}
            if var.get("group") and var.get("option"):
                idx.setdefault(f"{var['group']}::{var['option']}", cl)
    return idx


def _option_works(group: dict, option: dict, idx: dict) -> list[str]:
    works = []
    for cid in option.get("member_clause_ids") or ():
        cl = idx.get(cid) or idx.get(f"{group['id']}::{option['id']}")
        if cl and cl.get("work"):
            works.append(cl["work"])
    if not works:
        # clauses tagged with this group/option
        cl = idx.get(f"{group['id']}::{option['id']}")
        if cl and cl.get("work"):
            works.append(cl["work"])
    return works


def _unconditional_star_exemption(option: dict, idx: dict) -> bool:
    """True when the option is only an unconditional all-families exemption.

    'Some say marriage may be at any time' (sarvakalam eke) is an
    alternative view. It is available in Advanced; it is not the default.
    """
    members = option.get("member_clause_ids") or ()
    if not members:
        return False
    for cid in members:
        cl = idx.get(cid)
        if cl is None:
            return False
        fams = set(cl.get("fams") or cl.get("families") or ())
        if cl.get("effect") != "E" or "*" not in fams or cl.get("when"):
            return False
    return True


def default_variant_selection(artifact: dict | None = None) -> dict[str, str]:
    """Pin one option per variant group: Arsha / sage-attributed first.

    Late-only overlays (best work rank 4 or 5) lose to an implicit
    ``NOT_ADOPTED`` / silence option, so a later digest is not switched on
    by default. An unconditional all-families exemption ('some say any
    time') also loses to silence. Ties prefer a non-implicit option, then
    the first option in the artifact.
    """
    art = artifact or rc.U
    idx = _clause_index()
    out: dict[str, str] = {}
    for g in art["groups"]:
        scored = []
        for i, opt in enumerate(g["options"]):
            works = _option_works(g, opt, idx)
            implicit = bool(opt.get("implicit")) or not (
                opt.get("member_clause_ids") or works
            )
            if works:
                rank = min(work_rank(w) for w in works)
            else:
                rank = 6  # silence / not adopted
            if _unconditional_star_exemption(opt, idx):
                rank = 7  # eke / any-time blanket; not the default
            scored.append((opt["id"], rank, implicit, i, works))
        # If the only explicit options are late (rank >= 4) and a silence
        # option exists, prefer silence so a late overlay is not the default.
        has_silence = any(s[1] == 6 for s in scored)
        early = [s for s in scored if s[1] <= 3]
        late_only = [s for s in scored if 4 <= s[1] <= 5]
        if has_silence and late_only and not early:
            ranked = [s for s in scored if s[1] == 6]
        else:
            best = min(s[1] for s in scored)
            ranked = [s for s in scored if s[1] == best]
        # prefer non-implicit, then first in the artifact
        ranked.sort(key=lambda s: (s[2], s[3]))
        out[g["id"]] = ranked[0][0]
    return out


def panditji_cfg(**overrides) -> dict:
    """Default RULES config with the Arsha-first variant selection pinned."""
    from .vivah_cancellations import DEFAULT_CANCELLATION_OPTIONS

    cfg = rc.default_cfg() if hasattr(rc, "default_cfg") else dict(rc.DEFAULT_CFG)
    cfg = dict(cfg)
    cfg["variant_selection"] = dict(
        overrides.pop("variant_selection", None) or default_variant_selection()
    )
    cfg.setdefault("year_basis", "birth")
    cfg.setdefault("reading", "A")
    cfg.setdefault("cancellations_on", True)
    canc_opts = dict(DEFAULT_CANCELLATION_OPTIONS)
    if isinstance(overrides.get("cancellations"), dict):
        canc_opts.update(overrides.pop("cancellations"))
    cfg["cancellations"] = canc_opts
    cfg.update(overrides)
    return cfg


# ---------------------------------------------------------------------------
# Default / dropped caller values
# ---------------------------------------------------------------------------

# Choice fields whose safe dropped default is "other"
_OTHER = frozenset(
    {
        "animal.kind",
        "animal.purpose",
        "boat.action",
        "building.kind",
        "building.type",
        "cloth.colour",
        "cloth.material",
        "deity.name",
        "grain.action",
        "occasion",
        "rite",
        "shaving.occasion",
        "sowing.kind",
        "tree.kind",
        "well.location",
        "yajna.type",
    }
)

# Bools that are true at the safe default (everything else false / unset).
_TRUE_DEFAULTS = frozenset({"girl.post_puberty"})


def default_ctx(activity: str, genuine: dict | None = None) -> dict:
    """DEFAULT and DROP values for one activity, plus optional genuine answers.

    AUTO fields are not filled here; see ``auto_facts``. Genuine answers
    (already mapped to caller field names, or under a ``questions`` key)
    override defaults.
    """
    ctx: dict = {}
    info = buckets()["fields"]
    for f in activity_fields(activity):
        meta = info[f]
        bucket = meta["bucket"]
        kind = meta.get("kind")
        if bucket == "DROP":
            if f in _TRUE_DEFAULTS:
                ctx[f] = True
            elif f in _OTHER:
                ctx[f] = "other"
            elif kind == "bool":
                ctx[f] = False
            # DROP dates and ints stay unset (e.g. mother.pregnancy_month)
        elif bucket == "DEFAULT":
            if f == "marriage.form":
                # leave unset so condemned-form clauses do not apply
                continue
            if f == "trade.side":
                if activity in _TRADE_BUY:
                    ctx[f] = "buy"
                continue
            if f in ("loan.side", "loan.of_gold"):
                continue
            if f == "journey.led_by_husband":
                ctx[f] = activity == "dviragamana"
                continue
            if f == "student.veda_study_finished":
                ctx[f] = activity == "keshanta"
                continue
            if f in (
                "upakarma.is_first",
                "pratishtha.is_reinstallation",
                "rite.with_simanta",
                "rite.with_upanayana",
                "travel.same_day_return",
            ):
                ctx[f] = False
                continue
            if f in ("travel.is_long_journey", "travel.over_one_gavyuti"):
                ctx[f] = True
                continue
            if f in _OTHER:
                ctx[f] = "other"
    if activity in _LATER_SAMSKARA:
        ctx["upanayana.done"] = True
    if genuine:
        ctx.update(_apply_genuine(genuine))
    return ctx


def _apply_genuine(genuine: dict) -> dict:
    """Accept either flat caller fields or a ``questions`` map."""
    out = dict(genuine)
    qs = out.pop("questions", None) or {}
    if "birth" in qs:
        b = qs["birth"] or {}
        if b.get("date"):
            out.setdefault("events", {})
            out["events"] = dict(out["events"])
            out["events"]["birth"] = (
                tuple(b["date"]) if not isinstance(b["date"], tuple) else b["date"]
            )
        for k, dest in (
            ("nakshatra", "janma.nakshatra"),
            ("moon_sign", "janma.moon_sign"),
            ("tithi_number", "janma.tithi_number"),
            ("masa", "janma.masa"),
            ("sex", "subject.sex"),
        ):
            if b.get(k) is not None:
                out[dest] = b[k]
    # never apply tradition, ritukala, travel kind, standalone sex,
    # or an upanayana date from a saved answer. The common sutra-agreed
    # (Don't-know) path is always used.
    if "pregnancy" in qs:
        p = qs["pregnancy"] or {}
        if p.get("month") is not None:
            out["pm"] = int(p["month"])
        if p.get("first") is not None:
            out["first"] = bool(p["first"])
            out["pregnancy.is_first"] = bool(p["first"])
    if "direction" in qs and qs["direction"]:
        from .direction import normalize_direction

        d = normalize_direction(qs["direction"])
        if d:
            out["dir"] = d
    if qs.get("destination_city"):
        out["_destination_city"] = str(qs["destination_city"]).strip()
    if "depart_return" in qs:
        d = qs["depart_return"] or {}
        ev = dict(out.get("events") or {})
        if d.get("departure"):
            ev["departure"] = tuple(d["departure"])
        if d.get("return"):
            ev["return"] = tuple(d["return"])
        if ev:
            out["events"] = ev
    if "marriage_date" in qs and qs["marriage_date"]:
        ev = dict(out.get("events") or {})
        ev["marriage"] = tuple(qs["marriage_date"])
        out["events"] = ev
    if "death" in qs and qs["death"]:
        d = qs["death"]
        if d is True:
            out["pratikula.active"] = True
        elif isinstance(d, dict):
            if d.get("active") or d.get("date"):
                out["pratikula.active"] = True
            if d.get("relation"):
                out["pratikula.relation"] = d["relation"]
            if d.get("date"):
                ev = dict(out.get("events") or {})
                ev["death"] = tuple(d["date"])
                out["events"] = ev
    return out


# ---------------------------------------------------------------------------
# AUTO facts
# ---------------------------------------------------------------------------


def region_flags(lat: float, lon: float) -> dict:
    """Location rules from the event coordinates."""
    out = {
        "region.ganga_godavari_band": GODAVARI_LAT < lat < GANGA_LAT,
        "region.godavari_bhagirathi_band": GODAVARI_LAT < lat < BHAGIRATHI_LAT,
        "region.north_bhagirathi_or_south_godavari": lat > BHAGIRATHI_LAT
        or lat < GODAVARI_LAT,
    }
    name = None
    for n, la, lb, lo, hi in _REGION_BOXES:
        if la <= lat <= lb and lo <= lon <= hi:
            name = n
            break
    if name:
        out["region.name"] = name
    return out


_ENTRY = {
    "griha_pravesh_new": "new",
    "griha_pravesh_old": "old_repaired",
    "griha_pravesh_after_travel": "after_travel",
}


def _months_between(civil: tuple, start: tuple) -> int:
    y, m, d = civil
    sy, sm, sd = start
    months = (y - sy) * 12 + (m - sm)
    if d < sd:
        months -= 1
    return max(months, 0)


def _years_between(civil: tuple, start: tuple) -> int:
    return _months_between(civil, start) // 12


def _year_ordinal_from_birth(birth: dict, civil: tuple) -> int:
    """Current year of life (1-based) on ``civil`` from a kundli-style birth."""
    start = (int(birth["year"]), int(birth["month"]), int(birth["day"]))
    return _months_between(tuple(civil), start) // 12 + 1


def auto_facts(
    activity: str,
    *,
    facts: dict | None = None,
    place: dict | None = None,
    ctx: dict | None = None,
    civil: tuple | None = None,
    sky=None,
    s: float | None = None,
) -> dict:
    """Fill AUTO caller fields from the sky, the place, the activity, and known genuine facts.

    ``facts`` is a ``rule_facts`` / ``facts_at`` dict when one is already in hand.
    When ``sky`` and ``s`` are given, planet asta/combustion, retrograde,
    Venus direction, eclipses, parva/vrata days, kshaya tithi/paksha/masa
    and the other AUTO sky facts are computed from the existing engine.
    Without a sky they are left unset (RULES goldens stay unchanged).
    Vishnu's sleep (``hari``) and adhika masa already live on rule_facts;
    Jupiter in Leo is ``facts['jup'] == 'Leo'``. The UI never asks for them.
    """
    out: dict = {}
    if activity in _ENTRY:
        out["entry.type"] = _ENTRY[activity]
        out["entry.house_is_new"] = (
            activity == "griha_pravesh_new" or activity == "bride_entry"
        )
        if activity == "vastu_shanti" or activity == "griha_pravesh_new":
            out["house.not_yet_occupied"] = True
    if activity == "vastu_shanti":
        out["house.not_yet_occupied"] = True
    if activity == "bride_entry":
        out["entry.house_is_new"] = True

    if place:
        out.update(region_flags(float(place["latitude"]), float(place["longitude"])))

    if facts:
        if facts.get("sankranti") is not None:
            out["day.is_surya_sankranti"] = bool(facts["sankranti"])
        if facts.get("adhika") is not None:
            # kshaya month is a distinct rare event; adhika is not kshaya
            pass
        if "day" in facts:
            out["sun.has_risen"] = bool(facts.get("day")) or False
            # stars fading: last muhurta of the night, approximate as not-day and
            # within one muhurta of sunrise — left to the almanac layer when the
            # instant is known.
        # pass through precomputed planet flags if the sky layer set them
        for src, dest in (
            ("jupiter_asta", "planet.jupiter_asta"),
            ("venus_asta", "planet.venus_asta"),
            ("mars_asta", "planet.mars_asta"),
            ("mercury_asta", "planet.mercury_asta"),
        ):
            if facts.get(src) is not None:
                out[dest] = bool(facts[src])
        if (
            facts.get("jupiter_asta") is not None
            and facts.get("venus_asta") is not None
        ):
            out["planet.jupiter_or_venus_asta"] = bool(
                facts["jupiter_asta"] or facts["venus_asta"]
            )

    if sky is not None and s is not None:
        from .auto_sky import sky_auto_facts

        direction = (ctx or {}).get("dir") or out.get("dir")
        out.update(sky_auto_facts(sky, s, facts, direction=direction))

    # Derive travel direction from a destination city when the user
    # did not pick a cardinal. A typed direction always wins.
    if out.get("dir") is None and (ctx or {}).get("dir") is None:
        city = (ctx or {}).get("_destination_city")
        if city and place:
            from .direction import direction_from_city

            d = direction_from_city(
                float(place["latitude"]), float(place["longitude"]), str(city)
            )
            if d:
                out["dir"] = d

    # Bride entry: texts count months/days from departure, but the wedding
    # date is the date an ordinary person knows; use it as the departure
    # unless a departure was already given.
    if activity == "bride_entry":
        ev = dict((ctx or {}).get("events") or out.get("events") or {})
        if ev.get("marriage") and not ev.get("departure"):
            ev["departure"] = ev["marriage"]
            out["events"] = ev

    # derived from genuine dates already in ctx
    ev = (ctx or {}).get("events") or {}
    civ = civil or (facts or {}).get("civil")
    if civ and ev.get("birth"):
        birth = tuple(ev["birth"])
        months = _months_between(tuple(civ), birth)
        years = months // 12
        out["birth.one_month_elapsed"] = months >= 1
        out["birth.one_year_elapsed"] = years >= 1
        out["birth.sutaka_ended"] = (
            months >= 1 or (datetime.date(*civ) - datetime.date(*birth)).days >= 11
        )
        out["am"] = months
        out["ams"] = months  # solar month count, approx
        out["amo"] = months
        out["child.over_five_years"] = years >= 5
        out["subject.year_ordinal_from_birth"] = years + 1
        out["girl.year_ordinal_from_birth"] = years + 1
        out["groom.year_ordinal_from_birth"] = years + 1
        days = (datetime.date(*civ) - datetime.date(*birth)).days
        out["janma.is_birthday"] = (
            civ[1] == birth[1] and civ[2] == birth[2] and days > 0
        )
        out["child.day_of_month_ordinal"] = days + 1
        out["child.fortnight_ordinal"] = days // 15 + 1
    if civ and ev.get("marriage"):
        months = _months_between(tuple(civ), tuple(ev["marriage"]))
        years = months // 12
        out["marriage.months_elapsed_ordinal"] = months
        out["marriage.month_ordinal"] = months + 1
        out["marriage.year_ordinal"] = years + 1
        out["marriage.month_ordinal_is_odd"] = (months + 1) % 2 == 1
        out["marriage.year_ordinal_is_odd"] = (years + 1) % 2 == 1
        out["marriage.more_than_a_month_ago"] = months >= 1
        out["marriage.within_first_year"] = years < 1
    if civ and ev.get("departure"):
        months = _months_between(tuple(civ), tuple(ev["departure"]))
        out["departure.month_ordinal"] = months + 1
    if civ and ev.get("upanayana"):
        months = _months_between(tuple(civ), tuple(ev["upanayana"]))
        out["upanayana.six_months_elapsed"] = months >= 6
        out["upanayana.one_year_elapsed"] = months >= 12
        out["upanayana.done"] = True
        out["upanayana.is_overdue"] = months >= 12
    if civ and ev.get("death"):
        months = _months_between(tuple(civ), tuple(ev["death"]))
        out["pratikula.months_since_death"] = months
        out["pratikula.years_since_death"] = months // 12
        out["pratikula.ritus_since_death"] = months // 2
        out["pratikula.active"] = True
    # pregnancy month variants
    pm = (ctx or {}).get("pm")
    if pm is not None:
        out["pms"] = pm
        out["pmo"] = pm
        out["pmc"] = pm
    if (ctx or {}).get("performer.varna") in ("brahmana", "kshatriya", "vaishya"):
        out["performer.is_dvija"] = True
    elif (ctx or {}).get("performer.varna"):
        out["performer.is_dvija"] = False
    return out


def build_ctx(
    activity: str,
    *,
    facts: dict | None = None,
    place: dict | None = None,
    genuine: dict | None = None,
    civil: tuple | None = None,
    sky=None,
    s: float | None = None,
) -> dict:
    """Defaults + genuine answers + AUTO facts, ready for the classifier."""
    ctx = default_ctx(activity, genuine)
    auto = auto_facts(
        activity, facts=facts, place=place, ctx=ctx, civil=civil, sky=sky, s=s
    )
    # genuine and defaults win over auto only when already set? Auto should
    # fill holes; genuine dates already in ctx stay.
    for k, v in auto.items():
        ctx.setdefault(k, v)
    # auto-derived counts should overwrite holes only; if auto computed them
    # they belong in ctx
    ctx.update({k: v for k, v in auto.items() if k not in (genuine or {})})
    return ctx


def _jd_of_birth(birth: dict) -> float:
    """Julian day (UT) of a kundli-style birth map."""
    y, m, d = int(birth["year"]), int(birth["month"]), int(birth["day"])
    hh = int(birth.get("hour") or 0)
    mm = int(birth.get("minute") or 0)
    ss = int(birth.get("second") or 0)
    tz = str(birth.get("timezone") or "Asia/Kolkata")
    from zoneinfo import ZoneInfo

    local = datetime.datetime(y, m, d, hh, mm, ss, tzinfo=ZoneInfo(tz))
    utc = local.astimezone(datetime.UTC)
    hour = utc.hour + utc.minute / 60.0 + (utc.second + utc.microsecond / 1e6) / 3600.0
    return float(jme.julday(utc.year, utc.month, utc.day, hour))


_BIRTH_CHARTS: dict = {}


def chart_from_birth(birth: dict, masa_system: str = "amanta") -> dict:
    from config import AYANAMSA, AYANAMSA_DEG

    key = (repr(birth), masa_system, str(AYANAMSA), AYANAMSA_DEG)
    hit = _BIRTH_CHARTS.get(key)
    if hit is None:
        hit = _chart_from_birth(birth, masa_system)
        if len(_BIRTH_CHARTS) >= 128:
            _BIRTH_CHARTS.clear()
        _BIRTH_CHARTS[key] = hit
    return dict(hit)


def _chart_from_birth(birth: dict, masa_system: str = "amanta") -> dict:
    """Janma rashi, nakshatra, tithi and birth date from a birth map.

    Never asked of the user: derived from birth date, time and place.
    """
    y, m, d = int(birth["year"]), int(birth["month"]), int(birth["day"])
    jd = _jd_of_birth(birth)
    nak = NAK[nak_of(jd, jme.MOON)]
    rashi = SIGNS[sign_of(jd, jme.MOON)]
    tnum = (karana_num(jd) + 1) // 2
    out = {
        "janma.nakshatra": nak,
        "janma.moon_sign": rashi,
        "janma.tithi_number": int(tnum),
        "events.birth": (y, m, d),
    }
    lat = birth.get("latitude")
    lon = birth.get("longitude")
    tz = birth.get("timezone") or "Asia/Kolkata"
    if lat is not None and lon is not None:
        place = {
            "latitude": float(lat),
            "longitude": float(lon),
            "timezone": tz,
            "altitude": float(birth.get("altitude") or 0),
        }
        start = datetime.date(y, m, d) - datetime.timedelta(days=1)
        sky = Sky(place, start, 3, need_lagna=False)
        f = facts_at(sky, jd, masa_system)
        if f.get("masa"):
            out["janma.masa"] = f["masa"]
        if f.get("tnum"):
            out["janma.tithi_number"] = int(f["tnum"])
        if f.get("nak"):
            out["janma.nakshatra"] = f["nak"]
        if f.get("moon"):
            # facts_at may not have moon; rule_facts does. sign_of already set rashi.
            pass
        out["janma.lagna"] = SIGNS[
            asc_navamsha(jd, place["latitude"], place["longitude"]) // 9
        ]
    return out


def ctx_from_people(
    activity: str,
    people: dict,
    *,
    genuine: dict | None = None,
    place: dict | None = None,
    facts: dict | None = None,
    civil: tuple | None = None,
    masa_system: str = "amanta",
) -> dict:
    """Defaults, AUTO facts and janma fields from Whose-event? charts."""
    genuine = dict(genuine or {})
    events = dict(genuine.get("events") or {})
    # people: slot id -> birth map (and optional sex)
    primary = None
    bride = people.get("bride")
    groom = people.get("groom")
    for slot in ("doer", "child", "mother", "bride", "groom"):
        if people.get(slot):
            primary = people[slot]
            break
    charts = {}
    for slot, birth in people.items():
        if not birth:
            continue
        charts[slot] = chart_from_birth(birth, masa_system)
    if primary:
        ch = chart_from_birth(primary, masa_system)
        genuine.update({k: v for k, v in ch.items() if k != "events.birth"})
        events["birth"] = ch["events.birth"]
        if primary is people.get("doer"):
            # The doer's own chart: sky-dependent person fields are computed.
            genuine[rc.JANMA_FROM_CHART] = True
        sex = primary.get("gender") or primary.get("sex")
        if sex:
            s = str(sex).lower()
            if s in ("male", "boy", "m"):
                genuine["subject.sex"] = "male"
                genuine["child.sex"] = "male"
            elif s in ("female", "girl", "f"):
                genuine["subject.sex"] = "female"
                genuine["child.sex"] = "female"
    if bride and groom:
        b = chart_from_birth(bride, masa_system)
        g = chart_from_birth(groom, masa_system)
        if b.get("janma.moon_sign") and g.get("janma.moon_sign"):
            bi = SIGNS.index(b["janma.moon_sign"])
            gi = SIGNS.index(g["janma.moon_sign"])
            genuine["couple.moon_sign_distance"] = (gi - bi) % 12
    if events:
        genuine["events"] = events
    ctx = build_ctx(activity, facts=facts, place=place, genuine=genuine, civil=civil)
    # Year-of-life fields must come from the person they name, not only
    # from the primary chart copied into events.birth.
    if civil:
        girl = people.get("bride") or people.get("child") or people.get("girl")
        if girl:
            ctx["girl.year_ordinal_from_birth"] = _year_ordinal_from_birth(girl, civil)
        if people.get("groom"):
            ctx["groom.year_ordinal_from_birth"] = _year_ordinal_from_birth(
                people["groom"], civil
            )
        if primary:
            ctx["subject.year_ordinal_from_birth"] = _year_ordinal_from_birth(
                primary, civil
            )
    return ctx
