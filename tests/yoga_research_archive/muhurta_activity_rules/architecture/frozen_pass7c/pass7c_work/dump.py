import json,sys
sys.path.insert(0,'pass7c_work');import mc
d=json.load(open('rules.json'))
act=sys.argv[1];src=sys.argv[2] if len(sys.argv)>2 else None
for r in d[act]['rules']:
  if r.get('source_activity_pair_support')!='unresolved':continue
  if src and not r['citation'].startswith(src):continue
  print('###',r['id'],'|',r['factor'],'|',r['citation'][:100],'| Q:',r['quote'][:80],'| sf:',r.get('split_from'))
  print('   I:',r['interpretation'][:260])
  if r['citation'].startswith('MC'):
    vs=mc.verses(r['citation'])
    if vs:
      for c,n,L in vs:print('   MC%d.%d:'%(c,n),' / '.join(L or ['<none>']))
