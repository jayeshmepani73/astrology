"""Pass6 batch9: (Vriddha-)Vasishtha Samhita (jyotisha) ch.38 grihapravesha and ch.12 vv.23-24, read from page images (T).
Defines three entry types (v.3) and states (v.2) that kalashuddhi is not required for dvandva and sapurva entries."""
L='sources/pass6/scan_checks/transcriptions_pass6.txt'
SRC={'VVS':dict(source_work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)',source_class='jyotisha',text_type='jyotisha_samhita',status='T',
  edition='Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155',url='https://archive.org/details/zvcn-vasishtha-samhita-vasishtha',witness='vriddha_vasishtha_samhita_lvp',local_copy=L)}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel';TR='travel'
T3={'source_activity_pair_support':'direct_activity','scope_note':'source names the three entry types (trividha pravesha)'}
DV=' Dvandva = entry arising from fire-fear etc. (v.3); linking it to the old-house profile is Interp.'
EV=[
 ('VS1',GT,'scope','Three entry types: apurva = first entry; supurva (sapurva) = at the end of a journey; dvandva = arising from fire-fear etc.','VVS','38.3','यात्रावसाने च सुपूर्वसंज्ञः'),
 ('VS2',GT,'apavada','Kalashuddhi (the seasonal/period purity, i.e. ayana, month, Jupiter-Venus strength of v.1 — Interp.) is required for new entry but never for dvandva and sapurva entries; for them, a day with pure panchanga for entry and a good lagna, with vastu worship as before.','VVS','38.2','नवप्रवेशेऽप्यथ कालशुद्धिर्न द्वंद्वसौपूर्वकयोः कदाचित्'),
 ('VS3',GO,'apavada','Same v.2 for dvandva entry: no kalashuddhi requirement.'+DV,'VVS','38.2','नवप्रवेशेऽप्यथ कालशुद्धिर्न द्वंद्वसौपूर्वकयोः कदाचित्'),
 ('VS4',GT,'procedure','For dvandva/sapurva: on an entry day with pure panchanga and a good lagna, vastu worship as before.','VVS','38.2','प्रवेशपंचांगदिने सुलग्ने वास्त्वर्चनं पूर्ववदत्र कार्य्यम्'),
 ('VS5',GN,'ayana','New-house entry in uttarayana, with Jupiter and Venus strong, bright fortnight, auspicious weekday, after vastu worship and bhutabali.','VVS','38.1','अथ प्रवेशो नवसद्मनश्च सौम्यायने जीवसिते बलाढ्ये'),
 ('VS6',GO,'time_of_day','Day entry auspicious; at night by the strength of Sun and Moon(?), except Wednesday night and the night of the preceding tithi (reading Interp.); entry type not named.','VVS','38.4','दिवा प्रवेशः शुभदः',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS7',GT,'time_of_day','Same v.4 day/night rule for return-entry (type not named).','VVS','38.4','दिवा प्रवेशः शुभदः',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS8',GT,'tithi','In all three entries avoid rikta, amavasya and dagdha tithi.','VVS','38.7','विवर्ज्जनीयं त्रिविधप्रवेशे',T3),
 ('VS9',GO,'tithi','Same v.7 (three entries): avoid rikta, amavasya, dagdha tithi.'+DV,'VVS','38.7','विवर्ज्जनीयं त्रिविधप्रवेशे',T3),
 ('VS10',GT,'vara','In all three entries avoid Sunday and Tuesday (dinesha, bhusunu).','VVS','38.7','दग्धतिथिं दिनेशभूसूनुषड्गेमिनेंदुदृष्टिम्',T3),
 ('VS11',GO,'vara','Same v.7 for dvandva entry: avoid Sunday and Tuesday.'+DV,'VVS','38.7','दग्धतिथिं दिनेशभूसूनुषड्गेमिनेंदुदृष्टिम्',T3),
 ('VS12',GT,'nakshatra','In all three entries avoid a star occupied or pierced by a malefic.','VVS','38.7','क्रूरग्रहाधिष्ठितविद्धभं च',T3),
 ('VS13',GT,'nakshatra','The three entries give long life etc. in Chitra, the Uttaras, Rohini (dhatr), Mrigashira (shashanka), Anuradha, Dhanishtha, Revati, Shatabhisha (decoding Interp.).','VVS','38.10','आयुर्धनारोग्यसुपुत्रपौत्रसुकीर्तिदः स्यात्त्रिविधः प्रवेशः',T3),
 ('VS14',GO,'nakshatra','Same v.10 star list for dvandva entry.'+DV,'VVS','38.10','आयुर्धनारोग्यसुपुत्रपौत्रसुकीर्तिदः स्यात्त्रिविधः प्रवेशः',T3),
 ('VS15',GT,'tara_bala','Entry in the three types judged by the rising sign\'s place from the doer\'s birth sign (results by position).','VVS','38.14–15','प्रवेशे सदैव नूनं त्रिविधे विचिन्त्यम्',T3),
 ('VS16',GT,'chandra_bala','Moon strength (nishisha) and tara strength on a panchanga-pure day; Moon not in lagna, 12th, 6th, 8th (vv.12, 16; type not named).','VVS','38.12','पंचांगसंशुद्धदिने निशीशताराबले',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS17',GT,'lagna','Fixed or dual rising sign with benefic aspect; never a movable navamsha lagna, not the 8th from birth (type not named).','VVS','38.12–13','कार्यः प्रवेशो न चरांशलग्ने',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS18',GT,'lagna_shuddhi','Benefics in kendra/trikona/3/2/11, malefics in 3/6/11, Moon not in lagna/12/6/8 (type not named).','VVS','38.16','केंद्रत्रिकोणत्रिधनायसंस्थैः शुभैस्त्रिषष्ठायगतैः खलैश्च',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS19',GO,'paksha','Bright fortnight for growth; dark fortnight up to the 10th (v.9, continuing the first-entry month verse; scope for other types Interp.).','VVS','38.9','शुक्ले च पक्षे सुतरां प्रवृद्ध्यै कृष्णे च यावद्दशमी च तावत्',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS20',GT,'paksha','Same v.9 for return-entry (type not named).','VVS','38.9','शुक्ले च पक्षे सुतरां प्रवृद्ध्यै कृष्णे च यावद्दशमी च तावत्',{'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}),
 ('VS21',GT,'event_relative_day','Pravesha-navami: the 9th day from departure; prayana-navami: the 9th day from entry; the three navamis are always fatal to the traveller in a journey (context: travel/returning entry).','VVS','12.23–24','नवमदिनं निर्गमतः प्रवेशनवमीति विख्याता'),
 ('VS22',TR,'event_relative_day','Prayana-navami: do not depart on the 9th day from the (return) entry (same verse).','VVS','12.24','नवमदिनं प्रवेशाद्यत्प्रयाणनवमी च नवमदिनम्'),
 ('VS23',GN,'masa','First entry: Magha wealth, Phalguna sons and wealth, Chaitra loss, Vaishakha cattle and sons; Jyeshtha and following months loss and enemy fear.','VVS','38.8','माघेऽर्थलाभः प्रथमप्रवेशे'),
]
EDGES=[(['VS2'],['GRIHA_PRAVESH_AFTER_TRAVEL:factor:ayana','GRIHA_PRAVESH_AFTER_TRAVEL:factor:masa','GRIHA_PRAVESH_AFTER_TRAVEL:factor:guru_shukra_asta'],'sapurva / dvandva entry','kalashuddhi_not_required_source_local','Vasishtha-Samhita-local; which factors make up kalashuddhi is not enumerated here (Interp.); other works (e.g. MC 13.1, Vishvakarma 10.11) state month rules for royal return-entry — conflict kept.')]
