"""helpers for GS batches"""
import gs_units,lib8,re
R=lib8.load('rules.json')
def meta(w):
    r=next(r for v in R.values() for r in v['rules'] if r.get('source_work')==w and r.get('edition'))
    return {k:r.get(k) for k in('source_work','source_class','text_type','edition','url','witness')}
class G:
    def __init__(s,w,lc,pre):
        s.w=w;s.lc=lc;s.pre=pre;s.L=list(gs_units.units(lc));s.U=dict(s.L);s.M=meta(w)
    def q(s,c,part=None):
        t=s.U[c].split(' This text is part')[0].split(' Sentence: col')[0];t=re.sub(r'\s*iti [^/]*?(kʰaṇḍaḥ|paṭalaḥ)\s*$','',t);t=re.sub(r'\s*\\+\s*\d+\s*\\+\s*$','',t);t=re.sub(r'\s*/\s*\d+\s*$','',t);t=re.sub(r'\s+\d+\s*$','',t).strip().rstrip('/').strip()
        if part and not(part in t or lib8.translit(part) in lib8.translit(t)):
            alt=[u for k,u in s.L if k==c and (part in u or lib8.translit(part) in lib8.translit(u))]
            if alt:return part
        if part:assert part in t or lib8.translit(part) in lib8.translit(t),(c,part,t);return part
        return t
    def r(s,a,f,c,tag,basis,interp,pol,part=None,cv=None,**kw):
        d=dict(activity=a,factor=f,quote=s.q(c,part),quote_kind='VQ',local_copy=s.lc,source_activity_pair_support=tag,basis=basis,citation=s.pre+' '+(cv or c),cv=cv or c,polarity=pol,interp=interp);d.update(kw);return d
    def nf(s,a,keys,note=''):
        return dict(activity=a,work=s.w,source_set='core_29',edition=s.M['edition'],local_copy=s.lc,searched='whole local e-text, all sutras (%d units), keyword regex: %s; every keyword hit and the next 3 units containing timing words were printed and read (not a full read of the text)'%(len(s.U),keys),result='no timing rule stated for this activity',note=note)
D='direct_activity';C='contextual_activity'
class GB(G):
    """Baudhayana TITUS file: units split by colophon into GS / GPS (paribhasa) / GSS (sesa)."""
    def __init__(s):
        G.__init__(s,'Baudhayana Grhyasutra','sources/pass5/titus/baudhayana_gs.txt','Baudhayana')
        U=gs_units.units(s.lc);buf=[];s.U={}
        for c,t in U:
            buf.append((c,t));m=re.search(r'bodʰāyanīy\w*\s+gr̥hya(\w*)sūtre',t)
            if m:
                p={'':'GS','paribʰāṣā':'GPS','śeṣa':'GSS','śesa':'GSS'}[m.group(1)]
                for x in buf:s.U[p+' '+x[0]]=x[1]
                buf=[]
