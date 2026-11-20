import sys,lib8
R=lib8.load('rules.json');k=sys.argv[1]
for a in R:
    for r in R[a]['rules']:
        if k in (r.get('source_work') or '')+(r.get('citation') or '')[:40] and r.get('record_type')!='source_bundle':print(a,r['id'],r['citation'][:38],r['factor'],'|',r['quote'][:40])
