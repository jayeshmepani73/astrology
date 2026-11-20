import add8,ds_units,json
from gs_sweep_kw import KW
G='Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)'
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
A=json.load(open('../rules_pass8_additions.json'))['records']
have={(r['source_work'],r['activity']) for r in A}
import lib8;R=lib8.load('rules.json')
for v in R.values():
    for r in v['rules']:have.add(((r.get('source_work') or '').split('1.')[0].replace('BaudhayanaDharmasutra','Baudhayana Dharmasutra'),r['activity'] if 'activity' in r else None))
ED='GRETIL e-text (analytic input where marked); local copy from the GRETIL 1_sanskr zip'
for w,lc in ds_units.DS.items():
    U=ds_units.units(lc);nf=[]
    for a in MAIN:
        if (w,a) in have:continue
        if w=='Vaikhanasa Dharmasutra' and a in('upanayana',):pass
        nf.append(dict(activity=a,work=w,source_set='core_29',core_29_text=G,edition=ED,local_copy=lc,searched='whole local e-text, %d labelled units; keyword regex: %s (matched on a de-annotated, transliteration-normalised copy); every hit and the next 2 units with timing words printed and read'%(len(U),KW[a]),result='no timing rule stated for this activity',note=''))
    add8.add('B20_nf_'+w.split()[0].lower()+'_'+w.split()[1].lower(),dict(source_work=w,edition=ED,source_set='core_29',core_29_text=G),[],nf=nf)
