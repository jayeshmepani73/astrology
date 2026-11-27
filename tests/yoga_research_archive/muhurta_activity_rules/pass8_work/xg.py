'''Generic full-text sweep for the remaining core-29 groups and extended works (B103+).
IAST texts: csweep.pat (NARROW else kw59.KW) + csweep.STIME on lib8.translit (+ ṁ->ṃ).
Devanagari texts: DPAT (dkw.DKW, narrowed where noisy) + DSTIME.
Units: lines (HTML tags stripped for reading); hits are read by hand.'''
import re,sys
sys.path.insert(0,'pass8_work')
import lib8,csweep,dkw,nfb
DSTIME='नक्षत्र|नक्षत्रे|तिथ|मुहूर्त|मुहुर्त|लग्न|पर्व|अमावास्य|अमायां|पौर्णमास|पूर्णिम|पौर्णिम|अष्टम्य|अष्टमी|चतुर्दश|अयने|उत्तराय|दक्षिणाय|मासे|मासि|पक्षे|शुक्लपक्ष|कृष्णपक्ष|शुक्ले|कृष्णे|वासरे|वारे|दिवसे|ग्रहण|संक्रान्त|संक्रांत|होरा|करणे|काले|ऋतौ'
DNARROW={'loans':'ऋणदान|ऋणग्रह|ऋणं दद्या|कुसीद','new_clothes':'नववस्त्र|वस्त्रधारण|वस्त्रपरिधान|नवाम्बर|नवांबर','vehicle_purchase':'वाहनक्रय|यानक्रय|रथक्रय|अश्वक्रय|गजक्रय|वाहनारोह|यानारोह|रथारोह','jewellery_wearing':'भूषणधारण|आभरणधारण|अलंकारधारण|अलङ्कारधारण|रत्नधारण|भूषणपरिधान','contracts':'संधिकर्म|सन्धिकर्म|मैत्रीकर्म|संधिं कुर्या|सन्धिं कुर्या|प्रतिज्ञापत्र','coin_minting':'मुद्राघट|मुद्रानिर्माण|टंकघट|टंकशाल|टङ्क','new_job':'सेवारंभ|सेवारम्भ|सेवाकर्म|नृपसेव|राजसेव|स्वामिसेव','legal_matters':'विवादे|व्यवहारे|राजदर्शन|दिव्य','cradling':'दोलारोह|दोलाया|आंदोल|आन्दोल|खट्वारोह|पर्यंकारोह','royal_coronation':'राज्याभि|पट्टबंध|पट्टाभि|राज्याभिषेक|नृपाभिषेक','idol_pratishtha':'प्रतिष्ठा|देवस्थाप|प्रतिमास्थाप','starting_medicine':'औषधसेव|औषधदान|भैषज्य|औषधं','yajna_havan':'होम|हवन|यज्ञ','ploughing':'हलप्रवाह|हलकर्म|हलचक्र|लाङ्गल|लांगल|कृषिकर्म|हलाभियोग','sowing':'बीजवाप|बीजाप|बीजोप्ति|बीजवपन','tree_planting':'वृक्षारोप|वृक्षरोप|तरुरोप|आरामारोप|रोपण','debt_repayment':'ऋणमोक्ष|ऋणच्छेद|ऋणशोध|ऋणापाकर'}
def isdeva(lc):
    t=(lib8.P/lc).read_text(errors='ignore')[:200000]
    return len(re.findall('[\u0900-\u097f]',t))>len(re.findall('[a-zāīūṛṃḥṣṇśñ]',t))
_U={}
def units(lc):
    if lc not in _U:
        T=(lib8.P/lc).read_text(errors='ignore')
        T=re.sub(r'<[^>]+>','',T) if lc.endswith('.htm') else re.sub(r'<[^<>\n]{0,40}>','',T)  # full tag strip only for HTML; elsewhere only short one-line tags (OCR has stray < >)
        _U[lc]=[(i,re.sub(r'\s+',' ',x).strip()) for i,x in enumerate(T.split('\n'),1) if len(x.strip())>3]
    return _U[lc]
import unicodedata as _ud
def deacc(u):
    '''drop Vedic accent marks (acute/grave on vowels, svarita/anudatta signs) but keep ś, ṛ, ā etc.'''
    d=_ud.normalize('NFD',u);o=[];base=''
    for ch in d:
        if _ud.combining(ch):
            if ch in '\u0301\u0300' and base.lower() in 'aeiouṛ' :continue
            if ch in '\u0331\u030d\u030e\u0302\u0332\u0951\u0952':continue
            if ch=='\u0301' and base.lower() in 'r':continue
        else:base=ch
        o.append(ch)
    return _ud.normalize('NFC',''.join(o))
def norm(u):return deacc(lib8.translit(u)).replace('ṁ','ṃ')
def pat(a,deva):return (DNARROW.get(a) or dkw.DKW.get(a) or '(?!)') if deva else csweep.pat(a)
def hits(lc,a,deva=None):
    deva=isdeva(lc) if deva is None else deva
    rx=re.compile(pat(a,deva));st=re.compile(DSTIME if deva else csweep.STIME)
    N=normed(lc);h=[(i,u) for (i,u),n in zip(units(lc),N) if rx.search(n)]
    hs=[(i,u) for (i,u),n in zip(units(lc),N) if rx.search(n) and st.search(n)];return h,hs
_N={}
def normed(lc):
    if lc not in _N:_N[lc]=[norm(u) for i,u in units(lc)]
    return _N[lc]
def show(group,files,n=8,acts=None,width=170):
    op=nfb.open_acts(group,'X')
    if acts:op=[a for a in op if a in acts]
    tot={}
    for a in op:
        H=[];T=[]
        for f in files:
            h,t=hits(f,a);H+=h;T+=[(f,i,u) for i,u in t]
        tot[a]=(len(H),len(T))
        if n and T:
            print('==',a,len(H),len(T))
            for f,i,u in T[:n]:print('   ',f.split('/')[-1][:14],i,u[:width])
    print('COUNTS',' '.join('%s:%d/%d'%(a,*v) for a,v in tot.items()))
    return tot
def line_of(lc,q):
    k=norm(q).replace(' ','')[:30]
    for i,u in units(lc):
        if k in norm(u).replace(' ',''):return i
def nf_entries(group,files,batch,edition,done=(),notes=None,readcap=None,extra='',ss='core_29',readmsg=None):
    '''NF for every open activity of `group` not in `done`. readcap: if set, at most this many STIME hits were read per activity (stated).'''
    notes=notes or {};out=[]
    nu=sum(len(units(f)) for f in files);dv=any(isdeva(f) for f in files)
    for a in nfb.open_acts(group,batch):
        if a in done:continue
        H=0;T=0
        for f in files:h,t=hits(f,a);H+=len(h);T+=len(t)
        rx=pat(a,dv);st=DSTIME if dv else csweep.STIME
        src=('DPAT (xg.DNARROW, else dkw.DKW)' if dv else ('csweep.NARROW' if a in csweep.NARROW else 'kw59.KW'))
        rd='all %d were read'%T if not readcap or T<=readcap else 'the first %d of %d were read (the rest not read, W)'%(readcap,T)
        if readmsg and a in readmsg:rd=readmsg[a]
        out.append(dict(activity=a,work=group,source_set=ss,**({'core_29_text':group} if ss=='core_29' else {}),edition=edition,local_copy=', '.join(files),
          searched='whole local text(s): %s; %d line units (HTML tags stripped; in .txt only short one-line <...> tags). %s regex /%s/ matched on a normalised copy (TITUS aspirates, Vedic accents and ṁ normalised). %d hits; of the %d that also match the strict calendrical filter /%s/, %s.%s'%(', '.join(files),nu,src,rx,H,T,st,rd,extra),
          result='no timing rule for this activity in this text',note=(notes.get(a) or notes.get('*') or ('No hit matches the strict calendrical filter.' if not T else 'The calendrical hits were read; none states a time for this activity.'))+' The search is keyword-based, so a miss is W.'))
    return out

def found(q,lc):
    """lib8.found, or a verbatim match in the raw NFC text (lib8.text strips GRETIL 'xxx/ ' line prefixes, which also eats dotted single-token sutras such as the GRETIL AsvSS lines)."""
    if lib8.found(q,lc):return True
    T=_ud.normalize('NFC',(lib8.P/lc).read_text(errors='ignore'))
    return _ud.normalize('NFC',q) in T
