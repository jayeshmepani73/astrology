import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_reference import (
    BHAKOOT_INIMICAL_1_7,
    BHAKOOT_INIMICAL_4_10,
    DEFAULT_CONFIG,
    FR_KP,
    FR_MC,
    FR_PM19,
    GANA,
    GANA_PTS,
    GM7_DM,
    GM7_MP,
    JYOTIRNIBANDHA_SAME_STAR_OK,
    KAKSHA_LORDS,
    KP_BAD_PAIRS,
    KP_DINA_BAD_TARAS,
    KP_DINA_GOOD_TARAS,
    KP_GOOD_PAIRS,
    KP_GOTRA,
    KP_GROOM_NEXT_ALLOWED_BRIDE_STARS,
    KP_ORDERED_PAIR_EFFECTS,
    KP_OTHER_PAIR_NOTES,
    KP_PARYAYA2_BAD_PADAS,
    KP_RASI_6_GOOD_PAIRS,
    KP_SAME_SIGN_ORDER_EXEMPT_PAIRS,
    KP_SAME_STAR_AVOID,
    KP_SAME_STAR_EXCELLENT,
    KP_SAME_STAR_NEUTRAL,
    KP_SEX,
    KP_VASYA,
    KP_YONI_HOSTILE,
    KUJA_ABSOLUTE_EXEMPT_SIGNS,
    KUJA_HOUSES,
    KUJA_REFERENCE_STRENGTH,
    KUJA_SIGN_EXEMPT,
    LORD,
    MAHENDRA_COUNTS,
    MC_MAHAVAIRA,
    MITRA_SHADASHTAKA,
    NADI3,
    P7,
    PADA_NADI_SEQ,
    PLANET_VARNA_MP,
    PM60_VARGA,
    PM_BHUTA,
    PM_GOTRA,
    PM_PAKSHI,
    PM_RASI_YONI,
    PM_SAME_STAR_FORBIDDEN,
    PM_SEX30,
    PM_SEX31,
    PM_VARNA_STAR,
    PM_VASYA,
    RAJJU5,
    RAMAN_YONI_HOSTILE,
    SEX_RAMAN,
    SRC_GRIDS,
    STARS28_FROM_KRITTIKA,
    VARNA_MC,
    VARNA_ORDER,
    VARNA_RAMAN,
    VASHYA_CLASS_MC,
    VASHYA_PTS,
    VASYA_RAMAN,
    VEDHA_PAIRS,
    VEDHA_TRIPLE,
    Y14,
    YONI,
    YONI14_LOWER,
    YONI14_OWNER,
    YONI14_SCAN,
    YONI14_TRANSCRIBED,
    N,
    R,
    count_incl,
    gm_points,
    gpada,
    is_abhijit,
    nadi3_zigzag,
    nadi4,
    nadi5,
    navamsha_of,
    pada_nadi,
    padas_in_rashi,
    rashi_of,
    tara_good,
)

OUT = os.path.dirname(os.path.abspath(__file__))
TD = os.path.join(OUT, "tables")
os.makedirs(TD, exist_ok=True)
report = {"checks": []}


def chk(name, ok, detail=""):
    report["checks"].append({"check": name, "pass": bool(ok), "detail": detail})
    assert ok, name + " " + str(detail)


# 1. regenerate every source grid from attributes and compare cell-by-cell
def rebuild(kind, b, g):
    if kind == "tara":
        cg, cb = (
            count_incl(N.index(g) + 1, N.index(b) + 1, 27),
            count_incl(N.index(b) + 1, N.index(g) + 1, 27),
        )
        return {2: 3, 1: 1.5, 0: 0}[int(tara_good(cg)) + int(tara_good(cb))]
    if kind == "yoni":
        return YONI14_TRANSCRIBED[YONI[g]][YONI[b]]
    if kind == "gana":
        return GANA_PTS[(GANA[g], GANA[b])]
    if kind == "nadi":
        return 0 if NADI3[b] == NADI3[g] else 8
    if kind == "bhakoot":
        d = {
            count_incl(R.index(g), R.index(b), 12),
            count_incl(R.index(b), R.index(g), 12),
        }
        return 0 if d in ({6, 8}, {5, 9}, {2, 12}) else 7
    if kind == "grahamaitri":
        return gm_points("DAIVAJNA_MANOHARA", LORD[R.index(b)], LORD[R.index(g)])
    if kind.startswith("varna"):
        t = VARNA_MC if kind == "varna_MC" else VARNA_RAMAN
        return 1 if VARNA_ORDER.index(t[b]) <= VARNA_ORDER.index(t[g]) else 0
    if kind == "vashya_MCclasses":
        return VASHYA_PTS[(VASHYA_CLASS_MC[g], VASHYA_CLASS_MC[b])]


for kind, gd in SRC_GRIDS.items():
    axis = N if kind in ("tara", "yoni", "gana", "nadi") else R
    chk(
        kind + "_shape",
        len(gd) == len(axis) and all(len(gd[r]) == len(axis) for r in axis),
        (len(gd), len(axis)),
    )
    mism = [
        (g, b, gd[g][b], rebuild(kind, b, g))
        for g in axis
        for b in axis
        if float(gd[g][b]) != float(rebuild(kind, b, g))
    ]
    chk(kind + "_matches_source_rule", not mism, mism[:5])
# nadi zigzag reproduces MC 6.34
z = {1: "Adi", 2: "Madhya", 3: "Antya"}
chk(
    "nadi3_zigzag_equals_MC_6_34",
    all(z[nadi3_zigzag(i + 1)] == NADI3[n] for i, n in enumerate(N)),
)
chk("gm_dm_symmetric", all(GM7_DM[a][b] == GM7_DM[b][a] for a in P7 for b in P7))
chk("gm_mp_symmetric", all(GM7_MP[a][b] == GM7_MP[b][a] for a in P7 for b in P7))
asym = [
    (a, b, YONI14_TRANSCRIBED[a][b], YONI14_TRANSCRIBED[b][a])
    for i, a in enumerate(Y14)
    for b in Y14[i + 1 :]
    if YONI14_TRANSCRIBED[a][b] != YONI14_TRANSCRIBED[b][a]
]
chk("yoni14_exactly_4_asymmetric_cells", len(asym) == 4, asym)
chk(
    "yoni14_mahavaira_zero",
    all(
        YONI14_TRANSCRIBED[a][b] == 0 and YONI14_TRANSCRIBED[b][a] == 0
        for a, b in MC_MAHAVAIRA
    ),
)
chk("yoni14_diagonal_4", all(YONI14_TRANSCRIBED[a][a] == 4 for a in Y14))
# GM: which cells differ between DM rule and Maniprabha table
gmdiff = [
    (a, b, GM7_DM[a][b], GM7_MP[a][b])
    for a in P7
    for b in P7
    if GM7_DM[a][b] != GM7_MP[a][b]
]
report["graha_maitri_DM_vs_MP_diff_cells"] = gmdiff
report["yoni_asymmetric_cells_transcribed"] = asym
# 108 padas
chk(
    "108_padas_rashi_9_each",
    all(
        sum(1 for n in range(1, 28) for p in range(1, 5) if rashi_of(n, p) == r) == 9
        for r in range(1, 13)
    ),
)
chk(
    "sex_lists_cover_27",
    len(KP_SEX) == 27 and len(PM_SEX30) == 27 and len(PM_SEX31) == 27,
)
chk("kp_gotra_28", len(KP_GOTRA) == 28)
chk("vedha_cover", len({x for p in VEDHA_PAIRS for x in p} | set(VEDHA_TRIPLE)) == 27)


def wcsv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def fmt(x):
    return int(x) if float(x).is_integer() else x


# 2. export grids (exact values, no rounding)
grids_json = {}
for kind, gd in SRC_GRIDS.items():
    axis = N if kind in ("tara", "yoni", "gana", "nadi") else R
    grids_json[kind] = {
        "rows": "girl (kanya)",
        "cols": "boy (vara)",
        "axis": axis,
        "values": [[fmt(gd[g][b]) for b in axis] for g in axis],
        "source_file": "tables/ashtakoota_{}_{}.csv".format(
            kind, "27x27" if axis is N else "12x12"
        ),
    }
    wcsv(
        os.path.join(
            TD, "ak_{}_{}.csv".format(kind, "27x27" if axis is N else "12x12")
        ),
        ["girl\\boy"] + axis,
        [[g] + [fmt(gd[g][b]) for b in axis] for g in axis],
    )
# yoni 27x27 under SCAN_REREAD
yscan = [[fmt(YONI14_SCAN[YONI[g]][YONI[b]]) for b in N] for g in N]
grids_json["yoni_SCAN_REREAD"] = {
    "rows": "girl",
    "cols": "boy",
    "axis": N,
    "values": yscan,
    "note": "identical to transcribed except cells where girl yoni=Ashva and boy yoni=Simha (1 instead of 2)",
}
wcsv(
    os.path.join(TD, "ak_yoni_SCAN_REREAD_27x27.csv"),
    ["girl\\boy"] + N,
    [[g] + yscan[i] for i, g in enumerate(N)],
)
# grahamaitri 12x12 Maniprabha scheme
gmmp = [
    [fmt(gm_points("MANIPRABHA_TABLE", LORD[R.index(b)], LORD[R.index(g)])) for b in R]
    for g in R
]
grids_json["grahamaitri_MANIPRABHA_TABLE"] = {
    "rows": "girl",
    "cols": "boy",
    "axis": R,
    "values": gmmp,
}
gmgl = [
    [fmt(gm_points("MANIPRABHA_GLOSS", LORD[R.index(b)], LORD[R.index(g)])) for b in R]
    for g in R
]
grids_json["grahamaitri_MANIPRABHA_GLOSS"] = {
    "rows": "girl",
    "cols": "boy",
    "axis": R,
    "values": gmgl,
}
wcsv(
    os.path.join(TD, "ak_grahamaitri_MANIPRABHA_GLOSS_12x12.csv"),
    ["girl\\boy"] + R,
    [[g] + gmgl[i] for i, g in enumerate(R)],
)
gl7 = {a: {b: gm_points("MANIPRABHA_GLOSS", b, a) for b in P7} for a in P7}
wcsv(
    os.path.join(TD, "ak_grahamaitri_MANIPRABHA_TABLE_12x12.csv"),
    ["girl\\boy"] + R,
    [[g] + gmmp[i] for i, g in enumerate(R)],
)
chk(
    "yoni14_owner_symmetric",
    all(YONI14_OWNER[a][b] == YONI14_OWNER[b][a] for a in Y14 for b in Y14),
)
chk(
    "yoni14_owner_values",
    YONI14_OWNER["Ashva"]["Mesha"] == 3
    and YONI14_OWNER["Ashva"]["Sarpa"] == 2
    and YONI14_OWNER["Mahisha"]["Gaja"] == 2
    and YONI14_OWNER["Gaja"]["Mahisha"] == 2
    and YONI14_OWNER["Ashva"]["Simha"] == 1,
)
chk(
    "yoni14_lower_values",
    YONI14_LOWER["Ashva"]["Mesha"] == 2
    and YONI14_LOWER["Ashva"]["Sarpa"] == 1
    and YONI14_LOWER["Mahisha"]["Gaja"] == 2,
)
chk(
    "yoni14_owner_differs_from_scan_only_in_asym_cells",
    sorted((a, b) for a in Y14 for b in Y14 if YONI14_OWNER[a][b] != YONI14_SCAN[a][b])
    == sorted([("Mesha", "Ashva"), ("Sarpa", "Ashva"), ("Mahisha", "Gaja")]),
)
for nm, t in [
    ("yoni14_OWNER_USE_HIGHER", YONI14_OWNER),
    ("yoni14_USE_LOWER", YONI14_LOWER),
]:
    y27 = [[fmt(t[YONI[g]][YONI[b]]) for b in N] for g in N]
    grids_json[nm.replace("yoni14", "yoni27")] = {
        "rows": "girl",
        "cols": "boy",
        "axis": N,
        "values": y27,
    }
    wcsv(
        os.path.join(TD, nm.replace("yoni14", "ak_yoni") + "_27x27.csv"),
        ["girl\\boy"] + N,
        [[g] + y27[i] for i, g in enumerate(N)],
    )
for nm, t in [
    ("yoni14_TRANSCRIBED", YONI14_TRANSCRIBED),
    ("yoni14_SCAN_REREAD", YONI14_SCAN),
    ("yoni14_OWNER_USE_HIGHER", YONI14_OWNER),
    ("yoni14_USE_LOWER", YONI14_LOWER),
]:
    grids_json[nm] = {
        "rows": "row yoni (orientation unknown: see conflicts)",
        "cols": "col yoni",
        "axis": Y14,
        "values": [[fmt(t[a][b]) for b in Y14] for a in Y14],
    }
    wcsv(
        os.path.join(TD, nm + "_14x14.csv"),
        ["row\\col"] + Y14,
        [[a] + [fmt(t[a][b]) for b in Y14] for a in Y14],
    )
for nm, t in [
    ("grahamaitri7_DAIVAJNA_MANOHARA", GM7_DM),
    ("grahamaitri7_MANIPRABHA_TABLE", GM7_MP),
    ("grahamaitri7_MANIPRABHA_GLOSS", gl7),
]:
    grids_json[nm] = {
        "rows": "kanya lord",
        "cols": "vara lord",
        "axis": P7,
        "values": [[fmt(t[a][b]) for b in P7] for a in P7],
    }
    wcsv(
        os.path.join(TD, nm + "_7x7.csv"),
        ["kanya\\vara"] + P7,
        [[a] + [fmt(t[a][b]) for b in P7] for a in P7],
    )
small = {
    "gana_points_kanya_vara": {f"{k[0]}|{k[1]}": v for k, v in GANA_PTS.items()},
    "vashya_points_kanya_vara": {f"{k[0]}|{k[1]}": v for k, v in VASHYA_PTS.items()},
}
grids_json["small_tables"] = small
# Dashakoota derived 27x27 (count bride->groom, mahendra, rajju-same, vedha) and 12x12 rasi count
cnt = [[count_incl(N.index(g) + 1, N.index(b) + 1, 27) for b in N] for g in N]
wcsv(
    os.path.join(TD, "dk_count_bride_to_groom_27x27.csv"),
    ["bride\\groom"] + N,
    [[g] + cnt[i] for i, g in enumerate(N)],
)
ved = [
    [
        int(
            (b, g) in VEDHA_PAIRS
            or (g, b) in VEDHA_PAIRS
            or (b != g and b in VEDHA_TRIPLE and g in VEDHA_TRIPLE)
        )
        for b in N
    ]
    for g in N
]
wcsv(
    os.path.join(TD, "dk_vedha_27x27.csv"),
    ["bride\\groom"] + N,
    [[g] + ved[i] for i, g in enumerate(N)],
)
raj = [[int(RAJJU5[b] == RAJJU5[g]) for b in N] for g in N]
wcsv(
    os.path.join(TD, "dk_rajju_same_27x27.csv"),
    ["bride\\groom"] + N,
    [[g] + raj[i] for i, g in enumerate(N)],
)
rc = [[count_incl(R.index(g), R.index(b), 12) for b in R] for g in R]
wcsv(
    os.path.join(TD, "dk_rasi_count_bride_to_groom_12x12.csv"),
    ["bride\\groom"] + R,
    [[g] + rc[i] for i, g in enumerate(R)],
)
grids_json["dk_count_bride_to_groom_27x27"] = {"axis": N, "values": cnt}
grids_json["dk_vedha_27x27"] = {"axis": N, "values": ved}
grids_json["dk_rajju_same_27x27"] = {"axis": N, "values": raj}
grids_json["dk_rasi_count_12x12"] = {"axis": R, "values": rc}
json.dump(
    grids_json, open(os.path.join(OUT, "grids.json"), "w"), indent=1, ensure_ascii=False
)

# 3. attribute maps
nak_rows = []
for i, n in enumerate(N):
    nak_rows.append(
        {
            "idx": i + 1,
            "nakshatra": n,
            "gana_MC6_29": GANA[n],
            "yoni_MC6_25": YONI[n],
            "sex_Raman_p82": SEX_RAMAN[n],
            "sex_Kalaprakasika_p77": KP_SEX[n],
            "sex_PM_XXI_30": PM_SEX30[n],
            "sex_PM_XXI_31": PM_SEX31[n],
            "nadi3_MC6_34": NADI3[n],
            "rajju5_KP": RAJJU5[n],
            "nadi4_index_Garga_if_not_Abhijit_pada": nadi4(
                i + 1, 2 if n in ("UttaraAshadha", "Shravana") else 1
            ),
            "nadi5_index_Garga_no_Abhijit": nadi5(i + 1, 1, False),
            "nadi5_index_Garga_with_Abhijit": nadi5(
                i + 1, 2 if n in ("UttaraAshadha", "Shravana") else 1, True
            ),
            "varna_PM_XXI_27": PM_VARNA_STAR[n],
            "pakshi_PM_XXI_37": PM_PAKSHI[n],
            "bhuta_PM_XXI_47": PM_BHUTA[n],
            "gotra_KP_p77": KP_GOTRA[n],
            "gotra_PM_XXI_35": "|".join(
                k for k, v in PM_GOTRA.items() if any(x.startswith(n) for x in v)
            )
            or "UNMAPPED",
            "rina_varga_PM_XXI_60": "|".join(k for k, v in PM60_VARGA.items() if n in v)
            or "UNMAPPED",
            "kp_same_star": "excellent"
            if n in KP_SAME_STAR_EXCELLENT
            else "neutral"
            if n in KP_SAME_STAR_NEUTRAL
            else "avoid"
            if n in KP_SAME_STAR_AVOID
            else "UNLISTED",
            "jyotirnibandha_same_star_ok": n in JYOTIRNIBANDHA_SAME_STAR_OK,
            "pm_same_star_forbidden": n in PM_SAME_STAR_FORBIDDEN,
            "padas_by_rashi": "|".join(
                f"p{p}:{R[rashi_of(i + 1, p) - 1]}" for p in range(1, 5)
            ),
        }
    )
pada_rows = [
    {
        "global_pada": gpada(n, p),
        "nakshatra": N[n - 1],
        "pada": p,
        "rashi": R[rashi_of(n, p) - 1],
        "navamsha_sign": R[navamsha_of(n, p) - 1],
        "navamsha_lord": LORD[navamsha_of(n, p) - 1],
        "padas_of_star_in_this_rashi": padas_in_rashi(n, p),
        "abhijit": is_abhijit(n, p),
        "pada_nadi_Raman_p92": pada_nadi(n, p),
        "nadi4_Garga": nadi4(n, p),
        "nadi5_no_abhijit": nadi5(n, p, False),
        "nadi5_with_abhijit": nadi5(n, p, True),
    }
    for n in range(1, 28)
    for p in range(1, 5)
]
ras_rows = [
    {
        "rashi": r,
        "lord": LORD[i],
        "odd_even": "odd" if i % 2 == 0 else "even",
        "varna_MC6_22": VARNA_MC[r],
        "varna_Raman_KP": VARNA_RAMAN[r],
        "vashya_class_MC": VASHYA_CLASS_MC[r],
        "vasya_Raman_p88": "|".join(VASYA_RAMAN[r]),
        "vasya_KP_p75": "|".join(KP_VASYA[r]),
        "vasya_PM_XXI_17": "|".join(PM_VASYA[r]),
        "rasi_yoni_PM_XXI_12": "|".join(PM_RASI_YONI[r]),
        "lord_varna_Maniprabha_p175": PLANET_VARNA_MP[LORD[i]],
    }
    for i, r in enumerate(R)
]
for nm, rows in [
    ("nakshatra_attributes", nak_rows),
    ("pada_attributes_108", pada_rows),
    ("rashi_attributes", ras_rows),
]:
    wcsv(
        os.path.join(TD, nm + ".csv"),
        list(rows[0].keys()),
        [list(x.values()) for x in rows],
    )
lists = {
    k: v
    for k, v in {
        "friendships_MC_6_27": FR_MC,
        "friendships_Kalaprakasika_p74": FR_KP,
        "friends_PM_XXI_19": FR_PM19,
        "KP_yoni_hostile": KP_YONI_HOSTILE,
        "Raman_yoni_hostile": RAMAN_YONI_HOSTILE,
        "MC_mahavaira": MC_MAHAVAIRA,
        "vedha_pairs": VEDHA_PAIRS,
        "vedha_triple": VEDHA_TRIPLE,
        "mahendra_counts": MAHENDRA_COUNTS,
        "KP_dina_good_taras": KP_DINA_GOOD_TARAS,
        "KP_dina_bad_taras": KP_DINA_BAD_TARAS,
        "KP_paryaya2_bad_pada_by_tara": KP_PARYAYA2_BAD_PADAS,
        "KP_bad_star_pairs": KP_BAD_PAIRS,
        "KP_good_star_pairs": KP_GOOD_PAIRS,
        "KP_other_pair_notes": KP_OTHER_PAIR_NOTES,
        "KP_ordered_pair_effects_groom_bride": KP_ORDERED_PAIR_EFFECTS,
        "KP_same_star_excellent": KP_SAME_STAR_EXCELLENT,
        "KP_same_star_neutral": KP_SAME_STAR_NEUTRAL,
        "KP_same_star_avoid": KP_SAME_STAR_AVOID,
        "KP_same_sign_order_exempt_pairs": KP_SAME_SIGN_ORDER_EXEMPT_PAIRS,
        "KP_groom_next_allowed_bride_stars": KP_GROOM_NEXT_ALLOWED_BRIDE_STARS,
        "KP_rasi_6th_good_pairs_bride_groom": KP_RASI_6_GOOD_PAIRS,
        "Jyotirnibandha_same_star_ok": JYOTIRNIBANDHA_SAME_STAR_OK,
        "PM_same_star_forbidden": PM_SAME_STAR_FORBIDDEN,
        "bhakoot_inimical_1_7": BHAKOOT_INIMICAL_1_7,
        "bhakoot_inimical_4_10": BHAKOOT_INIMICAL_4_10,
        "mitra_shadashtaka_Jaganmohana": MITRA_SHADASHTAKA,
        "PM_gotra_XXI_35": PM_GOTRA,
        "PM_rina_varga_XXI_60": PM60_VARGA,
        "kaksha_lords_PM_XXI_53": KAKSHA_LORDS,
        "kuja_houses": KUJA_HOUSES,
        "kuja_sign_exempt_Raman_p99": KUJA_SIGN_EXEMPT,
        "kuja_absolute_exempt_signs": KUJA_ABSOLUTE_EXEMPT_SIGNS,
        "kuja_reference_strength_Raman_p99": KUJA_REFERENCE_STRENGTH,
        "planet_varna_Maniprabha_p175": PLANET_VARNA_MP,
        "pada_nadi_sequence_Raman_p92": PADA_NADI_SEQ,
        "stars28_for_4nadi_from_Krittika": STARS28_FROM_KRITTIKA,
        "varga_koota_MC_6_37": {
            "vargas": [
                "a(vowels):Garuda",
                "ka:Marjara",
                "cha:Simha",
                "Ta:Shvana",
                "ta:Sarpa",
                "pa:Mushaka",
                "ya:Mriga",
                "sha:Mesha",
            ],
            "enemy": "5th from own",
        },
    }.items()
}
json.dump(
    {"nakshatras": nak_rows, "padas": pada_rows, "rashis": ras_rows, "lists": lists},
    open(os.path.join(OUT, "attributes.json"), "w"),
    indent=1,
    ensure_ascii=False,
)
json.dump(DEFAULT_CONFIG, open(os.path.join(OUT, "default_config.json"), "w"), indent=1)
json.dump(
    report,
    open(os.path.join(OUT, "validation_report.json"), "w"),
    indent=1,
    ensure_ascii=False,
)
print("checks passed:", len(report["checks"]))
print(gmdiff)
print(asym)
