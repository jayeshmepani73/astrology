import add8,lib8
R=lib8.load('rules.json')
ex=next(x for v in R.values() for x in v['rules'] if x['id']=='GRIHA_PRAVESH_OLD-041')
m={k:ex.get(k) for k in('source_work','source_class','text_type','edition','url','witness')};lc=ex['local_copy']
D='direct_activity';C='contextual_activity';RR='related_rite_context_not_activity_named'
def r(a,f,q,cv,tag,basis,interp,pol,**kw):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation='Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_'+cv,cv='avparis_'+cv,polarity=pol,interp=interp);d.update(kw);return d
K='Nakṣatrakalpa 9–10: royal acts by nakṣatra (text partly corrupt in the edition; [[ ]] and .... are editorial)'
DV='Nakṣatrakalpa 27–30: departure ("abhyudiyāt") nakṣatras grouped as east/south/west/north "door" (dvāra) nakṣatras'
X=[
r('travel','nakshatra','etāni khalu prāgdvārāṇi nakṣatrāṇi bhavanti','1,27.3',D,DV,'AVPariś 1.27.1–3: Kṛttikā, Rohiṇī, Mṛgaśiras, Ārdrā, Punarvasu, Puṣya, Āśleṣā are the east-door nakṣatras; departing under each after a set food (e.g. curd-rice under Kṛttikā), one returns successful. Interp. (W): the text pairs the group with setting out east (27.4) but does not say in words "go east only under these".','prefer',context_quote='dadhyodanaṃ bhuktvā kṛttikābhir abhyudiyāt siddhārtho haiva punar āgacchati'),
r('travel','nakshatra','etāni khalu dakṣiṇadvārāṇi nakṣatrāṇi bhavanti','1,28.3',D,DV,'AVPariś 1.28.1–3: Maghā, both Phalgunīs, Hasta, Citrā, Svāti, Viśākhā are the south-door nakṣatras (same W as 1.27.3).','prefer',context_quote='tailena kṛśaraṃ bhuktvā maghābhir abhyudiyāt'),
r('travel','nakshatra','etāni khalu paścimadvārāṇi nakṣatrāṇi bhavanti','1,29.3',D,DV,'AVPariś 1.29.1–3: Anurādhā, Jyeṣṭhā, Mūla, both Āṣāḍhās, Abhijit, Śravaṇa are the west-door nakṣatras (Pūrvāṣāḍhā and Śravaṇa items are editorial restorations [[ ]] — W).','prefer',context_quote='khalakulair bhuktvānurādhābhir abhyudiyāt'),
r('travel','nakshatra','etāni khalūdagdvārāṇi nakṣatrāṇi bhavanti','1,30.3',D,DV,'AVPariś 1.30.1–3: Śraviṣṭhā, Śatabhiṣaj, both Proṣṭhapadās, Revatī, Aśvinī, Bharaṇī are the north-door nakṣatras (same W as 1.27.3).','prefer',context_quote='vidalasūpena bhuktvā śraviṣṭhābhir abhyudiyāt'),
r('travel','other_doshas','sa yatraiva prācīṃ diśam abhyutthitaḥ śastrahastena vā kaṇṭhahastena vā vadhyaghātena vā sameyān nivartetārvāk','1,27.4',D,DV,'AVPariś 1.27.4 (and 28.4, 29.4, 30.4 per direction): if, having set out east, he meets a man with a weapon, etc., he should turn back — within a krośa; beyond a krośa it does not harm the purpose (omen rule, not a time rule).','avoid'),
r('travel','nakshatra','maghābhiḥ sārdham āsīta na yāyād ucchrayaṃ cana','1,9.9',C,K,'AVPariś 1.9.9: (the king) should stay put under Maghā and not march (yāyāt).','avoid'),
r('travel','nakshatra','ārdrāyāṃ mṛgayāṃ yāyād amitrebhyaś ca hāvayet','1,9.7',C,K,'AVPariś 1.9.7: under Ārdrā he should go hunting (a royal expedition).','prefer'),
r('travel','nakshatra','prācīnaproṣṭhapadayor yāyād','1,10.8',C,K,'AVPariś 1.10.8: under Pūrva-Proṣṭhapadā he should march (rest of the pāda lost: "...", W).','prefer'),
r('royal_coronation','nakshatra','jyeṣṭhāyāṃ hastinaṃ paśyed abhiṣekāṃś ca kārayet','1,10.4',C,K,'AVPariś 1.10.4: under Jyeṣṭhā (the king) should inspect the elephant and have consecrations (abhiṣeka) performed. W: plural "abhiṣekāḥ" may mean ritual baths, not the coronation itself.','prefer',pass8_note='W: abhiṣeka sense'),
r('royal_coronation','nakshatra','jyeṣṭhāyāṃ jyaiṣṭhyakāmaṃ tu abhiṣiñcet purohitam','1,44.6',RR,'Nakṣatrakalpa 42–45 nakṣatra-snāna (kāmya baths)','AVPariś 1.44.6: under Jyeṣṭhā the purohita should consecrate (abhiṣiñcet) one who wants seniority (jyaiṣṭhya).','prefer'),
r('royal_coronation','nakshatra','tiṣyanakṣatrasaṃyukte mahūrte karaṇe śubhe','5,4.2',C,'AVPariś 5 puṣyābhiṣeka (royal consecration bath)','AVPariś 5.4.2: the Puṣyābhiṣeka is begun, after puṇyāha, at a muhūrta joined with Tiṣya (Puṣya) and an auspicious karaṇa (karaṇa not named).','require',context_quote='puṇyāhaṃ vācayitvāsya ārambhaṃ kārayed budhaḥ'),
r('royal_coronation','muhurta','viśvāvasau muhūrte snāto abhiṣekamantrair abhimantritaḥ','4,2.2',RR,'AVPariś 4 purohitakarmāṇi (king\'s daily rites)','AVPariś 4.2.2: the king, bathed at the Viśvāvasu muhūrta, is addressed with abhiṣeka mantras (daily rite, not coronation; muhūrta not defined in the text).','other'),
r('starting_medicine','nakshatra','śatabhiṣaji bhiṣakkarma bhaiṣajyaṃ cātra kārayet','1,10.8',D,K,'AVPariś 1.10.8: under Śatabhiṣaj have medical treatment and medicines done.','prefer'),
r('surgery_medical','nakshatra','śatabhiṣaji bhiṣakkarma bhaiṣajyaṃ cātra kārayet','1,10.8',C,K,'AVPariś 1.10.8: under Śatabhiṣaj have the physician\'s work (bhiṣakkarma) done — surgery not specified.','prefer'),
r('diksha','nakshatra','trirātraṃ sārdhaṃ dīkṣayitvā āṣāḍhāsu vrataṃ caret','1,10.6',C,K,'AVPariś 1.10.6: having consecrated (dīkṣā) for three nights, he should keep the vow under the Āṣāḍhās.','prefer'),
r('well_digging','nakshatra','mūlena parikhāṃ khānayet puraṃ citena yojayet','1,10.5',RR,K,'AVPariś 1.10.5: under Mūla have a moat dug (digging, not a well).','prefer'),
r('vivah','nakshatra','athāsmin [kanyām] upavāsayet kṣipraṃ sā labhate patim','1,10.2',RR,K,'AVPariś 1.10.2: under Svāti make a girl fast; she quickly gets a husband (marriage-seeking rite, not wedding timing; "[kanyām]" editorial — W).','other',context_quote='svātau śiśūn niyojayej javārthān rathavāhinaḥ'),
r('vivah','nakshatra','tasmiṃs tu māse sā kanyā kṣipraṃ ca labhate patim','1,43.8',RR,'Nakṣatrakalpa nakṣatra-snāna','AVPariś 1.43.8: a girl who bathes under Maghā with sesame, lotuses etc. gets a husband quickly, in that month (kāmya bath, not wedding timing). Similar: 1.44.2 Citrā (man seeking a wife), 1.44.3 Svāti.','other',context_quote='maghābhis tu tilaiḥ snāyād utpalaiḥ kamalais tathā'),
]
add8.add('B24_av_parisista',m,X)
