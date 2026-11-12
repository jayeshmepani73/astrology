import importlib,sys,re,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parent.parent
def norm(s):
    s=unicodedata.normalize('NFC',s).replace('ʰ','h').replace('r̥','ṛ').replace('l̥','ḷ').replace('R̥','Ṛ')
    s=re.sub(r'//\s*[A-Za-z]+_[0-9.,]+\s*//','',s)
    return re.sub(r'\s+',' ',s)
cache={}
def text(lc):
    if lc not in cache: cache[lc]=norm((P/lc).read_text(errors='ignore'))
    return cache[lc]
def check(modname):
    m=importlib.import_module(modname);bad=[]
    for e in m.EV:
        k,a,f,t,s,loc,q=e[:7];src=m.SRC[s]
        if not q:continue
        T=text(src['local_copy']);qq=norm(q)
        if qq not in T and qq.replace(' ','') not in T.replace(' ',''):bad.append((k,s,loc,q))
    return len(m.EV),bad
if __name__=='__main__':
    sys.path.insert(0,str(P/'pass5_work'))
    for mn in sys.argv[1:]:
        n,b=check(mn);print(mn,n,'records',len(b),'quote misses')
        for x in b:print('  MISS',x)
