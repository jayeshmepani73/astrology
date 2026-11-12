"""Regenerate pass5 research artifacts (successor of finalize_pass4.py). Architecture is strictly read-only. No commits."""
from pathlib import Path
import json,csv,copy,collections,hashlib,datetime
import pass5_update as U
P=Path(__file__).resolve().parent;D,R,B=U.D,U.R,U.BASE;Q=P/'revisions/pass4_snapshot'
STAMP=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M IST')
def load(f):return json.loads((Q/f).read_text())
def put(f,d):(P/f).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def text(f,s):(P/f).write_text(s)
def tsv(f,h,rows):
    with (P/f).open('w') as o:w=csv.writer(o,delimiter='\t');w.writerow(h);w.writerows(rows)
def K(batch,key):return U.KEY2ID['ev_batch'+batch+':'+key]
def find(act,fac=None,cite=None,new=True):
    return [r['id'] for r in D[act]['rules'] if (not new or r['id'] in U.NEW) and (fac is None or r['factor']==fac) and (cite is None or cite in r['citation'])]
blocksrc=json.loads((P/'sources/pass4/frozen_PRIORITY_BLOCKERS.json').read_text())
prev={x['blocker_id']:x for x in load('blocker_resolution_pass4.json')['resolutions']}
GEN=U.GENERAL_FLAGS;NON=U.NON_RULE_FLAGS
def usable(i):return R[i].get('status')!='W' and R[i].get('source_activity_pair_support') not in NON and R[i].get('record_type') not in ['source_bundle','source_index']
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
        st=old;why=p4['reason']+(' Pass5 adds evidence IDs only; status unchanged.' if new5 else '')
    elif level!='FACTOR_COMPLETION':
        st=old;why=p4['reason']+(' Pass5: new source-local evidence/edges linked; record-level questions not closed.' if new5 else ' Pass5: no new record-level evidence.')
    elif not ok:
        st='not found'
        why='No verified applicable primary activity/factor evidence found in the pass1–5 reviewed passages/index (bounded search outcome, NOT a claim that no such rule exists).'
        if new5:why+=' Pass5 items found for this factor are only unverified (W) or narrative attestations, which do not count: '+', '.join(sorted(new5))+'.'
    else:
        st='partial'
        if old=='not found':
            gen=all(R[i].get('source_activity_pair_support') in GEN for i in ok5) and ok5
            why='Pass5 found source-local evidence for this factor ('+str(len(ok5))+' record(s)).'+(' ALL of it is general-scope (rule stated for all/auspicious acts, or a cross-reference) — not activity-named; filter by source_activity_pair_support.' if gen else ' At least one record names the activity directly.')+' Scope, endpoints, tradition binding and cross-source precedence are NOT established; no full factor certificate.'
        else:why=p4['reason']+(' Pass5 adds '+str(len(ok5))+' new evidence record(s); still partial.' if ok5 else '')
    gen_only=bool(ok) and all(R[i].get('source_activity_pair_support') in GEN for i in ok if i in U.NEW) and not any(i not in U.NEW for i in ok) and bool(ok5)
    res.append(dict(blocker_id=b['id'],activity=aid,level=level,factor=f,classification=b['classification'],previous_status=old,new_status=st,status=st,
        evidence_record_ids=sorted(ev),new_evidence_record_ids_pass5=sorted(new5),general_scope_only_evidence=gen_only,
        cited_precedence_edge_ids=[e['id'] for e in U.EDGES if ev&set(e['winner_record_ids']+e['target_record_ids'])]+p4.get('cited_precedence_edge_ids',[]),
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
    c['partial_with_new_pass5_evidence']=sum(1 for x in res if x['activity']==a and x['previous_status']=='partial' and x['new_evidence_record_ids_pass5'])
    c['still_not_found']=[x['factor'] or x['blocker_id'] for x in res if x['activity']==a and x['new_status']=='not found']
    byact[a]=c
summary=dict(research_items=sum(x['classification']=='RESEARCH_EVIDENCE_MISSING' for x in res),implementation_items=sum(x['classification']=='IMPLEMENTATION_MISSING' for x in res),total_items=len(res),
    previous_research_status_counts=cnt('previous_status'),new_research_status_counts=cnt('new_status'),by_activity_research_only=byact,
    implementation_status_counts=dict(collections.Counter(x['new_status'] for x in res if x['classification']=='IMPLEMENTATION_MISSING')))
put('blocker_resolution_pass5.json',{'revision':'pass5','timestamp':STAMP,'input_version':blocksrc['version'],'input_path':'architecture/PRIORITY_BLOCKERS.json (read only; frozen copy sources/pass4/frozen_PRIORITY_BLOCKERS.json); previous_status = blocker_resolution_pass4.json','summary':summary,'resolutions':res,
    'policy':'partial = some source-local evidence exists; never a full-activity certificate. general_scope_only_evidence=true means the only new support is a rule the source states for all/auspicious acts (or a cross-reference), not one naming the activity. W (unverified) and narrative attestations do not lift not found. No blocker is marked resolved by pass5.'})
tsv('blocker_resolution_pass5.tsv',['blocker_id','activity','level','factor','classification','previous_status','new_status','general_scope_only','new_evidence_record_ids_pass5','evidence_record_ids','reason'],
    [[x['blocker_id'],x['activity'],x['level'],x['factor'],x['classification'],x['previous_status'],x['new_status'],x['general_scope_only_evidence'],','.join(x['new_evidence_record_ids_pass5']),','.join(x['evidence_record_ids']),x['reason']] for x in res])
md=['# Blocker resolution — pass5',STAMP,'Input: 599 research blockers + 11 implementation items (610). Previous status = pass4. No architecture files edited. partial is never a full activity certificate.',
    '|Activity|not found (p4→p5)|partial (p4→p5)|unstated|resolved|not found→partial|…of which general-scope only|partial with new evidence|','|---|---|---|---|---|---:|---:|---:|']
for a,c in byact.items():
    md.append('|'+a+'|'+str(c['previous']['not found'])+'→'+str(c['new']['not found'])+'|'+str(c['previous']['partial'])+'→'+str(c['new']['partial'])+'|'+str(c['new']['unstated in the sources'])+'|'+str(c['new']['resolved'])+'|'+str(c['not_found_to_partial'])+'|'+str(c['not_found_to_partial_general_scope_only'])+'|'+str(c['partial_with_new_pass5_evidence'])+'|')
for a,c in byact.items():md.append('**'+a+' still not found:** '+(', '.join(c['still_not_found']) or 'none'))
md=md[:3]+['\n'.join(md[3:3+2+len(byact)])]+md[3+2+len(byact):]
for x in res:md+=['\n## '+x['blocker_id'],'Previous: '+x['previous_status']+' → New: **'+x['new_status']+'**'+(' (general-scope evidence only)' if x['general_scope_only_evidence'] else ''),x['reason'],'New pass5 evidence: '+(', '.join(x['new_evidence_record_ids_pass5']) or 'none'),'All evidence: '+(', '.join(x['evidence_record_ids']) or 'NONE FOUND in bounded search')]
text('blocker_resolution_pass5.md','\n\n'.join(md)+'\n')
# ---- precedence: P5 edges + source-stated precedence statements (source-local only) ----
STATED=[('ev_batch3_narada_purana','N18','NP 1.56.429–432: strength order among panchanga limbs (NP-local)'),('ev_batch3_narada_purana','N19','NP 1.56.440: panchanga purity is a precondition of lagna'),
 ('ev_batch3_narada_purana','N32','NP 1.56.490: accept a small fault with greater merit'),('ev_batch3_narada_purana','N101','NP 1.56.650–651: Abhijit gives results without panchanga purity (not south)'),
 ('ev_batch3_narada_purana','N104','NP 1.56.676–677: manodaya principal over omens'),('ev_batch1_vp_by','VP20','Vivahapatala VP_72: first consider deshachara'),('ev_batch1_vp_by','VP32','Vivahapatala VP_84: family/country custom'),
 ('ev_batch1_vp_by','BY5','Brhadyatra 4.2: danda crossing allowed, shula NOT cancelled'),('ev_batch6_scan_nibandha','S10','Samskara Ganapati: door-deity worship called deshachara (no precedence ranking stated)')]
stated=[dict(record_id=U.KEY2ID[b+':'+k],statement=s,precedence_scope='source_local_only') for b,k,s in STATED]
put('precedence_pass5.json',{'revision':'pass5','edges':U.EDGES,'source_stated_precedence_statements':stated,'pass4_edges':'unchanged in precedence_pass4.json',
    'policy':'Edges/statements are source-local research readings, not automatic AST rules. No cross-source hierarchy. Placeholders that matched no same-source record are kept in unresolved_target_placeholders.'})
# ---- conflicts (verbatim records retained; unresolved) ----
def ids(*xs):return [i for x in xs for i in x]
CF=[('P5-C01','Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only)',find('simantonnayana','masa')),
 ('P5-C02','Yoga-ghatika avoidance values: Agni 127.1–2 vs Garuda 1.59.42–43 vs Narada Purana',ids(find('vivah','yoga','Agni'),find('vivah','yoga','Garuda'),find('vivah','yoga','Narada Purana'))),
 ('P5-C03','Pushya for marriage: NP 1.56.200–201 excludes; MBh 1.190.5 narrates Draupadi\'s marriage with Moon in Pushya (narrative, not rule)',[K('3_narada_purana','N16'),K('5_veda_itihasa_kavya','R7')]),
 ('P5-C04','House entry time: NP 1.56.716 (day or night) vs 1.56.717 (forenoon)',[K('3_narada_purana','N73'),K('3_narada_purana','N74')]),
 ('P5-C05','Marriage season/month exclusions: ApGS 1.2.12 vs VGS 3.13 vs BGS 1.1.18–19 (eke) vs NP 1.56.416/422',ids(find('vivah','ritu'),find('vivah','masa','Grhyasutra'),find('vivah','masa','Narada Purana'))),
 ('P5-C06','Griha pravesh months: Shighrabodha (Vaishakha, Shravana, Phalguna, Ashvina) vs NP 1.56.714 and Agni 121',ids(find('griha_pravesh_new','masa'))),
 ('P5-C07','Muhurta Prakasha 5.150 (house: name-rashi) vs 5.152 (all auspicious rites: birth-rashi)',[K('6_scan_nibandha','S36'),K('6_scan_nibandha','S37'),K('6_scan_nibandha','S38')]),
 ('P5-C08','Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars)',find('sagai_vagdana','nakshatra')),
 ('P5-C09','Chhathi day: Samskara Ganapati 5th+6th or 6th only, vs earlier sixth/seventh-night and fifth-day Jivanti branches',ids(find('chhathi_shashthi_puja','event_relative_day',new=False)))]
cf=[dict(id=i,status='UNRESOLVED',title=t,record_ids=sorted(set(r)),note='Readings kept verbatim in their records; no winner, union or intersection imposed.') for i,t,r in CF]
put('conflicts_pass5.json',{'revision':'pass5','conflicts':cf,'prior_registers_unchanged':True})
text('conflicts_pass5.md','# Pass5 unresolved conflicts\n\n'+'\n\n'.join('## '+c['id']+' '+c['title']+'\n\nUNRESOLVED — '+c['note']+'\n\n'+', '.join(c['record_ids']) for c in cf)+'\n')
# ---- application scope (pass5 records only) ----
prof=[]
for a in U.PRIORITY:
    g={}
    for r in D[a]['rules']:
        if r['id'] not in U.NEW:continue
        k=r['pass5_scope']['source_profile_id']
        g.setdefault(k,dict(id=k,source_work=r['source_work'],source_class=r['source_class'],edition=r.get('edition','U'),url=r['url'],record_ids=[],general_scope_record_ids=[],complete=False))
        g[k]['record_ids'].append(r['id'])
        if r['pass5_scope']['general_scope_only']:g[k]['general_scope_record_ids'].append(r['id'])
    prof.append(dict(activity=a,source_profiles=list(g.values()),exception_precedence_edge_ids=[e['id'] for e in U.EDGES if {r['id'] for r in D[a]['rules']}&set(e['winner_record_ids']+e['target_record_ids'])],complete_set_of_conditions_certified=False,unknown_is_permission=False))
put('application_scope_pass5.json',{'revision':'pass5','profiles':prof,'policy':'Pass5 profiles are per source witness. Do not union profiles or rank them without a cited source-local edge.'})
# ---- source editions ----
eds={}
for i in U.NEW:
    r=R[i];k=(r['source_work'],r.get('edition','U'),r['url'])
    eds.setdefault(k,dict(source_work=r['source_work'],source_class=r['source_class'],text_type=r.get('text_type','U'),edition=r.get('edition','U'),url=r['url'],local_copy=r.get('local_copy'),status_counts=collections.Counter(),record_ids=[]))
    eds[k]['record_ids'].append(i);eds[k]['status_counts'][r['status']]+=1
EDS=[dict(x,status_counts=dict(x['status_counts'])) for x in eds.values()]
put('source_editions_pass5.json',{'revision':'pass5','witnesses':EDS,'note':'Unknown imprint details marked U. Typed e-texts are not print-collated; T = page image visually checked.'})
text('source_editions_pass5.md','# Source/edition index — pass5\n\n'+'\n\n'.join('## '+x['source_work']+'\n\n'+x['source_class']+' / '+x['text_type']+'\n\n'+x['edition']+'\n\n'+x['url']+'\n\nRecords: '+str(len(x['record_ids']))+' '+json.dumps(x['status_counts']) for x in EDS)+'\n')
# ---- text checklist ----
import pass5_checklist as CL
put('text_checklist_pass5.json',{'revision':'pass5','timestamp':STAMP,'statuses':CL.STATUSES,'texts':CL.TEXTS})
cm=['# Text checklist — pass5',STAMP,'Status vocabulary: '+'; '.join(k+' = '+v for k,v in CL.STATUSES.items()),'Timing/muhurta rules only were sought. "full text obtained" never means the whole text was read.','|Text|Group|Status|Pass5 records|Reference / note|URL|','|---|---|---|---:|---|---|']
for t in CL.TEXTS:
    n=sum(1 for i in U.NEW if any(w in R[i]['source_work'] for w in t.get('match',[]))) if t.get('match') else 0
    t['pass5_record_count']=n
    cm.append('|'+t['text']+'|'+t['group']+'|'+t['status']+'|'+str(n)+'|'+t['note'].replace('|','/')+'|'+t.get('url','')+'|')
summ=collections.Counter(t['status'] for t in CL.TEXTS);cm.insert(3,'Summary: '+', '.join(k+': '+str(v) for k,v in summ.items()))
put('text_checklist_pass5.json',{'revision':'pass5','timestamp':STAMP,'statuses':CL.STATUSES,'summary':dict(summ),'texts':CL.TEXTS})
text('text_checklist_pass5.md','\n\n'.join(cm[:4])+'\n\n'+'\n'.join(cm[4:])+'\n')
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
mat.update(revision='pass5',factors=fs,rows=rows);put('activity_factor_matrix.json',mat)
tsv('activity_factor_matrix.tsv',['activity']+fs,[[x['activity']]+[x[f] for f in fs] for x in rows]);tsv('coverage_pass5.tsv',['activity','records','new_records_pass5','changed_existing','missing_factors'],coverage)
coll=load('collation_register.json');have={(c['activity'],c['witness']) for c in coll['cells']}
for c in coll['cells']:
    new=[i for i in U.NEW if i in {r['id'] for r in D[c['activity']]['rules']} and R[i].get('witness')==c['witness'] and R[i]['status'] in ['P','T']]
    if new:c['verified_record_ids']=sorted(set(c['verified_record_ids'])|set(new));c['status']='selected_passage_verified_NOT_full_collation'
for aid in D:
    for w in sorted({R[i].get('witness') for i in U.NEW if i in {r['id'] for r in D[aid]['rules']} and R[i]['status'] in ['P','T']}-{None}):
        if (aid,w) not in have:
            v=sorted(i for i in U.NEW if R[i].get('witness')==w and i in {r['id'] for r in D[aid]['rules']} and R[i]['status'] in ['P','T'])
            coll['cells'].append(dict(activity=aid,witness=w,status='selected_passage_verified_NOT_full_collation',verified_record_ids=v,added_revision='pass5'))
for c in coll['cells']:
    c['scan_verified_record_ids']=sorted(i for i in c['verified_record_ids'] if R[i]['status']=='T');c['typed_witness_record_ids']=sorted(i for i in c['verified_record_ids'] if R[i]['status']=='P')
coll.update(revision='pass5',verified_work_activity_cells=sum(bool(c['verified_record_ids']) for c in coll['cells']),scan_supported_work_activity_cells=sum(bool(c['scan_verified_record_ids']) for c in coll['cells']))
put('collation_register.json',coll);tsv('collation_register.tsv',['activity','witness','status','verified_record_ids'],[[c['activity'],c['witness'],c['status'],','.join(c['verified_record_ids'])] for c in coll['cells']])
# ---- rules + activity pages ----
put('rules.json',D)
for aid,a in D.items():
    lines=['# '+a['title'],a['scope'],'Revision pass5. P=typed witness, T=visually checked scan, W=unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate.']
    if aid in U.PRIORITY:lines+=['## Applicability / exceptions / precedence','See application_scope_pass4.json + application_scope_pass5.json, precedence_pass4.json + precedence_pass5.json, blocker_resolution_pass5.json. Records flagged general_rule_* are general-scope only. Source-local exceptions do not establish cross-book priority.']
    for r in a['rules']:
        lines+=['\n### '+r['id'],'- Factor/status/class: `'+r['factor']+'` / `'+r['status']+'` / `'+r['source_class']+'`','- Record/atomicity: '+r.get('record_type','U')+' / '+r.get('atomicity','U'),'- Revision/change: '+r.get('revision','U')+' / '+r.get('change_status','U'),'- [Interp.] '+r['interpretation'],'- Citation: '+r['citation'],'- Edition: '+r.get('edition','U'),'- URL: '+r['url']]
        if r.get('quote'):lines+=['- ['+r['quote_kind']+'] “'+r['quote']+'”']
        for k in ['source_activity_pair_support','quoted_authority','commentary_layer','scan_image','split_from','supersedes','split_children','condition_context','verification_scope','execution_status','safety_scope']:
            if r.get(k) and not (k=='source_activity_pair_support' and r[k]=='direct_activity'):lines+=['- '+k+': '+str(r[k])]
        if r.get('pass4_scope'):lines+=['- Scope contract (pass4):\n```json\n'+json.dumps(r['pass4_scope'],ensure_ascii=False,indent=2)+'\n```']
        if r.get('pass5_scope'):lines+=['- Scope contract (pass5):\n```json\n'+json.dumps(r['pass5_scope'],ensure_ascii=False,indent=2)+'\n```']
    row=next(x for x in rows if x['activity']==aid);lines+=['\n## Unindexed factors',', '.join(f for f in fs if row[f]=='U')+'; absence is not permission.']
    text(aid+'.md','\n\n'.join(lines)+'\n')
# ---- changes.json ----
changes=[]
for aid,a in D.items():
    for r in a['rules']:
        old=B.get(r['id'])
        if old==r:continue
        ks=sorted(k for k in set(r)|set(old or {}) if (old or {}).get(k)!=r.get(k))
        changes.append(dict(id=r['id'],activity=aid,revision='pass5',change_status=r.get('change_status'),change_kinds=['new_evidence' if old is None else 'changed'],changed_fields=ks,reason=' '.join(U.REASONS[r['id']]),field_changes={k:{'before':(old or {}).get(k),'after':r.get(k)} for k in ks} if old else None))
ch=load('changes.json');ch['record_changes']+=changes
ch.update(revision='pass5',timestamp=STAMP,pass5={'timestamp':STAMP,'record_changes':changes,'edges_added':[e['id'] for e in U.EDGES],'artifact_changes':['blocker_resolution_pass5','precedence_pass5','conflicts_pass5','application_scope_pass5','source_editions_pass5','text_checklist_pass5','PASS5_REPORT','coverage_pass5','all derived corpus files'],'architecture_edited':False,'commits':False})
put('changes.json',ch)
counts=dict(activities=len(D),activity_records=len(R),pass4_baseline_records=len(B),existing_ids_retained=len(set(B)&set(R)),new_evidence_records_pass5=len(U.NEW),
    new_status_counts=dict(collections.Counter(R[i]['status'] for i in U.NEW)),changed_existing_records=sum(i in B and r!=B[i] for i,r in R.items()),precedence_edges_pass5=len(U.EDGES),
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
    if i in B and r!=B[i]:errors.append('existing record changed '+i)
    if r['source_class'] not in ['shruti','smriti','purana','jyotisha','nibandha','custom']:errors.append(i+' source_class')
    if r.get('quote_kind') not in ['VQ','TRANSCRIBED','Interp.']:errors.append(i+' quote_kind')
    if r.get('scan_image') and not (P/r['scan_image']).exists():errors.append('scan missing '+i)
    if r['status']=='T' and r.get('quote') and r['quote_kind']!='TRANSCRIBED':errors.append(i+' T must be TRANSCRIBED')
for e in U.EDGES:
    for i in e['winner_record_ids']+e['target_record_ids']+e['citation_record_ids']:
        if i not in R:errors.append('edge ref '+i)
for x in res:
    for i in x['evidence_record_ids']:
        if i not in R:errors.append('blocker ref '+i)
if len(res)!=610 or len({x['blocker_id'] for x in res})!=610:errors.append('blocker count')
same=True
for mf in ['sources/pass4/architecture_read_only_manifest.json','sources/pass5/architecture_read_only_manifest.json']:
    if not (P/mf).exists():continue
    arch=json.loads((P/mf).read_text());lst=arch if isinstance(arch,list) else (arch.get('files_read_not_edited') or arch.get('files') or [])
    for x in lst:
        if hashlib.sha256((P/x['path']).read_bytes()).hexdigest()!=x['sha256']:same=False;errors.append('architecture changed '+x['path'])
put('validation.json',dict(counts,validation_ok=not errors,validation_errors=errors,architecture_files_unchanged=same,blocker_summary=summary,scope='Research schema/link/quote integrity; not a production classifier.'))
# ---- corpus.md, report, changelog ----
prior=(Q/'corpus.md').read_text()
bt=['|Activity|not found p4→p5|partial p4→p5|nf→partial (general-only)|','|---|---|---|---|']+['|'+a+'|'+str(c['previous']['not found'])+'→'+str(c['new']['not found'])+'|'+str(c['previous']['partial'])+'→'+str(c['new']['partial'])+'|'+str(c['not_found_to_partial'])+' ('+str(c['not_found_to_partial_general_scope_only'])+')|' for a,c in byact.items()]
bt=['\n'.join(bt)];intro=['# Muhurta activity corpus — pass5',STAMP,'Targeted research, not a complete classifier. All '+str(len(B))+' pass4 IDs retained unchanged; '+str(len(U.NEW))+' new records; architecture untouched; no commits.','## Current counts','```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Pass5 blocker deltas (research items)']+bt+[
 '## Pass5 sources','Grhya Sutras (GRETIL/TITUS, 17 witnesses), Vivahapatala, Brhadyatra, Narada Purana 1.56, Agni Purana, Garuda Purana, RV/AV/Ramayana/MBh/Kumarasambhava (narrative only), and page-image-checked Samskara Ganapati, Samskara Ratnamala, Muhurta Prakasha, Shighrabodha. See source_editions_pass5.md and text_checklist_pass5.md.',
 '## Pass5 deliverables','[blocker_resolution_pass5.md](blocker_resolution_pass5.md), [precedence_pass5.json](precedence_pass5.json), [conflicts_pass5.md](conflicts_pass5.md), [application_scope_pass5.json](application_scope_pass5.json), [text_checklist_pass5.md](text_checklist_pass5.md), [PASS5_REPORT.md](PASS5_REPORT.md).',
 '## Master activity × factor matrix','Evidence presence only: A=typed/scan; O=secondary/unverified; U=unindexed, not permission.','|Activity|'+'|'.join(fs)+'|','|---|'+'|'.join('---' for _ in fs)+'|']
intro[-2:]=['\n'.join(intro[-2:]+['|'+r['activity']+'|'+'|'.join(r[f] for f in fs)+'|' for r in rows])]
intro+=['## Earlier passes (pass4 corpus overview retained below verbatim)',prior]
text('corpus.md','\n\n'.join(intro)+'\n')
rep=['# Pass5 report',STAMP,'```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Blocker deltas']+bt+['\nStill not found per activity: see blocker_resolution_pass5.md.','## Rule Architect impacts',
 '- 375 new atomic records appended with new stable IDs (ACTIVITY-NNN continuing pass4 counters); no existing record changed; no new splits.',
 '- New field `source_activity_pair_support`: direct_activity vs general_rule_all_acts_scope_stated_by_source / general_rule_auspicious_acts_scope_stated_by_source / general_rule_no_activity_scope_stated / general_grhya_paribhasha_not_activity_named / cross_reference_interp / narrative_attestation_not_rule. Filter on it; many not-found→partial lifts are general-scope only (see table).',
 '- New `pass5_scope` contracts on new priority records; pass4_scope contracts unchanged.',
 '- 17 P5 edges, all source_local_only; targets resolved only to records of the winner\'s own work; unresolved placeholders listed in the edge.',
 '- Source-stated precedence statements (NP 1.56.429–432, 440, 490, 650–651, 676–677; VP_72/84; BY 4.2) are in precedence_pass5.json, scoped to their source.',
 '- 9 new unresolved conflicts (conflicts_pass5). Simanta month and griha-pravesh month lists differ materially across sources.',
 '- Status T records cite page images in sources/pass5/scan_checks; quotes transcribed by eye. W records (2) must not be computed.',
 '- Muhurta Prakasha 5.146 (sagai age) is a historical child-age rule tagged safety_scope=historical_child_age_rule_do_not_implement.',
 '- Architecture files unchanged (checksum manifest validated); no commits.']
text('PASS5_REPORT.md','\n\n'.join(rep)+'\n')
log=(P/'CHANGELOG.md').read_text();mark='\n\n# Pass5 — final'
if mark in log:log=log[:log.index(mark)]
log+=mark+' ('+STAMP+')\n\n```json\n'+json.dumps(dict(counts,blocker_summary={a:{'not_found':str(c['previous']['not found'])+'->'+str(c['new']['not found']),'partial':str(c['previous']['partial'])+'->'+str(c['new']['partial'])} for a,c in byact.items()}),ensure_ascii=False,indent=2)+'\n```\n\n'
for c in changes:log+='- `'+c['id']+'` ['+str(c['change_status'])+'] '+R[c['id']]['citation']+'\n'
log+='\n610 blocker mappings (previous/new status) in blocker_resolution_pass5.*; '+str(len(U.EDGES))+' source-local P5 edges. No architecture edits. No commits.\n'
text('CHANGELOG.md',log)
sourcefiles=sorted(p for p in (P/'sources').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
tsv('sources_sha256.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in sourcefiles])
files=sorted(p for p in P.rglob('*') if p.is_file() and not set(['__pycache__','architecture','architecture_pass1_backup_20261107','architecture_pass2_backup_20261107_0908','revisions']).intersection(p.relative_to(P).parts) and p.name!='file_inventory.tsv')
tsv('file_inventory.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in files])
print(json.dumps(dict(counts,validation_errors=errors[:20],n_errors=len(errors),architecture_unchanged=same),indent=2,ensure_ascii=False))
print(json.dumps({a:{k:c[k] for k in ['previous','new','not_found_to_partial','not_found_to_partial_general_scope_only','partial_with_new_pass5_evidence']} for a,c in byact.items()},indent=1))
if errors:raise SystemExit(1)
