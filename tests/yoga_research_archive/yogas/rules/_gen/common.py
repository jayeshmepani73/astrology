"""Compact builders for batches D-G (2026-10-23)."""

LAG = ("lagna_lon", "houses (whole sign)", "INPUT_MISSING")
G7 = ("lon of the 7 grahas", "formation", "INPUT_MISSING")
NOD = ("lon_rahu, lon_ketu", "formation", "INPUT_MISSING")
SHB = (
    "shadbala virupas per graha",
    "STRONG (q09)",
    'INPUT_MISSING when strength_mode = "shadbala"',
)
STRONG_OPT = (
    "strength_mode",
    '"shadbala" (BPHS 27.32-33 minimums; q09)',
    '"positional" (own/MT/exalted, or kendra; not combust) — T2',
    "q09 — T0",
)
MOON_OPT = (
    "moon_paksha_threshold",
    '"paksha" (0 ≤ e < 180 benefic)',
    '"ashtami" (90 ≤ e < 270); benefic_association',
    "moon_paksha/report.md — T0/T1",
)


def miss(code, w="lagna_lon"):
    return (
        "T-MISS",
        "missing input",
        f"{w} missing",
        f"P8 → {code}.MISSING",
        "INPUT_MISSING",
        "INPUT_MISSING",
    )


def wrap(code, need, body):
    return (
        f"FUNCTION EVALUATE_{code}(chart, config, mode)\n"
        f'    IF ANY input NOT PRESENT IN [{need}] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.MISSING") END IF\n'
        + body.rstrip("\n")
        + "\nEND FUNCTION"
    )


def yoga_rule(
    name,
    batch,
    status,
    code,
    need,
    body,
    evidence,
    paths,
    tests,
    inputs=(LAG, G7),
    options=(),
    gaps=(),
    method="see inventory.md",
    prims=("P1", "P3", "P4.1", "P8"),
    note=None,
):
    t = list(tests)
    if not any(x[0] == "T-MISS" for x in t):
        t.append(miss(code, need.split(",")[0].strip()))
    p = list(paths)
    if not any(x[0].endswith("MISSING") for x in p):
        p.insert(
            0,
            (f"{code}.MISSING", "any required input missing", "both", "INPUT_MISSING"),
        )
    return dict(
        name=name,
        batch=batch,
        status=status,
        method=method,
        prims=list(prims),
        note=note,
        inputs=list(inputs),
        options=list(options),
        evidence=list(evidence),
        pseudo=wrap(code, need, body),
        paths=p,
        tests=t,
        gaps=list(gaps) or ["none beyond the tiers shown."],
    )


def unv(
    name,
    batch,
    code,
    need,
    dbrule,
    searched,
    body,
    tests,
    inputs=(LAG, G7),
    gaps=(),
    method="see inventory.md",
    cancel=None,
):
    """DB-only rule: default NOT_EVALUABLE_NO_SOURCE; evaluate DB rule as T3 option."""
    b = (
        f'    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "{dbrule[:90]}", "{code}.P0") END IF\n'
        + body
    )
    paths = [
        (
            f"{code}.P0",
            "allow_unsourced_rules = FALSE (default)",
            "both",
            "NOT_EVALUABLE_NO_SOURCE",
        ),
        (
            f"{code}.F",
            "DB rule true",
            "both" if not cancel else "WITHOUT; WITH if no DB cancellation",
            "FORMED (T3)",
        ),
        (f"{code}.N", "DB rule false", "both", "NOT_FORMED"),
    ]
    if cancel:
        paths.insert(
            2,
            (
                f"{code}.C",
                "DB rule true AND DB cancellation true",
                "WITH",
                "FORMED_CANCELLED (T3)",
            ),
        )
    ev = [
        ("DB rule: " + dbrule, "T3 (no source)", "engine DB (inventory.md)"),
        ("Library recheck 2026-10-23", "no source", searched),
    ]
    if cancel:
        ev.append(("DB cancellation: " + cancel, "T3 (no source)", "engine DB"))
    t = [
        (
            "T0",
            "default",
            "any chart",
            "allow FALSE → P0",
            "NOT_EVALUABLE_NO_SOURCE",
            "NOT_EVALUABLE_NO_SOURCE",
        )
    ] + list(tests)
    return yoga_rule(
        name,
        batch,
        "NO SOURCE (T3)",
        code,
        need,
        b,
        ev,
        paths,
        t,
        inputs=inputs,
        options=[
            (
                "allow_unsourced_rules",
                "FALSE (NOT_EVALUABLE_NO_SOURCE)",
                "TRUE (evaluate the DB rule, T3)",
                "no verse in the library",
            )
        ],
        gaps=[
            "SOURCE GAP: "
            + searched
            + ". Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option."
        ]
        + list(gaps),
        method=method,
    )
