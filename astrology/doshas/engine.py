from astrology.constants import KAALSARP_TYPES

# ==============================================================================
# KAALSARP DOSHA
# ==============================================================================


def check_kaalsarp(planets, asc_deg):
    rahu, ketu = planets["Rahu"], planets["Ketu"]
    lons = [
        planets[b]
        for b in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    ]

    def _b(lon, s, e):
        return (s <= lon <= e) if s < e else (s <= lon < 360 or 0 <= lon <= e)

    ak, ka = (
        all(_b(lon, rahu, ketu) for lon in lons),
        all(_b(lon, ketu, rahu) for lon in lons),
    )
    has = ak or ka
    dr = "Ascending" if ak else ("Descending" if ka else "None")
    rh = (int(rahu / 30) - int(asc_deg / 30)) % 12 + 1
    tn = KAALSARP_TYPES.get(rh, "Unknown")
    return {
        "Has_Dosha": has,
        "Type": tn if has else "None",
        "Direction": dr,
        "Description": f"{tn} Kaalsarp Yoga ({dr}). All planets are hemmed between Rahu and Ketu."
        if has
        else "No Kaalsarp Dosha Detected.",
    }


# ==============================================================================
# MANGAL DOSHA
# ==============================================================================


def check_mangal_dosha(planets, asc_deg, options=None):
    """Mangal (Kuja) dosha.

    Default: Mars in the 1st, 4th, 7th, 8th or 12th from the Lagna (scheme A,
    the anonymous verse quoted in Piyushadhara on Muhurta Chintamani 6.7;
    Raman, Muhurtha pp. 98-100).
    Options:
      mangal_scheme="B" - 2nd, 4th, 7th, 8th, 12th (the Kerala verse, Raman
          Muhurtha p. 98).
      mangal_refs="lagna_moon_venus" - also count from the Moon and Venus
          (Raman Muhurtha pp. 98-99); "lagna_moon" counts from the Moon too.
    Cancellations (result kept with and without them): the sign exceptions
    (Raman Muhurtha pp. 99-100; Muhurta Ganapati 63) and Mars joined with
    Jupiter or the Moon (Raman Muhurtha p. 100).
    """
    o = options or {}
    ml, mol, vl = planets["Mars"], planets["Moon"], planets["Venus"]
    ms, mos, vs, ass = int(ml / 30), int(mol / 30), int(vl / 30), int(asc_deg / 30)
    dh = [1, 3, 6, 7, 11] if o.get("mangal_scheme", "A") == "B" else [0, 3, 6, 7, 11]
    refs = o.get("mangal_refs", "lagna")
    mhl, mhm, mhv = (ms - ass) % 12, (ms - mos) % 12, (ms - vs) % 12
    dl = mhl in dh
    dm = refs in ("lagna_moon", "lagna_moon_venus") and mhm in dh
    dv = refs == "lagna_moon_venus" and mhv in dh
    ex = []
    if ms in [0, 7]:
        ex.append("Own Sign")
    elif ms == 9:
        ex.append("Exalted")
    if ms == 4:
        ex.append("Leo")
    if mhl == 1 and ms in [2, 5]:
        ex.append("2nd in Gemini/Virgo")
    if mhl == 11 and ms in [1, 6]:
        ex.append("12th in Venus Sign")
    if mhl == 3 and ms in [0, 7]:
        ex.append("4th in Own Sign")
    if mhl == 6 and ms in [3, 9]:
        ex.append("7th in Cancer/Capricorn")
    if mhl == 7 and ms in [8, 11]:
        ex.append("8th in Jupiter Sign")
    ju = planets.get("Jupiter")
    if ju is not None and int(ju / 30) == ms:
        ex.append("Mars with Jupiter")
    if ms == mos:
        ex.append("Mars with Moon")
    has = dl or dm or dv
    src = [n for n, f in (("Lagna", dl), ("Moon", dm), ("Venus", dv)) if f]
    st = "EFFECTIVE" if (has and not ex) else ("LESS_EFFECTIVE" if has else "NONE")
    rems = {
        "Simple": "Feed red lentils and jaggery to cows on Tuesdays. Recite Hanuman Chalisa.",
        "Mantra": "Om Kram Krim Krom Sah Bhomayay Namah. \nRecite Batuk Bhairav Mantra: 'Om Hreen Bum Batu-Kaye Apad-Uddha-Ranaye Kuru Kuru Batu-Kaye Hreen Om Namah Shivaye'",
        "Pooja": "Kumbh Vivah is a ritual incase of High Mangal Dosha.",
    }
    return {
        "Has_Dosha": has,
        "Status": st,
        "Description": f"Present (from {', '.join(src)})" if has else "No Mangal Dosha",
        "Exceptions": ", ".join(ex) or "None",
        "Has_Dosha_With_Cancellation": has and not ex,
        "Remedies": rems if has else {},
    }


# ==============================================================================
# PITRA DOSHA
# ==============================================================================


_SIGN_LORDS = [
    "Mars",
    "Venus",
    "Mercury",
    "Moon",
    "Sun",
    "Mercury",
    "Venus",
    "Mars",
    "Jupiter",
    "Saturn",
    "Saturn",
    "Jupiter",
]
_PITRA_MALEFICS = ("Sun", "Mars", "Saturn", "Rahu", "Ketu")


def check_pitra_dosha(planets, asc_deg, mandi=None, options=None):
    """Pitra dosha.

    Default mode "jp_8_34" (Jataka Parijata, putra chapter v.34, the verse
    that names pitr-dosha: "navame papasamyukte mandayukte sutadhipe |
    trikone mandisamyukte"): a malefic in the 9th, the 5th lord joined with
    Saturn, and Mandi in a trine (1st, 5th or 9th). Needs Mandi.
    Option pitra_dosha_mode="bphs_pitrishapa" (BPHS, curses from past births,
    v.20): Sun in the 5th, debilitated, in a navamsa of Saturn, with malefics
    on both sides (4th and 6th; Interp. of "parshvayoh").
    Option "db" (no primary source; only with allow_unsourced_rules): the
    earlier rule (Sun/Moon with a node, or a node in the 1st, 5th or 9th).
    """
    o = options or {}
    mode = o.get("pitra_dosha_mode", "jp_8_34")
    if mode == "db":
        if not o.get("allow_unsourced_rules"):
            return {
                "Has_Dosha": False,
                "Type": "None",
                "Mode": mode,
                "Description": "not evaluated (no primary source)",
                "Effects": ["None"],
            }
        return dict(_pitra_db(planets, asc_deg), Mode=mode)
    ass = int(asc_deg / 30)

    def h(lon):
        return (int(lon / 30) - ass) % 12 + 1

    rea = []
    if mode == "jp_8_34":
        if mandi is None:
            return {
                "Has_Dosha": False,
                "Type": "None",
                "Mode": mode,
                "Description": "not evaluated (Mandi longitude missing)",
                "Effects": ["None"],
            }
        mal9 = [
            m
            for m in _PITRA_MALEFICS
            if planets.get(m) is not None and h(planets[m]) == 9
        ]
        l5 = _SIGN_LORDS[(ass + 4) % 12]
        sat = planets.get("Saturn")
        l5_sat = (
            l5 != "Saturn"
            and sat is not None
            and planets.get(l5) is not None
            and int(planets[l5] / 30) == int(sat / 30)
        )
        mandi_tr = h(mandi) in (1, 5, 9)
        if mal9 and l5_sat and mandi_tr:
            rea = [
                f"Malefic in 9th ({', '.join(mal9)})",
                f"5th lord {l5} with Saturn",
                f"Mandi in house {h(mandi)}",
            ]
    elif mode == "bphs_pitrishapa":
        sun = planets.get("Sun")
        if (
            sun is not None
            and h(sun) == 5
            and int(sun / 30) == 6
            and int(sun * 9 / 30) % 12 in (9, 10)
        ):
            flank = [
                {
                    m
                    for m in _PITRA_MALEFICS
                    if m != "Sun" and planets.get(m) is not None and h(planets[m]) == x
                }
                for x in (4, 6)
            ]
            if flank[0] and flank[1]:
                rea = [
                    "Sun debilitated in the 5th in a Saturn navamsa, hemmed by malefics"
                ]
    else:
        raise ValueError(mode)
    has = bool(rea)
    return {
        "Has_Dosha": has,
        "Type": "Pitru-Dosha" if has else "None",
        "Mode": mode,
        "Description": "Pitra Dosha per "
        + (
            "Jataka Parijata (putra ch. v.34)"
            if mode == "jp_8_34"
            else "BPHS (purvajanma-shapa v.20)"
        )
        if has
        else "No Pitra Dosha.",
        "Effects": rea or ["None"],
    }


def _pitra_db(planets, asc_deg):
    sl, mol, rl, kl = planets["Sun"], planets["Moon"], planets["Rahu"], planets["Ketu"]
    ass = int(asc_deg / 30)

    def _h(lon):
        return (int(lon / 30) - ass) % 12

    rh, kh = _h(rl), _h(kl)
    ss, mos, rs, ks = int(sl / 30), int(mol / 30), int(rl / 30), int(kl / 30)
    rea = []
    if ss in [rs, ks]:
        rea.append("Sun conjunct Nodes")
    if mos in [rs, ks]:
        rea.append("Moon conjunct Nodes")
    if rh in [0, 4, 8]:
        rea.append(f"Rahu in House {rh + 1}")
    if kh in [0, 4, 8]:
        rea.append(f"Ketu in House {kh + 1}")
    has = bool(rea)
    return {
        "Has_Dosha": has,
        "Type": "Pitru-Shrap" if has else "None",
        "Description": "Pitra Dosha is a Karmic Debt of the ancestors and manifests as obstacles in life."
        if has
        else "No Pitra Dosha.",
        "Effects": rea or ["None"],
    }
