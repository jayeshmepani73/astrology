import re,html
from lib8 import P
B='sources/pass5/gretil_zip/1_sanskr/'
def lines(lc):
    t=open(P/lc,encoding='utf-8',errors='replace').read();t=html.unescape(re.sub(r'<[^>]+>','\n',t))
    return [l.strip() for l in t.splitlines() if l.strip()]
def units(lc):
    out={};order=[]
    if 'brahmp' in lc:
        buf=[]
        for l in lines(lc):
            m=re.search(r'//\s*(BrP_[\d.]+)\s*//\s*$',l)
            if m:buf.append(l[:m.start()]);k=m.group(1);out[k]=' '.join(buf);order.append(k);buf=[]
            else:buf.append(l)
        return [(k,out[k]) for k in order]
    for l in lines(lc):
        m=re.match(r'^(\d+,\d+\.\d+|\d\.\d+\.\d+)([a-f]?)\s+(.*)$',l)
        if not m:continue
        k=m.group(1)
        if k not in out:out[k]=[];order.append(k)
        out[k].append(m.group(3))
    return [(k,' '.join(out[k])) for k in order]
