"""B79: Kausika-paddhati (Kesava) on the Kausika Sutra: timing records + full-text sweep for the rest of its 57 open activities."""
import add8,nfb
B='B79_kausikapaddhati';W='Kausika-paddhati (Kesava) on Kausika Sutra';LC='sources/pass5/gretil_txt/sa_kezava-kauzikapaddhati.txt'
META=dict(source_work=W,source_class='grhya_paddhati',text_type='prayoga manual on the Kausika Sutra (sutra text in square brackets, then Kesava)',edition='GRETIL e-text of Kesava\'s Kausikapaddhati (labels kauśs_book,kaṇḍikā.sūtra)',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the passage',citation='Kausika-paddhati on '+cv,cv=cv,polarity=pol,interp=interp,commentary_layer='Kesava, Kausikapaddhati');d.update(k);return d
C='contextual_activity'
R=[
 r('namkarana','event_relative_day',"ekādaśe'hani nāma dvādaśe'hani nāma śatarātrau vā puṇye nakṣatre vā yathākuladharmeṇa vā",'KauśS 58.13','prescribe','Kesava on KauśS 58.13: naming on the 11th or 12th day, or after a hundred nights, or in an auspicious star, or by family custom; "these are the times laid down in smṛti".',context_quote='nāmakaraṇasyaite kālāḥ smṛtivihitāḥ'),
 r('namkarana','nakshatra',"śatarātrau vā puṇye nakṣatre vā yathākuladharmeṇa vā",'KauśS 58.13','prescribe','Kesava on KauśS 58.13: or in an auspicious (puṇya) star (list not given).'),
 r('nishkramana','event_relative_day','caturthe māsi niṣkramaṇam','KauśS 58.18','prescribe','Kesava on KauśS 58.18: the first taking-out (niṣkramaṇa) in the fourth month, at the end of the puṇyāha.',context_quote="'śive te stām' iti dvābhyāṃ kumāraṃ puṇyāhānte niṣkrāmayati"),
 r('annaprashana','event_relative_day','ṣaṣṭhe māsi prāśanaṃ kuryāditi paiṭhīnasiḥ','KauśS 58.19','prescribe','Kesava on KauśS 58.19, quoting Paiṭhīnasi: annaprāśana in the 6th month; "in all smṛti" the 5th for a girl (Interp. of "pañcame kumāryāḥ").',quoted_authority='Paiṭhīnasi',context_quote='sarvasyāṃ smṛtau pañcame kumāryā iti'),
 r('upaveshana','sequence',"prathamaṃ 'bhūme mātaḥ' (12.1.63) ityṛcā bhūmyāmupaveśya",'KauśS 58.19','prescribe','Kesava on KauśS 58.19: in the annaprāśana rite the child is first seated on the ground (with AV 12.1.63), then shown the Sun, then fed; so the seating falls in the annaprāśana month (Interp.).',tag=C,basis='seating the child on the ground (upaveśana) inside annaprāśana'),
 r('mundan_chudakarana','age','dvisaṃvatsare vā godānavat cūḍākaraṇaṃ kāryaṃ','KauśS 54.22','prescribe','Kesava after KauśS 54.22: cūḍākaraṇa in the second year, done like the godāna; Yājñavalkya "cūḍā kāryā yathākulam" is quoted (family custom).',context_quote="tathā ca yājñavalkyaḥ 'cūḍā kāryā yathākulam'"),
 r('keshanta','age','saṃvatsare godānaṃ yathākuladharmeṇa vā kuryāt','KauśS 53.1','prescribe','Kesava on KauśS 53.1: the godāna "in the year" (saṃvatsare) or by family custom. Which year is not stated, and in the Kauśika tradition godāna is a shaving rite that models cūḍākaraṇa; identity with keśānta is Interp. (W).',tag=C,basis='godāna (name used for keśānta elsewhere)'),
 r('upanayana','age','garbhapañcame garbhāṣṭame varṣe kuryāditi paiṭhīnasiḥ','KauśS 55.1','prescribe','Kesava on KauśS 55.1, quoting Paiṭhīnasi: upanayana in the 5th or 8th year from conception.',quoted_authority='Paiṭhīnasi'),
 r('upanayana','ritu','vasante brāhmaṇamupanayīteti ca mīmāṃsāyām','KauśS 55.1','prescribe','Kesava on KauśS 55.1: a brāhmaṇa in spring (quoted from Mīmāṃsā usage).',quoted_authority='Mīmāṃsā (śruti quotation)'),
 r('upakarma','tithi','śrāvaṇyāṃ paurṇamāsyāṃ vā proṣṭhapadyāṃ vā abhijiti nakṣatre śiṣyānupanīya','KauśS 139.1','prescribe','Kesava on KauśS 139.1: upākarma on the Śrāvaṇa or Proṣṭhapada full moon.',context_quote='abhijiti śiṣyānupanīya śvo bhūte sambhārān sambharati'),
 r('upakarma','nakshatra','abhijiti śiṣyānupanīya śvo bhūte sambhārān sambharati','KauśS 139.1','prescribe','KauśS 139.1: the pupils are brought in Abhijit; the materials are gathered the next day.'),
 r('diksha','tithi',"śuklapakṣe trayodaśyāṃ pūrvāhṇe'bhyātānāntaṃ kṛtvā",'KauśS 47.12','prescribe','Kesava on KauśS 47.12: the "dīkṣā" of the Āṅgirasa (abhicāra) rite, cutting the staff, on the bright 13th in the forenoon. This is the consecration for a sorcery rite, not guru-initiation (Interp., W).',tag=C,basis='"adhunā dīkṣocyate" (rite-specific consecration)',context_quote='adhunā dīkṣocyate'),
 r('ploughing','event_relative_day',"tataḥ prabhāte avaśyaṃ tasmin kṣetre dvitīye'hani karṣayitavyam",'KauśS 20.24','prescribe','Kesava on KauśS 20.24: after the kṛṣikarma rite the field must be ploughed at dawn on the next day.'),
 r('yajna_havan','tithi',"'pūrṇā paścāt' iti paurṇamāsyāṃ pārvaṇahomaḥ",'KauśS 5.5','prescribe','KauśS 5.5-6 with Kesava: the pārvaṇa homa on the full moon ("pūrṇā paścāt") and on the new moon ("yatte devāḥ").',context_quote="'yatte devāḥ' ityamāvāsyāyāṃ pārvaṇahomaḥ"),
 r('starting_medicine','time_of_day',"bandhanapāyanācamanaśaṅkudhānajvālenāvanakṣatre'vasiñcati",'KauśS 27.29','prescribe','KauśS 27.29 with Kesava ("athoṣākāla etat karma"): the healing rite (amulet, potion, sprinkling) for kṣetriya disease at dawn, when the stars fade ("avanakṣatre"); the same time is set in 27.33, 28.5 and 31.28 (hair remedy, on the new moon).',tag=C,basis='bhaiṣajya (healing) rite',context_quote='athoṣākāla etat karma'),

 r('jatakarma','event_relative_day','jātarūpaśakalena prākstanagrahāt prāśayati','KauśS 10.16','prescribe','KauśS 10.16: the jātakarma feeding (with a gold piece) before the child takes the breast.'),
]
NOTES={'vedarambha':'Kesava after KauśS 57 gives the lengths of the vratas (vedavrata a year, etc.), not a time to start Veda study.',
 'vivah':'the vivāha sections (KauśS 75-79) give procedure; the time-term hits there are "haste" (hand) etc.; no time.',
 'garbhadhana':'the garbhādhāna rites (KauśS 35.5-11) give procedure without a time.',
 'pumsavana':'the puṃsavana rites (KauśS 35.1-4) are "at the end of the puṇyāha" only; no day or month.',
 'simantonnayana':'KauśS 35.20 sīmanta: procedure only ("puṇyāhānte").',
 'samavartana':'KauśS 42.12 samāvartana: procedure only.',
 'new_grain_eating':'the āgrahāyaṇī (Mārgaśīrṣa full moon) eating in KauśS 10.22 is not named as new grain; not recorded (W).',
 'vastu_shanti':'KauśS 43 vāstu-saṃskāra / gṛhapraveśa: procedure only (already in rules.json under griha_pravesh_new as sequence).'}
DEF='the hits that hold a time term are other rites (pārvaṇa, aṣṭakā, nirṛti, abhicāra), procedure, or word noise; none gives a time for this activity.'
acts=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
NF=nfb.build(W,META['edition'],LC,acts,NOTES,DEF,'Kausika-paddhati',time=True)
add8.add(B,META,R,nf=NF)
