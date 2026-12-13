"""REV4C separate step: apply frozen REV7C pair-support tags (architecture/frozen_rev7c, hash-checked)
to architecture/pair_support_tags.json. Reads only the frozen copy, never the research dir.
Only records listed as REV7B-unresolved are touched; REV7B tags must agree; any other difference aborts."""
import json,hashlib
from pathlib import Path
A=Path(__file__).resolve().parent.parent;F=A/'frozen_rev7c';K='source_activity_pair_support'
MAN=json.loads((F/'FROZEN_REV7C_MANIFEST.json').read_text())
for rel,m in MAN['files'].items():
    assert hashlib.sha256((F/rel).read_bytes()).hexdigest()==m['sha256'],('FROZEN_REV7C_DRIFT',rel)
def recs(p):
    R=json.loads(Path(p).read_text());return {r['id']:r for a in R.values() if isinstance(a,dict) and 'rules' in a for r in a['rules']}
old=recs(A/'frozen_rev7/rules.json');new=recs(F/'rules.json')
T=json.loads((A/'pair_support_tags.json').read_text())
if T['version'].endswith('rev7c'):raise SystemExit('already applied')
assert set(old)==set(new)
for i in old:
    if old[i].get(K)!=new[i].get(K):
        assert i in T['unresolved'] or (i in T['tags'] and T['tags'][i]['value']==new[i][K]),('UNEXPECTED_TAG_CHANGE',i)
moved=0;kept=0
for i in sorted(list(T['unresolved'])):
    r=new[i];v=r.get(K)
    if v is None or v=='unresolved':
        T['unresolved'][i]={'reason':'REV7C re-read: still unresolved: '+(r.get('source_activity_pair_support_unresolved_reason') or r.get(K+'_basis') or 'no reason given'),'rev7b_reason':T['unresolved'][i].get('reason')};kept+=1;continue
    ev='REV7C (frozen_rev7c/rules.json, sha %s): basis: %s | pair evidence: %s | locator: %s'%(MAN['files']['rules.json']['sha256'][:12],r.get(K+'_basis'),r.get('rev7c_pair_evidence'),r.get('rev7c_quote_locator'))
    if r.get('rev7c_quote_conflict'):ev+=' | rev7c_quote_conflict: %s'%r['rev7c_quote_conflict']
    T['tags'][i]={'value':v,'evidence':ev,'tagged_by':'REV7C (research pass, frozen and hash-checked; applied by the rule specification REV4C separate step)'}
    del T['unresolved'][i];moved+=1
T['version']='4.0.0-rev4c-rev7c'
T['policy']+=' REV7C (frozen_rev7c/, applied as a separate REV4C step): %d of the 583 REV7B-unresolved records received tags from the frozen REV7C rules.json; %d remain unresolved (not deciding). Only direct_activity decides; other tag values are non-resolving.'%(moved,kept)
T.setdefault('provenance',{})
if isinstance(T['provenance'],dict):T['provenance']['rev7c']={'frozen_manifest':'frozen_rev7c/FROZEN_REV7C_MANIFEST.json','frozen_manifest_sha256':hashlib.sha256((F/'FROZEN_REV7C_MANIFEST.json').read_bytes()).hexdigest(),'moved_to_tags':moved,'still_unresolved':kept}
(A/'pair_support_tags.json').write_text(json.dumps(T,ensure_ascii=False,indent=1)+'\n')
print(moved,kept)
