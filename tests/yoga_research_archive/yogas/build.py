import ast
import collections
import glob
import json
import os
import re

R = "/tmp/amain"
E = f"{R}/astrology/yogas/engine.py"
src = open(E).read()
lines = src.splitlines()
tree = ast.parse(src)
cls = [
    n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "YogaVerifier"
][0]
defs = collections.defaultdict(list)
for f in cls.body:
    if isinstance(f, ast.FunctionDef):
        defs[f.name].append(f)
cl = defs["check_library"][0]
disp = []


def walk(stmts):
    for s in stmts:
        if isinstance(s, ast.If):
            t = s.test
            names = []
            if (
                isinstance(t, ast.Compare)
                and isinstance(t.left, ast.Name)
                and t.left.id == "n"
            ):
                c = t.comparators[0]
                if isinstance(t.ops[0], ast.Eq) and isinstance(c, ast.Constant):
                    names = [c.value]
                elif isinstance(t.ops[0], ast.In) and isinstance(
                    c, (ast.Tuple, ast.List, ast.Set)
                ):
                    names = [e.value for e in c.elts]
            elif isinstance(t, ast.BoolOp):
                for v in t.values:
                    if isinstance(v, ast.Compare) and isinstance(
                        v.comparators[0], ast.Constant
                    ):
                        names.append(v.comparators[0].value)
            r = s.body[-1]
            call = None
            if (
                isinstance(r, ast.Return)
                and isinstance(r.value, ast.Call)
                and isinstance(r.value.func, ast.Attribute)
            ):
                call = (r.value.func.attr, [ast.unparse(a) for a in r.value.args])
            else:
                call = ("<inline>", [ast.unparse(x) for x in s.body])
            for nm in names:
                disp.append((nm, call, s.lineno))
            walk(s.orelse)


walk(cl.body)
db = json.load(open(f"{R}/tests/data/yogas_merged_comprehensive.json"))["yogas"]
dbm = {e["name"].lower().strip(): e for e in db}
CITE = re.compile(
    r"(BPHS|Parashara|Phala ?deepika|Saravali|Jataka Parijat|Raman|300 Comb|Brihat Jataka|Garga|Jaimini|Sutra|Nadi|Lomasa|Kalyan|Mantreswara|Varaha|Chapter|Ch\.? ?\d|Sloka|Shloka|verse|Tajik|Neelakantha|Sarvartha|Uttara)",
    re.I,
)


def helpers(fn):
    return sorted(
        {
            n.func.attr
            for n in ast.walk(fn)
            if isinstance(n, ast.Call)
            and isinstance(n.func, ast.Attribute)
            and isinstance(n.func.value, ast.Name)
            and n.func.value.id == "self"
        }
        | {
            n.func.id
            for n in ast.walk(fn)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
        }
    )


def info(m):
    fs = defs.get(m)
    if not fs:
        return None
    f = fs[-1]
    body = "\n".join(lines[f.lineno - 1 : f.end_lineno])
    rets = [
        ast.unparse(n.value)[:300]
        for n in ast.walk(f)
        if isinstance(n, ast.Return) and n.value is not None
    ]
    dict_rets = [r for r in rets if r.startswith("{")]
    return dict(
        method=m,
        line=f.lineno,
        end_line=f.end_lineno,
        duplicate_definitions=[x.lineno for x in fs] if len(fs) > 1 else [],
        effective_definition_note=(
            "Python uses LAST definition; earlier ones at lines %s are dead code"
            % [x.lineno for x in fs[:-1]]
        )
        if len(fs) > 1
        else "",
        docstring=ast.get_docstring(f) or "",
        citations_in_code=sorted(
            {l.strip() for l in body.splitlines() if CITE.search(l)}
        )[:40],
        helpers_called=helpers(f),
        cancellation_logic_lines=[
            l.strip()
            for l in body.splitlines()
            if re.search(
                r"bhanga|cancel|combust|retro|debilit|neech|_is_weak|afflict", l, re.I
            )
        ][:30],
        strength_logic=bool(re.search(r"strength|score|grade", body, re.I)),
        returns_dict_samples=dict_rets[:3],
        source_code=body,
    )


# hint corpus
docs = [
    p
    for p in glob.glob(f"{R}/tests/**/*", recursive=True)
    if p.endswith((".md", ".txt", ".resolved", ".1")) and os.path.isfile(p)
]


def quality(p):
    q = p.replace(R + "/", "")
    if "part18_constants" in q or q.endswith("grok.md"):
        return "LOW: AI-generated; known errors found previously in grok/part18 files"
    if "/sources/" in q and re.search(r"(bphs|jaimini|garga-hora|nadi)\.md$", q):
        return (
            "MEDIUM: source digest (not primary text) — verify against original sloka"
        )
    if "/audits/" in q:
        return "MEDIUM-LOW: prior AI audit; leads only"
    if "researchs" in q or "research" in q:
        return "LOW-MEDIUM: AI research notes (chatgpt/claude/gemini/qwen/z.ai); leads only"
    if "/lists/" in q or "/logs/" in q or "/reports/" in q:
        return "META: lists/logs/reports, not rule sources"
    return "LOW-MEDIUM: project notes"


corpus = {p: open(p, errors="ignore").read().splitlines() for p in docs}


def key(n):
    k = re.sub(r"\(.*?\)", "", n).lower().replace(" yoga", "").strip()
    return k


def hints(n):
    k = key(n)
    if len(k) < 4:
        return []
    pat = re.compile(r"\b" + re.escape(k) + r"\b", re.I)
    out = []
    for p, ls in corpus.items():
        hits = [i for i, l in enumerate(ls) if pat.search(l)]
        if hits:
            i = hits[0]
            snip = " / ".join(x.strip() for x in ls[i : i + 3])[:400]
            out.append(
                dict(
                    file=p.replace(R + "/", ""),
                    hit_lines=[h + 1 for h in hits[:15]],
                    hit_count=len(hits),
                    quality=quality(p),
                    first_snippet=snip,
                )
            )
    return sorted(
        out, key=lambda h: (h["quality"].startswith("META"), -h["hit_count"])
    )[:12]


inv = []
seen = set()
for nm, (m, args), ln in disp:
    e = dbm.get(nm.lower().strip())
    it = dict(
        name=nm,
        dispatch_line=ln,
        method=m,
        method_args=args,
        in_yoga_db=bool(e),
        reachable=bool(e),
        db_entry={
            k: e.get(k)
            for k in (
                "name",
                "category",
                "system",
                "rule",
                "cancellation_rules",
                "strength_conditions",
                "sources",
                "aliases",
            )
        }
        if e
        else None,
        impl=info(m) if m != "<inline>" else dict(inline=args),
    )
    it["hints"] = hints(nm)
    inv.append(it)
    seen.add(nm.lower().strip())
db_only = [
    dict(
        name=e["name"],
        category=e.get("category"),
        rule=e.get("rule"),
        note="In yoga DB but NO dispatcher branch -> check_library returns False -> can never be detected",
    )
    for k, e in dbm.items()
    if k not in seen
]
called = {m for _, (m, _), _ in disp}
unused = [
    dict(method=k, lines=[f.lineno for f in v])
    for k, v in defs.items()
    if k.startswith("_check")
    and k not in called
    and not any(k in ast.unparse(f) for vv in defs.values() for f in vv if f.name != k)
]
dups = [
    dict(method=k, lines=[f.lineno for f in v]) for k, v in defs.items() if len(v) > 1
]
namedups = [
    k for k, c in collections.Counter(n.lower() for n, _, _ in disp).items() if c > 1
]
json.dump(
    dict(
        engine=E,
        commit=os.popen(f"git -C {R} rev-parse --short HEAD").read().strip(),
        dispatcher_entries=inv,
        db_entries_without_dispatcher=db_only,
        unreferenced_check_methods=unused,
        duplicate_method_definitions=dups,
        duplicate_dispatch_names=namedups,
    ),
    open("/workspace/research/yogas/inventory_engine.json", "w"),
    indent=1,
)
print(
    len(disp),
    len(db),
    len(db_only),
    sum(i["in_yoga_db"] for i in inv),
    len(unused),
    len(dups),
    namedups,
)
