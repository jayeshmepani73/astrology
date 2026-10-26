"""Canonical, text-faithful Tajika configurations (the sixteen yogas).

Primary source: Balabhadra, Hayanaratna ch. 3 "The Sixteen Configurations"
(tr. M. Gansten, Brill 2020), which quotes Samjnatantra (= Tajika Nilakanthi,
Samjna-tantra; "ST"), Tajikabhushana ("TBh"), Tajikayogasudhanidhi of Yadava
("TYS"), Jirnatajika, Samarasimha, Tejahsimha, Hayanasindhu.
Every rule below carries its citation; every point where the texts disagree
or where an operational choice had to be made is reported in the output
(``alternates`` / ``unverified``) instead of being silently rounded away.

Nothing here rounds: all degree arithmetic is done on raw floats.
"""

from __future__ import annotations

PLANETS7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

# Orbs of light (diptamsha) - Hayanaratna 2 (Tajikasara 88 / Daivajnalankrti 8.9)
ORBS = {
    "Sun": 15.0,
    "Moon": 12.0,
    "Mars": 8.0,
    "Mercury": 7.0,
    "Jupiter": 9.0,
    "Venus": 7.0,
    "Saturn": 9.0,
}

# Mean daily motion order used ONLY when true speeds are unavailable.
# Hayanaratna 3.3: "swiftness or slowness ... should be known from their true motions".
MEAN_SPEED_ORDER = ["Moon", "Mercury", "Venus", "Sun", "Mars", "Jupiter", "Saturn"]

# Domiciles - Vamana, quoted Hayanaratna 2.5
DOMICILE_LORD = [
    "Mars",
    "Venus",
    "Mercury",
    "Moon",
    "Sun",
    "Mercury",
    "Venus",
    "Mars",
    "Jupiter",
    "Saturn",
    "Saturn",
    "Jupiter",
]
# Exaltation sign - TYS 4.16 (Hayanaratna 2.5); fall = 7th from it.
EXALT_SIGN = {
    "Sun": 0,
    "Moon": 1,
    "Mars": 9,
    "Mercury": 5,
    "Jupiter": 3,
    "Venus": 11,
    "Saturn": 6,
}
FALL_SIGN = {p: (s + 6) % 12 for p, s in EXALT_SIGN.items()}

# Haddas - Samjnatantra 1.33-38 (Hayanaratna 2.5): (span, lord) in order.
HADDA_ST = {
    0: [(6, "Jupiter"), (6, "Venus"), (8, "Mercury"), (5, "Mars"), (5, "Saturn")],
    1: [(8, "Venus"), (6, "Mercury"), (8, "Jupiter"), (5, "Saturn"), (3, "Mars")],
    2: [(6, "Mercury"), (6, "Venus"), (5, "Jupiter"), (7, "Mars"), (6, "Saturn")],
    3: [(7, "Mars"), (6, "Venus"), (6, "Mercury"), (7, "Jupiter"), (4, "Saturn")],
    4: [(6, "Jupiter"), (5, "Venus"), (7, "Saturn"), (6, "Mercury"), (6, "Mars")],
    5: [(7, "Mercury"), (10, "Venus"), (4, "Jupiter"), (7, "Mars"), (2, "Saturn")],
    6: [(6, "Saturn"), (8, "Mercury"), (7, "Jupiter"), (7, "Venus"), (2, "Mars")],
    7: [(7, "Mars"), (4, "Venus"), (8, "Mercury"), (5, "Jupiter"), (6, "Saturn")],
    8: [(12, "Jupiter"), (5, "Venus"), (4, "Mercury"), (5, "Mars"), (4, "Saturn")],
    9: [(7, "Mercury"), (7, "Jupiter"), (8, "Venus"), (4, "Saturn"), (4, "Mars")],
    10: [(7, "Mercury"), (6, "Venus"), (7, "Jupiter"), (5, "Mars"), (5, "Saturn")],
    11: [(12, "Venus"), (4, "Jupiter"), (3, "Mercury"), (9, "Mars"), (2, "Saturn")],
}
# Decan ("triplicity") rulers - Tajikalankara / ST 1.30 (Hayanaratna 2.5):
# first decans from Mars, middle from Sun, third from Venus, Chaldean order.
_CHALDEAN = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"]

BENEFICS = {
    "Jupiter",
    "Venus",
    "Mercury",
    "Moon",
}  # Mercury/Moon conditional, see notes
MALEFICS = {"Sun", "Mars", "Saturn"}

SANDHI_EPS = 1.0 / 3600.0  # default width, OPERATIONAL (see TajikaChart.sandhi_arcsec)
PERFECT_EPS = 0.5 / 60.0  # half an arc-minute (TYS 6.7)


def sign_of(lon):
    return int((lon % 360.0) // 30)


def deg_of(lon):
    return (lon % 360.0) - 30.0 * sign_of(lon)


def hadda_lord(lon):
    s, d = sign_of(lon), deg_of(lon)
    acc = 0.0
    for span, lord in HADDA_ST[s]:
        acc += span
        if d < acc:
            return lord
    return HADDA_ST[s][-1][1]


def decan_lord(lon):
    s, d = sign_of(lon), deg_of(lon)
    k = int(d // 10)
    start = _CHALDEAN.index("Mars")
    return _CHALDEAN[(start + 3 * s + k) % 7]


def navamsa_lord(lon):
    s, d = sign_of(lon), deg_of(lon)
    part = int(d * 9 // 30)
    start = [0, 9, 6, 3][s % 4]
    return DOMICILE_LORD[(start + part) % 12]


def tajika_aspect(s_from, s_to):
    """Sign aspect (Hayanaratna 2.1; TS 57). Returns (kind, inclusive count) or (None, n)."""
    n = ((s_to - s_from) % 12) + 1
    if n == 1:
        return "conjunction", n
    if n in (3, 11):
        return "friendly_secret", n
    if n in (5, 9):
        return "friendly_open", n
    if n in (4, 10):
        return "inimical_secret", n
    if n == 7:
        return "inimical_open", n
    return None, n


def is_inimical(kind):
    return kind in ("conjunction", "inimical_secret", "inimical_open")


class TajikaChart:
    """Holds positions + state; all checks are evaluated against it."""

    def __init__(
        self,
        planets,
        asc_lon=None,
        states=None,
        houses=None,
        retrograde_list=None,
        orb_mode="swifter_own",
        friendship="aspect",
        sandhi_arcsec=1.0,
        ikkavala_mode="samjnatantra",
    ):
        self.lon = {p: float(planets[p]) % 360.0 for p in PLANETS7 if p in planets}
        self.asc_lon = None if asc_lon is None else float(asc_lon) % 360.0
        self.states = states or {}
        self._houses_ctx = houses or {}
        self.retro = set(retrograde_list or [])
        for p, st in self.states.items():
            if isinstance(st, dict) and st.get("is_retrograde"):
                self.retro.add(p)
        # orb_mode (ithasala pairing threshold; gap == orb counts as inside, i.e. diff <= orb):
        #   "swifter_own" DEFAULT (Interp.) - reading of the TN Sanskrit commentary on
        #       Samjna 2.5-6 ("shighro diptamshakamshaih mandaprishthe syat"), with the
        #       Hindi bhashya measuring the gap against the swifter's own orb; Hayanaratna
        #       3.3 (ithasala strength) and 3.4 (isarapha strength) divide by the swifter's orb.
        #       Interpretation, not a verse rule: TBh 4.13 refers to the slower planet's orb.
        #   "either_own" OPTION - larger of the two own orbs. TN 1.82 ("svadiptamshaih") is
        #       about aspect strength, not an ithasala definition; fits the Tajikatilaka plural
        #       and the TYS 6.20-22 Venus/Jupiter example (Hayanaratna 3.7). Interp.
        #   "moiety"     OPTION, MODERN - half the sum of both orbs; no primary verse found in
        #       TN, Tajika Bhushana or Hayanaratna 3.1-3.16.
        #   "tilaka12"   OPTION - Tajikatilaka (quoted in HR 3.3) "own orbs or twelve degrees".
        self.orb_mode = orb_mode
        # sandhi_arcsec: width of the 'minute' lack of dignity. Text (ancient commentator,
        # Hayanaratna 3.6 on ST 2.42): "minute form, concerning seconds of arc ... at the very
        # beginning or end". No numeric width is given; 1 arc-second is the narrowest reading
        # (OPERATIONAL, labelled). None disables the rule.
        self.sandhi_eps = None if sandhi_arcsec is None else sandhi_arcsec / 3600.0
        self.ikkavala_mode = ikkavala_mode
        self.friendship = friendship
        self.unverified = set()

    # ---------- primitives ----------
    def speed(self, p):
        st = self.states.get(p)
        if isinstance(st, dict) and st.get("speed_deg_per_day") is not None:
            return abs(float(st["speed_deg_per_day"]))
        return None

    def swifter(self, a, b):
        sa, sb = self.speed(a), self.speed(b)
        if sa is not None and sb is not None and sa != sb:
            return (a, b) if sa > sb else (b, a)
        self.unverified.add("speed: mean-motion order used (true speeds unavailable)")
        return (
            (a, b) if MEAN_SPEED_ORDER.index(a) < MEAN_SPEED_ORDER.index(b) else (b, a)
        )

    def orb(self, fast, slow):
        if self.orb_mode == "either_own":
            # OPTION (Interp.): TN 1.82 concerns aspect strength; fits TYS 6.20-22 example.
            return max(ORBS[fast], ORBS[slow])
        if self.orb_mode == "moiety":
            # OPTION, MODERN: no primary verse.
            return (ORBS[fast] + ORBS[slow]) / 2.0
        if self.orb_mode == "swifter_own":
            return ORBS[fast]
        if self.orb_mode == "tilaka12":
            return max(ORBS[fast], ORBS[slow], 12.0)
        raise ValueError(self.orb_mode)

    def house(self, p):
        if self.asc_lon is not None:
            return ((sign_of(self.lon[p]) - sign_of(self.asc_lon)) % 12) + 1
        h = self._houses_ctx.get(p)
        self.unverified.add("houses: taken from ctx['houses'] (no asc_lon)")
        return h

    def is_combust(self, p):
        st = self.states.get(p)
        if isinstance(st, dict) and "is_combust" in st:
            return bool(st["is_combust"])
        return None

    # ---------- dignity ----------
    def _bounds(self, p, which):
        if which == "sign":
            return [0.0, 30.0]
        if which == "decan":
            return [0.0, 10.0, 20.0, 30.0]
        if which == "navamsa":
            return [i * 30.0 / 9 for i in range(10)]
        acc, out = 0.0, [0.0]
        for span, _ in HADDA_ST[sign_of(self.lon[p])]:
            acc += span
            out.append(acc)
        return out

    def _at_sandhi(self, p, which):
        """'Minute' lack of dignity: at the very junction of the division that gives
        the dignity (ancient commentator, Hayanaratna 3.6 on ST 2.42)."""
        d = deg_of(self.lon[p])
        if self.sandhi_eps is None:
            return False
        return any(abs(d - b) < self.sandhi_eps for b in self._bounds(p, which))

    def is_enemy(self, p, other):
        if (
            self.friendship == "aspect"
        ):  # Romakatajika / Hillaja (Hayanaratna 2.4, table 1)
            if other not in self.lon:
                return False
            n = ((sign_of(self.lon[other]) - sign_of(self.lon[p])) % 12) + 1
            return n in (1, 4, 7, 10) and other != p
        # Tajikasara 73 constant friends (Hayanaratna 2.4, table 4)
        friends = {
            "Sun": {"Moon", "Mars", "Jupiter"},
            "Moon": {"Mars", "Jupiter", "Sun"},
            "Mars": {"Sun", "Moon", "Jupiter"},
            "Mercury": {"Venus", "Saturn"},
            "Jupiter": {"Sun", "Moon", "Mars"},
            "Venus": {"Mercury", "Saturn"},
            "Saturn": {"Mercury", "Venus"},
        }
        return other != p and other not in friends[p]

    def dignity(self, p):
        """Kambula classes (ST 2.36; Hayanaratna 3.6). superior / middling / inferior / neutral."""
        lon = self.lon[p]
        s = sign_of(lon)
        if (DOMICILE_LORD[s] == p or EXALT_SIGN[p] == s) and not self._at_sandhi(
            p, "sign"
        ):
            return "superior"
        for which, fn in (
            ("hadda", hadda_lord),
            ("decan", decan_lord),
            ("navamsa", navamsa_lord),
        ):
            if fn(lon) == p and not self._at_sandhi(p, which):
                return "middling"
        if FALL_SIGN[p] == s or self.is_enemy(p, DOMICILE_LORD[s]):
            return "inferior"
        return "neutral"

    def has_dignity(self, p):
        return self.dignity(p) in ("superior", "middling")

    def weak(self, p):
        """Weakness for Dutthottha-davira: fall or enemy domicile (operational, flagged)."""
        s = sign_of(self.lon[p])
        return FALL_SIGN[p] == s or self.is_enemy(p, DOMICILE_LORD[s])

    # ---------- itthasala / isarapha ----------
    def relation(self, a, b):
        """Full itthasala/isarapha analysis between two planets (Hayanaratna 3.3-3.4)."""
        if a == b or a not in self.lon or b not in self.lon:
            return None
        f, s = self.swifter(a, b)
        lf, ls = self.lon[f], self.lon[s]
        sf, ss = sign_of(lf), sign_of(ls)
        df, ds = deg_of(lf), deg_of(ls)
        orb = self.orb(f, s)
        kind, n = tajika_aspect(sf, ss)
        out = {
            "swifter": f,
            "slower": s,
            "orb": orb,
            "aspect": kind,
            "count": n,
            "swifter_deg": df,
            "slower_deg": ds,
        }
        if kind is not None:
            if df <= ds:
                diff = ds - df
                out["diff"] = diff
                if f in self.retro:
                    # swifter behind and retrograde: no itthasala (Hayanaratna 3.3)
                    out["type"] = "none_swifter_retrograde"
                    return out
                if diff <= PERFECT_EPS:
                    out["type"] = "itthasala_perfected"  # TYS 6.7
                elif diff <= orb:
                    out["type"] = "itthasala_ongoing"  # Tajikalankara
                else:
                    out["type"] = (
                        "itthasala_future_beyond_orb"  # TYS 6.11 / Samarasimha
                    )
                if out["type"] != "itthasala_future_beyond_orb":
                    out["strength20"] = (
                        (ORBS[f] - diff) / ORBS[f] * 20.0 if diff <= ORBS[f] else 0.0
                    )
                    out["strength_beyond_swifter_orb"] = diff > ORBS[f]
                out["days_remaining_yadava"] = diff * 12.0  # TYS 6.35
                out["slower_retrograde"] = s in self.retro
                return out
            diff = df - ds
            out["diff"] = diff
            if diff < 1.0:
                out["type"] = (
                    "itthasala_within_one_degree_past"  # ancient commentator on TBh 4.10
                )
                out["strength20"] = (ORBS[f] - diff) / ORBS[f] * 20.0
                return out
            if diff <= orb:
                out["type"] = "isarapha"  # TBh 4.10
                out["strength20"] = diff * 20.0 / ORBS[f]
                out["yadava_good_past_12"] = diff >= 12.0  # TYS 6.12
                out["benefic_pair_non_destructive"] = (
                    f in BENEFICS and s in BENEFICS
                )  # Hillaja
                return out
            out["type"] = "separated_beyond_orb"
            return out
        # No sign aspect: Vamana's future itthasala across the sign boundary.
        k2, _ = tajika_aspect((sf + 1) % 12, ss)
        if k2 is not None and f not in self.retro:
            eff = (30.0 - df) + ds
            if eff <= orb:
                literal = ss == (sf + 1) % 12
                out.update(
                    type="itthasala_future_boundary"
                    if literal
                    else "itthasala_future_boundary_generalized",
                    diff=eff,
                    literal_vamana=literal,
                    next_sign_aspect=k2,
                    strength20=(ORBS[f] - eff) / ORBS[f] * 20.0
                    if eff <= ORBS[f]
                    else 0.0,
                )
                return out
        out["type"] = "no_aspect"
        return out

    def itthasala(self, a, b, include_future_beyond_orb=False):
        r = self.relation(a, b)
        if not r:
            return None
        ok = {
            "itthasala_perfected",
            "itthasala_ongoing",
            "itthasala_within_one_degree_past",
            "itthasala_future_boundary",
        }
        if include_future_beyond_orb:
            ok.add("itthasala_future_beyond_orb")
        return r if r.get("type") in ok else None

    def sign_aspect(self, a, b):
        return tajika_aspect(sign_of(self.lon[a]), sign_of(self.lon[b]))[0] is not None

    def aspect_within_orbs(self, a, b):
        r = self.relation(a, b)
        return bool(r and r["aspect"] is not None and r.get("diff", 1e9) <= r["orb"])


# ============================================================================
#  The sixteen configurations
# ============================================================================


def ikkavala_induvara(ch: TajikaChart, lagna_lord=None, karya_lord=None):
    """DEFAULT (Balabhadra): ST 2.17 (Hayanaratna 3.2) - all planets in angles+succedents =
    ikkavala; all in cadents = induvara.
    OPTION ikkavala_mode="yadava" (TYS 6.5, quoted Hayanaratna 3.2): an aspect between just
    two planets (L, K) both in angles/succedents = ikkavala; one in an angle and one cadent =
    induvara. Both results are always reported; the mode only selects the headline."""
    hs = {p: ch.house(p) for p in ch.lon}
    ang_suc = {1, 2, 4, 5, 7, 8, 10, 11}
    out = {
        "houses": hs,
        "mode": ch.ikkavala_mode,
        "source": "ST 2.17 (default); TYS 6.5 (yadava option)",
    }
    st_ok = not (any(h is None for h in hs.values()) or len(hs) < 7)
    out["st"] = {
        "ikkavala": st_ok and all(h in ang_suc for h in hs.values()),
        "induvara": st_ok and all(h in (3, 6, 9, 12) for h in hs.values()),
        "evaluable": st_ok,
    }
    y = {"ikkavala": False, "induvara": False, "evaluable": False}
    if (
        lagna_lord
        and karya_lord
        and lagna_lord in ch.lon
        and karya_lord in ch.lon
        and hs.get(lagna_lord)
        and hs.get(karya_lord)
    ):
        asp = ch.sign_aspect(lagna_lord, karya_lord)
        hl, hk = hs[lagna_lord], hs[karya_lord]
        ang = {1, 4, 7, 10}
        y = {
            "ikkavala": asp and hl in ang_suc and hk in ang_suc,
            "induvara": asp
            and (
                (hl in ang and hk in (3, 6, 9, 12))
                or (hk in ang and hl in (3, 6, 9, 12))
            ),
            "evaluable": True,
        }
    out["yadava"] = y
    sel = y if ch.ikkavala_mode == "yadava" else out["st"]
    out.update(
        ikkavala=sel["ikkavala"], induvara=sel["induvara"], evaluable=sel["evaluable"]
    )
    return out


def nakta(ch, lagna_lord, karya_lord):
    """ST 2.25-27; alt. TYS 6.14 (no aspect *within orbs*)."""
    res = []
    lords_aspect = ch.sign_aspect(lagna_lord, karya_lord)
    lords_orb_aspect = ch.aspect_within_orbs(lagna_lord, karya_lord)
    for m in ch.lon:
        if m in (lagna_lord, karya_lord):
            continue
        if ch.swifter(m, lagna_lord)[0] != m or ch.swifter(m, karya_lord)[0] != m:
            continue
        if not (ch.sign_aspect(m, lagna_lord) and ch.sign_aspect(m, karya_lord)):
            continue
        dm = deg_of(ch.lon[m])
        for giver, recv in ((lagna_lord, karya_lord), (karya_lord, lagna_lord)):
            dg, dr = deg_of(ch.lon[giver]), deg_of(ch.lon[recv])
            if not (dg <= dm <= dr):
                continue
            if dm - dg > ch.orb(m, giver) or dr - dm > ch.orb(m, recv):
                continue
            if ch.itthasala(m, recv) is None:
                continue
            giver_is_swifter = ch.swifter(giver, recv)[0] == giver
            res.append(
                {
                    "mediator": m,
                    "from": giver,
                    "to": recv,
                    "strict_text_direction": giver_is_swifter,
                    "variant_ST": not lords_aspect,
                    "variant_TYS_6_14": not lords_orb_aspect,
                }
            )
    formed = [r for r in res if r["variant_ST"] and r["strict_text_direction"]]
    return {
        "formed": bool(formed),
        "matches": formed,
        "alternate_matches": [
            r
            for r in res
            if r not in formed and (r["variant_ST"] or r["variant_TYS_6_14"])
        ],
    }


def yamaya(ch, lagna_lord, karya_lord):
    """TBh 4.13, ST 2.29-30."""
    res = []
    lords_aspect = ch.sign_aspect(lagna_lord, karya_lord)
    lords_orb_aspect = ch.aspect_within_orbs(lagna_lord, karya_lord)
    for m in ch.lon:
        if m in (lagna_lord, karya_lord):
            continue
        if ch.swifter(m, lagna_lord)[0] == m or ch.swifter(m, karya_lord)[0] == m:
            continue  # mediator must be slower than both
        if not (ch.sign_aspect(m, lagna_lord) and ch.sign_aspect(m, karya_lord)):
            continue
        dm = deg_of(ch.lon[m])
        for giver, recv in ((lagna_lord, karya_lord), (karya_lord, lagna_lord)):
            dg, dr = deg_of(ch.lon[giver]), deg_of(ch.lon[recv])
            if not (dg <= dm <= dr):
                continue
            if dm - dg > ORBS[m] or dr - dm > ORBS[m]:  # "within its orb of light"
                continue
            giver_is_swifter = ch.swifter(giver, recv)[0] == giver
            res.append(
                {
                    "mediator": m,
                    "from": giver,
                    "to": recv,
                    "strict_text_direction": giver_is_swifter,
                    "variant_text": not lords_aspect,
                    "variant_no_orb_aspect": not lords_orb_aspect,
                }
            )
    formed = [r for r in res if r["variant_text"] and r["strict_text_direction"]]
    return {
        "formed": bool(formed),
        "matches": formed,
        "alternate_matches": [r for r in res if r not in formed],
    }


def manau(ch, lagna_lord, karya_lord):
    """TYS 6.19-22; Samarasimha MJ 3.8; alt. Haribhatta."""
    it = ch.itthasala(lagna_lord, karya_lord)
    if not it:
        return {"formed": False}
    f = it["swifter"]
    hits = []
    for m in ("Mars", "Saturn"):
        if m not in ch.lon or m in (lagna_lord, karya_lord):
            continue
        kind, _ = tajika_aspect(sign_of(ch.lon[m]), sign_of(ch.lon[f]))
        d = abs(deg_of(ch.lon[m]) - deg_of(ch.lon[f]))
        if is_inimical(kind) and d <= ORBS[m]:
            hits.append(
                {
                    "malefic": m,
                    "robs": f,
                    "aspect": kind,
                    "diff": d,
                    "rule": "TYS 6.19 / MJ 3.8",
                }
            )
    alt = []
    for m in ("Mars", "Saturn"):
        if m in ch.lon and m not in (lagna_lord, karya_lord):
            r = ch.relation(m, f)
            if (
                r
                and r.get("type", "").startswith(("itthasala", "isarapha"))
                and r["type"] != "itthasala_future_beyond_orb"
                and ch.is_enemy(f, m)
            ):
                alt.append(
                    {"malefic": m, "with": f, "type": r["type"], "rule": "Haribhatta"}
                )
    return {
        "formed": bool(hits),
        "matches": hits,
        "alternate_matches": alt,
        "unverified": [
            "second limb (malefic in house of the matter taking light) needs the karya house"
        ],
    }


def kamboola(ch, lagna_lord, karya_lord):
    """ST 2.36-54 ; TYS 6.23-24."""
    if "Moon" in (lagna_lord, karya_lord) or "Moon" not in ch.lon:
        return {"formed": False, "reason": "Moon is a significator / absent"}
    it = ch.itthasala(lagna_lord, karya_lord)
    if not it:
        return {"formed": False}
    mL, mK = ch.itthasala("Moon", lagna_lord), ch.itthasala("Moon", karya_lord)
    if not (mL or mK):
        return {"formed": False}
    mc = ch.dignity("Moon")
    grades = {
        lagna_lord: f"{mc}/{ch.dignity(lagna_lord)}",
        karya_lord: f"{mc}/{ch.dignity(karya_lord)}",
    }
    s = [it.get("strength20", 0.0)] + [r.get("strength20", 0.0) for r in (mL, mK) if r]
    dl, dk = ch.dignity(lagna_lord), ch.dignity(karya_lord)
    insignificant = (
        FALL_SIGN[lagna_lord] == sign_of(ch.lon[lagna_lord]) and dk == "neutral"
    ) or (FALL_SIGN[karya_lord] == sign_of(ch.lon[karya_lord]) and dl == "neutral")
    return {
        "formed": True,
        "moon_with": [p for p, r in ((lagna_lord, mL), (karya_lord, mK)) if r],
        "moon_with_both": bool(mL and mK),
        "moon_class": mc,
        "grades": grades,
        "strength20": sum(s) / 3.0 if len(s) == 3 else None,
        "strength_components": s,
        "insignificant_ST_2_53": insignificant,
        "note": "superior/superior standard requires Moon with both (Balabhadra); Yadava TYS 6.24 accepts either",
    }


def gairi_kamboola(ch, lagna_lord, karya_lord):
    """TYS 6.25-26; ST 2.58-60."""
    if (
        "Moon" in (lagna_lord, karya_lord)
        or "Moon" not in ch.lon
        or not ch.itthasala(lagna_lord, karya_lord)
    ):
        return {"formed": False}
    sm = sign_of(ch.lon["Moon"])
    if ch.sign_aspect(lagna_lord, "Moon") or ch.sign_aspect(karya_lord, "Moon"):
        return {"formed": False}
    others = [p for p in ch.lon if p != "Moon"]
    current = [
        p
        for p in others
        if (ch.relation("Moon", p) or {}).get("type")
        in (
            "itthasala_perfected",
            "itthasala_ongoing",
            "itthasala_within_one_degree_past",
        )
    ]
    if current:
        return {
            "formed": False,
            "reason": "Moon has a present itthasala",
            "with": current,
        }
    nxt = (sm + 1) % 12
    for p in others:
        if sign_of(ch.lon[p]) != nxt:
            continue
        r = ch.relation("Moon", p)
        if r and r.get("type") == "itthasala_future_boundary":
            good = DOMICILE_LORD[nxt] == p or EXALT_SIGN[p] == nxt
            return {
                "formed": True,
                "target": p,
                "auspicious": good,
                "moon_class": ch.dignity("Moon"),
                "target_class": ch.dignity(p),
            }
    return {"formed": False}


def khallasara(ch, lagna_lord, karya_lord):
    """TYS 6.27 (Balabhadra's default: lords DO have itthasala); alt. Jirnatajika."""
    if "Moon" in (lagna_lord, karya_lord) or "Moon" not in ch.lon:
        return {"formed": False}
    moon_free = (
        not (ch.sign_aspect("Moon", lagna_lord) or ch.sign_aspect("Moon", karya_lord))
        and not ch.itthasala("Moon", lagna_lord)
        and not ch.itthasala("Moon", karya_lord)
    )
    lords = bool(ch.itthasala(lagna_lord, karya_lord))
    return {
        "formed": moon_free and lords,
        "alternate_jirnatajika": moon_free and not lords,
    }


def radda(ch, lagna_lord, karya_lord):
    """TYS 6.28 ; TBh 4.26 timing rule."""
    it = ch.itthasala(lagna_lord, karya_lord)
    if not it:
        return {"formed": False}
    reasons = []
    for p in (lagna_lord, karya_lord):
        if p in ch.retro:
            reasons.append((p, "retrograde"))
        if ch.is_combust(p):
            reasons.append((p, "set/combust"))
        h = ch.house(p)
        if h in (6, 8, 12):
            reasons.append((p, f"house {h}"))
    f, s = it["swifter"], it["slower"]
    hf, hs = ch.house(f), ch.house(s)
    timing = None
    if hf in (3, 6, 9, 12) and hs in (1, 4, 7, 10):
        timing = "delay_then_success"
    elif hf in (1, 4, 7, 10) and hs in (3, 6, 9, 12):
        timing = "success_then_destruction"
    return {
        "formed": bool(reasons),
        "reasons": reasons,
        "tbh_4_26_timing": timing,
        "unverified": [
            "'approaching the sun's rays' and 'overcome by a malefic' not operationalised"
        ],
    }


def duhphali_kuttha(ch, lagna_lord, karya_lord):
    """TBh 4.27."""
    it = ch.itthasala(lagna_lord, karya_lord)
    if not it:
        return {"formed": False}
    f, s = it["swifter"], it["slower"]
    ls = ch.lon[s]
    slow_ok = (
        DOMICILE_LORD[sign_of(ls)] == s
        or EXALT_SIGN[s] == sign_of(ls)
        or decan_lord(ls) == s
    )
    return {
        "formed": slow_ok and not ch.has_dignity(f),
        "slower": s,
        "swifter": f,
        "alternate_commentator_swifter_dignified": slow_ok and ch.has_dignity(f),
    }


def dutthottha_davira(ch, lagna_lord, karya_lord):
    """Jirnatajika (Hayanaratna 3.11)."""
    out = {"formed": False, "matches": []}
    it = ch.itthasala(lagna_lord, karya_lord)
    if it and ch.weak(lagna_lord) and ch.weak(karya_lord):
        for sig in (lagna_lord, karya_lord):
            for o in ch.lon:
                if (
                    o not in (lagna_lord, karya_lord)
                    and ch.has_dignity(o)
                    and ch.itthasala(sig, o)
                ):
                    out["matches"].append({"form": 1, "significator": sig, "helper": o})
    slow = ch.swifter(lagna_lord, karya_lord)[1]
    if ch.weak(slow):
        helpers = [
            o
            for o in ch.lon
            if o not in (lagna_lord, karya_lord)
            and ch.has_dignity(o)
            and ch.swifter(o, slow)[0] == o
            and ch.itthasala(o, slow)
        ]
        if len(helpers) >= 2:
            out["matches"].append({"form": 2, "significator": slow, "helpers": helpers})
    out["formed"] = bool(out["matches"])
    out["unverified"] = ["'weak' operationalised as fall or enemy domicile"]
    return out


def tambira(ch, lagna_lord, karya_lord):
    """Hayanasindhu (Hayanaratna 3.12)."""
    if (
        ch.itthasala(lagna_lord, karya_lord)
        or (ch.relation(lagna_lord, karya_lord) or {}).get("type") == "isarapha"
    ):
        return {"formed": False}
    for sig in (lagna_lord, karya_lord):
        if not ch.has_dignity(sig):
            continue
        nxt = (sign_of(ch.lon[sig]) + 1) % 12
        for o in ch.lon:
            if (
                o in (lagna_lord, karya_lord)
                or sign_of(ch.lon[o]) != nxt
                or not ch.has_dignity(o)
            ):
                continue
            if ch.swifter(sig, o)[0] != sig:
                continue
            eff = (30.0 - deg_of(ch.lon[sig])) + deg_of(ch.lon[o])
            if eff <= ORBS[sig]:
                return {"formed": True, "giver": sig, "receiver": o, "diff": eff}
    return {"formed": False}


def kuttha(ch, p):
    """TBh 4.29a - strength of one planet."""
    if ch.asc_lon is None:
        return {"formed": False, "evaluable": False}
    ok = ch.has_dignity(p) and ch.house(p) in (1, 4, 7, 10)
    sp = sign_of(ch.lon[p])
    ben = [
        b
        for b in BENEFICS
        if b in ch.lon
        and b != p
        and tajika_aspect(sign_of(ch.lon[b]), sp)[0] is not None
    ]
    mal = [
        m
        for m in MALEFICS
        if m in ch.lon
        and m != p
        and tajika_aspect(sign_of(ch.lon[m]), sp)[0] is not None
    ]
    risen = ch.is_combust(p) is not True
    direct = p not in ch.retro
    return {
        "formed": ok and bool(ben) and not mal and risen and direct,
        "planet": p,
        "benefic_contacts": ben,
        "malefic_contacts": mal,
        "unverified": ["strength by time (kala-bala) not evaluated"],
    }


def duruhpha(ch, p):
    """TBh 4.30 ; ST 2.73-74 (Moon)."""
    r = []
    if ch.is_combust(p):
        r.append("set")
    if p in ch.retro:
        r.append("retrograde")
    sp = sign_of(ch.lon[p])
    mal = [
        m
        for m in MALEFICS
        if m in ch.lon
        and m != p
        and tajika_aspect(sign_of(ch.lon[m]), sp)[0] is not None
    ]
    if mal:
        r.append("malefic contact: " + ",".join(sorted(mal)))
    if ch.house(p) in (6, 8, 12):
        r.append(f"house {ch.house(p)}")
    if DOMICILE_LORD[(sp + 6) % 12] == p:
        r.append("7th from own domicile")
    for o in ch.lon:
        if o != p and FALL_SIGN[o] == sign_of(ch.lon[o]) and ch.itthasala(p, o):
            r.append(f"itthasala with fallen {o}")
    return {
        "formed": bool(r),
        "planet": p,
        "reasons": r,
        "unverified": [
            "mouth/tail of Rahu not evaluated",
            "ST 2.73-74 Moon rules not evaluated",
        ],
    }


def analyze(ch: TajikaChart, lagna_lord, karya_lord):
    """All sixteen configurations for significators L (lagna lord) and K (karya lord)."""
    rel = ch.relation(lagna_lord, karya_lord) or {}
    out = {
        "ikkavala_induvara": ikkavala_induvara(ch, lagna_lord, karya_lord),
        "itthasala": ch.itthasala(lagna_lord, karya_lord),
        "isarapha": rel if rel.get("type") == "isarapha" else None,
        "nakta": nakta(ch, lagna_lord, karya_lord),
        "yamaya": yamaya(ch, lagna_lord, karya_lord),
        "manau": manau(ch, lagna_lord, karya_lord),
        "kamboola": kamboola(ch, lagna_lord, karya_lord),
        "gairi_kamboola": gairi_kamboola(ch, lagna_lord, karya_lord),
        "khallasara": khallasara(ch, lagna_lord, karya_lord),
        "radda": radda(ch, lagna_lord, karya_lord),
        "duhphali_kuttha": duhphali_kuttha(ch, lagna_lord, karya_lord),
        "dutthottha_davira": dutthottha_davira(ch, lagna_lord, karya_lord),
        "tambira": tambira(ch, lagna_lord, karya_lord),
        "kuttha": {p: kuttha(ch, p) for p in (lagna_lord, karya_lord)},
        "duruhpha": {p: duruhpha(ch, p) for p in (lagna_lord, karya_lord)},
    }
    out["unverified_global"] = sorted(ch.unverified)
    return out
