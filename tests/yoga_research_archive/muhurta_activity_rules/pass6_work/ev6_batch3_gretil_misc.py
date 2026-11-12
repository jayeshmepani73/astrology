"""Pass6 batch3: GRETIL typed e-texts swept in pass6 for timing rules (Yogayatra ed. Jha, Brhatsamhita, Tikanikayatra,
Atharvaveda Parisistas, Kauthuma GS, Yajnavalkya and Visnu Smrti, Kesava's Kausika-paddhati, Brahma/Visnu/Markandeya Puranas).
VQ quotes verbatim from local copies in sources/pass5/gretil_txt; labels as in GRETIL."""
G='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/'
def _g(work,cls,tt,ed,f,wit,note=None):
    d=dict(source_work=work,source_class=cls,text_type=tt,edition='GRETIL e-text, '+ed+'; GRETIL labels; not print-collated',url=G+f+'.htm',witness=wit,local_copy='sources/pass5/gretil_txt/'+f+'.txt')
    if note:d['source_class_mapping_note']=note
    return d
SRC={
 'YY':_g('Yogayatra (Varahamihira)','jyotisha','electional_treatise_royal_expedition','data entry M. Sugita; GRETIL file "edjha" (ed. Jha per file name; source field blank)','sa_varAhamihira-yogayAtrA-edjha','yogayatra_jha'),
 'BS':_g('Brhat Samhita (Varahamihira)','jyotisha','samhita','data entry M. Yano and M. Sugita from A.V. Tripathi (Sarasvati Bhavan) with Kern readings','sa_varAhamihira-bRhatsaMhitA','brhatsamhita_gretil'),
 'TY':_g('Tikanikayatra (Varahamihira)','jyotisha','electional_treatise_royal_expedition','data entry M. Sugita; source field blank','sa_varAhamihira-tikanikayAtra','tikanikayatra_gretil'),
 'AVP':_g('Atharvaveda Parisistas (Naksatrakalpa, Paris. 1)','smriti','vedic_parisista','data entry Y. Ishii from Bolling and von Negelein 1909-1910','sa_atharvavedapariziSTas','avparis_gretil','Vedic ancillary (parisista); enum has no vedanga class; mapped to smriti'),
 'KthGS':_g('Kauthuma Grhyasutra','smriti','grhya_sutra','data entry J.S. Nair; no source given (cf. Suryakanta ed., Bibl. Indica 279, 1956)','sa_kauthumagRhyasUtra','kauthgs_gretil'),
 'YS':_g('Yajnavalkya Smrti','smriti','dharmashastra','data entry M. Tokunaga from N.R. Acharya ed. (Mitaksara), Bombay 1949','sa_yAjJavalkyasmRti','yajnavalkya_gretil'),
 'ViS':_g('Visnu Smrti','smriti','dharmashastra','data entry I. Shima from V. Krishnamacharya ed., Adyar 1964','sa_viSNusmRti','visnusmrti_gretil'),
 'KP':_g('Kausika-paddhati (Kesava) on Kausika Sutra','nibandha','grhya_paddhati','data entry K. Gokhale; source field blank','sa_kezava-kauzikapaddhati','kausikapaddhati_gretil'),
 'BrP':_g('Brahma Purana','purana','purana','data entry P. Schreiner and R. Soehnen-Thieme','sa_brahmapurANa-1-246','brahmapurana_gretil'),
 'ViP':_g('Visnu Purana','purana','purana','Sansknet input; source field blank','sa_viSNupurANa','visnupurana_gretil'),
 'MkP':_g('Markandeya Purana','purana','purana','Sansknet input; source field blank','sa_mArkaNDeyapurANa1-93','markandeya_gretil'),
}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel';SI='simantonnayana';CH='chhathi_shashthi_puja';TR='travel'
GE={'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}
GA={'source_activity_pair_support':'general_rule_all_acts_scope_stated_by_source'}
NA={'source_activity_pair_support':'narrative_attestation_not_rule'}
NP={'source_activity_pair_support':'related_neonatal_period_not_day_named'}
YR=' Context: king entering his house at the end of the expedition chapter (YY 16.9-16.15); royal return-entry; ordinary use Interp.'
EV=[
 # Yogayatra 16.12-13 (return-entry, royal)
 ('Y1',GT,'lagna_shuddhi','Benefics in kendras, Jupiter or Venus in lagna, malefics outside kendras and the 8th.'+YR,'YY','YY_16.12','kendreṣu saumyair guruśukralagne pāpeṣu kendrāṣṭamavarjitesu'),
 ('Y2',GT,'lagna','Lagna fixed (or "prāmye", e-text reading unclear: grāmya/saumya? UNCLEAR), with the 8th unoccupied.'+YR,'YY','YY_16.12',"prāmye sthire vā 'nidhane ca lagne"),
 ('Y3',GT,'chandra_bala','Enter the house when the Moon is favourable (e-text "chrītakare" read as śītakare, Interp.).'+YR,'YY','YY_16.12',"gṛhaṃ viśec chrītakare 'nukūle"),
 ('Y4',GT,'nakshatra','Stars: Revati, Dhanishtha, Shatabhisha (vāruṇa), Rohini (svāyambhuva; decoding Interp.), three Uttaras.'+YR,'YY','YY_16.13','pauṣṇe dhaniṣṭhāsv atha vāruṇeṣu svāyambhuvarkṣeṣu triṣūttarāsu'),
 ('Y5',GT,'paksha','Moon not waning (akṣīṇacandra); whether this equals the bright fortnight is Interp.'+YR,'YY','YY_16.13','akṣīṇacandre śubhavāsare ca tithāv arikte ca gṛhapraveśaḥ'),
 ('Y6',GT,'vara','On an auspicious weekday (not listed).'+YR,'YY','YY_16.13','akṣīṇacandre śubhavāsare ca tithāv arikte ca gṛhapraveśaḥ'),
 ('Y7',GT,'tithi','On a non-rikta tithi.'+YR,'YY','YY_16.13','akṣīṇacandre śubhavāsare ca tithāv arikte ca gṛhapraveśaḥ'),
 # Brhatsamhita 97.16 (general: all undertakings; house building or entry under fixed rising sign)
 ('B1',GO,'lagna','Fixed (with "grāmya") rising sign for building or entering a house; entry type not named.','BS','97.16d','sagrāmya^sthira^bha^udaye ca bhavanaṃ kāryaṃ praveśo +api vā',GE),
 ('B2',GT,'lagna','Same BS 97.16 fixed-sign rule for entry (type not named).','BS','97.16d','sagrāmya^sthira^bha^udaye ca bhavanaṃ kāryaṃ praveśo +api vā',GE),
 ('B3',GO,'lagna_shuddhi','For all undertakings: 12th, kendras and 8th free of malefics, malefics in 3/6/11, Jupiter or Venus in a kendra or lagna.','BS','97.16a-c','śuddhair dvādaśa^kendra^naidhanagṛhaiḥ pāpais triṣaṣṭhāyagair',GA),
 ('B4',GT,'other_doshas','Omens at entry are taken as for departure for the king-audience, but at entry the reading is reversed (praveśe tad-viparyayāt, 85.55).','BS','85.50, 85.55','sukhena siddhim ācaṣṭe praveśe tad^viparyayāt'),
 ('B5',GT,'other_doshas','Tikanikayatra parallel: at entry the auspicious omen positions are the reverse of departure.','TY','TY_9.23','nṛpadarśane gamaṇa(na)vat tadviparītā praveśe tu'),
 # AV Parisista 1 (Naksatrakalpa)
 ('P1',GO,'nakshatra','Naksatrakalpa: one should dwell in houses (take up residence) under Revati; equation with house entry is Interp.','AVP','avparis_1,10.9','gṛheṣu revatyāṃ vaset',GE),
 # Kauthuma GS 9 (simanta)
 ('K1',SI,'masa','Simanta in the 4th month.','KthGS','kauthgs_9','atha caturthe māsi sīmantonnayanaṃ kartavyam'),
 ('K2',SI,'event_relative_day','Nandimukha (ancestral offering) on the previous day; simanta on the next day.','KthGS','kauthgs_9',"nāndīmukhaṃ pūrve 'hani tataḥ pare 'hanyuṣasi snātvā"),
 ('K3',SI,'time_of_day','The sacrificer bathes at dawn (uṣasi) on the day of the rite.','KthGS','kauthgs_9',"pare 'hanyuṣasi snātvā"),
 ('K4',SI,'sequence','Order: nandimukha (previous day) -> dawn bath -> rite as for pumsavana -> Brahmin feeding at the end.','KthGS','kauthgs_9','tato brāhmaṇabhojanaṃ tato brāhmaṇabhojanam'),
 # Smrtis (simanta month)
 ('S1',SI,'masa','Simanta in the 6th or 8th month.','YS','YajñS_1.11',"ṣaṣṭhe 'ṣṭame vā sīmanto"),
 ('S2',SI,'masa','Visnu Smrti 27.3: "… or in the 8th month, simantonnayana"; the first month number is missing in the e-text line (UNVERIFIED; commonly read 6th or 8th).','ViS','ViS_27.3',"'ṣṭame vā māsi sīmantonnayanam"),
 # Kausika paddhati (house entry)
 ('KP1',GN,'sequence','After punyahavacana the wife carrying the water pot is made to enter, the sacrificer carrying the fire, then the others.','KP','kauśs_5,7{43}.10','ityṛcodakumbhasahitāṃ patnīmabhimantrya bāhyato gṛhaṃ praveśayanti'),
 ('KP2',GN,'sequence','Shraddha: some do it after, some before (attributed alternatives; no ranking).','KP','kauśs_5,7{43}.15','śrāddhaṃ ca kecit paścāt kurvanti kecit pūrvaṃ kurvanti'),
 ('KP3',GO,'procedure','Shanti for a house (or field, cow-pen) afflicted by the flesh-eating (funeral) fire: palasha amulet with "ye agnayah". Relevance to re-entry of an old house is Interp.','KP','kauśs_5,7{43}.16','atha kravyādopahatagṛhe kṣetre vānyatra goṣṭhe vā yatra kvacit tatra śāntirucyate',GE),
 # Narrative / neonatal context for chhathi
 ('N1',CH,'event_relative_day','Brahma Purana narrative: on the sixth day after birth Pradyumna was taken from the lying-in room by Shambara (narrative attestation of sixth-day danger, not a rule).','BrP','BrP_200.2',"ṣaṣṭhe 'hni jātamātre tu pradyumnaṃ sūtikāgṛhāt",NA),
 ('N2',CH,'event_relative_day','Visnu Purana parallel narrative (5.27.3).','ViP','vip_5,27.3','ṣaṣṭhehni jātamātraṃ tu pradyumnaṃ sūtikāgṛhāt',NA),
 ('N3',CH,'ritual_location','The lying-in room must not lack fire, water, incense, lamp, weapon, pestle, ashes and mustard; otherwise the Jataharini takes the child — protect it carefully (neonatal period generally; the 6th day is not named).','MkP','markp_51.105–107','tasmāt saṃrakṣaṇaṃ kāryaṃ yatnataḥ sūtikāgṛhe',NP),
 ('N4',CH,'procedure','Same Markandeya passage: required items in the lying-in room (fire, water, incense, lamp, weapon, pestle, ashes, mustard).','MkP','markp_51.105','agnyambuśūnye ca tathā vidhūpe sūtikāgṛhe',NP),
]
EDGES=[]
