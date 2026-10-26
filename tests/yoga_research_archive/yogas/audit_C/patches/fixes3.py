def f_uk(src, rm, s1):
    src = s1(
        src,
        "    def _check_viparita_named(self, l_house, ctx, require_malefic_on_bhava=False):",
        '    def _check_viparita_named(self, l_house, ctx, require_malefic_on_bhava=False,\n                              school="phaladeepika"):',
    )
    src = s1(
        src,
        """        lord = get_house_lord(l_house, asc)
        if not lord or lord not in pl:
            return False
        if get_house_num_from_lagna(get_sign(pl[lord]), asc) not in (6, 8, 12):""",
        """        lord = get_house_lord(l_house, asc)
        if not lord or lord not in pl:
            return False
        if school == "uttara_kalamrita":
            return self._check_viparita_uk(ctx, l_house)
        if get_house_num_from_lagna(get_sign(pl[lord]), asc) not in (6, 8, 12):""",
    )
    src = s1(
        src,
        "    def _check_vipareeta_raja(self, l_house, ctx):",
        '''    def _check_viparita_uk(self, ctx, only_house=None):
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

    def _check_vipareeta_raja(self, l_house, ctx):''',
    )
    return src


FIXES = [("C19_viparita_uttara_kalamrita_option", f_uk)]
