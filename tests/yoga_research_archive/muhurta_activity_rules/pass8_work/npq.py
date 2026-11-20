import re,sys
L=open('sources/pass5/gretil_txt/sa_nAradapurANa.txt').read().split('\n')
V=[];buf=[]
for l in L:
    m=re.search(r'narp_1,56\.(\d+)',l)
    if re.search(r'narp_\d',l):
        buf.append(l)
        if m: V.append((int(m.group(1)),' '.join(x.strip() for x in buf)))
        buf=[]
    elif l.strip(): buf.append(l)
    else: buf=[]
def verses(): return V
if __name__=='__main__':
    for p in sys.argv[1:]:
        print('###',p)
        for n,t in V:
            if re.search(p,t): print(n,t[:330])
