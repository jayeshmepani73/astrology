import add8,json,re,sys,lib8
from lib8 import P
from b25_veda_nf import KW,NAK,MAIN,R
A=json.load(open('../rules_pass8_additions.json'))['records']
have={(r['source_work'],r['activity']) for r in A}|{(r.get('source_work'),a) for a,v in R.items() for r in v['rules']}
ex=next(x for v in R.values() for x in v['rules'] if x['id']=='GRIHA_PRAVESH_OLD-041');lc=ex['local_copy'];w=ex['source_work']
t=open(P/lc,encoding='utf-8').read()
U=[(a,re.sub(r'\s+',' ',b)) for a,b in re.findall(r'\((avparis_[\d,.]+)\) (.*?)(?=\(avparis_|\Z)',t,re.S)]
T=[lib8.translit(x) for _,x in U];nf=[];GO='go2' in sys.argv
print('##',len(U))
for a in MAIN:
    if (w,a) in have:continue
    hits=[i for i,x in enumerate(T) if re.search(KW[a],x)];tim=[i for i in hits if re.search(NAK,' '.join(T[max(0,i-2):i+3]))]
    if not GO:
        print('#',a,len(hits),len(tim))
        for i in tim:print('  ',U[i][0],T[i][:160])
    nf.append(dict(activity=a,work=w,source_set='core_29',core_29_text=add8.CORE_TEXT[w],edition=ex['edition'],local_copy=lc,searched='whole local e-text (all 72 pariśiṣṭas), %d labelled units; Nakṣatrakalpa (Pariś. 1) chapters 1–50 also read through; keyword regex: %s; %d keyword hits, %d with a timing word within ±2 units — all printed and read'%(len(U),KW[a],len(hits),len(tim)),result='no timing rule for this activity',note=''))
if GO:add8.add('B25b_nf_av_parisista',dict(source_work=w,edition=ex['edition'],source_set='core_29',core_29_text=add8.CORE_TEXT[w]),[],nf=nf)
