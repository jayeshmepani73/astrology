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
