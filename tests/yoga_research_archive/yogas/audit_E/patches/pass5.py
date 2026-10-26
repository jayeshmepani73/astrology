P = "/workspace/audit_E/repo/astrology/yogas/engine.py"
s = open(P).read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)


rep(
    """        # ctx["paksha"]. Default fallback = Moon-Sun elongation < 180 deg -> shukla
        # (provisional; definition under research in /workspace/research/moon_paksha/).""",
    """        # ctx["paksha"]. Default = Moon-Sun elongation 0 <= e < 180 deg -> shukla
        # (final; /workspace/research/moon_paksha/report.md).""",
)
rep(
    """        "saravali_10_8_benefics": ("Jupiter", "Mercury"),
    }""",
    """        "saravali_10_8_benefics": ("Jupiter", "Mercury"),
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
        "arishta_bphs_10_9": True,
        "arishta_10_9_nodes": False,
        # Moon-based arishta-bhangas (alternates; off): Jatakabharana 16.2-16.14 with
        # Saravali 11/12 parallels (book numbers), incl. nakshatra/pada branches 16.12-13.
        "arishta_moon_bhanga": False,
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
    _PRAVRAJYA_ORDER = {"Sun": "tapasvi", "Moon": "kapali", "Mars": "raktavastra",
                        "Mercury": "ekadandi", "Jupiter": "yati", "Venus": "chakradhara",
                        "Saturn": "nirgranthika"}  # BPHS 79.2-3 (verified)

    def _shashtyamsha_index(self, lon):
        sign = int(lon // 30) % 12
        k = int((lon % 30) * 2) + 1
        return k if sign % 2 == 0 else 61 - k  # BPHS 6.40: reversed in even signs

    def _is_krura_shashtyamsha(self, lon):
        return self._shashtyamsha_index(lon) in self._KRURA_SHASHTYAMSHA_ODD

    def _moon_is_benefic(self, ctx):
        pl = ctx["planets"]
        if "Moon" not in pl or "Sun" not in pl:
            return None
        e = (pl["Moon"] - pl["Sun"]) % 360
        mode = self._opt("moon_nature_mode")
        if mode == "ashtami_90":
            ben = 90 <= e < 270
        elif mode == "ashtami_tithi":
            ben = 84 <= e < 264
        else:
            pk = self._paksha(ctx)
            ben = pk == "shukla"
        if not ben and self._opt("moon_benefic_association"):
            ms = get_sign(pl["Moon"])
            nb = [b for b in ("Jupiter", "Venus", "Mercury") if b in pl]
            if any(get_sign(pl[b]) == ms for b in nb) or self._sign_aspected_by(ms, pl, nb):
                ben = True
        return ben

    def _benefics(self, ctx):
        out = [b for b in ("Jupiter", "Venus", "Mercury") if b in ctx["planets"]]
        if self._moon_is_benefic(ctx):
            out.append("Moon")
        return out

    def _malefics(self, ctx, nodes=True):
        out = [m for m in ("Sun", "Mars", "Saturn") if m in ctx["planets"]]
        if nodes:
            out += [m for m in ("Rahu", "Ketu") if m in ctx["planets"]]
        if "Moon" in ctx["planets"] and self._moon_is_benefic(ctx) is False:
            out.append("Moon")
        return out""",
)
# arishta extra branches
rep(
    """                    br.append("Hora Sara 5.51")
                    break
        return {"is_formed": True, "branches": br} if br else False""",
    '''                    br.append("Hora Sara 5.51")
                    break
        if self._opt("arishta_bphs_10_9"):
            bens = self._benefics(ctx)
            mals = self._malefics(ctx, nodes=self._opt("arishta_10_9_nodes"))
            bsigns = {get_sign(planets[b]) for b in bens}
            if bens and mals and all(self._house_of(b, ctx) in (1, 4, 5, 7, 9, 10) for b in bens) and \\
                    all(((get_sign(planets[m]) + 1) % 12 in bsigns and (get_sign(planets[m]) - 1) % 12 in bsigns)
                        for m in mals):
                br.append("BPHS 10.9")
        if self._opt("arishta_moon_bhanga") and "Moon" in planets:
            br += self._moon_bhanga_branches(ctx)
        if self._opt("arishta_sc_11"):
            mals = self._malefics(ctx)
            if self._house_of("Jupiter", ctx) == 1:
                br.append("SC 11.1")
            for b in ("Jupiter", "Venus", "Mercury"):
                if b in planets and strong(b) and check_kendra(self._house_of(b, ctx)):
                    bs = get_sign(planets[b])
                    if not self._sign_aspected_by(bs, planets, mals) and \\
                            not any(get_sign(planets[m]) == bs for m in mals if m != b):
                        br.append("SC 11.5")
                        break
            if "Rahu" in planets and self._house_of("Rahu", ctx) in (3, 6):
                rs = get_sign(planets["Rahu"])
                others = [m for m in mals if m != "Rahu"]
                if not any(get_sign(planets[m]) == rs for m in others) and \\
                        self._sign_aspected_by(rs, planets, self._benefics(ctx)):
                    br.append("SC 11.11")
        return {"is_formed": True, "branches": br} if br else False

    def _moon_bhanga_branches(self, ctx):
        """Jatakabharana 16 (verse numbers contiguous on vedicpupil, verified) with
        Saravali 11/12 parallels (BOOK numbers via the page-index map; per-verse pages not
        individually checked). Not coded: 'full' and Tripushkara halves of JB 16.12
        (need tithi/weekday definitions), JB 16.5 (= BPHS 10.5), JB 16.11, 16.15."""
        pl = ctx["planets"]
        br = []
        moon = pl["Moon"]
        ms = get_sign(moon)
        bens = [b for b in self._benefics(ctx) if b != "Moon"]
        mals = self._malefics(ctx)
        grahas = ["Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        rel = lambda p: (get_sign(pl[p]) - ms) % 12 + 1  # noqa: E731 house from Moon
        if self._paksha(ctx) == "shukla" and all(
                g in pl and self._sign_aspected_by(ms, pl, [g]) for g in grahas):
            br.append("JB 16.2 / Saravali 11.3")
        in678 = [b for b in bens if rel(b) in (6, 7, 8)]
        if in678 and not any(rel(m) in (6, 7, 8) for m in mals if m != "Moon"):
            br.append("JB 16.3 / Saravali 11.7")
        if all(p in pl for p in ("Jupiter", "Mercury", "Venus")) and rel("Jupiter") == 10 and \\
                rel("Mercury") == 12 and rel("Venus") == 12 and \\
                any(rel(m) == 11 for m in mals if m != "Moon"):
            br.append("JB 16.9a / Saravali 11.15")
        l1 = ctx["asc_lord"]
        if l1 in pl and l1 != "Moon" and self._sign_aspected_by(ms, pl, bens):
            h = (ms - get_sign(pl[l1])) % 12 + 1
            if h in (3, 4, 2, 12, 11):
                br.append("JB 16.9b")
            if h in (6, 3, 10, 11, 4):
                br.append("Saravali 11.16")
        nak = int(moon // (40 / 3)) % 27
        if nak in (0, 2, 7):  # Ashvini, Krittika (agni-bha), Pushya (guru-bha)
            br.append("JB 16.12 (nakshatra)")
        if divisional(moon, 9)[0] == ms:
            br.append("JB 16.12 (vargottama)")
        pada = int((moon % (40 / 3)) // (10 / 3)) + 1
        if ((nak == 7 and pada in (2, 3)) or (nak == 3 and pada == 2)) and \\
                self._sign_aspected_by(ms, pl, bens):
            br.append("JB 16.13")
        if ms in (0, 3) and check_kendra(self._house_of("Moon", ctx)) and \\
                self._sign_aspected_by(ms, pl, bens):
            br.append("JB 16.14")
        if "Rahu" in pl and self._house_of("Rahu", ctx) in (3, 6, 11) and \\
                self._sign_aspected_by(get_sign(pl["Rahu"]), pl, self._benefics(ctx)):
            br.append("Saravali 12.3")
        if all(p in pl for p in ("Jupiter", "Venus")) and check_kendra(self._house_of("Jupiter", ctx)) \\
                and check_kendra(self._house_of("Venus", ctx)):
            br.append("Saravali 12.13")
        return br''',
)
# pravrajya PD 27.2 + labels
rep(
    """            top = max(sb.values())
            strongest = [p for p in strong_ps if sb[p] == top]
            if planet not in strongest:
                continue""",
    """            top = max(sb.values())
            strongest = [p for p in strong_ps if sb[p] == top]
            l10 = get_house_lord(10, ctx["asc_sign"])
            pd272 = self._opt("pravrajya_pd_27_2") and l10 in group
            if pd272:
                strongest = [l10]  # PD 27.2: kind of the 10th lord
            if planet not in strongest:
                continue""",
)
rep(
    """            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,
                    "strongest": planet, "shadbala": sb,""",
    """            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,
                    "strongest": planet, "shadbala": sb,
                    "order": self._PRAVRAJYA_ORDER.get(planet),  # BPHS 79.2-3
                    "order_source": "PD 27.2 (10th lord)" if pd272 else "BPHS 79.3 (strongest)",
                    "label_status": "Interp.: yoga name is a project label, not in BPHS 79/BJ 15/"
                                    "PD 27/JP 15/JT; Golaka & Vibhuka are Nabhasa yogas "
                                    "(BJ 12, JP 7), Hamsa a Mahapurusha yoga",""",
)
for nm in ("Goluka", "Hamsa", "Shakti", "Vibhuka"):
    rep(
        f"'{nm}' label is the project's",
        f"'{nm}' label is UNSOURCED (Interp.); textual name = the order",
    )
# JT krura shashtyamsha
rep(
    """                gk = ctx.get("all_bodies", {}).get("Gulika", ctx.get("all_bodies", {}).get("Mandi"))
                if "Moon" in planets and "Rahu" in planets and gk is not None and \\
                        get_sign(planets["Moon"]) == get_sign(planets["Rahu"]) == get_sign(gk):
                    return False  # JT: Moon+Rahu with Gulika -> relinquishes""",
    """                gk = ctx.get("all_bodies", {}).get("Gulika", ctx.get("all_bodies", {}).get("Mandi"))
                if "Moon" in planets and "Rahu" in planets and \\
                        get_sign(planets["Moon"]) == get_sign(planets["Rahu"]):
                    if gk is not None and get_sign(gk) == get_sign(planets["Moon"]):
                        return False  # JT: Moon+Rahu with Gulika -> relinquishes
                    if self._is_krura_shashtyamsha(planets["Moon"]) and \\
                            self._is_krura_shashtyamsha(planets["Rahu"]):
                        return False  # JT: Moon+Rahu in krura shashtyamshas -> relinquishes""",
)
# PD 25.30 gulika
rep(
    """        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        return {"is_formed": True, "house": h} if h in tuple(self._opt("gulika_houses")) else False""",
    """        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        if h not in tuple(self._opt("gulika_houses")):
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
        return out""",
)
# HS 24 method after diksha raja
rep(
    """    def _check_goluka_pravrajya(self, ctx):""",
    '''    def _check_hora_sara_sannyasa(self, ctx):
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
        if sat_strong and check_kendra(sh) and ml != "Saturn" and ml in pl and \\
                self._sign_aspected_by(get_sign(pl[ml]), pl, ["Saturn"]):
            br.append("Hora Sara 24.50")
        mals = self._malefics(ctx)
        if sat_strong and any(self._house_of(m, ctx) == 12 for m in mals):
            for p in ("Jupiter", "Moon", "Sun"):
                if p in pl and self._house_of(p, ctx) in (1, 10) and \\
                        self._sign_aspected_by(get_sign(pl[p]), pl, ["Saturn"]):
                    br.append("Hora Sara 24.52")
                    break
        if sat_strong and sh == 10 and get_planet_dignity("Saturn", pl["Saturn"]) in ("Exalted", "Own", "Moolatrikona") \\
                and get_sign_lord(get_sign(pl["Moon"])) in ("Jupiter", "Venus", "Mercury") \\
                and self._sign_aspected_by(get_sign(pl["Moon"]), pl, ["Saturn"]):
            br.append("Hora Sara 24.53")
        seven = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        if all(p in pl and divisional(pl[p], 9)[0] in (8, 11) and self._house_of(p, ctx) in (1, 4, 7, 10, 9, 2)
               for p in seven):
            br.append("Hora Sara 24.54 (OCR numbering)")
        return {"is_formed": True, "branches": br} if br else False

    def _check_goluka_pravrajya(self, ctx):''',
)
open(P, "w").write(s)
print("ok")
