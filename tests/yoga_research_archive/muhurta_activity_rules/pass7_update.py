"""Pass7 targeted evidence over frozen pass6 (revisions/pass6_snapshot). Research only; architecture/ is never written.
Evidence tuples live in pass7_work/ev7_batch*.py: (key, activity, factor, interpretation, srckey, loc, quote[, kwdict])."""
from pathlib import Path
import json,copy,re,hashlib,collections,importlib,sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'pass7_work'));sys.path.insert(1,str(P/'pass5_work'))
D=json.loads((P/'revisions/pass6_snapshot/rules.json').read_text())
BASE={r['id']:copy.deepcopy(r) for a in D.values() for r in a['rules']};R={r['id']:r for a in D.values() for r in a['rules']}
PRIORITY=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel']
BATCHES=['ev7_batch1_muhurta_martanda','ev7_batch2_pramitakshara','ev7_batch3_vidyamadhaviya','ev7_batch4_hemadri_sgs']
MODS={b:importlib.import_module(b) for b in BATCHES}
REASONS=collections.defaultdict(list);NEW=[];EDGES=[];KEY2ID={};KEY2SRC={};SRC={}
GENERAL_FLAGS={'general_rule_all_acts_scope_stated_by_source','general_rule_auspicious_acts_scope_stated_by_source','general_rule_no_activity_scope_stated','general_grhya_paribhasha_not_activity_named','cross_reference_interp','general_entry_rule_entry_type_not_specified','related_rite_context_not_activity_named','related_neonatal_period_not_day_named'}
NON_RULE_FLAGS={'narrative_attestation_not_rule'}
NEXT={a:max([int(m.group(1)) for r in v['rules'] if (m:=re.fullmatch(re.escape(a.upper())+r'-(\d+)',r['id']))],default=0)+1 for a,v in D.items()}
SUBTYPE={'sagai_vagdana':'selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement','chhathi_shashthi_puja':'neonatal/monthly/Jivanti branches MUST be distinguished','griha_pravesh_new':'ordinary first/new entry unless explicit subtype guard','griha_pravesh_old':'old/rebuilt/emergency branches MUST be distinguished','griha_pravesh_after_travel':'return-entry, not ordinary first/new entry','simantonnayana':'Vedic simanta; regional celebration not automatically equivalent','vivah':'marriage; matching vs election vs godhuli stages separate','travel':'departure vs return-entry; royal/ordinary/urgent/short separate'}
def add(batch,key,a,f,t,s,loc,q,kw):
    if a not in D:raise SystemExit('unknown activity '+a+' in '+key)
    rid=a.upper()+'-'+str(NEXT[a]).zfill(3);NEXT[a]+=1
    meta=copy.deepcopy(MODS[batch].SRC[s]);status=meta.pop('status','P');kw=dict(kw or {});status=kw.pop('status',status)
    if 'UNVERIFIED' in t:status='W'
    support=kw.pop('source_activity_pair_support','direct_activity')
    qk=('TRANSCRIBED' if status=='T' else 'VQ') if q else 'Interp.'
    r=dict(id=rid,factor=f,interpretation=t,citation=meta['source_work']+' '+loc,chapter_verse=loc,quote=q,quote_kind=qk,interpretation_kind='Interp.',status=status,
           record_type='atomic_condition_evidence',atomicity='single_condition_with_explicit_context',revision='pass7',change_status='new_evidence_pass7',
           execution_status='research_only_scope_compilation_required',source_activity_pair_support=support,pass7_batch=batch,pass7_key=key.split(':',1)[1],**meta)
    r.update(kw)
    if status=='W':r['verification_scope']='UNVERIFIED reading (unclear or corrupt e-text); do not compute from this record'
    D[a]['rules'].append(r);R[rid]=r;NEW.append(rid);KEY2ID[key]=rid;KEY2SRC[key]=(batch,s)
    REASONS[rid].append('Pass7 bounded primary/source-witness reading ('+batch+'); no cross-work default hierarchy inferred.')
    return rid
for b in BATCHES:
    for e in MODS[b].EV:
        k,a,f,t,s,loc,q=e[:7];kw=e[7] if len(e)>7 else None
        k=b+':'+k
        if k in KEY2ID:raise SystemExit('duplicate key '+k+' in '+b+' first '+str(KEY2SRC[k]))
        add(b,k,a,f,t,s,loc,q,kw)
        SRC[(b,s)]=MODS[b].SRC[s]
# Same-school family override for placeholder resolution (Baudhayana sutra + sesasutra).
FAMILY={}
def resolve(winners,targets):
    out=[];unres=[]
    fam=set().union(*[FAMILY.get(w,{KEY2SRC[w]}) for w in winners])
    works={MODS[b].SRC[s]['source_work'] for b,s in fam}
    for t in targets:
        if t.startswith('ID:'):out.append(t[3:]);continue
        if t in KEY2ID:out.append(KEY2ID[t]);continue
        act,_,fac=t.split(':');aid=act.lower()
        ids=[r['id'] for r in D[aid]['rules'] if r['factor']==fac and r.get('source_work') in works and r['id'] not in [KEY2ID[w] for w in winners] and r.get('record_type')!='source_bundle']
        if ids:out+=ids
        else:unres.append(t)
    return out,unres
for b in BATCHES:
    for x in MODS[b].EDGES:
        winners,targets,guard,rel,limits=x
        winners=[b+':'+w for w in winners];targets=[t if (':factor:' in t or t.startswith('ID:')) else b+':'+t for t in targets]
        tids,unres=resolve(winners,targets);wids=[KEY2ID[w] for w in winners]
        e=dict(id='P7-EDGE-'+str(len(EDGES)+1).zfill(3),winner_record_ids=wids,target_record_ids=tids,guard=guard,relation=rel,citation_record_ids=wids,
               target_clause_selector=None,source_status='Interp.',precedence_scope='source_local_only',limitations=limits,
               unresolved_target_placeholders=unres,target_resolution='same source work as the winner only (source-local); placeholder = activity:factor',batch=b)
        EDGES.append(e)
        for i in wids+tids:REASONS[i]
# Pass7 scope contracts for new priority records (older scope contracts untouched).
for a in PRIORITY:
    for r in D[a]['rules']:
        if r['id'] not in NEW:continue
        binding=r.get('witness') or r['url']
        r['pass7_scope']=dict(source_profile_id='WITNESS-'+hashlib.sha256(binding.encode()).hexdigest()[:12],activity_scope=SUBTYPE[a],predicate_as_indexed=r['interpretation'],
            source_activity_pair_support=r['source_activity_pair_support'],
            binding='Only this work/edition and named or quoted authority; no geographic auto-selection',pass7_review='selected_source_passage_read_pass7',
            scope_complete=False,unknown_is_permission=False,calendar_endpoints='UNSTATED unless independently cited',
            cross_source_precedence='UNSTATED unless an explicit source-local P5/P6/P7 edge cites it; no inferred hierarchy',
            exception_relations=[e['id'] for e in EDGES if r['id'] in e['winner_record_ids']+e['target_record_ids']],
            general_scope_only=r['source_activity_pair_support'] in GENERAL_FLAGS,narrative_only=r['source_activity_pair_support'] in NON_RULE_FLAGS)
exec(open(P/'pass7_work'/'audit_pass7.py').read())
if __name__=='__main__':
    print(len(NEW),'new records',len(EDGES),'edges',collections.Counter(R[i]['status'] for i in NEW))
    for e in EDGES:print(e['id'],e['winner_record_ids'],len(e['target_record_ids']),e['unresolved_target_placeholders'])
    print('audited',len(AUDITED),collections.Counter(R[i]['modern_factor_audit'] for i in AUDITED if 'modern_factor_audit' in R[i]))
    for e in P6_EDGE_FIXES:print(e['id'],e['target_record_ids'],e['unresolved_target_placeholders'])
