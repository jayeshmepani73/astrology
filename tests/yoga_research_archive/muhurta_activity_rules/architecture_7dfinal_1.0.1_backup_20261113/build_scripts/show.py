import sys
from common import *
act=sys.argv[1];maxn=int(sys.argv[2]);only=sys.argv[3] if len(sys.argv)>3 else None
prof=collections.defaultdict(list)
for r in RAW[act]['rules']:
    if active(r):prof[profile_id(r)].append(r)
for k,rs in sorted(prof.items(),key=lambda x:len(x[1])):
    sel=[r for r in rs if r['factor'] not in NON_SELECTION and support_class(r).startswith(('DIRECT','LEGACY'))]
    if len(sel)>maxn or (only and only not in k):continue
    print('##',k.split('::',1)[1],len(sel),'/',len(rs))
    for r in rs:
        tag='' if r in sel else '  (nonsel/nonres)'
        print(f" {r['id']}|{r['status']}|{r['factor']}|{(r.get('source_activity_pair_support') or '-')[:12]}|{r['citation'][-28:]}|{r['interpretation'][:330]}{tag}{' DNI' if r.get('do_not_implement') else ''}")
