import json,sys,re
sys.path.insert(0,'pass7c_work');import mc,lib7c as L
for m in 'd1_vivah d2_simant d3_griha d4_travel d5_sagai_chhathi'.split():__import__(m)
for m in sys.argv[2:]:__import__(m)
d=json.load(open('rules.json'));src=sys.argv[1]
for a,v in d.items():
  for r in v['rules']:
    if r.get('source_activity_pair_support')!='unresolved' or r['id'] in L.DEC:continue
    if not re.match(src,r['citation']):continue
    print('###',r['id'],'|',r['factor'],'|',r['citation'][:90],'| Q:',r['quote'][:60])
    print('   I:',r['interpretation'][:200])
    if r['citation'].startswith('MC'):
      for c,n,Lx in (mc.verses(r['citation']) or []):print('   MC%d.%d:'%(c,n),' / '.join(Lx or ['<none>']))
