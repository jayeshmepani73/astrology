"""Build NF entries from a full-text keyword sweep (kw59). Hit counts are recomputed at build time; notes must say what the hits were."""
import re,sys,json
sys.path.insert(0,'pass8_work');import kw59,lib8
def units(lc):
    T=(lib8.P/lc).read_text(errors='ignore')
    U=[re.sub(r'\s+',' ',u).strip() for u in re.split(r'//|\n',T)];return [u for u in U if u]
def hits(lc,a,rx=None,time=False):
    rx=re.compile(rx or kw59.KW[a]);h=[u for u in units(lc) if rx.search(lib8.translit(u))]
    return [u for u in h if re.search(kw59.TIME,lib8.translit(u))] if time else h
def open_acts(w,batch=None):
    '''live open list for canonical work w, ignoring entries already written by `batch` (so a re-run after undo8 is stable)'''
    import importlib,worknorm;importlib.reload(worknorm)
    cov=set()
    for a in worknorm.R:
        for r in worknorm.R[a]['rules']:
            x=r.get('source_work') or r.get('work')
            if r.get('record_type')!='source_bundle' and x and worknorm.canon(x)[0]==w:cov.add(a)
    for r in worknorm.A:
        if worknorm.canon(r['source_work'])[0]==w and r.get('pass8_batch')!=batch:cov.add(r['activity'])
    for n in worknorm.N:
        if worknorm.canon(n['work'])[0]==w and n.get('batch')!=batch:cov.add(n['activity'])
    return sorted(set(worknorm.ACTS)-cov)
def build(work,edition,lc,acts,notes,default,label,RX={},time=False):
    out=[]
    for a in acts:
        rx=RX.get(a,kw59.KW[a]);n=len(hits(lc,a,rx,time));m=len(hits(lc,a,rx))
        note=notes.get(a) or (default if n else 'no keyword hit.')
        out.append(dict(activity=a,work=work,source_set='extended_list',edition=edition,local_copy=lc,
            searched=('%s, full text (%d units), IAST regex /%s/ (pass8_work/kw59.py); %d hits'%(label,len(units(lc)),rx,m))+('; the %d hits that also hold a time term (kw59.TIME) were read'%n if time else ', all read'),
            result='no timing rule for this activity in %s'%label,note=note))
    return out
