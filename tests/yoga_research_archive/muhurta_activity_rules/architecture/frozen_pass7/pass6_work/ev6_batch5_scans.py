"""Pass6 batch5: scan-checked (status T) readings from Samskara Ganapati pdf 506-507, Samskara Kaustubha pdf 144 and the
Pramitakshara commentary on MC 13.2 (pdf 236). Local copy = sources/pass6/scan_checks/transcriptions_pass6.txt."""
L='sources/pass6/scan_checks/transcriptions_pass6.txt'
SRC={
 'SG':dict(source_work='Samskara Ganapati (Ramakrishna Pandit)',source_class='nibandha',text_type='samskara_nibandha',status='T',
   edition='Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449',url='https://archive.org/details/in.ernet.dli.2015.485512',witness='samskara_ganapati_dli',local_copy=L),
 'SK':dict(source_work='Samskara Kaustubha (Anantadeva)',source_class='nibandha',text_type='samskara_nibandha',status='T',
   edition='Nirnayasagar Press 1916, ed. Wasudev Laxman Shastri Panshikar; pdf 144 = folio 61',url='https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916',witness='samskara_kaustubha_nsp1916',local_copy=L),
 'PR':dict(source_work='Muhurta Chintamani with Pramitakshara commentary',source_class='jyotisha',text_type='electional_treatise_commentary',status='T',
   edition='Digital Library of India scan 2015.344819 (lithograph; imprint not yet read); pdf 236, commentary on 13.2',url='https://archive.org/details/in.ernet.dli.2015.344819',witness='mc_pramitakshara_dli',local_copy=L,commentary_layer='Pramitakshara'),
}
CH='chhathi_shashthi_puja';GO='griha_pravesh_old';GN='griha_pravesh_new'
QA=lambda a:{'quoted_authority':a}
EV=[
 ('C1',CH,'deity','Janmada goddesses dwelling in the lying-in room; purity is declared at birth for their worship (Vyasa, quoted).','SG','pdf 506 (p.448)','सूतिकावासनिलया जन्मदा नाम देवताः',QA('Vyasa')),
 ('C2',CH,'event_relative_day','On the 1st, 6th and 10th day there is no birth-impurity for a son\'s birth (for the stated acts).','SG','pdf 507 (p.449)','प्रथमे दिवसे षष्ठे दशमे चैव सर्वदा'),
 ('C3',CH,'event_relative_day','Gold gift on the 1st, 6th or 7th; bali and food-gift on the 10th.','SG','pdf 507 (p.449)','दद्यात्तु प्रथमे हेम षष्ठे वा सप्तमेऽपि वा'),
 ('C4',CH,'time_of_day','Nibandhasara (quoted): on the sixth of the first five(?) days, at midnight (nishitha), offer bali; worship the eight dikpalas; keep vigil with lamps. CONFLICTS with "first watch of night" (SK) and "purvaratre" (pass5).','SG','pdf 507 (p.449)','जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्',QA('Nibandhasara')),
 ('C5',CH,'deity','Worship the eight dikpalas at the 6th-night bali (Nibandhasara, quoted).','SG','pdf 507 (p.449)','अर्चयेदष्टदिक्पालान्',QA('Nibandhasara')),
 ('C6',CH,'procedure','Vigil with lamps and peace-recitations; figures/collyrium at the door (Nibandhasara, quoted).','SG','pdf 507 (p.449)','कृत्वा जागरणं दीपैः सूक्तैश्च शान्तिपाठकैः',QA('Nibandhasara')),
 ('C7',CH,'time_of_day','The sixth night is to be specially guarded; night vigil, food-gift and bali (attributed to Markandeya Purana; not found in GRETIL Markandeya 1-93).','SG','pdf 507 (p.449)','रक्षणीया तथा षष्ठी निशा तत्र विशेषतः',QA('Markandeya Purana (as quoted)')),
 ('C8',CH,'procedure','Men with weapons and women with dance/song keep vigil at night (same quotation; reading "janmadanam tatha balih" noted as variant).','SG','pdf 507 (p.449)','पुरुषाः शस्त्रहस्ताश्च नृत्यगीतैश्च योषितः',QA('Markandeya Purana (as quoted)')),
 ('C9',CH,'event_relative_day','Narada (quoted): on the 7th day after birth a killing death comes; protection that day; evening worship of Vighnesha with cakes. CONFLICTS on the day (6th vs 7th).','SG','pdf 507 (p.449)','जननात्सप्तमे वाऽह्नि मृत्युरायाति घातकः',QA('Narada')),
 ('C10',CH,'time_of_day','Narada (quoted): evening (sayahna) worship of Vighnesha with various cakes.','SG','pdf 507 (p.449)','सायाह्ने पूज्य विघ्नेशमपूपैश्च पृथग्विधैः',QA('Narada')),
 ('C11',CH,'deity','Vighnesha (Ganesha) worshipped on the 7th-day protection (Narada, quoted).','SG','pdf 507 (p.449)','सायाह्ने पूज्य विघ्नेशमपूपैश्च पृथग्विधैः',QA('Narada')),
 ('K1',CH,'time_of_day','Puja procedure: on the 5th or a following day, in the first watch of the night (spacing normalised).','SK','pdf 144 (f.61)','पंचमादिदिने रात्रेः प्रथमयामे'),
 ('K2',CH,'event_relative_day','The "ca" extends the no-impurity days to the 5th and 8th as well (commentary on the 1st/6th/10th rule).','SK','pdf 144 (f.61)','चकारात्पंचमाष्टमयोरपि'),
 ('K3',CH,'deity','Janmada deities: Skanda, Raka etc., and Jivantika; Shashthi also called Jivanti, Skanda, Raka, Anumati, Sinivali, Kuhu, Bhagavati on the sword etc.','SK','pdf 144 (f.61)','स्कंदस्वराकादीनांजन्मदानांजीवंतिकायाश्चपूजनंकरिष्ये'),
 ('K4',CH,'ritual_location','Images drawn on the wall (or on rice heaps) for the Janmada worship.','SK','pdf 144 (f.61)','ततःकुड्यादिलिखितप्रतिमासुतंदुलपुंजेषुवाजन्मदाः'),
 ('K5',CH,'procedure','Father etc. of the child performs achamana and desha-kala sankirtana, then worships (procedure start).','SK','pdf 144 (f.61)','कुमारस्यपित्रादिराचमनादिदेशकालसंकीर्तनांते'),
 ('P1',GO,'scope','Pramitakshara: jirna = an old house or one built by another; repair after fire, heavy rain, royal wrath etc.','PR','pdf 236 (on 13.2)','जीर्णे पुरातने ऽन्येनिर्मिते गृहे'),
 ('P2',GO,'masa','Pramitakshara: for an old house all the months stated earlier apply, and also Margashirsha, Kartika and Shravana.','PR','pdf 236 (on 13.2)','मार्गोर्जयोः मार्गशीर्षकार्तिकयोः'),
 ('P3',GO,'masa','Sanatkumara (quoted): enter with the months, stars and weekdays stated for starting construction; the commentator: here the construction months are stated generally for entry.','PR','pdf 236 (on 13.2)','अत्र सामान्यतो गृहारंभोदिता मासा गृहप्रवेशेऽभिहिताः',QA('Sanatkumara')),
 ('P4',GO,'ayana','Pramitakshara reconciles a contradiction: entry is elsewhere restricted to uttarayana, but Shravana, Kartika, Margashirsha are not in uttarayana; hence an arrangement (vyavastha) between new and old house entry — the Narada months outside uttarayana belong to old-house entry (reading of rows 5-6 moderate confidence; Interp.).','PR','pdf 236 (on 13.2)','श्रावणकार्त्तिकमार्गशीर्षाणामुत्तरायणत्वाभावात्'),
 ('P5',GN,'ayana','Same Pramitakshara reconciliation: uttarayana restriction applies to new-house entry (reading moderate confidence; Interp.).','PR','pdf 236 (on 13.2)','नूतनजीर्णगृहप्रवेशव्यवस्था'),
]
EDGES=[
 (['P4'],['GRIHA_PRAVESH_OLD:factor:masa'],'Old house vs new house months','commentary_vyavastha_source_local','Pramitakshara-local reconciliation of uttarayana vs Narada months; not a cross-work rule.'),
]
