"""Pass8 shared helpers. Research only; never writes rules.json or architecture/."""
import json,re,unicodedata,datetime,os
from pathlib import Path
P=Path(__file__).resolve().parent.parent;W=P/'pass8_work'
MC='sources/pass6/typed/mc_raw.txt'
def now():return datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
def norm(s):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
_cache={}
def text(lc):
    if lc not in _cache:
        t=(P/lc).read_text(errors='ignore')
        if lc==MC:t=re.sub(r'(?m)^:+;?','',t)
        if 'gretil' in lc or lc.endswith('bRhatsaMhitA.txt'):t=re.sub(r'(?m)^\S+?/ ','',t)
        _cache[lc]=norm(t)
    return _cache[lc]
def translit(s):
    '''TITUS transliteration equivalence only: aspirate superscript and ring-below r/l.'''
    return unicodedata.normalize('NFC',unicodedata.normalize('NFD',s).replace('\u02b0','h').replace('r\u0325','r\u0323').replace('l\u0325','l\u0323'))
def found(q,lc):
    T=text(lc);q=norm(q)
    if q in T or q.replace(' ','') in T.replace(' ',''):return True
    T2=translit(T).replace(' ','')
    if translit(q).replace(' ','') in T2:return True
    # fallback: verbatim match in the raw NFC file (text() strips GRETIL 'xxx/ ' prefixes, which also removes dotted one-token sutras, e.g. GRETIL AsvSS)
    return unicodedata.normalize('NFC',q) in unicodedata.normalize('NFC',(P/lc).read_text(errors='ignore'))
def load(f,default=None):
    p=P/f
    return json.loads(p.read_text()) if p.exists() else default
def save(f,o):
    p=P/f;tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def mc_verses():
    """[(chapter,verse,text)] from the Wikisource e-text; verse number = trailing Devanagari numeral."""
    D='०१२३४५६७८९';raw=(P/MC).read_text().split('\n');ch=0;buf=[];out=[]
    for l in raw:
        m=re.search(r'प्रकरणम्\s*([०-९]+)\s*==',l)
        if m:ch=int(''.join(str(D.index(c)) for c in m[1]));buf=[];continue
        s=re.sub(r'^:+;?','',l).strip()
        if not s or s.startswith('=') or 'प्रकरण' in s:continue
        buf.append(s);m=re.search(r'([०-९]+)\s*$',s)
        if m and ch:
            out.append((ch,int(''.join(str(D.index(c)) for c in m[1])),' / '.join(buf)));buf=[]
    return out
