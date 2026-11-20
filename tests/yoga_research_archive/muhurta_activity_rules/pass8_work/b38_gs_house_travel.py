import add8,json,lib8
from gsb import *
from gs_sweep_kw import KW
# 1) withdraw the Baudhayana travel nothing-found entry (keyword miss: "prayāsyan", GS 3.5.2)
if 'B38a_baudhayana_house_travel' not in add8.ledger()['batches']:
    f='../nothing_found_pass8.json';N=json.load(open(f))
    keep=[n for n in N['pairs'] if not (n['work']=='Baudhayana Grhyasutra' and n['activity']=='travel')]
    print('withdrawn',len(N['pairs'])-len(keep));N['pairs']=keep;N['updated']=add8.now();add8.save(f,N)
    L=add8.ledger();L['notes'].append('%s B38: Baudhayana travel NF (B11b) withdrawn: keyword missed "prayāsyan" (GS 3.5.2); travel KW widened to prayāsy|prayāṇ|pravatsy|yāsyan; re-run over all NF travel texts found no other timing hit'%add8.now());add8.save(add8.LED,L)
g=GB();r=g.r;q=g.q
M=dict(g.M);M['source_work']='Baudhayana Grhyasutra'
add8.add('B38a_baudhayana_house_travel',M,[
 r('griha_pravesh_new','event_relative_day','GS 3.5.5',D,'3.5.1 "vāstuśamanam"; "agāraṃ kārayitvā prathamam adhyavasyet" = first occupation of a newly built house','BGS 3.5.5: when one has had a house built and first occupies it, one should first pacify it with the vāstoṣpatīya rite and then occupy it. A sequence rule; no tithi or nakshatra is stated in 3.5.','require'),
 r('vastu_shanti','event_relative_day','GS 3.5.5',D,'"vāstuśamanam" (3.5.1, 3.5.21)','BGS 3.5.5: vāstuśamana is due before first occupation of a newly built house.','require'),
 r('travel','event_relative_day','GS 3.5.2',D,'"prayāsyan" (setting out) inside the vāstuśamana chapter','BGS 3.5.2–4: when one who has dwelt (somewhere) ten (nights) or more is about to set out, with his wife and his fires, he offers the vāstoṣpatīya and then departs; some say this applies to every āhitāgni, others to the yāyāvara. W: the object of "daśa" (nights/days) is unstated.','require',context_quote=q('GS 3.5.3')),
],nf=[g.nf('griha_pravesh_after_travel',KW['griha_pravesh_after_travel']+'|pravāsādetyāgataṃ',note='GS 3.? "pravāsādetyāgataṃ vā putram etair evābhimantrayate" (the return-from-journey greeting of a son) exists, but no time, day, star or other timing condition is attached to the return or to re-entry.')])
h=G('Hiranyakesi Grhyasutra','sources/pass5/titus/hiranyakesi_gs.txt','Hiranyakesi Grhyasutra')
add8.add('B38b_hiranyakesi_house',h.M,[
 h.r('vastu_shanti','nakshatra','1.8.27.9',D,'"vāstuśamanam" named','HGS 1.8.27.9: after the house has been built (1.8.27.1–8), the vāstuśamana is under Anurādhā.','require'),
 h.r('griha_pravesh_new','nakshatra','1.8.27.9',C,'house-building chapter: 27.1 building, 27.9 vāstuśamana, 27.10 first fire inside the house at night','HGS 1.8.27.9–10: the new house is pacified under Anurādhā, and then at night a fire is kindled inside the house. W: the text does not use a word for "entry"; reading 27.10 as first occupation is Interp.','require',context_quote=h.q('1.8.27.10')),
 h.r('griha_pravesh_new','time_of_day','1.8.27.10',C,'as above','HGS 1.8.27.10: the first rite inside the new house is at night (niśāyām).','require'),
 h.r('vastu_shanti','day_count','1.8.28.2',D,'"vāstuśamanam" named','HGS 1.8.28.2–3: the vāstuśamana is repeated every year; some say every season. A recurrence; conflicting views kept verbatim.','require',context_quote=h.q('1.8.28.3')),
])
j=G('Jaiminiya Grhyasutra','sources/pass5/sa_jaiminIyagRhyasUtra.txt','Jaiminiya Grhyasutra')
add8.add('B38c_jaiminiya_house',j.M,[
 j.r('vastu_shanti','paksha','JaimGS_2.6',D,'"gṛhaśāntim" with vāstubali and vāstoṣpati offering','JaimGS 2.6: for the growth of the house, start the house-pacification every month, every season or every year, in the bright fortnight under a puṇya (undefined) nakshatra.','require',part='māsimāsyūtāvṛtau saṃvatsare saṃvatsare vā pūrvapakṣe puṇye nakṣatre gṛhaśāntimārabhetā'),
],nf=[j.nf('griha_pravesh_after_travel',KW['griha_pravesh_after_travel'],note='JaimGS 1.? "pravāsādetya putrāṇāṃ mūrdhānam upajighrati" (return greeting of sons) has no timing condition.')])
m=G('Manava Grhyasutra','sources/pass5/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.txt','Manava Grhyasutra')
add8.add('B38d_manava_nf',m.M,[],nf=[m.nf('griha_pravesh_after_travel',KW['griha_pravesh_after_travel'],note='ManGS 1.18.6 "iti pravāsādetya putrasya mūrddhani japet" has no timing condition.')])
