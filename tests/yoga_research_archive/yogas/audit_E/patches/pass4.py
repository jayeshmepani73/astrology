import re

P = "/workspace/audit_E/repo/astrology/yogas/engine.py"
s = open(P).read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a))
    s = s.replace(a, b)


# options
rep(
    """        "jaimini_daridra_mode": "db",
    }""",
    """        "jaimini_daridra_mode": "db",
        # Paksha (BPHS 10.5) is PLUGGABLE: callable(ctx) -> "shukla"/"krishna"/None, or
        # ctx["paksha"]. Default fallback = Moon-Sun elongation < 180 deg -> shukla
        # (provisional; definition under research in /workspace/research/moon_paksha/).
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
    }""",
)
rep('"shashta_mode": "saravali_10_7",', '"shashta_mode": "saravali_10_8",')
rep(
    """Shashta-varsha (6-year) mrityu: no BPHS rule (BPHS 9 searched). "saravali_10_7"
        # (default; = Jatakabharana 15.17)""",
    """Shashta-varsha (6-year) mrityu: no BPHS rule (BPHS 9 searched). "saravali_10_8"
        # (default; old alias "saravali_10_7" accepted; JB 15 parallel number unverified)""",
)
rep("Jataka Parijata 15.14 adds", "Jataka Parijata 15.15 adds")
rep("pravrajya_kendra_trikona (JP 15.14)", "pravrajya_kendra_trikona (JP 15.15)")
# paksha helper inserted before _opt
rep(
    """    def _opt(self, key):""",
    '''    def _paksha(self, ctx):
        """Pluggable paksha: option paksha_fn(ctx), then ctx['paksha'], then the
        provisional elongation rule. Returns 'shukla', 'krishna' or None."""
        fn = self._opt("paksha_fn")
        if callable(fn):
            return fn(ctx)
        if ctx.get("paksha") in ("shukla", "krishna"):
            return ctx["paksha"]
        pl = ctx["planets"]
        if "Sun" not in pl or "Moon" not in pl:
            return None
        return "shukla" if (pl["Moon"] - pl["Sun"]) % 360 < 180 else "krishna"

    def _opt(self, key):''',
)
# arishta
rep(
    """        'Strong' is not defined in ch. 10; here = exalted/moolatrikona/own and not combust
        (project convention). 10.5 (paksha + day/night) needs birth-time data not in ctx.""",
    """        'Strong' = BPHS 27.32-33 shadbala minimum (_is_strong). 10.5: shukla+night with
        benefic aspect on lagna, or krishna+day; paksha via pluggable _paksha().
        Option arishta_hora_sara adds Hora Sara 5.49/5.50/5.51 (Santhanam tr.).""",
)
rep(
    """        if self._opt("arishta_bhanga_10_5") and "Sun" in planets and "Moon" in planets:
            elong = (planets["Moon"] - planets["Sun"]) % 360
            shukla = elong < 180
            day""",
    """        pk = self._paksha(ctx)
        if self._opt("arishta_bhanga_10_5") and pk is not None and "Sun" in planets:
            shukla = pk == "shukla"
            day""",
)
rep(
    """                br.append("BPHS 10.5")
        return {"is_formed": True, "branches": br} if br else False""",
    """                br.append("BPHS 10.5")
        if self._opt("arishta_hora_sara"):
            if strong(l1) and self._house_of(l1, ctx) in (1, 4, 5, 7, 9, 10):
                br.append("Hora Sara 5.49")
            l8 = get_house_lord(8, ctx["asc_sign"])
            for b in ("Jupiter", "Venus", "Mercury"):
                if strong(b) and check_kendra(self._house_of(b, ctx)) and not (
                        l8 in planets and l8 != b and get_sign(planets[l8]) == get_sign(planets[b])):
                    br.append("Hora Sara 5.50")
                    break
            sun_s = get_sign(planets["Sun"]) if "Sun" in planets else None
            for p in ("Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
                if strong(p) and self._house_of(p, ctx) in (1, 4, 10) and get_sign(planets[p]) != sun_s:
                    br.append("Hora Sara 5.51")
                    break
        return {"is_formed": True, "branches": br} if br else False""",
)
# pravrajya JT
rep(
    """            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,""",
    """            if self._opt("pravrajya_jataka_tattva"):
                ml = get_sign_lord(get_sign(planets["Moon"])) if "Moon" in planets else None
                if ml and ml != "Saturn" and ml in planets and "Saturn" in planets:
                    ls = get_sign(planets[ml])
                    oth = [q for q in grahas if q not in ("Saturn", ml)]
                    if self._sign_aspected_by(ls, planets, ["Saturn"]) and \\
                            not self._sign_aspected_by(ls, planets, oth):
                        return False  # JT: Saturn alone aspects Moon-sign lord -> not admitted
                gk = ctx.get("all_bodies", {}).get("Gulika", ctx.get("all_bodies", {}).get("Mandi"))
                if "Moon" in planets and "Rahu" in planets and gk is not None and \\
                        get_sign(planets["Moon"]) == get_sign(planets["Rahu"]) == get_sign(gk):
                    return False  # JT: Moon+Rahu with Gulika -> relinquishes
            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,""",
)
# shashta
rep(
    """        saravali_10_7 (default; = Jatakabharana 15.17): Venus""",
    """        saravali_10_8 (default; book verse 10.8 = vedicpupil page index 7; earlier cited
          wrongly as 10.7; JB 15 parallel unverified): Venus""",
)
rep(
    """        if mode in ("saravali_10_7", "any") and "Venus" in pl:""",
    """        if mode == "saravali_10_7":
            mode = "saravali_10_8"  # backwards-compatible alias
        if mode in ("saravali_10_8", "any") and "Venus" in pl:""",
)
rep(
    """                bens = ["Jupiter", "Mercury"]""",
    """                bens = list(self._opt("saravali_10_8_benefics"))""",
)
rep("""br.append("Saravali 10.7")""", """br.append("Saravali 10.8")""")
open(P, "w").write(s)
print("ok")
