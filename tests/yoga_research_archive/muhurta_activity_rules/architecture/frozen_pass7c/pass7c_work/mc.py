import re
from pathlib import Path
P=Path(__file__).resolve().parent.parent
LC='sources/pass6/typed/mc_raw.txt'
DV=str.maketrans('०१२३४५६७८९','0123456789')
def load():
    ch=0;V={};buf=[]
    for line in (P/LC).read_text().splitlines():
        m=re.match(r'==\s*\S+प्रकरणम्\s*(\S+)\s*==',line)
        if m:ch=int(m.group(1).translate(DV));buf=[];continue
        t=line.lstrip(':;').strip()
        if not t or t.startswith('अथ') and 'प्रकरण' in t:continue
        buf.append(t)
        m=re.search(r'([०-९]+)\s*$',t)
        if m and ch:
            n=int(m.group(1).translate(DV))
            last=max([k[1] for k in V if k[0]==ch] or [0])
            if last<n<=last+3:V.setdefault((ch,n),[]).extend(buf);buf=[]
    return V
V=load()
def verses(cit):
    m=re.search(r'MC\s*[^\d\s]*?(\d+)\.([\d–\-,]+)',cit)
    if not m:return None
    c=int(m.group(1));ns=[]
    for part in m.group(2).strip(',').split(','):
        if not part:continue
        a,_,b=part.replace('–','-').partition('-')
        try:ns+=list(range(int(a),int(b or a)+1))
        except ValueError:pass
    return [(c,n,V.get((c,n))) for n in ns]
if __name__=='__main__':
    print(len(V));print(verses('MC 6.55–58'))
def raw(c,a,b=None):
    b=b or a
    out=[]
    for n in range(a,b+1):out+=V.get((c,n)) or ['<%d.%d missing>'%(c,n)]
    return out
