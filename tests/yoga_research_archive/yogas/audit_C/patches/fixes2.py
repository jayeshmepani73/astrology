def f_vip_opt(src, rm, s1):
    return rm(
        src,
        "_check_viparita_named",
        '''    def _check_viparita_named(self, l_house, ctx, require_malefic_on_bhava=False):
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
''',
    )


def f_neecha_opt(src, rm, s1):
    src = s1(
        src,
        "    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False):",
        "    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False,\n                            include_self_in_kendra=False):",
    )
    src = s1(
        src,
        """            if include_exalted_here_variant and in_kendra(exalts_here.get(s)):
                return True""",
        """            if include_exalted_here_variant and in_kendra(exalts_here.get(s)):
                return True
            if include_self_in_kendra and in_kendra(p):  # translator note to PD 7.26-30
                return True""",
    )
    return src


def f_kk_opt(src, rm, s1):
    src = s1(
        src,
        '    def _check_kendra_kona_rajayoga(self, ctx):\n        """\n        Kendra-Kona Rajayoga - BPHS 34.11-13, 34.15 (Santhanam).',
        '    def _check_kendra_kona_rajayoga(self, ctx, evil_houses=(6, 8, 12), use_placement=True):\n        """\n        Kendra-Kona Rajayoga - BPHS 34.11-13, 34.15 (Santhanam).\n        Options: evil_houses (34.15 scope unverified; (3,6,8,11,12) alt);\n        use_placement=False keeps only exchange/conjunction/mutual aspect.',
    )
    src = s1(
        src,
        "        evil = {lords[h] for h in (6, 8, 12)}",
        "        evil = {lords[h] for h in evil_houses}",
    )
    src = s1(
        src,
        "                if ht in (4, 7, 10) or hk in (5, 9):",
        "                if use_placement and (ht in (4, 7, 10) or hk in (5, 9)):",
    )
    return src


def f_rajalakshana(src, rm, s1):
    return rm(
        src,
        "_check_rajalakshana",
        '''    def _check_rajalakshana(self, ctx, school="raman"):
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
                       for p in ("Jupiter", "Venus", "Mercury", "Moon"))
        ben = ("Jupiter", "Venus", "Mercury", "Moon")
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
''',
    )


FIXES = [
    ("C15_viparita_malefic_option", f_vip_opt),
    ("C16_neechabhanga_self_kendra_option", f_neecha_opt),
    ("C17_kendra_kona_options", f_kk_opt),
    ("C18_rajalakshana_dead_method", f_rajalakshana),
]
