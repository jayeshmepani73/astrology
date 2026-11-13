"""Pair-support tags (J decision 4, relayed by J). PASS7D: the frozen 7D corpus carries a value on every active
record; architecture/pair_support_tags.json mirrors the values that were added after frozen_pass7 (PASS7B/7C/7D)
and must equal the frozen 7D value. 'unresolved' (7D value) never decides. evidence_tier ADJACENT_VERSE_BLOCK_TOPIC
marks the 18 PASS7C adjacent-verse tags (switch include_adjacent_verse_tags)."""
import json
from pathlib import Path
TAG_FILE=Path(__file__).resolve().parent.parent/'pair_support_tags.json'
UNRESOLVED_VALUE='unresolved'
ADJ_TIER='ADJACENT_VERSE_BLOCK_TOPIC'
TAG_KEYS={'value','evidence','tagged_by','evidence_tier','previous_value','changed_in'}
def known_vocabulary(raw_all):
    return sorted({r.get('source_activity_pair_support') for r in raw_all.values() if r.get('source_activity_pair_support') not in (None,UNRESOLVED_VALUE)})
def load_tags(path=TAG_FILE):
    d=json.loads(Path(path).read_text())
    if not isinstance(d,dict) or d.get('kind')!='pair_support_tags' or not isinstance(d.get('tags'),dict):raise ValueError('MALFORMED_TAG_FILE')
    return d
def validate_tags(d,raw_all):
    """Returns list of errors (empty = OK)."""
    vocab=set(known_vocabulary(raw_all));errs=[]
    for rid,t in d['tags'].items():
        if rid not in raw_all:errs.append(('UNKNOWN_RECORD',rid));continue
        if not isinstance(t,dict) or set(t)-TAG_KEYS or 'value' not in t:errs.append(('MALFORMED_TAG',rid));continue
        if t['value'] not in vocab:errs.append(('VALUE_NOT_IN_VOCABULARY',rid))
        if t['value']!=raw_all[rid].get('source_activity_pair_support'):errs.append(('TAG_DIFFERS_FROM_FROZEN_PASS7D',rid))
        if not isinstance(t.get('evidence'),str) or not t['evidence'].strip():errs.append(('EVIDENCE_MISSING',rid))
        if 'evidence_tier' in t and t['evidence_tier']!=ADJ_TIER:errs.append(('UNKNOWN_EVIDENCE_TIER',rid))
    un=d.get('unresolved',{})
    if not isinstance(un,dict):errs.append(('MALFORMED_UNRESOLVED',None));return errs
    for rid,u in un.items():
        if rid not in raw_all:errs.append(('UNKNOWN_RECORD',rid))
        elif raw_all[rid].get('source_activity_pair_support')!=UNRESOLVED_VALUE:errs.append(('UNRESOLVED_BUT_TAGGED_IN_FROZEN_PASS7D',rid))
        if rid in d['tags']:errs.append(('TAGGED_AND_UNRESOLVED',rid))
        if not isinstance(u,dict) or not (u.get('reason') or '').strip():errs.append(('UNRESOLVED_REASON_MISSING',rid))
    want=sorted(i for i,r in raw_all.items() if r.get('source_activity_pair_support')==UNRESOLVED_VALUE)
    if sorted(un)!=want:errs.append(('UNRESOLVED_LIST_DIFFERS_FROM_FROZEN_PASS7D',sorted(set(un)^set(want))))
    return errs
def effective_pair_support(r,tags,unresolved=None):
    """(value, origin). 7D value 'unresolved' -> (None,'PASS7D_UNRESOLVED'); missing -> (None,'UNTAGGED')."""
    v=r.get('source_activity_pair_support')
    if v==UNRESOLVED_VALUE:return None,'PASS7D_UNRESOLVED'
    if v is None:return None,'UNTAGGED'
    return v,('FROZEN_PASS7D_CORPUS_MIRRORED_IN_TAG_FILE' if r['id'] in tags else 'FROZEN_PASS7D_CORPUS')
def evidence_tier(r,tags):
    return (tags.get(r['id']) or {}).get('evidence_tier')
