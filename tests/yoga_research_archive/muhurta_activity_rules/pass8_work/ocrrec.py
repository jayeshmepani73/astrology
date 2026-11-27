"""Helpers for OCR-text batches (B110 on): find the OCR line of a quote, build a VQ record (W, OCR-level)."""
import sys,unicodedata as ud
sys.path.insert(0,'pass8_work');import xg
OCRN=' OCR-level reading (archive.org OCR text; not checked against the page image): W.'
_L={}
def lineno(lc,q):
    if lc not in _L:_L[lc]=ud.normalize('NFC',open(lc,errors='ignore').read()).split('\n')
    q=ud.normalize('NFC',q)
    for i,l in enumerate(_L[lc],1):
        if q in l:return i
    return None
def mk(lc,abbr,a,f,q,tag,basis,interp,pol='prescribe',ocr=True,**kw):
    assert xg.found(q,lc),(a,q)
    if kw.get('context_quote'):assert xg.found(kw['context_quote'],lc),(a,kw['context_quote'])
    n=lineno(lc,q);cv='OCR line %s'%n if n else 'OCR text'
    return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation='%s, %s'%(abbr,cv),cv=cv,polarity=pol,interp=interp+(OCRN if ocr else ''),**kw)
