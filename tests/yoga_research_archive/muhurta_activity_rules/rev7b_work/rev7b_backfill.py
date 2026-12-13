"""Rev7b: backfill source_activity_pair_support on ACTIVE untagged records (active = not source_bundle and not rule_specification_exclusion).
Adds only: source_activity_pair_support, source_activity_pair_support_basis, source_activity_pair_support_revision, and (unresolved only) source_activity_pair_support_unresolved_reason."""
import json,sys,collections
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'rev7b_work'))
from rev7b_decisions import DEC
NEWF=('source_activity_pair_support','source_activity_pair_support_basis','source_activity_pair_support_revision','source_activity_pair_support_unresolved_reason')
# citation section headings (as written in the citation) that name the activity
HEAD={'Annaprashana':'annaprashana','Arogya-snana':'bath_after_illness','nauka':'boat_building','Rajamudra':'coin_minting','Griha-pravesha':'griha_pravesh_*','Jatakarma':'jatakarma','Nishkramana':'nishkramana','Bheshaja':'starting_medicine','Vrksaropana':'tree_planting','Vidyarambha':'vidyarambha','Atha chaulam':'mundan_chudakarana','Namakarana':'namkarana','Pumsavana':'pumsavana','Simantakala':'simantonnayana','Jatakarma-samskara-vidhi':'jatakarma','Krshi':'sowing/harvest (agriculture, not the specific operation)','vehicle purchase':'vehicle_purchase','Grharambha':'bhoomi_pujan_shilanyas','Murtipratishtha':'idol_pratishtha'}
def active(r):return r['record_type']!='source_bundle' and r.get('rule_specification_exclusion') is not True
def decide(act,r):
    if r['quote'].strip():
        if r['id'] not in DEC:raise SystemExit('no decision for quoted record '+r['id'])
        return DEC[r['id']]
    cit=r['citation'];hd=[k for k in HEAD if k in cit]
    par=(' Split child of '+r['split_from']+' (parent quote not used: decided from own quote only).') if r.get('split_from') else ''
    if hd:return ('unresolved','no_quote_on_record: the citation section heading names the activity ("'+hd[0]+'") but the record carries no quote, so the rule wording cannot be checked.'+par)
    return ('unresolved','no_quote_on_record: citation "'+cit[:80]+'" gives work/chapter/verse or page only and does not name the activity; no quote to decide from.'+par)
def run(write=True):
    d=json.loads((P/'rules.json').read_text());out=[]
    for act,v in d.items():
        for r in v['rules']:
            if 'source_activity_pair_support' in r or not active(r):continue
            if any(k in r for k in NEWF[1:]):raise SystemExit('field clash '+r['id'])
            tag,basis=decide(act,r)
            r['source_activity_pair_support']=tag;r['source_activity_pair_support_revision']='rev7b'
            if tag=='unresolved':r['source_activity_pair_support_unresolved_reason']=basis;r['source_activity_pair_support_basis']='undecidable from own quote and citation'
            else:r['source_activity_pair_support_basis']=basis
            out.append((act,r['id'],tag))
    unused=set(DEC)-{i for a,i,t in out}
    if unused:raise SystemExit('decisions for records not in scope: '+str(sorted(unused)))
    if write:(P/'rules.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    return d,out
if __name__=='__main__':
    d,out=run(write=False);print(len(out),collections.Counter(t for a,i,t in out))
