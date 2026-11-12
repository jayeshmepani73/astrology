"""Pass7d record corrections: text wins. Each edit = (id, {field:new_value}, basis, source_quote, source_local_copy)."""
TR7C='sources/pass7c/transcriptions_pass7c.txt';MC='sources/pass6/typed/mc_raw.txt';TR7='sources/pass7/scan_checks/transcriptions_pass7.txt'
DSM='sources/pass7d/z80512021020_body.txt';DSS='sources/pass7d/transcriptions_pass7d.txt'
VV5='शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।'
VVI=('VVS 27.5: the birth star ("जन्मधिष्ण्यम्") is auspicious for chaula, annaprashana, vratabandha and coronation, "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु" — '
     'but always inauspicious (अनिष्टं) in marriage, simanta, travel and similar auspicious acts; preserve named scope.')
E=[]
for i in ['VIVAH-022','SIMANTONNAYANA-022','TRAVEL-011']:
    E.append((i,dict(quote=VV5,interpretation=VVI),'quote corrected to the page reading (pass7c QUOTE conflict: "निन्द्यं" is not on VVS p.28)',VV5,TR7C))
PL1='यत्र तु सीमन्तादौ चतुर्थषष्ठाष्टममासरूपं कालत्रय विधानं तत्र शुक्रास्तादिदोषरहितः कालो ग्राह्यः सम्भवात् ।'
PL2='स क्वचित्तु कुलाचारवशात्सीमन्तादौ नियत एव कालो विवक्षितो भवेत्तदा न दोषः ।'
E.append(('SIMANTONNAYANA-012',dict(interpretation=
  'Piyushadhara on MC 5.8: for the simanta muhurta "शुक्रास्तादिदोषविचारो नास्ति, नियतमासविहितत्वात्", quoting Guru that combustion of Guru/Shukra is no fault in month-prescribed rites. '
  'LIMIT (same commentary): where simanta has a choice of three times (4th/6th/8th month), a time free of Venus-combustion etc. is to be taken where possible ("तत्र शुक्रास्तादिदोषरहितः कालो ग्राह्यः सम्भवात्"); '
  'there is no fault only when family custom fixes a single time ("कुलाचारवशात् … नियत एव कालो … तदा न दोषः").',
  pass7d_limit_quotes=[PL1,PL2],pass7d_limit_quote_kind='TRANSCRIBED',pass7d_limit_quote_local_copy=TR7C),
  'interpretation now carries Piyushadhara\'s limit from the same page (pass7c RULE conflict)',PL1,TR7C))
AQ='युग्मेषु मासेषु च षष्ठमासात्संवत्सरे वा नियतं शिशूनाम्।'
AG='छः मासों के पश्चात् सममासों में वर्ष पर्यन्त बालकों का'
E.append(('ANNAPRASHANA-017',dict(interpretation=
  'Boys: even months from the sixth ("षष्ठमासात्"), "संवत्सरे वा" — or in the year; Raina\'s Hindi gloss on the same page: even months after six months, up to a year ("वर्ष पर्यन्त"). '
  'The text does not say "after" a year. Keep timing alternatives rather than automatic intersection with all named-month lists.',
  pass7d_gloss_quote=AG,pass7d_gloss_quote_kind='TRANSCRIBED'),'"after a year" replaced by the page reading "संवत्सरे वा" / "वर्ष पर्यन्त" (pass7c RULE conflict)',AQ,TR7C))
CQ='दन्तार्कभूपधृतिदिङ्मितवासरे'
E.append(('CRADLING-001-P3C01',dict(interpretation=
  'MC 5.15 "दन्तार्कभूपधृतिदिङ्मितवासरे": cradle-mounting (दोलाधिरूढि) on day 32 (दन्त), 12 (अर्क), 16 (भूप), 18 (धृति) or 10 (दिक्) — day alternatives. '
  'Same set as Muhurta Ganapati 14.52 (CRADLING-002: 18/12/16/10/32); the earlier claim that the two differ is withdrawn.',factor='event_relative_day'),
  'day list corrected to MC 5.15 (pass7c RULE conflict); factor masa→event_relative_day because the verse counts days (वासरे), not months, matching CRADLING-002',CQ,MC))
E.append(('CRADLING-001',dict(interpretation='Cradle raising on day 32/12/16/18/10 ("दन्तार्कभूपधृतिदिङ्मितवासरे"), auspicious day, mridu/laghu/dhruva. Solar-star cradle chakra separate.'),
  'source-bundle parent carried the same wrong day list; corrected to MC 5.15 (factor of the bundle not changed)',CQ,MC))
GQ='महीपतेरेकदिने पुरात् पुरे यदा भवेतां गमनप्रवेशकौ'
E.append(('GRIHA_PRAVESH_AFTER_TRAVEL-002',dict(_move_to='travel',interpretation=
  'MC 11.80–82: when a king\'s departure from one city and entry into another fall on the same day ("महीपतेरेकदिने पुरात् पुरे यदा भवेतां गमनप्रवेशकौ"), vara/star-shula, pratishukra and yogini are not considered; '
  'the entry time is examined, not the departure ("विचार्यः सुधिया प्रवेशकालो न यात्रिकस्तत्र"). City entry (पुरप्रवेश) by a king, not house entry; royal same-day case, not every journey.',
  scope_note='city entry by a king on the day of departure (MC 11.80–81), not entry into a house',
  source_activity_pair_support='direct_activity',source_activity_pair_support_basis='MC 11.80 names the journey and city entry: "पुरात् पुरे … गमनप्रवेशकौ"',source_activity_pair_support_revision='pass7d'),
  'refiled from griha_pravesh_after_travel to travel: the verses speak of a king entering a city (पुरे), not a house (pass7c FILING conflict); ID kept',GQ,MC))
NQ='नृपतेर्नवे गृहे'
for i in ['GRIHA_PRAVESH_NEW-002-P3C01','GRIHA_PRAVESH_NEW-002-P3C02']:
    E.append((i,dict(source_activity_pair_support='direct_activity',source_activity_pair_support_basis='MC 13.1 names the new house: "नृपतेर्नवे गृहे" (the same verse also names a king\'s return from a journey, "यात्रानिवृत्तौ")',source_activity_pair_support_revision='pass7d'),
      'pass7b GE tag corrected: MC 13.1 names the entry type (new house)',NQ,MC))
SR='coinciding with the 4th, 9th or 14th lunar day'
E.append(('SURGERY_MEDICAL-005',dict(interpretation='Historical Raman surgery (p.167): surgery is to be commenced on the 4th, 9th or 14th lunar day ("coinciding with the 4th, 9th or 14th lunar day", with Aridra/Jyeshta/Aslesha/Moola, Tue/Sat, Mars powerful, 8th house unoccupied). These rikta tithis are PRESCRIBED, not avoided.',
  pass7d_polarity='prescribed_not_avoided'),'polarity stated from the page: the 4th/9th/14th are prescribed',SR,TR7C))
SK='coinciding with Chathurthi, Navami, or Chathurdhasi'
E.append(('SURGERY_MEDICAL-001-P3C05',dict(interpretation='KP p.162: operations with surgical instruments should commence on Chathurthi, Navami or Chathurdhasi (4th/9th/14th; "coinciding with Chathurthi, Navami, or Chathurdhasi"). PRESCRIBED, not avoided.',
  pass7d_polarity='prescribed_not_avoided'),'polarity stated from the page: the 4th/9th/14th are prescribed',SK,TR7C))
E.append(('SURGERY_MEDICAL-001',dict(interpretation='Tue/Sat, Mars strong, eighth empty; Ardra/Jyeshtha/Ashlesha/Mula coinciding with (prescribed) 4th/9th/14th; Aries/Cancer/Virgo/Taurus lagna.'),
  'source-bundle parent: "with rikta4/9/14" made explicit as prescribed (same page)',SK,TR7C))
V8='इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्'
E.append(('VIVAH-187',dict(interpretation='Jyotishprakasha (quoted): even in an adverse event (pratikula) the marriage may be done within a month after performing a shanti and giving a cow, the vagdana etc. being done again; the commentator says this applies to a grown girl (praudha), even on the death of the parents (mother and father) ("पित्रोर्मरणेपि").',
  scope_note='praudha kanya, even on the death of the parents (mother and father) (commentator, "पित्रोर्मरणेपि")'),'"a parent" → the parents (mother and father); "even on" (मरणेपि)',V8,TR7))
E.append(('VIVAH-188',dict(interpretation='Commentator on the Jyotishprakasha exception: "इत्येतत्" (this) is to be understood for a grown girl (praudha), even on the death of the parents (mother and father; पित्रोः, glossed मातापित्रोः) — "मरणेपि" is "even on the death", not "only".'),
  '"when a parent has died" → even on the death of the parents (mother and father)',V8,TR7))
E.append(('SAGAI_VAGDANA-048',dict(scope_note='praudha kanya, even on the death of the parents (mother and father) (commentator, "पित्रोर्मरणेपि")'),
  'same scope_note wording as VIVAH-187 ("on parent death") corrected to the text',V8,TR7))
J1='ज्योतिष्टोम यज्ञाची जर दीक्षा घेतलेली असेल, तर ती घेणारानें स्वतः अथवा दुसर्‍याकडून जातकर्म करुं किंवा करवूं नये. यज्ञाच्या शेवटीं अवमृथस्नान होऊन दीक्षा संपल्यावर स्वतःच तें (जातकर्म) करावें.'
J2='मृताशौच (सुतक) असतांना जर जनन होईल, तर सुतक फिटल्यावर जातकर्म करावें असें कांहीं ग्रंथकार सांगतात.'
J3='सपिंडाचें सोयर असतांनाच जर जनन होईल, तर पित्याला-स्नान, दान व जातकर्म करण्यास तत्काळ शुद्धि आहे.'
S1='ज्योतिष्टोमादिदीक्षावता स्वयमन्येन वा जातकर्म न कार्यं किं तु अवभृथस्नानांते दीक्षां विसृज्य स्वयं कार्यम् ॥'
S2='केचिन्मृताशौचे पुत्रजनने जातकर्माशौचांते कार्यमित्याहुः ॥'
S3='अन्यसपिंडाशौचमध्ये जननेपि पितुस्तात्कालिकी स्नानदानादौ जातकर्मणि च शुद्धिः ॥'
JB='TransLiteral section "धर्मसिंधु - जातकर्मसंस्कारविधि" names the rite and the sentence names "जातकर्म"'
SKL='Dharmasindhu (Sanskrit), Khemraj Shrikrishnadas, Bombay 1907, printed p.144 "अथ जातकर्म" (archive.org kict-dharmasindhu-by-kashinath-upadhyay-sanskrit-dharma, page image n172; sources/pass7d/ds_khemraj1907_n172.jpg)'
for i,q,s,n in [('JATAKARMA-004-P3C01',J1,S1,'Marathi prints "अवमृथस्नान" for अवभृथस्नान; the Sanskrit has "अवभृथस्नानांते"'),('JATAKARMA-004-P3C02',J2,S2,None),
                ('JATAKARMA-004-P3C03',J3,S3,'Marathi "सपिंडाचें सोयर" (a sapinda\'s birth impurity); the Sanskrit says "अन्यसपिंडाशौचमध्ये" (during another sapinda\'s impurity) without naming birth, and contrasts it with "मृताशौचे" in the next sentence')]:
    f=dict(quote=q,quote_kind='VQ',local_copy=DSM,source_activity_pair_support='direct_activity',source_activity_pair_support_basis=JB,source_activity_pair_support_revision='pass7d',
           source_activity_pair_support_unresolved_reason=None,pass7d_sanskrit_witness_quote=s,pass7d_sanskrit_witness_quote_kind='TRANSCRIBED',pass7d_sanskrit_witness_locator=SKL,pass7d_sanskrit_witness_local_copy=DSS)
    if n:f['pass7d_note']=n
    E.append((i,f,'settled from the downloaded Dharmasindhu jatakarma section (TransLiteral Marathi, the record\'s cited URL; Sanskrit 1907 print as witness)',q,DSM))
