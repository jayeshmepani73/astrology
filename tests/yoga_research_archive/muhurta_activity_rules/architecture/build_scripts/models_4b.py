"""REV4B hand formalizations (priority activities). Each entry operationalizes ONLY what the
record's own interpretation/quote states (tier T1 when operationalizing). Judgment calls are
listed in JUDGMENT_CALLS and referenced by id."""
def m(f,v):return {'op':'MEMBER','field':f,'values':list(v)}
def OR(*a):return {'op':'ANY','args':list(a)}
st=lambda *s:m('scope.stage',s)
UTTARAS=['UttaraPhalguni','UttaraAshadha','UttaraBhadrapada'];PURVAS=['PurvaPhalguni','PurvaAshadha','PurvaBhadrapada']
MC_DHRUVA=['Rohini']+UTTARAS  # frozen_rev7/star_class_bindings_rev4.json, MC 2.2-8, MC root only
H={}
def M(rid,effect,pred,app,rationale,calls=(),notes=(),supersedes_state=None):
    H[rid]={'effect':effect,'predicate':pred,'applicability':app,'grade':None,'limitations':list(notes),'rationale':rationale,'judgment_calls':list(calls),'supersedes_state':supersedes_state}
M('SAGAI_VAGDANA-001-P3C02','ALLOW',m('nakshatra.name',MC_DHRUVA+['Krittika']+PURVAS),st('vara_varana'),'Text: "Vara-varana, separately: dhruva stars, Krittika and three Purvas." dhruva expanded only from the same-source MC 2.2-8 binding (MC root); "three Purvas" read literally.',['note 1','note 2','note 4'])
M('SIMANTONNAYANA-003','RECOMMEND',m('nakshatra.name',['Mrigashira','Pushya','Mula','Shravana','Punarvasu','Hasta','Revati']+MC_DHRUVA),st('simanta'),'Rev3 PARTIAL limitation was "Dhruva-class alternative still not expanded"; MC root record, expanded from the same-source MC 2.2-8 binding. Effect RECOMMEND kept from rev3 model.',['note 4'],supersedes_state='PARTIAL')
M('GRIHA_PRAVESH_NEW-016','RECOMMEND',m('nakshatra.name',UTTARAS+['Anuradha','Revati','Rohini','Mrigashira','Chitra']),st('new_house_entry'),'Text: "Three Uttaras/Anuradha/Revati/Rohini/Mrigashira/Chitra." "Three Uttaras" read literally as the three Uttara nakshatras (same reading used for "three Purvas" in rev7 hand models).',['note 2'],supersedes_state='PARTIAL')
M('GRIHA_PRAVESH_OLD-006','RECOMMEND',m('nakshatra.name',['Dhanishtha','Shatabhisha','Pushya','Swati']+UTTARAS+['Rohini','Mrigashira','Chitra','Anuradha','Revati']),st('rebuilt_old_house'),'Text names the list with "three Uttaras"; read literally. Stage kept from the rev3 model.',['note 2'],supersedes_state='PARTIAL')
M('GRIHA_PRAVESH_NEW-053','FORBID',m('vara',['Sunday','Tuesday']),st('new_house_entry'),'Text: "Weekdays other than Sunday and Tuesday." Encoded as the exclusion only; no permission is asserted for the other weekdays beyond non-exclusion.',['note 3'])
M('GRIHA_PRAVESH_AFTER_TRAVEL-080','FORBID',m('vara',['Sunday','Tuesday']),None,'Text: "In all three entries avoid Sunday and Tuesday (dinesha, bhusunu)." Applies to every entry kind, so no stage restriction.',[])
M('VIVAH-071','FORBID',m('ayana',['Dakshinayana']),None,'Text: "No marriage in dakshinayana (same verse as chaturmas ban)." Caller supplies ayana; the chaturmas clause is a separate record.',[])
M('VIVAH-112','REQUIRE',m('ayana',['Uttarayana']),None,'Text: "... marriage ... are to be done in uttarayana (the six solar months from Capricorn)." Obligation wording -> REQUIRE; the six-month definition is the source\'s own and is satisfied by caller-declared ayana.',[])
M('GRIHA_PRAVESH_NEW-102','FORBID',m('sun.sign',['Aquarius','Virgo','Cancer']),st('new_house_entry'),'Text: "do not enter a new house when the Sun is in Aquarius (ghata), Virgo (vadhu) or Cancer (karki)." Sun sign is caller-declared; zodiac (sidereal/tropical) NOT_STATED.',['note 3'],notes=['Zodiac convention for sun.sign NOT_STATED in record.'])
M('TRAVEL-047','FORBID',OR(m('lagna.sign',['Pisces','Taurus','Scorpio','Cancer']),m('navamsha.sign',['Pisces'])),None,'Text: "Pisces lagna (or Pisces navamsha) makes the road crooked ...; Taurus, Scorpio, Cancer lagnas condemned by munis even when favourable."',[])
M('SIMANTONNAYANA-130','FORBID',m('nakshatra.name',['Chitra','Ashvini','Swati','Dhanishtha','Shatabhisha','Anuradha']),st('simanta'),'Text: "Root: for simanta avoid the group Chitra, Ashvini, Svati (vayu), Dhanishtha (vasu), Shatabhisha (varuna), Anuradha (maitra); the other group is auspicious." Only the explicit avoid-list is encoded; "the other group" is not enumerated in the record.',['note 3'])
for rid,vals,q in [('SIMANTONNAYANA-109',[3],'Laugakshi (quoted): in the 3rd month.'),('SIMANTONNAYANA-110',[4,5,6],'Baijavapa (quoted): in the 4th, 5th or 6th.'),('SIMANTONNAYANA-111',[4,6,7,8],'Jyotir-Vasishtha (quoted): in the 4th, 7th, 6th or 8th month.')]:
    M(rid,'ALLOW',m('pregnancy.month_ordinal',vals),st('simanta'),'Text: "%s" One of several attributed month opinions quoted side by side in Viramitrodaya with no joining alternative marker and no winner; encoded as an attributed permission (ALLOW), not a requirement, so the opinions do not contradict each other inside the profile. Cross-source group P6-C08 unchanged.'%q,['note 3','note 9'],notes=['Pregnancy month counting/endpoints NOT_STATED in record.'])
JUDGMENT_CALLS={
 'note 1':'A bare list of values with no polarity word (e.g. "Vara-varana: dhruva stars, ...", "Rohini, the Uttaras, Mula ...") is read as ALLOW (permission when matched, silent otherwise), never REQUIRE. Positive evaluative words (auspicious/praised/recommended/prescribed) also -> ALLOW. Only explicit "only" -> REQUIRE.',
 'note 2':'"three Uttaras"/"the Uttaras" and "three Purvas"/"Purvas" are read literally as the three Uttara/Purva nakshatras (as in the rev7 hand models SAGAI-006..008, VIVAH-100); this upgrades rev3 PARTIAL models GRIHA_PRAVESH_NEW-016 and GRIHA_PRAVESH_OLD-006 that left them unexpanded.',
 'note 3':'Applicability stage for new models whose text does not name a stage: inherit the single stage already used by every existing model of the same profile (or the activity stage named by the text, e.g. "new house"); otherwise no stage restriction.',
 'note 4':'Muhurta Chintamani star classes (dhruva, mridu, chara, ugra, mishra, tikshna) are expanded only for Muhurta Chintamani ROOT records, from the frozen same-source binding star_class_bindings_rev4.json (MC 2.2-8). "kshipra" is not used by the formalizer (binding includes Abhijit, which is not a 27-nakshatra name in nakshatra.name).',
 'note 5':'Leading authority attributions "X:", "X (quoted):", "Quoted X:" are stripped and the clause is attributed to the record source profile (as rev3 did); any other prefix (stage/purpose such as "Enemy peace treaty:", "For that royal-service stage:") blocks auto-formalization.',
 'note 7':'CHHATHI_SHASHTHI_PUJA-021 (REV7B answers.2a): two within-source options (a) 5th and 6th days, (b) 6th only; no single required day. Each option is a day prescription inside its own option of P7A-ALT-CHHATHI-021. पूर्वरात्रे (early night) is carried by the separate same-source record CHHATHI_SHASHTHI_PUJA-022 (caller-declared purvaratra segment, extent NOT_STATED); whether पूर्वरात्रे governs option (a) as well as (b) is read as governing both (it ends the sentence).',
 'note 8':'P7-EDGE-001: guard = all VIVAH-187 conjuncts (parent instruction). The text of VIVAH-188 does contain प्रौढायां कन्यकायां ("for a grown girl"); REV7B answers.2c says the allowance applies to the grown girl. The parent instruction drops praudha from the guard; J to confirm whether प्रौढायां should remain a scope conjunct (without "only").',
 'note 9':'Attributed month opinions quoted side by side in one nibandha without an alternative marker or winner (SIMANTONNAYANA-109/110/111) are encoded as ALLOW, not REQUIRE.',
 'note 6':'Auto-formalized negative lists use FORBID; the record must contain no hedge/qualifier tokens (reading, Interp., ?, unless, except, middling, translation, time-of-day words, etc.) anywhere in its interpretation.',
}

# ---- REV4C: J's answers (relayed by J, 2026-11-12 10:59 IST) ----
JUDGMENT_CALLS['note 4'] += (' REV4C: kept for MC root as same_text; class terms in other works now resolve only through'
    ' build_scripts/definitions.py under J\'s REV4C instruction (a) (same text first, then cited cross_source classical definition; modern never defines).')
JUDGMENT_CALLS['note 7'] = ('REJECTED by J (relayed by J, REV4C): the extent of पूर्वरात्रे is grammatically open. Reverted to NOT_STATED;'
    ' modelled only as within-source variant P4C-ALT-CHHATHI-022-SCOPE with two readings (i) GOVERNS_SIX_ONLY_OPTION, (ii) GOVERNS_BOTH_OPTIONS; no default reading (ALL_UNRESOLVED).')
JUDGMENT_CALLS['note 8'] = ('CONFIRMED by J (relayed by J, REV4C): praudha is a scope condition on the P7-EDGE-001 / VIVAH-188 allowance because VIVAH-188 states'
    ' प्रौढायां कन्यकायां; no "only". Guard = VIVAH-187 conjunction AND girl.is_praudha=TRUE; FALSE → allowance does not apply; missing → MISSING_FACT.')
JUDGMENT_CALLS['note 10'] = ('CONFIRMED by J (relayed by J, REV4C): Muhurtha (B.V. Raman) is a modern compilation, excluded by default behind include_modern_and_documentary_profiles.')
JUDGMENT_CALLS['note 11'] = ('NEW (REV4C, for J): tithi classes nanda/bhadra/jaya/rikta/purna are cyclic over paksha ordinals 1..15 (nanda {1,6,11}, rikta {4,9,14} ...).'
    ' Stated explicitly in NP 1.56.136 (त्रिरावृत्त्या क्रमात्); other witnesses list first-cycle names or the full ordinals.')
JUDGMENT_CALLS['note 12'] = ('NEW (REV4C, for J): decoding of deity/abbreviated nakshatra names in definition quotes (e.g. मित्र=Anuradha, अज/अजपाद=Purva Bhadrapada, अहिर्बुध्न्य=Uttara Bhadrapada, हरि=Shravana) and of'
    ' OCR-garbled tokens in the frozen scans; each decoding is listed per definition in definitions.json (members + quote).')
JUDGMENT_CALLS['note 13'] = ('NEW (REV4C, for J): Abhijit in the MC kshipra list (MC 2.2-8) is carried as a NOT_STATED member (no span defined), so MC kshipra predicates are PARTIAL (DEFINITION_MEMBER_NOT_STATED); other kshipra definitions omit Abhijit → recorded conflict.')
JUDGMENT_CALLS['note 14'] = ('NEW (REV4C, for J): Narada Samhita 6.33-34 class labels (chara/mridu/ugra) aligned to their star lists using the NP 1.56 structure and the clean parallel witness in the Vasishtha volume; NP chara/ugra stay READING_UNCERTAIN (not used).')
J_STATUS = {'note 1':'KEPT (relayed by J)','note 2':'KEPT (relayed by J)','note 3':'KEPT (relayed by J)','note 4':'KEPT (relayed by J)','note 5':'KEPT (relayed by J); REV4C bug fix: strip regex now accepts "X (quoted):"',
 'note 6':'KEPT (relayed by J)','note 7':'REJECTED (relayed by J) → reverted','note 8':'CONFIRMED (relayed by J)','note 9':'KEPT (relayed by J)','note 10':'CONFIRMED (relayed by J)',
 'note 11':'OPEN for J','note 12':'OPEN for J','note 13':'OPEN for J','note 14':'OPEN for J'}
JUDGMENT_CALLS['note 15'] = ('NEW (REV4C/REV7C step, for J): after REV7C tagged CHHATHI_SHASHTHI_PUJA-006 (first yama of night) and -010 (pradosha, Samskararatnamala quoted in BKS) direct_activity, both REQUIREs of the BKS profile apply'
    ' conjunctively (the declared time must lie in both named segments). REV7B answers.2b says no quote joins them; reading them as alternatives would need a stated "or". Before REV7C first-yama-only was ALLOWED; now FORBIDDEN (REQUIREMENT_UNMET).')
J_STATUS['note 15']='OPEN for J'

# ---- REV7D: J's answers (relayed by J, 2026-11-13 17:49 IST) ----
JUDGMENT_CALLS['note 11'] += ' REV7D: CONFIRMED by J (relayed by J): rikta etc. use the cyclic repeat NP 1.56.136 states.'
JUDGMENT_CALLS['note 12'] = ('ANSWERED by J (relayed by J, REV7D): deity names are decoded ONLY via a cited corpus deity-to-nakshatra table (T-MC-2.1, T-BS-97.4-5, T-VVS-14.1 and its gloss, T-NS-74-gloss, T-VMO-246;'
    ' quotes re-read from the frozen files and sha256-pinned, build_scripts/decodings.py). The REV7D-confirmed MC decodings cite their table rows. Synonym/gloss/ordinal decodings carry decoding_kind=synonym_gloss'
    ' (J named आग्नेय, अहि, अन्त्य) and decide only while include_synonym_gloss_decodings=true (default true). REV7D OCR readings (31 confirmed + Vidyamadhaviya 1.17 corrected) are clean and cite the REV7D page transcription.'
    ' NS साधारण भरणी is Hindi-gloss only → not_stated member (does not decide). NP chara/ugra stay READING_UNCERTAIN (non-deciding). OCR tokens REV7D did not confirm stay non-deciding.')
JUDGMENT_CALLS['note 13'] = 'CONFIRMED by J (relayed by J, REV7D): Abhijit stays a member of MC kshipra with span NOT_STATED (NOT_STATED member; MC kshipra predicates PARTIAL).'
JUDGMENT_CALLS['note 14'] = ('CONFIRMED by J (relayed by J, REV7D): the Narada Samhita 6.33-34 label alignment (chara/mridu/ugra) stays, tagged decoding_basis=cross_source_reading with citations to the NP 1.56.177-179 structure'
    ' and the clean parallel copy (W-NS-6.33-34-parallel), behind include_cross_source_readings (default true).')
JUDGMENT_CALLS['note 15'] = ('ANSWERED by J (relayed by J, REV7D): AND CHHATHI_SHASHTHI_PUJA-006 and -010 only if they come from the same text (one profile); different sources stay in separate profiles and are never combined.'
    ' Verified: -006 is the Brahmakarmasamuccaya procedure itself; -010 is a mediated quotation of the Samskararatnamala (witness_relationship=mediated_quotation, attributed_authority=Samskararatnamala)'
    ' → different source → separate profiles (no conjunction). Applied to every mediated_quotation record (profile "<host> quoting <authority>").')
J_STATUS.update({'note 11': 'CONFIRMED (relayed by J, REV7D)', 'note 12': 'ANSWERED (relayed by J, REV7D)', 'note 13': 'CONFIRMED (relayed by J, REV7D)', 'note 14': 'CONFIRMED (relayed by J, REV7D)', 'note 15': 'ANSWERED (relayed by J, REV7D): separate profiles'})
JUDGMENT_CALLS['note 16'] = ('NEW (REV7D, for J): decoding_kind=synonym_gloss is applied to every token decoded only through a gloss/synonym/ordinal, not only the three J named (also NS सूर्य/द्विदैवत्य/अम्बुप/अहि/अन्त्य,'
    ' VVS सर्प/सुरसचिव/अन्त्य, NP dvidaivatya/antya/ahi). Tokens no cited table decodes (VVS पुरन्दर, कोणप, शिव, अम्बुजयोनि, सौम्य, श्वसनसख; NP sūrayā, indu) are NOT_STATED members; OCR-damaged VVS forms'
    ' REV7D did not confirm (पूवत्रितयं, मित्रक्षम्, श्रुतिभात्तितयं, पञ्चमस्द्भं) are NOT_STATED members. Per note 12, every other VVS 6.x star-list token comes from the djvu OCR and REV7D confirmed only सुरसचिव (v.32), so they are non-deciding (NOT_STATED, reason OCR_READING_NOT_CONFIRMED_BY_REV7D) whatever their decoding; the VVS star definitions unlock no record.')
JUDGMENT_CALLS['note 17'] = ('NEW (REV7D, for J): cross-source class resolution uses the classical definitions whose every token is decoded without a switch (no undecoded/unconfirmed/gloss-only token, no note 14 alignment) when at least one exists;'
    ' definitions with undecoded tokens are silent on those members and are not counted as conflicting. If none is fully decoded, all usable definitions are used (conflicts → variants).')
JUDGMENT_CALLS['note 18'] = ('NEW (REV7D, for J): the Vidyamadhaviya commentary split of dual signs ("तस्य पूर्वमर्धं स्थिरमन्यच्चरम्") is encoded with the half-sign boundary at 15° of the sign (exact 15/1), assuming the'
    ' standard 30° sign, which the quote does not state; the point 15° itself is NOT_STATED (no endpoint convention in the text). Applied to lagna.sign via lagna.degree_in_sign; for other sign fields the dual-sign part is NOT_STATED.')
JUDGMENT_CALLS['note 19'] = ('NEW (REV7D, for J): GRIHA_PRAVESH_AFTER_TRAVEL-002 (moved to travel by REV7D) and TRAVEL-019 state the same MC 11.80-81 exception in the same profile (P7D-N02). It is kept (ID and evidence) as'
    ' NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02 and counted once, through TRAVEL-019 (the record already modelled as the P4-EDGE-021/022 guard). No precedence between them is asserted.')
JUDGMENT_CALLS['note 20'] = ('NEW (REV7D, for J): SURGERY_MEDICAL-001-P3C05 (KP p.162) and SURGERY_MEDICAL-005 (Raman p.167) now state that 4th/9th/14th are PRESCRIBED; encoded ALLOW tithi.ordinal ∈ {4,9,14} (note 1: prescribed → ALLOW, not REQUIRE).'
    ' Previously SURGERY_MEDICAL-001-P3C05 resolved "Rikta" through cross-source definitions; the numbers are now in the record.')
for k in ('note 16', 'note 17', 'note 18', 'note 19', 'note 20'): J_STATUS[k] = 'OPEN for J (REV7D)'
DAY_ORIGIN_NOT_STATED = {'event': 'birth', 'origin_convention': 'NOT_STATED', 'basis': 'MC 5.15 "दन्तार्कभूपधृतिदिङ्मितवासरे" counts days but states no origin (whether the birth day is day 0 or day 1); caller declares birth.relative_day under its own convention (SPEC 0.3)'}
M('CRADLING-001-P3C01', 'ALLOW', m('birth.relative_day', [32, 12, 16, 18, 10]), None,
  'REV7D: MC 5.15 "दन्तार्कभूपधृतिदिङ्मितवासरे … दोलाधिरूढिः": cradle-mounting on day 32 (दन्त), 12 (अर्क), 16 (भूप), 18 (धृति) or 10 (दिक्), counted from birth (event). Bare list of day alternatives → ALLOW (note 1). Day-count origin NOT_STATED (caller-declared ordinal).',
  ['note 1'], notes=['day_count: event=birth, origin_convention=NOT_STATED (text gives none)'], supersedes_state='NOT_FORMALIZED')
H['CRADLING-001-P3C01']['day_count'] = DAY_ORIGIN_NOT_STATED
for rid, txt in [('SURGERY_MEDICAL-001-P3C05', 'KP p.162: operations … should commence on Chathurthi, Navami or Chathurdhasi (4th/9th/14th). PRESCRIBED, not avoided.'),
                 ('SURGERY_MEDICAL-005', 'Raman p.167: surgery to be commenced on the 4th, 9th or 14th lunar day. PRESCRIBED, not avoided.')]:
    M(rid, 'ALLOW', m('tithi.ordinal', [4, 9, 14]), None, 'REV7D: ' + txt + ' Prescribed values → ALLOW (note 1, note 20). tithi.ordinal is the paksha ordinal 1..15 (both pakshas; the text names no paksha).', ['note 1', 'note 20'],
      supersedes_state='EXECUTABLE (ALLOW via cross-source rikta)' if rid.endswith('P3C05') else 'NOT_FORMALIZED')

# ---- RULESPEC-1.0.1: J's answers to note 16..note 20 and the CRADLING hold (relayed by J, 2026-11-13 18:28 IST) ----
J101_RELAYED = 'relayed by J, 2026-11-13 18:28 IST, spec RULESPEC-1.0.1'
for k in ('note 16', 'note 17', 'note 19'):
    JUDGMENT_CALLS[k] += ' RULESPEC-1.0.1: AGREED by J (%s): keep as implemented.' % J101_RELAYED
    J_STATUS[k] = 'AGREED (%s): kept as implemented' % J101_RELAYED
JUDGMENT_CALLS['note 18'] += (' RULESPEC-1.0.1: ANSWERED by J (%s): use a 30° sign only if a corpus text states it; otherwise the boundary and everything that depends on it stays NOT_STATED.'
    ' Search result: FOUND. The Martandavallabha (Narayana\'s commentary on Muhurta Martanda) states "राशिभागास्त्रिंशत् ३०" (the bhagas of a rashi are thirty) in three frozen OCR copies'
    ' (W-MM-comm-rashi30, -kh1904, -ia2021) and gives the hora as the first and the other 15 bhagas (W-MM-comm-hora15-ia2021); Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं [= त्रिंशद्भागं] लग्नमितं तदर्द्धतुलिता तु होराख्या" corroborates (W-VVS-6.95).'
    ' All pinned by quote and sha256. The sign length 30 is a cross-source constant for the Vidyamadhaviya split, so the dual-half part decides only while include_cross_source_definitions=true (default true);'
    ' off → NOT_STATED. Boundary 15 = 30/2 exact; the point 15 stays NOT_STATED.') % J101_RELAYED
J_STATUS['note 18'] = 'ANSWERED (%s): 30° sign stated in the corpus (Martandavallabha, pinned) — split kept, behind include_cross_source_definitions' % J101_RELAYED
JUDGMENT_CALLS['note 20'] += (' RULESPEC-1.0.1: AGREED by J (%s): surgery tithis encoded ALLOW; REQUIRE only if the text says "only".'
    ' Check: KP p.162 ("operations with surgical instruments should commence on … coinciding with Chathurthi, Navami, or Chathurdhasi") and Raman p.167 ("All surgical operations should be commenced on … coinciding with the 4th, 9th or 14th lunar day")'
    ' are English; neither has "only"/"solely"/"exclusively" (and no एव/केवल/ही — no Sanskrit or Hindi text in either record). ALLOW kept.') % J101_RELAYED
J_STATUS['note 20'] = 'AGREED (%s): ALLOW kept (no "only" word in either quote)' % J101_RELAYED
J20_RECORDS = ['SURGERY_MEDICAL-001-P3C05', 'SURGERY_MEDICAL-005']
J20_ONLY_WORDS = ['only', 'solely', 'exclusively', 'एव', 'केवल', 'ही', 'मात्र']
CRADLING_NOTE = ('RULESPEC-1.0.1 (%s): CRADLING-001-P3C01 is held at UNKNOWN — NON_EXECUTABLE, blocker DAY_COUNT_ORIGIN_NOT_STATED — not executable with the caller\'s day-count convention.'
    ' It becomes executable only if a corpus text states the counting origin. Search result: no text states it for MC 5.15 — the verse ("दन्तार्कभूपधृतिदिङ्मितवासरे") and the Piyushadhara ("एतन्मितदिवसेषु")'
    ' give day numbers only; the Prayogaparijata/Dharmasindhu line ("दोलारोहस्तु कर्तव्यो दशमे द्वादशेऽपि वा …") gives none in Sanskrit (the Marathi translation adds "जन्मदिवसापासून", modern);'
    ' Kalaprakashika (Iyer tr.) says "the 10th, 12th, 16th or the 32nd day after its birth" — another work, an English translation, and it names the event, not whether the birth day is day 0 or day 1.'
    ' Other day-count records using the caller\'s convention are listed for J and not changed.') % J101_RELAYED
CRADLING_HOLD = {'code': 'DAY_COUNT_ORIGIN_NOT_STATED',
    'detail': 'J (relayed by J, RULESPEC-1.0.1): hold at UNKNOWN; MC 5.15 counts days ("दन्तार्कभूपधृतिदिङ्मितवासरे") but no corpus text states the counting origin (whether the birth day is day 0 or day 1), so the record is not executed with the caller\'s convention. Becomes executable only if a corpus text states the origin.'}
H['CRADLING-001-P3C01']['hold'] = CRADLING_HOLD

# ---- RULESPEC-1.0.2 (relayed by J, 2026-11-13 18:41 IST and 18:50 IST) ----
J102_RELAYED = 'relayed by J, 2026-11-13 18:41 IST, spec RULESPEC-1.0.2'
J_STATUS['note 18'] = ('CONFIRMED as built (%s): the 30-bhaga sign length and the dual-sign half-split sit behind include_cross_source_definitions, default ON. '
                    '(Earlier: ANSWERED, relayed by J, RULESPEC-1.0.1 — 30° sign stated in the corpus, Martandavallabha, pinned.)') % J102_RELAYED
# CRADLING: hold lifted — J (relayed by J): not the caller convention, not NON_EXECUTABLE; evaluated under both readings (daycount.py)
H['CRADLING-001-P3C01'].pop('hold', None); H['CRADLING-001-P3C01'].pop('day_count', None)
CRADLING_NOTE_102 = ('RULESPEC-1.0.2 (%s): the 1.0.1 hold is lifted. CRADLING-001-P3C01 is EXECUTABLE and evaluated under reading A (birth day = day 1) and reading B (next day = day 1); '
                     'when they differ the result is VARIANT "counting origin not stated in text" with both outcomes and no default.') % J102_RELAYED
NEW_102 = {
 'note 21': 'NEW (RULESPEC-1.0.2, for J): one counting reading per profile per evaluation — all day-count records of a profile are read under A together or under B together (a single source is taken to count one way); readings are never mixed across records of one profile.',
 'note 22': 'NEW (RULESPEC-1.0.2, for J): ablatives and "after" phrases that name the event (जन्मतः, जननात्, शिशुजननात्, जननाशौच-, सूतके पुत्रजन्मनि, निर्गमात्, प्रवेशात्, જન્મ પછી, Samskara Kaustubha "तत्र प्रथमे नैमित्तिकश्राद्धादौ") are read as naming the event only; none says whether the event day is day 0 or day 1, so every listed record is dual-reading.',
 'note 23': 'NEW (RULESPEC-1.0.2, for J): Samskara Ganapati p.449 quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" (five days beginning with the birth, then the sixth midnight) — inclusive counting for that authority\'s own rule. It is not applied to the other authorities quoted on the same page (Viramitrodaya -039/-040, Markandeya -044, Narada -046). If J wants it applied to the whole host profile, -039/-040/-044/-046 become stated-origin (reading A).',
 'note 24': 'NEW (RULESPEC-1.0.2, for J): records that count days but are NOT_FORMALIZED (CRADLING-002, KARNAVEDHA-008, GRIHA_PRAVESH_AFTER_TRAVEL-026, NAMKARANA-016/-017 and others listed in SPEC §0.2g) are not formalized in this patch; the dual-reading model would apply to them unchanged if J asks for them to be formalized.',
 'note 25': 'NEW (RULESPEC-1.0.2, for J): TRAVEL-093 month and year parts (नवमे वर्षे मासे वा) keep caller-declared integer counts; their origin is equally unstated but they are not day counts and were not in scope.',
 'note 26': 'NEW (RULESPEC-1.0.2, for J): certificate classification — a dual-reading record is EXECUTABLE (both readings fully specified), so a profile whose only open item is the dual reading stays COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes; same semantics as an IN_SOURCE variant group in a COMPLETE profile (VARIANT_OUTCOMES_DIFFER). No new certificate status.',
 'note 27': 'NEW (RULESPEC-1.0.2, for J): sign-category table — the Piyushadhara states the movable signs (मेषकर्कतुलामकराः) and, by referring to the "मीनचाप…" verse, the dual signs (Pisces, Sagittarius, Gemini, Virgo), and says only "अन्यानि स्थिराणि द्विस्वभावानि च" for the rest; its fixed signs are NOT_STATED (not derived by subtraction).',
 'note 28': 'NEW (RULESPEC-1.0.2, for J): navamsha — the only text found that maps navamsha signs to a class is the Piyushadhara (other lines use the class words for navamshas without naming signs: MC "द्व्यङ्गे चरे तनुलवे", Piyushadhara "स्थिरद्विस्वभावनवांशा ग्राह्या न चरांशाः"): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (the movable lagnas are Aries, Cancer, Libra, Capricorn; by implication their amshas too), plus Shripati quoted there ("मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"). Read as: a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha. It is stated for the movable class only; fixed/dual navamshas stay NOT_STATED. Same-text for the MC family; for other works cross_source behind include_cross_source_definitions.',
 'note 29': 'NEW (RULESPEC-1.0.2, for J): Raman (Muhurtha, modern) records keep the caller-declared lagna.category / navamsha.category: modern records do not resolve classical class terms (existing policy), so they are not wired to the table.',
 'note 30': 'NEW (RULESPEC-1.0.2, for J): amavasya/purnima — the evaluator never derives tithi.is_amavasya / tithi.is_purnima; the port may set them from a 1..30 tithi number by the mapping in EVALUATION_SPEC (Muhurta Prakasha v.11 "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता", pinned). The numerals 15 / 30 themselves appear only in the Hindi tika and in the printed MP line "पर्वाणि १५।३०" (authorial or editorial not determinable) — flagged.',
 'note 31': 'NEW (RULESPEC-1.0.2, for J): Jyotirnibandha (quoting Jyotishprakasha) "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" names the three classes in order from Aries; its 12-sign mapping is read cyclically (Aries chara, Taurus sthira, Gemini dual, Cancer chara, …). The text does not spell out the repetition (the Vidyamadhaviya commentary does: "चतुरावृत्त्या"). Same mapping as the Vidyamadhaviya 3-cycle.',
}
JUDGMENT_CALLS.update(NEW_102)
for k in NEW_102: J_STATUS[k] = 'OPEN for J (RULESPEC-1.0.2)'
