"""AP search: verses (label,text) from the GRETIL Agni Purana; usage: python3 apq.py REGEX [maxhits]"""
import re,sys
T=open('/workspace/research/muhurta_activity_rules/sources/pass5/gretil_txt/sa_agnipurANa.txt').read()
def verses():
    out=[]
    for m in re.finditer(r'([^/]*?)/+(ap_\d+\.\d+[a-z]*)/',T):
        out.append((m[2],re.sub(r'\s+',' ',m[1]).strip()))
    return out
if __name__=='__main__':
    V=verses();rx=re.compile(sys.argv[1]);n=int(sys.argv[2]) if len(sys.argv)>2 else 60;k=0
    for i,(l,t) in enumerate(V):
        if rx.search(t):
            print(l,'|',t[-110:]);k+=1
            if k>=n:break
    print('hits',sum(1 for l,t in V if rx.search(t)))
