# Round pt200u — table cell overlap + Gochara chart → v2.0.0-test12 (2026-11-06 Asia/Calcutta)

## Root cause
`DataTableCard` set `dataRowMaxHeight: 96` with `TextOverflow.visible`. Multi-line cells
(Bhrigu “Links to natal planets” / “Effect”, Vimshopaka nested “Bala”) wrapped past 96px
and painted over the next row on phones.

## Fix
- Shared widget `lib/ui/astro/widgets/cards.dart` (`DataTableCard`): unbounded
  `dataRowMaxHeight`, `_MultiLineCell` Column for newlines, stacked key-value cards when
  ≥4 cols on narrow phones / ≥5 cols always.
- `vimshopakaVisuals`: total Bala summary + per-planet varga tables (no nested map dump).
- Overlap regression: `test/ui/table_cell_overlap_test.dart` (8 tests).

## Transit / Gochara findability
**Exact path:** Kundli hub grid → tap **Transits** tile (compass / explore icon) →
`TransitScreen` titled “Transits · Gochara” → **first/default tab label: `Gochara chart`**
(North/South + D1/D9 `LiveTransitOverlay`). Remaining tabs are the transit reports.

## Commits since test11 (`a8ae144`)
```
f19a169 Update kundli hub golden for Transits Gochara caption
261db8b Transits hub tile opens Gochara chart as first tab
afbb2a4 Fix table cell text overlap: unbounded row height + stacked phone layout
```

## Tests
- Full suite: **1810** passed / **32** skipped
- Natal report parity: **passed** (byte-identical vs astro733 backup)
- BARE_ALL: **0**/163 failures
- Table overlap suite: **8** passed
- format / analyze: clean

## Screenshots
`/workspace/research/screenshots_test12/` — **225** PNGs
