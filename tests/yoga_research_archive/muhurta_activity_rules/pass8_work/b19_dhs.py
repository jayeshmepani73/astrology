import add8,lib8
D='direct_activity';C='contextual_activity'
G='Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)'
B='sources/pass5/gretil_zip/1_sanskr/6_sastra/4_dharma/sutra/'
def M(w,lc,url,ed):return dict(source_work=w,source_class='smriti',text_type='dharma_sutra',edition=ed,url=url,witness=None,source_set='core_29',core_29_text=G),lc
def mk(lc,pre):
    def r(a,f,q,cv,tag,basis,interp,pol,**kw):
        d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=pre+cv,cv=cv,polarity=pol,interp=interp);d.update(kw);return d
    return r
# Apastamba DhS
m,lc=M('Apastamba Dharmasutra',B+'apastd_u.htm','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/apastd_u.htm','GRETIL analytic e-text (Bühler 1932 ed. basis; grammatical tags in [ ] inserted by GRETIL input) — quotes keep the GRETIL markup verbatim')
r=mk(lc,'Apastamba Dharmasutra ')
AP=[r('upanayana','ritu','vasante brāhmaṇam [upanayīta[upa\\nī, opt.] grīṣme rājanyaṃ śaradi vaiśyaṃ','1.1.1.19',D,'"upanayīta" named','ĀpDhS 1.1.1.19: Brahmin in spring, Rajanya in summer, Vaishya in autumn.','require'),
r('upanayana','age','garbha.aṣṭameṣu brāhmaṇaṃ garbha.ekādaśeṣu rājanyaṃ garbha.dvādaśeṣu vaiśyam','1.1.1.19',D,'same sūtra','ĀpDhS 1.1.1.19: in the 8th / 11th / 12th year from conception.','require'),
r('upanayana','age',"saptame brahmavarcasa.kāmam , aṣṭama āyuṣ.kāmam , navame tejas.kāmam",'1.1.1.21-26',D,'1.1.1.20 "atha kāmyāni" (optional upanayana ages)','ĀpDhS 1.1.1.20–26: optional ages: 7th (brahmavarcas), 8th (long life), 9th (splendour), 10th (food), 11th (strength), 12th (cattle).','permit'),
r('upanayana','age','ā ṣoḍaśād brāhmaṇasya-anātyaya , ā dvāviṃśāt kṣatriyasya-ā caturviṃśād vaiśyasya','1.1.1.27',D,'upanayana time-limit','ĀpDhS 1.1.1.27–28: no lapse up to 16 / 22 / 24; past the Sāvitrī time a season of traividyaka brahmacarya.','avoid'),
r('upakarma','tithi','śrāvaṇyāṃ paurṇamāsyām adhyāyam [upākṛtya[upa.ā\\kṛ] māsaṃ pradoṣe na-[adhīyīta[adhi\\i] /','1.3.9.1',D,'"upākṛtya" named','ĀpDhS 1.3.9.1: after upākarma on the Śrāvaṇa full moon, no study in the evenings for a month.','require'),
r('upakarma','tithi','taiṣyāṃ paurṇamāsyāṃ rohiṇyāṃ vā [viramet[vi\\ram] /','1.3.9.2',C,'term end (utsarga) of the upākarma term','ĀpDhS 1.3.9.2: he stops (the term) on the Taiṣa (Pauṣa) full moon or under Rohiṇī; some say after 4½ months (1.3.9.3).','require'),
r('upakarma','day_count',"vairamaṇo guruṣv aṣṭākya aupākaraṇa iti try.ahāḥ /",'1.3.10.2',D,'"aupākaraṇa" named','ĀpDhS 1.3.10.2: three days (no study) at the term end, for gurus, Aṣṭakā and upākarma.','require'),
r('garbhadhana','time_of_day','ahany asaṃveśanam /','2.1.1.16',C,'marital union rules (2.1.1.17 "ṛtau ca saṃnipāto dāreṇa")','ĀpDhS 2.1.1.16–17: no union by day; union with the wife in her season, following the vow.','avoid',context_quote='ṛtau ca [saṃnipāto dāreṇa-anuvratam /')]
#done: add8.add('B19a_apastamba_dhs',m,AP)
# Baudhayana DhS (existing local copy used by rules.json)
R=lib8.load('rules.json');ex=next(x for v in R.values() for x in v['rules'] if x['id']=='UPANAYANA-020')
m={k:ex.get(k) for k in('source_class','text_type','edition','url','witness')};m.update(source_work='Baudhayana Dharmasutra',source_set='core_29',core_29_text=G);lc=ex['local_copy']
r=mk(lc,'Baudhayana Dharmasutra ')
BD=[r('upanayana','age','ā ṣoḍaśād ā dvāviṃśād ā caturviṃśād anātyaya eṣāṃ krameṇa','1.2.3.12',D,'upanayana section (1.2.3.7–12)','BDhS 1.2.3.12: no lapse up to 16 / 22 / 24, in order.','avoid'),
r('upakarma','tithi','śrāvaṇyāṃ paurṇamāsyām āṣāḍhyāṃ vā^(upākṛtya taiṣyāṃmāghyāṃ vā^(utsṛjeyuḥ','1.5.12.16',D,'"upākṛtya" named','BDhS 1.5.12.16: upākarma on the Śrāvaṇa or Āṣāḍha full moon; utsarga on the Taiṣa (Pauṣa) or Māgha full moon.','require'),
r('vedarambha','tithi','paurṇamasy.aṣṭakā.amāvāsyā','1.11.21.4',C,'non-study days (anadhyāya)','BDhS 1.11.21.4: a day and night of no study on full moon, Aṣṭakā, new moon, fire-portents, earthquakes, etc.','avoid'),
r('vedarambha','tithi','(hanti^aṣṭamī hy upādhyāyaṃ (hanti śiṣyaṃ caturdaśī /','1.11.21.22-2ab',C,'non-study days','BDhS 1.11.21.22 (verse): the 8th kills the teacher, the 14th the pupil, the 15th learning; so avoid the parvan.','avoid',context_quote='(hanti pañcadaśī vidyāṃ tasmāt parvaṇi (varjayet /'),
r('vivah','age','trīṇi varṣāṇy ṛtumatī (kāṅkṣeta pitṛ.śāsanam /','4.1.14ab',D,'girl\'s marriage after puberty ("vindeta … patim")','BDhS 4.1.14: three years after puberty she should wait for her father\'s order; then in the fourth year she may find a suitable husband herself.','other',context_quote='tataś caturthe varṣe tu (vindeta sadṛśaṃ patim /'),
r('vivah','age','trīṇi varṣāṇy ṛtumatīṃ yaḥ kanyāṃ na (prayacchati /','4.1.12ab',D,'father\'s duty to give the girl','BDhS 4.1.12: a father who does not give a girl for three years after puberty incurs sin equal to embryo-killing.','avoid')]
add8.add('B19b_baudhayana_dhs',m,BD)
# Vasistha DhS
m,lc=M('Vasistha Dharmasutra',B+'vasist_u.htm','https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/vasist_u.htm','GRETIL analytic e-text (Führer 1916 ed. basis; grammatical tags and ^ sandhi marks by GRETIL input) — quotes keep markup verbatim')
r=mk(lc,'Vasistha Dharmasutra ')
VA=[r('upanayana','age','garbha.aṣṭameṣu brāhmaṇam upanayīta(upa-nī-) //','11.49',D,'"upanayīta" named','VaDhS 11.49–51: Brahmin in the 8th from conception, Rajanya 11th, Vaishya 12th.','require',context_quote='garbhāt^dvādaśeṣu vaiśyam //'),
r('upanayana','age','ā ṣoḍaśāt^brāhmaṇasya na^atītas^kālas^//','11.71',D,'upanayana time-limit','VaDhS 11.71–75: the time has not passed up to 16 / 22 / 24; beyond, patitasāvitrika — not to be initiated, taught, or married.','avoid',context_quote='atas^ūrdhvam^patita.sāvitrīkās^bhavanti(bhū-) //'),
r('upakarma','tithi','atha^atas^svādhyāya.upākarma śrāvaṇyām paurṇamāsyām^prauṣṭhapadyām^vā //','13.1',D,'"upākarma" named','VaDhS 13.1: upākarma on the Śrāvaṇa or Prauṣṭhapada full moon.','require'),
r('upakarma','day_count','ardha.pañcamān māsān ardha.ṣaṣṭhān vā //','13.5',C,'term length','VaDhS 13.5–6: (study) 4½ or 5½ months; after that, study (Veda) in the bright fortnights.','other',context_quote='atas^ūrdhvam^śuklapakṣeṣu^adhīyīta(adhi-i-) //'),
r('vivah','age','kumārī^ṛtumatī trīṇi varṣāṇi^upāsīta(upa-ās-) //','17.67',D,'girl\'s marriage after puberty ("patim^vindet")','VaDhS 17.67–68: a girl in her season should wait three years, then find an equal husband.','other',context_quote='tribhyas^varṣebhyas^patim^vindet(vid-) tulyam //'),
r('vivah','age','prayacchet(pra-yam-)^nagnikām^kanyām ṛtu.kāla.bhayāt pitā (c)/','17.70',D,'father gives the girl','VaDhS 17.70: from fear of her season the father should give the girl while still a nagnikā (pre-pubertal).','prefer')]
add8.add('B19c_vasistha_dhs',m,VA)
