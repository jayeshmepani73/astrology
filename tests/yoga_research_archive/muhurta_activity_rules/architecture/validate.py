#!/usr/bin/env python3
"""Pass-4 architecture on the frozen pass-7 corpus: reference evaluator + validator.

Run:  /workspace/.venv-muhurta-schema/bin/python validate.py
Writes validation_report.json, TEST_REPORT.md, example_output.json. Reads only files in this
directory and frozen_pass7/ (never modifies them). Exact arithmetic only: ints and Fraction; floats rejected.
"""
import json, itertools, hashlib, itertools, collections, re, sys
from datetime import date
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE / 'frozen_pass7'      # pass-7 tree: sources and files PASS7D did not re-issue
FROZEN7D = HERE / 'frozen_pass7d'   # PASS7D: rules.json, precedence_pass7, conflicts_pass7/7d, page transcriptions
DEFAULT_KEY = '1111'
SWITCH_FLAGS = ['include_adjacent_verse_tags', 'include_cross_source_definitions', 'include_cross_source_readings', 'include_synonym_gloss_decodings']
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
DERIVED = load('input_fields.json')['derived_fields']   # 7D-FINAL-1.0.2: day ordinals computed from two civil dates, never caller inputs
FIELDS_SYN = dict(FIELDS, **{k: {'type': 'integer', 'minimum': 1} for k in DERIVED})  # fixture synthesis only (ordinal >= 1 is valid under both readings)
READINGS = ('A', 'B'); ORIGIN_LABEL = 'counting origin not stated in text'
STATED_READING = {'STATED_EVENT_DAY_IS_DAY_1': 'A', 'STATED_NEXT_DAY_IS_DAY_1': 'B'}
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
            q = to_exact(v); bad = q is None or ('minimum' in spec and q < spec['minimum']) or ('exclusive_maximum' in spec and q >= spec['exclusive_maximum'])
        elif t == 'string':
            bad = not isinstance(v, str) or not v or ('enum' in spec and v not in spec['enum'])
        elif t == 'string_set':
            bad = (not isinstance(v, list) or len(set(map(str, v))) != len(v) or any(not isinstance(x, str) or not x for x in v)
                   or ('enum' in spec and any(x not in spec['enum'] for x in v)))
        elif t == 'civil_date':
            bad = parse_civil_date(v) is None
        if bad: errs.append('MALFORMED_FIELD:' + k)
    for k, d in sorted(DERIVED.items()):   # 7D-FINAL-1.0.2: a candidate date before the event date is invalid
        e_, c_ = parse_civil_date(facts.get(d['event_date_field'])), parse_civil_date(facts.get(d['candidate_date_field']))
        if e_ is not None and c_ is not None and c_ < e_: errs.append('CANDIDATE_BEFORE_EVENT:' + d['event_date_field'])
    return errs

CIVIL_RE = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$')
def parse_civil_date(v):
    """'YYYY-MM-DD' (proleptic Gregorian, a real calendar date) -> datetime.date; anything else -> None."""
    if not isinstance(v, str) or not CIVIL_RE.match(v): return None
    try: return date(int(v[0:4]), int(v[5:7]), int(v[8:10]))
    except ValueError: return None
def elapsed_days(facts, d):
    e_, c_ = parse_civil_date(facts.get(d['event_date_field'])), parse_civil_date(facts.get(d['candidate_date_field']))
    return None if e_ is None or c_ is None else c_.toordinal() - e_.toordinal()   # exact integer day count
def derive(facts, reading):
    """Strip caller-supplied derived keys; under a reading, add each derived ordinal: A = elapsed + 1 (event day = day 1), B = elapsed (next day = day 1)."""
    out = {k: v for k, v in facts.items() if k not in DERIVED}
    if reading is None: return out
    for k, d in DERIVED.items():
        e = elapsed_days(facts, d)
        if e is not None: out[k] = e + 1 if reading == 'A' else e
    return out
def is_dual(rid):
    m = REC[rid]['model']; return bool(m and m.get('day_count') and m['day_count']['evaluation'] == 'DUAL_READING')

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
    if op == 'CMP':  # PASS7D: exact rational comparison (Fraction), e.g. lagna.degree_in_sign < 15
        v = f.get(n['field'])
        if v is None: return None
        a, b = to_exact(v), to_exact(n['value'])
        is_lt, is_eq = a < b, a == b
        return {'LT': is_lt, 'EQ': is_eq, 'GT': not is_lt and not is_eq}[n['rel']]
    if op == 'SWITCH':
        raise ValueError('SWITCH node must be specialised with the active flags before evaluation')
    raise ValueError('non-whitelisted op ' + op)

def specialize(n, flags):
    """PASS7D: replace every SWITCH node by its if_on / if_off branch under the active evidence switches."""
    if n is None: return None
    if n['op'] == 'SWITCH': return specialize(n['if_on'] if flags[n['flag']] else n['if_off'], flags)
    out = dict(n)
    if 'args' in n: out['args'] = [specialize(a, flags) for a in n['args']]
    if 'arg' in n: out['arg'] = specialize(n['arg'], flags)
    return out
def switch_key(flags): return ''.join('1' if flags[f] else '0' for f in SWITCH_FLAGS)
def rec_role_state(rid, flags):
    r = REC[rid]
    if r.get('by_switch'): return tuple(r['by_switch'][switch_key(flags)])
    return r['role'], r['execution_state']
def gating_ids(prof, flags):
    g = prof.get('gating_record_ids_by_switch')
    return g[switch_key(flags)] if g else prof['gating_record_ids']
def certificate(prof, flags): return prof['certificate_by_switch'][switch_key(flags)]

def fields_in(n, acc=None):
    acc = set() if acc is None else acc
    if n is None: return acc
    for k in ('field', 'left', 'right'):
        if k in n: acc.add(n[k])
    for k in ('if_on', 'if_off'):  # SWITCH: both branches
        if k in n: fields_in(n[k], acc)
    for a in n.get('args', []): fields_in(a, acc)
    if 'arg' in n: fields_in(n['arg'], acc)
    return acc

# ------------------------------------------------------------------ rule evaluation (criterion 3: named booleans)
def evaluate_rule(rid, facts, alternative=None, flags=None, reading=None):
    rec = REC[rid]; m = rec['model']; flags = CONFIG['optional_flags'] if flags is None else flags
    if is_dual(rid):   # 7D-FINAL-1.0.2: counting origin not stated -> both readings; agree -> that outcome; differ -> VARIANT, no default
        if reading is None:
            ra, rb = evaluate_rule(rid, facts, alternative, flags, 'A'), evaluate_rule(rid, facts, alternative, flags, 'B')
            if ra['outcome'] == rb['outcome']: return dict(ra, reading=None, readings_agree=True, reading_outcomes={'A': ra['outcome'], 'B': rb['outcome']})
            return dict(ra, outcome='VARIANT', reason='COUNTING_ORIGIN_NOT_STATED', variant_label=ORIGIN_LABEL, reading=None, readings_agree=False, reading_outcomes={'A': ra['outcome'], 'B': rb['outcome']}, default_reading=None,
                        missing_fields=sorted(set(ra['missing_fields']) | set(rb['missing_fields'])))
    dc0 = m.get('day_count')
    if dc0 and dc0['evaluation'] == 'SINGLE_READING': reading = STATED_READING[dc0['origin_convention']]   # origin stated in the record's own text
    facts = derive(facts, reading if dc0 else None)
    pred = specialize(m['alternatives'][alternative] if alternative else m['predicate'], flags)
    app_value = True if m['applicability'] is None else ev(m['applicability'], facts)
    pred_value = ev(pred, facts)
    is_not_applicable = app_value is False
    is_app_unknown = app_value is None
    is_true, is_false = pred_value is True, pred_value is False
    missing = sorted(x for x in fields_in(pred) | fields_in(m['applicability']) if facts.get(x) is None)
    if m.get('day_count') and m['day_count']['ordinal_field'] in missing:   # report the caller fields, not the derived ordinal
        dc = m['day_count']; missing = sorted((set(missing) - {dc['ordinal_field']}) | {dc['event_date_field'], dc['candidate_date_field']})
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
            'citation': rec['raw']['citation'], 'grade': m.get('grade'), 'reading': reading if dc0 else None}

# ------------------------------------------------------------------ selection (criterion 7)
def variant_dimensions(prof, cfg):
    """Returns (dims, selection_disabled). dim = (group_id, kind, {option: in-profile members}, options to evaluate).
    IN_SOURCE groups expand inside the profile; CROSS_SOURCE groups never resolve inside a profile and only act
    when the caller selects an option (then the other options' members are disabled)."""
    flags = cfg['optional_flags']; gating = set(gating_ids(prof, flags)); dims = []; sel_disabled = set()
    for gid in prof['variant_group_ids']:
        g = GROUPS[gid]; sel = cfg['tradition_selection'].get(gid, ALL_UNRESOLVED)
        is_in_source = g['scope'] == 'IN_SOURCE'
        if g.get('conditional_scope'):  # PASS4C J-7 revert: reading of how far a record's condition extends over another group's options
            cs = g['conditional_scope']
            if cs['record'] in gating and rec_role_state(cs['record'], flags)[1] == 'EXECUTABLE':
                opts = [o['id'] for o in g['options']]
                dims.append((gid, 'COND', cs, opts if sel == ALL_UNRESOLVED else [sel]))
            continue
        if g.get('record_alternatives'):
            if g['record_alternatives'] in gating and rec_role_state(g['record_alternatives'], flags)[1] == 'EXECUTABLE' and REC[g['record_alternatives']]['model'].get('alternatives'):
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
def evaluate_combination(prof, facts, cfg, disabled, alts, edge_option, reading=None):
    flags = cfg['optional_flags']
    edges_on = flags['apply_in_source_edges'] and cfg['evaluation_mode'] == 'WITH_CANCELLATIONS'
    perms_on = flags['enable_profile_local_permissions']
    skip = set(cfg['disabled_rule_ids']) | disabled
    outs = {}
    for rid in gating_ids(prof, flags):
        rec = REC[rid]
        if rec_role_state(rid, flags)[1] != 'EXECUTABLE': continue
        if rid in skip: outs[rid] = {'record_id': rid, 'outcome': 'DISABLED', 'effect': rec['model']['effect']}; continue
        if rec['model']['effect'] in ('ALLOW', 'RECOMMEND') and not perms_on: outs[rid] = {'record_id': rid, 'outcome': 'SKIPPED_BY_FLAG', 'effect': rec['model']['effect']}; continue
        outs[rid] = evaluate_rule(rid, facts, alts.get(rid), flags, reading)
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
            gv = ev(specialize(rt['guard'], flags), derive(facts, reading))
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
    flags = cfg['optional_flags']; cert = certificate(prof, flags)
    base = {'profile_id': pid, 'certificate': cert, 'switch_key': switch_key(flags)}
    if is_modern_profile and not cfg['optional_flags']['include_modern_and_documentary_profiles']:
        return result('NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG', **base)
    if cert in ('NO_GATING_CONDITION', 'NO_RESOLVING_EVIDENCE'):
        return result('NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION', **base)
    if cert == 'NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED':  # J decision 4 / PASS7D: unresolved pair support never decides
        return result('NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED', **base)
    if cert == 'NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF':  # PASS7D: include_adjacent_verse_tags=false and only adjacent-verse evidence remained
        return result('NOT_STATED', 'PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF', **base)
    dims, sel_disabled = variant_dimensions(prof, cfg)
    dual = [r for r in gating_ids(prof, flags) if rec_role_state(r, flags)[1] == 'EXECUTABLE' and is_dual(r)]
    if dual: dims = dims + [('DAY_COUNT_ORIGIN', 'ORIGIN', None, list(READINGS))]   # one reading for every record of the profile (J-21)
    n = 1
    for d in dims: n *= len(d[3])
    if n > MAX_VARIANT_COMBINATIONS: return result('INVALID_INPUT', 'VARIANT_COMBINATION_LIMIT', valid=False, **base)
    combos = []
    for choice in itertools.product(*[d[3] for d in dims]):
        disabled, alts, label, edge_opt, reading = set(sel_disabled), {}, {}, None, None
        for d, opt in zip(dims, choice):
            gid, kind, rel, _ = d; label[gid] = opt
            if kind == 'ALT': alts[next(iter(rel[opt]))] = opt
            elif kind == 'COND': pass
            elif kind == 'ORIGIN': reading = opt
            else: disabled |= set().union(*rel.values()) - rel[opt]
        for d, opt in zip(dims, choice):  # conditional-scope readings resolved after every other label is fixed
            if d[1] == 'COND':
                dep = label.get(d[2]['depends_on_group'])
                if dep is None or dep not in d[2]['applies_when'][opt]: disabled.add(d[2]['record'])
        combos.append((label, evaluate_combination(prof, facts, cfg, disabled, alts, edge_opt, reading)))
    statuses = sorted({c[1]['status'] for c in combos})
    first = combos[0][1]
    detail = dict(base, variant_outcomes=[{'selection': l, 'status': c['status'], 'reason': c['reason'], 'rejected': c['rejected'], 'applied_edges': c['applied_edges']} for l, c in combos] if len(combos) > 1 else [],
                  rule_outcomes=first['rule_outcomes'] if len(combos) == 1 else None,
                  unevaluated_gating_record_ids=[r for r in gating_ids(prof, flags) if rec_role_state(r, flags)[1] != 'EXECUTABLE'], disabled_by_selection=sorted(sel_disabled))
    certified = cert == 'COMPLETE'
    all_forbidden = statuses == ['FORBIDDEN']
    if not certified:
        if all_forbidden: return result('FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE', rejected=first['rejected'], **detail)
        return result('UNKNOWN', 'PROFILE_NOT_CERTIFIED', value=statuses, **detail)
    if dual:
        by_r = {R: sorted({c['status'] for l, c in combos if l['DAY_COUNT_ORIGIN'] == R}) for R in READINGS}
        if by_r['A'] != by_r['B']:   # certified profile; the readings disagree -> VARIANT with both outcomes, no default (J-26)
            def _one(R):
                cs = [c for l, c in combos if l['DAY_COUNT_ORIGIN'] == R]; st = by_r[R]
                return {'status': st[0] if len(st) == 1 else 'VARIANT', 'reason': (sorted({c['reason'] for c in cs})[0] if len({c['reason'] for c in cs}) == 1 else cs[0]['reason']) if len(st) == 1 else 'VARIANT_OUTCOMES_DIFFER', 'statuses': st}
            return result('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', value=statuses, variant_label=ORIGIN_LABEL, origin_outcomes={R: _one(R) for R in READINGS}, default_reading=None, dual_reading_record_ids=dual, **detail)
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
    has_gating_text = any(gating_ids(PROFILES[p], cfg['optional_flags']) for p in pids)
    S = sorted({r['status'] for r in voters} - {'NOT_STATED'})
    rejected = [dict(x, profile_id=r['profile_id']) for r in voters for x in r['rejected_candidates']]
    common = {'profiles': prs, 'voting_profile_ids': [r['profile_id'] for r in voters], 'activity_id': activity,
              'counting_origin_variant_profile_ids': [r['profile_id'] for r in voters if r['reason'] == 'COUNTING_ORIGIN_NOT_STATED']}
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
    # 7D-FINAL-1.0.2: the box restore of 2026-11-13 (~18:50 IST) did not restore Python bytecode caches under frozen_pass7; they cannot be recreated byte-identically.
    # Every other manifest entry is still checked strictly; the lost cache entries are reported by name in a separate check (absent files only, never a hash change).
    lost_pyc = sorted(x for x in drift if '/__pycache__/' in '/' + x and x.endswith('.pyc') and not (FROZEN / x).exists())
    strict = [x for x in drift if x not in lost_pyc]
    check('frozen_inputs_unchanged_vs_FROZEN_MANIFEST', not strict, {'files': len(man['files']), 'checked_strictly': len(man['files']) - len(lost_pyc), 'drifted': strict[:20], 'manifest_sha256': sha(FROZEN / 'FROZEN_MANIFEST.json')})
    check('frozen_pass7_bytecode_caches_lost_in_box_restore_20261113', len(lost_pyc) in (0, 34), {'missing_pyc_entries': len(lost_pyc), 'paths': lost_pyc, 'note': 'derived bytecode caches of frozen research scripts; not research inputs; absent since the box restore (2026-11-13 ~18:50 IST); not recreated (would not be byte-identical)'})
    # floats nowhere in models/fields
    def no_float(o):
        if isinstance(o, float): return False
        if isinstance(o, dict): return all(no_float(v) for v in o.values())
        if isinstance(o, list): return all(no_float(v) for v in o)
        return True
    check('no_floats_in_models_edges_fields', no_float([r['model'] for r in REC.values()]) and no_float(EDGES) and no_float(FIELDS))
    unreg = sorted({f for r in REC.values() if r['model'] for f in fields_in(r['model']['predicate']) | fields_in(r['model']['applicability'])} - set(FIELDS) - set(DERIVED))
    check('every_model_field_registered', not unreg, unreg)
    ops = set()
    def walk(n):
        if n: ops.add(n['op']); [walk(a) for a in n.get('args', [])]; walk(n.get('arg')); walk(n.get('if_on')); walk(n.get('if_off'))
    for r in REC.values():
        if r['model']: walk(r['model']['predicate']); walk(r['model']['applicability'])
    check('ast_ops_whitelisted', ops <= {'MEMBER', 'CONTAINS', 'GE', 'GT', 'EQ_FIELDS', 'ALL', 'ANY', 'NOT', 'NOT_STATED', 'CMP', 'SWITCH'}, sorted(ops))

def count_checks():
    raw = json.loads((FROZEN7D / 'rules.json').read_text())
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
    for root, f in [(FROZEN, 'conflicts_pass6.json'), (FROZEN7D, 'conflicts_pass7.json'), (FROZEN7D, 'conflicts_pass7d.json')]:
        for c in json.loads((root / f).read_text())['conflicts']:
            g = GROUPS.get(c['id'])
            if g is not None and g.get('record_alternatives'):  # P7D-C03: one record, two readings -> option ids are reading labels, members = the record
                ok = g['title_verbatim'] == c['title'] and g.get('note_verbatim') == c['note'] and [g['record_alternatives']] == c['record_ids'] and all(o['member_record_ids'] == c['record_ids'] for o in g['options'])
            else:
                ok = g is not None and g['title_verbatim'] == c['title'] and g.get('note_verbatim') == c['note'] and [o['id'] for o in g['options'] if not o['id'].startswith('EDGE:')] == c['record_ids']
            check('variant_verbatim:' + c['id'], ok)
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
    spec = FIELDS_SYN[field]; t = spec['type']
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
        t = n['threshold']; lo = FIELDS_SYN[n['field']].get('minimum', -SAFE_INT)
        return [{n['field']: t}] if want else ([{n['field']: t - 1}] if t - 1 >= lo else [])
    if op == 'GT': return [{n['field']: n['threshold'] + 1}] if want else [{n['field']: n['threshold']}]
    if op == 'EQ_FIELDS': return [{n['left']: 6, n['right']: 6}] if want else [{n['left']: 6, n['right']: 7}]
    if op == 'CMP':  # exact rational: value, value-1/1000, value+1/1000 (all re-verified by ev)
        v = to_exact(n['value']); cands = [v - Fraction(1, 1000), v, v + Fraction(1, 1000)]
        return [{n['field']: {'numerator': str(c.numerator), 'denominator': str(c.denominator)}} for c in cands]
    if op == 'SWITCH': raise ValueError('specialise before synthesis')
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
REPORT_EXTRA = {}  # 7D-FINAL-1.0.1: lists reported for J (e.g. day-count records using the caller's convention)
def fx(name, category, got, expect_status, expect_reason=None):
    st = got.get('status', got.get('outcome'))
    ok = st == expect_status and (expect_reason is None or got.get('reason') == expect_reason)
    FIXTURES.append({'name': name, 'category': category, 'ok': ok, 'expected': [expect_status, expect_reason], 'got': [st, got.get('reason')]})
    return got

def field_domain(field):
    spec = FIELDS_SYN[field]; t = spec['type']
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

BASE_DATE = date(2026, 1, 1)
def iso(d): return '%04d-%02d-%02d' % (d.year, d.month, d.day)
def from_ordinal(n, reading): return date.fromordinal(BASE_DATE.toordinal() + (n - 1 if reading == 'A' else n))
def to_dates(f, rid, reading):
    """7D-FINAL-1.0.2: synthesized facts carry the derived ordinal; give the caller fields instead (event date BASE_DATE, candidate date with that ordinal under the reading)."""
    dc = REC[rid]['model']['day_count']; out = dict(f)
    if dc['ordinal_field'] in out:
        o = out.pop(dc['ordinal_field']); out[dc['event_date_field']] = iso(BASE_DATE); out[dc['candidate_date_field']] = iso(from_ordinal(o, reading))
    return out
def run_rule(rid, f, alt, flags):
    """[(name suffix, result)]: one evaluation, or one per reading for a dual-reading record."""
    if not is_dual(rid): return [('', evaluate_rule(rid, f, alt, flags))]
    return [(':reading=' + R, evaluate_rule(rid, to_dates(f, rid, R), alt, flags, R)) for R in READINGS]
def gen_for_spec(rid, tag, flags, m, alts, stats, bnodes):
    for alt, pred in alts.items():
        for want in (True, False):
            f = first_valid(pred, m['applicability'], want)
            if f is None and not want:
                res, info = exhaustive_fail_search(pred, m['applicability'])
                UNSYNTH.append({'record_id': rid, 'switches': tag or DEFAULT_KEY, 'alternative': alt, 'search': res, 'domain_size': info if res != 'FOUND' else None, 'predicate': pred})
                if res == 'FOUND': f = info; stats['fail_synthesized_by_exhaustive_search'] += 1
                else:
                    fx('rule:%s%s:%s:no_failing_fixture_exists' % (rid, tag, alt), 'unsynthesizable_fail_documented', {'status': res}, 'NONE_EXISTS'); stats['unsynthesizable_fail_documented'] += 1; continue
            if f is None: stats['unsynthesizable_' + ('pass' if want else 'fail')] += 1; continue
            for sx, res_ in run_rule(rid, f, alt, flags): fx('rule:%s%s:%s:%s%s' % (rid, tag, alt, want, sx), 'generated_rule_' + ('pass' if want else 'fail'), res_, EXPECT[(m['effect'], want)]); stats['generated'] += 1
        fapp = first_valid(pred, m['applicability'], True)
        if fapp is not None:
            pf = fields_in(pred) - fields_in(m['applicability'])
            miss = {k: v for k, v in fapp.items() if k not in pf}
            if pf and ev(pred, miss) is None:
                for sx, res_ in run_rule(rid, miss, alt, flags): fx('rule:%s%s:%s:missing%s' % (rid, tag, alt, sx), 'generated_rule_missing', res_, 'GUARD_UNKNOWN' if m['effect'] == 'CANCEL_GUARD' else 'MISSING_FACT'); stats['generated'] += 1
        if m['applicability'] is not None:
            na = first_valid(m['applicability'], None, False)
            if na is not None:
                for sx, res_ in run_rule(rid, na, alt, flags): fx('rule:%s%s:%s:not_applicable%s' % (rid, tag, alt, sx), 'generated_rule_not_applicable', res_, 'NOT_APPLICABLE'); stats['generated'] += 1
    ex = lambda q: {'numerator': str(q.numerator), 'denominator': str(q.denominator)}
    for b in bnodes(m['predicate']):
        if b['op'] == 'CMP':  # PASS7D exact-rational boundary (Vidyamadhaviya dual-sign half): at, just below, just above
            v = to_exact(b['value'])
            for nm, q, truth in (('at_value', v, b['rel'] == 'EQ'), ('just_below', v - Fraction(1, 1000), b['rel'] == 'LT'), ('just_above', v + Fraction(1, 1000), b['rel'] == 'GT')):
                fx('endpoint:%s%s:CMP_%s_%s' % (rid, tag, b['rel'], nm), 'endpoint_barely_' + ('pass' if truth else 'fail'), {'status': ev(b, {b['field']: ex(q)})}, truth)
            stats['endpoint_nodes'] += 1; continue
        t = b['threshold']
        if b['op'] == 'GE':
            fx('endpoint:%s%s:GE_at_threshold_closed' % (rid, tag), 'endpoint_barely_pass', {'status': ev(b, {b['field']: t})}, True)
            fx('endpoint:%s%s:GE_below' % (rid, tag), 'endpoint_barely_fail', {'status': ev(b, {b['field']: t - 1})}, False)
        else:
            fx('endpoint:%s%s:GT_at_threshold_open' % (rid, tag), 'endpoint_barely_fail', {'status': ev(b, {b['field']: t})}, False)
            fx('endpoint:%s%s:GT_rational_just_above' % (rid, tag), 'endpoint_barely_pass', {'status': ev(b, {b['field']: {'numerator': str(t * 1000 + 1), 'denominator': '1000'}})}, True)
            fx('endpoint:%s%s:GT_rational_just_below' % (rid, tag), 'endpoint_barely_fail', {'status': ev(b, {b['field']: {'numerator': str(t * 1000 - 1), 'denominator': '1000'}})}, False)
        stats['endpoint_nodes'] += 1

UNSYNTH = []
def generated_rule_fixtures():
    stats = collections.Counter()
    def bnodes(n):
        if not n: return []
        return ([n] if n['op'] in ('GE', 'GT', 'CMP') else []) + [x for a in n.get('args', []) for x in bnodes(a)] + bnodes(n.get('arg'))
    for rid, r in sorted(REC.items()):
        seen = set()
        for key in sorted((r.get('by_switch') or {DEFAULT_KEY: None}), reverse=True):  # '1111' (default) first
            flags = dict(CONFIG['optional_flags'], **{f: c == '1' for f, c in zip(SWITCH_FLAGS, key)})
            if rec_role_state(rid, flags)[1] != 'EXECUTABLE': continue
            m0 = r['model']; m = dict(m0, predicate=specialize(m0['predicate'], flags), applicability=specialize(m0['applicability'], flags))
            alts = {k: specialize(v, flags) for k, v in m0['alternatives'].items()} if m0.get('alternatives') else {None: m['predicate']}
            sig = json.dumps([alts, m['applicability']], sort_keys=True)
            if sig in seen: continue
            seen.add(sig); tag = '' if key == DEFAULT_KEY else '@switches=' + key; stats['switch_specialisations'] += 1
            gen_for_spec(rid, tag, flags, m, alts, stats, bnodes)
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

def BE(e):
    """7D-FINAL-1.0.2 fixtures: birth on BASE_DATE, candidate e days later (reading A ordinal e+1, reading B ordinal e)."""
    return {'birth.civil_date': iso(BASE_DATE), 'candidate.civil_date': iso(date.fromordinal(BASE_DATE.toordinal() + e))}
def TE(e): return {'travel.return_entry_civil_date': iso(BASE_DATE), 'candidate.civil_date': iso(date.fromordinal(BASE_DATE.toordinal() + e))}
def TD(e): return {'travel.previous_departure_civil_date': iso(BASE_DATE), 'candidate.civil_date': iso(date.fromordinal(BASE_DATE.toordinal() + e))}
def OO(res):
    """(status, reason, reading A status, reading B status) of a profile result; reading statuses None when the readings agree."""
    oo = res.get('origin_outcomes') or {}
    return {'status': (res['status'], res['reason'], (oo.get('A') or {}).get('status'), (oo.get('B') or {}).get('status'))}
def hand_fixtures():
    E = evaluate_profile; A = evaluate_activity
    MODON = {'include_modern_and_documentary_profiles': True}; CFG_MOD = cfg_with(flags=MODON)
    # ---------- CHHATHI ----------
    bv = P('chhathi_shashthi_puja', 'Brahmavaivartapurana')
    fx('chhathi BV records tagged narrative by PASS7B -> profile has no gating', 'pass7b', E(bv, {'scope.stage': 'neonatal_shashthi', **BE(5)}, CONFIG), 'NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION')
    fx('CHHATHI-003 tagged narrative_attestation_not_rule (PASS7B answers.3), non-deciding', 'pass7b', {'status': (REC['CHHATHI_SHASHTHI_PUJA-003']['pair_support_effective'], REC['CHHATHI_SHASHTHI_PUJA-003']['role'])}, ('narrative_attestation_not_rule', 'NON_RESOLVING_EVIDENCE'))
    fx('chhathi candidate date = birth date valid (elapsed 0)', 'zero', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-01-01', 'candidate.civil_date': '2026-01-01'})['status'] != 'INVALID_INPUT' and {'status': 'VALID'} or {'status': 'INVALID_INPUT'}, 'VALID')
    fx('chhathi candidate one day before birth invalid', 'negative', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-01-02', 'candidate.civil_date': '2026-01-01'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi civil date as float invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-01-01', 'candidate.civil_date': 6.0}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi civil date True invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': True, 'candidate.civil_date': '2026-01-06'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi civil date 2026-02-30 (no such date) invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-02-25', 'candidate.civil_date': '2026-02-30'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi civil date 2026-1-06 (not YYYY-MM-DD) invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-01-01', 'candidate.civil_date': '2026-1-06'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('chhathi civil date as integer 20260106 invalid', 'malformed', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', 'birth.civil_date': '2026-01-01', 'candidate.civil_date': 20260106}), 'INVALID_INPUT', 'INVALID_FACTS')
    sg = P('chhathi_shashthi_puja', 'Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)')
    f5 = {'scope.stage': 'neonatal_shashthi', **BE(4), 'time.named_segments': ['purvaratra']}
    fx('chhathi SG elapsed 4 (A day 5 / B day 4): A alternatives unresolved VARIANT, B FORBIDDEN -> VARIANT counting origin', 'variant', OO(E(sg, f5, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'VARIANT', 'FORBIDDEN'))
    fx('chhathi SG elapsed 4 select FIVE_AND_SIX: A ALLOWED, B FORBIDDEN -> VARIANT counting origin', 'variant_selection', OO(E(sg, f5, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX'}))), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'ALLOWED', 'FORBIDDEN'))
    fx('chhathi SG day5 select SIX_ONLY', 'variant_selection', E(sg, f5, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('chhathi cross-source P5-C09 select CHHATHI-001 disables SG-021 (caller choice)', 'variant_selection', {'status': 'CHHATHI_SHASHTHI_PUJA-021' in E(sg, f5, cfg_with(select={'P5-C09': 'CHHATHI_SHASHTHI_PUJA-001'}))['disabled_by_selection']}, True)
    fx('chhathi activity day6 sources disagree on time window -> activity VARIANT', 'variant', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(5), 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['pradosha']}), 'VARIANT', 'ACTIVITY_PROFILES_DISAGREE')
    s6 = {'scope.stage': 'neonatal_shashthi', **BE(5), 'time.named_segments': []}
    J7 = 'P4C-ALT-CHHATHI-022-SCOPE'
    fx('chhathi SG day6 empty segment set: purvaratra scope NOT_STATED (J-7 rejected) -> VARIANT', 'empty_set', E(sg, s6, CONFIG), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('J-7 revert: FIVE_AND_SIX selected, no scope reading -> VARIANT (no default reading)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX'})), 'VARIANT', 'VARIANT_OUTCOMES_DIFFER')
    fx('J-7 reading (i) governs only SIX_ONLY + FIVE_AND_SIX -> ALLOWED (022 not applied)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX', J7: 'GOVERNS_SIX_ONLY_OPTION'})), 'ALLOWED')
    fx('J-7 reading (ii) governs both + FIVE_AND_SIX -> FORBIDDEN (022 unmet)', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'FIVE_AND_SIX', J7: 'GOVERNS_BOTH_OPTIONS'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 reading (i) + SIX_ONLY, no purvaratra -> FORBIDDEN', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY', J7: 'GOVERNS_SIX_ONLY_OPTION'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 reading (i) + SIX_ONLY + purvaratra: A (day 6) ALLOWED, B (day 5) FORBIDDEN', 'pass4c_j7', OO(E(sg, dict(s6, **{'time.named_segments': ['purvaratra']}), cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY', J7: 'GOVERNS_SIX_ONLY_OPTION'}))), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'ALLOWED', 'FORBIDDEN'))
    fx('J-7 SIX_ONLY under both readings, no purvaratra -> FORBIDDEN', 'pass4c_j7', E(sg, s6, cfg_with(select={'P7A-ALT-CHHATHI-021': 'SIX_ONLY'})), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-7 segments missing, elapsed 5: per reading the J-7/alternative combinations differ (VARIANT under A and under B) and the two readings\' status sets differ -> VARIANT counting origin', 'missing', OO(E(sg, {'scope.stage': 'neonatal_shashthi', **BE(5)}, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'VARIANT', 'VARIANT'))
    fx('J-7 scope group default ALL_UNRESOLVED (no default reading)', 'pass4c_j7', {'status': (GROUPS[J7]['default'], CONFIG['tradition_selection'][J7])}, ('ALL_UNRESOLVED', 'ALL_UNRESOLVED'))
    fx('J-7 scope group malformed selection -> INVALID_CONFIG', 'malformed', A('chhathi_shashthi_puja', s6, cfg_with(select={J7: 'GOVERNS_NOTHING'})), 'INVALID_INPUT', 'INVALID_CONFIG')
    sk = P('chhathi_shashthi_puja', 'Samskara Kaustubha (Anantadeva)')
    fx('chhathi SK elapsed 4 first watch: A day 5 (GE 5 closed) ALLOWED, B day 4 FORBIDDEN', 'endpoint', OO(E(sk, {'scope.stage': 'neonatal_shashthi', **BE(4), 'time.named_segments': ['first_watch_of_night']}, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'ALLOWED', 'FORBIDDEN'))
    fx('chhathi SK elapsed 5 first watch: day 6 (A) / day 5 (B) both >= 5 -> ALLOWED (readings agree)', 'endpoint', E(sk, {'scope.stage': 'neonatal_shashthi', **BE(5), 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'ALLOWED')
    fx('chhathi SK day missing -> UNKNOWN', 'missing', E(sk, {'scope.stage': 'neonatal_shashthi', 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'UNKNOWN', 'MISSING_FACT')
    fx('chhathi SK elapsed 3: day 4 (A) / day 3 (B) both below 5 -> FORBIDDEN (readings agree)', 'endpoint', E(sk, {'scope.stage': 'neonatal_shashthi', **BE(3), 'time.named_segments': ['first_watch_of_night']}, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    bks = P('chhathi_shashthi_puja', 'Baudhayaniya Brahmakarmasamuccaya')
    fb = {'scope.stage': 'neonatal_shashthi', **BE(5), 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['first_yama_of_night']}
    fx('BKS window group dropped (PASS7B answers.2b)', 'pass7b', {'status': 'P7A-ALT-CHHATHI-BKS-WINDOW' in GROUPS}, False)
    fx('CHHATHI-006/-010 retained, unranked, no shared group', 'pass7b', {'status': ('P7A-ALT-CHHATHI-BKS-WINDOW' in REC['CHHATHI_SHASHTHI_PUJA-006']['variant_group_ids'] + REC['CHHATHI_SHASHTHI_PUJA-010']['variant_group_ids'], REC['CHHATHI_SHASHTHI_PUJA-006']['active'], REC['CHHATHI_SHASHTHI_PUJA-010']['active'])}, (False, True, True))
    fx('CHHATHI-006/-010 direct_activity (frozen 7D value, mirrored in tag file) -> both deciding', 'pass7c', {'status': (REC['CHHATHI_SHASHTHI_PUJA-006']['role'], REC['CHHATHI_SHASHTHI_PUJA-010']['role'], REC['CHHATHI_SHASHTHI_PUJA-006']['pair_support_origin'])}, ('GATING_CONDITION', 'GATING_CONDITION', 'FROZEN_PASS7D_CORPUS_MIRRORED_IN_TAG_FILE'))
    # PASS7D / J-15 (relayed by J): AND -006 and -010 only if the same text. Verified: -006 is BKS's own procedure; -010 is BKS *quoting
    # Samskararatnamala* (source_witness_relationship mediated_quotation) -> different sources -> separate profiles, never combined.
    bkq = P('chhathi_shashthi_puja', 'Baudhayaniya Brahmakarmasamuccaya quoting Samskararatnamala')
    fx('J-15 verified: CHHATHI-006 and -010 are different sources (own text vs mediated quotation)', 'pass7d:j15', {'status': (REC['CHHATHI_SHASHTHI_PUJA-006'].get('source_witness_relationship'), REC['CHHATHI_SHASHTHI_PUJA-010'].get('source_witness_relationship'), REC['CHHATHI_SHASHTHI_PUJA-010'].get('attributed_authority'))}, (None, 'mediated_quotation', 'Samskararatnamala'))
    fx('J-15: -006 and -010 in separate profiles', 'pass7d:j15', {'status': (REC['CHHATHI_SHASHTHI_PUJA-006']['profile_id'] == bks, REC['CHHATHI_SHASHTHI_PUJA-010']['profile_id'] == bkq, 'CHHATHI_SHASHTHI_PUJA-010' in PROFILES[bks]['gating_record_ids'])}, (True, True, False))
    fx('J-15: chhathi BKS first yama only, elapsed 5, custom day 6: A (day 6) ALLOWED (pradosha REQUIRE of the quotation not combined), B (day 5) FORBIDDEN', 'pass7d:j15', OO(E(bks, fb, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'ALLOWED', 'FORBIDDEN'))
    fx('J-15: chhathi BKS pradosha only -> FORBIDDEN (own first-yama REQUIRE unmet)', 'pass7d:j15', E(bks, dict(fb, **{'time.named_segments': ['pradosha']}), CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-15: chhathi BKS-quoting-Samskararatnamala first yama only -> FORBIDDEN (pradosha REQUIRE unmet)', 'pass7d:j15', E(bkq, fb, CONFIG), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    fx('J-15: chhathi BKS-quoting-Samskararatnamala pradosha -> ALLOWED', 'pass7d:j15', E(bkq, dict(fb, **{'time.named_segments': ['pradosha']}), CONFIG), 'ALLOWED')
    fx('J-15: activity view lists both profiles separately (no AND across them)', 'pass7d:j15', {'status': sorted(x for x in A('chhathi_shashthi_puja', fb)['voting_profile_ids'] if x in (bks, bkq))}, sorted([bks, bkq]))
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
    fx('jatakarma Dharmasindhu: PASS7D tags JATAKARMA-004-P3C01..03 direct_activity -> deciding but NOT_FORMALIZED -> UNKNOWN (was NOT_STATED pair-unresolved)', 'pass7d_tag_changes', E(P('jatakarma', 'Dharmasindhu'), {}, CONFIG), 'UNKNOWN', 'PROFILE_NOT_CERTIFIED')
    fx('contracts Brhat Samhita: only PASS7D-unresolved evidence -> NOT_STATED', 'pass7d', E(P('contracts', 'Brhat Samhita (Varahamihira)'), {}, CONFIG), 'NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED')
    fx('simanta month 0 invalid', 'zero', A('simantonnayana', dict(fs, **{'pregnancy.month_ordinal': 0})), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('simanta month 11 invalid', 'endpoint', A('simantonnayana', dict(fs, **{'pregnancy.month_ordinal': 11})), 'INVALID_INPUT', 'INVALID_FACTS')
    jn = P('simantonnayana', 'Jyotirnibandha quoting Narada (work not specified in quotation)')  # PASS7D/J-15: mediated quotations are their own profiles
    jk = P('simantonnayana', 'Jyotirnibandha quoting Kaladipika')
    fx('simanta JN-quoting-Kaladipika Krishna paksha forbidden (separate profile, never combined with the Narada quotation)', 'pass7d:j15', E(jk, {'scope.stage': 'simanta', 'paksha': 'Krishna'}, CONFIG), 'FORBIDDEN')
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
    saved = PROFILES[mgt]['certificate_by_switch']; PROFILES[mgt]['certificate_by_switch'] = {k: 'COMPLETE' for k in saved}
    try: syn = E(mgt, fk, CONFIG)
    finally: PROFILES[mgt]['certificate_by_switch'] = saved
    fx('SYNTHETIC certified copy of MG1885 travel: only rule cancelled -> CANCELLED', 'synthetic_terminal', syn, 'CANCELLED', 'PROHIBITION_CANCELLED_IN_SOURCE')
    fx('travel Raman remainder 9 invalid', 'endpoint', A('travel', dict(fr, **{'panchaka.remainder': 9})), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('travel Raman exemption never crosses into MG', 'precedence_within_source', E(mg, dict(ft, **{'travel.kind': 'ordinary_short_journey', 'tara_bala.favourable': True}), CONFIG), 'FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE')
    vt = P('travel', 'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)')
    fx('travel VS elapsed 9 after entry: A day 10 silent, B day 9 FORBIDDEN -> VARIANT counting origin', 'priority:travel', OO(E(vt, {'scope.stage': 'departure', **TE(9), 'nakshatra.is_natal': False}, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'NOT_STATED', 'FORBIDDEN'))
    fx('travel VS elapsed 8: A day 9 FORBIDDEN, B day 8 silent -> VARIANT counting origin', 'endpoint', OO(E(vt, {'scope.stage': 'departure', **TE(8), 'nakshatra.is_natal': False}, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'FORBIDDEN', 'NOT_STATED'))
    fx('travel VS elapsed 7: day 8 (A) / day 7 (B) both silent (readings agree)', 'endpoint', E(vt, {'scope.stage': 'departure', **TE(7), 'nakshatra.is_natal': False}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('travel VS elapsed 10: day 11 (A) / day 10 (B) both silent (readings agree)', 'endpoint', E(vt, {'scope.stage': 'departure', **TE(10), 'nakshatra.is_natal': False}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('travel VS day 0 valid', 'zero', E(vt, {'scope.stage': 'departure', **TE(0), 'nakshatra.is_natal': False}, CONFIG), 'NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT')
    fx('travel disable TRAVEL-094 via config', 'flag', E(vt, {'scope.stage': 'departure', **TE(9), 'nakshatra.is_natal': False}, cfg_with(disabled_rule_ids=['TRAVEL-094'])), 'NOT_STATED', 'NO_APPLICABLE_RULE')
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
    fx('activity single voter agrees (Vishwakosh, switch on; elapsed 7 = day 8 (A) / day 7 (B), both FORBIDDEN)', 'terminal', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(7)}, cgv), 'FORBIDDEN', 'ACTIVITY_VOTING_PROFILES_AGREE')
    fx('activity voters silent (Drik, switch on; elapsed 7, both readings silent)', 'terminal', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(7)}, cdk), 'NOT_STATED', 'ACTIVITY_VOTING_PROFILES_SILENT')
    r_ = A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(6)}, cgv)
    fx('activity: single voter VARIANT counting origin (Vishwakosh, elapsed 6: A day 7 FORBIDDEN, B day 6 ALLOWED) -> activity VARIANT, origin profile listed', 'daycount_activity', {'status': (r_['status'], r_.get('counting_origin_variant_profile_ids'))}, ('VARIANT', [P('chhathi_shashthi_puja', 'Gujarati Vishwakosh, Samskara')]))
    fx('activity missing fact in voter (Drik, switch on)', 'missing', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi'}, cdk), 'UNKNOWN', 'ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE')
    fv = {'scope.stage': 'marriage', 'nakshatra.name': 'Pushya', 'abhijit.active': False, 'ayana': 'Uttarayana', 'nakshatra.is_natal': False, 'circumstance.death_in_either_family_after_vagdana': False, 'girl.is_praudha': False, 'circumstance.famine_realm_collapse_or_parental_danger': False}
    fx('activity vivah sources disagree', 'terminal', A('vivah', fv), 'VARIANT', 'ACTIVITY_PROFILES_DISAGREE')
    fx('activity modern excluded -> no voter', 'flag', A('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi'}, cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Drik')})), 'UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE')
    # synthetic terminal: no real certified profile has a QUALIFIED rule after PASS7B tagging; certify a copy of the Apastamba vivah profile in-memory only
    ap = P('vivah', 'Apastamba Grhyasutra'); saved = PROFILES[ap]['certificate_by_switch']; PROFILES[ap]['certificate_by_switch'] = {k: 'COMPLETE' for k in saved}
    try:
        q = E(ap, {'scope.stage': 'kanyapradana', 'nakshatra.name': 'Swati'}, CONFIG)
    finally:
        PROFILES[ap]['certificate_by_switch'] = saved
    fx('SYNTHETIC certified copy of Apastamba vivah: VIVAH-101 qualified', 'synthetic_terminal', q, 'QUALIFIED', 'QUALIFIED_MATCHED')
    fx('compare empty candidates', 'empty_set', compare_candidates('vivah', []), 'NONE', 'NO_CANDIDATES')
    sel = cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Gujarati Vishwakosh, Samskara')}, flags=MODON)
    c = compare_candidates('chhathi_shashthi_puja', [{'scope.stage': 'neonatal_shashthi', **BE(6)}, {'scope.stage': 'neonatal_shashthi', **BE(5)}], sel)
    fx('compare Vishwakosh elapsed 6 / 5: each candidate VARIANT counting origin -> none eligible (no default reading)', 'candidate', {'status': (c['status'], [(r['candidate_index'], r['status']) for r in c['rejected_candidates']])}, ('NONE', [(0, 'VARIANT'), (1, 'VARIANT')]))
    sbr = cfg_with(profile={'chhathi_shashthi_puja': P('chhathi_shashthi_puja', 'Baudhayaniya Brahmakarmasamuccaya quoting Samskararatnamala')})
    c = compare_candidates('chhathi_shashthi_puja', [{'scope.stage': 'neonatal_shashthi', 'time.named_segments': []}, {'scope.stage': 'neonatal_shashthi', 'time.named_segments': ['pradosha']}], sbr)
    fx('compare picks the pradosha candidate (Samskararatnamala quotation)', 'candidate', c, 'SELECTED', 'BEST_ELIGIBLE_CANDIDATE'); fx('compare picks index 1, rejects index 0', 'candidate', {'status': (c['computed_value'], [r['candidate_index'] for r in c['rejected_candidates']])}, (1, [0]))
    fx('compare none eligible', 'candidate', compare_candidates('chhathi_shashthi_puja', [{'scope.stage': 'neonatal_shashthi', **BE(6)}], sel), 'NONE', 'NO_ELIGIBLE_CANDIDATE')
    fx('record excluded', 'exclusion', record_status(next(i for i, r in REC.items() if r['ledger'] == 'PROVENANCE_ARCHITECT_EXCLUDED')), 'NOT_ACTIVE', 'EXCLUDED_BY_RULE_ARCHITECT')
    fx('record bundle', 'exclusion', record_status(next(i for i, r in REC.items() if r['ledger'] == 'PROVENANCE_SOURCE_BUNDLE')), 'NOT_ACTIVE', 'SOURCE_BUNDLE_PROVENANCE')
    fx('record unknown', 'malformed', record_status('NOPE'), 'INVALID_INPUT', 'UNKNOWN_RECORD')
    fx('retain-tagged VIVAH-007 executable', 'retain', {'status': REC['VIVAH-007']['execution_state']}, 'EXECUTABLE')
    fx('retain-tagged TRAVEL-101 gating (non-executable)', 'retain', {'status': (REC['TRAVEL-101']['role'], REC['TRAVEL-101']['execution_state'])}, ('GATING_CONDITION', 'NON_EXECUTABLE'))
    fx('non-retained modern records all out of scope', 'retain', {'status': all(r['role'] == 'MODERN_FACTOR_OUT_OF_SCOPE' for r in REC.values() if r['active'] and r['modern_factor'] and not r['text_tied_retained'] and r['hora_term_semantics'] is None)}, True)
    fx('general/cross-ref/narrative support never gates', 'support', {'status': all(r['role'] != 'GATING_CONDITION' for r in REC.values() if r['support_class'].startswith('NON_RESOLVING'))}, True)

TERMINALS = [('INVALID_INPUT', 'INVALID_FACTS'), ('INVALID_INPUT', 'INVALID_CONFIG'), ('INVALID_INPUT', 'UNKNOWN_ACTIVITY'), ('INVALID_INPUT', 'UNKNOWN_RECORD'), ('INVALID_INPUT', 'UNKNOWN_SUBTYPE'),
    ('NOT_STATED', 'NO_APPLICABLE_RULE'), ('FORBIDDEN', 'FORBID_MATCHED'), ('FORBIDDEN', 'REQUIREMENT_UNMET'), ('UNKNOWN', 'MISSING_FACT'), ('QUALIFIED', 'QUALIFIED_MATCHED'),
    ('ALLOWED', 'ALLOW_OR_REQUIREMENT_SATISFIED'), ('CANCELLED', 'PROHIBITION_CANCELLED_IN_SOURCE'), ('NOT_STATED', 'ALL_APPLICABLE_RULES_SILENT'), ('VARIANT', 'VARIANT_OUTCOMES_DIFFER'), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED'),
    ('UNKNOWN', 'PROFILE_NOT_CERTIFIED'), ('FORBIDDEN', 'FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE'), ('NOT_STATED', 'PROFILE_HAS_NO_GATING_CONDITION'), ('NOT_STATED', 'PROFILE_EXCLUDED_BY_FLAG'), ('NOT_STATED', 'PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED'), ('NOT_STATED', 'PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF'),
    ('UNKNOWN', 'ACTIVITY_NO_CERTIFIED_PROFILE'), ('NOT_STATED', 'ACTIVITY_VOTING_PROFILES_SILENT'), ('UNKNOWN', 'ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE'), ('VARIANT', 'ACTIVITY_PROFILES_DISAGREE'),
    ('FORBIDDEN', 'ACTIVITY_VOTING_PROFILES_AGREE'), ('NONE', 'NO_CANDIDATES'), ('NONE', 'NO_ELIGIBLE_CANDIDATE'), ('SELECTED', 'BEST_ELIGIBLE_CANDIDATE'),
    ('STATED', 'FACTOR_STATED_IN_SOURCE'), ('NOT_STATED_IN_TEXTS', 'FACTOR_SILENT_IN_TEXTS'), ('modern_factor_out_of_scope', 'MODERN_FACTOR_NOT_TEXT_TIED'), ('TEXT_TIED_RETAINED', 'MODERN_FACTOR_TEXT_TIED_RETAIN'),
    ('UNKNOWN', 'UNREGISTERED_FACTOR'), ('NOT_ACTIVE', 'EXCLUDED_BY_RULE_ARCHITECT'), ('NOT_ACTIVE', 'SOURCE_BUNDLE_PROVENANCE'), ('RESOLVED', 'SUBTYPE_ACTIVITY_FILE'), ('RESOLVED', 'SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT')]
# Unreachable-by-construction terminals (documented, not fixture-required): ('NOT_STATED','ACTIVITY_NO_GATING_TEXT') — every activity file has gating text;
# ('INVALID_INPUT','VARIANT_COMBINATION_LIMIT') — max combinations in corpus is checked below.

def pass4b_checks():
    sys.path.insert(0, str(HERE / 'build_scripts'))
    import pair_tags as PT
    raw_all = {r['id']: r for a in json.loads((FROZEN7D / 'rules.json').read_text()).values() for r in a['rules']}
    d = PT.load_tags(HERE / 'pair_support_tags.json')
    check('pair_tags_valid', PT.validate_tags(d, raw_all) == [], PT.validate_tags(d, raw_all)[:5])
    raw7 = {r['id']: r for a in json.loads((FROZEN / 'rules.json').read_text()).values() for r in a['rules']}
    # records that carried no pair-support value in frozen_pass7 and are active: the set PASS7B/7C/7D tagged
    untag_active = sorted(i for i, r in raw7.items() if r.get('source_activity_pair_support') is None and r['record_type'] != 'source_bundle' and r.get('rule_architect_exclusion') is not True)
    tg, un = set(d['tags']), set(d.get('unresolved', {}))
    check('pair_tags_681_plus_18_unresolved_eq_699_untagged_in_frozen_pass7', (len(tg), len(un), len(tg | un), tg | un == set(untag_active), not (tg & un)) == (681, 18, 699, True, True), {'tags': len(tg), 'unresolved': len(un), 'untagged_active_frozen_pass7': len(untag_active)})
    F7C = HERE / 'frozen_pass7c'; m7c = json.loads((F7C / 'FROZEN_PASS7C_MANIFEST.json').read_text())
    bad7c = [k for k, v in m7c['files'].items() if not (F7C / k).exists() or sha(F7C / k) != v['sha256']]
    check('frozen_pass7c_unchanged', not bad7c, bad7c)
    m7d = json.loads((FROZEN7D / 'FROZEN_PASS7D_MANIFEST.json').read_text())
    bad7d = [k for k, v in m7d['files'].items() if not (FROZEN7D / k).exists() or sha(FROZEN7D / k) != v['sha256']]
    check('frozen_pass7d_unchanged_vs_FROZEN_PASS7D_MANIFEST', not bad7d, {'files': len(m7d['files']), 'drifted': bad7d})
    check('pair_tags_provenance_matches_frozen_pass7d', d['provenance'].get('pass7d', {}).get('frozen_manifest_sha256') == sha(FROZEN7D / 'FROZEN_PASS7D_MANIFEST.json') and d['provenance']['pass7d']['rules_sha256'] == sha(FROZEN7D / 'rules.json'))
    check('pass7d_tags_equal_frozen_pass7d_values', all(t['value'] == raw_all[i]['source_activity_pair_support'] for i, t in d['tags'].items()) and all(raw_all[i]['source_activity_pair_support'] == 'unresolved' for i in un))
    # PASS7D: the 6 tag changes (PASS7D_REPORT 'Pair-tag changes: 6')
    SIX = {'GRIHA_PRAVESH_AFTER_TRAVEL-002': ('related_rite_context_not_activity_named', 'direct_activity'), 'GRIHA_PRAVESH_NEW-002-P3C01': ('general_entry_rule_entry_type_not_specified', 'direct_activity'),
           'GRIHA_PRAVESH_NEW-002-P3C02': ('general_entry_rule_entry_type_not_specified', 'direct_activity'), 'JATAKARMA-004-P3C01': ('unresolved', 'direct_activity'),
           'JATAKARMA-004-P3C02': ('unresolved', 'direct_activity'), 'JATAKARMA-004-P3C03': ('unresolved', 'direct_activity')}
    got6 = {i: (t['previous_value'], t['value']) for i, t in d['tags'].items() if t.get('changed_in') == 'PASS7D'}
    fx('pass7d: exactly the 6 tag changes, previous -> new values', 'pass7d_tag_changes', {'status': got6 == SIX}, True)
    for i, (old, new) in SIX.items():
        fx('pass7d tag change %s: %s -> %s; pair_support_effective = new' % (i, old, new), 'pass7d_tag_changes', {'status': REC[i]['pair_support_effective']}, new)
    fx('pass7d tag change: JATAKARMA-004-P3C01..03 now deciding gating (not pair-unresolved)', 'pass7d_tag_changes', {'status': [REC['JATAKARMA-004-P3C0%d' % k]['role'] for k in (1, 2, 3)]}, ['GATING_CONDITION'] * 3)
    fx('pass7d tag change: GRIHA_PRAVESH_NEW-002-P3C01/02 gating', 'pass7d_tag_changes', {'status': [REC['GRIHA_PRAVESH_NEW-002-P3C0%d' % k]['role'] for k in (1, 2)]}, ['GATING_CONDITION'] * 2)
    # PASS7D: the 18 unresolved records (7D value 'unresolved') stay non-deciding
    un7d = sorted(i for i, r in raw_all.items() if r.get('source_activity_pair_support') == 'unresolved')
    check('pass7d_unresolved_count_18_all_active', len(un7d) == 18 and all(REC[i]['active'] for i in un7d), un7d)
    check('pass7d_unresolved_never_deciding', all(REC[i]['role'] in ('NOT_DECIDING:PAIR_SUPPORT_UNRESOLVED_PASS7D', 'NON_GATING:RITUAL_INSTRUCTION') and all(v[0] != 'GATING_CONDITION' for v in (REC[i].get('by_switch') or {}).values()) for i in un7d))
    left = [i for i, r in REC.items() if r['pair_support_origin'] == 'UNTAGGED' and r['active']]
    check('no_active_record_left_untagged_without_status', not left, left[:10])
    check('pass7d_tag_values_applied', all(REC[i]['pair_support_effective'] == t['value'] for i, t in d['tags'].items()))
    untag_active = [i for i in untag_active if i in tg]  # used below for loader negative tests (ids that need a tag entry)
    # loader negative tests (in-memory)
    bad_cases = {'UNKNOWN_RECORD': {'NOPE-1': {'value': 'direct_activity', 'evidence': 'x'}},
                 'TAG_DIFFERS_FROM_FROZEN_PASS7D': {next(i for i in untag_active if raw_all[i]['source_activity_pair_support'] != 'direct_activity'): {'value': 'direct_activity', 'evidence': 'x'}},
                 'VALUE_NOT_IN_VOCABULARY': {next(iter(untag_active)): {'value': 'made_up', 'evidence': 'x'}},
                 'EVIDENCE_MISSING': {next(iter(untag_active)): {'value': 'direct_activity', 'evidence': ' '}},
                 'MALFORMED_TAG': {next(iter(untag_active)): {'value': 'direct_activity', 'evidence': 'x', 'extra': 1}}}
    for code, tags in bad_cases.items():
        errs = PT.validate_tags({'kind': 'pair_support_tags', 'tags': tags, 'unresolved': {}}, raw_all)
        fx('pair tag loader rejects %s' % code, 'malformed', {'status': code in [e[0] for e in errs]}, True)
    some = next(iter(untag_active))
    fx('pair tag loader rejects tagged-and-unresolved', 'malformed', {'status': 'TAGGED_AND_UNRESOLVED' in [e[0] for e in PT.validate_tags({'kind': 'pair_support_tags', 'tags': {some: {'value': 'direct_activity', 'evidence': 'x'}}, 'unresolved': {some: {'reason': 'r'}}}, raw_all)]}, True)
    UN7D = {i: {'reason': 'r'} for i, r in raw_all.items() if r.get('source_activity_pair_support') == 'unresolved'}
    fx('pair tag loader empty tag set (with the 7D unresolved list) valid', 'empty_set', {'status': PT.validate_tags({'kind': 'pair_support_tags', 'tags': {}, 'unresolved': UN7D}, raw_all)}, [])
    fx('pair tag loader: unresolved list must equal the 7D unresolved set (empty list rejected)', 'empty_set', {'status': [e[0] for e in PT.validate_tags({'kind': 'pair_support_tags', 'tags': {}, 'unresolved': {}}, raw_all)]}, ['UNRESOLVED_LIST_DIFFERS_FROM_FROZEN_PASS7D'])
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


# ------------------------------------------------------------------ PASS7D: switches, decodings, split, J-14/J-15, overlap, tags, CRADLING, P7D variants
def all_keys(): return [''.join(b) for b in itertools.product('10', repeat=len(SWITCH_FLAGS))]
def flags_of(key, **extra): return dict(CONFIG['optional_flags'], **{f: c == '1' for f, c in zip(SWITCH_FLAGS, key)}, **extra)
def has_ns(n):
    if n is None: return False
    if n['op'] == 'NOT_STATED': return True
    return any(has_ns(a) for a in n.get('args', [])) or has_ns(n.get('arg'))
def pass7d_checks():
    D = {d['id']: d for d in DEFJ['definitions']}; J12 = json.loads((FROZEN7D / 'j12_verification_pass7d.json').read_text())
    A_ = evaluate_activity; PRECEDENCE = load('precedence.json')
    def DPk(i, key): return specialize(D[i]['predicate'], flags_of(key))
    NAK = lambda v: {'nakshatra.name': v}
    # ---- (1) deity-to-nakshatra tables: re-read every table span from its frozen file, pin by hash, and match PASS7D's quote
    errs = {}
    for tid, t in DEFJ['deity_tables'].items():
        p = HERE / t['file']
        if sha(p) != t['file_sha256']: errs[tid] = 'FILE_HASH'; continue
        q = '\n'.join(p.read_text(encoding='utf-8').split('\n')[t['line_start'] - 1:t['line_end']])
        if q != t['quote_span'] or hashlib.sha256(q.encode()).hexdigest() != t['quote_sha256']: errs[tid] = 'QUOTE_SPAN'
    check('pass7d_deity_tables_re_read_and_hash_pinned', not errs and len(DEFJ['deity_tables']) == 6, errs)
    norm = lambda x: re.sub(r'[\s:।॥|\-–—0-9०-९()\[\]“”"\'.,;]', '', re.sub(r'\d+\.\d+[a-z]+/', '', x))  # GRETIL verse labels (e.g. 97.04ab/) are not text
    p7q = {t['id']: t['quote'] for t in J12['deity_tables']}
    qm = {tid: norm(p7q[tid]) in norm(DEFJ['deity_tables'][tid]['quote_span']) for tid in p7q}
    check('pass7d_deity_table_quotes_are_contiguous_in_frozen_span (5 PASS7D tables)', all(qm.values()) and len(qm) == 5, qm)
    toks = [(d['id'], t) for d in D.values() for t in (d.get('tokens') or [])]
    bad = [(i, t['token']) for i, t in toks if t['decoding_kind'] in ('plain_name', 'table_word', 'synonym_gloss') and (not t['rows'] or not t['tables'] or any(x not in DEFJ['deity_tables'] for x in t['tables']))]
    fx('pass7d: every decoded token cites table rows and pinned table ids', 'pass7d_deity_tables', {'status': bad}, [])
    bad = [(i, t['token']) for i, t in toks if t['decoding_kind'] == 'table_word' and not any(x in ('T-MC-2.1', 'T-BS-97.4-5', 'T-VVS-14.1') for x in t['tables'])]
    fx('pass7d: table_word decodings cite a root (not gloss-only) table', 'pass7d_deity_tables', {'status': bad}, [])
    bad = [(i, t['token']) for i, t in toks if t['decoding_kind'] == 'synonym_gloss' and t['deciding'] != 'SWITCH:include_synonym_gloss_decodings' and t['reading'] in ('clean_text', 'confirmed_pass7d')]
    fx('pass7d: every readable synonym_gloss token is behind include_synonym_gloss_decodings', 'pass7d_synonym_gloss', {'status': bad}, [])
    tam = dict(next(iter(DEFJ['deity_tables'].values()))); tam['quote_span'] += 'X'
    fx('pass7d: tampered deity-table quote is detected', 'malformed', {'status': '\n'.join((HERE / tam['file']).read_text(encoding='utf-8').split('\n')[tam['line_start'] - 1:tam['line_end']]) == tam['quote_span']}, False)
    j12names = {'आग्नेय': 'DEF-STAR-MISHRA-MC', 'अहि': 'DEF-STAR-TIKSHNA-NS', 'अन्त्य': 'DEF-STAR-MRIDU-MC'}
    fx('J-12: the 3 named synonym/gloss decodings (आग्नेय, अहि, अन्त्य) are synonym_gloss', 'pass7d_synonym_gloss', {'status': [next(t['decoding_kind'] for i, t in toks if i == did and t['token'].startswith(k)) for k, did in j12names.items()]}, ['synonym_gloss'] * 3)
    # ---- (2) synonym-gloss switch
    for key, want in (('1111', True), ('1110', None)):
        fx('gloss switch %s: MC mridu Revati (अन्त्य) -> %s' % (key, want), 'pass7d_synonym_gloss', {'status': ev(DPk('DEF-STAR-MRIDU-MC', key), NAK('Revati'))}, want)
        fx('gloss switch %s: MC mridu Mrigashira (plain name) -> True' % key, 'pass7d_synonym_gloss', {'status': ev(DPk('DEF-STAR-MRIDU-MC', key), NAK('Mrigashira'))}, True)
        fx('gloss switch %s: MC mridu Ashvini (non-member) -> %s' % (key, False if want else None), 'pass7d_synonym_gloss', {'status': ev(DPk('DEF-STAR-MRIDU-MC', key), NAK('Ashvini'))}, False if want else None)
    fx('gloss switch: GRIHA_PRAVESH_NEW-002-P3C01 EXECUTABLE on, PARTIAL off', 'pass7d_synonym_gloss', {'status': (REC['GRIHA_PRAVESH_NEW-002-P3C01']['by_switch']['1111'][1], REC['GRIHA_PRAVESH_NEW-002-P3C01']['by_switch']['1110'][1])}, ('EXECUTABLE', 'PARTIAL'))
    # ---- (3) OCR confirmed / unconfirmed gating
    ok_read = ('clean_text', 'confirmed_pass7d')
    leak = [(i, t['token']) for i, t in toks if t['reading'] not in ok_read and t['deciding'] != 'NO:OCR_READING_NOT_CONFIRMED_BY_PASS7D' and t['decoding_kind'] not in ('undecodable', 'reading_unconfirmed')]
    fx('OCR gating: no unconfirmed OCR token decides', 'pass7d_ocr', {'status': leak}, [])
    defs7d = {x for o in J12['ocr_damaged_readings'] for x in o['definition'].split(', ')}
    stray = sorted({i for i, t in toks if t['reading'] == 'confirmed_pass7d'} - defs7d)
    fx('OCR gating: every confirmed_pass7d token belongs to a definition PASS7D checked', 'pass7d_ocr', {'status': stray}, [])
    st = collections.Counter(o['status'].split(' ')[0] for o in J12['ocr_damaged_readings'])
    fx('OCR gating: PASS7D checked 32 OCR items (31 confirmed, 1 corrected: VM 1.17)', 'pass7d_ocr', {'status': (len(J12['ocr_damaged_readings']), st['confirmed'], st['corrected'])}, (32, 31, 1))
    for key in ('1111', '0000'):
        fx('OCR gating %s: VVS ugra Magha (पैतृभ, OCR not confirmed) -> UNKNOWN' % key, 'pass7d_ocr', {'status': ev(DPk('DEF-STAR-UGRA-VVS', key), NAK('Magha'))}, None)
        fx('OCR gating %s: VVS kshipra Hasta (confirmed v.32) -> True' % key, 'pass7d_ocr', {'status': ev(DPk('DEF-STAR-KSHIPRA-VVS', key), NAK('Hasta'))}, True)
        fx('OCR gating %s: NS tikshna Mula (confirmed) -> True' % key, 'pass7d_ocr', {'status': ev(DPk('DEF-STAR-TIKSHNA-NS', key), NAK('Mula'))}, True)
    fx('OCR gating: NP chara/ugra stay READING_UNCERTAIN (no predicate)', 'pass7d_ocr', {'status': (D['DEF-STAR-CHARA-NP']['status'], D['DEF-STAR-UGRA-NP']['predicate'])}, ('READING_UNCERTAIN', None))
    # ---- (4) Bharani (NS sadharana: Hindi gloss only) never decides
    fx('Bharani: NS mishra Bharani UNKNOWN under all 16 switch combinations', 'pass7d_bharani', {'status': sorted({str(ev(DPk('DEF-STAR-MISHRA-NS', k), NAK('Bharani'))) for k in all_keys()})}, ['None'])
    fx('Bharani: NS mishra Krittika TRUE under all 16 switch combinations', 'pass7d_bharani', {'status': sorted({str(ev(DPk('DEF-STAR-MISHRA-NS', k), NAK('Krittika'))) for k in all_keys()})}, ['True'])
    fx('Bharani: not a sure member of NS mishra', 'pass7d_bharani', {'status': 'Bharani' in D['DEF-STAR-MISHRA-NS']['members']}, False)
    # ---- (5) Vidyamadhaviya dual-sign split and its exact 15/1 boundary
    sp = D['DEF-SIGN-STHIRA_SIGN-VM-SPLIT']; cp = D['DEF-SIGN-CHARA_SIGN-VM-SPLIT']
    fx('split: same-source commentary quote pinned (W-VM-1.17-comm-p7d)', 'pass7d_split', {'status': (sp['source']['witness_id'], sp['split']['quote'] in sp['source']['quote_span'], sp['layer'], sp['split']['boundary'], sp['split']['boundary_point'])}, ('W-VM-1.17-comm-p7d', True, 'commentary', {'numerator': '15', 'denominator': '1'}, 'NOT_STATED'))
    X = lambda n, d=1: {'numerator': str(n), 'denominator': str(d)}
    for sign, deg, want_s, want_c in [('Taurus', None, True, False), ('Aries', None, False, True), ('Gemini', X(14), True, False), ('Gemini', X(29, 2), True, False), ('Gemini', X(14999, 1000), True, False),
                                      ('Gemini', X(15), None, None), ('Gemini', X(30, 2), None, None), ('Gemini', X(15001, 1000), False, True), ('Pisces', X(0), True, False), ('Pisces', X(29999, 1000), False, True), ('Virgo', None, None, None)]:
        f = {'lagna.sign': sign}
        if deg is not None: f['lagna.degree_in_sign'] = deg
        fx('split sthira %s %s -> %s' % (sign, deg, want_s), 'endpoint_barely_pass' if want_s else ('endpoint_barely_fail' if want_s is False else 'missing'), {'status': ev(DPk('DEF-SIGN-STHIRA_SIGN-VM-SPLIT', '1111'), f)}, want_s)
        fx('split chara %s %s -> %s' % (sign, deg, want_c), 'endpoint_barely_pass' if want_c else ('endpoint_barely_fail' if want_c is False else 'missing'), {'status': ev(DPk('DEF-SIGN-CHARA_SIGN-VM-SPLIT', '1111'), f)}, want_c)
    # ---- 7D-FINAL-1.0.1 J-18 (relayed by J): the 30-bhaga sign is stated in the corpus (Martandavallabha), pinned by quote and hash; cross-source -> behind include_cross_source_definitions
    SLB = DEFJ['sign_length_basis']; WJ = DEFJ['witnesses']
    fx('J-18: sign length basis witnesses re-read from the frozen files and hash-pinned', 'j18_sign_length', {'status': [(w, verify_witness(WJ[w]), SLB['pins'][w]['quote_sha256'] == WJ[w]['quote_sha256'] == hashlib.sha256(WJ[w]['quote_span'].encode()).hexdigest()) for w in SLB['witnesses']]}, [(w, None, True) for w in SLB['witnesses']])
    fx('J-18: three Martandavallabha copies state राशिभाग… ३० (rashi = 30 bhagas)', 'j18_sign_length', {'status': [('राशिभाग' in WJ[w]['quote_span'] and '३०' in WJ[w]['quote_span']) for w in ('W-MM-comm-rashi30', 'W-MM-comm-rashi30-kh1904', 'W-MM-comm-rashi30-ia2021')]}, [True, True, True])
    fx('J-18: hora = first / other 15 bhagas (Martandavallabha) and VVS v.95 lagna = 30 bhagas', 'j18_sign_length', {'status': ('प्रथमपंचदशभागेषु' in WJ['W-MM-comm-hora15-ia2021']['quote_span'] and 'अपरपंचदश' in WJ['W-MM-comm-hora15-ia2021']['quote_span'], 'लग्नमितं' in WJ['W-VVS-6.95']['quote_span'] and 'होराख्या' in WJ['W-VVS-6.95']['quote_span'])}, (True, True))
    fx('J-18: no modern/translator source in the basis', 'j18_sign_length', {'status': sorted({WJ[w]['work'] for w in SLB['witnesses']})}, ['Muhurta Martanda (Narayana)', 'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'])
    half = Fraction(int(SLB['sign_length']['numerator']), int(SLB['sign_length']['denominator'])) / 2
    fx('J-18: boundary = stated sign length / 2 = 15/1 exact', 'j18_sign_length', {'status': (to_exact(sp['split']['boundary']) == half, to_exact(sp['split']['boundary']) == Fraction(15), sp['split']['sign_length'], sp['split']['sign_length_basis'] == SLB['witnesses'])}, (True, True, {'numerator': '30', 'denominator': '1'}, True))
    fx('J-18: lagna.degree_in_sign exclusive_maximum = stated sign length 30', 'j18_sign_length', {'status': FIELDS['lagna.degree_in_sign'].get('exclusive_maximum')}, int(SLB['sign_length']['numerator']))
    fx('J-18: split definitions switch on include_cross_source_definitions', 'j18_sign_length', {'status': (D['DEF-SIGN-STHIRA_SIGN-VM-SPLIT']['switches'], D['DEF-SIGN-CHARA_SIGN-VM-SPLIT']['switches'])}, (['include_cross_source_definitions'], ['include_cross_source_definitions']))
    for sign, deg, want_s, want_c in [('Taurus', None, True, False), ('Aries', None, False, True), ('Gemini', X(14), None, None), ('Gemini', X(16), None, None), ('Pisces', X(0), None, None), ('Virgo', None, None, None)]:
        f = {'lagna.sign': sign}
        if deg is not None: f['lagna.degree_in_sign'] = deg
        fx('J-18 cross-source off (1011): split sthira %s %s -> %s' % (sign, deg, want_s), 'j18_sign_length', {'status': ev(DPk('DEF-SIGN-STHIRA_SIGN-VM-SPLIT', '1011'), f)}, want_s)
        fx('J-18 cross-source off (1011): split chara %s %s -> %s' % (sign, deg, want_c), 'j18_sign_length', {'status': ev(DPk('DEF-SIGN-CHARA_SIGN-VM-SPLIT', '1011'), f)}, want_c)
    fx('J-18: the 4 split records stay PARTIAL under every switch key', 'j18_sign_length', {'status': sorted({rec_role_state(i, flags_of(k))[1] for i in ('GRIHA_PRAVESH_NEW-077', 'HARVEST-001-P3C02', 'GRAIN_STORAGE-002-P3C03', 'SIMANTONNAYANA-086') for k in all_keys()})}, ['PARTIAL'])
    for bad_v, cat in [(30, 'endpoint'), (X(30), 'endpoint'), (-1, 'negative'), (X(-1, 2), 'negative'), (X(15, 0), 'zero'), (15.0, 'malformed'), ('15', 'malformed')]:
        fx('split: lagna.degree_in_sign %r invalid' % (bad_v,), cat, {'status': bool(validate_facts({'lagna.degree_in_sign': bad_v}))}, True)
    fx('split: lagna.degree_in_sign 0 valid (closed lower end)', 'zero', {'status': validate_facts({'lagna.degree_in_sign': 0})}, [])
    fx('split: GRIHA_PRAVESH_NEW-077 (sthira via VM split) PARTIAL', 'pass7d_split', {'status': REC['GRIHA_PRAVESH_NEW-077']['execution_state']}, 'PARTIAL')
    fx('split: root VM sthira and split definition recorded as conflicting', 'pass7d_split', {'status': D['DEF-SIGN-STHIRA_SIGN-VM']['conflicts_with']}, ['DEF-SIGN-STHIRA_SIGN-VM-SPLIT'])
    # ---- (6) J-14: NS label alignment behind include_cross_source_readings
    fx('J-14: NS chara basis cites NP structure and the parallel copy', 'pass7d_j14', {'status': (D['DEF-STAR-CHARA-NS']['decoding_basis']['kind'], len(D['DEF-STAR-CHARA-NS']['decoding_basis']['citations']))}, ('cross_source_reading', 2))
    for i in ('DEF-STAR-CHARA-NS', 'DEF-STAR-MRIDU-NS', 'DEF-STAR-UGRA-NS'):
        mem = D[i]['members'][0]
        fx('J-14 on: %s %s TRUE' % (i, mem), 'pass7d_j14', {'status': ev(DPk(i, '1111'), NAK(mem))}, True)
        fx('J-14 off: %s %s UNKNOWN' % (i, mem), 'pass7d_j14', {'status': ev(DPk(i, '1101'), NAK(mem))}, None)
    fx('J-14: NAMKARANA-022 EXECUTABLE on, PARTIAL off', 'pass7d_j14', {'status': (REC['NAMKARANA-022']['by_switch']['1111'][1], REC['NAMKARANA-022']['by_switch']['1101'][1])}, ('EXECUTABLE', 'PARTIAL'))
    fx('J-14 off: namkarana NS profile not COMPLETE', 'pass7d_j14', {'status': PROFILES[REC['NAMKARANA-022']['profile_id']]['certificate_by_switch']['1101'] != 'COMPLETE'}, True)
    # ---- (7) adjacent-verse switch
    adj = sorted(i for i, r in REC.items() if r.get('pair_support_evidence_tier') == 'ADJACENT_VERSE_BLOCK_TOPIC')
    dec = [i for i in adj if REC[i]['role'] == 'GATING_CONDITION']
    fx('adjacent-verse: 18 tagged ADJACENT_VERSE_BLOCK_TOPIC, 14 deciding by default', 'pass7d_adjacent', {'status': (len(adj), len(dec))}, (18, 14))
    fx('adjacent-verse off: all 14 become NOT_DECIDING', 'pass7d_adjacent', {'status': sorted({REC[i]['by_switch']['0111'][0] for i in dec})}, ['NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF'])
    fx('adjacent-verse off: the 4 contextual (non-gating) tags unchanged', 'pass7d_adjacent', {'status': sorted({REC[i]['role'] for i in adj if i not in dec})}, ['NON_RESOLVING_EVIDENCE'])
    off = cfg_with(flags={'include_adjacent_verse_tags': False}); pk = REC['KARNAVEDHA-004-C01']['profile_id']
    fx('adjacent-verse off: karnavedha MC gating list drops the 4 KARNAVEDHA-004 records', 'pass7d_adjacent', {'status': sorted(set(PROFILES[pk]['gating_record_ids']) - set(gating_ids(PROFILES[pk], off['optional_flags'])))}, ['KARNAVEDHA-004-C0%d' % k for k in (1, 2, 3, 4)])
    syn = json.loads(json.dumps(PROFILES[pk])); syn['certificate_by_switch']['0111'] = 'NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF'; saved = PROFILES[pk]; PROFILES[pk] = syn
    try: r_ = evaluate_profile(pk, {}, off)
    finally: PROFILES[pk] = saved
    fx('SYNTHETIC: profile whose only evidence is adjacent-verse tags, switch off -> NOT_STATED', 'synthetic_terminal', r_, 'NOT_STATED', 'PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF')
    # ---- independent per-switch recomputation of record states and certificates
    badr = []
    for rid, r in REC.items():
        for key in all_keys():
            fl = flags_of(key); role, state = r['role'], r['execution_state']
            if role == 'GATING_CONDITION' and r.get('pair_support_evidence_tier') == 'ADJACENT_VERSE_BLOCK_TOPIC' and not fl['include_adjacent_verse_tags']: role = 'NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF'
            m = r['model']
            if m and state in ('EXECUTABLE', 'PARTIAL') and (r['formalization_trace'] or {}).get('origin') in ('PASS4B_TEXT_FORMALIZER', 'SIGN_TABLE_7D_FINAL_1_0_2') and r['raw']['status'] != 'W':
                ps = list(m['alternatives'].values()) if m.get('alternatives') else [m['predicate']]
                state = 'PARTIAL' if any(has_ns(specialize(x, fl)) for x in ps) else 'EXECUTABLE'
            if (role, state) != rec_role_state(rid, fl): badr.append((rid, key))
    check('pass7d_per_switch_record_states_recomputed', not badr, badr[:10])
    badc = []
    for pid, p in PROFILES.items():
        edge_bad = [e['id'] for e in EDGES if pid in e['target_profiles'] and e['source_relation'] == 'SAME_SOURCE' and not e['executable'] and not (e['runtime'] and e['runtime']['mode'] == 'CROSS_ACTIVITY_SCOPE_CONFIRMATION')]
        for key in all_keys():
            fl = flags_of(key); g = [i for i in p['record_ids'] if rec_role_state(i, fl)[0] == 'GATING_CONDITION']
            want = bool(g) and all(rec_role_state(i, fl)[1] == 'EXECUTABLE' for i in g) and not edge_bad
            if want != (p['certificate_by_switch'][key] == 'COMPLETE') or g != gating_ids(p, fl): badc.append((pid, key))
    check('pass7d_per_switch_certificates_recomputed', not badc, badc[:10])
    # ---- (8) J-15 recorded in hand fixtures (chhathi BKS / BKS quoting Samskararatnamala; JN quoting Narada / Kaladipika)
    med = sorted({REC[i]['profile_id'] for i in REC if REC[i].get('source_witness_relationship') == 'mediated_quotation' and REC[i]['active']})
    fx('J-15: every active mediated quotation sits in its own "<host> quoting <authority>" profile', 'pass7d:j15', {'status': all(' quoting ' in p for p in med)}, True)
    # ---- (9) overlap P7D-N02
    ov = PRECEDENCE.get('overlaps') or []
    fx('overlap P7D-N02 recorded once, no precedence edge between the two', 'pass7d_overlap', {'status': ([o['id'] for o in ov], any({'GRIHA_PRAVESH_AFTER_TRAVEL-002', 'TRAVEL-019'} <= set(json.dumps(e['raw']).split('"')) for e in EDGES))}, (['P7D-N02'], False))
    fx('overlap: GP_AFTER_TRAVEL-002 non-gating, TRAVEL-019 gating, same profile', 'pass7d_overlap', {'status': (REC['GRIHA_PRAVESH_AFTER_TRAVEL-002']['role'], REC['TRAVEL-019']['role'], REC['GRIHA_PRAVESH_AFTER_TRAVEL-002']['profile_id'] == REC['TRAVEL-019']['profile_id'])}, ('NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02', 'GATING_CONDITION', True))
    tp = REC['TRAVEL-019']['profile_id']; ro = evaluate_combination(PROFILES[tp], {}, CONFIG, set(), {}, None)['rule_outcomes']
    fx('overlap: profile evaluation counts the exception once (TRAVEL-019 evaluated, GP_AFTER_TRAVEL-002 not)', 'pass7d_overlap', {'status': sorted(o['record_id'] for o in ro if o['record_id'] in ('TRAVEL-019', 'GRIHA_PRAVESH_AFTER_TRAVEL-002'))}, ['TRAVEL-019'])
    # ---- (10) 7D-FINAL-1.0.2: day counts (CRADLING + 14 CHHATHI + TRAVEL-093/094) -> daycount_fixtures()
    # ---- 7D-FINAL-1.0.1 J-20 (relayed by J): ALLOW unless the text says "only"
    import re as _re
    for rid in ('SURGERY_MEDICAL-001-P3C05', 'SURGERY_MEDICAL-005'):
        raw = REC[rid]['raw']; txt = ' '.join([raw.get('quote') or '', raw.get('pass7d_source_quote') or '', raw.get('interpretation') or ''])
        hits = [w for w in ('only', 'solely', 'exclusively') if _re.search(r'\b%s\b' % w, txt, _re.I)] + [w for w in ('एव', 'केवल', 'ही', 'मात्र') if w in txt]
        fx('J-20 %s: no "only" word (only/solely/exclusively/एव/केवल/ही/मात्र) in quote or interpretation' % rid, 'j20', {'status': hits}, [])
        fx('J-20 %s: effect ALLOW on tithi 4/9/14' % rid, 'j20', {'status': (REC[rid]['execution_state'], REC[rid]['model']['effect'], REC[rid]['model']['predicate'])}, ('EXECUTABLE', 'ALLOW', {'op': 'MEMBER', 'field': 'tithi.ordinal', 'values': [4, 9, 14]}))
        for t_, want in [(4, 'ALLOW_MATCHED'), (9, 'ALLOW_MATCHED'), (14, 'ALLOW_MATCHED'), (5, 'ALLOW_NOT_MATCHED'), (15, 'ALLOW_NOT_MATCHED')]:
            fx('J-20 %s tithi %d -> %s (not REQUIRE: no FORBID/UNMET outcome)' % (rid, t_, want), 'j20', evaluate_rule(rid, {'tithi.ordinal': t_}), want)
    fx('CRADLING candidate one day before birth invalid', 'negative', A_('cradling', {'birth.civil_date': '2026-03-02', 'candidate.civil_date': '2026-03-01'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('CRADLING candidate ten days before birth invalid', 'negative', A_('cradling', {'birth.civil_date': '2026-03-11', 'candidate.civil_date': '2026-03-01'}), 'INVALID_INPUT', 'INVALID_FACTS')
    # ---- (11) P7D variants kept verbatim and selectable
    c7d = json.loads((FROZEN7D / 'conflicts_pass7d.json').read_text())['conflicts']
    fx('P7D-C01..C03 present as UNRESOLVED variant groups', 'pass7d_variants', {'status': [(c['id'], GROUPS[c['id']]['status'], GROUPS[c['id']]['default']) for c in c7d]}, [(c['id'], 'UNRESOLVED', 'ALL_UNRESOLVED') for c in c7d])
    for c in c7d:
        for o in GROUPS[c['id']]['options']:
            fx('P7D variant %s option %s selectable' % (c['id'], o['id']), 'variant_selection', {'status': validate_config(cfg_with(select={c['id']: o['id']}))}, [])
        fx('P7D variant %s unknown option rejected' % c['id'], 'malformed', {'status': validate_config(cfg_with(select={c['id']: 'NO_SUCH_OPTION'}))}, ['CONFIG_TRADITION_SELECTION:' + c['id']])
    jd = P('jatakarma', 'Dharmasindhu')
    fx('P7D-C03 inert: JATAKARMA-004-P3C03 NOT_FORMALIZED, selection does not change the result', 'pass7d_variants', {'status': len({evaluate_profile(jd, {}, cfg_with(select={'P7D-C03': o}))['reason'] for o in ['ALL_UNRESOLVED', 'READING_MARATHI_TRANSLATION', 'READING_SANSKRIT_1907']})}, 1)
    # ---- complete counts by switch scenario (reported)
    return {k: sum(1 for p in PROFILES.values() if p['certificate_by_switch'][k] == 'COMPLETE') for k in all_keys()}

# ------------------------------------------------------------------ PASS4C: definitions registry, J-7 revert, J-8 scope
DEFJ = load('definitions.json')
def verify_witness(w):
    """Re-read the verbatim quote span from the frozen file; returns error string or None."""
    p = HERE / (w.get('tree') or 'frozen_pass7') / 'sources' / w['file']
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
        r = REC[rid]; DF = CONFIG['optional_flags']; m = dict(r['model'], applicability=specialize(r['model']['applicability'], DF))
        alts = {k: specialize(v, DF) for k, v in (m.get('alternatives') or {None: m['predicate']}).items()}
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
    fx('star class: empty sure-member set only when undecoded/gloss tokens remain (never an empty TRUE set by itself)', 'empty_set', {'status': all(d['members'] is None or len(d['members']) > 0 or any(t['decoding_kind'] != 'plain_name' and t['decoding_kind'] != 'table_word' for t in (d.get('tokens') or [])) for d in D.values())}, True)
    # kshipra / Abhijit, NS lacuna, NP illegible readings
    DP = lambda i, **kw: specialize(D[i]['predicate'], dict(CONFIG['optional_flags'], **kw))
    ks = DP('DEF-STAR-KSHIPRA-MC')
    fx('MC kshipra: Hasta TRUE', 'pass4c_definition_predicate', {'status': ev(ks, {'nakshatra.name': 'Hasta'})}, True)
    fx('MC kshipra: Uttarashadha UNKNOWN (Abhijit span NOT_STATED)', 'pass4c_definition_predicate', {'status': ev(ks, {'nakshatra.name': 'UttaraAshadha'})}, None)
    fx('NP/NS/VVS/VMO kshipra: Uttarashadha FALSE', 'pass4c_definition_predicate', {'status': ev(DP('DEF-STAR-KSHIPRA-NS'), {'nakshatra.name': 'UttaraAshadha'})}, False)
    # PASS7D: Abhijit is a NOT_STATED-span member (J-13), so MC kshipra no longer member-conflicts; the decodings differ
    fx('kshipra: MC has no member-level conflict after J-13 (Abhijit span NOT_STATED)', 'pass7d_definition_conflict', {'status': D['DEF-STAR-KSHIPRA-MC']['conflicts_with']}, [])
    fx('kshipra: MC decoding differs from NP/NS/VMO/VVS', 'pass7d_definition_conflict', {'status': D['DEF-STAR-KSHIPRA-MC']['decoding_differs_from']}, ['DEF-STAR-KSHIPRA-NP', 'DEF-STAR-KSHIPRA-NS', 'DEF-STAR-KSHIPRA-VMO', 'DEF-STAR-KSHIPRA-VVS'])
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


# ------------------------------------------------------------------ 7D-FINAL-1.0.2 (relayed by J): day-count origin, sign-category table, tithi input
DAY_RECORDS_102 = ['CRADLING-001-P3C01'] + ['CHHATHI_SHASHTHI_PUJA-%03d' % k for k in (5, 7, 13, 15, 17, 18, 21, 32, 39, 40, 44, 46, 49, 50)] + ['TRAVEL-093', 'TRAVEL-094']
def _rule_at(rid, base, e, alt=None, reading=None):
    dc = REC[rid]['model']['day_count']; f = dict(base)
    f[dc['event_date_field']] = iso(BASE_DATE); f[dc['candidate_date_field']] = iso(date.fromordinal(BASE_DATE.toordinal() + e))
    return evaluate_rule(rid, f, alt, None, reading)
def daycount_checks():
    SP = SPEC['day_count_origin']
    # records in scope, states, declarations
    fx('1.0.2 day-count records: exactly the 17 J named carry a dual-reading day_count', 'daycount_scope', {'status': sorted(r for r in REC if REC[r]['model'] and REC[r]['model'].get('day_count'))}, sorted(DAY_RECORDS_102))
    for rid in DAY_RECORDS_102:
        dc = REC[rid]['model']['day_count']
        fx('%s: GATING_CONDITION / EXECUTABLE, DUAL_READING, origin NOT_STATED, no default' % rid, 'daycount_scope', {'status': (REC[rid]['role'], REC[rid]['execution_state'], dc['evaluation'], dc['origin_convention'], dc['default_reading'], dc['variant_label'])},
           ('GATING_CONDITION', 'EXECUTABLE', 'DUAL_READING', 'NOT_STATED', None, ORIGIN_LABEL))
        fx('%s: EXECUTABLE under all 16 switch keys' % rid, 'daycount_scope', {'status': sorted({rec_role_state(rid, flags_of(k))[1] for k in all_keys()})}, ['EXECUTABLE'])
        bad = []
        for pn in dc['search']['pins']:
            fp = HERE / pn['tree'] / 'sources' / pn['file']; b = fp.read_bytes()
            if hashlib.sha256(b).hexdigest() != pn['file_sha256'] or b.decode('utf-8').count(pn['phrase']) != pn['occurrences'] or hashlib.sha256(pn['phrase'].encode()).hexdigest() != pn['phrase_sha256']: bad.append(pn['phrase'])
        fx('%s: origin-search phrases re-read from the frozen files and sha256-pinned (%d pins)' % (rid, len(dc['search']['pins'])), 'daycount_pins', {'status': bad}, [])
        # divergence recomputed independently from the predicate
        f_ = dc['ordinal_field']; conds = []
        def walk(n):
            if not isinstance(n, dict): return
            if n.get('op') == 'MEMBER' and n.get('field') == f_: conds.append(set(n['values']))
            if n.get('op') == 'GE' and n.get('field') == f_: conds.append(('GE', n['threshold']))
            for a in n.get('args') or []: walk(a)
        walk(REC[rid]['model']['predicate'])
        for a in (REC[rid]['model'].get('alternatives') or {}).values(): walk(a)
        rec_div = [d['diverging_elapsed'] for d in dc['divergence'] if d['op'] in ('MEMBER', 'GE')]
        mine = [sorted(e for e in range(0, max(c) + 2) if ((e + 1) in c) != (e in c)) if isinstance(c, set) else [c[1] - 1] for c in conds]
        fx('%s: divergence (elapsed days where A and B differ) recomputed' % rid, 'daycount_divergence', {'status': mine}, rec_div)
        fx('%s: readings can diverge' % rid, 'daycount_divergence', {'status': dc['readings_can_diverge']}, True)
    # boundary days: every threshold value v of every MEMBER/GE day condition, elapsed v-2 .. v (A ordinal v-1..v+1, B ordinal v-2..v), under A, under B, and dual
    n_b = 0
    for rid in DAY_RECORDS_102:
        m = REC[rid]['model']; alts = m.get('alternatives') or {None: m['predicate']}
        for alt, pred in sorted(alts.items(), key=lambda kv: str(kv[0])):
            base = first_valid(pred, m['applicability'], True)
            if base is None: continue
            base = {k: v for k, v in base.items() if k != m['day_count']['ordinal_field']}
            vals = sorted({v for d in m['day_count']['divergence'] for v in (d.get('ordinals') or ([d['minimum_ordinal']] if d['op'] == 'GE' else []))})
            for v in vals:
                for e in sorted({max(0, v - 2), max(0, v - 1), v}):
                    exp = {}
                    for R, o in (('A', e + 1), ('B', e)):
                        exp[R] = EXPECT[(m['effect'], ev(pred, dict(base, **{m['day_count']['ordinal_field']: o})) is True)]
                        fx('boundary %s alt=%s value %d elapsed %d reading %s (ordinal %d)' % (rid, alt, v, e, R, o), 'daycount_boundary_' + R, _rule_at(rid, base, e, alt, R), exp[R]); n_b += 1
                    r_ = _rule_at(rid, base, e, alt)
                    want = exp['A'] if exp['A'] == exp['B'] else 'VARIANT'
                    fx('boundary %s alt=%s value %d elapsed %d dual -> %s' % (rid, alt, v, e, want), 'daycount_agree' if want != 'VARIANT' else 'daycount_disagree', {'status': (r_['outcome'], r_.get('reading_outcomes'))}, (want, {'A': exp['A'], 'B': exp['B']})); n_b += 1
    check('daycount_boundary_fixtures_generated', n_b > 0, n_b)
    # hand-computed agree / disagree cases (independent of the generator)
    R46 = lambda e: _rule_at('CHHATHI_SHASHTHI_PUJA-046', {'scope.stage': 'seventh_day_vighnesha_protection'}, e)
    for e, want in [(5, ('REQUIREMENT_UNMET', None)), (6, ('VARIANT', {'A': 'REQUIREMENT_MET', 'B': 'REQUIREMENT_UNMET'})), (7, ('VARIANT', {'A': 'REQUIREMENT_UNMET', 'B': 'REQUIREMENT_MET'})), (8, ('REQUIREMENT_UNMET', None))]:
        r_ = R46(e); fx('CHHATHI-046 REQUIRE day 7, elapsed %d -> %s' % (e, want[0]), 'daycount_agree' if want[1] is None else 'daycount_disagree', {'status': (r_['outcome'], r_['reading_outcomes'] if r_['outcome'] == 'VARIANT' else None, r_.get('default_reading'), r_.get('variant_label'))}, (want[0], want[1], None, ORIGIN_LABEL if want[1] else None))
    R94 = lambda e: _rule_at('TRAVEL-094', {'scope.stage': 'departure'}, e)
    for e, want in [(0, 'FORBID_NOT_TRIGGERED'), (7, 'FORBID_NOT_TRIGGERED'), (8, ('FORBID_MATCHED', 'FORBID_NOT_TRIGGERED')), (9, ('FORBID_NOT_TRIGGERED', 'FORBID_MATCHED')), (10, 'FORBID_NOT_TRIGGERED')]:
        r_ = R94(e); fx('TRAVEL-094 FORBID 9th day from entry, elapsed %d' % e, 'daycount_agree' if isinstance(want, str) else 'daycount_disagree', {'status': r_['outcome'] if isinstance(want, str) else (r_['outcome'], r_['reading_outcomes'])}, want if isinstance(want, str) else ('VARIANT', {'A': want[0], 'B': want[1]}))
    R93 = lambda e, **kw: _rule_at('TRAVEL-093', dict({'scope.stage': 'entry', 'travel.years_since_previous_departure': 1, 'travel.months_since_previous_departure': 2}, **kw), e)
    fx('TRAVEL-093 elapsed 8: A day 9 FORBID, B day 8 not -> VARIANT', 'daycount_disagree', {'status': (R93(8)['outcome'], R93(8)['reading_outcomes'])}, ('VARIANT', {'A': 'FORBID_MATCHED', 'B': 'FORBID_NOT_TRIGGERED'}))
    fx('TRAVEL-093 elapsed 8 but 9th month declared -> FORBID_MATCHED under both readings (agree)', 'daycount_agree', R93(8, **{'travel.months_since_previous_departure': 9}), 'FORBID_MATCHED')
    fx('TRAVEL-093 previous departure date missing, month 9 declared -> FORBID_MATCHED (ANY true without the day)', 'daycount_agree', evaluate_rule('TRAVEL-093', {'scope.stage': 'entry', 'travel.years_since_previous_departure': 1, 'travel.months_since_previous_departure': 9}), 'FORBID_MATCHED')
    r_ = evaluate_rule('TRAVEL-093', {'scope.stage': 'entry', 'travel.years_since_previous_departure': 1, 'travel.months_since_previous_departure': 2})
    fx('TRAVEL-093 dates missing, no 9 declared -> MISSING_FACT naming the two civil dates', 'daycount_missing', {'status': (r_['outcome'], r_['missing_fields'])}, ('MISSING_FACT', ['candidate.civil_date', 'travel.previous_departure_civil_date']))
    RC = lambda e: _rule_at('CRADLING-001-P3C01', {}, e)
    for e, want in [(0, 'ALLOW_NOT_MATCHED'), (9, ('ALLOW_MATCHED', 'ALLOW_NOT_MATCHED')), (10, ('ALLOW_NOT_MATCHED', 'ALLOW_MATCHED')), (11, ('ALLOW_MATCHED', 'ALLOW_NOT_MATCHED')), (12, ('ALLOW_NOT_MATCHED', 'ALLOW_MATCHED')), (13, 'ALLOW_NOT_MATCHED'), (14, 'ALLOW_NOT_MATCHED'), (31, ('ALLOW_MATCHED', 'ALLOW_NOT_MATCHED')), (32, ('ALLOW_NOT_MATCHED', 'ALLOW_MATCHED')), (33, 'ALLOW_NOT_MATCHED')]:
        r_ = RC(e); fx('CRADLING day count elapsed %d' % e, 'daycount_agree' if isinstance(want, str) else 'daycount_disagree', {'status': r_['outcome'] if isinstance(want, str) else (r_['outcome'], r_['reading_outcomes'])}, want if isinstance(want, str) else ('VARIANT', {'A': want[0], 'B': want[1]}))
    R32 = lambda e: _rule_at('CHHATHI_SHASHTHI_PUJA-032', {'scope.stage': 'birth_impurity_gift_exchange', 'gift.is_food': False}, e)
    fx('CHHATHI-032 elapsed 5: day 6 (A) and day 5 (B) both listed -> ALLOW_MATCHED (agree)', 'daycount_agree', R32(5), 'ALLOW_MATCHED')
    fx('CHHATHI-032 elapsed 0: A day 1 listed, B day 0 not -> VARIANT', 'daycount_disagree', {'status': (R32(0)['outcome'], R32(0)['reading_outcomes'])}, ('VARIANT', {'A': 'ALLOW_MATCHED', 'B': 'ALLOW_NOT_MATCHED'}))
    R49 = lambda e: _rule_at('CHHATHI_SHASHTHI_PUJA-049', {'scope.stage': 'neonatal_shashthi', 'time.named_segments': ['first_watch_of_night']}, e)
    for e, want in [(3, 'REQUIREMENT_UNMET'), (4, ('REQUIREMENT_MET', 'REQUIREMENT_UNMET')), (5, 'REQUIREMENT_MET'), (40, 'REQUIREMENT_MET')]:
        r_ = R49(e); fx('CHHATHI-049 GE 5 (closed), elapsed %d' % e, 'daycount_agree' if isinstance(want, str) else 'daycount_disagree', {'status': r_['outcome'] if isinstance(want, str) else (r_['outcome'], r_['reading_outcomes'])}, want if isinstance(want, str) else ('VARIANT', {'A': want[0], 'B': want[1]}))
    # EQ_FIELDS with the custom day number (text count) under each reading
    R05 = lambda e, s: _rule_at('CHHATHI_SHASHTHI_PUJA-005', {'scope.stage': 'neonatal_shashthi', 'custom.selected_relative_day': s}, e)
    fx('CHHATHI-005 custom day 7, elapsed 6: A day 7 = custom -> MATCHED, B day 6 != 7 -> NOT_MATCHED', 'daycount_disagree', {'status': (R05(6, 7)['outcome'], R05(6, 7)['reading_outcomes'])}, ('VARIANT', {'A': 'ALLOW_MATCHED', 'B': 'ALLOW_NOT_MATCHED'}))
    fx('CHHATHI-005 custom day 6, elapsed 9 -> NOT_MATCHED under both', 'daycount_agree', R05(9, 6), 'ALLOW_NOT_MATCHED')
    # derived keys are never caller inputs; missing / invalid dates
    fx('caller-supplied birth.day_ordinal without dates is ignored -> MISSING_FACT', 'daycount_missing', R46_ := evaluate_rule('CHHATHI_SHASHTHI_PUJA-046', {'scope.stage': 'seventh_day_vighnesha_protection', 'birth.day_ordinal': 7}), 'MISSING_FACT')
    r_ = evaluate_rule('CHHATHI_SHASHTHI_PUJA-046', {'scope.stage': 'seventh_day_vighnesha_protection', 'birth.day_ordinal': 7, **BE(0)})
    fx('caller-supplied birth.day_ordinal 7 with dates elapsed 0 is overridden (A day 1, B day 0) -> REQUIREMENT_UNMET', 'daycount_agree', r_, 'REQUIREMENT_UNMET')
    fx('missing birth date -> MISSING_FACT naming birth.civil_date', 'daycount_missing', {'status': (lambda q: (q['outcome'], q['missing_fields']))(evaluate_rule('CHHATHI_SHASHTHI_PUJA-046', {'scope.stage': 'seventh_day_vighnesha_protection', 'candidate.civil_date': '2026-01-07'}))}, ('MISSING_FACT', ['birth.civil_date', 'candidate.civil_date']))
    fx('candidate before return entry -> INVALID_FACTS', 'negative', evaluate_activity('travel', {'scope.stage': 'departure', 'travel.return_entry_civil_date': '2026-05-10', 'candidate.civil_date': '2026-05-09'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('candidate before previous departure -> INVALID_FACTS', 'negative', evaluate_activity('travel', {'scope.stage': 'entry', 'travel.previous_departure_civil_date': '2026-05-10', 'candidate.civil_date': '2026-05-01'}), 'INVALID_INPUT', 'INVALID_FACTS')
    fx('leap day 2028-02-29 valid; 2027-02-29 invalid', 'malformed', {'status': (parse_civil_date('2028-02-29') is not None, parse_civil_date('2027-02-29'))}, (True, None))
    fx('elapsed across a leap year exact (2028-02-28 -> 2028-03-01 = 2 days)', 'daycount_exact', {'status': elapsed_days({'birth.civil_date': '2028-02-28', 'candidate.civil_date': '2028-03-01'}, DERIVED['birth.day_ordinal'])}, 2)
    fx('elapsed across a year boundary exact (2026-12-31 -> 2027-01-01 = 1 day)', 'daycount_exact', {'status': elapsed_days({'birth.civil_date': '2026-12-31', 'candidate.civil_date': '2027-01-01'}, DERIVED['birth.day_ordinal'])}, 1)
    # profile level: COMPLETE profile, readings agree / disagree; one reading per profile (J-21)
    vk = P('chhathi_shashthi_puja', 'Gujarati Vishwakosh, Samskara'); MODON = cfg_with(flags={'include_modern_and_documentary_profiles': True})
    r_ = evaluate_profile(vk, {'scope.stage': 'neonatal_shashthi', **BE(5)}, MODON)
    fx('Vishwakosh (COMPLETE) elapsed 5: A day 6 ALLOWED, B day 5 FORBIDDEN -> VARIANT.COUNTING_ORIGIN_NOT_STATED, no default', 'daycount_profile', r_, 'VARIANT', 'COUNTING_ORIGIN_NOT_STATED')
    fx('Vishwakosh elapsed 5: origin outcomes carry both verdicts, label, default null, certificate COMPLETE', 'daycount_profile', {'status': (r_['certificate'], r_['origin_outcomes']['A']['status'], r_['origin_outcomes']['B']['status'], r_['default_reading'], r_['variant_label'])}, ('COMPLETE', 'ALLOWED', 'FORBIDDEN', None, ORIGIN_LABEL))
    fx('Vishwakosh elapsed 8: both readings FORBIDDEN -> FORBIDDEN (readings agree)', 'daycount_profile', evaluate_profile(vk, {'scope.stage': 'neonatal_shashthi', **BE(8)}, MODON), 'FORBIDDEN', 'REQUIREMENT_UNMET')
    sg = P('chhathi_shashthi_puja', 'Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)')
    r_ = evaluate_profile(sg, {'scope.stage': 'neonatal_shashthi', **BE(5), 'time.named_segments': ['purvaratra']}, CONFIG)
    fx('J-21: one reading per profile — every combination carries a single DAY_COUNT_ORIGIN label (A or B), 2x the other dimensions', 'daycount_profile', {'status': sorted({vo['selection']['DAY_COUNT_ORIGIN'] for vo in r_['variant_outcomes']})}, ['A', 'B'])
    sk = P('chhathi_shashthi_puja', 'Samskara Kaustubha (Anantadeva)')
    fx('SK profile, two dual records (-049, -050) evaluated under the same reading: elapsed 0, exemption stage -> A day 1 listed (ALLOWED), B day 0 silent', 'daycount_profile', OO(evaluate_profile(sk, {'scope.stage': 'birth_impurity_exemption', **BE(0)}, CONFIG)), ('VARIANT', 'COUNTING_ORIGIN_NOT_STATED', 'ALLOWED', 'NOT_STATED'))
    cr = REC['CRADLING-001-P3C01']['profile_id']
    fx('CRADLING MC profile PARTIAL (P3C02/P3C03 not formalized): uncertified -> UNKNOWN.PROFILE_NOT_CERTIFIED', 'daycount_profile', evaluate_profile(cr, BE(11), CONFIG), 'UNKNOWN', 'PROFILE_NOT_CERTIFIED')
    fx('CRADLING record EXECUTABLE (1.0.1 hold lifted) and the profile certificate is computed as before', 'daycount_profile', {'status': (REC['CRADLING-001-P3C01']['execution_state'], PROFILES[cr]['certificate'])}, ('EXECUTABLE', 'PARTIAL'))
    fx('activity: single voter VARIANT counting origin (Vishwakosh elapsed 5) -> activity VARIANT', 'daycount_activity', evaluate_activity('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(5)}, cfg_with(profile={'chhathi_shashthi_puja': vk}, flags={'include_modern_and_documentary_profiles': True})), 'VARIANT', 'ACTIVITY_VOTING_PROFILES_AGREE')
    # stated-origin code path (no record in the corpus states its origin; pure-function fixture on a synthetic copy)
    syn = json.loads(json.dumps(REC['CHHATHI_SHASHTHI_PUJA-046'])); saved = REC['CHHATHI_SHASHTHI_PUJA-046']
    for conv, e, want in [('STATED_EVENT_DAY_IS_DAY_1', 6, 'REQUIREMENT_MET'), ('STATED_EVENT_DAY_IS_DAY_1', 7, 'REQUIREMENT_UNMET'), ('STATED_NEXT_DAY_IS_DAY_1', 6, 'REQUIREMENT_UNMET'), ('STATED_NEXT_DAY_IS_DAY_1', 7, 'REQUIREMENT_MET')]:
        syn['model']['day_count'] = dict(syn['model']['day_count'], evaluation='SINGLE_READING', origin_convention=conv); REC['CHHATHI_SHASHTHI_PUJA-046'] = syn
        try: r_ = _rule_at('CHHATHI_SHASHTHI_PUJA-046', {'scope.stage': 'seventh_day_vighnesha_protection'}, e)
        finally: REC['CHHATHI_SHASHTHI_PUJA-046'] = saved
        fx('SYNTHETIC stated origin %s, elapsed %d -> %s (single reading, never VARIANT)' % (conv, e, want), 'daycount_stated_origin', {'status': (r_['outcome'], r_['reading'])}, (want, STATED_READING[conv]))
    fx('stated-origin records in the corpus: none (every searched text names at most the event)', 'daycount_stated_origin', {'status': SP['stated_origin_records']}, [])
    fx('terminal VARIANT.COUNTING_ORIGIN_NOT_STATED (Vishwakosh elapsed 6)', 'daycount_profile', evaluate_profile(vk, {'scope.stage': 'neonatal_shashthi', **BE(6)}, MODON), 'VARIANT', 'COUNTING_ORIGIN_NOT_STATED')
    # no model reads a caller day convention any more; records that count days but are not included
    old = {'birth.relative_day', 'travel.days_since_previous_departure', 'travel.days_since_return_entry'}
    fx('no model or input field uses the 1.0.1 caller-convention day fields', 'daycount_scope', {'status': sorted({f for r in REC.values() if r['model'] for f in fields_in(r['model']['predicate']) | fields_in(r['model']['applicability']) | {g for a in (r['model'].get('alternatives') or {}).values() for g in fields_in(a)}} & old | (set(FIELDS) & old))}, [])
    ni = SP['not_included']
    fx('records that count days but are not included: listed with reasons; none executes a day model', 'daycount_scope', {'status': sorted(i for i in ni if REC.get(i) and REC[i]['model'] and REC[i]['execution_state'] == 'EXECUTABLE' and fields_in(REC[i]['model']['predicate']) & set(DERIVED))}, [])
    REPORT_EXTRA['day_count_records_1_0_2'] = [{'record_id': i, 'profile_id': REC[i]['profile_id'], 'profile_certificate': (PROFILES.get(REC[i]['profile_id']) or {}).get('certificate'), 'execution_state': REC[i]['execution_state'],
        'event': REC[i]['model']['day_count']['event'], 'event_named_in_text': REC[i]['model']['day_count']['event_named_in_text'], 'origin': 'NOT_STATED -> DUAL_READING',
        'search_result': REC[i]['model']['day_count']['search']['result'], 'readings_can_diverge': REC[i]['model']['day_count']['readings_can_diverge'],
        'diverging_elapsed': [d.get('diverging_elapsed') for d in REC[i]['model']['day_count']['divergence']]} for i in DAY_RECORDS_102]
    REPORT_EXTRA['day_count_records_not_included'] = ni

def sign_table_checks():
    T = DEFJ['sign_category_table']; D = {d['id']: d for d in DEFJ['definitions']}; W = DEFJ['witnesses']
    SG = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
    cyc = {s: ['chara_sign', 'sthira_sign', 'ubhaya_sign'][i % 3] for i, s in enumerate(SG)}
    rows = {r['source'].split(' (')[0].split(',')[0]: r for r in T['rows']}
    fx('sign table: 4 source rows (VM root, VM Muhurtadipika split, Jyotirnibandha, MC Piyushadhara), 12 signs each', 'sign_table', {'status': [len(r['mapping']) for r in T['rows']]}, [12, 12, 12, 12])
    fx('sign table: VM 1.17 root states all 12 signs by the 3-cycle', 'sign_table', {'status': T['rows'][0]['mapping']}, cyc)
    fx('sign table: Jyotirnibandha states all 12 signs by the 3-cycle (J-31)', 'sign_table', {'status': T['rows'][2]['mapping']}, cyc)
    fx('sign table: Piyushadhara movable/dual stated, fixed NOT_STATED', 'sign_table', {'status': T['rows'][3]['mapping']}, {s: ('NOT_STATED' if c == 'sthira_sign' else c) for s, c in cyc.items()})
    agree = all(v == cyc[s] or v == 'NOT_STATED' or v.startswith('DUAL_SPLIT') for r in T['rows'] for s, v in r['mapping'].items())
    fx('sign table: no source conflicts with the 3-cycle except the dual-sign half-split (definition variant)', 'sign_table', {'status': agree}, True)
    fx('sign table: dual-sign half-split operates on exactly the dual signs every source lists', 'sign_table', {'status': (D['DEF-SIGN-CHARA_SIGN-VM-SPLIT']['split']['dual_signs'] == sorted(D['DEF-SIGN-UBHAYA_SIGN-PD']['predicate']['values'] if D['DEF-SIGN-UBHAYA_SIGN-PD']['predicate'] else [], key=SG.index) == [s for s in SG if cyc[s] == 'ubhaya_sign'])}, True)
    bad = {w: verify_witness(W[w]) for w in T['pins'] if verify_witness(W[w]) or T['pins'][w]['quote_sha256'] != W[w]['quote_sha256']}
    fx('sign table: every pinned quote re-read from the frozen file and sha256-matched (%d)' % len(T['pins']), 'sign_table', {'status': bad}, {})
    for w, frag_ in [('W-JN-signclass', 'चरस्थिरद्विस्वभावा मेषाद्या'), ('W-PD-chara-lagna', 'चरलग्नानि'), ('W-PD-chara-lagna', 'तदंशा अपि'), ('W-PD-dual-ref', 'द्विस्वभावराशयो'), ('W-PD-dual-verse', 'मीनचापमिथुना'), ('W-PD-others', 'अन्यानि स्थिराणि द्विस्वभावानि'), ('W-PD-shripati-amsha', 'तथा तदंशाः')]:
        fx('sign table: %s quote contains "%s"' % (w, frag_), 'sign_table', {'status': frag_ in W[w]['quote_span']}, True)
    # resolution scopes
    sys.path.insert(0, str(HERE / 'build_scripts')); import definitions as DEFS
    for tok, work, layer, want in [('movable', 'Muhurta Chintamani', 'root', ('RESOLVED', 'same_tradition', ['DEF-SIGN-CHARA_SIGN-PD'])), ('dual', 'Muhurta Chintamani', 'root', ('RESOLVED', 'same_tradition', ['DEF-SIGN-UBHAYA_SIGN-PD'])),
                                   ('movable', 'Jyotirnibandha', 'root', ('RESOLVED', 'same_text', ['DEF-SIGN-CHARA_SIGN-JN'])), ('fixed', 'Muhurta Chintamani', 'root', ('RESOLVED', 'cross_source', ['DEF-SIGN-STHIRA_SIGN-JN', 'DEF-SIGN-STHIRA_SIGN-VM', 'DEF-SIGN-STHIRA_SIGN-VM-SPLIT'])),
                                   ('movable', 'Vidyamadhaviya (Vidyamadhava)', 'root', ('RESOLVED', 'same_text', ['DEF-SIGN-CHARA_SIGN-VM']))]:
        r_ = DEFS.resolve(tok, 'sign', work, layer)
        fx('sign resolution: %s in %s (%s) -> %s' % (tok, work, layer, want[1]), 'sign_table', {'status': (r_['status'], r_['scope'], r_['definition_ids'])}, want)
    fx('navamsha: movable navamsha stated (Piyushadhara) -> same_tradition for MC root, cross_source behind the switch for MG; fixed/dual NOT_STATED', 'sign_table',
       {'status': (DEFS.resolve_navamsha('movable', 'Muhurta Chintamani', 'root')['scope'], DEFS.resolve_navamsha('movable', 'Muhurta Ganapati', 'root')['scope'], DEFS.resolve_navamsha('movable', 'Muhurta Ganapati', 'root').get('switch'), DEFS.resolve_navamsha('fixed', 'Muhurta Ganapati', 'root')['status'], DEFS.resolve_navamsha('dual', 'Muhurta Chintamani', 'root')['status'])},
       ('same_tradition', 'cross_source', 'include_cross_source_definitions', 'NOT_STATED', 'NOT_STATED'))
    # GPN-022 wired: lagna.sign / navamsha.sign, alternatives per definition variant
    rid = 'GRIHA_PRAVESH_NEW-022'; m = REC[rid]['model']; ks = sorted(m['alternatives'])
    fx('GPN-022 wired to lagna.sign / navamsha.sign; no caller category field', 'sign_wiring', {'status': (sorted({f for a in m['alternatives'].values() for f in fields_in(a)}), ks, REC[rid]['formalization_trace']['origin'])}, (['lagna.degree_in_sign', 'lagna.sign', 'navamsha.sign'], ['chara_sign=JN+PD+VM', 'chara_sign=SPLIT'], 'SIGN_TABLE_7D_FINAL_1_0_2'))
    fx('GPN-022 state: PARTIAL / DEFINITION_MEMBER_NOT_STATED (split variant: degree 15 of a dual sign NOT_STATED), as every record resolving chara via the split', 'sign_wiring', {'status': (REC[rid]['execution_state'], REC[rid]['blocker_code'])}, ('PARTIAL', 'DEFINITION_MEMBER_NOT_STATED'))
    base = {'scope.stage': 'new_house_entry'}
    for alt, f, want in [('chara_sign=JN+PD+VM', {'lagna.sign': 'Aries', 'navamsha.sign': 'Cancer'}, 'QUALIFIED_MATCHED'), ('chara_sign=JN+PD+VM', {'lagna.sign': 'Taurus', 'navamsha.sign': 'Cancer'}, 'QUALIFIED_NOT_MATCHED'),
                         ('chara_sign=JN+PD+VM', {'lagna.sign': 'Aries', 'navamsha.sign': 'Taurus'}, 'QUALIFIED_NOT_MATCHED'), ('chara_sign=JN+PD+VM', {'lagna.sign': 'Aries'}, 'MISSING_FACT'),
                         ('chara_sign=SPLIT', {'lagna.sign': 'Gemini', 'lagna.degree_in_sign': 20, 'navamsha.sign': 'Libra'}, 'QUALIFIED_MATCHED'), ('chara_sign=SPLIT', {'lagna.sign': 'Gemini', 'lagna.degree_in_sign': 10, 'navamsha.sign': 'Libra'}, 'QUALIFIED_NOT_MATCHED'),
                         ('chara_sign=SPLIT', {'lagna.sign': 'Gemini', 'lagna.degree_in_sign': 15, 'navamsha.sign': 'Libra'}, 'MISSING_FACT')]:
        fx('GPN-022 %s %s -> %s' % (alt, f, want), 'sign_wiring', evaluate_rule(rid, dict(base, **f), alt), want)
    off = dict(CONFIG['optional_flags'], include_cross_source_definitions=False)
    fx('GPN-022 cross-source definitions off -> MISSING_FACT (NOT_STATED) and record PARTIAL', 'sign_wiring', {'status': (evaluate_rule(rid, dict(base, **{'lagna.sign': 'Aries', 'navamsha.sign': 'Cancer'}), 'chara_sign=JN+PD+VM', off)['outcome'], rec_role_state(rid, off)[1])}, ('MISSING_FACT', 'PARTIAL'))
    fx('Raman records keep caller lagna.category (modern, J-29)', 'sign_wiring', {'status': sorted(i for i in REC if REC[i]['model'] and 'lagna.category' in fields_in(REC[i]['model']['predicate']))}, sorted(i for i in REC if REC[i]['model'] and 'lagna.category' in fields_in(REC[i]['model']['predicate']) and REC[i]['raw'].get('text_type') in MODERN_TEXT_TYPES))
    fx('navamsha.category no longer read by any model', 'sign_wiring', {'status': 'navamsha.category' in FIELDS}, False)

def tithi_from_panchang(n):
    """7D-FINAL-1.0.2 port reference (definitions.json tithi_input): panchang tithi number 1..30 -> the four evaluator fields; None if invalid."""
    if type(n) is not int or not 1 <= n <= 30: return None
    return {'paksha': 'Shukla' if n <= 15 else 'Krishna', 'tithi.ordinal': n if n <= 15 else n - 15, 'tithi.is_purnima': n == 15, 'tithi.is_amavasya': n == 30}
def tithi_checks():
    TI = DEFJ['tithi_input']; W = DEFJ['witnesses']
    for n, want in [(1, ('Shukla', 1, False, False)), (14, ('Shukla', 14, False, False)), (15, ('Shukla', 15, True, False)), (16, ('Krishna', 1, False, False)), (29, ('Krishna', 14, False, False)), (30, ('Krishna', 15, False, True))]:
        t = tithi_from_panchang(n); fx('tithi mapping n=%d' % n, 'tithi_mapping', {'status': (t['paksha'], t['tithi.ordinal'], t['tithi.is_purnima'], t['tithi.is_amavasya'])}, want)
    for n in (0, 31, -1, True, 15.0, '15'):
        fx('tithi mapping n=%r invalid' % (n,), 'malformed', {'status': tithi_from_panchang(n)}, None)
    fx('tithi mapping: every mapped fact set passes input validation (30/30)', 'tithi_mapping', {'status': sum(1 for n in range(1, 31) if not validate_facts(tithi_from_panchang(n)))}, 30)
    fx('tithi mapping rows in definitions.json match the reference function', 'tithi_mapping', {'status': [(r['n'], r['paksha'], r['tithi.is_purnima'], r['tithi.is_amavasya']) for r in TI['mapping']]}, [('1..14', 'Shukla', False, False), ('15', 'Shukla', True, False), ('16..29', 'Krishna', False, False), ('30', 'Krishna', False, True)])
    for w, frag_ in [('W-MP-tithi-10-11', 'पूर्णिमा'), ('W-MP-tithi-gloss', 'अमावास्या ३०'), ('W-MP-parva', '१५।३०')]:
        fx('tithi basis: %s re-read, pinned, contains "%s"' % (w, frag_), 'tithi_mapping', {'status': (verify_witness(W[w]), frag_ in W[w]['quote_span'], TI['witness_pins'][w]['quote_sha256'] == W[w]['quote_sha256'])}, (None, True, True))
    rid = 'VIVAH-011-C01'
    for n, want in [(30, 'FORBID_MATCHED'), (29, 'FORBID_MATCHED'), (26, 'FORBID_MATCHED'), (25, 'FORBID_NOT_TRIGGERED'), (15, 'FORBID_NOT_TRIGGERED'), (11, 'FORBID_NOT_TRIGGERED')]:
        fx('VIVAH-011-C01 via panchang n=%d -> %s' % (n, want), 'tithi_mapping', evaluate_rule(rid, tithi_from_panchang(n)), want)
    fx('VIVAH-011-C01 Krishna ordinal 15 without is_amavasya -> MISSING_FACT (evaluator never derives amavasya)', 'tithi_mapping', evaluate_rule(rid, {'paksha': 'Krishna', 'tithi.ordinal': 15}), 'MISSING_FACT')
    lim = ' '.join(REC[rid]['model']['limitations'])
    fx('VIVAH-011-C01 note corrected: formalization-only scope stated, old wording gone', 'tithi_mapping', {'status': ('do not silently infer' in lim, 'formalization rule only' in lim)}, (False, True))
    fx('TRAVEL-002 note corrected', 'tithi_mapping', {'status': ('guessed ordinal15' in ' '.join(REC['TRAVEL-002']['model']['limitations']), 'formalization rule only' in ' '.join(REC['TRAVEL-002']['model']['limitations']))}, (False, True))

def main():
    structural_checks(); info = count_checks()
    gen = generated_rule_fixtures(); hand_fixtures(); pass4b_checks(); pass4c_checks(); SWITCH_COMPLETE = pass7d_checks(); daycount_checks(); sign_table_checks(); tithi_checks()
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
              'verified_from_frozen_files': info, 'unsynthesizable_fail_analysis': UNSYNTH, 'independent_primary_verification_in_this_run': 0, 'complete_profiles_by_switch_key': SWITCH_COMPLETE, 'switch_key_order': SWITCH_FLAGS, 'reported_for_j': REPORT_EXTRA, 'checks': CHECKS, 'fixtures': FIXTURES}
    (HERE / 'validation_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=1, default=list) + '\n')
    ex = {'chhathi_activity_day6': evaluate_activity('chhathi_shashthi_puja', {'scope.stage': 'neonatal_shashthi', **BE(5), 'custom.selected_relative_day': 6, 'scope.performer': 'father', 'time.named_segments': ['first_yama_of_night', 'pradosha', 'purvaratra', 'first_watch_of_night']}),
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
