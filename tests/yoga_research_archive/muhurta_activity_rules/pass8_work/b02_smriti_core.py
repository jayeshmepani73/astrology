import add8,lib8,json
R=lib8.load('rules.json')
def meta(w):
    r=next(r for v in R.values() for r in v['rules'] if r.get('source_work')==w)
    return {k:r[k] for k in('source_work','source_class','text_type','edition','url','witness')},r['local_copy']
def mk(lc,pre):
    def r(a,f,q,cv,tag,basis,interp,pol,**kw):
        d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=pre+cv,cv=cv,polarity=pol,interp=interp);d.update(kw);return d
    return r
D='direct_activity';C='contextual_activity'
# ---------------- Manu
M,lc=meta('Manusmrti');r=mk(lc,'Manusmrti ')
MANU=[
r('jatakarma','event_relative_day',"prāṅ nābhivardhanāt puṃso jātakarma vidhīyate",'Manu_2.29',D,'"jātakarma" named','Manu 2.29: jatakarma is prescribed for a male child before the navel cord is cut.','require'),
r('namkarana','event_relative_day',"nāmadheyaṃ daśamyāṃ tu dvādaśyāṃ vāsya kārayet",'Manu_2.30',D,'"nāmadheyaṃ" named','Manu 2.30: the naming is to be done on the tenth or twelfth (day after birth; "day" is not in the text, "daśamyāṃ/dvādaśyāṃ" are feminine ordinals, read with tithi/rātri understood).','require',pass8_note='Whether 10th/12th means day after birth or tithi is not stated in the verse; commentary not checked here'),
r('namkarana','tithi',"puṇye tithau muhūrte vā nakṣatre vā guṇānvite",'Manu_2.30',D,'continues the naming verse','Manu 2.30: or on an auspicious ("puṇye") tithi, muhurta or a nakshatra with good qualities; the verse names no particular tithi.','prefer',pass8_note='evaluative terms undefined in Manu'),
r('namkarana','nakshatra',"puṇye tithau muhūrte vā nakṣatre vā guṇānvite",'Manu_2.30',D,'continues the naming verse','Manu 2.30: or on a nakshatra "endowed with qualities" (guṇānvite); no star list.','prefer',pass8_note='evaluative terms undefined in Manu'),
r('namkarana','muhurta',"puṇye tithau muhūrte vā nakṣatre vā guṇānvite",'Manu_2.30',D,'continues the naming verse','Manu 2.30: or at an auspicious muhurta; none named.','prefer',pass8_note='evaluative terms undefined in Manu'),
r('nishkramana','age',"caturthe māsi kartavyaṃ śiśor niṣkramaṇaṃ gṛhāt",'Manu_2.34',D,'"niṣkramaṇaṃ" named','Manu 2.34: the child\'s going out of the house is done in the fourth month.','require'),
r('annaprashana','age',"ṣaṣṭhe 'nnaprāśanaṃ māsi yad veṣṭaṃ maṅgalaṃ kule",'Manu_2.34',D,'"annaprāśanaṃ" named','Manu 2.34: first feeding in the sixth month, or whatever auspicious rite is desired in the family ("yad veṣṭaṃ maṅgalaṃ kule").','require'),
r('mundan_chudakarana','age',"prathame 'bde tṛtīye vā kartavyaṃ śruticodanāt",'Manu_2.35',D,'"cūḍākarma" named in the first half','Manu 2.35: chudakarma for all twice-born in the first or third year, by Vedic injunction.','require',context_quote="cūḍākarma dvijātīnāṃ sarveṣām eva dharmataḥ"),
r('upanayana','age',"garbhāṣṭame 'bde kurvīta brāhmaṇasyopanāyanam",'Manu_2.36',D,'"upanāyanam" named','Manu 2.36: upanayana of a Brahmin in the eighth year from conception; of a Kshatriya in the eleventh and a Vaishya in the twelfth from conception ("garbhād ekādaśe rājño garbhāt tu dvādaśe viśaḥ").','require'),
r('upanayana','age',"brahmavarcasakāmasya kāryo viprasya pañcame",'Manu_2.37',D,'continues the upanayana verses 2.36–38','Manu 2.37 (optional/kāmya): for a Brahmin desiring Vedic lustre in the fifth year; a Kshatriya desiring strength in the sixth, a Vaishya desiring wealth in the eighth.','permit'),
r('upanayana','age',"ā ṣodaśād brāhmaṇasya sāvitrī nātivartate",'Manu_2.38',D,'"sāvitrī" (initiation) limit','Manu 2.38–39: the latest time: up to the 16th year (Brahmin), 22nd (Kshatriya), 24th (Vaishya); beyond that, the uninitiated become vrātya.','avoid',context_quote="ā dvāviṃśāt kṣatrabandhor ā caturviṃśater viśaḥ"),
r('keshanta','age',"keśāntaḥ ṣoḍaśe varṣe brāhmaṇasya vidhīyate",'Manu_2.65',D,'"keśāntaḥ" named','Manu 2.65: keshanta in the 16th year for a Brahmin, 22nd for a Kshatriya, two more (24th) for a Vaishya.','require'),
r('garbhadhana','tithi',"parvavarjaṃ vrajec caināṃ tadvrato ratikāmyayā",'Manu_3.45',C,'conjugal approach in the ṛtu season (rite of conception not named)','Manu 3.45: approach the wife in her season, avoiding the parvan days.','avoid',pass8_note='"parvan" not defined in this verse; Manu 4.128 lists amāvāsyā, aṣṭamī, paurṇamāsī, caturdaśī for brahmacarya'),
r('garbhadhana','event_relative_day',"tāsām ādyāś catasras tu ninditaikādaśī ca yā",'Manu_3.47',C,'conjugal approach in the ṛtu season','Manu 3.46–47: the ṛtu is sixteen nights; the first four, the eleventh and the thirteenth are censured; the other ten nights are approved.','avoid',context_quote="trayodaśī ca śeṣās tu praśastā daśarātrayaḥ"),
r('garbhadhana','event_relative_day',"tasmād yugmāsu putrārthī saṃviśed ārtave striyam",'Manu_3.48',C,'conjugal approach in the ṛtu season','Manu 3.48: sons are born on even nights, daughters on odd; one wanting a son should approach on even nights.','prefer'),
r('garbhadhana','tithi',"amāvāsyām aṣṭamīṃ ca paurṇamāsīṃ caturdaśīm",'Manu_4.128',C,'continence rule for the householder, even in the season','Manu 4.128: on new moon, eighth, full moon and fourteenth the snātaka is to be continent always, even in the season ("apy ṛtau").','avoid'),
r('upakarma','tithi',"śrāvaṇyāṃ prauṣṭhapadyāṃ vāpy upākṛtya yathāvidhi",'Manu_4.95',D,'"upākṛtya" named','Manu 4.95: having performed upakarma on the full moon of Shravana or of Praushthapada (Bhadrapada), study the Vedas for four and a half months.','require'),
r('upakarma','masa',"śrāvaṇyāṃ prauṣṭhapadyāṃ vāpy upākṛtya yathāvidhi",'Manu_4.95',D,'"upākṛtya" named','Manu 4.95: the month is Shravana or Praushthapada (full-moon days named by the month).','require'),
r('upakarma','day_count',"upākarmaṇi cotsarge trirātraṃ kṣepaṇaṃ smṛtam",'Manu_4.119',D,'"upākarmaṇi" named','Manu 4.119: at upakarma and at utsarga, a three-night suspension of study.','other'),
r('vedarambha','paksha',"ata ūrdhvaṃ tu chandāṃsi śukleṣu niyataḥ paṭhet",'Manu_4.98',C,'Vedic study after utsarga (not the start rite)','Manu 4.98: thereafter recite the Vedas in the bright fortnights and the Vedangas in the dark fortnights.','prefer'),
r('vedarambha','tithi',"amāvāsyā guruṃ hanti śiṣyaṃ hanti caturdaśī",'Manu_4.114',C,'anadhyāya rule for Vedic study','Manu 4.113–114: no study on new moon, fourteenth, full moon and the aṣṭakās; new moon kills the teacher, the fourteenth the pupil.','avoid',context_quote="amāvāsyācaturdaśyoḥ paurṇamāsyaṣṭakāsu ca"),
]
# ---------------- Yajnavalkya
M2,lc=meta('Yajnavalkya Smrti');r=mk(lc,'Yajnavalkya Smrti ')
YAJ=[
r('garbhadhana','event_relative_day',"garbhādhānam ṛtau puṃsaḥ savanaṃ spandanāt purā",'YajñS_1.11',D,'"garbhādhānam" named','YajñS 1.11: garbhadhana in the ṛtu (season after menses).','require'),
r('pumsavana','event_relative_day',"garbhādhānam ṛtau puṃsaḥ savanaṃ spandanāt purā",'YajñS_1.11',D,'"puṃsaḥ savanaṃ" named','YajñS 1.11: pumsavana before the foetus quickens.','require'),
r('namkarana','event_relative_day',"ahany ekādaśe nāma caturthe māsi niṣkramaḥ",'YajñS_1.12',D,'"nāma" named','YajñS 1.12: naming on the eleventh day.','require'),
r('nishkramana','age',"ahany ekādaśe nāma caturthe māsi niṣkramaḥ",'YajñS_1.12',D,'"niṣkramaḥ" named','YajñS 1.12: going out in the fourth month.','require'),
r('annaprashana','age',"ṣaṣṭhe 'nnaprāśanaṃ māsi cūḍā kāryā yathākulam",'YajñS_1.12',D,'"annaprāśanaṃ" named','YajñS 1.12: first feeding in the sixth month.','require'),
r('mundan_chudakarana','regional',"ṣaṣṭhe 'nnaprāśanaṃ māsi cūḍā kāryā yathākulam",'YajñS_1.12',D,'"cūḍā" named','YajñS 1.12: chuda according to family custom (yathākulam); no year stated.','require'),
r('upanayana','age',"garbhāṣṭame 'ṣṭame vābde brāhmaṇasyopanāyanam",'YajñS_1.14',D,'"upanāyanam" named','YajñS 1.14: Brahmin upanayana in the eighth year from conception or the eighth (from birth); kings in the eleventh, Vaishyas in the twelfth per some, or per family custom.','require',context_quote="rājñām ekādaśe saike viśām eke yathākulam"),
r('upanayana','age',"āṣoḍaśād ādvāviṃśāc caturviṃśāc ca vatsarāt",'YajñS_1.37',D,'"kālaupanāyanikaḥ paraḥ" (last time for upanayana)','YajñS 1.37–38: the last time for upanayana is up to the 16th, 22nd and 24th year for Brahmin, Kshatriya, Vaishya; beyond it they become vrātya except by vrātyastoma.','avoid'),
r('keshanta','age',"grahaṇāntikam ity eke keśāntaś caiva ṣoḍaśe",'YajñS_1.36',D,'"keśāntaḥ" named','YajñS 1.36: keshanta in the sixteenth (year).','require'),
r('garbhadhana','event_relative_day',"ṣoḍaśartuniśāḥ strīṇāṃ tasmin yugmāsu saṃviśet",'YajñS_1.79',C,'conjugal approach in the ṛtu','YajñS 1.79: sixteen nights of the season; approach on even nights; avoid the parvans and the first four nights, keeping continence.','prefer',context_quote="brahmacāry eva parvāṇy ādyāś catasras tu varjayet"),
r('garbhadhana','tithi',"brahmacāry eva parvāṇy ādyāś catasras tu varjayet",'YajñS_1.79',C,'conjugal approach in the ṛtu','YajñS 1.79: avoid the parvan days (and the first four nights).','avoid'),
r('garbhadhana','nakshatra',"evaṃ gacchan striyaṃ kṣāmāṃ maghāṃ mūlaṃ ca varjayet",'YajñS_1.80',C,'conjugal approach for a son','YajñS 1.80: approaching thus, avoid Magha and Mula.','avoid'),
r('garbhadhana','chandra_bala',"sustha indau sakṛt putraṃ lakṣaṇyaṃ janayet pumān",'YajñS_1.80',C,'conjugal approach for a son','YajñS 1.80: with the Moon well placed ("sustha indau") a man begets a son with good marks; "sustha" is not defined in the verse.','prefer',pass8_note='evaluative "sustha" undefined'),
r('upakarma','tithi',"adhyāyānām upākarma śrāvaṇyāṃ śravaṇena vā",'YajñS_1.142',D,'"upākarma" named','YajñS 1.142: upakarma on the Shravana full moon, or on (a day with) Shravana nakshatra, or with Hasta when the herbs appear, or on the fifth of Shravana.','require',context_quote="hastenauṣadhibhāve vā pañcamyāṃ śrāvaṇasya tu"),
r('upakarma','nakshatra',"adhyāyānām upākarma śrāvaṇyāṃ śravaṇena vā",'YajñS_1.142',D,'"upākarma" named','YajñS 1.142: alternatives with nakshatra Shravana, or Hasta "when herbs appear".','permit',context_quote="hastenauṣadhibhāve vā pañcamyāṃ śrāvaṇasya tu"),
r('upakarma','day_count',"upākarmaṇi cotsarge svaśākhāśrotriye tathā",'YajñS_1.144',D,'"upākarmaṇi" named','YajñS 1.144: three days without study after upakarma and utsarga (and on deaths of listed persons).','other',context_quote="tryahaṃ preteṣv anadhyāyaḥ śiṣyartviggurubandhuṣu"),
r('vedarambha','tithi',"pañcadaśyāṃ caturdaśyām aṣṭamyāṃ rāhusūtake",'YajñS_1.146',C,'anadhyāya list for Vedic study','YajñS 1.146: no study on the fifteenth, fourteenth, eighth, at an eclipse ("rāhusūtake") and at season junctions.','avoid'),
r('vedarambha','eclipses',"pañcadaśyāṃ caturdaśyām aṣṭamyāṃ rāhusūtake",'YajñS_1.146',C,'anadhyāya list for Vedic study','YajñS 1.146: no study at an eclipse ("rāhusūtake").','avoid'),
]
# ---------------- Gautama
M3,lc=meta('Gautama Dharmasutra');r=mk(lc,'Gautama Dharmasutra ')
GAU=[
r('upanayana','age',"upanayanaṃ brāhmaṇasyāṣṭame",'GautSt_1.5',D,'"upanayanaṃ" named','Gautama 1.5–7: upanayana of a Brahmin in the eighth (year), optionally ninth or fifth for a wish; years are counted from conception ("garbhādiḥ saṅkhyā varṣāṇām").','require',context_quote="garbhādiḥ saṅkhyā varṣāṇām"),
r('upanayana','age',"navame pañcame vā kāmyam",'GautSt_1.6',D,'continues 1.5','Gautama 1.6: the ninth or fifth year for a desired result.','permit'),
r('upanayana','age',"ekādaśadvādaśayoḥ kṣatriyavaiśyayoḥ",'GautSt_1.11',D,'continues 1.5','Gautama 1.11: in the eleventh and twelfth for Kshatriya and Vaishya.','require'),
r('upanayana','age',"ā ṣoḍaśād brāhmaṇasyāpatitā sāvitrī",'GautSt_1.12',D,'"sāvitrī" limit','Gautama 1.12–14: sāvitrī does not lapse for a Brahmin up to the sixteenth, Kshatriya twenty-second, Vaishya two more.','avoid',context_quote="dvāviṃśate rājanyasya"),
r('garbhadhana','tithi',"sarvatra vā pratiṣiddhavarjam",'GautSt_5.2',C,'conjugal approach (5.1 "ṛtāv upeyāt")','Gautama 5.1–2: approach in the season, or at any time except the forbidden (days); the forbidden days are not listed here.','avoid',pass8_note='5.1 has a GRETIL gloss "(ṛtu)" inline; "pratiṣiddha" undefined here'),
r('upakarma','masa',"proṣṭhapadīṃvopākṛtyādhīyīta",'GautSt_16.1',D,'"upākṛtya" named','Gautama 16.1–2: having done upakarma at the start of the rains from Shravana, or on the Proshthapada (full moon), study the Vedas four and a half or five months, or the southern course.','require',context_quote="ardhapañcamān māsān pañca dakṣiṇāyanaṃ vā"),
r('vivah','age',"pradānaṃ prāg ṛtoḥ",'GautSt_18.21',D,'giving of the girl ("pradānaṃ")','Gautama 18.21–22: the girl is to be given (in marriage) before puberty; one not giving is at fault; 18.20: after three seasons she may choose for herself.','require',context_quote="trīn kumāry ṛtūn atītya svayaṃyujyetāninditenotsṛjya pitryān alaṃkārān"),
]
# ---------------- Visnu
M4,lc=meta('Visnu Smrti');r=mk(lc,'Visnu Smrti ')
VIS=[
r('garbhadhana','event_relative_day',"garbhasya spaṣṭatājñāne niṣekakarma",'ViS_27.1',D,'"niṣekakarma" named','ViS 27.1: nisheka when the season ("garbha" = ṛtu per Nandapandita, Jolly tr.) is clearly known.','require'),
r('pumsavana','event_relative_day',"spandanāt purā puṃsavanam",'ViS_27.2',D,'"puṃsavanam" named','ViS 27.2: pumsavana before the foetus moves.','require'),
r('jatakarma','event_relative_day',"jāte ca dārake jātakarma",'ViS_27.4',D,'"jātakarma" named','ViS 27.4: jatakarma when the boy is born.','require'),
r('namkarana','event_relative_day',"āśaucavyapagame nāmadheyam",'ViS_27.5',D,'"nāmadheyam" named','ViS 27.5: naming when the birth impurity has passed.','require'),
r('nishkramana','age',"caturthe māsy ādityadarśanam",'ViS_27.10',C,'"ādityadarśanam" (showing the sun), the outing rite under another name','ViS 27.10: showing the child the sun in the fourth month.','require'),
r('annaprashana','age',"ṣaṣṭhe 'nnaprāśanam",'ViS_27.11',D,'"annaprāśanam" named','ViS 27.11: first feeding in the sixth (month).','require'),
r('mundan_chudakarana','age',"tṛtīye 'bde cūḍākaraṇam",'ViS_27.12',D,'"cūḍākaraṇam" named','ViS 27.12: chudakarana in the third year.','require'),
r('upanayana','age',"garbhāṣṭame 'bde brāhmaṇasyopanayanam",'ViS_27.15',D,'"upanayanam" named','ViS 27.15–17: Brahmin in the eighth year from conception, king eleventh, Vaishya twelfth.','require',context_quote="garbhaikādaśe rājñaḥ"),
r('upanayana','age',"ā ṣoḍaśād brāhmaṇasya sāvitrī nātivartate",'ViS_27.26',D,'"sāvitrī" limit','ViS 27.26–27: limits 16th, 22nd, 24th year; beyond, vrātya.','avoid'),
r('vivah','exemption',"na devapratiṣṭhāvivāhayoḥ pūrvasaṃbhṛtayoḥ",'ViS_22.53',D,'"vivāha" named','ViS 22.53: birth/death impurity does not apply to a deity installation or a marriage whose preparations were already made.','permit'),
r('idol_pratishtha','exemption',"na devapratiṣṭhāvivāhayoḥ pūrvasaṃbhṛtayoḥ",'ViS_22.53',D,'"devapratiṣṭhā" named','ViS 22.53: impurity does not apply to a deity installation already prepared.','permit'),
r('upakarma','tithi',"śrāvaṇyāṃ prauṣṭhapadyāṃ vā chandāṃsy upākṛtyārdhapañcamān māsān adhīyīta",'ViS_30.1',D,'"upākṛtya" named','ViS 30.1: upakarma on the Shravana or Praushthapada full moon; study for four and a half months.','require'),
r('upakarma','masa',"śrāvaṇyāṃ prauṣṭhapadyāṃ vā chandāṃsy upākṛtyārdhapañcamān māsān adhīyīta",'ViS_30.1',D,'"upākṛtya" named','ViS 30.1: months Shravana or Praushthapada.','require'),
r('vedarambha','tithi',"nādhīyītāhorātraṃ caturdaśyaṣṭamīṣu ca",'ViS_30.4',C,'anadhyāya for Vedic study','ViS 30.4: no study for a day and night on the fourteenth and eighth (30.4 also opens with other days not shown in the quote).','avoid'),
r('vedarambha','eclipses',"na+ṛtvantaragrahasūtake",'ViS_30.5',C,'anadhyāya for Vedic study','ViS 30.5: no study at season junctions and at an eclipse ("grahasūtake"); the "+" is the e-text sandhi mark.','avoid'),
]
for m,recs,b in((M,MANU,'B02a_manu'),(M2,YAJ,'B02b_yajnavalkya'),(M3,GAU,'B02c_gautama'),(M4,VIS,'B02d_visnu')):
    for x in recs:
        if x.get('context_quote'):assert lib8.found(x['context_quote'],x['local_copy']),x['context_quote']
    cors=[]
    if b=='B02d_visnu':
        cors=[dict(record_id='SIMANTONNAYANA-092',field='pass8_reading',old_value=None,new_value="ṣaṣṭhe 'ṣṭame vā māsi (sixth or eighth month); the GRETIL e-text has lost the first word",
          evidence_quote='should take place in the sixth or eighth month',evidence_local_copy='sources/pass8/sbe07_vishnu_ch27_jolly_transl.txt',
          evidence_source="J. Jolly tr., The Institutes of Vishnu, SBE 7 (1880), XXVII.3 (Jolly also edited the Sanskrit text, 1881); text copy via tititudorancea.org (SBE 7 reprint) fetched 2026-11-20; parallel YajñS 1.11 'ṣaṣṭhe 'ṣṭame vā sīmanto'",
          gap_category='ocr_damaged',status_after='resolved_by_translation_W',note='The Sanskrit word ṣaṣṭhe is supplied from the translation and the Yajnavalkya parallel, not from a Sanskrit print image; a variant "paṣṭhe" is reported by falsafa.ai (not checked). Mark W until a Sanskrit print is seen.')]
    add8.add(b,m,recs,cors=cors)
