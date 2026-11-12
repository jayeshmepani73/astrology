"""Pass6 batch8: dharma-text greeting duties on return from a journey (viprosya), GRETIL. Related-rite context only."""
G='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/'
SRC={'Manu':dict(source_work='Manusmrti',source_class='smriti',text_type='dharmashastra',edition='GRETIL e-text, data entry M. Yano and Y. Ikari (Kulluka/Medhatithi eds.); not print-collated',url=G+'sa_manusmRti.htm',witness='manusmrti_gretil',local_copy='sources/pass5/gretil_txt/sa_manusmRti.txt'),
     'Gaut':dict(source_work='Gautama Dharmasutra',source_class='smriti',text_type='dharmasutra',edition='GRETIL e-text, data entry N. Watase from Gokhale ed., AnSS 61, Pune 1910',url=G+'sa_gautama-dharmasUtra.htm',witness='gautama_gretil',local_copy='sources/pass5/gretil_txt/sa_gautama-dharmasUtra.txt')}
GT='griha_pravesh_after_travel'
RT={'source_activity_pair_support':'related_rite_context_not_activity_named','scope_note':'Greeting of elders on return from a journey; no house-entry timing.'}
EV=[
 ('D1',GT,'procedure','On return from a journey, the feet of the female relatives (jnati/sambandhi) are to be clasped.','Manu','Manu_2.132','viproṣya tūpasaṃgrāhyā jñātisaṃbandhiyoṣitaḥ',RT),
 ('D2',GT,'procedure','On return from a journey, clasp the feet of the teacher\'s wives (daily salutation otherwise).','Manu','Manu_2.217','viproṣya pādagrahaṇam anvahaṃ cābhivādanam',RT),
 ('D3',GT,'procedure','Gautama: (clasping the feet) on approaching after a journey.','Gaut','GautSt_6.2','abhigamya tu viproṣya',RT),
]
EDGES=[]
