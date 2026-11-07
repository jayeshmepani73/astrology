# Exhaustive architecture paths (T3 engineering)

Predicate paths P07–P14 partition supported operators; P15–P26 classify effects and completeness; they are not scripture precedence. All reasons are collected.

| Path | Condition | Status | Valid | Action |
|---|---|---|---|---|
| P01 | Malformed schema or semantic range/type | INVALID_INPUT | false | Collect every validation diagnostic; no religious evaluation. |
| P02 | Unknown activity identifier or invalid tradition option | INVALID_INPUT | false | No silent alias or modern-rite mapping. |
| P03 | Activity known, no records/cells U | UNKNOWN | null | Emit factor gap for every requested factor, including Chhathi. |
| P04 | Source profile not selected | NOT_SELECTED | null | Retain rejected selection reason; do not report no source as permission. |
| P05 | O/W record or unformalized selected record | UNKNOWN | null | Preserve raw record; no arbitrary prose evaluation. |
| P06 | Predicate input absent or explicitly unknown | UNKNOWN | null | Do not substitute zero, empty string, false or defaults. |
| P07 | MEMBER true | MATCH | null | Predicate truth only; effect separate. |
| P08 | MEMBER false | NO_MATCH | null | False predicate is not global allow. |
| P09 | ANY has true and unknown | MATCH | null | All child reasons retained; true disjunction independent of unknown child. |
| P10 | ANY no true; at least one unknown | UNKNOWN | null | Do not collapse unknown to false. |
| P11 | ANY all false | NO_MATCH | null | All categorical alternatives excluded. |
| P12 | ALL has false and unknown | NO_MATCH | null | All child reasons retained; false conjunction independent of unknown child. |
| P13 | ALL no false; at least one unknown | UNKNOWN | null | Cannot assert all requirements. |
| P14 | ALL all true | MATCH | null | All conjuncts known. |
| P15 | Complete forbid clause MATCH | FORBID | false | Local prohibition established; all activity gaps remain. |
| P16 | Complete forbid clause NO_MATCH | PASS | true | Passes this prohibition check only. |
| P17 | Partial record has matching prohibition | UNKNOWN | null | known_forbid=true retained; unresolved residual not dropped. |
| P18 | WITH and evidenced exact cancellation target + predicate known true | CANCELLED | null | Retain original signal and reason edge; never erase unrelated conditions. |
| P19 | WITH exception target/predicate unknown | UNKNOWN | null | Record pending exception; do not cancel any target. |
| P20 | WITHOUT cancellation candidate | NOT_APPLIED_MODE | null | Still report existence and unresolved scope; formation exclusions run. |
| P21 | Opposed sourced effects proven for same selected target/scope | CONFLICT | null | No union/intersection/priority invented; preserve both chains. |
| P22 | Known conflict candidate but not all predicates/scope resolved | UNKNOWN | null | Emit pending_conflict; not false assertion of realized contradiction. |
| P23 | Complete applicable domain, all requirements satisfied, no unknowns/conflicts | ALLOW | true | Reserved architecture path; unreachable for current incomplete activity corpus. |
| P24 | Complete applicable domain, prohibition survives all scoped exceptions | FORBID | false | Reserved full-activity path; current record gaps prevent it. |
| P25 | Domain applicability proven false | NOT_APPLICABLE | null | Not equivalent to missing input or source-profile exclusion. |
| P26 | Any remaining full-activity gap | UNKNOWN | null | Include known forbids, local passes, unresolved variants, missing factors. |
| P27 | Compare modes identical | UNCHANGED | null | No equality-as-proof that cancellations do not exist. |
| P28 | Compare modes different | DIFFERENT | null | Explain exact evidenced edges or unresolved-mode diagnostics; no ranking. |

## Per-rule appendix

See RULE_APPENDIX.md for all 214 source records, including partial and unresolved paths. No complete activity approval is enabled.
