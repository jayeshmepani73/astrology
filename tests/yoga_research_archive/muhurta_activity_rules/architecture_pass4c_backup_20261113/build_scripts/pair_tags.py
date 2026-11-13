"""PASS4B apply path for source_activity_pair_support tags (J decision 4, relayed by J).
Untagged records are NOT activity-deciding until a tag lands here. Tags are applied from
architecture/pair_support_tags.json only (never from PASS7B research files directly)."""
import json
from pathlib import Path
TAG_FILE=Path(__file__).resolve().parent.parent/'pair_support_tags.json'
def known_vocabulary(raw_all):
    return sorted({r.get('source_activity_pair_support') for r in raw_all.values() if r.get('source_activity_pair_support') is not None})
def load_tags(path=TAG_FILE):
    d=json.loads(Path(path).read_text())
    if not isinstance(d,dict) or d.get('kind')!='pair_support_tags' or not isinstance(d.get('tags'),dict):raise ValueError('MALFORMED_TAG_FILE')
    return d
def validate_tags(d,raw_all):
    """Returns list of errors (empty = OK). A tag must name an existing record that is untagged in the
    frozen corpus, and its value must be in the frozen corpus vocabulary."""
    vocab=set(known_vocabulary(raw_all));errs=[]
    for rid,t in d['tags'].items():
        if rid not in raw_all:errs.append(('UNKNOWN_RECORD',rid));continue
        if raw_all[rid].get('source_activity_pair_support') is not None:errs.append(('ALREADY_TAGGED_IN_FROZEN_CORPUS',rid));continue
        if not isinstance(t,dict) or set(t)-{'value','evidence','tagged_by'} or 'value' not in t:errs.append(('MALFORMED_TAG',rid));continue
        if t['value'] not in vocab:errs.append(('VALUE_NOT_IN_VOCABULARY',rid))
        if not isinstance(t.get('evidence'),str) or not t['evidence'].strip():errs.append(('EVIDENCE_MISSING',rid))
    un=d.get('unresolved',{})
    if not isinstance(un,dict):errs.append(('MALFORMED_UNRESOLVED',None));return errs
    for rid,u in un.items():
        if rid not in raw_all:errs.append(('UNKNOWN_RECORD',rid))
        elif raw_all[rid].get('source_activity_pair_support') is not None:errs.append(('ALREADY_TAGGED_IN_FROZEN_CORPUS',rid))
        if rid in d['tags']:errs.append(('TAGGED_AND_UNRESOLVED',rid))
        if not isinstance(u,dict) or not (u.get('reason') or '').strip():errs.append(('UNRESOLVED_REASON_MISSING',rid))
    return errs
def effective_pair_support(r,tags,unresolved=None):
    """Frozen value if present; else applied tag value; else None (untagged -> not deciding)."""
    v=r.get('source_activity_pair_support')
    if v is not None:return v,'FROZEN_CORPUS'
    t=tags.get(r['id'])
    if t:return t['value'],'PAIR_SUPPORT_TAG_FILE'
    if r['id'] in (unresolved or {}):return None,'PASS7B_UNRESOLVED'
    return None,'UNTAGGED'
