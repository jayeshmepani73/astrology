"""Text-only muhurta activity rules (spec RULESPEC, vendored JSON).

Public entry points:

* :func:`build_config` – spec default config with caller switches, tradition
  (variant) selections, profile selection and disabled records;
* :func:`evaluate` – evaluate one activity for a fact dict, optionally with
  citations and verbatim quotes attached;
* :func:`evaluate_source_profile` – evaluate one source profile;
* :func:`list_activities`, :func:`list_profiles`,
  :func:`profile_variant_groups` – catalogue of what can be selected;
* :mod:`.panchang_facts` – facts computed with the repo's JME panchanga.

Verdicts: ALLOWED, FORBIDDEN, QUALIFIED, VARIANT, NOT_STATED, CANCELLED,
UNKNOWN, INVALID_INPUT (``evaluation_spec.json`` "verdicts").
"""

import copy
from typing import Any

from . import engine
from .engine import (
    ALL_PROFILES,
    ALL_UNRESOLVED,
    compare_candidates,
    default_config,
    evaluate_activity,
    evaluate_profile,
    evaluate_rule,
    factor_status,
    record_status,
    resolve_griha_subtype,
    validate_config,
    validate_facts,
)
from .evidence import record_evidence, variant_group_info, with_evidence
from .spec_data import (
    ACTIVITIES,
    CONFIG,
    PROFILES,
    PROFILES_OF,
    SPEC,
    SPEC_VERSION,
    SWITCH_FLAGS,
)

__all__ = [
    "ACTIVITIES",
    "ALL_PROFILES",
    "ALL_UNRESOLVED",
    "SPEC_VERSION",
    "SWITCH_FLAGS",
    "build_config",
    "compare_candidates",
    "default_config",
    "engine",
    "evaluate",
    "evaluate_activity",
    "evaluate_profile",
    "evaluate_rule",
    "evaluate_source_profile",
    "factor_status",
    "list_activities",
    "list_profiles",
    "profile_variant_groups",
    "record_evidence",
    "record_status",
    "resolve_griha_subtype",
    "validate_config",
    "validate_facts",
    "variant_group_info",
    "with_evidence",
]


def build_config(
    switches: dict[str, bool] | None = None,
    tradition_selection: dict[str, str] | None = None,
    profile_selection: dict[str, str] | None = None,
    disabled_rule_ids: list[str] | None = None,
    evaluation_mode: str | None = None,
) -> dict[str, Any]:
    """Spec default config (``config.json``) updated with the caller's choices.

    ``switches`` updates ``optional_flags`` (the four evidence switches,
    ``include_modern_and_documentary_profiles`` and the other flags); unknown
    names are kept so that the engine reports INVALID_INPUT.INVALID_CONFIG.
    ``tradition_selection`` maps a variant-group id to one of its option ids
    (or ``ALL_UNRESOLVED``); groups not named stay as in ``config.json``.
    """
    cfg = copy.deepcopy(CONFIG)
    if switches:
        cfg["optional_flags"].update(switches)
    if tradition_selection:
        cfg["tradition_selection"].update(tradition_selection)
    if profile_selection:
        cfg["profile_selection"].update(profile_selection)
    if disabled_rule_ids is not None:
        cfg["disabled_rule_ids"] = list(disabled_rule_ids)
    if evaluation_mode is not None:
        cfg["evaluation_mode"] = evaluation_mode
    return cfg


def evaluate(
    activity: str,
    facts: dict[str, Any],
    config: dict[str, Any] | None = None,
    include_evidence: bool = True,
) -> dict[str, Any]:
    """Evaluate one activity over all (or the selected) source profiles."""
    res = evaluate_activity(activity, facts, config)
    res["spec_version"] = SPEC_VERSION
    return with_evidence(res) if include_evidence else res


def evaluate_source_profile(
    profile_id: str,
    facts: dict[str, Any],
    config: dict[str, Any] | None = None,
    include_evidence: bool = True,
) -> dict[str, Any]:
    """Evaluate one source profile (``<activity>::<work>::<edition>::<layer>``)."""
    cfg = CONFIG if config is None else config
    if profile_id not in PROFILES:
        return engine.result("INVALID_INPUT", "UNKNOWN_PROFILE", valid=False)
    ce = validate_config(cfg)
    if ce:
        return engine.result("INVALID_INPUT", "INVALID_CONFIG", valid=False, errors=ce)
    fe = validate_facts(facts)
    if fe:
        return engine.result("INVALID_INPUT", "INVALID_FACTS", valid=False, errors=fe)
    res = evaluate_profile(profile_id, facts, cfg)
    res["spec_version"] = SPEC_VERSION
    return with_evidence(res) if include_evidence else res


def list_activities() -> list[dict[str, Any]]:
    """Activities in spec order (priorities first) with their complete profiles."""
    return [
        {
            "activity_id": a["activity_id"],
            "priority": a["priority"],
            "griha_pravesh_subtype": a["griha_pravesh_subtype"],
            "required_inputs_executable": a["required_inputs_executable"],
            "complete_profile_ids": a["complete_profile_ids"],
        }
        for a in SPEC["activities"]
    ]


def list_profiles(activity: str) -> list[str]:
    """Source-profile ids of one activity (sorted, as the engine evaluates them)."""
    return sorted(PROFILES_OF.get(activity, []))


def profile_variant_groups(profile_id: str) -> list[dict[str, Any]]:
    """Every variant group of a profile with its selectable options."""
    return [variant_group_info(g) for g in PROFILES[profile_id]["variant_group_ids"]]
