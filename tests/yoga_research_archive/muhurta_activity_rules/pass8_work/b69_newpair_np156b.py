"""B69: new-pair sweep, Narada Purana 1.56, second part: lagna-activity list (290-301), samavartana (391-394), vastu-puja (713), and nothing-found for the remaining NP 1.56 pairs."""
import add8,lib8
NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt'
META=dict(source_work='Narada Purana (Purvabhaga 1.56, jyotisha)',source_class='purana',text_type='purana_jyotisha_section',edition='GRETIL e-text of the Naradapurana (verse labels narp_1,56.N); print edition U; e-text has input errors',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=NP,source_activity_pair_support=tag,basis=basis or 'activity named in the verse',citation='Narada Purana 1.56.'+cv,cv='1.56.'+cv,polarity=pol,interp=interp);d.update(k);return d
LG='lagna-activity list 1.56.290-302 (acts that succeed in each rising sign; 302: only when the sign is pure, malefic aspect makes it fierce)'
R=[
 r('well_digging','lagna','vāpīkūpataḍāgādi vāribandhanamokṣaṇam','293','prescribe','NP 1.56.293: step-wells, wells, tanks and damming/releasing water in a Cancer lagna ('+LG+').',context_quote='pauṣṭikaṃ lipilekhādi kartavyaṃ karkaṭodaye'),
 r('royal_coronation','lagna','paṭṭabandhanayānograsaṃdhivigrahabhūṣaṇam','290','prescribe','NP 1.56.290-301: paṭṭabandhana (tying the royal band) in Aries; abhiṣeka in Gemini (292), Scorpio (297, "rājasevābhiṣecanam") and Pisces (301) ('+LG+').',context_quote='gajodvāhābhiṣekādyaṃ karttavyaṃ mithunodaye'),
 r('jewellery_wearing','lagna','paṭṭabandhanayānograsaṃdhivigrahabhūṣaṇam','290','prescribe','NP 1.56.290-301: bhūṣaṇa (ornament) in Aries, Gemini (292), Virgo (295) and Pisces (301). Whether wearing or making is meant is not stated ('+LG+').',tag='contextual_activity',basis='"bhūṣaṇa" named, wearing vs making not stated',context_quote='bhūṣaṇaṃ jalapātrāśvakarma mīnodaye śubham'),
 r('vidyarambha','lagna','pauṣṭikaṃ lipilekhādi kartavyaṃ karkaṭodaye','293','prescribe','NP 1.56.293, 295: writing (lipi-lekha) in Cancer; vidyā in Virgo ('+LG+').',tag='contextual_activity',basis='writing/learning named, not the first lesson as such',context_quote='vidyāśilpauṣadhaṃ kṛtyaṃ bhūṣaṇaṃ ca carasthiram'),
 r('starting_medicine','lagna','vidyāśilpauṣadhaṃ kṛtyaṃ bhūṣaṇaṃ ca carasthiram','295','prescribe','NP 1.56.295: medicine (auṣadha) in a Virgo lagna ('+LG+').',tag='contextual_activity',basis='"auṣadha" named; taking vs preparing not stated',context_quote='kanyā lagne vidheyaṃ ca pauṣṭikākhilamaṅgalam'),
 r('business_shop_opening','lagna','kṛṣivāṇijyayānaṃ ca paśūdvāhavratādikam','296','prescribe','NP 1.56.291, 296, 300: trade (vāṇijya) in Taurus (291, e-text "duṣṭalagne", Interp. vṛṣalagne), Libra (296) and Aquarius (300) ('+LG+').',tag='contextual_activity',basis='"vāṇijya" (trade) named, not shop opening',context_quote='kṛṣivāṇijyapaśvaṃbuśilpaṅkarmakalādikam'),
 r('new_job','lagna','sthirakarmākhilaṃ kāryaṃ rājasevābhiṣecanam','297','prescribe','NP 1.56.297, 294: royal service (rāja-sevā) in Scorpio; sevā among fixed works in 294 ('+LG+').',tag='contextual_activity',basis='"rājasevā" (service) named',context_quote='cauryakarmasthirāraṃbhāḥ kartavyā vṛścikodaye'),
 r('vehicle_purchase','lagna','kṛṣivāṇijyayānaṃ ca paśūdvāhavratādikam','296','prescribe','NP 1.56.290, 296: yāna (vehicles/journeys) in Aries and Libra ('+LG+').',tag='related_rite_context_not_activity_named',basis='"yāna" named; purchase not named'),
 r('samavartana','guru_shukra_asta','athottarāyaṇe śukrajīvayorddaśyamānayoḥ','391','prescribe','NP 1.56.391-394: for twice-born returning from the teacher\'s house: in uttarāyaṇa with Venus and Jupiter visible.',context_quote='dvijātīnāṃ gurorgehānnivṛttānāṃ yatātmanām'),
 r('samavartana','ayana','athottarāyaṇe śukrajīvayorddaśyamānayoḥ','391','prescribe','NP 1.56.391: in uttarāyaṇa.',context_quote="hitvānyadivase kāryaṃ samāvartanamuṇḍanam"),
 r('samavartana','nakshatra','citrottarāditījyāntyaharimitravidhātṛṣu','392','prescribe','NP 1.56.392: Citrā, the Uttaras, Punarvasu, Puṣya, Revatī, Śravaṇa, Anurādhā, Rohiṇī.',context_quote="hitvānyadivase kāryaṃ samāvartanamuṇḍanam"),
 r('samavartana','vara','bheṣvarkendujñejyaśukravāralagnāṃśakeṣu ca','393','prescribe','NP 1.56.393: on the weekdays (and in the lagnas/aṃśas) of the Sun, Moon, Mercury, Jupiter and Venus.',context_quote="hitvānyadivase kāryaṃ samāvartanamuṇḍanam"),
 r('samavartana','tithi','pratipatparvariktā mā cāṣṭamī ca dinatrayam','393','avoid','NP 1.56.393-394: avoid pratipad, parvan, riktā and aṣṭamī, and "dinatrayam" (three days; referent unclear, W).',context_quote="hitvānyadivase kāryaṃ samāvartanamuṇḍanam"),
 r('vastu_shanti','event_relative_day','vidhāya pūrvadivase vāstupūjābalikriyām','713','prescribe','NP 1.56.713: before entering a new house (in uttarāyaṇa), do the vāstu-pūjā and bali on the previous day.',context_quote='ādau saumyāyane kāryaṃnavavāstupraveśanam'),
]
S='NP 1.56 (GRETIL, verses 1-760) swept with IAST regexes (%s); hits read'
def nf(a,rx,note):return dict(activity=a,work=META['source_work'],source_set='extended_list',edition=META['edition'],local_copy=NP,searched=S%rx,result='no timing rule for this activity in NP 1.56',note=note)
NF=[nf('boat_building','nau|pota','174 lists nau-yāna among acts in the tiryaṅmukha stars (travel by boat), not boat building.'),
 nf('coin_minting','mudr|ṭaṅk','no hit.'),
 nf('contracts','krayavikray|paṇya|saṃdhi','290 "saṃdhi" (treaty) in Aries is a political act; not recorded as contracts.'),
 nf('cradling','dol|śayyā','śayyā hits are house-plan rooms (587, 600) and a pañcaka rule for beds (642), not cradling.'),
 nf('debt_repayment','ṛṇ','ṛṇa hits in 561-564 are the vāstu āya/ṛṇa measure, not debts.'),
 nf('diksha','dīkṣ|mantr','mantra hits are vāstu/yātrā procedure.'),
 nf('gold_jewellery_purchase','bhūṣa|ābharaṇ|ratn|svarṇ','bhūṣaṇa in the lagna list is recorded under jewellery_wearing (B69); svarṇa hits are the vāstu deposit and deity iconography; no purchase rule.'),
 nf('grain_storage','dhānya|koṣṭh|kośa|saṃgrah','294 "ikṣu-dhānya" among fixed-sign works is not storage; 642 is storing grass and wood in pañcaka (not grain).'),
 nf('harvest','lavan|chedan|sasya','no harvest rule; sasya hits are omens.'),
 nf('jewellery_manufacture','bhūṣa|śilp','bhūṣaṇa in 290-301 recorded under jewellery_wearing; making vs wearing not stated.'),
 nf('keshanta','keśānt|godān','no hit.'),
 nf('legal_matters','vivād|vyavahār|sabhā','only hit: 110 vyavahāra = usage in year-reckoning, not litigation.'),
 nf('loans','ṛṇ|dhanaprayog','ṛṇa hits are vāstu measures.'),
 nf('medicine_preparation','bhaiṣaj|auṣadh','295 auṣadha recorded under starting_medicine (B69).'),
 nf('new_clothes','vastra|ambar','vastra hits are vāstu-pūjā gifts and omens.'),
 nf('new_grain_eating','navānn|āgrayaṇ','331 navānna-prāśana is the child\'s first feeding (annaprashana, B68).'),
 nf('nishkramana','niṣkram','no hit.'),
 nf('property_purchase','kray|bhūmi','bhūmi hits are Mars (bhūmija), omens and storeys; no buying rule.'),
 nf('surgery_medical','śastr|cheda','śastra hits are omens and weapons.'),
 nf('tree_planting','vṛkṣ|rop','204-210 list the nakṣatra trees, not planting.'),
 nf('upakarma','upākarm','no hit.'),
 nf('upaveshana','upaveś','no hit.'),
 nf('vedarambha','vedārambh|veda','veda hits are upanayana results (349-368).'),
 nf('yajna_havan','yajña|hom','no timing hit.')]
add8.add('B69_newpair_np156b',META,R,nf=NF)
