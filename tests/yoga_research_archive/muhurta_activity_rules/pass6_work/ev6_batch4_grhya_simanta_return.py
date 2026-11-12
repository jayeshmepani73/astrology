"""Pass6 batch4: Grhyasutra simantonnayana direction/time/deity/sequence and return-from-journey greeting rites.
Same witnesses/local copies as pass5 batch2 (TITUS/GRETIL); quotes in the e-text orthography (TITUS aspirate 'ʰ')."""
import ev_batch2_grhya as _G
SRC={k:_G.SRC[k] for k in ['AGS','PGS','GGS','ApGS','HGS','BhGS','KhGS']}
SI='simantonnayana';GT='griha_pravesh_after_travel'
RT={'source_activity_pair_support':'related_rite_context_not_activity_named','scope_note':'Greeting of the son on return from a journey (viproṣya / pravāsād etya); house entry itself is mentioned only in BhGS; relation to modern griha-pravesh-after-travel is Interp.'}
EV=[
 ('G1',SI,'ritual_direction','Bull-hide spread west of the fire, neck to the east, hair upward; the wife sits on it.','AGS','1.14.3','paścād.asya.anaḍuham.carma.āstīrya.prāg.grīvam.uttara.loma'),
 ('G2',SI,'deity','Oblations with the Dhatr and Raka verses and to Prajapati (AGS 1.14.3).','AGS','1.14.3','dhātā.dadātu.dāśuṣa.iti.dvābhyām.rākām.aham.iti.dvābhyām'),
 ('G3',SI,'procedure','Whatever aged Brahmin women with living husbands and children instruct, that they should do (custom deferred to by the source).','AGS','1.14.8','brāhmaṇyaś.ca.vṛddhā.jīva.patyo.jīva.prajā.yad.yad.upadiśeyus.tat.tat.kuryuḥ'),
 ('G4',SI,'deity','Having offered to Prajapati (rice-pot with sesame and mung).','PGS','1.15.4','prajāpaterhutvā'),
 ('G5',SI,'ritual_direction','Wife seated west of the fire on a bhadrapitha.','PGS','1.15.4','paścādagnerbʰadrapīṭʰa upaviṣṭāyā'),
 ('G6',SI,'masa','In the 4th, 6th or 8th month (first pregnancy).','GGS','2.7.2',"caturtʰe māsi ṣaṣṭhe 'ṣṭame vā"),
 ('G7',SI,'time_of_day','In the morning (prātaḥ) the wife, having bathed with her head, sits.','GGS','2.7.3',"prātaḥ saśiraskā ''pluto"),
 ('G8',SI,'ritual_direction','She sits west of the fire facing east on darbha with tips to the north.','GGS','2.7.3',"paścād agner udagagreṣu darbʰeṣu prācy upaviśati"),
 ('G9',SI,'procedure','The husband parts the hair upward with darbha bunches, with bhuh, bhuvah, svah successively.','GGS','2.7.5',"sīmantam ūrdʰvam unnayati bʰūr iti darbʰapiñjūlībʰir eva pratʰamaṃ"),
 ('G10',SI,'sequence','Feed Brahmins and have blessings pronounced before the fire is laid.','ApGS','14.2','brāhmaṇānbʰojayitvāśiṣo vācayitvāgnerupasamādʰānād'),
 ('G11',SI,'ritual_direction','Wife seated west of the fire facing east.','ApGS','14.3','pariṣecanāntaṃ kr̥tvāpareṇāgniṃ prācīnamupaveśya'),
 ('G12',SI,'time_of_day','She keeps silence until the stars appear; when the stars have risen she goes out to the east or north and releases speech.','ApGS','14.7–8','vācaṃ yaccʰatyānakṣatrebʰyaḥ'),
 ('G13',SI,'sequence','After star-rise: go out east/north, touch a calf, mutter vyahrtis, release speech (closing sequence).','ApGS','14.8','uditeṣu nakṣatreṣu prācīmudīcīṃ vā diśamupaniṣkramya vatsamanvārabʰya'),
 ('G14',SI,'ritual_direction','Husband stands east of her facing west (purastat pratyan) while parting; wife seated facing east in a circular enclosure.','HGS','2.1.1.3 (TITUS Patala 1 Khanda 1.3)','maṇḍalāgāre prācīmupaveśya'),
 ('G15',SI,'deity','Raka verses at the parting.','HGS','2.1.1.3 (TITUS Patala 1 Khanda 1.3)','rākāmaham \\ yāste rāke'),
 ('R1',GT,'procedure','Returning from a journey he approaches the house holding two harini/durva stalks with "grha ma bibhita".','BhGS','TITUS Adhyaya 27.1','viproṣya hariṇī dūrve ādāya gr̥hānupodeti',RT),
 ('R2',GT,'sequence','Returned from a journey: grasp the head of the eldest son first, then the others in order of age.','GGS','2.8.21 (TITUS Paragraph 8)',"viproṣya jyeṣṭhasya putrasyo 'bʰābʰyāṃ pāṇibʰyāṃ mūrdʰānaṃ parigr̥hya",RT),
 ('R3',GT,'procedure','Khadira parallel: on return grasp the son\'s head with "angad angat".','KhGS','2.3.13','viproṣyaṅgādaṅgāditi putrasya mūrdʰānaṃ parigr̥hṇīyāt',RT),
 ('R4',GT,'procedure','Apastamba: on return from a journey address the son, smell his head, mutter in his right ear.','ApGS','15.12 (TITUS Khanda 15)','pravāsādetya putrasyottarābʰyāmabʰimantraṇaṃ mūrdʰanyavagʰrāṇaṃ',RT),
 ('R5',GT,'procedure','Hiranyakesin: on return touch the son with "somasya tva dyumnena".','HGS','TITUS Khanda 4.16 (prasna II)','pravāsādetyāgataṃ vā putramabʰimr̥śati',RT),
]
EDGES=[(['G3'],['SIMANTONNAYANA:factor:procedure'],'Asvalayana simanta: instructions of aged Brahmin women','custom_followed_source_local','AGS-local deference to women\'s custom; content of the custom unstated.')]
