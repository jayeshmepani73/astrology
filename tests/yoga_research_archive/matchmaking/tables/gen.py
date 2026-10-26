import csv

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
# MC 6.29 (VQ Piyushadhara p266)
gana = {}
for i in [9, 8, 22, 17, 18, 23, 2, 13, 15]:
    gana[N[i]] = "Rakshasa"
for i in [10, 19, 24, 11, 20, 25, 3, 1, 5]:
    gana[N[i]] = "Manushya"
for i in [16, 6, 4, 21, 26, 14, 0, 12, 7]:
    gana[N[i]] = "Deva"
# MC 6.25-26 yoni
yoni = {
    0: "Ashva",
    23: "Ashva",
    14: "Mahisha",
    12: "Mahisha",
    22: "Simha",
    24: "Simha",
    1: "Gaja",
    26: "Gaja",
    7: "Mesha",
    2: "Mesha",
    21: "Vanara",
    19: "Vanara",
    20: "Nakula",
    4: "Sarpa",
    3: "Sarpa",
    17: "Mriga",
    16: "Mriga",
    18: "Shvana",
    5: "Shvana",
    6: "Marjara",
    8: "Marjara",
    9: "Mushaka",
    10: "Mushaka",
    15: "Vyaghra",
    13: "Vyaghra",
    11: "Go",
    25: "Go",
}
# sex per Raman Muhurtha p.82-83 (male listed first)
male = {0, 1, 7, 3, 18, 8, 9, 11, 14, 15, 17, 19, 24, 20}
# MC 6.34 nadi
adi = [17, 18, 5, 6, 11, 12, 23, 24, 0]
madhya = [7, 4, 13, 16, 1, 22, 19, 10, 25]
nadi = {}
for i in range(27):
    nadi[N[i]] = "Adi" if i in adi else ("Madhya" if i in madhya else "Antya")
# Rajju (Kalaprakasika ch13; Raman Muhurtha)
rajju = {}
for nm, l in [
    ("Pada", [0, 8, 9, 17, 18, 26]),
    ("Kati/Ooru", [1, 7, 10, 16, 19, 25]),
    ("Nabhi/Udara", [2, 6, 11, 15, 20, 24]),
    ("Kantha", [3, 5, 12, 14, 21, 23]),
    ("Shiro", [4, 13, 22]),
]:
    for i in l:
        rajju[N[i]] = nm
with open("nakshatra_attributes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "idx",
            "nakshatra",
            "gana[MC6.29 VQ]",
            "yoni[MC6.25-26 VQ]",
            "yoni_sex[Raman Muhurtha p82-83 TRANSCRIBED-from-OCR]",
            "nadi3[MC6.34 VQ]",
            "rajju[Kalaprakasika ch13 VQ]",
        ]
    )
    for i, n in enumerate(N):
        w.writerow(
            [i + 1, n, gana[n], yoni[i], "M" if i in male else "F", nadi[n], rajju[n]]
        )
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
lord = ["Ma", "Ve", "Me", "Mo", "Su", "Me", "Ve", "Ma", "Ju", "Sa", "Sa", "Ju"]
varna_mc = {
    "Karka": "Brahmana",
    "Vrischika": "Brahmana",
    "Mina": "Brahmana",
    "Mesha": "Kshatriya",
    "Simha": "Kshatriya",
    "Dhanu": "Kshatriya",
    "Vrishabha": "Vaishya",
    "Kanya": "Vaishya",
    "Makara": "Vaishya",
    "Mithuna": "Shudra",
    "Tula": "Shudra",
    "Kumbha": "Shudra",
}
varna_raman = {
    "Karka": "Brahmana",
    "Vrischika": "Brahmana",
    "Mina": "Brahmana",
    "Tula": "Kshatriya",
    "Simha": "Kshatriya",
    "Dhanu": "Kshatriya",
    "Mesha": "Vaishya",
    "Mithuna": "Vaishya",
    "Kumbha": "Vaishya",
    "Vrishabha": "Shudra",
    "Kanya": "Shudra",
    "Makara": "Shudra",
}
vashya_mc = {
    "Mithuna": "Nara",
    "Kanya": "Nara",
    "Tula": "Nara",
    "Mesha": "Chatushpada",
    "Vrishabha": "Chatushpada",
    "Simha": "Chatushpada",
    "Dhanu": "Chatushpada",
    "Karka": "Jalachara",
    "Makara": "Jalachara",
    "Kumbha": "Jalachara",
    "Mina": "Jalachara",
    "Vrischika": "Keeta",
}
vasya_s = {
    "Mesha": ["Simha", "Vrischika"],
    "Vrishabha": ["Karka", "Tula"],
    "Mithuna": ["Kanya"],
    "Karka": ["Vrischika", "Dhanu"],
    "Simha": ["Tula"],
    "Kanya": ["Mina", "Mithuna"],
    "Tula": ["Makara", "Kanya"],
    "Vrischika": ["Karka"],
    "Dhanu": ["Mina"],
    "Makara": ["Mesha", "Kumbha"],
    "Kumbha": ["Mesha"],
    "Mina": ["Makara"],
}
with open("rashi_attributes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "rashi",
            "lord",
            "varna_MC6.22[VQ]",
            "varna_Raman/Kalaprakasika[VQ]",
            "vashya_class_MC6.23+Maniprabha[VQ/TRANSCRIBED]",
            "south_vasya_signs_Raman_Muhurtha_p88[VQ]",
        ]
    )
    for i, r in enumerate(R):
        w.writerow(
            [
                r,
                lord[i],
                varna_mc[r],
                varna_raman[r],
                vashya_mc[r],
                "|".join(vasya_s[r]),
            ]
        )
# Graha maitri MC 6.27-28
F = {
    "Su": {"F": ["Ma", "Ju", "Mo"], "E": ["Ve", "Sa"]},
    "Mo": {"F": ["Me", "Su"], "E": []},
    "Ma": {"F": ["Mo", "Ju", "Su"], "E": ["Me"]},
    "Me": {"F": ["Ve", "Su"], "E": ["Mo"]},
    "Ju": {"F": ["Su", "Ma", "Mo"], "E": ["Me", "Ve"]},
    "Ve": {"F": ["Me", "Sa"], "E": ["Mo", "Su"]},
    "Sa": {"F": ["Ve", "Me"], "E": ["Mo", "Su", "Ma"]},
}
P = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"]


def rel(a, b):
    return "F" if b in F[a]["F"] else ("E" if b in F[a]["E"] else "N")


pts = {"FF": 5, "FN": 4, "NN": 3, "FE": 1, "NE": 0.5, "EE": 0}


def gm(a, b):
    if a == b:
        return 5
    k = "".join(sorted([rel(a, b), rel(b, a)], key="FNE".index))
    return pts[k]


with open("grahamaitri_7x7_DaivajnaManohara_rule.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "Interp: generated from MC 6.27-28 friendships + Daivajna-Manohara points quoted in Piyushadhara (5/4/3/1/0.5/0)"
        ]
        + P
    )
    for a in P:
        w.writerow([a] + [gm(a, b) for b in P])
# Varna 12x12 (boy cols)
order = ["Brahmana", "Kshatriya", "Vaishya", "Shudra"]


def varna(b, g, tab):
    return 1 if order.index(tab[b]) <= order.index(tab[g]) else 0


# Vashya points Maniprabha table (kanya row, vara col) TRANSCRIBED
VP = {
    ("Nara", "Nara"): 2,
    ("Nara", "Chatushpada"): 1,
    ("Nara", "Jalachara"): 0.5,
    ("Nara", "Keeta"): 1,
    ("Chatushpada", "Nara"): 1,
    ("Chatushpada", "Chatushpada"): 2,
    ("Chatushpada", "Jalachara"): 1,
    ("Chatushpada", "Keeta"): 0,
    ("Jalachara", "Nara"): 0.5,
    ("Jalachara", "Chatushpada"): 1,
    ("Jalachara", "Jalachara"): 2,
    ("Jalachara", "Keeta"): 1,
    ("Keeta", "Nara"): 1,
    ("Keeta", "Chatushpada"): 0,
    ("Keeta", "Jalachara"): 1,
    ("Keeta", "Keeta"): 2,
}


def bhakoot(b, g):
    d = (R.index(g) - R.index(b)) % 12 + 1
    e = (R.index(b) - R.index(g)) % 12 + 1
    return 0 if {d, e} in [{6, 8}, {5, 9}, {2, 12}] else 7


gpts = {
    ("Deva", "Deva"): 6,
    ("Deva", "Manushya"): 4,
    ("Deva", "Rakshasa"): 2,
    ("Manushya", "Deva"): 5,
    ("Manushya", "Manushya"): 6,
    ("Manushya", "Rakshasa"): 1,
    ("Rakshasa", "Deva"): 0,
    ("Rakshasa", "Manushya"): 0,
    ("Rakshasa", "Rakshasa"): 6,
}  # key (kanya,vara) TRANSCRIBED Maniprabha p183


def tara(b, g):
    def ok(x, y):
        c = (N.index(y) - N.index(x)) % 27 + 1
        return (c % 9) not in (3, 5, 7)

    s = ok(g, b) + ok(b, g)
    return {2: 3, 1: 1.5, 0: 0}[s]


Y = [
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
yt = [l.strip().split(",") for l in open("yoni_14x14_Maniprabha_TRANSCRIBED.csv")][1:]
YT = {r[0]: dict(zip(Y, map(float, r[1:]), strict=False)) for r in yt}
# Full 27x27 nakshatra -> (tara,yoni,gana,nadi) ; rashi-dependent kutas need rashi (pada) so give separate 12x12
for nm, fn in [
    ("tara", lambda b, g: tara(b, g)),
    ("yoni", lambda b, g: YT[yoni[N.index(g)]][yoni[N.index(b)]]),
    ("gana", lambda b, g: gpts[(gana[g], gana[b])]),
    ("nadi", lambda b, g: 0 if nadi[b] == nadi[g] else 8),
]:
    with open(f"ashtakoota_{nm}_27x27.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            ["rows=GIRL(kanya) cols=BOY(vara); Interp-generated from cited rule"] + N
        )
        for g in N:
            w.writerow([g] + [fn(b, g) for b in N])
for nm, fn in [
    ("varna_MC", lambda b, g: varna(b, g, varna_mc)),
    ("varna_Raman", lambda b, g: varna(b, g, varna_raman)),
    ("vashya_MCclasses", lambda b, g: VP[(vashya_mc[g], vashya_mc[b])]),
    ("grahamaitri", lambda b, g: gm(lord[R.index(b)], lord[R.index(g)])),
    ("bhakoot", bhakoot),
]:
    with open(f"ashtakoota_{nm}_12x12.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rows=GIRL cols=BOY; Interp-generated from cited rule"] + R)
        for g in R:
            w.writerow([g] + [fn(b, g) for b in R])
