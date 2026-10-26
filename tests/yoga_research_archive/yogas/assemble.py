import ast
import collections
import json
import os
import re

W = "/workspace/research/yogas"
R = "/tmp/amain"
d = json.load(open(f"{W}/inventory_engine.json"))
E = d["dispatcher_entries"]
# extra modules
extra = []
for mod in [
    "astrology/tajika/yogas.py",
    "astrology/jaimini/yogas.py",
    "astrology/doshas/engine.py",
    "astrology/panchanga/yogas/special_yoga_calculator.py",
]:
    s = open(f"{R}/{mod}").read()
    L = s.splitlines()
    for n in ast.walk(ast.parse(s)):
        if isinstance(n, ast.FunctionDef) and re.match(
            r"(check_|calculate_|_match_)", n.name
        ):
            extra.append(
                dict(
                    module=mod,
                    function=n.name,
                    line=n.lineno,
                    end_line=n.end_lineno,
                    docstring=ast.get_docstring(n) or "",
                    source_code="\n".join(L[n.lineno - 1 : n.end_lineno]),
                )
            )
used = {}
for m in [e["method"] for e in E]:
    used[m] = used.get(m, 0) + 1


def flags(e):
    f = []
    nm = e["name"]
    m = e["method"]
    im = e["impl"] or {}
    if im.get("duplicate_definitions"):
        f.append(
            f"method defined {len(im['duplicate_definitions'])}x at lines {im['duplicate_definitions']}; only the last (line {im['line']}) runs"
        )
    if used[m] > 1:
        f.append(
            f"method {m} shared by {used[m]} different yoga names: "
            + ", ".join(x["name"] for x in E if x["method"] == m)
        )
    core = re.sub(r"[^a-z]", "", re.sub(r"\(.*?\)|yoga", "", nm.lower()))
    mc = re.sub(r"[^a-z]", "", m.lower().replace("_check", "").replace("yoga", ""))
    if core[:4] not in mc and not m.startswith("_check_nabhasa"):
        f.append(
            f"name/method mismatch: '{nm}' dispatched to {m}{tuple(e['method_args'])} — verify intended rule"
        )
    if im and im["end_line"] - im["line"] < 6:
        f.append(
            f"very short implementation ({im['end_line'] - im['line'] + 1} lines) — likely stub/delegation"
        )
    if nm == "kurma yoga":
        f.append(
            "KNOWN ISSUE: can never fire. Code requires a dignified benefic in EACH of 5th,6th,7th AND a malefic (Sun/Mars/Saturn) in own/exalt (Moolatrikona excluded, so Sun in Leo 0-20° fails) in EACH of 1st,3rd,11th. Mercury (≤28°) and Venus (≤47°) from the Sun cannot sit in 5-7 when Sun is in 1/11; with Sun in 3rd only Leo-Sun/Gemini-lagna works (Venus Libra 5th) and then 6th=Scorpio has no benefic that is own/exalted/MT → astronomically impossible. Classical text (BPHS/Phaladeepika 6.x) speaks of benefics in 5,6,7 collectively with dignity; per-house occupancy is an implementation over-constraint. Also docstring says 'friendly sign' but code omits Friend."
        )
    return f


def batch(e):
    n = e["name"]
    c = e["db_entry"]["category"].lower()
    m = e["method"]
    if "tajika" in c:
        return "F"
    if (
        "garga" in n
        or "nadi" in c
        or "kashyapa" in m
        or "bhrigu" in n
        or "nadi" in n
        or n
        in (
            "suki nadi yoga",
            "jayamangala yoga",
            "deva mani yoga",
            "pushkala yoga (bharadvaja)",
            "brihaspati raja yoga",
            "dharma-karma yoga (saptarishi)",
            "upapada yoga",
            "vahan yoga (jaimini)",
            "karakamsa-guru krishi yoga",
        )
    ):
        return "G"
    if (
        c == "mahapurusha"
        or n
        in (
            "sunapha yoga",
            "anapha yoga",
            "durudhara",
            "kemadruma yoga",
            "gaja-kesari",
            "adhi yoga",
            "amala",
            "vesi yoga",
            "vasi",
            "ubhayachari",
            "budhaditya",
            "chandra mangala yoga",
            "shakata yoga",
            "vasumati yoga",
            "chandratreya yoga",
            "guru-chandra yoga",
            "lagnadhi yoga",
            "gurumangala yoga",
            "kalanidhi yoga",
            "subhakartari yoga",
            "asubha yoga",
            "chandra mouleeswara yoga",
        )
        or c in ("lunar", "solar")
    ):
        return "A"
    if "nabhasa" in c:
        return "B"
    if any(
        k in c for k in ("dosha", "arishta", "daridra", "ayur", "sanyasa", "karma")
    ) or n in (
        "vibhuka pravrajya yoga",
        "homeless yoga",
        "parajata yoga",
        "gulika dosha",
        "maheshwara yoga",
    ):
        return "E"
    if (
        "raja" in c
        and not any(
            k in n
            for k in (
                "lakshmi",
                "parvata",
                "kahala",
                "shankha",
                "srinatha",
                "chamara",
                "khadga",
                "rashmi",
                "parijata yoga (lomasa)",
                "tejo",
            )
        )
        or "argala" in n
        or "viparita" in c
        or n == "neechabhanga"
    ):
        return "C"
    return "D"


names = {
    "A": "Pancha Mahapurusha + Chandra/Surya (lunar/solar) yogas",
    "B": "Nabhasa yogas (Ashraya/Dala/Akriti/Sankhya)",
    "C": "Raja yogas (Parashari, Viparita, Jaimini, Argala, Neechabhanga)",
    "D": "Dhana / named benefic / Bhava / Varga-Lomasa / Relationship yogas",
    "E": "Arishta / Daridra / Dosha / Ayur / Sanyasa yogas",
    "F": "Tajika (Varshaphala) yogas + non-engine yoga modules (tajika/yogas.py, jaimini yogada, doshas engine, panchanga special yogas)",
    "G": "Garga Hora, Nadi (Bhrigu/Kashyapa/Saptarishi/Suka), Jaimini misc",
}
inv = []
for e in E:
    e["batch"] = batch(e)
    e["flags"] = flags(e)
    inv.append(e)


# dead methods -> batch by name
def dbatch(m):
    if any(
        k in m
        for k in (
            "garga",
            "bhrigu",
            "medical",
            "sage_life",
            "limitless",
            "mullu",
            "jaimini",
            "vanchana",
        )
    ):
        return "G"
    if any(k in m for k in ("mahapurusha", "budha", "mangala", "lunar")):
        return "A"
    if any(k in m for k in ("nabhasa", "vallaki", "soola")):
        return "B"
    if any(
        k in m
        for k in (
            "sanyasa",
            "asubha",
            "shrapit",
            "arishta",
            "solar_penury",
            "niska",
            "angaraka",
        )
    ):
        return "E"
    if any(
        k in m
        for k in (
            "raja",
            "parivartana",
            "rajabhanga",
            "prasiddhi",
            "manipravala",
            "agni",
        )
    ):
        return "C"
    return "D"


dead = [
    dict(
        x,
        batch=dbatch(x["method"]),
        note="Defined but never dispatched — no DB name routes here. Audit whether a DB yoga should use it (e.g. Parivartana, Nabhasa Sankhya, Mahapurusha helper) or delete.",
    )
    for x in d["unreferenced_check_methods"]
]
for x in extra:
    x["batch"] = "F"
batches = {
    k: dict(
        title=v,
        yogas=[e["name"] for e in inv if e["batch"] == k],
        dead_methods=[x["method"] for x in dead if x["batch"] == k],
        extra_module_functions=[
            f"{x['module']}:{x['function']}" for x in extra if x["batch"] == k
        ],
    )
    for k, v in names.items()
}
for k, b in batches.items():
    b["counts"] = dict(
        dispatched_yogas=len(b["yogas"]),
        dead_methods=len(b["dead_methods"]),
        extra_functions=len(b["extra_module_functions"]),
    )
out = dict(
    repo="jayeshmepani/astrology",
    path=R,
    commit=d["commit"],
    engine=d["engine"],
    note="Only yogas whose name appears in tests/data/yogas_merged_comprehensive.json are ever evaluated (verify_chart loops DB entries -> check_library).",
    summary=dict(
        dispatched_yogas=len(inv),
        db_entries=236,
        db_without_dispatch=len(d["db_entries_without_dispatcher"]),
        dead_check_methods=len(dead),
        duplicate_method_definitions=d["duplicate_method_definitions"],
        extra_module_functions=len(extra),
    ),
    yogas=inv,
    dead_methods=dead,
    extra_module_functions=extra,
)
json.dump(out, open(f"{W}/inventory.json", "w"), indent=1, ensure_ascii=False)
json.dump(batches, open(f"{W}/batches.json", "w"), indent=1, ensure_ascii=False)
# markdown
M = [
    f"# Yoga inventory — astrology @ {d['commit']}\n",
    "Engine: `astrology/yogas/engine.py` (9056 lines). Dispatch: `verify_chart` → loops 236 DB entries in `tests/data/yogas_merged_comprehensive.json` → `check_library(name)` (lines 182-662).\n",
    "## Global findings\n",
    "- 236 DB yogas, 236 dispatcher branches, all matched (0 orphans either side).",
    f"- {len(dead)} `_check_*` methods are dead (never dispatched).",
    "- 11 methods defined twice; Python keeps only the last: "
    + ", ".join(
        f"`{x['method']}` {x['lines']}" for x in d["duplicate_method_definitions"]
    ),
    "- Kurma yoga can never fire (see entry).",
    "- Several names dispatch to unrelated methods (see 'name/method mismatch' flags), e.g. vibhuka pravrajya & bhu dhana → `_check_brihat_dhana`; kuhu → `_check_vipareeta_raja(4)`; dur & harsha both → `_check_vipareeta_raja(6)`; guru gangadhara → `_check_hara_specific`; harihara brahma → `_check_brahma_specific`.",
    "- Natural benefics constant includes Moon unconditionally (no paksha bala) and Mercury unconditionally (no association rule): `constants.py:137-138`.\n",
    "## Batch counts\n",
    "| Batch | Family | Dispatched yogas | Dead methods | Extra-module fns |",
    "|---|---|---|---|---|",
]
for k, b in batches.items():
    M.append(
        f"| {k} | {b['title']} | {b['counts']['dispatched_yogas']} | {b['counts']['dead_methods']} | {b['counts']['extra_functions']} |"
    )
for k, b in batches.items():
    M.append(f"\n---\n# Batch {k}: {b['title']}\n")
    for e in [x for x in inv if x["batch"] == k]:
        im = e["impl"] or {}
        db = e["db_entry"]
        M.append(
            f"\n## {e['name']}  \n`{e['method']}({', '.join(e['method_args'])})` — def line {im.get('line')}–{im.get('end_line')}, dispatch line {e['dispatch_line']}. DB category: {db['category']}; system: {db['system']}"
        )
        M.append(
            f"\n**DB rule:** {db.get('rule')}\n\n**DB cancellations:** {db.get('cancellation_rules') or '—'}\n\n**DB strength conditions:** {db.get('strength_conditions') or '—'}\n\n**DB sources:** {db.get('sources')}"
        )
        if e["flags"]:
            M.append("\n**FLAGS:**\n" + "\n".join("- " + f for f in e["flags"]))
        if im.get("citations_in_code"):
            M.append(
                "\n**Citations in code:** " + " | ".join(im["citations_in_code"][:8])
            )
        if im.get("cancellation_logic_lines"):
            M.append(
                "\n**Cancellation/affliction logic lines:** "
                + " | ".join(f"`{l[:120]}`" for l in im["cancellation_logic_lines"][:8])
            )
        M.append(
            f"\n**Strength calc present:** {im.get('strength_logic')}; helpers: {', '.join(im.get('helpers_called', []))}"
        )
        M.append(
            "\n<details><summary>Implemented code (verbatim, authoritative statement of conditions)</summary>\n\n```python\n"
            + im.get("source_code", "")
            + "\n```\n</details>"
        )
        if e["hints"]:
            M.append(
                "\n**tests/ hints:**\n"
                + "\n".join(
                    f"- `{h['file']}` lines {h['hit_lines'][:6]} ({h['hit_count']} hits) — {h['quality']}"
                    for h in e["hints"][:6]
                )
            )
    dm = [x for x in dead if x["batch"] == k]
    if dm:
        M.append(
            "\n### Dead methods in this family\n"
            + "\n".join(f"- `{x['method']}` lines {x['lines']}" for x in dm)
        )
M.append(
    "\n### Non-engine yoga functions (batch F)\n"
    + "\n".join(
        f"- `{x['module']}:{x['function']}` L{x['line']}-{x['end_line']}" for x in extra
    )
)
open(f"{W}/inventory.md", "w").write("\n".join(M))
for k, b in batches.items():
    print(k, b["counts"])
