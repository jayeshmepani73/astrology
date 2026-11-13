"""PASS7D step for architecture/pair_support_tags.json (architecture file, not a research input).
Deterministic: reads the PASS4C+7C tag file from the 2026-11-13 backup plus frozen_pass7d/rules.json and writes
the PASS7D mirror. Re-running gives byte-identical output.
 - the 6 PASS7D pair-tag changes are applied with the 7D basis/quote as evidence;
 - the 'unresolved' list becomes exactly the 7D records whose value is 'unresolved' (18);
 - the 18 PASS7C adjacent-verse tags get evidence_tier ADJACENT_VERSE_BLOCK_TOPIC (switch include_adjacent_verse_tags)."""
import json, hashlib
from pathlib import Path
A = Path(__file__).resolve().parent.parent
BK = A.parent / 'architecture_pass4c_backup_20261113' / 'pair_support_tags.json'
F7D = A / 'frozen_pass7d'
raw = {r['id']: r for a in json.loads((F7D / 'rules.json').read_text()).values() for r in a['rules']}
d = json.loads(BK.read_text())
CHANGED = ['GRIHA_PRAVESH_AFTER_TRAVEL-002', 'GRIHA_PRAVESH_NEW-002-P3C01', 'GRIHA_PRAVESH_NEW-002-P3C02', 'JATAKARMA-004-P3C01', 'JATAKARMA-004-P3C02', 'JATAKARMA-004-P3C03']
ADJ_TIER = 'ADJACENT_VERSE_BLOCK_TOPIC'
rules_sha = hashlib.sha256((F7D / 'rules.json').read_bytes()).hexdigest()
TAGGED_BY = 'PASS7D (frozen_pass7d/rules.json sha256 %s; PASS7D_REPORT.md "Pair-tag changes: 6")' % rules_sha[:16]
for rid in CHANGED:
    r = raw[rid]; prev = d['tags'].get(rid, {}).get('value') or ('unresolved' if rid in d['unresolved'] else None)
    ev = 'PASS7D basis: %s | 7D source quote: %s' % (r['source_activity_pair_support_basis'], r.get('pass7d_source_quote') or r.get('quote'))
    if r.get('pass7d_previous_activity'): ev += ' | moved by PASS7D from activity %s' % r['pass7d_previous_activity']
    d['tags'][rid] = {'value': r['source_activity_pair_support'], 'evidence': ev, 'tagged_by': TAGGED_BY, 'previous_value': prev, 'changed_in': 'PASS7D'}
    d['unresolved'].pop(rid, None)
U7D = sorted(i for i, r in raw.items() if r.get('source_activity_pair_support') == 'unresolved')
assert sorted(d['unresolved']) == U7D, (sorted(d['unresolved']), U7D)
for rid in U7D: d['unresolved'][rid]['pass7d_status'] = 'still unresolved in frozen_pass7d/rules.json (value "unresolved"); not deciding'
ADJ = sorted(i for i, r in raw.items() if 'adjacent verse' in (r.get('source_activity_pair_support_basis') or ''))
assert len(ADJ) == 18
for rid in ADJ: d['tags'][rid]['evidence_tier'] = ADJ_TIER
d['tags'] = dict(sorted(d['tags'].items())); d['unresolved'] = dict(sorted(d['unresolved'].items()))
d['version'] = '4.0.0-pass7d'
d['policy'] += (' PASS7D (frozen_pass7d/, relayed by J 2026-11-13): the frozen 7D corpus now carries a pair-support value on every active record; this file MIRRORS those values '
  '(validate.py fails on any difference, TAG_DIFFERS_FROM_FROZEN_PASS7D). 6 tags changed in 7D (changed_in=PASS7D, previous_value kept). The unresolved list equals the 18 records whose 7D value is "unresolved"; they never decide. '
  'The 18 PASS7C tags resting on an adjacent verse of the same block carry evidence_tier=ADJACENT_VERSE_BLOCK_TOPIC; they decide by default and stop deciding when include_adjacent_verse_tags=false (14 direct_activity; 4 contextual_activity are non-resolving either way).')
d['provenance']['pass7d'] = {'frozen_manifest': 'frozen_pass7d/FROZEN_PASS7D_MANIFEST.json', 'frozen_manifest_sha256': hashlib.sha256((F7D / 'FROZEN_PASS7D_MANIFEST.json').read_bytes()).hexdigest(),
  'rules_sha256': rules_sha, 'changed_tags': CHANGED, 'still_unresolved': len(U7D), 'adjacent_verse_tier_records': ADJ}
(A / 'pair_support_tags.json').write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print('tags', len(d['tags']), 'unresolved', len(d['unresolved']))
