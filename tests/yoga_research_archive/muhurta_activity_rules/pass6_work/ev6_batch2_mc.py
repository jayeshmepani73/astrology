"""Pass6 batch2: Muhurta Chintamani ch.13 (grihapravesha) and 11.109, Sanskrit Wikisource raw wikitext fetched 2026-11-12
(local copy sources/pass6/typed/mc_raw.txt; print edition U, same witness as pass4). E-text typo 'यत्रानिवृतौ' (for yātrānivṛttau) retained.
13.1 names king's return from travel AND new house; 13.3-5 do not name an entry type (flagged for old/return use)."""
SRC={'MC':dict(source_work='Muhurta Chintamani',source_class='jyotisha',text_type='electional_treatise',
  edition='Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses',
  url='https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः',witness='mc_wikisource',local_copy='sources/pass6/typed/mc_raw.txt')}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel'
GE={'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}
R=' Royal scope (nṛpateḥ); ordinary householder application Interp.'
EV=[
 ('M1',GT,'ayana','King\'s entry on return from travel (and new house): in uttarayana (saumyayana).'+R,'MC','13.1','सौम्यायने ज्येष्ठतपोऽन्त्यमाधवे'),
 ('M2',GT,'masa','Same verse: months Jyeshtha, Magha (tapas), Phalguna (antya) and Vaishakha (madhava) for the return-entry.'+R,'MC','13.1','सौम्यायने ज्येष्ठतपोऽन्त्यमाधवे'),
 ('M3',GT,'lagna','Same verse: fixed rising sign in upachaya from the birth star/lagna.'+R,'MC','13.1','र्जन्मर्क्षलग्नोपचयोदये स्थिरे'),
 ('M4',GT,'scope','MC 13.1 explicitly covers the king\'s entry after return from a journey together with a new house (e-text spelling यत्रानिवृतौ).'+R,'MC','13.1','यत्रानिवृतौ नृपतेर्नवे गृहे'),
 ('M5',GO,'ayana','Old house / fear of fire etc.: MC 13.2 adds Margashirsha, Kartika and Shravana, which are outside uttarayana; whether 13.1\'s uttarayana clause still applies is not stated in 13.2 (Pramitakshara reconciles: see P6 scan batch).','MC','13.2','मार्गोर्जयोः श्रावणिकेऽपि सन् स्यात्'),
 ('M6',GO,'sequence','Vastu worship and bhuta-bali on mridu, dhruva, kshipra, chara stars or Mula (before entry; entry type not named).','MC','13.3','वास्त्वर्चनं भूतबलिं च कारयेत्',GE),
 ('M7',GT,'sequence','Same vastu-archana/bhuta-bali clause for return-entry.','MC','13.3','वास्त्वर्चनं भूतबलिं च कारयेत्',GE),
 ('M8',GO,'lagna_shuddhi','Lagna: benefics in trikona, kendra, 11th, 2nd, 3rd; malefics in 3, 6, 11.','MC','13.3','त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः',GE),
 ('M9',GT,'lagna_shuddhi','Same lagna rule for return-entry.','MC','13.3','त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः',GE),
 ('M10',GO,'tithi','Avoid rikta and amavasya (darsha).','MC','13.4','व्यर्काररिक्ताचरदर्शचैत्रे',GE),
 ('M11',GT,'tithi','Avoid rikta and amavasya.','MC','13.4','व्यर्काररिक्ताचरदर्शचैत्रे',GE),
 ('M12',GO,'vara','Avoid Sunday and Tuesday.','MC','13.4','व्यर्काररिक्ताचरदर्शचैत्रे',GE),
 ('M13',GT,'vara','Avoid Sunday and Tuesday.','MC','13.4','व्यर्काररिक्ताचरदर्शचैत्रे',GE),
 ('M14',GO,'lagna','Avoid movable (cara) lagna.','MC','13.4','व्यर्काररिक्ताचरदर्शचैत्रे',GE),
 ('M15',GO,'tara_bala','Not the birth star or the 8th from birth sign (vijanurbha-mrtyu).','MC','13.4','शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ',GE),
 ('M16',GT,'tara_bala','Same birth-star exclusion for return-entry.','MC','13.4','शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ',GE),
 ('M17',GO,'procedure','Enter with a water-filled pot and Brahmins in front.','MC','13.4','अग्रेऽम्बुपूर्णं कलशं द्विजांश्च कृत्वा विशेद्वेश्म भकूटशुद्धम्',GE),
 ('M18',GT,'procedure','Same water-pot procedure for return-entry.','MC','13.4','अग्रेऽम्बुपूर्णं कलशं द्विजांश्च कृत्वा विशेद्वेश्म भकूटशुद्धम्',GE),
 ('M19',GT,'chandra_bala','Bhakuta (Moon-sign relation) purity required at entry; computation not defined here (Interp.).','MC','13.4','विशेद्वेश्म भकूटशुद्धम्',GE),
 ('M20',GO,'ritual_direction','Sun on the left by house facing (5-house groups from 8th/5th/2nd/11th).','MC','13.5','वामो रविमृत्युसुतार्थलाभतोऽ',GE),
 ('M21',GT,'ritual_direction','Same Sun-on-left rule for return-entry.','MC','13.5','वामो रविमृत्युसुतार्थलाभतोऽ',GE),
 ('M22',GT,'procedure','Royal entry: having entered his own house in a good lagna, the king honours artisans, astrologers, ritualists and citizens with land, gold and cloth.'+R,'MC','13.7','एवं सुलग्ने स्वगृहं प्रविश्य',GE),
]
EDGES=[]
