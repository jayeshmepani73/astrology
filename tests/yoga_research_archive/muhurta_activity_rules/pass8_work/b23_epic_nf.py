import add8,ep_units,json,re,glob,sys,lib8
from gs_sweep_kw import KW
KW=dict(KW,griha_pravesh_old='gṛhapraveś|praveśan|jīrṇagṛh|jīrṇaveśm|jīrṇ\\w* gṛh|punarniveś')
NAK=open("ep_sweep.py").read().split("NAK=r'")[1].split("'\n")[0]
from lib8 import P
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
A=json.load(open('../rules_pass8_additions.json'))['records'];R=lib8.load('rules.json')
have={(r['source_work'],r['activity']) for r in A}|{(r.get('source_work'),a) for a,v in R.items() for r in v['rules']}
W={'Mahabharata':(sorted(glob.glob(str(P/'sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_*_u.htm'))),'VIVAH-182'),'Valmiki Ramayana':([str(P/'sources/pass5/gretil_zip/1_sanskr/2_epic/ramayana/ram_1-7u.htm')],'TRAVEL-089'),'Brahma Purana':([str(P/'sources/pass5/gretil_zip/1_sanskr/3_purana/brahmap/brahmpau.htm')],'CHHATHI_SHASHTHI_PUJA-034')}
GO="go" in sys.argv
for w,(fs,ref) in W.items():
    U=[];
    for f in fs:U+=ep_units.units(f.replace(str(P)+'/',''))
    T=[lib8.translit(t) for c,t in U];nf=[]
    for a in MAIN:
        if (w,a) in have:continue
        hits=[i for i,t in enumerate(T) if re.search(KW[a],t)]
        tim=[i for i in hits if re.search(NAK,' '.join(T[max(0,i-2):i+3]))]
        if not GO:
            print('##',w,a,len(hits),len(tim))
            for i in tim:print('  ',U[i][0],T[i][:150])
        nf.append(dict(activity=a,work=w,source_set='core_29',core_29_text=add8.CORE_TEXT[w],edition='GRETIL e-text (see existing %s for edition note)'%ref,local_copy=';'.join(f.replace(str(P)+'/','') for f in fs)[:300],searched='whole local e-text, %d labelled verse units (star/appendix lines excluded); keyword regex: %s; %d keyword hits, %d with a timing word (nakṣatra/tithi/muhūrta/pakṣa/ayana names) within ±2 verses — all %d printed and read'%(len(U),KW[a],len(hits),len(tim),len(tim)),result='no timing rule or timing attestation for this activity',note='narrative text: absence of a narrative attestation is not evidence of a rule either way'))
    if GO:
        m,_=None,None;ex=next(x for v in R.values() for x in v['rules'] if x['id']==ref)
        add8.add('B23_nf_'+w.split()[-1].lower(),dict(source_work=w,edition=ex['edition'],source_set="core_29",core_29_text=add8.CORE_TEXT[w]),[],nf=nf)
