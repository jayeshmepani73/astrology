"""Devanagari sweep helper: hits of dkw.DKW regexes in local text files; prints counts and 'अथ'-heading hits."""
import re,sys
sys.path.insert(0,'pass8_work')
from dkw import DKW,TIME
def lines(files):
    out=[]
    for f in files:
        for i,l in enumerate(open(f,errors='ignore').read().split('\n')):out.append((f,i+1,l))
    return out
def hits(L,rx,time=False):
    return [(f,n,l) for f,n,l in L if re.search(rx,l) and (not time or re.search(TIME,l))]
if __name__=='__main__':
    files=sys.argv[2].split(',');acts=sys.argv[1].split(',')
    L=lines(files)
    for a in acts:
        h=hits(L,DKW[a]);hd=[x for x in h if 'अथ' in x[2]]
        print('==',a,len(h),'heads',len(hd))
        for f,n,l in hd[:8]:print('   ',f.split('/')[-1][:18],n,l.strip()[:90])
