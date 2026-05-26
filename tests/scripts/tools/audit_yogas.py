import json
import os


def identify_weak_points():
    root = "e:\\project\\astrology\\vedic_astrology"
    json_path = os.path.join(root, "all_yogas_consolidated.json")

    with open(json_path, encoding="utf-8") as f:
        yogas = json.load(f)

    weak = []
    for i, yoga in enumerate(yogas):
        desc = yoga.get("description", "")
        rule = yoga.get("rule", "")
        name = yoga.get("name", "")

        reasons = []
        if (
            len(desc) < 50
            or "specific results not detailed" in desc.lower()
            or "archetypal" in desc.lower()
        ):
            reasons.append("Weak Description")
        if (len(rule) < 30 and "+" not in rule) or "archetypal" in rule.lower():
            reasons.append("Weak Rule")

        if reasons:
            weak.append(
                {
                    "index": i,
                    "name": name,
                    "category": yoga.get("category", "Unknown"),
                    "reasons": reasons,
                    "current_desc": desc,
                    "current_rule": rule,
                }
            )

    print(f"Total Yogas: {len(yogas)}")
    print(f"Weak Entries: {len(weak)}")

    report_path = os.path.join(root, "current_weak_report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(weak, f, indent=2)
    print(f"Report saved to {report_path}")


if __name__ == "__main__":
    identify_weak_points()
