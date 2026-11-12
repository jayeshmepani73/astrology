"""Pass7 batch1: Muhurta Martanda (Narayana) — image-checked (T) readings from IA muhurta-martanda_202112
(root + Martandavallabha Sanskrit tika; Hindi Martandapriya not recorded as rule evidence). Leaf n = printed page + 17.
Local copy = sources/pass7/scan_checks/transcriptions_pass7.txt. Other two scans (gxdx 1904 Khemraj; crzy Gangavishnu) used only
as OCR-level concordance for 3.4 and 6.20 (same root verses present)."""
L='sources/pass7/scan_checks/transcriptions_pass7.txt'
SRC={'MM':dict(source_work='Muhurta Martanda (Narayana)',source_class='jyotisha',text_type='electional_treatise',status='T',
   edition='archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17',
   url='https://archive.org/details/muhurta-martanda_202112',witness='muhurta_martanda_ia_202112',local_copy=L),
 'MMV':dict(source_work='Muhurta Martanda (Narayana)',source_class='jyotisha',text_type='electional_treatise_commentary',status='T',
   edition='archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17',
   url='https://archive.org/details/muhurta-martanda_202112',witness='muhurta_martanda_ia_202112',local_copy=L,commentary_layer='Martandavallabha')}
SM='simantonnayana';GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel';SG='sagai_vagdana';VV='vivah';TR='travel'
GE={'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}
QA=lambda a,**k:dict(quoted_authority=a,**k)
P24='3.4 (p.24, n41)';P197='6.20 (p.197, n214)'
EV=[
 ('S1',SM,'masa','Simanta (the second rite, "aparam") in the 4th, 6th or 8th month (pumsavana, the first, in the 2nd/3rd).','MM',P24,'प्रथमकमपरं तुर्यषष्ठाष्टमेषु'),
 ('S2',SM,'tithi','Simanta on a tithi other than parvan and rikta tithis.','MM',P24,'पर्वरिक्तोनतिथ्याम्'),
 ('S3',SM,'lagna_shuddhi','Simanta with benefics in the 12th and 5th houses.','MM',P24,'सीमंताख्यंच सत्सुव्ययसुतगृहयोः'),
 ('S4',SM,'nakshatra','For both rites a male (pum-) star is stated (pumbha); which stars are male is not listed in this verse.','MM',P24,'प्रोक्तंपुङ्भलग्नं ग्रहबलमनयोर्योज्यमाद्यश्च पक्षः'),
 ('S5',SM,'lagna','For both rites (anayoḥ) lagna and planetary strength are to be applied (lagna sign class not further stated in this verse).','MM',P24,'प्रोक्तंपुङ्भलग्नं ग्रहबलमनयोर्योज्यमाद्यश्च पक्षः'),
 ('S6',SM,'paksha','For both rites the "first" (ādya) fortnight; which fortnight is first is not defined in the verse (Interp. left open).','MM',P24,'योज्यमाद्यश्च पक्षः'),
 ('S7',SM,'vara','Root names Sun, Thursday, Tuesday with the male star in the pumsavana clause; extension to simanta rests on the Martandavallabha reading of "anayoḥ" (commentary layer; agrees with MC SIMANTONNAYANA-002, sides against Raman/Narada-in-JN).','MM',P24,'पुंभेऽर्केज्यारवारे',{'commentary_layer':'Martandavallabha (scope extension)','source_activity_pair_support':'cross_reference_interp'}),
 ('E1',GN,'nakshatra','Apurva (new) entry in the stars stated for starting construction.','MM',P197,'प्रारंभोदितभैःप्रवेश उदितोऽपूर्वः'),
 ('E2',GN,'scope','Martandavallabha: apurva = the first entry into a new house.','MMV',P197,'अपूर्वोनामनूतनगृहेप्रथमःप्रवेश'),
 ('E3',GT,'nakshatra','Sapurva entry in fixed (dhruva) and maitra (Anuradha) stars (agrees with Jyotirnibandha GRIHA_PRAVESH_AFTER_TRAVEL-061).','MM',P197,'सपूर्वःस्थिरैर्मैत्रैश्च'),
 ('E4',GT,'scope','Martandavallabha: sapurva = the entry made at the end of a journey.','MMV',P197,'सपूर्वोनामयात्रावसानेयःक्रियते'),
 ('E5',GO,'nakshatra','Dvyatmaka entry in the construction stars together with Shravana (acyuta), Mula and Ashvini (dasra). Subtype: dvyatmaka = re-entry into a house destroyed by fire etc. (MM name; JN/VVS call it dvandva).','MM',P197,'च्युतमूलदस्रसहितैरारंभभैर्द्व्यात्मकः',{'scope_note':'dvyatmaka/dvandva subtype of old/emergency entry'}),
 ('E6',GO,'scope','Martandavallabha: dvyatmaka = the entry made again into a house destroyed by fire etc.','MMV',P197,'द्व्यात्मकोनाम अग्न्यादिनानष्टगृहे पुनर्यःक्रियते',{'scope_note':'dvyatmaka/dvandva subtype'}),
 ('E7',GN,'time_of_day','House-related acts are prescribed by day only; entry at night only "in some cases" (kvacit; which cases is not stated in the root).','MM',P197,'कृत्यं वेश्मभवं दिवैव विहितं रात्रौ प्रवेशः क्वचित्',GE),
 ('E8',GO,'time_of_day','Same day-only / night-entry-sometimes clause.','MM',P197,'कृत्यं वेश्मभवं दिवैव विहितं रात्रौ प्रवेशः क्वचित्',GE),
 ('E9',GT,'time_of_day','Same day-only / night-entry-sometimes clause.','MM',P197,'कृत्यं वेश्मभवं दिवैव विहितं रात्रौ प्रवेशः क्वचित्',GE),
 ('E10',GN,'nakshatra','Kalasha-chakra type exclusion: five stars from the Sun\'s star, and eight counted from the 14th, are not good for entry.','MM',P197,'सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्',GE),
 ('E11',GO,'nakshatra','Same Sun-star-counted exclusion for entry.','MM',P197,'सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्',GE),
 ('E12',GT,'nakshatra','Same Sun-star-counted exclusion for entry.','MM',P197,'सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्',GE),
 ('V1',VV,'event_relative_day','Bhrigu (quoted in Martandavallabha on 4.51): if a death occurs in either family after the vagdana, the marriage should not be performed (fault of loss to one\'s side). Period not stated in this quote.','MMV','4.51 comm. (p.142, n159)','वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः तदोद्वाहोनैवकार्यःस्वपक्षक्षयदोषतः',QA('Bhrigu')),
 ('V2',SG,'event_relative_day','Same Bhrigu quote: a death in either family after vagdana blocks the marriage (betrothal-relative condition).','MMV','4.51 comm. (p.142, n159)','वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः',QA('Bhrigu')),
 ('V3',VV,'apavada','Jyotishprakasha (quoted): even in an adverse event (pratikula) the marriage may be done within a month after performing a shanti and giving a cow, the vagdana etc. being done again; the commentator restricts this to a grown girl (praudha) when a parent dies.','MMV','4.51 comm. (p.144, n161)','प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात्',QA('Jyotishprakasha',scope_note='praudha kanya on parent death (commentator)')),
 ('V4',SG,'apavada','Same Jyotishprakasha quote: after shanti and gift of a cow, the vagdana etc. are performed again (re-betrothal).','MMV','4.51 comm. (p.144, n161)','शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः',QA('Jyotishprakasha',scope_note='praudha kanya on parent death (commentator)')),
 ('V5',VV,'scope','Commentator\'s restriction of the Jyotishprakasha exception: to a grown girl when a parent has died.','MMV','4.51 comm. (p.144, n161)','इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्'),
 ('V6',VV,'apavada','Jyotihsagara (quoted): in famine, collapse of the realm or danger to the parents\' life, for a grown girl one does not wait out the adverse event.','MMV','4.51 comm. (p.144, n161)','दुर्भिक्षेराष्ट्रभंगेचपित्रोर्वाप्राणसंशये',QA('Jyotihsagara')),
 ('T1',TR,'apavada','Facing Venus/Mercury is not harmful: within one\'s own village, one city, own house, a four-faced/four-hall house, marriages, bride\'s entry, royal fear, famine, pilgrimage, on the master\'s order, and for Bhrigu, Vasishtha, Atri, Angiras, Kashyapa, Bharadvaja and Vatsa gotras.','MM','7.12 (p.216, n233)','हितकरं यानं सितज्ञोन्मुखम्'),
 ('T2',TR,'apavada','When the Moon is in Revati (pūṣabha)–Aries portion Venus is "blind" and travel facing Venus is good (Garga, quoted: from Revati to the first quarter of Krittika).','MM','7.13 (p.218, n235)','चंद्रे पूषभमेषगे सति सितोऽन्धःस्यात्तदा संमुखं यानं सत्'),
 ('T3',TR,'apavada','In necessity, travel west/east by reversing Venus (go west when Venus is in the east half, and vice versa) — urgent-travel branch.','MM','7.13 (p.218, n235)','परपूर्वयोःसितविपर्यासात्सदाऽऽवश्यके'),
 ('T4',GT,'apavada','Garga (quoted): while the Moon is from Revati to the first quarter of Krittika Venus is blind, auspicious for entry and departure (entry type not specified).','MMV','7.13 comm. (p.218, n235)','तावदंधोभवेच्छुक्रःप्रवेशेनिर्गमेशुभः',dict(quoted_authority='Garga',**GE)),
]
EDGES=[
 (['V5'],['V1'],'Grown girl (praudha) when a parent has died','commentary_restriction_source_local','Martandavallabha states that the Jyotishprakasha exception (V3) applies to a praudha girl on a parent\'s death; Bhrigu (V1) stands otherwise. Source-local only.'),
]
