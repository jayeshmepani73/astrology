"""Pass7d step 7: regenerate per-activity pages, activity_factor_matrix.json/.tsv, coverage_pass7.tsv (recomputed, same columns) and coverage_pass7d.tsv from the current rules.json. Template = finalize_pass7.py. Reads only rules.json + snapshots."""
import json,csv,collections,datetime
from pathlib import Path
P=Path(__file__).resolve().parent.parent
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
D=json.loads((P/'rules.json').read_text())
S6=json.loads((P/'revisions/pass6_snapshot/rules.json').read_text());B6={r['id']:r for v in S6.values() for r in v['rules']}
S7c=json.loads((P/'revisions/pass7c_snapshot/rules.json').read_text());B7c={r['id']:(a,r) for a,v in S7c.items() for r in v['rules']}
PRIORITY=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel']
def active(r):return r.get('record_type')!='source_bundle' and r.get('rule_architect_exclusion') is not True
def tsv(f,h,rows):
    with (P/f).open('w') as o:w=csv.writer(o,delimiter='\t');w.writerow(h);w.writerows(rows)
old_mat=json.loads((P/'activity_factor_matrix.json').read_text());fs=old_mat['factors'][:]
for v in D.values():
    for r in v['rules']:
        if r['factor'] not in fs:fs.append(r['factor'])
rows=[]
for aid,a in D.items():
    rr=[r for r in a['rules'] if r.get('record_type') not in ['source_bundle','source_index']];row={'activity':aid}
    for f in fs:
        found=[r for r in rr if r['factor']==f];row[f]='A' if any(r['status'] in ['P','T'] for r in found) else 'O' if found else 'U'
    rows.append(row)
oldrows={x['activity']:x for x in old_mat['rows']}
cell_changes=[dict(activity=x['activity'],factor=f,before=oldrows.get(x['activity'],{}).get(f),after=x[f]) for x in rows for f in fs if oldrows.get(x['activity'],{}).get(f)!=x[f]]
mat=dict(old_mat);mat.update(revision='pass7d',timestamp=STAMP,factors=fs,rows=rows,pass7d_note='Regenerated from rules.json after pass7d; cells A = a non-bundle record with status P/T, O = record of another status, U = no record (absence is not permission).')
(P/'activity_factor_matrix.json').write_text(json.dumps(mat,ensure_ascii=False,indent=2)+'\n')
tsv('activity_factor_matrix.tsv',['activity']+fs,[[x['activity']]+[x[f] for f in fs] for x in rows])
# coverage
cov7=[];cov7d=[];TAGS=['direct_activity','contextual_activity']
for aid,a in D.items():
    row=next(x for x in rows if x['activity']==aid);miss=','.join(f for f in fs if row[f]=='U')
    cov7.append([aid,len(a['rules']),sum(r['id'] not in B6 for r in a['rules']),sum(r['id'] in B6 and r!=B6[r['id']] for r in a['rules']),miss])
    act=[r for r in a['rules'] if active(r)];tc=collections.Counter(r.get('source_activity_pair_support') for r in act)
    ch7d=[r['id'] for r in a['rules'] if r['id'] in B7c and (r!=B7c[r['id']][1] or B7c[r['id']][0]!=aid)]
    cov7d.append([aid,len(a['rules']),len(act),len(ch7d),tc.get('direct_activity',0),tc.get('contextual_activity',0),sum(v for k,v in tc.items() if k not in TAGS+['unresolved']),tc.get('unresolved',0),','.join(ch7d),miss])
tsv('coverage_pass7.tsv',['activity','records','new_records_pass7','changed_existing','missing_factors'],cov7)
tsv('coverage_pass7d.tsv',['activity','records','active_records','changed_pass7d','direct_activity','contextual_activity','other_pair_tags','unresolved','changed_pass7d_ids','missing_factors'],cov7d)
# pages
EXTRA=['source_activity_pair_support','source_activity_pair_support_basis','source_activity_pair_support_revision','source_activity_pair_support_unresolved_reason','scope_note','quoted_authority','commentary_layer','scan_image','split_from','supersedes','split_children','condition_context','verification_scope','execution_status','safety_scope',
 'pass7c_quote_locator','pass7c_quote_conflict','pass7c_quote_conflict_status','pass7c_note','pass7d_previous_activity','pass7d_polarity','pass7d_note','pass7d_source_local_copy']
pages=0
for aid,a in D.items():
    L=['# '+a['title'],a['scope'],'Revision pass7d (%s). Each record shows its own last revision. P=typed witness, T=visually checked scan, W=unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate. Pair-support tags here are research tags; the architecture build reads architecture/pair_support_tags.json.'%STAMP]
    if aid in PRIORITY:L+=['## Applicability / exceptions / precedence','See application_scope_pass6.json + application_scope_pass7.json, precedence_pass6.json + precedence_pass7.json, blocker_resolution_pass7.json, conflicts_pass7.json + conflicts_pass7d.json. Records flagged general_rule_* are general-scope only. Source-local exceptions do not establish cross-book priority.']
    for r in a['rules']:
        L+=['\n### '+r['id'],'- Factor/status/class: `'+r['factor']+'` / `'+r['status']+'` / `'+r['source_class']+'`','- Record/atomicity: '+r.get('record_type','U')+' / '+r.get('atomicity','U'),'- Revision/change: '+r.get('revision','U')+' / '+r.get('change_status','U'),'- [Interp.] '+r['interpretation'],'- Citation: '+r['citation'],'- Edition: '+r.get('edition','U'),'- URL: '+r['url']]
        if r.get('quote'):L+=['- ['+str(r.get('quote_kind'))+'] “'+r['quote']+'”']
        if r.get('pass7c_context_quote'):L+=['- Context quote (pass7c) ['+str(r.get('pass7c_context_quote_kind'))+'] “'+r['pass7c_context_quote']+'”']
        for q in r.get('pass7d_limit_quotes',[]):L+=['- Limit quote (pass7d) ['+r.get('pass7d_limit_quote_kind','U')+'] “'+q+'”']
        if r.get('pass7d_gloss_quote'):L+=['- Gloss quote (pass7d) ['+r.get('pass7d_gloss_quote_kind','U')+'] “'+r['pass7d_gloss_quote']+'”']
        if r.get('pass7d_sanskrit_witness_quote'):L+=['- Sanskrit witness (pass7d) ['+r['pass7d_sanskrit_witness_quote_kind']+'] “'+r['pass7d_sanskrit_witness_quote']+'” — '+r['pass7d_sanskrit_witness_locator']]
        for k in EXTRA:
            if r.get(k):L+=['- '+k+': '+str(r[k])]
        if r.get('pass7d_history'):L+=['- pass7d changes (before values kept in rules.json pass7d_history): '+', '.join(sorted({h['field'] for h in r['pass7d_history']}))]
        for p in ['pass4','pass5','pass6','pass7']:
            if r.get(p+'_scope'):L+=['- Scope contract ('+p+'):\n```json\n'+json.dumps(r[p+'_scope'],ensure_ascii=False,indent=2)+'\n```']
    row=next(x for x in rows if x['activity']==aid);L+=['\n## Unindexed factors',', '.join(f for f in fs if row[f]=='U')+'; absence is not permission.']
    (P/(aid+'.md')).write_text('\n\n'.join(L)+'\n');pages+=1
out=dict(STAMP=STAMP,pages=pages,matrix_rows=len(rows),factors=len(fs),matrix_cell_changes_vs_previous_file=cell_changes,coverage_rows=len(cov7d))
json.dump(out,open(P/'pass7d_work/regen_data.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
