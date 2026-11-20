import lib8,json,re,collections
v=lib8.mc_verses();R=lib8.load('rules.json')
cov=collections.defaultdict(set)
def rng(s):
    out=[]
    for m in re.finditer(r'(\d+)\.(\d+)(?:\s*[–-]\s*(\d+))?',s):
        c=int(m[1]);a=int(m[2]);b=int(m[3] or a)
        if b<a or b-a>15:b=a
        out+= [(c,x) for x in range(a,b+1)]
    return out
for a,x in R.items():
    for r in x['rules']:
        sw=r['source_work']
        if not (sw.startswith('Muhurta Chintamani') or 'MC' in r['citation'][:4]):continue
        for cv in rng(r['citation']):cov[cv].add((a,r['id']))
        q=lib8.norm(r.get('quote','')).replace(' ','')
        if len(q)>=8:
            for (c,n,t) in v:
                if q[:40] in lib8.norm(t).replace(' ','').replace('/',''):cov[(c,n)].add((a,r['id']))
unc=[(c,n,t) for c,n,t in v if (c,n) not in cov]
print(len(v),'covered',len(v)-len(unc),'uncovered',len(unc))
print(collections.Counter(c for c,n,t in unc))
json.dump(dict(uncovered=[dict(ch=c,v=n,text=t) for c,n,t in unc],covered={'%d.%d'%k:sorted(s) for k,s in cov.items()}),open('mc_coverage.json','w'),ensure_ascii=False,indent=1)
