import json,sys
d=json.load(open('rules.json'))
for a in sys.argv[1:]:
  for r in d[a]['rules']:
    if r.get('source_activity_pair_support')=='unresolved':print(r['id'],'|',r['factor'],'|',r['citation'][:70],'| scan',r.get('scan_pages'),'|',r['quote'][:40],'|',r['interpretation'][:170])
