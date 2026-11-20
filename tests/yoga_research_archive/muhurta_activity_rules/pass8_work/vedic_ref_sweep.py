import re,sys
from titus_ref import sents,strip
from vedic_narrow import NK
from vedic_sweep import TIM
def run(lc,show=True,maxp=30):
    S=sents(lc);T=[strip(s[2]) for s in S];res={}
    for a,k in NK.items():
        h=[i for i,t in enumerate(T) if re.search(k,t)]
        tm=[i for i in h if re.search(TIM,' '.join(T[max(0,i-3):i+4]))]
        res[a]=(h,tm)
        if show and h:
            print('#',a,len(h),len(tm))
            for i in h[:maxp]:print('   ',S[i][1],'T' if i in tm else ' ','|',T[i][:180])
    return S,T,res
if __name__=='__main__':
    for lc in sys.argv[1:]:print('##',lc);run(lc)
