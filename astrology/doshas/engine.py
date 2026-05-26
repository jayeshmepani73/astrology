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


def check_mangal_dosha(planets, asc_deg):
    ml, mol, vl = planets["Mars"], planets["Moon"], planets["Venus"]
    ms, mos, vs, ass = int(ml / 30), int(mol / 30), int(vl / 30), int(asc_deg / 30)
    dh = [0, 1, 3, 6, 7, 11]
    mhl, mhm, _mhv = (ms - ass) % 12, (ms - mos) % 12, (ms - vs) % 12
    dl, dm = mhl in dh, mhm in dh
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
    has = dl or dm
    st = "EFFECTIVE" if (has and not ex) else ("LESS_EFFECTIVE" if has else "NONE")
    rems = {
        "Simple": "Feed red lentils and jaggery to cows on Tuesdays. Recite Hanuman Chalisa.",
        "Mantra": "Om Kram Krim Krom Sah Bhomayay Namah. \nRecite Batuk Bhairav Mantra: 'Om Hreen Bum Batu-Kaye Apad-Uddha-Ranaye Kuru Kuru Batu-Kaye Hreen Om Namah Shivaye'",
        "Pooja": "Kumbh Vivah is a ritual incase of High Mangal Dosha.",
    }
    return {
        "Has_Dosha": has,
        "Status": st,
        "Description": f"Present (from {('Lagna' if dl else '')}{', ' if dl and dm else ''}{('Moon' if dm else '')})".replace(
            "()", ""
        )
        if has
        else "No Mangal Dosha",
        "Exceptions": ", ".join(ex) or "None",
        "Remedies": rems if has else {},
    }


# ==============================================================================
# PITRA DOSHA
# ==============================================================================


def check_pitra_dosha(planets, asc_deg):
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
