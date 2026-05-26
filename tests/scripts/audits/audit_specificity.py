import json
import re

with open("tests/data/yogas_merged_comprehensive.json", encoding="utf-8") as f:
    data = json.load(f)

vague_patterns = [
    r"configured together",
    r"involving",
    r"related to",
    r"associated with",
    r"etc\.",
    r"and so on",
    r"mixed results",
    r"general",
    r"various",
    r"some",
]


def is_vague(rule_text):
    for pat in vague_patterns:
        if re.search(pat, rule_text, re.IGNORECASE):
            return pat
    return None


findings = []
for _i, y in enumerate(data["yogas"]):
    rule = y.get("rule", "")

    match = is_vague(rule)
    if match:
        findings.append(f"[VAGUE KEYWORD '{match}'] {y['name']}: {rule}")
        continue

    if len(rule) < 15:
        findings.append(f"[TOO SHORT] {y['name']}: {rule}")
        continue

    specific_indicators = [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "0",
        "Lagna",
        "Kendra",
        "Trikona",
        "Dusthana",
        "Upachaya",
        "Sign",
        "House",
        "Lord",
    ]
    if not any(ind in rule for ind in specific_indicators):
        findings.append(f"[POSSIBLY VAGUE - NO NUMBERS/HOUSES] {y['name']}: {rule}")

with open("audit_report_full.txt", "w", encoding="utf-8") as f:
    if not findings:
        f.write("ALL CLEAR! No vague rules detected based on patterns.")
    else:
        f.write(f"Found {len(findings)} potential specificity issues:\n")
        for finding in findings:
            f.write(f" - {finding}\n")

print(f"Audit written to audit_report_full.txt ({len(findings)} issues found)")
