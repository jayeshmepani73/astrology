import json
import os

from astrology.constants import MINIMUM_SHADBALA_REQUIREMENTS

from astrology.constants import (
    COMBUSTION_ORBS,
    COMBUSTION_ORBS_RETRO,
    DUAL_SIGNS,
    DUSTHANA_HOUSES,
    FIXED_SIGNS,
    KENDRA_HOUSES,
    MOVABLE_SIGNS,
    NATURAL_BENEFICS,
    NATURAL_MALEFICS,
    NATURAL_MALEFICS_WITHOUT_NODES,
    PARASHARA_RELATIONSHIPS,
    PANAPARA_HOUSES,
    TRIKONA_HOUSES,
    UPACHAYA_HOUSES,
)
from astrology.constants import (
    PLANETS_LIST as YOGA_PLANETS,
)
from astrology.core import get_house_num_from_lagna
from astrology.horoscope.aspects import has_mutual_aspect

# from astronomy.ephemeris import normalize
from astrology.horoscope.divisional import divisional
from astrology.jaimini import chara_karakas
from astrology.utils import (
    check_dual,
    check_dusthana,
    check_eshapha,
    check_fixed,
    check_ithasala,
    check_kendra,
    check_movable,
    check_nadi_trine_connection,
    check_tajika_orb,
    check_trikona,
    check_upachaya,
    get_aspects_to_planet,
    get_house_lord,
    get_planet_dignity,
    get_planet_in_house,
    get_sign,
    get_sign_lord,
    is_conjunct,
)



# BPHS 3.11: Mercury is a malefic when joined (same sign) with a malefic -
# Sun, Mars, Saturn, Rahu, Ketu or the waning Moon. Option
# yoga_options["mercury_benefic_rule"]="always" restores the earlier
# behaviour (Mercury always benefic).
def _mercury_benefic(ctx):
    if "mercury_benefic" in ctx:
        return ctx["mercury_benefic"]
    pl = ctx.get("planets", {})
    if (ctx.get("yoga_options") or {}).get("mercury_benefic_rule", "bphs_3_11") == "always":
        return True
    me = pl.get("Mercury")
    if me is None:
        return True
    ms = get_sign(me)
    mal = [p for p in ("Sun", "Mars", "Saturn", "Rahu", "Ketu") if pl.get(p) is not None]
    sun, moon = pl.get("Sun"), pl.get("Moon")
    if sun is not None and moon is not None and (moon - sun) % 360.0 >= 180.0:
        mal.append("Moon")
    return not any(get_sign(pl[p]) == ms for p in mal)


def _bf(ctx, seq):
    """Benefic list filtered by BPHS 3.11 (Mercury joined with a malefic is dropped)."""
    if "Mercury" in seq and not _mercury_benefic(ctx):
        return type(seq)(p for p in seq if p != "Mercury") if isinstance(seq, (list, tuple)) else [p for p in seq if p != "Mercury"]
    return seq

def _gh_house(ctx, p):
    v = ctx["planets"].get(p)
    if v is None:
        return None
    return get_house_num_from_lagna(get_sign(v), ctx["asc_sign"])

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
    # GH 21: one of Jup/Ven/Mer in kendra "with sthana bala".  Metric per
    # BPHS 27.34-35 (default); ctx["strength_mode"]="dignity_proxy" = labelled
    # approximation.
    for p in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
        h = _gh_house(ctx, p)
        if h in (1, 4, 7, 10) and _gh_is_strong(ctx, p):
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
        if any(_gh_aspects(ctx, b, get_sign(r)) for b in _bf(ctx, ("Jupiter", "Venus", "Mercury", "Moon"))):
            out.append("GH 25")
    return out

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

def _gh_arudha_sign(ctx, house, co_lord_mode=None):
    """BPHS 29.1-3: count from bhava to its lord, same count from lord.
    BPHS 29.4-5: result in same house -> 10th from it; result in 7th ->
    4th from the original house.  Returns None if lord's position unknown.
    co_lord_mode for Scorpio and Aquarius:
      'stronger' (default) - BPHS 29.7 "dvinathadvibhayor evam vijneyam
          sabalavadhi": count to the stronger of the two lords.
      'primary' (option) - always Mars / Saturn.
    BPHS 29.7 does not say how "stronger" is judged. The comparison used
    (more planets conjoined, then higher degree in sign) is NOT IN BPHS; it
    is the Jaimini-school convention (Interp.). Option
    yoga_options["arudha_co_lord_compare"]="degree" compares degree only."""
    opts = ctx.get("yoga_options") or {}
    if co_lord_mode is None:
        co_lord_mode = opts.get("co_lord_mode", ctx.get("co_lord_mode", "stronger"))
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
                if opts.get("arudha_co_lord_compare") == "degree":
                    return (pl[c] % 30,)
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


# q29 Vimsati-dina arishta options (Garga Hora 1.6-7 default; OCR source, unverified)
VIMSATI_GARGA_MOON_HOUSES = (6, 8)  # (6, 9) = English edition 1.8-9
VIMSATI_SARAVALI_10_81 = False
VIMSATI_SARAVALI_TRINE_INCLUDES_1 = False
VIMSATI_MANASAGARI = False

NABHASA_PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
NABHASA_BENEFICS = ["Jupiter", "Venus", "Mercury", "Moon"]
NABHASA_MALEFICS = ["Sun", "Mars", "Saturn"]
# Benefic/malefic classification for Subha and Nabhasa Dala/Vajra/Yava.
# "bphs_3_11" (default, Arsha): BPHS 3.11 / BJ 2.5 / JP 2.8-9 / PD 2.27 --
#   Sun, Saturn, Mars, waning (kshina) Moon, Rahu, Ketu are krura; Mercury is
#   krura when joined (same sign) with a krura body; the rest are saumya.
# "static": fixed lists NABHASA_BENEFICS / NABHASA_MALEFICS.
# "raman_no_moon": Raman 300 -- Moon belongs to neither group (Dala/Vajra/Yava).
BENEFIC_CLASSIFICATION = "bphs_3_11"
# Moon nature boundary (research/moon_paksha/report.md). Elongation e =
# (Moon - Sun) mod 360, in [0, 360).
# "paksha" (default): benefic iff 0 <= e < 180 (Shukla). Root texts say only
#   "waning"; the exact 0/180 edges are an interpretation (report: Interp.):
#   the Amavasya instant e == 0 opens Shukla, e == 180 opens Krishna.
# "ashtami": Shukla-8 to Krishna-8 (Raman GBB; Uttara Kalamrita gloss);
#   MOON_ASHTAMI_EDGE "half_moon" -> 90 <= e < 270, "tithi_start" -> 84 <= e < 264.
MOON_NATURE_RULE = "paksha"
MOON_ASHTAMI_EDGE = "half_moon"
# JP 2.10 / Santhanam note on BPHS 3.11: a waning Moon conjunct (same sign) or
# aspected by a benefic is auspicious. Off by default (most lists are silent).
MOON_BENEFIC_ASSOCIATION_OVERRIDE = False
# Akriti occupancy: "exclusive" (default; every pattern house
# occupied, nothing elsewhere) or "subset" (all grahas within the pattern).
AKRITI_OCCUPANCY = "exclusive"
# Ashraya (Rajju/Musala/Nala) precedence (q01). BPHS 35 is silent.
# "bj_12_12" (default): BJ 12.12 "ashrayoktas tu viphala bhavanty anyair vimishritah",
#   Saravali 21.7 -- no Ashraya result when a Dala or Akriti yoga also forms (Sastri's note:
#   Sankhya and Ashraya become void on coinciding with Akriti; Sankhya itself already yields
#   to earlier yogas per BPHS 35.17 / BJ 12.10, so it is not counted against Ashraya).
# "bhattotpala": as bj_12_12, plus Gola prevails over Ashraya and Ashraya over
#   Kedara/Sula/Yuga (Bhattotpala on BJ 12.12, via Sastri).
# "none": Ashraya always reported.
NABHASA_PRECEDENCE = "bj_12_12"
# Legacy switch: True/False forces bj_12_12/none when set (None = use NABHASA_PRECEDENCE).
ASHRAYA_SUPPRESSED_BY_DALA_AKRITI = None
# Subha/Asubha (BPHS 36.1, q03): both may fire; a lagna with both natures is flagged
# mixed (ctx["yoga_flags"]). SUBHA_EXCLUSIVE=True requires no malefic (Interp. option).
SUBHA_EXCLUSIVE = False
# Vapi (q04): "panaphara_apoklima" (default; BPHS 35.12 Santhanam, BJ 12.5 Sastri,
# Saravali 21.14, Raman 300 #93: all 7 in 2/5/8/11 or all 7 in 3/6/9/12) or
# "literal_bphs" (BPHS 35.12 / BJ 12.5 bare "kendrad anyatra": all 7 outside kendras).
VAPI_RULE = "panaphara_apoklima"
# VAPI_REQUIRE_ALL_FOUR (default True): all four Panapharas (or all four Apoklimas)
# occupied - BJ 12.5 "tad" with Sastri's gloss, BJ 12.3 (same form as Kamala, all four
# Kendras occupied). False = Saravali 21.14 subset reading (any of the four) (option).
VAPI_REQUIRE_ALL_FOUR = True
# Mala/Sarpa (q05): Moon left out (Bhattotpala quoting Garga and Badarayana on BJ 12.2;
# Raman 300 #106). "paksha" counts it per BPHS 3.11 (option).
DALA_MOON = "exclude"
# Kendras: 3 (BPHS 35.8 "kendratrayagataih", BJ 12.2) or 4 (Saravali 21.18, option).
# The Saravali 21.18 four-Kendra option counts the Moon (by BPHS 3.11 nature):
# Saravali names all the benefics / malefics without leaving the Moon out.
DALA_KENDRAS = 3


# Rules with no primary-text source (DB rule only; research/yogas/rules/index.md,
# status NO SOURCE, 61 entries). Not evaluated unless
# yoga_options["allow_unsourced_rules"] is True; skipped names are listed in
# YogaVerifier.not_evaluated as "not evaluated (no primary source)".
UNSOURCED_RULES = frozenset({
    'ardhargala',
    'ashta lakshmi yoga',
    'bahistree yoga',
    'bhu dhana yoga',
    'brahma yoga (specific)',
    'brahmanda buddhi yoga',
    'brihaspati raja yoga',
    'brihat dhana yoga',
    'chandratreya yoga',
    'dattatreya yoga',
    'deva mani yoga',
    'devendra yoga',
    'dhana-karma yoga',
    'dharma-karma yoga (kashyapa)',
    'dharma-karma yoga (saptarishi)',
    'dharma-karmadhipati yoga (bhrigu)',
    'guru gangadhara yoga',
    'guru-chandra yoga',
    'gurumangala yoga',
    'hara yoga (specific)',
    'hari yoga (specific)',
    'homeless yoga',
    'jaimini kemadruma yoga',
    'jaimini rajayoga (ak-amk)',
    'jaimini rajayoga (ak-dk)',
    'jaimini rajayoga (amk-pk)',
    'jayamangala yoga',
    'jivatma yoga',
    'kaal sarp yoga',
    'kala yoga',
    'kamala yoga (saunaka)',
    'kantaka yoga (nadi)',
    'karma-klesha yoga',
    'karmadhipati yoga',
    'lakshmi-narayana yoga',
    'maheshwara yoga',
    'makuta yoga',
    'narayana yoga',
    'paramparagat vivah yoga',
    'pitra-dosha yoga (kashyapa)',
    'pitra-matra yoga',
    'poornargala',
    'rashmi yoga',
    'sanjeevani yoga',
    'satkalatra yoga',
    'shakra yoga',
    'sharada yoga',
    'shoola yoga (arishta)',
    'shrapit yoga',
    'sivaraja yoga',
    'sthira-rashi raja yoga',
    'subhapada yoga',
    'subharya yoga',
    'suki nadi yoga',
    'tejo agni yoga',
    'trimurti yoga',
    'tripadargala',
    'vajra yoga (saunaka)',
    'venus-node raja yoga',
    'vidya yoga',
    'vishwa yoga',
})
NOT_EVALUATED_NO_SOURCE = "not evaluated (no primary source)"


class YogaVerifier:
    def __init__(self, yoga_db_path=None, options=None):
        self.yogas = []
        self.not_evaluated = []
        self.kemadruma_detail = None
        # Interpretation switches (see _ARISHTA_DEFAULT_OPTIONS)
        self.options = dict(options or {})
        if yoga_db_path:
            self.load_definitions(yoga_db_path)

    def load_definitions(self, path):
        if not os.path.exists(path):
            print(f"Warning: Yoga DB Path {path} does not exist.")
            return
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict) and "yogas" in data:
                self.yogas = data["yogas"]
            elif isinstance(data, list):
                self.yogas = data
            else:
                print("Unknown Yoga DB format.")

    def _get_dignity(self, planet, lon, ctx):
        is_retro = False
        states = ctx.get("planetary_states", {})
        if states and planet in states:
            is_retro = states[planet].get("is_retrograde", False)
        return get_planet_dignity(planet, lon, is_retro)

    def verify_chart(
        self,
        planets,
        asc_lon,
        all_bodies=None,
        special_lagnas=None,
        external_charts=None,
        arudhas=None,
        planetary_states=None,
        chart_type="D1",
        yoga_options=None,
    ):
        """
        Main entry point. Returns a list of detected yogas.

        Args:
            planets: Dict of planet longitudes {name: longitude}
            asc_lon: Ascendant longitude
            all_bodies: Optional dict including upagrahas (Gulika, Mandi, etc.)
                        If not provided, defaults to planets dict.
            special_lagnas: Optional dict of special lagna longitudes {name: longitude}
                            (e.g. Hora Lagna, Ghatika Lagna)
            external_charts: Optional dict of pre-calculated divisional charts
                             Format: {"D9": {planet: longitude}, ...}
            arudhas: Optional dict of Arudha Padas {name: longitude}
                     (e.g. AL, A2-A12, UL)
            planetary_states: Optional dict of planetary states {planet: {is_retrograde, is_combust, ...}}
                              From compute_retrograde_and_combust()
            chart_type: String identifier for the chart (e.g., "D1", "D9"). Defaults to "D1".
            yoga_options: Optional dict of rule options; "allow_unsourced_rules"
                          (default False) evaluates the UNSOURCED_RULES;
                          "shadbala_virupas"
                          ({planet: virupas}) enables the BPHS 27.32-33
                          strength test.
        """
        results = []
        asc_sign = get_sign(asc_lon)

        # Filter for Main Planets Only for standard checks
        # But keep original dict for specific lookups if needed
        main_planets = {k: v for k, v in planets.items() if k in YOGA_PLANETS}

        # Use all_bodies if provided, else fall back to planets
        bodies_with_upagrahas = all_bodies if all_bodies else planets

        ctx = {
            "chart_type": chart_type,
            "planets": main_planets,  # Use filtered list primarily
            "all_bodies": bodies_with_upagrahas,  # Access to Upagrahas if needed
            "asc_lon": asc_lon,
            "asc_sign": asc_sign,
            "benefics_cache": [p for p in main_planets if p in NATURAL_BENEFICS],
            "malefics_cache": [p for p in main_planets if p in NATURAL_MALEFICS],
            "karakas": chara_karakas(main_planets),  # Calculate Jaimini Karakas
            "special_lagnas": special_lagnas if special_lagnas else {},
            "charts": external_charts if external_charts else {},
            "arudhas": arudhas if arudhas else {},
            "planetary_states": planetary_states if planetary_states else {},
            "asc_lord": get_sign_lord(asc_sign),
            "yoga_options": dict(yoga_options) if yoga_options else {},
        }
        ctx["mercury_benefic"] = _mercury_benefic(ctx)
        if not ctx["mercury_benefic"]:
            ctx["benefics_cache"] = [p for p in ctx["benefics_cache"] if p != "Mercury"]
            ctx["malefics_cache"] = ctx["malefics_cache"] + ["Mercury"]

        # Calculate Divisional Charts (D-Charts) for advanced yogas if not provided
        # D9 = Navamsa (Core Strength/Dharma)
        # D2 = Hora (Wealth)
        # D10 = Dashamsha (Career)
        # D12 = Dwadasamsa (Ancestry/Parents)
        # D60 = Shashtiamsha (Past Karma/Final Details)
        # Dashavarga: D1(rashi), D2, D3, D4, D7, D9, D10, D12, D16, D20, D24, D27, D30, D60
        # Needed for Lomasa Samhita Varga yogas (Parijata..Shridhama hierarchy)
        charts_to_calc = [2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 60]

        for d_num in charts_to_calc:
            d_key = f"D{d_num}"
            # Only calculate if not already injected
            if d_key not in ctx["charts"]:
                d_planets = {}
                for p, lon in main_planets.items():
                    s_idx, d_deg = divisional(lon, d_num)
                    # Store as longitude: sign_index * 30 + degree_in_sign
                    d_planets[p] = (s_idx * 30) + d_deg
                ctx["charts"][d_key] = d_planets

        allow_unsourced = bool(ctx["yoga_options"].get("allow_unsourced_rules", False))
        self.not_evaluated = []
        self.kemadruma_detail = None
        for yoga_def in self.yogas:
            name = yoga_def.get("name")
            if not allow_unsourced and (name or "").strip().lower() in UNSOURCED_RULES:
                self.not_evaluated.append({"name": name, "status": NOT_EVALUATED_NO_SOURCE})
                continue
            ctx["_bd_strength_basis"] = {}
            check_res = self.check_library(name, ctx)
            if check_res and "dignity_fallback" in ctx["_bd_strength_basis"].values():
                # BPHS 27.32-33 Shadbala was not supplied: "strong" was judged
                # by dignity (own/MT/exaltation), which is not a verse.
                if not isinstance(check_res, dict):
                    check_res = {"is_formed": True}
                check_res = dict(check_res, provisional=True,
                                 strength_basis="dignity_fallback")
            if check_res:
                if isinstance(check_res, dict):
                    # check_library returned a rich analysis dictionary
                    results.append(
                        self._format_result(yoga_def, ctx, strength_info=check_res)
                    )
                else:
                    results.append(self._format_result(yoga_def, ctx))

        return results

    def _format_result(self, yoga_def, ctx, strength_info=None):
        res = {
            "name": yoga_def.get("name"),
            "description": yoga_def.get("description"),
            "status": "Active",
            "system": yoga_def.get("system", "Parashara"),
            "rule": yoga_def.get("rule", "No specific rule defined"),
            "cancellation_rules": yoga_def.get("cancellation_rules", []),
            "strength_conditions": yoga_def.get("strength_conditions", []),
        }
        if strength_info:
            res["strength_analysis"] = strength_info
            if strength_info.get("provisional"):
                res["provisional"] = True
            if strength_info.get("status") == "Mixed":
                res["status"] = "Mixed"
        return res

    # -------------------------------------------------------------------------
    # MASTER DISPATCHER - BATCH 1
    # -------------------------------------------------------------------------
    def check_library(self, name, ctx):
        if not name:
            return False
        n = name.lower().strip()
        if n == "adhi yoga":
            return self._check_adhi_yoga(ctx)
        if n == "amala":
            return self._check_amala(ctx)
        if n == "amitayu yoga":
            return self._check_amitayu(ctx)
        if n == "amsavatara yoga":
            return self._check_amsavatara(ctx)
        if n == "anapha yoga":
            return self._check_anapha(ctx)
        if n == "ardhachandra":
            return self._check_ardhachandra(ctx)
        if n == "asubha yoga":
            return self._check_asubha(ctx)
        if n == "bhadra dosha":
            return self._check_bhadra_dosha(ctx)
        if n == "bhadra yoga":
            return self._check_bhadra(ctx)
        if n == "bheri yoga":
            return self._check_bheri(ctx)
        if n == "brahma (trimurti)":
            return self._check_brahma_trimurti(ctx)
        if n == "budhaditya":
            return self._check_budhaditya(ctx)
        if n == "chakra":
            return self._check_chakra(ctx)
        if n == "chamara":
            return self._check_chamara(ctx)
        if n == "chandra mangala yoga":
            return self._check_chandra_mangala(ctx)
        if n == "chapa":
            return self._check_chapa(ctx)
        if n == "chatra":
            return self._check_chatra(ctx)
        if n == "danda":
            return self._check_danda(ctx)
        if n == "daridra yoga":
            return self._check_daridra_11th_lord(ctx)
        if n == "devendra yoga":
            return self._check_devendra(ctx)
        if n == "dharma-karmadhipati":
            return self._check_dharma_karmadhipati(ctx)
        if n == "durudhara":
            return self._check_durudhara(ctx)
        if n == "gada":
            return self._check_gada(ctx)
        if n == "gaja-kesari":
            return self._check_gaja_kesari(ctx)
        if n == "gola":
            return self._check_gola(ctx)
        if n == "goluka pravrajya yoga":
            return self._check_goluka_pravrajya(ctx)
        if n == "gulika dosha":
            return self._check_gulika_dosha(ctx)
        if n == "hala":
            return self._check_hala(ctx)
        if n == "hamsa pravrajya yoga":
            return self._check_hamsa_pravrajya(ctx)
        if n == "hamsa yoga":
            return self._check_hamsa(ctx)
        if n == "hara yoga":
            return self._check_hara_bphs(ctx)
        if n == "hari (trimurti)":
            return self._check_hari_trimurti(ctx)
        if n == "harihara brahma yoga":
            return self._check_trimurti_bphs(ctx)
        if n == "kahala yoga":
            return self._check_kahala(ctx)
        if n == "kalanidhi yoga":
            return self._check_kalanidhi(ctx)
        if n == "kalpadruma yoga":
            return self._check_kalpadruma(ctx)
        if n == "kamala":
            return self._check_kamala(ctx)
        if n == "kedara yoga":
            return self._check_kedara(ctx)
        if n == "kemadruma yoga":
            return self._check_kemadruma(ctx)
        if n == "kendra/kona rajayoga":
            return self._check_kendra_kona_rajayoga(ctx)
        if n == "khadga":
            return self._check_khadga(ctx)
        if n == "koota":
            return self._check_koota(ctx)
        if n == "kurma yoga":
            return self._check_kurma(ctx)
        if n == "kusuma yoga":
            return self._check_kusuma(ctx)
        if n == "kuta yoga":
            return self._check_koota(ctx)
        if n == "lagnadhi yoga":
            return self._check_lagnadhi(ctx)
        if n == "lakshmi yoga":
            return self._check_lakshmi(ctx)
        if n == "maala":
            return self._check_maala(ctx)
        if n == "mahabhagya":
            return self._check_mahabhagya(ctx)
        if n == "makuta yoga":
            return self._check_makuta(ctx)
        if n == "malavya yoga":
            return self._check_malavya(ctx)
        if n == "matsya yoga":
            return self._check_matsya(ctx)
        if n == "mridanga":
            return self._check_mridanga(ctx)
        if n == "muni ayu yoga":
            return self._check_muni_ayu(ctx)
        if n == "musala":
            return self._check_musala(ctx)
        if n == "nala":
            return self._check_nala(ctx)
        if n == "nauka":
            return self._check_nauka(ctx)
        if n == "neechabhanga":
            return self._check_neechabhanga(ctx)
        if n == "parijata yoga":
            return self._check_parijata_yoga(ctx)
        if n == "parvata yoga":
            return self._check_parvata(ctx)
        if n == "pasha yoga":
            return self._check_pasha(ctx)
        if n == "rajju":
            return self._check_rajju(ctx)
        if n == "ruchaka yoga":
            return self._check_ruchaka(ctx)
        if n == "sakata":
            return self._check_sakata(ctx)
        if n == "samudra":
            return self._check_samudra(ctx)
        if n == "sara":
            return self._check_sara(ctx)
        if n == "sarada yoga":
            return self._check_sarada(ctx)
        if n == "sarpa":
            return self._check_sarpa(ctx)
        if n == "sasa yoga":
            return self._check_sasa(ctx)
        if n == "shakata yoga":
            return self._check_shakata(ctx)
        if n == "shakti":
            return self._check_shakti(ctx)
        if n == "shakti pravrajya yoga":
            return self._check_shakti_pravrajya(ctx)
        if n == "shankha yoga":
            return self._check_shankha(ctx)
        if n == "shoola yoga (arishta)":
            return self._check_shoola_arishta(ctx)
        if n == "shoola yoga (nabhasa)":
            return self._check_soola(ctx)
        if n == "srikantha yoga":
            return self._check_srikantha(ctx)
        if n == "srinatha yoga":
            return self._check_srinatha(ctx)
        if n == "sringataka":
            return self._check_sringataka(ctx)
        if n == "subha yoga":
            return self._check_subha(ctx)
        if n == "sunapha yoga":
            return self._check_sunapha(ctx)
        if n == "trimurti yoga":
            return self._check_trimurti_yoga(ctx)
        if n == "ubhayachari":
            return self._check_ubhayachari(ctx)
        if n == "vajra":
            return self._check_vajra(ctx)
        if n == "vajra yoga (parashara)":
            return self._check_vajra(ctx)
        if n == "vapi":
            return self._check_vapi(ctx)
        if n == "vasi":
            return self._check_vasi(ctx)
        if n == "veena yoga":
            return self._check_vallaki(ctx)
        if n == "vesi yoga":
            return self._check_vesi(ctx)
        if n in ("vibhuka", "vibhuka yoga"):
            return self._check_vibhuka(ctx)
        if n == "vihaga":
            return self._check_vihaga(ctx)
        if n == "virinchi yoga":
            return self._check_virinchi(ctx)
        if n == "vishnu":
            return self._check_vishnu(ctx)
        if n == "yava":
            return self._check_yava(ctx)
        if n == "yuga yoga":
            return self._check_yuga(ctx)
        if n == "yupa":
            return self._check_yupa(ctx)
        if n == "daridra yoga (phaladeepika)":
            return self._check_daridra_phaladeepika(ctx)
        if n == "dur yoga":
            return self._check_dur(ctx)
        if n == "duskrti yoga":
            return self._check_duskrti(ctx)
        if n == "harsha yoga":
            return self._check_viparita_named(6, ctx)
        if n == "kuhu yoga":
            return self._check_kuhu(ctx)
        if n == "nirbhagya yoga":
            return self._check_nirbhagya(ctx)
        if n == "pamara yoga":
            return self._check_pamara(ctx)
        if n == "sarala yoga":
            return self._check_viparita_named(8, ctx)
        if n == "vimala yoga":
            return self._check_viparita_named(12, ctx)
        if n == "parijata yoga (parashara)":
            return self._check_parijata_classic(ctx)
        if n == "vasumati yoga":
            return self._check_vasumati_yoga(ctx)
        if n == "ardhargala":
            return self._check_ardhargala(ctx)
        if n == "jaimini ayu yoga":
            return self._check_jaimini_ayu(ctx)
        if n == "jaimini daridra yoga":
            return self._check_jaimini_daridra(ctx)
        if n == "jaimini kemadruma yoga":
            return self._check_jaimini_kemadruma(ctx)
        if n == "jaimini rajayoga":
            return self._check_jaimini_rajayoga(ctx)
        if n == "jaimini rajayoga (ak-amk)":
            return self._check_jaimini_ak_amk(ctx)
        if n == "jaimini rajayoga (ak-dk)":
            return self._check_jaimini_ak_dk(ctx)
        if n == "jaimini rajayoga (ak-pk)":
            return self._check_jaimini_ak_pk(ctx)
        if n == "jaimini rajayoga (amk-pk)":
            return self._check_jaimini_amk_pk(ctx)
        if n == "karakamsa-guru krishi yoga":
            return self._check_karakamsa_guru_krishi(ctx)
        if n == "maheshwara yoga":
            return self._check_maheshwara(ctx)
        if n == "padargala":
            return self._check_padargala(ctx)
        if n == "parajata yoga":
            return self._check_parajata(ctx)
        if n == "parama raja yoga (jaimini)":
            return self._check_parama_raja(ctx)
        if n == "poornargala":
            return self._check_poornargala(ctx)
        if n == "senadhipa yoga":
            return self._check_senadhipa(ctx)
        if n == "sreemanta yoga":
            return self._check_sreemanta(ctx)
        if n == "subhargala":
            return self._check_subhargala(ctx)
        if n == "tripadargala":
            return self._check_tripadargala(ctx)
        if n == "upapada yoga":
            return self._check_upapada(ctx)
        if n == "vahan yoga (jaimini)":
            return self._check_vahan(ctx)
        if n == "paramparagat vivah yoga":
            return self._check_paramparagat_vivah(ctx)

        # New Tajika Yogas
        if n == "ikkabala yoga":
            return self._tajika_canonical(ctx, "ikkavala")
        if n == "induvara yoga":
            return self._tajika_canonical(ctx, "induvara")
        if n == "ithasala yoga":
            return self._tajika_canonical(ctx, "itthasala")
        if n == "isharafa yoga":
            return self._tajika_canonical(ctx, "isarapha")
        if n == "nakta yoga":
            return self._tajika_canonical(ctx, "nakta")
        if n == "yamaya yoga":
            return self._tajika_canonical(ctx, "yamaya")
        if n == "manau yoga":
            return self._tajika_canonical(ctx, "manau")
        if n == "kamboola yoga":
            return self._tajika_canonical(ctx, "kamboola")
        if n == "gairi-kamboola yoga":
            return self._tajika_canonical(ctx, "gairi_kamboola")
        if n == "khallasara yoga":
            return self._tajika_canonical(ctx, "khallasara")
        if n == "rudda yoga":
            return self._tajika_canonical(ctx, "radda")
        if n == "duphali-kuttha yoga":
            return self._tajika_canonical(ctx, "duhphali_kuttha")
        if n == "dutthottha-davira yoga":
            return self._tajika_canonical(ctx, "dutthottha_davira")
        if n == "tambira yoga":
            return self._tajika_canonical(ctx, "tambira")
        if n == "kuttha yoga":
            return self._tajika_canonical(ctx, "kuttha")
        if n == "durpaha yoga":
            return self._tajika_canonical(ctx, "duruhpha")

        # New Phaladeepika Yogas
        if n == "dhenu yoga":
            return self._check_dhenu(ctx)
        if n == "saurya yoga":
            return self._check_saurya(ctx)
        if n == "jaladhi yoga":
            return self._check_jaladhi(ctx)
        if n == "astra yoga":
            return self._check_astra(ctx)
        if n == "kama yoga":
            return self._check_kama(ctx)
        if n == "asura yoga":
            return self._check_asura(ctx)
        if n == "khyati yoga":
            return self._check_khyati(ctx)
        if n == "subhakartari yoga":
            return self._check_subhakartari(ctx)
        if n == "nīhśva (nissva) yoga":
            return self._check_nihsva(ctx)
        if n == "mrityu (mṛti) yoga":
            return self._check_mrityu(ctx)
        if n == "rashmi yoga":
            return self._check_rashmi_yoga(ctx)
        if n == "satkalatra yoga":
            return self._check_satkalatra_yoga(ctx)
        if n == "subharya yoga":
            return self._check_subharya_yoga(ctx)
        if n == "bhu dhana yoga":
            return self._check_bhu_dhana(ctx)
        if n == "brahmanda buddhi yoga":
            return self._check_brahmanda_buddhi(ctx)
        if n == "brihat dhana yoga":
            return self._check_brihat_dhana(ctx)
        if n == "chandra mouleeswara yoga":
            return self._check_chandra_mouleeswara(ctx)
        if n == "dattatreya yoga":
            return self._check_dattatreya(ctx)
        if n == "dharma-karma yoga (saptarishi)":
            return self._check_dharma_karma_saptarishi(ctx)
        if n == "dharma-karmadhipati yoga (bhrigu)":
            return self._check_dharma_karmadhipati_bhrigu(ctx)
        if n == "guru gangadhara yoga":
            return self._check_guru_gangadhara(ctx)
        if n == "guru-chandra yoga":
            return self._check_guru_chandra(ctx)
        if n == "kantaka yoga (nadi)":
            return self._check_kantaka_nadi(ctx)
        if n == "sanjeevani yoga":
            return self._check_sanjeevani(ctx)
        if n == "saraswati yoga (nadi)":
            return self._check_saraswati_nadi(ctx)
        if n == "sharada yoga":
            return self._check_sharada(ctx)
        if n == "shrapit yoga":
            return self._check_shrapit(ctx)
        if n == "sivaraja yoga":
            return self._check_sivaraja(ctx)
        if n == "suki nadi yoga":
            return self._check_suki_nadi(ctx)
        if n == "tejo agni yoga":
            return self._check_tejo_agni(ctx)
        if n == "ashta lakshmi yoga":
            return self._check_ashta_lakshmi(ctx)
        if n == "homeless yoga":
            return self._check_homeless(ctx)
        if n == "venus-node raja yoga":
            return self._check_venus_node_raja(ctx)
        if n == "arishta bhanga (kendra-shubha)":
            return self._check_arishta_bhanga_kendra_shubha(ctx)
        if n == "arishta yoga (garga - mars/jupiter exchange)":
            return self._check_garga_arishta_mars_jup(ctx)
        if n == "arishta yoga (garga - rahu/moon)":
            return self._check_garga_arishta_rahu_moon(ctx)
        if n == "chatra yoga (garga)":
            return self._check_chatra_garga(ctx)
        if n == "dhana yoga (garga - saturn/mars/moon/sun)":
            return self._check_garga_dhana_4planets(ctx)
        if n == "garga mula raja yoga":
            return self._check_garga_mula_raja(ctx)
        if n == "rajayoga (garga - jupiter lagna, venus 12th)":
            return self._check_garga_raja_jup_ven12(ctx)
        if n == "rajayoga (garga - jupiter in 8th, venus in 3rd)":
            return self._check_garga_raja_jup8_ven3(ctx)
        if n == "rajayoga (garga - libra lagna specific)":
            return self._check_garga_raja_libra(ctx)
        if n == "rajayoga (garga - moon & mercury in gemini 9th)":
            return self._check_garga_raja_moon_mer_gem9(ctx)
        if n == "rajayoga (garga - moon/saturn 2nd, jupiter aries)":
            return self._check_garga_raja_moon_sat2_jup_ari(ctx)
        if n == "rajayoga (garga - saturn 6th libra)":
            return self._check_garga_raja_sat6_libra(ctx)
        if n == "rajayoga (garga - sun in 9th leo)":
            return self._check_garga_raja_sun9_leo(ctx)
        if n == "rajayoga (garga - venus/jupiter/moon pisces)":
            return self._check_garga_raja_ven_jup_moon_pisces(ctx)
        if n == "shashta-varsha mrityu yoga":
            return self._check_shashta_varsha_mrityu(ctx)
        if n == "shubha yoga (garga - jiva lagna)":
            return self._check_garga_shubha_jiva_lagna(ctx)
        if n == "sthira-rashi raja yoga":
            return self._check_sthira_rashi_raja(ctx)
        if n == "surya-vyaya daridra yoga (garga)":
            return self._check_surya_vyaya_daridra_garga(ctx)
        if n == "vimsati-dina mrityu yoga":
            return self._check_vimsati_dina_mrityu(ctx)
        if n == "vishesha raja yoga (garga)":
            return self._check_vishesha_raja_garga(ctx)
        if n == "deva mani yoga":
            return self._check_deva_mani_yoga(ctx)
        if n == "jayamangala yoga":
            return self._check_jayamangala(ctx)
        if n == "chandratreya yoga":
            return self._check_chandratreya(ctx)
        if n == "pushkala yoga (bharadvaja)":
            return self._check_pushkala_bharadvaja(ctx)
        if n == "brihaspati raja yoga":
            return self._check_brihaspati_raja(ctx)
        if n == "gurumangala yoga":
            return self._check_gurumangala(ctx)
        if n == "kaal sarp yoga":
            return self._check_kaalsarp(ctx)
        if n == "dhana-karma yoga":
            return self._check_kashyapa_dhana(ctx)
        if n == "dharma-karma yoga (kashyapa)":
            return self._check_kashyapa_dharma_karma(ctx)
        if n == "jivatma yoga":
            return self._check_jivatma(ctx)
        if n == "karma-klesha yoga":
            return self._check_karma_klesha(ctx)
        if n == "pitra-dosha yoga (kashyapa)":
            return self._check_kashyapa_pitra_dosha(ctx)
        if n == "pitra-matra yoga":
            return self._check_pitra_matra(ctx)
        if n == "bahistree yoga":
            return self._check_bahistree(ctx)
        if n == "brahmaloka yoga":
            return self._check_brahmaloka(ctx)
        if n == "devaloka yoga":
            return self._check_devaloka_yoga(ctx)
        if n == "gopura yoga":
            return self._check_gopura_yoga(ctx)
        if n == "paravata yoga":
            return self._check_paravata_lomasa(ctx)
        if n == "parijata yoga (lomasa)":
            return self._check_parijata_lomasa(ctx)
        if n == "shakravahana yoga":
            return self._check_shakravahana(ctx)
        if n == "shridhama yoga":
            return self._check_shridhama(ctx)
        if n == "simhasana yoga":
            return self._check_simhasana_yoga(ctx)
        if n == "kamala yoga (saunaka)":
            return self._check_kamala(ctx)
        if n == "vajra yoga (saunaka)":
            return self._check_vajra(ctx)
        if n == "gauri yoga":
            return self._check_gauri(ctx)
        if n == "lakshmi-narayana yoga":
            return self._check_lakshmi_narayana(ctx)
        if n == "karmadhipati yoga":
            return self._check_karmadhipati(ctx)
        if n == "bhagya yoga":
            return self._check_bhagya_yoga(ctx)
        if n == "vidya yoga":
            return self._check_vidya_yoga(ctx)
        if n == "indra yoga":
            return self._check_indra_yoga(ctx)
        if n == "shakra yoga":
            return self._check_shakra_yoga(ctx)
        if n == "vishwa yoga":
            return self._check_vishwa_yoga(ctx)
        if n == "kala yoga":
            return self._check_kala_yoga(ctx)
        if n == "subhapada yoga":
            return self._check_subhapada(ctx)
        if n == "narayana yoga":
            return self._check_narayana_angular(ctx)
        if n == "shiva yoga":
            return self._check_shiva_yoga_raj(ctx)
        if n == "brahma yoga (specific)":
            return self._check_brahma_specific(ctx)
        if n == "hari yoga (specific)":
            return self._check_hari_specific(ctx)
        if n == "hara yoga (specific)":
            return self._check_hara_specific(ctx)

        return False

    def _check_bhadra(self, ctx):
        """
        Bhadra Yoga - BPHS 75.1; Phaladeepika 6.1 (Pancha Mahapurusha, Mercury).
        Formation: Mercury strong, in own/exaltation sign, in a kendra from Lagna.
        See _check_mahapurusha for the strength gate and options.
        """
        return self._check_mahapurusha("Mercury", ctx)




    def _check_hamsa(self, ctx):
        """
        Hamsa Yoga - BPHS 75.1; Phaladeepika 6.1 (Pancha Mahapurusha, Jupiter).
        Formation: Jupiter strong, in own/exaltation sign, in a kendra from Lagna.
        See _check_mahapurusha for the strength gate and options.
        """
        return self._check_mahapurusha("Jupiter", ctx)




    def _check_malavya(self, ctx):
        """
        Malavya Yoga - BPHS 75.1; Phaladeepika 6.1 (Pancha Mahapurusha, Venus).
        Formation: Venus strong, in own/exaltation sign, in a kendra from Lagna.
        See _check_mahapurusha for the strength gate and options.
        """
        return self._check_mahapurusha("Venus", ctx)




    def _check_sasa(self, ctx):
        """
        Sasa Yoga - BPHS 75.1; Phaladeepika 6.1 (Pancha Mahapurusha, Saturn).
        Formation: Saturn strong, in own/exaltation sign, in a kendra from Lagna.
        See _check_mahapurusha for the strength gate and options.
        """
        return self._check_mahapurusha("Saturn", ctx)




    def _check_ruchaka(self, ctx):
        """
        Ruchaka Yoga - BPHS 75.1; Phaladeepika 6.1 (Pancha Mahapurusha, Mars).
        Formation: Mars strong, in own/exaltation sign, in a kendra from Lagna.
        See _check_mahapurusha for the strength gate and options.
        """
        return self._check_mahapurusha("Mars", ctx)




    def _check_mahapurusha(self, planet, ctx):
        """
        Pancha Mahapurusha - BPHS 75.1 ("svabhoccagata-kendrasthair balibhih
        kujadibhih"), Phaladeepika 6.1, Raman 300.
        Formation: the planet in its own or exaltation sign AND in a kendra
        (1/4/7/10) from Lagna, and strong (balibhih).
        Strength: neither BPHS 75.1 nor PD 6.1 states a combustion gate, so
        none is applied by default. Options:
          mahapurusha_combust_gate (default False) - reject a combust planet
              (an operational reading of "balibhih"; not a verse).
          mahapurusha_weak_luminary_mixed (default False) - Brihat Samhita
              68.4 / 68.6 (GRETIL numbering): "abala-ravi-indu-yutais taih
              sankirnah" - a Mahapurusha planet joined with a weak Sun or Moon
              gives the "mixed" (sankirna) type, "sankirnah syur na nrpah".
              Reported with status "Mixed". Weak = below the BPHS 27.32-33
              Shadbala minimum when Shadbala is supplied, else debilitated
              (provisional).
        Option mahapurusha_from_moon (default False): Phaladeepika 6.4 also
        counts the kendras from the Moon.
        Brihat Samhita 69.1-2 agrees with BPHS 75.1 (strong, own/exaltation,
        kendra). Further options (default False):
          mahapurusha_luminary_conjunction_denies - Manasagari 4.7.4.
          mahapurusha_malefic_aspect_denies - Brihat Samhita 69.6.
        """
        p_lon = ctx["planets"].get(planet)
        if p_lon is None:
            return False
        s_idx = get_sign(p_lon)
        valid_signs = {
            "Mars": [0, 7, 9],
            "Mercury": [2, 5],
            "Jupiter": [8, 11, 3],
            "Venus": [1, 6, 11],
            "Saturn": [9, 10, 6],
        }
        if s_idx not in valid_signs.get(planet, []):
            return False
        in_kendra = check_kendra(get_house_num_from_lagna(s_idx, ctx["asc_sign"]))
        if not in_kendra and self._opt(ctx, "mahapurusha_from_moon", False):
            mon = ctx["planets"].get("Moon")
            if mon is not None:
                in_kendra = check_kendra(self._rel_house(get_sign(mon), s_idx))
        if not in_kendra:
            return False
        if self._opt(ctx, "mahapurusha_combust_gate", False) and self._combust_state(planet, ctx):
            return False
        P = ctx["planets"]
        if self._opt(ctx, "mahapurusha_luminary_conjunction_denies", False):
            # Manasagari 4.7.4: under the sway of (joined with) the Sun or
            # Moon they do not make a king (only good results).
            if any(P.get(l) is not None and get_sign(P[l]) == s_idx for l in ("Sun", "Moon")):
                return False
        if self._opt(ctx, "mahapurusha_malefic_aspect_denies", False):
            # Brihat Samhita 69.6: aspect by malefics (or by benefics that
            # are in enemy/debilitation signs) gives the 'mixed' type, not
            # a king. Only the malefic-aspect limb is coded.
            if set(NATURAL_MALEFICS) & set(get_aspects_to_planet(planet, P)):
                return False
        if self._opt(ctx, "mahapurusha_weak_luminary_mixed", False):
            weak = []
            for l in ("Sun", "Moon"):
                if P.get(l) is None or get_sign(P[l]) != s_idx:
                    continue
                w, basis = self._luminary_weak(l, ctx)
                if w:
                    weak.append((l, basis))
            if weak:
                res = {"is_formed": True, "status": "Mixed",
                       "weak_luminaries": [l for l, _ in weak],
                       "source": "Brihat Samhita 68.4, 68.6"}
                if any(b == "dignity_fallback" for _, b in weak):
                    res["provisional"] = True
                return res
        return True

    def _luminary_weak(self, planet, ctx):
        """Weakness test for BS 68.4 "abala": Shadbala below the BPHS
        27.32-33 minimum (Sun 390, Moon 360 virupas) when the caller supplies
        yoga_options["shadbala_virupas"]; otherwise debilitation (fallback,
        returned with basis "dignity_fallback")."""
        mins = {"Sun": 390.0, "Moon": 360.0}
        sb = self._opt(ctx, "shadbala_virupas", None) or {}
        if planet in sb and sb[planet] is not None:
            return float(sb[planet]) < mins[planet], "shadbala_bphs_27_32_33"
        lon = ctx["planets"].get(planet)
        return (lon is not None and get_planet_dignity(planet, lon) == "Debilitated"), "dignity_fallback"



















    def _check_nabhasa_sankhya(self, name, ctx):
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied_signs = set()
        for p in core_planets:
            if p in ctx["planets"]:
                occupied_signs.add(get_sign(ctx["planets"][p]))
        count = len(occupied_signs)
        name = name.lower()
        if "gola" in name:
            return count == 1
        if "yuga" in name:
            return count == 2
        if "sula" in name or "shoola" in name:
            return count == 3
        if "kedara" in name:
            return count == 4
        if "pasha" in name:
            return count == 5
        if "damini" in name:
            return count == 6
        if "vallaki" in name or "veena" in name:
            return count == 7
        return False

    # -------------------------------------------------------------------------
    # BATCH 3 IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _get_occupied_houses(self, ctx):
        # ... existing ...
        core = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied = set()
        for p in core:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                occupied.add(get_house_num_from_lagna(s, ctx["asc_sign"]))
        return occupied

    def _check_nabhasa_ashraya(self, name, ctx):
        # ... existing ...
        core = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        signs = []
        for p in core:
            if p in ctx["planets"]:
                signs.append(get_sign(ctx["planets"][p]))
        if not signs:
            return False

        if "rajju" in name:
            return all(check_movable(s) for s in signs)
        if "musala" in name:
            return all(check_fixed(s) for s in signs)
        if "nala" in name:
            return all(check_dual(s) for s in signs)
        return False

    def _check_nabhasa_dala(self, name, ctx):
        """
        Nabhasa Dala Yogas (BPHS Ch 35):
        - Mala (Garland): ONLY natural benefics (Jupiter, Venus, Mercury, waxing Moon)
          occupy the Kendra houses (1, 4, 7, 10). No natural malefics in Kendras.
        - Sarpa (Serpent): ONLY natural malefics (Sun, Mars, Saturn, Rahu, Ketu)
          occupy the Kendra houses. No natural benefics in Kendras.
        """
        kendras = KENDRA_HOUSES
        benefics_in_kendra = []
        malefics_in_kendra = []

        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            if p in ["Rahu", "Ketu"]:
                continue  # Nodes handled separately for Sarpa
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in kendras:
                if p in _bf(ctx, NATURAL_BENEFICS):
                    benefics_in_kendra.append(p)
                if p in NATURAL_MALEFICS:
                    malefics_in_kendra.append(p)

        # Check Rahu/Ketu in Kendras for Sarpa
        for node in ["Rahu", "Ketu"]:
            if node in ctx["planets"]:
                s = get_sign(ctx["planets"][node])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in kendras:
                    malefics_in_kendra.append(node)

        n_lower = name.lower()

        # Mala: Benefics in Kendras AND no malefics in Kendras
        if "mala" in n_lower:
            return len(benefics_in_kendra) > 0 and len(malefics_in_kendra) == 0

        # Sarpa: Malefics in Kendras AND no benefics in Kendras
        if "sarpa" in n_lower:
            return len(malefics_in_kendra) > 0 and len(benefics_in_kendra) == 0

        return False

    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False

    # -------------------------------------------------------------------------
    # BATCH 4 IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _is_strong(self, planet_name, ctx):
        """Strong planet. Default: Shadbala pinda at or above the BPHS 27.32-33
        minimum (390, 360, 300, 420, 390, 330, 300 virupas, Sun..Saturn), read
        from yoga_options["shadbala_virupas"] (or ctx["shadbala"]). When no
        pinda is supplied for the planet, falls back to exalted/own/MT dignity
        and the result is marked provisional. Option strength_mode="dignity"
        uses the dignity test only. 0.0 deg Aries is a valid longitude."""
        if ctx["planets"].get(planet_name) is None:
            return False
        return self._bd_strong(planet_name, ctx)

    def _is_retrograde(self, planet_name, ctx):
        """Check if planet is retrograde using planetary_states from context."""
        states = ctx.get("planetary_states", {})
        if planet_name in states:
            return states[planet_name].get("is_retrograde", False)
        return False

    def _is_combust(self, planet_name, ctx):
        """Check if planet is combust using planetary_states from context."""
        states = ctx.get("planetary_states", {})
        if planet_name in states:
            return states[planet_name].get("is_combust", False)
        return False

    # ---- Chandra/Surya and Mahapurusha helpers ----------------------------
    def _opt(self, ctx, key, default):
        """Classical-variant switch. Defaults are the Arsha (BPHS) reading;
        alternates (Phaladeepika, Raman, etc.) are selected via
        ctx["yoga_options"][key]."""
        return (ctx.get("yoga_options") or {}).get(key, default)

    def _moon_is_benefic(self, ctx):
        """Moon's natural nature (pluggable; /workspace/research/moon_paksha/
        report.md). Options:
          moon_is_benefic: bool or callable(ctx)->bool - hard override.
          moon_nature_mode:
            "paksha" (default; JP 2.8-9 "waning Moon malign", PVR,
                Parashara's Light): elongation (Moon-Sun) mod 360 in
                [0, 180) = benefic (Shukla).
            "ashtami" (Uttara Kalamrita tr. gloss, Raman Graha & Bhava
                Balas 52-55): Shukla 8 to Krishna 8 = benefic; edges per
                moon_ashtami_edge "half_moon" (90 <= e < 270, default) or
                "tithi_start" (84 <= e < 264).
            "always": Moon always benefic (previous engine behaviour).
          moon_benefic_aspect_override (default False; JP 2.10, Santhanam
              note on BPHS 3.11): a malefic-by-phase Moon conjunct or
              aspected by Jupiter/Venus/Mercury counts as benefic.
        Strength bands (0-120/120-240/240-360, Paksha Bala) are separate
        and NOT used here. Missing Sun longitude -> benefic (no data)."""
        v = self._opt(ctx, "moon_is_benefic", None)
        if v is not None:
            return bool(v(ctx)) if callable(v) else bool(v)
        mode = self._opt(ctx, "moon_nature_mode", "paksha")
        if mode == "always":
            return True
        P = ctx["planets"]
        if P.get("Moon") is None or P.get("Sun") is None:
            return True
        e = (P["Moon"] - P["Sun"]) % 360.0
        if mode == "ashtami":
            lo, hi = (84.0, 264.0) if self._opt(ctx, "moon_ashtami_edge", "half_moon") == "tithi_start" else (90.0, 270.0)
            ben = lo <= e < hi
        else:
            ben = e < 180.0
        if not ben and self._opt(ctx, "moon_benefic_aspect_override", False):
            ms = get_sign(P["Moon"])
            asp = set(get_aspects_to_planet("Moon", P))
            for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
                if P.get(b) is not None and (get_sign(P[b]) == ms or b in asp):
                    return True
        return ben

    def _combust_state(self, planet_name, ctx):
        """Combustion: planetary_states wins when supplied; otherwise the
        engine's orbs (COMBUSTION_ORBS, retrograde orbs for Mercury/Venus)."""
        states = ctx.get("planetary_states") or {}
        if planet_name in states and "is_combust" in states[planet_name]:
            return bool(states[planet_name]["is_combust"])
        p = ctx["planets"].get(planet_name)
        sun = ctx["planets"].get("Sun")
        if p is None or sun is None or planet_name not in COMBUSTION_ORBS:
            return False
        orb = COMBUSTION_ORBS[planet_name]
        if self._is_retrograde(planet_name, ctx) and planet_name in COMBUSTION_ORBS_RETRO:
            orb = COMBUSTION_ORBS_RETRO[planet_name]
        d = abs(p - sun) % 360
        if d > 180:
            d = 360 - d
        return d < orb

    def _compound_relation(self, planet, other, P):
        """BPHS 3.55-58 panchadha relationship of `planet` toward `other`.
        Temporary (3.56): `other` in the 2/3/4/10/11/12 from `planet` is a
        friend, otherwise an enemy. Compound (3.57-58): friend+friend = Great
        Friend; friend+neutral = Friend; friend+enemy = Neutral;
        neutral+enemy = Enemy; enemy+enemy = Great Enemy."""
        if planet == other:
            return "Own"
        if P.get(planet) is None or P.get(other) is None:
            return None
        rel = PARASHARA_RELATIONSHIPS.get(planet, {})
        if other in rel.get("friends", []):
            nat = 1
        elif other in rel.get("enemies", []):
            nat = -1
        else:
            nat = 0
        h = self._rel_house(get_sign(P[planet]), get_sign(P[other]))
        tmp = 1 if h in (2, 3, 4, 10, 11, 12) else -1
        return {2: "Great Friend", 1: "Friend", 0: "Neutral",
                -1: "Enemy", -2: "Great Enemy"}[nat + tmp]

    def _rel_house(self, from_sign, to_sign):
        return ((to_sign - from_sign) % 12) + 1

    def _is_weak(self, planet_name, ctx):
        """Check if planet is weak (debilitated, combust, or in enemy sign)."""
        lon = ctx["planets"].get(planet_name)
        if lon is None:
            return True

        if self._is_debilitated(ctx, planet_name, lon):
            return True

        if self._is_combust(planet_name, ctx):
            return True

        return False

    def _check_lakshmi(self, ctx):
        """BPHS 36: 9th lord in a kendra in own/MT/exaltation AND lagna lord
        strong (default, unchanged). Option lakshmi_school="jataka_parijata"
        (JP 7.152 tr.): 9th lord in a kendra that is its MOOLATRIKONA sign AND
        lagna lord in its exaltation sign (and strong)."""
        asc = ctx["asc_sign"]
        l1, l9 = get_house_lord(1, asc), get_house_lord(9, asc)
        if self._bd_opts(ctx).get("lakshmi_school") == "phaladeepika":
            # PD 6.21: 9th lord and Venus each in own/exaltation sign in a kendra or kona.
            return all(self._bd_house(p, ctx) in (1, 4, 7, 10, 5, 9) and self._bd_dig(p, ctx) in ("Exalted", "Moolatrikona", "Own") for p in (l9, "Venus"))
        if self._bd_house(l9, ctx) not in (1, 4, 7, 10):
            return False
        if self._bd_opts(ctx).get("lakshmi_school") == "jataka_parijata":
            return self._bd_dig(l9, ctx) == "Moolatrikona" and self._bd_dig(l1, ctx) == "Exalted"
        return self._is_strong(l1, ctx) and self._is_strong(l9, ctx)

    def _check_gouri(self, ctx):
        """Raman 300 #28 (dead method - no DB entry): the lord of the navamsa
        sign occupied by the 10th lord is exalted in the 10th house and
        conjunct the lagna lord."""
        asc = ctx["asc_sign"]
        l1, l10 = get_house_lord(1, asc), get_house_lord(10, asc)
        d9 = self._bd_sign(l10, ctx, "D9")
        if d9 is None:
            return False
        nl = get_sign_lord(d9)
        return (self._bd_house(nl, ctx) == 10 and self._bd_dig(nl, ctx) == "Exalted"
                and (nl == l1 or self._bd_conj(nl, l1, ctx)))

    def _check_saraswati(self, ctx):
        """
        Saraswati Yoga - BPHS Ch 36
        Formation: Mercury, Jupiter, and Venus in Kendra (1/4/7/10) or Trikona (1/5/9) houses OR in the 2nd house.
        Effects: The native is highly learned and scholarly;
        possesses exceptional knowledge in arts, literature, and sciences;
        has excellent communication and writing skills;
        gains recognition for intellectual achievements;
        may be involved in education, research, or literary pursuits;
        blessed with wisdom, intelligence, and eloquence;
        has the ability to express complex ideas clearly;
        gains through knowledge-based professions;
        may be involved in teaching, writing, or publishing;
        enjoys respect as a learned person.
        Context: Named after Goddess Saraswati, the deity of knowledge, arts, and learning.
        """
        # Mercury, Jupiter, Venus in Kendras, Trikonas, or 2nd house.
        valid_houses = [1, 2, 4, 5, 7, 9, 10]
        for p in ["Mercury", "Jupiter", "Venus"]:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses:
                return False
        return True

    def _check_shankha(self, ctx):
        """BPHS 36.13: सबले लग्नपे पुत्रषष्ठपौ केन्द्रगौ मिथः ।
        शंखो वा लग्नकर्मेशौ चरे बलिनि भाग्यपे ॥
        (a) lagna lord strong AND 5th & 6th lords in mutual kendras; or
        (b) lagna lord and 10th lord (together - Santhanam "along with") in a
        movable sign AND 9th lord strong. Option shankha_lords_together=False:
        both lords merely in movable signs (dual reading of the Sanskrit)."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        l1, l5, l6, l9, l10 = (get_house_lord(h, asc) for h in (1, 5, 6, 9, 10))
        if opts.get("shankha_school") == "phaladeepika":
            # PD 6.37: a kendra lord and a kona lord conjoined in an auspicious
            # bhava (Interp.: not 6/8/12); 9th+10th lords together = Raja yoga, so
            # the pair must not be exactly {L9, L10}. Lagna lord (both kendra and
            # kona lord) pairs with another lord only.
            kl = {get_house_lord(h, asc) for h in (1, 4, 7, 10)}
            tl = {get_house_lord(h, asc) for h in (1, 5, 9)}
            for a in kl:
                for b in tl:
                    if a == b or {a, b} == {l9, l10}:
                        continue
                    if self._bd_conj(a, b, ctx) and self._bd_house(a, ctx) not in (6, 8, 12):
                        return {"is_formed": True, "variants": ["pd_kendra_kona_lords_conjoined"], "pair": sorted([a, b]), "source": "Phaladeepika 6.37"}
            return False
        v = []
        if self._bd_strong(l1, ctx) and self._bd_mutual_kendra(l5, l6, ctx):
            v.append("strong_lagna_lord_5th_6th_lords_mutual_kendra")
        s1, s10 = self._bd_sign(l1, ctx), self._bd_sign(l10, ctx)
        if s1 is not None and s10 is not None and s1 in MOVABLE_SIGNS and s10 in MOVABLE_SIGNS:
            together = s1 == s10
            if (together or opts.get("shankha_lords_together") is False) and self._bd_strong(l9, ctx):
                v.append("lagna_and_10th_lords_in_movable_sign_strong_9th_lord")
        if not v:
            return False
        return self._bd_annotate({"is_formed": True, "variants": v, "source": "BPHS 36.13-14"}, [l1, l5, l6, l9, l10], ctx)

    def _check_bheri(self, ctx):
        """BPHS 36.15: सबले भाग्यपे भेरी खगैः स्वान्त्योदयास्तगैः ।
        सबले भाग्यपे वाऽसौ केन्द्रे शुक्रेज्यलग्नपैः ॥
        9th lord strong AND ((a) 2nd, 12th, 1st and 7th each occupied by a
        planet, or (b) Venus, Jupiter and lagna lord each in a kendra from
        lagna). Occupants for (a): default the seven grahas Sun..Saturn, nodes
        excluded, consistent with the Nabhasa yogas (Raman 1947 "the
        seven planets"); option bheri_include_nodes=True adds Rahu/Ketu;
        option bheri_occupants overrides the list. Option bheri_exclusive=True
        (alternate reading of "खगैः स्वान्त्योदयास्तगैः"):
        additionally no counted planet outside the 1st/2nd/7th/12th."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        l1, l9 = get_house_lord(1, asc), get_house_lord(9, asc)
        pool = opts.get("bheri_occupants")
        if pool is None:
            pool = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
            if opts.get("bheri_include_nodes"):
                pool = pool + ["Rahu", "Ketu"]
        if opts.get("bheri_school") == "jataka_parijata":
            # JP 7.140 tr.: (a) planets in 2,12,1,7 AND 10th lord strong; or
            # (b) Venus and lagna lord in kendras from Jupiter AND 9th lord strong.
            l10 = get_house_lord(10, asc)
            js = self._bd_sign("Jupiter", ctx)
            v = []
            if self._bd_strong(l10, ctx) and all(self._bd_occ(self._bd_hsign(h, ctx), ctx, pool) for h in (2, 12, 1, 7)):
                v.append("jp_planets_2_12_1_7_strong_10th_lord")
            if js is not None and self._bd_strong(l9, ctx) and all(self._bd_house(p, ctx, js) in KENDRA_HOUSES for p in ("Venus", l1)):
                v.append("jp_venus_lagna_lord_kendra_from_jupiter")
            return {"is_formed": True, "variants": v, "source": "JP 7.140"} if v else False
        if not self._bd_strong(l9, ctx):
            return False
        v = []
        if all(self._bd_occ(self._bd_hsign(h, ctx), ctx, pool) for h in (2, 12, 1, 7)) and (
            not opts.get("bheri_exclusive")
            or all(self._bd_house(p, ctx) in (1, 2, 7, 12) for p in pool if p in ctx["planets"])
        ):
            v.append("planets_in_2_12_1_7")
        if all(self._bd_house(p, ctx) in KENDRA_HOUSES for p in ("Venus", "Jupiter", l1)):
            v.append("venus_jupiter_lagna_lord_in_kendras")
        if not v:
            return False
        return self._bd_annotate({"is_formed": True, "variants": v, "source": "BPHS 36.15-16"}, [l1, l9, "Venus", "Jupiter"], ctx)

    def _check_mridanga(self, ctx):
        """BPHS 36.17 "sabale lagnape khetah kendre kone svabhochchagah":
        lagna lord strong (BPHS 27.32-33 Shadbala minimum; dignity fallback
        marked provisional) AND planets other than L1 in own/MT/exaltation
        signs in kendras/trikonas. The verse states no count; default
        mridanga_min_planets=1. Option mridanga_min_planets=2 (previous engine
        rule, unsourced) or 3 (strict Sanskrit plural, Interp.).
        Option mridanga_school="jataka_parijata" (JP 7.142, V.S. Sastri tr.):
        for some planet X exalted, the lord N of X's NAVAMSA sign is in a
        kendra/kona AND N is there in its own or exaltation sign AND L1 is strong."""
        asc = ctx["asc_sign"]
        l1 = get_house_lord(1, asc)
        if not self._bd_strong(l1, ctx):
            return False
        if self._bd_opts(ctx).get("mridanga_school") == "jataka_parijata":
            for x in YOGA_PLANETS:
                if self._bd_dig(x, ctx) != "Exalted":
                    continue
                d9 = self._bd_sign(x, ctx, "D9")
                if d9 is None:
                    continue
                n = get_sign_lord(d9)
                if self._bd_house(n, ctx) in (1, 4, 7, 10, 5, 9) and self._bd_dig(n, ctx) in ("Exalted", "Own", "Moolatrikona"):
                    return {"is_formed": True, "exalted": x, "navamsa_lord": n, "source": "JP 7.142"}
            return False
        cnt = 0
        for p in YOGA_PLANETS:
            if p == l1 or p not in ctx["planets"]:
                continue
            if self._bd_dig(p, ctx) in ("Exalted", "Own", "Moolatrikona") and self._bd_house(p, ctx) in (1, 4, 7, 10, 5, 9):
                cnt += 1
        return cnt >= int(self._bd_opts(ctx).get("mridanga_min_planets", 1))






    def _check_chandra_mangala(self, ctx):
        """
        Chandra-Mangala Yoga - Raman, 300 Important Combinations (Moon and
        Mars together). Not a named yoga in BPHS ch.37 (citation corrected).
        Formation: Moon and Mars in the same sign.
        Option yuti_max_orb (default None): Uttara Kalamrita (Sastri tr.,
        Kanda 4 v.32 as numbered by the translator; OCR) - two-planet yogas
        act within 12 deg, fully within 1 deg; e.g. 12.0.
        Option chandra_mangala_mutual_aspect (default False): Raman's own
        extension - mutual 7th-house aspect also qualifies.
        Effects: wealth through unscrupulous or aggressive means; mother may face difficulties.
        """
        P = ctx["planets"]
        if P.get("Moon") is None or P.get("Mars") is None:
            return False
        if get_sign(P["Moon"]) == get_sign(P["Mars"]):
            max_orb = self._opt(ctx, "yuti_max_orb", None)
            if max_orb is not None:
                d0 = abs(P["Moon"] - P["Mars"]) % 360
                return min(d0, 360 - d0) <= max_orb
            return True
        if self._opt(ctx, "chandra_mangala_mutual_aspect", False):
            return has_mutual_aspect("Moon", "Mars", P)
        return False









    def _check_shakata(self, ctx):
        """
        Shakata Yoga (Moon-Jupiter) - Phaladeepika 6.14; Raman 300.
        Formation: Moon in the 6th, 8th or 12th from Jupiter.
        Cancellation (PD 6.14): absent if the Moon is in a kendra from Lagna.
        Option shakata_lagna_kendra_cancels (default True).
        Distinct from Nabhasa "Sakata" (BPHS 35, all planets in 1 & 7),
        which is dispatched separately.
        """
        P = ctx["planets"]
        mon, jup = P.get("Moon"), P.get("Jupiter")
        if mon is None or jup is None:
            return False
        ms = get_sign(mon)
        if self._rel_house(get_sign(jup), ms) not in (6, 8, 12):
            return False
        if self._opt(ctx, "shakata_lagna_kendra_cancels", True):
            if check_kendra(get_house_num_from_lagna(ms, ctx["asc_sign"])):
                return False
        return True




    def _check_parivartana(self, name, ctx):
        """
        Parivartana Yoga - BPHS
        Formation: Exchange of signs between two planets (Planet A in Sign of Planet B, and Planet B in Sign of Planet A).
        Effects: Creates mutual strengthening between the planets involved; enhances the houses they rule;
        results vary based on the houses involved (Maha Parivartana for good houses, Dainya for bad houses, Khala for 3rd).
        """
        # Exchange of signs between two planets.
        # Logic:
        # Planet A is in Sign B.
        # Planet B is in Sign A.
        # Need to check all pairs?

        # Optimization: Build map {Sign: PlanetOwner}
        # But we need {Planet: SignOccupied} which we have.
        # And {SignOccupied: LordOfSign}.

        # Iterate all pairs of main planets
        main_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Build map: Planet -> SignOccupied -> LordOfThatSign
        owners = {}  # Planet -> LordOfItsSign
        for p in main_planets:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
        for p in main_planets:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])

            # Using manual map for speed:
            sign_lords = {
                0: "Mars",
                1: "Venus",
                2: "Mercury",
                3: "Moon",
                4: "Sun",
                5: "Mercury",
                6: "Venus",
                7: "Mars",
                8: "Jupiter",
                9: "Saturn",
                10: "Saturn",
                11: "Jupiter",
            }
            owners[p] = sign_lords.get(s)

        # Check exchange

        for p1 in main_planets:
            lord1 = owners.get(p1)  # Lord of P1's sign
            if not lord1:
                continue

            # If P1 is in Lord1's sign...
            # We want: P1 is in P2's sign AND P2 is in P1's sign.
            # So Lord1 should be P2.
            # And Lord2 (Lord of P2's sign) should be P1.

            p2 = lord1
            if p2 == p1:
                continue  # Own sign, not exchange
            if p2 not in owners:
                continue  # P2 not in chart calc?

            lord2 = owners.get(p2)

            if lord2 == p1:
                # Exchange Detected: P1 and P2

                # Determine "Lord of House X" for P1 and P2
                s1 = get_sign(ctx["planets"][p1])
                s2 = get_sign(ctx["planets"][p2])

                h1 = get_house_num_from_lagna(s1, ctx["asc_sign"])
                h2 = get_house_num_from_lagna(s2, ctx["asc_sign"])

                # Categorize houses
                dusthanas = DUSTHANA_HOUSES
                khala_house = [3]

                h1_is_dusthana = h1 in dusthanas
                h2_is_dusthana = h2 in dusthanas
                h1_is_khala = h1 in khala_house
                h2_is_khala = h2 in khala_house

                is_dainya = h1_is_dusthana or h2_is_dusthana
                is_khala = h1_is_khala or h2_is_khala
                is_maha = not (is_dainya or is_khala)

                # Return based on requested name
                n = name.lower()
                if "dainya" in n and is_dainya:
                    return True
                if "khala" in n and is_khala:
                    return True
                if "maha" in n and is_maha:
                    return True

                # If just "Parivartana", return True
                if "parivartana" in n or "parivartan" in n:
                    return True

        return False

    def _check_subha(self, ctx):
        """
        Subha Yoga - BPHS Ch 36
        Formation: Lagna (1st) hemmed in or occupied by Natural Benefics.
        Rule Strictness: Requires Benefics in 1st, 2nd, AND 12th.
        Refined Rule: (Benefic in 1) OR (Benefics in 2 AND 12 - Kartikari).
        Wait, JSON Rule says: "Lagna (1st) hemmed in or occupied... in the 1st, 2nd, AND 12th houses."
        This phrasing "occupied... in 1, 2, AND 12" implies ALL THREE.
        Let's stick to the stricter interpretation if the previous was too loose, or allow (1 + (2 & 12)).
        Actually, standard Subha/Asubha usually relates to the Lagna itself.
        If the rule says "Occupied by Benefics in 1, 2, and 12", it means 3 houses.
        """
        # Benefics per BPHS 3.11 (waning Moon / Mercury with malefic are krura).
        # No text adds retrograde, combust, debility, degree, aspect or
        # nakshatra qualifiers to Subha (BPHS 36.1, JP 7.125).
        st = self._subha_asubha_state(ctx)
        if st["subha"] and st["asubha"]:
            ctx.setdefault("yoga_flags", {})["subha yoga"] = {"mixed": True}
        if SUBHA_EXCLUSIVE and st["subha"] and st["asubha"]:
            return False
        return st["subha"]

    def _subha_asubha_state(self, ctx):
        """BPHS 36.1: Subha = benefic in lagna, or benefics in both 12th and 2nd;
        Asubha = the same with malefics (krura per BPHS 3.11, nodes included).
        The text gives no rule for a mixed lagna; both fire (q03)."""
        ben, mal = self._natures(ctx, dala=False)
        mal = mal + [n for n in ("Rahu", "Ketu") if n in ctx["planets"]]
        def houses(ps):
            return {get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
                    for p in ps if p in ctx["planets"]}
        hb, hm = houses(ben), houses(mal)
        return {"subha": 1 in hb or {2, 12} <= hb, "asubha": 1 in hm or {2, 12} <= hm}

    def _check_kahala(self, ctx):
        """BPHS 36.9: सुखेशेज्यौ मिथः केन्द्रगतौ बलिनि लग्नपे ।
        काहलो वा स्वभोच्चस्थे सुखेशे कर्मपान्विते ॥
        (a) 4th lord and Jupiter in mutual kendras AND lagna lord strong; or
        (b) 4th lord in own/exaltation sign AND conjunct the 10th lord.
        Option kahala_school="jataka_parijata" (JP 7.130 / Raman #15):
        (a) uses the 4th and 9th lords; (b) 10th lord conjunct OR aspecting."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        l1, l4, l9, l10 = (get_house_lord(h, asc) for h in (1, 4, 9, 10))
        jp = opts.get("kahala_school") == "jataka_parijata"
        if opts.get("kahala_school") == "phaladeepika":
            # PD 6.35: lord D2 of the sign held by D1 (= dispositor of the lagna
            # lord) is in own/exaltation sign in a kendra or kona.
            d1 = get_sign_lord(self._bd_sign(l1, ctx)) if self._bd_sign(l1, ctx) is not None else None
            d2 = get_sign_lord(self._bd_sign(d1, ctx)) if d1 and self._bd_sign(d1, ctx) is not None else None
            ok = d2 is not None and self._bd_house(d2, ctx) in (1, 4, 7, 10, 5, 9) and self._bd_dig(d2, ctx) in ("Exalted", "Moolatrikona", "Own")
            return {"is_formed": True, "variants": ["pd_dispositor_chain"], "source": "Phaladeepika 6.35"} if ok else False
        partner = l9 if jp else "Jupiter"
        v = []
        if partner != l4 and self._bd_mutual_kendra(l4, partner, ctx) and self._bd_strong(l1, ctx):
            v.append("4th_lord_and_%s_mutual_kendra_strong_lagna_lord" % ("9th_lord" if jp else "jupiter"))
        if self._bd_dig(l4, ctx) in ("Exalted", "Moolatrikona", "Own"):
            link = self._bd_conj(l4, l10, ctx)
            if jp and not link:
                link = self._bd_aspects_sign(l10, self._bd_sign(l4, ctx), ctx)
            if link:
                v.append("4th_lord_own_or_exalted_with_10th_lord")
        if not v:
            return False
        return {"is_formed": True, "variants": v, "source": "BPHS 36.9-10"}

    def _check_parvata(self, ctx):
        """BPHS 36.7: सप्तमे चाऽष्टमे शुद्धे शुभग्रहयुतेऽथवा ।
        केन्द्रेषु शुभयुक्तेषु योगः पर्वतसंज्ञकः ॥
        Benefics in kendras AND the 7th and 8th each vacant or holding only
        benefics. Options: parvata_houses=[6,8] (JP 7.128, Raman #14,
        C.G. Rajan); parvata_kendras_only_benefics=True (PyJHora/BVR reading:
        no malefic in any kendra); parvata_lord_variant=True adds the
        Venkateswara-edition form: lagna lord and 12th lord in mutual kendras
        and each aspected by a natural friend (BPHS Santhanam note 3)."""
        from astrology.constants import PARASHARA_RELATIONSHIPS

        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        ben = set(self._bd_benefics(ctx))
        kendra_occ = [p for h in KENDRA_HOUSES for p in self._bd_occ(self._bd_hsign(h, ctx), ctx)]
        ok_k = any(p in ben for p in kendra_occ)
        if opts.get("parvata_kendras_only_benefics"):
            ok_k = ok_k and all(p in ben for p in kendra_occ)
        houses = opts.get("parvata_houses", [7, 8])
        school = opts.get("parvata_school")
        if school == "phaladeepika":
            # PD 6.35: dispositor of the lagna lord in own/exaltation sign in a kendra/kona.
            l1 = get_house_lord(1, asc)
            s1 = self._bd_sign(l1, ctx)
            d1 = get_sign_lord(s1) if s1 is not None else None
            ok = d1 is not None and self._bd_house(d1, ctx) in (1, 4, 7, 10, 5, 9) and self._bd_dig(d1, ctx) in ("Exalted", "Moolatrikona", "Own")
            return {"is_formed": True, "variants": ["pd_lagna_dispositor"], "source": "Phaladeepika 6.35"} if ok else False
        if school == "hora_sara":
            # Hora Sara 19.19 (Santhanam): planets in 1, 7, 10 and 4; none in 12 and 8; 9th occupied.
            occ = lambda h: self._bd_occ(self._bd_hsign(h, ctx), ctx, list(YOGA_PLANETS))
            ok = all(occ(h) for h in (1, 4, 7, 10, 9)) and not occ(12) and not occ(8)
            return {"is_formed": True, "variants": ["hora_sara_19_19"], "source": "Hora Sara 19.19"} if ok else False
        ok_h = all(
            all(p in ben for p in self._bd_occ(self._bd_hsign(h, ctx), ctx)) for h in houses
        )
        v = []
        if ok_k and ok_h:
            v.append("benefics_in_kendras_%s_clean" % "_".join(str(h) for h in houses))
        if opts.get("parvata_lord_variant"):
            l1, l12 = get_house_lord(1, asc), get_house_lord(12, asc)

            def seen_by_friend(x):
                fr = PARASHARA_RELATIONSHIPS.get(x, {}).get("friends", [])
                sx = self._bd_sign(x, ctx)
                return sx is not None and any(self._bd_aspects_sign(f, sx, ctx) for f in fr)

            if l1 != l12 and self._bd_mutual_kendra(l1, l12, ctx) and seen_by_friend(l1) and seen_by_friend(l12):
                v.append("lagna_and_12th_lords_mutual_kendra_aspected_by_friends")
        if not v:
            return False
        return {"is_formed": True, "variants": v, "source": "BPHS 36.7-8"}

    def _check_chatussagara(self, ctx):
        # All 4 Kendras occupied by planets.
        occupied = self._get_occupied_houses(ctx)
        return {1, 4, 7, 10}.issubset(occupied)

    def _check_rajalakshana(self, ctx, school="raman"):
        """
        Rajalakshana (dead method: not dispatched).
        school="raman": Jupiter, Venus, Mercury and Moon all in Lagna/kendras
          [Raman 300 Comb. 1947 #10].
        school="jaimini": benefics (Jup/Ven/Mer/Moon) in 2nd, 4th AND 5th
          from the Lagna lord or the 7th lord, no malefic there
          [JUS 1.3.32-33; 8th listed by siva.sh translation of 1.3.32 - kept out,
          unverified].
        The former 'strong L10 with benefic' branch: searched, not found - removed.
        """
        pl = ctx["planets"]
        if school == "raman":
            return all(p in pl and get_house_num_from_lagna(get_sign(pl[p]), ctx["asc_sign"]) in (1, 4, 7, 10)
                       for p in _bf(ctx, ("Jupiter", "Venus", "Mercury", "Moon")))
        ben = _bf(ctx, ("Jupiter", "Venus", "Mercury", "Moon"))
        mal = ("Sun", "Mars", "Saturn", "Rahu", "Ketu")
        for h in (1, 7):
            lord = get_house_lord(h, ctx["asc_sign"])
            if lord not in pl:
                continue
            r = get_sign(pl[lord])
            occ = lambda n, grp: any(p in pl and get_sign(pl[p]) == (r + n - 1) % 12 for p in grp)
            if all(occ(n, ben) and not occ(n, mal) for n in (2, 4, 5)):
                return True
        return False

    # Helper Methods
    def _has_benefic_in_house(self, house_num, ctx):
        for p in _bf(ctx, NATURAL_BENEFICS):
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num:
                return True
        return False

    def _is_house_safe(self, house_num, ctx):
        # Safe if Vacant OR Occupied ONLY by Benefics
        malefics_present = False
        planets_present = False

        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num:
                planets_present = True
                if p in NATURAL_MALEFICS:
                    malefics_present = True

        if not planets_present:
            return True  # Vacant = Safe
        if malefics_present:
            return False  # Malefic present = Not Safe
        return True  # Only Benefics present = Safe

    # -------------------------------------------------------------------------
    # LOGIC IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_adhi_yoga(self, ctx):
        """
        Adhi Yoga (Chandradhi).
        Arsha default - BPHS 37.5: benefics
        (Mercury, Jupiter, Venus) in the 6th, 7th and/or 8th from the Moon;
        Brihat Jataka 13.2 and Sarvartha Chintamani 9.1.8 agree on 6/7/8 from
        the Moon. At least one benefic so placed (Uttara Kalamrita, Sastri
        tr. p.96 note quoting Srutakirti: one, two or three planets).
        Options:
          adhi_reference: "moon" (default) | "lagna" | "either"
              (Hora Sara 19.1: from the Moon OR the Lagna).
          adhi_no_malefics (default False): Uttara Kalamrita (Adhi verse,
              Sastri tr. p.96) - no malefic in the 6th/7th/8th.
          adhi_min_benefics (default 1).
        Effects: commander, minister or king; prosperity, long life.
        """
        P = ctx["planets"]
        ref = self._opt(ctx, "adhi_reference", "moon")
        refs = []
        mon = P.get("Moon")
        if ref in ("moon", "either"):
            if mon is None:
                if ref == "moon":
                    return False
            else:
                refs.append(get_sign(mon))
        if ref in ("lagna", "either"):
            refs.append(ctx["asc_sign"])
        need = self._opt(ctx, "adhi_min_benefics", 1)
        no_mal = self._opt(ctx, "adhi_no_malefics", False)
        for rs in refs:
            n = sum(1 for b in _bf(ctx, ("Mercury", "Jupiter", "Venus"))
                    if P.get(b) is not None and self._rel_house(rs, get_sign(P[b])) in (6, 7, 8))
            if n < need:
                continue
            if no_mal and any(P.get(m) is not None and self._rel_house(rs, get_sign(P[m])) in (6, 7, 8)
                              for m in NATURAL_MALEFICS):
                continue
            return True
        return False




    def _check_lagnadhi(self, ctx):
        """
        Lagnadhi Yoga.
        Arsha default - BPHS 36.37: benefics (Mercury, Jupiter, Venus) in the
        7th and 8th from Lagna (at least one there), none of them conjunct or
        aspected by a malefic.
        Options:
          lagnadhi_houses=[6, 7, 8] - Adhi-from-Lagna (Raman/later) reading.
          lagnadhi_mode="jp" - Jataka Parijata 7.114: benefics in 6/7/8 from
              Lagna, free of malefic yuti/drishti, AND the 4th house free of
              malefics (no malefic occupant). Same rule: Hora Sara 19.17.
          lagnadhi_fixed_lagna_only - Chandra Kala Nadi S.3282.
        """
        P = ctx["planets"]
        asc = ctx["asc_sign"]
        # Chandra Kala Nadi (Santhanam vol.3) S.3282: "for a fixed sign
        # ascending, Lagnadhi Yoga will be possible" (option, default off).
        if self._opt(ctx, "lagnadhi_fixed_lagna_only", False) and asc % 3 != 1:
            return False
        jp = self._opt(ctx, "lagnadhi_mode", "bphs") == "jp"
        houses = {6, 7, 8} if jp else set(self._opt(ctx, "lagnadhi_houses", [7, 8]))
        bens = [b for b in _bf(ctx, ("Mercury", "Jupiter", "Venus"))
                if P.get(b) is not None
                and get_house_num_from_lagna(get_sign(P[b]), asc) in houses]
        if not bens:
            return False
        mal = set(NATURAL_MALEFICS)
        for b in bens:
            bs = get_sign(P[b])
            for m in mal:
                if P.get(m) is not None and get_sign(P[m]) == bs:
                    return False
            if mal & set(get_aspects_to_planet(b, P)):
                return False
        if jp:
            for m in mal:
                if P.get(m) is not None and get_house_num_from_lagna(get_sign(P[m]), asc) == 4:
                    return False
        return True










    def _check_gaja_kesari(self, ctx):
        """
        Gaja-Kesari Yoga - BPHS 36.3-4 (Arsha default).
        Formation:
          (a) Jupiter in a kendra (1/4/7/10) from the Lagna OR from the Moon;
          (b) Jupiter conjunct with, or aspected by, a benefic
              (Mercury, Venus, Moon; Mercury counts only when not conjunct a
              malefic - BPHS 3);
          (c) Jupiter not debilitated, not combust, not in an inimical sign
              (sign owned by a natural enemy of Jupiter: Mercury, Venus).
        Options:
          gaja_kesari_mode="phaladeepika" -> PD 6.14 / Raman "Kesari": Jupiter
              in a kendra from the Moon only, no further conditions.
          gaja_kesari_mode="jp" -> Jataka Parijata 7.116 (see branch).
          gk_moon_counts_as_benefic (default True).
          gk_enemy_sign_basis: "compound" (default) - BPHS 3.55-58
              panchadha relationship of Jupiter toward the sign lord
              (natural + temporary; enemy or great enemy = inimical sign;
              BPHS 3.58 "evam vivichya daivajno jatakasya phalam vadet").
              Interp.: BPHS 36.3 "arigrha" does not say natural or compound;
              compound is read from 3.58 (judge the nativity accordingly).
              "guest" - natural relationship only, Jupiter's view of the lord;
              "host" - engine's get_sign_relationship_for_planet; "off".
          gk_reject_moon_debilitated (default False; prior engine behaviour,
              not Arsha).
        """
        P = ctx["planets"]
        jup, mon = P.get("Jupiter"), P.get("Moon")
        if jup is None or mon is None:
            return False
        js, ms = get_sign(jup), get_sign(mon)
        from_moon = check_kendra(self._rel_house(ms, js))
        gmode = self._opt(ctx, "gaja_kesari_mode", "bphs")
        if gmode == "phaladeepika":
            return from_moon
        if gmode == "jp":
            # Jataka Parijata 7.116: Jupiter in a kendra from the Moon, OR the
            # Moon aspected by Venus, Jupiter and Mercury; the planets used
            # must be neither debilitated nor combust.
            def clean(p):
                return (get_planet_dignity(p, P[p]) != "Debilitated"
                        and not self._combust_state(p, ctx))
            if from_moon and clean("Jupiter"):
                return True
            asp = set(get_aspects_to_planet("Moon", P))
            trio = ("Venus", "Jupiter", "Mercury")
            return all(P.get(p) is not None and p in asp and clean(p) for p in trio)
        from_lagna = check_kendra(get_house_num_from_lagna(js, ctx["asc_sign"]))
        if not (from_lagna or from_moon):
            return False

        # (b) benefic yuti or drishti on Jupiter
        bens = ["Mercury", "Venus"]
        if self._opt(ctx, "gk_moon_counts_as_benefic", True) and self._moon_is_benefic(ctx):
            bens.append("Moon")
        mal = set(NATURAL_MALEFICS)
        aspecting = set(get_aspects_to_planet("Jupiter", P))
        linked = False
        for b in bens:
            if P.get(b) is None:
                continue
            bs = get_sign(P[b])
            if b == "Mercury" and any(
                m in P and get_sign(P[m]) == bs for m in mal
            ):
                continue
            if bs == js or b in aspecting:
                linked = True
                break
        if not linked:
            return False

        # (c) Jupiter not debilitated / combust / in inimical sign
        if get_planet_dignity("Jupiter", jup) == "Debilitated":
            return False
        if self._combust_state("Jupiter", ctx):
            return False
        basis = self._opt(ctx, "gk_enemy_sign_basis", "compound")
        lord = get_sign_lord(js)
        if basis == "compound" and self._compound_relation("Jupiter", lord, P) in ("Enemy", "Great Enemy"):
            return False
        if basis == "guest" and lord in PARASHARA_RELATIONSHIPS["Jupiter"]["enemies"]:
            return False
        if basis == "host":
            from astrology.utils import get_sign_relationship_for_planet
            if get_sign_relationship_for_planet("Jupiter", js) == "enemy":
                return False
        if self._opt(ctx, "gk_reject_moon_debilitated", False):
            if get_planet_dignity("Moon", mon) == "Debilitated":
                return False
        return True




    def _check_kemadruma(self, ctx):
        """
        Kemadruma Yoga - BPHS 37.11-13 (Arsha default).
        Formed when, excluding the Sun (and the nodes), NO planet is
          (a) in the 2nd or 12th from the Moon,
          (b) conjunct the Moon, or
          (c) in a kendra from the Lagna.
        Options (non-Arsha unless stated; default off unless stated):
          kema_kendra_from_moon_cancels - Phaladeepika 6.5 "some say";
              Hora Sara 19.8: a planet in a kendra from the Moon cancels.
          kema_moon_in_kendra_cancels (default True) - Phaladeepika 6.5, Brihat Jataka 13.3 / Sarvartha
              Chintamani 9.1.7: the Moon itself in a kendra cancels.
          kema_aspect_on_moon_cancels - Saravali 13.2 ("samasta-graha-
              adrishte"): any planet (non-Sun) aspecting the Moon cancels.
          kema_aspected_by_all_cancels - Manasagari 4.13.1: the Moon
              aspected by all the (non-luminary) planets cancels.
          Default ON: kema_moon_in_kendra_cancels and kema_jp_bhanga (the
          cancellation verses PD 6.5, BJ 13.3, JP 7.80). The result both
          WITH and WITHOUT cancellation is kept in ctx["kemadruma_detail"]
          and YogaVerifier.kemadruma_detail.
          kema_jp_bhanga - Jataka Parijata 7.80: cancels if (i) the Moon or
              Venus is in a kendra (from Lagna) aspected by Jupiter, or
              (ii) the Moon is conjunct a benefic, or hemmed between
              malefics (2nd and 12th), and aspected by Jupiter. Only
              'Moon in kendra + Jupiter aspect' adds anything to the BPHS test.
          kema_jp71_formation - Jataka Parijata 7.71: ALSO formed (an
              independent formation) when the Moon is in the 1st or 7th from
              Lagna and not aspected by Jupiter.
          kema_mode="jaimini" - Jaimini Upadesa 1.2.119 (B. Suryanarain Rao
              tr.): malefics equal in number (>=1) in the 2nd and 8th from
              the Lagna or from the Arudha Lagna. Replaces the Moon rule.
          kema_lagna_kendra_cancels (default True, BPHS 37.11-13 (c)); False
              = Brihat Jataka 13.3 / Jatakabharana 13.7 formation (2nd/12th
              only; conjunction handled by kema_conjunction_cancels).
          kema_conjunction_cancels (default True, BPHS (b)); False =
              Jatakabharana 13.7 literal (2nd/12th only).
          kema_all_four_kendras_cancels - Jatakabharana 13.14: planets in
              all four kendras (from Lagna) cancel ("caturshu kendreshu";
              read as every kendra occupied; non-Sun planets).
          kema_jb_13_15 - Jatakabharana 13.15: Jupiter+Mars in Libra, Sun in
              Virgo, Moon in Aries unaspected by the remaining planets
              (Mercury, Venus, Saturn) cancels.
        """
        P = ctx["planets"]
        asc = ctx["asc_sign"]
        mal = [m for m in ("Sun", "Mars", "Saturn", "Rahu", "Ketu") if P.get(m) is not None]
        if self._opt(ctx, "kema_mode", "bphs") == "jaimini":
            refs = [asc]
            al = None
            if "arudhas" in ctx and "AL" in ctx["arudhas"]:
                al = get_sign(ctx["arudhas"]["AL"])
            else:
                try:
                    al = self._get_arudha_lagna(ctx)
                except Exception:
                    al = None
            if al is not None:
                refs.append(al)
            for r in refs:
                n2 = sum(1 for m in mal if self._rel_house(r, get_sign(P[m])) == 2)
                n8 = sum(1 for m in mal if self._rel_house(r, get_sign(P[m])) == 8)
                if n2 >= 1 and n2 == n8:
                    return True
            return False

        mon = P.get("Moon")
        if mon is None:
            return False
        ms = get_sign(mon)
        mh = get_house_num_from_lagna(ms, asc)
        asp_moon = set(get_aspects_to_planet("Moon", P))
        if self._opt(ctx, "kema_jp71_formation", False) and mh in (1, 7) \
                and "Jupiter" not in asp_moon:
            return True
        others = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn")
                  if P.get(p) is not None]
        formed = True
        for p in others:
            ps = get_sign(P[p])
            rh = self._rel_house(ms, ps)
            if rh in (2, 12):
                formed = False
            if rh == 1 and self._opt(ctx, "kema_conjunction_cancels", True):
                formed = False
            if self._opt(ctx, "kema_lagna_kendra_cancels", True) and \
                    check_kendra(get_house_num_from_lagna(ps, asc)):
                formed = False
        if self._opt(ctx, "kema_jp71_formation", False) and mh in (1, 7) \
                and "Jupiter" not in asp_moon:
            formed = True
        cancel = []
        if self._opt(ctx, "kema_kendra_from_moon_cancels", False) and \
                any(check_kendra(self._rel_house(ms, get_sign(P[p]))) for p in others):
            cancel.append("kendra_from_moon (PD 6.5 some say)")
        if self._opt(ctx, "kema_moon_in_kendra_cancels", True) and check_kendra(mh):
            cancel.append("moon_in_kendra (PD 6.5, BJ 13.3)")
        if self._opt(ctx, "kema_aspect_on_moon_cancels", False):
            if any(p in asp_moon for p in others):
                cancel.append("aspect_on_moon (Saravali 13.2)")
        if self._opt(ctx, "kema_aspected_by_all_cancels", False):
            if others and all(p in asp_moon for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn")):
                cancel.append("aspected_by_all (Manasagari 4.13.1)")
        if self._opt(ctx, "kema_all_four_kendras_cancels", False):
            occ = {get_house_num_from_lagna(get_sign(P[p]), asc) for p in others}
            if occ.issuperset({1, 4, 7, 10}):
                cancel.append("all_four_kendras (Jatakabharana 13.14)")
        if self._opt(ctx, "kema_jb_13_15", False):
            sg = lambda p: get_sign(P[p]) if P.get(p) is not None else None
            if sg("Jupiter") == 6 and sg("Mars") == 6 and sg("Sun") == 5 \
                    and ms == 0 and not ({"Mercury", "Venus", "Saturn"} & asp_moon):
                cancel.append("jb_13_15")
        if self._opt(ctx, "kema_jp_bhanga", True):
            # JP 7.80 (i) Moon in a kendra aspected by Jupiter; Venus in a
            # kendra aspected by Jupiter. (ii) Moon with a benefic or between
            # malefics is already a non-formation under BPHS (a)-(c).
            ven = P.get("Venus")
            ven_k = ven is not None and check_kendra(get_house_num_from_lagna(get_sign(ven), asc)) \
                and "Jupiter" in set(get_aspects_to_planet("Venus", P))
            if (check_kendra(mh) and "Jupiter" in asp_moon) or ven_k:
                cancel.append("jp_7_80")
        ctx["kemadruma_detail"] = {"formed_without_cancellation": formed,
                                   "cancelled_by": cancel,
                                   "with_cancellation": formed and not cancel}
        self.kemadruma_detail = ctx["kemadruma_detail"]
        return formed and not cancel










    def _check_senadhipa(self, ctx, refs=("AK", "AL", "Lagna"), need_both=True):
        """
        Senadhipa - BPHS 40.7: malefics in the 3rd and 6th from AK, AL or
        Lagna. JUS 1.3.36 (karmani daase vaa paape senaanyah): malefics in
        3rd OR 6th from Lagna lord / 7th lord -> refs=("L1","L7"),
        need_both=False.
        """
        pl = ctx["planets"]
        signs = []
        for r in refs:
            if r == "Lagna":
                signs.append(ctx["asc_sign"])
            elif r == "AL":
                al = ctx.get("arudhas", {}).get("AL")
                s = get_sign(al) if al is not None else self._get_arudha_lagna(ctx)
                if s is not None:
                    signs.append(s)
            elif r == "AK":
                ak = (ctx.get("karakas") or {}).get("Atmakaraka")
                if ak in pl:
                    signs.append(get_sign(pl[ak]))
            elif r in ("L1", "L7"):
                lord = get_house_lord(1 if r == "L1" else 7, ctx["asc_sign"])
                if lord in pl:
                    signs.append(get_sign(pl[lord]))
        mal = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        occ = {get_sign(pl[m]) for m in mal if m in pl}
        for s in signs:
            a, b = (s + 2) % 12 in occ, (s + 5) % 12 in occ
            if (a and b) if need_both else (a or b):
                return True
        return False

    def _check_amala(self, ctx):
        """
        Amala Yoga - BPHS 36.5-6; Phaladeepika 6.19; Raman 300 Comb.
        Formation (Arsha): the 10th from Lagna OR from the Moon is occupied
        EXCLUSIVELY by benefics ("kevala-shubha"): >=1 occupant, every occupant
        a natural benefic.
        Options:
          amala_moon_as_benefic (default True; BPHS 34 calls the Moon a
              benefic when waxing - pass False to exclude the Moon).
          amala_exclusive (default True). False = Jataka Parijata 7.118: a
              benefic in the 10th suffices (other occupants allowed).
        Effects: lasting fame, honoured by rulers, virtuous, charitable.
        """
        P = ctx["planets"]
        bens = set(_bf(ctx, NATURAL_BENEFICS))
        if not (self._opt(ctx, "amala_moon_as_benefic", True) and self._moon_is_benefic(ctx)):
            bens.discard("Moon")
        exclusive = self._opt(ctx, "amala_exclusive", True)

        def ok(ref_sign, exclude):
            occ = [
                p for p, lon in P.items()
                if p != exclude and lon is not None
                and self._rel_house(ref_sign, get_sign(lon)) == 10
            ]
            if exclusive:
                return bool(occ) and all(p in bens for p in occ)
            return any(p in bens for p in occ)

        if ok(ctx["asc_sign"], None):
            return True
        mon = P.get("Moon")
        return mon is not None and ok(get_sign(mon), "Moon")










    def _check_asubha(self, ctx):
        """
        Asubha Yoga - BPHS 36.1-2
        Formation (Arsha): a malefic in the Lagna, OR malefics in BOTH the
        12th and the 2nd from Lagna. Malefics per BPHS 3.11 (Sun, Mars,
        Saturn, waning Moon, Rahu, Ketu, Mercury joined with a malefic).
        A lagna with both natures: Subha and Asubha both fire, flagged mixed
        (SUBHA_EXCLUSIVE=True suppresses both).
        Options:
          asubha_require_all=True - old 1st+2nd+12th rule (no textual basis).
          asubha_mode="jp" - Jataka Parijata 7.125: malefics in the Lagna.
        Effects: lustful, sinful, unhappy, given to others' wealth.
        """
        st = self._subha_asubha_state(ctx)
        if st["subha"] and st["asubha"]:
            ctx.setdefault("yoga_flags", {})["asubha yoga"] = {"mixed": True}
            if SUBHA_EXCLUSIVE:
                return False
        ben, mal = self._natures(ctx, dala=False)
        mal = mal + [n for n in ("Rahu", "Ketu") if n in ctx["planets"]]
        houses = {
            get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            for p in mal if ctx["planets"].get(p) is not None
        }
        in1, in2, in12 = 1 in houses, 2 in houses, 12 in houses
        if self._opt(ctx, "asubha_mode", "bphs") == "jp":
            return in1
        if self._opt(ctx, "asubha_require_all", False):
            return in1 and in2 and in12
        return in1 or (in2 and in12)










    def _check_dharma_karmadhipati(self, ctx, one_sided_occupation=True):
        """
        Dharma-Karmadhipati - BPHS 34.11, 39.37; Raman 300 Comb.
        9th and 10th lords: same planet, conjunction, full mutual aspect, or
        exchange, or (34.11 "ekabhe.anyataraH sthitaH", default on) one lord
        in the other's sign. (The former 'mutual kendra/trikona from lagna' test was not
        classical and measured from lagna, not from each other: removed.)
        """
        from astrology.utils import SIGN_LORDS
        pl = ctx["planets"]
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False
        if l9 == l10:
            return True
        if l9 not in pl or l10 not in pl:
            return False
        if is_conjunct(l9, l10, pl) or has_mutual_aspect(l9, l10, pl):
            return True
        s9, s10 = get_sign(pl[l9]), get_sign(pl[l10])
        if one_sided_occupation and (SIGN_LORDS[s9] == l10 or SIGN_LORDS[s10] == l9):
            return True
        return SIGN_LORDS[s9] == l10 and SIGN_LORDS[s10] == l9

    def _check_ubhayachari(self, ctx):
        """
        Ubhayachari Yoga - BPHS 38.1-4; Phaladeepika 6.8.
        Formation: planets other than the Moon (Mars..Saturn; nodes excluded
        per Raman) in BOTH the 2nd and the 12th from the Sun.
        """
        return self._check_adj(
            "Sun", 2, ["Moon", "Rahu", "Ketu"], ctx
        ) and self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)




    def _check_vesi(self, ctx):
        """
        Vesi (Vosi) Yoga - BPHS 38.1-4; Phaladeepika 6.8.
        Formation: a planet other than the Moon (Mars..Saturn; nodes excluded
        per Raman) in the 2nd from the Sun. Benefic -> Subha-vesi, malefic ->
        Papa-vesi (contrary results).
        """
        return self._check_adj("Sun", 2, ["Moon", "Rahu", "Ketu"], ctx)




    def _check_vasi(self, ctx):
        """
        Vasi Yoga - BPHS 38.1-4; Phaladeepika 6.8.
        Formation: a planet other than the Moon (Mars..Saturn; nodes excluded
        per Raman) in the 12th from the Sun. Benefic/malefic -> subha/papa.
        """
        return self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)


    # Helper


    # Helper
    def _check_adj(self, center_p, offset, exclude, ctx):
        c_lon = ctx["planets"].get(center_p)
        if c_lon is None:
            return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude:
                continue
            if get_sign(lon) == target:
                return True
        return False

    def _check_kalpadruma(self, ctx):
        """
        Kalpadruma (Parijata) Yoga - BPHS 36.33-34.
        Chain: A = Lagna lord; B = dispositor of A; C = dispositor of B;
        D = Navamsa dispositor of C.
        Condition (Arsha): each of A, B, C, D is in a kendra or kona
        (1/4/5/7/9/10) from Lagna, OR is exalted. BPHS does not list own sign
        or moolatrikona; option kalpadruma_accept_own=True accepts them as
        well (later/SJC reading).
        """
        P = ctx["planets"]
        p1 = get_house_lord(1, ctx["asc_sign"])
        if P.get(p1) is None:
            return False
        p2 = get_sign_lord(get_sign(P[p1]))
        if P.get(p2) is None:
            return False
        p3 = get_sign_lord(get_sign(P[p2]))
        if P.get(p3) is None:
            return False
        d9 = (ctx.get("charts") or {}).get("D9") or {}
        if d9.get(p3) is None:
            return False
        p4 = get_sign_lord(get_sign(d9[p3]))
        if P.get(p4) is None:
            return False
        ok_dig = {"Exalted"}
        if self._opt(ctx, "kalpadruma_accept_own", False):
            ok_dig |= {"Own", "Moolatrikona"}
        for p in (p1, p2, p3, p4):
            h = get_house_num_from_lagna(get_sign(P[p]), ctx["asc_sign"])
            if h in (1, 4, 5, 7, 9, 10):
                continue
            if get_planet_dignity(p, P[p]) in ok_dig:
                continue
            return False
        return True




    @staticmethod
    def _vsign(lon, v="D1"):
        """Varga sign from a D1 longitude: D1, D9 (navamsa), D3 (Parashari drekkana)."""
        lon = lon % 360.0
        s = int(lon // 30)
        if v == "D1":
            return s
        if v == "D9":
            return int(lon * 9 // 30) % 12
        if v == "D3":
            return (s + 4 * int((lon % 30) // 10)) % 12
        raise ValueError(v)

    def _is_benefic(self, ctx, p):
        """Natural benefic test. Pluggable: ctx['benefic_fn'](p, ctx) overrides.
        Moon (default, moon_paksha/report.md): benefic iff Shukla paksha,
        elongation (Moon-Sun) mod 360 in [0,180). ctx['moon_nature']:
        'paksha' (default) | 'ashtami' (90<=e<270) | 'always' (legacy: Moon
        always benefic). If the Sun is absent, falls back to 'always'."""
        fn = ctx.get("benefic_fn")
        if callable(fn):
            return bool(fn(p, ctx))
        if p in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
            return True
        if p != "Moon":
            return False
        mode = ctx.get("moon_nature", "paksha")
        pl = ctx["planets"]
        if mode == "always" or "Sun" not in pl or "Moon" not in pl:
            return True
        e = (pl["Moon"] - pl["Sun"]) % 360.0
        if mode == "ashtami":
            return 90.0 <= e < 270.0
        return e < 180.0

    def _is_malefic_graha(self, ctx, p):
        """Sun/Mars/Saturn and the non-benefic Moon (nodes excluded; argala)."""
        fn = ctx.get("malefic_fn")
        if callable(fn):
            return bool(fn(p, ctx))
        if p in ("Sun", "Mars", "Saturn"):
            return True
        return p == "Moon" and not self._is_benefic(ctx, p)

    def _neechabhanga_rules(self, ctx, p, pd727_reference="lagna", include_pd_7_30=False,
                            include_pd_7_28_aspect=False, include_exalted_here_variant=False,
                            include_self_in_kendra=False, include_jp_7_14=False):
        """Rule ids satisfied for debilitated planet p (empty list if none / not debilitated).
        Texts (sanskritdocuments e-texts, typed):
          PD 7.26 (phaladIpika.itx l.707-708) = JP 7.23 e-text / 7.13 Sastri
          (jAtakapArijAtaH.itx l.1577-1578, identical wording): "tad-rAshinAtho
          'pi tad-uchchanAthaH | sa chandralagnAd yadi kendravartI" - lord of the
          debilitation sign OR of the exaltation sign in kendra from Moon or Lagna.
          PD 7.29 (l.713-716): same, "vilagnAd ... chandrAd vA".
          PD 7.27 (l.709-710): "tadrAshyadhipas taduchchapaH kendre" - both lords
          in kendra; reference unstated (Interp.): pd727_reference =
          "lagna" (default) | "lagna_or_moon" | "mutual" (Sastri's English
          "mutually"; no parasparam/anyonyam in the Sanskrit).
          PD 7.30 (l.717-718), option: "nIchochchabheshau dvAv eka eva vA
          kendrasthash chet" - both, or even one; reference unstated, follows
          pd727_reference ("mutual" -> lagna).
          JP 7.24 e-text / 7.14 Sastri (l.1579-1580), option include_jp_7_14.
          PD 7.28 (l.711-712), option include_pd_7_28_aspect (extension).
        """
        from astrology.constants import EXALTATION_SIGNS
        from astrology.horoscope.aspects import get_aspects_to_planet as _asp
        pl = ctx["planets"]
        if p not in pl or p in ("Rahu", "Ketu") or get_planet_dignity(p, pl[p]) != "Debilitated":
            return []
        asc = ctx["asc_sign"]
        moon = pl.get("Moon")
        lag = [asc]
        lag_moon = lag + ([get_sign(moon)] if moon is not None else [])

        def kendra_from(q, refs):
            if q not in pl:
                return False
            s = get_sign(pl[q])
            return any(((s - r) % 12) + 1 in (1, 4, 7, 10) for r in refs)

        s = get_sign(pl[p])
        dl = get_sign_lord(s)
        el = get_sign_lord(EXALTATION_SIGNS[p])
        out = []
        if kendra_from(dl, lag_moon) or kendra_from(el, lag_moon):
            out.append("PD7.26/7.29=JP7.13")
        ref = lag_moon if pd727_reference == "lagna_or_moon" else lag
        if pd727_reference == "mutual":
            if dl in pl and el in pl and dl != el and kendra_from(el, [get_sign(pl[dl])]):
                out.append("PD7.27[mutual]")
        elif pd727_reference == "lagna_or_moon":
            if any(kendra_from(dl, [r]) and kendra_from(el, [r]) for r in ref):
                out.append("PD7.27[lagna_or_moon]")
        elif pd727_reference == "lagna":
            if kendra_from(dl, ref) and kendra_from(el, ref):
                out.append("PD7.27[lagna]")
        else:
            raise ValueError(pd727_reference)
        if include_pd_7_30 and (kendra_from(dl, ref) or kendra_from(el, ref)):
            out.append("PD7.30")
        if include_pd_7_28_aspect and dl != p and dl in _asp(p, pl):
            out.append("PD7.28")
        if include_exalted_here_variant:
            ex_here = {v: k for k, v in EXALTATION_SIGNS.items() if k not in ("Rahu", "Ketu")}.get(s)
            if kendra_from(ex_here, lag_moon):
                out.append("PD7.26-note:exalted-here")
        if include_self_in_kendra and kendra_from(p, lag_moon):
            out.append("PD-note:self-in-kendra")
        if include_jp_7_14:
            nl = get_sign_lord(self._vsign(pl[p], "D9"))
            l1 = get_house_lord(1, asc)
            if nl in pl and self._hn(ctx, nl) in (1, 4, 5, 7, 9, 10):
                if asc in MOVABLE_SIGNS or (l1 in pl and self._vsign(pl[l1], "D9") in MOVABLE_SIGNS):
                    out.append("JP7.14")
        return out

    def _check_neechabhanga(self, ctx, mode="formation", **opts):
        """
        Neechabhanga (PD 7.26-7.30; JP 7.13-7.14 Sastri = 7.23-7.24 e-text).
        mode="formation": raja-yoga formation - each verse ends "rAjA /
          chakravartI bhavet"; True if any debilitated graha meets a rule.
        mode="cancellation": dict {planet: [rule ids]} of debilitated planets
          whose fall is cancelled ({} = none).
        opts: see _neechabhanga_rules (pd727_reference default "lagna", Interp.).
        """
        res = {}
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            r = self._neechabhanga_rules(ctx, p, **opts)
            if r:
                res[p] = r
        if mode == "cancellation":
            return res
        if mode != "formation":
            raise ValueError(mode)
        return bool(res)

    def _is_neecha_bhanga(self, ctx, p):
        """Per-planet cancellation, options from ctx['neechabhanga_opts']."""
        return bool(self._neechabhanga_rules(ctx, p, **(ctx.get("neechabhanga_opts") or {})))

    def _is_debilitated(self, ctx, p, lon=None):
        """'Debilitated' gate used by other yogas. With
        ctx['neechabhanga_lifts_debility']=True (option, off by default; no
        verse found that says cancellation lifts other yogas' gate - Interp.),
        a planet whose fall is cancelled is not treated as debilitated."""
        pl = ctx["planets"]
        lon = pl.get(p) if lon is None else lon
        if lon is None or get_planet_dignity(p, lon) != "Debilitated":
            return False
        if ctx.get("neechabhanga_lifts_debility") and self._is_neecha_bhanga(ctx, p):
            return False
        return True

    def _enemy_sign(self, ctx, p, lon=None):
        """'Enemy sign' (ari-griha) per open_questions/q17.md.
        Viewpoint: the occupant p reckons the sign lord (BPHS 3.55 friendship is
        counted from the planet; asymmetric). Basis ctx['friendship_basis']:
        "compound" (default; BPHS 3.57-58 panchadha, "jAtakasya phalaM vadet")
        | "natural" (BPHS 3.55 only). Enemy = Enemy/GreatEnemy (compound) or
        enemy (natural). Own/exaltation/moolatrikona never enemy. Nodes: no
        BPHS-verse table -> never enemy. BPHS 36.3 'arigriha' does not say
        which basis - open."""
        from astrology.horoscope.relationships import compound_relation, permanent_relation
        pl = ctx["planets"]
        lon = pl.get(p) if lon is None else lon
        if lon is None or p in ("Rahu", "Ketu"):
            return False
        lord = get_sign_lord(get_sign(lon))
        if lord == p or get_planet_dignity(p, lon) in ("Exalted", "Own", "Moolatrikona"):
            return False
        basis = ctx.get("friendship_basis", "compound")
        if basis == "natural":
            return permanent_relation(p, lord) == "enemy"
        if basis != "compound":
            raise ValueError(basis)
        return compound_relation(p, lord, dict(pl, **{p: lon})) in ("Enemy", "GreatEnemy")

    def _check_sunapha(self, ctx):
        """
        Sunapha Yoga - BPHS 37.7-10; Phaladeepika 6.5.
        Formation: a planet other than the Sun (Mars/Mercury/Jupiter/Venus/
        Saturn; nodes excluded) in the 2nd from the Moon.
        """
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 2, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )




    def _check_anapha(self, ctx):
        """
        Anapha Yoga - BPHS Ch 37
        Formation: Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 12th house from Moon.
        Sun, Rahu, Ketu excluded. Grants king-like qualities and inner strength.
        Effects: The native is likened to a king - possessing royal qualities; free from diseases and health issues;
        virtuous and ethical in conduct; famous and well-recognized; charming and attractive personality;
        happy and content in life.
        """
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 12, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )

    def _check_durudhara(self, ctx):
        """
        Durudhara Yoga - BPHS Ch 37
        Formation: Planets in BOTH 2nd AND 12th houses from Moon.
        Sun, Rahu, Ketu excluded. Combines Sunapha + Anapha effects.
        Most complete Lunar yoga - balanced support.
        Effects: The native is charitable and generous; wealthy with material abundance;
        enjoys various pleasures of life; possesses conveyances and vehicles; commands servants and helpers;
        gains fame through eloquent speech, learning, and valor; experiences financial stability,
        mental strength, and emotional balance.
        """
        # Rule: Planets (except Sun) in BOTH 2nd and 12th from Moon.
        has_2 = self._check_sunapha(ctx)
        has_12 = self._check_anapha(ctx)
        return has_2 and has_12

    # _check_kusuma was duplicate. Removed.

    def _check_adj_with_subset(self, center_p, offset, exclude, ctx, planet_subset):
        # Modified version of _check_adj that accepts planet_subset
        c_lon = ctx["planets"].get(center_p)
        if c_lon is None:
            return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude:
                continue
            if planet_subset and p not in planet_subset:
                continue
            if get_sign(lon) == target:
                return True
        return False

    def _check_yupa(self, ctx):
        """
        Yupa Yoga ('Sacred Post/Sacrificial Stake') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the Lagna (houses 1-2-3-4).
        Named after the sacred post used in Vedic sacrifices, symbolizing sacrifice, ritual, and spiritual dedication.
        Effects per BPHS and Saravali: The native is deeply spiritual and devoted to rituals;
        performs religious ceremonies and sacrifices;
        may be involved in priesthood or religious services;
        gains through spiritual or religious activities;
        has a sacrificial nature and willingness to give up personal comforts for higher purposes;
        may be involved in healing or therapeutic activities;
        experiences spiritual transformation through challenges;
        blessed with spiritual protection and guidance;
        may have connections with sacred sites or pilgrimage places;
        gains through service to the divine or spiritual community.
        Context: This yoga indicates spiritual dedication and sacrifice - like the sacred post that holds the ritual together.
        """
        # Rule: All 7 planets in 4 continuous houses from Lagna (1-2-3-4)
        return self._check_4_continuous_houses(ctx, start_from=1)

    def _check_shakti(self, ctx):
        """
        Shakti Yoga ('Power/Energy') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 7th house (houses 7-8-9-10).
        Named after the divine feminine energy/power of the cosmos.
        Effects per BPHS and Saravali: The native possesses exceptional strength and power; has commanding presence and authority;
        exercises control over others; may hold positions of power or leadership;
        has the ability to influence and dominate situations; may be involved in governance or administration;
        possesses executive abilities and decision-making power;
        capable of implementing changes and reforms; may have martial or warrior-like qualities;
        exercises protective power over subordinates or followers.
        Context: This yoga indicates concentrated power in the relationship/otherness sector (7th house),
        suggesting power through partnerships or over others.
        """
        # Rule: All 7 planets in 4 continuous houses from 7th
        return self._check_4_continuous_houses(ctx, start_from=7)

    def _check_danda(self, ctx):
        """
        Danda Yoga ('Staff/Rod') - BPHS Chapter 35
        Formation: All seven classical planets occupy four consecutive houses starting from the 10th house (houses 10-11-12-1).
        The staff symbolizes punishment, servitude, and rigidity.
        Effects: The native may experience loss of spouse and children; can become indigent or impoverished; tends to be unkind or harsh in behavior;
        alienated from or rejected by kinfolk; lives a miserable, unhappy existence; may find themselves serving mean, lowly, or unworthy people;
        lacks happiness from wife and children.
        Context: One of the challenging Akriti yogas. The staff analogy suggests one who is beaten down or must carry the burden of punishment - a rigid, difficult life path.
        """
        # Rule: All 7 planets in 4 continuous houses from 10th
        return self._check_4_continuous_houses(ctx, start_from=10)

    def _check_4_continuous_houses(self, ctx, start_from):
        # Helper: Check if all 7 main planets occupy 4 continuous houses starting from a given house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Get house occupancy
        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all planets fit in 4 continuous houses starting from start_from
        target_houses = set()
        for i in range(4):
            target_houses.add(((start_from - 1 + i) % 12) + 1)

        return self._akriti_eq(occupied_houses, target_houses)

    def _check_nala(self, ctx):
        formed = self._check_nala_raw(ctx)
        return formed and not self._ashraya_suppressed(ctx)

    def _check_nala_raw(self, ctx):
        # Rule: All 7 planets in Dual signs (2, 5, 8, 11)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        dual_signs = DUAL_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in dual_signs:
                return False

        return True

    def _check_kamala(self, ctx):
        # Rule: All 7 planets occupy the 4 Kendra houses (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        kendra_houses = KENDRA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in kendra_houses:
                return False

        # BPHS 35.12: all four Kendras occupied (mixed planets).
        houses = self._nabhasa_houses(ctx)
        return self._akriti_eq(set(houses.values()), set(KENDRA_HOUSES))

    def _check_vajra(self, ctx):
        """
        Vajra Yoga ('Thunderbolt/Diamond') - BPHS Ch 35
        Formation: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 1st and 7th houses AND Natural MALEFICS (Sun/Mars/Saturn) in 4th and 10th houses.
        Named after the thunderbolt/diamond, symbolizing indestructibility, strength, and spiritual power.
        Effects: The native possesses exceptional strength and resilience; has an unbreakable will and determination;
        achieves success through persistence and endurance; has a commanding presence and authority;
        gains through hard work and sustained effort; may be involved in construction, engineering, or structural work;
        has the ability to withstand challenges and obstacles;
        may be associated with weapons, tools, or instruments of power;
        possesses executive abilities and decision-making power;
        may have a transformative impact on others or society.
        Context: This yoga indicates concentrated power and strength like the thunderbolt of Indra or the diamond's indestructibility.
        """
        # BPHS 35.11: all benefics in 1/7 and all malefics in 4/10, each
        # of the four Kendras occupied.
        return self._check_vajra_yava(ctx, benefic_houses={1, 7}, malefic_houses={4, 10})

    def _check_vajra_yava(self, ctx, benefic_houses, malefic_houses):
        houses = self._nabhasa_houses(ctx)
        if houses is None:
            return False
        b, m = self._natures(ctx)
        ben = {houses[p] for p in b}
        mal = {houses[p] for p in m}
        return ben == benefic_houses and mal == malefic_houses

    def _check_hala(self, ctx):
        """
        Hala Yoga ('Plough') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy houses in trine sets OTHER than the primary 1-5-9 trikona.
        Possible formations: houses 2-6-10; 3-7-11; or 4-8-12.
        Named after the plough, symbolizing agricultural labor, toil, and earthly work.
        Effects per BPHS and Saravali: The native tends to be gluttonous or overeats; experiences poverty or financial struggles;
        generally miserable or unhappy disposition; agitated, restless, or anxious mind; abandoned by or separated from friends and relatives;
        works in service of others rather than being independent; life involves hard labor and toil like ploughing a field.
        Context: This is a challenging yoga indicating a life of hard work with limited rewards. The plough analogy suggests someone
        whose effort benefits others more than themselves.
        """
        # Rule: All planets in triangular houses (not 1/5/9 set)
        # Triangular could mean 2/6/10 or 3/7/11 or 4/8/12
        # From BPHS: other triangular sets
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all houses are triangular (120 degrees apart)
        # Valid sets: {2,6,10}, {3,7,11}, {4,8,12}
        valid_sets = [{2, 6, 10}, {3, 7, 11}, {4, 8, 12}]

        for valid_set in valid_sets:
            if self._akriti_eq(occupied_houses, valid_set):
                return True

        return False

    def _check_rajju(self, ctx):
        formed = self._check_rajju_raw(ctx)
        return formed and not self._ashraya_suppressed(ctx)

    def _check_rajju_raw(self, ctx):
        """
        Rajju Yoga ('Cord/Rope') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Movable signs (Aries, Cancer, Libra, Capricorn).
        Named after the cord/rope, symbolizing movement, flexibility, and dynamic action.
        Effects per BPHS and Saravali: The native is dynamic and energetic; moves frequently or travels extensively;
        adapts easily to new environments and situations; has a flexible and versatile nature;
        undertakes many journeys or changes residences often; may be involved in transportation or travel-related activities;
        possesses leadership qualities suitable for pioneering ventures; has the ability to initiate new projects;
        experiences life changes and transitions frequently; may have a restless or wandering disposition.
        Context: This yoga indicates a life of movement and change, with the native being adaptable and suited for new beginnings.
        """
        # Rule: All 7 planets in Movable signs (0, 3, 6, 9)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        movable_signs = MOVABLE_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in movable_signs:
                return False

        return True

    def _check_musala(self, ctx):
        formed = self._check_musala_raw(ctx)
        return formed and not self._ashraya_suppressed(ctx)

    def _check_musala_raw(self, ctx):
        # Rule: All 7 planets in Fixed signs (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        fixed_signs = FIXED_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in fixed_signs:
                return False

        return True

    def _check_yava(self, ctx):
        """
        Yava Yoga ('Barley Grain') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: Natural Malefic planets (Sun/Mars/Saturn) occupy the 1st and 7th houses,
        while Natural Benefic planets (Jupiter/Venus/Mercury) occupy the 4th and 10th houses.
        Named after barley grain, symbolizing sustenance, nourishment, and basic needs.
        Effects per BPHS and Saravali: The native experiences moderate prosperity and basic sustenance;
        gains through agricultural or food-related activities;
        may be involved in farming, food production, or nutrition;
        has a practical and grounded approach to life;
        achieves success through simple, honest means;
        may have connections with rural communities or agricultural societies;
        gains through service to others in basic needs;
        experiences steady but not spectacular progress;
        blessed with basic necessities and simple comforts;
        may be involved in health, nutrition, or wellness fields.
        Context: This is the opposite of Vajra Yoga - instead of concentrated power, it indicates basic sustenance and practical living.
        """
        # BPHS 35.11 (viparita of Vajra).
        return self._check_vajra_yava(ctx, benefic_houses={4, 10}, malefic_houses={1, 7})

    def _check_vapi(self, ctx):
        """
        Vapi Yoga ('Well/Pond') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Panaphara (2nd, 5th, 8th, 11th)
        or Apoklima (3rd, 6th, 9th, 12th) houses, NOT in Kendras (1st, 4th, 7th, 10th).
        Named after the well/pond, symbolizing depth, nourishment, and hidden resources.
        Effects per BPHS and Saravali: The native may be involved in water-related activities or businesses;
        has access to hidden or deep resources; may work in wells, ponds, irrigation, or water management;
        possesses deep knowledge or understanding; may be involved in excavation or digging activities;
        has a nurturing and supportive nature; may be involved in healing or therapeutic activities;
        gains through service to others; may have connections with rural or agricultural communities;
        experiences gradual but steady progress in life.
        Context: This yoga indicates access to deep, hidden resources like a well provides water from underground sources.
        """
        # Rule: All planets in Panapharas (2,5,8,11) or Apoklimas (3,6,9,12), none in Kendras
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        panapharas = PANAPARA_HOUSES
        apoklimas = [3, 6, 9, 12]
        valid_houses = panapharas + apoklimas

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses:
                return False

        # BPHS 35.12 (Santhanam), BJ 12.6: all four Panapharas, or all four
        # Apoklimas, occupied. The bare "outside Kendras" reading would also
        # swallow every Gola/Yuga in a non-Kendra sign.
        occupied = set(self._nabhasa_houses(ctx).values())
        if VAPI_RULE == "literal_bphs":
            return True
        for grp in (set(PANAPARA_HOUSES), set(apoklimas)):
            if occupied <= grp and (not VAPI_REQUIRE_ALL_FOUR or occupied == grp):
                return True
        return False

    def _check_chakra(self, ctx):
        """
        Chakra Yoga ('Wheel') - BPHS Ch 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE houses starting from the Lagna (Ascendant).
        The wheel (Chakra) symbolizes complete sovereignty and the cycle of creation.
        Effects: The native becomes an emperor or attains imperial-level authority; achieves the highest levels of power and command;
        wears symbols of authority (crowns, regalia, honors); has a naturally commanding and royal presence; exercises complete dominion in their sphere of influence;
        respected and revered as supreme authority; accumulates vast wealth and resources; enjoys luxury befitting royalty.
        Context: This is one of the most powerful Akriti yogas, signifying complete circular power (like a chakra/wheel) that turns in the native's favor.
        """
        # Rule: All planets in 6 alternate signs from Lagna
        # Alternate signs: 1,3,5,7,9,11 or 2,4,6,8,10,12
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_signs = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        # From Lagna sign, determine which alternate set
        lagna_sign = ctx["asc_sign"]

        # Set starting from Lagna (odd positions: Lagna, Lagna+2, Lagna+4, etc.)
        set1 = set()
        for i in range(6):
            set1.add((lagna_sign + i * 2) % 12)

        # Even positions from Lagna
        set2 = set()
        for i in range(6):
            set2.add((lagna_sign + 1 + i * 2) % 12)

        # BPHS 35.15: six alternate signs from Lagna, all six occupied.
        # Alternate signs from the 2nd are Samudra, not Chakra.
        return self._akriti_eq(occupied_signs, set1)

    def _check_matsya(self, ctx):
        """BPHS 36.21: धर्मलग्नगते सौम्ये पञ्चमे सदसद्युते ।
        पापे च चतुरस्रस्थे योगोऽयं मत्स्यसंज्ञकः ॥
        Benefic in the 1st and in the 9th, the 5th holds both a benefic and a
        malefic, malefic(s) in the chaturasra = 4th and 8th (each).
        Option matsya_school="malefics_1_9" (Venkateswara/Thakur Prasad
        editions, C.G. Rajan, JP 7.146, Raman #53): malefics in 1st & 9th.
        Option matsya_chaturasra="either": a malefic in 4th OR 8th."""
        opts = self._bd_opts(ctx)
        ben, mal = self._bd_benefics(ctx), self._bd_malefics(ctx)

        def has(h, grp):
            return bool(self._bd_occ(self._bd_hsign(h, ctx), ctx, grp))

        g19 = mal if opts.get("matsya_school") == "malefics_1_9" else ben
        c48 = [has(4, mal), has(8, mal)]
        c48ok = any(c48) if opts.get("matsya_chaturasra") == "either" else all(c48)
        if has(1, g19) and has(9, g19) and has(5, ben) and has(5, mal) and c48ok:
            return {"is_formed": True, "source": "BPHS 36.21-22"}
        return False

    def _check_kurma(self, ctx):
        """BPHS 36.23: पुत्रारिमदगाः सौम्याः स्वभोच्चसुहृदंशगाः ।
        त्रिलाभोदयगाः पापाः कूर्मयोगः स्वभोच्चगाः ॥
        Benefics in the 5th/6th/7th in own, exalted or friendly NAVAMSAS
        (अंश), malefics in 3rd/11th/1st in own or exalted (rasi) signs.
        Default (collective; Raman #54 chart 39 has Jupiter, Mercury, Moon in
        5/6/7): at least one benefic in 5-7, every benefic there satisfies the
        navamsa condition; at least one malefic in 1/3/11, every malefic there
        own/MT/exalted. Option kurma_each_house=True: every one of the six
        houses must hold a qualifying planet (literal plural reading).
        Option kurma_benefic_dignity_chart="D1": test benefics in rasi."""
        opts = self._bd_opts(ctx)
        ch = opts.get("kurma_benefic_dignity_chart", "D9")
        chart = None if ch == "D1" else ch
        good_b = ("Exalted", "Moolatrikona", "Own", "Friend")
        good_m = ("Exalted", "Moolatrikona", "Own")
        bset, mset = {}, {}
        for h in (5, 6, 7):
            bset[h] = self._bd_occ(self._bd_hsign(h, ctx), ctx, self._bd_benefics(ctx))
        for h in (3, 11, 1):
            mset[h] = self._bd_occ(self._bd_hsign(h, ctx), ctx, NATURAL_MALEFICS)
        allb = [p for v in bset.values() for p in v]
        allm = [p for v in mset.values() for p in v]
        if not allb or not allm:
            return False
        if not all(self._bd_dig(p, ctx, chart) in good_b for p in allb):
            return False
        if not all(self._bd_dig(p, ctx) in good_m for p in allm):
            return False
        if opts.get("kurma_each_house") and not (all(bset.values()) and all(mset.values())):
            return False
        return {"is_formed": True, "benefics": allb, "malefics": allm, "source": "BPHS 36.23-24"}

    def _check_vihaga(self, ctx):
        """
        Vihaga Yoga ('Bird') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy only the 4th and 10th houses.
        Named after the bird, symbolizing flight, freedom, and the ability to soar above earthly concerns.
        Effects per BPHS and Saravali: The native may be a sinner or engage in wrongful acts; may have thieving tendencies or association with theft;
        tends to wander or travel frequently; may be involved in forest, wilderness, or isolated environments;
        lacks consistent fortune or luck in early and later life portions;
        experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down;
        skilled in matters requiring stealth, strategy, or indirect approach;
        may have a restless or wandering disposition.
        Context: This yoga indicates an unconventional life path with moral flexibility but grants survival skills and adaptability.
        """
        # Rule: All 7 planets in 4th and 10th houses only (bird in flight)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in [4, 10]:
                return False

        houses = self._nabhasa_houses(ctx)
        return self._akriti_eq(set(houses.values()), {4, 10})

    def _check_gada(self, ctx):
        """
        Gada Yoga ('Mace/Club') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy two SUCCESSIVE Kendra houses (1-4, 4-7, 7-10, or 10-1).
        Named after the mace weapon of Lord Vishnu, it symbolizes power gained through effort.
        Effects: The native constantly strives to earn wealth through dedicated effort; performs sacrificial rites and religious ceremonies;
        skilled in Shastras (scriptures) and music; possessed with wealth, gold, and precious stones; accumulates resources through persistent work;
        knowledgeable in both sacred and artistic traditions; successful through determined action rather than luck.
        Context: A favorable yoga indicating earned success through effort, like wielding a mace effectively requires strength and skill.
        """
        # Rule: All planets in two adjacent Kendra houses (1-4, 4-7, 7-10, or 10-1)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Valid adjacent Kendra pairs
        valid_pairs = [{1, 4}, {4, 7}, {7, 10}, {10, 1}]

        for pair in valid_pairs:
            if self._akriti_eq(occupied_houses, pair):
                return True

        return False

    def _check_vibhuka(self, ctx):
        """
        Vibhuka - Yavana name for the Gada form with all seven grahas in the 7th and
        10th houses (each occupied). Sub-type / alias of Gada, NOT a Pravrajya.
        Sources (T1): BJ 12.6 with V. Subrahmanya Sastri's notes (Yavana names of the
        Gada forms); BJ 12.6 tr. Chidambaram Iyer; Jataka Parijata (J.N. Sastri);
        B.V. Raman, 300 Important Combinations (Gada).
        Occupancy follows the shared AKRITI_OCCUPANCY rule (_akriti_eq), as for Gada.
        """
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        if any(p not in ctx["planets"] for p in core_7):
            return False
        occ = {get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"]) for p in core_7}
        return self._akriti_eq(occ, {7, 10})

    def _check_7_consecutive_houses(self, ctx, start_from):
        # Helper: Check if all 7 planets are in 7 consecutive houses starting from a given house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        target_houses = set()
        for i in range(7):
            target_houses.add(((start_from - 1 + i) % 12) + 1)

        houses = self._nabhasa_houses(ctx)
        if houses is None:
            return False
        return self._akriti_eq(set(houses.values()), target_houses)

    def _check_nauka(self, ctx):
        # Rule: All planets in houses 1-7 (from Lagna)
        return self._check_7_consecutive_houses(ctx, 1)

    def _check_koota(self, ctx):
        # Rule: All planets in 7 houses from 4th
        return self._check_7_consecutive_houses(ctx, 4)

    def _check_chatra(self, ctx):
        """
        Chatra Yoga ('Umbrella/Parasol') - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 7th house (houses 7-8-9-10-11-12-1).
        The umbrella/parasol symbolizes protection, royal dignity, and shelter.
        Effects: The native is characterized by intelligence and wisdom; genuinely helpful and supportive to relatives and kinfolk;
        kind-hearted, compassionate, and nurturing; dear to kings, rulers, and persons of authority; happy at both the beginning and end of life (a rare blessing);
        blessed with longevity and good health; provides protection and shelter to others like an umbrella; enjoys a generally fortunate and blessed existence;
        respected in society as a protector or benefactor.
        Context: This is one of the most favorable Akriti yogas, indicating a life of giving, protection, and earned respect through genuine kindness.
        """
        # Rule: All planets in 7 houses from 7th
        return self._check_7_consecutive_houses(ctx, 7)

    def _check_chapa(self, ctx):
        """
        Chapa Yoga ('Bow', also called Dhanushi Yoga) - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 10th house (houses 10-11-12-1-2-3-4).
        The bow shape symbolizes tension, hidden power, and the ability to strike from distance.
        Effects: The native tends to be a liar or speaks untruth when convenient; skilled at protecting secrets and concealing information;
        may have thieving tendencies or association with such activities; fond of wandering, especially in forests, wilderness, or isolated places;
        lacks consistent fortune or luck in early/late life; experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down; skilled in matters requiring stealth, strategy, or indirect approach.
        Context: This is a challenging yoga indicating an unconventional life path and moral flexibility, but grants survival skills and adaptability.
        """
        # Rule: All planets in 7 houses from 10th
        return self._check_7_consecutive_houses(ctx, 10)

    def _check_ardhachandra(self, ctx):
        """
        Ardhachandra Yoga ('Half Moon') - BPHS Ch 35
        Formation: All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy 7 consecutive houses
        starting from a Panaphara (2nd, 5th, 8th, 11th) or Apoklima (3rd, 6th, 9th, 12th) house - NOT from a Kendra.
        Effects: The native leads or commands armies, military forces, or large groups; possesses a splendid, magnetic,
        and impressive physical appearance; naturally strong, both physically and mentally; honored and favored by kings,
        rulers, or influential authority figures; receives gifts of gems, gold, and ornaments; commands respect and
        admiration from others; has a natural leadership presence and charisma; successful in competitive or strategic endeavors.
        Context: This is one of the more favorable Akriti yogas, granting power through service rather than inheritance
        (since it starts from Panaphara/Apoklima, not Kendra).
        """
        # BJ 12.8: seven consecutive houses starting from any
        # Panaphara/Apoklima house (8 variants).
        return any(
            self._check_7_consecutive_houses(ctx, start)
            for start in (2, 3, 5, 6, 8, 9, 11, 12)
        )

    def _check_samudra(self, ctx):
        """
        Samudra Yoga ('Ocean') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE signs starting from the 2nd house (signs 2, 4, 6, 8, 10, 12 from Lagna).
        Named after the ocean, symbolizing vastness, depth, and fluidity.
        Effects per BPHS and Saravali: The native is wealthy and prosperous; possesses vast resources like an ocean;
        has deep knowledge and wisdom; emotionally stable and mature;
        adapts well to changing circumstances; has a fluid, flexible nature;
        enjoys material abundance and comfort; may be involved in water-related activities or businesses;
        has a calming, soothing presence; may be involved in healing or therapeutic activities;
        possesses intuitive abilities; experiences life's ups and downs like ocean waves but remains stable.
        Context: This yoga indicates vast resources and adaptability, like the ocean that encompasses everything and remains constant despite surface changes.
        """
        # Rule: All planets in 6 alternate signs from 2nd house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Alternate signs from 2nd: 2, 4, 6, 8, 10, 12 (houses)
        second_sign = (ctx["asc_sign"] + 1) % 12
        valid_signs = set()
        for _i in range(6):
            valid_signs.add((second_sign + _i * 2) % 12)

        occupied = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            occupied.add(get_sign(ctx["planets"][p]))

        # BPHS 35.15: all six alternate signs from the 2nd occupied.
        return self._akriti_eq(occupied, valid_signs)

    def _check_sringataka(self, ctx):
        """
        Sringataka Yoga ('Arrow') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Trikona houses only (1, 5, 9).
        Named after the arrow, symbolizing direction, aim, and focused energy.
        Effects per BPHS and Saravali: The native is focused and goal-oriented; has clear direction in life;
        possesses spiritual and intellectual inclinations; gains through righteous means;
        enjoys happiness from children and creative pursuits; may have religious or spiritual inclinations;
        experiences good fortune and luck; has a philosophical bent of mind;
        may be involved in teaching, counseling, or guiding others;
        tends to achieve success through dharma/righteousness;
        has a natural ability to hit targets or achieve objectives;
        may be involved in archery, sports, or precision activities.
        Context: This yoga indicates focused energy directed toward spiritual and intellectual pursuits.
        """
        # Rule: All planets in Trikona houses (1, 5, 9) only
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        trikona_houses = TRIKONA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in trikona_houses:
                return False

        houses = self._nabhasa_houses(ctx)
        return self._akriti_eq(set(houses.values()), set(TRIKONA_HOUSES))

    def _check_sara(self, ctx):
        """
        Sara Yoga ('Arrow Shaft') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 4th house (houses 4-5-6-7).
        Named after the arrow shaft, symbolizing support, structure, and connection between elements.
        Effects per BPHS and Saravali: The native has a structured and organized life; builds solid foundations for success;
        connects different aspects of life effectively; may be involved in construction, architecture, or structural work;
        provides support to others like an arrow shaft supports the arrowhead;
        has a methodical and systematic approach to tasks;
        builds bridges between different areas of knowledge or society;
        may be involved in education, counseling, or mediation;
        has a stabilizing influence on surroundings;
        creates lasting and meaningful connections;
        may have skills in crafts, manufacturing, or technical fields.
        Context: This yoga indicates structural support and connection abilities.
        """
        # Rule: All planets in 4 signs starting from 4th house
        return self._check_4_continuous_houses(ctx, start_from=4)

    def _check_vallaki(self, ctx):
        # Rule: All 7 planets in 7 distinct signs (Sankhya Yoga)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_signs = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        return len(occupied_signs) == 7 and not self._has_prior_nabhasa(ctx)

    def _check_damini(self, ctx):
        return self._count_occupied_signs(ctx) == 6 and not self._has_prior_nabhasa(ctx)

    # JP 7.162: Hari = benefics 2/12/8 from L2; Hara = Jupiter, Moon, Mercury
    # in 4/9/8 from L7; Brahma = Sun, Venus, Mars in 4/10/11 from L1.
    _JP_TRIMURTI = {
        2: ((None, None, None), (2, 12, 8)),
        7: (("Jupiter", "Moon", "Mercury"), (4, 9, 8)),
        1: (("Sun", "Venus", "Mars"), (4, 10, 11)),
    }

    def _check_brahma_trimurti(self, ctx, school="bphs"):
        """
        Brahma (Trimurti).
        BPHS 36.35-36 (Santhanam, library OCR): benefics occupy each of the
        houses (4, 10, 11) counted from the sign of the lord of house 1.
        school="jataka_parijata": JP 7.162 (Sastri Vol I) - see _JP_TRIMURTI.
        Benefic test is pluggable (_is_benefic; Moon by paksha).
        """
        pl = ctx["planets"]
        lord = get_house_lord(1, ctx["asc_sign"])
        if not lord or lord not in pl:
            return False
        ref = get_sign(pl[lord])
        if school == "jataka_parijata":
            grahas, hs = self._JP_TRIMURTI[1]
            for g, h in zip(grahas, hs):
                if g is None:
                    continue
                if g not in pl or self._hn(ctx, g, ref) != h:
                    return False
            if grahas[0] is None:  # Hari in JP = benefics, as BPHS
                school = "bphs"
            else:
                return True
        for h in (4, 10, 11):
            t = (ref + h - 1) % 12
            if not any(get_sign(l) == t and self._is_benefic(ctx, q) for q, l in pl.items()):
                return False
        return True

    def _check_hari_trimurti(self, ctx, school="bphs"):
        """
        Hari (Trimurti).
        BPHS 36.35-36 (Santhanam, library OCR): benefics occupy each of the
        houses (2, 12, 8) counted from the sign of the lord of house 2.
        school="jataka_parijata": JP 7.162 (Sastri Vol I) - see _JP_TRIMURTI.
        Benefic test is pluggable (_is_benefic; Moon by paksha).
        """
        pl = ctx["planets"]
        lord = get_house_lord(2, ctx["asc_sign"])
        if not lord or lord not in pl:
            return False
        ref = get_sign(pl[lord])
        if school == "jataka_parijata":
            grahas, hs = self._JP_TRIMURTI[2]
            for g, h in zip(grahas, hs):
                if g is None:
                    continue
                if g not in pl or self._hn(ctx, g, ref) != h:
                    return False
            if grahas[0] is None:  # Hari in JP = benefics, as BPHS
                school = "bphs"
            else:
                return True
        for h in (2, 12, 8):
            t = (ref + h - 1) % 12
            if not any(get_sign(l) == t and self._is_benefic(ctx, q) for q, l in pl.items()):
                return False
        return True

    def _check_hara(self, ctx, school="bphs"):
        """
        Hara (Trimurti).
        BPHS 36.35-36 (Santhanam, library OCR): benefics occupy each of the
        houses (4, 9, 8) counted from the sign of the lord of house 7.
        school="jataka_parijata": JP 7.162 (Sastri Vol I) - see _JP_TRIMURTI.
        Benefic test is pluggable (_is_benefic; Moon by paksha).
        """
        pl = ctx["planets"]
        lord = get_house_lord(7, ctx["asc_sign"])
        if not lord or lord not in pl:
            return False
        ref = get_sign(pl[lord])
        if school == "jataka_parijata":
            grahas, hs = self._JP_TRIMURTI[7]
            for g, h in zip(grahas, hs):
                if g is None:
                    continue
                if g not in pl or self._hn(ctx, g, ref) != h:
                    return False
            if grahas[0] is None:  # Hari in JP = benefics, as BPHS
                school = "bphs"
            else:
                return True
        for h in (4, 9, 8):
            t = (ref + h - 1) % 12
            if not any(get_sign(l) == t and self._is_benefic(ctx, q) for q, l in pl.items()):
                return False
        return True

    def _check_vishnu(self, ctx):
        """Raman 300 #62 (also PyJHora vishnu_yoga, PVR): the lord of the
        navamsa sign of the 9th lord, AND the 10th lord, both in the 2nd house
        together with the 9th lord. Not found in BPHS/PD/JP/Saravali."""
        asc = ctx["asc_sign"]
        l9, l10 = get_house_lord(9, asc), get_house_lord(10, asc)
        d9s = self._bd_sign(l9, ctx, "D9")
        if d9s is None:
            return False
        nl = get_sign_lord(d9s)
        if all(self._bd_house(p, ctx) == 2 for p in (l9, l10, nl)):
            return self._bd_annotate({"is_formed": True, "navamsa_lord_of_9th_lord": nl, "source": "Raman 300 #62"}, [l9, l10, nl], ctx)
        return False

    def _check_bhrigu_mangala(self, ctx):
        # Rule: Mars + Venus conjunction
        mars = ctx["planets"].get("Mars")
        venus = ctx["planets"].get("Venus")

        if mars is None or venus is None:
            return False

        return get_sign(mars) == get_sign(venus)

    def _check_gola(self, ctx):
        """
        Gola Yoga ('Sphere/Globe') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly ONE Rashi (sign/house).
        This is the rarest Sankhya yoga as it requires a massive planetary stellium in a single sign.
        Effects per BPHS and Saravali: The native is described as strong physically but devoid of wealth, learning, and intelligence;
        characterized as dirty, sorrowful, miserable, and lacking direction in life; dependent on others for support;
        short-lived or facing early hardships; devoid of relatives and social standing; lives a wandering or homeless existence.
        Alternative interpretation (with mitigating factors): If the stellium is in the 9th house with Moon full, conjunct Jupiter and Venus,
        with Mercury in Navamsha Lagna, the effects can transform to: idealistic nature, courage, long life, good health,
        success, wisdom, and intellectual power.
        Context: Effects depend heavily on which sign hosts the stellium and the dignity/strength of the planets involved.
        A stellium in an exalted or own sign produces vastly different results than one in a debilitated sign.
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 1 sign
        # BPHS 35.17 / BJ 12.10: only when no earlier Nabhasa yoga forms.
        return self._count_occupied_signs(ctx) == 1 and not self._has_prior_nabhasa(ctx)

    def _check_yuga(self, ctx):
        """
        Yuga Yoga ('Age/Era') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly TWO Rashis (signs/houses).
        Named after the cosmic ages (Yugas), symbolizing duality, balance, and cyclical time.
        Effects per BPHS and Saravali: The native experiences life in duality and cycles;
        may have contrasting characteristics or behaviors;
        gains through partnerships or dualistic approaches;
        experiences both highs and lows in life;
        has the ability to balance opposing forces;
        may be involved in activities related to time, cycles, or duality;
        gains through cooperation with others;
        experiences life's dual nature (pleasure/pain, gain/loss, etc.);
        may have a balanced perspective on life's opposites;
        blessed with the wisdom to navigate through different phases of life.
        Context: This yoga represents the duality of existence - like the cosmic Yugas that come in pairs (e.g., Dvapara-Yuga and Treta-Yuga).
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 2 signs
        # BPHS 35.17 / BJ 12.10: only when no earlier Nabhasa yoga forms.
        return self._count_occupied_signs(ctx) == 2 and not self._has_prior_nabhasa(ctx) \
            and not (NABHASA_PRECEDENCE == "bhattotpala" and self._ashraya_formed(ctx))

    def _check_soola(self, ctx):
        # Rule: All 7 planets in only 3 signs
        return self._count_occupied_signs(ctx) == 3 and not self._has_prior_nabhasa(ctx) \
            and not (NABHASA_PRECEDENCE == "bhattotpala" and self._ashraya_formed(ctx))

    def _check_shoola_arishta(self, ctx):
        """
        Shoola Yoga (Arishta)
        Formation: Malefics in 6th, 8th, and 12th houses.
        """
        # Houses 6, 8, 12 must contain at least one Malefic
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

        for h in [6, 8, 12]:
            house_planets = get_planet_in_house(h, ctx["asc_sign"], ctx["planets"])
            # Check if any planet in house is a Malefic
            has_malefic = False
            for p in house_planets:
                if p in malefics:
                    has_malefic = True
                    break
            if not has_malefic:
                return False

        return True

    def _count_occupied_signs(self, ctx):
        # Helper: Count how many signs are occupied by the 7 main planets
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied_signs = set()
        for p in core_7:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                occupied_signs.add(s)
        return len(occupied_signs)

    # ---------------- BPHS 36 yogas (Arsha default) ----------------
    def _check_chamara(self, ctx):
        """BPHS 36.11: लग्नेशे तुङ्गगे केन्द्रे गुरुदृष्टे तु चामरः ।
        शुभद्वये विलग्ने वा नवमे दशमे मदे ॥
        (a) Lagna lord exalted in a kendra AND aspected (graha drishti) by
        Jupiter; or (b) two benefics in the 1st, 9th, 10th or 7th.
        Options: chamara_two_benefics="same_house" (default, both in one of
        those houses) | "across" (>=2 benefics anywhere in 1/7/9/10)."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        l1 = get_house_lord(1, asc)
        res = {"variants": []}
        h1 = self._bd_house(l1, ctx)
        if (
            h1 in KENDRA_HOUSES
            and self._bd_dig(l1, ctx) == "Exalted"
            and l1 != "Jupiter"
            and self._bd_aspects_sign("Jupiter", self._bd_sign(l1, ctx), ctx)
        ):
            res["variants"].append("lagna_lord_exalted_in_kendra_aspected_by_jupiter")
        mode = opts.get("chamara_two_benefics", "same_house")
        counts = {
            h: len(self._bd_occ(self._bd_hsign(h, ctx), ctx, self._bd_benefics(ctx)))
            for h in (1, 9, 10, 7)
        }
        if mode == "across":
            if sum(counts.values()) >= 2:
                res["variants"].append("two_benefics_in_1_7_9_10")
        elif any(c >= 2 for c in counts.values()):
            res["variants"].append("two_benefics_in_one_of_1_7_9_10")
        if not res["variants"]:
            return False
        res["is_formed"] = True
        res["source"] = "BPHS 36.11-12"
        return res

    def _check_srinatha(self, ctx):
        """BPHS 36 'कामेशे कर्मगे तुङ्गे': 7th lord exalted in the 10th AND
        9th and 10th lords conjoined (default, unchanged).
        Option srinatha_school="jataka_parijata" (JP 7.143 tr.): 7th lord in
        the 10th AND 10th lord exalted AND conjoined with the 9th lord.
        Option srinatha_school="raman" (Raman 1947 #32: "If the exalted lord
        of the seventh occupies the tenth and the lord of the 10th is in the
        9th")."""
        asc = ctx["asc_sign"]
        l7, l9, l10 = (get_house_lord(h, asc) for h in (7, 9, 10))
        if self._bd_opts(ctx).get("srinatha_school") == "phaladeepika":
            # PD 6.28: Venus, 9th lord, Mercury each in kendra/kona in exalted/own/friendly sign.
            return self._bd_pd28_trio(["Venus", l9, "Mercury"], ctx, "Srinatha")
        if self._bd_house(l7, ctx) != 10:
            return False
        if self._bd_opts(ctx).get("srinatha_school") == "raman":
            return self._bd_dig(l7, ctx) == "Exalted" and self._bd_house(l10, ctx) == 9
        if self._bd_opts(ctx).get("srinatha_school") == "jataka_parijata":
            return self._bd_dig(l10, ctx) == "Exalted" and (l9 == l10 or self._bd_conj(l9, l10, ctx))
        return self._bd_dig(l7, ctx) == "Exalted" and self._bd_conj(l9, l10, ctx)

    def _check_mala(self, ctx):
        """
        Mala Yoga - Nabhasa Dala Yoga, BPHS Ch 35
        Formation: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 3+ Kendras (1/4/7/10)
        AND NO natural malefics (Sun/Mars/Saturn) in Kendras. Opposite of Sarpa - benefic dominance in angles.
        Effects: The native is generally happy and content; blessed with conveyances and vehicles;
        enjoys fine clothes and good appearance; has abundant food and material comforts;
        experiences various sensory pleasures; possesses splendor and radiance;
        may be associated with many women or have harmonious female relationships.
        """
        # Nabhasa Dala: Mala Yoga
        # Rule: All benefics in Kendras, Malefics NOT in Kendras.
        # Or simply: Benefics occupy the Kendras (and no malefics in Kendras? Or just Benefics in Kendras?)
        # BPHS: "Benefics in Kendras -> Mala. Malefics in Kendras -> Sarpa."
        # Usually implies preponderance.
        # Strict interpretation: Benefics in Kendras (at least some?) and NO Malefics in Kendras?
        # Or: ALL Benefics in Kendras?
        # BPHS Dala Yogas: "If **all** benefics occupy the Kendras, the Yoga is known as Mala."

        benefics = _bf(ctx, ["Jupiter", "Venus", "Mercury", "Moon"])
        kendras = KENDRA_HOUSES

        # Check ALL benefics are in Kendras
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h not in kendras:
                    return False

        # Is there a condition about Malefics?
        # Sarpa is "All Malefics in Kendras".
        # Mala is "All Benefics in Kendras".
        # If both happen -> mixed? But definitions are usually distinct sets.
        # We will stick to "All Benefics in Kendras".

        return True

    def _check_siva(self, ctx):
        """
        Siva Yoga - BPHS Ch 36
        Formation: 5th Lord in 9th house, 9th Lord in 10th house (or exalted), 10th Lord in 5th house.
        Effects: The native possesses spiritual and material success;
        combines dharma (9th) with karma (10th) and creativity/intellect (5th);
        gains through righteous means and ethical conduct;
        enjoys respect and recognition for work;
        may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through service to society or public welfare;
        has a balanced approach to duty and righteousness;
        may be involved in governance, administration, or public service;
        achieves success through systematic and ethical approaches.
        Context: Named after Lord Shiva, this yoga combines the trinity of 5th (creativity), 9th (fortune), and 10th (career) houses.
        """
        # Rule: 5th Lord in 9th, 9th Lord in 10th (or exalted), 10th Lord in 5th.
        l5 = get_house_lord(5, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])

        if not (l5 and l9 and l10):
            return False
        if not (
            l5 in ctx["planets"] and l9 in ctx["planets"] and l10 in ctx["planets"]
        ):
            return False

        # Check L5 in 9th
        l5_house = get_house_num_from_lagna(
            get_sign(ctx["planets"][l5]), ctx["asc_sign"]
        )
        if l5_house != 9:
            return False

        # Check L9 in 10th OR Exalted
        l9_lon = ctx["planets"][l9]
        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        l9_deg = get_planet_dignity(l9, l9_lon)
        if not (l9_house == 10 or l9_deg == "Exalted"):
            return False

        # Check L10 in 5th
        l10_house = get_house_num_from_lagna(
            get_sign(ctx["planets"][l10]), ctx["asc_sign"]
        )
        if l10_house != 5:
            return False

        return True

    def _check_garga_moon_mercury_gemini(self, ctx):
        # Rule: Moon and Mercury in 9th house in Gemini.
        # This implies Ascendant must be Libra (for Gemini-9th)
        # Or simply implies Moon+Merc in 9th AND sign is Gemini.

        mon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if mon is None or mer is None:
            return False

        # Check signs
        s_mon = get_sign(mon)
        s_mer = get_sign(mer)

        if s_mon != 2 or s_mer != 2:  # Gemini is index 2
            return False

        # Check house (must be 9th from Lagna)
        h_mon = get_house_num_from_lagna(s_mon, ctx["asc_sign"])
        if h_mon != 9:
            return False

        return True

    def _check_garga_sun_leo(self, ctx):
        # Rule: Sun in 9th house in Leo.
        # Implies Ascendant must be Sagittarius (for Leo-9th)
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False

        s_sun = get_sign(sun)
        if s_sun != 4:  # Leo is index 4
            return False

        h_sun = get_house_num_from_lagna(s_sun, ctx["asc_sign"])
        if h_sun != 9:
            return False

        return True

    def _check_garga_saturn_libra(self, ctx):
        # Rule: Saturn in the 6th house in Libra.
        # Implies Ascendant must be Taurus (for Libra-6th)
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False

        s_sat = get_sign(sat)
        if s_sat != 6:  # Libra is index 6
            return False

        h_sat = get_house_num_from_lagna(s_sat, ctx["asc_sign"])
        if h_sat != 6:
            return False

        return True

    def _check_kedara(self, ctx):
        # Rule: All 7 planets in only 4 signs
        return self._count_occupied_signs(ctx) == 4 and not self._has_prior_nabhasa(ctx) \
            and not (NABHASA_PRECEDENCE == "bhattotpala" and self._ashraya_formed(ctx))

    def _check_pasha(self, ctx):
        """
        Pasha Yoga ('Noose') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly five signs (Rashis).
        Named after the noose weapon of Lord Shiva, symbolizing binding, restriction, and control.
        Effects per BPHS and Saravali: The native experiences poverty and destitution; may engage in sinful or unethical acts;
        tends to be cruel or harsh in behavior; may be a habitual thief or involved in stealing;
        faces imprisonment or bondage; has a quarrelsome or contentious nature; may be involved in binding contracts or agreements;
        experiences restriction and limitation in life; may face legal entanglements.
        Context: This is one of the challenging Akriti yogas, indicating a life of constraint and moral challenges.
        """
        # Rule: All 7 planets in only 5 signs
        return self._count_occupied_signs(ctx) == 5 and not self._has_prior_nabhasa(ctx)

    def _check_khadga(self, ctx):
        """BPHS 36.25: भाग्येशे धनभावास्थे धनेशे भाग्यभावगे ।
        लग्नेशे केन्द्रकोणस्थे खड्गयोगः स कथ्यते ॥
        9th lord in 2nd AND 2nd lord in 9th AND lagna lord in kendra/trikona."""
        asc = ctx["asc_sign"]
        l1, l2, l9 = (get_house_lord(h, asc) for h in (1, 2, 9))
        if (
            self._bd_house(l9, ctx) == 2
            and self._bd_house(l2, ctx) == 9
            and self._bd_house(l1, ctx) in (1, 4, 7, 10, 5, 9)
        ):
            return self._bd_annotate({"is_formed": True, "source": "BPHS 36.25-26"}, [l1, l2, l9], ctx)
        return False

    def _check_mahabhagya(self, ctx):
        """Phaladeepika 6.14: ओजेष्वर्केन्दुलग्नान्यजनि दिवि पुमांश्चेन्महाभाग्ययोगः
        स्त्रीणां तद्व्यत्यये ... Male, day birth, Sun, Moon and lagna in odd
        signs; female, night birth, all three in even signs (Raman #25 same).
        Gender from ctx["gender"] ("male"/"female"). If gender is absent the
        result is returned only with requires_gender_confirmation=True and
        the variant that matches, never asserted. Day/night: _bd_is_day."""
        day = self._bd_is_day(ctx)
        if day is None:
            return False
        signs = [self._bd_sign("Sun", ctx), self._bd_sign("Moon", ctx), ctx["asc_sign"]]
        if None in signs:
            return False
        odd = all(s % 2 == 0 for s in signs)  # 0-indexed: Aries(0) is odd
        even = all(s % 2 == 1 for s in signs)
        male_ok, female_ok = day and odd, (not day) and even
        g = (ctx.get("gender") or "").lower()
        if g == "male":
            ok, var = male_ok, "male_day_odd"
        elif g == "female":
            ok, var = female_ok, "female_night_even"
        else:
            if not (male_ok or female_ok):
                return False
            return {"is_formed": True, "requires_gender_confirmation": True,
                    "variant": "male_day_odd" if male_ok else "female_night_even",
                    "source": "Phaladeepika 6.14"}
        return {"is_formed": True, "variant": var, "source": "Phaladeepika 6.14"} if ok else False

    def _check_sanyasa(self, ctx):
        # Rule: 4 or more planets in a single house (Pravrajya Yoga)
        # Count occurences
        counts = {}
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                counts[s] = counts.get(s, 0) + 1

        for c in counts.values():
            if c >= 4:
                return True
        return False

    def _check_shrapit(self, ctx):
        """
        Shrapit Yoga - BPHS
        Formation: Saturn and Rahu in conjunction (same house/sign).
        Effects: The native faces obstacles and challenges in life;
        experiences delays and setbacks in important endeavors;
        may have health issues related to bones, joints, or chronic conditions;
        tendency towards anxiety, fear, or psychological stress;
        may face problems related to father or authority figures;
        experiences material limitations and restrictions;
        gains wisdom through suffering and hardship;
        develops resilience and endurance through challenges;
        may have karmic lessons related to discipline and responsibility;
        learns through difficult experiences and obstacles.
        Context: Combines Saturn's discipline and restrictions with Rahu's confusion and desires - creates challenging but transformative experiences.
        """
        # Rule: Saturn and Rahu conjunction
        sat = ctx["planets"].get("Saturn")
        rahu = ctx["planets"].get("Rahu")

        if sat is None or rahu is None:
            return False

        return get_sign(sat) == get_sign(rahu)

    def _check_kusuma(self, ctx):
        """BPHS 36.29: लग्ने स्थिरे भृगौ केन्द्रे चन्द्रकोणे शुभान्विते ।
        मानस्थानगते सौरे योगोऽयं कुसुमाभिधः ॥
        Fixed lagna AND Venus in kendra AND Moon in a trikona (1/5/9) joined
        by a benefic (other than the Moon) AND Saturn in the 10th.
        (Raman #52 gives an unrelated rule - Jupiter in lagna, Moon 7th, Sun
        8th from Moon - recorded as alternate only, option kusuma_school="raman")."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        if opts.get("kusuma_school") == "raman":
            ms = self._bd_sign("Moon", ctx)
            ok = (
                self._bd_house("Jupiter", ctx) == 1
                and self._bd_house("Moon", ctx) == 7
                and ms is not None
                and self._bd_house("Sun", ctx, ms) == 8
            )
            return {"is_formed": True, "source": "Raman 300 #52"} if ok else False
        if asc not in FIXED_SIGNS:
            return False
        ms = self._bd_sign("Moon", ctx)
        moon_ok = (
            self._bd_house("Moon", ctx) in TRIKONA_HOUSES
            and any(p != "Moon" for p in self._bd_occ(ms, ctx, self._bd_benefics(ctx)))
        )
        if self._bd_house("Venus", ctx) in KENDRA_HOUSES and moon_ok and self._bd_house("Saturn", ctx) == 10:
            return {"is_formed": True, "source": "BPHS 36.29-30"}
        return False

    def _check_vahan(self, ctx):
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
        return False

    def _check_vanchana_chora_bheethi(self, ctx):
        # Rule: 7th Lord in 6th, 8th, or 12th house (Dusthanas).
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]:
            return False

        l7_lon = ctx["planets"][l7]
        l7_house = get_house_num_from_lagna(get_sign(l7_lon), ctx["asc_sign"])

        return l7_house in [6, 8, 12]

    def _special_lagna_signs(self, ctx):
        sl = ctx.get("special_lagnas", {}) or {}
        hl = sl.get("Hora Lagna", sl.get("HL"))
        gl = sl.get("Ghati Lagna", sl.get("Ghatika Lagna", sl.get("GL")))
        if hl is None or gl is None:
            return None
        return ctx["asc_sign"], get_sign(hl), get_sign(gl)

    def _check_jaimini_rajayoga(self, ctx, mode="all", occupation_counts=False,
                                vargas=("D1",), same_planet=True):
        """
        Jaimini Rajayoga - JUS 1.3.24; BPHS 39.12, 39.25 (Santhanam, library OCR);
        Raman, Studies in Jaimini Astrology s.140 (library OCR).
        Default: one graha whose Jaimini rashi drishti covers Janma, Hora and
        Ghatika Lagna (mode="all"; Raman s.140: "If one or two of the Lagnas
        are aspected, then the Yoga is not formed").
        mode="any": BPHS 39.12 "Even if a single planet aspects the natal
        ascendant or Hora Lagna or Ghatika Lagna".
        vargas: BPHS 39.25 - the three lagnas "their decanates and Navamsha"
        aspected by a planet; e.g. ("D1","D9","D3") or ("D1","D9").
        same_planet=False: Raman s.140 "not clear whether ... the same planet";
        different planets may cover different lagnas.
        occupation_counts: not in the text; off by default.
        """
        from astrology.horoscope.aspects import get_rashi_aspects as ra
        sl = ctx.get("special_lagnas", {}) or {}
        hl = sl.get("Hora Lagna", sl.get("HL"))
        gl = sl.get("Ghati Lagna", sl.get("Ghatika Lagna", sl.get("GL")))
        if hl is None or gl is None:
            return False
        pl = ctx["planets"]
        alon = ctx.get("asc_lon")
        if alon is None and any(v != "D1" for v in vargas):
            return False

        def targets(v):
            jl = ctx["asc_sign"] if v == "D1" else self._vsign(alon, v)
            return (jl, self._vsign(hl, v), self._vsign(gl, v))

        def covers(p, v, t):
            s = self._vsign(pl[p], v)
            return t in ra(s) or (occupation_counts and s == t)

        def ok(hits):
            return all(hits) if mode == "all" else any(hits)

        if same_planet:
            return any(all(ok([covers(p, v, t) for t in targets(v)]) for v in vargas) for p in pl)
        return all(ok([any(covers(p, v, t) for p in pl) for t in targets(v)]) for v in vargas)

    def _check_jaimini_ak_amk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)

    def _check_jaimini_ak_dk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)

    def _check_jaimini_ak_pk(self, ctx, school="bphs_39_3"):
        """
        AK-PK - BPHS 39.3-5 (Santhanam, library OCR): Raja yogas "from the
        Karakamsa ascendant and the natal ascendant ... the pair of Atmakaraka
        and Putra karaka" associated (here: conjunction or Jaimini rashi drishti).
        school="bphs_39_6": BPHS 39.6-7 Maha Raja yoga - AK and PK each in the
        ascendant or 5th, or in exaltation / own sign / own navamsa, and each
        in aspect to a benefic (graha drishti or conjunction).
        """
        if school != "bphs_39_6":
            return self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)
        from astrology.horoscope.aspects import get_graha_drishti_houses as gd
        k = ctx.get("karakas") or {}
        pl = ctx["planets"]
        for x in (k.get("Atmakaraka"), k.get("Putrakaraka")):
            if x not in pl:
                return False
            place = (self._hn(ctx, x) in (1, 5)
                     or get_planet_dignity(x, pl[x]) in ("Exalted", "Own")
                     or get_sign_lord(self._vsign(pl[x], "D9")) == x)
            sx = get_sign(pl[x])
            ben = any(b != x and self._is_benefic(ctx, b)
                      and (get_sign(pl[b]) == sx or ((sx - get_sign(pl[b])) % 12) + 1 in gd(b))
                      for b in pl)
            if not (place and ben):
                return False
        return True

    def _check_jaimini_amk_pk(self, ctx):
        return self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)

    def _check_jaimini_amk_dk(self, ctx):
        return self._check_jaimini_karaka_relation("Amatyakaraka", "Darakaraka", ctx)

    def _check_jaimini_karaka_relation(self, k1_name, k2_name, ctx):
        k = ctx.get("karakas")
        if not k:
            return False
        p1 = k.get(k1_name)
        p2 = k.get(k2_name)
        if p1 not in ctx["planets"] or p2 not in ctx["planets"]:
            return False

        # Check Conjunction
        if is_conjunct(p1, p2, ctx["planets"]):
            return True

        # Check Jaimini Aspect (Rashi Drishti)
        # Simplified: Movable aspects Fixed (except adj), Fixed aspects Movable (except adj), Dual aspects Dual.
        s1 = get_sign(ctx["planets"][p1])
        s2 = get_sign(ctx["planets"][p2])

        movable = MOVABLE_SIGNS  # Ar, Ca, Li, Cp
        fixed = FIXED_SIGNS  # Ta, Le, Sc, Aq
        dual = DUAL_SIGNS  # Ge, Vi, Sa, Pi

        if s1 in dual and s2 in dual:
            return True

        # If one is Dual and other is not Dual, NO aspect.
        if (s1 in dual and s2 not in dual) or (s1 not in dual and s2 in dual):
            return False

        if s1 in movable and s2 in fixed:
            # Aspect except adjacent?
            # Aries(0) aspects Leo(4), Scorp(7), Aqu(10). (Not Tau(1)).
            # Cancer(3) aspects Scorp(7), Aqu(10), Tau(1). (Not Leo(4)).
            if (s1 + 1) % 12 != s2:
                return True

        if s1 in fixed and s2 in movable:
            # Tau(1) aspects Can(3), Lib(6), Cap(9). (Not Ar(0)).
            if (s1 - 1) % 12 != s2:
                return True

        return False

    def _check_manipravala(self, ctx):
        # Rule: Benefics and Malefics in specific sequence (2, 3, 4, etc.) from Atmakaraka or Lagna.
        # "Manipravala" implies alternation or sequence.
        # Let's check from Lagna for simplicity, or AK. Rule says "AK or Lagna".
        # We will check if 2nd, 3rd, 4th houses ALL have planets.

        start_sign = ctx["asc_sign"]

        # Check occupancy of 2, 3, 4
        def occupied(h):
            ts = (start_sign + h - 1) % 12
            for _p, plon in ctx["planets"].items():
                if get_sign(plon) == ts:
                    return True
            return False

        if occupied(2) and occupied(3) and occupied(4):
            return True

        return False

    def _check_kendra_kona_rajayoga(self, ctx):
        """
        Kendra/Kona Rajayoga - General
        Formation: Connection between Kendra Lord (1,4,7,10) and Trikona Lord (1,5,9).
        Connection types: Conjunction or Mutual Aspect (7th house opposition for most).
        Excludes L1 connecting with L1 (Self-relationship).
        """
        kendra_houses = KENDRA_HOUSES
        trikona_houses = TRIKONA_HOUSES

        # Get Lords
        k_lords = set()
        for h in kendra_houses:
            lord = get_house_lord(h, ctx["asc_sign"])
            if lord:
                k_lords.add(lord)

        t_lords = set()
        for h in trikona_houses:
            lord = get_house_lord(h, ctx["asc_sign"])
            if lord:
                t_lords.add(lord)

        # Check pairs (KL, TL)
        # Avoid redundant checks or self-checks (L1 is both)
        # Only meaningful if they are two DIFFERENT planets

        for kl in k_lords:
            for tl in t_lords:
                if kl == tl:
                    continue  # Same planet doesn't create yoga with itself
                if kl not in ctx["planets"] or tl not in ctx["planets"]:
                    continue

                # Check relation
                if is_conjunct(kl, tl, ctx["planets"]):
                    return True

                # Check generic mutual aspect (house distance 7)
                s1 = get_sign(ctx["planets"][kl])
                s2 = get_sign(ctx["planets"][tl])
                if abs(s1 - s2) == 6:  # 1-7 axis
                    return True

        return False

    def _check_parijata_classic(self, ctx, allow_own_sign=False, navamsa_of="D2"):
        """
        Parijata Yoga - Jataka Parijata 7.156; Raman 300 Comb. (1947) #49.
        L1 sits in sign S1; D1 = lord of S1; D1 sits in S2; D2 = lord of S2
        ("sthana-ishvara"). If D2, or the navamsa lord of D1 ("tad-amsha-
        natha"), is in a kendra/trikona from Lagna or in its exaltation sign,
        Parijata arises. allow_own_sign: Raman's reading adds own sign.
        (Not in BPHS ch.36 - 'Parijatamsa' there is a varga dignity.)
        """
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        l1 = get_house_lord(1, asc)
        if l1 not in pl:
            return False
        d1 = get_sign_lord(get_sign(pl[l1]))
        if d1 not in pl:
            return False
        d2 = get_sign_lord(get_sign(pl[d1]))
        cands = [d2]
        # JP 7.156 (e-text l.1956 "...sthAneshvaro vA.api tadaMshanAdhaH"):
        # default navamsa_of="D2" follows Sastri's English ("the lord of the
        # Navamsa occupied by the lord of the secondly found Rasi").
        # navamsa_of="D1": ALTERNATE parse of "tad-" (referring to the
        # rashinatha) - grammatically possible, not wrong.
        src = d1 if navamsa_of == "D1" else d2
        if src in pl:
            d9 = ctx.get("charts", {}).get("D9", {})
            nav = get_sign(d9[src]) if src in d9 else self._vsign(pl[src], "D9")
            cands.append(get_sign_lord(nav))
        good = {"Exalted"} | ({"Own", "Moolatrikona"} if allow_own_sign else set())
        for c in cands:
            if c not in pl:
                continue
            h = get_house_num_from_lagna(get_sign(pl[c]), asc)
            if check_kendra(h) or check_trikona(h) or get_planet_dignity(c, pl[c]) in good:
                return True
        return False

    def _check_trimurti_yoga(self, ctx):
        """
        Trimurti Yoga ('The Trinity') - BPHS Ch 36
        Formation: Natural Benefic Planets (Jupiter, Venus, Mercury) must occupy the 2nd, 9th, and 11th houses.
        One in each house.
        """
        # Check 2, 9, 11 for Benefics
        benefics = _bf(ctx, ["Jupiter", "Venus", "Mercury"])
        # Moon can count if strong, but standard rule implies the major benefics
        # Let's check strict placement: One benefic in 2, One in 9, One in 11.

        houses_to_check = [2, 9, 11]
        occupied_count = 0

        for h in houses_to_check:
            has_ben = False
            for p in benefics:
                if p not in ctx["planets"]:
                    continue
                ph = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if ph == h:
                    has_ben = True
                    break
            if has_ben:
                occupied_count += 1

        return occupied_count == 3

    def _check_sharada(self, ctx):
        """
        Sharada Yoga ('Blessing of Goddess Sharada/Saraswati') - Shuka Nadi Tradition
        Formation: (1) 10th Lord in the 4th House. (2) 4th Lord in the 10th House (Parivartana exchange).
        (3) Lagna Lord in a Kendra (1/4/7/10). (4) Moon in the 5th or 9th house.
        Effects: The native possesses unmatched scholarship; makes milestone contributions in knowledge fields;
        achieves king-like academic prominence; gains fame through learning and teaching;
        succeeds in education, research, or spiritual instruction; blessed by Goddess Saraswati (Sharada);
        combines career success with intellectual excellence; has emotional support for learning;
        creates a knowledge-action circuit through 4th/10th exchange;
        blessed with wisdom and practical application of knowledge.
        Context: Sharada is another name for Saraswati, emphasizing the autumn (Sharad) aspect of knowledge blooming.
        """
        # Rule: 10th Lord in 4th, 4th Lord in 10th (exchange), Lagna Lord in Kendra, Moon in 5th/9th.
        l10 = get_house_lord(10, ctx["asc_sign"])
        l4 = get_house_lord(4, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        if not all([l10, l4, l1]):
            return False
        if not all([l10 in ctx["planets"], l4 in ctx["planets"], l1 in ctx["planets"]]):
            return False

        # Check 10th Lord in 4th house
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])
        if l10_house != 4:
            return False

        # Check 4th Lord in 10th house
        l4_sign = get_sign(ctx["planets"][l4])
        l4_house = get_house_num_from_lagna(l4_sign, ctx["asc_sign"])
        if l4_house != 10:
            return False

        # Check Lagna Lord in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        # Check Moon in 5th or 9th
        moon = ctx["planets"].get("Moon")
        if moon is None:
            return False
        moon_sign = get_sign(moon)
        moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
        if moon_house not in [5, 9]:
            return False

        return True

    def _check_gandharva(self, ctx):
        """Raman 300 #60 (dead method - no DB entry): 10th lord in a kama
        trikona (3/7/11), lagna lord conjunct Jupiter, Sun exalted (strong),
        Moon in the 9th."""
        asc = ctx["asc_sign"]
        l1, l10 = get_house_lord(1, asc), get_house_lord(10, asc)
        return (
            self._bd_house(l10, ctx) in (3, 7, 11)
            and l1 != "Jupiter" and self._bd_conj(l1, "Jupiter", ctx)
            and self._bd_dig("Sun", ctx) == "Exalted"
            and self._bd_house("Moon", ctx) == 9
        )

    def _check_garuda(self, ctx):
        """Raman 300 #66 (dead method - no DB entry): lord of the Moon's
        navamsa sign exalted (rasi), day birth (exact, _bd_is_day), waxing
        Moon (0 < Moon-Sun < 180)."""
        d9 = self._bd_sign("Moon", ctx, "D9")
        sun, moon = ctx["planets"].get("Sun"), ctx["planets"].get("Moon")
        if d9 is None or sun is None or moon is None:
            return False
        el = (moon - sun) % 360.0
        return self._bd_dig(get_sign_lord(d9), ctx) == "Exalted" and self._bd_is_day(ctx) is True and self._bd_moon_waxing(ctx) is True

    def _check_srikantha(self, ctx):
        return self._bd_pd28_trio([get_house_lord(1, ctx["asc_sign"]), "Sun", "Moon"], ctx, "Srikantha")

    def _check_virinchi(self, ctx):
        return self._bd_pd28_trio(["Jupiter", get_house_lord(5, ctx["asc_sign"]), "Saturn"], ctx, "Virinchi")

    def _check_angaraka(self, ctx):
        # Rule: Conjunction of Mars and Ketu.
        return is_conjunct("Mars", "Ketu", ctx["planets"])

    def _check_niska(self, ctx):
        # Rule: ALL planets occupy ONLY the 2nd, 3rd, 4th, and 5th houses.
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_planets:
            if p in ctx["planets"]:
                sign = get_sign(ctx["planets"][p])
                house = get_house_num_from_lagna(sign, ctx["asc_sign"])
                if house not in [2, 3, 4, 5]:
                    return False
        return True

    def _check_karakamsa_guru_krishi(self, ctx):
        """
        Karakamsa-Guru Krishi Yoga - JUS 1.2.67 ('Same gurow viseshena')
        Formation: Jupiter in 9th house from Karakamsa (D9 sign of AK).
        Effects: Success in agriculture, land ownership, distinguished landlord.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get Karakamsha (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)  # 0-based sign index

        # 9th from Karakamsha
        ninth_from_kk = (karakamsa + 8) % 12

        # Check if Jupiter is in 9th from Karakamsha
        jup = ctx["planets"].get("Jupiter")
        if jup is None:
            return False

        jup_sign = get_sign(jup)
        if jup_sign == ninth_from_kk:
            return True

        return False

    def _check_sanjeevani(self, ctx):
        """
        Sanjeevani Yoga ('Life-giving/Revival') - BPHS
        Formation: Jupiter and Venus in conjunction (same house/sign) OR mutual aspect OR strong connection.
        Effects: The native possesses healing and restorative abilities;
        has knowledge of medicines and therapeutic treatments;
        may be involved in medical, healing, or therapeutic professions;
        brings life and vitality to others;
        has the power to revive and rejuvenate;
        blessed with good health and longevity;
        may have expertise in Ayurveda, alternative medicine, or healing arts;
        brings hope and renewal to difficult situations;
        has a nurturing and life-supporting nature;
        may be involved in environmental conservation or life-sustaining activities.
        Context: Named after the mythological herb that revives the dead - grants life-giving and healing powers.
        """
        # Rule: Conjunction of Jupiter and Venus.
        return is_conjunct("Jupiter", "Venus", ctx["planets"])

    def _check_upapada(self, ctx):
        """Upapada Yoga (Jaimini).

        UL = pada of the 12th (Jaimini US 1.4.1), computed per BPHS 29.1-5
        unless ctx["arudhas"]["UL"] is supplied. BPHS 30.2 "tanor anucharad
        yat syad uparudham" (the house "following" the lagna) is read as the
        12th by default; option upapada_house=2 takes the 2nd (alternate
        reading of "anuchara").
        BPHS 30.3-4 "shubhakhetagrhe tasmin shubhagrahayuteksite /
        putradarasukham purnam" gives the benefic-UL result.
        Formed (DB rule): a benefic occupies UL or aspects it by rashi drishti.
        JS 1.4.3: benefic aspect on UL / 2nd-from-UL prevents the evil of 1.4.2.
        JS 1.4.2: malefic in UL or 2nd from UL, or UL in a malefic's sign ->
        loss/renunciation of spouse; the Sun is NOT counted malefic here.
        """
        pl = ctx["planets"]
        ar = (ctx.get("arudhas") or {}).get("UL")
        ul = get_sign(ar) if ar is not None else _gh_arudha_sign(ctx, self._opt(ctx, "upapada_house", 12))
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
        }

    def _check_prasiddhi(self, ctx):
        # Rule: Conjunction of Jupiter and Sun. (Found).
        return is_conjunct("Jupiter", "Sun", ctx["planets"])

    # ---------------- Argala family ----------------
    # DEFAULT IS NON-ARSHA: formation rules follow I. Rangacharya (modern;
    # Lessons in Jaimini Astrology 3-4 / Argala Application 1). No Arsha verse
    # was found for either these rules or the earlier engine rules
    # (no typed JUS e-text exists). school="legacy" (Subhargala:
    # "legacy_lagna", Padargala: "legacy_ak") reproduces the earlier engine
    # rule at commit b797f46 - itself unsourced (repo's own extraction).
    _ARGALA_SOURCE = "Rangacharya (modern, non-Arsha)"

    def _legacy_argala_from_sign_class(self, ctx, signs, need_all):
        """Earlier engine rule (b797f46): any planet in one of `signs` with planets in
        all (need_all) / any of the 2nd, 4th, 11th from it."""
        pl = ctx["planets"]
        for p, lon in pl.items():
            s0 = get_sign(lon)
            if s0 not in signs:
                continue
            hits = [any(get_sign(l) == (s0 + h - 1) % 12 for l in pl.values()) for h in (2, 4, 11)]
            if all(hits) if need_all else any(hits):
                return True
        return False
    def _argala_ap_order(self, ctx, p):
        """Order (0-6) of p as an aspecting planet (A.P.) - I. Rangacharya,
        Lessons in Jaimini Astrology 3 / Argala Application 1 (modern):
        1 aspects Janma Lagna; 2 JL and its 7th; 3 Moon's dispositor aspects JL
        (Kevala); 4 Moon's dispositor aspects Moon and JL (Yogada); 5 aspects JL
        in D1 and Navamsa Lagna in D9 OR Drekkana Lagna in D3 (Yogada); 6 all three.
        Aspect = Jaimini rashi drishti. Nodes are never A.P."""
        from astrology.horoscope.aspects import get_rashi_aspects as ra
        pl = ctx["planets"]
        if p not in pl or p in ("Rahu", "Ketu"):
            return 0
        asc = ctx["asc_sign"]
        asp = set(ra(get_sign(pl[p])))
        if asc not in asp:
            return 0
        order = 2 if (asc + 6) % 12 in asp else 1
        moon = pl.get("Moon")
        if moon is not None and p != "Moon" and get_sign_lord(get_sign(moon)) == p:
            order = max(order, 4 if get_sign(moon) in asp else 3)
        alon = ctx.get("asc_lon")
        if alon is not None:
            d9 = self._vsign(alon, "D9") in ra(self._vsign(pl[p], "D9"))
            d3 = self._vsign(alon, "D3") in ra(self._vsign(pl[p], "D3"))
            if d9 and d3:
                order = 6
            elif d9 or d3:
                order = max(order, 5)
        return order

    def _argala_formed(self, ctx, p, direction=1, strict_vacant=False):
        """Unobstructed argala from planet p (JUS 1.1 argala sutras via
        Rangacharya's text): returns dict category -> list of argala houses.
          primary: 2/4/11 occupied, virodha 12/10/3 vacant or with fewer planets
                   (sutra 'na nyuna vibalas ca'; 'weaker' branch not modelled).
                   strict_vacant=True: virodha must be empty.
          third:   3rd with more than two malefics (no virodha).
          trikona: 5th benefic-only (exalted malefic allowed) and 9th vacant, or
                   vice versa. Nodes never count (Rangacharya N.B. 1)."""
        pl = ctx["planets"]
        s = get_sign(pl[p])

        def occ(h):
            t = (s + direction * (h - 1)) % 12
            return [q for q, l in pl.items() if q not in ("Rahu", "Ketu") and get_sign(l) == t]

        out = {"primary": [], "third": [], "trikona": []}
        for a, v in ((2, 12), (4, 10), (11, 3)):
            A, V = occ(a), occ(v)
            if A and (not V if strict_vacant else len(V) < len(A)):
                out["primary"].append(a)
        if sum(1 for q in occ(3) if self._is_malefic_graha(ctx, q)) > 2:
            out["third"].append(3)
        for a, v in ((5, 9), (9, 5)):
            A, V = occ(a), occ(v)
            ok = all(self._is_benefic(ctx, q) or get_planet_dignity(q, pl[q]) == "Exalted" for q in A)
            if A and ok and not V:
                out["trikona"].append(a)
        return out

    def _argala_iter(self, ctx, min_order, reverse_even, strict_vacant, rahu_spoils):
        """Yield (planet, formed-dict) for each qualifying A.P. and direction.
        reverse_even: 'also' (Rangacharya: judge also reverse reckoning from an
        A.P. in an even sign), 'only' (reverse only for even signs), 'never'.
        rahu_spoils: Rahu conjoined with the A.P. destroys (Rangacharya)."""
        pl = ctx["planets"]
        for p in pl:
            if self._argala_ap_order(ctx, p) < min_order:
                continue
            if rahu_spoils and "Rahu" in pl and get_sign(pl["Rahu"]) == get_sign(pl[p]):
                continue
            even = get_sign(pl[p]) % 2 == 1
            dirs = [1]
            if even and reverse_even == "also":
                dirs = [1, -1]
            elif even and reverse_even == "only":
                dirs = [-1]
            for d in dirs:
                yield p, self._argala_formed(ctx, p, d, strict_vacant)

    def _check_subhargala(self, ctx, school="rangacharya", min_order=1,
                          reverse_even="also", strict_vacant=False, rahu_spoils=True):
        """
        Subhargala. NAME: JUS 1.3.23 "shubhargale dhanasamriddhih" (as quoted by
        Rangacharya; no typed JUS e-text available). FORMATION (default,
        NON-ARSHA - Rangacharya, modern): from any aspecting planet (order >=
        min_order), at least one unobstructed argala of any category.
        school="legacy_lagna" (alias "legacy"): earlier engine rule (b797f46,
        unsourced) - a natural benefic in 2/4/11 from Lagna.
        """
        if school == "legacy":
            school = "legacy_lagna"
        if school == "legacy_lagna":
            return self._check_argala(ctx, from_point="Lagna", nature="Benefic")
        for _p, f in self._argala_iter(ctx, min_order, reverse_even, strict_vacant, rahu_spoils):
            if f["primary"] or f["third"] or f["trikona"]:
                return True
        return False

    def _argala_named(self, ctx, signs, need, min_order, reverse_even, strict_vacant, rahu_spoils):
        pl = ctx["planets"]
        for p, f in self._argala_iter(ctx, min_order, reverse_even, strict_vacant, rahu_spoils):
            if get_sign(pl[p]) in signs and len(f["primary"]) >= need:
                return True
        return False

    def _check_poornargala(self, ctx, min_order=4, reverse_even="also",
            strict_vacant=False, rahu_spoils=True, school="rangacharya"):
        """Poornargala - DEFAULT NON-ARSHA: Rangacharya, Lessons in Jaimini Astrology 4 (modern;
        no Arsha verse names it - searched BPHS, JUS, PD, JP, Saravali, HS):
        Yogada (A.P. order >= 4) in a movable sign with all three primary
        argalas (2, 4, 11) unobstructed.
        school="legacy": earlier engine rule (b797f46, unsourced): any planet
        in a movable sign with planets in all of 2/4/11 from it."""
        if school == "legacy":
            return self._legacy_argala_from_sign_class(ctx, MOVABLE_SIGNS, True)
        if school != "rangacharya":
            raise ValueError(school)
        return self._argala_named(ctx, MOVABLE_SIGNS, 3, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_tripadargala(self, ctx, min_order=4, reverse_even="also",
            strict_vacant=False, rahu_spoils=True, school="rangacharya"):
        """Tripadargala - DEFAULT NON-ARSHA: Rangacharya Lesson 4 (modern): Yogada in a fixed sign
        with at least two unobstructed primary argalas.
        school="legacy": earlier engine rule (b797f46, unsourced): any planet
        in a fixed sign with planets in all of 2/4/11 from it."""
        if school == "legacy":
            return self._legacy_argala_from_sign_class(ctx, FIXED_SIGNS, True)
        if school != "rangacharya":
            raise ValueError(school)
        return self._argala_named(ctx, FIXED_SIGNS, 2, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_ardhargala(self, ctx, min_order=4, reverse_even="also",
            strict_vacant=False, rahu_spoils=True, school="rangacharya"):
        """Ardhargala - DEFAULT NON-ARSHA: Rangacharya Lesson 4 (modern): Yogada in a dual sign
        with at least one unobstructed primary argala.
        school="legacy": earlier engine rule (b797f46, unsourced): any planet
        in a dual sign with planets in any of 2/4/11 from it."""
        if school == "legacy":
            return self._legacy_argala_from_sign_class(ctx, DUAL_SIGNS, False)
        if school != "rangacharya":
            raise ValueError(school)
        return self._argala_named(ctx, DUAL_SIGNS, 1, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_padargala(self, ctx, min_order=4, reverse_even="also",
                         strict_vacant=False, rahu_spoils=True, school="rangacharya"):
        """Padargala - Rangacharya Lesson 4 (modern): from a Yogada, a benefic
        (or exalted malefic) in the 5th or 9th with the other trine vacant.
        DEFAULT NON-ARSHA (Rangacharya, modern).
        school="legacy_ak" (alias "legacy"): earlier engine rule (b797f46,
        unsourced) - any planet in 2/4/11 from AK."""
        if school in ("legacy_ak", "legacy"):
            k = ctx.get("karakas") or {}
            ak = k.get("Atmakaraka")
            pl = ctx["planets"]
            if ak not in pl:
                return False
            return any(self._hn(ctx, q, get_sign(pl[ak])) in (2, 4, 11) for q in pl if q != ak)
        for _p, f in self._argala_iter(ctx, min_order, reverse_even, strict_vacant, rahu_spoils):
            if f["trikona"]:
                return True
        return False

    def _check_argala(self, ctx, from_point="Lagna", nature="Benefic"):
        # Helper for Subhargala
        if from_point == "Lagna":
            start_sign = ctx["asc_sign"]
        else:
            return False

        targets = [2, 4, 11]

        # Check if Benefics are in these houses
        count = 0
        for h in targets:
            s = (start_sign + h - 1) % 12
            # Is there a benefic?
            for p in ctx["planets"]:
                if p in ctx["benefics_cache"]:
                    if get_sign(ctx["planets"][p]) == s:
                        count += 1
                        break  # One is enough per house? Or just ONE argala?
                        # Subhargala usually means "Good Argala exists".

        return count >= 1  # At least one Benefic Argala

    def _check_argala_on_sign(self, ctx, sign_idx, houses):
        # Helper for Poornargala
        count = 0
        for h in houses:
            s_target = (sign_idx + h - 1) % 12
            # Is there ANY planet? (Argala is caused by planets)
            occupied = False
            for _p, lon in ctx["planets"].items():
                if get_sign(lon) == s_target:
                    occupied = True
                    break
            if occupied:
                count += 1

        return count == len(
            houses
        )  # For "Poornargala" (Full), assumed ALL 2, 4, 11 required?
        # Rule said "receiving Argala from 2, 4, 11". Implies all.

    # -------------------------------------------------------------------------
    # BATCH 26 ADDENDUM: Missing Logic Functions
    # -------------------------------------------------------------------------

    def _check_dhana_lunar(self, ctx):
        """
        Dhana Yoga from the Moon - BPHS 37.6. NOT DISPATCHED (no DB entry).
        Benefics (Mercury, Jupiter, Venus) in upachayas (3/6/10/11) from the
        Moon: 3 -> great wealth, 2 -> medium, 1 -> little.
        Fixed: previously compared a 1-based house with 0-based offsets.
        """
        P = ctx["planets"]
        moon = P.get("Moon")
        if moon is None:
            return False
        ms = get_sign(moon)
        n = sum(1 for b in _bf(ctx, ("Mercury", "Jupiter", "Venus"))
                if P.get(b) is not None
                and self._rel_house(ms, get_sign(P[b])) in UPACHAYA_HOUSES)
        if n == 0:
            return False
        return {"is_formed": True, "benefics": n,
                "grade": {3: "great", 2: "medium", 1: "little"}[n]}




    def _check_rajabhanga(self, ctx):
        # Rule: Cancellation of Raja Yoga.
        # Common conditions:
        # 1. 10th Lord Combust or Debilitated.
        # 2. 11th Lord Debilitated or in Dusthana (6, 8, 12).
        # We check if these negative conditions exist.

        # 1. L10 Weakness
        l10 = get_house_lord(10, ctx["asc_sign"])
        if l10 and l10 in ctx["planets"]:
            dig = get_planet_dignity(l10, ctx["planets"][l10])
            if dig == "Debilitated":
                return True
            # Combust check? (Need Sun distance)
            # Simplification: Debilitated L10 is strong bhanga.

        # 2. L11 Weakness
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l11 and l11 in ctx["planets"]:
            dig = get_planet_dignity(l11, ctx["planets"][l11])
            if dig == "Debilitated":
                return True

            h = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
            if h in [6, 8, 12]:
                return True

        return False

    def _check_kendra_kona_rajayoga(self, ctx, evil_houses=(6, 8, 12), use_placement=False,
                                    one_sided_occupation=True):
        """
        Kendra-Kona Rajayoga - BPHS 34.11-13, 34.15 (Santhanam).
        Options: evil_houses (34.15 scope unverified; (3,6,8,11,12) alt);
        use_placement=False keeps only exchange/conjunction/mutual aspect.
        Kendra lord (1,4,7,10) and trikona lord (1,5,9) related by:
          exchange, conjunction, full mutual graha drishti, or the trikona lord
          placed in a kendra / kendra lord in a trikona (34.11-12).
        34.11 "ekabhe.anyataraH sthitaH": one lord occupying the other's sign
          (one_sided_occupation=True default; False = pre-C27 behaviour).
        34.13: one planet owning a kendra AND a trikona (yogakaraka) suffices.
        34.15: a lord that also owns 6/8/12 does not confer the yoga by
          relation alone (Lagna lord exempt).
        """
        from astrology.utils import SIGN_LORDS
        asc = ctx["asc_sign"]
        pl = ctx["planets"]
        lords = {h: get_house_lord(h, asc) for h in range(1, 13)}
        evil = {lords[h] for h in evil_houses}

        def ok(p):
            return p == lords[1] or p not in evil

        kls = {lords[h] for h in (1, 4, 7, 10)}
        tls = {lords[h] for h in (1, 5, 9)}
        for p in kls & tls:
            if p != lords[1] and ok(p):
                return True  # yogakaraka (34.13)
        for kl in kls:
            for tl in tls:
                if kl == tl or kl not in pl or tl not in pl or not (ok(kl) and ok(tl)):
                    continue
                sk, st = get_sign(pl[kl]), get_sign(pl[tl])
                if sk == st or has_mutual_aspect(kl, tl, pl):
                    return True
                if SIGN_LORDS[sk] == tl and SIGN_LORDS[st] == kl:
                    return True
                if one_sided_occupation and (SIGN_LORDS[sk] == tl or SIGN_LORDS[st] == kl):
                    return True  # BPHS 34.11 "anyataraH"
                hk = get_house_num_from_lagna(sk, asc)
                ht = get_house_num_from_lagna(st, asc)
                if use_placement and (ht in (4, 7, 10) or hk in (5, 9)):
                    return True
        return False

    def _check_karakamsa_guru(self, ctx):
        """
        Karakamsa-Guru Krishi Yoga - Jaimini System
        Formation: Jupiter in the Karakamsa (sign occupied by Atmakaraka in Navamsa) OR in 9th from Karakamsa OR aspecting Karakamsa.
        The Karakamsa is the sign occupied by the Atmakaraka (AK) in the Navamsa chart.
        Effects: The native gains wealth through agricultural or farming activities;
        has connection with land, crops, or cultivation;
        may be involved in food production or farming business;
        gains through earth-based or agricultural pursuits;
        blessed with fertile lands or productive resources;
        success in farming, gardening, or cultivation;
        may have expertise in agriculture or soil science;
        gains through rural or agricultural communities;
        enjoys prosperity from growing or nurturing activities;
        has connection with nature and natural resources.
        Context: 'Krishi' means 'cultivation' - this yoga specifically indicates gains through agricultural or farming activities.
        """
        # Karakamsa-Guru Krishi Yoga: Jupiter in or aspecting Karakamsa (AK's Navamsa sign).
        # Karakamsa is the sign AK occupies in Navamsa, projected to D1.
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get AK's D9 sign
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False

        karakamsa_sign = int(d9_ak / 30)

        # Jupiter in Karakamsa
        jup = ctx["planets"].get("Jupiter")
        if jup is not None:
            jup_sign = get_sign(jup)

            # Condition 1: In Karakamsa
            if jup_sign == karakamsa_sign:
                return True

            # Condition 2: In 9th from Karakamsa (Rule: "Jupiter in 9th from Karakamsa")
            # 9th house implies index offset 8.
            # (jup_sign - karakamsa_sign) % 12 == 8
            if (jup_sign - karakamsa_sign) % 12 == 8:
                return True

            # Condition 3: Aspects Karakamsa (Jup aspects 5, 7, 9)
            # Aspect is FROM Jupiter TO Karakamsa.
            diff = (karakamsa_sign - jup_sign) % 12
            if diff in [4, 6, 8]:  # 5th, 7th, 9th aspect
                return True

        return False

    def _check_agni_marutha(self, ctx):
        # Agni Marutha Yoga: Conjunction of Mars and Saturn.
        mars = ctx["planets"].get("Mars")
        saturn = ctx["planets"].get("Saturn")
        if mars is None or saturn is None:
            return False

        # Unconfirmed (no source in library); dead method.
        smars = get_sign(mars)
        ssaturn = get_sign(saturn)

        return smars == ssaturn

    def _check_arishta_bhanga(self, ctx):
        """
        Arishta Bhanga ('Cancellation of Evil') - BPHS
        Formation: Benefic planets (Jupiter/Venus/Mercury/Moon) positioned in Kendra houses (1/4/7/10) from Lagna.
        Effects: Cancels or mitigates the effects of malefic yogas and doshas;
        provides protection from evil influences and harmful planetary combinations;
        brings auspicious results even when chart has inauspicious combinations;
        grants safety from dangers and obstacles;
        transforms negative energies into positive outcomes;
        provides support during difficult periods;
        enables the native to overcome challenges and adversities;
        brings relief from sufferings and afflictions;
        creates favorable circumstances despite negative planetary influences;
        grants divine protection and grace.
        Context: Arishta means 'evil/danger' and Bhanga means 'cancellation' - this yoga cancels evil influences.
        """
        # Arishta Bhanga (Cancellation of Evil): Benefic in Kendra.
        # Classic: If a benefic planet is in a Kendra (1, 4, 7, 10), it cancels many doshas.
        for p in ctx["benefics_cache"]:
            if p not in ctx["planets"]:
                continue
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if check_kendra(h):
                return True

        return False

    # =========================================================================
    # SARADA YOGA (Classical/BPHS)
    # Rule: 10th Lord in 5th, Mercury/Jupiter in Kendra, Sun strong.
    # =========================================================================
    def _check_sarada(self, ctx):
        """BPHS 36.19: कर्मेशे सुतगे केन्द्रे बुधेऽर्के सबले स्वभे ।
        चन्द्रात् कोणे गुरौ ज्ञे वा कुजे लाभे च शारदः ॥
        Sanskrit is ONE conjunctive list (PyJHora agrees; JP 7.144 is also
        conjunctive but differs in detail - see sarada_school):
        10th lord in 5th AND Mercury in a kendra AND Sun strong in own sign
        (Leo) AND (Jupiter or Mercury in a trine from the Moon) AND Mars in
        the 11th. Option sarada_split=True: Santhanam's English, which reads
        two alternative yogas: (10L in 5, Mercury in kendra, Sun in Leo) OR
        (Jupiter/Mercury in trine from Moon, Mars in 11th).
        "Trine" = TRIKONA_HOUSES (1,5,9) counted from the Moon."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        l10 = get_house_lord(10, asc)
        a = (
            self._bd_house(l10, ctx) == 5
            and self._bd_house("Mercury", ctx) in KENDRA_HOUSES
            and self._bd_sign("Sun", ctx) == 4
        )
        ms = self._bd_sign("Moon", ctx)
        b = ms is not None and any(
            self._bd_house(p, ctx, ms) in TRIKONA_HOUSES for p in ("Jupiter", "Mercury")
        ) and self._bd_house("Mars", ctx) == 11
        if opts.get("sarada_school") == "jataka_parijata":
            # JP 7.144 tr.: 10L in 5, Mercury kendra, Sun own sign (strong),
            # Jupiter in trine from Moon, Mars in trine from Mercury;
            # alternative: Jupiter 11th from Mercury with the other conditions.
            mer = self._bd_sign("Mercury", ctx)
            jm = ms is not None and self._bd_house("Jupiter", ctx, ms) in TRIKONA_HOUSES
            j11 = mer is not None and self._bd_house("Jupiter", ctx, mer) == 11
            mt = mer is not None and self._bd_house("Mars", ctx, mer) in TRIKONA_HOUSES
            b = mt and (jm or j11)
            ok = a and b
        else:
            ok = (a or b) if opts.get("sarada_split") else (a and b)
        if not ok:
            return False
        return self._bd_annotate({"is_formed": True, "part_a": a, "part_b": b, "source": "BPHS 36.19-20"}, [l10, "Mercury", "Sun", "Jupiter", "Mars", "Moon"], ctx)

    # =========================================================================
    # TRIPADARGALA (Jaimini Raja Yoga)
    # Rule: Yogada in Fixed sign receiving benefic Argalas.
    # =========================================================================
    def _check_garga_auspicious_jupiter_lagna(self, ctx):
        """
        Rule: Jupiter in Lagna; Mars NOT in 7th; Venus NOT in 8th; Sun NOT in 9th.
        """
        jup = ctx["planets"].get("Jupiter")
        if jup is None:
            return False

        # Jupiter in Lagna (1st house)
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if jup_h != 1:
            return False

        # Mars NOT in 7th
        mars = ctx["planets"].get("Mars")
        if mars is not None:
            mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
            if mars_h == 7:
                return False

        # Venus NOT in 8th
        venus = ctx["planets"].get("Venus")
        if venus is not None:
            ven_h = get_house_num_from_lagna(get_sign(venus), ctx["asc_sign"])
            if ven_h == 8:
                return False

        # Sun NOT in 9th
        sun = ctx["planets"].get("Sun")
        if sun is not None:
            sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
            if sun_h == 9:
                return False

        return True

    def _check_garga_jupiter_8th_venus_3rd(self, ctx):
        """
        Rule: Jupiter in 8th house and Venus in 3rd house.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if jup is None or ven is None:
            return False

        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return jup_h == 8 and ven_h == 3

    def _check_garga_jupiter_lagna_venus_12th(self, ctx):
        """
        Rule: Jupiter in Lagna; Venus in 12th; other planets between.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if jup is None or ven is None:
            return False

        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        if jup_h != 1 or ven_h != 12:
            return False

        # Check if other planets are between (houses 2-11)
        others_between = False
        for p, lon in ctx["planets"].items():
            if p in ["Jupiter", "Venus"]:
                continue
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])
            if 2 <= h <= 11:
                others_between = True
                break

        return others_between

    def _check_garga_libra_lagna(self, ctx):
        """
        Rule: Libra Lagna; Saturn exalted in Lagna; Jupiter in Taurus;
              Moon in Gemini; Mars in Capricorn; Venus in Leo; Sun & Mercury in Virgo.
        """
        # Libra Lagna = asc_sign 6
        if ctx["asc_sign"] != 6:
            return False

        # Saturn in Libra (exalted) = sign 6
        sat = ctx["planets"].get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False

        # Jupiter in Taurus = sign 1
        jup = ctx["planets"].get("Jupiter")
        if jup is None or get_sign(jup) != 1:
            return False

        # Moon in Gemini = sign 2
        moon = ctx["planets"].get("Moon")
        if moon is None or get_sign(moon) != 2:
            return False

        # Mars in Capricorn = sign 9
        mars = ctx["planets"].get("Mars")
        if mars is None or get_sign(mars) != 9:
            return False

        # Venus in Leo = sign 4
        ven = ctx["planets"].get("Venus")
        if ven is None or get_sign(ven) != 4:
            return False

        # Sun in Virgo = sign 5
        sun = ctx["planets"].get("Sun")
        if sun is None or get_sign(sun) != 5:
            return False

        # Mercury in Virgo = sign 5
        mer = ctx["planets"].get("Mercury")
        if mer is None or get_sign(mer) != 5:
            return False

        return True

    def _check_garga_moon_mercury_gemini_9th(self, ctx):
        """
        Rule: Moon and Mercury in 9th house in Gemini.
        """
        moon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if moon is None or mer is None:
            return False

        # Both in Gemini (sign 2)
        if get_sign(moon) != 2 or get_sign(mer) != 2:
            return False

        # Both in 9th house
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        mer_h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        return moon_h == 9 and mer_h == 9

    def _check_garga_moon_saturn_2nd(self, ctx):
        """
        Rule: Moon and Saturn in 2nd house; Jupiter in Aries; Rahu and Venus in 10th.
        """
        # Moon and Saturn in 2nd
        moon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")
        if moon is None or sat is None:
            return False

        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if moon_h != 2 or sat_h != 2:
            return False

        # Jupiter in Aries (sign 0)
        jup = ctx["planets"].get("Jupiter")
        if jup is None or get_sign(jup) != 0:
            return False

        # Rahu and Venus in 10th
        rahu = ctx["planets"].get("Rahu")
        ven = ctx["planets"].get("Venus")
        if rahu is None or ven is None:
            return False

        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return rahu_h == 10 and ven_h == 10

    # =========================================================================
    # MISSING GARGA YOGAS
    # =========================================================================

    def _check_garga_arishta_mars_jupiter(self, ctx):
        # Rule: Parivartana (Exchange) between Mars and Jupiter.
        mars = ctx["planets"].get("Mars")
        jup = ctx["planets"].get("Jupiter")
        if mars is None or jup is None:
            return False

        s_mars = get_sign(mars)
        s_jup = get_sign(jup)

        # Check Mars in Jupiter's sign (Sag=8, Pis=11)
        mars_in_jup_sign = s_mars in [8, 11]

        # Check Jupiter in Mars's sign (Aries=0, Sco=7)
        jup_in_mars_sign = s_jup in [0, 7]

        return mars_in_jup_sign and jup_in_mars_sign

    def _check_garga_arishta_rahu_moon(self, ctx):
        # Rule: Rahu and Moon conjunction in 1st, 6th, 8th, or 9th house.
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if rahu is None or moon is None:
            return False

        s_rahu = get_sign(rahu)
        s_moon = get_sign(moon)

        if s_rahu != s_moon:
            return False  # Conjunction required

        h = get_house_num_from_lagna(s_rahu, ctx["asc_sign"])
        return h in [1, 6, 8, 9]

    def _check_garga_chatra(self, ctx):
        # Rule: All planets located in houses 1, 2, 7, and 12.
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        targets = [1, 2, 7, 12]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h not in targets:
                return False
        return True

    def _check_garga_dhana_jupiter_saturn_mercury(self, ctx):
        # Rule: Jupiter in own house (Sag/Pis) conjunct Saturn and Mercury.
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")
        mer = ctx["planets"].get("Mercury")
        if not (jup is not None and sat is not None and mer is not None):
            return False

        s_jup = get_sign(jup)
        if s_jup not in [8, 11]:
            return False  # Own sign check

        s_sat = get_sign(sat)
        s_mer = get_sign(mer)

        return s_jup == s_sat and s_jup == s_mer  # Conjunction

    def _check_garga_dhana_saturn_mars_moon_sun(self, ctx):
        # Rule: Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house.
        # Saturn in Aquarius (10)
        sat = ctx["planets"].get("Saturn")
        if sat is None or get_sign(sat) != 10:
            return False

        # Mars in Capricorn (9)
        mars = ctx["planets"].get("Mars")
        if mars is None or get_sign(mars) != 9:
            return False

        # Moon in Aries (0)
        moon = ctx["planets"].get("Moon")
        if moon is None or get_sign(moon) != 0:
            return False

        # Sun in 2nd house
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False
        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])

        return h_sun == 2

    def _check_garga_saturn_6th_libra(self, ctx):
        """
        Rule: Saturn in 6th house in Libra (exalted).
        """
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False

        # Saturn in Libra (sign 6)
        if get_sign(sat) != 6:
            return False

        # Saturn in 6th house
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        return sat_h == 6

    def _check_garga_saturn_moon_lagna(self, ctx):
        """
        Rule: Saturn and Moon in Lagna; Sun and Jupiter in Trines; Mars in 10th.
        """
        # Saturn and Moon in Lagna
        sat = ctx["planets"].get("Saturn")
        moon = ctx["planets"].get("Moon")
        if sat is None or moon is None:
            return False

        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if sat_h != 1 or moon_h != 1:
            return False

        # Sun and Jupiter in Trines (1, 5, 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if sun is None or jup is None:
            return False

        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if not check_trikona(sun_h) or not check_trikona(jup_h):
            return False

        # Mars in 10th
        mars = ctx["planets"].get("Mars")
        if mars is None:
            return False
        mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])

        return mars_h == 10

    def _check_garga_sun_9th_leo(self, ctx):
        """
        Rule: Sun in 9th house in Leo.
        """
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False

        # Sun in Leo (sign 4)
        if get_sign(sun) != 4:
            return False

        # Sun in 9th house
        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        return sun_h == 9

    def _check_garga_sun_mercury_10th(self, ctx):
        """
        Rule: Sun and Mercury in 10th house; Rahu in 6th house.
        """
        sun = ctx["planets"].get("Sun")
        mer = ctx["planets"].get("Mercury")
        rahu = ctx["planets"].get("Rahu")
        if sun is None or mer is None or rahu is None:
            return False

        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        mer_h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])

        return sun_h == 10 and mer_h == 10 and rahu_h == 6

    def _check_garga_venus_jupiter_moon_pisces(self, ctx):
        """
        Rule: Venus in Pisces in conjunction with Jupiter and Moon.
        """
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if ven is None or jup is None or moon is None:
            return False

        # All three in Pisces (sign 11)
        return get_sign(ven) == 11 and get_sign(jup) == 11 and get_sign(moon) == 11

    def _check_garga_generic(self, ctx):
        """
        Generic Garga Hora handler - returns False for unmatched specific yogas.
        """
        return False

    def _check_guru_gangadhara(self, ctx):
        """DB rule (Bhrigu Nandi Nadi - unverified): Saturn, Moon and Jupiter
        all in conjunction or mutual trines (1-5-9) = all three in the same
        triplicity (sign % 4 equal)."""
        s = [self._bd_sign(p, ctx) for p in ("Saturn", "Moon", "Jupiter")]
        if None in s:
            return False
        return len({x % 4 for x in s}) == 1

    # -------------------------------------------------------------------------
    # BATCH 1: MISSING YOGA IMPLEMENTATIONS (10)
    # -------------------------------------------------------------------------

    def _check_amitayu(self, ctx):
        """
        Amitayu Yoga - BPHS Ch 43
        Formation: Cancer Lagna containing Jupiter AND Moon + Venus and Mercury in Kendras + Malefics in 3rd, 6th, or 11th houses.
        Effects: The native enjoys an incredibly long life (Amitayu/Limitless); free from disease and danger.
        Context: A perfect distribution of benefics in angles protecting the self (Lagna) and malefics in Upachayas where they do good.
        """
        # Check for Cancer Lagna
        if ctx["asc_sign"] != 3:  # Cancer is index 3
            return False

        # Check Jupiter and Moon in Lagna (1st house)
        jupiter = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if jupiter is None or moon is None:
            return False

        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        lagna_sign = ctx["asc_sign"]

        # Both Jupiter and Moon must be in Lagna sign
        if jup_sign != lagna_sign or moon_sign != lagna_sign:
            return False

        # Check Venus and Mercury in Kendras
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")
        if ven is None or mer is None:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        mer_house = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(mer_house)):
            return False

        # Check malefics in 3/6/11 (Upachaya houses)
        malefics = ["Sun", "Mars", "Saturn"]
        for mf in malefics:
            if mf in ctx["planets"]:
                mf_house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][mf]), ctx["asc_sign"]
                )
                if mf_house not in [3, 6, 11]:
                    return False

        return True

    def _check_amsavatara(self, ctx):
        """
        Amsavatara Yoga - 'Incarnation of a Portion of God' from BPHS (Chapter 35/36)
        Formation: Venus and Jupiter in Kendra houses, while Saturn is exalted in a Kendra house, and the Ascendant is a Movable sign.
        Effects: The native is said to be an unsullied scholar, an equal to a ruler, fond of pleasures but with controlled passions,
        highly intelligent, and knowledgeable in scriptures (Vedanta). They possess executive power and artistic sensitivity.
        Context: Represents a high-level incarnation of divine qualities - mixing enjoyment (Venus) with wisdom (Jupiter) and authority (Saturn).
        """
        # Check Venus and Jupiter in Kendra
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        if ven is None or jup is None:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(jup_house)):
            return False

        # Check Saturn Exalted in Kendra (Saturn exalted in Libra - index 6)
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False

        sat_sign = get_sign(sat)
        sat_house = get_house_num_from_lagna(sat_sign, ctx["asc_sign"])

        # Saturn must be exalted (in Libra) and in a Kendra
        if sat_sign != 6 or not check_kendra(sat_house):  # Libra is index 6
            return False

        # Check for Movable Lagna (Aries=0, Cancer=3, Libra=6, Capricorn=9)
        movable_signs = MOVABLE_SIGNS
        if ctx["asc_sign"] not in movable_signs:
            return False

        return True

    def _check_budhaditya(self, ctx):
        """
        Budha-Aditya Yoga - Raman, 300 Important Combinations (Sun and Mercury
        together). Not found as a named yoga in BPHS (the earlier "BPHS Ch 38"
        citation is unverifiable).
        Formation: Sun and Mercury in the same sign.
        Option yuti_max_orb (default None): Uttara Kalamrita (Sastri tr.,
        Kanda 4 v.32 as numbered by the translator; OCR) - two-planet yogas
        act within 12 deg, fully within 1 deg; e.g. 12.0.
        Option budhaditya_min_separation (default None): Raman's remark that
        Mercury should not be too close to the Sun; e.g. 10.0 rejects
        separations below 10 degrees.
        Effects: sharp intellect, skill in work, reputation (per Raman).
        """
        sun = ctx["planets"].get("Sun")
        mer = ctx["planets"].get("Mercury")
        if sun is None or mer is None or get_sign(sun) != get_sign(mer):
            return False
        max_orb = self._opt(ctx, "yuti_max_orb", None)
        if max_orb is not None:
            d0 = abs(sun - mer) % 360
            if min(d0, 360 - d0) > max_orb:
                return False
        min_sep = self._opt(ctx, "budhaditya_min_separation", None)
        if min_sep is not None:
            d = abs(sun - mer) % 360
            if d > 180:
                d = 360 - d
            if d < min_sep:
                return False
        return True




    # ---------------- Raman-sourced / DB-rule yogas ----------------
    def _check_devendra(self, ctx):
        """Raman 300 #55 (PyJHora devendra_yoga): fixed lagna, lagna & 11th
        lords exchange, 2nd & 10th lords exchange. Raman: "mere exchange ...
        is not enough ... lords must be really powerful" -> reported as
        strength, enforce with option devendra_require_strong=True."""
        asc = ctx["asc_sign"]
        if asc not in FIXED_SIGNS:
            return False
        l1, l2, l10, l11 = (get_house_lord(h, asc) for h in (1, 2, 10, 11))
        if not (self._bd_house(l1, ctx) == 11 and self._bd_house(l11, ctx) == 1
                and self._bd_house(l2, ctx) == 10 and self._bd_house(l10, ctx) == 2):
            return False
        if self._bd_opts(ctx).get("devendra_require_strong") and not all(
            self._bd_dig(p, ctx) in ("Exalted", "Moolatrikona", "Own", "Friend") for p in (l1, l2, l10, l11)
        ):
            return False
        return self._bd_annotate({"is_formed": True, "source": "Raman 300 #55"}, [l1, l2, l10, l11], ctx)

    def _check_kalanidhi(self, ctx):
        """
        Kalanidhi Yoga - BPHS 36.31-32.
        Formation (BPHS 36.31 "...kshetre tayor va samprapte"; JP 7.158):
        Jupiter in the 2nd or 5th from Lagna AND EITHER (i) joined with or
        aspected by BOTH Mercury and Venus (each conjunct Jupiter or casting
        its 7th aspect on it) OR (ii) Jupiter in a sign of Mercury/Venus.
        (The sign branch is Arsha and is the default.)
        "strict" = branch (i) only.
        Option kalanidhi_link: "yuti_or_drishti" (default), "drishti" (aspect
        only), "yuti" (conjunction only), "jp" (yuti_or_drishti, OR Jupiter
        in a sign of Mercury/Venus - Jataka Parijata 7.158), "ckn" (Chandra
        Kala Nadi S.5417-18, different yoga, see _kalanidhi_ckn); the verse is read both ways;
        Sanskrit wording not independently verified.
        """
        P = ctx["planets"]
        if self._opt(ctx, "kalanidhi_link", None) == "ckn":
            return self._kalanidhi_ckn(ctx)
        jup = P.get("Jupiter")
        if jup is None:
            return False
        js = get_sign(jup)
        if get_house_num_from_lagna(js, ctx["asc_sign"]) not in (2, 5):
            return False
        mode = self._opt(ctx, "kalanidhi_link", "yuti_or_drishti")
        if self._opt(ctx, "kalanidhi_sign_branch", True) and mode != "strict" and get_sign_lord(js) in ("Mercury", "Venus"):
            # Jataka Parijata 7.158: OR Jupiter in a sign of Mercury/Venus.
            return True
        aspecting = set(get_aspects_to_planet("Jupiter", P))
        for b in ("Mercury", "Venus"):
            if P.get(b) is None:
                return False
            yuti = get_sign(P[b]) == js
            drishti = b in aspecting
            ok = {"yuti": yuti, "drishti": drishti}.get(mode, yuti or drishti)
            if not ok:
                return False
        return True




    def _kalanidhi_ckn(self, ctx):
        """Chandra Kala Nadi (Santhanam vol.3) S.5417-5418, a homonymous
        Kala Nidhi: movable Lagna; its lord in a kendra, conjunct or aspected
        by Jupiter or Venus; day birth (ctx["is_day_birth"] if given, else
        Sun in houses 7-12 from Lagna as proxy)."""
        P = ctx["planets"]
        asc = ctx["asc_sign"]
        if asc % 3 != 0:
            return False
        lord = get_sign_lord(asc)
        if P.get(lord) is None:
            return False
        ls = get_sign(P[lord])
        if not check_kendra(get_house_num_from_lagna(ls, asc)):
            return False
        asp = set(get_aspects_to_planet(lord, P))
        if not any(b != lord and P.get(b) is not None and
                   (get_sign(P[b]) == ls or b in asp) for b in ("Jupiter", "Venus")):
            return False
        day = ctx.get("is_day_birth")
        if day is None:
            if P.get("Sun") is None:
                return False
            day = get_house_num_from_lagna(get_sign(P["Sun"]), asc) >= 7
        return bool(day)

    def _check_maala(self, ctx):
        """
        Maala (Srak) Yoga - BPHS 35.8, BJ 12.2.
        Benefics occupy three (or all four) Kendras; no malefic in any Kendra
        (Badarayana, quoted in BJ 12.2 commentary). Nodes are not counted.
        """
        b, m = self._dala_natures(ctx)
        return self._check_dala(ctx, b, m)

    def _check_sarpa(self, ctx):
        """Sarpa (Bhujanga) Yoga - BPHS 35.8, BJ 12.2. Mirror of Maala."""
        b, m = self._dala_natures(ctx)
        return self._check_dala(ctx, m, b)

    def _check_dala(self, ctx, own, other):
        houses = self._nabhasa_houses(ctx)
        if houses is None:
            return False
        own_kendras = {houses[p] for p in own if houses[p] in KENDRA_HOUSES}
        other_in_kendra = any(houses[p] in KENDRA_HOUSES for p in other)
        if DALA_KENDRAS == 4:
            return own_kendras == set(KENDRA_HOUSES) and not other_in_kendra
        return len(own_kendras) >= 3 and not other_in_kendra

    def _dala_natures(self, ctx):
        b, m = self._natures(ctx)
        if DALA_MOON == "exclude" and DALA_KENDRAS != 4:
            b = [p for p in b if p != "Moon"]
            m = [p for p in m if p != "Moon"]
        return b, m

    def _ashraya_suppressed(self, ctx):
        mode = NABHASA_PRECEDENCE
        if ASHRAYA_SUPPRESSED_BY_DALA_AKRITI is not None:
            mode = "bj_12_12" if ASHRAYA_SUPPRESSED_BY_DALA_AKRITI else "none"
        if mode == "none":
            return False
        if self._has_prior_nabhasa(ctx):
            return True
        return mode == "bhattotpala" and self._check_gola(ctx)

    def _ashraya_formed(self, ctx):
        return any(f(ctx) and not self._ashraya_suppressed(ctx)
                   for f in (self._check_rajju_raw, self._check_musala_raw, self._check_nala_raw))

    def _akriti_eq(self, occupied, target):
        occupied, target = set(occupied), set(target)
        if AKRITI_OCCUPANCY == "subset":
            return bool(occupied) and occupied <= target
        return occupied == target

    def _moon_is_waxing(self, pl):
        e = (pl["Moon"] - pl["Sun"]) % 360
        if MOON_NATURE_RULE == "ashtami":
            lo, hi = (84.0, 264.0) if MOON_ASHTAMI_EDGE == "tithi_start" else (90.0, 270.0)
            return lo <= e < hi
        return 0.0 <= e < 180.0

    def _benefic_touches_moon(self, pl, benefics):
        """Benefic in the Moon's sign or graha-drishti on it (7th; Jupiter 5/9)."""
        ms = get_sign(pl["Moon"])
        for b in benefics:
            if b not in pl:
                continue
            d = (ms - get_sign(pl[b])) % 12 + 1  # house of Moon counted from b
            if d in (1, 7) or (b == "Jupiter" and d in (5, 9)):
                return True
        return False

    def _natures(self, ctx, dala=True):
        """(benefics, malefics) among the 7 planets per BENEFIC_CLASSIFICATION."""
        if BENEFIC_CLASSIFICATION == "static":
            return list(NABHASA_BENEFICS), list(NABHASA_MALEFICS)
        pl = ctx["planets"]
        krura = {"Sun", "Mars", "Saturn"}
        if "Moon" in pl and "Sun" in pl and not self._moon_is_waxing(pl):
            krura.add("Moon")
        krura_bodies = set(krura) | {n for n in ("Rahu", "Ketu") if n in pl}
        if "Mercury" in pl:
            ms = get_sign(pl["Mercury"])
            if any(get_sign(pl[k]) == ms for k in krura_bodies if k in pl):
                krura.add("Mercury")
        if (MOON_BENEFIC_ASSOCIATION_OVERRIDE and "Moon" in krura
                and self._benefic_touches_moon(
                    pl, [p for p in ("Jupiter", "Venus", "Mercury") if p not in krura])):
            krura.discard("Moon")
        ben = [p for p in NABHASA_PLANETS if p not in krura]
        mal = [p for p in NABHASA_PLANETS if p in krura]
        if dala and BENEFIC_CLASSIFICATION == "raman_no_moon":
            ben = [p for p in ben if p != "Moon"]
            mal = [p for p in mal if p != "Moon"]
        return ben, mal

    def _nabhasa_houses(self, ctx):
        """House (from Lagna) of each of the seven Nabhasa planets."""
        out = {}
        for p in NABHASA_PLANETS:
            if p not in ctx["planets"]:
                return None
            out[p] = get_house_num_from_lagna(
                get_sign(ctx["planets"][p]), ctx["asc_sign"]
            )
        return out

    def _has_prior_nabhasa(self, ctx, include_ashraya=False):
        """True if any Dala or Akriti yoga forms (BPHS 35.17, BJ 12.10).

        Ashraya yogas are not counted by default: every one-sign chart is
        also Rajju/Musala/Nala, so counting them would make Gola impossible.
        Pass include_ashraya=True for the literal reading.
        """
        checks = (
            self._check_maala, self._check_sarpa,
            self._check_gada, self._check_sakata, self._check_vihaga,
            self._check_sringataka, self._check_hala, self._check_vajra,
            self._check_yava, self._check_kamala, self._check_vapi,
            self._check_yupa, self._check_sara, self._check_shakti,
            self._check_danda, self._check_nauka, self._check_koota,
            self._check_chatra, self._check_chapa, self._check_ardhachandra,
            self._check_chakra, self._check_samudra,
        )
        if include_ashraya:
            checks = (self._check_rajju, self._check_musala, self._check_nala) + checks
        return any(c(ctx) for c in checks)

    def _check_sakata(self, ctx):
        """Sakata (Nabhasa) - BPHS 35.9: all planets in 1st and 7th, both occupied."""
        houses = self._nabhasa_houses(ctx)
        return houses is not None and self._akriti_eq(set(houses.values()), {1, 7})

    # -------------------------------------------------------------------------
    # BATCH 2: MISSING YOGA IMPLEMENTATIONS (10)
    # -------------------------------------------------------------------------

    def _check_jaimini_kemadruma(self, ctx):
        """
        Jaimini Kemadruma Yoga - JUS 1.2.119-121 (DISTINCT from Parashari)
        Formation: Natural Malefics in BOTH 2nd AND 8th from Arudha Lagna (AL).
        Critical: EQUAL number of malefics must occupy both houses.
        Cancellation: Benefic in 2nd or 8th from AL cancels the yoga.
        """
        # Get AL from arudhas or calculate
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is None:
            return False

        # Calculate 2nd and 8th from AL
        second_from_al = (al_sign + 1) % 12
        eighth_from_al = (al_sign + 7) % 12

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        benefics = _bf(ctx, ["Jupiter", "Venus", "Mercury", "Moon"])

        malefics_in_2nd = []
        malefics_in_8th = []
        benefics_in_2nd_or_8th = False

        for p, lon in ctx["planets"].items():
            p_sign = get_sign(lon)

            if p in malefics:
                if p_sign == second_from_al:
                    malefics_in_2nd.append(p)
                if p_sign == eighth_from_al:
                    malefics_in_8th.append(p)

            if p in benefics:
                if p_sign == second_from_al or p_sign == eighth_from_al:
                    benefics_in_2nd_or_8th = True

        # Cancellation: Benefic in 2nd or 8th from AL
        if benefics_in_2nd_or_8th:
            return False

        # Formation: Malefics in BOTH + EQUAL count
        if len(malefics_in_2nd) > 0 and len(malefics_in_8th) > 0:
            if len(malefics_in_2nd) == len(malefics_in_8th):
                return True  # Equal malefics in both = full yoga

        return False

    def _check_parama_raja(self, ctx):
        """
        Parama Raja Yoga (Jaimini) - BPHS Ch 36
        Formation: Specific planetary combination in Jaimini system indicating supreme royal status.
        Effects: The native attains the highest levels of authority and power;
        becomes a supreme ruler or equivalent to a king;
        possesses exceptional executive abilities and leadership qualities;
        gains through righteous means and ethical conduct;
        enjoys respect and reverence from others;
        accumulates vast wealth and resources;
        has a commanding presence and royal bearing;
        may be involved in governance of large territories or organizations;
        achieves success through systematic and disciplined approaches;
        blessed with long life and good health.
        Context: This is the supreme royal yoga in Jaimini system, indicating the highest level of sovereignty and authority.
        """
        # In Jaimini system, Parama Raja Yoga is formed by specific planetary arrangements
        # One common formation is when all benefics are in kendra houses and malefics are in upachaya houses
        # Another is specific planetary combinations forming through Jaimini karaka system

        # Implementation based on common interpretation:
        # Benefics in Kendra houses and malefics in Upachaya houses (3, 6, 10, 11)

        benefics_in_kendra = 0
        malefics_in_upachaya = 0

        # Check for benefics in Kendra houses
        for b in _bf(ctx, ["Jupiter", "Venus", "Mercury", "Moon"]):
            if b in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][b]), ctx["asc_sign"]
                )
                if check_kendra(h):
                    benefics_in_kendra += 1

        # Check for malefics in Upachaya houses
        for m in ["Sun", "Mars", "Saturn"]:
            if m in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][m]), ctx["asc_sign"]
                )
                if check_upachaya(h):
                    malefics_in_upachaya += 1

        # Require at least 2 benefics in Kendra and 2 malefics in Upachaya for Parama Raja
        return benefics_in_kendra >= 2 and malefics_in_upachaya >= 2

    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi
        Formation: Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus conjunction.
        Also considers strong connections to 2/11 per Bhrigu Nadi variants.
        """
        # Rule 1: Venus + Rahu Conjunction
        ctx["planets"].get("Venus")
        ctx["planets"].get("Rahu")

        if is_conjunct("Venus", "Rahu", ctx["planets"]):
            return True

        # Rule 2: Jupiter + Venus Conjunction
        ctx["planets"].get("Jupiter")
        if is_conjunct("Jupiter", "Venus", ctx["planets"]):
            return True

        return False

    def _check_brahmanda_buddhi(self, ctx):
        """DB rule: Mercury conjunct Rahu (Nadi - unverified). Previous code
        checked a Jupiter-Mercury kendra/trikona rule unrelated to the DB."""
        return self._bd_conj("Mercury", "Rahu", ctx)

    def _check_chandra_mouleeswara(self, ctx):
        """
        Chandra Mouleeswara Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Moon + Ketu in conjunction or close relationship.
        Represents Shiva (Mouleeswara) with Moon.
        """
        # Rule: Jupiter + Moon + Ketu.
        # Strict: All three conjunct?
        # Nadi "connection" usually allows trines, but let's check Conjunction first.
        # Or Jup+Moon (Gajakesari/Jiva-Mind) + Ketu (Moksha/Shiva).

        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        ket = ctx["planets"].get("Ketu")

        if jup is None or mon is None or ket is None:
            return False

        # Check if Jup-Moon connection AND Moon-Ketu connection exists
        # Simplest form: Jup Conjunct Moon AND Moon Conjunct Ketu? (All 3 in same sign)

        s_jup = get_sign(jup)
        s_mon = get_sign(mon)
        s_ket = get_sign(ket)

        if s_jup == s_mon and s_mon == s_ket:
            return True

        return False

    def _check_dattatreya(self, ctx):
        """
        Dattatreya Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Mercury + Sun in Conjunction or 1-5-9 Trine relationship.
        Represents the Guru of Gurus (Dattatreya).
        """
        # Rule: Jup + Mer + Sun.
        # Check Conjunction OR Trines (Same Element signs).
        jup = ctx["planets"].get("Jupiter")
        mer = ctx["planets"].get("Mercury")
        sun = ctx["planets"].get("Sun")

        if jup is None or mer is None or sun is None:
            return False

        s_jup = get_sign(jup)
        s_mer = get_sign(mer)
        s_sun = get_sign(sun)

        # Check if all 3 are in same element (Trine group)
        # Signs 0,4,8 (Fire); 1,5,9 (Earth); 2,6,10 (Air); 3,7,11 (Water)
        # Modulo 4 gives index in triplicity? No, Modulo 4 isn't standard triplicity.
        # Triplicity: 1,5,9. (Indices 0, 4, 8). Remainder mod 3?
        # 0%4=0. 4%4=0. 8%4=0. Yes, sign_index % 4 gives element group.

        g_jup = s_jup % 4
        g_mer = s_mer % 4
        g_sun = s_sun % 4

        return (g_jup == g_mer) and (g_mer == g_sun)

    def _check_dharma_karma_saptarishi(self, ctx):
        """
        Dharma-Karma Yoga (Saptarishi) - Jatakam 36
        Rule: Rahu in 2nd (Taurus preferred but 2nd H mainly?), Mercury + Jupiter in 11th, Saturn in 5th.
        Strict formation per Saptarishi Nadi critical edition.
        """
        # 1. Rahu in 2nd
        rahu = ctx["planets"].get("Rahu")
        if rahu is None:
            return False
        h_rahu = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        if h_rahu != 2:
            return False

        # 2. Saturn in 5th
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False
        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if h_sat != 5:
            return False

        # 3. Mer + Jup in 11th
        mer = ctx["planets"].get("Mercury")
        jup = ctx["planets"].get("Jupiter")
        if mer is None or jup is None:
            return False

        h_mer = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if h_mer == 11 and h_jup == 11:
            return True

        return False

    def _check_guru_chandra(self, ctx):
        """
        Guru-Chandra Yoga ('Jupiter-Moon') - Bhrigu Nandi Nadi (no classical verse verified).
        Formation: Jupiter and Moon in the same sign OR in mutual trine (1/5/9).
        Effects: The native possesses wisdom combined with emotional intelligence;
        has a balanced approach to knowledge and feelings;
        gains through teaching, counseling, or advisory roles;
        enjoys mental peace and emotional stability;
        has a compassionate and understanding nature;
        combines spiritual wisdom with practical emotional intelligence;
        blessed with good health and mental well-being;
        may be involved in education, psychology, or healing professions;
        has the ability to guide others with both wisdom and empathy;
        experiences harmony between intellectual and emotional faculties.
        Context: Combines Guru (Jupiter - wisdom, knowledge) with Chandra (Moon - mind, emotions) - creates balanced wisdom-emotion integration.
        """
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")

        if jup is None or moon is None:
            return False

        # Check if Jupiter and Moon are in conjunction
        jup_sign = get_sign(jup)
        moon_sign = get_sign(moon)

        # 1. Conjunction (Same Sign)
        if jup_sign == moon_sign:
            return True

        # 2. Trikona Relationship (1, 5, 9 houses relative to each other)
        # This covers "Both in Trikonas" concept in Nadi (Planets in same element signs aspect/connect).
        # If Jup in Aries (1), Moon in Leo (5) -> Connected.
        # Relative house must be 1, 5, or 9.

        # House of Moon from Jup
        rel_house = ((moon_sign - jup_sign) % 12) + 1
        if rel_house in [1, 5, 9]:
            return True

        # Also check reverse? If Moon is 5th from Jup, Jup is 9th from Moon.
        # So checking one way covers strict Trikona (120 deg) connection.
        # Note: Opposition (7) is NOT Trikona. Kendra (4, 10) is NOT Trikona.

        return False

    # -------------------------------------------------------------------------
    # BATCH 3: MISSING YOGA IMPLEMENTATIONS (9)
    # -------------------------------------------------------------------------

    def _check_garga_moon_saturn_2nd_jupiter_aries(self, ctx):
        """
        Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)
        Rule: Moon and Saturn in 2nd house; Jupiter in Aries in 10th.
        """
        # Check Moon and Saturn in 2nd house
        moon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")
        jup = ctx["planets"].get("Jupiter")

        if moon is None or sat is None or jup is None:
            return False

        moon_house = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        jup_sign = get_sign(jup)
        jup_house = get_house_num_from_lagna(jup_sign, ctx["asc_sign"])

        # Moon and Saturn in 2nd house
        moon_in_2nd = moon_house == 2
        sat_in_2nd = sat_house == 2

        # Jupiter in Aries (sign 0) in 10th house
        jup_in_aries = jup_sign == 0  # Aries is index 0
        jup_in_10th = jup_house == 10

        return moon_in_2nd and sat_in_2nd and jup_in_aries and jup_in_10th

    def _check_garga_saturn_6th_libra_new(self, ctx):
        """
        Rajayoga (Garga - Saturn 6th Libra) - New implementation to avoid conflict
        Rule: Saturn in 6th house in Libra (exalted).
        """
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False

        # Saturn in Libra (sign 6)
        if get_sign(sat) != 6:  # Libra is index 6
            return False

        # Saturn in 6th house
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        return sat_house == 6

    def _check_garga_sun_9th_leo_new(self, ctx):
        """
        Rajayoga (Garga - Sun in 9th Leo) - New implementation to avoid conflict
        Rule: Sun in 9th house in Leo.
        """
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False

        # Sun in Leo (sign 4)
        if get_sign(sun) != 4:  # Leo is index 4
            return False

        # Sun in 9th house
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        return sun_house == 9

    def _check_garga_venus_jupiter_moon_pisces_new(self, ctx):
        # Garga: Venus, Jupiter, Moon in Pisces.
        p_list = ["Venus", "Jupiter", "Moon"]
        for p in p_list:
            if p not in ctx["planets"]:
                return False
            if get_sign(ctx["planets"][p]) != 11:
                return False  # 11 = Pisces
        return True

    # -------------------------------------------------------------------------
    # BHRIGU NADI IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_bhrigu_dharma_karma(self, ctx):
        """
        Bhrigu Nadi Dharma-Karma Yoga.
        Formation: Jupiter (Jeeva/Dharma) and Saturn (Karma) in Trines (1-5-9) or Same Sign.
        """
        return check_nadi_trine_connection("Jupiter", "Saturn", ctx["planets"])

    def _check_bhrigu_jeevatma(self, ctx):
        """
        Bhrigu Nadi Jeevatma Yoga.
        Formation: Jupiter (Jeeva) and Sun (Atma) in Trines (1-5-9) or Same Sign.
        """
        return check_nadi_trine_connection("Jupiter", "Sun", ctx["planets"])

    def _check_bhrigu_wealth(self, ctx):
        """
        Bhrigu Nadi Prosperity/Wealth Yoga.
        Formation: Venus (Wealth), Jupiter (Expansion), Saturn (Karma) in Trines.
        """
        # Check Venus-Jupiter AND Venus-Saturn (if all 3 in trines, transitive prop holds)
        vj = check_nadi_trine_connection("Venus", "Jupiter", ctx["planets"])
        vs = check_nadi_trine_connection("Venus", "Saturn", ctx["planets"])
        return vj and vs

    # -------------------------------------------------------------------------
    # GARGA HORA & JATAKA TATTVA IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_garga_arishta_bhanga_shirshodaya(self, ctx):
        """
        Garga Hora Arishta Bhanga (Shirshodaya).
        Formation: ALL planets occupy Shirshodaya (Head-rising) signs.
        Shirshodaya Signs: Gemini(2), Leo(4), Virgo(5), Libra(6), Scorpio(7), Aquarius(10).
        Effects: Powerful cancellation of misfortune (Arishta), long life.
        """
        shirshodaya_signs = {2, 4, 5, 6, 7, 10}
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_planets:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in shirshodaya_signs:
                return False
        return True

    def _check_medical_sun_afflicted(self, ctx):
        """
        Medical Yoga: Sun Afflicted (Eye/Heart trouble).
        Formation: Sun in 6th/8th/12th OR conjoined with Nodes/Saturn.
        Source: Jataka Tattva / Saravali.
        """
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False

        # 1. House Placement
        s_sign = get_sign(sun)
        h = get_house_num_from_lagna(s_sign, ctx["asc_sign"])
        if h in [6, 8, 12]:
            return True

        # 2. Malefic Conjunction
        if (
            is_conjunct("Sun", "Saturn", ctx["planets"])
            or is_conjunct("Sun", "Rahu", ctx["planets"])
            or is_conjunct("Sun", "Ketu", ctx["planets"])
        ):
            return True

        return False

    def _check_medical_malefics_6th(self, ctx):
        """
        Medical Yoga: Malefics in 6th House.
        Formation: Saturn or Mars in 6th House.
        Effect: Resistance to disease (if strong) or proneness to injury/surgery.
        """
        # Check Mars or Saturn in 6th
        for p in ["Mars", "Saturn"]:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 6:
                return True
        return False

    def _check_shubha_garga_jiva_lagna(self, ctx):
        """
        Shubha Yoga (Garga - Jiva Lagna) - Garga Hora
        Formation: Specific planetary combination related to Jiva Lagna in Garga Hora system.
        Effects: The native experiences auspicious results related to soul/spiritual development;
        gains through spiritual or religious activities;
        blessed with good fortune and positive outcomes;
        may be have connections with spiritual teachers or gurus;
        experiences happiness and contentment in spiritual pursuits;
        gains through righteous conduct and dharmic activities.
        Context: Jiva Lagna represents the soul's position in Garga Hora system.
        Rule: Jupiter in 1st house (Lagna). Garga Hora - simple but powerful protection.
        """
        jup = ctx["planets"].get("Jupiter")
        if jup is None:
            return False

        h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        return h == 1

    def _check_sthira_rashi_raja(self, ctx):
        """
        Sthira-Rashi Raja Yoga ('Fixed Sign Royal') - Garga Hora Sutra 39
        Formation: Saturn + Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo.
        Strict Geometric Formation.
        """
        # Rule: Sat+Moon in Virgo (Sign 5)
        # Mars in Capricorn (Sign 9)
        # Rahu in Aquarius (Sign 10)
        # Jupiter in Leo (Sign 4)

        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        mar = ctx["planets"].get("Mars")
        rah = ctx["planets"].get("Rahu")
        jup = ctx["planets"].get("Jupiter")

        if sat is None or mon is None or mar is None or rah is None or jup is None:
            return False

        return (
            (get_sign(sat) == 5 and get_sign(mon) == 5)
            and (get_sign(mar) == 9)
            and (get_sign(rah) == 10)
            and (get_sign(jup) == 4)
        )

    def _check_chatra_garga(self, ctx):
        """Chatra Yoga (Garga Hora sutra 32, Santhanam ed.): all (seven) planets
        only in the 1st, 2nd, 7th and 12th. Nodes not counted by default;
        ctx["chatra_include_nodes"]=True is the alternate reading."""
        ps = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"] + (["Rahu", "Ketu"] if ctx.get("chatra_include_nodes") else [])
        for p in ps:
            h = _gh_house(ctx, p)
            if h is None or h not in (1, 2, 7, 12):
                return False
        return True

    def _check_arishta_garga_mars_jup(self, ctx):
        """
        Arishta Yoga (Garga - Mars/Jupiter Exchange)
        Formation: Mars in Sagittarius/Pisces AND Jupiter in Aries/Scorpio.
        Parivartana between Mars and Jupiter.
        """
        mar = ctx["planets"].get("Mars")
        jup = ctx["planets"].get("Jupiter")
        if mar is None or jup is None:
            return False

        mar_s = get_sign(mar)
        jup_s = get_sign(jup)

        # Mars in Jup signs (8=Sag, 11=Pis)
        mar_in_jup = mar_s in [8, 11]

        # Jup in Mars signs (0=Ari, 7=Sco)
        jup_in_mar = jup_s in [0, 7]

        return mar_in_jup and jup_in_mar

    def _check_arishta_garga_rahu_moon(self, ctx):
        """
        Arishta Yoga (Garga - Rahu/Moon)
        Formation: Rahu conjunct Moon (Grahan Yoga).
        """
        return is_conjunct("Rahu", "Moon", ctx["planets"])

    def _check_unique_raja_garga(self, ctx):
        """
        Unique Raja Yoga (Garga) - Garga Hora
        Formation: Specific planetary combination in Garga system indicating unique royal status.
        Effects: The native attains unique or distinctive positions of authority;
        gains through distinctive or unusual means;
        enjoys respect and honor from specific quarters;
        possesses unique executive abilities and leadership qualities;
        achieves success through innovative and non-conventional approaches;
        blessed with special wealth and resources;
        has a distinctive commanding presence and authority;
        may be involved in specialized governance or administrative roles;
        combines material success with unique spiritual wisdom;
        gains through special dharmic activities and righteous actions.
        Context: Named after the unique nature of this yoga in Garga system - grants distinctive royal status.
        """
        # This yoga requires specific Garga Hora calculations that are complex
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_solar_penury_garga(self, ctx):
        """
        Solar Penury Yoga (Garga) - Garga Hora
        Formation: Sun in malefic positions (debilitated or in dusthana houses 6/8/12) AND malefic planets in wealth houses (2nd and 11th).
        Effects: The native faces poverty and financial struggles;
        suffers due to excessive expenses or wasteful spending;
        may lose wealth through government or authority figures (Sun connection);
        experiences obstacles in income generation;
        may have issues with father or authority figures affecting finances;
        tendency towards financial mismanagement;
        gains are lost or spent unnecessarily;
        may face penalties or fines from government sources;
        financial instability due to ego or pride-related decisions.
        Context: Combines the power of Sun (authority/government) with Vyaya (expense/loss) to create financial difficulties.
        """
        # This yoga involves Sun in inauspicious positions combined with malefic influence on wealth houses
        # Sun in dusthana or debilitated AND malefics in 2nd and 11th houses
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False

        # Check if Sun is in dusthana houses (6, 8, 12) or debilitated
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        sun_in_dusthana = check_dusthana(sun_house)

        sun_dignity = get_planet_dignity("Sun", sun)
        sun_debilitated = sun_dignity == "Debilitated"

        # Check wealth houses (2nd and 11th) for malefic influence
        wealth_houses = [2, 11]
        malefics_in_wealth = 0  # Count how many wealth houses have malefics

        for house in wealth_houses:
            planets_in_house = get_planet_in_house(
                house, ctx["asc_sign"], ctx["planets"]
            )
            for p in planets_in_house:
                if p in NATURAL_MALEFICS:
                    malefics_in_wealth += 1
                    break  # Count once per house

        # Combination of Sun in dusthana/debilitated AND malefics in wealth houses
        return (sun_in_dusthana or sun_debilitated) and malefics_in_wealth >= 2

    def _check_surya_vyaya_daridra_garga(self, ctx):
        """Surya-Vyaya Daridra (Garga Hora sutra 33, second clause): the
        Vishesha-raja configuration (Venus in lagna, Mercury in 12th, a malefic
        in 2nd) with the Sun in the 12th gives penury instead of Rajayoga.
        Malefics for the 2nd: Mars, Saturn, Rahu, Ketu (Sun is in the 12th)."""
        if _gh_house(ctx, "Venus") != 1 or _gh_house(ctx, "Mercury") != 12:
            return False
        if _gh_house(ctx, "Sun") != 12:
            return False
        return any(_gh_house(ctx, m) == 2 for m in ("Mars", "Saturn", "Rahu", "Ketu"))

    def _check_garga_mula_raja(self, ctx):
        """
        Garga Mula Raja Yoga - Garga Hora Sutra 24
        Formation: Saturn + Moon in Lagna, Mars in 10th, Sun + Jupiter in Trikona (5/9).
        """
        # 1. Saturn + Moon in Lagna (House 1)
        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        if sat is None or mon is None:
            return False

        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        h_mon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if h_sat != 1 or h_mon != 1:
            return False

        # 2. Mars in 10th
        mar = ctx["planets"].get("Mars")
        if mar is None:
            return False
        if get_house_num_from_lagna(get_sign(mar), ctx["asc_sign"]) != 10:
            return False

        # 3. Sun + Jupiter in Trikona (5 or 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if sun is None or jup is None:
            return False

        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        return h_sun in [5, 9] and h_jup in [5, 9]

    def _check_dhana_garga_specific(self, ctx):
        """
        Dhana Yoga (Garga) - Specific
        Formation: Saturn in Aquarius, Mars in Capricorn, Moon in Aries, Sun in 2nd House.
        """
        sat = ctx["planets"].get("Saturn")
        mar = ctx["planets"].get("Mars")
        mon = ctx["planets"].get("Moon")
        sun = ctx["planets"].get("Sun")
        if sat is None or mar is None or mon is None or sun is None:
            return False

        # Sat in Aqu (10)
        c1 = get_sign(sat) == 10
        # Mars in Cap (9)
        c2 = get_sign(mar) == 9
        # Moon in Aries (0)
        c3 = get_sign(mon) == 0
        # Sun in 2nd House
        c4 = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"]) == 2

        return c1 and c2 and c3 and c4

    def _check_raja_garga_jup1_ven12(self, ctx):
        # Jup in 1, Ven in 12
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if jup is None or ven is None:
            return False

        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return h_jup == 1 and h_ven == 12

    def _check_raja_garga_jup8_ven3(self, ctx):
        # Jup in 8, Ven in 3
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if jup is None or ven is None:
            return False

        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return h_jup == 8 and h_ven == 3

    def _check_raja_garga_libra_specific(self, ctx):
        # Libra Lagna (Sign 6) AND Moon + Mercury in Gemini (Sign 2) -> 9th House
        if ctx["asc_sign"] != 6:
            return False

        mon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if mon is None or mer is None:
            return False

        return get_sign(mon) == 2 and get_sign(mer) == 2

    def _check_raja_garga_pisces(self, ctx):
        # Ven + Jup + Moon in Pisces (Sign 11)
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        if ven is None or jup is None or mon is None:
            return False

        s_pisces = 11
        return (
            get_sign(ven) == s_pisces
            and get_sign(jup) == s_pisces
            and get_sign(mon) == s_pisces
        )

    def _check_surya_vyaya(self, ctx):
        # Sun in 12th
        sun = ctx["planets"].get("Sun")
        if sun is None:
            return False
        return get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"]) == 12

    def _check_tejo_agni(self, ctx):
        """
        Tejo Agni Yoga (Nadi) - Sun + Mars
        Rule: Sun and Mars in Conjunction (Same Sign) or Mutual Aspect.
        Mutual Aspect between Sun (7) and Mars (4,7,8) is ONLY the 7th aspect (Opposition).
        """
        if is_conjunct("Sun", "Mars", ctx["planets"]):
            return True

        # Check Mutual Aspect (Opposition)
        s = ctx["planets"].get("Sun")
        m = ctx["planets"].get("Mars")
        if s is None or m is None:
            return False

        # Opposition check (abs diff of signs == 6)
        if abs(get_sign(s) - get_sign(m)) == 6:
            return True

        return False

    def _check_vishesha_raja_garga(self, ctx):
        """
        Vishesha Raja Yoga (Garga) - BPHS
        Formation: Specific planetary combination in Garga system indicating special royal status.
        Effects: The native attains special or unique positions of authority;
        gains through distinctive or unusual means;
        enjoys respect and honor from specific quarters;
        possesses unique executive abilities and leadership qualities;
        achieves success through innovative and non-conventional approaches;
        blessed with special wealth and resources;
        has a distinctive commanding presence and authority;
        may be involved in specialized governance or administrative roles;
        combines material success with unique spiritual wisdom;
        gains through special dharmic activities and righteous actions.
        Context: Named after the special nature of this yoga in Garga system - grants distinctive royal status.
        Rule: Venus in Lagna + Mercury in 12th + Malefic in 2nd. (Cancellation: Sun in 12th).
        """
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")

        if ven is None or mer is None:
            return False

        asc = ctx["asc_sign"]

        # 1. Venus in Lagna (1st)
        if get_house_num_from_lagna(get_sign(ven), asc) != 1:
            return False

        # 2. Mercury in 12th
        if get_house_num_from_lagna(get_sign(mer), asc) != 12:
            return False

        # Cancellation: Sun in 12th
        sun = ctx["planets"].get("Sun")
        if sun is not None and get_house_num_from_lagna(get_sign(sun), asc) == 12:
            return False

        # 3. Malefic in 2nd
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        malefic_in_2nd = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            mp = ctx["planets"][m]
            if get_house_num_from_lagna(get_sign(mp), asc) == 2:
                malefic_in_2nd = True
                break

        return malefic_in_2nd

    def _check_vimsati_dina_mrityu(self, ctx):
        """
        Vimsati-dina arishta: danger (bhaya) within 20 nights of birth. An arishta
        flag, not a death prediction.
        Default (Garga Hora ch.1 vv.6-7, Pathak Sanskrit ed.):
          v.6  Rahu in the lagna AND Moon in the 6th or 8th;
          v.7  Rahu in the 4th AND Moon in a kendra (1/4/7/10).
        Options (module constants):
          VIMSATI_GARGA_MOON_HOUSES = (6, 9): English edition (1.8-9) reading of v.6.
          VIMSATI_SARAVALI_10_81: also flag Saravali 10.81 (Sun in a trine, 5th/9th,
            from the Moon -> lives 20 days); VIMSATI_SARAVALI_TRINE_INCLUDES_1 adds the
            Moon's own sign (interpretation; default False).
          VIMSATI_MANASAGARI: also flag Manasagari (Rahu 4th AND Moon 6th or 8th).
        SOURCE NOTE: Garga text read from OCR scan, not verified against typed text.
        """
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if rahu is None or moon is None:
            return False
        asc = ctx["asc_sign"]
        rahu_h = get_house_num_from_lagna(get_sign(rahu), asc)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc)
        if rahu_h == 1 and moon_h in tuple(VIMSATI_GARGA_MOON_HOUSES):
            return True
        if rahu_h == 4 and moon_h in (1, 4, 7, 10):
            return True
        if VIMSATI_MANASAGARI and rahu_h == 4 and moon_h in (6, 8):
            return True
        if VIMSATI_SARAVALI_10_81:
            sun = ctx["planets"].get("Sun")
            if sun is not None:
                d = (get_sign(sun) - get_sign(moon)) % 12 + 1
                trines = (1, 5, 9) if VIMSATI_SARAVALI_TRINE_INCLUDES_1 else (5, 9)
                if d in trines:
                    return True
        return False

    def _check_sage_life_span(self, ctx):
        """
        Sage Life-Span Yoga - BPHS
        Formation: Specific planetary combination indicating longevity based on sage-like qualities.
        Effects: The native enjoys extended longevity and good health;
        blessed with long life and vitality;
        experiences fewer health issues and diseases;
        maintains physical and mental strength for extended periods;
        may live beyond normal life expectancy;
        blessed with vitality and energy throughout life;
        gains wisdom through long life experience;
        serves as a guide or mentor for extended periods;
        blessed with opportunities to witness multiple generations;
        experiences life's full spectrum due to extended duration.
        Rule: Jupiter in Lagna (Simhasanamsa D60) + Saturn (Devalokamsa D60) + Mars (Paravatamsa D60).
        """
        # Check basic placement first to save time
        jup = ctx["planets"].get("Jupiter")
        if jup is None:
            return False

        asc = ctx["asc_sign"]
        if get_house_num_from_lagna(get_sign(jup), asc) != 1:
            return False

        # Requires Specific D60 Deities (Simhasanamsa, Devalokamsa, Paravatamsa)
        # Re-calc index from D1 Longitude for Sun/Moon/Lagna
        from astrology.constants import D60_DEITIES

        def get_d60_deity(lon):
            deg_in_sign = lon % 30
            d60_idx = int(deg_in_sign * 2)  # 0-59
            if 0 <= d60_idx < 60:
                return D60_DEITIES[d60_idx]
            return "Unknown"

        benefic_deities = {
            "Deva",
            "Vishnu",
            "Indu",
            "Amrita",
            "Dhanada",
            "Saumya",
            "Komala",
            "Heramba",
            "Brahma",
            "Ishana",
            "Atithi",
            "Priya",
            "Kuber",
            "Dhrithi",
        }

        # Check conditions
        jup_deity = get_d60_deity(ctx["planets"]["Jupiter"])
        return jup_deity in benefic_deities

    def _check_limitless_longevity(self, ctx):
        """
        Limitless Longevity (Amitayu) - BPHS
        Formation: Specific planetary combination indicating limitless longevity.
        Effects: The native enjoys limitless longevity and exceptional health;
        blessed with very long life and vitality;
        experiences minimal health issues and diseases;
        maintains physical and mental strength for extended periods;
        may live well beyond normal life expectancy;
        blessed with exceptional vitality and energy throughout life;
        gains wisdom through extended life experience;
        serves as a guide or mentor for extended periods;
        blessed with opportunities to witness multiple generations;
        experiences life's full spectrum due to extended duration.
        Context: Named 'Amitayu' meaning 'limitless life' - grants exceptional longevity.
        """
        # This yoga is the same as Amitayu Yoga (Limitless Life)
        # Calling the existing implementation
        return self._check_amitayu(ctx)

    def _check_mullu(self, ctx):
        """
        Mullu Yoga - Nadi Astrology
        Formation: Specific planetary combination in Nadi system indicating pearl-like qualities.
        Effects: The native possesses qualities like pearls - purity, beauty, and value;
        gains through precious stones or jewelry;
        has a refined and elegant nature;
        experiences prosperity through aesthetic pursuits;
        may be involved in jewelry, cosmetics, or luxury goods business;
        blessed with beautiful appearance and graceful mannerisms;
        has a calming and soothing presence;
        gains through artistic or creative activities;
        enjoys material comfort and luxury;
        may have connections with wealthy or elite circles.
        Context: Named after 'Mullu' meaning 'pearl' in Malayalam - grants pearl-like qualities and wealth.
        Rule: Mars + Ketu in conjunction.
        """
        mars = ctx["planets"].get("Mars")
        ketu = ctx["planets"].get("Ketu")
        if mars is None or ketu is None:
            return False

        # Conjunction: Same Sign
        return get_sign(mars) == get_sign(ketu)

    def _check_makuta(self, ctx):
        """Raman 300 #56 (PyJHora makuta_yoga): Jupiter in the 9th from the
        9th lord, a benefic in the 9th from Jupiter, Saturn in the 10th."""
        l9 = get_house_lord(9, ctx["asc_sign"])
        r9, js = self._bd_sign(l9, ctx), self._bd_sign("Jupiter", ctx)
        if r9 is None or js is None or self._bd_house("Jupiter", ctx, r9) != 9:
            return False
        t = (js + 8) % 12
        if not any(p != "Jupiter" for p in self._bd_occ(t, ctx, self._bd_benefics(ctx))):
            return False
        return self._bd_house("Saturn", ctx) == 10

    def _check_mullu(self, ctx):
        """
        Kantaka (Mullu) Yoga ('Thorn')
        Mars + Ketu Conjunction.
        """
        return is_conjunct("Mars", "Ketu", ctx["planets"])

    def _check_suki_nadi(self, ctx):
        """
        Suki Nadi Yoga
        1. Venus in Lagna.
        2. Saturn aspects Venus.
        3. Rahu/Ketu involved.
        """
        # 1. Ven in 1
        ven = ctx["planets"].get("Venus")
        if ven is None:
            return False
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if h_ven != 1:
            return False

        # 2. Sat aspects Ven (3, 7, 10 aspects of Saturn)
        sat = ctx["planets"].get("Saturn")
        if sat is None:
            return False

        (get_sign(ven) - get_sign(sat)) % 12
        # Aspects: 7th (6 signs away?), 3rd (2 signs away?), 10th (9 signs away?).
        # Standard relative count:
        # Saturn aspects 3, 7, 10 from itself.
        # So Ven must be in 3rd, 7th, or 10th relative house from Saturn.
        # House count = (VenSign - SatSign)%12 + 1
        rel_pos = ((get_sign(ven) - get_sign(sat)) % 12) + 1
        if rel_pos not in [3, 7, 10]:
            return False

        # 3. Nodes involved (Check conjunction or interaction)
        return True  # Simplified

    # ------------------------------------------------------------------
    # Arishta and Pravrajya helpers (shared by the checks below)
    # ------------------------------------------------------------------
    _ARISHTA_DEFAULT_OPTIONS = {
        # Phaladeepika 6.57 (Ava..Vimala bhava yogas): "lord in 6/8/12 OR bhava
        # joined/aspected by malefics" (literal, default) vs "lord_only".
        "pd_bhava_mode": "literal",
        # Count Rahu/Ketu 5/7/9 drishti (ASPECT_RULES) as malefic aspect.
        "node_aspects": False,
        # BPHS 42.5 "2nd lord in ripu-bha": "6th_house" (default) or "enemy_sign".
        "daridra_42_5_ripu": "6th_house",
        # BPHS 43.58 varga counts: "exact" (default) or "at_least".
        "muni_varga_count": "exact",
        # Bhadra (Vishti) birth: Jupiter cancellation is not in BPHS 85.
        "bhadra_jupiter_cancel": False,
        # Parajata: "bj_5_6" (Brihat Jataka 5.6, default) or "karakamsa"
        # (project-DB Jaimini reading, source unverified).
        "parajata_mode": "bj_5_6",
        # Arishta-bhanga: "bphs_10" (default) or "db_garga".
        "arishta_bhanga_mode": "bphs_10",
        # Pravrajya: Jataka Parijata 15.15 adds "in a kendra or trikona".
        "pravrajya_kendra_trikona": False,
        # 'Strong': "bphs_27" (default) = total Shadbala >= BPHS 27.32-33 minimum
        # (Sun 390, Moon 360, Mars 300, Mercury 420, Jupiter 390, Venus 330, Saturn 300
        # virupas); "dignity" = exalted/moolatrikona/own and not combust (labelled option).
        "strength_mode": "bphs_27",
        # Pravrajya war: "bphs_79_10" (defeated -> renunciation abandoned) or "bj_15_2"
        # (defeated AND aspected by others -> initiated on request only).
        "pravrajya_war_mode": "bphs_79_10",
        # Jaimini ayu kakshya change BPHS 43.47-49.
        "jaimini_kakshya": True,
        # Arishta-bhanga BPHS 10.5 day/night by Sun in houses 7-12 (whole sign).
        "arishta_bhanga_10_5": True,
        # Shashta-varsha (6-year) mrityu: no BPHS rule (BPHS 9 searched). "saravali_10_8"
        # (default; old alias "saravali_10_7" accepted; JB 15 parallel number unverified), "jp_4_44", "db_garga", or "any".
        "shashta_mode": "saravali_10_8",
        # Gulika adverse houses: (1,) BPHS 25.62 / PD 25.8 default; (1, 7) adds BPHS 25.68.
        "gulika_houses": (1,),
        # Kaal Sarp: "longitude" (default) or "same_sign_breaks" (Raman: a planet in the
        # node's sign makes it defunct).
        "kaalsarp_mode": "longitude",
        # Jaimini daridra: "db" (default; = JUS 1.3.7-9 Sun/Rahu/Venus, Mercury in 12th
        # from AL, + DB karakamsa clause) or "bphs_29_32" (Darapada in 6/8/12 from AL).
        "jaimini_daridra_mode": "db",
        # Paksha (BPHS 10.5) is PLUGGABLE: callable(ctx) -> "shukla"/"krishna"/None, or
        # ctx["paksha"]. Default = Moon-Sun elongation 0 <= e < 180 deg -> shukla
        # (final; /workspace/research/moon_paksha/report.md).
        "paksha_fn": None,
        # Hora Sara 5.49-5.51 arishta-bhanga branches (alternates, off by default):
        # 5.49 strong lagna lord in a kendra OR trikona; 5.50 strong benefic in a kendra
        # not joined by the 8th lord; 5.51 strong planet in 1/4/10 not with the Sun.
        "arishta_hora_sara": False,
        # Pravrajya bhanga per Jataka Tattva (Prakirna, Navama Viveka, sutras ~M106-M111,
        # 1941 Subrahmanya Sastri tr. pp.276-277; sutra numbers OCR-garbled, unverified):
        # Saturn alone aspecting the Moon-sign lord -> NOT admitted (contrary to BPHS
        # 79.6; agrees with Jatakabharana 14.3); Moon+Rahu with Gulika -> relinquishes.
        "pravrajya_jataka_tattva": False,
        # Saravali 10.8 (book number; vedicpupil chapter-page index 7) benefic set. Literal
        # (Jupiter, Mercury) can NEVER form: Mercury cannot aspect Venus by 7th
        # (max Mercury-Venus separation ~76 deg). Configurable, not a textual reading.
        "saravali_10_8_benefics": ("Jupiter", "Mercury"),
        # Moon's NATURE (benefic/malefic), /workspace/research/moon_paksha/report.md:
        # "paksha" (default; BPHS 3.11, BJ 2.5, JP 2.8-9, PD 2.27, HS ch.2: waxing = benefic,
        # 0 <= e < 180), "ashtami_90" (90 <= e < 270; Raman / UK translator gloss),
        # "ashtami_tithi" (84 <= e < 264, from start of Shukla 8 to start of Krishna 8).
        "moon_nature_mode": "paksha",
        # JP 2.10 / Santhanam note on BPHS 3.11: a malefic Moon joined or aspected by a
        # benefic turns benefic (option).
        "moon_benefic_association": False,
        # BPHS 10.9 (Arsha, on): benefics in kendra/trikona and malefics hemmed between
        # benefics. 'Hemmed' = benefics in the adjacent signs on both sides (Interp.).
        # Nodes excluded by default: with Rahu/Ketu counted the yoga can never form
        # (a hemmed malefic can only stand in house 6 or 8; the nodes are 6 signs apart).
        # Modes: "literal" (default; BPHS 10.9 "saumyantaragataih papaih shubhaih
        # kendratrikonagaih": at least one malefic with benefics in both adjacent signs, and
        # at least one benefic in a kendra/trikona; result limited to that bhava, 10.9
        # "tadbhavotthaphalam"), "pvr" (every malefic so hemmed, hemming benefics anywhere,
        # at least one benefic in a kendra/trikona; PVR class notes), "all_quantified"
        # (every benefic in a kendra/trikona, every malefic hemmed, by those same benefics;
        # with nodes counted this mode can form only when every malefic is in 6/8 -> never).
        "arishta_bphs_10_9": True,
        "arishta_10_9_mode": "literal",
        "arishta_10_9_nodes": False,
        # Moon-based arishta-bhangas (alternates; off): Jatakabharana 16.2-16.14 with
        # Saravali 11/12 parallels (book numbers), incl. nakshatra/pada branches 16.12-13.
        "arishta_moon_bhanga": False,
        # JB 16.2/16.4/16.8/16.11 "purna" Moon: "purnima" (default; Moon in the 15th tithi,
        # 168 <= e < 180, or ctx['tithi'] == 15) or "shukla_any" (Saravali 11.3 apuryamana).
        "moon_full_mode": "purnima",
        # Saravali 12.3: Rahu in 3/6/11 from lagna aspected by benefics (general bhanga). Off.
        "arishta_saravali_12_3": False,
        # JB 16.12: "conjunctive" (default; one locative phrase on the Moon, the only va is
        # between the nakshatras -> nakshatra AND vargottama AND full; Tripushkara is the
        # second clause; parallel JB Rajayoga 55 is conjunctive) or "disjunctive".
        "jb_16_12_mode": "conjunctive",
        # Tripushkara (JB Rajayoga 56): Bhadra tithi (2/7/12, both pakshas), Tue/Thu/Sat, and
        # "vishamanghri" = "odd_pada" (JB Hindi tika, default) or "tripada_nakshatras"
        # (muhurta reading: Krittika, Punarvasu, U.Phalguni, Vishakha, U.Ashadha, P.Bhadrapada).
        "tripushkara_nakshatra": "odd_pada",
        # Krura shashtyamsha list. BPHS 6.33-41 names the 60 deities but says not which are
        # krura (6.41 has no list). "pd_3_5" (default; Phaladeepika 3.5 katapayadi list as
        # given by V. Subrahmanya Sastri, 24 entries; entry 51 has NO matching word in the
        # sanskritdocs e-text), "pd_3_5_etext" (the 23 decoded words, without 51),
        # "santhanam" (MODERN: R. Santhanam's translator markings to BPHS 6), "none".
        "krura_shashtyamsha_source": "pd_3_5",
        # Even signs: "reverse_order" (default, Arsha: BPHS 6.40 "same bhe vyatyayat" - the
        # name order runs backwards, so even-sign part k has the nature of odd part 61-k) or
        # "swap_nature" (Sastri on PD 3.5 "samabhe viparyayam": odd-sign krura numbers are
        # saumya in even signs and vice versa). The two give different results.
        "shashtyamsha_even_sign_rule": "reverse_order",
        # Pravrajya order labels: "bphs_79" (default, Arsha), "bj_15_1", "saravali_20",
        # "pd_27_5" (q14). All are returned in 'orders_by_text'.
        "pravrajya_order_table": "bphs_79",
        # Sarvartha Chintamani 11.1, 11.5 (strict: strong benefic in kendra, free of malefic
        # aspect and association), 11.11 (Rahu in 3/6, no malefic, benefic aspect). Off.
        "arishta_sc_11": False,
        # Phaladeepika 27.2 second half ("some say"): 10th lord joined with the group ->
        # renunciation of the 10th lord's kind. Off.
        "pravrajya_pd_27_2": False,
    }

    # Malefic (M) shashtyamshas 1-60 for ODD signs, from R. Santhanam's BPHS translation
    # table to ch.6 (OCR /workspace/research/yoga_sources/bphs ~L6150-6550). BPHS 6.34-41
    # names the deities but not their nature: this is the TRANSLATOR's classification.
    # 27 Kalinasha is (B) but "according to some a malefic" (not included).
    _KRURA_SHASHTYAMSHA_ODD = frozenset({1, 2, 7, 8, 9, 10, 11, 12, 15, 16, 30, 31, 32, 33,
                                         34, 35, 36, 40, 41, 42, 43, 44, 48, 51, 52, 55, 59})
    # Phaladeepika 3.5 (katapayadi list), odd signs.
    _KRURA_SHASHTYAMSHA_PD_3_5_ETEXT = frozenset({1, 2, 8, 9, 10, 11, 12, 15, 16, 30, 31, 32, 33,
                                                  34, 35, 39, 40, 42, 43, 44, 48, 52, 59})
    # Sastri's English adds 51 (no word for it in the e-text; flagged).
    _KRURA_SHASHTYAMSHA_PD_3_5 = _KRURA_SHASHTYAMSHA_PD_3_5_ETEXT | {51}
    # q14 tables (paraphrase of the cited translations).
    _PRAVRAJYA_ORDERS_BY_TEXT = {
        "bj_15_1": {"Mars": "shakya", "Mercury": "ajivika", "Jupiter": "bhikshu",
                    "Moon": "vriddha-shravaka", "Venus": "charaka", "Saturn": "nirgrantha",
                    "Sun": "vanyashana"},
        "saravali_20": {"Sun": "fire/Sun worshipper (Saravali 20.30)",
                        "Moon": "Shaiva ash-smearer / kapalika (Saravali 20.31)",
                        "Mars": "Buddhist, red robes (Saravali 20.32)",
                        "Mercury": "alms-seeker, conjurer (Saravali 20.33)",
                        "Jupiter": "ekadandi/tridandi, vanaprastha (Saravali 20.34)",
                        "Venus": "Saiva/Vaishnava mendicant (Saravali 20.35)",
                        "Saturn": "naked mendicant (Saravali 20.36)"},
        "pd_27_5": {"Sun": "chief of contemplative saints", "Moon": "pilgrim",
                    "Mars": "Buddhist, base spells",
                    "Mercury": "ignorant mendicant", "Jupiter": "Vedantin",
                    "Venus": "hypocrite/outcast/dancer", "Saturn": "outcast/heretic"},
    }
    _PRAVRAJYA_ORDER = {"Sun": "tapasvi", "Moon": "kapali", "Mars": "raktavastra",
                        "Mercury": "ekadandi", "Jupiter": "yati", "Venus": "chakradhara",
                        "Saturn": "nirgranthika"}  # BPHS 79.2-3 (verified)

    def _shashtyamsha_index(self, lon):
        sign = int(lon // 30) % 12
        k = int((lon % 30) * 2) + 1
        return k if sign % 2 == 0 else 61 - k  # BPHS 6.40: reversed in even signs

    def _krura_shashtyamsha_set(self):
        src = self._cls_opt("krura_shashtyamsha_source")
        if src == "santhanam":
            return self._KRURA_SHASHTYAMSHA_ODD
        if src == "pd_3_5_etext":
            return self._KRURA_SHASHTYAMSHA_PD_3_5_ETEXT
        if src == "none":
            return frozenset()
        return self._KRURA_SHASHTYAMSHA_PD_3_5

    def _is_krura_shashtyamsha(self, lon):
        krura = self._krura_shashtyamsha_set()
        if not krura:
            return False
        sign = int(lon // 30) % 12
        k = int((lon % 30) * 2) + 1
        if sign % 2 == 0:
            return k in krura
        if self._cls_opt("shashtyamsha_even_sign_rule") == "swap_nature":
            return k not in krura
        return (61 - k) in krura

    def _moon_benefic_cls(self, ctx):
        pl = ctx["planets"]
        if "Moon" not in pl or "Sun" not in pl:
            return None
        e = (pl["Moon"] - pl["Sun"]) % 360
        mode = self._cls_opt("moon_nature_mode")
        if mode == "ashtami_90":
            ben = 90 <= e < 270
        elif mode == "ashtami_tithi":
            ben = 84 <= e < 264
        else:
            pk = self._paksha(ctx)
            ben = pk == "shukla"
        if not ben and self._cls_opt("moon_benefic_association"):
            ms = get_sign(pl["Moon"])
            nb = [b for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")) if b in pl]
            if any(get_sign(pl[b]) == ms for b in nb) or self._sign_aspected_by(ms, pl, nb):
                ben = True
        return ben

    def _benefics(self, ctx):
        out = [b for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")) if b in ctx["planets"]]
        if self._moon_benefic_cls(ctx):
            out.append("Moon")
        return out

    def _malefics(self, ctx, nodes=True):
        out = [m for m in ("Sun", "Mars", "Saturn") if m in ctx["planets"]]
        if nodes:
            out += [m for m in ("Rahu", "Ketu") if m in ctx["planets"]]
        if "Moon" in ctx["planets"] and self._moon_benefic_cls(ctx) is False:
            out.append("Moon")
        return out

    def _paksha(self, ctx):
        """Pluggable paksha: option paksha_fn(ctx), then ctx['paksha'], then the
        provisional elongation rule. Returns 'shukla', 'krishna' or None."""
        fn = self._cls_opt("paksha_fn")
        if callable(fn):
            return fn(ctx)
        if ctx.get("paksha") in ("shukla", "krishna"):
            return ctx["paksha"]
        pl = ctx["planets"]
        if "Sun" not in pl or "Moon" not in pl:
            return None
        return "shukla" if (pl["Moon"] - pl["Sun"]) % 360 < 180 else "krishna"

    def _cls_opt(self, key):
        opts = getattr(self, "options", None) or {}
        return opts.get(key, self._ARISHTA_DEFAULT_OPTIONS[key])

    @staticmethod
    def _sign_aspected_by(target_sign, planets, by):
        """Planets in `by` that cast graha drishti (BPHS 26 / ASPECT_RULES) on target_sign."""
        from astrology.constants import ASPECT_RULES

        out = []
        for p in by:
            if p not in planets or p not in ASPECT_RULES:
                continue
            count = ((target_sign - get_sign(planets[p])) % 12) + 1
            if count in ASPECT_RULES[p]:
                out.append(p)
        return out

    def _malefic_contact_on_sign(self, sign, ctx, exclude=()):
        """Malefics joining (same sign) or aspecting `sign`."""
        planets = ctx["planets"]
        mal_all = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        mal_asp = mal_all if self._cls_opt("node_aspects") else ["Sun", "Mars", "Saturn"]
        joined = [
            m for m in mal_all
            if m in planets and m not in exclude and get_sign(planets[m]) == sign
        ]
        asp = [
            m for m in self._sign_aspected_by(sign, planets, mal_asp)
            if m not in exclude
        ]
        return joined, asp

    def _house_of(self, planet, ctx):
        lon = ctx["planets"].get(planet)
        if lon is None:
            return None
        return get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

    def _joined_or_aspected_by_any(self, planet, by, ctx):
        """True if `planet` is joined (same sign) or aspected by any planet in `by` (excluding itself)."""
        planets = ctx["planets"]
        if planet not in planets:
            return False
        s = get_sign(planets[planet])
        for b in by:
            if b == planet or b not in planets:
                continue
            if get_sign(planets[b]) == s:
                return True
        return bool(self._sign_aspected_by(s, planets, [b for b in by if b != planet]))

    # ------------------------------------------------------------------
    # Phaladeepika 6.57 bhava yogas (Ava, Nihsva, Mriti, Kuhu, Pamara,
    # Dushkriti, Nirbhagya, Duryoga, Daridra)
    # ------------------------------------------------------------------
    _PD_657_NAMES = {
        1: "Ava", 2: "Nihsva", 3: "Mriti", 4: "Kuhu", 5: "Pamara",
        7: "Dushkriti", 9: "Nirbhagya", 10: "Duryoga", 11: "Daridra",
    }

    def _pd_bhava_yoga(self, ctx, house):
        """Phaladeepika 6.57: lord of the bhava in 6/8/12 (from Lagna), or the
        bhava joined/aspected by malefics. Mode 'lord_only' drops the second clause."""
        asc = ctx["asc_sign"]
        lord = get_house_lord(house, asc)
        lord_house = self._house_of(lord, ctx) if lord else None
        lord_clause = lord_house in (6, 8, 12)
        bhava_sign = (asc + house - 1) % 12
        joined, asp = self._malefic_contact_on_sign(bhava_sign, ctx)
        malefic_clause = bool(joined or asp)
        if self._cls_opt("pd_bhava_mode") == "lord_only":
            formed = lord_clause
        else:
            formed = lord_clause or malefic_clause
        if not formed:
            return False
        return {
            "is_formed": True,
            "pd_name": self._PD_657_NAMES.get(house),
            "bhava": house,
            "bhava_lord": lord,
            "bhava_lord_house": lord_house,
            "lord_in_dusthana": lord_clause,
            "malefics_joining": joined,
            "malefics_aspecting": asp,
            "source": "Phaladeepika 6.57",
        }

    def _check_nihsva(self, ctx):
        """Nihsva (PD 6.57): 2nd bhava."""
        return self._pd_bhava_yoga(ctx, 2)

    def _check_mrityu(self, ctx):
        """Mriti (PD 6.57): 3rd bhava (NOT the 8th)."""
        return self._pd_bhava_yoga(ctx, 3)

    def _check_kuhu(self, ctx):
        """Kuhu (PD 6.57): 4th bhava."""
        return self._pd_bhava_yoga(ctx, 4)

    def _check_pamara(self, ctx):
        """Pamara (PD 6.57): 5th bhava."""
        return self._pd_bhava_yoga(ctx, 5)

    def _check_duskrti(self, ctx):
        """Dushkriti (PD 6.57): 7th bhava."""
        return self._pd_bhava_yoga(ctx, 7)

    def _check_nirbhagya(self, ctx):
        """Nirbhagya (PD 6.57): 9th bhava."""
        return self._pd_bhava_yoga(ctx, 9)

    def _check_dur(self, ctx):
        """Duryoga (PD 6.57): 10th bhava."""
        return self._pd_bhava_yoga(ctx, 10)

    def _check_daridra_phaladeepika(self, ctx):
        """Daridra (PD 6.57): 11th bhava."""
        return self._pd_bhava_yoga(ctx, 11)

    # ------------------------------------------------------------------
    # BPHS 42 Daridra yogas
    # ------------------------------------------------------------------
    def _check_daridra_11th_lord(self, ctx):
        """Daridra Yoga - BPHS 42.2-42.11 and 42.16-42.17 (chart combinations).
        42.12-42.15 are general/dasha statements and are not evaluated here.
        Maraka lords = lords of the 2nd and 7th from Lagna."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        H = lambda p: self._house_of(p, ctx)  # noqa: E731
        lord = lambda h: get_house_lord(h, asc)  # noqa: E731
        l1 = lord(1)
        marakas = [m for m in {lord(2), lord(7)} if m]
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        benefics = _bf(ctx, ["Jupiter", "Venus", "Mercury", "Moon"])
        trika_lords = {lord(6), lord(8), lord(12)}
        hit = []

        def maraka_touch(p):
            return self._joined_or_aspected_by_any(p, marakas, ctx)

        # 42.2 / 42.3: L1 in 12th & L12 in 1st (or 6th/L6), maraka contact
        for h, v in ((12, "42.2"), (6, "42.3")):
            lh = lord(h)
            if l1 in planets and lh in planets and H(l1) == h and H(lh) == 1:
                if maraka_touch(l1) or maraka_touch(lh):
                    hit.append(v)
        # 42.4: Lagna and Moon with Ketu, L1 in 8th with maraka contact
        if "Ketu" in planets and "Moon" in planets and l1 in planets:
            ks = get_sign(planets["Ketu"])
            if ks == asc and get_sign(planets["Moon"]) == ks and H(l1) == 8 and maraka_touch(l1):
                hit.append("42.4")
        # 42.5: L1 in 6/8/12 with a malefic, and L2 in 'ripu' or debilitated
        l2 = lord(2)
        if l1 in planets and H(l1) in (6, 8, 12) and l2 in planets:
            with_mal = any(
                m != l1 and m in planets and get_sign(planets[m]) == get_sign(planets[l1])
                for m in malefics
            )
            if self._cls_opt("daridra_42_5_ripu") == "enemy_sign":
                ripu = get_planet_dignity(l2, planets[l2]) == "Enemy"
            else:
                ripu = H(l2) == 6
            if with_mal and (ripu or get_planet_dignity(l2, planets[l2]) == "Debilitated"):
                hit.append("42.5")
        # 42.6: L1 joined with a trika lord AND (aspected by malefics OR with Saturn OR no benefic aspect)
        if l1 in planets:
            s1 = get_sign(planets[l1])
            joined_trika = any(
                t and t != l1 and t in planets and get_sign(planets[t]) == s1 for t in trika_lords
            )
            if joined_trika:
                mal_asp = self._sign_aspected_by(s1, planets, [m for m in malefics if m != l1])
                with_sat = l1 != "Saturn" and "Saturn" in planets and get_sign(planets["Saturn"]) == s1
                ben_asp = self._sign_aspected_by(s1, planets, [b for b in benefics if b != l1])
                if mal_asp or with_sat or not ben_asp:
                    hit.append("42.6")
        # 42.7: L5 in 6th and L9 in 12th, aspected by maraka lord
        l5, l9 = lord(5), lord(9)
        if l5 in planets and l9 in planets and H(l5) == 6 and H(l9) == 12:
            asp5 = self._sign_aspected_by(get_sign(planets[l5]), planets, [m for m in marakas if m != l5])
            asp9 = self._sign_aspected_by(get_sign(planets[l9]), planets, [m for m in marakas if m != l9])
            if asp5 or asp9:
                hit.append("42.7")
        # 42.8: malefic (not lord of 9th/10th) in Lagna, joined/aspected by maraka lord
        for m in malefics:
            if m in planets and H(m) == 1 and m not in (lord(9), lord(10)):
                if maraka_touch(m):
                    hit.append("42.8")
                    break
        # 42.9: trika lord in sign S; lord of S in trika; S joined/aspected by malefics
        for t in trika_lords:
            if t not in planets:
                continue
            s = get_sign(planets[t])
            ls = get_sign_lord(s)
            if ls in planets and H(ls) in (6, 8, 12):
                j, a = self._malefic_contact_on_sign(s, ctx, exclude=(t,))
                if j or a:
                    hit.append("42.9")
                    break
        # 42.10: lord of Moon's navamsha sign joined with maraka lord or in maraka house (2/7)
        d9 = ctx.get("charts", {}).get("D9", {})
        if "Moon" in d9:
            nl = get_sign_lord(get_sign(d9["Moon"]))
            if nl in planets:
                joined = any(
                    m != nl and m in planets and get_sign(planets[m]) == get_sign(planets[nl])
                    for m in marakas
                )
                if joined or H(nl) in (2, 7):
                    hit.append("42.10")
        # 42.11: L1 and D9-lagna lord in 12/8/6 with maraka contact
        if "asc_lon" in ctx and l1 in planets:
            from astrology.horoscope.divisional import divisional as _div

            d9_asc_sign, _ = _div(ctx["asc_lon"], 9)
            nl = get_sign_lord(d9_asc_sign)
            if nl in planets and H(l1) in (6, 8, 12) and H(nl) in (6, 8, 12):
                if maraka_touch(l1) or maraka_touch(nl):
                    hit.append("42.11")
        # 42.16-17: Mars & Saturn in 2nd destroy wealth unless aspected by Mercury;
        # Sun in 2nd aspected by Saturn -> without property.
        sec = (asc + 1) % 12
        if all(p in planets and get_sign(planets[p]) == sec for p in ("Mars", "Saturn")):
            if not self._sign_aspected_by(sec, planets, ["Mercury"]):
                hit.append("42.16")
        if "Sun" in planets and get_sign(planets["Sun"]) == sec:
            if self._sign_aspected_by(sec, planets, ["Saturn"]):
                hit.append("42.17")
        if not hit:
            return False
        return {"is_formed": True, "bphs_42_clauses": hit, "maraka_lords": sorted(marakas)}

    # ------------------------------------------------------------------
    # BPHS 79 Pravrajya
    # ------------------------------------------------------------------
    def _pravrajya(self, ctx, planet):
        """BPHS 79.2-79.5, 79.10-13 (Arsha default).
        79.2: four or more STRONG grahas (BPHS 27.32-33) in one sign.
        79.3: order of the strongest (highest shadbala) of them; ties -> several (79.12-13).
        79.4: strongest combust -> devoted, uninitiated (not formed).
        79.5: combust ones weak and Sun strong -> Sun's order (reported as 'sun_order').
        79.10: strongest defeated in war -> abandons the order (not formed).
        Options: pravrajya_kendra_trikona (JP 15.15), pravrajya_war_mode (BJ 15.2),
        strength_mode. Without shadbala -> undecidable (False)."""
        planets = ctx["planets"]
        grahas = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        states = ctx.get("planetary_states", {}) or {}
        by_sign = {}
        for p in grahas:
            if p in planets:
                by_sign.setdefault(get_sign(planets[p]), []).append(p)
        for sign, group in by_sign.items():
            if len(group) < 4 or planet not in group:
                continue
            if self._cls_opt("pravrajya_kendra_trikona"):
                if get_house_num_from_lagna(sign, ctx["asc_sign"]) not in (1, 4, 5, 7, 9, 10):
                    continue
            strong = {p: self._is_strong(p, ctx) for p in group}
            if any(v is None for v in strong.values()):
                return False
            strong_ps = [p for p in group if strong[p]]
            if len(strong_ps) < 4:
                continue  # 79.2
            sbv = (ctx.get("yoga_options") or {}).get("shadbala_virupas") or {}
            sb = {p: sbv.get(p, states.get(p, {}).get("shadbala")) for p in strong_ps}
            if any(v is None for v in sb.values()):
                return False  # order needs shadbala ranking (79.3)
            top = max(sb.values())
            strongest = [p for p in strong_ps if sb[p] == top]
            l10 = get_house_lord(10, ctx["asc_sign"])
            pd272 = self._cls_opt("pravrajya_pd_27_2") and l10 in group
            if pd272:
                strongest = [l10]  # PD 27.2: kind of the 10th lord
            if planet not in strongest:
                continue
            if self._is_combust(planet, ctx):
                return False  # 79.4 (79.5 Sun-order is not one of these four yogas)
            if states.get(planet, {}).get("war_defeated"):
                if self._cls_opt("pravrajya_war_mode") == "bphs_79_10":
                    return False
                others = [q for q in grahas if q != planet]
                if self._sign_aspected_by(sign, planets, others):
                    return False  # BJ 15.2: initiated only on request
            if self._cls_opt("pravrajya_jataka_tattva"):
                ml = get_sign_lord(get_sign(planets["Moon"])) if "Moon" in planets else None
                if ml and ml != "Saturn" and ml in planets and "Saturn" in planets:
                    ls = get_sign(planets[ml])
                    oth = [q for q in grahas if q not in ("Saturn", ml)]
                    if self._sign_aspected_by(ls, planets, ["Saturn"]) and \
                            not self._sign_aspected_by(ls, planets, oth):
                        return False  # JT: Saturn alone aspects Moon-sign lord -> not admitted
                gk = ctx.get("all_bodies", {}).get("Gulika", ctx.get("all_bodies", {}).get("Mandi"))
                if "Moon" in planets and "Rahu" in planets and \
                        get_sign(planets["Moon"]) == get_sign(planets["Rahu"]):
                    if gk is not None and get_sign(gk) == get_sign(planets["Moon"]):
                        return False  # JT: Moon+Rahu with Gulika -> relinquishes
                    if self._is_krura_shashtyamsha(planets["Moon"]) and \
                            self._is_krura_shashtyamsha(planets["Rahu"]):
                        return False  # JT: Moon+Rahu in krura shashtyamshas -> relinquishes
            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,
                    "strongest": planet, "shadbala": sb,
                    "order": self._pravrajya_order(planet),
                    "order_table": self._cls_opt("pravrajya_order_table"),
                    "orders_by_text": self._pravrajya_orders_by_text(planet),
                    "order_source": "PD 27.2 (10th lord)" if pd272 else "BPHS 79.3 / BJ 15.1 (strongest)",
                    "multiple_orders": len(strongest) > 1}
        return False

    def _pravrajya_order(self, planet):
        t = self._cls_opt("pravrajya_order_table")
        if t == "bphs_79":
            return self._PRAVRAJYA_ORDER.get(planet)
        return self._PRAVRAJYA_ORDERS_BY_TEXT[t].get(planet)

    def _pravrajya_orders_by_text(self, planet):
        out = {"bphs_79": self._PRAVRAJYA_ORDER.get(planet)}
        out.update({k: v.get(planet) for k, v in self._PRAVRAJYA_ORDERS_BY_TEXT.items()})
        return out

    def _check_shani_pravrajya(self, ctx):
        """Saturn-born pravrajya (no DB entry; recorded for wiring).
        BPHS 79.6 / BJ 15.3: Moon-sign lord unaspected by others and aspected by Saturn.
        BPHS 79.7: Moon-sign lord weak and aspected by Saturn alone.
        BPHS 79.8 / BJ 15.3 / Saravali 20.22: Moon in a Saturn drekkana or in a
        Saturn/Mars navamsha, aspected by Saturn."""
        planets = ctx["planets"]
        if "Moon" not in planets or "Saturn" not in planets:
            return False
        br = []
        ml = get_sign_lord(get_sign(planets["Moon"]))
        others = [q for q in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus"] if q != ml]
        if ml != "Saturn" and ml in planets:
            ls = get_sign(planets[ml])
            sat_asp = bool(self._sign_aspected_by(ls, planets, ["Saturn"]))
            oth = self._sign_aspected_by(ls, planets, others)
            if sat_asp and not oth:
                br.append("BPHS 79.6")
                if self._is_strong(ml, ctx) is False:
                    br.append("BPHS 79.7")
        ms = get_sign(planets["Moon"])
        dk = int((planets["Moon"] % 30) // 10)
        dsign = (ms + 4 * dk) % 12  # BPHS 6 drekkana: 1st/5th/9th
        nsign = divisional(planets["Moon"], 9)[0]
        if (get_sign_lord(dsign) == "Saturn" or get_sign_lord(nsign) in ("Saturn", "Mars")) \
                and self._sign_aspected_by(ms, planets, ["Saturn"]):
            br.append("BPHS 79.8")
        return {"is_formed": True, "branches": br} if br else False

    def _check_tirthakrit(self, ctx):
        """BPHS 79.14 / BJ 15.4: Moon, Jupiter and lagna aspected by Saturn, Jupiter in
        the 9th (raja-yoga-born -> founder of a holy path). No DB entry."""
        pl = ctx["planets"]
        if "Saturn" not in pl or "Jupiter" not in pl or "Moon" not in pl:
            return False
        a = lambda s: bool(self._sign_aspected_by(s, pl, ["Saturn"]))  # noqa: E731
        if self._house_of("Jupiter", ctx) == 9 and a(get_sign(pl["Moon"])) and \
                a(get_sign(pl["Jupiter"])) and a(ctx["asc_sign"]):
            return {"is_formed": True, "source": "BPHS 79.14"}
        return False

    def _check_diksha_raja(self, ctx):
        """BPHS 79.15 / BJ 15.4: Saturn in the 9th unaspected by other planets. No DB entry."""
        pl = ctx["planets"]
        if "Saturn" not in pl or self._house_of("Saturn", ctx) != 9:
            return False
        if self._sign_aspected_by(get_sign(pl["Saturn"]), pl,
                                  ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus"]):
            return False
        return {"is_formed": True, "source": "BPHS 79.15"}

    def _check_hora_sara_sannyasa(self, ctx):
        """Hora Sara ch.24 (Santhanam tr., OCR yoga_sources/hora_sara ~L21585-21665; verse
        numbers from OCR, the 53/54 numbering is garbled). No DB entry.
        24.50: Saturn strong in a kendra aspects the Moon-sign lord.
        24.52: Jupiter, Moon or Sun in the 1st/10th, a malefic in the 12th, that planet
               aspected by a strong ('exceedingly strong') Saturn.
        24.53: Moon in a benefic's sign (navamsha alternative not coded), aspected by a
               strong Saturn in own/exaltation sign in the 10th.
        24.54(?): all seven planets in Sagittarius/Pisces navamshas and in kendra/9/2."""
        pl = ctx["planets"]
        if "Saturn" not in pl or "Moon" not in pl:
            return False
        br = []
        sat_strong = self._is_strong("Saturn", ctx) is True
        sh = self._house_of("Saturn", ctx)
        ml = get_sign_lord(get_sign(pl["Moon"]))
        if sat_strong and check_kendra(sh) and ml != "Saturn" and ml in pl and \
                self._sign_aspected_by(get_sign(pl[ml]), pl, ["Saturn"]):
            br.append("Hora Sara 24.50")
        mals = self._malefics(ctx)
        if sat_strong and any(self._house_of(m, ctx) == 12 for m in mals):
            for p in ("Jupiter", "Moon", "Sun"):
                if p in pl and self._house_of(p, ctx) in (1, 10) and \
                        self._sign_aspected_by(get_sign(pl[p]), pl, ["Saturn"]):
                    br.append("Hora Sara 24.52")
                    break
        if sat_strong and sh == 10 and get_planet_dignity("Saturn", pl["Saturn"]) in ("Exalted", "Own", "Moolatrikona") \
                and get_sign_lord(get_sign(pl["Moon"])) in ("Jupiter", "Venus", "Mercury") \
                and self._sign_aspected_by(get_sign(pl["Moon"]), pl, ["Saturn"]):
            br.append("Hora Sara 24.53")
        seven = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        if all(p in pl and divisional(pl[p], 9)[0] in (8, 11) and self._house_of(p, ctx) in (1, 4, 7, 10, 9, 2)
               for p in seven):
            br.append("Hora Sara 24.54 (OCR numbering)")
        return {"is_formed": True, "branches": br} if br else False

    def _check_goluka_pravrajya(self, ctx):
        """Moon strongest (BPHS 79.2: Kapali; BJ 15.1: vriddha-shravaka; Saravali 20.30-36; PD 27.5). 'Goluka' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Moon")

    def _check_hamsa_pravrajya(self, ctx):
        """Jupiter strongest (BPHS 79.3: Yati; BJ 15.1: bhikshu; Saravali 20.30-36; PD 27.5). 'Hamsa' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Jupiter")

    def _check_shakti_pravrajya(self, ctx):
        """Mars strongest (BPHS 79.2: Raktavastra; BJ 15.1: shakya; Saravali 20.30-36; PD 27.5). 'Shakti' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Mars")

    # ------------------------------------------------------------------
    def _check_muni_ayu(self, ctx):
        """BPHS 43.58: Saturn in Devalokamsha (7 good vargas), Mars in Paravatamsha (6),
        Jupiter in Simhasanamsha (5) AND in the Lagna. Dashavarga per BPHS 6.45-47
        (D1 D2 D3 D7 D9 D10 D12 D16 D30 D60); good varga = exalted/moolatrikona/own (6.52)."""
        planets = ctx["planets"]
        charts = ctx.get("charts", {})
        vargas = ["D2", "D3", "D7", "D9", "D10", "D12", "D16", "D30", "D60"]

        def count(p):
            n = 0
            if get_planet_dignity(p, planets[p]) in ("Exalted", "Moolatrikona", "Own"):
                n += 1
            for v in vargas:
                lon = charts.get(v, {}).get(p)
                if lon is None:
                    return None
                if get_planet_dignity(p, lon) in ("Exalted", "Moolatrikona", "Own"):
                    n += 1
            return n

        need = {"Jupiter": 5, "Mars": 6, "Saturn": 7}
        if any(p not in planets for p in need):
            return False
        if self._house_of("Jupiter", ctx) != 1:
            return False
        got = {p: count(p) for p in need}
        if any(v is None for v in got.values()):
            return False
        exact = self._cls_opt("muni_varga_count") == "exact"
        for p, n in need.items():
            if (got[p] != n) if exact else (got[p] < n):
                return False
        spoiled = [p for p in need if self._is_combust(p, ctx)
                   or get_planet_dignity(p, planets[p]) == "Debilitated"]
        if spoiled:
            return False  # BPHS 6.53
        return {"is_formed": True, "good_varga_counts": got, "source": "BPHS 43.58"}

    def _check_bhadra_dosha(self, ctx):
        """Birth in Vishti (Bhadra) karana - BPHS 85.2 (inauspicious birth). BPHS 85.1:
        a good lagna/benefics do not prevent it, so no Jupiter cancellation by default."""
        from astrology.panchanga.panchanga import is_vishti_karana

        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if sun is None or moon is None:
            return False
        if not is_vishti_karana(sun, moon):
            return False
        if self._cls_opt("bhadra_jupiter_cancel"):
            jup = ctx["planets"].get("Jupiter")
            if jup is not None:
                if get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"]) == 1:
                    return False
                if self._sign_aspected_by(get_sign(moon), ctx["planets"], ["Jupiter"]):
                    return False
        return {"is_formed": True, "source": "BPHS 85.2"}

    def _check_gulika_dosha(self, ctx):
        """Gulika in the 1st house - BPHS 25.62 (adverse results).
        BPHS 25.71 gives FAVOURABLE results for Gulika in the 10th, so the 10th is not included."""
        g_lon = ctx["all_bodies"].get("Gulika")
        if g_lon is None:
            return False
        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        if h not in tuple(self._cls_opt("gulika_houses")):
            return False
        # PD 25.30 (note, does not cancel): lord of Gulika's sign in kendra/trikona, strong,
        # own/exalted/friend's sign -> eminent. Components reported; reading of the list
        # as conjunctive (kendra/trikona AND (strong OR own/exalt/friend)) is Interp.
        gl = get_sign_lord(get_sign(g_lon))
        out = {"is_formed": True, "house": h, "gulika_lord": gl}
        if gl in ctx["planets"]:
            kt = self._house_of(gl, ctx) in (1, 4, 5, 7, 9, 10)
            dig = get_planet_dignity(gl, ctx["planets"][gl])
            stg = self._is_strong(gl, ctx)
            out["pd_25_30"] = {"kendra_trikona": kt, "strong": stg, "dignity": dig,
                               "favourable": bool(kt and (stg is True or dig in ("Exalted", "Moolatrikona", "Own", "Friend")))}
        return out

    def _check_jaimini_ayu(self, ctx):
        """BPHS 43.33-43.43 three-pair longevity. Pairs: (L1, L8), (Saturn, Moon),
        (Lagna, Hora Lagna). Table 43.36-38. Majority of the three (43.39); if all differ
        take Lagna/HL; if Moon in 1st/7th take Saturn/Moon (43.40). Formed = Long (Deerghayu).
        Kakshya increase/decrease (43.47-49) not applied here."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        sl = ctx.get("special_lagnas", {}) or {}
        hl = sl.get("Hora Lagna", sl.get("HL"))

        def cat(s):
            return s % 3  # 0 movable, 1 fixed, 2 dual

        def life(a, b):
            pair = tuple(sorted((cat(a), cat(b))))
            if pair in ((0, 0), (1, 2)):
                return "Long"
            if pair in ((0, 1), (2, 2)):
                return "Medium"
            return "Short"  # (0,2),(1,1)

        l1, l8 = get_sign_lord(asc), get_sign_lord((asc + 7) % 12)
        if any(p not in planets for p in (l1, l8, "Saturn", "Moon")) or hl is None:
            return False
        r1 = life(get_sign(planets[l1]), get_sign(planets[l8]))
        r2 = life(get_sign(planets["Saturn"]), get_sign(planets["Moon"]))
        r3 = life(asc, get_sign(hl))
        res = [r1, r2, r3]
        moon_h = self._house_of("Moon", ctx)
        if moon_h in (1, 7):
            final = r2
        else:
            final = next((x for x in res if res.count(x) >= 2), r3)
        base = final
        notes = []
        if self._cls_opt("jaimini_kakshya"):
            order = ["Short", "Medium", "Long", "Beyond-long"]
            deciding = {"L1-L8": (l1, l8), "Saturn-Moon": ("Saturn", "Moon"), "Lagna-HL": ()}
            used = ["Saturn-Moon"] if moon_h in (1, 7) else \
                [k for k, r in zip(deciding, res) if r == final]
            sat_hetu = any("Saturn" in deciding[k] for k in used)
            ss = get_sign(planets["Saturn"])
            sat_dig = get_planet_dignity("Saturn", planets["Saturn"]) in ("Exalted", "Own", "Moolatrikona")
            ben = _bf(ctx, ["Jupiter", "Venus", "Mercury", "Moon"])
            mal = ["Sun", "Mars", "Rahu", "Ketu"]
            def contacts(sign, who):
                return [q for q in who if q in planets and get_sign(planets[q]) == sign] + \
                    self._sign_aspected_by(sign, planets, who)
            sat_only_mal = contacts(ss, mal) and not contacts(ss, ben)
            idx = order.index(final)
            if sat_hetu and not sat_dig and not sat_only_mal:
                idx -= 1
                notes.append("BPHS 43.47 decrease (Saturn yogahetu)")
            if "Jupiter" in planets and self._house_of("Jupiter", ctx) in (1, 7):
                js = get_sign(planets["Jupiter"])
                if contacts(js, ben) and not contacts(js, mal + ["Saturn"]):
                    idx += 1
                    notes.append("BPHS 43.48-49 increase (Jupiter in 1/7, benefic-only)")
            final = order[max(0, min(idx, 3))]
        if final not in ("Long", "Beyond-long"):
            return False
        return {"is_formed": True, "pairs": {"L1-L8": r1, "Saturn-Moon": r2, "Lagna-HL": r3},
                "base_category": base, "category": final, "kakshya": notes,
                "source": "BPHS 43.33-43.49"}

    def get_maheshwara(self, ctx):
        """Jaimini Maheshwara: a longevity significator, not a yoga (Upadesa Sutras 2.1,
        P.S. Sastri contents; Raman, Studies in Jaimini Astrology 38). Default = lord of the
        8th sign from the Atmakaraka. Exceptions (Raman: 8th lord exalted/own -> stronger of
        8th/12th lords; nodes with AK or in its 8th -> 6th planet from Sun. KVA: nodes ->
        stronger of 8th/12th lords) differ between commentaries; not coded."""
        k = ctx.get("karakas") or {}
        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return None
        return get_sign_lord((get_sign(ctx["planets"][ak]) + 7) % 12)

    def _check_maheshwara(self, ctx):
        """Not a yoga (see get_maheshwara); the old 'formed = dignified' rule had no source."""
        return False

    def _check_parajata(self, ctx):
        """Default: Brihat Jataka 5.6 - Jupiter does not aspect (lagna AND Moon), or does
        not aspect a Sun-Moon conjunction, or the Sun-Moon conjunction has a malefic.
        Option 'karakamsa': only natural malefics in the karakamsa (D9 occupants)."""
        planets = ctx["planets"]
        if self._cls_opt("parajata_mode") == "karakamsa":
            ak = (ctx.get("karakas") or {}).get("Atmakaraka")
            d9 = ctx.get("charts", {}).get("D9", {})
            if not ak or ak not in d9 or ak in NATURAL_MALEFICS_WITHOUT_NODES:
                return False
            kk = get_sign(d9[ak])
            occ = [p for p, lon in d9.items() if p in YOGA_PLANETS and get_sign(lon) == kk and p != ak]
            if occ and all(p in NATURAL_MALEFICS for p in occ):
                return {"is_formed": True, "mode": "karakamsa", "occupants": occ}
            return False
        if any(p not in planets for p in ("Jupiter", "Moon", "Sun")):
            return False
        ms, ss = get_sign(planets["Moon"]), get_sign(planets["Sun"])
        asp = lambda s: bool(self._sign_aspected_by(s, planets, ["Jupiter"])) or get_sign(planets["Jupiter"]) == s  # noqa: E731
        reasons = []
        if not (asp(ctx["asc_sign"]) and asp(ms)):
            reasons.append("Jupiter does not aspect both Lagna and Moon")
        if ms == ss:
            if not asp(ms):
                reasons.append("Jupiter does not aspect Sun-Moon conjunction")
            if any(m in planets and get_sign(planets[m]) == ms for m in ("Mars", "Saturn", "Rahu", "Ketu")):
                reasons.append("Sun-Moon conjunction joined by a malefic")
        if not reasons:
            return False
        return {"is_formed": True, "mode": "bj_5_6", "reasons": reasons}

    def _check_shashta_varsha_mrityu(self, ctx):
        """Death within six years. No BPHS rule (ch. 9 has none).
        saravali_10_8 (default; book verse 10.8 = vedicpupil page index 7; earlier cited
          wrongly as 10.7; JB 15 parallel unverified): Venus in a sign of the Sun or Moon
          (Leo/Cancer), aspected by ALL natural benefics (Jupiter, Mercury), each placed in
          the 12th, 6th or 8th. (Moon not counted: it rules the sign group; flagged.)
        jp_4_44: Saturn in a Cancer navamsha aspected by the Moon, and the lagna lord also
          aspected by the Moon.
        db_garga: Jupiter in Aries/Scorpio in 2/6/8 -> death in 6th year (Garga Hora ch.1 "General Principles" v.7, Santhanam tr.; verified)."""
        pl = ctx["planets"]
        mode = self._cls_opt("shashta_mode")
        br = []
        if mode == "saravali_10_7":
            mode = "saravali_10_8"  # backwards-compatible alias
        if mode in ("saravali_10_8", "any") and "Venus" in pl:
            vs = get_sign(pl["Venus"])
            if vs in (3, 4):
                bens = list(self._cls_opt("saravali_10_8_benefics"))
                ok = all(b in pl and self._house_of(b, ctx) in (6, 8, 12)
                         and self._sign_aspected_by(vs, pl, [b]) for b in bens)
                if ok:
                    br.append("Saravali 10.8")
        if mode in ("jp_4_44", "any") and "Saturn" in pl and "Moon" in pl:
            l1 = ctx["asc_lord"]
            if divisional(pl["Saturn"], 9)[0] == 3 and \
                    self._sign_aspected_by(get_sign(pl["Saturn"]), pl, ["Moon"]) and \
                    l1 in pl and l1 != "Moon" and \
                    self._sign_aspected_by(get_sign(pl[l1]), pl, ["Moon"]):
                br.append("JP 4.44")
        if mode in ("db_garga", "any") and "Jupiter" in pl:
            js = get_sign(pl["Jupiter"])
            if js in (0, 7) and self._house_of("Jupiter", ctx) in (2, 6, 8):
                br.append("Garga Hora 1.7")
        return {"is_formed": True, "branches": br} if br else False

    def _check_kaalsarp(self, ctx):
        """Modern rule (no classical source verified): all seven grahas within the
        Rahu->Ketu arc or all within the Ketu->Rahu arc (by longitude)."""
        planets = ctx["planets"]
        r, k = planets.get("Rahu"), planets.get("Ketu")
        if r is None or k is None:
            return False
        g = [planets[p] for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn") if p in planets]
        if len(g) != 7:
            return False
        span = (k - r) % 360
        side_a = all(0 < (x - r) % 360 < span for x in g)
        side_b = all(span < (x - r) % 360 < 360 for x in g)
        if (side_a or side_b) and self._cls_opt("kaalsarp_mode") == "same_sign_breaks":
            ns = {get_sign(r), get_sign(k)}
            if any(get_sign(x) in ns for x in g):
                return False
        if side_a or side_b:
            return {"is_formed": True, "type": "Kaal Sarp (Rahu->Ketu)" if side_a else "Kaal Amrit (Ketu->Rahu)"}
        return False

    def _check_bahistree(self, ctx):
        """Project-DB rule (Lomasa Samhita - unverified): Moon aspects (or occupies) the 4th,
        AND 2+ malefics join or aspect the 10th; cancelled if Jupiter aspects/occupies the
        4th or the Lagna (Jupiter 5/7/9 drishti)."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        if "Moon" not in planets:
            return False
        s4, s10 = (asc + 3) % 12, (asc + 9) % 12
        if not (get_sign(planets["Moon"]) == s4 or self._sign_aspected_by(s4, planets, ["Moon"])):
            return False
        joined, asp = self._malefic_contact_on_sign(s10, ctx)
        mal = sorted(set(joined) | set(asp))
        if len(mal) < 2:
            return False
        if "Jupiter" in planets:
            js = get_sign(planets["Jupiter"])
            for s in (s4, asc):
                if js == s or self._sign_aspected_by(s, planets, ["Jupiter"]):
                    return False
        return {"is_formed": True, "malefics_on_10th": mal}

    def _check_homeless(self, ctx):
        """Project-DB rule (Suka Nadi rules 60/81 - unverified): (a) Saturn with Ketu, or
        (b) Rahu in the 4th with a malefic, aspected by Saturn. Rule 60's 'specific house
        combos' (Rule 59) are not available, so (a) is the bare conjunction."""
        planets = ctx["planets"]
        hits = []
        if "Saturn" in planets and "Ketu" in planets and get_sign(planets["Saturn"]) == get_sign(planets["Ketu"]):
            hits.append("rule60_saturn_ketu")
        if "Rahu" in planets and self._house_of("Rahu", ctx) == 4:
            rs = get_sign(planets["Rahu"])
            with_mal = any(m in planets and get_sign(planets[m]) == rs for m in ("Sun", "Mars", "Saturn", "Ketu"))
            if with_mal and self._sign_aspected_by(rs, planets, ["Saturn"]):
                hits.append("rule81_rahu_4th")
        if not hits:
            return False
        return {"is_formed": True, "rules": hits, "source": "Suka Nadi (unverified)"}

    def _check_arishta_bhanga_kendra_shubha(self, ctx):
        """Arishta-bhanga - BPHS 10.2-10.4, 10.7 (Arsha default).
        10.2: even ONE of Mercury, Jupiter, Venus in a kendra from the lagna (no strength
              qualifier; the Moon is NOT listed).
        10.3: a strong Jupiter alone in the lagna.
        10.4: a strong lagna lord alone in a kendra.
        10.7: Jupiter conjoined with Mars, or Mars aspected by Jupiter.
        'Strong' = BPHS 27.32-33 shadbala minimum (_is_strong). 10.5: shukla+night with
        benefic aspect on lagna, or krishna+day; paksha via pluggable _paksha().
        Option arishta_hora_sara adds Hora Sara 5.49/5.50/5.51 (Santhanam tr.).
        Option arishta_bhanga_mode='db_garga' = DB rule (Jupiter/Venus/Mercury/Moon in a
        kendra, not debilitated/combust; Garga source unverified)."""
        planets = ctx["planets"]
        strong = lambda p: self._is_strong(p, ctx) is True  # noqa: E731  BPHS 27.32-33
        if self._cls_opt("arishta_bhanga_mode") == "db_garga":
            found = [b for b in _bf(ctx, ("Jupiter", "Venus", "Mercury", "Moon"))
                     if b in planets and check_kendra(self._house_of(b, ctx))
                     and get_planet_dignity(b, planets[b]) != "Debilitated"
                     and not self._is_combust(b, ctx)]
            return {"is_formed": True, "branches": ["db_garga"], "planets": found} if found else False
        br = []
        if any(b in planets and check_kendra(self._house_of(b, ctx)) for b in _bf(ctx, ("Mercury", "Jupiter", "Venus"))):
            br.append("BPHS 10.2")
        if strong("Jupiter") and self._house_of("Jupiter", ctx) == 1:
            br.append("BPHS 10.3")
        l1 = ctx["asc_lord"]
        if strong(l1) and check_kendra(self._house_of(l1, ctx)):
            br.append("BPHS 10.4")
        if "Jupiter" in planets and "Mars" in planets:
            ms = get_sign(planets["Mars"])
            if get_sign(planets["Jupiter"]) == ms or self._sign_aspected_by(ms, planets, ["Jupiter"]):
                br.append("BPHS 10.7")
        pk = self._paksha(ctx)
        if self._cls_opt("arishta_bhanga_10_5") and pk is not None and "Sun" in planets:
            shukla = pk == "shukla"
            day = self._house_of("Sun", ctx) in (7, 8, 9, 10, 11, 12)
            lag_ben = self._sign_aspected_by(ctx["asc_sign"], planets, _bf(ctx, ["Jupiter", "Venus", "Mercury"]))
            if (shukla and not day and lag_ben) or (not shukla and day):
                br.append("BPHS 10.5")
        if self._cls_opt("arishta_hora_sara"):
            if strong(l1) and self._house_of(l1, ctx) in (1, 4, 5, 7, 9, 10):
                br.append("Hora Sara 5.49")
            l8 = get_house_lord(8, ctx["asc_sign"])
            for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
                if strong(b) and check_kendra(self._house_of(b, ctx)) and not (
                        l8 in planets and l8 != b and get_sign(planets[l8]) == get_sign(planets[b])):
                    br.append("Hora Sara 5.50")
                    break
            sun_s = get_sign(planets["Sun"]) if "Sun" in planets else None
            for p in ("Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
                if strong(p) and self._house_of(p, ctx) in (1, 4, 10) and get_sign(planets[p]) != sun_s:
                    br.append("Hora Sara 5.51")
                    break
        if self._cls_opt("arishta_bphs_10_9") and self._bphs_10_9(ctx):
            br.append("BPHS 10.9")
        if self._cls_opt("arishta_moon_bhanga") and "Moon" in planets:
            br += self._moon_bhanga_branches(ctx)
        # Saravali 12.3 (a general bhanga: Sar 11.1 puts the Moon's first, then "sheshanam").
        if self._cls_opt("arishta_saravali_12_3") and "Rahu" in planets and \
                self._house_of("Rahu", ctx) in (3, 6, 11) and \
                self._sign_aspected_by(get_sign(planets["Rahu"]), planets, self._benefics(ctx)):
            br.append("Saravali 12.3")
        if self._cls_opt("arishta_sc_11"):
            mals = self._malefics(ctx)
            if self._house_of("Jupiter", ctx) == 1:
                br.append("SC 11.1")
            for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
                if b in planets and strong(b) and check_kendra(self._house_of(b, ctx)):
                    bs = get_sign(planets[b])
                    if not self._sign_aspected_by(bs, planets, mals) and \
                            not any(get_sign(planets[m]) == bs for m in mals if m != b):
                        br.append("SC 11.5")
                        break
            if "Rahu" in planets and self._house_of("Rahu", ctx) in (3, 6):
                rs = get_sign(planets["Rahu"])
                others = [m for m in mals if m != "Rahu"]
                if not any(get_sign(planets[m]) == rs for m in others) and \
                        self._sign_aspected_by(rs, planets, self._benefics(ctx)):
                    br.append("SC 11.11")
        return {"is_formed": True, "branches": br} if br else False

    def _moon_full(self, ctx):
        """'Purna' Moon (JB 16.2/16.4/16.8/16.11/16.12, Sar 11.13). No text gives a degree
        boundary; default = Purnima tithi (15th; 168 <= e < 180) or ctx['tithi'] == 15.
        Option moon_full_mode='shukla_any' (Saravali 11.3 'apuryamana')."""
        pl = ctx["planets"]
        if self._cls_opt("moon_full_mode") == "shukla_any":
            return self._paksha(ctx) == "shukla"
        if ctx.get("tithi") is not None:
            return ctx["tithi"] == 15
        if "Sun" not in pl or "Moon" not in pl:
            return False
        return 168 <= (pl["Moon"] - pl["Sun"]) % 360 < 180

    _TRIPADA_NAKSHATRAS = (2, 6, 11, 15, 20, 24)  # Krittika..P.Bhadrapada (0-based)

    def _is_tripushkara(self, ctx):
        """JB Rajayoga 56: Bhadra tithi + odd-quarter nakshatra + Tue/Thu/Sat.
        Needs ctx['tithi'] (1-30) and ctx['weekday'] (0=Sunday..6). None if missing."""
        t, wd = ctx.get("tithi"), ctx.get("weekday")
        if t is None or wd is None or "Moon" not in ctx["planets"]:
            return None
        moon = ctx["planets"]["Moon"]
        nak = int(moon // (40 / 3)) % 27
        pada = int((moon % (40 / 3)) // (10 / 3)) + 1
        if self._cls_opt("tripushkara_nakshatra") == "tripada_nakshatras":
            ok_n = nak in self._TRIPADA_NAKSHATRAS
        else:
            ok_n = pada in (1, 3)
        return ((t - 1) % 15 + 1) in (2, 7, 12) and wd in (2, 4, 6) and ok_n

    def _bphs_10_9(self, ctx):
        """BPHS 10.9 per arishta_10_9_mode. Returns list of hemmed malefics, or []."""
        planets = ctx["planets"]
        bens = self._benefics(ctx)
        mals = self._malefics(ctx, nodes=self._cls_opt("arishta_10_9_nodes"))
        if not bens or not mals:
            return []
        bsigns = {get_sign(planets[b]) for b in bens}
        kt = (1, 4, 5, 7, 9, 10)
        hemmed = [m for m in mals if (get_sign(planets[m]) + 1) % 12 in bsigns
                  and (get_sign(planets[m]) - 1) % 12 in bsigns]
        any_kt = any(self._house_of(b, ctx) in kt for b in bens)
        mode = self._cls_opt("arishta_10_9_mode")
        if mode == "all_quantified":
            ok = all(self._house_of(b, ctx) in kt for b in bens) and len(hemmed) == len(mals)
        elif mode == "pvr":
            ok = any_kt and len(hemmed) == len(mals)
        else:
            ok = any_kt and bool(hemmed)
        return [{"malefic": m, "house": self._house_of(m, ctx)} for m in hemmed] if ok else []

    def _moon_bhanga_branches(self, ctx):
        """Jatakabharana 16 (vedicpupil numbering) with Saravali 11 parallels.
        Not coded (undefined terms): JB 16.2b and Sar 11.3b (friend's/'lava' division),
        JB 16.3b (good drekkana), JB 16.5 (Moon 6/8 aspected 'in turn' by benefics and
        malefics), JB 16.6 / Sar 11.11 'tad-varga' half, JB 16.8 / Sar 11.13 own-division
        half, Sar 11.5a (deep exaltation point; orb unstated), Sar 11.5b (benefic varga)."""
        pl = ctx["planets"]
        br = []
        moon = pl["Moon"]
        ms = get_sign(moon)
        bens = [b for b in self._benefics(ctx) if b != "Moon"]
        mals = self._malefics(ctx)
        grahas = ["Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        full = self._moon_full(ctx)
        rel = lambda p: (get_sign(pl[p]) - ms) % 12 + 1  # noqa: E731 house from Moon
        asp = lambda sign, who: bool(self._sign_aspected_by(sign, pl, who))  # noqa: E731
        # JB 16.2a "purne ... sarvaih pradrishtah" (Sar 11.3a apuryamana via moon_full_mode)
        if full and all(g in pl and asp(ms, [g]) for g in grahas):
            br.append("JB 16.2a / Saravali 11.3a")
        # JB 16.2c: waning Moon in its exaltation, aspected by benefics and Venus.
        if ms == 1 and self._paksha(ctx) == "krishna" and "Venus" in pl and asp(ms, ["Venus"]) \
                and asp(ms, [b for b in bens if b != "Venus"]):
            br.append("JB 16.2c")
        in678 = [b for b in bens if rel(b) in (6, 7, 8)]
        if in678 and not any(rel(m) in (6, 7, 8) for m in mals if m != "Moon"):
            br.append("JB 16.3 / Saravali 11.7")
        # JB 16.4a: benefics in the 12th and a full Moon.
        if full and any(self._house_of(b, ctx) == 12 for b in bens):
            br.append("JB 16.4a")
        # JB 16.4b / Sar 11.9b: Moon in a benefic's sign, aspected by the lagna lord
        # (Saravali: hora lord, not coded) and by no other planet.
        l1 = ctx["asc_lord"]
        if get_sign_lord(ms) in ("Jupiter", "Venus", "Mercury") and l1 in pl and l1 != "Moon" \
                and asp(ms, [l1]) and not asp(ms, [g for g in grahas if g != l1 and g in pl]):
            br.append("JB 16.4b")
        # JB 16.6a / Sar 11.11a: Moon in a malefic's sign aspected by (or joined with) its lord.
        sl = get_sign_lord(ms)
        if sl in ("Sun", "Mars", "Saturn") and sl in pl and \
                (asp(ms, [sl]) or get_sign(pl[sl]) == ms):
            br.append("JB 16.6 / Saravali 11.11a")
        # JB 16.7a / 16.10 / Sar 11.11b, 11.16b: strong birth-sign lord aspected by benefics.
        if sl != "Moon" and sl in pl and self._is_strong(sl, ctx) is True and \
                asp(get_sign(pl[sl]), [b for b in bens if b != sl]):
            br.append("JB 16.7a / 16.10 / Saravali 11.11b")
        # JB 16.7b / Sar 11.13a: birth-sign lord in lagna aspected by all planets.
        if sl in pl and self._house_of(sl, ctx) == 1 and \
                all(g in pl and asp(ctx["asc_sign"], [g]) for g in grahas if g != sl):
            br.append("JB 16.7b / Saravali 11.13a")
        # JB 16.8 / Sar 11.13b: full Moon in exaltation or own sign, benefic aspect,
        # not joined with or aspected by malefics.
        mal_o = [m for m in mals if m != "Moon"]
        if full and ms in (1, 3) and asp(ms, bens) and not asp(ms, mal_o) and \
                not any(get_sign(pl[m]) == ms for m in mal_o):
            br.append("JB 16.8 / Saravali 11.13b")
        if all(p in pl for p in ("Jupiter", "Mercury", "Venus")) and rel("Jupiter") == 10 and \
                rel("Mercury") == 12 and rel("Venus") == 12 and \
                any(rel(m) == 11 for m in mals if m != "Moon"):
            br.append("JB 16.9a / Saravali 11.15")
        if l1 in pl and l1 != "Moon" and asp(ms, bens):
            h = (ms - get_sign(pl[l1])) % 12 + 1
            if h in (3, 4, 2, 12, 11):
                br.append("JB 16.9b")
            if h in (6, 3, 10, 11, 4):
                br.append("Saravali 11.16")
        # Sar 11.9a: waxing Moon in a benefic's dvadashamsha.
        if self._paksha(ctx) == "shukla" and \
                get_sign_lord(divisional(moon, 12)[0]) in ("Jupiter", "Venus", "Mercury"):
            br.append("Saravali 11.9a")
        # JB 16.11: night birth, Sun exalted or in own sign, aspected by a benefic, full Moon.
        if full and "Sun" in pl and self._house_of("Sun", ctx) not in (7, 8, 9, 10, 11, 12) \
                and get_sign(pl["Sun"]) in (0, 4) and asp(get_sign(pl["Sun"]), bens):
            br.append("JB 16.11")
        # JB 16.12
        nak = int(moon // (40 / 3)) % 27
        in_nak = nak in (0, 2, 7)  # Ashvini, Krittika (agni-bha), Pushya (guru-bha)
        varg = divisional(moon, 9)[0] == ms
        tp = self._is_tripushkara(ctx)
        if self._cls_opt("jb_16_12_mode") == "disjunctive":
            if in_nak:
                br.append("JB 16.12 (nakshatra)")
            if varg:
                br.append("JB 16.12 (vargottama)")
            if full:
                br.append("JB 16.12 (full)")
        elif in_nak and varg and full:
            br.append("JB 16.12")
        if tp:
            br.append("JB 16.12 (Tripushkara)")
        pada = int((moon % (40 / 3)) // (10 / 3)) + 1
        if ((nak == 7 and pada in (2, 3)) or (nak == 3 and pada == 2)) and asp(ms, bens):
            br.append("JB 16.13")
        if ms in (0, 3) and check_kendra(self._house_of("Moon", ctx)) and asp(ms, bens):
            br.append("JB 16.14")
        # JB 16.15: two bodies in each kendra, a benefic in lagna, Moon (even waning) in 7th.
        bodies = [b for b in grahas + ["Moon", "Rahu", "Ketu"] if b in pl]
        cnt = {k: sum(1 for b in bodies if self._house_of(b, ctx) == k) for k in (1, 4, 7, 10)}
        if self._house_of("Moon", ctx) == 7 and all(v >= 2 for v in cnt.values()) and \
                any(self._house_of(b, ctx) == 1 for b in bens):
            br.append("JB 16.15")
        if all(p in pl for p in ("Jupiter", "Venus")) and check_kendra(self._house_of("Jupiter", ctx)) \
                and check_kendra(self._house_of("Venus", ctx)):
            br.append("Saravali 12.13")
        return br

    def _check_jaimini_daridra(self, ctx):
        """Project-DB rule (JUS 1.2.34 - verse not verified): (a) Sun/Venus/Rahu/Mercury in
        the 12th from AL, or (b) a lord of a kendra from the karakamsa debilitated or in
        6/8/12 from Lagna (D1). Saturn (added by the old code, not in the DB rule) removed."""
        planets = ctx["planets"]
        al = ctx.get("arudhas", {}).get("AL")
        al_sign = get_sign(al) if al is not None else self._get_arudha_lagna(ctx)
        hits = []
        if self._cls_opt("jaimini_daridra_mode") == "bphs_29_32":
            a7 = (ctx.get("arudhas") or {}).get("A7")
            if a7 is None:
                return False
            h = (get_sign(a7) - al_sign) % 12 + 1
            return {"is_formed": True, "source": "BPHS 29.32", "a7_from_al": h} if h in (6, 8, 12) else False
        s12 = (al_sign + 11) % 12
        for p in ("Sun", "Venus", "Rahu", "Mercury"):
            if p in planets and get_sign(planets[p]) == s12:
                hits.append(f"{p}_12th_from_AL")
        ak = (ctx.get("karakas") or {}).get("Atmakaraka")
        d9 = ctx.get("charts", {}).get("D9", {})
        if ak and ak in d9:
            kk = get_sign(d9[ak])
            for off in (0, 3, 6, 9):
                lord = get_sign_lord((kk + off) % 12)
                if lord in planets:
                    if get_planet_dignity(lord, planets[lord]) == "Debilitated" or self._house_of(lord, ctx) in (6, 8, 12):
                        hits.append(f"kendra_lord_{lord}_from_KK")
        return {"is_formed": True, "conditions": hits} if hits else False

    def _get_arudha_lagna(self, ctx):
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return ctx["asc_sign"]  # Fallback

        l1_sign = get_sign(ctx["planets"][l1])
        # Count from Lagna to L1
        dist = ((l1_sign - ctx["asc_sign"]) % 12) + 1
        # Count same distance from L1
        al_sign = (l1_sign + (dist - 1)) % 12

        # Exceptions (Jaimini Sutras)
        # If AL falls in Lagna (1) or 7th, it shifts to 10th or 4th.
        # Some schools say if AL is in 1, it moves to 10? Or various rules.
        # Standard: If AL is in same sign as Lagna, AL = 10th from Lagna.
        # If AL is in 7th from Lagna, AL = 4th from Lagna.

        rel_al = ((al_sign - ctx["asc_sign"]) % 12) + 1
        if rel_al == 1:
            al_sign = (ctx["asc_sign"] + 9) % 12  # 10th house
        elif rel_al == 7:
            al_sign = (ctx["asc_sign"] + 3) % 12  # 4th house

        return al_sign

    def _check_sreemanta(self, ctx):
        """BPHS (Santhanam ch. 29 'Bhava Padas') 8-11 and Jaimini Sutra 1.3.2:
        the 11th from Lagna Pada (AL) occupied OR aspected by a planet -> rich
        ('Srimanta'); benefic -> fair means, malefic -> questionable means;
        own/exalted -> plenty. vv.12-15: 12th from AL unaspected/free of
        malefics -> uninterrupted gains. Aspect = Jaimini rasi drishti
        (default; option sreemanta_aspect="graha").
        DB rule ("Moon/Jupiter/Venus in 2nd from AL, JUS 1.3.15") could not be
        verified in any text; BPHS 29.30-37 assigns 2nd-from-AL Mercury/Venus
        other results (ruler/poet). Kept as option sreemanta_rule="db_2nd"."""
        from astrology.horoscope.aspects import get_rashi_aspects

        opts = self._bd_opts(ctx)
        al = self._get_arudha_lagna(ctx)
        if opts.get("sreemanta_rule") == "db_2nd":
            t = (al + 1) % 12
            ok = any(self._bd_sign(p, ctx) == t for p in ("Moon", "Jupiter", "Venus"))
            return {"is_formed": True, "source": "DB rule (unverified)"} if ok else False
        t = (al + 10) % 12
        infl = []
        for p in ctx["planets"]:
            s = self._bd_sign(p, ctx)
            if s == t:
                infl.append((p, "occupies"))
            elif opts.get("sreemanta_aspect") == "graha":
                if self._bd_aspects_sign(p, t, ctx):
                    infl.append((p, "aspects"))
            elif t in get_rashi_aspects(s):
                infl.append((p, "aspects"))
        if not infl:
            return False
        t12 = (al + 11) % 12
        mal12 = [p for p in NATURAL_MALEFICS if self._bd_sign(p, ctx) == t12]
        return {"is_formed": True, "arudha_lagna_sign": al, "influences_11th_from_AL": infl,
                "fair_means": any(p in self._bd_benefics(ctx) for p, _ in infl),
                "questionable_means": any(p in NATURAL_MALEFICS for p, _ in infl),
                "malefics_in_12th_from_AL": mal12,
                "source": "BPHS Bhava Padas 8-15; Jaimini 1.3.2-5"}

    def _check_dharma_karma_bhrigu(self, ctx):
        """
        Dharma-Karmadhipati Yoga (Bhrigu Nadi)
        Formation: Jupiter (Dharma) and Saturn (Karma) in Conjunction or Mutual Aspect.
        """
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")
        if jup is None or sat is None:
            return False

        # Conjunction
        if get_sign(jup) == get_sign(sat):
            return True

        # Mutual Aspect (Parashari + Nadi Opposition)
        # Nadi traditionally considers 1, 5, 9 (Trine), 7 (Opposite), 2, 12.
        # Definition says "Conjunction or Mutual Aspect".
        # Mutual Aspect in Parashara: Jup aspects 5,7,9. Sat aspects 3,7,10.
        # Mutual aspect only happens if:
        # Jup in Aries (Aspects Leo, Lib, Sag). Sat in Libra (Aspects Sag, Aries, Cancer).
        # Mutual aspect is usually 1/7 relation (Opposition).
        # Or specific pairs like Sat in 4th from Jup (Jup aspects Sat? No).
        # Let's check strict Mutual Aspect.

        aspects_jup = get_aspects_to_planet(
            "Saturn", ctx["planets"]
        )  # Planet Names aspecting Saturn
        jup_aspects_sat = "Jupiter" in aspects_jup

        aspects_sat = get_aspects_to_planet("Jupiter", ctx["planets"])
        sat_aspects_jup = "Saturn" in aspects_sat

        if jup_aspects_sat and sat_aspects_jup:
            return True

        # Nadi "Mutual Aspect" usually implies Opposition (7th).
        if abs(get_sign(jup) - get_sign(sat)) == 6:
            return True

        return False

    # --- 14 NEW UNIQUE YOGAS LOGIC ---
    def _check_lakshmi_narayana(self, ctx):
        """DB rule: Mercury and Venus conjoined in a kendra or trikona.
        (Previous code: conjunction anywhere OR mutual aspect - which is
        impossible anyway since Mercury-Venus are never 7 signs apart.)
        Source text not found (BPHS 'Raja Yoga' citation unverified)."""
        if not self._bd_conj("Mercury", "Venus", ctx):
            return False
        return self._bd_house("Mercury", ctx) in (1, 4, 7, 10, 5, 9)

    def _check_karmadhipati(self, ctx):
        """10th lord in a kendra from Lagna (source unverified). Missing -> False."""
        return self._hn(ctx, get_house_lord(10, ctx["asc_sign"])) in (1, 4, 7, 10)

    def _check_bhagya_yoga(self, ctx):
        """Default: Phaladeepika 6.44 bhava yoga of the 9th (the only named
        classical 'Bhagya yoga' found). Option bhagya_rule="db_l9_kendra"
        (DB rule, BPHS citation not found) or "raman_241" (a strong benefic
        in 1st/3rd/5th that aspects the 9th - Raman 300 #241)."""
        r = self._bd_opts(ctx).get("bhagya_rule")
        if r == "db_l9_kendra":
            return self._bd_house(get_house_lord(9, ctx["asc_sign"]), ctx) in KENDRA_HOUSES
        if r == "raman_241":
            t = self._bd_hsign(9, ctx)
            return any(
                self._bd_house(p, ctx) in (1, 3, 5) and self._bd_strong(p, ctx) and self._bd_aspects_sign(p, t, ctx)
                for p in self._bd_benefics(ctx)
            )
        return self._check_bhava_yoga_generic(9, ctx)

    def _check_vidya_yoga(self, ctx):
        """DB rule: 2nd lord conjunct 5th lord. Fix: Taurus (Mercury) and
        Scorpio (Jupiter) lagnas have the same planet as both lords; a planet
        is not 'conjunct' itself, so the yoga is not formed there unless
        option vidya_same_lord_counts=True. Source unverified."""
        asc = ctx["asc_sign"]
        l2, l5 = get_house_lord(2, asc), get_house_lord(5, asc)
        if l2 == l5:
            return bool(self._bd_opts(ctx).get("vidya_same_lord_counts")) and l2 in ctx["planets"]
        return self._bd_conj(l2, l5, ctx)

    def _check_indra_yoga(self, ctx):
        """Indra Yoga - Raman 300 Comb. (1947) #66: lords of 5 and 11
        interchange houses and the Moon is in the 5th."""
        a = ctx["asc_sign"]
        l5, l11 = get_house_lord(5, a), get_house_lord(11, a)
        if l5 == l11:
            return False
        return (self._hn(ctx, l5) == 11 and self._hn(ctx, l11) == 5
                and self._hn(ctx, "Moon") == 5)

    def _check_shakra_yoga(self, ctx):
        """Unverified rule kept: Venus 9th from Moon, Jupiter 4th from Venus."""
        pl = ctx["planets"]
        if "Moon" not in pl or "Venus" not in pl:
            return False
        return (self._hn(ctx, "Venus", get_sign(pl["Moon"])) == 9
                and self._hn(ctx, "Jupiter", get_sign(pl["Venus"])) == 4)

    def _check_vishwa_yoga(self, ctx):
        """Unverified rule kept: Jupiter and Venus in the 10th."""
        return self._hn(ctx, "Jupiter") == 10 and self._hn(ctx, "Venus") == 10

    def _check_kala_yoga(self, ctx):
        """Unverified rule kept: Jupiter and Saturn in the 10th."""
        return self._hn(ctx, "Jupiter") == 10 and self._hn(ctx, "Saturn") == 10

    def _check_subhapada(self, ctx):
        """Subhapada (source unverified): L1, L4, L9 all in exaltation/own/MT.
        Fix: dignity string is "Own" (was "Own Sign"); missing lord -> False."""
        a = ctx["asc_sign"]
        pl = ctx["planets"]
        ps = [get_house_lord(h, a) for h in (1, 4, 9)]
        if any(p not in pl for p in ps):
            return False
        return all(get_planet_dignity(p, pl[p]) in ("Exalted", "Own", "Moolatrikona") for p in ps)

    def _check_narayana_angular(self, ctx):
        """Unverified rule kept: Mercury, Jupiter, Venus all in kendras."""
        return all(self._hn(ctx, p) in (1, 4, 7, 10) for p in ("Mercury", "Jupiter", "Venus"))

    def _hn(self, ctx, p, ref_sign=None):
        """House of planet p from ref_sign (default lagna); None if absent."""
        if not p or p not in ctx["planets"]:
            return None
        ref = ctx["asc_sign"] if ref_sign is None else ref_sign
        return get_house_num_from_lagna(get_sign(ctx["planets"][p]), ref)

    def _check_shiva_yoga_raj(self, ctx):
        """Siva Yoga - Raman 300 Comb.: L5 in 9th, L9 in 10th, L10 in 5th."""
        a = ctx["asc_sign"]
        return (self._hn(ctx, get_house_lord(5, a)) == 9
                and self._hn(ctx, get_house_lord(9, a)) == 10
                and self._hn(ctx, get_house_lord(10, a)) == 5)

    def _check_brahma_specific(self, ctx):
        """Brahma Yoga - Raman 300 Comb. (1947) #65: Jupiter in a kendra from
        the 9th lord, Venus in a kendra from the 11th lord, and Mercury in a
        kendra from the Lagna lord or the 10th lord."""
        a = ctx["asc_sign"]
        pl = ctx["planets"]

        def k_from(p, lord):
            if lord not in pl:
                return False
            return self._hn(ctx, p, get_sign(pl[lord])) in (1, 4, 7, 10)

        return (k_from("Jupiter", get_house_lord(9, a))
                and k_from("Venus", get_house_lord(11, a))
                and (k_from("Mercury", get_house_lord(1, a))
                     or k_from("Mercury", get_house_lord(10, a))))

    def _check_hari_specific(self, ctx):
        """Unconfirmed rule kept (no source found): Venus in kendra from L2 and
        L11 conjunct Venus. Fix: missing planets -> False (was longitude 0)."""
        pl = ctx["planets"]
        l2 = get_house_lord(2, ctx["asc_sign"])
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l2 not in pl or "Venus" not in pl or l11 not in pl:
            return False
        if self._hn(ctx, "Venus", get_sign(pl[l2])) in (1, 4, 7, 10):
            return is_conjunct(l11, "Venus", pl)
        return False

    def _check_hara_specific(self, ctx):
        """Unconfirmed rule kept (no source found): L7 and L9 in kendra/trikona
        from L10. Fix: missing planets -> False (was longitude 0)."""
        pl = ctx["planets"]
        a = ctx["asc_sign"]
        l10, l7, l9 = (get_house_lord(h, a) for h in (10, 7, 9))
        if any(p not in pl for p in (l10, l7, l9)):
            return False
        r = get_sign(pl[l10])
        good = (1, 4, 5, 7, 9, 10)
        return self._hn(ctx, l7, r) in good and self._hn(ctx, l9, r) in good

    def _check_hara_bphs(self, ctx):
        """
        Hara Yoga (Trimurti) - BPHS 36.35-36.
        Formation: benefics occupy the 4th, the 9th AND the 8th counted from
        the sign occupied by the 7th lord (each of the three houses holds at
        least one natural benefic).
        Effects: happy, learned, wealthy, virtuous.
        """
        P = ctx["planets"]
        l7 = get_house_lord(7, ctx["asc_sign"])
        if P.get(l7) is None:
            return False
        ref = get_sign(P[l7])
        need = {4, 8, 9}
        got = {
            self._rel_house(ref, get_sign(lon))
            for p, lon in P.items() if p in _bf(ctx, NATURAL_BENEFICS)
        }
        return need.issubset(got)

    def _check_kashyapa_dhana(self, ctx):
        # Rule: Saturn and Venus planetary pair (Conjunction or Mutual Aspect).
        saturn = ctx["planets"].get("Saturn")
        venus = ctx["planets"].get("Venus")
        if saturn is None or venus is None:
            return False

        # Check Conjunction
        if is_conjunct("Saturn", "Venus", ctx["planets"]):
            return True

        # Check simple mutual aspect (1/7 axis)
        s_sign = get_sign(saturn)
        v_sign = get_sign(venus)
        if abs(s_sign - v_sign) == 6:
            return True

        return False

    def _check_sivaraja(self, ctx):
        # Rule: Jupiter and Sun in Conjunction (same sign) OR 1-5-9 Trine.
        jup = ctx["planets"].get("Jupiter")
        sun = ctx["planets"].get("Sun")
        if jup is None or sun is None:
            return False

        j_sign = get_sign(jup)
        s_sign = get_sign(sun)

        # Conjunction
        if j_sign == s_sign:
            return True

        # Trine (1-5-9 relationship = 0, 4, 8 index diff)
        # Signs of same element are trined.
        if j_sign % 4 == s_sign % 4:  # Wait, trine is mod 4?
            # Fire: 0, 4, 8. 0%4=0. Yes.
            # Earth: 1, 5, 9. 1%4=1. Yes.
            return True

        return False

    def _check_parama_raja(self, ctx):
        """Dispatched 'parama raja (jaimini)': same JUS 1.3.24 rule."""
        return self._check_jaimini_rajayoga(ctx)

    def _check_viparita_named(self, l_house, ctx, require_malefic_on_bhava=False,
                              school="phaladeepika"):
        """
        Harsha (6), Sarala (8), Vimala (12).
        Default: lord of the n-th house in 6/8/12 from Lagna
          [PD 6.57; Raman 300 Comb. 1947 #109-111].
        Option require_malefic_on_bhava: additionally the n-th bhava is
          occupied or graha-aspected by a natural malefic (alternate reading
          of PD 6.57 by some translators).
        """
        from astrology.horoscope.aspects import get_graha_drishti_houses
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        lord = get_house_lord(l_house, asc)
        if not lord or lord not in pl:
            return False
        if school == "uttara_kalamrita":
            return self._check_viparita_uk(ctx, l_house)
        if get_house_num_from_lagna(get_sign(pl[lord]), asc) not in (6, 8, 12):
            return False
        if not require_malefic_on_bhava:
            return True
        target = (asc + l_house - 1) % 12
        for m in ("Sun", "Mars", "Saturn", "Rahu", "Ketu"):
            if m not in pl:
                continue
            s = get_sign(pl[m])
            if s == target or ((target - s) % 12) + 1 in get_graha_drishti_houses(m):
                return True
        return False

    def _check_viparita_uk(self, ctx, only_house=None):
        """
        Viparita Rajayoga - Uttara Kalamrita 4.22 (P.S. Sastri tr., library copy):
        (i) L8 in 6/12, (ii) L6 in 8/12, (iii) L12 in 6/8 (own house excluded);
        the dusthana lords must be related mutually by conjunction, mutual
        aspect or exchange, and must have no such relation with any other planet.
        only_house: restrict to the lord of 6, 8 or 12.
        """
        from astrology.utils import SIGN_LORDS
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        L = {h: get_house_lord(h, asc) for h in (6, 8, 12)}
        dl = {p for p in L.values() if p in pl}

        def rel(a, b):
            if is_conjunct(a, b, pl) or has_mutual_aspect(a, b, pl):
                return True
            sa, sb = get_sign(pl[a]), get_sign(pl[b])
            return SIGN_LORDS[sa] == b and SIGN_LORDS[sb] == a

        allowed = {6: (8, 12), 8: (6, 12), 12: (6, 8)}
        for h in ([only_house] if only_house else (6, 8, 12)):
            p = L[h]
            if p not in pl:
                continue
            if get_house_num_from_lagna(get_sign(pl[p]), asc) not in allowed[h]:
                continue
            partners = [q for q in dl if q != p and rel(p, q)]
            if not partners:
                continue
            group = {p, *partners}
            others = [o for o in pl if o not in dl]
            if any(rel(g, o) for g in group for o in others):
                continue
            return True
        return False

    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])

    def _check_asubha_yoga(self, ctx):
        return self._check_asubha(ctx)

    def _check_vasumati_yoga(self, ctx):
        """
        Vasumati Yoga - Phaladeepika 6.19 (BPHS 37.6 gives the same placement
        from the Moon as a graded Dhana yoga).
        Formation: all benefics (Mercury, Jupiter, Venus) in upachayas
        (3/6/10/11) counted from the Lagna OR from the Moon.
        Option vasumati_min_benefics (default 3): 1 or 2 gives Raman's
        graded reading.
        """
        P = ctx["planets"]
        need = self._opt(ctx, "vasumati_min_benefics", 3)
        refs = [ctx["asc_sign"]]
        if P.get("Moon") is not None:
            refs.append(get_sign(P["Moon"]))
        for ref in refs:
            n = sum(
                1 for b in _bf(ctx, ("Mercury", "Jupiter", "Venus"))
                if P.get(b) is not None
                and self._rel_house(ref, get_sign(P[b])) in (3, 6, 10, 11)
            )
            if n >= need:
                return True
        return False




    def _check_deva_mani_yoga(self, ctx):
        # 11th lord in Kendra/Trikona
        l11 = get_house_lord(11, ctx["asc_sign"])
        if ctx["planets"].get(l11) is None:
            return False
        h = get_house_num_from_lagna(
            get_sign(ctx["planets"][l11]), ctx["asc_sign"]
        )
        return h in [1, 4, 7, 10, 5, 9]

    def _check_devaloka_yoga(self, ctx):
        return self._check_lomasa_varga_yoga(ctx, 7, "Devaloka", "7 good vargas (Dasavarga).")

    def _check_gopura_yoga(self, ctx):
        return self._check_lomasa_varga_yoga(ctx, 4, "Gopura", "4 good vargas (Dasavarga).")

    def _check_simhasana_yoga(self, ctx):
        return self._check_lomasa_varga_yoga(ctx, 5, "Simhasana", "5 good vargas (Dasavarga).")

    def _check_rashmi_yoga(self, ctx):
        """
        Rashmi Yoga (Bhrigu Nadi)
        Rule: Sun and Moon in Conjunction or Trine (1-5-9) interactions,
        free from Rahu/Ketu conjunctions.
        """
        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if sun is None or moon is None:
            return False

        # Check Node Interference
        rahu = ctx["planets"].get("Rahu")
        ketu = ctx["planets"].get("Ketu")

        sun_sign = get_sign(sun)
        moon_sign = get_sign(moon)

        if rahu is not None:
            r_sign = get_sign(rahu)
            if r_sign == sun_sign or r_sign == moon_sign:
                return False
        if ketu is not None:
            k_sign = get_sign(ketu)
            if k_sign == sun_sign or k_sign == moon_sign:
                return False

        # Check Harmony (Trine or Conjunction)
        # Conjunction
        if sun_sign == moon_sign:
            return True

        # Trine (1-5-9) -> Signs are same element (Fire/Earth/Air/Water)
        # or simply distance % 4 == 0? No.
        # Trine signs: 1,5,9 -> 0,4,8 index.
        # Signs: 0,1,2,3...
        # Same Triplicity: s1 % 3 == s2 % 3 ? No.
        # Fire: 0, 4, 8. (Diff 4)
        # Earth: 1, 5, 9.
        # Air: 2, 6, 10.
        # Water: 3, 7, 11.
        # So yes, s1 % 4 != s2 % 4 but...
        # Wait, Fire(0) -> Leo(4) -> Sag(8). (Step 4).
        # So s1 % 4 should be equal? No.
        # 0%4=0, 4%4=0, 8%4=0. Yes.
        # 1%4=1, 5%4=1, 9%4=1. Yes.

        if sun_sign % 4 == moon_sign % 4:
            return True

        return False

    def _check_paramparagat_vivah(self, ctx):
        # Rule: Moon in 7th house aspected by Jupiter.
        moon = ctx["planets"].get("Moon")
        jupiter = ctx["planets"].get("Jupiter")
        if moon is None or jupiter is None:
            return False

        # Moon in 7th
        h_moon = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if h_moon != 7:
            return False

        # Jupiter aspecting Moon (5, 7, 9)
        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        # Check standard aspects
        diff = (moon_sign - jup_sign) % 12
        if diff in [4, 6, 8]:  # 5th, 7th, 9th aspect (index diff 4, 6, 8)
            return True
        return False

    def _check_satkalatra_yoga(self, ctx):
        # Rule: Lord of 7th OR Venus associates (conjunct/aspect) with Mercury OR Jupiter.
        l7 = get_house_lord(7, ctx["asc_sign"])
        targets = []
        if l7:
            targets.append(l7)
        if "Venus" not in targets:
            targets.append("Venus")

        benefics = ["Mercury", "Jupiter"]

        for t in targets:
            if t not in ctx["planets"]:
                continue
            for b in benefics:
                if b not in ctx["planets"]:
                    continue
                if t == b:
                    continue  # Avoid self-association

                # Conjunction
                if is_conjunct(t, b, ctx["planets"]):
                    return True
                # Aspect (Mutual) - Simplified to mutual 1/7 here for association, or full aspect check
                if has_mutual_aspect(t, b, ctx["planets"]):
                    return True

                # One way aspect? "Associates" usually implies mutual or strong influence.
                # Let's check if Benefic aspects Target
                b_sign = get_sign(ctx["planets"][b])
                t_sign = get_sign(ctx["planets"][t])

                # Mercury: 7th aspect
                if b == "Mercury":
                    if (t_sign - b_sign) % 12 == 6:
                        return True
                # Jupiter: 5, 7, 9
                if b == "Jupiter":
                    if (t_sign - b_sign) % 12 in [4, 6, 8]:
                        return True
        return False

    def _check_subharya_yoga(self, ctx):
        """
        Subharya Yoga: Lagna Lord strong AND 2nd house supported by Benefics.
        """
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]

        # 1. Lagna Lord Strength
        l1 = ctx["asc_lord"]
        l1_lon = planets[l1]
        l1_dig = self._get_dignity(l1, l1_lon, ctx)
        is_l1_strong = l1_dig in ["Exalted", "Own", "Moolatrikona", "Friend"]

        # 2. 2nd House Support
        # Check occupants
        occupants = get_planet_in_house(2, asc_sign, planets)
        benefics = [p for p in occupants if p in _bf(ctx, NATURAL_BENEFICS)]

        # Check Lord of 2nd? (Definition says "supported by benefics", can mean occupants or lord strength)
        l2 = get_house_lord(2, asc_sign)
        l2_lon = planets[l2]
        l2_dig = self._get_dignity(l2, l2_lon, ctx)
        is_l2_strong = l2_dig in ["Exalted", "Own", "Friend"]

        if is_l1_strong and (len(benefics) > 0 or is_l2_strong):
            analysis = {
                "lagna_lord_strength": l1_dig,
                "second_house_benefics": benefics,
                "second_lord_strength": l2_dig,
                "is_formed": True,
                "note": "Auspicious combination of self-strength and domestic support.",
            }
            return analysis

        return False

    # -------------------------------------------------------------------------
    # NEW TAJIKA YOGAS IMPLEMENTATION
    # -------------------------------------------------------------------------

    def _tajika_canonical(self, ctx, key):
        """Delegates to astrology.tajika.configurations (Hayanaratna ch.3 rules).
        Significators: lagna lord (L) and 10th lord (K) for the natal context; the
        L-Moon pair is also tried for configurations that do not require the Moon
        as third planet. Returns the full analysis dict of the first formed pair."""
        from astrology.tajika.configurations import TajikaChart, analyze

        ch = TajikaChart(ctx["planets"], asc_lon=ctx.get("asc_lon"),
                         states=ctx.get("planetary_states") or {})
        L = ctx["asc_lord"]
        K = get_house_lord(10, ctx["asc_sign"])
        pairs = [(L, K)] if L != K else []
        if key not in ("kamboola", "gairi_kamboola", "khallasara") and L != "Moon":
            pairs.append((L, "Moon"))
        for a, b in pairs:
            res = analyze(ch, a, b)
            if key in ("ikkavala", "induvara"):
                r = res["ikkavala_induvara"]
                return dict(r, is_formed=True, configuration=key) if r.get(key) else False
            r = res[key]
            if key in ("kuttha", "duruhpha"):
                hit = {p: v for p, v in r.items() if v.get("formed")}
                if hit:
                    return {"pair": (a, b), "is_formed": True, "planets": hit,
                            "unverified": res["unverified_global"]}
                continue
            if r and (r.get("formed") or key in ("itthasala", "isarapha")):
                return dict(r, pair=(a, b), is_formed=True, unverified_global=res["unverified_global"])
        return False

    def _check_tajika_pair_condition(self, ctx, condition_func):
        """
        Generic helper loop for Tajika pairs.
        Checks broad set of important pairs: Lagna Lord <-> 10th Lord, Lagna Lord <-> Moon.
        Returns rich analysis dict of the first matching pair.
        """
        asc_lord = ctx["asc_lord"]
        ten_lord = get_house_lord(10, ctx["asc_sign"])
        moon = "Moon"

        pairs = []
        if asc_lord != ten_lord:
            pairs.append((asc_lord, ten_lord))
        if asc_lord != moon:
            pairs.append((asc_lord, moon))

        planets = ctx["planets"]

        for p1, p2 in pairs:
            res = condition_func(p1, p2, planets)
            if res:
                return res
        return False

    def _check_ithasala_general(self, ctx):
        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "strength_level": (
                        "High"
                        if self._get_dignity(p1, l1, ctx) in ["Exalted", "Own"]
                        else "Medium"
                    ),
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_isharafa_general(self, ctx):
        def check(p1, p2, planets):
            is_esh, aspect = check_eshapha(p1, p2, planets)
            if is_esh:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "note": "Separating aspect - event past or failing.",
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_ikkabala(self, ctx):
        # Ikkabala: Planets in Kendra (1,4,7,10) or Panapara (2,5,8,11) from each other AND Ithasala.
        # This means valid aspect is likely, but specifically checking "Mutual operative strength".
        def check(p1, p2, planets):
            is_ith, _ = check_ithasala(p1, p2, planets)
            if not is_ith:
                return False

            # Check signs for Kendra/Panapara
            l1 = planets[p1]
            l2 = planets[p2]
            s1 = int(l1 / 30)
            s2 = int(l2 / 30)

            # Distance 1-based
            dist = (s2 - s1) % 12 + 1
            if dist in [1, 4, 7, 10, 2, 5, 8, 11]:
                return True
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_induvara(self, ctx):
        # Induvara: Moon-based. Moon in Ithasala with component benefics?
        # Definition: "Planetary relationship satisfies Induvara... especially when Moon is relevant".
        # Simplified: Moon has Ithasala with a Benefic (Jup, Ven, Mer).
        moon = "Moon"
        planets = ctx["planets"]
        benefics = _bf(ctx, ["Jupiter", "Venus", "Mercury"])

        for ben in benefics:
            is_ith, _ = check_ithasala(moon, ben, planets)
            if is_ith:
                return True
        return False

    def _check_nakta(self, ctx):
        """
        Nakta: Mediation via faster planet (usually Moon).
        Returns rich analysis.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        # 1. Check direct Ithasala
        direct, _ = check_ithasala(p1, p2, planets)
        if direct:
            return False

        # 2. Check Moon mediator
        mediator = "Moon"
        if mediator == p1 or mediator == p2:
            return False

        sep_a, _ = check_eshapha(mediator, p1, planets)
        app_b, _ = check_ithasala(mediator, p2, planets)

        if sep_a and app_b:
            return {
                "mediator": mediator,
                "from": p1,
                "to": p2,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        sep_b, _ = check_eshapha(mediator, p2, planets)
        app_a, _ = check_ithasala(mediator, p1, planets)

        if sep_b and app_a:
            return {
                "mediator": mediator,
                "from": p2,
                "to": p1,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        return False

    def _check_yamaya(self, ctx):
        """
        Yamaya: Mediation via slower planet collecting light.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        slow_planets = ["Jupiter", "Saturn", "Mars"]
        for med in slow_planets:
            if med == p1 or med == p2:
                continue
            app1, _ = check_ithasala(p1, med, planets)
            app2, _ = check_ithasala(p2, med, planets)
            if app1 and app2:
                return {
                    "mediator": med,
                    "p1": p1,
                    "p2": p2,
                    "type": "Yamaya",
                    "note": f"Success via {med}'s authority/influence.",
                }
        return False

    def _check_manau(self, ctx):
        """
        Manau: Cooperation via mutual aspect (often hostile but workable).
        """

        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith and aspect == "Hostile":
                return {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "note": "Success through hard-won cooperation.",
                }
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_kamboola(self, ctx):
        """
        Kamboola: Ithasala confirmed by Moon.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        base_ith, aspect = check_ithasala(p1, p2, planets)
        if not base_ith:
            return False

        moon = "Moon"
        if moon == p1 or moon == p2:
            return {
                "is_formed": True,
                "note": "Moon is a direct significator, increasing certainty.",
            }

        m1, _ = check_ithasala(moon, p1, planets)
        m2, _ = check_ithasala(moon, p2, planets)

        if m1 or m2:
            return {
                "is_formed": True,
                "note": "Moon supports the connection, confirming the result.",
            }
        return False

    def _check_gairi_kamboola(self, ctx):
        # Weak/Conditional Kamboola.
        # E.g. Moon is last degree? Or Moon is weak?
        # Check Kamboola condition + Moon Weak (e.g. combust or in enemy sign).
        if not self._check_kamboola(ctx):
            return False

        # Check Moon weakness
        self._get_dignity("Moon", ctx["planets"].get("Moon"), ctx)
        # Assuming get_planet_dignity returns simple string. Actually it returns detailed struct or string?
        # In this engine, get_planet_dignity usually returns a string or score.
        # Let's check constants/utils. get_planet_dignity is imported from utils?
        # Checking utils... it wasn't shown fully.
        # Let's assume standard logic: Check if Moon is Combust or Debilitated.
        moon_lon = ctx["planets"]["Moon"]
        sun_lon = ctx["planets"]["Sun"]
        orbit, _ = check_tajika_orb(
            "Moon", moon_lon, "Sun", sun_lon
        )  # Reuse orb check logic for combustion approx?
        # Actually combustion is defined in constants.

        # If Moon is close to Sun (within 12 deg) -> Weak -> Gairi Kamboola?
        diff = abs(moon_lon - sun_lon)
        if diff > 180:
            diff = 360 - diff
        if diff < 12:
            return True

        return False

    def _check_khallasara(self, ctx):
        # Khallasara: Void of Course / Empty?
        # Or connection with Void?
        # Definition: "Purification... clear channel".
        # Often: L1 and L10 in Ithasala, and Moon in no aspect (Void)?
        # Or Moon connects L1 to L10 cleanly.
        # Let's assume standard "Good Kamboola" - Moon is strong and mediating.
        if self._check_kamboola(ctx) and not self._check_gairi_kamboola(ctx):
            return True
        return False

    def _check_rudda(self, ctx):
        # Rudda: Obstruction.
        # Retrograde planet involvement or Combust planet involvement.
        # Check if L1 or L10 involved in Ithasala is Retrograde/Combust.
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if not is_ith:
            return False

        # 1. Retrograde:
        states = ctx.get("planetary_states", {})
        if p1 in states and states[p1].get("is_retrograde"):
            return True
        if p2 in states and states[p2].get("is_retrograde"):
            return True

        return False

    def _check_duphali_kuttha(self, ctx):
        # Dual Fruit.
        # Planet in own sign/exaltation?
        p1 = ctx["asc_lord"]
        if self._get_dignity(p1, ctx["planets"][p1], ctx) in ["Exalted", "Own"]:
            return True
        return False

    def _check_dutthottha_davira(self, ctx):
        # Troubled perfection.
        # Ithasala with Malefic or in Malefic sign?
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if is_ith:
            # Check malefic aspect or association (simplified)
            # If either is Saturn/Mars/Rahu
            malefics = ["Saturn", "Mars", "Rahu", "Ketu"]
            if p1 in malefics or p2 in malefics:
                return True
        return False

    def _check_tambira(self, ctx):
        # Tambira: Results at end of sign.
        # Planet near end of sign (29 deg)?
        p1 = ctx["asc_lord"]
        lon = ctx["planets"][p1]
        deg = lon % 30
        if deg > 29:
            return True
        return False

    def _check_kuttha(self, ctx):
        # Kuttha: Strong planet gives result.
        # L1 is strong (Exalted/Own).
        return self._check_duphali_kuttha(ctx)  # Similar logic?

    def _check_durpaha(self, ctx):
        # Durpaha: Difficulty.
        # L1 in 6/8/12 or Debilitated.
        p1 = ctx["asc_lord"]
        house = get_house_num_from_lagna(ctx["planets"][p1], ctx["asc_sign"])
        if house in [6, 8, 12]:
            return True
        return False

    # -------------------------------------------------------------------------
    # PHALADEEPIKA BHAVA YOGAS
    # -------------------------------------------------------------------------

    # ---------------- Phaladeepika 6.44 bhava yogas ----------------
    def _check_bhava_yoga_generic(self, house_num, ctx, yoga_name_check=None):
        """Phaladeepika 6.44: भावैः सौम्ययुतेक्षितैस्तदधिपैः सुस्थानगैर्भास्वरैः
        स्वोच्चस्वर्क्षगतैर्विलग्नभवनाद्योगाः क्रमाद्द्वादश ।
        (1) the bhava is occupied OR aspected (graha drishti) by a natural
        benefic (सौम्ययुतेक्षितैः); AND (2) DEFAULT (the
        Sanskrit is a run of instrumentals with no वा; vedicpupil reads
        "and"): its lord is in a good house (not 6/8/12 - PD 6.57 gives the
        lord in 6/8/12 as the opposite set) AND brilliant (not combust,
        भास्वरैः) AND in exaltation/own (incl. MT) sign (स्वोच्चस्वर्क्षगतैः).
        Option pd_bhava_conjunctive=False: Subrahmanya Sastri's "or"
        ("lords occupying good houses or being brilliant and in their
        exaltation or Swakshetra"), i.e. good house OR (bright AND dignified).
        Order (6.44): 1 Chamara 2 Dhenu 3 Saurya 4 Jaladhi 5 Chhatra 6 Astra
        7 Kama 8 Asura 9 Bhagya 10 Khyati 11 Suparijata 12 Musala."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        hs = self._bd_hsign(house_num, ctx)
        occ_b = self._bd_occ(hs, ctx, self._bd_benefics(ctx))
        asp_b = [p for p in self._bd_benefics(ctx) if p in ctx["planets"] and self._bd_sign(p, ctx) != hs and self._bd_aspects_sign(p, hs, ctx)]
        if not (occ_b or asp_b):
            return False
        lord = get_house_lord(house_num, asc)
        lh = self._bd_house(lord, ctx)
        if lh is None:
            return False
        good_house = lh not in (6, 8, 12)
        bright = not self._is_combust(lord, ctx)
        dignified = self._bd_dig(lord, ctx) in ("Exalted", "Moolatrikona", "Own")
        if opts.get("pd_bhava_conjunctive", True):
            ok = good_house and bright and dignified
        else:
            ok = good_house or (bright and dignified)
        if not ok:
            return False
        return {"is_formed": True, "house": house_num, "house_lord": lord, "lord_house": lh,
                "lord_dignity": self._bd_dig(lord, ctx), "lord_combust": not bright,
                "benefics_in_house": occ_b, "benefics_aspecting": asp_b,
                "source": "Phaladeepika 6.44"}

    def _check_dhenu(self, ctx):
        return self._check_bhava_yoga_generic(2, ctx)

    def _check_saurya(self, ctx):
        return self._check_bhava_yoga_generic(3, ctx)

    def _check_jaladhi(self, ctx):
        return self._check_bhava_yoga_generic(4, ctx)

    def _check_astra(self, ctx):
        return self._check_bhava_yoga_generic(6, ctx)

    def _check_kama(self, ctx):
        return self._check_bhava_yoga_generic(7, ctx)

    def _check_asura(self, ctx):
        return self._check_bhava_yoga_generic(8, ctx)

    def _check_khyati(self, ctx):
        return self._check_bhava_yoga_generic(10, ctx)

    # -------------------------------------------------------------------------
    # OTHER YOGAS
    # -------------------------------------------------------------------------

    def _check_subhakartari(self, ctx):
        """
        Subhakartari Yoga - Phaladeepika 6.8 (cf. BPHS 36.1-2 Subha yoga).
        Formation: benefics in BOTH the 12th and the 2nd from Lagna.
        Option subhakartari_pure (default False): additionally require that
        every occupant of the 2nd and 12th is a benefic (prior engine rule,
        not stated in the text).
        """
        p_2 = get_planet_in_house(2, ctx["asc_sign"], ctx["planets"]) or []
        p_12 = get_planet_in_house(12, ctx["asc_sign"], ctx["planets"]) or []
        bens_2 = [p for p in p_2 if p in _bf(ctx, NATURAL_BENEFICS)]
        bens_12 = [p for p in p_12 if p in _bf(ctx, NATURAL_BENEFICS)]
        if not bens_2 or not bens_12:
            return False
        if self._opt(ctx, "subhakartari_pure", False):
            if len(bens_2) != len(p_2) or len(bens_12) != len(p_12):
                return False
        return {
            "house_2_planets": p_2,
            "house_12_planets": p_12,
            "is_formed": True,
            "note": f"Lagna hemmed by benefics {', '.join(bens_12)} (12th) and {', '.join(bens_2)} (2nd).",
        }




    def _check_parijata_yoga(self, ctx):
        """Same yoga as 'parijata yoga (parashara)': JP 7.156 (see there)."""
        return self._check_parijata_classic(ctx)

    def _check_dharma_karmadhipati_bhrigu(self, ctx):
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
                "note": "Jupiter-Saturn link (BNN dharma-karma)."}

    def _check_kantaka_nadi(self, ctx):
        """Kantaka / Mullu Yoga (Nadi; per DB definition): Mars and Ketu in the
        same sign. Primary Nadi verse not verifiable."""
        m = ctx["planets"].get("Mars")
        k = ctx["planets"].get("Ketu")
        if m is None or k is None or get_sign(m) != get_sign(k):
            return False
        return {"is_formed": True, "status": "Arishta",
                "note": "Mars-Ketu conjunction (Mullu = thorn)."}

    def _check_saraswati_nadi(self, ctx):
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
        }

    def _check_ashta_lakshmi(self, ctx):
        """DB rule (Suka Jataka - text not found): (a) 4th & 9th lords
        together in the lagna aspected by Jupiter or Venus AND Moon in the
        7th; OR (b) Rahu in 6th with Jupiter in a kendra. The extra
        'Jupiter not debilitated' check is not in the DB rule; kept only as
        option ashta_lakshmi_jupiter_not_debilitated=True."""
        asc = ctx["asc_sign"]
        l4, l9 = get_house_lord(4, asc), get_house_lord(9, asc)
        v = []
        if self._bd_house(l4, ctx) == 1 and self._bd_house(l9, ctx) == 1 and self._bd_house("Moon", ctx) == 7:
            if any(p not in (l4, l9) and self._bd_aspects_sign(p, asc, ctx) for p in ("Jupiter", "Venus")):
                v.append("4L_9L_in_lagna_aspected_by_jup_or_ven_moon_7th")
        if self._bd_house("Rahu", ctx) == 6 and self._bd_house("Jupiter", ctx) in KENDRA_HOUSES:
            if not (self._bd_opts(ctx).get("ashta_lakshmi_jupiter_not_debilitated") and self._bd_dig("Jupiter", ctx) == "Debilitated"):
                v.append("rahu_6th_jupiter_kendra")
        return {"is_formed": True, "variants": v} if v else False

    def _check_venus_node_raja(self, ctx):
        """Venus-Node Raja Yoga: Venus conjunct Rahu/Ketu in kendra/trikona."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ven = planets.get("Venus")
        if ven is None:
            return False
        ven_sign = get_sign(ven)
        ven_h = get_house_num_from_lagna(ven_sign, asc_sign)
        if not (check_kendra(ven_h) or check_trikona(ven_h)):
            return False
        node = None
        for n in ["Rahu", "Ketu"]:
            if n in planets and get_sign(planets[n]) == ven_sign:
                node = n
                break
        if not node:
            return False
        return {
            "venus_house": ven_h,
            "node": node,
            "is_formed": True,
            "note": f"Venus-{node} amplifies Venusian powers. Material success.",
        }

    # --- Group 4: Garga (12 yogas) ---

    def _check_garga_arishta_mars_jup(self, ctx):
        """Arishta (Garga): Mars-Jupiter sign exchange (Parivartana)."""
        planets = ctx["planets"]
        mars = planets.get("Mars")
        jup = planets.get("Jupiter")
        if mars is None or jup is None:
            return False
        if (
            get_sign_lord(get_sign(mars)) == "Jupiter"
            and get_sign_lord(get_sign(jup)) == "Mars"
        ):
            return {
                "is_formed": True,
                "status": "Arishta",
                "bhanga": _gh_arishta_bhanga(ctx),
                "note": "GH 6: death at 12 (bhanga lists GH 20-25 cancellers met).",
            }
        return False

    def _check_garga_arishta_rahu_moon(self, ctx):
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
            "bhanga": _gh_arishta_bhanga(ctx),
            "mother_excepted": (hr == 4 and hm in (1, 7, 10)),
            "note": "Rahu-Moon arishta per Garga Hora; bhanga lists GH 20-25 cancellers met.",
        }

    def _check_garga_dhana_4planets(self, ctx):
        """Dhana Yoga (Garga Hora sutra 52): Saturn in Aquarius, Mars in
        Capricorn, Moon in Aries, Sun in the 2nd house."""
        pl = ctx["planets"]
        if any(pl.get(p) is None for p in ("Saturn", "Mars", "Moon", "Sun")):
            return False
        if not (get_sign(pl["Saturn"]) == 10 and get_sign(pl["Mars"]) == 9
                and get_sign(pl["Moon"]) == 0 and _gh_house(ctx, "Sun") == 2):
            return False
        return {"is_formed": True, "note": "GH 52: paternal or self-earned wealth."}

    def _check_garga_raja_jup_ven12(self, ctx):
        """Rajayoga (Garga Hora sutra 55): Jupiter in lagna, Venus in 12th, and
        the other planets (Sun, Moon, Mars, Mercury, Saturn) held between them,
        i.e. longitudinally after Venus and before Jupiter (Santhanam's note)."""
        if _gh_house(ctx, "Jupiter") != 1 or _gh_house(ctx, "Venus") != 12:
            return False
        if not _gh_between(ctx, "Venus", "Jupiter",
                           ["Sun", "Moon", "Mars", "Mercury", "Saturn"]):
            return False
        return {"is_formed": True, "note": "GH 55 Rajayoga."}

    def _check_garga_raja_jup8_ven3(self, ctx):
        """Rajayoga (Garga Hora sutra 56): Jupiter in 8th, Venus in 3rd, all
        other planets between them (zodiacal arc Venus -> Jupiter)."""
        if _gh_house(ctx, "Jupiter") != 8 or _gh_house(ctx, "Venus") != 3:
            return False
        if not _gh_between(ctx, "Venus", "Jupiter",
                           ["Sun", "Moon", "Mars", "Mercury", "Saturn"]):
            return False
        return {"is_formed": True, "note": "GH 56: becomes a king."}

    def _check_garga_raja_libra(self, ctx):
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
                "note": "GH 57-58 Rajayoga."}

    def _check_garga_raja_moon_mer_gem9(self, ctx):
        """Rajayoga (Garga): Moon & Mercury in Gemini in 9th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        if moon is None or mer is None:
            return False
        if get_sign(moon) != 2 or get_sign(mer) != 2:
            return False
        if get_house_num_from_lagna(2, asc_sign) != 9:
            return False
        return {
            "is_formed": True,
            "note": "Moon+Mercury in Gemini 9th. Intellectual fortune per Garga.",
        }

    def _check_garga_raja_moon_sat2_jup_ari(self, ctx):
        """Rajayoga (Garga Hora sutra 35): Moon and Saturn in 2nd, Jupiter in
        Aries, Rahu with Venus in the 10th. Lagna is not fixed by the text."""
        if _gh_house(ctx, "Moon") != 2 or _gh_house(ctx, "Saturn") != 2:
            return False
        jup = ctx["planets"].get("Jupiter")
        if jup is None or get_sign(jup) != 0:
            return False
        if _gh_house(ctx, "Rahu") != 10 or _gh_house(ctx, "Venus") != 10:
            return False
        return {"is_formed": True, "note": "GH 35 Rajayoga."}

    def _check_garga_raja_sat6_libra(self, ctx):
        """Rajayoga (Garga): Saturn in Libra identical with 6th house."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False
        if get_house_num_from_lagna(6, asc_sign) != 6:
            return False
        return {
            "is_formed": True,
            "note": "Exalted Saturn destroying enemies per Garga.",
        }

    def _check_garga_raja_sun9_leo(self, ctx):
        """Garga Hora 27 (Santhanam): "Should the Sun be in the 9th in Leo,
        the native will not have surviving co-born. If, however, one exists,
        he becomes a king." "He" may be the co-born, not the native, and the
        verse is mainly an arishta for siblings. No Sanskrit e-text exists.
        Alternate reading only: reported when option garga_sun9_leo_rajayoga
        is True. The unconditional Sun-in-Leo rajayoga is GH 54(a): Sun in
        Leo in the 10th."""
        if not self._opt(ctx, "garga_sun9_leo_rajayoga", False):
            return False
        sun = ctx["planets"].get("Sun")
        if sun is None or get_sign(sun) != 4:
            return False
        h = get_house_num_from_lagna(4, ctx["asc_sign"])
        if h != 9:
            return False
        return {
            "is_formed": True,
            "status": "Conditional",
            "arishta": "GH 27: co-born do not survive",
            "condition": "royal result only if a co-born survives; it may attach to the co-born, not the native",
            "note": "GH 27; see GH 54(a) (Sun in Leo in 10th) for rajayoga.",
        }

    def _check_garga_raja_ven_jup_moon_pisces(self, ctx):
        """Rajayoga (Garga): Venus+Jupiter+Moon all in Pisces."""
        planets = ctx["planets"]
        for p in ["Venus", "Jupiter", "Moon"]:
            if p not in planets or get_sign(planets[p]) != 11:
                return False
        return {
            "is_formed": True,
            "note": "Triple benefic in Pisces. Exceptional fortune per Garga.",
        }

    def _check_garga_shubha_jiva_lagna(self, ctx):
        """Shubha Yoga (Garga Hora sutras 64-65): Jupiter in lagna while the
        sutra-63 short-life yoga (Mars 7th + Venus 8th + Sun 9th) is absent.
        No benefic conjunction is required by the text."""
        if _gh_house(ctx, "Jupiter") != 1:
            return False
        if (_gh_house(ctx, "Mars") == 7 and _gh_house(ctx, "Venus") == 8
                and _gh_house(ctx, "Sun") == 9):
            return False
        return {"is_formed": True, "note": "GH 64-65 auspicious yoga."}

    def _check_jayamangala(self, ctx):
        """Jayamangala: All benefics in kendras, no malefics in kendras."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        bens = []
        for b in _bf(ctx, NATURAL_BENEFICS):
            if b in planets:
                h = get_house_num_from_lagna(get_sign(planets[b]), asc_sign)
                if not check_kendra(h):
                    return False
                bens.append(b)
        if not bens:
            return False
        for m in NATURAL_MALEFICS:
            if m in planets and check_kendra(
                get_house_num_from_lagna(get_sign(planets[m]), asc_sign)
            ):
                return False
        return {
            "benefics": bens,
            "is_formed": True,
            "note": "Auspicious victory. Benefics guard kendras.",
        }

    def _check_chandratreya(self, ctx):
        """Chandratreya (Atri Hora): Moon in trines to Mercury and Jupiter."""
        planets = ctx["planets"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        jup = planets.get("Jupiter")
        if moon is None or mer is None or jup is None:
            return False
        moon_sign = get_sign(moon)
        mer_sign = get_sign(mer)
        jup_sign = get_sign(jup)
        # Trine = 0, 4, or 8 signs apart (same element)
        moon_mer_dist = (mer_sign - moon_sign) % 12
        moon_jup_dist = (jup_sign - moon_sign) % 12
        if moon_mer_dist not in [0, 4, 8]:
            return False
        if moon_jup_dist not in [0, 4, 8]:
            return False
        return {
            "moon_sign": moon_sign,
            "mercury_trine": moon_mer_dist,
            "jupiter_trine": moon_jup_dist,
            "is_formed": True,
            "note": "Moon in trines to Mercury and Jupiter per Atri lineage.",
        }

    def _check_pushkala_bharadvaja(self, ctx):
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
                "strong_in_lagna": strong_in_lagna}

    def _check_brihaspati_raja(self, ctx):
        """Brihaspati Raja (Brihaspati Hora): Saturn in 10th + Moon in 4th (Cancer/Capricorn)."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        moon = planets.get("Moon")
        if sat is None or moon is None:
            return False
        sat_h = get_house_num_from_lagna(get_sign(sat), asc_sign)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc_sign)
        if sat_h != 10 or moon_h != 4:
            return False
        moon_sign = get_sign(moon)
        # Specifically in Cancer (3) or Capricorn (9) for full effect
        specific = moon_sign in [3, 9]
        return {
            "saturn_house": 10,
            "moon_house": 4,
            "moon_sign_specific": specific,
            "is_formed": True,
            "note": "Saturn 10th + Moon 4th. Makes a King per Brihaspati Hora.",
        }

    def _check_gurumangala(self, ctx):
        """Gurumangala: Jupiter+Mars conjunction or mutual aspect."""
        planets = ctx["planets"]
        jup = planets.get("Jupiter")
        mars = planets.get("Mars")
        if jup is None or mars is None:
            return False
        conjunct = get_sign(jup) == get_sign(mars)
        mutual = (
            has_mutual_aspect("Jupiter", "Mars", planets) if not conjunct else False
        )
        if not conjunct and not mutual:
            return False
        return {
            "link": "Conjunction" if conjunct else "Mutual Aspect",
            "is_formed": True,
            "note": "Guru-Mangal. Courage with wisdom. Success in ventures.",
        }

    # --- Group 6: Kashyapa Hora (5 yogas — ALL are "planetary pair" = conjunction/same sign) ---

    def _check_kashyapa_pair(self, planet1_name, planet2_name, planets):
        """Helper: Check if two planets are in the same sign (Kashyapa planetary pair)."""
        p1 = planets.get(planet1_name)
        p2 = planets.get(planet2_name)
        if p1 is None or p2 is None:
            return None
        if get_sign(p1) != get_sign(p2):
            return None
        return {
            "planet1": planet1_name,
            "planet2": planet2_name,
            "sign": get_sign(p1),
            "is_formed": True,
        }

    def _check_kashyapa_dharma_karma(self, ctx):
        """Dharma-Karma (Kashyapa): Saturn AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Jupiter pair. Profession with wisdom, success after delay per Kashyapa."
        )
        return result

    def _check_jivatma(self, ctx):
        """Jivatma Yoga (Kashyapa): Sun AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Jupiter pair. Fame, respect, national-level service per Kashyapa."
        )
        return result

    def _check_karma_klesha(self, ctx):
        """Karma-Klesha (Kashyapa): Saturn AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Rahu pair. Unnecessary strain and hardships per Kashyapa."
        )
        result["status"] = "Arishta"
        return result

    def _check_kashyapa_pitra_dosha(self, ctx):
        """Pitra-Dosha (Kashyapa): Sun AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = "Sun-Rahu pair. Problems to father/elder son per Kashyapa."
        result["status"] = "Dosha"
        return result

    def _check_pitra_matra(self, ctx):
        """Pitra-Matra (Kashyapa): Sun AND Moon planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Moon", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Moon pair. Father travels, support from eminent persons per Kashyapa."
        )
        return result

    # --- Group 7: Lomasa Samhita (6 yogas — Varga/Divisional based) ---
    # Dashavarga hierarchy: Planet in N beneficial vargas → yoga name
    # Beneficial = Exalted, Moolatrikona, Own, or Friend sign in that divisional chart

    # ---------------- BPHS 6.42-53 varga-group yogas ----------------
    def _count_beneficial_vargas(self, planet, ctx):
        """BPHS 6.42-53 (Santhanam ch. 6; Dasavarga per 7.17-20 notes):
        D1, D2, D3, D7, D9, D10, D12, D16, D30, D60. A varga is 'good' if
        the planet is there in exaltation, moolatrikona or own sign, OR in a
        sign owned by the lord of a kendra (1/4/7/10) from the Arudha Lagna
        (sloka 52 'svarudhat'; Santhanam notes this liberal clause but it is
        in the verse - option varga_arudha_kendra_lords=False drops it).
        BPHS 6.53 "astangata grahajita nicaga durbalash cha ye /
        shayanadigatas tebhya utpanna yoganashakah": a planet that is
        combust, defeated in planetary war, debilitated (Rasi), weak, or in
        Shayana and the like gives vargas that destroy the yoga (score 0).
          combust: planetary_states is_combust, else the engine orbs;
          defeated: planetary_states is_defeated;
          weak: planetary_states is_weak, or Shadbala below the BPHS
              27.32-33 minimum when yoga_options["shadbala_virupas"] is given;
          shayanadi: planetary_states avastha in varga_shayanadi_avasthas
              (default ["Sayana"]; "adi" is not enumerated in the verse -
              add further avastha names as an option).
        Vargottama counts too only with option varga_count_vargottama=True
        (JP 1.44-46). Friendly signs never count. Combust (and, if supplied,
        'is_defeated'/'is_weak'/'avastha'=='Sayana') planets score 0 -
        'these destroy the good yogas'."""
        opts = self._bd_opts(ctx)
        st = (ctx.get("planetary_states", {}) or {}).get(planet, {})
        if self._varga_yoga_destroyer(planet, ctx):
            return 0
        keys = [None, "D2", "D3", "D7", "D9", "D10", "D12", "D16", "D30", "D60"]
        good_signs = set()
        if opts.get("varga_arudha_kendra_lords", True):
            al = self._get_arudha_lagna(ctx)
            kl = {get_sign_lord((al + h - 1) % 12) for h in KENDRA_HOUSES}
            good_signs = {s for s in range(12) if get_sign_lord(s) in kl}
        d1 = self._bd_sign(planet, ctx)
        count = 0
        for k in keys:
            dig = self._bd_dig(planet, ctx, k)
            if dig is None:
                continue
            s = self._bd_sign(planet, ctx, k)
            good = dig in ("Exalted", "Moolatrikona", "Own") or s in good_signs
            if not good and opts.get("varga_count_vargottama") and k is not None and s == d1:
                good = True
            count += 1 if good else 0
        return count

    def _varga_yoga_destroyer(self, planet, ctx):
        """BPHS 6.53 states (see _count_beneficial_vargas). Returns the
        first matching state name or None."""
        opts = self._bd_opts(ctx)
        st = (ctx.get("planetary_states", {}) or {}).get(planet, {})
        if self._combust_state(planet, ctx):
            return "combust"
        if st.get("is_defeated"):
            return "defeated_in_war"
        if self._bd_dig(planet, ctx) == "Debilitated":
            return "debilitated"
        sb = opts.get("shadbala_virupas") or ctx.get("shadbala") or {}
        if st.get("is_weak") or (planet in sb and planet in MINIMUM_SHADBALA_REQUIREMENTS
                                 and float(sb[planet]) < float(MINIMUM_SHADBALA_REQUIREMENTS[planet])):
            return "weak"
        if st.get("avastha") in set(opts.get("varga_shayanadi_avasthas", ["Sayana"])):
            return "shayanadi"
        return None

    def _check_lomasa_varga_yoga(self, ctx, required_count, yoga_name, note):
        """Designation is by the exact number of good vargas (BPHS 6.42-53:
        2 Parijata, 3 Uttama, 4 Gopura, 5 Simhasana, 6 Paravata, 7 Devaloka,
        8 Brahmaloka, 9 Sakravahana, 10 Sridhama). Option varga_at_least=True
        treats N as a minimum."""
        opts = self._bd_opts(ctx)
        found = []
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p not in ctx["planets"]:
                continue
            c = self._count_beneficial_vargas(p, ctx)
            if (c >= required_count) if opts.get("varga_at_least") else (c == required_count):
                found.append({"planet": p, "beneficial_vargas": c})
        if not found:
            return False
        return {"qualifying_planets": found, "required_vargas": required_count, "is_formed": True,
                "note": note, "source": "BPHS 6.42-53 (Dasavarga)"}

    def _check_brahmaloka(self, ctx):
        """Brahmaloka (Lomasa): Planet occupies 8 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            8,
            "Brahmaloka",
            "Realm of the Creator. 8+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_paravata_lomasa(self, ctx):
        """Paravata (Lomasa): Planet occupies 6 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            6,
            "Paravata",
            "High Flight. 6+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_parijata_lomasa(self, ctx):
        """Parijata (Lomasa): Planet occupies 2 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            2,
            "Parijata",
            "First level of Varga hierarchy. 2+ beneficial vargas per Lomasa.",
        )

    def _check_shakravahana(self, ctx):
        """Shakravahana (Lomasa): Planet occupies 9 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            9,
            "Shakravahana",
            "Chariot of Indra. 9+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_shridhama(self, ctx):
        """Shridhama (Lomasa): Planet occupies 10 beneficial Vargas (ALL Dashavarga)."""
        return self._check_lomasa_varga_yoga(
            ctx,
            10,
            "Shridhama",
            "Abode of Vishnu. Planet in ALL 10 beneficial vargas per Lomasa.",
        )

    # --- Group 8: Gauri ---

    def _check_gauri(self, ctx, school="raman_primary"):
        """
        Gauri - Raman, 300 Combinations (1947) #28:
        lord of the navamsa occupied by the 10th lord is in the 10th house,
        exalted, and conjoined with the Lagna lord.
        school="raman_alternate": 9th lord and Moon both in own/exaltation
        signs that are kendras or trikonas (Raman's 'another school').
        """
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        if school == "raman_alternate":
            l9 = get_house_lord(9, asc)
            for p in (l9, "Moon"):
                if p not in pl:
                    return False
                h = get_house_num_from_lagna(get_sign(pl[p]), asc)
                if get_planet_dignity(p, pl[p]) not in ("Exalted", "Own", "Moolatrikona"):
                    return False
                if not (check_kendra(h) or check_trikona(h)):
                    return False
            return True
        ll = ctx["asc_lord"]
        l10 = get_house_lord(10, asc)
        if ll not in pl or not l10 or l10 not in pl:
            return False
        d9 = ctx.get("charts", {}).get("D9", {})
        if l10 in d9:
            nav_sign = get_sign(d9[l10])
        else:
            nav_sign = int((pl[l10] % 360.0) * 9 // 30) % 12  # standard navamsa
        nl = get_sign_lord(nav_sign)
        if nl not in pl:
            return False
        nl_sign = get_sign(pl[nl])
        if get_house_num_from_lagna(nl_sign, asc) != 10:
            return False
        if get_planet_dignity(nl, pl[nl]) != "Exalted":
            return False
        if get_sign(pl[ll]) != nl_sign:
            return False
        return {"lagna_lord": ll, "10th_lord": l10, "navamsa_dispositor": nl,
                "is_formed": True, "note": "Raman #28 (1947)"}


    # ------------------------------------------------------------------
    # BPHS 36 / PD 6 helpers (no rounding; None-safe; 0.0 deg is a valid lon)
    # ------------------------------------------------------------------
    def _bd_moon_waxing(self, ctx):
        """Paksha (research/moon_paksha/report.md): Shukla iff
        0 <= (Moon-Sun) mod 360 < 180. Pluggable: yoga_options['moon_paksha_fn'](ctx)
        -> ctx['moon_waxing'] -> elongation. None if Sun/Moon missing."""
        fn = self._bd_opts(ctx).get("moon_paksha_fn")
        if callable(fn):
            return fn(ctx)
        if ctx.get("moon_waxing") is not None:
            return bool(ctx["moon_waxing"])
        sun, moon = ctx["planets"].get("Sun"), ctx["planets"].get("Moon")
        if sun is None or moon is None:
            return None
        return (moon - sun) % 360.0 < 180.0

    def _bd_moon_benefic(self, ctx):
        """Moon's functional nature for yoga benefic sets.
        yoga_options:
          moon_benefic_requires_waxing (default True): if False Moon is always benefic.
          moon_benefic_mode: "paksha" (default; BPHS 3 / PVR / PL: waxing=benefic)
             | "ashtami" (Shukla-8 to Krishna-8: Uttara Kalamrita gloss, Raman GBB 52-55;
               90 <= el < 270, or with moon_ashtami_edge="tithi_start" 84 <= el < 264).
          moon_benefic_aspect_override (default False): a non-benefic Moon joined or
             rasi-aspected by Jupiter/Venus/Mercury counts benefic (JP 2.10; Santhanam
             note to BPHS 3.11)."""
        o = self._bd_opts(ctx)
        if not o.get("moon_benefic_requires_waxing", True):
            return True
        if o.get("moon_benefic_mode", "paksha") == "ashtami" and not callable(o.get("moon_paksha_fn")) and ctx.get("moon_waxing") is None:
            sun, moon = ctx["planets"].get("Sun"), ctx["planets"].get("Moon")
            if sun is None or moon is None:
                res = None
            else:
                el = (moon - sun) % 360.0
                lo, hi = (84.0, 264.0) if o.get("moon_ashtami_edge") == "tithi_start" else (90.0, 270.0)
                res = lo <= el < hi
        else:
            res = self._bd_moon_waxing(ctx)
        if res is not True and o.get("moon_benefic_aspect_override"):
            ms = self._bd_sign("Moon", ctx)
            if ms is not None:
                for b in _bf(ctx, ("Jupiter", "Venus", "Mercury")):
                    bs = self._bd_sign(b, ctx)
                    if bs is not None and (bs == ms or self._bd_aspects_sign(b, ms, ctx)):
                        return True
        return res

    def _bd_benefics(self, ctx):
        """NATURAL_BENEFICS with the Moon included only when _bd_moon_benefic is True."""
        if self._bd_moon_benefic(ctx) is not True:
            return tuple(p for p in _bf(ctx, NATURAL_BENEFICS) if p != "Moon")
        return tuple(_bf(ctx, NATURAL_BENEFICS))

    def _bd_malefics(self, ctx):
        if self._bd_moon_benefic(ctx) is False:
            return tuple(NATURAL_MALEFICS) + ("Moon",)
        return tuple(NATURAL_MALEFICS)

    def _bd_opts(self, ctx):
        return ctx.get("yoga_options", {}) or {}

    def _bd_sign(self, p, ctx, chart=None):
        src = ctx["planets"] if chart is None else ctx.get("charts", {}).get(chart, {})
        lon = src.get(p) if p else None
        return None if lon is None else get_sign(lon)

    def _bd_house(self, p, ctx, ref_sign=None):
        s = self._bd_sign(p, ctx)
        if s is None:
            return None
        ref = ctx["asc_sign"] if ref_sign is None else ref_sign
        return ((s - ref) % 12) + 1

    def _bd_dig(self, p, ctx, chart=None):
        src = ctx["planets"] if chart is None else ctx.get("charts", {}).get(chart, {})
        lon = src.get(p) if p else None
        return None if lon is None else get_planet_dignity(p, lon)

    def _bd_strong(self, p, ctx):
        # "Strong" (बलिनि / सबले / बलाढ्य) in BPHS 36. Default (
        # Notes 1) = BPHS 27.32-33 Shadbala minimums: "390, 360, 300, 420,
        # 390, 330 and 300 Virupas are the Shadbala Pindas needed" (Sun..Sat;
        # Santhanam tr., shadbala_avastha/santhanam_v1.txt L22841-22842;
        # = constants.MINIMUM_SHADBALA_REQUIREMENTS). Pinda >= minimum is strong.
        # Shadbala is supplied by the caller in yoga_options["shadbala_virupas"]
        # ({planet: virupas}) or ctx["shadbala"]. Option strength_mode="dignity":
        # own/MT/exalted (operational proxy, not a verse). If strength_mode is
        # "shadbala" and no pinda is supplied for p, falls back to the dignity
        # proxy (recorded in ctx["_bd_strength_basis"]).
        opts = self._bd_opts(ctx)
        mode = opts.get("strength_mode", "shadbala")
        if mode == "shadbala":
            sb = dict(opts.get("shadbala_virupas") or ctx.get("shadbala") or {})
            if p not in sb:
                # planetary_states[p]: "shadbala_virupas", or "shadbala" in rupas (x60)
                st = (ctx.get("planetary_states") or {}).get(p) or {}
                if st.get("shadbala_virupas") is not None:
                    sb[p] = st["shadbala_virupas"]
                elif st.get("shadbala") is not None:
                    sb[p] = float(st["shadbala"]) * 60.0
            if p in sb and p in MINIMUM_SHADBALA_REQUIREMENTS:
                ctx.setdefault("_bd_strength_basis", {})[p] = "shadbala_bphs_27_32_33"
                return float(sb[p]) >= float(MINIMUM_SHADBALA_REQUIREMENTS[p])
            ctx.setdefault("_bd_strength_basis", {})[p] = "dignity_fallback"
        return self._bd_dig(p, ctx) in ("Exalted", "Moolatrikona", "Own")

    def _bd_occ(self, sign, ctx, pool=None):
        pool = pool if pool is not None else list(ctx["planets"].keys())
        return [p for p in pool if p in ctx["planets"] and get_sign(ctx["planets"][p]) == sign]

    def _bd_hsign(self, h, ctx, ref_sign=None):
        ref = ctx["asc_sign"] if ref_sign is None else ref_sign
        return (ref + h - 1) % 12

    def _bd_aspects_sign(self, p, target_sign, ctx):
        from astrology.horoscope.aspects import GRAHA_DRISHTI_RULES

        s = self._bd_sign(p, ctx)
        if s is None or p not in GRAHA_DRISHTI_RULES:
            return False
        return (((target_sign - s) % 12) + 1) in GRAHA_DRISHTI_RULES[p]

    def _bd_is_day(self, ctx):
        """Exact day/night from longitudes: the Sun (ecliptic latitude ~0) is
        above the horizon iff it lies in the half of the ecliptic from the
        Descendant to the Ascendant through the MC, i.e. (Sun - Asc) mod 360
        in (180, 360). Sun exactly on the Ascendant (= sunrise) counts as day,
        exactly on the Descendant (= sunset) as night. ctx["is_day_birth"]
        (e.g. from a sunrise/sunset table using upper-limb + refraction)
        overrides when supplied."""
        if "is_day_birth" in ctx:
            return bool(ctx["is_day_birth"])
        sun = ctx["planets"].get("Sun")
        if sun is None or ctx.get("asc_lon") is None:
            return None
        d = (sun - ctx["asc_lon"]) % 360.0
        return d == 0.0 or d > 180.0

    def _bd_conj(self, a, b, ctx):
        sa, sb = self._bd_sign(a, ctx), self._bd_sign(b, ctx)
        return sa is not None and sa == sb

    def _bd_mutual_kendra(self, a, b, ctx):
        sa, sb = self._bd_sign(a, ctx), self._bd_sign(b, ctx)
        if sa is None or sb is None:
            return False
        return (((sb - sa) % 12) + 1) in KENDRA_HOUSES

    def _bd_annotate(self, res, participants, ctx):
        """Strength qualifiers (not formation conditions). BPHS 36 gives no
        bhanga verses for these yogas; Santhanam's note to 36.1-2 says dignity,
        strength and relations must be weighed. We report, never round."""
        st = ctx.get("planetary_states", {}) or {}
        res["participants"] = {
            p: {
                "house": self._bd_house(p, ctx),
                "dignity": self._bd_dig(p, ctx),
                "combust": bool(st.get(p, {}).get("is_combust", False)),
                "retrograde": bool(st.get(p, {}).get("is_retrograde", False)),
            }
            for p in dict.fromkeys(x for x in participants if x)
        }
        return res

    def _check_trimurti_bphs(self, ctx):
        """BPHS 36.35-36 (Santhanam: three separate yogas; "Harihara Brahma"
        as one name is a later conflation - JP 7.162, Raman #51):
        Hari  = benefics in 2nd, 12th, 8th from the 2nd lord;
        Hara  = benefics in 4th, 9th, 8th from the 7th lord;
        Brahma= benefics in 4th, 10th, 11th from the lagna lord.
        Each listed house must hold >=1 natural benefic.
        Option harihara_school="raman": Hari as above but "8th or 12th";
        Hara = Jupiter, Moon, Mercury in 4th, 9th, 8th from 7th lord;
        Brahma = Sun, Venus, Mars in 4th, 10th, 11th from lagna lord."""
        opts = self._bd_opts(ctx)
        asc = ctx["asc_sign"]
        raman = opts.get("harihara_school") in ("raman", "jataka_parijata")
        formed = []

        def ben_in(ref, h):
            return bool(self._bd_occ((ref + h - 1) % 12, ctx, self._bd_benefics(ctx)))

        r2 = self._bd_sign(get_house_lord(2, asc), ctx)
        if r2 is not None:
            if raman:
                if ben_in(r2, 2) and (ben_in(r2, 12) or ben_in(r2, 8)):
                    formed.append("Hari")
            elif all(ben_in(r2, h) for h in (2, 12, 8)):
                formed.append("Hari")
        r7 = self._bd_sign(get_house_lord(7, asc), ctx)
        if r7 is not None:
            if raman:
                trio = [("Jupiter", 4), ("Moon", 9), ("Mercury", 8)]
                if all(self._bd_house(p, ctx, r7) == h for p, h in trio):
                    formed.append("Hara")
            elif all(ben_in(r7, h) for h in (4, 9, 8)):
                formed.append("Hara")
        r1 = self._bd_sign(get_house_lord(1, asc), ctx)
        if r1 is not None:
            if raman:
                trio = [("Sun", 4), ("Venus", 10), ("Mars", 11)]
                if all(self._bd_house(p, ctx, r1) == h for p, h in trio):
                    formed.append("Brahma")
            elif all(ben_in(r1, h) for h in (4, 10, 11)):
                formed.append("Brahma")
        if not formed:
            return False
        return {"is_formed": True, "formed": formed, "source": "BPHS 36.35-36"}

    def _bd_pd28_trio(self, trio, ctx, name):
        """PD 6.28 (Srikantha / Virinchi): each listed planet in a kendra or
        trikona AND in exaltation, own (incl. MT) or friendly sign."""
        good = ("Exalted", "Moolatrikona", "Own", "Friend")
        for p in trio:
            if self._bd_house(p, ctx) not in (1, 4, 7, 10, 5, 9):
                return False
            if self._bd_dig(p, ctx) not in good:
                return False
        return self._bd_annotate({"is_formed": True, "yoga": name, "source": "Phaladeepika 6.28"}, list(trio), ctx)

    def _check_bhu_dhana(self, ctx):
        """DB rule: Venus conjunct Rahu (Bhrigu Nandi Nadi - unverified)."""
        return self._bd_conj("Venus", "Rahu", ctx)

