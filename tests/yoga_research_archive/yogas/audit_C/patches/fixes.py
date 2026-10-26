# Each fix: (tag, fn(src, replace_method, sub1) -> src)
KT = "[1, 4, 7, 10]"


def f_viparita(src, rm, s1):
    src = s1(
        src,
        """        if n == "harsha yoga":
            return self._check_vipareeta_raja(6, ctx)""",
        """        if n == "harsha yoga":
            return self._check_viparita_named(6, ctx)""",
    )
    src = s1(
        src,
        """        if n == "sarala yoga":
            return self._check_vipareeta_raja(8, ctx)""",
        """        if n == "sarala yoga":
            return self._check_viparita_named(8, ctx)""",
    )
    src = s1(
        src,
        """        if n == "vimala yoga":
            return self._check_vipareeta_raja(12, ctx)""",
        """        if n == "vimala yoga":
            return self._check_viparita_named(12, ctx)""",
    )
    src = s1(
        src,
        """    def _check_vipareeta_raja(self, l_house, ctx):""",
        '''    def _check_viparita_named(self, l_house, ctx):
        """
        Harsha (6), Sarala (8), Vimala (12) - Phaladeepika 6.57 (as cited
        in audit_C); Raman, 300 Combinations (1947) #109-111.
        Rule (default): lord of the given dusthana occupies 6th, 8th or 12th
        from Lagna. Missing lord -> False (no 0.0 default).
        """
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord or lord not in ctx["planets"]:
            return False
        h = get_house_num_from_lagna(get_sign(ctx["planets"][lord]), ctx["asc_sign"])
        return h in [6, 8, 12]

    def _check_vipareeta_raja(self, l_house, ctx):''',
    )
    return src


NEECHA = '''    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False):
        """
        Neechabhanga - Phaladeepika 7.26-7.29, Jataka Parijata 7.13.
        (No neechabhanga verse in BPHS - see audit_C.md.)
        A debilitated graha (Sun..Saturn; nodes excluded) has its fall cancelled if:
          R1 lord of the debilitation sign is in a kendra from Lagna or Moon (PD 7.26/7.29, JP 7.13)
          R2 lord of the planet's EXALTATION sign is in a kendra from Lagna or Moon (PD 7.26/7.29, JP 7.13)
          R3 those two lords are in mutual kendras (PD 7.27)
          R4 the debilitated planet is aspected by its sign lord (PD 7.28)
        Option include_exalted_here_variant: the planet exalted in the
        debilitation sign in kendra ("according to some" - translator note).
        """
        from astrology.constants import EXALTATION_SIGNS
        from astrology.horoscope.aspects import get_aspects_to_planet as _asp
        pl = ctx["planets"]
        moon = pl.get("Moon")
        refs = [ctx["asc_sign"]] + ([get_sign(moon)] if moon is not None else [])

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
            if deb_lord in pl and ex_lord in pl and deb_lord != ex_lord:
                d = ((get_sign(pl[ex_lord]) - get_sign(pl[deb_lord])) % 12) + 1
                if d in [1, 4, 7, 10]:
                    return True
            if deb_lord != p and deb_lord in _asp(p, pl):
                return True
            if include_exalted_here_variant and in_kendra(exalts_here.get(s)):
                return True
        return False
'''


def f_neecha(src, rm, s1):
    return rm(src, "_check_neechabhanga", NEECHA)


KK = '''    def _check_kendra_kona_rajayoga(self, ctx):
        """
        Kendra-Kona Rajayoga - BPHS 34.11-13, 34.15 (Santhanam).
        Kendra lord (1,4,7,10) and trikona lord (1,5,9) related by:
          exchange, conjunction, full mutual graha drishti, or the trikona lord
          placed in a kendra / kendra lord in a trikona (34.11-12).
        34.13: one planet owning a kendra AND a trikona (yogakaraka) suffices.
        34.15: a lord that also owns 6/8/12 does not confer the yoga by
          relation alone (Lagna lord exempt).
        """
        from astrology.utils import SIGN_LORDS
        asc = ctx["asc_sign"]
        pl = ctx["planets"]
        lords = {h: get_house_lord(h, asc) for h in range(1, 13)}
        evil = {lords[h] for h in (6, 8, 12)}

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
                hk = get_house_num_from_lagna(sk, asc)
                ht = get_house_num_from_lagna(st, asc)
                if ht in (4, 7, 10) or hk in (5, 9):
                    return True
        return False
'''


def f_kk(src, rm, s1):
    return rm(src, "_check_kendra_kona_rajayoga", KK, occ=-1)


DK = '''    def _check_dharma_karmadhipati(self, ctx):
        """
        Dharma-Karmadhipati - BPHS 34.11, 39.37; Raman 300 Comb.
        9th and 10th lords: same planet, conjunction, full mutual aspect, or
        exchange. (The former 'mutual kendra/trikona from lagna' test was not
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
        return SIGN_LORDS[s9] == l10 and SIGN_LORDS[s10] == l9
'''


def f_dk(src, rm, s1):
    return rm(src, "_check_dharma_karmadhipati", DK)


GAURI = '''    def _check_gauri(self, ctx, school="raman_primary"):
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
'''


def f_gauri(src, rm, s1):
    return rm(src, "_check_gauri", GAURI)


RAMAN_SPECIFIC = '''    def _hn(self, ctx, p, ref_sign=None):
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
'''


def f_shiva(src, rm, s1):
    return rm(src, "_check_shiva_yoga_raj", RAMAN_SPECIFIC)


INDRA = '''    def _check_indra_yoga(self, ctx):
        """Indra Yoga - Raman 300 Comb. (1947) #66: lords of 5 and 11
        interchange houses and the Moon is in the 5th."""
        a = ctx["asc_sign"]
        l5, l11 = get_house_lord(5, a), get_house_lord(11, a)
        if l5 == l11:
            return False
        return (self._hn(ctx, l5) == 11 and self._hn(ctx, l11) == 5
                and self._hn(ctx, "Moon") == 5)
'''


def f_indra(src, rm, s1):
    return rm(src, "_check_indra_yoga", INDRA)


BRAHMA = '''    def _check_brahma_specific(self, ctx):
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
'''


def f_brahma(src, rm, s1):
    return rm(src, "_check_brahma_specific", BRAHMA)


def f_subhapada(src, rm, s1):
    return rm(
        src,
        "_check_subhapada",
        '''    def _check_subhapada(self, ctx):
        """Subhapada (source unverified): L1, L4, L9 all in exaltation/own/MT.
        Fix: dignity string is "Own" (was "Own Sign"); missing lord -> False."""
        a = ctx["asc_sign"]
        pl = ctx["planets"]
        ps = [get_house_lord(h, a) for h in (1, 4, 9)]
        if any(p not in pl for p in ps):
            return False
        return all(get_planet_dignity(p, pl[p]) in ("Exalted", "Own", "Moolatrikona") for p in ps)
''',
    )


PARIJATA = '''    def _check_parijata_classic(self, ctx, allow_own_sign=False):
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
        cands = [get_sign_lord(get_sign(pl[d1]))]
        d9 = ctx.get("charts", {}).get("D9", {})
        nav = get_sign(d9[d1]) if d1 in d9 else int((pl[d1] % 360.0) * 9 // 30) % 12
        cands.append(get_sign_lord(nav))
        good = {"Exalted"} | ({"Own", "Moolatrikona"} if allow_own_sign else set())
        for c in cands:
            if c not in pl:
                continue
            h = get_house_num_from_lagna(get_sign(pl[c]), asc)
            if check_kendra(h) or check_trikona(h) or get_planet_dignity(c, pl[c]) in good:
                return True
        return False
'''


def f_parijata(src, rm, s1):
    src = rm(src, "_check_parijata_classic", PARIJATA)
    src = rm(
        src,
        "_check_parijata_yoga",
        '''    def _check_parijata_yoga(self, ctx):
        """Same yoga as 'parijata yoga (parashara)': JP 7.156 (see there)."""
        return self._check_parijata_classic(ctx)
''',
    )
    return src


JAI = '''    def _special_lagna_signs(self, ctx):
        sl = ctx.get("special_lagnas", {}) or {}
        hl = sl.get("Hora Lagna", sl.get("HL"))
        gl = sl.get("Ghati Lagna", sl.get("Ghatika Lagna", sl.get("GL")))
        if hl is None or gl is None:
            return None
        return ctx["asc_sign"], get_sign(hl), get_sign(gl)

    def _check_jaimini_rajayoga(self, ctx, mode="all", occupation_counts=False):
        """
        Jaimini Rajayoga - JUS 1.3.24; BPHS 39.12 (Santhanam).
        One graha, by Jaimini rashi drishti, aspects Janma, Hora and Ghatika
        Lagna (mode="all", default). mode="any": BPHS 39.12 English reading
        (lagna OR HL OR GL). occupation_counts: treat occupation as influence
        (not in the text; off by default). The old karaka-pair fallback was
        removed: those are separate yogas (ak-amk etc.).
        Accepts "Ghati Lagna" and "Ghatika Lagna" keys.
        """
        from astrology.horoscope.aspects import get_rashi_aspects
        sig = self._special_lagna_signs(ctx)
        if sig is None:
            return False
        for p, lon in ctx["planets"].items():
            s = get_sign(lon)
            cov = set(get_rashi_aspects(s)) | ({s} if occupation_counts else set())
            hits = [t in cov for t in sig]
            if (all(hits) if mode == "all" else any(hits)):
                return True
        return False
'''


def f_jaimini(src, rm, s1):
    src = rm(src, "_check_jaimini_rajayoga", JAI)
    src = rm(
        src,
        "_check_parama_raja",
        '''    def _check_parama_raja(self, ctx):
        """Dispatched 'parama raja (jaimini)': same JUS 1.3.24 rule."""
        return self._check_jaimini_rajayoga(ctx)
''',
        occ=-1,
    )
    return src


SENA = '''    def _check_senadhipa(self, ctx, refs=("AK", "AL", "Lagna"), need_both=True):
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
'''


def f_sena(src, rm, s1):
    return rm(src, "_check_senadhipa", SENA)


def f_missing(src, rm, s1):
    src = rm(
        src,
        "_check_karmadhipati",
        '''    def _check_karmadhipati(self, ctx):
        """10th lord in a kendra from Lagna (source unverified). Missing -> False."""
        return self._hn(ctx, get_house_lord(10, ctx["asc_sign"])) in (1, 4, 7, 10)
''',
    )
    src = rm(
        src,
        "_check_shakra_yoga",
        '''    def _check_shakra_yoga(self, ctx):
        """Unverified rule kept: Venus 9th from Moon, Jupiter 4th from Venus."""
        pl = ctx["planets"]
        if "Moon" not in pl or "Venus" not in pl:
            return False
        return (self._hn(ctx, "Venus", get_sign(pl["Moon"])) == 9
                and self._hn(ctx, "Jupiter", get_sign(pl["Venus"])) == 4)
''',
    )
    src = rm(
        src,
        "_check_vishwa_yoga",
        '''    def _check_vishwa_yoga(self, ctx):
        """Unverified rule kept: Jupiter and Venus in the 10th."""
        return self._hn(ctx, "Jupiter") == 10 and self._hn(ctx, "Venus") == 10
''',
    )
    src = rm(
        src,
        "_check_kala_yoga",
        '''    def _check_kala_yoga(self, ctx):
        """Unverified rule kept: Jupiter and Saturn in the 10th."""
        return self._hn(ctx, "Jupiter") == 10 and self._hn(ctx, "Saturn") == 10
''',
    )
    src = rm(
        src,
        "_check_narayana_angular",
        '''    def _check_narayana_angular(self, ctx):
        """Unverified rule kept: Mercury, Jupiter, Venus all in kendras."""
        return all(self._hn(ctx, p) in (1, 4, 7, 10) for p in ("Mercury", "Jupiter", "Venus"))
''',
    )
    return src


FIXES = [
    ("C01_viparita_harsha_sarala_vimala", f_viparita),
    ("C02_neechabhanga", f_neecha),
    ("C03_kendra_kona_rajayoga", f_kk),
    ("C04_dharma_karmadhipati", f_dk),
    ("C05_gauri", f_gauri),
    ("C06_shiva_plus_hn_helper", f_shiva),
    ("C07_indra", f_indra),
    ("C08_brahma_specific", f_brahma),
    ("C09_subhapada_own", f_subhapada),
    ("C10_parijata_jp7_156", f_parijata),
    ("C11_jaimini_rajayoga_parama", f_jaimini),
    ("C12_senadhipa", f_sena),
    ("C13_missing_planet_defaults", f_missing),
]
