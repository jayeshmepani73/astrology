"""Generates finalize_rev7.py from finalize_rev6.py with rev7 lists, audit-aware blockers and relaxed existing-record check."""
import re
from pathlib import Path
P=Path(__file__).resolve().parent.parent
s=(P/'finalize_rev6.py').read_text()
for i in ['4','5','6']:s=s.replace('sources/pass'+i+'/','@@SP'+i+'@@')
k5="        if r.get('rev5_scope'):lines+=['- Scope contract (rev5):\\n```json\\n'+json.dumps(r['rev5_scope'],ensure_ascii=False,indent=2)+'\\n```']"
k6="        if r.get('rev6_scope'):lines+=['- Scope contract (rev6):\\n```json\\n'+json.dumps(r['rev6_scope'],ensure_ascii=False,indent=2)+'\\n```']"
assert k5 in s and k6 in s;s=s.replace(k5,'@@K5@@').replace(k6,'@@K6@@')
s=s.replace('ev6_batch','@@EV7@@').replace('rev6','@@p7@@').replace('Rev6','@@P7@@').replace('REV6','@@X7@@').replace('P6-C','@@C7@@')
s=s.replace('rev5','rev6').replace('Rev5','Rev6').replace('REV5','REV6').replace('p5→p6','p6→p7').replace('P5 edges','P6 edges')
s=s.replace('@@EV7@@','ev7_batch').replace('@@p7@@','rev7').replace('@@P7@@','Rev7').replace('@@X7@@','REV7').replace('@@C7@@','P7-C')
k7=k6.replace('rev6','rev7')
s=s.replace('@@K5@@',k5).replace('@@K6@@',k6+'\n'+k7)
for i in ['4','5','6']:s=s.replace('@@SP'+i+'@@','sources/pass'+i+'/')
old="'sources/rev6/architecture_read_only_manifest.json']:"
assert old in s;s=s.replace(old,old[:-2]+",'sources/rev7/architecture_read_only_manifest.json']:")
def block(s,start,end,new):
    a=s.index(start);b=s.index(end);return s[:a]+new+s[b:]
s=block(s,'STATED=[','stated=[',(P/'rev7_work/f7_stated.py').read_text())
s=block(s,'CF=[','cf=[',(P/'rev7_work/f7_cf.py').read_text())
s=block(s,"rep=['# Rev7 report'","text('REV7_REPORT.md'",(P/'rev7_work/f7_rep.py').read_text())
s=re.sub(r"'## Rev7 sources','[^']*'","'## Rev7 sources','Muhurta Martanda (IA 202112 page images; root + Martandavallabha; 1904 Khemraj and Gangavishnu scans as OCR concordance), Pramitakshara on MC 13.2 rows 7-9, Vidyamadhaviya with Muhurtadipika (DLI vols II-III, first obtained), Hemadri Caturvargacintamani Kalanirnaya simanta section (DLI 405504), Sankhayana GS 1.6 (chased from Kane). Kane HDH II.1, Sen dictionary, SBE 29/30 used as locators only. See text_checklist_rev7.md.'",s)
# rev6 -> rev7 status fields
R_=[("rev5_status=old,rev6_status=st,","rev6_status=old,rev7_status=st,"),]
for a,b in R_:
    if a in s:s=s.replace(a,b)
# usable(): audit exclusion
a="def usable(i):return R[i].get('status')!='W'"
assert a in s;s=s.replace(a,"def usable(i):return not R[i].get('rule_specification_exclusion') and R[i].get('status')!='W'")
# modern-factor flag on blockers + revert partial-with-only-excluded-evidence
a="    gen_only=bool(ok)"
assert a in s
s=s.replace(a,"""    if level=='FACTOR_COMPLETION' and f in U.MODERN_FACTORS and old=='partial' and not ok:
        st='not found';why='Rev7 user decision (2026-11-12): the only evidence for this modern factor was general-scope (auspicious acts / no activity scope) or a modern website; excluded from activity rules (records keep IDs, flagged rule_specification_exclusion). Bounded search outcome.'
"""+a,1)
a="reason=why,original_missing_categories"
assert a in s;s=s.replace(a,"modern_factor_out_of_scope=(f in U.MODERN_FACTORS),user_scope_decision=('2026-11-12: modern-only factor; excluded from activity rules unless an in-scope text ties it to the activity' if f in U.MODERN_FACTORS else None),\n        "+a,1)
# non-modern breakdown + audit summary right after byact
a="summary=dict(research_items="
assert a in s
s=s.replace(a,"""byact_nonmodern={}
for a_ in U.PRIORITY:
    xs=[x for x in res if x['activity']==a_ and x['classification']=='RESEARCH_EVIDENCE_MISSING' and not x['modern_factor_out_of_scope']]
    byact_nonmodern[a_]=dict(previous=dict(collections.Counter(x['previous_status'] for x in xs)),new=dict(collections.Counter(x['new_status'] for x in xs)),modern_factor_blockers=sum(1 for x in res if x['activity']==a_ and x['modern_factor_out_of_scope']))
audit_summary=dict(by_class=dict(collections.Counter(R[i]['modern_factor_audit'] for i in U.AUDIT)),records={i:dict(factor=R[i]['factor'],audit=R[i]['modern_factor_audit'],rule_specification_exclusion=R[i]['rule_specification_exclusion'],note=R[i]['audit_note']) for i in U.AUDIT},
    new_text_tied_records=[i for i in U.NEW if R[i].get('modern_factor_audit')=='text_tied_to_activity_retain'],do_not_implement=[i for i in R if R[i].get('do_not_implement')])
"""+a,1)
s=s.replace("by_activity_research_only=byact,","by_activity_research_only=byact,by_activity_research_only_excluding_modern_factors=byact_nonmodern,modern_factor_audit=audit_summary,",1)
# relaxed existing-record check: only audit fields may differ
a="    if i in B and r!=B[i]:errors.append('existing record changed '+i)"
assert a in s
s=s.replace(a,"    if i in B and r!=B[i]:\n        bad_=[k for k in set(r)|set(B[i]) if r.get(k)!=B[i].get(k) and k not in U.AUDIT_FIELDS]\n        if bad_:errors.append('existing record changed outside audit fields '+i+' '+str(bad_))")
# precedence: include P6 edge fixes
a="'rev6_edges':'unchanged in precedence_rev6.json',"
assert a in s,a
s=s.replace(a,"'rev6_edges':'precedence_rev6.json, with P6-EDGE-003 and P6-EDGE-006 superseded by p6_edge_fixes below','p6_edge_fixes':U.P6_EDGE_FIXES,")
s=s.replace("    for i in e['winner_record_ids']+e['target_record_ids']+e['citation_record_ids']:","    pass\nfor e in U.EDGES+U.P6_EDGE_FIXES:\n    for i in e['winner_record_ids']+e['target_record_ids']+e['citation_record_ids']:",1)
s=s.replace("for e in U.EDGES:\n    pass\n","",1)
s=s.replace("source-local P6 edges. No architecture edits.","source-local P7 edges; P6-EDGE-003/006 fixed (precedence_rev7.json p6_edge_fixes). No architecture edits.").replace("# ---- precedence: P6 edges","# ---- precedence: P7 edges")
a="text('CHANGELOG.md',log)"
assert a in s
s=s.replace(a,"log+='\\n## Rev7 modern-factor audit (user decision 2026-11-12; audit fields only, IDs unchanged)\\n'+'\\n'.join('- `'+i+'` '+R[i]['factor']+': '+R[i]['modern_factor_audit']+(' — EXCLUDED from activity rules' if R[i]['rule_specification_exclusion'] else ' — retained')+'. '+R[i]['audit_note'] for i in U.AUDIT)+'\\n'+'\\n'.join('- `'+i+'` do_not_implement: '+R[i]['do_not_implement_reason'] for i in R if R[i].get('do_not_implement'))+'\\n- New text-tied modern-factor records: '+', '.join(audit_summary['new_text_tied_records'])+'\\n'\n"+a)
(P/'finalize_rev7.py').write_text(s)
