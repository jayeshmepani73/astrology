"""B101: core-29 group Smritis / Dharmasutras. Sweep of 13 GRETIL texts (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama smrtis; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa dharmasutras) with pass8_work/csweep.py: sutra/verse-level units (split on newline, // and /), narrowed activity regexes (csweep.NARROW, else kw59.KW), and a strict calendrical filter (csweep.STIME). Every STIME hit was read. Records are VQ from the GRETIL text; NF entries are written for the group."""
import add8,sys,re
sys.path.insert(0,'pass8_work')
import nfb,lib8,kw59,csweep
G='Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)'
GD='sources/pass5/gretil_txt/'
FILES=[GD+f for f in ['sa_manusmRti.txt','sa_yAjJavalkyasmRti.txt','sa_nAradasmRti.txt','sa_viSNusmRti.txt','sa_kAtyAyanasmRti.txt','sa_parAzarasmRti-AcAra-prAyazcitta.txt','sa_AGgirasasmRti.txt','sa_yamasmRti-s.txt','sa_ApastambadharmasUtra.txt','sa_gautama-dharmasUtra.txt','sa_baudhAyanadharmasUtra.txt','sa_vAsiSThadharmasUtra.txt','sa_vaikhAnasadharmasUtra.txt']]
def M(work,lc):return dict(source_work=work,source_class='dharmasastra',text_type='smrti / dharmasutra',edition='GRETIL e-text (local copy %s)'%lc,url='https://gretil.sub.uni-goettingen.de/',witness='GRETIL e-text; quotes verbatim',source_set='core_29',core_29_text=G)
def r(a,f,q,lc,cit,pol,interp,tag='direct_activity',basis='activity named in the verse or sutra',**k):
    assert lib8.found(q,lc),q
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=cit,cv=cit.split(' ',1)[1] if ' ' in cit else cit,polarity=pol,interp=interp);d.update(k);return d
MA=GD+'sa_manusmRti.txt';KA=GD+'sa_kAtyAyanasmRti.txt';BA=GD+'sa_baudhAyanadharmasUtra.txt'
SETS=[
 ('B101a_core_smrti_manu',M('Manusmrti',MA),[
   r('business_shop_opening','time_of_day','śulkasthānaṃ pariharann akāle krayavikrayī',MA,'Manu 8.400','prohibit','Manu 8.400: one who avoids the toll-house, buys and sells at an improper time (akāle), or misstates the count, is fined eight times the amount. The improper time is not defined here.',tag='contextual_activity',basis='trade (kraya-vikraya) at an improper time; a penalty rule, not a muhūrta'),
   r('yajna_havan','tithi','sāvitrāñ śāntihomāṃś ca kuryāt parvasu nityaśaḥ',MA,'Manu 4.150','prescribe','Manu 4.150: the snātaka always performs the Sāvitra and propitiatory (śānti) homas on the parva days (new and full moon).')]),
 ('B101b_core_smrti_katyayana',M('Katyayana Smrti',KA),[
   r('legal_matters','apavada',"bhūmau vivādayet kṣipram akāle 'pi bṛhaspatiḥ",KA,'Katyayana 152','exempt','Kātyāyana 152 (citing Bṛhaspati): a dispute over land is to be tried at once, even out of the proper time (akāle).',basis='vivāda (legal dispute) named in the verse')]),
 ('B101_core_smrti',M('Baudhayana Dharmasutra',BA),[
   r('shaving','tithi','parvasu ca keśa.śmaśru.loma.nakha.vāpanam',BA,'BaudhDhS 1.3.5.7','prescribe','BaudhDhS 1.3.5.7 (snātaka rules): on the parva days, hair, beard, body hair and nails are cut.'),
   r('shaving','tithi','parvaṇi.parvaṇi keśa.śmaśru.loma.nakha.vāpanaṃ',BA,'BaudhDhS 3.1.25','prescribe','BaudhDhS 3.1.25 (householder modes of life): shaving of hair, beard, body hair and nails on every parva day, with the rules of purification.'),
   r('shaving','tithi','amāvāsyāyāṃ paurṇamāsyāṃ vā keśa.śmaśru.loma.nakhāni(vāpayitvā',BA,'BaudhDhS 3.7.5','prescribe','BaudhDhS 3.7.5 (kūṣmāṇḍa penance): on the new-moon or full-moon day, after shaving hair, beard, body hair and nails, he takes up the vow in the manner of a student.',tag='contextual_activity',basis='shaving as the opening step of a penance vow'),
   r('shaving','day_count','śūdrāṇām ārya.adhiṣṭhitānām ardhamāsi māsi vā vapanam',BA,'BaudhDhS 1.5.10.20','prescribe','BaudhDhS 1.5.10.20: śūdras under the supervision of āryas shave every half-month or every month.')]),
]
NOTE={
 'business_shop_opening':'Other STIME hits: ViS 78.43 "vāṇijyam aṣṭamyām" is the fruit of a śrāddha on the eighth (trade as a reward), not a timing for trade; NārSm has the same toll verse as Manu 8.400 (recorded from Manu); the rest list occupations.',
 'debt_repayment':'The one STIME hit (NārSm "ṛṇaṃ dāpyaḥ kāle kāle yathodayam") makes the debtor repay from time to time as his income allows; no calendrical rule.',
 'loans':'The one STIME hit (NārSm "dānagrahaṇadharmāc ca ṛṇādānam iti smṛtam") defines the title ṛṇādāna; no calendrical rule.',
 'legal_matters':'Other STIME hits are limitation periods (NārSm "kāle \'tipanne … vyavahāro na sidhyati"), Manu 8.420 and a Kātyāyana procedural term (vivādāntara-saṃkrānti, shifting the plaint); none is a muhūrta.',
 'royal_coronation':'The one STIME hit (ĀṅgSm "caturthadivase kuryād abhiṣekaṃ") is a purificatory bath, not a consecration.',
 'new_grain_eating':'BaudhDhS 2.2.4.23 lists āgrayaṇa among the perpetual rites without a time; VaikhDhS 2.5 names the āgrayaṇa-iṣṭi of the forest-dweller without a time.',
 'yajna_havan':'',
 'well_digging':'The STIME hits are theft and damage of wells (YājñSm, ViS 52.6, ParSm); no timing.',
 'vastu_shanti':'The one STIME hit (Kāty "praṇālīṃ gṛhavāstuṃ ca pīḍayan daṇḍabhāg bhavet") is a penalty for damaging a house site.',
 'ploughing':'The STIME hits match phala/halā in fruits and rewards (e.g. ĀṅgSm, ViS 91.17, ParSm "khalayajñe vivāhe ca saṃkrāntau grahaṇe tathā", a list of occasions); no ploughing rule.',
 'new_job':'The STIME hits are bhṛtya = dependants/servants in household duty verses; no rule for entering service.',
 'medicine_preparation':'The STIME hits are auṣadha as a taxable good (ViS 3) or as a purpose of gifts (GautDhS 5.21, BaudhDhS 2.3.5.19); no timing.',
 'starting_medicine':'The STIME hits are auṣadha as a taxable good or a purpose of gifts; no timing.',
 'sowing':'The only STIME hit is the BaudhDhS 3.7.5 shaving sūtra (vāpay-), recorded under shaving.',
 'tree_planting':'The only STIME hit (VaikhDhS 2.1) is the forest-dweller\'s departure rite; no planting rule.',
 'harvest':'The only STIME hit (ĀpDhS 1.1.1.6) lists fruitful rites; no reaping rule.',
 'jewellery_wearing':'The only STIME hit (ViS "vedāṅgaśrutibhūṣaṇaḥ") is an epithet of the deity.',
 'jewellery_manufacture':'The only STIME hit (ViS "vedāṅgaśrutibhūṣaṇaḥ") is an epithet of the deity.',
}
YN='; YajnSm, ViS, ParSm, ĀṅgSm hits are the pañca-mahāyajña, śrāddha and penance homas; ViS 71.86 repeats Manu 4.150 (recorded from Manu); BaudhDhS amāvāsyā night homa is the avakīrṇin penance; no further timing for a yajña/havan as such.'
NOTE['yajna_havan']=YN[2:]
def nfs(acts):
    out=[]
    for a in acts:
        rx=csweep.pat(a);h=[(f,u) for f in FILES for u in csweep.hits(f,a)];ht=[x for x in h if re.search(csweep.STIME,lib8.translit(x[1]))]
        nu=sum(len(csweep.units(f)) for f in FILES)
        out.append(dict(activity=a,work=G,source_set='core_29',core_29_text=G,edition='GRETIL e-texts',local_copy=', '.join(FILES),
          searched='13 GRETIL texts of the group (%s), %d sutra/verse units (split on newline, // and /). IAST regex /%s/ (%s; matched on lib8.translit). %d hits; the %d that also match the strict calendrical filter csweep.STIME (/%s/) were read in full. kw59.TIME was not used because it matches deity and planet names (soma, guru, hasta …) that flood these texts.'%(', '.join(f.split('/')[-1] for f in FILES),nu,rx,'narrowed pattern csweep.NARROW' if a in csweep.NARROW else 'kw59.KW',len(h),len(ht),csweep.STIME),
          result='no timing rule for this activity in the Smṛti / Dharmasūtra group (13 texts)',note=(NOTE.get(a) or ('no hit matches the strict calendrical filter.' if not ht else 'The STIME hits were read; none states a time for this activity.'))))
    return out
done={x['activity'] for _,_,R in SETS for x in R}
left=[a for a in nfb.open_acts(G,'B101_core_smrti') if a not in done]
print('NF',len(left))
if 'dry' in sys.argv:sys.exit()
for b,meta,R in SETS:
    add8.add(b,meta,R,nf=(nfs(left) if b=='B101_core_smrti' else ()))
