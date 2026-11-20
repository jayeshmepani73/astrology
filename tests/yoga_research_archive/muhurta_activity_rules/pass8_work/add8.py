"""Pass8 batch writer: validates and appends new records / corrections / nothing-found entries; updates the ledger. Idempotent per batch id."""
import json,sys,collections
import lib8
from lib8 import P,load,save,found,now
ADD='rules_pass8_additions.json';COR='corrections_pass8.json';NF='nothing_found_pass8.json';LED='pass8_work/ledger.json'
R=load('rules.json');ACTS=list(R)
EXIST={r['id'] for v in R.values() for r in v['rules']}
EXQ=collections.defaultdict(set)
for a,v in R.items():
    for r in v['rules']:
        if r.get('quote'):EXQ[a].add(lib8.norm(r['quote']).replace(' ',''))
CORE=json.load(open(P/'pass8_work/core29.json'))
CORE_WORKS={w for v in CORE.values() for w in v}
CORE_TEXT={w:t for t,v in CORE.items() for w in v}
FACTORS=set(load('activity_factor_matrix.json')['factors'])|{'event_relative_day','time_of_day','age','day_count','season','general_prohibition','exemption','agnihotra','vara_nakshatra_yoga','muhurta'}
TAGS={'direct_activity','contextual_activity','general_entry_rule_entry_type_not_specified','related_rite_context_not_activity_named','general_rule_all_acts_scope_stated_by_source','general_rule_auspicious_acts_scope_stated_by_source','narrative_attestation_not_rule','cross_reference_interp'}
def ledger():
    return load(LED,dict(started=now(),batches={},pairs={},gapfile_checks=[]))
def add(batch,meta,recs=(),cors=(),nf=(),pairs=None):
    L=ledger()
    if batch in L['batches'] and L['batches'][batch].get('status')=='done':print('batch already done',batch);return
    A=load(ADD,dict(revision='pass8',schema='rules.json record schema + activity field',records=[]));C=load(COR,dict(revision='pass8',corrections=[]));N=load(NF,dict(revision='pass8',pairs=[]))
    used=EXIST|{r['id'] for r in A['records']}|set(L.get('retired_ids',[]));cnt=collections.Counter()
    for r in A['records']:cnt[r['activity']]+=1
    err=[];new=[];dupq=[]
    for x in recs:
        a=x['activity']
        if a not in ACTS:err.append('bad activity '+a);continue
        if x['factor'] not in FACTORS:err.append('bad factor %s'%x['factor'])
        if x['source_activity_pair_support'] not in TAGS:err.append('bad tag '+x['source_activity_pair_support'])
        if x['quote_kind'] not in('VQ','TRANSCRIBED'):err.append('kind')
        if not found(x['quote'],x['local_copy']):err.append('quote not found %s: %s'%(x['local_copy'],x['quote'][:60]))
        if x.get('context_quote') and not found(x['context_quote'],x['local_copy']):err.append('context quote not found: '+x['context_quote'][:50])
        q=lib8.norm(x['quote']).replace(' ','')
        if q in EXQ[a]:dupq.append((a,x['quote'][:50]))
        n=cnt[a]+1
        while '%s-P8-%03d'%(a.upper(),n) in used:n+=1
        rid='%s-P8-%03d'%(a.upper(),n);used.add(rid);cnt[a]=n
        rec=dict(id=rid,activity=a,factor=x['factor'],interpretation=x['interp'],citation=x['citation'],chapter_verse=x.get('cv',x['citation']),quote=x['quote'],quote_kind=x['quote_kind'],
          interpretation_kind='Interp.',status=x.get('status','P' if x['quote_kind']=='VQ' else 'T'),record_type='atomic_condition_evidence',atomicity=x.get('atomicity','single_condition_with_explicit_context'),
          revision='pass8',change_status='new_evidence_pass8',execution_status='research_only_scope_compilation_required',
          source_activity_pair_support=x['source_activity_pair_support'],source_activity_pair_support_basis=x['basis'],source_activity_pair_support_revision='pass8',
          source_work=meta['source_work'],source_class=meta['source_class'],text_type=meta['text_type'],edition=meta['edition'],url=meta['url'],witness=meta['witness'],local_copy=x['local_copy'],
          source_set=meta.get('source_set') or ('core_29' if meta['source_work'] in CORE_WORKS else 'extended_list'),core_29_text=meta.get('core_29_text') or CORE_TEXT.get(meta['source_work']),pass8_batch=batch,pass8_polarity=x.get('polarity'),pass8_scope=dict(binding='Only this work/edition; no cross-source precedence inferred',scope_complete=False,unknown_is_permission=False,general_scope_only=x['source_activity_pair_support'].startswith('general_rule')))
        for k in ('condition_context','quoted_authority','commentary_layer','pass8_note','scan_image','context_quote'):
            if x.get(k):rec[k]=x[k]
        new.append(rec)
    for c in cors:
        if c['record_id'] not in EXIST:err.append('correction for unknown id '+c['record_id'])
        if c.get('evidence_quote') and not found(c['evidence_quote'],c['evidence_local_copy']):err.append('correction evidence not found '+c['record_id'])
        if c.get('second_evidence_quote') and not found(c['second_evidence_quote'],c['second_evidence_local_copy']):err.append('second evidence not found '+c['record_id'])
        if c.get('context_quote') and not found(c['context_quote'],c['evidence_local_copy']):err.append('context evidence not found '+c['record_id'])
        old=next((r for v in R.values() for r in v['rules'] if r['id']==c['record_id']),{})
        if c['field'] in old and old.get(c['field'])!=c['old_value']:err.append('old value mismatch %s %s'%(c['record_id'],c['field']))
    if err:print(json.dumps(err,ensure_ascii=False,indent=1));raise SystemExit('BATCH %s FAILED; nothing written'%batch)
    A['records']+=new;C['corrections']+=[dict(c,batch=batch) for c in cors];N['pairs']+=[dict(x,batch=batch) for x in nf]
    for f,o in((ADD,A),(COR,C),(NF,N)):o['updated']=now();save(f,o)
    L['batches'][batch]=dict(meta,status='done',finished=now(),records_added=len(new),corrections=len(cors),nothing_found=len(nf),duplicate_quote_warnings=dupq)
    for k,v in (pairs or {}).items():L['pairs'][k]=v
    save(LED,L)
    print(batch,'added',len(new),'corrections',len(cors),'nothing_found',len(nf),'dupq',len(dupq))
    return new
def gapcheck(note=''):
    L=ledger();p=P/'extraction_gaps_pass8.json'
    L['gapfile_checks'].append(dict(at=now(),exists=p.exists(),mtime=(lib8.datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime('%Y-%m-%d %H:%M IST') if p.exists() else None),note=note));save(LED,L)
    return L['gapfile_checks'][-1]
if __name__=='__main__':print(gapcheck(sys.argv[1] if len(sys.argv)>1 else ''))
