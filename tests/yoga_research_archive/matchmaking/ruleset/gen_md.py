import json
import os
import sys

sys.path.insert(0, ".")
from conflicts_data import CONFLICTS, GAPS, YONI_SCAN
from engine_reference import (
    CANCELLATION_TIERS,
    N,
)
from meta import CONFIG, RULES

G = json.load(open("grids.json"))
A = json.load(open("attributes.json"))
T = json.load(open("tests.json"))
VR = json.load(open("validation_report.json"))
L = []


def w(s=""):
    L.append(s)


def table(header, rows):
    w("| " + " | ".join(map(str, header)) + " |")
    w("|" + "---|" * len(header))
    for r in rows:
        w("| " + " | ".join("" if x is None else str(x) for x in r) + " |")
    w()


def fmt(x):
    return int(x) if isinstance(x, float) and x.is_integer() else x


def grid_md(key, title):
    g = G[key]
    ax = g["axis"]
    w(f"**{title}** (rows = {g.get('rows', 'girl')}, cols = {g.get('cols', 'boy')})")
    w()
    table(
        [""] + ax,
        [[ax[i]] + [fmt(v) for v in row] for i, row in enumerate(g["values"])],
    )


w("# Vedic Matchmaking Rule Set (lossless) - Jayesh's MIT astrology engine")
w()
w(
    "Built 2026-10-20 from /workspace/research/matchmaking/ only (README_index.txt, tables/, the five excerpt files, sources/piyushadhara_jainqq/, scan PNGs). No outside source was used. Machine-readable twin: `ruleset/` (see section 0.5). Reference implementation: `ruleset/engine_reference.py`; every expected value in section 6 was computed by it and checked against the hand trace."
)
w()
w("## 0. Subject, mode, shape, assumptions")
w()
w(
    "- **Subject**: compatibility of a boy (vara) and a girl (kanya) from Moon nakshatra + pada (plus optional Kuja inputs, mutual-love flag, navamsha-lord strength flags, name nakshatra)."
)
w(
    "- **Mode**: four independent systems evaluated in a fixed order, each returning its own RESULT: (A) Ashtakoota 36-point (Muhurta Chintamani 6.21-6.37 with Piyushadhara and Maniprabha), (B) Dashakoota / 10 poruthams (Kalaprakasika ch. XIII, with Raman antidotes optional), (C) Kuja dosha (Piyushadhara p242, Raman Muhurtha p98-100), (D) Prasna Marga XXI anukulya report. Owner decision D-4: `evaluate()` runs every system twice, WITH_CANCELLATIONS and WITHOUT_CANCELLATIONS, and returns `report_both_modes` with both results per system, `verdict_differs`, and `cancellations_fired` (id, tier, source). The end user chooses; schools and modes are never merged into one verdict (R-EN-01). `evaluate_single()` runs one explicit config for variant studies."
)
w(
    '- **Shape**: RESULT(status="...", valid=true|false, computed_value=..., reason="..."). `valid=false` means input/config could not be evaluated; `valid=true` means the rule ran (pass or reject).'
)
w(
    "- **Evidence tiers**: T0 directly attested primary source (VQ, or TRANSCRIBED from a scan and re-verified); T1 necessary inference (numeric operationalization, e.g. endpoints, formulae); T2 secondary commentary/practice (commentator, quoted later authority, secondary web report); T3 engineering convention; T4 unresolved/contested."
)
w(
    "- **Assumptions**: (a1) Moon nakshatra/pada are correct and sidereal (ayanamsha choice is outside the sources). (a2) 27-star scheme everywhere except where a rule names Abhijit (4-nadi, KP gotra, PM gotra). (a3) Rows = girl, columns = boy in every grid, as in the source CSVs and the Maniprabha printed tables (kanya rows, vara columns). (a4) A cancellation removes the dosha, not the lost points (CANCELLATION_RESTORES_POINTS=false). (a5) Inputs that sources require but do not define computably (navamsha-lord strength, mutual love, name nakshatra) are boolean / direct inputs; absent = false."
)
w()
w("### 0.5 Files")
w()
table(
    ["file", "content"],
    [
        ["RULESET.md", "this document"],
        [
            "ruleset/rules.json, rules.csv",
            f"all {len(RULES)} rules: id, section, evaluation order, rule, tier, citation, source label",
        ],
        [
            "ruleset/config_options.json, .csv; default_config.json",
            "every named configuration option, allowed values, default, tier, basis",
        ],
        [
            "ruleset/grids.json",
            "all grids as arrays (27x27 tara/yoni/gana/nadi, yoni SCAN_REREAD 27x27, 12x12 varna MC/Raman, vashya, graha-maitri DM and Maniprabha, bhakoot, 14x14 yoni x2, 7x7 graha-maitri x2, gana/vashya small tables, Dashakoota derived 27x27 and 12x12)",
        ],
        [
            "ruleset/tables/*.csv",
            "the same grids as CSV + nakshatra_attributes.csv (27), pada_attributes_108.csv (108), rashi_attributes.csv (12)",
        ],
        [
            "ruleset/attributes.json",
            "nakshatra, pada and rashi attributes + every list (friendships x3, hostile yonis x3, vedha, KP star-pair lists, same-star lists, bhakoot pair lists, PM gotra, Kuja tables, ...)",
        ],
        [
            "ruleset/conflicts.json, yoni_scan_check.json",
            "owner conflicts, scan findings, source gaps",
        ],
        [
            "ruleset/tests.json",
            "all test inputs, config overrides and full computed results",
        ],
        [
            "ruleset/validation_report.json",
            f"{len(VR['checks'])} automated checks (all pass): JSON parses, grid shapes 27x27/12x12/14x14/7x7, every source grid regenerated cell by cell from the cited rules and attributes, nadi zigzag = MC 6.34, etc.",
        ],
        [
            "ruleset/engine_reference.py, build.py, tests.py, gen_md.py, meta.py, conflicts_data.py, pseudocode.txt",
            "reproducible build",
        ],
    ],
)
w("## 1. Numbered priorities (evaluation order) with justification")
w()
table(
    ["#", "step", "justification"],
    [
        [
            1,
            "Input validation (VALIDATE_PERSON); name-nakshatra substitution for both if a birth star is unknown",
            "nothing else is computable on bad input; Vasishtha forbids mixing janma and nama stars (R-IN-03)",
        ],
        [
            2,
            "Same star + same pada -> reject (Ashtakoota)",
            "Narada/Vasishtha call it fatal; MC 6.36 allows a shared star only with pada-bheda; it pre-empts all scoring",
        ],
        [
            3,
            "Optional shared-star list (Jyotirnibandha / PM XXI.15)",
            "a categorical prohibition, checked before points",
        ],
        [
            4,
            "Config support checks (Vashya scheme, unresolved Yoni cell)",
            "refuse to fabricate missing tables",
        ],
        [
            5,
            "Compute eight koota points in MC order Varna, Vashya, Tara, Yoni, Graha-maitri, Gana, Bhakoot, Nadi",
            "MC 6.21 order; independent of each other",
        ],
        [
            6,
            "Named overrides in order: nadi (MC 6.36, rajakoota) -> bhakoot (needs nadi clean) -> gana (6a MC 6.36, 6b Garga, 6c MC 6.33, 6d Atri) -> yoni -> graha-maitri (Vasishtha, MC 6.33) -> tara",
            "nadi first because bhakoot parihara requires nadi-shuddhi (MC 6.32); gana parihara MC 6.36 is the most specific; the rest are independent",
        ],
        [
            7,
            "Nadi veto",
            "Narada: ekanadi forbidden even with all gunas; Maniprabha: ekanadi destroys the other seven kootas",
        ],
        [
            8,
            "Bhakoot-or-graha-maitri gate",
            "Maniprabha tatparya on MC 6.33: one of the two must hold",
        ],
        [
            9,
            "Total -> band (Maniprabha p174) or >18 rule",
            "only after vetoes; bands depend on bhakoot quality",
        ],
        [
            10,
            "Low-score parihara override (optional)",
            "Maniprabha mantavya; weakest, last",
        ],
        [
            11,
            "Dashakoota ten checks -> KP exception -> Raman antidotes -> count >= 5",
            "KP p76 order: checks, then the exception paragraph, then the five-of-ten rule",
        ],
        [
            12,
            "Kuja: per-person (house scheme, references, sign exceptions, conjunction) then pair (mutual cancel)",
            "Raman p98-100 order: definition, exceptions, then 'both charts' cancellation",
        ],
        [
            13,
            "Prasna Marga report (chitta override first)",
            "PM XXI.54: mutual love overrides every other item, so it is tested first",
        ],
        [
            14,
            "Top-level report_both_modes (D-4)",
            "both modes per system + cancellations_fired with tiers; never merged",
        ],
    ],
)
w("## 2. Evidence table")
w()
table(
    ["rule id", "rule", "tier", "basis (citation; label)"],
    [[r[0], r[3], r[4], r[5] + "; " + r[6]] for r in RULES],
)
w("### 2.1 Configuration options (regional variants as named options)")
w()
table(["option", "values", "default", "tier", "basis"], CONFIG)
w("## 3. Full pseudocode")
w()
w("```")
L.extend(open("pseudocode.txt").read().rstrip().split("\n"))
w("```")
w()
w("## 3.1 Tables used by the pseudocode (full, unrounded)")
w()
w("### Nakshatra attributes (27)")
w()
nk = A["nakshatras"]
table(list(nk[0].keys()), [list(x.values()) for x in nk])
w(
    "Notes: gana/yoni/nadi3 MC 6.25-6.34 (VQ); rajju5 Kalaprakasika p75 (VQ); sex_Raman from Raman Muhurtha p82-83 (TRANSCRIBED from OCR; male-first table); KP/PM sex lists VQ. nadi4/nadi5 indices are Garga's zigzag (T1). Abhijit for 4-nadi: UttaraAshadha pada 4 and Shravana pada 1 take Abhijit's index (see pada table). gotra_PM: UNMAPPED = absent from XXI.35 (gap). Varna by star per PM XXI.27."
)
w()
w("### Pada attributes (108)")
w()
pd = A["padas"]
table(list(pd[0].keys()), [list(x.values()) for x in pd])
w("### Rashi attributes (12)")
w()
rs = A["rashis"]
table(list(rs[0].keys()), [list(x.values()) for x in rs])
w("### Ashtakoota grids")
w()
for k, t in [
    ("tara", "Tara 27x27 (MC 6.24, DM points)"),
    ("yoni", "Yoni 27x27 AS_TRANSCRIBED"),
    ("gana", "Gana 27x27"),
    ("nadi", "Nadi 27x27 (3-nadi)"),
    ("varna_MC", "Varna 12x12 MC 6.22"),
    ("varna_Raman", "Varna 12x12 Raman/KP"),
    ("vashya_MCclasses", "Vashya 12x12 MC classes + Maniprabha 4x4"),
    ("grahamaitri", "Graha-maitri 12x12 DAIVAJNA_MANOHARA (DEFAULT, owner D-2)"),
    ("grahamaitri_MANIPRABHA_TABLE", "Graha-maitri 12x12 MANIPRABHA_TABLE (option)"),
    ("grahamaitri_MANIPRABHA_GLOSS", "Graha-maitri 12x12 MANIPRABHA_GLOSS (option)"),
    (
        "yoni27_OWNER_USE_HIGHER",
        "Yoni 27x27 DEFAULT (owner D-3, SCAN_REREAD + USE_HIGHER)",
    ),
    ("yoni27_USE_LOWER", "Yoni 27x27 USE_LOWER (option)"),
    ("bhakoot", "Bhakoot 12x12 MC 6.31"),
]:
    grid_md(k, t)
w(
    "**Yoni 27x27 SCAN_REREAD** differs from AS_TRANSCRIBED only where girl's yoni = Ashva (Ashvini, Shatabhisha) and boy's yoni = Simha (Dhanishtha, PurvaBhadrapada): 1 instead of 2. Full grid: `tables/ak_yoni_SCAN_REREAD_27x27.csv` and grids.json key `yoni_SCAN_REREAD`."
)
w()
grid_md(
    "yoni14_TRANSCRIBED",
    "Yoni 14x14 AS_TRANSCRIBED (Maniprabha p179 scans yoni_L/R.png)",
)
grid_md(
    "yoni14_SCAN_REREAD",
    "Yoni 14x14 SCAN_REREAD (= YONI_FORCE_SYMMETRY=OFF printed values)",
)
grid_md(
    "yoni14_OWNER_USE_HIGHER",
    "Yoni 14x14 DEFAULT owner D-3 (USE_HIGHER; Mahisha/Gaja 2)",
)
grid_md("yoni14_USE_LOWER", "Yoni 14x14 USE_LOWER (option)")
grid_md(
    "grahamaitri7_DAIVAJNA_MANOHARA",
    "Graha-maitri 7x7 Daivajnamanohara rule (5/4/3/1/0.5/0) over MC 6.27-28",
)
grid_md(
    "grahamaitri7_MANIPRABHA_TABLE",
    "Graha-maitri 7x7 Maniprabha printed table (scan maitri.png) - option",
)
grid_md(
    "grahamaitri7_MANIPRABHA_GLOSS",
    "Graha-maitri 7x7 Maniprabha gloss as visible (F+E 2, N+E 0) - option",
)
w(
    "**Gana points (kanya, vara)**: "
    + ", ".join(
        f"{k}={v}" for k, v in G["small_tables"]["gana_points_kanya_vara"].items()
    )
)
w()
w(
    "**Vashya points (kanya class, vara class)**: "
    + ", ".join(
        f"{k}={v}" for k, v in G["small_tables"]["vashya_points_kanya_vara"].items()
    )
)
w()
w("### Dashakoota derived grids")
w()
grid_md(
    "dk_count_bride_to_groom_27x27",
    "Count bride -> groom inclusive (drives Dina, Mahendra, Stree-deergha)",
)
grid_md("dk_vedha_27x27", "Vedha (1 = vedha pair)")
grid_md("dk_rajju_same_27x27", "Rajju same group (1 = same = fail)")
grid_md("dk_rasi_count_12x12", "Rasi count bride -> groom")
w("### Lists (verbatim membership)")
w()
for k, v in A["lists"].items():
    w(f"- **{k}**: `{json.dumps(v, ensure_ascii=False)}`")
w()
w("## 4. Decision table (every terminal path)")
w()
table(
    ["#", "system", "condition (in order)", "status", "valid", "reason / citation"],
    [
        [
            1,
            "top",
            "boy nakshatra or pada absent",
            "boy_missing_star",
            "false",
            "validation",
        ],
        [
            2,
            "top",
            "boy nakshatra not integer in [1,27]",
            "boy_bad_nakshatra",
            "false",
            "validation",
        ],
        [
            3,
            "top",
            "boy pada not integer in [1,4]",
            "boy_bad_pada",
            "false",
            "validation",
        ],
        [
            4,
            "top",
            "boy supplied rashi != derived",
            "boy_rashi_inconsistent",
            "false",
            "validation",
        ],
        [
            "5-8",
            "top",
            "same four checks for girl",
            "girl_missing_star / girl_bad_nakshatra / girl_bad_pada / girl_rashi_inconsistent",
            "false",
            "validation",
        ],
        [
            9,
            "AK",
            "same star, same pada",
            "ak_reject_same_star_same_pada",
            "true",
            "Narada/Vasishtha p277",
        ],
        [
            10,
            "AK",
            "same star, SAME_STAR_LIST=JYOTIRNIBANDHA, star not listed",
            "ak_reject_same_star_not_in_list",
            "true",
            "p278",
        ],
        [
            11,
            "AK",
            "same star, SAME_STAR_LIST=PRASNA_MARGA_XXI_15, star listed",
            "ak_reject_same_star_pm_forbidden",
            "true",
            "PM XXI.15",
        ],
        [
            12,
            "AK",
            "VASHYA_SCHEME != MC_MANIPRABHA_4X4",
            "ak_config_unsupported_vashya",
            "false",
            "no source table",
        ],
        [
            13,
            "AK",
            "YONI_CELL_POLICY=OWNER_DECISION_REQUIRED and pair hits asymmetric cell",
            "ak_yoni_cell_unresolved",
            "false",
            "C-02",
        ],
        [
            14,
            "AK",
            "nadi dosha remains after overrides, NADI_DOSHA_IS_VETO",
            "ak_reject_nadi_dosha",
            "true",
            "MC 6.34, Narada p275",
        ],
        [
            15,
            "AK",
            "bad bhakoot not cancelled AND graha-maitri dosha not cancelled, gate on",
            "ak_reject_bhakoot_and_grahamaitri_both_bad",
            "true",
            "Maniprabha on MC 6.33",
        ],
        [
            16,
            "AK",
            "THRESHOLD=MORE_THAN_HALF_18, total > 18",
            "ak_pass_more_than_half",
            "true",
            "Maniprabha p174",
        ],
        [
            17,
            "AK",
            "THRESHOLD=MORE_THAN_HALF_18, total <= 18",
            "ak_censured_not_more_than_half",
            "true",
            "Maniprabha p174",
        ],
        [
            18,
            "AK",
            "good bhakoot, total in [0,16)",
            "ak_censured_good_bhakoot",
            "true",
            "p174",
        ],
        [19, "AK", "good bhakoot, [16,20)", "ak_madhyama_good_bhakoot", "true", "p174"],
        [20, "AK", "good bhakoot, [20,30)", "ak_uttama_good_bhakoot", "true", "p174"],
        [
            21,
            "AK",
            "good bhakoot, [30,36]",
            "ak_uttamottama_good_bhakoot",
            "true",
            "p174",
        ],
        [
            22,
            "AK",
            "bad bhakoot (raw), [0,20]",
            "ak_censured_bad_bhakoot",
            "true",
            "p174",
        ],
        [23, "AK", "bad bhakoot, (20,25)", "ak_madhyama_bad_bhakoot", "true", "p174"],
        [24, "AK", "bad bhakoot, [25,30)", "ak_uttama_bad_bhakoot", "true", "p174"],
        [
            25,
            "AK",
            "bad bhakoot, [30,36]",
            "ak_uttamottama_bad_bhakoot",
            "true",
            "p174",
        ],
        [
            26,
            "AK",
            "band censured, LOW_SCORE_PARIHARA_OVERRIDE, overrides fired, no dosha left",
            "ak_censured_overridden_by_parihara",
            "true",
            "Maniprabha p190",
        ],
        [
            27,
            "DK",
            "DK_RAJJU_DINA_MANDATORY and (rajju or dina fails)",
            "dk_reject_rajju_or_dina_missing",
            "true",
            "KP p76 (T2)",
        ],
        [28, "DK", "agreements >= 5", "dk_pass_min_agreements", "true", "KP p76"],
        [29, "DK", "agreements < 5", "dk_refer_to_omen", "true", "KP p76"],
        [
            30,
            "KJ",
            "kuja input absent for a person",
            "kuja_input_missing -> pair kuja_not_evaluated",
            "false",
            "-",
        ],
        [
            31,
            "KJ",
            "mars_sign invalid",
            "kuja_bad_mars_sign -> kuja_not_evaluated",
            "false",
            "-",
        ],
        [
            32,
            "KJ",
            "house not integer in [1,12]",
            "kuja_bad_house -> kuja_not_evaluated",
            "false",
            "-",
        ],
        [
            33,
            "KJ",
            "no reference gives a dosha house after sign exceptions",
            "kuja_none",
            "true",
            "Raman p99-100",
        ],
        [
            34,
            "KJ",
            "dosha but Mars conj Jupiter/Moon",
            "kuja_cancelled_conjunction",
            "true",
            "Raman p100",
        ],
        [
            35,
            "KJ",
            "dosha but benefic aspect (option)",
            "kuja_cancelled_benefic_aspect",
            "true",
            "BPHS secondary",
        ],
        [
            36,
            "KJ",
            "dosha stands",
            "kuja_present (strength 1 Lagna / 2 Moon / 3 Venus)",
            "true",
            "Raman p98-99",
        ],
        [
            37,
            "KJ",
            "both kuja_present, mutual cancel on",
            "kuja_cancelled_mutual",
            "true",
            "Raman p99",
        ],
        [
            38,
            "KJ",
            "exactly one kuja_present (or both with mutual cancel off)",
            "kuja_one_sided",
            "true",
            "-",
        ],
        [39, "KJ", "neither present", "kuja_clear", "true", "-"],
        [
            40,
            "PM",
            "both mutual_love, override on",
            "pm_accept_chitta_override",
            "true",
            "PM XXI.54",
        ],
        [41, "PM", "core four items good", "pm_core_agree", "true", "PM XXI.69"],
        [42, "PM", "otherwise", "pm_core_incomplete", "true", "PM XXI.69"],
        [
            43,
            "top",
            "all inputs valid",
            "report_both_modes (WITH and WITHOUT bundles, cancellations_fired)",
            "true",
            "R-EN-01, R-OW-04",
        ],
    ],
)
w("## 5. Mapping of the 15 requirements to code")
w()
table(
    ["#", "requirement", "where"],
    [
        [
            1,
            "every input, step, table, threshold, exception in evaluation order",
            "sections 1, 3, 3.1; rules.json `order`",
        ],
        [2, "each rule tied to citation with tier", "section 2; rules.json/csv"],
        [
            3,
            "regional variants as named config, never merged",
            "section 2.1; config_options.json; R-EN-01 report_only",
        ],
        [
            4,
            "Nadi 3/4/5",
            "NADI_REGION, NADI_COMBINATION, NADI5_INCLUDE_ABHIJIT, NADI4_INDEX/NADI5_INDEX, pada table nadi4/nadi5 columns; tests T14, T14b",
        ],
        [
            5,
            "Kuja 1-12-4-7-8 vs 2-12-4-7-8 from Lagna/Moon/Venus",
            "KUJA_HOUSE_SCHEME, KUJA_REFERENCES, KUJA_PERSON; tests T15-T19",
        ],
        [
            6,
            "Stree Deergha 13/7/15",
            "DK_STREE_DEERGHA, PM_STREE_DEERGHA; tests T22, T22b",
        ],
        [
            7,
            "Vashya MC vs modern split",
            "VASHYA_SCHEME (modern returns ak_config_unsupported_vashya, unsourced)",
        ],
        [
            8,
            "Graha Maitri 1/0.5 vs 2/1 conflict",
            "GRAHA_MAITRI_SCHEME; C-01; tests T12, T12b",
        ],
        [
            9,
            "4 asymmetric Yoni cells",
            "YONI_CELL_POLICY; C-02; yoni_scan_check.json; test T11",
        ],
        [10, "universal pseudocode, RESULT shape", "section 3"],
        [
            11,
            "named booleans, named thresholds, explicit endpoints",
            "AK_BOOLEANS, constants block, AK_BAND comments",
        ],
        [
            12,
            "separate selection/evaluation/comparison, fallback on every branch, early RETURN",
            "DERIVE (selection), EVAL_* (evaluation), AK_BAND / count>=5 (comparison); every IF chain ends in ELSE",
        ],
        [
            13,
            "boolean flags for optional rules; named overrides",
            "config booleans; AK_OVERRIDES O-1..O-7, KP_EXCEPTION_*, RAMAN_*",
        ],
        [14, "unique status + reason per terminal path", "section 4"],
        [
            15,
            "edge-case tests incl. same nakshatra/rashi, pada boundaries, cancellation chains, malformed input",
            "section 6; tests.json",
        ],
    ],
)
w("## 6. Test run with hand traces (both modes per case, D-4)")
w()
w(
    "Notation: boy/girl = nakshatra#pada. Counts are inclusive. Points listed Varna, Vashya, Tara, Yoni, Graha-maitri, Gana, Bhakoot, Nadi."
)
w()


def star(p):
    return (
        f"{N[p['nakshatra'] - 1]}#{p['pada']}"
        if isinstance(p.get("nakshatra"), int) and 1 <= p["nakshatra"] <= 27
        else str(p)
    )


def render(r, label):
    a = r.get("ashtakoota")
    if a:
        v = a["computed_value"]
        if isinstance(v, dict):
            k = v["kootas"]
            if label == "WITH":
                w(
                    f"- derive: boy rashi {v['boy_rashi']} (lord {v['boy_lord']}, navamsha lord {v['boy_nav_lord']}); girl rashi {v['girl_rashi']} (lord {v['girl_lord']}, navamsha lord {v['girl_nav_lord']}); bhakoot pair {v['bhakoot_pair']}"
                )
            w(
                f"- [{label}] AK points: {k['varna']}, {k['vashya']}, {k['tara']}, {fmt(k['yoni'])}, {fmt(k['grahamaitri'])}, {k['gana']}, {k['bhakoot']}, {k['nadi']} = raw {fmt(v['raw_total'])} (restored {fmt(v['restored_total'])}); overrides {v['overrides'] or 'none'}; flags {v['flags'] or 'none'}; doshas remaining {v['doshas_remaining'] or 'none'}"
            )
        w(f"- [{label}] Ashtakoota -> `{a['status']}` ({a['reason']})")
    d = r.get("dashakoota")
    if d:
        v = d["computed_value"]
        w(
            f"- [{label}] Dashakoota: count bride->groom {v['count_bride_to_groom']} (tara {v['tara']}, paryaya {v['paryaya']}), rasi count {v['rasi_count']}; checks {json.dumps(v['checks'])}; overrides {v['overrides'] or 'none'} -> {v['agreements']}/10 -> `{d['status']}`"
        )
    kj = r.get("kuja")
    if kj:
        kb, kg = kj.get("boy") or {}, kj.get("girl") or {}
        w(
            f"- [{label}] Kuja: boy `{kb.get('status')}`, girl `{kg.get('status')}` -> pair `{kj['status']}`"
        )
    p = r.get("prasna_marga")
    if p:
        extra = (
            f" core agreeing {p['computed_value']['core_items_agreeing']}/4; gana item `{p['computed_value']['items']['gana']}`"
            if isinstance(p["computed_value"], dict)
            else ""
        )
        w(f"- [{label}] Prasna Marga -> `{p['status']}`{extra}")


for t in T:
    r = t["result"]
    w(f"### {t['id']}")
    w(
        f"- boy {star(t['boy'])}, girl {star(t['girl'])}; config overrides: `{json.dumps(t['config_overrides'])}`"
    )
    if "kuja" in t["boy"] or "kuja" in t["girl"]:
        w(
            f"- kuja inputs: boy `{json.dumps(t['boy'].get('kuja'))}`, girl `{json.dumps(t['girl'].get('kuja'))}`"
        )
    if "systems" not in r:
        w(
            f"- trace: VALIDATE -> `{r['overall']['status']}` ({r['overall']['reason']}); early RETURN, valid=false (same in both modes)."
        )
        w()
        continue
    table(
        ["system", "WITH_CANCELLATIONS", "WITHOUT_CANCELLATIONS", "differs"],
        [
            [
                s,
                f"`{x['with_cancellations']['status']}`",
                f"`{x['without_cancellations']['status']}`",
                "yes" if x["verdict_differs"] else "no",
            ]
            for s, x in r["systems"].items()
        ],
    )
    render({s: x["with_cancellations"] for s, x in r["systems"].items()}, "WITH")
    render({s: x["without_cancellations"] for s, x in r["systems"].items()}, "WITHOUT")
    w(
        "- cancellations fired (WITH): "
        + (
            ", ".join(
                f"{f['system']}:{f['id']}{(' (' + f['chart'] + ')') if 'chart' in f else ''} [{f['tier']}]"
                for f in r["cancellations_fired"]
            )
            or "none"
        )
    )
    if "single_config_variant" in t:
        w(
            f"- single-config variant (`evaluate_single` with the pinned option): `{json.dumps(t['single_config_variant']['overall']['computed_value'])}`"
        )
    w()
w(
    "### Hand-trace commentary on the edge cases (WITH_CANCELLATIONS mode = owner defaults D-1..D-3; WITHOUT mode shown in each table above)"
)
w()
w(
    "Under D-4 every case reports both modes. In WITHOUT mode all nadi doshas stand (MC 6.36 off), so T02-T06 and T14 become `ak_reject_nadi_dosha`; T11e/T12* become `ak_reject_bhakoot_and_grahamaitri_both_bad` (no Vasishtha navamsha parihara); Kuja T16-T18b become `kuja_present_both`; T23 loses the chitta override. Cases that pin a cancellation option (T03b, T06b, T08c/d) also carry a single-config run so the variant stays visible."
)
w()
for line in [
    "**T01 same star same pada** (Rohini#2 both): same_pada -> priority 2 -> reject before scoring. Dashakoota passes (KP: Rohini an 'excellent' common star); schools reported side by side.",
    "**T02** Bharani#1/#2 (Mesha): nadi Madhya=Madhya, cancelled by MC 6.36 (O-1). 28 -> uttama_good_bhakoot; restored_total 36 reported alongside (D-4).",
    "**T03 chain (owner D-1)** Krittika#1 Mesha / Krittika#2 Vrishabha: nadi cancelled (MC 6.36) and, per D-1, counts as clean -> tara clean (3) cancels the 2/12 bhakoot (MC 6.32). No dosha remains; raw 19 is in the bad-bhakoot censured band [0,20] (band keyed to raw bhakoot), so the LOW_SCORE_PARIHARA_OVERRIDE (now ON) fires -> ak_censured_overridden_by_parihara. **T03b** = previous default (cancelled nadi NOT clean): bhakoot dosha stays -> censured_bad_bhakoot.",
    "**T04** Krittika#3/Rohini#2 (Vrishabha, both Antya; Rakshasa/Manushya): nadi and gana cancelled by MC 6.36 -> 20 -> uttama_good_bhakoot (closed lower bound).",
    "**T05 pada boundary** Punarvasu#3 Mithuna / #4 Karka: nadi cancelled (MC 6.36) now counts as clean, so the 2/12 bhakoot is cancelled (tara clean + Karka vashya to human Mithuna). Graha-maitri Me/Mo = 1 stays a dosha (navamsha lords Me/Mo not mutual friends), but the gate needs BOTH bad -> passes the gate. 14.5 <= 20 -> censured_bad_bhakoot; the low-score override does not fire because a dosha (graha-maitri) remains. Previously: ak_reject_bhakoot_and_grahamaitri_both_bad.",
    "**T06** Ashvini/Ardra (both Adi), Mesha/Mithuna = 3/11 rajakoota -> RAJAKOOTA_CANCELS_NADI (now ON, D-1) removes the nadi dosha -> 18 -> madhyama_good_bhakoot. **T06b** with the rajakoota option off reproduces the Narada veto (ak_reject_nadi_dosha). Under D-4 this is exactly the WITH vs WITHOUT contrast (C-03 resolved: both reported).",
    "**T07** Ashvini/Anuradha 6/8, same lord Mars -> bhakoot cancelled -> 22.5 -> madhyama_bad_bhakoot.",
    "**T08c/T08d**: nadi veto off and low-score override off: 15 with good bhakoot -> censured; >18 rule agrees.",
    "**T09/T10/T10b**: malformed input -> early RETURN, valid=false.",
    "**T11** (YONI_FORCE_SYMMETRY=OFF, OWNER_DECISION_REQUIRED): engine refuses the asymmetric Ashva/Mesha cell. **T11b** default USE_HIGHER: Krittika (Mesha) boy / Ashvini (Ashva) girl yoni = 3. **T11c** USE_LOWER = 2. **T11d** printed (OFF) = 3 (girl row Ashva, col Mesha) with flag. **T11e** Bharani (Gaja) boy / Hasta (Mahisha) girl = 2 by owner override (printed girl-row Mahisha/col Gaja was 1).",
    "**T12/T12b/T12c** Krittika#2/Mula#2, lords Ve/Ju (neutral+enemy): DM default 0.5 -> 20 -> censured_bad_bhakoot; Maniprabha table 1 -> 20.5 -> madhyama; gloss 0 -> 19.5 -> censured.",
    "**T13** Godavari option: side nadi not blamed -> 8 points. **T14** Jyeshtha#1/Krittika#2 under AHALYA_4: 4-nadi index 1 both -> nadi dosha, but Vrischika/Vrishabha is 1/7 rajakoota -> cancelled (D-1) -> 21.5 uttama. **T14b** 3-nadi baseline 29.5.",
    "**T15-T19 Kuja**: T15 one-sided after the 7th-in-Karka exemption; T16 mutual cancel; T17/T17b house-1 scheme difference; T18 Jupiter conjunction; **T18b** benefic aspect cancellation (now ON, T2 secondary) -> clear; T19 missing input.",
    "**T21** Dashakoota 8/10 for the T06 pair. **T22/T22b** Stree-deergha 13 vs 7 moves 4/10 (omen) to 5/10 (pass). Raman antidotes (now ON) did not change any Dashakoota status in the exhaustive run.",
]:
    w("- " + line)
w()
w("## 7. Gaps, ambiguities and conflicts for the owner")
w()
w("### 7.1 Graha Maitri scoring (C-01) - RESOLVED by owner decision D-2")
w()
w(CONFLICTS[0]["detail"])
w()
table(
    ["kanya lord", "vara lord", "DM", "Maniprabha table"],
    VR["graha_maitri_DM_vs_MP_diff_cells"],
)
w("### 7.2 Yoni asymmetric cells: scan check (C-02) - RESOLVED by owner decision D-3")
w()
table(
    ["cell", "transcribed", "what the scan shows", "finding", "confidence", "engine"],
    [
        [
            y["cell"],
            y["transcribed"],
            y["scan_reading"],
            y["finding"],
            y["confidence"],
            y["applied_in"],
        ]
        for y in YONI_SCAN
    ],
)
w(CONFLICTS[1]["detail"])
w()
w("### 7.3 Other conflicts")
w()
table(
    ["id", "topic", "detail", "engine handle"],
    [[c["id"], c["topic"], c["detail"], c["engine"]] for c in CONFLICTS[2:]],
)
w("### 7.4 Source gaps")
w()
for g in GAPS:
    w("- " + g)
w()
w("### 7.5 Owner decision log (Jayesh, 2026-10-20 20:30-20:39 IST)")
w()
table(
    ["id", "decision", "tier", "engine change"],
    [
        [
            "D-1",
            "All cancellation/parihara rules ON by default wherever applicable; a nadi cancelled by MC 6.36 (or by rajakoota) counts as nadi-shuddhi for MC 6.32 bhakoot pariharas",
            "T1 (owner decision)",
            "NADI_CANCELLED_COUNTS_AS_CLEAN, RAJAKOOTA_CANCELS_NADI, MITRA_SHADASHTAKA_GOOD, LOW_SCORE_PARIHARA_OVERRIDE, DK_RAMAN_ANTIDOTES, KUJA_BENEFIC_ASPECT_CANCEL -> true; GANA_CANCELLATIONS += ATRI (all others were already on)",
        ],
        [
            "D-2",
            "GRAHA_MAITRI_SCHEME default = Daivajnamanohara verse 5/4/3/1/0.5/0; Maniprabha table (2/1) and gloss (2/0) kept as non-default options",
            "T0 verse; owner's web sources T2, not cited as primary",
            "new option MANIPRABHA_GLOSS",
        ],
        [
            "D-3",
            "Yoni symmetric, higher value: Ashva/Mesha = Mesha/Ashva = 3; Ashva/Sarpa = Sarpa/Ashva = 2; Mahisha/Gaja = Gaja/Mahisha = 2. Ashva/Simha = 1 (scan-verified transcription fix)",
            "T2 (owner's secondary sources; not scan-verified)",
            "YONI_FORCE_SYMMETRY = USE_HIGHER (default) | USE_LOWER | OFF (printed asymmetric)",
        ],
        [
            "D-4",
            "Keep all options. Every match is evaluated in BOTH modes and returned side by side for every system: (a) WITH_CANCELLATIONS - every cancellation/parihara/exception on (incl. rajakoota-cancels-nadi and Kuja benefic aspect), each fired one listed with its tier; (b) WITHOUT_CANCELLATIONS - raw rules, none at all. Points: raw and restored totals both reported. Resolves C-03 and the points question",
            "T1 (owner decision, 20:39 IST)",
            "evaluate() -> report_both_modes; evaluate_single(); CANCELLATIONS_IMPLICIT gate; BHAKOOT_PARIHARA_SCHEME=NONE in WITHOUT; restored_total; kuja_present_both; modes_diff.py",
        ],
        [
            "D-3 history",
            "Earlier instruction the same evening set USE_LOWER (Ashva/Mesha 2, Ashva/Sarpa 1); superseded at 20:31 IST by USE_HIGHER. USE_LOWER kept as option",
            "-",
            "-",
        ],
    ],
)
MD = json.load(open("modes_diff_report.json"))
w(
    f"**D-4 mode comparison** (all {MD['pada_pairs']} boy-pada x girl-pada pairs, default variants, `modes_diff_report.json`): verdict differs WITH vs WITHOUT in {MD['verdict_differs_by_system'].get('ashtakoota', 0)} Ashtakoota pairs, {MD['verdict_differs_by_system'].get('dashakoota', 0)} Dashakoota pairs, {MD['verdict_differs_by_system'].get('prasna_marga', 0)} Prasna Marga pairs (the XXI.34 gana exception fires in 576 pairs but never changes the core verdict); {MD['verdict_differs_any_system_excl_kuja']} pairs differ in at least one system. Kuja is input-dependent (not enumerable from padas); tests T15-T18b show it. In {MD['ashtakoota_points_restored_differs_from_raw']} pairs the restored total differs from the raw total. {MD['pairs_passing_nadi_only_via_rajakoota_T2']} pairs have nadi cancelled only by rajakoota (T2; the former C-03)."
)
w()
table(
    ["transition WITHOUT -> WITH", "pairs"],
    list(MD["transitions_without_to_with"].items()),
)
w("Cancellations fired in WITH mode, by frequency:")
w()
table(
    ["system:cancellation [tier]", "pairs"],
    list(MD["cancellations_fired_counts"].items()),
)
w("Tier tags used in `cancellations_fired` (engine `CANCELLATION_TIERS`):")
w()
table(["label prefix", "tier", "rule / source"], [list(x) for x in CANCELLATION_TIERS])
w(
    "Note: WITH mode equals the D-1..D-3 defaults, so the D-1..D-3 change figures reported earlier (2,354 Ashtakoota status changes against the pre-D-1 defaults) still describe WITH mode."
)
w()
w("### 7.6 Still open")
w()
for o in [
    "O-1 (resolved by D-4) C-03 rajakoota vs Narada veto: both reported; WITH applies rajakoota (T2, tagged), WITHOUT applies the veto.",
    "O-1b (resolved by D-4) cancelled doshas restoring points: both raw_total and restored_total reported; bands use raw unless CANCELLATION_RESTORES_POINTS=true.",
    "O-2 KUJA_BENEFIC_ASPECT_CANCEL fires in WITH mode on a secondary (T2) basis only; tagged T2 in cancellations_fired.",
    "O-3 Yoni D-3 values come from secondary sources, not the scans; 14x14 orientation unverified (symmetry makes it moot for these cells).",
    "O-4 Not mode questions, still undecided (defaults unchanged, apply to both modes): MC_6_33_GANA_JOIN AND/OR; Kuja house scheme; DK taras 1 and 9; Raman 12 vs KP 10 factors; BHAKOOT_PARIHARA_SCHEME in WITH mode (MC_6_32_ANY vs Garga count).",
    "O-5 Regional nadi relaxations (Godavari side-nadi, Raman pada-nadi fallback) were treated as regional variants, not cancellations, so they are NOT switched on in WITH mode; owner may want them classed as cancellations.",
    "O-6 Varna lord exception is currently a flag only (no point change) in both engine versions; it is listed in cancellations_fired but does not alter scores.",
    "O-7 All source gaps in 7.4 remain.",
]:
    w("- " + o)
w()
open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "RULESET.md"), "w"
).write("\n".join(L) + "\n")
print("RULESET.md lines:", len(L))
