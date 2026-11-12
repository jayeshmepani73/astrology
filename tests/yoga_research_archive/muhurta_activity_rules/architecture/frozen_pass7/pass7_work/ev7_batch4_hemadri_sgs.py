"""Pass7 batch4: (a) Hemadri, Chaturvarga Chintamani, Kalanirnaya portion (vol. III pt II), simantonnayana-kala — image-checked (T) from a
low-resolution DLI scan; a nibandha quoting named authorities. Also the primary locus for Kane's 'Sankha (via Smrticandrika)' citation.
(b) Sankhayana Grhyasutra 1.6 kanya-varana (GRETIL typed, P) — chased from Kane HDH II.1 p.532 (Kane used as locator only)."""
L='sources/pass7/scan_checks/transcriptions_pass7.txt'
SRC={'HEM':dict(source_work='Chaturvarga Chintamani (Hemadri), Kalanirnaya portion',source_class='nibandha',text_type='dharma_nibandha',status='T',
   edition='DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan',
   url='https://archive.org/details/in.ernet.dli.2015.405504',witness='hemadri_cc_dli_405504',local_copy=L),
 'SGS':dict(source_work='Sankhayana Grhyasutra',source_class='smriti',text_type='grhyasutra',
   edition='GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt)',url='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm',
   witness='gretil_sgs',local_copy='sources/pass5/sa_zAGkhAyanagRhyasUtra.txt')}
SM='simantonnayana';SG='sagai_vagdana'
QA=lambda a,**k:dict(quoted_authority=a,**k)
H768='n768 (simantonnayana-kala)';H769='n769 p.715 (simantonnayana-kala)'
EV=[
 ('H1',SM,'masa','Shaunaka (quoted): simanta in the 4th month of pregnancy, or the 6th or 8th.','HEM',H768,'चतुर्थे गर्भमासे सीमन्तोन्नयनं षष्ठाष्टमयोर्वा',QA('Shaunaka')),
 ('H2',SM,'paksha','Shaunaka (quoted): in the waxing fortnight (pūryamāṇa-pakṣa).','HEM',H768,'पूर्यमाणपक्षे',QA('Shaunaka')),
 ('H3',SM,'nakshatra','Shaunaka (quoted): when the Moon is joined with a male nakshatra; Hemadri: the male stars were shown under pumsavana (cross-reference, not repeated here).','HEM',H768,'यदा पुंसा नक्षत्रेण चन्द्रमा युक्तः स्यात्',dict(quoted_authority='Shaunaka',source_activity_pair_support='direct_activity')),
 ('H4',SM,'masa','Gobhila (quoted): simanta in the first pregnancy, in the 4th month, or 6th or 8th.','HEM',H769,'अथ सीमन्तकरणं प्रथमे गर्भे चतुर्थे मासि षष्ठेऽष्टमे वा',QA('Gobhila')),
 ('H5',SM,'masa','Shankha (quoted): from the quickening of the foetus until delivery (Kane\'s "Sankha via Smrticandrika" now located in Hemadri). CONFLICTS with fixed-month rules (P7-C07).','HEM',H769,'गर्भस्पन्दने सीमन्तोन्नयनं यावद्वा न प्रसवः',QA('Shankha')),
 ('H6',SM,'masa','Jyotihshastra (quoted): in the 6th or 8th month.','HEM',H769,'सीमन्तोन्नयनं कुर्यान्मासे षष्ठेऽष्टमेऽपि वा',QA('Jyotihshastra')),
 ('H7',SM,'nakshatra','Jyotihshastra (quoted): with the Moon in a male-named star.','HEM',H769,'पुन्नामर्क्षगते चन्द्रे',QA('Jyotihshastra')),
 ('H8',SM,'lagna','Unattributed jyotisha verse: rising of a male sign/navamsha (nara-bhavana-navāṃśa-udaya).','HEM',H769,'नरभवननवांशोदये कामिनीनाम्'),
 ('H9',SM,'lagna_shuddhi','Same verse: Jupiter in a kendra or trikona; malefics outside kendra, trikona, 12th and 8th; month-lord strong; Moon aspected by benefics.','HEM',H769,'क्रूरैः केन्द्र-त्रिकोण-व्यय-निधनबहिर्गर्भपुष्टिं करोति'),
 ('H10',SM,'scope','Harita (quoted): if simanta is a samskara of the woman it is done once only — the woman once purified, every child she bears is purified.','HEM',H769,'सकृत्संस्कृतसंस्काराः सीमन्तेन द्विजस्त्रियः',QA('Harita')),
 ('H11',SM,'scope','Vishnu (quoted): simanta is not a samskara of the woman; some, as a samskara of the foetus, repeat it in each pregnancy. CONFLICT with H10 (P7-C08); Hemadri states the vyavastha: once under the woman-samskara view, every pregnancy under the foetus-samskara view.','HEM',H769,'केचिद्गर्भस्य संस्काराद्गर्भे गर्भे प्रयुञ्जते',QA('Vishnu')),
 ('H12',SM,'apavada','Satyavrata (quoted): if a woman delivers without simanta, she is to have the rite later, holding the child.','HEM',H769,'स्त्री यदाऽकृतसीमन्ता प्रसूयेत कथञ्चन',QA('Satyavrata')),
 ('H13',SM,'masa','Vishnu (as quoted by Hemadri): simanta in the 6th or 8th month. Hemadri witness for the number missing from the GRETIL e-text of ViS 27.3 (SIMANTONNAYANA-092 stays W / do-not-implement; use this record for the reading).','HEM',H768,'विष्णुः । षष्ठेऽष्टमे मासि सीमन्तोन्नयनं',QA('Vishnu')),
 ('H14',SM,'masa','Brihaspati (quoted): simanta in the 6th or 8th month.','HEM',H768,'सीमा षष्ठेऽष्टमे मासि',QA('Brihaspati')),
 ('H15',SM,'masa','Baijavapa (quoted): in the 4th, 5th or 6th month — the 5th month is not in other lists (P7-C07).','HEM',H768,'अथ सीमन्तोन्नयनं मासि चतुर्थे पञ्चमे षष्ठे वा',QA('Baijavapa')),
 ('H16',SM,'masa','Soma (as printed; attribution as in the edition): in the 6th month.','HEM',H768,'सोमः । षष्ठे सीमन्तोन्नयनं',QA('Soma (as printed)')),
 ('G1',SG,'ritual_direction','SGS 1.6.4: when the words are uttered they ask for the girl, the householders facing east and the visitors facing west.','SGS','1.6.4','prān.mukhā.gṛhyāḥ.pratyan.mukhā.āvahamānā'),
 ('G2',SG,'procedure','SGS 1.6.2: on arrival they carry flowers, fruit, barley and a water-pot.','SGS','1.6.2','abhigamane.puṣpa.phala.yavān.ādāya.uda.kumbhaś.ca'),
 ('G3',SG,'procedure','SGS 1.6.5: when both sides agree they touch a full vessel mixed with flowers, unhusked grain, barley and gold.','SGS','1.6.5','ubhayato.rucite.pūrṇa.pātrīm.abhimṛśanti'),
]
EDGES=[
 (['H11'],['H10'],'Simanta as foetus-samskara vs woman-samskara','commentary_vyavastha_source_local','Hemadri: once (Harita) under the woman-samskara view; every pregnancy (Vishnu) under the foetus-samskara view. Source-local, alternatives preserved; not a winner over the other view.'),
]
