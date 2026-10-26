ASP_HEAD_OLD = '''def get_graha_drishti_houses(planet: str) -> list[int]:
    """Returns the list of houses (1-based) a planet aspects via graha drishti."""
    return GRAHA_DRISHTI_RULES.get(planet, [7])
'''
ASP_HEAD_NEW = '''# Node graha drishti (open_questions/q19.md). Default "none": Varahamihira /
# Bhattotpala - Rahu is not a graha, so no aspect is stated (BJ 2.13 lists the
# seven only); the Rahu-aspect verse is absent from the sanskritdocuments BPHS.
# Options: "7_only"; "5_7_9" (popular; Phalit Sutra "attrib. Parashara",
# unverified); "jyotistattva_full" (Jyotistattva via Vachaspatyam /
# Shabdakalpadruma: full on 5, 7, 9, 12). Rashi drishti always includes nodes.
NODE_GRAHA_DRISHTI = "none"
KETU_FOLLOWS_RAHU = True
_NODE_MODES = {"none": [], "7_only": [7], "5_7_9": [5, 7, 9], "jyotistattva_full": [5, 7, 9, 12]}
_NODES = ("Rahu", "Ketu")


def _node_houses(planet, node_mode=None, ketu_aspects=None):
    mode = NODE_GRAHA_DRISHTI if node_mode is None else node_mode
    if mode not in _NODE_MODES:
        raise ValueError(f"node_mode {mode!r}")
    kf = KETU_FOLLOWS_RAHU if ketu_aspects is None else ketu_aspects
    if planet == "Ketu" and not kf:
        return []
    return list(_NODE_MODES[mode])


def get_graha_drishti_houses(planet: str, node_mode=None, ketu_aspects=None) -> list[int]:
    """Returns the list of houses (1-based) a planet aspects via graha drishti.
    Nodes: governed by node_mode / NODE_GRAHA_DRISHTI (default none, q19)."""
    if planet in _NODES:
        return _node_houses(planet, node_mode, ketu_aspects)
    return GRAHA_DRISHTI_RULES.get(planet, [7])
'''


def f25(src_unused, rm, s1):
    raise RuntimeError("aspects handled separately")


NEECH = '''    def _neechabhanga_rules(self, ctx, p, pd727_reference="lagna", include_pd_7_30=False,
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
'''


def f25n(src, rm, s1):
    import re

    s = src.index(
        "    def _check_neechabhanga(self, ctx, include_exalted_here_variant=False,"
    )
    e = src.index("    def _check_sunapha(self, ctx):", s)
    src = src[:s] + NEECH + "\n" + src[e:]
    # gates: use _is_debilitated / _enemy_sign (fixes "Enemy Sign" never matching)
    old = """            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]:
                return False"""
    assert src.count(old) == 2
    src = src.replace(
        old,
        """            if self._is_debilitated(ctx, p, lon) or self._enemy_sign(ctx, p, lon):
                return False""",
    )
    src = s1(
        src,
        """            dig = get_planet_dignity(p, planets[p])
            if dig in ["Debilitated", "Enemy", "GreatEnemy"]:
                return False""",
        """            dig = get_planet_dignity(p, planets[p])
            if self._is_debilitated(ctx, p) or self._enemy_sign(ctx, p):
                return False""",
    )
    src = src.replace(
        """        dig = get_planet_dignity(planet_name, lon)
        if dig == "Debilitated":
            return True

        if self._is_combust""",
        """        if self._is_debilitated(ctx, planet_name, lon):
            return True

        if self._is_combust""",
    )
    src = s1(
        src,
        """        if get_planet_dignity("Jupiter", jup) == "Debilitated":
            return False
        return {
            "rahu_house": 6,""",
        """        if self._is_debilitated(ctx, "Jupiter"):
            return False
        return {
            "rahu_house": 6,""",
    )
    # Gaja Kesari
    src = s1(
        src,
        "    def _check_gaja_kesari(self, ctx):",
        "    def _check_gaja_kesari(self, ctx, bphs_36_3_gates=False):",
    )
    src = s1(
        src,
        """        moon_dignity = get_planet_dignity("Moon", mon)

        if moon_dignity == "Debilitated":
            return False  # Moon in Scorpio - yoga significantly weakened

        # Check Jupiter strength (not debilitated)
        jup_dignity = get_planet_dignity("Jupiter", jup)
        if jup_dignity == "Debilitated":
            return False  # Jupiter in Capricorn - yoga nullified

        return True""",
        """        if self._is_debilitated(ctx, "Moon"):
            return False  # Moon in Scorpio - yoga significantly weakened

        if self._is_debilitated(ctx, "Jupiter"):
            return False  # Jupiter in Capricorn - yoga nullified

        # BPHS 36.3 (par3140.itx l.543-544) "nIchAstArigR^ihair hIne": Jupiter
        # free of debilitation, combustion and enemy sign. Option (off: legacy).
        # Which friendship ('ari') is meant is open (q17); _enemy_sign default compound.
        if bphs_36_3_gates and (self._is_combust("Jupiter", ctx) or self._enemy_sign(ctx, "Jupiter")):
            return False

        return True""",
    )
    return src


FIXES = [("C25_neechabhanga_pd727_ref_pd730_modes_lift_q17_enemy_sign", f25n)]
