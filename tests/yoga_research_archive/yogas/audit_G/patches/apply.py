import re
import sys

P = "/workspace/audit_G/repo/astrology/yogas/engine.py"
src = open(P).read()


def replace(name, body):
    global src
    ms = list(re.finditer(rf"\n    def {name}\(self, ctx\):\n", src))
    m = ms[-1] if ms else None
    assert m, name
    n = re.search(r"\n    def \w+\(", src[m.end() :])
    end = m.end() + n.start() if n else len(src)
    src = src[: m.start()] + "\n" + body.rstrip() + "\n" + src[end:]


H = """
def _gh_house(ctx, p):
    v = ctx["planets"].get(p)
    if v is None:
        return None
    return get_house_num_from_lagna(get_sign(v), ctx["asc_sign"])
"""
SEVEN = '["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]'

replace(
    "_check_garga_arishta_rahu_moon",
    '''    def _check_garga_arishta_rahu_moon(self, ctx):
        """Arishta (Garga Hora, Santhanam ed., sutras 8, 9, 10, 18; 14 = disease).

        GH 8 : Rahu in lagna, Moon in 6th or 9th -> death within 20 days.
        GH 9 : Rahu in 4th, Moon in any kendra -> death within 20 days.
        GH 10: Rahu in 7th, Moon in lagna -> death in 10th year.
        GH 18: Rahu in lagna or 8th aspected by the Moon (Moon's only full
               graha drishti is the 7th, i.e. Moon in 7th / 2nd) -> instant.
        GH 14: Rahu in lagna & Moon in 6th, or both in 6th -> disease (not death).
        A bare Rahu-Moon conjunction is NOT a Garga arishta.
        """
        hr = _gh_house(ctx, "Rahu")
        hm = _gh_house(ctx, "Moon")
        if hr is None or hm is None:
            return False
        rules = []
        if hr == 1 and hm in (6, 9):
            rules.append("GH 8: death within 20 days")
        if hr == 4 and hm in (1, 4, 7, 10):
            rules.append("GH 9: death within 20 days")
        if hr == 7 and hm == 1:
            rules.append("GH 10: death in 10th year")
        if (hr == 1 and hm == 7) or (hr == 8 and hm == 2):
            rules.append("GH 18: instant death")
        if (hr == 1 and hm == 6) or (hr == 6 and hm == 6):
            rules.append("GH 14: disease (rectum/digestion/limb)")
        if not rules:
            return False
        return {
            "is_formed": True,
            "status": "Arishta",
            "rules": rules,
            "note": "Rahu-Moon arishta per Garga Hora; check bhanga (GH 20-25).",
        }''',
)

replace(
    "_check_chatra_garga",
    f'''    def _check_chatra_garga(self, ctx):
        """Chatra Yoga (Garga Hora sutra 32, Santhanam ed.): all (seven) planets
        only in the 1st, 2nd, 7th and 12th. Nodes not counted by default;
        ctx["chatra_include_nodes"]=True is the alternate reading."""
        ps = {SEVEN} + (["Rahu", "Ketu"] if ctx.get("chatra_include_nodes") else [])
        for p in ps:
            h = _gh_house(ctx, p)
            if h is None or h not in (1, 2, 7, 12):
                return False
        return True''',
)

replace(
    "_check_garga_dhana_4planets",
    '''    def _check_garga_dhana_4planets(self, ctx):
        """Dhana Yoga (Garga Hora sutra 52): Saturn in Aquarius, Mars in
        Capricorn, Moon in Aries, Sun in the 2nd house."""
        pl = ctx["planets"]
        if any(pl.get(p) is None for p in ("Saturn", "Mars", "Moon", "Sun")):
            return False
        if not (get_sign(pl["Saturn"]) == 10 and get_sign(pl["Mars"]) == 9
                and get_sign(pl["Moon"]) == 0 and _gh_house(ctx, "Sun") == 2):
            return False
        return {"is_formed": True, "note": "GH 52: paternal or self-earned wealth."}''',
)

ARC = '''
def _gh_between(ctx, start_p, end_p, others):
    """True if every planet in `others` lies on the zodiacal arc running
    forward from start_p to end_p (exclusive), by longitude."""
    pl = ctx["planets"]
    a = pl[start_p] % 360
    span = (pl[end_p] - a) % 360
    for p in others:
        if pl.get(p) is None:
            return False
        d = (pl[p] - a) % 360
        if not (0 < d < span):
            return False
    return True
'''
replace(
    "_check_garga_raja_jup_ven12",
    '''    def _check_garga_raja_jup_ven12(self, ctx):
        """Rajayoga (Garga Hora sutra 55): Jupiter in lagna, Venus in 12th, and
        the other planets (Sun, Moon, Mars, Mercury, Saturn) held between them,
        i.e. longitudinally after Venus and before Jupiter (Santhanam's note)."""
        if _gh_house(ctx, "Jupiter") != 1 or _gh_house(ctx, "Venus") != 12:
            return False
        if not _gh_between(ctx, "Venus", "Jupiter",
                           ["Sun", "Moon", "Mars", "Mercury", "Saturn"]):
            return False
        return {"is_formed": True, "note": "GH 55 Rajayoga."}''',
)

replace(
    "_check_garga_raja_jup8_ven3",
    '''    def _check_garga_raja_jup8_ven3(self, ctx):
        """Rajayoga (Garga Hora sutra 56): Jupiter in 8th, Venus in 3rd, all
        other planets between them (zodiacal arc Venus -> Jupiter)."""
        if _gh_house(ctx, "Jupiter") != 8 or _gh_house(ctx, "Venus") != 3:
            return False
        if not _gh_between(ctx, "Venus", "Jupiter",
                           ["Sun", "Moon", "Mars", "Mercury", "Saturn"]):
            return False
        return {"is_formed": True, "note": "GH 56: becomes a king."}''',
)

replace(
    "_check_garga_raja_libra",
    '''    def _check_garga_raja_libra(self, ctx):
        """Rajayoga (Garga Hora sutras 57-58): Libra lagna, Saturn in Libra,
        Jupiter in Taurus, Moon in Gemini, Mars in Capricorn, Venus in Leo,
        Mercury and Sun in Virgo. GH 59: same chart carries Balarishta
        in the 8th or 12th year."""
        if ctx["asc_sign"] != 6:
            return False
        need = {"Saturn": 6, "Jupiter": 1, "Moon": 2, "Mars": 9,
                "Venus": 4, "Mercury": 5, "Sun": 5}
        pl = ctx["planets"]
        for p, s in need.items():
            if pl.get(p) is None or get_sign(pl[p]) != s:
                return False
        return {"is_formed": True,
                "balarishta": "GH 59: danger in 8th or 12th year",
                "note": "GH 57-58 Rajayoga."}''',
)

replace(
    "_check_garga_raja_moon_sat2_jup_ari",
    '''    def _check_garga_raja_moon_sat2_jup_ari(self, ctx):
        """Rajayoga (Garga Hora sutra 35): Moon and Saturn in 2nd, Jupiter in
        Aries, Rahu with Venus in the 10th. Lagna is not fixed by the text."""
        if _gh_house(ctx, "Moon") != 2 or _gh_house(ctx, "Saturn") != 2:
            return False
        jup = ctx["planets"].get("Jupiter")
        if jup is None or get_sign(jup) != 0:
            return False
        if _gh_house(ctx, "Rahu") != 10 or _gh_house(ctx, "Venus") != 10:
            return False
        return {"is_formed": True, "note": "GH 35 Rajayoga."}''',
)

replace(
    "_check_garga_shubha_jiva_lagna",
    '''    def _check_garga_shubha_jiva_lagna(self, ctx):
        """Shubha Yoga (Garga Hora sutras 64-65): Jupiter in lagna while the
        sutra-63 short-life yoga (Mars 7th + Venus 8th + Sun 9th) is absent.
        No benefic conjunction is required by the text."""
        if _gh_house(ctx, "Jupiter") != 1:
            return False
        if (_gh_house(ctx, "Mars") == 7 and _gh_house(ctx, "Venus") == 8
                and _gh_house(ctx, "Sun") == 9):
            return False
        return {"is_formed": True, "note": "GH 64-65 auspicious yoga."}''',
)

replace(
    "_check_surya_vyaya_daridra_garga",
    '''    def _check_surya_vyaya_daridra_garga(self, ctx):
        """Surya-Vyaya Daridra (Garga Hora sutra 33, second clause): the
        Vishesha-raja configuration (Venus in lagna, Mercury in 12th, a malefic
        in 2nd) with the Sun in the 12th gives penury instead of Rajayoga.
        Malefics for the 2nd: Mars, Saturn, Rahu, Ketu (Sun is in the 12th)."""
        if _gh_house(ctx, "Venus") != 1 or _gh_house(ctx, "Mercury") != 12:
            return False
        if _gh_house(ctx, "Sun") != 12:
            return False
        return any(_gh_house(ctx, m) == 2 for m in ("Mars", "Saturn", "Rahu", "Ketu"))''',
)

replace(
    "_check_kantaka_nadi",
    '''    def _check_kantaka_nadi(self, ctx):
        """Kantaka / Mullu Yoga (Nadi; per DB definition): Mars and Ketu in the
        same sign. Primary Nadi verse not verifiable."""
        m = ctx["planets"].get("Mars")
        k = ctx["planets"].get("Ketu")
        if m is None or k is None or get_sign(m) != get_sign(k):
            return False
        return {"is_formed": True, "status": "Arishta",
                "note": "Mars-Ketu conjunction (Mullu = thorn)."}''',
)

replace(
    "_check_dharma_karmadhipati_bhrigu",
    '''    def _check_dharma_karmadhipati_bhrigu(self, ctx):
        """Dharma-Karmadhipati (Bhrigu Nandi Nadi, per DB): Jupiter (dharma
        karaka) and Saturn (karma karaka) conjunct, in opposition, or in mutual
        aspect. Primary BNN text unverifiable (R.G. Rao digest only)."""
        pl = ctx["planets"]
        j, s = pl.get("Jupiter"), pl.get("Saturn")
        if j is None or s is None:
            return False
        d = (get_sign(s) - get_sign(j)) % 12
        if d == 0:
            link = "Conjunction"
        elif d == 6:
            link = "Opposition"
        elif has_mutual_aspect("Jupiter", "Saturn", pl):
            link = "Mutual Aspect"
        else:
            return False
        return {"link": link, "is_formed": True,
                "note": "Jupiter-Saturn link (BNN dharma-karma)."}''',
)

replace(
    "_check_vahan",
    '''    def _check_vahan(self, ctx):
        """Jaimini 4th-from-Karakamsa 'prasada' rule (JS Adh.1 Pada 2, approx.
        sutras 45-50; BPHS Karakamsa ch. vv.33-35): Moon and Venus occupying
        or aspecting (rashi drishti) the 4th from Karakamsa, or an exalted
        planet there, gives palatial residence/comforts. Saturn/Rahu/Ketu only
        change the building material; they do NOT cancel."""
        from astrology.utils import get_rashi_aspects
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        d9_ak = ctx.get("charts", {}).get("D9", {}).get(ak)
        if not ak or d9_ak is None:
            return False
        fourth = (int(d9_ak / 30) + 3) % 12
        pl = ctx["planets"]
        def infl(p):
            if pl.get(p) is None:
                return False
            s = get_sign(pl[p])
            return s == fourth or fourth in get_rashi_aspects(s)
        if infl("Moon") and infl("Venus"):
            return True
        for p, v in pl.items():
            if v is not None and get_sign(v) == fourth and get_planet_dignity(p, v) == "Exalted":
                return True
        return False''',
)

src = src.replace("\nclass YogaVerifier", H + ARC + "\n\nclass YogaVerifier", 1)
assert "_gh_between" in src.split("class YogaVerifier")[0]
open(P, "w").write(src)

# ---- Arishta-bhanga (GH 20, 21, 22, 24, 25) attached to Garga arishtas ----
src = open(P).read()
BH = '''
_GH_DRISHTI = {"Sun": (7,), "Moon": (7,), "Mercury": (7,), "Venus": (7,),
               "Mars": (4, 7, 8), "Jupiter": (5, 7, 9), "Saturn": (3, 7, 10)}
# BPHS 26 graha drishti (full aspects). Nodes: no drishti assigned (alternate:
# 5/7/9 per some schools - not adopted).

def _gh_aspects(ctx, src_p, target_sign):
    v = ctx["planets"].get(src_p)
    if v is None or src_p not in _GH_DRISHTI:
        return False
    return ((target_sign - get_sign(v)) % 12) + 1 in _GH_DRISHTI[src_p]

def _gh_arishta_bhanga(ctx):
    """Garga Hora (Santhanam) arishta-cancellers. Returns list of sutras met."""
    pl, asc, out = ctx["planets"], ctx["asc_sign"], []
    hj = _gh_house(ctx, "Jupiter")
    # GH 20: Jupiter in kendra/kona, or in own/exalt sign that is the lagna
    if hj is not None and (hj in (1, 4, 7, 10, 5, 9) or (hj == 1 and get_sign(pl["Jupiter"]) in (8, 11, 3))):
        out.append("GH 20")
    # GH 21: one of Jup/Ven/Mer in kendra with sthana-bala.  Proxy for
    # sthana-bala = Exalted/Own/Moolatrikona dignity (text gives no metric).
    for p in ("Jupiter", "Venus", "Mercury"):
        h = _gh_house(ctx, p)
        if h in (1, 4, 7, 10) and get_planet_dignity(p, pl[p]) in ("Exalted", "Own", "Own Sign", "Moolatrikona"):
            out.append("GH 21"); break
    # GH 22: Saturn in 1/3/6 AND in Libra/Aquarius/Capricorn
    hs = _gh_house(ctx, "Saturn")
    if hs in (1, 3, 6) and get_sign(pl["Saturn"]) in (6, 10, 9):
        out.append("GH 22")
    # GH 24: Sun in Leo or Aries, that sign being the 6th/11th, aspected by a
    # friend (Moon/Mars/Jupiter, BPHS 3). Alternate: Leo in any house.
    sun = pl.get("Sun")
    if sun is not None and get_sign(sun) in (4, 0) and _gh_house(ctx, "Sun") in (6, 11):
        if any(_gh_aspects(ctx, f, get_sign(sun)) for f in ("Moon", "Mars", "Jupiter")):
            out.append("GH 24")
    # GH 25: Rahu in lagna in Aries/Taurus/Cancer aspected by a benefic
    r = pl.get("Rahu")
    if r is not None and _gh_house(ctx, "Rahu") == 1 and get_sign(r) in (0, 1, 3):
        if any(_gh_aspects(ctx, b, get_sign(r)) for b in ("Jupiter", "Venus", "Mercury", "Moon")):
            out.append("GH 25")
    return out
'''
src = src.replace("\n\nclass YogaVerifier", BH + "\n\nclass YogaVerifier", 1)
# attach to rahu/moon (last def) and mars/jup
src = src.replace(
    """            "rules": rules,
            "note": "Rahu-Moon arishta per Garga Hora; check bhanga (GH 20-25).",""",
    """            "rules": rules,
            "bhanga": _gh_arishta_bhanga(ctx),
            "mother_excepted": (hr == 4 and hm in (1, 7, 10)),
            "note": "Rahu-Moon arishta per Garga Hora; bhanga lists GH 20-25 cancellers met.",""",
)
i = src.rfind("def _check_garga_arishta_mars_jup(")
j = src.find('"note": "Mars-Jupiter exchange. Conflicting energies per Garga.",', i)
assert j > 0
src = (
    src[:j]
    + '"bhanga": _gh_arishta_bhanga(ctx),\n                "note": "GH 6: death at 12 (bhanga lists GH 20-25 cancellers met).",'
    + src[
        j + len('"note": "Mars-Jupiter exchange. Conflicting energies per Garga.",') :
    ]
)
open(P, "w").write(src)
