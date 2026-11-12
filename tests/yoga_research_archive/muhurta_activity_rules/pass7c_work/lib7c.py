"""Pass7c decision helpers. Every quote/evidence string must be an exact (NFC, whitespace-normalised) substring of its local copy."""
import re,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parent.parent
MC='sources/pass6/typed/mc_raw.txt';AGS='sources/pass2/ashvalayana.txt';SGS='sources/pass2/sankhayana.txt';APGS='sources/pass2/apastamba.txt'
MANU='sources/pass2/manu.txt';BDHS='sources/pass2/baudhayana_dharma.txt';BAU='sources/pass2/brhadaranyaka.txt';TR='sources/pass7c/transcriptions_pass7c.txt'
D='direct_activity';C='contextual_activity';U='unresolved';GE='general_entry_rule_entry_type_not_specified';GA='general_rule_all_acts_scope_stated_by_source';GS='general_rule_auspicious_acts_scope_stated_by_source';N='narrative_attestation_not_rule';XR='cross_reference_interp';RR='related_rite_context_not_activity_named'
MCH={1:'शुभाशुभप्रकरणम् १',2:'नक्षत्रप्रकरणम् २',3:'सङ्क्रान्तिप्रकरणम् ३',4:'गोचरप्रकरणम् ४',5:'संस्कारप्रकरणम् ५',6:'विवाहप्रकरणम् ६',7:'वधूप्रवेशप्रकरणम् ७',8:'द्विरागमनप्रकरणम् ८',9:'अग्न्याधानप्रकरणम् ९',10:'राजाभिषेकप्रकरणम् १०',11:'यात्राप्रकरणम् ११',12:'वास्तुप्रकरणम् १२',13:'गृहप्रवेशप्रकरणम् १३'}
DEC={}
def norm(s):
    s=unicodedata.normalize('NFC',s);return re.sub(r'\s+',' ',s).strip()
_c={}
def txt(lc):
    if lc not in _c:
        t=(P/lc).read_text(errors='ignore')
        if lc==MC:t=re.sub(r'(?m)^:+','',t)  # Wikisource indentation markup ':' at line start is not text
        _c[lc]=norm(t)
    return _c[lc]
def found(q,lc):
    T=txt(lc);qq=norm(q);return qq in T or qq.replace(' ','') in T.replace(' ','')
def dec(ids,tag,q=None,lc=None,kind=None,loc=None,basis=None,ev=None,evlc=None,conflict=None,reason=None,note=None):
    for i in ids.split():
        if i in DEC:raise SystemExit('duplicate decision '+i)
        DEC[i]=dict(tag=tag,q=q,lc=lc,kind=kind,loc=loc,basis=basis,ev=ev,evlc=evlc or lc,conflict=conflict,reason=reason,note=note)
def mc(ids,tag,q,ch,loc,basis=None,named=None,ev=None,**k):
    """MC typed e-text (VQ). If named is None the chapter heading is the pair evidence."""
    ev=ev or named or MCH[ch]
    b=basis or ('verse names the activity: "%s"'%named if named else 'MC section heading names the activity: "%s"; quote is a pada of the cited verse'%MCH[ch])
    dec(ids,tag,q=q,lc=MC,kind='VQ',loc=loc+' (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)',basis=b,ev=ev,**k)
def unres(ids,reason):dec(ids,U,reason=reason)
