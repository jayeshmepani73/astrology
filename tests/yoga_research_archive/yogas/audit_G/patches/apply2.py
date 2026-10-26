# Pass 2 patches (run AFTER apply.py). Batch G audit.
import re

P = "/workspace/audit_G/repo/astrology/yogas/engine.py"
src = open(P).read()


def replace(name, body):
    global src
    ms = list(re.finditer(rf"\n    def {name}\(self, ctx\):\n", src))
    assert ms, name
    m = ms[-1]
    n = re.search(r"\n    def \w+\(", src[m.end() :])
    end = m.end() + n.start() if n else len(src)
    src = src[: m.start()] + "\n" + body.rstrip() + "\n" + src[end:]


HELP = '''
from astrology.constants import SIGN_LORDS  # noqa: E402
from astrology.utils import get_rashi_aspects  # noqa: E402
# ---- BPHS 27 sthana bala (textual strength) ---------------------------------
# BPHS (Santhanam) 27.34-35: a planet is strong in sthana bala at >= 165
# virupas (Sun, Mercury, Jupiter), 133 (Moon, Venus), 96 (Mars, Saturn).
_BPHS27_STHANA_MIN = {"Sun": 165, "Mercury": 165, "Jupiter": 165,
                      "Moon": 133, "Venus": 133, "Mars": 96, "Saturn": 96}
# Labelled approximation (NOT textual): dignity proxy.
_DIGNITY_PROXY = ("Exalted", "Own", "Own Sign", "Moolatrikona")
STRENGTH_MODE = "bphs27_sthana"   # alternative: "dignity_proxy"

def _gh_sthana_bala(ctx):
    cache = ctx.get("_sthana_bala")
    if cache is None:
        from astrology.strengths.shadbala import ShadbalaCalculator
        pl = {k: v for k, v in ctx["planets"].items()}
        try:
            cache = ShadbalaCalculator(pl, ctx["asc_lon"], 0.0, {}).sthana_bala()["total"]
        except Exception:
            cache = {}
        ctx["_sthana_bala"] = cache
    return cache

def _gh_is_strong(ctx, p, mode=None):
    """Strength per BPHS 27.34-35 sthana bala (default) or dignity proxy."""
    mode = mode or ctx.get("strength_mode", STRENGTH_MODE)
    v = ctx["planets"].get(p)
    if v is None:
        return False
    if mode == "dignity_proxy":
        return get_planet_dignity(p, v) in _DIGNITY_PROXY
    sb = _gh_sthana_bala(ctx).get(p)
    return sb is not None and p in _BPHS27_STHANA_MIN and sb >= _BPHS27_STHANA_MIN[p]

# ---- Moon benefic/malefic: PLUGGABLE (paksha definition researched in
# /workspace/research/moon_paksha/).  ctx["moon_is_benefic"] may be a bool or
# callable(ctx)->bool; else ctx["moon_nature_mode"]: "paksha" (default,
# Shukla = elongation < 180), "ashtami" (90..270), "cache" (engine list).
def _moon_benefic(ctx):
    f = ctx.get("moon_is_benefic")
    if callable(f):
        return bool(f(ctx))
    if f is not None:
        return bool(f)
    mode = ctx.get("moon_nature_mode", "paksha")
    pl = ctx["planets"]
    if mode == "cache" or pl.get("Sun") is None or pl.get("Moon") is None:
        return "Moon" in ctx.get("benefics_cache", ())
    el = (pl["Moon"] - pl["Sun"]) % 360
    if mode == "ashtami":        # translators' gloss (UK, Raman): Shukla 8 .. Krishna 8
        return 90 <= el < 270
    return el < 180              # default: Shukla paksha (moon_paksha/report.md)

def _benefics(ctx):
    out = [b for b in ("Jupiter", "Venus", "Mercury") if b in ctx.get("benefics_cache", ("Jupiter", "Venus", "Mercury"))]
    if _moon_benefic(ctx):
        out.append("Moon")
    return out

# ---- Arudha (BPHS 29.1-5; Jaimini US 1.4.1 Upapada) --------------------------
_CO_LORDS = {7: ("Mars", "Ketu"), 10: ("Saturn", "Rahu")}

def _gh_arudha_sign(ctx, house, co_lord_mode="primary"):
    """BPHS 29.1-3: count from bhava to its lord, same count from lord.
    BPHS 29.4-5: result in same house -> 10th from it; result in 7th ->
    4th from the original house.  Returns None if lord's position unknown.
    co_lord_mode: 'primary' (Mars/Saturn, default) or 'stronger' (BPHS 29.6-7
    "consider the stronger"; tie-break = more planets conjoined, then higher
    degree in sign -- tie-break UNVERIFIED in BPHS text, follows common
    Jaimini commentary practice)."""
    pl = ctx["planets"]
    h_sign = (ctx["asc_sign"] + house - 1) % 12
    lord = SIGN_LORDS[h_sign]
    if co_lord_mode == "stronger" and h_sign in _CO_LORDS:
        cands = [c for c in _CO_LORDS[h_sign] if pl.get(c) is not None]
        if cands:
            def key(c):
                s = get_sign(pl[c])
                n = sum(1 for q, v in pl.items() if q != c and q in
                        ("Sun","Moon","Mars","Mercury","Jupiter","Venus","Saturn","Rahu","Ketu")
                        and v is not None and get_sign(v) == s)
                return (n, pl[c] % 30)
            lord = max(cands, key=key)
    lv = pl.get(lord)
    if lv is None:
        return None
    l_sign = get_sign(lv)
    dist = (l_sign - h_sign) % 12
    ar = (l_sign + dist) % 12
    d = (ar - h_sign) % 12
    if d == 0:
        ar = (h_sign + 9) % 12
    elif d == 6:
        ar = (h_sign + 3) % 12
    return ar
'''
src = src.replace("\n\nclass YogaVerifier", HELP + "\n\nclass YogaVerifier", 1)

# GH 21 -> textual sthana bala
old = """        if h in (1, 4, 7, 10) and get_planet_dignity(p, pl[p]) in ("Exalted", "Own", "Own Sign", "Moolatrikona"):"""
assert old in src
src = src.replace(
    """    # GH 21: one of Jup/Ven/Mer in kendra with sthana-bala.  Proxy for
    # sthana-bala = Exalted/Own/Moolatrikona dignity (text gives no metric).""",
    """    # GH 21: one of Jup/Ven/Mer in kendra "with sthana bala".  Metric per
    # BPHS 27.34-35 (default); ctx["strength_mode"]="dignity_proxy" = labelled
    # approximation.""",
)
src = src.replace(old, """        if h in (1, 4, 7, 10) and _gh_is_strong(ctx, p):""")

replace(
    "_check_upapada",
    '''    def _check_upapada(self, ctx):
        """Upapada Yoga (Jaimini).

        UL = pada of the 12th (Jaimini US 1.4.1), computed per BPHS 29.1-5
        unless ctx["arudhas"]["UL"] is supplied.
        Formed (DB rule): a benefic occupies UL or aspects it by rashi drishti.
        JS 1.4.3: benefic aspect on UL / 2nd-from-UL prevents the evil of 1.4.2.
        JS 1.4.2: malefic in UL or 2nd from UL, or UL in a malefic's sign ->
        loss/renunciation of spouse; the Sun is NOT counted malefic here.
        """
        pl = ctx["planets"]
        ar = (ctx.get("arudhas") or {}).get("UL")
        ul = get_sign(ar) if ar is not None else _gh_arudha_sign(ctx, 12, ctx.get("co_lord_mode", "primary"))
        if ul is None:
            return False
        bens = [b for b in _benefics(ctx) if b in pl]
        mals = [m for m in ctx["malefics_cache"] if m in pl and m not in ("Sun", "Moon")]
        if "Moon" in pl and not _moon_benefic(ctx):
            mals.append("Moon")
        asp = lambda s: set(get_rashi_aspects(s))
        def touch(group, s):
            return [p for p in group if pl.get(p) is not None and
                    (get_sign(pl[p]) == s or get_sign(pl[p]) in asp(s))]
        occ_asp = touch(bens, ul)
        ul2 = (ul + 1) % 12
        mal_aff = [p for p in mals if pl.get(p) is not None and get_sign(pl[p]) in (ul, ul2)]
        if SIGN_LORDS[ul] in mals:
            mal_aff.append("lord:" + SIGN_LORDS[ul])
        protect = bool(touch(bens, ul) or touch(bens, ul2))
        if not occ_asp:
            return False
        return {
            "is_formed": True,
            "ul_sign": ul,
            "benefics": occ_asp,
            "malefic_affliction": mal_aff,
            "benefic_protection": protect,
            "note": "UL per BPHS 29.1-5; JS 1.4.2 affliction cancelled by JS 1.4.3 when benefic_protection.",
        }''',
)

replace(
    "_check_saraswati_nadi",
    '''    def _check_saraswati_nadi(self, ctx):
        """Saraswati Yoga - Phaladeepika 6.26 (V. Subrahmanya Sastri 1950).

        (1) Venus, Jupiter and Mercury EACH in a kendra, trikona or the 2nd; AND
        (2) Jupiter in exaltation, own or a friendly sign; AND
        (3) Jupiter "possesses strength": BPHS 27.34-35 sthana bala >= 165
            (ctx["strength_mode"]="dignity_proxy" = labelled approximation).
        No dignity condition on Venus/Mercury in the text.
        """
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        details = {}
        for p in ("Jupiter", "Venus", "Mercury"):
            if pl.get(p) is None:
                return False
            h = get_house_num_from_lagna(get_sign(pl[p]), asc)
            if h not in (1, 4, 7, 10, 5, 9, 2):
                return False
            details[p] = {"house": h}
        dig = get_planet_dignity("Jupiter", pl["Jupiter"])
        if dig not in ("Exalted", "Moolatrikona", "Own", "Friend", "GreatFriend"):
            return False
        if not _gh_is_strong(ctx, "Jupiter"):
            return False
        details["Jupiter"]["dignity"] = dig
        return {
            "planets": details,
            "is_formed": True,
            "strength_mode": ctx.get("strength_mode", STRENGTH_MODE),
            "note": "Phaladeepika 6.26.",
        }''',
)

replace(
    "_check_pushkala_bharadvaja",
    '''    def _check_pushkala_bharadvaja(self, ctx):
        """Pushkala Yoga.  Bharadvaja Hora text: searched, not found.
        Default = Phaladeepika 6.19 (Sastri tr.):
          (1) lord of Moon-sign conjoined with lagna lord; AND
          (2) that lord in a kendra OR in the sign of an adhimitra (compound
              GreatFriend); AND
          (3) a strong planet aspects the lagna (Sanskrit "kascid balavan";
              graha drishti BPHS 26; strength = BPHS 27.34-35 sthana bala).
              ALT ctx["pushkala_aspector"]="benefic": Sastri's English
              "a benefic planet possessing strength".
        NB: it is the Moon-sign LORD (janmesa) that joins the lagna lord,
        not the Moon (PD 6.19 "janmese sahite vilagnapatina").
        ALT ctx["pushkala_reading"]="raman": Raman 300 Combinations #26 -
          Moon-dispositor (with LL) in kendra/adhimitra sign aspecting
          lagna; powerful planet IN lagna ("raman_optional": last node
          optional, as Raman's own example chart lacks it).
        ALT "hora_sara": Hora Sara 21.12 - dispositor in a friendly kendra
          with LL, itself aspecting lagna and strong.
        Benefic Moon = pluggable (ctx["moon_is_benefic"]).
        """
        from astrology.horoscope.relationships import compound_relation
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        moon = pl.get("Moon")
        if moon is None or pl.get(ll) is None:
            return False
        disp = SIGN_LORDS[get_sign(moon)]
        if pl.get(disp) is None:
            return False
        d_sign = get_sign(pl[disp])
        d_house = get_house_num_from_lagna(d_sign, asc)
        host = SIGN_LORDS[d_sign]
        adhimitra = host != disp and compound_relation(disp, host, pl) == "GreatFriend"
        place_ok = d_house in (1, 4, 7, 10) or adhimitra
        reading = ctx.get("pushkala_reading", "phaladeepika")
        if reading == "phaladeepika":
            if get_sign(pl[ll]) != d_sign or not place_ok:
                return False
            pool = _benefics(ctx) if ctx.get("pushkala_aspector") == "benefic" else list(_BPHS27_STHANA_MIN)
            aspectors = [b for b in pool
                         if _gh_aspects(ctx, b, asc) and _gh_is_strong(ctx, b)]
            if not aspectors:
                return False
            return {"is_formed": True, "reading": "Phaladeepika 6.19",
                    "dispositor": disp, "aspectors": aspectors}
        if reading == "hora_sara":
            # Hora Sara 21.12 (Santhanam): Moon-sign lord in a friendly kendra
            # with the lagna lord, aspecting lagna; dispositor strong.
            from astrology.utils import get_sign_relationship_for_planet
            rel = get_sign_relationship_for_planet(disp, d_sign)
            if (get_sign(pl[ll]) != d_sign or d_house not in (1, 4, 7, 10)
                    or rel not in ("friend", "own") or not _gh_aspects(ctx, disp, asc)
                    or not _gh_is_strong(ctx, disp)):
                return False
            return {"is_formed": True, "reading": "Hora Sara 21.12", "dispositor": disp}
        # Raman #26
        if get_sign(pl[ll]) != d_sign or not place_ok or not _gh_aspects(ctx, disp, asc):
            return False
        strong_in_lagna = [p for p in _BPHS27_STHANA_MIN if pl.get(p) is not None
                           and get_sign(pl[p]) == asc and _gh_is_strong(ctx, p)]
        if not strong_in_lagna and reading != "raman_optional":
            return False
        return {"is_formed": True, "reading": "Raman 300 #26", "dispositor": disp,
                "strong_in_lagna": strong_in_lagna}''',
)

replace(
    "_check_garga_raja_sun9_leo",
    '''    def _check_garga_raja_sun9_leo(self, ctx):
        """Garga Hora 27 (Santhanam): Sun in Leo in the 9th (=> Sagittarius
        lagna) kills co-born; IF one survives, the native becomes a king.
        So the royal result is CONDITIONAL.  The unconditional Sun-in-Leo
        rajayoga is GH 54(a): Sun in Leo in the 10th (field gh54a)."""
        sun = ctx["planets"].get("Sun")
        if sun is None or get_sign(sun) != 4:
            return False
        h = get_house_num_from_lagna(4, ctx["asc_sign"])
        if h != 9:
            return False
        return {
            "is_formed": True,
            "status": "Conditional",
            "arishta": "GH 27: co-born die",
            "condition": "royal result only if a co-born survives",
            "note": "GH 27; see GH 54(a) (Sun in Leo in 10th) for rajayoga.",
        }''',
)

# 0-degree / missing-planet truthiness bugs
METHODS = [
    "_check_vishesha_raja_garga",
    "_check_garga_mula_raja",
    "_check_kashyapa_dhana",
    "_check_dharma_karma_saptarishi",
    "_check_suki_nadi",
    "_check_garga_sun_9th_leo_new",
]
VARS = "rahu|sat|mer|jup|ven|mon|mar|sun|saturn|venus|moon|mars|jupiter|mercury"
for name in METHODS:
    m = list(re.finditer(rf"\n    def {name}\(self, ctx\):\n", src))[-1]
    n = re.search(r"\n    def \w+\(", src[m.end() :])
    end = m.end() + n.start()
    body = src[m.start() : end]
    body = re.sub(rf"\bnot ({VARS})\b(?!\()", r"\1 is None", body)
    body = re.sub(rf"\bif ({VARS}) and\b", r"if \1 is not None and", body)
    src = src[: m.start()] + body + src[end:]
old = """        l11 = get_house_lord(11, ctx["asc_sign"])
        h = get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l11, 0)), ctx["asc_sign"]
        )"""
assert old in src
src = src.replace(
    old,
    """        l11 = get_house_lord(11, ctx["asc_sign"])
        if ctx["planets"].get(l11) is None:
            return False
        h = get_house_num_from_lagna(
            get_sign(ctx["planets"][l11]), ctx["asc_sign"]
        )""",
)
open(P, "w").write(src)
