# Pass7 audit step (exec'd inside pass7_update.py; uses R, NEW, EDGES, KEY2ID, json, copy, P).
# User decision 2026-11-12: activity rules use only what the texts state; modern-only factors (choghadiya, rahu kaal, yamaganda,
# gulika, hora, holashtak, varjyam, dur muhurta, dwi/tri pushkar, kharmas) are excluded from activity rules unless an in-scope
# text explicitly ties the factor to the activity (with citation). Existing records are NOT deleted or re-ID'd; audit fields only.
MODERN_FACTORS=['choghadiya','rahu_kala','yamaganda','gulika','hora','holashtak','varjyam','dur_muhurta','dwi_tri_pushkara','kharmas']
AUDIT_FIELDS={'modern_factor_audit','rule_architect_exclusion','audit_revision','audit_note','do_not_implement','do_not_implement_reason'}
A_RET='text_tied_to_activity_retain';A_GEN='general_scope_not_activity_named_exclude_from_activity_rules'
A_NOS='no_activity_scope_exclude_from_activity_rules';A_WEB='modern_website_not_a_text_exclude'
A_MIS='mislabelled_classical_time_of_day_not_planetary_hora';A_AMB='ambiguous_hora_term_flag';A_VAR='hora_term_is_varga_division_not_modern_hora'
AUDIT={
 'VIVAH-131':(A_RET,'NP 1.56.438 lists durmuhurta among the great doshas in the marriage context (record direct_activity).'),
 'VIVAH-132':(A_RET,'NP 1.56.469 "vivāhādiṣu te varjyāḥ": weekday-condemned muhurtas explicitly for marriage etc.'),
 'VIVAH-139':(A_RET,'NP 1.56.468 "vivāhādiṣu kāryeṣu viṣanāḍīṃ vivarjayet": vishanadi explicitly for marriage etc. (filed under varjyam).'),
 'VIVAH-005':(A_RET,'MC 6.49-51 vishanadi in the marriage chapter; no quote on record; numeric table already U.'),
 'VIVAH-007':(A_RET,'MC 6.52-55 (marriage chapter) weekday durmuhurtas incl. Wednesday abhijit; text-tied; factor label abhijit (mention only).'),
 'NEW_GRAIN_EATING-001-P3C04':(A_RET,'MC 2.37 visha-ghati for new-grain eating (activity-named verse).'),
 'JEWELLERY_MANUFACTURE-001':(A_RET,'MC 2.19 names tri-pushkara for making ornaments (mention only; factor label nakshatra).'),
 'DEBT_REPAYMENT-002':(A_RET,'Kalaprakasika (translation-based record) ties gulika explicitly to repayment; translation-only, Sanskrit not checked.'),
 'DEBT_REPAYMENT-002-P3C01':(A_RET,'Same Kalaprakasika repayment clause (translation-only).'),
 'DEBT_REPAYMENT-002-P3C02':(A_RET,'Same Kalaprakasika: vishti + gulika adverse for repayment (translation-only; factor label bhadra).'),
 'SAGAI_VAGDANA-021':(A_GEN,'NP 1.56.227-228 "śubhakarmasu": general auspicious-acts scope only; betrothal not named.'),
 'SIMANTONNAYANA-077':(A_GEN,'NP 1.56.227-228 general auspicious-acts scope only; simanta not named.'),
 'GRIHA_PRAVESH_NEW-063':(A_GEN,'NP 1.56.227-228 general auspicious-acts scope only; entry not named.'),
 'GRIHA_PRAVESH_OLD-010':(A_GEN,'NP 1.56.227-228 general auspicious-acts scope only; entry not named.'),
 'VIVAH-152':(A_NOS,'NP 1.56.198-200 tri/dvi-pushkara stated with no activity scope.'),
 'VEHICLE_PURCHASE-003':(A_WEB,'Drik Panchang web notes (rahu-kala); not an in-scope text.'),
 'VEHICLE_PURCHASE-003-P3C01':(A_WEB,'Drik Panchang web notes (rahu-kala); not an in-scope text.'),
 'CONTRACTS-002':(A_WEB,'Drik hora page; not an in-scope text.'),
 'GARBHADHANA-002-P3C03':(A_MIS,'MC 5.5-7 sandhya avoidance: time-of-day, filed under hora. Treat as time_of_day.'),
 'GARBHADHANA-004-P3C05':(A_MIS,'MC 5.5-6 daytime avoidance: time-of-day. Treat as time_of_day.'),
 'NAMKARANA-002-P3C10':(A_MIS,'Dharmasindhu afternoon/night prohibition: time-of-day. Treat as time_of_day.'),
 'UPANAYANA-002-P3C03':(A_MIS,'MC 5.40 not afternoon: time-of-day. Treat as time_of_day.'),
 'UPANAYANA-003-P3C03':(A_MIS,'MC 5.48 night/afternoon/pradosha: time-of-day. Treat as time_of_day.'),
 'ROYAL_CORONATION-001-P3C07':(A_MIS,'MC 10.1-4 no night: time-of-day. Treat as time_of_day.'),
 'TRAVEL-005-P3C01':(A_MIS,'MC 11.54 dawn journey except east: time-of-day/direction. Treat as time_of_day.'),
 'TRAVEL-005-P3C02':(A_MIS,'MC 11.54 godhuli journey except west: time-of-day/direction. Treat as time_of_day.'),
 'TRAVEL-005-P3C03':(A_MIS,'MC 11.54 midnight journey except north: time-of-day/direction. Treat as time_of_day.'),
 'SAMAVARTANA-003':(A_AMB,'Nirnayasindhu quoting Vasishtha "midday auspicious hora": whether planetary hora or time-portion is not settled; no implementation of planetary hora from this record.'),
 'SAMAVARTANA-003-P3C01':(A_AMB,'Same Vasishtha clause (fallback forenoon); ambiguous hora term.'),
 'VIVAH-076':(A_VAR,'Vivahapatala: "hora" here is the half-sign varga division; no modern hora.'),
 'VIVAH-129':(A_VAR,'NP 1.56.429-432: hora as a varga in the strength series; no modern hora.'),
}
EXCLUDE={A_GEN,A_NOS,A_WEB}
AUDITED=[]
for rid,(cls,note) in AUDIT.items():
    r=R[rid];assert r['id'] in BASE,rid
    r['modern_factor_audit']=cls;r['rule_architect_exclusion']=cls in EXCLUDE;r['audit_revision']='pass7';r['audit_note']=note
    REASONS[rid].append('Pass7 modern-factor audit: '+cls);AUDITED.append(rid)
# every existing record whose factor is a modern factor must be classified
_unc=[r['id'] for r in R.values() if r['id'] in BASE and r['factor'] in MODERN_FACTORS and r['id'] not in AUDIT]
if _unc:raise SystemExit('unclassified modern-factor records: '+str(_unc))
# new pass7 records with a modern factor must carry a text-tied audit flag
for i in NEW:
    if R[i]['factor'] in MODERN_FACTORS and R[i].get('modern_factor_audit')!=A_RET:raise SystemExit('new modern-factor record without text tie '+i)
    if R[i]['factor'] in MODERN_FACTORS:R[i]['rule_architect_exclusion']=False;R[i]['audit_revision']='pass7'
# do-not-implement flags (kept)
DNI={'SAGAI_VAGDANA-041':'MP 5.146 historical child-age rule (safety_scope already set in pass5/6); do not implement.',
     'SIMANTONNAYANA-092':'Visnu Smrti 27.3 GRETIL e-text line lacks the first month number (W). Do not implement from this record; Hemadri witness SIMANTONNAYANA-151 (Vishnu as quoted: 6th or 8th month) gives the reading.'}
for rid,why in DNI.items():
    R[rid]['do_not_implement']=True;R[rid]['do_not_implement_reason']=why;R[rid]['audit_revision']='pass7';REASONS[rid].append('Pass7 do-not-implement flag kept/made explicit');AUDITED.append(rid)
# Fix pass6 edge placeholders (P6-EDGE-003, P6-EDGE-006) without guessing
_p6=json.loads((P/'revisions/pass6_snapshot/precedence_pass6.json').read_text())
P6_EDGE_FIXES=[]
for e in _p6['edges']:
    if e['id']=='P6-EDGE-003':
        f=copy.deepcopy(e);f['target_record_ids']=[];f['unresolved_target_placeholders']=[]
        f['target_resolution']='no_target_clause_stated_by_source: AGS 1.14.8 defers to the instruction of aged Brahmin women without naming the clause(s) it overrides; edge kept as a source-stated custom deference with no target (not a precedence override of any record). Placeholder removed in pass7; no target guessed.'
        f['relation']='custom_deference_no_target_source_local';f['pass7_fix']=True;P6_EDGE_FIXES.append(f)
    if e['id']=='P6-EDGE-006':
        f=copy.deepcopy(e);f['target_record_ids']=['GRIHA_PRAVESH_NEW-087'];f['unresolved_target_placeholders']=[]
        f['guard']='sapurva (GRIHA_PRAVESH_AFTER_TRAVEL) and dvandva (GRIHA_PRAVESH_OLD-057) entries only'
        f['target_resolution']='explicit pass7 target: Vasishtha 38.1 (GRIHA_PRAVESH_NEW-087, the v.1 uttarayana/Jupiter-Venus/period conditions) is the kalashuddhi that 38.2 waives for sapurva and dvandva entry; equating v.1 with "kalashuddhi" stays Interp. as in pass6. Same source work (Vasishtha Samhita) only. GT placeholders ayana/masa/guru_shukra_asta removed: Vasishtha has no GT records for them.'
        f['winner_record_ids']=['GRIHA_PRAVESH_AFTER_TRAVEL-076','GRIHA_PRAVESH_OLD-057'];f['citation_record_ids']=f['winner_record_ids'];f['pass7_fix']=True;P6_EDGE_FIXES.append(f)
assert len(P6_EDGE_FIXES)==2
for x in ['GRIHA_PRAVESH_NEW-087','GRIHA_PRAVESH_OLD-057']:assert x in R and R[x]['source_work'].startswith('Vasishtha Samhita'),x
