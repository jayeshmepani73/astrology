import json,sys
g=json.load(open('pass8_work/gap_p1.json'))
R=json.load(open('rules.json'));byid={r['id']:r for v in R.values() for r in v['rules']}
for x in g:
  if x['work'] in sys.argv[1:]:
    r=byid[x['record']]
    print(x['record'],'|',x['category'],'|',x['factor'],'|',x['blocker_code'],'|',x['why_not_executed'],'|',x['location']['citation'],'|',r.get('local_copy'))
    print('   Q:',x['quote'][:220]);print('   T:',x['text'][:330])
