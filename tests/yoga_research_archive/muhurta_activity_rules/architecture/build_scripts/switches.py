"""PASS7D evidence switches (config.optional_flags). SWITCH predicate nodes are specialised to one branch
before evaluation; record roles/states and profile certificates are pre-computed for every switch combination."""
import itertools
SWITCH_FLAGS = ['include_adjacent_verse_tags', 'include_cross_source_definitions', 'include_cross_source_readings', 'include_synonym_gloss_decodings']
DEFAULTS = {f: True for f in SWITCH_FLAGS}
def key(flags): return ''.join('1' if flags[f] else '0' for f in SWITCH_FLAGS)
def combos():
    for bits in itertools.product([True, False], repeat=len(SWITCH_FLAGS)):
        yield dict(zip(SWITCH_FLAGS, bits))
DEFAULT_KEY = key(DEFAULTS)
def specialize(n, flags):
    if n is None: return None
    if n['op'] == 'SWITCH': return specialize(n['if_on'] if flags[n['flag']] else n['if_off'], flags)
    out = dict(n)
    if 'args' in n: out['args'] = [specialize(a, flags) for a in n['args']]
    if 'arg' in n: out['arg'] = specialize(n['arg'], flags)
    return out
def has_not_stated(n):
    if not n: return False
    if n['op'] == 'NOT_STATED': return True
    if n['op'] == 'SWITCH': return has_not_stated(n['if_on']) or has_not_stated(n['if_off'])
    return any(has_not_stated(a) for a in n.get('args', [])) or has_not_stated(n.get('arg'))
def switch_flags_in(n, acc=None):
    acc = set() if acc is None else acc
    if not n: return acc
    if n['op'] == 'SWITCH':
        acc.add(n['flag']); switch_flags_in(n['if_on'], acc); switch_flags_in(n['if_off'], acc)
    for a in n.get('args', []): switch_flags_in(a, acc)
    if n.get('arg'): switch_flags_in(n['arg'], acc)
    return acc
