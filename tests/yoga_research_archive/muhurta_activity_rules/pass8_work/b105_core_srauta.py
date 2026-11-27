"""B105: core-29 Srauta Sutras group (8 local e-texts). Sweep with pass8_work/xg.py; targeted searches for agnyadheya and agrayana timing; records VQ; NF for the rest."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,lib8,nfb
G='Srauta Sutras';V='sources/pass8/vedic/'
AP,BA,HI,MA=V+'apastamba_ss.txt',V+'baudhayana_ss.txt',V+'hiranyakesi_ss.txt',V+'manava_ss.txt'
AS='sources/pass5/gretil_txt/sa_AzvalAyanazrautasUtra.txt'
FILES=[AP,BA,HI,V+'katyayana_ss.txt',MA,V+'vaitana_ss.txt',AS,'sources/pass5/gretil_txt/sa_zAGkhAyanazrautasUtra.txt']
NAME={AP:'Āpastamba Śrautasūtra',BA:'Baudhāyana Śrautasūtra',HI:'Hiraṇyakeśi Śrautasūtra',MA:'Mānava Śrautasūtra',AS:'Āśvalāyana Śrautasūtra'}
def meta(lc):
    src='GRETIL' if 'gretil' in lc else 'TITUS'
    return dict(source_work=G,source_class='shrauta',text_type='srautasutra',edition='%s e-text, %s (local copy %s)'%(src,NAME[lc],lc),url='https://titus.uni-frankfurt.de/' if src=='TITUS' else 'https://gretil.sub.uni-goettingen.de/',witness=src+' e-text; quotes verbatim',source_set='core_29',core_29_text=G)
C=[]
def c(lc,a,f,q,pol,interp,tag='direct_activity',basis='activity named in the sutra',lab=None):C.append((lc,a,f,q,pol,interp,tag,basis,lab))
c(BA,'yajna_havan','nakshatra','kr̥ttikāsv agnim ādadʰīta','prescribe','BaudhŚS (agnyādheya): one should set up the sacred fires under Kṛttikā.',basis='agnyādhāna')
c(HI,'yajna_havan','nakshatra','kr̥ttikāsv agnim ādadʰīta yaḥ kāmayeta mukʰyo brahmavarcasī syām /','prescribe','HirŚS (agnyādheya): one who wishes to be foremost and to have Vedic lustre should set up the fires under Kṛttikā.',basis='agnyādhāna')
c(AP,'new_grain_eating','ritu','varṣāsu śyāmākairyajeta śaradi vrīhibʰirvasante yavairyatʰartu veṇuyavair iti vijñāyate','prescribe','ĀpŚS (āgrayaṇa): in the rains one offers with śyāmāka millet, in autumn with rice, in spring with barley, and bamboo seed in its season.',basis='āgrayaṇa (first-fruits offering)')
c(BA,'new_grain_eating','ritu','atʰa śaradi vrīhīṇām āgrayaṇaṃ kariṣyan bʰavati','prescribe','BaudhŚS: the āgrayaṇa of rice is done in autumn (and of śyāmāka in the rains, of barley in spring).',basis='āgrayaṇa')
c(HI,'new_grain_eating','tithi','api vā nāgrayaṇeṣṭiṃ kurvīta navair evāmāvāsyāyāṃ paurṇamāsyāṃ vā yajeta /','prescribe','HirŚS: or he need not perform the āgrayaṇa-iṣṭi but offers with the new grain on the new- or full-moon day.',basis='first use of new grain in offering')
c(AS,'new_grain_eating','ritu','yathā.varṣasya.tṛptaḥ.syād.atha.āgrayaṇena.yajeta.','prescribe','ĀśvŚS 2.9.3: when (the earth) is sated with rain, he offers the āgrayaṇa.',basis='āgrayaṇa',lab='AsvSS 2.9.3')
c(HI,'royal_coronation','tithi','taiṣyāṃ paurṇamāsyām abʰiṣecanīyāyoktʰyāya dīkṣāḥ pravartayanti //','prescribe','HirŚS (rājasūya): the consecrations for the Abhiṣecanīya (the royal consecration rite) begin on the Taiṣī (Pauṣa) full moon.',tag='contextual_activity',basis='Vedic royal consecration (rājasūya abhiṣecanīya)')
c(HI,'royal_coronation','masa','taiṣyāṃ paurṇamāsyām abʰiṣecanīyāyoktʰyāya dīkṣāḥ pravartayanti //','prescribe','HirŚS (rājasūya): Abhiṣecanīya consecrations start in the month of Taiṣa (Pauṣa).',tag='contextual_activity',basis='Vedic royal consecration (rājasūya abhiṣecanīya)')
c(AS,'royal_coronation','paksha','saṃvatsara.ante.samāna.pakṣe.abhiṣecanīya.daśapeyau.','prescribe','ĀśvŚS 9.3.7 (rājasūya): at the end of the year the Abhiṣecanīya and the Daśapeya fall in the same fortnight.',tag='contextual_activity',basis='Vedic royal consecration',lab='AsvSS 9.3.7')
c(HI,'diksha','tithi','taiṣyāṃ paurṇamāsyām abʰiṣecanīyāyoktʰyāya dīkṣāḥ pravartayanti //','prescribe','HirŚS (rājasūya): the soma consecrations (dīkṣā) begin on the Taiṣī full moon.',tag='contextual_activity',basis='Vedic soma dīkṣā, not a mantra initiation')
c(AP,'shaving','tithi','parvaṇi ca keśaśmaśru vāpayate','prescribe','ĀpŚS (darśapūrṇamāsa context): on the parva day he also has his hair and beard shaved.')
c(BA,'shaving','tithi','kāmaṃ parvasu keśaśmaśrulomanakʰāni vāpayīta','prescribe','BaudhŚS: optionally he has hair, beard, body hair and nails shaved on the parva days.')
c(HI,'shaving','tithi','parvaṇi yajamānaḥ keśaśmaśrūṇi vāpayate /','prescribe','HirŚS: on the parva day the sacrificer has his hair and beard shaved.')
c(MA,'shaving','tithi','amāvāsyāyāṃ keśaśmaśrū yajamāno vāpayitvā','prescribe','MānŚS: on the new-moon day the sacrificer, after having hair and beard shaved, (bathes and puts on new linen garments).',tag='contextual_activity',basis='shaving before a rite')
c(BA,'garbhadhana','event_relative_day','kāmam r̥tau jāyām upeyād yady ajātaputraḥ syāt','prescribe','BaudhŚS: (during a vow) he may approach his wife in her season (ṛtu) if he has no son yet.',basis='approaching the wife in ṛtu (garbhādhāna context)')
c(AS,'garbhadhana','event_relative_day','ṛtau.bhāryām.upeyāt.','prescribe','ĀśvŚS 2.16.25 (cāturmāsya, vaiśvadeva): he should approach his wife in her season.',basis='approaching the wife in ṛtu',lab='AsvSS 2.16.25')
recs={}
op=set(nfb.open_acts(G,'B105_core_srauta'))
for lc,a,f,q,pol,interp,tag,basis,lab in C:
    if a not in op:print('skip',a);continue
    assert xg.found(q,lc),q;n=xg.line_of(lc,q);assert n,q
    recs.setdefault(lc,[]).append(dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation='%s%s (local copy line %d)'%(NAME[lc],' '+lab if lab else '',n),cv=lab or 'line %d'%n,polarity=pol,interp=interp+('' if lab else ' Sūtra number not checked against a printed edition (W).')))
done={r['activity'] for R in recs.values() for r in R}
NO={'medicine_preparation':'Calendrical hits are mantras on oṣadhī (plants) and auṣadha as offering material (e.g. BaudhŚS on an upāṃśuyāja of auṣadha on the full or new moon); none concerns preparing medicine.','starting_medicine':'Calendrical hits are mantras on oṣadhī and auṣadha as an offering substance; no medical rule.','idol_pratishtha':'Hits are pratiṣṭhā = firm standing / setting down vessels; no image installation.','nishkramana':'Hits are (upa)niṣkramya = going out of the hall; no infant rite.','upakarma':'Hits are upākaraṇa = dedicating the victim; no Vedic-term opening rite.','ploughing':'Hits are kṛṣṇājina / śūrpa lists and Rājasūya / Mahāvrata sūtras; no ploughing rule.','sowing':'Hits are vāpay- (shaving; recorded under shaving) and other rites.','new_job':'Hits are upabhṛt / pūtabhṛt (sacrificial vessels) and the nakṣatra-path of the Agnicayana; no service rule.'}
nf=xg.nf_entries(G,FILES,'B105_core_srauta','TITUS / GRETIL e-texts of 8 Śrautasūtras',done=done,notes=NO,extra=' Targeted searches for agnyādheya and āgrayaṇa timing were also run.')
print({k.split('/')[-1]:len(v) for k,v in recs.items()},len(nf))
if 'dry' in sys.argv:sys.exit()
first=True
for i,(lc,R) in enumerate(recs.items()):
    add8.add('B105_core_srauta' if first else 'B105%s_core_srauta'%'abcdefg'[i-1],meta(lc),R,nf=nf if first else ());first=False
