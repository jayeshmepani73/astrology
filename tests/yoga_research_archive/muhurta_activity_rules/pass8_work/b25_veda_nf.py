import add8,json,re,sys,lib8
from lib8 import P
from gs_sweep_kw import KW
KW=dict(KW,griha_pravesh_old='gṛhapraveś|praveśan|jīrṇagṛh|jīrṇaveśm|punarniveś')
NAK=open('ep_sweep.py').read().split("NAK=r'")[1].split("'\n")[0]
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
A=json.load(open('../rules_pass8_additions.json'))['records'];R=lib8.load('rules.json')
have={(r['source_work'],r['activity']) for r in A}|{(r.get('source_work'),a) for a,v in R.items() for r in v['rules']}
def tail_units(lc,lab):
    L=open(P/lc,encoding='utf-8',errors='replace').read().splitlines();U=[];buf=[]
    for l in L:
        m=re.search(lab,l)
        if m:
            buf.append(l[:m.start()]);U.append((m.group(1),' '.join(buf)));buf=[]
        elif l.strip():buf.append(l)
    return U
def head_units(lc,lab):
    import html;t=open(P/lc,encoding='utf-8',errors='replace').read();t=html.unescape(re.sub(r'<[^>]+>','\n',t));U={};o=[]
    for l in t.splitlines():
        m=re.match(lab,l.strip())
        if m:
            k=m.group(1)
            if k not in U:U[k]=[];o.append(k)
            U[k].append(l.strip()[m.end():])
    return [(k,' '.join(U[k])) for k in o]
def ks_units(lc):
    L=open(P/lc,encoding='utf-8').read().splitlines();U=[];buf=[]
    for l in L:
        if re.match(r'^Ks_\d+\.\d+$',l.strip()):U.append((l.strip(),' '.join(buf)));buf=[]
        elif l.strip():buf.append(l)
    return U
W={'Rgveda Samhita':('VIVAH-178',lambda lc:tail_units(lc,r'\|\|\s*(RV_[\d,.]+)\s*$')),
   'Atharvaveda Samhita (Saunaka)':('VIVAH-179',lambda lc:head_units(lc,r'^\((AVŚ_\d+,\d+\.\d+)[a-f]?\)')),
   'Kumarasambhava (Kalidasa)':('VIVAH-183',ks_units)}
GO='go' in sys.argv
for w,(ref,fn) in W.items():
    ex=next(x for v in R.values() for x in v['rules'] if x['id']==ref);lc=ex['local_copy']
    U=fn(lc);T=[lib8.translit(t) for c,t in U];nf=[]
    print('##',w,len(U),'units')
    for a in MAIN:
        if (w,a) in have:continue
        hits=[i for i,t in enumerate(T) if re.search(KW[a],t)]
        tim=[i for i in hits if re.search(NAK,' '.join(T[max(0,i-2):i+3]))]
        if not GO:
            print('#',w,a,len(hits),len(tim))
            for i in tim:print('  ',U[i][0],T[i][:150])
        nf.append(dict(activity=a,work=w,source_set='core_29',core_29_text=add8.CORE_TEXT[w],edition=ex['edition'],local_copy=lc,searched='whole local e-text, %d labelled units; keyword regex: %s; %d keyword hits, %d with a timing word (nakṣatra/tithi/muhūrta/pakṣa/ayana names) within ±2 units — all printed and read'%(len(U),KW[a],len(hits),len(tim)),result='no timing rule or timing attestation for this activity',note='saṃhitā/kāvya text: mantra or narrative; absence here is not evidence either way'))
    if GO:add8.add('B25_nf_'+w.split()[0].lower(),dict(source_work=w,edition=ex['edition'],source_set='core_29',core_29_text=add8.CORE_TEXT[w]),[],nf=nf)
