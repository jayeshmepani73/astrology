import re,sys
f,pat=sys.argv[1],sys.argv[2]
L=open(f).read().split('\n')
for i,l in enumerate(L):
    if re.search(pat,l):
        j=i-1
        while j>=0 and L[j].strip() and not re.search(r'\d+\s*$|\)\s*$',L[j]) : j-=1
        print(' / '.join(x.strip() for x in L[j+1:i+1])[:300])
