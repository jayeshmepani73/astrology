NEECH = '''    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False,
                            include_self_in_kendra=False,
                            include_pd_7_28_aspect=False,
                            include_jp_7_14=False):
        """
        Neechabhanga - Phaladeepika 7.26, 7.27, 7.29 (Sastri 1950, library OCR);
        Jataka Parijata 7.13 (Sastri Vol I, library OCR). No verse in BPHS.
        Default tree (debilitated graha Sun..Saturn; nodes excluded):
          R1 lord of the debilitation sign in a kendra from Lagna or Moon (PD 7.26/7.29, JP 7.13)
          R2 lord of the planet's exaltation sign in a kendra from Lagna or Moon (same)
          (PD 7.27 "kendre": both lords in kendra - implied by R1/R2, kept as
           grade only; the earlier "mutual kendra" reading was removed after
           red-team C-1. Sastri's English says "mutually"; not coded.)
        Options (all off by default; labelled extensions):
          include_pd_7_28_aspect - debilitated planet aspected by its sign lord
            (PD 7.28; red-team C-2: general raja-yoga verse, extension).
          include_exalted_here_variant - planet exalted in that sign in kendra
            (PD 7.26 translator note "according to some"; red-team C-3).
          include_self_in_kendra - the debilitated planet itself in kendra
            (translator note, not verse).
          include_jp_7_14 - lord of the debilitated planet's navamsa in
            kendra/trikona AND (Janma lagna movable OR L1 in a movable-sign
            navamsa) (JP 7.14, Sastri Vol I).
        """
        from astrology.constants import EXALTATION_SIGNS
        from astrology.horoscope.aspects import get_aspects_to_planet as _asp
        pl = ctx["planets"]
        asc = ctx["asc_sign"]
        moon = pl.get("Moon")
        refs = [asc] + ([get_sign(moon)] if moon is not None else [])

        def in_kendra(p):
            if p not in pl:
                return False
            s = get_sign(pl[p])
            return any(((s - r) % 12) + 1 in [1, 4, 7, 10] for r in refs)

        exalts_here = {v: k for k, v in EXALTATION_SIGNS.items() if k not in ("Rahu", "Ketu")}
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p not in pl or get_planet_dignity(p, pl[p]) != "Debilitated":
                continue
            s = get_sign(pl[p])
            deb_lord = get_sign_lord(s)
            ex_lord = get_sign_lord(EXALTATION_SIGNS[p])
            if in_kendra(deb_lord) or in_kendra(ex_lord):
                return True
            if include_pd_7_28_aspect and deb_lord != p and deb_lord in _asp(p, pl):
                return True
            if include_exalted_here_variant and in_kendra(exalts_here.get(s)):
                return True
            if include_self_in_kendra and in_kendra(p):
                return True
            if include_jp_7_14:
                nl = get_sign_lord(self._vsign(pl[p], "D9"))
                l1 = get_house_lord(1, asc)
                if nl in pl and self._hn(ctx, nl) in (1, 4, 5, 7, 9, 10):
                    l1_mov = l1 in pl and self._vsign(pl[l1], "D9") in MOVABLE_SIGNS
                    if asc in MOVABLE_SIGNS or l1_mov:
                        return True
        return False
'''

HELPERS = '''    @staticmethod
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
        if p in ("Jupiter", "Venus", "Mercury"):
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

'''


def trimurti(name, ref_house, houses, doc):
    return f'''    def {name}(self, ctx, school="bphs"):
        """
        {doc}
        BPHS 36.35-36 (Santhanam, library OCR): benefics occupy each of the
        houses {houses} counted from the sign of the lord of house {ref_house}.
        school="jataka_parijata": JP 7.162 (Sastri Vol I) - see _JP_TRIMURTI.
        Benefic test is pluggable (_is_benefic; Moon by paksha).
        """
        pl = ctx["planets"]
        lord = get_house_lord({ref_house}, ctx["asc_sign"])
        if not lord or lord not in pl:
            return False
        ref = get_sign(pl[lord])
        if school == "jataka_parijata":
            grahas, hs = self._JP_TRIMURTI[{ref_house}]
            for g, h in zip(grahas, hs):
                if g is None:
                    continue
                if g not in pl or self._hn(ctx, g, ref) != h:
                    return False
            if grahas[0] is None:  # Hari in JP = benefics, as BPHS
                school = "bphs"
            else:
                return True
        for h in {houses}:
            t = (ref + h - 1) % 12
            if not any(get_sign(l) == t and self._is_benefic(ctx, q) for q, l in pl.items()):
                return False
        return True
'''


ARGALA = '''    # ---------------- Argala family (JUS 1.1 argala sutras; Rangacharya) ----------------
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
        Subhargala - JUS 1.3.23 "shubhargale dhanasamriddhih" (sutra quoted in
        Rangacharya, Argala Application 1); formation rules per Rangacharya
        (modern): from any aspecting planet (order >= min_order), at least one
        unobstructed argala of any category (see _argala_formed).
        school="legacy_lagna": old code - a benefic in 2/4/11 from Lagna.
        """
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
                           strict_vacant=False, rahu_spoils=True):
        """Poornargala - Rangacharya, Lessons in Jaimini Astrology 4 (modern;
        no Arsha verse names it - searched BPHS, JUS, PD, JP, Saravali, HS):
        Yogada (A.P. order >= 4) in a movable sign with all three primary
        argalas (2, 4, 11) unobstructed."""
        return self._argala_named(ctx, MOVABLE_SIGNS, 3, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_tripadargala(self, ctx, min_order=4, reverse_even="also",
                            strict_vacant=False, rahu_spoils=True):
        """Tripadargala - Rangacharya Lesson 4 (modern): Yogada in a fixed sign
        with at least two unobstructed primary argalas."""
        return self._argala_named(ctx, FIXED_SIGNS, 2, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_ardhargala(self, ctx, min_order=4, reverse_even="also",
                          strict_vacant=False, rahu_spoils=True):
        """Ardhargala - Rangacharya Lesson 4 (modern): Yogada in a dual sign
        with at least one unobstructed primary argala."""
        return self._argala_named(ctx, DUAL_SIGNS, 1, min_order, reverse_even, strict_vacant, rahu_spoils)

    def _check_padargala(self, ctx, min_order=4, reverse_even="also",
                         strict_vacant=False, rahu_spoils=True, school="rangacharya"):
        """Padargala - Rangacharya Lesson 4 (modern): from a Yogada, a benefic
        (or exalted malefic) in the 5th or 9th with the other trine vacant.
        school="legacy_ak": old code - any planet in 2/4/11 from AK."""
        if school == "legacy_ak":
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
'''

JR = '''    def _check_jaimini_rajayoga(self, ctx, mode="all", occupation_counts=False,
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
'''

AKPK = '''    def _check_jaimini_ak_pk(self, ctx, school="bphs_39_3"):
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
'''

PARIJ_OLD = """        cands = [get_sign_lord(get_sign(pl[d1]))]
        d9 = ctx.get("charts", {}).get("D9", {})
        nav = get_sign(d9[d1]) if d1 in d9 else int((pl[d1] % 360.0) * 9 // 30) % 12
        cands.append(get_sign_lord(nav))"""
PARIJ_NEW = """        d2 = get_sign_lord(get_sign(pl[d1]))
        cands = [d2]
        # JP 7.156 (Sastri Vol I): "the lord of the Navamsa occupied by the lord
        # of the secondly found Rasi" = navamsa lord of D2 (default).
        # navamsa_of="D1": earlier reading of Sanskrit "tad-amsha-natha".
        src = d1 if navamsa_of == "D1" else d2
        if src in pl:
            d9 = ctx.get("charts", {}).get("D9", {})
            nav = get_sign(d9[src]) if src in d9 else self._vsign(pl[src], "D9")
            cands.append(get_sign_lord(nav))"""


def f20(src, rm, s1):
    src = rm(src, "_check_neechabhanga", NEECH)
    src = s1(
        src,
        "    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False,",
        HELPERS
        + "    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False,",
    )
    src = s1(src, "use_placement=True):", "use_placement=False):")
    return src


def f21(src, rm, s1):
    src = src.replace("class YogaVerifier", "class YogaVerifier", 1)
    src = rm(
        src,
        "_check_brahma_trimurti",
        trimurti("_check_brahma_trimurti", 1, "(4, 10, 11)", "Brahma (Trimurti)."),
    )
    src = rm(
        src,
        "_check_hari_trimurti",
        trimurti("_check_hari_trimurti", 2, "(2, 12, 8)", "Hari (Trimurti)."),
    )
    src = rm(
        src, "_check_hara", trimurti("_check_hara", 7, "(4, 9, 8)", "Hara (Trimurti).")
    )
    src = s1(
        src,
        '    def _check_brahma_trimurti(self, ctx, school="bphs"):',
        """    # JP 7.162: Hari = benefics 2/12/8 from L2; Hara = Jupiter, Moon, Mercury
    # in 4/9/8 from L7; Brahma = Sun, Venus, Mars in 4/10/11 from L1.
    _JP_TRIMURTI = {
        2: ((None, None, None), (2, 12, 8)),
        7: (("Jupiter", "Moon", "Mercury"), (4, 9, 8)),
        1: (("Sun", "Venus", "Mars"), (4, 10, 11)),
    }

    def _check_brahma_trimurti(self, ctx, school="bphs"):""",
    )
    return src


def f22(src, rm, s1):
    for n in (
        "_check_subhargala",
        "_check_poornargala",
        "_check_tripadargala",
        "_check_ardhargala",
        "_check_padargala",
    ):
        s, e = __import__("apply_helpers").span(src, n)
        src = src[:s] + src[e:]
    src = s1(
        src,
        '    def _check_argala(self, ctx, from_point="Lagna", nature="Benefic"):',
        ARGALA
        + '\n    def _check_argala(self, ctx, from_point="Lagna", nature="Benefic"):',
    )
    return src


def f23(src, rm, s1):
    src = rm(src, "_check_jaimini_rajayoga", JR)
    src = rm(src, "_check_jaimini_ak_pk", AKPK)
    src = s1(
        src,
        """        p1 = k.get(k1_name)
        p2 = k.get(k2_name)
        if not p1 or not p2:
            return False""",
        """        p1 = k.get(k1_name)
        p2 = k.get(k2_name)
        if p1 not in ctx["planets"] or p2 not in ctx["planets"]:
            return False""",
    )
    src = s1(
        src,
        "    def _check_parijata_classic(self, ctx, allow_own_sign=False):",
        '    def _check_parijata_classic(self, ctx, allow_own_sign=False, navamsa_of="D2"):',
    )
    src = s1(src, PARIJ_OLD, PARIJ_NEW)
    src = rm(
        src,
        "_check_hari_specific",
        '''    def _check_hari_specific(self, ctx):
        """Unconfirmed rule kept (no source found): Venus in kendra from L2 and
        L11 conjunct Venus. Fix: missing planets -> False (was longitude 0)."""
        pl = ctx["planets"]
        l2 = get_house_lord(2, ctx["asc_sign"])
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l2 not in pl or "Venus" not in pl or l11 not in pl:
            return False
        if self._hn(ctx, "Venus", get_sign(pl[l2])) in (1, 4, 7, 10):
            return is_conjunct(l11, "Venus", pl)
        return False''',
    )
    src = rm(
        src,
        "_check_hara_specific",
        '''    def _check_hara_specific(self, ctx):
        """Unconfirmed rule kept (no source found): L7 and L9 in kendra/trikona
        from L10. Fix: missing planets -> False (was longitude 0)."""
        pl = ctx["planets"]
        a = ctx["asc_sign"]
        l10, l7, l9 = (get_house_lord(h, a) for h in (10, 7, 9))
        if any(p not in pl for p in (l10, l7, l9)):
            return False
        r = get_sign(pl[l10])
        good = (1, 4, 5, 7, 9, 10)
        return self._hn(ctx, l7, r) in good and self._hn(ctx, l9, r) in good''',
    )
    return src


FIXES = [
    ("C20_neechabhanga_redteam_helpers_moon_paksha", f20),
    ("C21_trimurti_bphs_jp_options", f21),
    ("C22_argala_family_rangacharya", f22),
    ("C23_jaimini_vargas_akpk_parijata_jp_guards", f23),
]
