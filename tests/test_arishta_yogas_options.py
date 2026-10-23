"""Arishta yogas: option and alternate branch tests (hand-constructed)."""
import sys, os
sys.path.insert(0, os.getcwd())
from astrology.yogas.engine import YogaVerifier

def L(s, d=10.0):
    return s * 30 + d

def run(name, p, asc, options=None, **kw):
    v = YogaVerifier(options=options); v.yogas = [{"name": name}]
    kw.setdefault("yoga_options", {"allow_unsourced_rules": True})  # DB-rule tests
    r = v.verify_chart(p, asc, **kw)
    return (r[0].get("strength_analysis", True)) if r else None

def method(mname, p, asc, options=None, **kw):
    """Call an undispatched method with the real verify_chart ctx."""
    v = YogaVerifier(options=options); v.yogas = [{"name": "x"}]
    box = {}
    v.check_library = lambda n, c: box.setdefault("ctx", c) and False
    v.verify_chart(p, asc, **kw)
    return getattr(v, mname)(box["ctx"])

P = {"Sun": L(1), "Moon": L(2), "Mars": L(4), "Mercury": L(1, 5), "Jupiter": L(6),
     "Venus": L(0, 9), "Saturn": L(10), "Rahu": L(3), "Ketu": L(9)}

# --- strength (BPHS 27.32-33) ---
def _ctx(ps):
    v = YogaVerifier(); box = {}
    v.yogas = [{"name": "x"}]; v.check_library = lambda n, c: box.__setitem__("ctx", c)
    v.verify_chart(P, L(0), planetary_states=ps)
    return v, box["ctx"]

def test_is_strong_thresholds():
    for pl, rupas in {"Sun": 6.5, "Moon": 6, "Mars": 5, "Mercury": 7, "Jupiter": 6.5, "Venus": 5.5, "Saturn": 5}.items():
        v, c = _ctx({pl: {"shadbala": rupas}})
        assert v._is_strong(pl, c) is True
        v, c = _ctx({pl: {"shadbala_virupas": rupas * 60 - 1}})
        assert v._is_strong(pl, c) is False
    # no Shadbala supplied: dignity fallback, recorded as provisional basis
    v, c = _ctx({})
    assert v._is_strong("Mercury", c) is False
    assert c["_bd_strength_basis"]["Mercury"] == "dignity_fallback"

# --- pravrajya war: BJ 15.2 option ---
P4 = {"Sun": L(0), "Moon": L(2, 1), "Mars": L(2, 2), "Mercury": L(2, 3), "Jupiter": L(2, 4),
      "Venus": L(1), "Saturn": L(6), "Rahu": L(5), "Ketu": L(11)}
def _sb():
    return {"Moon": {"shadbala": 6.5}, "Mars": {"shadbala": 6.0}, "Mercury": {"shadbala": 7.5},
            "Jupiter": {"shadbala": 9.0, "war_defeated": True}}

def test_pravrajya_war_bj_15_2_needs_aspect():
    # Gemini group; Saturn in Libra does not aspect Gemini (3/7/10 -> Sag, Aries, Cancer); Venus Taurus 7th->Scorpio
    assert run("hamsa pravrajya yoga", P4, L(0), planetary_states=_sb()) is None
    assert run("hamsa pravrajya yoga", P4, L(0), options={"pravrajya_war_mode": "bj_15_2"},
               planetary_states=_sb()) is not None
    p = dict(P4, Saturn=L(8))  # Saturn Sagittarius aspects Gemini (7th)
    assert run("hamsa pravrajya yoga", p, L(0), options={"pravrajya_war_mode": "bj_15_2"},
               planetary_states=_sb()) is None

def test_pravrajya_needs_four_strong():
    ps = _sb(); ps["Jupiter"].pop("war_defeated"); ps["Mercury"]["shadbala"] = 6.9  # < 7 rupas
    assert run("hamsa pravrajya yoga", P4, L(0), planetary_states=ps) is None
    assert run("hamsa pravrajya yoga", P4, L(0), options={"strength_mode": "dignity"}, planetary_states=ps) is None

# --- Saturn pravrajya, tirthakrit, diksha raja (BPHS 79.6-8, 79.14-15) ---
def test_shani_pravrajya_79_6():
    # Moon in Aries -> lord Mars in Cancer; Saturn in Libra aspects Cancer (10th); no other aspect on Cancer
    p = {"Sun": L(1), "Moon": L(0, 5), "Mars": L(3), "Mercury": L(1, 5), "Jupiter": L(4),
         "Venus": L(1, 9), "Saturn": L(6), "Rahu": L(5), "Ketu": L(11)}
    r = method("_check_shani_pravrajya", p, L(0))
    assert r and "BPHS 79.6" in r["branches"]

def test_shani_pravrajya_79_6_blocked_by_other_aspect():
    p = {"Sun": L(1), "Moon": L(0, 5), "Mars": L(3), "Mercury": L(1, 5), "Jupiter": L(11),
         "Venus": L(1, 9), "Saturn": L(6), "Rahu": L(5), "Ketu": L(11)}  # Jupiter Pisces aspects Cancer (5th)
    r = method("_check_shani_pravrajya", p, L(0))
    assert not r or "BPHS 79.6" not in r["branches"]

def test_shani_pravrajya_79_8_drekkana():
    # Moon at Taurus 25 -> 3rd drekkana = Capricorn (Saturn); Saturn in Scorpio aspects Taurus (7th)
    p = {"Sun": L(5), "Moon": L(1, 25), "Mars": L(5, 3), "Mercury": L(5, 5), "Jupiter": L(5, 8),
         "Venus": L(4), "Saturn": L(7), "Rahu": L(2), "Ketu": L(8)}
    r = method("_check_shani_pravrajya", p, L(0))
    assert r and "BPHS 79.8" in r["branches"]

def test_tirthakrit_79_14():
    # Aries lagna; Jupiter in Sagittarius (9th); Moon Sagittarius; Saturn Gemini aspects Sag (7th), Aries (11th? no)
    # Saturn in Cancer: 3rd->Virgo, 7th->Capricorn, 10th->Aries. Need Sag too -> Saturn in Virgo: 3rd Scorpio,7th Pisces,10th Gemini. Use Saturn in Gemini: 3rd Leo, 7th Sag, 10th Pisces -> lagna not aspected.
    # Choose lagna Pisces: 9th = Scorpio; Jupiter+Moon in Scorpio; Saturn in Taurus: 3rd Cancer, 7th Scorpio, 10th Aquarius -> no.
    # Saturn in Virgo: 3rd Scorpio, 7th Pisces, 10th Gemini -> Scorpio & Pisces both aspected.
    p = {"Sun": L(0), "Moon": L(7, 5), "Mars": L(1), "Mercury": L(0, 5), "Jupiter": L(7, 9),
         "Venus": L(1, 9), "Saturn": L(5), "Rahu": L(2), "Ketu": L(8)}
    assert method("_check_tirthakrit", p, L(11)) 
    assert not method("_check_tirthakrit", dict(p, Saturn=L(4)), L(11))

def test_diksha_raja_79_15():
    # Aries lagna; Saturn Sagittarius (9th); nobody aspects Sag
    p = {"Sun": L(0), "Moon": L(0, 5), "Mars": L(0, 7), "Mercury": L(0, 9), "Jupiter": L(1, 5),
         "Venus": L(1, 9), "Saturn": L(8), "Rahu": L(3), "Ketu": L(9)}
    assert method("_check_diksha_raja", p, L(0))
    assert not method("_check_diksha_raja", dict(p, Mars=L(2)), L(0))  # Mars Gemini aspects Sag (7th)

# --- Gulika houses option ---
def test_gulika_7th_option():
    ab = dict(P, Gulika=L(6, 3))
    assert run("gulika dosha", P, L(0), all_bodies=ab) is None
    assert run("gulika dosha", P, L(0), options={"gulika_houses": (1, 7)}, all_bodies=ab) is not None
    assert run("gulika dosha", P, L(0), all_bodies=dict(P, Gulika=L(9))) is None  # 10th favourable (25.71)
    assert run("gulika dosha", P, L(0), all_bodies=dict(P, Gulika=0.0)) is not None  # 0 deg Aries, 1st

# --- Kaal Sarp same-sign option ---
def test_kaalsarp_same_sign_breaks():
    p = {"Sun": L(1), "Moon": L(2), "Mars": L(3), "Mercury": L(1, 20), "Jupiter": L(4),
         "Venus": L(2, 20), "Saturn": L(0, 25), "Rahu": L(0, 15), "Ketu": L(6, 15)}
    assert run("kaal sarp yoga", p, L(0)) is not None
    assert run("kaal sarp yoga", p, L(0), options={"kaalsarp_mode": "same_sign_breaks"}) is None

# --- Jaimini daridra BPHS 29.32 option ---
def test_jaimini_daridra_bphs_29_32():
    ar = {"AL": L(0), "A7": L(5)}  # A7 6th from AL
    assert run("jaimini daridra yoga", P, L(0), options={"jaimini_daridra_mode": "bphs_29_32"}, arudhas=ar)
    ar = {"AL": L(0), "A7": L(6)}
    assert run("jaimini daridra yoga", P, L(0), options={"jaimini_daridra_mode": "bphs_29_32"}, arudhas=ar) is None

# --- Shrapit 0 deg ---
def test_shrapit_saturn_at_zero():
    p = dict(P, Saturn=0.0, Rahu=L(0, 20), Ketu=L(6, 20))
    assert run("shrapit yoga", p, L(0)) is not None

# --- Shashta: Garga option & any ---
def test_shashta_modes():
    p = dict(P, Jupiter=L(7))  # Aries lagna, Jupiter Scorpio = 8th
    assert run("shashta-varsha mrityu yoga", p, L(0)) is not None  # Garga Hora 1.7 default
    assert run("shashta-varsha mrityu yoga", p, L(0), options={"shashta_mode": "saravali_10_8"}) is None
    assert run("shashta-varsha mrityu yoga", p, L(0), options={"shashta_garga_houses": (6, 8, 12)}) is not None
    assert run("shashta-varsha mrityu yoga", p, L(0), options={"shashta_mode": "any"}) is not None

# --- pass 4: pluggable paksha, Hora Sara 5.49-5.51, Jataka Tattva pravrajya, Saravali 10.8 ---
def test_paksha_pluggable():
    p = dict(P, Sun=L(0, 10), Moon=L(5, 10))  # elongation 150 -> provisional shukla
    for asc in range(12):
        c = method("_paksha", p, L(asc))
        assert c == "shukla"
    assert method("_paksha", p, L(0), options={"paksha_fn": lambda ctx: "krishna"}) == "krishna"
    v = YogaVerifier(options={"paksha_fn": lambda ctx: None}); v.yogas = [{"name": "x"}]
    box = {}; v.check_library = lambda n, c: box.__setitem__("ctx", c)
    v.verify_chart(p, L(0))
    assert v._paksha(box["ctx"]) is None

def test_arishta_10_5_follows_paksha_fn():
    # Sun in house 10 (day), no other branch: krishna+day -> 10.5
    p = {"Sun": L(9), "Moon": L(2), "Mars": L(5), "Mercury": L(8), "Jupiter": L(7),
         "Venus": L(10), "Saturn": L(11), "Rahu": L(1), "Ketu": L(7)}
    r_k = method("_check_arishta_bhanga_kendra_shubha", p, L(0), options={"paksha_fn": lambda c: "krishna"})
    r_s = method("_check_arishta_bhanga_kendra_shubha", p, L(0), options={"paksha_fn": lambda c: "shukla"})
    bk = r_k["branches"] if r_k else []
    bs = r_s["branches"] if r_s else []
    assert "BPHS 10.5" in bk and "BPHS 10.5" not in bs

def test_arishta_hora_sara_5_49_trikona():
    # Aries lagna, Mars (L1) strong in 5th (Leo): BPHS 10.4 no (not kendra), HS 5.49 yes
    p = {"Sun": L(2), "Moon": L(2, 20), "Mars": L(4), "Mercury": L(2, 5), "Jupiter": L(5),
         "Venus": L(1), "Saturn": L(7), "Rahu": L(10), "Ketu": L(4)}
    ps = {"Mars": {"shadbala": 6.0}}
    o = {"arishta_bhanga_10_5": False}
    r0 = method("_check_arishta_bhanga_kendra_shubha", p, L(0), options=o, planetary_states=ps)
    r1 = method("_check_arishta_bhanga_kendra_shubha", p, L(0), options=dict(o, arishta_hora_sara=True), planetary_states=ps)
    assert not r0 or "BPHS 10.4" not in r0["branches"]
    assert "Hora Sara 5.49" in r1["branches"]

def test_pravrajya_jataka_tattva_saturn_alone_denies():
    # Moon Gemini -> lord Mercury in Gemini; Saturn in Sagittarius aspects Gemini; nobody else
    ps = _sb(); ps["Jupiter"].pop("war_defeated")
    p = dict(P4, Saturn=L(8), Venus=L(5), Sun=L(5, 20))
    assert run("hamsa pravrajya yoga", p, L(0), planetary_states=ps) is not None
    assert run("hamsa pravrajya yoga", p, L(0), options={"pravrajya_jataka_tattva": True},
               planetary_states=ps) is None

def test_saravali_10_8_label_and_alias():
    import inspect
    src = inspect.getsource(YogaVerifier._check_shashta_varsha_mrityu)
    assert "Saravali 10.8" in src
    assert YogaVerifier._ARISHTA_DEFAULT_OPTIONS["shashta_mode"] == "garga_1_7"

# --- pass 5 ---
def _br(r):
    return r["branches"] if r else []

def test_moon_nature_modes():
    p = dict(P, Sun=L(0, 0), Moon=L(2, 25))  # elongation 85
    m = lambda o: method("_moon_benefic_cls", p, L(0), options=o)  # noqa: E731
    assert m(None) is True and m({"moon_nature_mode": "ashtami_90"}) is False
    assert m({"moon_nature_mode": "ashtami_tithi"}) is True
    p2 = dict(P, Sun=L(0, 0), Moon=L(6, 20))  # elongation 200
    assert method("_moon_benefic_cls", p2, L(0)) is False
    assert method("_moon_benefic_cls", p2, L(0), options={"moon_nature_mode": "ashtami_90"}) is True

C109 = {"Sun": L(7, 25), "Mars": L(7, 5), "Saturn": L(7, 15), "Venus": L(6, 10), "Jupiter": L(8, 20),
        "Mercury": L(8, 5), "Moon": L(8, 12), "Rahu": L(2), "Ketu": L(8, 1)}

def test_bphs_10_9_and_nodes_option():
    f = "_check_arishta_bhanga_kendra_shubha"
    assert "BPHS 10.9" in _br(method(f, C109, L(0)))
    # literal default: Ketu (not hemmed) does not block; the quantified mode does
    assert "BPHS 10.9" in _br(method(f, C109, L(0), options={"arishta_10_9_nodes": True}))
    assert "BPHS 10.9" not in _br(method(f, C109, L(0), options={"arishta_10_9_nodes": True,
                                                                "arishta_10_9_mode": "all_quantified"}))
    assert "BPHS 10.9" not in _br(method(f, C109, L(0), options={"arishta_bphs_10_9": False}))
    # waning Moon becomes a malefic that is not hemmed
    p = dict(C109, Moon=L(3, 12))
    assert "BPHS 10.9" in _br(method(f, p, L(0)))
    assert "BPHS 10.9" not in _br(method(f, p, L(0), options={"arishta_10_9_mode": "pvr"}))

def test_jb_16_12_13_14_nakshatra_pada():
    f = "_check_arishta_bhanga_kendra_shubha"
    p = dict(P, Moon=98.0, Jupiter=L(9, 5))  # Pushya pada 2, Cancer, house 4, Jupiter 7th aspect
    on = _br(method(f, p, L(0), options={"arishta_moon_bhanga": True}))
    assert {"JB 16.13", "JB 16.14"} <= set(on)
    assert "JB 16.12" not in on  # conjunctive default: not vargottama/full
    dis = _br(method(f, p, L(0), options={"arishta_moon_bhanga": True, "jb_16_12_mode": "disjunctive"}))
    assert "JB 16.12 (nakshatra)" in dis
    assert "JB 16.13" not in _br(method(f, p, L(0)))
    p3 = dict(p, Moon=101.0)  # Pushya pada 3? 100-103.33 -> pada 3
    assert "JB 16.13" in _br(method(f, p3, L(0), options={"arishta_moon_bhanga": True}))
    p4 = dict(p, Moon=104.0)  # pada 4 -> no 16.13
    assert "JB 16.13" not in _br(method(f, p4, L(0), options={"arishta_moon_bhanga": True}))

def test_jb_16_9a():
    p = {"Moon": L(0, 10), "Jupiter": L(9), "Mercury": L(11, 5), "Venus": L(11, 15), "Sun": L(11, 20),
         "Saturn": L(10), "Mars": L(4), "Rahu": L(2), "Ketu": L(8)}
    r = method("_check_arishta_bhanga_kendra_shubha", p, L(0), options={"arishta_moon_bhanga": True})
    assert "JB 16.9a / Saravali 11.15" in _br(r)
    p2 = dict(p, Saturn=L(1))
    r2 = method("_check_arishta_bhanga_kendra_shubha", p2, L(0), options={"arishta_moon_bhanga": True})
    assert "JB 16.9a / Saravali 11.15" not in _br(r2)

def test_sc_11_5_strict():
    p = {"Jupiter": L(3, 10), "Sun": L(5), "Mars": L(5, 20), "Saturn": L(5, 25), "Rahu": L(2),
         "Ketu": L(8), "Moon": L(6), "Mercury": L(5, 5), "Venus": L(4, 10)}
    o = {"arishta_sc_11": True}
    ps = {"Jupiter": {"shadbala": 7.0}}
    f = "_check_arishta_bhanga_kendra_shubha"
    assert "SC 11.5" in _br(method(f, p, L(0), options=o, planetary_states=ps))
    assert "SC 11.5" not in _br(method(f, p, L(0), options=o, planetary_states={"Jupiter": {"shadbala": 6.0}}))
    p2 = dict(p, Saturn=L(0, 25))  # Saturn Aries aspects Cancer by 4th? (3/7/10 -> Gemini, Libra, Capricorn) no
    p3 = dict(p, Mars=L(0, 25))  # Mars Aries 4th aspect -> Cancer
    assert "SC 11.5" not in _br(method(f, p3, L(0), options=o, planetary_states=ps))

def test_pravrajya_pd_27_2_tenth_lord():
    ps = _sb(); ps["Jupiter"].pop("war_defeated")
    # Cancer lagna: 10th = Aries, lord Mars (in the Gemini group)
    assert run("hamsa pravrajya yoga", P4, L(3), planetary_states=ps) is not None
    assert run("shakti pravrajya yoga", P4, L(3), planetary_states=ps) is None
    o = {"pravrajya_pd_27_2": True}
    assert run("hamsa pravrajya yoga", P4, L(3), options=o, planetary_states=ps) is None
    r = run("shakti pravrajya yoga", P4, L(3), options=o, planetary_states=ps)
    assert r and r["order"] == "raktavastra" and r["order_source"].startswith("PD 27.2")

def test_pravrajya_order_label():
    ps = _sb(); ps["Jupiter"].pop("war_defeated")
    r = run("hamsa pravrajya yoga", P4, L(0), planetary_states=ps)
    assert r["order"] == "yati" and r["orders_by_text"]["bj_15_1"] == "bhikshu"

def test_jt_krura_shashtyamsha():
    ps = _sb(); ps["Jupiter"].pop("war_defeated")
    p = dict(P4, Moon=L(2, 0.2), Rahu=L(2, 5.2), Ketu=L(8, 5.2))
    v = YogaVerifier()
    assert v._shashtyamsha_index(L(2, 0.2)) == 1 and v._is_krura_shashtyamsha(L(2, 5.2))
    assert v._shashtyamsha_index(L(1, 0.2)) == 60  # even sign reversed
    assert run("hamsa pravrajya yoga", p, L(0), planetary_states=ps) is not None
    assert run("hamsa pravrajya yoga", p, L(0), options={"pravrajya_jataka_tattva": True},
               planetary_states=ps) is None
    p2 = dict(p, Rahu=L(2, 1.2))  # part 3 Deva (benefic) -> not relinquished
    assert run("hamsa pravrajya yoga", p2, L(0), options={"pravrajya_jataka_tattva": True},
               planetary_states=ps) is not None

def test_pd_25_30_gulika_lord():
    r = run("gulika dosha", P, L(0), all_bodies=dict(P, Gulika=0.0))
    assert r["gulika_lord"] == "Mars" and r["pd_25_30"]["kendra_trikona"] is True
    assert r["pd_25_30"]["favourable"] is True

def test_hora_sara_24_50():
    p = dict(P, Saturn=L(9, 10), Moon=L(0, 20), Mars=L(3))
    r = method("_check_hora_sara_sannyasa", p, L(0), planetary_states={"Saturn": {"shadbala": 5.0}})
    assert "Hora Sara 24.50" in _br(r)
    # without Shadbala, Saturn in own sign passes only via the provisional dignity fallback
    v = YogaVerifier(); v.yogas = [{"name": "x"}]; box = {}
    v.check_library = lambda n, c: box.setdefault("ctx", c) and False
    v.verify_chart(p, L(0))
    c = box["ctx"]; c["_bd_strength_basis"] = {}
    assert v._check_hora_sara_sannyasa(c)
    assert c["_bd_strength_basis"]["Saturn"] == "dignity_fallback"
    low = method("_check_hora_sara_sannyasa", p, L(0), planetary_states={"Saturn": {"shadbala": 4.0}})
    assert not low
