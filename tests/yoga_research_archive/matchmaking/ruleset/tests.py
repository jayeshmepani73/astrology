import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_reference import *
def P(n, p, **kw): d = {"nakshatra":n, "pada":p}; d.update(kw); return d
def K(sign, **h): return {"mars_sign":sign, **h}
CASES = [
 ("T01_same_star_same_pada", P(4,2), P(4,2), {}),
 ("T02_same_star_diff_pada_same_rashi", P(2,1), P(2,2), {}),
 ("T03_same_star_diff_rashi_pada_boundary_chain", P(3,1), P(3,2), {}),
 ("T03b_same_chain_previous_default_not_clean", P(3,1), P(3,2), {"NADI_CANCELLED_COUNTS_AS_CLEAN":False}),
 ("T04_same_rashi_diff_star_same_nadi", P(3,3), P(4,2), {}),
 ("T05_pada_boundary_punarvasu3_vs_4", P(7,3), P(7,4), {}),
 ("T06_reject_nadi", P(1,1), P(6,1), {}),
 ("T07_bhakoot_6_8_cancel_same_lord", P(1,1), P(17,1), {}),
 ("T08_pass_high", P(8,1), P(27,4), {}),
 ("T08b_uttamottama", P(5,1), P(4,1), {"MODE":"ASHTAKOOTA"}),
 ("T08c_censured_good_bhakoot_veto_off", P(1,1), P(24,1), {"MODE":"ASHTAKOOTA","NADI_DOSHA_IS_VETO":False,"LOW_SCORE_PARIHARA_OVERRIDE":False}),
 ("T08d_threshold_more_than_half", P(1,1), P(24,1), {"MODE":"ASHTAKOOTA","NADI_DOSHA_IS_VETO":False,"THRESHOLD_SCHEME":"MORE_THAN_HALF_18","LOW_SCORE_PARIHARA_OVERRIDE":False}),
 ("T09_missing_pada", P(1,1), {"nakshatra":5,"pada":None}, {}),
 ("T10_malformed_nakshatra", P(28,1), P(1,1), {}),
 ("T10b_rashi_inconsistent", P(1,1,rashi=2), P(5,1), {}),
 ("T11_yoni_asym_owner_decision", P(3,2), P(1,1), {"YONI_CELL_POLICY":"OWNER_DECISION_REQUIRED","YONI_FORCE_SYMMETRY":"OFF","MODE":"ASHTAKOOTA"}),
 ("T11b_yoni_owner_use_higher", P(3,2), P(1,1), {"MODE":"ASHTAKOOTA"}),
 ("T11c_yoni_use_lower", P(3,2), P(1,1), {"MODE":"ASHTAKOOTA","YONI_FORCE_SYMMETRY":"USE_LOWER"}),
 ("T11d_yoni_printed_asymmetric", P(3,2), P(1,1), {"MODE":"ASHTAKOOTA","YONI_FORCE_SYMMETRY":"OFF"}),
 ("T11e_yoni_mahisha_gaja_owner", P(2,1), P(13,1), {"MODE":"ASHTAKOOTA"}),
 ("T12_gm_scheme_DM", P(3,2), P(19,2), {"MODE":"ASHTAKOOTA"}),
 ("T12b_gm_scheme_MP", P(3,2), P(19,2), {"MODE":"ASHTAKOOTA","GRAHA_MAITRI_SCHEME":"MANIPRABHA_TABLE"}),
 ("T12c_gm_scheme_gloss", P(3,2), P(19,2), {"MODE":"ASHTAKOOTA","GRAHA_MAITRI_SCHEME":"MANIPRABHA_GLOSS"}),
 ("T06b_reject_nadi_rajakoota_off", P(1,1), P(6,1), {"MODE":"ASHTAKOOTA","RAJAKOOTA_CANCELS_NADI":False}),
 ("T13_godavari_side_nadi", P(1,1), P(6,1), {"NADI_GODAVARI_SOUTH":True}),
 ("T14_ahalya_4nadi_additional", P(18,1), P(3,2), {"NADI_REGION":"AHALYA_4"}),
 ("T14b_ahalya_3nadi_only_baseline", P(18,1), P(3,2), {}),
 ("T15_kuja_one_sided_after_exception", P(1,1,kuja=K("Karka",house_from_lagna=7)), P(14,1,kuja=K("Mesha",house_from_moon=8)), {"MODE":"KUJA"}),
 ("T16_kuja_mutual_cancel", P(1,1,kuja=K("Mesha",house_from_venus=2)), P(14,1,kuja=K("Vrishabha",house_from_lagna=7)), {"MODE":"KUJA"}),
 ("T17_kuja_house1_MC_scheme", P(1,1,kuja=K("Mesha",house_from_lagna=1)), P(14,1,kuja=K("Simha",house_from_lagna=8)), {"MODE":"KUJA","KUJA_HOUSE_SCHEME":"MC_PIYUSHADHARA_LAGNA_VERSE"}),
 ("T17b_kuja_house1_Kerala_scheme", P(1,1,kuja=K("Mesha",house_from_lagna=1)), P(14,1,kuja=K("Simha",house_from_lagna=8)), {"MODE":"KUJA"}),
 ("T18_kuja_conjunction_chain", P(1,1,kuja=K("Mesha",house_from_moon=8,conj_jupiter=True)), P(14,1,kuja=K("Tula",house_from_lagna=12)), {"MODE":"KUJA"}),
 ("T18b_kuja_benefic_aspect", P(1,1,kuja=K("Mesha",house_from_moon=8,benefic_aspect=True)), P(14,1,kuja=K("Tula",house_from_lagna=12)), {"MODE":"KUJA"}),
 ("T19_kuja_missing", P(1,1), P(14,1), {"MODE":"KUJA"}),
 ("T20_dk_pass", P(8,1), P(27,4), {"MODE":"DASHAKOOTA"}),
 ("T21_dk_same_pair_as_T06", P(1,1), P(6,1), {"MODE":"DASHAKOOTA"}),
 ("T22_dk_stree_deergha_7_vs_13_vs_15", P(23,1), P(14,3), {"MODE":"DASHAKOOTA"}),
 ("T22b_sd7", P(23,1), P(14,3), {"MODE":"DASHAKOOTA","DK_STREE_DEERGHA":7}),
 ("T23_pm_chitta_override", P(1,1,mutual_love=True), P(6,1,mutual_love=True), {"MODE":"PRASNA_MARGA"}),
 ("T24_pm_report", P(8,1), P(27,4), {"MODE":"PRASNA_MARGA"}),
]
CK = set(CANCELLATION_KEYS_WITH) | {"BHAKOOT_PARIHARA_SCHEME"}
out = []
for name, b, g, cfg in CASES:
    r = evaluate(b, g, cfg)                       # D-4 dual-mode result
    t = {"id":name, "boy":b, "girl":g, "config_overrides":cfg, "result":r}
    if CK & set(cfg): t["single_config_variant"] = evaluate_single(b, g, cfg)   # case pins a specific cancellation option
    out.append(t)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"tests.json"),"w"), indent=1, ensure_ascii=False, default=list)
def akline(a):
    v = a["computed_value"]
    return "%s raw=%s restored=%s ov=%s left=%s" % (a["status"], v["raw_total"], v["restored_total"], v["overrides"], v["doshas_remaining"]) if isinstance(v, dict) and "raw_total" in v else a["status"]
for t in out:
    r = t["result"]; print(t["id"])
    if "systems" not in r: print("   INVALID", r["overall"]["status"]); continue
    for s, x in r["systems"].items():
        W, WO = x["with_cancellations"], x["without_cancellations"]
        if s == "ashtakoota": print("   AK WITH   ", akline(W)); print("   AK WITHOUT", akline(WO))
        elif s == "dashakoota": print("   DK WITH %s (%d/10, ov=%s) | WITHOUT %s (%d/10)" % (W["status"], W["computed_value"]["agreements"], W["computed_value"]["overrides"], WO["status"], WO["computed_value"]["agreements"]))
        else: print("   %s WITH %s | WITHOUT %s" % (s, W["status"], WO["status"]))
    print("   fired:", [(f["system"], f["id"], f["tier"]) for f in r["cancellations_fired"]])
    if "single_config_variant" in t: print("   single-config variant:", t["single_config_variant"]["overall"]["computed_value"])
