# Pass4 report

2026-11-07 09:44 IST

```json

{
  "activities": 59,
  "activity_records": 1228,
  "pass3_baseline_records": 1173,
  "existing_ids_retained": 1173,
  "new_evidence_records": 45,
  "new_split_children": 10,
  "new_records": 55,
  "changed_existing_records": 223,
  "record_change_events_pass4": 278,
  "source_bundle_parents_total": 126,
  "precedence_exception_edges": 25,
  "source_activity_cells": 87,
  "scan_supported_source_activity_cells": 56,
  "full_activity_certificates": 0,
  "blocker_summary": {
    "research_items": 599,
    "implementation_items": 11,
    "total_items": 610,
    "by_activity_research_only": {
      "sagai_vagdana": {
        "not found": 42,
        "partial": 7,
        "unstated in the sources": 2,
        "resolved": 0
      },
      "simantonnayana": {
        "partial": 62,
        "not found": 32,
        "unstated in the sources": 7,
        "resolved": 2
      },
      "chhathi_shashthi_puja": {
        "partial": 16,
        "not found": 39,
        "unstated in the sources": 9,
        "resolved": 0
      },
      "griha_pravesh_new": {
        "partial": 48,
        "not found": 31,
        "unstated in the sources": 19,
        "resolved": 1
      },
      "griha_pravesh_old": {
        "not found": 43,
        "partial": 8,
        "unstated in the sources": 2,
        "resolved": 0
      },
      "griha_pravesh_after_travel": {
        "not found": 44,
        "partial": 6,
        "resolved": 0,
        "unstated in the sources": 0
      },
      "vivah": {
        "partial": 45,
        "not found": 30,
        "unstated in the sources": 21,
        "resolved": 2
      },
      "travel": {
        "partial": 34,
        "not found": 39,
        "unstated in the sources": 8,
        "resolved": 0
      }
    },
    "research_status_counts": {
      "not found": 300,
      "partial": 226,
      "unstated in the sources": 68,
      "resolved": 5
    },
    "implementation_status_counts": {
      "partial": 11
    }
  }
}

```

## Rule Architect impacts

-Exact frozen input:599 research +11 implementation =610 mapped IDs. Input files unchanged. Every blocker maps status/evidence IDs, with bounded meaning of not found/unstated.

-All1173 old IDs retained. New IDs append;10 split children use-P4Cnn. Newly non-executable parents: SIMANTONNAYANA-011, GRIHA_PRAVESH_NEW-007-C03, VIVAH-003-C04. Nested source-bundle traversal required.

-Do not clear full-activity blockers from a resolved local source-question row. Full certificates remain NULL. Implementation adapters remain partial and were not edited.

-TRAVEL-004-P3C02 corrected: urgent parigha crossing retains shula exclusion, not a shula waiver. Same-day royal waiver is a DIFFERENT guarded branch.

-Only edge target selectors may be cancelled. Moon cancellation does not remove lagna-lord clause; Venus6 exception does not automatically include combustion.

-Ganapati claimed1910 typed and1885 scan remain distinct; Piyushadhara/Pitambara layers must remain distinguishable. Historical category prescriptions are source evidence, not operational caste recommendations.

-Application contracts are evidence strings/guards, not production AST or astronomical endpoint algorithms. source_excerpt_evidence and scoped_lookup_evidence types explicitly prevent unresolved/composite readings being falsely certified atomic.

## Remaining work

No full activity classified. Source-local silence is bounded to reviewed passages, not all texts. Unread witnesses/ambiguous endpoints, strength thresholds, star-cross-reference guards and conflicting authority interpretations remain open. Regional presets unchanged/partial;18 window witnesses retained.
