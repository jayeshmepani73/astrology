"""Pass7 batch2: Pramitakshara on MC 13.2, rows 7-9 of pdf 236 (image-checked T; rows 0-6 were pass6 batch5).
Local copy = sources/pass7/scan_checks/transcriptions_pass7.txt."""
L='sources/pass7/scan_checks/transcriptions_pass7.txt'
SRC={'PR':dict(source_work='Muhurta Chintamani with Pramitakshara commentary',source_class='jyotisha',text_type='electional_treatise_commentary',status='T',
   edition='Digital Library of India scan 2015.344819 (lithograph; imprint not yet read); pdf 236, commentary on 13.2, rows 7-9',url='https://archive.org/details/in.ernet.dli.2015.344819',witness='mc_pramitakshara_dli',local_copy=L,commentary_layer='Pramitakshara')}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel'
LOC='pdf 236 rows 8-9 (on 13.2)'
EV=[
 ('R1',GN,'masa','Pramitakshara: "with the construction months" lays down the rule for all three kinds of entry; the uttarayana months are auspicious for the three-fold entry.','PR',LOC,'विधानादुत्तरायणीयमासास्त्रिविधगृहप्रवेशे शुभाः'),
 ('R2',GT,'masa','Same: uttarayana months auspicious for all three kinds of entry (includes the return/sapurva entry by the commentator\'s "three-fold").','PR',LOC,'विधानादुत्तरायणीयमासास्त्रिविधगृहप्रवेशे शुभाः'),
 ('R3',GO,'masa','Same: uttarayana months auspicious for all three kinds of entry.','PR',LOC,'विधानादुत्तरायणीयमासास्त्रिविधगृहप्रवेशे शुभाः'),
 ('R4',GO,'ayana','Pramitakshara vyavastha: the dakshinayana months, Shravana etc., belong to old-house (jirna) entry. Completes pass6 P4 (rows 5-6).','PR',LOC,'दक्षिणायनीयमासाः श्रावणादयस्तु जीर्णगृहप्रवेशविषयाः'),
 ('R5',GN,'masa','Narada (as reported by Pramitakshara) calls Margashirsha and Kartika "middling" for new-house entry.','PR',LOC,'नारदो मार्गशीर्षकार्तिकयोर्नूतनप्रवेशे मध्यमत्वमाह',{'quoted_authority':'Narada (as reported)'}),
 ('R6',GO,'masa','Pramitakshara inference from Narada: by implication (arthāt) Margashirsha and Kartika are excellent for old-house entry.','PR',LOC,'अर्थाज्जीर्णगृहप्रवेशे उत्कृष्टत्व'),
 ('R7',GO,'guru_shukra_asta','Root 13.2 as embedded in this lithograph: for the old house there is no necessary consideration of (planetary) setting etc.','PR','pdf 236 row 7 (root 13.2)','नावश्यमस्तादिविचारणात्र'),
]
EDGES=[
 (['R4'],['R1'],'Dakshinayana months Shravana etc.','commentary_vyavastha_source_local','Pramitakshara assigns the dakshinayana months to old-house entry and the uttarayana months to all three; source-local only.'),
]
