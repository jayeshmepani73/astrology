"""Marriage-compatibility (vivaha melapaka) engine.

Implements Ashtakoota, Dashakoota (Kalaprakasika), Kuja dosha matching and the
Prasna Marga XXI report. Each fired cancellation cites its rule id (R-...)
and source. Points are exact rationals (``fractions.Fraction``): half points
from Tara, Vashya and Graha Maitri are never rounded.

Every match is evaluated twice, with every cancellation (parihara) applied and
with none applied, and both results are returned side by side.
"""

import csv
import os
from fractions import Fraction

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

N = [
    "Ashvini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "PurvaPhalguni",
    "UttaraPhalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshtha",
    "Mula",
    "PurvaAshadha",
    "UttaraAshadha",
    "Shravana",
    "Dhanishtha",
    "Shatabhisha",
    "PurvaBhadrapada",
    "UttaraBhadrapada",
    "Revati",
]
R = [
    "Mesha",
    "Vrishabha",
    "Mithuna",
    "Karka",
    "Simha",
    "Kanya",
    "Tula",
    "Vrischika",
    "Dhanu",
    "Makara",
    "Kumbha",
    "Mina",
]
LORD = ["Ma", "Ve", "Me", "Mo", "Su", "Me", "Ve", "Ma", "Ju", "Sa", "Sa", "Ju"]
P7 = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"]
Y14 = [
    "Ashva",
    "Mahisha",
    "Simha",
    "Gaja",
    "Mesha",
    "Vanara",
    "Nakula",
    "Sarpa",
    "Mriga",
    "Shvana",
    "Marjara",
    "Mushaka",
    "Vyaghra",
    "Go",
]


def rcsv(name):
    with open(os.path.join(DATA_DIR, name), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


NAK = {r[1]: r for r in rcsv("nakshatra_attributes.csv")[1:]}
GANA = {n: NAK[n][2] for n in N}
YONI = {n: NAK[n][3] for n in N}
SEX_RAMAN = {n: NAK[n][4] for n in N}
NADI3 = {n: NAK[n][5] for n in N}
RAJJU5 = {n: NAK[n][6] for n in N}
RAS = {r[0]: r for r in rcsv("rashi_attributes.csv")[1:]}
VARNA_MC = {r: RAS[r][2] for r in R}
VARNA_RAMAN = {r: RAS[r][3] for r in R}
VASHYA_CLASS_MC = {r: RAS[r][4] for r in R}
VASYA_RAMAN = {r: RAS[r][5].split("|") for r in R}


def grid(name):
    rows = rcsv(name)
    cols = rows[0][1:]
    return {
        row[0]: dict(zip(cols, [Fraction(x) for x in row[1:]], strict=True))
        for row in rows[1:]
    }


YONI14_TRANSCRIBED = grid("yoni_14x14_maniprabha.csv")
GM7_DM = grid("grahamaitri_7x7_daivajna_manohara.csv")
GM7_MP = grid("grahamaitri_7x7_maniprabha.csv")

# Yoni scan re-read: the Ashva row / Simha column cell reads 1 in the scan (transcription had 2).
YONI14_SCAN = {a: dict(row) for a, row in YONI14_TRANSCRIBED.items()}
YONI14_SCAN["Ashva"]["Simha"] = Fraction(1)
# Owner decision D-3 (T2, secondary sources; not scan-verified): Ashva/Mesha=3 and
# Ashva/Sarpa=2 follow from USE_HIGHER; Mahisha/Gaja=2 both ways is set explicitly
YONI_OWNER_OVERRIDES = {
    ("Mahisha", "Gaja"): Fraction(2),
    ("Gaja", "Mahisha"): Fraction(2),
}


def force_symmetry(t, mode="USE_HIGHER"):
    out = {a: dict(row) for a, row in t.items()}
    pick = max if mode == "USE_HIGHER" else min
    for a in Y14:
        for b in Y14:
            if (a, b) in YONI_OWNER_OVERRIDES:
                out[a][b] = YONI_OWNER_OVERRIDES[(a, b)]
            else:
                out[a][b] = pick(
                    t[a][b], t[b][a]
                )  # owner: USE_HIGHER default (T2); USE_LOWER option
    return out


YONI14_OWNER = force_symmetry(YONI14_SCAN, "USE_HIGHER")
YONI14_LOWER = force_symmetry(YONI14_SCAN, "USE_LOWER")
YONI_ASYM_CELLS = [
    ("Ashva", "Simha"),
    ("Ashva", "Mesha"),
    ("Ashva", "Sarpa"),
    ("Mahisha", "Gaja"),
]

# MC 6.27-28 natural friendships (identical to Raman Muhurtha p86 table and PM XXI.20 notes table)
FR_MC = {
    "Su": {"F": ["Ma", "Ju", "Mo"], "E": ["Ve", "Sa"]},
    "Mo": {"F": ["Me", "Su"], "E": []},
    "Ma": {"F": ["Mo", "Ju", "Su"], "E": ["Me"]},
    "Me": {"F": ["Ve", "Su"], "E": ["Mo"]},
    "Ju": {"F": ["Su", "Ma", "Mo"], "E": ["Me", "Ve"]},
    "Ve": {"F": ["Me", "Sa"], "E": ["Mo", "Su"]},
    "Sa": {"F": ["Ve", "Me"], "E": ["Mo", "Su", "Ma"]},
}
# Kalaprakasika p74-75 (unlisted = E where text says 'the other planets are his enemies' / 'only friend';
# Saturn: only 'Jupiter is his enemy' -> others UNSPECIFIED (N here, flagged))
FR_KP = {
    "Ma": {"F": ["Me", "Ve"], "E": ["Su", "Mo", "Ju", "Sa"]},
    "Ve": {"F": ["Ma", "Me", "Ju", "Sa"], "E": ["Su", "Mo"]},
    "Me": {"F": ["Mo", "Ma", "Ju", "Ve", "Sa"], "E": ["Su"]},
    "Mo": {"F": ["Me", "Ju"], "E": []},
    "Su": {"F": ["Ju"], "E": ["Mo", "Ma", "Me", "Ve", "Sa"]},
    "Ju": {"F": ["Su", "Mo", "Me", "Ve", "Sa"], "E": ["Ma"]},
    "Sa": {"F": [], "E": ["Ju"]},
}
# Prasna Marga XXI.19 (friends only listed)
FR_PM19 = {
    "Su": ["Ju"],
    "Mo": ["Me", "Ju"],
    "Ma": ["Me", "Ve"],
    "Me": ["Mo", "Ma", "Ju", "Ve", "Sa"],
    "Ju": ["Su", "Mo", "Me", "Sa"],
    "Ve": ["Ma", "Me", "Ju", "Sa"],
    "Sa": ["Me", "Ju", "Ve"],
}


def rel(table, a, b):
    if b in table[a]["F"]:
        return "F"
    if b in table[a]["E"]:
        return "E"
    return "N"


def gm_points(scheme, boy_lord, girl_lord):
    # row = kanya (girl) lord, col = vara (boy) lord in the Maniprabha table; DM table is symmetric
    if scheme == "DAIVAJNA_MANOHARA":
        return GM7_DM[girl_lord][boy_lord]
    if scheme == "MANIPRABHA_TABLE":
        return GM7_MP[girl_lord][boy_lord]
    # MANIPRABHA_GLOSS: F+F 5, F+N 4, N+N 3, F+E 2, N+E 0 (as visible in scan), E+E 0
    if boy_lord == girl_lord:
        return Fraction(5)
    k = "".join(
        sorted(
            [rel(FR_MC, girl_lord, boy_lord), rel(FR_MC, boy_lord, girl_lord)],
            key="FNE".index,
        )
    )
    return {
        "FF": Fraction(5),
        "FN": Fraction(4),
        "NN": Fraction(3),
        "FE": Fraction(2),
        "NE": Fraction(0),
        "EE": Fraction(0),
    }[k]


GANA_PTS = {
    ("Deva", "Deva"): 6,
    ("Deva", "Manushya"): 4,
    ("Deva", "Rakshasa"): 2,
    ("Manushya", "Deva"): 5,
    ("Manushya", "Manushya"): 6,
    ("Manushya", "Rakshasa"): 1,
    ("Rakshasa", "Deva"): 0,
    ("Rakshasa", "Manushya"): 0,
    ("Rakshasa", "Rakshasa"): 6,
}  # key (kanya, vara)
VASHYA_PTS = {
    ("Nara", "Nara"): 2,
    ("Nara", "Chatushpada"): 1,
    ("Nara", "Jalachara"): Fraction(1, 2),
    ("Nara", "Keeta"): 1,
    ("Chatushpada", "Nara"): 1,
    ("Chatushpada", "Chatushpada"): 2,
    ("Chatushpada", "Jalachara"): 1,
    ("Chatushpada", "Keeta"): 0,
    ("Jalachara", "Nara"): Fraction(1, 2),
    ("Jalachara", "Chatushpada"): 1,
    ("Jalachara", "Jalachara"): 2,
    ("Jalachara", "Keeta"): 1,
    ("Keeta", "Nara"): 1,
    ("Keeta", "Chatushpada"): 0,
    ("Keeta", "Jalachara"): 1,
    ("Keeta", "Keeta"): 2,
}  # key (kanya, vara)
VARNA_ORDER = ["Brahmana", "Kshatriya", "Vaishya", "Shudra"]
PLANET_VARNA_MP = {
    "Ju": "Brahmana",
    "Ve": "Brahmana",
    "Su": "Kshatriya",
    "Ma": "Kshatriya",
    "Mo": "Vaishya",
    "Me": "Shudra",
    "Sa": "Chandala",
}


# ---------- derived positional helpers ----------
def gpada(n, p):
    return (n - 1) * 4 + p  # 1..108


def rashi_of(n, p):
    return (gpada(n, p) - 1) // 9 + 1  # 1..12


def navamsha_of(n, p):
    return (gpada(n, p) - 1) % 12 + 1


def count_incl(a, b, m):
    return (b - a) % m + 1  # inclusive count from a to b, 1..m


def padas_in_rashi(n, p):
    r = rashi_of(n, p)
    return sum(1 for q in range(1, 5) if rashi_of(n, q) == r)


def is_abhijit(n, p):
    return (n == 21 and p == 4) or (n == 22 and p == 1)  # Kalaprakasika p77 footnote


def zigzag(k, period_len):
    pos = k % (2 * period_len)
    return pos + 1 if pos < period_len else 2 * period_len - pos


# 3-nadi from Ashvini (Garga 'savya-apasavya'; reproduces MC 6.34)
def nadi3_zigzag(n):
    return zigzag(n - 1, 3)


STARS28_FROM_KRITTIKA = N[2:21] + ["Abhijit"] + N[21:] + N[:2]


def nadi4(n, p):
    name = "Abhijit" if is_abhijit(n, p) else N[n - 1]
    return zigzag(STARS28_FROM_KRITTIKA.index(name), 4)


def nadi5(n, p, include_abhijit):
    lst = (
        (N[4:21] + ["Abhijit"] + N[21:] + N[:4]) if include_abhijit else (N[4:] + N[:4])
    )
    name = "Abhijit" if (include_abhijit and is_abhijit(n, p)) else N[n - 1]
    return zigzag(lst.index(name), 5)


PADA_NADI_SEQ = [
    "Vata",
    "Pitta",
    "Shleshma",
    "Shleshma",
    "Pitta",
    "Vata",
]  # Raman Muhurtha p92


def pada_nadi(n, p):
    return PADA_NADI_SEQ[(gpada(n, p) - 1) % 6]


# ---------- Dashakoota (Kalaprakasika) data ----------
KP_VASYA = {
    "Mesha": ["Simha", "Vrischika"],
    "Vrishabha": ["Karka", "Simha"],
    "Mithuna": ["Kanya"],
    "Karka": ["Vrischika", "Dhanu"],
    "Simha": ["Tula"],
    "Kanya": ["Mithuna", "Mina"],
    "Tula": ["Makara"],
    "Vrischika": ["Kanya", "Karka"],
    "Dhanu": ["Mina"],
    "Makara": ["Kumbha", "Mesha"],
    "Kumbha": ["Mesha"],
    "Mina": ["Makara"],
}
PM_VASYA = {
    "Mesha": ["Simha", "Vrischika"],
    "Vrishabha": ["Karka", "Tula"],
    "Mithuna": ["Kanya"],
    "Karka": ["Vrischika", "Dhanu"],
    "Simha": ["Tula"],
    "Kanya": ["Mithuna", "Mina"],
    "Tula": ["Kanya", "Makara"],
    "Vrischika": ["Karka"],
    "Dhanu": ["Mina"],
    "Makara": ["Mesha", "Kumbha"],
    "Kumbha": ["Makara"],
    "Mina": ["Makara"],
}
KP_YONI_HOSTILE = [
    ("Vanara", "Mesha"),
    ("Mriga", "Gaja"),
    ("Ashva", "Mahisha"),
    ("Go", "Vyaghra"),
    ("Mushaka", "Marjara"),
    ("Sarpa", "Mushaka"),
    ("Sarpa", "Nakula"),
    ("Shvana", "Mriga"),
]
RAMAN_YONI_HOSTILE = [
    ("Go", "Vyaghra"),
    ("Gaja", "Simha"),
    ("Ashva", "Mahisha"),
    ("Shvana", "Mriga"),
    ("Sarpa", "Nakula"),
    ("Vanara", "Marjara"),
    ("Marjara", "Mushaka"),
]
MC_MAHAVAIRA = [
    ("Ashva", "Mahisha"),
    ("Simha", "Gaja"),
    ("Mesha", "Vanara"),
    ("Nakula", "Sarpa"),
    ("Mriga", "Shvana"),
    ("Marjara", "Mushaka"),
    ("Vyaghra", "Go"),
]
# Narada Samhita 29.139: six enmities (Mriga/Shvana is not in the verse)
NARADA_YONI_VAIRA = [
    ("Nakula", "Sarpa"),
    ("Mesha", "Vanara"),
    ("Simha", "Gaja"),
    ("Go", "Vyaghra"),
    ("Mushaka", "Marjara"),
    ("Mahisha", "Ashva"),
]
VEDHA_PAIRS = [
    ("Ashvini", "Jyeshtha"),
    ("Bharani", "Anuradha"),
    ("Krittika", "Vishakha"),
    ("Rohini", "Swati"),
    ("Ardra", "Shravana"),
    ("Punarvasu", "UttaraAshadha"),
    ("Pushya", "PurvaAshadha"),
    ("Ashlesha", "Mula"),
    ("Magha", "Revati"),
    ("PurvaPhalguni", "UttaraBhadrapada"),
    ("UttaraPhalguni", "PurvaBhadrapada"),
    ("Hasta", "Shatabhisha"),
]
VEDHA_TRIPLE = ["Mrigashira", "Chitra", "Dhanishtha"]
MAHENDRA_COUNTS = [4, 7, 10, 13, 16, 19, 22, 25]
KP_DINA_GOOD_TARAS = [2, 4, 6, 8]
KP_DINA_BAD_TARAS = [3, 5, 7]
KP_PARYAYA2_BAD_PADAS = {3: 1, 5: 4, 7: 3}  # tara -> groom pada to avoid in 2nd paryaya
KP_BAD_PAIRS = [
    ("Krittika", "Ashlesha"),
    ("Ashlesha", "Swati"),
    ("Chitra", "PurvaAshadha"),
    ("Anuradha", "Dhanishtha"),
    ("Dhanishtha", "Bharani"),
    ("Shatabhisha", "Krittika"),
]
KP_GOOD_PAIRS = [
    ("Ardra", "UttaraPhalguni"),
    ("PurvaPhalguni", "Anuradha"),
    ("Chitra", "Pushya"),
    ("Punarvasu", "Hasta"),
]
KP_OTHER_PAIR_NOTES = [
    ("Jyeshtha", "Shatabhisha", "incline to ruin the family"),
    ("UttaraPhalguni", "Mrigashira", "death"),
    ("Hasta", "Mula", "pecuniary loss"),
]
KP_ORDERED_PAIR_EFFECTS = [  # (bridegroom, bride, effect) p70
    ("Rohini", "Magha", "many sons"),
    ("PurvaBhadrapada", "Rohini", "many sons"),
    ("Ashvini", "Punarvasu", "daughters"),
    ("Swati", "UttaraAshadha", "daughters"),
    ("Revati", "Ardra", "rancour"),
    ("Jyeshtha", "UttaraPhalguni", "rancour"),
    ("Vishakha", "Magha", "wicked sons"),
    ("Vishakha", "Shravana", "become enemies"),
    ("Ashvini", "Shravana", "live apart"),
    ("UttaraBhadrapada", "Mrigashira", "widowhood"),
    ("UttaraAshadha", "Revati", "enjoyment"),
    ("Mula", "PurvaBhadrapada", "prosperity"),
    ("PurvaAshadha", "UttaraBhadrapada", "mutual affection"),
    ("Bharani", "Pushya", "affluence"),
]
KP_SAME_STAR_EXCELLENT = [
    "Rohini",
    "Ardra",
    "Magha",
    "Hasta",
    "Vishakha",
    "Shravana",
    "UttaraBhadrapada",
    "Revati",
]
KP_SAME_STAR_NEUTRAL = [
    "Ashvini",
    "Krittika",
    "Mrigashira",
    "Punarvasu",
    "Pushya",
    "PurvaPhalguni",
    "UttaraPhalguni",
    "Chitra",
    "Anuradha",
    "PurvaAshadha",
    "UttaraAshadha",
]
KP_SAME_STAR_AVOID = [
    "Bharani",
    "Ashlesha",
    "Swati",
    "Jyeshtha",
    "Mula",
    "Dhanishtha",
    "Shatabhisha",
    "PurvaBhadrapada",
]
KP_SAME_SIGN_ORDER_EXEMPT_PAIRS = [
    ("Bharani", "Krittika"),
    ("Dhanishtha", "Shatabhisha"),
    ("Pushya", "Ashlesha"),
]
KP_GROOM_NEXT_ALLOWED_BRIDE_STARS = [
    "Ashvini",
    "Krittika",
    "Mrigashira",
    "Magha",
    "Hasta",
    "Swati",
    "PurvaAshadha",
    "Shatabhisha",
]
KP_RASI_6_GOOD_PAIRS = [
    ("Mesha", "Kanya"),
    ("Dhanu", "Vrishabha"),
    ("Tula", "Mina"),
    ("Kumbha", "Karka"),
    ("Simha", "Makara"),
    ("Mithuna", "Vrischika"),
]  # (bride, groom)
JYOTIRNIBANDHA_SAME_STAR_OK = [
    "Rohini",
    "Ardra",
    "Magha",
    "Vishakha",
    "Pushya",
    "Shravana",
    "Revati",
    "UttaraPhalguni",
    "UttaraAshadha",
    "UttaraBhadrapada",
]
PM_SAME_STAR_FORBIDDEN = [
    "Jyeshtha",
    "Mula",
    "PurvaAshadha",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Hasta",
    "Rohini",
    "Dhanishtha",
    "Shatabhisha",
    "Ardra",
    "Bharani",
]
BHAKOOT_INIMICAL_1_7 = [("Makara", "Karka"), ("Simha", "Kumbha")]
BHAKOOT_INIMICAL_4_10 = [
    ("Tula", "Makara"),
    ("Simha", "Vrishabha"),
    ("Karka", "Mesha"),
    ("Mina", "Mithuna"),
    ("Kanya", "Dhanu"),
    ("Vrischika", "Kumbha"),
]
MITRA_SHADASHTAKA = [
    ("Karka", "Mesha"),
    ("Vrishabha", "Tula"),
    ("Karka", "Dhanu"),
    ("Mina", "Simha"),
    ("Makara", "Mithuna"),
    ("Kanya", "Kumbha"),
]
KP_SEX = {}
for s in [
    "Bharani",
    "Ardra",
    "Ashlesha",
    "Magha",
    "PurvaPhalguni",
    "UttaraPhalguni",
    "Chitra",
    "Swati",
    "Vishakha",
    "Jyeshtha",
    "PurvaAshadha",
    "UttaraAshadha",
    "Shravana",
    "Dhanishtha",
]:
    KP_SEX[s] = "F"
for s in ["Mrigashira", "Shatabhisha", "Mula"]:
    KP_SEX[s] = "H"
for s in [
    "Ashvini",
    "Krittika",
    "Rohini",
    "Punarvasu",
    "Pushya",
    "Hasta",
    "Anuradha",
    "PurvaBhadrapada",
    "UttaraBhadrapada",
    "Revati",
]:
    KP_SEX[s] = "M"
PM30_MALE = [
    "Ashvini",
    "Bharani",
    "Pushya",
    "Ashlesha",
    "Magha",
    "UttaraPhalguni",
    "Swati",
    "Vishakha",
    "Jyeshtha",
    "Mula",
    "PurvaAshadha",
    "UttaraBhadrapada",
    "Shravana",
    "PurvaBhadrapada",
]
PM31_MALE = [
    "Ashvini",
    "Rohini",
    "Punarvasu",
    "Pushya",
    "Hasta",
    "Anuradha",
    "Shravana",
    "PurvaBhadrapada",
    "UttaraBhadrapada",
]
PM31_EUNUCH = ["Mrigashira", "Mula", "Shatabhisha"]
PM_SEX30 = {n: ("M" if n in PM30_MALE else "F") for n in N}
PM_SEX31 = {
    n: ("M" if n in PM31_MALE else ("E" if n in PM31_EUNUCH else "F")) for n in N
}
PM_VARNA_STAR = {}
for i, n in enumerate(N):
    PM_VARNA_STAR[n] = (
        ["Brahmana", "Kshatriya", "Vaishya", "Shudra", "Anuloma", "Pratiloma"][i % 6]
        if i < 24
        else ["Brahmana", "Kshatriya", "Vaishya"][i - 24]
    )
PM_PAKSHI = {
    n: (
        "Bharandha"
        if i < 5
        else "Pingala"
        if i < 11
        else "Kaka"
        if i < 17
        else "Kukkuta"
        if i < 22
        else "Mayura"
    )
    for i, n in enumerate(N)
}
PM_BHUTA = {
    n: (
        "Prithvi"
        if i < 5
        else "Jala"
        if i < 11
        else "Teja"
        if i < 16
        else "Vayu"
        if i < 22
        else "Akasha"
    )
    for i, n in enumerate(N)
}
PM_GOTRA = {
    "Marichi": ["Ashvini", "PurvaPhalguni", "Swati", "Abhijit"],
    "Vasishtha": ["Bharani", "Ashlesha", "Vishakha", "Shravana"],
    "Angirasa": ["Krittika", "Magha", "Anuradha", "Dhanishtha"],
    "Atri": [
        "Rohini",
        "PurvaPhalguni(OCR duplicate 'Pubba')",
        "Jyeshtha",
        "Shatabhisha",
    ],
    "Pulaha": ["Mrigashira", "UttaraPhalguni('Uttara')", "Mula", "PurvaBhadrapada"],
    "Kratu": ["Punarvasu", "Chitra", "UttaraAshadha", "Revati"],
}
STARS28 = N[:21] + ["Abhijit"] + N[21:]
KP_GOTRA_NAMES = [
    "Marichi",
    "Vasishtha",
    "Angiras",
    "Atri",
    "Pulastya",
    "Pulaha",
    "Kratu(OCR 'Grutha')",
]
KP_GOTRA = {s: KP_GOTRA_NAMES[i // 4] for i, s in enumerate(STARS28)}
PM_RASI_YONI = {
    "Makara": ["Pakshi", "Pashu"],
    "Mina": ["Pakshi"],
    "Karka": ["Sarisripa"],
    "Vrischika": ["Sarisripa"],
    "Mesha": ["Pashu"],
    "Vrishabha": ["Pashu"],
    "Simha": ["Pashu"],
    "Mithuna": ["Nara"],
    "Kanya": ["Nara"],
    "Tula": ["Nara"],
    "Kumbha": ["Nara"],
    "Dhanu": ["Nara"],
}
PM60_VARGA = {
    "1": ["Ardra", "Hasta", "PurvaAshadha", "UttaraAshadha"],
    "2": [
        "Krittika",
        "Rohini",
        "Mrigashira",
        "Magha",
        "PurvaPhalguni",
        "UttaraPhalguni",
        "Anuradha",
        "Jyeshtha",
        "Mula",
        "Dhanishtha",
        "Shatabhisha",
        "PurvaBhadrapada",
    ],
    "3": [
        "Ashvini",
        "Bharani",
        "Punarvasu",
        "Pushya",
        "Ashlesha",
        "Chitra",
        "Swati",
        "Vishakha",
        "UttaraAshadha",
        "Shravana",
        "Revati",
    ],
}
KAKSHA_LORDS = ["Sa", "Ju", "Ma", "Su", "Ve", "Me", "Mo", "Lagna"]
KUJA_HOUSES = {
    "MC_PIYUSHADHARA_LAGNA_VERSE": [1, 12, 4, 7, 8],
    "KERALA_RAMAN_DHANA_VERSE": [2, 12, 4, 7, 8],
}
KUJA_SIGN_EXEMPT = {
    2: ["Mithuna", "Kanya"],
    12: ["Vrishabha", "Tula"],
    4: ["Mesha", "Vrischika"],
    7: ["Makara", "Karka"],
    8: ["Dhanu", "Mina"],
}
KUJA_ABSOLUTE_EXEMPT_SIGNS = ["Kumbha", "Simha"]
KUJA_REFERENCE_STRENGTH = {"LAGNA": 1, "MOON": 2, "VENUS": 3}

DEFAULT_CONFIG = {
    "MODE": "ALL",
    "VARNA_SCHEME": "MC_6_22",
    "VARNA_LORD_EXCEPTION": True,
    "VASHYA_SCHEME": "MC_MANIPRABHA_4X4",
    "GRAHA_MAITRI_SCHEME": "DAIVAJNA_MANOHARA",
    "YONI_CELL_POLICY": "SCAN_REREAD",
    "YONI_FORCE_SYMMETRY": "USE_HIGHER",
    "NADI_REGION": "SARVADESHA_3",
    "NADI_COMBINATION": "ADDITIONAL",
    "NADI5_INCLUDE_ABHIJIT": False,
    "NADI_GODAVARI_SOUTH": False,
    "NADI_PADA_FALLBACK": False,
    "NADI_DOSHA_IS_VETO": True,
    "NADI_CANCELLED_COUNTS_AS_CLEAN": True,
    "RAJAKOOTA_CANCELS_NADI": True,
    "BHAKOOT_SUBVARIANT": "MC_6_31",
    "BHAKOOT_INIMICAL_PAIRS_BAD": False,
    "MITRA_SHADASHTAKA_GOOD": True,
    "BHAKOOT_PARIHARA_SCHEME": "ARSHA_ANY",
    "BHAKOOT_LORD_FRIENDSHIP_TEST": "MUTUAL_FRIENDS",
    "REQUIRE_BHAKOOT_OR_GRAHAMAITRI": True,
    "GANA_CANCELLATIONS": ["GARGA", "MC_6_33", "MC_6_36", "ATRI"],
    "MC_6_33_GANA_JOIN": "OR",
    "YONI_CANCELLATION": True,
    "GM_CANCELLATIONS": ["VASISHTHA_NAVAMSHA", "MC_6_33_BHAKOOT"],
    "TARA_VOID_MC_6_36": True,
    "CANCELLATION_RESTORES_POINTS": False,
    "SAME_STAR_LIST": "NONE",
    "THRESHOLD_SCHEME": "MANIPRABHA_BANDS",
    "LOW_SCORE_PARIHARA_OVERRIDE": True,
    "DK_STREE_DEERGHA": 9,
    "DK_DINA_TARA_1_9_PASS": True,
    "DK_YONI_HOSTILE_LIST": "NARADA",
    "DK_FRIENDSHIP": "MC_6_27",
    "DK_LORD_FRIEND_TEST": "MUTUAL_FRIENDS",
    "DK_GANA_14_EXCEPTION": True,
    "DK_KP_EXCEPTION": True,
    "DK_RAMAN_ANTIDOTES": True,
    "DK_RAJJU_DINA_MANDATORY": False,
    "DK_MIN_AGREEMENTS": 5,
    "KUJA_HOUSE_SCHEME": "MC_PIYUSHADHARA_LAGNA_VERSE",
    "KUJA_REFERENCES": ["LAGNA"],
    "KUJA_SIGN_EXCEPTIONS": True,
    "KUJA_CONJUNCTION_CANCEL": True,
    "KUJA_MUTUAL_CANCEL": True,
    "KUJA_BENEFIC_ASPECT_CANCEL": True,
    "PM_STREE_DEERGHA": 9,
    "PM_DINA_COUNT_MODE": "TARA_CYCLE",
    "PM_RASI_AUTHORITY": "BRIHASPATI_XXI_7",
    "PM_FRIENDSHIP": "MC_6_27",
    "PM_BHUTA_SCHEME": "XXI_47",
    "PM_CHITTA_OVERRIDE": True,
    "PM_RINA_59_CHOLA_ONLY": True,
    "CANCELLATIONS_IMPLICIT": True,
}

_BOOL = (True, False)
CONFIG_CHOICES = {
    "MODE": ("ALL", "ASHTAKOOTA", "DASHAKOOTA", "KUJA", "PRASNA_MARGA"),
    "VARNA_SCHEME": ("MC_6_22", "RAMAN_KALAPRAKASIKA"),
    "VARNA_LORD_EXCEPTION": _BOOL,
    "VASHYA_SCHEME": ("MC_MANIPRABHA_4X4", "MODERN_SPLIT"),
    "GRAHA_MAITRI_SCHEME": (
        "DAIVAJNA_MANOHARA",
        "MANIPRABHA_TABLE",
        "MANIPRABHA_GLOSS",
    ),
    "YONI_CELL_POLICY": ("AS_TRANSCRIBED", "SCAN_REREAD", "OWNER_DECISION_REQUIRED"),
    "YONI_FORCE_SYMMETRY": ("USE_HIGHER", "USE_LOWER", "OFF"),
    "NADI_REGION": ("SARVADESHA_3", "AHALYA_4", "PANCHALA_5"),
    "NADI_COMBINATION": ("ADDITIONAL", "REPLACE"),
    "NADI5_INCLUDE_ABHIJIT": _BOOL,
    "NADI_GODAVARI_SOUTH": _BOOL,
    "NADI_PADA_FALLBACK": _BOOL,
    "NADI_DOSHA_IS_VETO": _BOOL,
    "NADI_CANCELLED_COUNTS_AS_CLEAN": _BOOL,
    "RAJAKOOTA_CANCELS_NADI": _BOOL,
    "BHAKOOT_SUBVARIANT": ("MC_6_31", "JYOTIHPRAKASHA"),
    "BHAKOOT_INIMICAL_PAIRS_BAD": _BOOL,
    "MITRA_SHADASHTAKA_GOOD": _BOOL,
    "BHAKOOT_PARIHARA_SCHEME": (
        "ARSHA_ANY",
        "GARGA_COUNT",
        "NARADA_LORDS",
        "MC_6_32_ANY",
        "NONE",
    ),
    "BHAKOOT_LORD_FRIENDSHIP_TEST": ("MUTUAL_FRIENDS", "ONE_FRIEND_NO_ENEMY"),
    "REQUIRE_BHAKOOT_OR_GRAHAMAITRI": _BOOL,
    "MC_6_33_GANA_JOIN": ("AND", "OR"),
    "YONI_CANCELLATION": _BOOL,
    "TARA_VOID_MC_6_36": _BOOL,
    "CANCELLATION_RESTORES_POINTS": _BOOL,
    "SAME_STAR_LIST": ("NONE", "JYOTIRNIBANDHA", "PRASNA_MARGA_XXI_15"),
    "THRESHOLD_SCHEME": ("MANIPRABHA_BANDS", "MORE_THAN_HALF_18"),
    "LOW_SCORE_PARIHARA_OVERRIDE": _BOOL,
    "DK_STREE_DEERGHA": (9, 13, 7, 15),
    "DK_DINA_TARA_1_9_PASS": _BOOL,
    "DK_YONI_HOSTILE_LIST": ("NARADA", "KALAPRAKASIKA", "RAMAN", "MC_MAHAVAIRA"),
    "DK_FRIENDSHIP": ("KALAPRAKASIKA", "PM_XXI_19", "MC_6_27"),
    "DK_LORD_FRIEND_TEST": ("MUTUAL_FRIENDS", "EITHER_FRIEND"),
    "DK_GANA_14_EXCEPTION": _BOOL,
    "DK_KP_EXCEPTION": _BOOL,
    "DK_RAMAN_ANTIDOTES": _BOOL,
    "DK_RAJJU_DINA_MANDATORY": _BOOL,
    "DK_MIN_AGREEMENTS": tuple(range(11)),
    "KUJA_HOUSE_SCHEME": ("MC_PIYUSHADHARA_LAGNA_VERSE", "KERALA_RAMAN_DHANA_VERSE"),
    "KUJA_SIGN_EXCEPTIONS": _BOOL,
    "KUJA_CONJUNCTION_CANCEL": _BOOL,
    "KUJA_MUTUAL_CANCEL": _BOOL,
    "KUJA_BENEFIC_ASPECT_CANCEL": _BOOL,
    "PM_STREE_DEERGHA": (9, 15),
    "PM_DINA_COUNT_MODE": ("TARA_CYCLE", "ABSOLUTE"),
    "PM_RASI_AUTHORITY": (
        "BRIHASPATI_XXI_7",
        "SARVASIDDHI",
        "MUHURTA_SANGRAHA",
        "XXI_10",
    ),
    "PM_FRIENDSHIP": ("PM_XXI_19", "MC_6_27"),
    "PM_BHUTA_SCHEME": ("XXI_47",),
    "PM_CHITTA_OVERRIDE": _BOOL,
    "PM_RINA_59_CHOLA_ONLY": _BOOL,
    "CANCELLATIONS_IMPLICIT": _BOOL,
}
CONFIG_SUBSETS = {
    "GANA_CANCELLATIONS": ("GARGA", "MC_6_33", "MC_6_36", "ATRI"),
    "GM_CANCELLATIONS": ("VASISHTHA_NAVAMSHA", "MC_6_33_BHAKOOT"),
    "KUJA_REFERENCES": ("LAGNA", "MOON", "VENUS"),
}


def resolve_config(cfg=None):
    """Overlay ``cfg`` on DEFAULT_CONFIG and reject unknown keys or values."""
    out = dict(DEFAULT_CONFIG, **(cfg or {}))
    for key, value in out.items():
        if key in CONFIG_SUBSETS:
            if not isinstance(value, (list, tuple)) or any(
                v not in CONFIG_SUBSETS[key] for v in value
            ):
                raise ValueError(
                    f"{key} must be a subset of {CONFIG_SUBSETS[key]}, got {value!r}"
                )
        elif key in CONFIG_CHOICES:
            allowed = CONFIG_CHOICES[key]
            if isinstance(value, bool) != (allowed is _BOOL) or value not in allowed:
                raise ValueError(f"{key} must be one of {allowed}, got {value!r}")
        else:
            raise ValueError(f"unknown matchmaking option {key!r}")
    return out


def res(status, valid, value, reason):
    return {"status": status, "valid": valid, "computed_value": value, "reason": reason}


# ---------- validation ----------
def validate(person, label):
    n = person.get("nakshatra")
    p = person.get("pada")
    if n is None or p is None:
        return res(
            label + "_missing_star", False, None, label + ": nakshatra or pada absent"
        )
    if not isinstance(n, int) or isinstance(n, bool) or not (1 <= n <= 27):
        return res(
            label + "_bad_nakshatra",
            False,
            n,
            label + ": nakshatra must be integer 1..27 (closed)",
        )
    if not isinstance(p, int) or isinstance(p, bool) or not (1 <= p <= 4):
        return res(
            label + "_bad_pada",
            False,
            p,
            label + ": pada must be integer 1..4 (closed)",
        )
    if (
        "rashi" in person
        and person["rashi"] is not None
        and person["rashi"] != rashi_of(n, p)
    ):
        return res(
            label + "_rashi_inconsistent",
            False,
            person["rashi"],
            label + ": supplied rashi disagrees with nakshatra+pada",
        )
    return res("ok", True, None, label + " valid")


# ---------- ASHTAKOOTA ----------
def tara_good(count):
    return (count % 9) not in (3, 5, 7)


def ashtakoota(boy, girl, cfg):
    bn, bp, gn, gp = boy["nakshatra"], boy["pada"], girl["nakshatra"], girl["pada"]
    B, G = N[bn - 1], N[gn - 1]
    br, gr = R[rashi_of(bn, bp) - 1], R[rashi_of(gn, gp) - 1]
    bl, gl = LORD[R.index(br)], LORD[R.index(gr)]
    bnav, gnav = LORD[navamsha_of(bn, bp) - 1], LORD[navamsha_of(gn, gp) - 1]
    tr = []
    same_star = bn == gn
    same_rashi = br == gr
    same_pada = same_star and bp == gp
    flags = []
    # P2 same star same pada
    if same_pada:
        return res(
            "ak_reject_same_star_same_pada",
            True,
            None,
            "Narada/Vasishtha via Piyushadhara p277: same star and same rashi and no pada difference",
        ), tr
    if same_star and cfg["SAME_STAR_LIST"] != "NONE":
        lst = (
            JYOTIRNIBANDHA_SAME_STAR_OK
            if cfg["SAME_STAR_LIST"] == "JYOTIRNIBANDHA"
            else None
        )
        if cfg["SAME_STAR_LIST"] == "JYOTIRNIBANDHA" and G not in lst:
            return res(
                "ak_reject_same_star_not_in_list",
                True,
                None,
                "Jyotirnibandha via p278: shared star not in permitted list",
            ), tr
        if (
            cfg["SAME_STAR_LIST"] == "PRASNA_MARGA_XXI_15"
            and G in PM_SAME_STAR_FORBIDDEN
        ):
            return res(
                "ak_reject_same_star_pm_forbidden",
                True,
                None,
                "PM XXI.15 forbidden shared star",
            ), tr
    # varna
    vt = VARNA_MC if cfg["VARNA_SCHEME"] == "MC_6_22" else VARNA_RAMAN
    varna = 1 if VARNA_ORDER.index(vt[br]) <= VARNA_ORDER.index(vt[gr]) else 0
    if varna == 0 and cfg["VARNA_LORD_EXCEPTION"] and cfg["CANCELLATIONS_IMPLICIT"]:
        pv_b, pv_g = PLANET_VARNA_MP[bl], PLANET_VARNA_MP[gl]
        order5 = VARNA_ORDER + ["Chandala"]
        if order5.index(pv_b) < order5.index(pv_g):
            varna_exc = True
            flags.append("VARNA_LORD_EXCEPTION_APPLIED")
        else:
            varna_exc = False
    else:
        varna_exc = False
    tr.append(("varna", vt[br], vt[gr], varna))
    # vashya
    if cfg["VASHYA_SCHEME"] != "MC_MANIPRABHA_4X4":
        return res(
            "ak_config_unsupported_vashya",
            False,
            cfg["VASHYA_SCHEME"],
            "No source table for this Vashya scheme",
        ), tr
    vashya = VASHYA_PTS[(VASHYA_CLASS_MC[gr], VASHYA_CLASS_MC[br])]
    tr.append(("vashya", VASHYA_CLASS_MC[br], VASHYA_CLASS_MC[gr], vashya))
    # tara
    c_gb = count_incl(gn, bn, 27)
    c_bg = count_incl(bn, gn, 27)
    ngood = int(tara_good(c_gb)) + int(tara_good(c_bg))
    tara = {2: Fraction(3), 1: Fraction(3, 2), 0: Fraction(0)}[ngood]
    tr.append(("tara", c_gb, c_bg, tara))
    # yoni
    yb, yg = YONI[B], YONI[G]
    ytab = (
        YONI14_TRANSCRIBED
        if cfg["YONI_CELL_POLICY"] == "AS_TRANSCRIBED"
        else YONI14_SCAN
    )
    if (
        cfg["YONI_FORCE_SYMMETRY"] in ("USE_HIGHER", "USE_LOWER")
        and cfg["YONI_CELL_POLICY"] != "OWNER_DECISION_REQUIRED"
    ):
        ytab = force_symmetry(ytab, cfg["YONI_FORCE_SYMMETRY"])
    yoni = ytab[yg][yb]
    hit_asym = (yg, yb) in YONI_ASYM_CELLS or (yb, yg) in YONI_ASYM_CELLS
    if hit_asym and cfg["YONI_FORCE_SYMMETRY"] not in ("USE_HIGHER", "USE_LOWER"):
        if cfg["YONI_CELL_POLICY"] == "OWNER_DECISION_REQUIRED":
            return res(
                "ak_yoni_cell_unresolved",
                False,
                [yg, yb],
                "Pair hits an asymmetric Yoni cell; owner decision required",
            ), tr
        flags.append("YONI_ASYMMETRIC_CELL_USED")
    tr.append(("yoni", yb, yg, yoni))
    # graha maitri
    gm = gm_points(cfg["GRAHA_MAITRI_SCHEME"], bl, gl)
    tr.append(("grahamaitri", bl, gl, gm))
    # gana
    gana = GANA_PTS[(GANA[G], GANA[B])]
    tr.append(("gana", GANA[B], GANA[G], gana))
    # bhakoot
    d_gb = count_incl(R.index(gr), R.index(br), 12)
    d_bg = count_incl(R.index(br), R.index(gr), 12)
    pair = {d_gb, d_bg}
    bad = pair in ({6, 8}, {5, 9}, {2, 12})
    if cfg["BHAKOOT_SUBVARIANT"] == "JYOTIHPRAKASHA" and bad and pair != {6, 8}:
        # girl 5th from boy bad, 9th good; girl 2nd from boy bad, 12th good
        bad = d_bg in (5, 2)
    if (
        bad
        and cfg["MITRA_SHADASHTAKA_GOOD"]
        and pair == {6, 8}
        and ((gr, br) in MITRA_SHADASHTAKA or (br, gr) in MITRA_SHADASHTAKA)
    ):
        bad = False
        flags.append("MITRA_SHADASHTAKA")
    inimical = (gr, br) in BHAKOOT_INIMICAL_1_7 + BHAKOOT_INIMICAL_4_10 or (
        br,
        gr,
    ) in BHAKOOT_INIMICAL_1_7 + BHAKOOT_INIMICAL_4_10
    if inimical:
        flags.append("BHAKOOT_INIMICAL_1_7_OR_4_10_PAIR")
        if cfg["BHAKOOT_INIMICAL_PAIRS_BAD"]:
            bad = True
    bhakoot = 0 if bad else 7
    tr.append(("bhakoot", d_gb, d_bg, bhakoot))
    # nadi
    nadi_same = NADI3[B] == NADI3[G]
    nadi_basis = "NADI3"
    padas_g = padas_in_rashi(gn, gp)
    if cfg["NADI_REGION"] == "AHALYA_4" and padas_g == 3:
        n4 = nadi4(bn, bp) == nadi4(gn, gp)
        nadi_same = n4 if cfg["NADI_COMBINATION"] == "REPLACE" else (nadi_same or n4)
        nadi_basis = "NADI4_" + cfg["NADI_COMBINATION"]
    if cfg["NADI_REGION"] == "PANCHALA_5" and padas_g == 2:
        n5 = nadi5(bn, bp, cfg["NADI5_INCLUDE_ABHIJIT"]) == nadi5(
            gn, gp, cfg["NADI5_INCLUDE_ABHIJIT"]
        )
        nadi_same = n5 if cfg["NADI_COMBINATION"] == "REPLACE" else (nadi_same or n5)
        nadi_basis = "NADI5_" + cfg["NADI_COMBINATION"]
    if cfg["NADI_REGION"] in ("AHALYA_4", "PANCHALA_5") and padas_g == 1:
        flags.append("NADI_GIRL_STAR_1_PADA_IN_RASHI_UNCOVERED_FALLBACK_3")
    if (
        nadi_same
        and cfg["NADI_GODAVARI_SOUTH"]
        and NADI3[B] != "Madhya"
        and nadi_basis == "NADI3"
    ):
        nadi_same = False
        flags.append("GODAVARI_SIDE_NADI_NOT_BLAMED")
    if (
        nadi_same
        and cfg["NADI_PADA_FALLBACK"]
        and pada_nadi(bn, bp) != pada_nadi(gn, gp)
    ):
        nadi_same = False
        flags.append("RAMAN_PADA_NADI_FALLBACK")
    nadi = 0 if nadi_same else 8
    tr.append(("nadi", NADI3[B], NADI3[G], nadi))
    raw = varna + vashya + tara + yoni + gm + gana + bhakoot + nadi
    # ---- named booleans ----
    lords_same = bl == gl
    lords_mutual_friends = rel(FR_MC, bl, gl) == "F" and rel(FR_MC, gl, bl) == "F"
    lords_friendly_loose = "E" not in (
        rel(FR_MC, bl, gl),
        rel(FR_MC, gl, bl),
    ) and "F" in (rel(FR_MC, bl, gl), rel(FR_MC, gl, bl))
    lords_friendly = lords_same or (
        lords_mutual_friends
        if cfg["BHAKOOT_LORD_FRIENDSHIP_TEST"] == "MUTUAL_FRIENDS"
        else lords_friendly_loose
    )
    nav_friendly = bnav == gnav or (
        rel(FR_MC, bnav, gnav) == "F" and rel(FR_MC, gnav, bnav) == "F"
    )
    nav_strong = (
        boy.get("navamsha_lord_strong") is True
        and girl.get("navamsha_lord_strong") is True
    )
    tara_clean = tara == 3
    rashi_vashya = (VASHYA_CLASS_MC[br] == "Nara" and gr != "Simha") or (
        br == "Simha" and gr != "Vrischika"
    )
    gm_present = gm >= 3  # T3: friend/neutral combos without enmity
    gm_dosha = not gm_present and not lords_same
    gana_dosha = (GANA[B] == "Rakshasa") != (GANA[G] == "Rakshasa")
    yoni_dosha = yoni == 0
    mc636 = (
        (same_rashi and not same_star)
        or (same_star and not same_rashi)
        or (same_star and same_rashi and bp != gp)
    )
    overrides = []
    nadi_dosha = nadi == 0
    if nadi_dosha and mc636 and cfg["CANCELLATIONS_IMPLICIT"]:
        nadi_dosha = False
        overrides.append("NADI_CANCELLED_MC_6_36")
    rajakoota = (not bad) and (pair in ({1}, {7}, {4, 10}, {3, 11})) and not inimical
    if nadi_dosha and cfg["RAJAKOOTA_CANCELS_NADI"] and rajakoota:
        nadi_dosha = False
        overrides.append("NADI_CANCELLED_RAJAKOOTA")
    nadi_clean = (nadi == 8) or (
        cfg["NADI_CANCELLED_COUNTS_AS_CLEAN"] and not nadi_dosha
    )
    bhakoot_dosha = bad
    if bhakoot_dosha:
        if cfg["BHAKOOT_PARIHARA_SCHEME"] == "MC_6_32_ANY":
            reasons = [
                k
                for k, v in [
                    ("same_lord", lords_same),
                    ("friendly_lords", lords_friendly),
                    ("navamsha_lords_friendly_and_strong", nav_friendly and nav_strong),
                    ("tara_clean", tara_clean),
                    ("rashi_vashya", rashi_vashya),
                ]
                if v
            ]
            if reasons and nadi_clean:
                bhakoot_dosha = False
                overrides.append("BHAKOOT_CANCELLED_MC_6_32:" + "+".join(reasons))
        else:
            scheme = cfg["BHAKOOT_PARIHARA_SCHEME"]
            if scheme in ("GARGA_COUNT", "ARSHA_ANY"):
                # Garga (via Jyotirnibandha, Piyushadhara p272)
                k = int(gm_present) + int(tara_clean) + int(rashi_vashya)
                need = 3 if pair == {6, 8} else 2
                if k >= need and nadi_clean:
                    bhakoot_dosha = False
                    overrides.append(f"BHAKOOT_CANCELLED_GARGA_{k}_OF_3")
            if bhakoot_dosha and scheme in ("NARADA_LORDS", "ARSHA_ANY"):
                # Narada Samhita 29.131: same or friendly lords redeem 2/12 and
                # 5/9, never 6/8
                if pair != {6, 8} and lords_friendly and nadi_clean:
                    bhakoot_dosha = False
                    overrides.append("BHAKOOT_CANCELLED_NARADA")
    if gana_dosha:
        if "MC_6_36" in cfg["GANA_CANCELLATIONS"] and mc636:
            gana_dosha = False
            overrides.append("GANA_CANCELLED_MC_6_36")
        elif "GARGA" in cfg["GANA_CANCELLATIONS"] and gm_present and not bad:
            gana_dosha = False
            overrides.append("GANA_CANCELLED_GARGA")
        elif "MC_6_33" in cfg["GANA_CANCELLATIONS"] and (
            (lords_friendly and nav_friendly)
            if cfg["MC_6_33_GANA_JOIN"] == "AND"
            else (lords_friendly or nav_friendly)
        ):
            gana_dosha = False
            overrides.append("GANA_CANCELLED_MC_6_33_" + cfg["MC_6_33_GANA_JOIN"])
        elif "ATRI" in cfg["GANA_CANCELLATIONS"] and (lords_friendly or nav_friendly):
            gana_dosha = False
            overrides.append("GANA_CANCELLED_ATRI")
    if yoni_dosha and cfg["YONI_CANCELLATION"] and (not bad) and vashya > 0:
        yoni_dosha = False
        overrides.append("YONI_CANCELLED_P264")
    if gm_dosha:
        if "VASISHTHA_NAVAMSHA" in cfg["GM_CANCELLATIONS"] and nav_friendly:
            gm_dosha = False
            overrides.append("GM_CANCELLED_VASISHTHA")
        elif "MC_6_33_BHAKOOT" in cfg["GM_CANCELLATIONS"] and not bad:
            gm_dosha = False
            overrides.append("GM_CANCELLED_MC_6_33")
    tara_dosha = tara == 0
    if tara_dosha and cfg["TARA_VOID_MC_6_36"] and mc636:
        tara_dosha = False
        overrides.append("TARA_CANCELLED_MC_6_36")
    restored = raw
    if "NADI_CANCELLED_MC_6_36" in overrides or "NADI_CANCELLED_RAJAKOOTA" in overrides:
        restored += 8
    if any(o.startswith("BHAKOOT_CANCELLED") for o in overrides):
        restored += 7
    adjusted = restored if cfg["CANCELLATION_RESTORES_POINTS"] else raw
    value = {
        "raw_total": Fraction(raw),
        "adjusted_total": Fraction(adjusted),
        "restored_total": Fraction(restored),
        "kootas": {t[0]: Fraction(t[3]) for t in tr},
        "overrides": overrides,
        "flags": flags,
        "boy_rashi": br,
        "girl_rashi": gr,
        "boy_lord": bl,
        "girl_lord": gl,
        "boy_nav_lord": bnav,
        "girl_nav_lord": gnav,
        "bhakoot_pair": sorted(pair),
        "varna_exception": varna_exc,
        "doshas_remaining": [
            k
            for k, v in [
                ("nadi", nadi_dosha),
                ("bhakoot", bhakoot_dosha),
                ("gana", gana_dosha),
                ("yoni", yoni_dosha),
                ("grahamaitri", gm_dosha),
                ("tara", tara_dosha),
            ]
            if v
        ],
    }
    if nadi_dosha and cfg["NADI_DOSHA_IS_VETO"]:
        return res(
            "ak_reject_nadi_dosha",
            True,
            value,
            "MC 6.34 + Narada (p275): ekanadi rejected even with all gunas",
        ), tr
    if cfg["REQUIRE_BHAKOOT_OR_GRAHAMAITRI"] and bad and gm_dosha and bhakoot_dosha:
        return res(
            "ak_reject_bhakoot_and_grahamaitri_both_bad",
            True,
            value,
            "Maniprabha on MC 6.33: one of bhakoot-shuddhi / grahamaitri must hold",
        ), tr
    total = adjusted
    good_bhakoot = not bad or not bhakoot_dosha
    if cfg["THRESHOLD_SCHEME"] == "MORE_THAN_HALF_18":
        st = (
            ("ak_pass_more_than_half", "Maniprabha p174: >18 of 36")
            if total > 18
            else ("ak_censured_not_more_than_half", "Maniprabha p174: <=18")
        )
    elif not bad:
        if total < 16:
            st = (
                "ak_censured_good_bhakoot",
                "Maniprabha p174: <16 censured (good bhakoot)",
            )
        elif total < 20:
            st = ("ak_madhyama_good_bhakoot", "16<=t<20 middling")
        elif total < 30:
            st = ("ak_uttama_good_bhakoot", "20<=t<30 good")
        else:
            st = ("ak_uttamottama_good_bhakoot", "30<=t<=36 best")
    else:
        if total <= 20:
            st = (
                "ak_censured_bad_bhakoot",
                "Maniprabha p174: <=20 censured (bad bhakoot)",
            )
        elif total < 25:
            st = ("ak_madhyama_bad_bhakoot", "20<t<25 middling")
        elif total < 30:
            st = ("ak_uttama_bad_bhakoot", "25<=t<30 good")
        else:
            st = ("ak_uttamottama_bad_bhakoot", "30<=t<=36 best")
    if (
        st[0].startswith("ak_censured")
        and cfg["LOW_SCORE_PARIHARA_OVERRIDE"]
        and overrides
        and not value["doshas_remaining"]
    ):
        st = (
            "ak_censured_overridden_by_parihara",
            "Maniprabha mantavya: low gunas but doshas cancelled",
        )
    return res(st[0], True, value, st[1]), tr


# ---------- DASHAKOOTA (Kalaprakasika) ----------
def dk_rel_table(cfg):
    if cfg["DK_FRIENDSHIP"] == "KALAPRAKASIKA":
        return FR_KP
    if cfg["DK_FRIENDSHIP"] == "PM_XXI_19":
        return {a: {"F": FR_PM19[a], "E": []} for a in P7}
    return FR_MC


def dashakoota(boy, girl, cfg):
    bn, bp, gn, gp = boy["nakshatra"], boy["pada"], girl["nakshatra"], girl["pada"]
    B, G = N[bn - 1], N[gn - 1]
    br, gr = R[rashi_of(bn, bp) - 1], R[rashi_of(gn, gp) - 1]
    bl, gl = LORD[R.index(br)], LORD[R.index(gr)]
    c = count_incl(gn, bn, 27)
    c_rev = count_incl(bn, gn, 27)
    tara = (c - 1) % 9 + 1
    paryaya = (c - 1) // 9 + 1
    out = {}
    notes = []
    # 1 Dina
    if c == 1:
        if B in KP_SAME_STAR_AVOID:
            dina = False
            notes.append("same star in avoid list")
        else:
            dina = True
            notes.append(
                "same star "
                + ("excellent" if B in KP_SAME_STAR_EXCELLENT else "neutral")
            )
    elif c == 27:
        dina = br == gr
        notes.append(
            "27th: " + ("diminished (same sign)" if dina else "bad (different signs)")
        )
    elif c == 22 or c_rev == 22:
        dina = False
        notes.append("22nd vainasika")
    elif paryaya == 3:
        dina = True
        notes.append("3rd paryaya: no evil")
    elif paryaya == 2 and tara in KP_PARYAYA2_BAD_PADAS:
        dina = bp != KP_PARYAYA2_BAD_PADAS[tara]
        notes.append("2nd paryaya pada rule")
    elif tara in KP_DINA_GOOD_TARAS:
        dina = True
    elif tara in KP_DINA_BAD_TARAS:
        dina = False
    else:
        dina = cfg["DK_DINA_TARA_1_9_PASS"]
        notes.append(f"tara {tara} not listed good or bad (config)")
    pr = (B, G)
    prs = {(B, G), (G, B)}
    if any(p in KP_GOOD_PAIRS for p in prs):
        dina = True
        notes.append("KP good pair overrides")
    if any(p in KP_BAD_PAIRS for p in prs):
        dina = False
        notes.append("KP bad pair")
    out["dina"] = dina
    # 2 Gana
    gb, gg = GANA[B], GANA[G]
    if gb == gg or {gb, gg} == {"Deva", "Manushya"}:
        gana = True
    else:
        gana = False
        if (
            cfg["DK_GANA_14_EXCEPTION"]
            and cfg["CANCELLATIONS_IMPLICIT"]
            and "Rakshasa" in (gb, gg)
            and count_incl(bn, gn, 27) > 14
        ):
            gana = True
            notes.append("gana: bride beyond 14th from groom")
    out["gana"] = gana
    out["mahendra"] = c in MAHENDRA_COUNTS
    out["stree_deergha"] = c > cfg["DK_STREE_DEERGHA"]
    yb, yg = YONI[B], YONI[G]
    hostile = {
        "KALAPRAKASIKA": KP_YONI_HOSTILE,
        "RAMAN": RAMAN_YONI_HOSTILE,
        "MC_MAHAVAIRA": MC_MAHAVAIRA,
        "NARADA": NARADA_YONI_VAIRA,
    }[cfg["DK_YONI_HOSTILE_LIST"]]
    out["yoni"] = not ((yb, yg) in hostile or (yg, yb) in hostile)
    r = count_incl(R.index(gr), R.index(br), 12)  # groom's rashi counted from bride's
    if r == 1:
        rasi = True
    elif r == 2:
        rasi = R.index(br) % 2 == 1  # even sign (Vrishabha=2nd sign) -> index odd
    elif r == 6:
        rasi = (gr, br) in KP_RASI_6_GOOD_PAIRS
    else:
        rasi = r not in (3, 4, 5)
    out["rasi"] = rasi
    T = dk_rel_table(cfg)
    if bl == gl:
        lord_ok = True
    elif cfg["DK_LORD_FRIEND_TEST"] == "MUTUAL_FRIENDS":
        lord_ok = rel(T, bl, gl) == "F" and rel(T, gl, bl) == "F"
    else:
        lord_ok = rel(T, bl, gl) == "F" or rel(T, gl, bl) == "F"
    out["rasyadhipati"] = lord_ok
    out["vasya"] = br in KP_VASYA[gr] or gr in KP_VASYA[br]
    out["rajju"] = RAJJU5[B] != RAJJU5[G]
    vedha = (
        (B, G) in VEDHA_PAIRS
        or (G, B) in VEDHA_PAIRS
        or (B != G and B in VEDHA_TRIPLE and G in VEDHA_TRIPLE)
    )
    out["vedha"] = not vedha
    overrides = []
    if cfg["DK_KP_EXCEPTION"] and (bl == gl or lord_ok or r == 7):
        for k in ("rajju", "vedha", "gana", "rasi"):
            if not out[k]:
                out[k] = True
                overrides.append("KP_EXCEPTION_" + k.upper())
    if cfg["DK_RAMAN_ANTIDOTES"]:
        if not out["stree_deergha"] and out["rasi"] and out["rasyadhipati"]:
            out["stree_deergha"] = True
            overrides.append("RAMAN_SD")
        if not out["rasyadhipati"] and r == 7:
            out["rasyadhipati"] = True
            overrides.append("RAMAN_GM_1_7")
        if (
            not out["rajju"]
            and out["rasyadhipati"]
            and out["rasi"]
            and out["dina"]
            and out["mahendra"]
        ):
            out["rajju"] = True
            overrides.append("RAMAN_RAJJU")
    n_ok = sum(1 for v in out.values() if v)
    val = {
        "agreements": n_ok,
        "checks": out,
        "count_bride_to_groom": c,
        "tara": tara,
        "paryaya": paryaya,
        "rasi_count": r,
        "overrides": overrides,
        "notes": notes,
    }
    if cfg["DK_RAJJU_DINA_MANDATORY"] and not (out["rajju"] and out["dina"]):
        return res(
            "dk_reject_rajju_or_dina_missing",
            True,
            val,
            "KP p76: Dina and Rajju first in importance (strict option)",
        )
    if n_ok >= cfg["DK_MIN_AGREEMENTS"]:
        return res(
            "dk_pass_min_agreements", True, val, "KP p76: at least five of ten agree"
        )
    return res(
        "dk_refer_to_omen",
        True,
        val,
        "KP p76: fewer than five agree; be guided by omen (sakuna)",
    )


# ---------- KUJA ----------
def kuja_person(person, cfg):
    k = person.get("kuja")
    if k is None:
        return res("kuja_input_missing", False, None, "kuja inputs absent")
    sign = k.get("mars_sign")
    if sign not in R:
        return res(
            "kuja_bad_mars_sign", False, sign, "mars_sign must be one of 12 rashis"
        )
    houses = KUJA_HOUSES[cfg["KUJA_HOUSE_SCHEME"]]
    hits = []
    exempted = []
    for ref in cfg["KUJA_REFERENCES"]:
        h = k.get("house_from_" + ref.lower())
        if h is None:
            continue
        if not isinstance(h, int) or not (1 <= h <= 12):
            return res("kuja_bad_house", False, h, "house must be 1..12")
        if h not in houses:
            continue
        if cfg["KUJA_SIGN_EXCEPTIONS"]:
            if sign in KUJA_ABSOLUTE_EXEMPT_SIGNS:
                exempted.append(ref)
                continue
            if h in KUJA_SIGN_EXEMPT and sign in KUJA_SIGN_EXEMPT[h]:
                exempted.append(ref)
                continue
        hits.append(ref)
    if not hits:
        return res(
            "kuja_none",
            True,
            {"refs": [], "sign_exempted": exempted},
            "no reference point gives Mars in a dosha house after exceptions",
        )
    if cfg["KUJA_CONJUNCTION_CANCEL"] and (k.get("conj_jupiter") or k.get("conj_moon")):
        return res(
            "kuja_cancelled_conjunction",
            True,
            hits,
            "Raman Muhurtha p100: Mars with Jupiter or Moon",
        )
    if cfg["KUJA_BENEFIC_ASPECT_CANCEL"] and k.get("benefic_aspect"):
        return res(
            "kuja_cancelled_benefic_aspect",
            True,
            hits,
            "BPHS Stri-jataka (SECONDARY report only)",
        )
    strength = max(KUJA_REFERENCE_STRENGTH[h] for h in hits)
    return res(
        "kuja_present",
        True,
        {"refs": hits, "strength": strength},
        "Mars in dosha house",
    )


def kuja_match(boy, girl, cfg):
    kb, kg = kuja_person(boy, cfg), kuja_person(girl, cfg)
    if not kb["valid"] or not kg["valid"]:
        return (
            res(
                "kuja_not_evaluated",
                False,
                [kb["status"], kg["status"]],
                "kuja input missing or malformed",
            ),
            kb,
            kg,
        )
    pb, pg = kb["status"] == "kuja_present", kg["status"] == "kuja_present"
    if pb and pg and cfg["KUJA_MUTUAL_CANCEL"]:
        return (
            res(
                "kuja_cancelled_mutual", True, None, "Raman p99: dosha in both cancels"
            ),
            kb,
            kg,
        )
    if pb and pg:
        return (
            res(
                "kuja_present_both",
                True,
                {"boy": kb["computed_value"], "girl": kg["computed_value"]},
                "dosha in both charts; mutual cancellation not applied",
            ),
            kb,
            kg,
        )
    if pb or pg:
        return (
            res(
                "kuja_one_sided",
                True,
                {
                    "boy": kb["computed_value"] if pb else None,
                    "girl": kg["computed_value"] if pg else None,
                },
                "dosha in one chart only",
            ),
            kb,
            kg,
        )
    return res("kuja_clear", True, None, "neither chart has an effective dosha"), kb, kg


# ---------- PRASNA MARGA ----------
def pm_report(boy, girl, cfg):
    bn, bp, gn, gp = boy["nakshatra"], boy["pada"], girl["nakshatra"], girl["pada"]
    B, G = N[bn - 1], N[gn - 1]
    br, gr = R[rashi_of(bn, bp) - 1], R[rashi_of(gn, gp) - 1]
    bl, gl = LORD[R.index(br)], LORD[R.index(gr)]
    if (
        cfg["PM_CHITTA_OVERRIDE"]
        and cfg["CANCELLATIONS_IMPLICIT"]
        and boy.get("mutual_love")
        and girl.get("mutual_love")
    ):
        return res(
            "pm_accept_chitta_override",
            True,
            None,
            "PM XXI.54-55: mutual love overrides other agreement",
        )
    r = count_incl(R.index(gr), R.index(br), 12)
    c = count_incl(gn, bn, 27)
    out = {}
    T = (
        {a2: {"F": FR_PM19[a2], "E": []} for a2 in P7}
        if cfg["PM_FRIENDSHIP"] == "PM_XXI_19"
        else FR_MC
    )
    a = cfg["PM_RASI_AUTHORITY"]
    if r == 1:
        out["rasi"] = "good" if bn != gn else "bad"
    elif a == "BRIHASPATI_XXI_7":
        # Brihaspati (PM XXI.7): 6th/8th ruinous unless same or friendly lords
        lords_ok = bl == gl or (rel(T, bl, gl) == "F" and rel(T, gl, bl) == "F")
        out["rasi"] = "bad" if r in (6, 8) and not lords_ok else "good"
    elif a == "SARVASIDDHI":
        out["rasi"] = "bad" if r in (2, 3, 4, 5, 6) else "good"
    elif a == "MUHURTA_SANGRAHA":
        out["rasi"] = (
            "good"
            if r >= 7
            else ("madhyama" if r == 6 else ("conditional" if r == 4 else "bad"))
        )
    elif a == "XXI_10":
        out["rasi"] = "bad" if r in (2, 5, 6, 8, 12) else "good"
    else:
        out["rasi"] = "unknown_authority"
    out["rasyadhipa"] = (
        "good"
        if (bl == gl or rel(T, bl, gl) == "F" or rel(T, gl, bl) == "F")
        else "bad"
    )
    out["vasya"] = "good" if (br in PM_VASYA[gr] or gr in PM_VASYA[br]) else "absent"
    t = (c - 1) % 9 + 1 if cfg["PM_DINA_COUNT_MODE"] == "TARA_CYCLE" else c
    out["dina"] = "bad" if t in (3, 5, 6, 7) else "good"
    nav = count_incl(gpada(gn, gp), gpada(bn, bp), 108)
    out["navamsha_88_108"] = "bad" if nav in (88, 108) else "good"
    out["mahendra"] = (
        "good" if c in (4, 7, 10) or count_incl(bn, gn, 27) in (4, 7) else "absent"
    )
    out["stree_deergha"] = "good" if c > cfg["PM_STREE_DEERGHA"] else "absent"
    vb, vg = PM_VARNA_STAR[B], PM_VARNA_STAR[G]
    if "Pratiloma" in (vb, vg) and vb != vg:
        out["varna"] = "bad"
    elif "Anuloma" in (vb, vg) and vb != vg:
        out["varna"] = "passable"
    elif vb == vg:
        out["varna"] = "best"
    else:
        out["varna"] = (
            "admissible" if VARNA_ORDER.index(vb) < VARNA_ORDER.index(vg) else "bad"
        )
    s = (PM_SEX31[B], PM_SEX31[G])
    out["yoni_sex_31"] = {
        ("M", "M"): "bad",
        ("M", "F"): "good",
        ("M", "E"): "good",
        ("F", "M"): "bad",
        ("F", "F"): "ordinary",
        ("F", "E"): "not_favoured",
        ("E", "M"): "bad",
        ("E", "F"): "passable",
        ("E", "E"): "not_favoured",
    }[s]
    gb, gg = GANA[B], GANA[G]
    gm = {
        ("Deva", "Manushya"): "fairly_good",
        ("Rakshasa", "Manushya"): "ordinary",
        ("Manushya", "Deva"): "bad",
        ("Manushya", "Rakshasa"): "bad",
        ("Deva", "Rakshasa"): "bad",
        ("Rakshasa", "Deva"): "bad",
    }
    out["gana"] = "good" if gb == gg else gm[(gb, gg)]
    if (
        cfg["CANCELLATIONS_IMPLICIT"]
        and (gb, gg) == ("Manushya", "Rakshasa")
        and out["stree_deergha"] == "good"
    ):
        out["gana"] = "exception_XXI_34"
    out["pakshi"] = "good" if PM_PAKSHI[B] == PM_PAKSHI[G] else "unspecified"
    vedha = (
        (B, G) in VEDHA_PAIRS
        or (G, B) in VEDHA_PAIRS
        or (B != G and B in VEDHA_TRIPLE and G in VEDHA_TRIPLE)
    )
    out["vedha"] = "bad" if vedha else "good"
    out["vedha_division"] = "bad" if RAJJU5[B] == RAJJU5[G] else "good"
    xb, xg = PM_BHUTA[B], PM_BHUTA[G]
    out["bhuta"] = (
        "good"
        if xb == xg
        else ("bad" if {xb, xg} == {"Jala", "Teja"} else "passable_or_good")
    )
    out["rajju_3x9"] = "bad" if NADI3[B] == NADI3[G] else "good"
    vy = (c * 5) % 7
    ay = (count_incl(bn, gn, 27) * 5) % 7
    out["aya_vyaya"] = (
        "good" if ay > vy else ("bad" if vy > ay else "equal_unspecified")
    )
    core = ["vasya", "mahendra", "rasi", "rasyadhipa"]
    core_ok = sum(1 for k in core if out[k] == "good")
    val = {
        "items": out,
        "core_items_agreeing": core_ok,
        "rasi_count": r,
        "star_count": c,
        "navamsha_count": nav,
        "aya": ay,
        "vyaya": vy,
    }
    if core_ok == 4:
        return res(
            "pm_core_agree",
            True,
            val,
            "PM XXI.69: core Vasya/Mahendra/Janma Rasi/Rasi lord agree (Yoni by animal is unmappable; see gaps)",
        )
    return res(
        "pm_core_incomplete", True, val, "PM XXI.69: at least one core item lacking"
    )


# ---------- D-4: dual-mode evaluation ----------
CANCELLATION_KEYS_WITH = {
    "CANCELLATIONS_IMPLICIT": True,
    "VARNA_LORD_EXCEPTION": True,
    "NADI_CANCELLED_COUNTS_AS_CLEAN": True,
    "RAJAKOOTA_CANCELS_NADI": True,
    "MITRA_SHADASHTAKA_GOOD": True,
    "GANA_CANCELLATIONS": ["MC_6_36", "GARGA", "MC_6_33", "ATRI"],
    "YONI_CANCELLATION": True,
    "GM_CANCELLATIONS": ["VASISHTHA_NAVAMSHA", "MC_6_33_BHAKOOT"],
    "TARA_VOID_MC_6_36": True,
    "LOW_SCORE_PARIHARA_OVERRIDE": True,
    "DK_GANA_14_EXCEPTION": True,
    "DK_KP_EXCEPTION": True,
    "DK_RAMAN_ANTIDOTES": True,
    "KUJA_SIGN_EXCEPTIONS": True,
    "KUJA_CONJUNCTION_CANCEL": True,
    "KUJA_MUTUAL_CANCEL": True,
    "KUJA_BENEFIC_ASPECT_CANCEL": True,
    "PM_CHITTA_OVERRIDE": True,
}
CANCELLATION_KEYS_WITHOUT: dict[str, bool | list[str] | str] = {
    k: ([] if isinstance(v, list) else False) for k, v in CANCELLATION_KEYS_WITH.items()
}
# The mode controls bhakoot pariharas through MC 6.32/Garga: in WITHOUT mode the parihara block is skipped.
CANCELLATION_KEYS_WITHOUT["BHAKOOT_PARIHARA_SCHEME"] = "NONE"
CANCELLATION_KEYS_WITHOUT["REQUIRE_BHAKOOT_OR_GRAHAMAITRI"] = (
    True  # raw rule MC 6.33 (a rule, not a parihara)
)
# tier of each cancellation label (prefix match) with its rule id and source
CANCELLATION_TIERS = [
    ("NADI_CANCELLED_MC_6_36", "T0", "R-AK-22 MC 6.36"),
    (
        "NADI_CANCELLED_RAJAKOOTA",
        "T2",
        "R-AK-24 rajakoota verse via Maniprabha p184-185",
    ),
    (
        "BHAKOOT_CANCELLED_MC_6_32",
        "T0",
        "R-AK-25 MC 6.32 (nadi-clean via MC 6.36 = owner D-1, T1)",
    ),
    ("BHAKOOT_CANCELLED_GARGA", "T0", "R-AK-26 Garga"),
    ("BHAKOOT_CANCELLED_NARADA", "T0", "R-AK-26b Narada Samhita 29.131"),
    ("GANA_CANCELLED_MC_6_36", "T0", "R-AK-22 MC 6.36"),
    ("GANA_CANCELLED_GARGA", "T0", "R-AK-30 Garga"),
    ("GANA_CANCELLED_MC_6_33", "T0 rule / T4 join", "R-AK-29 MC 6.33"),
    ("GANA_CANCELLED_ATRI", "T0", "R-AK-31 Atri"),
    ("YONI_CANCELLED_P264", "T0 rule / T1 op.", "R-AK-32 Piyushadhara p264"),
    ("GM_CANCELLED_VASISHTHA", "T0", "R-AK-33 Vasishtha"),
    ("GM_CANCELLED_MC_6_33", "T0", "R-AK-28 MC 6.33"),
    ("TARA_CANCELLED_MC_6_36", "T2", "R-AK-23 Piyushadhara p277"),
    ("MITRA_SHADASHTAKA", "T2", "R-AK-15 Jaganmohana via p268"),
    ("VARNA_LORD_EXCEPTION_APPLIED", "T0", "R-AK-05 Maniprabha p175"),
    ("LOW_SCORE_PARIHARA_OVERRIDE", "T2", "R-AK-36 Maniprabha p190 mantavya"),
    ("KP_EXCEPTION", "T0", "R-DK-12 Kalaprakasika p76"),
    ("RAMAN_", "T0 / T4 truncated", "R-DK-13 Raman Muhurtha p93"),
    ("DK_GANA_14_EXCEPTION", "T0", "R-DK-03 Kalaprakasika p72"),
    ("KUJA_SIGN_EXCEPTION", "T0", "R-KJ-03 Raman Muhurtha p99-100"),
    ("KUJA_CANCELLED_CONJUNCTION", "T0", "R-KJ-04 Raman Muhurtha p100"),
    ("KUJA_CANCELLED_MUTUAL", "T0", "R-KJ-05 Raman Muhurtha p99"),
    ("KUJA_CANCELLED_BENEFIC_ASPECT", "T2", "R-KJ-06 SECONDARY web article"),
    ("PM_CHITTA_OVERRIDE", "T0", "R-PM-21 PM XXI.54-55"),
    ("PM_GANA_EXCEPTION_XXI_34", "T0", "R-PM-12 PM XXI.34"),
]


def tier_of(label):
    for pfx, t, src in CANCELLATION_TIERS:
        if label.startswith(pfx):
            return t, src
    return "UNTAGGED", "-"


def evaluate_single(boy, girl, cfg=None):
    """Evaluate one explicit configuration and return one result set."""
    cfg = resolve_config(cfg)
    vb, vg = validate(boy, "boy"), validate(girl, "girl")
    if not vb["valid"]:
        return {"overall": vb}
    if not vg["valid"]:
        return {"overall": vg}
    out = {}
    if cfg["MODE"] in ("ALL", "ASHTAKOOTA"):
        out["ashtakoota"] = ashtakoota(boy, girl, cfg)[0]
    if cfg["MODE"] in ("ALL", "DASHAKOOTA"):
        out["dashakoota"] = dashakoota(boy, girl, cfg)
    if cfg["MODE"] in ("ALL", "KUJA"):
        km, kb, kg = kuja_match(boy, girl, cfg)
        km = dict(km)
        km["boy"] = kb
        km["girl"] = kg
        out["kuja"] = km
    if cfg["MODE"] in ("ALL", "PRASNA_MARGA"):
        out["prasna_marga"] = pm_report(boy, girl, cfg)
    out["overall"] = res(
        "report_only",
        True,
        {k: v["status"] for k, v in out.items()},
        "systems are reported side by side; no merged verdict (regional schools not merged)",
    )
    return out


def fired_cancellations(r):
    """List every cancellation/exception that fired in a WITH-mode result, with tier and source."""
    f = []

    def add(system, label, who=None):
        t, src = tier_of(label)
        f.append(
            {
                "system": system,
                "id": label,
                "tier": t,
                "source": src,
                **({"chart": who} if who else {}),
            }
        )

    a = r.get("ashtakoota")
    if a and isinstance(a.get("computed_value"), dict):
        v = a["computed_value"]
        for o in v.get("overrides", []):
            add("ashtakoota", o)
        for fl in v.get("flags", []):
            if fl in ("MITRA_SHADASHTAKA", "VARNA_LORD_EXCEPTION_APPLIED"):
                add("ashtakoota", fl)
        if a["status"] == "ak_censured_overridden_by_parihara":
            add("ashtakoota", "LOW_SCORE_PARIHARA_OVERRIDE")
    d = r.get("dashakoota")
    if d and isinstance(d.get("computed_value"), dict):
        for o in d["computed_value"]["overrides"]:
            add("dashakoota", o)
        if any(
            n.startswith("gana: bride beyond 14th")
            for n in d["computed_value"]["notes"]
        ):
            add("dashakoota", "DK_GANA_14_EXCEPTION")
    k = r.get("kuja")
    if k:
        for who in ("boy", "girl"):
            p = k.get(who) or {}
            if p.get("status", "").startswith("kuja_cancelled"):
                add("kuja", p["status"].upper(), who)
            cv = p.get("computed_value")
            if isinstance(cv, dict) and cv.get("sign_exempted"):
                add("kuja", "KUJA_SIGN_EXCEPTION:" + "+".join(cv["sign_exempted"]), who)
        if k["status"] == "kuja_cancelled_mutual":
            add("kuja", "KUJA_CANCELLED_MUTUAL")
    p = r.get("prasna_marga")
    if p:
        if p["status"] == "pm_accept_chitta_override":
            add("prasna_marga", "PM_CHITTA_OVERRIDE")
        elif (
            isinstance(p.get("computed_value"), dict)
            and p["computed_value"]["items"].get("gana") == "exception_XXI_34"
        ):
            add("prasna_marga", "PM_GANA_EXCEPTION_XXI_34")
    return f


def evaluate(boy, girl, cfg=None):
    """Owner decision D-4: every match is evaluated in BOTH modes; the end user chooses which to follow.
    cfg sets every non-cancellation variant (schemes, regions, thresholds); cancellation keys are fixed by the mode."""
    base = dict(cfg or {})
    resolve_config(base)
    w = evaluate_single(boy, girl, dict(base, **CANCELLATION_KEYS_WITH))
    wo = evaluate_single(boy, girl, dict(base, **CANCELLATION_KEYS_WITHOUT))
    if not w["overall"]["valid"]:
        return {"overall": w["overall"]}
    systems = [
        k for k in ("ashtakoota", "dashakoota", "kuja", "prasna_marga") if k in w
    ]
    side = {
        s: {
            "with_cancellations": w[s],
            "without_cancellations": wo[s],
            "verdict_differs": w[s]["status"] != wo[s]["status"],
        }
        for s in systems
    }
    return {
        "systems": side,
        "cancellations_fired": fired_cancellations(w),
        "overall": res(
            "report_both_modes",
            True,
            {
                "with_cancellations": {s: w[s]["status"] for s in systems},
                "without_cancellations": {s: wo[s]["status"] for s in systems},
            },
            "D-4: both modes reported side by side; end user chooses; no merged verdict",
        ),
    }
