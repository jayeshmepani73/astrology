"""Counts for REV7D reports (reads architecture outputs; baseline = ../architecture_rev4c_backup_20261113, read-only)."""
import json,collections
from pathlib import Path
A=Path(__file__).resolve().parent.parent;BASE=A.parent/'architecture_rev4c_backup_20261113';BASE100=A.parent/'architecture_7dfinal_1.0.0_backup_20261113'  # RULESPEC-1.0.0 backup (read-only)
BASE101=A.parent/'architecture_7dfinal_1.0.1_backup_20261113'  # RULESPEC-1.0.1 backup (read-only)
MOD={'modern_compilation','modern_custom_note','regional_press_custom_documentation','regional_encyclopedic_custom_documentation'}
PRI=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_after_travel','griha_pravesh_old','vivah','travel']
K=['gating','models_complete','models_partial','models_unresolved','profiles','profiles_complete','profiles_partial','profiles_unresolved','profiles_no_gating','profiles_pair_support_unresolved_only','not_deciding_gating_latent']
SWF=['include_adjacent_verse_tags','include_cross_source_definitions','include_cross_source_readings','include_synonym_gloss_decodings']
def stats(d):
    d=Path(d);N=json.loads((d/'normalized_corpus.json').read_text());P=json.loads((d/'profiles.json').read_text())['profiles'];C=json.loads((d/'coverage.json').read_text());E=json.loads((d/'precedence.json').read_text())['edges'];G=json.loads((d/'variants.json').read_text())['groups']
    VR=json.loads((d/'validation_report.json').read_text())
    R=N['records'];REC={x['id']:x for x in R}
    dec=[x for x in R if x['role']=='GATING_CONDITION'];lat=[x for x in R if x['latent_role']=='GATING_CONDITION' and x['role']!='GATING_CONDITION']
    cs=lambda L:collections.Counter(x['execution_state'] for x in L)
    modern_p={p['id'] for p in P if any(REC[i]['raw'].get('text_type') in MOD for i in p['record_ids'])}
    comp=[p['id'] for p in P if p['certificate']=='COMPLETE']
    by={}
    if P and 'certificate_by_switch' in P[0]:
        for k in sorted(P[0]['certificate_by_switch'],reverse=True):
            c=[p['id'] for p in P if p['certificate_by_switch'][k]=='COMPLETE'];by[k]={'all':len(c),'default_modern_off':len([x for x in c if x not in modern_p])}
    return dict(records=len(R),active=sum(x['active'] for x in R),deciding=len(dec),dec_states=dict(cs(dec)),latent=len(lat),lat_states=dict(cs(lat)),
      certs=dict(collections.Counter(p['certificate'] for p in P)),profiles=len(P),complete=comp,complete_default=[p for p in comp if p not in modern_p],modern_profiles=modern_p,
      edges=len(E),edges_exec=sum(e['executable'] for e in E),cancel=[e['id'] for e in E if e['executable'] and e['runtime']['mode'] in ('CANCEL','RESTRICT')],
      groups=len(G),gscope=dict(collections.Counter(g.get('scope') for g in G)),acts={a['id']:a for a in C['activity_table']},complete_by_switch=by,
      checks=VR.get('checks_total',len(VR.get('checks',[]))),fixtures=VR.get('fixtures_total',len(VR.get('fixtures',[]))))
row=lambda x:[len(x[k]) if isinstance(x[k],list) else x[k] for k in K]
tot=lambda s:[sum(row(v)[i] for v in s['acts'].values()) for i in range(len(K))]
def scen(s):
    """COMPLETE profiles per scenario: (total COMPLETE, COMPLETE that vote under that scenario's modern setting)"""
    b=s['complete_by_switch']
    return {'all switches on, modern off (default)':(b['1111']['all'],b['1111']['default_modern_off']),
            'adjacent-verse off':(b['0111']['all'],b['0111']['default_modern_off']),'synonym-gloss off':(b['1110']['all'],b['1110']['default_modern_off']),
            'cross-source definitions off':(b['1011']['all'],b['1011']['default_modern_off']),'cross-source readings (note 14) off':(b['1101']['all'],b['1101']['default_modern_off']),
            'all four evidence switches off':(b['0000']['all'],b['0000']['default_modern_off']),'modern on (evidence switches default)':(b['1111']['all'],b['1111']['all'])}

def section_101():
    """SPEC.md §0.2f exactly as released in RULESPEC-1.0.1 (read-only from the 1.0.1 backup)."""
    t=(BASE101/'SPEC.md').read_text().split('\n')
    a=t.index("### 0.2f RULESPEC-1.0.1 (J's answers relayed by J, 2026-11-13 18:28 IST)");b=next(i for i in range(a+1,len(t)) if t[i].startswith('### 0.3 '))
    while t[b-1]=='':b-=1
    return t[a:b]
