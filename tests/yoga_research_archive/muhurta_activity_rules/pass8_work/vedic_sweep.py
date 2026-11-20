import re,sys,lib8
from lib8 import P
sys.path.insert(0,str(P/'pass8_work'))
NAK=open(P/'pass8_work/ep_sweep.py').read().split("NAK=r'")[1].split("'\n")[0]
TIM=NAK+r'|āpūryamāṇ|pūrvapakṣ|udagayan|udagāyan|puṇyāh|puṇy[eaā]\w* nakṣatr|vasant|grīṣm|śarad|hemant|śiśir|varṣ[aā]su|uditasūry|prātar|sāyam|rātr'
def units(lc):
    t=open(P/lc,encoding='utf-8',errors='replace').read()
    if 'Sentence:' in t:
        U=[];pg=''
        for l in t.splitlines():
            if l.startswith('=== PAGE'):pg=l.split('/')[-1].split()[0]
            elif l.startswith('Sentence:'):U.append((pg,l[9:].strip()))
        return U
    U=[]
    for i,l in enumerate(t.splitlines()):
        if l.strip():
            m=re.search(r'\(([A-Za-z]+[_ ][\d.,\-:]+[a-z]?)\)\s*$|^(\S+?)/ ',l)
            U.append(((m.group(1) or m.group(2)) if m else 'L%d'%(i+1),l.replace('.',' ')))
    return U
