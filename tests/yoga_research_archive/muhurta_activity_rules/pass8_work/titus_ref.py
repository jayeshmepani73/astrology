import re,unicodedata,lib8
from lib8 import P
def strip(x):
    x=lib8.translit(x);d=unicodedata.normalize('NFD',x)
    return unicodedata.normalize('NFC',re.sub('[\u0300\u0301\u0302\u030d\u0331]','',d))
def sents(lc):
    L=open(P/lc,encoding='utf-8').read().splitlines()
    unit=next((u for u in ('Sentence','Sutra','Verse') if any(l.startswith(u+':') for l in L)),'Verse')
    cur={};out=[];open_=False
    for i,l in enumerate(L,1):
        m=re.match(r'^([A-Z][a-z]+): (\S+)',l)
        if l.startswith('=== PAGE') or l.startswith('This text is part'):open_=False;continue
        if m and not l.startswith(unit+':'):
            open_=False;k=m.group(1);cur[k]=m.group(2)
            keys=list(cur)
            for kk in keys[keys.index(k)+1:]:cur.pop(kk)
        elif l.startswith(unit+':'):
            if unit!='Sentence':cur[unit]=l.split()[1]
            txt=re.sub(r'^\S+:\s+\S+\s+','',l) if unit!='Sentence' else l[9:].strip()
            out.append([i,'.'.join(v for k,v in cur.items() if k not in('Text','Divisions')),txt]);open_=True
        elif open_ and l.strip():out[-1][2]+=' '+l.strip()
    return [tuple(x) for x in out]
def find(lc,pat,ctx=0):
    S=sents(lc);T=[strip(s[2]) for s in S];r=[]
    for j,t in enumerate(T):
        if re.search(pat,t):r.append([(S[k][0],S[k][1],S[k][2]) for k in range(max(0,j-ctx),min(len(S),j+ctx+1))])
    return r
