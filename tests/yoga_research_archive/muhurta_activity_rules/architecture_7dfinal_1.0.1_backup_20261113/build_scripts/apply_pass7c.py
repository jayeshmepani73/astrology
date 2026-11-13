"""PASS4C separate step: apply frozen PASS7C pair-support tags (architecture/frozen_pass7c, hash-checked)
to architecture/pair_support_tags.json. Reads only the frozen copy, never the research dir.
Only records listed as PASS7B-unresolved are touched; PASS7B tags must agree; any other difference aborts."""
import json,hashlib
from pathlib import Path
A=Path(__file__).resolve().parent.parent;F=A/'frozen_pass7c';K='source_activity_pair_support'
MAN=json.loads((F/'FROZEN_PASS7C_MANIFEST.json').read_text())
for rel,m in MAN['files'].items():
    assert hashlib.sha256((F/rel).read_bytes()).hexdigest()==m['sha256'],('FROZEN_PASS7C_DRIFT',rel)
def recs(p):
    R=json.loads(Path(p).read_text());return {r['id']:r for a in R.values() if isinstance(a,dict) and 'rules' in a for r in a['rules']}
old=recs(A/'frozen_pass7/rules.json');new=recs(F/'rules.json')
T=json.loads((A/'pair_support_tags.json').read_text())
if T['version'].endswith('pass7c'):raise SystemExit('already applied')
assert set(old)==set(new)
for i in old:
    if old[i].get(K)!=new[i].get(K):
        assert i in T['unresolved'] or (i in T['tags'] and T['tags'][i]['value']==new[i][K]),('UNEXPECTED_TAG_CHANGE',i)
moved=0;kept=0
for i in sorted(list(T['unresolved'])):
    r=new[i];v=r.get(K)
    if v is None or v=='unresolved':
        T['unresolved'][i]={'reason':'PASS7C re-read: still unresolved: '+(r.get('source_activity_pair_support_unresolved_reason') or r.get(K+'_basis') or 'no reason given'),'pass7b_reason':T['unresolved'][i].get('reason')};kept+=1;continue
    ev='PASS7C (frozen_pass7c/rules.json, sha %s): basis: %s | pair evidence: %s | locator: %s'%(MAN['files']['rules.json']['sha256'][:12],r.get(K+'_basis'),r.get('pass7c_pair_evidence'),r.get('pass7c_quote_locator'))
    if r.get('pass7c_quote_conflict'):ev+=' | pass7c_quote_conflict: %s'%r['pass7c_quote_conflict']
    T['tags'][i]={'value':v,'evidence':ev,'tagged_by':'PASS7C (research pass, frozen and hash-checked; applied by Rule Architect PASS4C separate step)'}
    del T['unresolved'][i];moved+=1
T['version']='4.0.0-pass4c-pass7c'
T['policy']+=' PASS7C (frozen_pass7c/, applied as a separate PASS4C step): %d of the 583 PASS7B-unresolved records received tags from the frozen PASS7C rules.json; %d remain unresolved (not deciding). Only direct_activity decides; other tag values are non-resolving.'%(moved,kept)
T.setdefault('provenance',{})
if isinstance(T['provenance'],dict):T['provenance']['pass7c']={'frozen_manifest':'frozen_pass7c/FROZEN_PASS7C_MANIFEST.json','frozen_manifest_sha256':hashlib.sha256((F/'FROZEN_PASS7C_MANIFEST.json').read_bytes()).hexdigest(),'moved_to_tags':moved,'still_unresolved':kept}
(A/'pair_support_tags.json').write_text(json.dumps(T,ensure_ascii=False,indent=1)+'\n')
print(moved,kept)
