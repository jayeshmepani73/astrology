"""B78: Kauthuma Grhyasutra (GRETIL), saṃskāra timing records + full-text sweep (keyword + time term) for the rest."""
import add8,nfb
B='B78_kauthuma';W='Kauthuma Grhyasutra';LC='sources/pass5/gretil_txt/sa_kauthumagRhyasUtra.txt'
META=dict(source_work=W,source_class='grhyasutra',text_type='grhyasutra (late prose, corrupt e-text)',edition='GRETIL e-text, no source given (cf. Suryakanta ed., Bibliotheca Indica 279, 1956); labels kauthgs_N close each section',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the section',citation='Kauthuma Grhyasutra '+cv,cv=cv,polarity=pol,interp=interp);d.update(k);return d
UP="nāndīmukhaṃ pūrve 'hani tataḥ pare 'hanyuṣasi snātvā"
R=[
 r('garbhadhana','day_count','yugmāsu putro jāyeran ayugmāsu rātriṣu striyo jāyeran','kauthgs_8','prescribe','KauthGS 8: from the sixth (day) of union on, on even days/nights sons are born, on odd nights daughters (Interp.: "maithunaṣaṣṭhe" unclear, W).',context_quote='athāto garbhasaṃskāro maithunaṣaṣṭhe pratidinaprabhṛti yugme dine'),
 r('pumsavana','event_relative_day','tanmāsamekaṃ gaṇayitvā tṛtīyamāsāṃstvavaśobhanaṃ tataḥ puṃsavanaṃ','kauthgs_8','prescribe','KauthGS 8: count the month from the day of conception; (in) the third month puṃsavana (e-text corrupt, Interp.).'),
 r('pumsavana','time_of_day',"tataḥ puṃsavanaṃ nāndīmukhaṃ pūrve 'hani tataḥ pare 'hanyuṣasi snātvā",'kauthgs_8','prescribe','KauthGS 8: nāndīmukha on the day before; the rite at dawn of the next day after bathing.'),
 r('jatakarma','event_relative_day','atha putrasya jananakāle soṣyantīhomārabhe','kauthgs_10','prescribe','KauthGS 10: at the time of the son\'s birth (with the soṣyantī-homa).'),
 r('namkarana','event_relative_day','jananādi daśarātrātpare dve vā tasminnakṣatre','kauthgs_11','prescribe','KauthGS 11: after ten nights from birth, or two (nights) later, in that (birth) star; "cāma kuryāt" read as "nāma kuryāt" (Interp., W: e-text corrupt).',tag='contextual_activity',basis='naming inferred from "cāma kuryāt" (corrupt)'),
 r('namkarana','nakshatra','jananādi daśarātrātpare dve vā tasminnakṣatre','kauthgs_11','prescribe','KauthGS 11: in "that star" (Interp.: the birth star; W).',tag='contextual_activity',basis='naming inferred from "cāma kuryāt" (corrupt)'),
 r('nishkramana','tithi','śuklapakṣatṛtīyāpañcamyāṃ spatamyāṃ ṣaṣṭhe vāṣṭame vā','kauthgs_12','prescribe','KauthGS 12 candropasthāna (worship of the Moon), placed between naming and annaprāśana: bright-fortnight 3rd, 5th or 7th, (or) 6th or 8th, in the 3rd or 6th month, on a day of pañcāṅga purity. Link to the child\'s first going out is Interp. (W).',tag='contextual_activity',basis='child rite (candropasthāna) in the saṃskāra sequence',context_quote='tṛtīye māsi ṣaṣṭhe māsi kāryaṃ pañcāṅgaśodhite dine'),
 r('annaprashana','event_relative_day','ṣaṣṭhe māsyannaprāśanam abhyūdayikam','kauthgs_13','prescribe','KauthGS 13: annaprāśana in the sixth month, with the ābhyudayika (nāndī) rite on the day before.',context_quote=UP),
 r('annaprashana','time_of_day',UP,'kauthgs_13','prescribe','KauthGS 13: at dawn of the next day after bathing.'),
 r('mundan_chudakarana','age','tṛtīye varṣe vapanaṃ kāryam ābhyudāyikaṃ','kauthgs_14','prescribe','KauthGS 14: the (first) shaving (vapana) in the third year.'),
 r('mundan_chudakarana','time_of_day',"pare 'hanyuṣasi snātvā yajamānaḥ caturasraṃ",'kauthgs_14','prescribe','KauthGS 14: at dawn of the next day (after the ābhyudayika on the day before).'),
 r('upanayana','age','tatrāṣṭame varṣe kuryāt smṛtyukte śubhanakṣatre','kauthgs_15','prescribe','KauthGS 15: brahmacarya (upanayana) in the eighth year, before the twelfth.',context_quote='aṣṭame varṣe brahmacaryam dvādaśasaṃvatsarādarvāgā'),
 r('upanayana','nakshatra','tatrāṣṭame varṣe kuryāt smṛtyukte śubhanakṣatre','kauthgs_15','prescribe','KauthGS 15: in an auspicious star as stated in smṛti (list not given).'),
 r('upanayana','time_of_day','tasminnahani pūrvāhṇe upakramya','kauthgs_15','prescribe','KauthGS 15: begun in the forenoon.'),
]
NOTES={'keshanta':'kauthgs_16 opens "atha godāna-" but the section is the upanayana sequel (mekhalā, sāvitrī, daṇḍa); "śobhane muhūrte" there is not a godāna time.',
 'samavartana':'no samāvartana section with a time.'}
DEF='the hits that hold a time term are the saṃskāra sections recorded here, the prāyaścitta sections or word noise; none gives a time for this activity.'
acts=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
NF=nfb.build(W,META['edition'],LC,acts,NOTES,DEF,'Kauthuma Grhyasutra',time=True)
add8.add(B,META,R,nf=NF)
