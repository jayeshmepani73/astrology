"""Validate pass7c decision modules (and optionally apply). Usage: python3 apply7c.py [--apply] mod1 mod2 ..."""
import sys,json,importlib
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'pass7c_work'))
import lib7c as L
def load(mods):
    for m in mods:importlib.import_module(m)
    return L.DEC
def check(D,R):
    bad=[]
    for i,x in D.items():
        if i not in R:bad.append((i,'no such record'));continue
        r=R[i]
        if r.get('source_activity_pair_support')!='unresolved':bad.append((i,'not unresolved'))
        if x['tag']=='unresolved':
            if not x['reason']:bad.append((i,'no reason'))
            continue
        if not x['q'] or not L.found(x['q'],x['lc']):bad.append((i,'quote not found',x['q']))
        if x['ev'] and not L.found(x['ev'],x['evlc']):bad.append((i,'evidence not found',x['ev']))
        if x['lc']==L.MC:
            import re,mc as M
            mm=re.match(r'MC (\d+)\.(\d+)(?:[–-](\d+))?',x['loc'])
            if not mm:bad.append((i,'MC loc unparsed',x['loc']))
            else:
                c,a=int(mm[1]),int(mm[2]);b2=int(mm[3] or a)
                txt='\n'.join(M.raw(c,a,b2))
                if L.norm(x['q']).replace(' ','') not in L.norm(txt).replace(' ',''):bad.append((i,'quote not in cited verse',x['loc'],x['q']))
        if x['kind'] not in('VQ','TRANSCRIBED'):bad.append((i,'kind'))
        if r['quote'].strip() and not L.found(r['quote'],x['lc']) and x['kind']=='VQ':
            pass
    return bad
if __name__=='__main__':
    mods=[a for a in sys.argv[1:] if not a.startswith('--')]
    d=json.loads((P/'rules.json').read_text());R={r['id']:r for v in d.values() for r in v['rules']}
    D=load(mods);b=check(D,R);print(len(D),'decisions',len(b),'problems')
    for x in b:print(' ',x)
