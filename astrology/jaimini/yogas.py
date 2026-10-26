"""
Jaimini Yogada & Yogas
"""

from astrology.constants import JAIMINI_RASHI_ASPECTS


def get_rashi_aspects(sign_idx):
    return JAIMINI_RASHI_ASPECTS.get(sign_idx, [])


def check_rashi_aspect(aspecting_sign, aspected_sign):
    return aspected_sign in get_rashi_aspects(aspecting_sign)


_YOGADA_GRAHAS = (
    "Sun",
    "Moon",
    "Mars",
    "Mercury",
    "Jupiter",
    "Venus",
    "Saturn",
    "Rahu",
    "Ketu",
)


def calculate_yogada(planets, asc_lon, charts=None, special_lagnas=None):
    """Yogada planets (Jaimini Rashi drishti; conjunction counts as association).

    Every satisfied type is reported (no early ``continue``), so nothing is lost.
    Types:
      * "Lagna + HL" / "Lagna + GL" / "Lagna + HL + GL (Maha Yogada)" - Jaimini
        Sutra 1.3 tradition (P.V.R. Narasimha Rao, Sanjay Rath, Upadesa);
        sutra numbering unverified.
      * "Lagna + Moon (D1)" - Rangacharya reading: the lord of the Moon sign
        aspecting Lagna and Moon (``moon_sign_lord`` True); the generic any-planet
        form is kept but flagged ``moon_sign_lord`` False (alternate).
      * "Lagna(D1) + Lagna (D9)", "Lagna(D1) + Lagna (D3)" - "evam amsato
        drkkanatas ca" (JS 1.3).
    """
    from astrology.constants import SIGN_LORDS

    def sees(a, b):
        return a == b or check_rashi_aspect(a, b)

    s_asc = int(asc_lon / 30)
    s_moon = int(planets["Moon"] / 30)
    moon_lord = SIGN_LORDS[s_moon]
    sl = special_lagnas or {}
    s_hl = int(sl["Hora Lagna"] / 30) if "Hora Lagna" in sl else None
    s_gl = int(sl["Ghatika Lagna"] / 30) if "Ghatika Lagna" in sl else None

    yogadas = []
    for p, lon in planets.items():
        if p not in _YOGADA_GRAHAS:
            continue
        s_p = int(lon / 30)
        lag = sees(s_p, s_asc)
        if (
            lag
            and s_hl is not None
            and s_gl is not None
            and sees(s_p, s_hl)
            and sees(s_p, s_gl)
        ):
            yogadas.append({"planet": p, "type": "Lagna + HL + GL (Maha Yogada)"})
        else:
            if lag and s_hl is not None and sees(s_p, s_hl):
                yogadas.append({"planet": p, "type": "Lagna + HL"})
            if lag and s_gl is not None and sees(s_p, s_gl):
                yogadas.append({"planet": p, "type": "Lagna + GL"})
        if lag and sees(s_p, s_moon):
            yogadas.append(
                {
                    "planet": p,
                    "type": "Lagna + Moon (D1)",
                    "moon_sign_lord": p == moon_lord,
                }
            )
        for dn in ("D9", "D3"):
            if (
                charts
                and dn in charts
                and "Ascendant" in charts[dn]
                and charts[dn].get(p) is not None
            ):
                if lag and sees(
                    int(charts[dn][p] / 30), int(charts[dn]["Ascendant"] / 30)
                ):
                    yogadas.append({"planet": p, "type": f"Lagna(D1) + Lagna ({dn})"})
    return yogadas
