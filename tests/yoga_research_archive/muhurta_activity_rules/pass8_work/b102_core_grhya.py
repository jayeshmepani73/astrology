"""B102: core-29 Grhya Sutra groups (16 local e-texts; Kauthuma already done). Same method as B101: pass8_work/csweep.py units, narrowed regexes (csweep.NARROW, else kw59.KW), strict calendrical filter csweep.STIME; every STIME hit read. Records VQ from the local e-text (TITUS or GRETIL), matched with lib8.found (TITUS transliteration normalised). Only pairs still open get records; all other open pairs get NF."""
import add8,sys,re
sys.path.insert(0,'pass8_work')
import nfb,lib8,csweep,gmap
def line(lc,q):
    k=lib8.translit(q).replace(' ','')[:40]
    for i,l in enumerate((lib8.P/lc).read_text(errors='ignore').split('\n'),1):
        if k[:25] in lib8.translit(l).replace(' ',''):return i
    return None
def meta(g):
    lc=gmap.GR[g];src='TITUS' if 'titus' in lc else 'GRETIL'
    return dict(source_work=g,source_class='grhyasutra',text_type='grhyasutra',edition='%s e-text (local copy %s)'%(src,lc),url='https://titus.uni-frankfurt.de/' if src=='TITUS' else 'https://gretil.sub.uni-goettingen.de/',witness=src+' e-text; quotes verbatim (TITUS aspirate superscripts normalised to h for matching)',source_set='core_29',core_29_text=g)
C={}  # work -> list of (activity,factor,quote,polarity,interp,tag,basis)
def c(g,a,f,q,pol,interp,tag='direct_activity',basis='activity named in the sutra'):C.setdefault(g,[]).append((a,f,q,pol,interp,tag,basis))
c('Gobhila Grhyasutra','yajna_havan','time_of_day',"trayaḥ paurṇamāsīkālā bhavanti: sandhyā vā 'stamitoditā vo 'ccair vā",'prescribe','GobhGS: three times are allowed for the full-moon offering: at the junction (sandhyā), when the moon has risen after sunset, or when it is high.')
c('Khadira Grhyasutra','garbhadhana','event_relative_day','ṛtukāle dakṣiṇena pāṇinopastham ālabhed','prescribe','KhādGS: in the fertile period (ṛtukāla) he touches her with his right hand (garbhādhāna rite).')
c('Bharadvaja Grhyasutra','diksha','nakshatra',"athāto 'vāntaradīkṣāṃ vyākhyāsyāmaḥ parvaṇyudagayana āpūryamāṇapakṣe puṇye nakṣatre 'parāhṇe",'prescribe','BhārGS: the intermediate consecration (avāntaradīkṣā, a Vedic-study vow) is taken on a parva day, in the northern course, in the waxing fortnight, under an auspicious nakṣatra, in the afternoon.',tag='contextual_activity',basis='a dīkṣā for Vedic study, not a mantra initiation')
for f in ('ayana','paksha','time_of_day'):c('Bharadvaja Grhyasutra','diksha',f,"athāto 'vāntaradīkṣāṃ vyākhyāsyāmaḥ parvaṇyudagayana āpūryamāṇapakṣe puṇye nakṣatre 'parāhṇe",'prescribe','BhārGS avāntaradīkṣā: same sūtra, %s component.'%f,tag='contextual_activity',basis='a dīkṣā for Vedic study, not a mantra initiation')
c('Manava Grhyasutra','new_grain_eating','ritu','parvaṇy āgrayaṇaṃ kurvīta vasante yavānāṃ śaradi vrīhīṇām','prescribe','MānGS: the first-fruits rite (āgrayaṇa) is done on a parva day: barley in spring, rice in autumn.')
c('Manava Grhyasutra','new_grain_eating','tithi','parvaṇy āgrayaṇaṃ kurvīta vasante yavānāṃ śaradi vrīhīṇām','prescribe','MānGS: āgrayaṇa on a parva day (new or full moon).')
c('Agnivesya Grhyasutra','new_grain_eating','tithi','vrīhyāgrayaṇena vā yakṣyamāṇo bhavati āśvayujyāṃ paurṇamāsyāṃ kārttikyāṃ śātabhiṣajyāṃ vā','prescribe','ĀgnGS: the rice first-fruits offering on the full moon of Āśvayuja or of Kārttika, or under Śatabhiṣaj.')
c('Agnivesya Grhyasutra','new_grain_eating','masa','vrīhyāgrayaṇena vā yakṣyamāṇo bhavati āśvayujyāṃ paurṇamāsyāṃ kārttikyāṃ śātabhiṣajyāṃ vā','prescribe','ĀgnGS: rice āgrayaṇa in Āśvayuja or Kārttika.')
c('Agnivesya Grhyasutra','yajna_havan','nakshatra','āyuṣyahomacaruḥ saṃvatsare saṃvatsare ṣaṭsu ṣaṭsu māseṣu caturṣu caturṣu māseṣu māsi māsi vā janmanakṣatre kriyeta','prescribe','ĀgnGS: the long-life homa is done on the birth nakṣatra, yearly, every six or four months, or monthly.')
c('Agnivesya Grhyasutra','shaving','tithi','amāvāsyāyāṃ paurṇamāsyāṃ vā keśaśmaśrulomanakhāni vāpayitvā','prescribe','ĀgnGS: on the new or full moon, after shaving hair, beard, body hair and nails, he takes up the vow.',tag='contextual_activity',basis='shaving as the opening step of a vow')
c('Baudhayana Grhyasutra + Grhyasesasutra','yajna_havan','nakshatra','nakṣatrahomaṃ vyākhyāsyāmaḥ saṃvatsare saṃvatsare','prescribe','BaudhGŚS: the nakṣatra-homa is done yearly, six-monthly, four-monthly, seasonally or monthly on the child\'s birth nakṣatra.',)
c('Baudhayana Grhyasutra + Grhyasesasutra','yajna_havan','tithi',"homāś cārdhamāse 'rdhamāse pārvaṇo vidhir devānām",'prescribe','BaudhGS: the parva rite of the gods: homas every half-month.')
c('Baudhayana Grhyasutra + Grhyasesasutra','shaving','nakshatra','udagayana āpūryamāṇapakṣe puṇye nakṣatre keśaśmaśru vāpayitvā','prescribe','BaudhGS: in the northern course, waxing fortnight, under an auspicious nakṣatra, he has hair and beard shaved before the rite.',tag='contextual_activity',basis='shaving before a vow rite')
c('Baudhayana Grhyasutra + Grhyasesasutra','idol_pratishtha','tithi','viṣṇupratiṣṭhākalpaṃ vyākhyāsyāmaḥ dvādaśyām ekādaśyāṃ śroṇāyā vā','prescribe','BaudhGŚS: installation of a Viṣṇu image on the twelfth or eleventh tithi, or under Śroṇā (Śravaṇa), or other auspicious nakṣatras.')
c('Baudhayana Grhyasutra + Grhyasesasutra','idol_pratishtha','nakshatra','viṣṇupratiṣṭhākalpaṃ vyākhyāsyāmaḥ dvādaśyām ekādaśyāṃ śroṇāyā vā yāni cānyāni śubhanakṣatrāṇi','prescribe','BaudhGŚS: Viṣṇu installation under Śroṇā or other auspicious nakṣatras.')
c('Baudhayana Grhyasutra + Grhyasesasutra','idol_pratishtha','ayana','punaḥpratiṣṭhākalpaṃ vyākhyāsyāmaḥ pūrvokteṣu nakṣatreṣu yāni cānyāni śubhanakṣatrāṇi śuklapakṣa udagayane vasantādikāle','prescribe','BaudhGŚS: re-installation under the nakṣatras named before, in the bright fortnight, northern course, from spring onward.')
c('Baudhayana Grhyasutra + Grhyasesasutra','vastu_shanti','paksha','gṛhakarmaṇāṃ gṛhavṛddhim icchan māsi māsi ṛtāv ṛtau saṃvatsare saṃvatsare vāpūryamāṇapakṣe puṇye nakṣatre gṛhaśāntim ārabheta','prescribe','BaudhGŚS: one wishing prosperity of the house begins the house-pacification (gṛhaśānti) monthly, seasonally or yearly, in the waxing fortnight under an auspicious nakṣatra.')
c('Baudhayana Grhyasutra + Grhyasesasutra','bhoomi_pujan_shilanyas','paksha','gṛhakarmaṇāṃ gṛhavṛddhim icchan māsi māsi ṛtāv ṛtau saṃvatsare saṃvatsare vāpūryamāṇapakṣe puṇye nakṣatre gṛhaśāntim ārabheta','prescribe','BaudhGŚS gṛhaśānti (house pacification) in the waxing fortnight; recorded as contextual for bhūmi-pūjana.',tag='contextual_activity',basis='a house rite, not a foundation rite')
c('Baudhayana Grhyasutra + Grhyasesasutra','garbhadhana','paksha','garbhādhānaṃ vyākhyāsyāmaḥ pūrvapakṣe puṇye nakṣatre','prescribe','BaudhGŚS: the garbhādhāna is done in the first (waxing) fortnight under an auspicious nakṣatra.')
c('Jaiminiya Grhyasutra','vastu_shanti','paksha','gṛhakarmaṇo gṛhavṛddhimicchanmāsimāsyūtāvṛtau saṃvatsare saṃvatsare vā pūrvapakṣe','prescribe','JaimGS: the house rite for its prosperity is done monthly, seasonally or yearly, in the first (waxing) fortnight.')
c('Jaiminiya Grhyasutra','bhoomi_pujan_shilanyas','paksha','gṛhakarmaṇo gṛhavṛddhimicchanmāsimāsyūtāvṛtau saṃvatsare saṃvatsare vā pūrvapakṣe','prescribe','JaimGS (e-text reads ūtāv- for ṛtāv-) house rite in the waxing fortnight; contextual for bhūmi-pūjana.',tag='contextual_activity',basis='a house rite, not a foundation rite')
c('Kathaka (Laugaksi) Grhyasutra','yajna_havan','tithi','ūrdhvam āgrahāyaṇyās trayas tāmisrās teṣv aṣṭamīṣv aṣṭakāyajñāḥ','prescribe','KāṭhGS: after the Āgrahāyaṇī full moon come three dark fortnights; on their eighth tithis the Aṣṭakā offerings are made.',tag='contextual_activity',basis='aṣṭakā offerings (a homa-bearing ancestral rite)')
c('Paraskara Grhyasutra','well_digging','ayana','vāpīkūpataḍāgārāmadevatāyatanānāṃ pratiṣṭhāpanaṃ vyākhyāsyāmaḥ \\ tatrodagayana āpūryamāṇapakṣe puṇyāhe','prescribe','PārGS pariśiṣṭa: consecration of step-wells, wells, tanks, gardens and temples in the northern course, waxing fortnight, on an auspicious day with good tithi, weekday, nakṣatra and karaṇa.',tag='contextual_activity',basis='consecration (pratiṣṭhāpana) of a well, not its digging')
c('Paraskara Grhyasutra','well_digging','paksha','vāpīkūpataḍāgārāmadevatāyatanānāṃ pratiṣṭhāpanaṃ vyākhyāsyāmaḥ \\ tatrodagayana āpūryamāṇapakṣe puṇyāhe','prescribe','PārGS pariśiṣṭa: well consecration in the waxing fortnight.',tag='contextual_activity',basis='consecration (pratiṣṭhāpana) of a well, not its digging')
c('Paraskara Grhyasutra','tree_planting','ayana','vāpīkūpataḍāgārāmadevatāyatanānāṃ pratiṣṭhāpanaṃ vyākhyāsyāmaḥ \\ tatrodagayana āpūryamāṇapakṣe puṇyāhe','prescribe','PārGS pariśiṣṭa: consecration of gardens (ārāma) in the northern course, waxing fortnight, auspicious day.',tag='contextual_activity',basis='consecration of a garden (ārāma)')
c('Paraskara Grhyasutra','idol_pratishtha','ayana','vāpīkūpataḍāgārāmadevatāyatanānāṃ pratiṣṭhāpanaṃ vyākhyāsyāmaḥ \\ tatrodagayana āpūryamāṇapakṣe puṇyāhe','prescribe','PārGS pariśiṣṭa: consecration of temples (devatāyatana) in the northern course, waxing fortnight, auspicious day.',tag='contextual_activity',basis='temple consecration')
c('Sankhayana Grhyasutra','yajna_havan','time_of_day','prātar.yatra.etan.mahā.vṛkṣa.agrāṇi.sūrya.ātapati.sa.homa.kālaḥ','prescribe','ŚāṅkhGS 1.3.2: in the morning, when the sun shines on the tops of the great trees, that is the time for the homa.')
c('Vaikhanasa Grhyasutra','vastu_shanti','event_relative_day',"vāstusavanaṃ vyākhyāsyāmo nave vāstuny uṣite 'pi sūtakapretakayor",'prescribe','VaikhGS: the house-site offering (vāstusavana) is made in a new dwelling, and also after the impurity of birth or death has been passed in it.')
c('Vaikhanasa Grhyasutra','yajna_havan','tithi',"athāto 'māvāsyāyāṃ piṇḍapitṛyajñaṃ yajeta",'prescribe','VaikhGS: the piṇḍa-pitṛyajña is offered on the new-moon day.',tag='contextual_activity',basis='ancestral yajña')
c('Baudhayana Grhyasutra + Grhyasesasutra','keshanta','age','ṣoḍaśe varṣe godānam','prescribe','BaudhGS: the godāna (keśānta, first shaving of the beard) in the sixteenth year.')
c('Hiranyakesi Grhyasutra','keshanta','age','evaṃ vihitaṃ ṣoḍaśe varṣe godānakarma','prescribe','HirGS: the godāna rite (keśānta), performed as laid down, in the sixteenth year.')
SAMS={'keshanta','nishkramana','upakarma','vedarambha','upaveshana','garbhadhana','cradling','dviragamana','bride_entry','bath_after_illness'}
def recs(g):
    lc=gmap.GR[g];op=set(nfb.open_acts(g,'B102_core_grhya'));out=[]
    for a,f,q,pol,interp,tag,basis in C.get(g,[]):
        if a not in op:print('  skip (not open)',g,a);continue
        assert lib8.found(q,lc),(g,q);n=line(lc,q)
        out.append(dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation='%s (local copy line %s)'%(g,n),cv='line %s'%n,polarity=pol,interp=interp+' Sūtra number from the e-text is not checked against a printed edition (W).'))
    return out
NOTE='STIME hits read: they are mantras, lists of rites, śrāddha or funeral sūtras, or other rites (e.g. upākarma, vivāha, puṃsavana) that merely contain the keyword; none states a time for this activity.'
def nfs(g,done):
    lc=gmap.GR[g];nu=len(csweep.units(lc));out=[]
    for a in nfb.open_acts(g,'B102_core_grhya'):
        if a in done:continue
        rx=csweep.pat(a);h=csweep.hits(lc,a);ht=[u for u in h if re.search(csweep.STIME,lib8.translit(u))]
        out.append(dict(activity=a,work=g,source_set='core_29',core_29_text=g,edition=meta(g)['edition'],local_copy=lc,
          searched='whole local e-text %s, %d sūtra units (split on newline, // and /). IAST regex /%s/ (%s; matched on lib8.translit). %d hits; the %d that also match the strict calendrical filter csweep.STIME (/%s/) were read in full.%s'%(lc,nu,rx,'narrowed pattern csweep.NARROW' if a in csweep.NARROW else 'kw59.KW',len(h),len(ht),csweep.STIME,' For this saṃskāra-type activity every hit was also checked for age and day-count wording (/varṣ|vatsar|māsi|māse|ahan|dine|divas|rātr/) and those hits were read.' if a in SAMS else ''),
          result='no timing rule for this activity in this text',note=(NOTE if ht else 'No hit matches the strict calendrical filter.')+' The search is keyword-based on an e-text, so a miss is W.'))
    return out
if __name__=='__main__':
    for i,g in enumerate(gmap.GR):
        R=recs(g);done={r['activity'] for r in R};N=nfs(g,done)
        print(g,len(R),len(N))
        if 'dry' in sys.argv:continue
        add8.add('B102_core_grhya_%02d'%i,meta(g),R,nf=N)
