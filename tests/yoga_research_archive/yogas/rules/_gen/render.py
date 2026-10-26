import os
import re

OUT = "/workspace/research/yogas/rules"


def slug(n):
    return re.sub(r"[^a-z0-9]+", "_", n.lower()).strip("_")


def table(hdr, rows):
    s = "| " + " | ".join(hdr) + " |\n|" + "---|" * len(hdr) + "\n"
    for r in rows:
        s += "| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |\n"
    return s


def render(y):
    L = []
    L.append(f"# {y['name']}  (batch {y['batch']})\n")
    L.append(
        f"- **Status:** {y['status']}\n- **Engine method / dispatch (audit):** {y.get('method', 'see inventory.md')}\n- **Primitives used:** {', '.join(y.get('prims', []))} (see `primitives.md`)\n- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.\n"
    )
    if y.get("note"):
        L.append("\n> " + y["note"] + "\n")
    L.append("\n## 1. Inputs\n")
    L.append(table(["Input", "Required by", "Missing →"], y["inputs"]))
    L.append("\n## 2. Configuration options (named alternates)\n")
    L.append(
        table(
            ["Option", "Default (Arsha unless stated)", "Alternates", "Basis"],
            y["options"],
        )
        if y["options"]
        else "None — no text in the input set gives an alternate.\n"
    )
    L.append("\n## 3. Evidence table\n")
    L.append(
        table(
            ["#", "Rule / node", "Tier", "Citation"],
            [(i + 1,) + tuple(r) for i, r in enumerate(y["evidence"])],
        )
    )
    L.append(
        "\n## 4. Pseudocode\n\n```\n"
        + y["pseudo"].strip("\n").replace("{", "[").replace("}", "]")
        + "\n```\n"
    )
    L.append("\n## 5. Decision table (every terminal path)\n")
    L.append(
        table(["Path", "Conditions (in priority order)", "Mode", "RESULT"], y["paths"])
    )
    L.append("\n## 6. Edge-case tests with hand traces\n")
    L.append(
        "Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.\n\n"
    )
    L.append(
        table(
            [
                "Test",
                "Category",
                "Chart",
                "Hand trace",
                "Expected WITHOUT",
                "Expected WITH",
            ],
            y["tests"],
        )
    )
    L.append("\n## 7. Gaps / owner decisions\n")
    L += [f"- {g}\n" for g in y["gaps"]] or ["- none\n"]
    return "".join(L)


def write(y):
    y["file"] = slug(y["name"]) + ".md"
    open(os.path.join(OUT, y["file"]), "w").write(render(y))
    return y
