"""Regenerate pass7 research artifacts (successor of finalize_pass6.py). Architecture is strictly read-only. No commits."""
from pathlib import Path
import json,csv,copy,collections,hashlib,datetime
import pass7_update as U
P=Path(__file__).resolve().parent;D,R,B=U.D,U.R,U.BASE;Q=P/'revisions/pass6_snapshot'
STAMP=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M IST')
def load(f):return json.loads((Q/f).read_text())
def put(f,d):(P/f).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def text(f,s):(P/f).write_text(s)
def tsv(f,h,rows):
    with (P/f).open('w') as o:w=csv.writer(o,delimiter='\t');w.writerow(h);w.writerows(rows)
def K(batch,key):return U.KEY2ID['ev7_batch'+batch+':'+key]
def find(act,fac=None,cite=None,new=True):
    return [r['id'] for r in D[act]['rules'] if (not new or r['id'] in U.NEW) and (fac is None or r['factor']==fac) and (cite is None or cite in r['citation'])]
blocksrc=json.loads((P/'sources/pass4/frozen_PRIORITY_BLOCKERS.json').read_text())
prev={x['blocker_id']:x for x in load('blocker_resolution_pass6.json')['resolutions']}
GEN=U.GENERAL_FLAGS;NON=U.NON_RULE_FLAGS
def usable(i):return not R[i].get('rule_architect_exclusion') and R[i].get('status')!='W' and R[i].get('source_activity_pair_support') not in NON and R[i].get('record_type') not in ['source_bundle','source_index']
res=[]
for b in blocksrc['blockers']:
    aid=b['activity_id'];level=b['level'];f=b['factor'];baseids=b.get('record_ids',[]);p4=prev[b['id']]
    old=p4['status'];ev=set(p4['evidence_record_ids']);new5=set()
    if level=='FACTOR_COMPLETION':
        cand=[r['id'] for r in D[aid]['rules'] if r['factor']==f and r.get('record_type') not in ['source_bundle','source_index']]
        new5={i for i in cand if i in U.NEW};ev|=new5
    for e in U.EDGES:
        if (set(baseids)|ev)&set(e['winner_record_ids']+e['target_record_ids']):
            if level!='FACTOR_COMPLETION' or (set(e['winner_record_ids']+e['target_record_ids'])&new5):
                new5|=set(e['winner_record_ids']+e['target_record_ids'])&set(U.NEW);ev|=new5
    ok=[i for i in ev if i in R and usable(i)];ok5=[i for i in new5 if usable(i)]
    if old in ['resolved','unstated in the sources']:
        st=old;why=p4['reason']+(' Pass7 adds evidence IDs only; status unchanged.' if new5 else '')
    elif level!='FACTOR_COMPLETION':
        st=old;why=p4['reason']+(' Pass7: new source-local evidence/edges linked; record-level questions not closed.' if new5 else ' Pass7: no new record-level evidence.')
    elif not ok:
        st='not found'
        why='No verified applicable primary activity/factor evidence found in the pass1–5 reviewed passages/index (bounded search outcome, NOT a claim that no such rule exists).'
        if new5:why+=' Pass7 items found for this factor are only unverified (W) or narrative attestations, which do not count: '+', '.join(sorted(new5))+'.'
    else:
        st='partial'
        if old=='not found':
            gen=all(R[i].get('source_activity_pair_support') in GEN for i in ok5) and ok5
            why='Pass7 found source-local evidence for this factor ('+str(len(ok5))+' record(s)).'+(' ALL of it is general-scope (rule stated for all/auspicious acts, or a cross-reference) — not activity-named; filter by source_activity_pair_support.' if gen else ' At least one record names the activity directly.')+' Scope, endpoints, tradition binding and cross-source precedence are NOT established; no full factor certificate.'
        else:why=p4['reason']+(' Pass7 adds '+str(len(ok5))+' new evidence record(s); still partial.' if ok5 else '')
    if level=='FACTOR_COMPLETION' and f in U.MODERN_FACTORS and old=='partial' and not ok:
        st='not found';why='Pass7 user decision (2026-11-12): the only evidence for this modern factor was general-scope (auspicious acts / no activity scope) or a modern website; excluded from activity rules (records keep IDs, flagged rule_architect_exclusion). Bounded search outcome.'
    gen_only=bool(ok) and all(R[i].get('source_activity_pair_support') in GEN for i in ok if i in U.NEW) and not any(i not in U.NEW for i in ok) and bool(ok5)
    res.append(dict(blocker_id=b['id'],activity=aid,level=level,factor=f,classification=b['classification'],previous_status=old,new_status=st,status=st,pass6_status=old,pass7_status=st,
        evidence_record_ids=sorted(ev),new_evidence_record_ids_pass7=sorted(new5),general_scope_only_evidence=gen_only,
        cited_precedence_edge_ids=[e['id'] for e in U.EDGES if ev&set(e['winner_record_ids']+e['target_record_ids'])]+p4.get('cited_precedence_edge_ids',[]),
        modern_factor_out_of_scope=(f in U.MODERN_FACTORS),user_scope_decision=('2026-11-12: modern-only factor; excluded from activity rules unless an in-scope text ties it to the activity' if f in U.MODERN_FACTORS else None),
        reason=why,original_missing_categories=b['missing_categories'],remaining_categories=[] if st=='resolved' else sorted(set(b['missing_categories'])),
        resolution_scope='listed_source_questions_only_NOT_full_activity',full_activity_certificate=None))
def cnt(field,a=None):
    return dict(collections.Counter(x[field] for x in res if x['classification']=='RESEARCH_EVIDENCE_MISSING' and (a is None or x['activity']==a)))
byact={}
for a in U.PRIORITY:
    c=dict(previous=cnt('previous_status',a),new=cnt('new_status',a))
    for d in c.values():
        for s in ['resolved','partial','unstated in the sources','not found']:d.setdefault(s,0)
    c['not_found_to_partial']=sum(1 for x in res if x['activity']==a and x['previous_status']=='not found' and x['new_status']=='partial')
    c['not_found_to_partial_general_scope_only']=sum(1 for x in res if x['activity']==a and x['previous_status']=='not found' and x['new_status']=='partial' and x['general_scope_only_evidence'])
    c['partial_with_new_pass7_evidence']=sum(1 for x in res if x['activity']==a and x['previous_status']=='partial' and x['new_evidence_record_ids_pass7'])
    c['still_not_found']=[x['factor'] or x['blocker_id'] for x in res if x['activity']==a and x['new_status']=='not found']
    byact[a]=c
byact_nonmodern={}
for a_ in U.PRIORITY:
    xs=[x for x in res if x['activity']==a_ and x['classification']=='RESEARCH_EVIDENCE_MISSING' and not x['modern_factor_out_of_scope']]
    byact_nonmodern[a_]=dict(previous=dict(collections.Counter(x['previous_status'] for x in xs)),new=dict(collections.Counter(x['new_status'] for x in xs)),modern_factor_blockers=sum(1 for x in res if x['activity']==a_ and x['modern_factor_out_of_scope']))
audit_summary=dict(by_class=dict(collections.Counter(R[i]['modern_factor_audit'] for i in U.AUDIT)),records={i:dict(factor=R[i]['factor'],audit=R[i]['modern_factor_audit'],rule_architect_exclusion=R[i]['rule_architect_exclusion'],note=R[i]['audit_note']) for i in U.AUDIT},
    new_text_tied_records=[i for i in U.NEW if R[i].get('modern_factor_audit')=='text_tied_to_activity_retain'],do_not_implement=[i for i in R if R[i].get('do_not_implement')])
summary=dict(research_items=sum(x['classification']=='RESEARCH_EVIDENCE_MISSING' for x in res),implementation_items=sum(x['classification']=='IMPLEMENTATION_MISSING' for x in res),total_items=len(res),
    previous_research_status_counts=cnt('previous_status'),new_research_status_counts=cnt('new_status'),by_activity_research_only=byact,by_activity_research_only_excluding_modern_factors=byact_nonmodern,modern_factor_audit=audit_summary,
    implementation_status_counts=dict(collections.Counter(x['new_status'] for x in res if x['classification']=='IMPLEMENTATION_MISSING')))
put('blocker_resolution_pass7.json',{'revision':'pass7','timestamp':STAMP,'input_version':blocksrc['version'],'input_path':'architecture/PRIORITY_BLOCKERS.json (read only; frozen copy sources/pass4/frozen_PRIORITY_BLOCKERS.json); previous_status = blocker_resolution_pass6.json','summary':summary,'resolutions':res,
    'policy':'partial = some source-local evidence exists; never a full-activity certificate. general_scope_only_evidence=true means the only new support is a rule the source states for all/auspicious acts (or a cross-reference), not one naming the activity. W (unverified) and narrative attestations do not lift not found. No blocker is marked resolved by pass7.'})
tsv('blocker_resolution_pass7.tsv',['blocker_id','activity','level','factor','classification','pass6_status','pass7_status','general_scope_only','new_evidence_record_ids_pass7','evidence_record_ids','reason'],
    [[x['blocker_id'],x['activity'],x['level'],x['factor'],x['classification'],x['previous_status'],x['new_status'],x['general_scope_only_evidence'],','.join(x['new_evidence_record_ids_pass7']),','.join(x['evidence_record_ids']),x['reason']] for x in res])
md=['# Blocker resolution — pass7',STAMP,'Input: 599 research blockers + 11 implementation items (610). Previous status = pass6. No architecture files edited. partial is never a full activity certificate.',
    '|Activity|not found (p6→p7)|partial (p6→p7)|unstated|resolved|not found→partial|…of which general-scope only|partial with new evidence|','|---|---|---|---|---|---:|---:|---:|']
for a,c in byact.items():
    md.append('|'+a+'|'+str(c['previous']['not found'])+'→'+str(c['new']['not found'])+'|'+str(c['previous']['partial'])+'→'+str(c['new']['partial'])+'|'+str(c['new']['unstated in the sources'])+'|'+str(c['new']['resolved'])+'|'+str(c['not_found_to_partial'])+'|'+str(c['not_found_to_partial_general_scope_only'])+'|'+str(c['partial_with_new_pass7_evidence'])+'|')
for a,c in byact.items():md.append('**'+a+' still not found:** '+(', '.join(c['still_not_found']) or 'none'))
md=md[:3]+['\n'.join(md[3:3+2+len(byact)])]+md[3+2+len(byact):]
for x in res:md+=['\n## '+x['blocker_id'],'Pass6: '+x['previous_status']+' → Pass7: **'+x['new_status']+'**'+(' (general-scope evidence only)' if x['general_scope_only_evidence'] else ''),x['reason'],'New pass7 evidence: '+(', '.join(x['new_evidence_record_ids_pass7']) or 'none'),'All evidence: '+(', '.join(x['evidence_record_ids']) or 'NONE FOUND in bounded search')]
text('blocker_resolution_pass7.md','\n\n'.join(md)+'\n')
# ---- precedence: P7 edges + source-stated precedence statements (source-local only) ----
STATED=[('ev7_batch1_muhurta_martanda','V5','Muhurta Martanda 4.51, Martandavallabha: the Jyotishprakasha exception (marriage within a month after shanti) applies to a grown girl on a parent\'s death; Bhrigu\'s bar stands otherwise (commentary-local)'),
 ('ev7_batch1_muhurta_martanda','T1','Muhurta Martanda 7.12: facing Venus/Mercury is no fault in the listed cases and gotras (source-local exception)'),
 ('ev7_batch1_muhurta_martanda','T3','Muhurta Martanda 7.13: in necessity travel by reversing Venus (urgent-travel branch)'),
 ('ev7_batch2_pramitakshara','R4','Pramitakshara on MC 13.2 rows 8-9: uttarayana months for all three entries; dakshinayana months (Shravana etc.) for old-house entry; Narada Margashirsha/Kartika middling for new, hence excellent for old'),
 ('ev7_batch3_vidyamadhaviya','T2','Vidyamadhaviya (Guru quoted): vishti arriving in regular order always avoided; out of order auspicious'),
 ('ev7_batch3_vidyamadhaviya','S6','Vidyamadhaviya commentary (Guru quoted): month-prescribed rites by solar months'),
 ('ev7_batch4_hemadri_sgs','H11','Hemadri: simanta once (woman-samskara view, Harita) vs every pregnancy (foetus-samskara view, Vishnu) — vyavastha by view'),
 ('ev7_batch4_hemadri_sgs','H12','Hemadri (Satyavrata quoted): if delivery precedes simanta, the rite is done later with the child')]
stated=[dict(record_id=U.KEY2ID[b+':'+k],statement=s,precedence_scope='source_local_only') for b,k,s in STATED]
put('precedence_pass7.json',{'revision':'pass7','edges':U.EDGES,'source_stated_precedence_statements':stated,'pass6_edges':'precedence_pass6.json, with P6-EDGE-003 and P6-EDGE-006 superseded by p6_edge_fixes below','p6_edge_fixes':U.P6_EDGE_FIXES,
    'policy':'Edges/statements are source-local research readings, not automatic AST rules. No cross-source hierarchy. Placeholders that matched no same-source record are kept in unresolved_target_placeholders.'})
# ---- conflicts (verbatim records retained; unresolved) ----
def ids(*xs):return [i for x in xs for i in x]
CF=[('P7-C01','Entry-type naming: Muhurta Martanda 6.20 "dvyatmaka" (house destroyed by fire etc.) vs Jyotirnibandha / Vasishtha "dvandva" (fire-fear) vs MC 13.2 "jirna" (old / other-built). Same or different subtype is not stated across works.',ids(find('griha_pravesh_old','scope',new=False),find('griha_pravesh_old','scope'))),
 ('P7-C02','Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists',ids(find('griha_pravesh_new','nakshatra',new=False),find('griha_pravesh_after_travel','nakshatra',new=False),find('griha_pravesh_old','nakshatra'))),
 ('P7-C03','Time of entry: MM 6.20 day only, night "kvacit" vs Vidyamadhaviya day auspicious / night middling (Guru: night good with strong benefic lagna lord; Jyotisharnava: day or night) vs NP 716 day or night vs NP 717 forenoon vs Vasishtha 38.4',ids(find('griha_pravesh_new','time_of_day',new=False),find('griha_pravesh_old','time_of_day',new=False),find('griha_pravesh_after_travel','time_of_day',new=False))),
 ('P7-C04','New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists',ids(find('griha_pravesh_new','masa',new=False))),
 ('P7-C05','Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars)',ids(find('sagai_vagdana','nakshatra',new=False))),
 ('P7-C06','Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists',ids(find('simantonnayana','tithi',new=False))),
 ('P7-C07','Simanta month (pass7 additions): MM 3.4 4/6/8; Vidyamadhaviya-Atri 4/6/8 solar; Hemadri-quoted Shaunaka 4/6/8, Gobhila 4/6/8, Vishnu 6/8, Brihaspati 6/8, Baijavapa 4/5/6, Soma 6, Jyotihshastra 6/8, Shankha quickening-to-delivery',ids(find('simantonnayana','masa'))),
 ('P7-C08','Simanta repetition: Harita (once; woman-samskara) vs Vishnu-as-quoted (every pregnancy; foetus-samskara) — Hemadri gives a by-view vyavastha, no winner',ids(find('simantonnayana','scope'))),
 ('P7-C09','Marriage after a death following vagdana: Bhrigu (not to be performed) vs Jyotishprakasha (within a month after shanti; vagdana redone) vs Jyotihsagara (no waiting in famine etc. for a grown girl) — MM commentary restricts JP to praudha on parent death',ids(find('vivah','event_relative_day'),find('vivah','apavada'),find('sagai_vagdana','apavada'),find('sagai_vagdana','event_relative_day'))),
 ('P7-C10','Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side)',ids(find('simantonnayana','vara',new=False)))]
cf=[dict(id=i,status='UNRESOLVED',title=t,record_ids=sorted(set(r)),note='Readings kept verbatim in their records; no winner, union or intersection imposed.') for i,t,r in CF]
put('conflicts_pass7.json',{'revision':'pass7','conflicts':cf,'prior_registers_unchanged':True})
text('conflicts_pass7.md','# Pass7 unresolved conflicts\n\n'+'\n\n'.join('## '+c['id']+' '+c['title']+'\n\nUNRESOLVED — '+c['note']+'\n\n'+', '.join(c['record_ids']) for c in cf)+'\n')
# ---- application scope (pass7 records only) ----
prof=[]
for a in U.PRIORITY:
    g={}
    for r in D[a]['rules']:
        if r['id'] not in U.NEW:continue
        k=r['pass7_scope']['source_profile_id']
        g.setdefault(k,dict(id=k,source_work=r['source_work'],source_class=r['source_class'],edition=r.get('edition','U'),url=r['url'],record_ids=[],general_scope_record_ids=[],complete=False))
        g[k]['record_ids'].append(r['id'])
        if r['pass7_scope']['general_scope_only']:g[k]['general_scope_record_ids'].append(r['id'])
    prof.append(dict(activity=a,source_profiles=list(g.values()),exception_precedence_edge_ids=[e['id'] for e in U.EDGES if {r['id'] for r in D[a]['rules']}&set(e['winner_record_ids']+e['target_record_ids'])],complete_set_of_conditions_certified=False,unknown_is_permission=False))
put('application_scope_pass7.json',{'revision':'pass7','profiles':prof,'policy':'Pass7 profiles are per source witness. Do not union profiles or rank them without a cited source-local edge.'})
# ---- source editions ----
eds={}
for i in U.NEW:
    r=R[i];k=(r['source_work'],r.get('edition','U'),r['url'])
    eds.setdefault(k,dict(source_work=r['source_work'],source_class=r['source_class'],text_type=r.get('text_type','U'),edition=r.get('edition','U'),url=r['url'],local_copy=r.get('local_copy'),status_counts=collections.Counter(),record_ids=[]))
    eds[k]['record_ids'].append(i);eds[k]['status_counts'][r['status']]+=1
EDS=[dict(x,status_counts=dict(x['status_counts'])) for x in eds.values()]
put('source_editions_pass7.json',{'revision':'pass7','witnesses':EDS,'note':'Unknown imprint details marked U. Typed e-texts are not print-collated; T = page image visually checked.'})
text('source_editions_pass7.md','# Source/edition index — pass7\n\n'+'\n\n'.join('## '+x['source_work']+'\n\n'+x['source_class']+' / '+x['text_type']+'\n\n'+x['edition']+'\n\n'+x['url']+'\n\nRecords: '+str(len(x['record_ids']))+' '+json.dumps(x['status_counts']) for x in EDS)+'\n')
# ---- text checklist ----
import pass7_checklist as CL
put('text_checklist_pass7.json',{'revision':'pass7','timestamp':STAMP,'statuses':CL.STATUSES,'texts':CL.TEXTS})
cm=['# Text checklist — pass7',STAMP,'Status vocabulary: '+'; '.join(k+' = '+v for k,v in CL.STATUSES.items()),'Timing/muhurta rules only were sought. "full text obtained" never means the whole text was read.','|Text|Group|Pass6 status|Pass7 status|Pass7 records|Reference / note|URL|','|---|---|---|---|---:|---|---|']
for t in CL.TEXTS:
    n=sum(1 for i in U.NEW if any(w in R[i]['source_work'] for w in t.get('match',[]))) if t.get('match') else 0
    t['pass7_record_count']=n
    cm.append('|'+t['text']+'|'+t['group']+'|'+t.get('pass6_status','new')+'|'+t['status']+'|'+str(n)+'|'+(t.get('pass7_note') or t['note']).replace('|','/')+'|'+t.get('url','')+'|')
summ=collections.Counter(t['status'] for t in CL.TEXTS);cm.insert(3,'Summary: '+', '.join(k+': '+str(v) for k,v in summ.items()))
put('text_checklist_pass7.json',{'revision':'pass7','timestamp':STAMP,'statuses':CL.STATUSES,'summary':dict(summ),'texts':CL.TEXTS})
text('text_checklist_pass7.md','\n\n'.join(cm[:4])+'\n\n'+'\n'.join(cm[4:])+'\n')
# ---- matrix / coverage / collation ----
mat=load('activity_factor_matrix.json');fs=mat['factors'][:]
for r in R.values():
    if r['factor'] not in fs:fs.append(r['factor'])
rows=[];coverage=[]
for aid,a in D.items():
    rr=[r for r in a['rules'] if r.get('record_type') not in ['source_bundle','source_index']];row={'activity':aid}
    for f in fs:
        found=[r for r in rr if r['factor']==f];row[f]='A' if any(r['status'] in ['P','T'] for r in found) else 'O' if found else 'U'
    rows.append(row);coverage.append([aid,len(a['rules']),sum(r['id'] in U.NEW for r in a['rules']),sum(r['id'] in B and r!=B[r['id']] for r in a['rules']),','.join(f for f in fs if row[f]=='U')])
mat.update(revision='pass7',factors=fs,rows=rows);put('activity_factor_matrix.json',mat)
tsv('activity_factor_matrix.tsv',['activity']+fs,[[x['activity']]+[x[f] for f in fs] for x in rows]);tsv('coverage_pass7.tsv',['activity','records','new_records_pass7','changed_existing','missing_factors'],coverage)
coll=load('collation_register.json');have={(c['activity'],c['witness']) for c in coll['cells']}
for c in coll['cells']:
    new=[i for i in U.NEW if i in {r['id'] for r in D[c['activity']]['rules']} and R[i].get('witness')==c['witness'] and R[i]['status'] in ['P','T']]
    if new:c['verified_record_ids']=sorted(set(c['verified_record_ids'])|set(new));c['status']='selected_passage_verified_NOT_full_collation'
for aid in D:
    for w in sorted({R[i].get('witness') for i in U.NEW if i in {r['id'] for r in D[aid]['rules']} and R[i]['status'] in ['P','T']}-{None}):
        if (aid,w) not in have:
            v=sorted(i for i in U.NEW if R[i].get('witness')==w and i in {r['id'] for r in D[aid]['rules']} and R[i]['status'] in ['P','T'])
            coll['cells'].append(dict(activity=aid,witness=w,status='selected_passage_verified_NOT_full_collation',verified_record_ids=v,added_revision='pass7'))
for c in coll['cells']:
    c['scan_verified_record_ids']=sorted(i for i in c['verified_record_ids'] if R[i]['status']=='T');c['typed_witness_record_ids']=sorted(i for i in c['verified_record_ids'] if R[i]['status']=='P')
coll.update(revision='pass7',verified_work_activity_cells=sum(bool(c['verified_record_ids']) for c in coll['cells']),scan_supported_work_activity_cells=sum(bool(c['scan_verified_record_ids']) for c in coll['cells']))
put('collation_register.json',coll);tsv('collation_register.tsv',['activity','witness','status','verified_record_ids'],[[c['activity'],c['witness'],c['status'],','.join(c['verified_record_ids'])] for c in coll['cells']])
# ---- rules + activity pages ----
put('rules.json',D)
for aid,a in D.items():
    lines=['# '+a['title'],a['scope'],'Revision pass7. P=typed witness, T=visually checked scan, W=unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate.']
    if aid in U.PRIORITY:lines+=['## Applicability / exceptions / precedence','See application_scope_pass6.json + application_scope_pass7.json, precedence_pass6.json + precedence_pass7.json, blocker_resolution_pass7.json. Records flagged general_rule_* are general-scope only. Source-local exceptions do not establish cross-book priority.']
    for r in a['rules']:
        lines+=['\n### '+r['id'],'- Factor/status/class: `'+r['factor']+'` / `'+r['status']+'` / `'+r['source_class']+'`','- Record/atomicity: '+r.get('record_type','U')+' / '+r.get('atomicity','U'),'- Revision/change: '+r.get('revision','U')+' / '+r.get('change_status','U'),'- [Interp.] '+r['interpretation'],'- Citation: '+r['citation'],'- Edition: '+r.get('edition','U'),'- URL: '+r['url']]
        if r.get('quote'):lines+=['- ['+r['quote_kind']+'] “'+r['quote']+'”']
        for k in ['source_activity_pair_support','quoted_authority','commentary_layer','scan_image','split_from','supersedes','split_children','condition_context','verification_scope','execution_status','safety_scope']:
            if r.get(k) and not (k=='source_activity_pair_support' and r[k]=='direct_activity'):lines+=['- '+k+': '+str(r[k])]
        if r.get('pass4_scope'):lines+=['- Scope contract (pass4):\n```json\n'+json.dumps(r['pass4_scope'],ensure_ascii=False,indent=2)+'\n```']
        if r.get('pass5_scope'):lines+=['- Scope contract (pass5):\n```json\n'+json.dumps(r['pass5_scope'],ensure_ascii=False,indent=2)+'\n```']
        if r.get('pass6_scope'):lines+=['- Scope contract (pass6):\n```json\n'+json.dumps(r['pass6_scope'],ensure_ascii=False,indent=2)+'\n```']
        if r.get('pass7_scope'):lines+=['- Scope contract (pass7):\n```json\n'+json.dumps(r['pass7_scope'],ensure_ascii=False,indent=2)+'\n```']
    row=next(x for x in rows if x['activity']==aid);lines+=['\n## Unindexed factors',', '.join(f for f in fs if row[f]=='U')+'; absence is not permission.']
    text(aid+'.md','\n\n'.join(lines)+'\n')
# ---- changes.json ----
changes=[]
for aid,a in D.items():
    for r in a['rules']:
        old=B.get(r['id'])
        if old==r:continue
        ks=sorted(k for k in set(r)|set(old or {}) if (old or {}).get(k)!=r.get(k))
        changes.append(dict(id=r['id'],activity=aid,revision='pass7',change_status=r.get('change_status'),change_kinds=['new_evidence' if old is None else 'changed'],changed_fields=ks,reason=' '.join(U.REASONS[r['id']]),field_changes={k:{'before':(old or {}).get(k),'after':r.get(k)} for k in ks} if old else None))
ch=load('changes.json');ch['record_changes']+=changes
ch.update(revision='pass7',timestamp=STAMP,pass7={'timestamp':STAMP,'record_changes':changes,'edges_added':[e['id'] for e in U.EDGES],'artifact_changes':['blocker_resolution_pass7','precedence_pass7','conflicts_pass7','application_scope_pass7','source_editions_pass7','text_checklist_pass7','PASS7_REPORT','coverage_pass7','all derived corpus files'],'architecture_edited':False,'commits':False})
put('changes.json',ch)
counts=dict(activities=len(D),activity_records=len(R),pass6_baseline_records=len(B),existing_ids_retained=len(set(B)&set(R)),new_evidence_records_pass7=len(U.NEW),
    new_status_counts=dict(collections.Counter(R[i]['status'] for i in U.NEW)),changed_existing_records=sum(i in B and r!=B[i] for i,r in R.items()),precedence_edges_pass7=len(U.EDGES),
    source_activity_cells=coll['verified_work_activity_cells'],scan_supported_source_activity_cells=coll['scan_supported_work_activity_cells'],full_activity_certificates=0)
# ---- validation ----
import validate_quotes as VQ
errors=[]
for bm in U.BATCHES:
    n,bad=VQ.check(bm)
    if bad:errors+=['quote miss '+bm+' '+x[0] for x in bad]
if set(B)-set(R):errors.append('stable IDs lost')
if len(R)!=sum(len(a['rules']) for a in D.values()):errors.append('duplicate rule IDs')
for i,r in R.items():
    if i in B and r!=B[i]:
        bad_=[k for k in set(r)|set(B[i]) if r.get(k)!=B[i].get(k) and k not in U.AUDIT_FIELDS]
        if bad_:errors.append('existing record changed outside audit fields '+i+' '+str(bad_))
    if r['source_class'] not in ['shruti','smriti','purana','jyotisha','nibandha','custom']:errors.append(i+' source_class')
    if r.get('quote_kind') not in ['VQ','TRANSCRIBED','Interp.']:errors.append(i+' quote_kind')
    if r.get('scan_image') and not (P/r['scan_image']).exists():errors.append('scan missing '+i)
    if r['status']=='T' and r.get('quote') and r['quote_kind']!='TRANSCRIBED':errors.append(i+' T must be TRANSCRIBED')
for e in U.EDGES+U.P6_EDGE_FIXES:
    for i in e['winner_record_ids']+e['target_record_ids']+e['citation_record_ids']:
        if i not in R:errors.append('edge ref '+i)
for x in res:
    for i in x['evidence_record_ids']:
        if i not in R:errors.append('blocker ref '+i)
if len(res)!=610 or len({x['blocker_id'] for x in res})!=610:errors.append('blocker count')
same=True
for mf in ['sources/pass4/architecture_read_only_manifest.json','sources/pass5/architecture_read_only_manifest.json','sources/pass6/architecture_read_only_manifest.json','sources/pass7/architecture_read_only_manifest.json']:
    if not (P/mf).exists():continue
    arch=json.loads((P/mf).read_text());lst=arch if isinstance(arch,list) else (arch.get('files_read_not_edited') or arch.get('files') or [])
    for x in lst:
        if hashlib.sha256((P/x['path']).read_bytes()).hexdigest()!=x['sha256']:same=False;errors.append('architecture changed '+x['path'])
put('validation.json',dict(counts,validation_ok=not errors,validation_errors=errors,architecture_files_unchanged=same,blocker_summary=summary,scope='Research schema/link/quote integrity; not a production classifier.'))
# ---- corpus.md, report, changelog ----
prior=(Q/'corpus.md').read_text()
bt=['|Activity|not found p6→p7|partial p6→p7|nf→partial (general-only)|','|---|---|---|---|']+['|'+a+'|'+str(c['previous']['not found'])+'→'+str(c['new']['not found'])+'|'+str(c['previous']['partial'])+'→'+str(c['new']['partial'])+'|'+str(c['not_found_to_partial'])+' ('+str(c['not_found_to_partial_general_scope_only'])+')|' for a,c in byact.items()]
bt=['\n'.join(bt)];intro=['# Muhurta activity corpus — pass7',STAMP,'Targeted research, not a complete classifier. All '+str(len(B))+' pass6 IDs retained unchanged; '+str(len(U.NEW))+' new records; architecture untouched; no commits.','## Current counts','```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Pass7 blocker deltas (research items)']+bt+[
 '## Pass7 sources','Muhurta Martanda (IA 202112 page images; root + Martandavallabha; 1904 Khemraj and Gangavishnu scans as OCR concordance), Pramitakshara on MC 13.2 rows 7-9, Vidyamadhaviya with Muhurtadipika (DLI vols II-III, first obtained), Hemadri Caturvargacintamani Kalanirnaya simanta section (DLI 405504), Sankhayana GS 1.6 (chased from Kane). Kane HDH II.1, Sen dictionary, SBE 29/30 used as locators only. See text_checklist_pass7.md.',
 '## Pass7 deliverables','[blocker_resolution_pass7.md](blocker_resolution_pass7.md), [precedence_pass7.json](precedence_pass7.json), [conflicts_pass7.md](conflicts_pass7.md), [application_scope_pass7.json](application_scope_pass7.json), [text_checklist_pass7.md](text_checklist_pass7.md), [PASS7_REPORT.md](PASS7_REPORT.md).',
 '## Master activity × factor matrix','Evidence presence only: A=typed/scan; O=secondary/unverified; U=unindexed, not permission.','|Activity|'+'|'.join(fs)+'|','|---|'+'|'.join('---' for _ in fs)+'|']
intro[-2:]=['\n'.join(intro[-2:]+['|'+r['activity']+'|'+'|'.join(r[f] for f in fs)+'|' for r in rows])]
intro+=['## Earlier passes (pass6 corpus overview retained below verbatim)',prior]
text('corpus.md','\n\n'.join(intro)+'\n')
rep=['# Pass7 report',STAMP,'```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Blocker deltas']+bt+['\nStill not found per activity: see blocker_resolution_pass7.md. Modern-factor blockers are flagged modern_factor_out_of_scope (user decision 2026-11-12) and counted separately below.',
 '## Research-blocker status per priority activity, excluding modern-factor blockers','```json',json.dumps(byact_nonmodern,ensure_ascii=False,indent=1),'```',
 '## Modern-factor audit (existing records; audit fields only, IDs unchanged)','```json',json.dumps(audit_summary,ensure_ascii=False,indent=1),'```',
 '## New conflicts (unresolved, verbatim in conflicts_pass7.md)']+['- '+c['id']+': '+c['title']+' ('+str(len(c['record_ids']))+' records)' for c in cf]+[
 '## What happened to each source']+['- '+t['text']+': '+t['pass6_status']+' → '+t['status']+'; '+str(t.get('pass7_record_count',0))+' new records. '+t['pass7_note'] for t in CL.TEXTS if t.get('pass7_note')]+[
 '## Rule Architect impacts',
 '- User decision (2026-11-12): use only what the texts state. Records with rule_architect_exclusion=true must not enter activity rules (general auspicious-acts scope, no activity scope, or modern websites). Records with modern_factor_audit=mislabelled_classical_time_of_day_not_planetary_hora are classical time-of-day rules filed under "hora": treat as time_of_day; never compute planetary hora from them. ambiguous_hora_term_flag: do not implement planetary hora.',
 '- Modern-factor blockers (choghadiya, rahu_kala, yamaganda, gulika, hora, holashtak, varjyam, dur_muhurta, dwi_tri_pushkara, kharmas) carry modern_factor_out_of_scope=true. They are not research gaps to fill; implement none of them for an activity unless a record with modern_factor_audit=text_tied_to_activity_retain exists (e.g. VIVAH-131/132/139, travel gulika-direction from Vidyamadhaviya).',
 '- Travel "gulika" in Vidyamadhaviya is a DIRECTION rule (do not travel toward gulika/Saturn-kala/vishti), with gulika defined as the half-prahara of Saturn moving round the directions; it is not the modern weekday time-table "gulika kaal".',
 '- '+str(len(U.NEW))+' new records (stable IDs continuing pass6 counters). Existing records changed ONLY in audit fields ('+', '.join(sorted(U.AUDIT_FIELDS))+'); validation enforces this.',
 '- Entry typology: Muhurta Martanda 6.20 + Martandavallabha gives apurva / sapurva / dvyatmaka with distinct star sets; Pramitakshara rows 8-9 complete the month vyavastha (uttarayana months for all three; dakshinayana months for jirna). Mapping dvyatmaka/dvandva/jirna to griha_pravesh_old still needs a subtype guard (P7-C01).',
 '- P6-EDGE-003 fixed as a no-target custom deference (AGS 1.14.8 names no clause); P6-EDGE-006 retargeted to Vasishtha 38.1 (GRIHA_PRAVESH_NEW-087) with GRIHA_PRAVESH_OLD-057 added as co-winner; both in precedence_pass7.json (p6_edge_fixes).',
 '- Do-not-implement: SAGAI_VAGDANA-041 (MP 5.146) and SIMANTONNAYANA-092 (ViS 27.3 W) carry do_not_implement=true. The Hemadri witness record for Vishnu (6th/8th) is the usable reading.',
 '- Chhathi: no panchang (tithi/vara/nakshatra/lagna...) condition for the 6th-day rite was found in any text read in pass7 (MM, Vidyamadhaviya, Hemadri simanta section, SG pdf 515, SRM pdf 397). Keep those blockers not found; do not infer from neonatal or sutika-snana rules.',
 '- '+str(len(U.EDGES))+' P7 edges, all source_local_only. '+str(len(cf))+' new unresolved conflicts (conflicts_pass7).',
 '- Status T records cite page images in sources/pass7/scan_checks; transcriptions in transcriptions_pass7.txt. Hemadri scan is low resolution (656 px): readings at 2x, T but flagged in edition.',
 '- Architecture files unchanged (checksum manifests validated); no commits.']
text('PASS7_REPORT.md','\n\n'.join(rep)+'\n')
log=(P/'CHANGELOG.md').read_text();mark='\n\n# Pass7 — final'
if mark in log:log=log[:log.index(mark)]
log+=mark+' ('+STAMP+')\n\n```json\n'+json.dumps(dict(counts,blocker_summary={a:{'not_found':str(c['previous']['not found'])+'->'+str(c['new']['not found']),'partial':str(c['previous']['partial'])+'->'+str(c['new']['partial'])} for a,c in byact.items()}),ensure_ascii=False,indent=2)+'\n```\n\n'
for c in changes:log+='- `'+c['id']+'` ['+str(c['change_status'])+'] '+R[c['id']]['citation']+'\n'
log+='\n610 blocker mappings (previous/new status) in blocker_resolution_pass7.*; '+str(len(U.EDGES))+' source-local P7 edges; P6-EDGE-003/006 fixed (precedence_pass7.json p6_edge_fixes). No architecture edits. No commits.\n'
log+='\n## Pass7 modern-factor audit (user decision 2026-11-12; audit fields only, IDs unchanged)\n'+'\n'.join('- `'+i+'` '+R[i]['factor']+': '+R[i]['modern_factor_audit']+(' — EXCLUDED from activity rules' if R[i]['rule_architect_exclusion'] else ' — retained')+'. '+R[i]['audit_note'] for i in U.AUDIT)+'\n'+'\n'.join('- `'+i+'` do_not_implement: '+R[i]['do_not_implement_reason'] for i in R if R[i].get('do_not_implement'))+'\n- New text-tied modern-factor records: '+', '.join(audit_summary['new_text_tied_records'])+'\n'
text('CHANGELOG.md',log)
sourcefiles=sorted(p for p in (P/'sources').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
tsv('sources_sha256.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in sourcefiles])
files=sorted(p for p in P.rglob('*') if p.is_file() and not set(['__pycache__','architecture','architecture_pass1_backup_20261107','architecture_pass2_backup_20261107_0908','revisions']).intersection(p.relative_to(P).parts) and p.name!='file_inventory.tsv')
tsv('file_inventory.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in files])
print(json.dumps(dict(counts,validation_errors=errors[:20],n_errors=len(errors),architecture_unchanged=same),indent=2,ensure_ascii=False))
print(json.dumps({a:{k:c[k] for k in ['previous','new','not_found_to_partial','not_found_to_partial_general_scope_only','partial_with_new_pass7_evidence']} for a,c in byact.items()},indent=1))
if errors:raise SystemExit(1)
