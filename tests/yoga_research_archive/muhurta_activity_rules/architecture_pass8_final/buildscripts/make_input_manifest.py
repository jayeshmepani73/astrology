#!/usr/bin/env python3
"""Write FROZEN_INPUTS_MANIFEST.json for 8-FINAL-1.0.0 (sha256 of every frozen input and read-only input).
Rewritten for 8-FINAL (the 8-CORE make_input_manifest.py was lost with architecture_pass8/build/ in a box replacement)."""
import hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent; RES = HERE.parent
FROZEN = HERE / "frozen_pass8_final_inputs"
SOURCES = {"PASS8_REPORT.md": "PASS8_REPORT.md", "conflicts_pass8.json": "conflicts_pass8.json", "corrections_pass8.json": "corrections_pass8.json",
           "nothing_found_pass8.json": "nothing_found_pass8.json", "nothing_found_pass8.md": "nothing_found_pass8.md",
           "report_ra.md": "pass8_work/report_ra.md", "rules_pass8_additions.json": "rules_pass8_additions.json", "work_name_map.json": "pass8_work/work_name_map.json"}
UC = Path("/workspace/astro_muhurta/astrology/panchanga/muhurta/activity_rules/unified")
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    core = json.loads((RES / "architecture_pass8/FROZEN_INPUTS_MANIFEST.json").read_text())
    ro = {}
    for k in sorted(core["read_only_inputs"]):
        ro[k] = h(UC / k.split("unified/", 1)[1]) if k.startswith("astro_muhurta:") else h(RES / k)
    for p in sorted((RES / "architecture_pass8").iterdir()):
        if p.is_file(): ro["architecture_pass8/" + p.name] = h(p)
    for p in sorted((RES / "architecture_pass8/formalization").iterdir()):
        ro["architecture_pass8/formalization/" + p.name] = h(p)
    R = json.loads((FROZEN / "rules_pass8_additions.json").read_text())["records"]
    C = json.loads((FROZEN / "corrections_pass8.json").read_text())
    nc = len(C.get("corrections", C.get("entries", [])))
    doc = {"kind": "frozen_inputs_manifest", "version": "8-FINAL-1.0.0",
           "frozen_pass8_final_inputs": {n: h(FROZEN / n) for n in sorted(SOURCES)},
           "frozen_from": {n: SOURCES[n] for n in sorted(SOURCES)},
           "frozen_snapshot": {"rules_pass8_additions.json": {"records": len(R), "core_29": sum(r.get("source_set") != "extended_list" for r in R),
                                                              "extended_list": sum(r.get("source_set") == "extended_list" for r in R)},
                               "corrections_pass8.json": {"corrections": nc}},
           "read_only_inputs": ro,
           "quote_pin_sources": {k: h(RES / k) for k in sorted(core["quote_pin_sources"])}}
    out = HERE / "FROZEN_INPUTS_MANIFEST.json"
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    print(json.dumps(doc["frozen_snapshot"]), "read_only:", len(ro))
if __name__ == "__main__": sys.exit(main())
