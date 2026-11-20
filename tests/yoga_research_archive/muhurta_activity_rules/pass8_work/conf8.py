"""Pass-8 conflicts register (conflicts_pass8.json). Readings are verbatim record quotes, re-checked against local copies. Idempotent per conflict id."""
import json,sys
sys.path.insert(0,'pass8_work');import lib8
F='conflicts_pass8.json'
def add(cid,title,record_ids,note,exposed_by):
    A={r['id']:r for r in lib8.load('rules_pass8_additions.json')['records']}
    D=lib8.load(F,dict(revision='pass8',conflicts=[],notes='Pass-8 conflicts. Readings kept verbatim from the cited records; no winner, union or intersection imposed.'))
    D['conflicts']=[c for c in D['conflicts'] if c['id']!=cid]
    rd={}
    for i in record_ids:
        r=A[i];q=[r['quote']]+([r['context_quote']] if r.get('context_quote') else [])
        for x in q:assert lib8.found(x,r['local_copy']),(i,x)
        rd[i]=dict(citation=r['citation'],factor=r['factor'],source_work=r['source_work'],local_copy=r['local_copy'],verbatim=q,interpretation=r['interpretation'])
    D['conflicts'].append(dict(id=cid,status='UNRESOLVED',title=title,record_ids=record_ids,readings=rd,exposed_by=exposed_by,note=note))
    D['updated']=lib8.now();lib8.save(F,D);print('conflict',cid,len(record_ids))
