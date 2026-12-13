"""Citations and verbatim quotes for engine results.

The engine's own result dicts are byte-compatible with the reference
evaluator. These helpers return an enriched deep copy in which every rule
outcome and rejected candidate carries the record's citation, URL, quote kind,
verbatim quote and verbatim interpretation exactly as stored in the vendored
record corpus, so each verdict traces back to its source passage.
"""

import copy
from typing import Any

from .spec_data import GROUPS, PROFILES, REC, SPEC

_SPEC_PROFILES = {p["profile_id"]: p for a in SPEC["activities"] for p in a["profiles"]}


def record_evidence(rid: str) -> dict[str, Any]:
    """Citation, URL, quote kind, verbatim quote and interpretation of one record."""
    rec = REC[rid]
    raw = rec["raw"]
    return {
        "record_id": rid,
        "profile_id": rec["profile_id"],
        "citation": raw.get("citation"),
        "url": raw.get("url"),
        "quote_kind": raw.get("quote_kind"),
        "quote_verbatim": raw.get("quote"),
        "interpretation_verbatim": raw.get("interpretation"),
        "source_status_claim": rec.get("source_status_claim"),
        "independently_primary_verified": rec.get("independently_primary_verified"),
        "pair_support_evidence_tier": rec.get("pair_support_evidence_tier"),
        "variant_group_ids": list(rec.get("variant_group_ids") or []),
    }


def _enrich_outcomes(outcomes):
    for o in outcomes or []:
        if isinstance(o, dict) and o.get("record_id") in REC:
            o["evidence"] = record_evidence(o["record_id"])


def _enrich_profile(pr: dict[str, Any]) -> None:
    _enrich_outcomes(pr.get("rule_outcomes"))
    _enrich_outcomes(pr.get("rejected_candidates"))
    for vo in pr.get("variant_outcomes") or []:
        _enrich_outcomes(vo.get("rejected"))
    pid = pr.get("profile_id")
    if pid in PROFILES:
        sp = _SPEC_PROFILES[pid]
        pr["profile_meta"] = {
            "work_key": sp["work_key"],
            "edition_family": sp["edition_family"],
            "layer": sp["layer"],
            "source_classes": sp["source_classes"],
            "modern_or_documentary": sp["modern_or_documentary"],
            "mediated_quotation": sp["mediated_quotation"],
            "stages": sp["stages"],
            "variant_group_ids": sp["variant_group_ids"],
        }


def with_evidence(res: dict[str, Any]) -> dict[str, Any]:
    """Deep copy of an engine result with citations and verbatim quotes attached."""
    out = copy.deepcopy(res)
    if "profiles" in out:
        for pr in out["profiles"]:
            _enrich_profile(pr)
        _enrich_outcomes(out.get("rejected_candidates"))
    else:
        _enrich_profile(out)
    return out


def variant_group_info(gid: str) -> dict[str, Any]:
    """A variant group with its selectable options, verbatim title and default."""
    g = GROUPS[gid]
    return {
        "id": g["id"],
        "scope": g["scope"],
        "status": g.get("status"),
        "default": g.get("default"),
        "title_verbatim": g.get("title_verbatim"),
        "note_verbatim": g.get("note_verbatim"),
        "options": [
            {
                "id": o["id"],
                "label": o.get("label"),
                "member_record_ids": list(o.get("member_record_ids") or []),
            }
            for o in g["options"]
        ],
    }
