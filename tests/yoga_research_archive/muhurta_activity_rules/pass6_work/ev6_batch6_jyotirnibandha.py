"""Pass6 batch6: Jyotirnibandha (Shivaraja), Anandashrama Sanskrit Series 85, gṛhapraveśa section pp.176-177, read from page images (T).
A nibandha quoting named authorities (quoted_authority kept). Defines three entry types (13-15): apurva = new house;
sapurva = at the end of a journey; dvandva = arising from fire-fear etc."""
L='sources/pass6/scan_checks/transcriptions_pass6.txt'
SRC={'JN':dict(source_work='Jyotirnibandha (Shivaraja)',source_class='nibandha',text_type='jyotisha_nibandha',status='T',
  edition='Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177',url='https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H',witness='jyotirnibandha_anss85',local_copy=L)}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel'
QA=lambda a,**k:dict(quoted_authority=a,**k)
GE=lambda a:dict({'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'},**({'quoted_authority':a} if a else {}))
DV=' Scope: dvandva entry (arising from fire-fear etc.), the emergency branch — must be distinguished from ordinary old-house (jirna) entry; linking dvandva to the old-house profile is Interp.'
EV=[
 ('J1',GT,'scope','Rajamartanda (quoted): entry into a new house is apurva; sapurva is entry at the end of a journey; the other is called purvapurva(?).','JN','p.177 v.13','सपूर्वस्तु प्रयाणान्ते पूर्वापूर्वोऽन्य उच्यते',QA('Rajamartanda')),
 ('J2',GT,'scope','Jyotishprakasha (quoted): three kinds of house entry — apurva (first), sapurva (at the end of a journey), dvandva (arising from fire-fear etc.).','JN','p.177 v.14','यात्रावसाने च सपूर्वमेतम्',QA('Jyotishprakasha')),
 ('J3',GO,'scope','Same verse: dvandva entry arises from fire-fear etc.'+DV,'JN','p.177 v.14','द्वन्द्वाह्वयं चाग्निभयादिजातं',QA('Jyotishprakasha')),
 ('J4',GT,'nakshatra','Sapurva (return) entry only in fixed and maitra stars that are pure.','JN','p.177 v.15','सपूर्वः स्थिरैर्मित्रभैरेव',QA('Jyotishprakasha (continuing)')),
 ('J5',GO,'nakshatra','The other (dvandva) entry in Ashvini, Mula, Shravana and the construction stars.'+DV,'JN','p.177 v.15','ऽन्योऽश्विमूलाच्युतारम्भधिष्ण्यैः',QA('Jyotishprakasha (continuing)')),
 ('J6',GN,'nakshatra','Apurva entry in the construction stars; some call Hasta middling.','JN','p.177 v.15','अपूर्वः प्रवेशो गृहारम्भधिष्ण्ये विधेयः',QA('Jyotishprakasha (continuing)')),
 ('J7',GT,'nakshatra','Vrittashata (quoted): for kings, entry on return from a journey is auspicious under mridu and dhruva stars.','JN','p.177 v.16','भूपानां मृदुभिर्ध्रुवैः प्रविशनं यात्रानिवृत्तौ शुभं',QA('Vrittashata')),
 ('J8',GT,'nakshatra','Ratnakosha (quoted): king\'s house entry in Pushya, Dhanishtha, mridu, Varuna, Rohini(?) and the three Uttaras, Moon not waning, non-rikta tithi (return not named; YY 16.13 parallel).','JN','p.177 v.17','अक्षीणचन्द्रे शुभदो नृपस्य तिथावरिक्ते च गृहप्रवेशः',QA('Ratnakosha',source_activity_pair_support='general_entry_rule_entry_type_not_specified')),
 ('J9',GT,'paksha','Same Ratnakosha verse: Moon not waning (relation to shukla paksha Interp.).','JN','p.177 v.17','अक्षीणचन्द्रे शुभदो नृपस्य',GE('Ratnakosha')),
 ('J10',GO,'nakshatra','Sharngadhara (quoted): old house (jirna) in Pushya, Svati, the dhruva/maitra stars and the two Vasava stars.','JN','p.176 v.11','पुष्यस्वातियुतैस्तैश्च जीर्णं तु वासवद्वये',QA('Sharngadhara')),
 ('J11',GO,'time_of_day','Narada (quoted): entry by day or by night is auspicious (avoiding Sun/Tue, rikta, amavasya).','JN','p.176 v.6','दिवा वा यदि वा रात्रौ प्रवेशो मङ्गलप्रदः',GE('Narada')),
 ('J12',GT,'time_of_day','Same Narada verse for return-entry (type not named).','JN','p.176 v.6','दिवा वा यदि वा रात्रौ प्रवेशो मङ्गलप्रदः',GE('Narada')),
 ('J13',GO,'time_of_day','Vasishtha (quoted) on night: day entry auspicious; at night with Sun and Moon strong; not on Friday night(?) or without (excluding) Sunday/its tithi at night — reading of the second half partly uncertain (Interp.).','JN','p.176 v.7','दिवा प्रवेशः शुभदः',GE('Vasishtha')),
 ('J14',GO,'vara','Weekday fruits of entry: fire on Sunday(?)/Tuesday; growth on Monday; wealth on Wed/Thu/Fri; Saturday stable but fear of thieves.','JN','p.176 vv.8-9','चन्द्रजार्यसितवासरेषु तु श्रीकरं',GE(None)),
 ('J15',GT,'vara','Same weekday fruits for return-entry.','JN','p.176 vv.8-9','चन्द्रजार्यसितवासरेषु तु श्रीकरं',GE(None)),
 ('J16',GO,'tithi','Avoid rikta and amavasya (Narada quoted; also v.5 avoids Sun/Tue, rikta, ama, kuyoga).','JN','p.176 v.5','सूर्यारवारौ रिक्तामाकुयोगानपि वर्जयेत्',GE('Narada(?) v.5')),
 ('J17',GO,'guru_shukra_asta','Narada (quoted): entry auspicious when Jupiter and Venus are visible (not combust). CONFLICTS with Vishvakarma 10.28 (no maudhya for old house).','JN','p.176 v.4','शुभः प्रवेशो देवेज्यशुक्रयोर्दृश्यमानयोः',GE('Narada')),
 ('J18',GT,'guru_shukra_asta','Same Narada clause for return-entry.','JN','p.176 v.4','शुभः प्रवेशो देवेज्यशुक्रयोर्दृश्यमानयोः',GE('Narada')),
 ('J19',GT,'ayana','Shripati (quoted): entry into a new house and of kings on return from a journey in uttarayana; vastu worship and bhutabali on the previous day.','JN','p.176 v.1','अथ प्रवेशो नवमन्दिरस्य यात्रानिवृत्तावथ भूपतीनाम्',QA('Shripati')),
 ('J20',GT,'event_relative_day','Shripati (quoted): vastu-archana and bhutabali on the previous day (royal return-entry and new house).','JN','p.176 v.1','पूर्वदिने विधेयं वास्त्वर्चनं भूतबलिश्च सम्यक्',QA('Shripati')),
 ('J21',GT,'masa','Narada (quoted): entry middling in Margashirsha (saumya) and Kartika; good in Magha, Phalguna, Vaishakha, Jyeshtha (type not named).','JN','p.176 v.3','माघफाल्गुनवैशाखज्येष्ठमासेषु शोभनः',GE('Narada')),
 ('J22',GO,'masa','Vyavaharatattva (quoted): uttarayana and Shravana, Margashirsha, Pausha (kept verbatim; tension with MC 13.1 month list noted, unresolved); type not named.','JN','p.176 v.2','सौम्यायने श्रावणमार्गपौषे',GE('Vyavaharatattva')),
 ('J23',GT,'nakshatra','Ratnakosha (quoted): the entry star should be free of all planets; some sages call it auspicious when joined with benefics (attributed alternative).','JN','p.177 v.20','सर्वग्रहैर्विमुक्तं प्रवेशभं शस्यते प्रयत्नेन',GE('Ratnakosha')),
 ('J24',GO,'ritual_direction','Enter by the star of the direction the door faces (dvara-nakshatra).','JN','p.176 v.5','यद्दिङ्मुखं गृहद्वारं तद्द्वारर्क्षे गृहं विशेत्',GE(None)),
]
EDGES=[]
