#!/usr/bin/env python3
"""Pass-4 architecture on the frozen pass-7 corpus: reference evaluator + validator.

Run:  /workspace/.venv-muhurta-schema/bin/python validate.py
Writes validation_report.json, TEST_REPORT.md, example_output.json. Reads only files in this
directory and frozen_pass7/ (never modifies them). Exact arithmetic only: ints and Fraction; floats rejected.
"""
import json, itertools, hashlib, itertools, collections, re, sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE / 'frozen_pass7'
SAFE_INT = 9007199254740991          # named bound, criterion 4
MAX_VARIANT_COMBINATIONS = 4096      # named guard against combinatorial explosion
ALL_UNRESOLVED = 'ALL_UNRESOLVED'
ALL_PROFILES = 'ALL_PROFILES'

def load(name): return json.loads((HERE / name).read_text())
CORPUS = load('normalized_corpus.json'); REC = {r['id']: r for r in CORPUS['records']}
PROFILES = {p['id']: p for p in load('profiles.json')['profiles']}
EDGES = load('precedence.json')['edges']
GROUPS = {g['id']: g for g in load('variants.json')['groups']}
CONFIG = load('config.json'); FIELDS = load('input_fields.json')['fields']
COVERAGE = load('coverage.json'); SPEC = load('evaluation_spec.json'); SCHEMA = load('schema.json')
ACTIVITIES = sorted({r['activity_id'] for r in CORPUS['records']})
PROFILES_OF = collections.defaultdict(list)
for _p in PROFILES.values(): PROFILES_OF[_p['activity_id']].append(_p['id'])
FLAG_NAMES = sorted(CONFIG['optional_flags'])
MODERN_TEXT_TYPES = {'modern_compilation', 'modern_custom_note', 'regional_press_custom_documentation', 'regional_encyclopedic_custom_documentation'}

def result(status, reason, valid=True, value=None, rejected=None, **extra):
    """Criterion 12: every terminal returns status/valid/computed_value/reason/rejected_candidates."""
    d = {'status': status, 'valid': valid, 'computed_value': value, 'reason': reason, 'rejected_candidates': rejected or []}
    d.update(extra); return d

# ------------------------------------------------------------------ input validation
INT_RE = re.compile(r'^-?[0-9]+$'); POS_RE = re.compile(r'^[1-9][0-9]*$')
def to_exact(v):
    """int or {'numerator','denominator'} strings -> Fraction; anything else -> None (malformed)."""
    if type(v) is int: return Fraction(v) if abs(v) <= SAFE_INT else None
    if isinstance(v, dict) and set(v) == {'numerator', 'denominator'}:
        n, d = v['numerator'], v['denominator']
        if isinstance(n, str) and isinstance(d, str) and INT_RE.match(n) and POS_RE.match(d):
            ni, di = int(n), int(d)
            if abs(ni) <= SAFE_INT and di <= SAFE_INT: return Fraction(ni, di)
    return None

def validate_facts(facts):
    if not isinstance(facts, dict): return ['FACTS_NOT_OBJECT']
    errs = []
    for k, v in sorted(facts.items()):
        spec = FIELDS.get(k)
        if spec is None or v is None: continue          # unregistered ignored; null = missing
        t = spec['type']; bad = False
        is_bool = type(v) is bool; is_int = type(v) is int
        if t == 'boolean': bad = not is_bool
        elif t == 'integer':
            bad = not is_int or abs(v) > SAFE_INT or ('minimum' in spec and v < spec['minimum']) or ('maximum' in spec and v > spec['maximum'])
        elif t == 'exact':
            q = to_exact(v); bad = q is None or ('minimum' in spec and q < spec['minimum'])
        elif t == 'string':
            bad = not isinstance(v, str) or not v or ('enum' in spec and v not in spec['enum'])
        elif t == 'string_set':
            bad = (not isinstance(v, list) or len(set(map(str, v))) != len(v) or any(not isinstance(x, str) or not x for x in v)
                   or ('enum' in spec and any(x not in spec['enum'] for x in v)))
        if bad: errs.append('MALFORMED_FIELD:' + k)
    return errs

def validate_config(cfg):
    errs = []
    if not isinstance(cfg, dict): return ['CONFIG_NOT_OBJECT']
    if cfg.get('mode') != 'EXTRACT': errs.append('CONFIG_MODE')
    if cfg.get('evaluation_mode') not in ('WITH_CANCELLATIONS', 'WITHOUT_CANCELLATIONS'): errs.append('CONFIG_EVALUATION_MODE')
    fl = cfg.get('optional_flags')
    if not isinstance(fl, dict) or sorted(fl) != FLAG_NAMES or any(type(x) is not bool for x in fl.values()): errs.append('CONFIG_FLAGS')
    dis = cfg.get('disabled_rule_ids', [])
    if not isinstance(dis, list) or any(i not in REC or not REC[i]['active'] for i in dis): errs.append('CONFIG_DISABLED_IDS')
    ts = cfg.get('tradition_selection', {})
    if not isinstance(ts, dict): errs.append('CONFIG_TRADITION_SELECTION')
    else:
        for g, o in ts.items():
            if g not in GROUPS or (o != ALL_UNRESOLVED and o not in {x['id'] for x in GROUPS[g]['options']}): errs.append('CONFIG_TRADITION_SELECTION:' + str(g))
    ps = cfg.get('profile_selection', {})
    if not isinstance(ps, dict): errs.append('CONFIG_PROFILE_SELECTION')
    else:
        for a, p in ps.items():
            if a not in ACTIVITIES or (p != ALL_PROFILES and p not in PROFILES_OF[a]): errs.append('CONFIG_PROFILE_SELECTION:' + str(a))
    return errs

# ------------------------------------------------------------------ predicate AST (three-state, no eval)
def ev(n, f):
    op = n['op']
    if op == 'MEMBER':
        v = f.get(n['field'])
        if v is None: return None
        return any(type(v) is type(x) and v == x for x in n['values'])
    if op == 'CONTAINS':
        v = f.get(n['field']); return None if v is None else n['value'] in v
    if op == 'GE':
        v = f.get(n['field']); return None if v is None else v >= n['threshold']
    if op == 'GT':
        v = f.get(n['field']); return None if v is None else to_exact(v) > n['threshold']
    if op == 'EQ_FIELDS':
        a, b = f.get(n['left']), f.get(n['right']); return None if a is None or b is None else a == b
    if op == 'ALL':
        vals = [ev(a, f) for a in n['args']]
        return False if False in vals else (None if None in vals else True)
    if op == 'ANY':
        vals = [ev(a, f) for a in n['args']]
        return True if True in vals else (None if None in vals else False)
    if op == 'NOT':
        v = ev(n['arg'], f); return None if v is None else not v
    if op == 'NOT_STATED':  # PASS4B: conjunct whose term the text does not define (e.g. P7-EDGE-001 masam antarat); always UNKNOWN, never guessed
        return None
    raise ValueError('non-whitelisted op ' + op)

def fields_in(n, acc=None):
    acc = set() if acc is None else acc
    if n is None: return acc
    for k in ('field', 'left', 'right'):
        if k in n: acc.add(n[k])
    for a in n.get('args', []): fields_in(a, acc)
    if 'arg' in n: fields_in(n['arg'], acc)
    return acc

# ------------------------------------------------------------------ rule evaluation (criterion 3: named booleans)
def evaluate_rule(rid, facts, alternative=None):
    rec = REC[rid]; m = rec['model']
    pred = m['alternatives'][alternative] if alternative else m['predicate']
    app_value = True if m['applicability'] is None else ev(m['applicability'], facts)
    pred_value = ev(pred, facts)
    is_not_applicable = app_value is False
    is_app_unknown = app_value is None
    is_true, is_false = pred_value is True, pred_value is False
    missing = sorted(x for x in fields_in(pred) | fields_in(m['applicability']) if facts.get(x) is None)
    eff = m['effect']
    if is_not_applicable: out = 'NOT_APPLICABLE'
    elif is_app_unknown: out = 'MISSING_FACT'
    elif eff == 'CANCEL_GUARD': out = 'GUARD_TRUE' if is_true else ('GUARD_FALSE' if is_false else 'GUARD_UNKNOWN')
    elif pred_value is None: out = 'MISSING_FACT'
    elif eff == 'FORBID': out = 'FORBID_MATCHED' if is_true else 'FORBID_NOT_TRIGGERED'
    elif eff == 'REQUIRE': out = 'REQUIREMENT_MET' if is_true else 'REQUIREMENT_UNMET'
    elif eff in ('ALLOW', 'RECOMMEND'): out = 'ALLOW_MATCHED' if is_true else 'ALLOW_NOT_MATCHED'
    elif eff == 'QUALIFIED': out = 'QUALIFIED_MATCHED' if is_true else 'QUALIFIED_NOT_MATCHED'
    else: raise ValueError(eff)
    return {'record_id': rid, 'effect': eff, 'outcome': out, 'alternative': alternative, 'missing_fields': missing if out in ('MISSING_FACT', 'GUARD_UNKNOWN') else [],
            'citation': rec['raw']['citation'], 'grade': m.get('grade')}

# ------------------------------------------------------------------ selection (criterion 7)
def variant_dimensions(prof, cfg):
    """Returns (dims, selection_disabled). dim = (group_id, kind, {option: in-profile members}, options to evaluate).
    IN_SOURCE groups expand inside the profile; CROSS_SOURCE groups never resolve inside a profile and only act
    when the caller selects an option (then the other options' members are disabled)."""
    gating = set(prof['gating_record_ids']); dims = []; sel_disabled = set()
    for gid in prof['variant_group_ids']:
        g = GROUPS[gid]; sel = cfg['tradition_selection'].get(gid, ALL_UNRESOLVED)
        is_in_source = g['scope'] == 'IN_SOURCE'
        if g.get('conditional_scope'):  # PASS4C J-7 revert: reading of how far a record's condition extends over another group's options
            cs = g['conditional_scope']
            if cs['record'] in gating and REC[cs['record']]['execution_state'] == 'EXECUTABLE':
                opts = [o['id'] for o in g['options']]
                dims.append((gid, 'COND', cs, opts if sel == ALL_UNRESOLVED else [sel]))
            continue
        if g.get('record_alternatives'):
            if g['record_alternatives'] in gating and REC[g['record_alternatives']]['execution_state'] == 'EXECUTABLE':
                opts = [o['id'] for o in g['options']]
                dims.append((gid, 'ALT', {o: {g['record_alternatives']} for o in opts}, opts if sel == ALL_UNRESOLVED else [sel]))
            continue
        rel = {o['id']: set(o['member_record_ids']) & gating for o in g['options']}
        if not is_in_source:
            if sel != ALL_UNRESOLVED:
                sel_disabled |= (set().union(*rel.values()) - rel.get(sel, set()))
            continue
        rel = {k: v for k, v in rel.items() if v}
        if sel != ALL_UNRESOLVED:
            if sel in rel: dims.append((gid, 'SEL', rel, [sel]))
        elif len(rel) >= 2: dims.append((gid, 'SEL', rel, list(rel)))
    return dims, sel_disabled

def select_profiles(activity, cfg):
    sel = cfg['profile_selection'].get(activity, ALL_PROFILES)
    return sorted(PROFILES_OF[activity]) if sel == ALL_PROFILES else [sel]

# ------------------------------------------------------------------ evaluation of one profile under one variant combination
def evaluate_combination(prof, facts, cfg, disabled, alts, edge_option):
    flags = cfg['optional_flags']
    edges_on = flags['apply_in_source_edges'] and cfg['evaluation_mode'] == 'WITH_CANCELLATIONS'
    perms_on = flags['enable_profile_local_permissions']
    skip = set(cfg['disabled_rule_ids']) | disabled
    outs = {}
    for rid in prof['gating_record_ids']:
        rec = REC[rid]
        if rec['execution_state'] != 'EXECUTABLE': continue
        if rid in skip: outs[rid] = {'record_id': rid, 'outcome': 'DISABLED', 'effect': rec['model']['effect']}; continue
        if rec['model']['effect'] in ('ALLOW', 'RECOMMEND') and not perms_on: outs[rid] = {'record_id': rid, 'outcome': 'SKIPPED_BY_FLAG', 'effect': rec['model']['effect']}; continue
        outs[rid] = evaluate_rule(rid, facts, alts.get(rid))
    applied_edges = []
    for e in EDGES:
        rt = e['runtime']
        is_same_source_cancel = (e['executable'] or bool(rt and rt.get('runtime_applied'))) and rt and rt['mode'] in ('CANCEL', 'RESTRICT') and prof['id'] in e['target_profiles']
        if not is_same_source_cancel or not edges_on: continue
        if rt.get('flag') and not flags[rt['flag']]: continue
        if rt['mode'] == 'CANCEL':
            g = outs.get(rt['guard_record']); guard_state = None if g is None else g['outcome']
            cancel_true = guard_state == 'GUARD_TRUE'; cancel_unknown = guard_state == 'GUARD_UNKNOWN'
        else:  # RESTRICT: targets cancelled only if guard TRUE and exception record matched
            if rt.get('guard_source_record') in skip: continue  # caller selected an option that disables the record whose conditions form this guard
            gv = ev(rt['guard'], facts)
            if rt.get('exception_record'):
                x = outs.get(rt['exception_record'])
                exc_ok = x is not None and x['outcome'] == 'ALLOW_MATCHED'
                exc_unknown = x is not None and x['outcome'] == 'MISSING_FACT'
            else:
                exc_ok, exc_unknown = True, False
            cancel_true = gv is True and exc_ok
            cancel_unknown = (gv is None and (exc_ok or exc_unknown)) or (gv is True and exc_unknown)
        for t in rt['targets']:
            o = outs.get(t)
            if o is None or o['outcome'] not in ('FORBID_MATCHED', 'REQUIREMENT_UNMET'): continue
            if cancel_true: o['outcome'] = 'CANCELLED'; o['cancelled_by'] = e['id']; applied_edges.append(e['id'])
            elif cancel_unknown: o['outcome'] = 'MISSING_FACT'; o['missing_fields'] = ['cancellation guard of ' + e['id']]
    vals = [o['outcome'] for o in outs.values() if o['outcome'] not in ('DISABLED', 'SKIPPED_BY_FLAG', 'GUARD_TRUE', 'GUARD_FALSE', 'GUARD_UNKNOWN')]
    applicable = [v for v in vals if v != 'NOT_APPLICABLE']
    rejected = [{'record_id': o['record_id'], 'reason': o['outcome'], 'citation': o.get('citation')} for o in outs.values() if o['outcome'] in ('FORBID_MATCHED', 'REQUIREMENT_UNMET')]
    # Priorities (criterion 5): P1 no applicable rule > P2 forbidden > P3 unknown > P4 qualified > P5 allowed > P6 cancelled > P7 silent.
    has_forbid = any(v in ('FORBID_MATCHED', 'REQUIREMENT_UNMET') for v in applicable)
    has_missing = 'MISSING_FACT' in applicable
    has_qualified = 'QUALIFIED_MATCHED' in applicable
    has_positive = any(v in ('ALLOW_MATCHED', 'REQUIREMENT_MET') for v in applicable)
    has_cancelled = 'CANCELLED' in applicable
    if not applicable: st, rs = 'NOT_STATED', 'NO_APPLICABLE_RULE'
    elif has_forbid: st, rs = 'FORBIDDEN', ('FORBID_MATCHED' if any(v == 'FORBID_MATCHED' for v in applicable) else 'REQUIREMENT_UNMET')
    elif has_missing: st, rs = 'UNKNOWN', 'MISSING_FACT'
    elif has_qualified: st, rs = 'QUALIFIED', 'QUALIFIED_MATCHED'
    elif has_positive: st, rs = 'ALLOWED', 'ALLOW_OR_REQUIREMENT_SATISFIED'
    elif has_cancelled: st, rs = 'CANCELLED', 'PROHIBITION_CANCELLED_IN_SOURCE'
    else: st, rs = 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT'
    return {'status': st, 'reason': rs, 'rule_outcomes': list(outs.values()), 'rejected': rejected, 'applied_edges': sorted(set(applied_edges))}

def evaluate_profile(pid, facts, cfg):
    prof = PROFILES[pid]
    is_modern_profile = any(REC[r]['raw'].get('text_type') in MODERN_TEXT_TYPES for r in prof['record_ids'])
    base = {'profile_id': pid, 'certificate': prof['certificate']}
    if is_modern_profile and not cfg['optional_flags']['include_modern_and_documentary_profiles']:
        return result('NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG', **base)
    if prof['certificate'] in ('NO_GATING_CONDITION', 'NO_RESOLVING_EVIDENCE'):
        return result('NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION', **base)
    if prof['certificate'] == 'NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED':  # J decision 4 / PASS7B: unresolved pair support never decides
        return result('NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED', **base)
    dims, sel_disabled = variant_dimensions(prof, cfg)
    n = 1
    for d in dims: n *= len(d[3])
    if n > MAX_VARIANT_COMBINATIONS: return result('INVALID_INPUT', 'VARIANT_COMBINATION_LIMIT', valid=False, **base)
    combos = []
    for choice in itertools.product(*[d[3] for d in dims]):
        disabled, alts, label, edge_opt = set(sel_disabled), {}, {}, None
        for d, opt in zip(dims, choice):
            gid, kind, rel, _ = d; label[gid] = opt
            if kind == 'ALT': alts[next(iter(rel[opt]))] = opt
            elif kind == 'COND': pass
            else: disabled |= set().union(*rel.values()) - rel[opt]
        for d, opt in zip(dims, choice):  # conditional-scope readings resolved after every other label is fixed
            if d[1] == 'COND':
                dep = label.get(d[2]['depends_on_group'])
                if dep is None or dep not in d[2]['applies_when'][opt]: disabled.add(d[2]['record'])
        combos.append((label, evaluate_combination(prof, facts, cfg, disabled, alts, edge_opt)))
    statuses = sorted({c[1]['status'] for c in combos})
    first = combos[0][1]
    detail = dict(base, variant_outcomes=[{'selection': l, 'status': c['status'], 'reason': c['reason'], 'rejected': c['rejected'], 'applied_edges': c['applied_edges']} for l, c in combos] if len(combos) > 1 else [],
                  rule_outcomes=first['rule_outcomes'] if len(combos) == 1 else None,
                  unevaluated_gating_record_ids=[r for r in prof['gating_record_ids'] if REC[r]['execution_state'] != 'EXECUTABLE'], disabled_by_selection=sorted(sel_disabled))
    certified = prof['certificate'] == 'COMPLETE'
    all_forbidden = statuses == ['FORBIDDEN']
    if not certified:
        if all_forbidden: return result('FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE', rejected=first['rejected'], **detail)
        return result('UNKNOWN', 'PROFILE_NOT_CERTIFIED', value=statuses, **detail)
    if len(statuses) > 1: return result('VARIANT', 'VARIANT_OUTCOMES_DIFFER', value=statuses, **detail)
    reasons = sorted({c[1]['reason'] for c in combos})
    return result(first['status'], reasons[0] if len(reasons) == 1 else first['reason'], rejected=first['rejected'], **detail)

def evaluate_activity(activity, facts, cfg=None):
    cfg = CONFIG if cfg is None else cfg
    if activity not in ACTIVITIES: return result('INVALID_INPUT', 'UNKNOWN_ACTIVITY', valid=False)
    ce = validate_config(cfg)
    if ce: return result('INVALID_INPUT', 'INVALID_CONFIG', valid=False, errors=ce)
    fe = validate_facts(facts)
    if fe: return result('INVALID_INPUT', 'INVALID_FACTS', valid=False, errors=fe)
    pids = select_profiles(activity, cfg)
    prs = [evaluate_profile(p, facts, cfg) for p in pids]
    voters = [r for r in prs if (r['certificate'] == 'COMPLETE' and r['reason'] not in ('PROFILE_EXCLUDED_BY_FLAG',)) or r['reason'] == 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE']
    has_gating_text = any(PROFILES[p]['gating_record_ids'] for p in pids)
    S = sorted({r['status'] for r in voters} - {'NOT_STATED'})
    rejected = [dict(x, profile_id=r['profile_id']) for r in voters for x in r['rejected_candidates']]
    common = {'profiles': prs, 'voting_profile_ids': [r['profile_id'] for r in voters], 'activity_id': activity}
    if not has_gating_text: return result('NOT_STATED', 'ACTIVITY_NO_GATING_TEXT', **common)
    if not voters: return result('UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE', **common)
    if not S: return result('NOT_STATED', 'ACTIVITY_VOTING_PROFILES_SILENT', **common)
    if 'UNKNOWN' in S: return result('UNKNOWN', 'ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE', value=S, rejected=rejected, **common)
    if len(S) > 1: return result('VARIANT', 'ACTIVITY_PROFILES_DISAGREE', value=S, rejected=rejected, **common)
    return result(S[0], 'ACTIVITY_VOTING_PROFILES_AGREE', value=S, rejected=rejected, **common)

# ------------------------------------------------------------------ candidate comparison (criterion 7)
RANK = {'ALLOWED': 0, 'QUALIFIED': 1, 'CANCELLED': 2, 'NOT_STATED': 3, 'VARIANT': 4, 'UNKNOWN': 5, 'FORBIDDEN': 6, 'INVALID_INPUT': 7}
ELIGIBLE = {'ALLOWED', 'QUALIFIED', 'CANCELLED'}
def compare_candidates(activity, candidates, cfg=None):
    if not isinstance(candidates, list) or not candidates: return result('NONE', 'NO_CANDIDATES')
    ev_ = [(i, evaluate_activity(activity, c, cfg)) for i, c in enumerate(candidates)]
    rejected = [{'candidate_index': i, 'status': r['status'], 'reason': r['reason']} for i, r in ev_ if r['status'] not in ELIGIBLE]
    ok = sorted([(RANK[r['status']], i) for i, r in ev_ if r['status'] in ELIGIBLE])
    if not ok: return result('NONE', 'NO_ELIGIBLE_CANDIDATE', rejected=rejected)
    best = ok[0]; ties = [i for rk, i in ok if rk == best[0]]
    return result('SELECTED', 'BEST_ELIGIBLE_CANDIDATE', value=best[1], rejected=rejected, tied_candidate_indices=ties, candidate_status=ev_[best[1]][1]['status'])

# ------------------------------------------------------------------ factor / record / subtype queries
def factor_status(activity, factor):
    if activity not in ACTIVITIES: return result('INVALID_INPUT', 'UNKNOWN_ACTIVITY', valid=False)
    row = COVERAGE['activities'][activity].get(factor)
    if row is None: return result('UNKNOWN', 'UNREGISTERED_FACTOR')
    st = row['status']
    reason = {'STATED': 'FACTOR_STATED_IN_SOURCE', 'NOT_STATED_IN_TEXTS': 'FACTOR_SILENT_IN_TEXTS', 'modern_factor_out_of_scope': 'MODERN_FACTOR_NOT_TEXT_TIED', 'TEXT_TIED_RETAINED': 'MODERN_FACTOR_TEXT_TIED_RETAIN'}[st]
    return result(st, reason, value=row.get('record_ids'))

def record_status(rid):
    r = REC.get(rid)
    if r is None: return result('INVALID_INPUT', 'UNKNOWN_RECORD', valid=False)
    if r['ledger'] == 'PROVENANCE_ARCHITECT_EXCLUDED' or r['ledger'] == 'PROVENANCE_SOURCE_BUNDLE_AND_ARCHITECT_EXCLUDED': return result('NOT_ACTIVE', 'EXCLUDED_BY_RULE_ARCHITECT')
    if r['ledger'] == 'PROVENANCE_SOURCE_BUNDLE': return result('NOT_ACTIVE', 'SOURCE_BUNDLE_PROVENANCE')
    return result('RECORD_STATUS', r['role'] + ('/' + r['execution_state'] if r['execution_state'] else '') + ('/' + r['blocker_code'] if r.get('blocker_code') else ''), value=r['profile_id'])

GRIHA_SUBTYPES = {'apurva': ('griha_pravesh_new', None), 'sapurva': ('griha_pravesh_after_travel', None),
                  'dvandva': ('griha_pravesh_old', 'P7-C01'), 'jirna': ('griha_pravesh_old', 'P7-C01')}
def resolve_griha_subtype(term):
    if term not in GRIHA_SUBTYPES: return result('INVALID_INPUT', 'UNKNOWN_SUBTYPE', valid=False)
    act, g = GRIHA_SUBTYPES[term]
    return result('RESOLVED', 'SUBTYPE_ACTIVITY_FILE' if g is None else 'SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT', value=act, naming_variant_group=g)

# ================================================================== VALIDATION
CHECKS = []
def check(name, ok, detail=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'detail': detail}); return ok

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def structural_checks():
    import jsonschema
    for art, f in [('normalized_corpus', 'normalized_corpus.json'), ('profiles', 'profiles.json'), ('precedence', 'precedence.json'), ('variants', 'variants.json'), ('config', 'config.json'), ('input_fields', 'input_fields.json'), ('evaluation_spec', 'evaluation_spec.json'), ('definitions', 'definitions.json')]:
        v = jsonschema.Draft202012Validator({'$schema': SCHEMA['$schema'], '$defs': SCHEMA['$defs'], '$ref': '#/$defs/' + art})
        errs = list(v.iter_errors(load(f)))
        check('schema:' + art, not errs, [e.message[:200] for e in errs[:5]])
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    # drift against frozen manifest
    man = json.loads((FROZEN / 'FROZEN_MANIFEST.json').read_text())
    drift = [x['path'] for x in man['files'] if not (FROZEN / x['path']).exists() or sha(FROZEN / x['path']) != x['sha256']]
    check('frozen_inputs_unchanged_vs_FROZEN_MANIFEST', not drift, {'files': len(man['files']), 'drifted': drift[:20], 'manifest_sha256': sha(FROZEN / 'FROZEN_MANIFEST.json')})
    # floats nowhere in models/fields
    def no_float(o):
        if isinstance(o, float): return False
        if isinstance(o, dict): return all(no_float(v) for v in o.values())
        if isinstance(o, list): return all(no_float(v) for v in o)
        return True
    check('no_floats_in_models_edges_fields', no_float([r['model'] for r in REC.values()]) and no_float(EDGES) and no_float(FIELDS))
    unreg = sorted({f for r in REC.values() if r['model'] for f in fields_in(r['model']['predicate']) | fields_in(r['model']['applicability'])} - set(FIELDS))
    check('every_model_field_registered', not unreg, unreg)
    ops = set()
    def walk(n):
        if n: ops.add(n['op']); [walk(a) for a in n.get('args', [])]; walk(n.get('arg'))
    for r in REC.values():
        if r['model']: walk(r['model']['predicate']); walk(r['model']['applicability'])
    check('ast_ops_whitelisted', ops <= {'MEMBER', 'CONTAINS', 'GE', 'GT', 'EQ_FIELDS', 'ALL', 'ANY', 'NOT', 'NOT_STATED'}, sorted(ops))

def count_checks():
    raw = json.loads((FROZEN / 'rules.json').read_text())
    recs = [r for a in raw.values() for r in a['rules']]
    excl = [r['id'] for r in recs if r.get('rule_architect_exclusion') is True]
    bundles = [r['id'] for r in recs if r['record_type'] == 'source_bundle']
    retain = [r['id'] for r in recs if r.get('modern_factor_audit') == 'text_tied_to_activity_retain']
    hora_filed = [r['id'] for r in recs if r['factor'] == 'hora']
    dni = sorted(r['id'] for r in recs if r.get('do_not_implement'))
    active = [r for r in recs if r['record_type'] != 'source_bundle' and r.get('rule_architect_exclusion') is not True]
    C = CORPUS['counts']
    check('count_total_records', len(recs) == C['total_records'] == len(REC), len(recs))
    check('count_activities', len(raw) == 59 == len(ACTIVITIES), len(raw))
    check('count_exclusions', len(excl) == C['rule_architect_exclusion_true'], excl)
    check('count_bundles', len(bundles) == C['source_bundles'], len(bundles))
    check('count_active', len(active) == C['active_records'] == sum(r['active'] for r in REC.values()), len(active))
    check('excluded_records_kept_as_provenance', all(REC[i]['ledger'].endswith('ARCHITECT_EXCLUDED') and not REC[i]['active'] for i in excl), excl)
    check('count_text_tied_retain', len(retain) == C['text_tied_to_activity_retain'], retain)
    check('hora_filed_records', sorted(hora_filed) == sorted([i for i in REC if REC[i]['factor_as_filed'] == 'hora']), hora_filed)
    tod = sorted(i for i, r in REC.items() if r['hora_term_semantics'] == 'CLASSICAL_TIME_OF_DAY_NOT_PLANETARY_HORA')
    check('hora_time_of_day_reinterpreted_count_9', len(tod) == 9 and all(REC[i]['factor_normalized'] == 'time_of_day' for i in tod), tod)
    check('hora_d2_varga_VIVAH_076_129', all(REC[i]['hora_term_semantics'] == 'D2_VARGA_DIVISION_NOT_PLANETARY_HORA' for i in ('VIVAH-076', 'VIVAH-129')), {i: REC[i]['factor_as_filed'] for i in ('VIVAH-076', 'VIVAH-129')})
    check('hora_ambiguous_SAMAVARTANA_003', all(REC[i]['hora_term_semantics'] == 'AMBIGUOUS_NOT_IMPLEMENTED' for i in ('SAMAVARTANA-003', 'SAMAVARTANA-003-P3C01')) and REC['SAMAVARTANA-003-P3C01']['blocker_code'] == 'AMBIGUOUS_TERM')
    check('dni_flags_exact', dni == ['SAGAI_VAGDANA-041', 'SIMANTONNAYANA-092'] and all(REC[i]['execution_state'] == 'NON_EXECUTABLE' and REC[i]['blocker_code'] == 'DO_NOT_IMPLEMENT' for i in dni), dni)
    check('SIMANTONNAYANA_151_executable', REC['SIMANTONNAYANA-151']['execution_state'] == 'EXECUTABLE')
    # conflicts verbatim
    for f in ['conflicts_pass6.json', 'conflicts_pass7.json']:
        for c in json.loads((FROZEN / f).read_text())['conflicts']:
            g = GROUPS.get(c['id'])
            check('variant_verbatim:' + c['id'], g is not None and g['title_verbatim'] == c['title'] and g.get('note_verbatim') == c['note'] and [o['id'] for o in g['options'] if not o['id'].startswith('EDGE:')] == c['record_ids'])
    # modern factor gating
    bad = [i for i, r in REC.items() if r['active'] and r['modern_factor'] and not r['text_tied_retained'] and r['hora_term_semantics'] is None and r['role'] != 'MODERN_FACTOR_OUT_OF_SCOPE']
    check('modern_factor_without_retain_is_out_of_scope', not bad, bad)
    ex_mod = [i for i, r in REC.items() if r['modern_factor'] and r['execution_state'] == 'EXECUTABLE' and not r['text_tied_retained']]
    check('no_executable_modern_factor_without_retain', not ex_mod, ex_mod)
    # non-resolving support never gates
    nr = [i for i, r in REC.items() if r['support_class'].startswith('NON_RESOLVING') and r['role'] == 'GATING_CONDITION']
    check('non_resolving_support_never_gates', not nr, nr)
    # certificates recomputed
    bad = []
    for pid, p in PROFILES.items():
        g = p['gating_record_ids']; edge_bad = [e['id'] for e in EDGES if pid in e['target_profiles'] and e['source_relation'] == 'SAME_SOURCE' and not e['executable'] and not (e['runtime'] and e['runtime']['mode'] == 'CROSS_ACTIVITY_SCOPE_CONFIRMATION')]
        want_complete = bool(g) and all(REC[i]['execution_state'] == 'EXECUTABLE' for i in g) and not edge_bad
        if want_complete != (p['certificate'] == 'COMPLETE'): bad.append(pid)
    check('certificates_recomputed', not bad, bad)
    check('applied_edges_are_same_source_only', all(e['source_relation'] == 'SAME_SOURCE' for e in EDGES if e['executable']))
    # chhathi: no panchang condition on the neonatal rite
    PANCH = {'tithi', 'nakshatra', 'vara', 'yoga', 'karana', 'lagna', 'masa', 'paksha'}
    ch = [i for i in REC if REC[i]['activity_id'] == 'chhathi_shashthi_puja' and REC[i]['role'] == 'GATING_CONDITION']
    panch = [i for i in ch if REC[i]['factor_normalized'] in PANCH or (REC[i]['model'] and fields_in(REC[i]['model']['predicate']) & {'tithi.ordinal', 'paksha', 'nakshatra.name', 'vara', 'masa.name', 'lagna.sign', 'yoga.name', 'karana.name'})]
    rit = [i for i in REC if REC[i]['activity_id'] == 'chhathi_shashthi_puja' and REC[i]['role'] == 'NON_GATING:RITUAL_INSTRUCTION']
    check('chhathi_no_deciding_panchang_condition_003_narrative', panch == [] and REC['CHHATHI_SHASHTHI_PUJA-003']['role'] == 'NON_RESOLVING_EVIDENCE' and REC['CHHATHI_SHASHTHI_PUJA-003']['pair_support_effective'] == 'narrative_attestation_not_rule', {'panchang_records': panch, 'ritual_records_kept': len(rit)})
    return {'excluded': excl, 'retain': retain, 'hora_filed': hora_filed, 'dni': dni, 'chhathi_ritual_records': rit, 'chhathi_panchang_records': panch}

# ------------------------------------------------------------------ fixture synthesis
def other_value(field, values):
    spec = FIELDS[field]; t = spec['type']
    if t == 'boolean': return (not values[0]) if len(values) == 1 else None
    if t == 'integer':
        lo = spec.get('minimum', -SAFE_INT); hi = spec.get('maximum', SAFE_INT)
        for c in range(lo, min(hi, lo + 40) + 1):
            if c not in values: return c
        return None
    pool = spec.get('enum') or [str(values[0]) + '_other']
    for c in pool:
        if c not in values: return c
    return None

def synth(n, want):
    """Candidate fact dicts intended to make ev(n)==want (always re-verified by ev)."""
    op = n['op']
    if op == 'NOT_STATED': return []  # never synthesizable: the term has no stated definition
    if op == 'MEMBER':
        if want: return [{n['field']: n['values'][0]}]
        o = other_value(n['field'], n['values']); return [] if o is None else [{n['field']: o}]
    if op == 'CONTAINS': return [{n['field']: [n['value']] if want else []}]
    if op == 'GE':
        t = n['threshold']; lo = FIELDS[n['field']].get('minimum', -SAFE_INT)
        return [{n['field']: t}] if want else ([{n['field']: t - 1}] if t - 1 >= lo else [])
    if op == 'GT': return [{n['field']: n['threshold'] + 1}] if want else [{n['field']: n['threshold']}]
    if op == 'EQ_FIELDS': return [{n['left']: 6, n['right']: 6}] if want else [{n['left']: 6, n['right']: 7}]
    if op == 'NOT': return synth(n['arg'], not want)
    if (op == 'ALL') == want:
        acc = [{}]
        for a in n['args']:
            nxt = []
            for base in acc:
                for c in synth(a, want):
                    if all(base.get(k, v) == v for k, v in c.items()): nxt.append({**base, **c})
            acc = nxt[:4]
        return acc
    out = []
    for a in n['args']: out += synth(a, want)
    return out

def first_valid(pred, app, want_pred):
    apps = [{}] if app is None else synth(app, True)
    for a in apps:
        for p in synth(pred, want_pred):
            if any(k in a and a[k] != v for k, v in p.items()): continue
            f = {**a, **p}
            if (app is None or ev(app, f) is True) and ev(pred, f) is want_pred and not validate_facts(f): return f
    return None

EXPECT = {('FORBID', True): 'FORBID_MATCHED', ('FORBID', False): 'FORBID_NOT_TRIGGERED', ('REQUIRE', True): 'REQUIREMENT_MET', ('REQUIRE', False): 'REQUIREMENT_UNMET',
          ('ALLOW', True): 'ALLOW_MATCHED', ('ALLOW', False): 'ALLOW_NOT_MATCHED', ('RECOMMEND', True): 'ALLOW_MATCHED', ('RECOMMEND', False): 'ALLOW_NOT_MATCHED',
          ('QUALIFIED', True): 'QUALIFIED_MATCHED', ('QUALIFIED', False): 'QUALIFIED_NOT_MATCHED', ('CANCEL_GUARD', True): 'GUARD_TRUE', ('CANCEL_GUARD', False): 'GUARD_FALSE'}
FIXTURES = []
def fx(name, category, got, expect_status, expect_reason=None):
    st = got.get('status', got.get('outcome'))
    ok = st == expect_status and (expect_reason is None or got.get('reason') == expect_reason)
    FIXTURES.append({'name': name, 'category': category, 'ok': ok, 'expected': [expect_status, expect_reason], 'got': [st, got.get('reason')]})
    return got

def field_domain(field):
    spec = FIELDS[field]; t = spec['type']
    if 'enum' in spec: return list(spec['enum'])
    if t == 'boolean': return [True, False]
    if t == 'integer':
        lo = spec.get('minimum', 0); hi = spec.get('maximum', lo + 40); return list(range(lo, min(hi, lo + 40) + 1))
    if t == 'string': return list(spec.get('referenced_values', [])) + ['__value_not_referenced__']
    if t == 'string_set': return [[], *[[v] for v in spec.get('referenced_values', [])]]
    return None

def exhaustive_fail_search(pred, app, cap=200000):
    """Exhaustive search over registered field domains for facts with applicability TRUE and predicate FALSE.
    Returns ('FOUND', facts) | ('NONE_EXISTS', size) | ('DOMAIN_TOO_LARGE', size)."""
    fs = sorted(fields_in(pred) | fields_in(app)); doms = [field_domain(f) for f in fs]
    if any(d is None for d in doms): return ('DOMAIN_TOO_LARGE', None)
    size = 1
    for d in doms: size *= len(d)
    if size > cap: return ('DOMAIN_TOO_LARGE', size)
    for combo in itertools.product(*doms):
        f = dict(zip(fs, combo))
        if validate_facts(f): continue
        if (app is None or ev(app, f) is True) and ev(pred, f) is False: return ('FOUND', f)
    return ('NONE_EXISTS', size)

UNSYNTH = []
def generated_rule_fixtures():
    stats = collections.Counter()
    def bnodes(n):
        if not n: return []
        return ([n] if n['op'] in ('GE', 'GT') else []) + [x for a in n.get('args', []) for x in bnodes(a)] + bnodes(n.get('arg'))
    for rid, r in sorted(REC.items()):
        if r['execution_state'] != 'EXECUTABLE': continue
        m = r['model']; alts = m.get('alternatives') or {None: m['predicate']}
        for alt, pred in alts.items():
            for want in (True, False):
                f = first_valid(pred, m['applicability'], want)
                if f is None and not want:
                    res, info = exhaustive_fail_search(pred, m['applicability'])
                    UNSYNTH.append({'record_id': rid, 'alternative': alt, 'search': res, 'domain_size': info if res != 'FOUND' else None, 'predicate': pred})
                    if res == 'FOUND': f = info; stats['fail_synthesized_by_exhaustive_search'] += 1
                    else:
                        fx('rule:%s:%s:no_failing_fixture_exists' % (rid, alt), 'unsynthesizable_fail_documented', {'status': res}, 'NONE_EXISTS'); stats['unsynthesizable_fail_documented'] += 1; continue
                if f is None: stats['unsynthesizable_' + ('pass' if want else 'fail')] += 1; continue
                fx('rule:%s:%s:%s' % (rid, alt, want), 'generated_rule_' + ('pass' if want else 'fail'), evaluate_rule(rid, f, alt), EXPECT[(m['effect'], want)]); stats['generated'] += 1
            fapp = first_valid(pred, m['applicability'], True)
            if fapp is not None:
                pf = fields_in(pred) - fields_in(m['applicability'])
                miss = {k: v for k, v in fapp.items() if k not in pf}
                if pf and ev(pred, miss) is None:
                    fx('rule:%s:%s:missing' % (rid, alt), 'generated_rule_missing', evaluate_rule(rid, miss, alt), 'GUARD_UNKNOWN' if m['effect'] == 'CANCEL_GUARD' else 'MISSING_FACT'); stats['generated'] += 1
            if m['applicability'] is not None:
                na = first_valid(m['applicability'], None, False)
                if na is not None:
                    fx('rule:%s:%s:not_applicable' % (rid, alt), 'generated_rule_not_applicable', evaluate_rule(rid, na, alt), 'NOT_APPLICABLE'); stats['generated'] += 1
        for b in bnodes(m['predicate']):
            t = b['threshold']
            if b['op'] == 'GE':
                fx('endpoint:%s:GE_at_threshold_closed' % rid, 'endpoint_barely_pass', {'status': ev(b, {b['field']: t})}, True)
                fx('endpoint:%s:GE_below' % rid, 'endpoint_barely_fail', {'status': ev(b, {b['field']: t - 1})}, False)
            else:
                fx('endpoint:%s:GT_at_threshold_open' % rid, 'endpoint_barely_fail', {'status': ev(b, {b['field']: t})}, False)
                fx('endpoint:%s:GT_rational_just_above' % rid, 'endpoint_barely_pass', {'status': ev(b, {b['field']: {'numerator': str(t * 1000 + 1), 'denominator': '1000'}})}, True)
                fx('endpoint:%s:GT_rational_just_below' % rid, 'endpoint_barely_fail', {'status': ev(b, {b['field']: {'numerator': str(t * 1000 - 1), 'denominator': '1000'}})}, False)
            stats['endpoint_nodes'] += 1
    return dict(stats)

def cfg_with(**kw):
    c = json.loads(json.dumps(CONFIG))
    for k, v in kw.items():
        if k == 'flags': c['optional_flags'].update(v)
        elif k == 'select': c['tradition_selection'].update(v)
        elif k == 'profile': c['profile_selection'].update(v)
        else: c[k] = v
    return c

def P(act, work, ed='single', layer='root'): return '%s::%s::%s::%s' % (act, work, ed, layer)
def outcome_of(res, rid):
    return next((o['outcome'] for o in (res.get('rule_outcomes') or []) if o['record_id'] == rid), None)

def hand_fixtures():
    E = evaluate_profile; A = evaluate_activity
    MODON = {'include_modern_and_documentary_profiles': True}; CFG_MOD = cfg_with(flags=MODON)
    # ---------- CHHATHI ----------
    bv = P('chhathi_shashthi_puja', 'Brahmavaivartapurana')
    fx('chhathi BV records tagged narrative by PASS7B -> profile has no gating', 'pass7b', E(bv, {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6}, CONFIG), 'NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION')
    fx('CHHATHI-003 tagged narrative_attestation_not_rule (PASS7B answers.3), non-deciding', 'pass7b', {'status': (REC['CHHATHI_SHASHTHI_PUJA-003']['pair_support_effective'], REC['CHHATHI_SHASHTHI_PUJA-003']['role'])}, ('narrative_attestation_not_rule', 'NON_RESOLVING_EVIDENCE'))
    fx('chhathi day0 invalid', 'zero', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 0}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi day -1 invalid', 'negative', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': -1}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi day 6.0 float invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6.0}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi day True invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': True}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi day beyond safe int invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': SAFE_INT + 1}), 'INVALID_INPUT', 'INVALID_FACTS')
    sg = P('chhathi_shashthi_puja', 'Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)')
    f5 = {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 5, 'time.named_segments': ['purvaratra']}
    fx('chhathi SG day5 alternatives unresolved -> VARIANT', 'variant', E(sg, f5, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('chhathi SG day5 select FIVE_AND_SIX', 'variant_selection', E(sg, f5, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX'})), 'ALLOWED')
    fx('chhathi SG day5 select SIX_ONLY', 'variant_selection', E(sg, f5, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('chhathi cross-source P5-C09 select CHHATHI-001 disables SG-021 (caller choice)', 'variant_selection', {'status': 'CHHATHI_SHASHTHI_PUJA-021' in E(sg, f5, cfg_with(select={'P5-C09': 'CHHATHI_SHASHTHI_PUJA-001'}))['disabled_by_selection']}, True)
    fx('chhathi activity day6 sources disagree on time window -> activity VARIANT', 'variant', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6, 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['pradosha']}), 'VARIANT', 'ACTIVITY_PROFILES_DISAGREE')
    s6 = {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6, 'time.named_segments': []}
    J7 = 'P4C-ALT-CHHATHI-022-SCOPE'
    fx('chhathi SG day6 empty segment set: purvaratra scope NOT_STATED (J-7 rejected) -> VARIANT', 'empty_set', E(sg, s6, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('J-7 revert: FIVE_AND_SIX selected, no scope reading -> VARIANT (no default reading)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX'})), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('J-7 reading (i) governs only SIX_ONLY + FIVE_AND_SIX -> ALLOWED (022 not applied)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX', J7: 'GOVERNS_SIX_ONLY_OPTION'})), 'ALLOWED')
    fx('J-7 reading (ii) governs both + FIVE_AND_SIX -> FORBIDDEN (022 unmet)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX', J7: 'GOVERNS_BOTH_OPTIONS'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 reading (i) + SIX_ONLY, no purvaratra -> FORBIDDEN', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY', J7: 'GOVERNS_SIX_ONLY_OPTION'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 reading (i) + SIX_ONLY + purvaratra -> ALLOWED', 'pass4c_j7', E(sg, dict(s6, **{'time.named_segments': ['purvaratra']}), cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY', J7: 'GOVERNS_SIX_ONLY_OPTION'})), 'ALLOWED')
    fx('J-7 SIX_ONLY under both readings, no purvaratra -> FORBIDDEN', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 segments missing: reading (i)+FIVE_AND_SIX ALLOWED vs others UNKNOWN -> VARIANT', 'missing', E(sg, {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6}, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('J-7 scope group default ALL_UNRESOLVED (no default reading)', 'pass4c_j7', {'status': (GROUPS[J7]['default'], CONFIG['tradition_selection'][J7])}, ('ALL_UNRESOLVED', 'ALL_UNRESOLVED'))
    fx('J-7 scope group malformed selection -> INVALID_CONFIG', 'malformed', A('chhathi_shashthi_puja', s6, cfg_with(select={J7: 'GOVERNS_NOTHING'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    sk = P('chhathi_shashthi_puja', 'Samskara Kaustubha (Anantadeva)')
    fx('chhathi SK day5 first watch (GE closed endpoint)', 'endpoint', E(sk, {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 5, 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'ALLOWED')
    fx('chhathi SK day missing -> UNKNOWN', 'missing', E(sk, {'scope.stage': 'neonatal_shashthi', 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'UNKNOWN', 'MISSING_FACT')
    fx('chhathi SK day4 barely fail', 'endpoint', E(sk, {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 4, 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    bks = P('chhathi_shashthi_puja', 'Baudhayaniya Brahmakarmasamuccaya')
    fb = {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6, 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['first_yama_of_night']}
    fx('BKS window group dropped (PASS7B answers.2b)', 'pass7b', {'status': 'P7A-ALT-CHHATHI-BKS-WINDOW' in GROUPS}, False)
    fx('CHHATHI-006/-010 retained, unranked, no shared group', 'pass7b', {'status': ('P7A-ALT-CHHATHI-BKS-WINDOW' in REC['CHHATHI_SHASHTHI_PUJA-006']['variant_group_ids'] + REC['CHHATHI_SHASHTHI_PUJA-010']['variant_group_ids'], REC['CHHATHI_SHASHTHI_PUJA-006']['active'], REC['CHHATHI_SHASHTHI_PUJA-010']['active'])}, (False, True, True))
    fx('CHHATHI-006/-010 tagged direct_activity by PASS7C -> both deciding', 'pass7c', {'status': (REC['CHHATHI_SHASHTHI_PUJA-006']['role'], REC['CHHATHI_SHASHTHI_PUJA-010']['role'], REC['CHHATHI_SHASHTHI_PUJA-006']['pair_support_origin'])}, ('GATING_CONDITION', 'GATING_CONDITION', 'PAIR_SUPPORT_TAG_FILE'))
    # PASS7C delta: before PASS7C first-yama-only was ALLOWED (CHHATHI-010 not deciding). Both REQUIREs now apply conjunctively (J-15).
    fx('chhathi BKS first yama only -> FORBIDDEN (CHHATHI-010 pradosha REQUIRE unmet after PASS7C)', 'pass7c', E(bks, fb, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('chhathi BKS first yama AND pradosha declared -> ALLOWED', 'pass7c', E(bks, dict(fb, **{'time.named_segments': ['first_yama_of_night', 'pradosha']}), CONFIG), 'ALLOWED')
    fx('chhathi BKS pradosha only -> FORBIDDEN (first yama REQUIRE unmet)', 'pass7c', E(bks, dict(fb, **{'time.named_segments': ['pradosha']}), CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('chhathi factor nakshatra NOT_STATED_IN_TEXTS', 'not_stated', factor_status('chhathi_shashthi_puja', 'nakshatra'), 'NOT_STATED_IN_TEXTS', 'FACTOR_SILENT_IN_TEXTS')
    fx('chhathi factor choghadiya out of scope', 'out_of_scope', factor_status('chhathi_shashthi_puja', 'choghadiya'), 'modern_factor_out_of_scope', 'MODERN_FACTOR_NOT_TEXT_TIED')
    # ---------- SAGAI ----------
    ns = P('sagai_vagdana', 'Nirnayasindhu')
    fx('sagai NS Chaitra forbidden', 'priority:sagai', E(ns, {'scope.stage': 'kanya_samvarana', 'masa.name': 'Chaitra'}, CONFIG), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('sagai NS Vaishakha silent', 'priority:sagai', E(ns, {'scope.stage': 'kanya_samvarana', 'masa.name': 'Vaishakha'}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('sagai bad month enum', 'malformed', A('sagai_vagdana', {'scope.stage': 'kanya_samvarana', 'masa.name': 'Chaitra '}), 'INVALID_INPUT', 'INVALID_FACTS')
    kg = P('sagai_vagdana', 'Kathaka Grhyasutra (Laugaksi)')
    fx('sagai Kathaka Swati met', 'priority:sagai', E(kg, {'scope.stage': 'varana_wooing', 'nakshatra.name': 'Swati'}, CONFIG), 'ALLOWED')
    fx('sagai Kathaka UttaraPhalguni not in literal Purvas', 'priority:sagai', E(kg, {'scope.stage': 'varana_wooing', 'nakshatra.name': 'UttaraPhalguni'}, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    mm = P('sagai_vagdana', 'Muhurta Martanda (Narayana)', layer='commentary')
    sd = {'scope.stage': 'marriage_after_vagdana', 'circumstance.death_in_either_family_after_vagdana': True}
    fx('sagai MM death after vagdana, P7-C09 in-source unresolved -> VARIANT', 'variant', E(mm, sd, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('sagai MM death after vagdana, select SAGAI-047 (Bhrigu)', 'variant_selection', E(mm, sd, cfg_with(select={'P7-C09': 'SAGAI_VAGDANA-047'})), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('sagai MM death after vagdana, joint EDGE option (edge targets vivah only)', 'precedence_within_source', E(mm, sd, cfg_with(select={'P7-C09': 'EDGE:P7-EDGE-001'})), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('sagai MM re-vagdana with shanti+cow, select SAGAI-048', 'variant_selection', E(mm, {'scope.stage': 're_vagdana_after_death', 'circumstance.shanti_performed': True, 'circumstance.cow_gift_performed': True}, cfg_with(select={'P7-C09': 'SAGAI_VAGDANA-048'})), 'ALLOWED', 'ALLOW_OR_REQUIREMENT_SATISFIED')
    fx('sagai DNI SAGAI_VAGDANA-041 status', 'dni', record_status('SAGAI_VAGDANA-041'), 'RECORD_STATUS', 'GATING_CONDITION/NON_EXECUTABLE/DO_NOT_IMPLEMENT')
    r41 = E(REC['SAGAI_VAGDANA-041']['profile_id'], {'scope.stage': 'varana_wooing'}, CONFIG)
    fx('sagai DNI never evaluated', 'dni', {'status': 'SAGAI_VAGDANA-041' in r41.get('unevaluated_gating_record_ids', []) and outcome_of(r41, 'SAGAI_VAGDANA-041') is None}, True)
    fx('sagai activity empty facts -> UNKNOWN (unknown is not allow)', 'missing', A('sagai_vagdana', {}), 'UNKNOWN')
    # ---------- SIMANTA ----------
    vs = P('simantonnayana', 'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)')
    fs = {'scope.stage': 'simanta', 'pregnancy.is_first': True, 'ritual.pumsavana_previously_performed': True, 'pregnancy.month_ordinal': 6, 'nakshatra.is_natal': False}
    fx('simanta VS after PASS7C tags (was NOT_STATED pair-support unresolved) -> ALLOWED', 'pass7c', E(vs, fs, CONFIG), 'ALLOWED', 'ALLOW_OR_REQUIREMENT_SATISFIED')
    fx('jatakarma Dharmasindhu: all gating still PASS7C-unresolved -> NOT_STATED', 'pass7c', E(P('jatakarma', 'Dharmasindhu'), {}, CONFIG), 'NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED')
    fx('simanta month 0 invalid', 'zero', A('simantonnayana', dict(fs, **{'pregnancy.month_ordinal': 0})), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('simanta month 11 invalid', 'endpoint', A('simantonnayana', dict(fs, **{'pregnancy.month_ordinal': 11})), 'INVALID_INPUT', 'INVALID_FACTS')
    jn = P('simantonnayana', 'Jyotirnibandha')
    fx('simanta JN Tuesday forbidden', 'priority:simanta', E(jn, {'scope.stage': 'simanta', 'pregnancy.month_ordinal': 4, 'vara': 'Tuesday', 'paksha': 'Shukla'}, CONFIG), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('simanta JN Thursday shukla m8', 'priority:simanta', E(jn, {'scope.stage': 'simanta', 'pregnancy.month_ordinal': 8, 'vara': 'Thursday', 'paksha': 'Shukla'}, CONFIG), 'ALLOWED')
    fx('simanta DNI SIMANTONNAYANA-092 status', 'dni', record_status('SIMANTONNAYANA-092'), 'RECORD_STATUS', 'GATING_CONDITION/NON_EXECUTABLE/DO_NOT_IMPLEMENT')
    fx('simanta SIMANTONNAYANA-151 used: month 7 unmet', 'dni', evaluate_rule('SIMANTONNAYANA-151', {'scope.stage': 'simanta', 'pregnancy.month_ordinal': 7}), 'REQUIREMENT_UNMET')
    fx('simanta SIMANTONNAYANA-151 used: month 8 met', 'dni', evaluate_rule('SIMANTONNAYANA-151', {'scope.stage': 'simanta', 'pregnancy.month_ordinal': 8}), 'REQUIREMENT_MET')
    gb = P('simantonnayana', 'Gobhila Grhyasutra')
    fx('simanta Gobhila later pregnancy, no pratah', 'priority:simanta', E(gb, {'scope.stage': 'simanta', 'pregnancy.is_first': False, 'pregnancy.month_ordinal': 4, 'time.named_segments': []}, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    # ---------- GRIHA PRAVESH ----------
    rgp = P('griha_pravesh_new', 'Muhurtha (B.V.Raman)')
    fx('gp new Raman after PASS7C tags (switch on): uncertified profile -> UNKNOWN', 'pass7c', E(rgp, {'scope.stage': 'new_house_entry', 'lagna.category': 'movable', 'navamsha.sign': 'Taurus'}, CFG_MOD), 'UNKNOWN', 'PROFILE_NOT_CERTIFIED')
    fx('P4-EDGE-007 guard and target deciding again after PASS7C', 'pass7c', {'status': (REC['GRIHA_PRAVESH_NEW-007-C03-P4C01']['role'], REC['GRIHA_PRAVESH_NEW-007-C03-P4C02']['role'])}, ('GATING_CONDITION',) * 2)
    fx('gp new pregnancy 13/2 months > 6 (exact rational) rule', 'endpoint', evaluate_rule('GRIHA_PRAVESH_NEW-009', {'scope.stage': 'new_house_entry', 'wife.pregnancy_months_elapsed': {'numerator': '13', 'denominator': '2'}}), 'FORBID_MATCHED')
    fx('gp pregnancy denominator 0 invalid', 'malformed', A('griha_pravesh_new', {'wife.pregnancy_months_elapsed': {'numerator': '13', 'denominator': '0'}}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('gp pregnancy float invalid', 'malformed', A('griha_pravesh_new', {'wife.pregnancy_months_elapsed': 6.5}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('gp pregnancy negative invalid', 'negative', A('griha_pravesh_new', {'wife.pregnancy_months_elapsed': -1}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('gp pregnancy zero valid, not forbidden', 'zero', evaluate_rule('GRIHA_PRAVESH_NEW-009', {'scope.stage': 'new_house_entry', 'wife.pregnancy_months_elapsed': 0}), 'FORBID_NOT_TRIGGERED')
    dk = P('griha_pravesh_new', 'Drik')
    fx('gp new Drik: PASS7B tags make profile non-resolving', 'pass7b', E(dk, {'scope.stage': 'new_house_entry', 'masa.is_adhika': True}, CFG_MOD), 'NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION')
    if False: fx('gp new Drik adhika masa forbidden', 'priority:griha', E(dk, {'scope.stage': 'new_house_entry', 'masa.is_adhika': True, 'planet.jupiter_or_venus_combust': False}, CFG_MOD), 'FORBIDDEN', 'FORBID_MATCHED')
    if False: fx('gp new Drik clear -> silent', 'priority:griha', E(dk, {'scope.stage': 'new_house_entry', 'masa.is_adhika': False, 'planet.jupiter_or_venus_combust': False}, CFG_MOD), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('gp new Drik excluded by modern flag (default FALSE, J decision 5)', 'flag', E(dk, {'scope.stage': 'new_house_entry'}, CONFIG), 'NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG')
    sk2 = P('griha_pravesh_new', 'Sankhayana Grhyasutra')
    fx('gp new Sankhayana vamadevya midday', 'priority:griha', E(sk2, {'scope.stage': 'vamadevya_oblations', 'time.named_segments': ['midday']}, CONFIG), 'ALLOWED')
    fx('gp new Sankhayana vamadevya forenoon', 'priority:griha', E(sk2, {'scope.stage': 'vamadevya_oblations', 'time.named_segments': ['forenoon']}, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    sp = P('griha_pravesh_after_travel', 'Muhurta Ganapati', '1910_claimed_typed')
    fx('gp sapurva MG1910 Revati allowed', 'priority:griha', E(sp, {'scope.stage': 'sapurva_return_entry', 'nakshatra.name': 'Revati'}, CONFIG), 'ALLOWED')
    fx('gp sapurva MG1910 Bharani silent', 'priority:griha', E(sp, {'scope.stage': 'sapurva_return_entry', 'nakshatra.name': 'Bharani'}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('gp old has no certified profile', 'terminal', A('griha_pravesh_old', {'scope.stage': 'old_house_entry'}), 'UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE')
    for t in ('apurva', 'sapurva', 'dvandva', 'jirna'):
        fx('gp subtype ' + t, 'subtype', resolve_griha_subtype(t), 'RESOLVED')
    fx('gp subtype unknown', 'malformed', resolve_griha_subtype('navina'), 'INVALID_INPUT', 'UNKNOWN_SUBTYPE')
    fx('gp NEW-030 subtype unbound', 'subtype', record_status('GRIHA_PRAVESH_NEW-030'), 'RECORD_STATUS', 'SUBTYPE_UNBOUND_EVIDENCE')
    # ---------- VIVAH ----------
    bh = P('vivah', 'Bharadvaja Grhyasutra')
    fd = {'scope.stage': 'marriage', 'ayana': 'Dakshinayana'}
    fx('vivah Bharadvaja dakshinayana -> VARIANT (P5-EDGE-010, no winner)', 'variant', E(bh, fd, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('vivah Bharadvaja select VIVAH-108', 'variant_selection', E(bh, fd, cfg_with(select={'P7A-ALT-P5-EDGE-010': 'VIVAH-108'})), 'ALLOWED')
    fx('vivah Bharadvaja select VIVAH-107', 'variant_selection', E(bh, fd, cfg_with(select={'P7A-ALT-P5-EDGE-010': 'VIVAH-107'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    mv = P('vivah', 'Muhurta Martanda (Narayana)', layer='commentary')
    death = {'scope.stage': 'marriage', 'circumstance.death_in_either_family_after_vagdana': True, 'circumstance.shanti_performed': True, 'circumstance.cow_gift_performed': True,
             'circumstance.vagdana_redone': True, 'girl.is_praudha': True, 'circumstance.famine_realm_collapse_or_parental_danger': False}
    edge = next(e for e in EDGES if e['id'] == 'P7-EDGE-001'); g = edge['runtime']['guard']
    sel_edge = cfg_with(select={'P7-C09': 'EDGE:P7-EDGE-001'})
    fx('P7-EDGE-001 guard = VIVAH-187 conjuncts + praudha (J-8 relayed by J), no parent_died conjunct', 'pass4c_j8', {'status': sorted(fields_in(g))}, sorted(['circumstance.death_in_either_family_after_vagdana', 'circumstance.shanti_performed', 'circumstance.cow_gift_performed', 'circumstance.vagdana_redone', 'girl.is_praudha']))
    fx('J-8 praudha TRUE (all stated conjuncts TRUE) -> guard UNKNOWN (masam antarat NOT_STATED)', 'pass4c_j8', {'status': ev(g, death)}, None)
    fx('J-8 praudha FALSE -> guard FALSE', 'pass4c_j8', {'status': ev(g, dict(death, **{'girl.is_praudha': False}))}, False)
    fx('J-8 praudha missing -> guard UNKNOWN', 'missing', {'status': ev(g, {x: v for x, v in death.items() if x != 'girl.is_praudha'})}, None)
    fx('J-8 praudha FALSE with shanti FALSE -> guard FALSE', 'pass4c_j8', {'status': ev(g, dict(death, **{'girl.is_praudha': False, 'circumstance.shanti_performed': False}))}, False)
    fx('J-8 VIVAH-187 own predicate unchanged (no praudha conjunct)', 'pass4c_j8', {'status': 'girl.is_praudha' in fields_in(REC['VIVAH-187']['model']['predicate'])}, False)
    fx('P7-EDGE-001 guard all stated conjuncts TRUE -> UNKNOWN (masam antarat NOT_STATED)', 'pass7b', {'status': ev(g, death)}, None)
    fx('P7-EDGE-001 not certifiable (NOT_STATED conjunct)', 'pass7b', {'status': (edge['executable'], edge['runtime']['runtime_applied'])}, (False, True))
    for k in ['circumstance.death_in_either_family_after_vagdana', 'circumstance.shanti_performed', 'circumstance.cow_gift_performed', 'circumstance.vagdana_redone']:
        fx('P7-EDGE-001 conjunct %s FALSE -> guard FALSE' % k, 'pass7b', {'status': ev(g, dict(death, **{k: False}))}, False)
        fx('P7-EDGE-001 conjunct %s missing -> guard UNKNOWN' % k, 'missing', {'status': ev(g, {x: v for x, v in death.items() if x != k})}, None)
        fx('P7-EDGE-001 conjunct %s TRUE (others TRUE) -> guard UNKNOWN' % k, 'pass7b', {'status': ev(g, dict(death, **{k: True}))}, None)
    rr7 = E(mv, death, sel_edge)
    fx('vivah MM EDGE option all conjuncts -> VIVAH-186 MISSING_FACT (cancellation unknown)', 'precedence_within_source', {'status': outcome_of(rr7, 'VIVAH-186')}, 'MISSING_FACT')
    fx('vivah MM EDGE option, shanti not done -> VIVAH-186 stands', 'precedence_within_source', {'status': outcome_of(E(mv, dict(death, **{'circumstance.shanti_performed': False}), sel_edge), 'VIVAH-186')}, 'FORBID_MATCHED')
    fx('vivah MM EDGE option, praudha FALSE -> restriction cannot apply, VIVAH-186 stands (J-8)', 'pass4c_j8', {'status': outcome_of(E(mv, dict(death, **{'girl.is_praudha': False}), sel_edge), 'VIVAH-186')}, 'FORBID_MATCHED')
    fx('vivah MM EDGE option, praudha missing -> VIVAH-186 MISSING_FACT (J-8)', 'pass4c_j8', {'status': outcome_of(E(mv, {x: v for x, v in death.items() if x != 'girl.is_praudha'}, sel_edge), 'VIVAH-186')}, 'MISSING_FACT')
    fx('vivah MM uncertified profile, EDGE option not all-FORBIDDEN -> UNKNOWN', 'terminal', rr7, 'UNKNOWN', 'PROFILE_NOT_CERTIFIED')
    fx('vivah MM select VIVAH-186 -> FORBIDDEN in uncertified profile', 'variant_selection', E(mv, death, cfg_with(select={'P7-C09': 'VIVAH-186'})), 'FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE')
    fx('VIVAH-187 PARTIAL (MONTH_INTERVAL_NOT_STATED)', 'pass7b', {'status': (REC['VIVAH-187']['execution_state'], REC['VIVAH-187']['blocker_code'])}, ('PARTIAL', 'MONTH_INTERVAL_NOT_STATED'))
    fx('vivah MG1885 Pushya forbidden', 'priority:vivah', E(P('vivah', 'Muhurta Ganapati', '1885_naval_kishore_scan'), {'scope.stage': 'marriage', 'nakshatra.name': 'Pushya'}, CONFIG), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('vivah Drik abhijit forbidden', 'priority:vivah', E(P('vivah', 'Drik'), {'abhijit.active': True}, CFG_MOD), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('vivah P4-EDGE-013 cross-source never applied', 'precedence_within_source', {'status': next(e for e in EDGES if e['id'] == 'P4-EDGE-013')['source_relation']}, 'CROSS_SOURCE_NOT_APPLIED')
    fx('gp P4-EDGE-006 cross-edition never applied', 'precedence_within_source', {'status': next(e for e in EDGES if e['id'] == 'P4-EDGE-006')['source_relation']}, 'CROSS_EDITION_OR_LAYER_NOT_APPLIED')
    fx('vivah factor varjyam retained (text-tied)', 'out_of_scope', factor_status('vivah', 'varjyam'), 'TEXT_TIED_RETAINED', 'MODERN_FACTOR_TEXT_TIED_RETAIN')
    fx('vivah factor rahu_kala out of scope', 'out_of_scope', factor_status('vivah', 'rahu_kala'), 'modern_factor_out_of_scope')
    fx('vivah factor unregistered', 'terminal', factor_status('vivah', 'not_a_factor'), 'UNKNOWN', 'UNREGISTERED_FACTOR')
    fx('vivah factor nakshatra stated', 'terminal', factor_status('vivah', 'nakshatra'), 'STATED', 'FACTOR_STATED_IN_SOURCE')
    fx('VIVAH-076 hora = D2 varga', 'hora', {'status': REC['VIVAH-076']['hora_term_semantics']}, 'D2_VARGA_DIVISION_NOT_PLANETARY_HORA')
    fx('VIVAH-129 hora = D2 varga', 'hora', {'status': REC['VIVAH-129']['hora_term_semantics']}, 'D2_VARGA_DIVISION_NOT_PLANETARY_HORA')
    fx('SAMAVARTANA-003-P3C01 hora ambiguous', 'hora', record_status('SAMAVARTANA-003-P3C01'), 'RECORD_STATUS', 'GATING_CONDITION/NON_EXECUTABLE/AMBIGUOUS_TERM')
    fx('TRAVEL-005-P3C01 hora -> time_of_day', 'hora', {'status': REC['TRAVEL-005-P3C01']['factor_normalized']}, 'time_of_day')
    # ---------- TRAVEL / DISHA SHOOL ----------
    mg = P('travel', 'Muhurta Ganapati', '1885_naval_kishore_scan')
    ft = {'scope.stage': 'departure', 'travel.direction': 'east', 'vara': 'Monday', 'nakshatra.name': 'Hasta', 'travel.is_necessary': False, 'remedy.weekday_food_taken': False, 'scope.actor': 'other', 'travel.is_same_day_village_to_village': False}
    fx('travel MG disha shool Monday east', 'priority:travel', E(mg, ft, CONFIG), 'FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE')
    rem = dict(ft, **{'travel.is_necessary': True, 'remedy.weekday_food_taken': True})
    rr = E(mg, rem, CONFIG)
    fx('travel MG remedy: profile uncertified -> UNKNOWN', 'priority:travel', rr, 'UNKNOWN', 'PROFILE_NOT_CERTIFIED')
    fx('travel MG remedy cancels TRAVEL-020 via P4-EDGE-023', 'precedence_within_source', {'status': outcome_of(rr, 'TRAVEL-020')}, 'CANCELLED')
    fx('travel MG remedy flag off', 'flag', E(mg, rem, cfg_with(flags={'apply_dikshula_remedy_cancellations': False})), 'FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE')
    rk = dict(ft, **{'scope.actor': 'king', 'travel.is_same_day_village_to_village': True})
    fx('travel MG king same-day village (P4-EDGE-025)', 'precedence_within_source', {'status': outcome_of(E(mg, rk, CONFIG), 'TRAVEL-020')}, 'CANCELLED')
    un = {k: v for k, v in rem.items() if k != 'remedy.weekday_food_taken'}
    fx('travel MG remedy guard unknown keeps shool UNKNOWN', 'missing', {'status': outcome_of(E(mg, un, CONFIG), 'TRAVEL-020')}, 'MISSING_FACT')
    fx('travel MG east Tuesday no shool', 'priority:travel', {'status': outcome_of(E(mg, dict(ft, vara='Tuesday'), CONFIG), 'TRAVEL-020')}, 'FORBID_NOT_TRIGGERED')
    rm = P('travel', 'Muhurtha (B.V.Raman)')
    fr = {'panchaka.namespace': 'Raman_arithmetic_mod9', 'panchaka.remainder': 6, 'nakshatra.is_natal': False, 'travel.kind': 'ordinary_short_journey', 'tara_bala.favourable': False}
    fx('travel Raman after PASS7C tags (switch on) -> FORBIDDEN', 'pass7c', E(rm, fr, CFG_MOD), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('travel Raman with switch off (default, J-10) -> excluded', 'pass7c', E(rm, fr, CONFIG), 'NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG')
    mgt = P('travel', 'Muhurta Ganapati', '1885_naval_kishore_scan')
    fk = {'scope.stage': 'departure', 'travel.direction': 'east', 'vara': 'Monday', 'travel.is_necessary': False, 'remedy.weekday_food_taken': False, 'nakshatra.name': 'Bharani', 'scope.actor': 'king', 'travel.is_same_day_village_to_village': True}
    fx('travel MG1885 king village-to-village: P4-EDGE-025 cancels TRAVEL-020', 'precedence_within_source', {'status': outcome_of(E(mgt, fk, CONFIG), 'TRAVEL-020')}, 'CANCELLED')
    fx('travel MG1885 guard false: TRAVEL-020 stands', 'precedence_within_source', {'status': outcome_of(E(mgt, dict(fk, **{'scope.actor': 'other'}), CONFIG), 'TRAVEL-020')}, 'FORBID_MATCHED')
    fx('travel MG1885 guard missing: TRAVEL-020 unknown', 'missing', {'status': outcome_of(E(mgt, {k: v for k, v in fk.items() if k != 'travel.is_same_day_village_to_village'}, CONFIG), 'TRAVEL-020')}, 'MISSING_FACT')
    saved = PROFILES[mgt]['certificate']; PROFILES[mgt]['certificate'] = 'COMPLETE'
    try: syn = E(mgt, fk, CONFIG)
    finally: PROFILES[mgt]['certificate'] = saved
    fx('SYNTHETIC certified copy of MG1885 travel: only rule cancelled -> CANCELLED', 'synthetic_terminal', syn, 'CANCELLED', 'PROHIBITION_CANCELLED_IN_SOURCE')
    fx('travel Raman remainder 9 invalid', 'endpoint', A('travel', dict(fr, **{'panchaka.remainder': 9})), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('travel Raman exemption never crosses into MG', 'precedence_within_source', E(mg, dict(ft, **{'travel.kind': 'ordinary_short_journey', 'tara_bala.favourable': True}), CONFIG), 'FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE')
    vt = P('travel', 'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)')
    fx('travel VS 9th day after return', 'priority:travel', E(vt, {'scope.stage': 'departure', 'travel.days_since_return_entry': 9, 'nakshatra.is_natal': False}, CONFIG), 'FORBIDDEN', 'FORBID_MATCHED')
    fx('travel VS day 8 barely silent', 'endpoint', E(vt, {'scope.stage': 'departure', 'travel.days_since_return_entry': 8, 'nakshatra.is_natal': False}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('travel VS day 0 valid', 'zero', E(vt, {'scope.stage': 'departure', 'travel.days_since_return_entry': 0, 'nakshatra.is_natal': False}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('travel disable TRAVEL-094 via config', 'flag', E(vt, {'scope.stage': 'departure', 'travel.days_since_return_entry': 9, 'nakshatra.is_natal': False}, cfg_with(disabled_rule_ids=['TRAVEL-094'])), 'NOT_STATED', 'NO_APPLICABLE_RULE')
    ny = P('travel', 'Narada Samhita (Jyotisha)')
    fx('travel Narada Revati', 'priority:travel', E(ny, {'scope.stage': 'departure', 'nakshatra.name': 'Revati'}, CONFIG), 'ALLOWED')
    fx('travel Narada permissions off', 'flag', E(ny, {'scope.stage': 'departure', 'nakshatra.name': 'Revati'}, cfg_with(flags={'enable_profile_local_permissions': False})), 'NOT_STATED', 'NO_APPLICABLE_RULE')
    fx('travel factor gulika retained', 'out_of_scope', factor_status('travel', 'gulika'), 'TEXT_TIED_RETAINED')
    fx('travel factor choghadiya out of scope', 'out_of_scope', factor_status('travel', 'choghadiya'), 'modern_factor_out_of_scope')
    # ---------- activity / config / candidates ----------
    fx('activity unknown', 'malformed', A('no_such_activity', {}), 'INVALID_INPUT', 'UNKNOWN_ACTIVITY')
    fx('facts not object', 'malformed', A('vivah', []), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('config bad flag type', 'malformed', A('vivah', {}, cfg_with(flags={'apply_in_source_edges': 'yes'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    fx('config unknown option', 'malformed', A('vivah', {}, cfg_with(select={'P7-C09': 'NOPE'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    fx('config unknown profile', 'malformed', A('vivah', {}, cfg_with(profile={'vivah': 'vivah::Nope::single::root'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    fx('config disabled id unknown', 'malformed', A('vivah', {}, cfg_with(disabled_rule_ids=['NOPE-1'])), 'INVALID_INPUT', 'INVALID_CONFIG')
    fx('config disabled id is an excluded record', 'exclusion', A('vivah', {}, cfg_with(disabled_rule_ids=[next(i for i, r in REC.items() if r['ledger'] == 'PROVENANCE_ARCHITECT_EXCLUDED')])), 'INVALID_INPUT', 'INVALID_CONFIG')
    fx('segment set duplicates invalid', 'malformed', A('chhathi_shashthi_puja', {'time.named_segments': ['pradosha', 'pradosha']}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('vacuous profile', 'terminal', E(next(p for p in sorted(PROFILES) if PROFILES[p]['certificate'] == 'NO_GATING_CONDITION'), {}, CONFIG), 'NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION')
    cgv = cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Gujarati Vishwakosh, Samskara')}, flags=MODON)
    cdk = cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Drik')}, flags=MODON)
    fx('activity single voter agrees (Vishwakosh, switch on)', 'terminal', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 7}, cgv), 'FORBIDDEN', 'ACTIVITY_VOTING_PROFILES_AGREE')
    fx('activity voters silent (Drik, switch on)', 'terminal', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 7}, cdk), 'NOT_STATED', 'ACTIVITY_VOTING_PROFILES_SILENT')
    fx('activity missing fact in voter (Drik, switch on)', 'missing', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi'}, cdk), 'UNKNOWN', 'ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE')
    fv = {'scope.stage': 'marriage', 'nakshatra.name': 'Pushya', 'abhijit.active': False, 'ayana': 'Uttarayana', 'nakshatra.is_natal': False, 'circumstance.death_in_either_family_after_vagdana': False, 'girl.is_praudha': False, 'circumstance.famine_realm_collapse_or_parental_danger': False}
    fx('activity vivah sources disagree', 'terminal', A('vivah', fv), 'VARIANT', 'ACTIVITY_PROFILES_DISAGREE')
    fx('activity modern excluded -> no voter', 'flag', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi'}, cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Drik')})), 'UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE')
    # synthetic terminal: no real certified profile has a QUALIFIED rule after PASS7B tagging; certify a copy of the Apastamba vivah profile in-memory only
    ap = P('vivah', 'Apastamba Grhyasutra'); saved = PROFILES[ap]['certificate']; PROFILES[ap]['certificate'] = 'COMPLETE'
    try:
        q = E(ap, {'scope.stage': 'kanyapradana', 'nakshatra.name': 'Swati'}, CONFIG)
    finally:
        PROFILES[ap]['certificate'] = saved
    fx('SYNTHETIC certified copy of Apastamba vivah: VIVAH-101 qualified', 'synthetic_terminal', q, 'QUALIFIED', 'QUALIFIED_MATCHED')
    fx('compare empty candidates', 'empty_set', compare_candidates('vivah', []), 'NONE', 'NO_CANDIDATES')
    sel = cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Gujarati Vishwakosh, Samskara')}, flags=MODON)
    c = compare_candidates('chhathi_shashthi_puja', [{'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 7}, {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6}], sel)
    fx('compare picks day 6', 'candidate', c, 'SELECTED', 'BEST_ELIGIBLE_CANDIDATE'); fx('compare picks index 1, rejects index 0', 'candidate', {'status': (c['computed_value'], [r['candidate_index'] for r in c['rejected_candidates']])}, (1, [0]))
    fx('compare none eligible', 'candidate', compare_candidates('chhathi_shashthi_puja', [{'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 7}], sel), 'NONE', 'NO_ELIGIBLE_CANDIDATE')
    fx('record excluded', 'exclusion', record_status(next(i for i, r in REC.items() if r['ledger'] == 'PROVENANCE_ARCHITECT_EXCLUDED')), 'NOT_ACTIVE', 'EXCLUDED_BY_RULE_ARCHITECT')
    fx('record bundle', 'exclusion', record_status(next(i for i, r in REC.items() if r['ledger'] == 'PROVENANCE_SOURCE_BUNDLE')), 'NOT_ACTIVE', 'SOURCE_BUNDLE_PROVENANCE')
    fx('record unknown', 'malformed', record_status('NOPE'), 'INVALID_INPUT', 'UNKNOWN_RECORD')
    fx('retain-tagged VIVAH-007 executable', 'retain', {'status': REC['VIVAH-007']['execution_state']}, 'EXECUTABLE')
    fx('retain-tagged TRAVEL-101 gating (non-executable)', 'retain', {'status': (REC['TRAVEL-101']['role'], REC['TRAVEL-101']['execution_state'])}, ('GATING_CONDITION', 'NON_EXECUTABLE'))
    fx('non-retained modern records all out of scope', 'retain', {'status': all(r['role'] == 'MODERN_FACTOR_OUT_OF_SCOPE' for r in REC.values() if r['active'] and r['modern_factor'] and not r['text_tied_retained'] and r['hora_term_semantics'] is None)}, True)
    fx('general/cross-ref/narrative support never gates', 'support', {'status': all(r['role'] != 'GATING_CONDITION' for r in REC.values() if r['support_class'].startswith('NON_RESOLVING'))}, True)

TERMINALS = [('INVALID_INPUT', 'INVALID_FACTS'), ('INVALID_INPUT', 'INVALID_CONFIG'), ('INVALID_INPUT', 'UNKNOWN_ACTIVITY'), ('INVALID_INPUT', 'UNKNOWN_RECORD'), ('INVALID_INPUT', 'UNKNOWN_SUBTYPE'),
    ('NOT_STATED', 'NO_APPLICABLE_RULE'), ('FORBIDDEN', 'FORBID_MATCHED'), ('FORBIDDEN', 'REQUIREMENT_UNMET'), ('UNKNOWN', 'MISSING_FACT'), ('QUALIFIED', 'QUALIFIED_MATCHED'),
    ('ALLOWED', 'ALLOW_OR_REQUIREMENT_SATISFIED'), ('CANCELLED', 'PROHIBITION_CANCELLED_IN_SOURCE'), ('NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT'), ('VARIANT', 'VARIANT_OUTCOMES_DIFFER'),
    ('UNKNOWN', 'PROFILE_NOT_CERTIFIED'), ('FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE'), ('NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION'), ('NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG'), ('NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED'),
    ('UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE'), ('NOT_STATED', 'ACTIVITY_VOTING_PROFILES_SILENT'), ('UNKNOWN', 'ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE'), ('VARIANT', 'ACTIVITY_PROFILES_DISAGREE'),
    ('FORBIDDEN', 'ACTIVITY_VOTING_PROFILES_AGREE'), ('NONE', 'NO_CANDIDATES'), ('NONE', 'NO_ELIGIBLE_CANDIDATE'), ('SELECTED', 'BEST_ELIGIBLE_CANDIDATE'),
    ('STATED', 'FACTOR_STATED_IN_SOURCE'), ('NOT_STATED_IN_TEXTS', 'FACTOR_SILENT_IN_TEXTS'), ('modern_factor_out_of_scope', 'MODERN_FACTOR_NOT_TEXT_TIED'), ('TEXT_TIED_RETAINED', 'MODERN_FACTOR_TEXT_TIED_RETAIN'),
    ('UNKNOWN', 'UNREGISTERED_FACTOR'), ('NOT_ACTIVE', 'EXCLUDED_BY_RULE_ARCHITECT'), ('NOT_ACTIVE', 'SOURCE_BUNDLE_PROVENANCE'), ('RESOLVED', 'SUBTYPE_ACTIVITY_FILE'), ('RESOLVED', 'SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT')]
# Unreachable-by-construction terminals (documented, not fixture-required): ('NOT_STATED','ACTIVITY_NO_GATING_TEXT') — every activity file has gating text;
# ('INVALID_INPUT','VARIANT_COMBINATION_LIMIT') — max combinations in corpus is checked below.

def pass4b_checks():
    sys.path.insert(0, str(HERE / 'build_scripts'))
    import pair_tags as PT
    raw_all = {r['id']: r for a in json.loads((FROZEN / 'rules.json').read_text()).values() for r in a['rules']}
    d = PT.load_tags(HERE / 'pair_support_tags.json')
    check('pair_tags_valid', PT.validate_tags(d, raw_all) == [], PT.validate_tags(d, raw_all)[:5])
    untag_active = {i for i, r in raw_all.items() if r.get('source_activity_pair_support') is None and r['record_type'] != 'source_bundle' and r.get('rule_architect_exclusion') is not True}
    tg, un = set(d['tags']), set(d.get('unresolved', {}))
    check('pair_tags_116_plus_562_pass7c_plus_21_unresolved_eq_699', (len(tg), sum(t['tagged_by'].startswith('PASS7C') for t in d['tags'].values()), len(un), len(tg | un), tg | un == untag_active, not (tg & un)) == (678, 562, 21, 699, True, True), {'tags': len(tg), 'unresolved': len(un), 'untagged_active_frozen': len(untag_active)})
    F7C = HERE / 'frozen_pass7c'; m7c = json.loads((F7C / 'FROZEN_PASS7C_MANIFEST.json').read_text())
    bad7c = [k for k, v in m7c['files'].items() if not (F7C / k).exists() or sha(F7C / k) != v['sha256']]
    check('frozen_pass7c_unchanged', not bad7c, bad7c)
    check('pair_tags_provenance_matches_frozen_pass7c', d['provenance'].get('pass7c', {}).get('frozen_manifest_sha256') == sha(F7C / 'FROZEN_PASS7C_MANIFEST.json'))
    def _r7(p):
        Rj = json.loads(p.read_text()); return {r['id']: r for a in Rj.values() if isinstance(a, dict) and 'rules' in a for r in a['rules']}
    r7c = _r7(F7C / 'rules.json')
    check('pass7c_tags_equal_frozen_pass7c_values', all(t['value'] == r7c[i]['source_activity_pair_support'] for i, t in d['tags'].items()) and all(r7c[i]['source_activity_pair_support'] == 'unresolved' for i in un))
    left = [i for i, r in REC.items() if r['pair_support_origin'] == 'UNTAGGED' and r['active']]
    check('no_active_record_left_untagged_without_status', not left, left[:10])
    check('pass7b_unresolved_never_deciding', all(not r['role'] == 'GATING_CONDITION' for r in REC.values() if r['pair_support_origin'] == 'PASS7B_UNRESOLVED'))
    check('pass7b_tag_values_applied', all(REC[i]['pair_support_effective'] == t['value'] for i, t in d['tags'].items()))
    # loader negative tests (in-memory)
    bad_cases = {'UNKNOWN_RECORD': {'NOPE-1': {'value': 'direct_activity', 'evidence': 'x'}},
                 'ALREADY_TAGGED_IN_FROZEN_CORPUS': {next(i for i, r in raw_all.items() if r.get('source_activity_pair_support')): {'value': 'direct_activity', 'evidence': 'x'}},
                 'VALUE_NOT_IN_VOCABULARY': {next(iter(untag_active)): {'value': 'made_up', 'evidence': 'x'}},
                 'EVIDENCE_MISSING': {next(iter(untag_active)): {'value': 'direct_activity', 'evidence': ' '}},
                 'MALFORMED_TAG': {next(iter(untag_active)): {'value': 'direct_activity', 'evidence': 'x', 'extra': 1}}}
    for code, tags in bad_cases.items():
        errs = PT.validate_tags({'kind': 'pair_support_tags', 'tags': tags, 'unresolved': {}}, raw_all)
        fx('pair tag loader rejects %s' % code, 'malformed', {'status': code in [e[0] for e in errs]}, True)
    some = next(iter(untag_active))
    fx('pair tag loader rejects tagged-and-unresolved', 'malformed', {'status': 'TAGGED_AND_UNRESOLVED' in [e[0] for e in PT.validate_tags({'kind': 'pair_support_tags', 'tags': {some: {'value': 'direct_activity', 'evidence': 'x'}}, 'unresolved': {some: {'reason': 'r'}}}, raw_all)]}, True)
    fx('pair tag loader empty tag set valid', 'empty_set', {'status': PT.validate_tags({'kind': 'pair_support_tags', 'tags': {}, 'unresolved': {}}, raw_all)}, [])
    import tempfile
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as tf: tf.write('{"kind": "wrong"}')
    try: PT.load_tags(tf.name); mal = 'ACCEPTED'
    except ValueError as e: mal = str(e)
    fx('pair tag loader rejects malformed file', 'malformed', {'status': mal}, 'MALFORMED_TAG_FILE')
    fx('effective support: untagged with no entry -> UNTAGGED', 'missing', {'status': PT.effective_pair_support({'id': 'X', 'source_activity_pair_support': None}, {}, {})[1]}, 'UNTAGGED')
    # PASS7B freeze + drift
    F7B = HERE / 'frozen_pass7b'; man = json.loads((F7B / 'FROZEN_PASS7B_MANIFEST.json').read_text())
    bad = [n for n, x in man['files'].items() if sha(F7B / n) != x['sha256']]
    check('frozen_pass7b_unchanged', not bad, bad)
    research = HERE.parent; drift = {}
    for n, src in [('PASS7B_REPORT.md', 'PASS7B_REPORT.md'), ('pass7b_answers.json', 'pass7b_answers.json'), ('rules_post_pass7b.json', 'rules.json')]:
        cur = research / src
        drift[src] = 'MISSING' if not cur.exists() else ('SAME' if sha(cur) == man['files'][n]['sha256'] else 'DRIFTED_AFTER_FREEZE')
    check('pass7b_research_drift_reported', True, drift)
    tp = d['provenance']
    check('pair_tags_provenance_matches_frozen_pass7b', tp['pass7b_answers.json'] == man['files']['pass7b_answers.json']['sha256'] and tp['rules_post_pass7b.json'] == man['files']['rules_post_pass7b.json']['sha256'])
    # modern switch default
    check('modern_profiles_default_false', CONFIG['optional_flags']['include_modern_and_documentary_profiles'] is False)
    # traces
    tr = [r for r in REC.values() if r.get('formalization_trace')]
    check('every_pass4b_model_traced_T1', all(r['tier'] == 'T1' and r['formalization_trace']['citation'] and r['formalization_trace']['interpretation_span'] and r['formalization_trace']['rationale'] for r in tr), len(tr))
    gen_ids = {f['name'].split(':')[1] for f in FIXTURES if f['name'].startswith('rule:')}
    miss = [r['id'] for r in tr if r['execution_state'] == 'EXECUTABLE' and r['id'] not in gen_ids]
    check('every_new_executable_predicate_has_generated_fixtures', not miss, miss)
    check('unsynthesizable_fail_resolved', all(u['search'] in ('FOUND', 'NONE_EXISTS') for u in UNSYNTH), UNSYNTH)

# ------------------------------------------------------------------ PASS4C: definitions registry, J-7 revert, J-8 scope
DEFJ = load('definitions.json')
def verify_witness(w):
    """Re-read the verbatim quote span from the frozen file; returns error string or None."""
    p = HERE / 'frozen_pass7' / 'sources' / w['file']
    if not p.exists(): return 'FILE_MISSING'
    if sha(p) != w['file_sha256']: return 'FILE_HASH_MISMATCH'
    if w.get('line_start'):
        L = p.read_text(encoding='utf-8').split('\n'); q = '\n'.join(L[w['line_start'] - 1:w['line_end']])
        if q != w['quote_span']: return 'QUOTE_SPAN_MISMATCH'
    else:
        pages = json.loads(p.read_text()); t = next((x['text'] for x in pages if x['pdf_page'] == w['pdf_page']), '')
        if w['quote_span'] not in t: return 'QUOTE_NOT_ON_PAGE'
    if hashlib.sha256(w['quote_span'].encode()).hexdigest() != w['quote_sha256']: return 'QUOTE_HASH_MISMATCH'
    return None
def pass4c_checks():
    W = DEFJ['witnesses']; D = {d['id']: d for d in DEFJ['definitions']}
    bad = {k: verify_witness(w) for k, w in W.items()}; bad = {k: v for k, v in bad.items() if v}
    check('pass4c_every_definition_quote_re_read_from_frozen_file', not bad and len(W) >= 1, {'witnesses': len(W), 'errors': bad})
    tampered = dict(next(iter(W.values()))); tampered['quote_span'] = tampered['quote_span'] + 'X'
    fx('definitions: tampered quote span detected', 'malformed', {'status': verify_witness(tampered)}, 'QUOTE_SPAN_MISMATCH' if tampered.get('line_start') else 'QUOTE_NOT_ON_PAGE')
    moved = dict(next(iter(W.values()))); moved['file'] = 'no_such_file.txt'
    fx('definitions: missing witness file detected', 'missing', {'status': verify_witness(moved)}, 'FILE_MISSING')
    modern_works = {REC[i]['work_key'] for i in REC if REC[i]['raw'].get('text_type') in MODERN_TEXT_TYPES}
    check('pass4c_no_modern_or_documentary_definer', all(d['source']['classical'] and d['source']['work'] not in modern_works for d in D.values()), sorted(modern_works & {d['source']['work'] for d in D.values()}))
    # scope tagging of every record that uses a definition
    errs = []; n_scope = collections.Counter()
    for rid, r in REC.items():
        for x in ((r['formalization_trace'] or {}).get('definitions') or []):
            if x['status'] != 'RESOLVED': continue
            n_scope[x['scope']] += 1
            works = [D[i]['source']['work'] for i in x['definition_ids']]; same = [r['work_key'] in D[i]['source']['same_text_works'] for i in x['definition_ids']]
            if x['scope'] == 'same_text' and not all(same): errs.append((rid, 'same_text but definer is another work'))
            if x['scope'] == 'cross_source' and all(same) and not x.get('alias_basis'): errs.append((rid, 'cross_source but definer is the same work'))
            if x['scope'] == 'cross_source' and not x.get('citations'): errs.append((rid, 'cross_source without citation'))
            if x['scope'] == 'cross_source' and not x.get('traditions'): errs.append((rid, 'cross_source without tradition'))
            if any(D[i]['status'] != 'USABLE' for i in x['definition_ids']): errs.append((rid, 'resolved through a non-usable definition'))
    check('pass4c_definition_scope_tags_consistent', not errs, {'errors': errs[:20], 'uses_by_scope': dict(n_scope)})
    fx('cross_source tag: VIVAH-159 (Agni Purana) rikta resolved cross_source with citations', 'pass4c_cross_source', {'status': [(x['scope'], bool(x['citations'])) for x in REC['VIVAH-159']['formalization_trace']['definitions']]}, [('cross_source', True)])
    fx('same_text tag: VIVAH-124 (Narada Purana) rikta resolved same_text (NP 1.56.136)', 'pass4c_cross_source', {'status': [(x['scope'], x['definition_ids']) for x in REC['VIVAH-124']['formalization_trace']['definitions']]}, [('same_text', ['DEF-TITHI-RIKTA-NP'])])
    fx('alias tag: SIMANTONNAYANA-041 mishra resolved cross_source via alias (NS names sadharana)', 'pass4c_cross_source', {'status': [(x['token'], x['scope']) for x in REC['SIMANTONNAYANA-041']['formalization_trace']['definitions']]}, [('tikshna', 'same_text'), ('mishra', 'cross_source'), ('ugra', 'same_text')])
    fx('same_tradition tag: SIMANTONNAYANA-124 (MM root) rikta via Martandavallabha commentary', 'pass4c_cross_source', {'status': [(x['token'], x['scope']) for x in REC['SIMANTONNAYANA-124']['formalization_trace']['definitions'] if x['token'] == 'rikta']}, [('rikta', 'same_tradition')])
    # every definition-unlocked predicate: member TRUE / non-member FALSE / missing UNKNOWN / malformed INVALID
    unlocked = sorted(i for i in REC if (REC[i]['formalization_trace'] or {}).get('formalizer_pass') == 'PASS4C')
    for rid in unlocked:
        r = REC[rid]; m = r['model']
        alts = m.get('alternatives') or {None: m['predicate']}
        for alt, pred in alts.items():
            for x in r['formalization_trace']['definitions']:
                if x['status'] != 'RESOLVED': continue
                for did in x['definition_ids'][:1] if not x.get('alias_basis') else x['definition_ids'][:1]:
                    d = D[did]
                    if not d['members'] or alt is not None and x['term'] in alt: continue
                    f0 = first_valid(pred, m['applicability'], True) or {}
                    fld = d['field'] if not (d['kind'] == 'sign' and 'navamsha.sign' in fields_in(pred)) else 'navamsha.sign'
                    for v in d['members'][:2] + d['members'][-1:]:
                        f = dict(f0, **{fld: v})
                        if validate_facts(f): continue
                        got = evaluate_rule(rid, f, alt)
                        if r['execution_state'] == 'EXECUTABLE' and (m['applicability'] is None or ev(m['applicability'], f) is True):
                            fx('def-unlocked %s %s member %s -> matched' % (rid, did, v), 'pass4c_definition_predicate', got, EXPECT[(m['effect'], True)])
            f_missing = {k: v for k, v in (first_valid(pred, m['applicability'], True) or {}).items() if k not in fields_in(pred)}
            if r['execution_state'] == 'EXECUTABLE' and (m['applicability'] is None or ev(m['applicability'], f_missing) is True):
                fx('def-unlocked %s %s predicate fields missing -> MISSING_FACT' % (rid, alt), 'missing', evaluate_rule(rid, f_missing, alt), 'MISSING_FACT')
    # tithi class endpoints (rikta 4/9/14; purna includes 15) and malformed inputs
    rk = {'op': 'MEMBER', 'field': 'tithi.ordinal', 'values': D['DEF-TITHI-RIKTA-MC']['members']}
    for v, want in [(4, True), (3, False), (5, False), (9, True), (14, True), (15, False), (1, False)]:
        fx('rikta endpoint tithi %d' % v, 'endpoint_barely_pass' if want else 'endpoint_barely_fail', {'status': ev(rk, {'tithi.ordinal': v})}, want)
    fx('purna includes ordinal 15', 'endpoint_barely_pass', {'status': 15 in D['DEF-TITHI-PURNA-NP']['members']}, True)
    fx('tithi class: ordinal 0 invalid', 'zero', {'status': bool(validate_facts({'tithi.ordinal': 0}))}, True)
    fx('tithi class: ordinal -4 invalid', 'negative', {'status': bool(validate_facts({'tithi.ordinal': -4}))}, True)
    fx('tithi class: ordinal 16 invalid', 'malformed', {'status': bool(validate_facts({'tithi.ordinal': 16}))}, True)
    fx('tithi class: ordinal "4" string invalid', 'malformed', {'status': bool(validate_facts({'tithi.ordinal': '4'}))}, True)
    fx('star class: empty members never produced', 'empty_set', {'status': all(d['members'] is None or len(d['members']) > 0 for d in D.values())}, True)
    # kshipra / Abhijit, NS lacuna, NP illegible readings
    ks = D['DEF-STAR-KSHIPRA-MC']['predicate']
    fx('MC kshipra: Hasta TRUE', 'pass4c_definition_predicate', {'status': ev(ks, {'nakshatra.name': 'Hasta'})}, True)
    fx('MC kshipra: Uttarashadha UNKNOWN (Abhijit span NOT_STATED)', 'pass4c_definition_predicate', {'status': ev(ks, {'nakshatra.name': 'UttaraAshadha'})}, None)
    fx('NP/NS/VVS/VMO kshipra: Uttarashadha FALSE', 'pass4c_definition_predicate', {'status': ev(D['DEF-STAR-KSHIPRA-NS']['predicate'], {'nakshatra.name': 'UttaraAshadha'})}, False)
    fx('kshipra conflict recorded (MC vs NP/NS/VMO/VVS)', 'pass4c_definition_conflict', {'status': D['DEF-STAR-KSHIPRA-MC']['conflicts_with']}, ['DEF-STAR-KSHIPRA-NP', 'DEF-STAR-KSHIPRA-NS', 'DEF-STAR-KSHIPRA-VMO', 'DEF-STAR-KSHIPRA-VVS'])
    fx('parva conflict recorded (VVS/VP/MP)', 'pass4c_definition_conflict', {'status': sorted(D['DEF-PARVA-VVS']['conflicts_with'])}, ['DEF-PARVA-MP', 'DEF-PARVA-VP'])
    fx('NS rikta: same-text lacuna -> MUNDAN_CHUDAKARANA-032 PARTIAL DEFINITION_NOT_STATED', 'pass4c_not_stated', {'status': (REC['MUNDAN_CHUDAKARANA-032']['execution_state'], REC['MUNDAN_CHUDAKARANA-032']['blocker_code'])}, ('PARTIAL', 'DEFINITION_NOT_STATED'))
    fx('NP chara/ugra readings uncertain -> status not USABLE', 'pass4c_not_stated', {'status': (D['DEF-STAR-CHARA-NP']['status'], D['DEF-STAR-UGRA-NP']['status'])}, ('READING_UNCERTAIN', 'READING_UNCERTAIN'))
    fx('kshipra record in MC is PARTIAL (DEFINITION_MEMBER_NOT_STATED)', 'pass4c_not_stated', {'status': (REC['BUSINESS_SHOP_OPENING-001-P3C01']['execution_state'], REC['BUSINESS_SHOP_OPENING-001-P3C01']['blocker_code'])}, ('PARTIAL', 'DEFINITION_MEMBER_NOT_STATED'))
    # definition variant selection (parva variants in SIMANTONNAYANA-072, Narada Purana)
    g = 'P4C-DEFVAR-SIMANTONNAYANA-072'; rid = 'SIMANTONNAYANA-072'
    sh8 = {'scope.stage': 'simanta', 'tithi.ordinal': 8, 'paksha': 'Shukla', 'tithi.is_amavasya': False, 'tithi.is_purnima': False, 'day.is_surya_sankranti': False}
    opts = sorted(REC[rid]['model']['alternatives'])
    for o, want in [(next(k for k in opts if k.endswith('=VP')), 'FORBID_MATCHED'), (next(k for k in opts if k.endswith('=VVS')), 'FORBID_NOT_TRIGGERED'), (next(k for k in opts if k.endswith('=MP')), 'FORBID_NOT_TRIGGERED')]:
        fx('definition variant %s on Shukla 8 -> %s' % (o, want), 'pass4c_definition_variant', evaluate_rule(rid, sh8, o), want)
    fx('definition variant: Krishna 8 is parva under VVS', 'pass4c_definition_variant', evaluate_rule(rid, dict(sh8, paksha='Krishna'), next(k for k in opts if k.endswith('=VVS'))), 'FORBID_MATCHED')
    fx('definition variant: sankranti missing -> MISSING_FACT under VP', 'missing', evaluate_rule(rid, {k: v for k, v in dict(sh8, **{'tithi.ordinal': 7}).items() if k != 'day.is_surya_sankranti'}, next(k for k in opts if k.endswith('=VP'))), 'MISSING_FACT')
    pid = REC[rid]['profile_id']
    fx('definition variants unselected: group default ALL_UNRESOLVED', 'pass4c_definition_variant', {'status': (GROUPS[g]['default'], GROUPS[g]['scope'], CONFIG['tradition_selection'][g])}, ('ALL_UNRESOLVED', 'DEFINITION_VARIANT', 'ALL_UNRESOLVED'))
    sel = evaluate_profile(pid, sh8, cfg_with(select={g: next(k for k in opts if k.endswith('=VP'))}))
    fx('definition variant selected (VP) -> record outcome FORBID_MATCHED in profile', 'pass4c_definition_variant', {'status': outcome_of(sel, rid) if sel.get('rule_outcomes') else [v['status'] for v in sel.get('variant_outcomes', [])]}, 'FORBID_MATCHED' if sel.get('rule_outcomes') else None)
    fx('definition variant: unknown option -> INVALID_CONFIG', 'malformed', evaluate_activity('simantonnayana', sh8, cfg_with(select={g: 'parva=NONE'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    check('pass4c_unlocked_records_listed', len(unlocked) > 0, {'unlocked_by_definitions': len(unlocked)})

def main():
    structural_checks(); info = count_checks()
    gen = generated_rule_fixtures(); hand_fixtures(); pass4b_checks(); pass4c_checks()
    seen = {tuple(f['got']) for f in FIXTURES if isinstance(f['got'][0], str)}
    missing_terminals = [t for t in TERMINALS if t not in seen]
    check('every_terminal_path_reached', not missing_terminals, missing_terminals)
    check('terminal_pairs_unique', len(set(TERMINALS)) == len(TERMINALS))
    maxc = max((len(list(itertools.product(*[d[3] for d in variant_dimensions(p, CONFIG)[0]]))) for p in PROFILES.values()), default=1)
    check('variant_combinations_within_limit', maxc <= MAX_VARIANT_COMBINATIONS, maxc)
    no_dec = sorted(a for a in ACTIVITIES if not any(PROFILES[p]['gating_record_ids'] for p in PROFILES_OF[a]))
    check('every_activity_has_gating_text_latent', all(any(REC[i]['latent_role'] == 'GATING_CONDITION' for p in PROFILES_OF[a] for i in PROFILES[p]['record_ids']) for a in ACTIVITIES), {'activities_without_deciding_gating_after_pass7b': no_dec})
    cats = collections.Counter(f['category'] for f in FIXTURES)
    for need in ('malformed', 'zero', 'negative', 'endpoint', 'endpoint_barely_pass', 'endpoint_barely_fail', 'empty_set', 'missing', 'variant', 'variant_selection', 'precedence_within_source', 'dni', 'hora', 'exclusion', 'retain', 'out_of_scope', 'not_stated', 'subtype', 'flag', 'candidate'):
        check('fixture_category_present:' + need, cats[need] > 0, cats[need])
    bad = [p for p in PROFILES if evaluate_profile(p, {}, CONFIG)['status'] == 'ALLOWED']
    check('unknown_is_not_allow_empty_facts', not bad, bad)
    # every activity evaluates deterministically twice with identical output
    det = [a for a in ACTIVITIES if json.dumps(evaluate_activity(a, {'scope.stage': 'marriage'}), sort_keys=True) != json.dumps(evaluate_activity(a, {'scope.stage': 'marriage'}), sort_keys=True)]
    check('deterministic_forward_pass', not det, det)
    failed_fx = [f for f in FIXTURES if not f['ok']]
    check('all_fixtures_pass', not failed_fx, failed_fx[:40])
    failed = [c for c in CHECKS if not c['ok']]
    edges_exec = [e['id'] for e in EDGES if e['executable']]
    cancel_edges = [e['id'] for e in EDGES if e['executable'] and e['runtime']['mode'] in ('CANCEL', 'RESTRICT')]
    report = {'kind': 'validation_report', 'version': '4.0.0', 'ok': not failed, 'checks_total': len(CHECKS), 'checks_failed': len(failed), 'failed_checks': failed,
              'fixtures_total': len(FIXTURES), 'fixtures_failed': len(failed_fx), 'fixture_categories': dict(sorted(cats.items())), 'generated_fixture_stats': gen,
              'terminal_paths': [list(t) for t in TERMINALS], 'counts': CORPUS['counts'],
              'certificates': dict(collections.Counter(p['certificate'] for p in PROFILES.values())),
              'edges': {'total': len(EDGES), 'executable': len(edges_exec), 'cancellation_edges_executable': cancel_edges}, 'variant_groups': len(GROUPS), 'max_variant_combinations': maxc,
              'verified_from_frozen_files': info, 'unsynthesizable_fail_analysis': UNSYNTH, 'independent_primary_verification_in_this_run': 0, 'checks': CHECKS, 'fixtures': FIXTURES}
    (HERE / 'validation_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=1, default=list) + '\n')
    ex = {'chhathi_activity_day6': evaluate_activity('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.relative_day': 6, 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['first_yama_of_night', 'pradosha', 'purvaratra', 'first_watch_of_night']}),
          'travel_mg_disha_shool_with_remedy': evaluate_profile(P('travel', 'Muhurta Ganapati', '1885_naval_kishore_scan'), {'scope.stage': 'departure', 'travel.direction': 'east', 'vara': 'Monday', 'travel.is_necessary': True, 'remedy.weekday_food_taken': True, 'nakshatra.name': 'Hasta', 'scope.actor': 'other', 'travel.is_same_day_village_to_village': False}, CONFIG),
          'vivah_mm_variant': evaluate_profile(P('vivah', 'Muhurta Martanda (Narayana)', layer='commentary'), {'scope.stage': 'marriage', 'circumstance.death_in_either_family_after_vagdana': True, 'circumstance.shanti_performed': True, 'circumstance.cow_gift_performed': True, 'circumstance.vagdana_redone': True, 'girl.is_praudha': True, 'circumstance.famine_realm_collapse_or_parental_danger': False}, cfg_with(select={'P7-C09': 'EDGE:P7-EDGE-001'}))}
    (HERE / 'example_output.json').write_text(json.dumps(ex, ensure_ascii=False, indent=1) + '\n')
    lines = ['# TEST_REPORT (pass-4C architecture on frozen pass-7 corpus + frozen PASS7B pair-support tags + definitions.json)', '', 'Command: `/workspace/.venv-muhurta-schema/bin/python validate.py` (run from architecture/)', '',
             '- Result: **%s**' % ('PASS' if not failed else 'FAIL'), '- Checks: %d total, %d failed' % (len(CHECKS), len(failed)), '- Fixtures: %d total, %d failed' % (len(FIXTURES), len(failed_fx)),
             '- Generated fixture stats: %s' % json.dumps(gen), '- Terminal (status, reason) paths required: %d; all reached: %s' % (len(TERMINALS), not missing_terminals),
             '- Max variant combinations in any profile: %d (limit %d)' % (maxc, MAX_VARIANT_COMBINATIONS),
             '- Independent primary-source verification in this run: 0 (all source claims are as recorded in the frozen corpus).', '',
             '## Fixture categories', '', '| category | count |', '|---|---|'] + ['| %s | %d |' % kv for kv in sorted(cats.items())] + ['', '## Checks', '', '| check | ok |', '|---|---|'] + ['| %s | %s |' % (c['name'], c['ok']) for c in CHECKS]
    if failed: lines += ['', '## Failures', ''] + ['- %s: %s' % (c['name'], json.dumps(c['detail'], ensure_ascii=False, default=list)[:600]) for c in failed]
    (HERE / 'TEST_REPORT.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps({'ok': not failed, 'checks': len(CHECKS), 'failed': [c['name'] for c in failed], 'fixtures': len(FIXTURES), 'fixtures_failed': len(failed_fx), 'gen': gen}, indent=1))
    return 0 if not failed else 1

if __name__ == '__main__':
    sys.exit(main())
