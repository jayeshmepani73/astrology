"""Pass6 batch1: Vishvakarma Prakasha ch.10 (grihapravesha nirnaya vv.1-8, kalashuddhi vv.9-45), TransLiteral typed Sanskrit
with Hindi translation (print edition U). Verse numbers as printed in the e-text. Typos of the e-text retained in quotes.
Chapter scope: v.8 says the preceding rite is for an 'apurva' (new) house; v.32 names 'pravese trividhe' (three kinds of entry).
Verses not naming an entry type are attached to old/return entries only with flag general_entry_rule_entry_type_not_specified."""
U='https://www.transliteral.org/pages/'
def _v(page,local):
    return dict(source_work='Vishvakarma Prakasha (ch.10 Grihapravesha)',source_class='jyotisha',text_type='vastu_shastra_muhurta_chapter',
      edition='TransLiteral typed Sanskrit with Hindi translation (shloka '+page[1]+'); print edition/imprint U; verse numbers as in e-text',
      url=U+page[0]+'/view',witness='vishvakarma_prakasha_transliteral',local_copy='sources/pass5/'+local,
      source_class_mapping_note='Vastu-shastra text; corpus source_class enum has no vastu class, mapped to jyotisha because this is a kalashuddhi (muhurta) chapter')
SRC={'VK1':_v(('z100409052847','1-20'),'vishvakarma_sanskrit_1_20.txt'),'VK2':_v(('z100409053001','21-40'),'vishvakarma_sanskrit_21_40.txt'),'VK3':_v(('z100409053111','41-60'),'vishvakarma_sanskrit_41_60.txt')}
GN='griha_pravesh_new';GO='griha_pravesh_old';GT='griha_pravesh_after_travel';TR='travel';CH='chhathi_shashthi_puja'
GE={'source_activity_pair_support':'general_entry_rule_entry_type_not_specified'}
GA={'source_activity_pair_support':'general_rule_auspicious_acts_scope_stated_by_source'}
T3={'source_activity_pair_support':'direct_activity','scope_note':'v.32 names all three entry types (pravese trividhe)'}
R=' Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.'
EV=[
 # --- old house (dvandva / sapurvika / jirna) ---
 ('V1',GO,'masa','For a dvandva or sapurvika house there is no month fault (masa-dosha). Identification of dvandva/sapurvika with an old house is Interp.; Ganapati 22.22 uses sapurva for return-entry (conflict of terms kept).','VK1','10.10','द्वन्द्वसौपूर्विकगृहे मासदोषो न विद्यते'),
 ('V2',GO,'apavada','Same clause read as a source-local exception: month restrictions of vv.9-10 do not apply to dvandva/sapurvika entry.','VK1','10.10','द्वन्द्वसौपूर्विकगृहे मासदोषो न विद्यते'),
 ('V3',GO,'nakshatra','Old house (jirna): mridu/dhruva stars together with Pushya, Svati and the two Vasava stars (Dhanishtha, Shatabhisha; decoding Interp.).','VK1','10.16','पुष्यस्वातीयुतैस्तैश्च जीर्णे स्याद्वासवद्वये'),
 ('V4',GO,'guru_shukra_asta','Jupiter/Venus combustion (maudhya) is not considered for an old house (also daily travel, first feeding, new clothes, bride entry, mangala).','VK2','10.28','नित्ययाने गृहे जीर्णे प्राशने परिधानके'),
 ('V5',TR,'guru_shukra_asta','Daily/routine travel (nityayana): Jupiter/Venus combustion is not considered (same verse). Scope of nityayana undefined.','VK2','10.28','नित्ययाने गृहे जीर्णे प्राशने परिधानके'),
 # --- three kinds of entry (v.32): direct for GN, GO, GT ---
 ('V6',GO,'nakshatra','In all three kinds of entry avoid a star joined with, pierced by or just left by a malefic, or spoiled by the three portents.','VK2','10.31–32','क्रूरयुक्तं क्रूरविद्धं मुक्तं क्रूरग्रहेण च',T3),
 ('V7',GT,'nakshatra','Same v.31-32 rule for return-entry (one of the three entries; the identification of the three types with return-entry is Interp.).','VK2','10.31–32','क्रूरयुक्तं क्रूरविद्धं मुक्तं क्रूरग्रहेण च',T3),
 ('V8',GO,'eclipses','In the three kinds of entry avoid a star spoiled by an eclipse (also latta and kranti-samya).','VK2','10.32','प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम',T3),
 ('V9',GT,'eclipses','Same eclipse-star rule for return-entry (three-entry scope).','VK2','10.32','प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम',T3),
 ('V10',GN,'eclipses','Same eclipse-star rule for new-house entry (three-entry scope).','VK2','10.32','प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम',T3),
 ('V11',GO,'other_doshas','Three kinds of entry: avoid stars hit by latta and spoiled by kranti-samya (mahapata).','VK2','10.32','लत्तया निहतं यच्च क्रान्तिसाम्येन दूषितम',T3),
 ('V12',GT,'other_doshas','Same latta / kranti-samya rule for return-entry.','VK2','10.32','लत्तया निहतं यच्च क्रान्तिसाम्येन दूषितम',T3),
 # --- general entry verses (type not named) attached to GO/GT with flag ---
 ('V13',GO,'tithi','Entry: avoid rikta tithi.','VK1','10.19','रिक्तातिथिं भौमवारं शनिं वा नैव कारयेत',GE),
 ('V14',GT,'tithi','Entry: avoid rikta tithi.','VK1','10.19','रिक्तातिथिं भौमवारं शनिं वा नैव कारयेत',GE),
 ('V15',GO,'vara','Entry: avoid Tuesday and Saturday; "some praise Saturday" but fear of thieves results (attributed alternative kept).','VK1','10.19','केचिच्छनि प्रशंसन्ति चौरभीतिस्तु जायते',GE),
 ('V16',GT,'vara','Entry: avoid Tuesday and Saturday (some praise Saturday).','VK1','10.19','रिक्तातिथिं भौमवारं शनिं वा नैव कारयेत',GE),
 ('V17',GO,'lagna','Entry: not in a bad yoga, malefic lagna, movable lagna or movable navamsha; whatever is to be avoided in auspicious acts is avoided here.','VK1','10.20','कुयोगे पापलग्ने वा चरलग्ने चरांशके',GE),
 ('V18',GT,'lagna','Same lagna rule for return-entry.','VK1','10.20','कुयोगे पापलग्ने वा चरलग्ने चरांशके',GE),
 ('V19',GO,'yoga','Entry: avoid a bad yoga (kuyoga); which yogas is not listed (cross-reference to general auspicious-act rules).','VK1','10.20','शुभकर्मणि ये वर्ज्यास्ते वर्ज्यास्मिन प्रवेशने',GE),
 ('V20',GT,'yoga','Same kuyoga clause for return-entry.','VK1','10.20','शुभकर्मणि ये वर्ज्यास्ते वर्ज्यास्मिन प्रवेशने',GE),
 ('V21',GO,'lagna_shuddhi','Enter with benefics in trikona/kendra, fixed or dual lagna, malefics excluded from 2nd, trikona, kendra and 8th.','VK2','10.29','त्रिकोणकेन्द्रगैः सौम्यैः स्थिरे व्द्यंगे खलग्रहैः',GE),
 ('V22',GT,'lagna_shuddhi','Same lagna-purity rule for return-entry.','VK2','10.29','त्रिकोणकेन्द्रगैः सौम्यैः स्थिरे व्द्यंगे खलग्रहैः',GE),
 ('V23',GO,'tara_bala','Avoid the star counted 10th (karma), 16th (sanghata), 18th (samudaya), 23rd (vainashika) and 25th (manasa) from the birth star for auspicious acts.','VK2','10.33–34','जन्मभादृशमं कर्मसांघातर्क्ष तु षोडशम',GA),
 ('V24',GT,'tara_bala','Same birth-star-count exclusions (auspicious acts).','VK2','10.33–34','जन्मभादृशमं कर्मसांघातर्क्ष तु षोडशम',GA),
 ('V25',GO,'chandra_bala','Moon in the 8th nullifies all good yogas; waning Moon in 12/6/8 or lagna harms the wife.','VK2','10.39–40','अष्टमस्थे निशानाथे यदि योगशतैरपि',GE),
 ('V26',GT,'chandra_bala','Same Moon rule for return-entry.','VK2','10.39–40','अष्टमस्थे निशानाथे यदि योगशतैरपि',GE),
 ('V27',GO,'ritual_direction','Entry direction by the Sun\'s position (Sun to be on the left), per house-facing; computation of the five-house groups is Interp.','VK3','10.43','पूर्वादिशादि मुखं गेहाद्विशेद्वामो भवेद्यत',GE),
 ('V28',GT,'ritual_direction','Same Sun-on-left entry direction for return-entry.','VK3','10.43','पूर्वादिशादि मुखं गेहाद्विशेद्वामो भवेद्यत',GE),
 ('V29',GO,'masa','Enter in the month, star and weekday stated for beginning construction (general). Relation to v.10 (no month fault for dvandva) unresolved.','VK1','10.14','गृहारम्भदिने मासे धिष्ण्ये वारे विशेद्गृहम',GE),
 ('V30',GO,'other_doshas','Do not enter a house, village or town while the Sun is in Cancer, Virgo or Aquarius.','VK1','10.15','कुलीरकन्यकाकुंभे दिनेशे न विशेद्गृहम',GE),
 ('V31',GT,'other_doshas','Same Sun-sign exclusion (applies to entering a house, village or city).','VK1','10.15','कुलीरकन्यकाकुंभे दिनेशे न विशेद्गृहम',GE),
 # --- return from travel (direct, royal) ---
 ('V32',GT,'masa','After a very long absence, for the king\'s entry: solar-month (bhanu) purity is to be ensured, entry in a lunar month.'+R,'VK1','10.11','भानुशुद्धिःप्रकर्तव्या चान्द्रमासे प्रवेशनम'),
 ('V33',GT,'event_relative_day','Never enter (or depart) in the 9th year, 9th month or 9th day counted from the departure.','VK1','10.12','निर्गमान्नवमे वर्षे मासे वा दिवसेऽपि वा'),
 ('V34',TR,'event_relative_day','Departure/entry not in the 9th year, month or day from the (previous) departure (same verse, travel side).','VK1','10.12','प्रवेशं निगमं चैव नैव कुर्यात्कदाचन'),
 ('V35',GT,'apavada','If the king\'s entry and departure fall on the same day, the entry (praveshika) rules are considered, not the travel rules (source-local precedence).'+R,'VK1','10.13','तदा प्रावेशिकं चिन्त्यं बुधैर्नैव तु यात्रिकम'),
 ('V36',GT,'sequence','For kings returning from travel: vastu worship and bhuta-bali on the previous day (reading v.2-3 as one sentence is Interp.).'+R,'VK1','10.2–3','यात्रानिवृत्तौ मनुजाधिपानां वास्तवर्चनं भूतबलिं च पूर्वे'),
 ('V37',GT,'event_relative_day','Vastu worship/bali on the day before the return-entry (same v.2-3, day-offset reading).'+R,'VK1','10.2–3','यात्रानिवृत्तौ मनुजाधिपानां वास्तवर्चनं भूतबलिं च पूर्वे'),
 ('V38',GT,'procedure','Bali offered in the four directions with the "ye bhutani" mantra (procedure continuing v.2).'+R,'VK1','10.3','ये भूतानीतिमन्त्रेण चतूर्दिक्षु बलिं हरेत'),
 # --- new house (direct) ---
 ('V39',GN,'sequence','A lamp is given on the previous day, then vastu-puja.','VK1','10.4','दद्याद्दीपं पूर्वदिने वास्तुपूजां ततश्चरेत'),
 ('V40',GN,'masa','New-house entry is to be avoided altogether with the Sun in Aquarius and in Phalguna, Margashirsha, Kartika and Ashadha (v.9-10) — CONFLICTS with v.1 (Phalguna gives sons) and v.2 (Margashirsha/Ashadha middling).','VK1','10.9–10','नववेश्मप्रवेशं तु सर्वथा परिवर्जयेत'),
]
EDGES=[
 (['V35'],['GRIHA_PRAVESH_AFTER_TRAVEL:factor:apavada'],'Same-day royal departure and entry','entry_rules_over_travel_rules_source_local','Vishvakarma-local; does not state which entry rules; travel factors not cancelled outside this case.'),
 (['V2'],['V29'],'dvandva/sapurvika house','month_fault_waiver_source_local','Vishvakarma-local; does not waive stars, lagna or tithi.'),
]
