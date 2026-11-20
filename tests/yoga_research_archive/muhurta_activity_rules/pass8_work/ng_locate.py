import json,sys,os,lib8
sys.path.insert(0,'pass8_work')
S=json.load(open('pass8_work/ng_ext_scan.json'));R=json.load(open('rules.json'))
idx={r['id']:r for v in R.values() for r in v['rules']}
files=[]
for root,_,fs in os.walk('sources'):
    for f in fs:
        if f.endswith(('.txt','.json')) and os.path.getsize(os.path.join(root,f))<60_000_000: files.append(os.path.join(root,f))
cache={}
def T(f):
    if f not in cache:
        try:t=lib8.norm(open(f,errors='ignore').read())
        except Exception:t=''
        cache[f]=(t.replace(' ',''))
    return cache[f]
res={}
for o in S:
    if o['ok']:continue
    q=idx[o['id']]['quote'] or ''
    qn=lib8.norm(q).replace(' ','')
    if len(qn)<6: res[o['id']]=None;continue
    hit=[f for f in files if qn in T(f)]
    res[o['id']]=hit[:4]
    print(o['id'],hit[:3])
json.dump(res,open('pass8_work/ng_locate.json','w'),ensure_ascii=False,indent=0)
