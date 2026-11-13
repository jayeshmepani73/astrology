"""Pass7d: apply text-wins corrections (edits7d.E) to rules.json from the pass7c snapshot; fix derived precedence/conflict wording; new conflicts. Validates before writing."""
import json,sys,copy,datetime,re,unicodedata,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'pass7d_work'))
import edits7d as ED
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
S=P/'revisions/pass7c_snapshot'
def norm(s):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
def found(q,lc):
    T=norm((P/lc).read_text(errors='ignore'))
    if lc==ED.MC:T=norm(re.sub(r'(?m)^:+','',(P/lc).read_text()))
    q=norm(q);return q in T or q.replace(' ','') in T.replace(' ','')
for f in ['rules.json','precedence_pass7.json','changes.json','validation.json','CHANGELOG.md']:
    if (P/f).read_bytes()!=(S/f).read_bytes():raise SystemExit('not at pass7c state: '+f)
before=json.loads((S/'rules.json').read_text());d=copy.deepcopy(before)
B={r['id']:(a,r) for a,v in before.items() for r in v['rules']}
errors=[];log=[]
for i,ch,basis,q,lc in ED.E:
    if not found(q,lc):errors.append('source quote not found %s %s'%(i,q[:40]))
    a,_=B[i];r=next(x for x in d[a]['rules'] if x['id']==i)
    hist=r.setdefault('pass7d_history',[])
    move=ch.pop('_move_to',None) if '_move_to' in ch else None
    for k,v in ch.items():
        old=r.get(k)
        if v is None:
            if k in r:r.pop(k);hist.append(dict(revision='pass7d',field=k,before=old,after=None,basis=basis));log.append((i,k,old,None))
            continue
        if old==v:continue
        r[k]=v;hist.append(dict(revision='pass7d',field=k,before=old,after=v,basis=basis));log.append((i,k,old,v))
    for k,v in [('revision','pass7d'),('change_status','changed_pass7d')]:
        hist.append(dict(revision='pass7d',field=k,before=r.get(k),after=v,basis='record corrected in pass7d'));r[k]=v
    r['pass7d_source_quote']=q;r['pass7d_source_local_copy']=lc
    if r.get('pass7c_quote_conflict'):r['pass7c_quote_conflict_status']='corrected_in_pass7d'
    if move:
        d[a]['rules']=[x for x in d[a]['rules'] if x['id']!=i]
        tl=d[move]['rules'];k=next((n for n,x in enumerate(tl) if x['id']=='TRAVEL-019'),len(tl)-1)
        tl.insert(k+1,r);r['pass7d_previous_activity']=a;hist.append(dict(revision='pass7d',field='activity',before=a,after=move,basis=basis));log.append((i,'activity',a,move))
    ch['_move_to']=move if move else None
    if ch.get('_move_to') is None:ch.pop('_move_to',None)
A={r['id']:(a,r) for a,v in d.items() for r in v['rules']}
if set(A)!=set(B):errors.append('ID set changed')
changed=sorted(i for i in A if A[i][1]!=B[i][1] or A[i][0]!=B[i][0])
if set(changed)!={e[0] for e in ED.E}:errors.append('changed set mismatch %s'%(set(changed)^{e[0] for e in ED.E}))
for i in changed:
    for h in A[i][1]['pass7d_history']:
        if h['field']=='activity':continue
        if h['before']!=B[i][1].get(h['field']):errors.append('history before mismatch %s %s'%(i,h['field']))
# ---- precedence statement + conflict title wording (derived pass7 artifacts)
prec=json.loads((P/'precedence_pass7.json').read_text());art=[]
for s in prec['source_stated_precedence_statements']:
    if "parent's death" in s['statement']:
        old=s['statement'];s['statement']=('Muhurta Martanda 4.51, Martandavallabha: the Jyotishprakasha exception (marriage within a month after shanti and gift of a cow, vagdana redone) applies to a grown girl, '
          'even on the death of the parents (mother and father) ("पित्रोर्मरणेपि"); Bhrigu\'s bar stands otherwise (commentary-local)')
        s['pass7d_history']=[dict(revision='pass7d',field='statement',before=old,after=s['statement'],basis='"a parent\'s death" → even on the death of the parents (mother and father)')];art.append(('precedence_pass7.json',s['record_id'],old,s['statement']))
cf=json.loads((P/'conflicts_pass7.json').read_text())
for c in cf['conflicts']:
    if c['id']=='P7-C09':
        old=c['title'];c['title']=old.replace('MM commentary restricts JP to praudha on parent death','MM commentary: JP applies to a grown girl (praudha), even on the death of the parents (पित्रोर्मरणेपि)')
        if c['title']!=old:c['pass7d_history']=[dict(revision='pass7d',field='title',before=old,after=c['title'],basis='text wins: पित्रोः = mother and father; मरणेपि = even on')];art.append(('conflicts_pass7.json','P7-C09',old,c['title']))
        else:errors.append('P7-C09 wording not found')
# ---- new conflicts exposed by corrections (verbatim, unresolved)
def Q(i):return A[i][1]['quote']
NEW=[dict(id='P7D-C01',status='UNRESOLVED',title='Simanta and Guru/Shukra combustion: Raman ignores combustion; Piyushadhara limits the no-fault rule',
   record_ids=['SIMANTONNAYANA-008','SIMANTONNAYANA-012'],readings={'SIMANTONNAYANA-008':Q('SIMANTONNAYANA-008'),'SIMANTONNAYANA-012':ED.PL1+' '+ED.PL2},
   exposed_by='SIMANTONNAYANA-012 correction (pass7d)'),
 dict(id='P7D-C02',status='UNRESOLVED',title='Annaprashana and the year: VVS "संवत्सरे वा" (gloss "वर्ष पर्यन्त") vs Narada-in-Nirnayasindhu "संवत्सरे वा संपूर्णे" and Shankha "संवत्सरेऽन्नप्राशनम्"',
   record_ids=['ANNAPRASHANA-017','ANNAPRASHANA-007-P3C01','ANNAPRASHANA-007-P3C03'],readings={'ANNAPRASHANA-017':ED.AQ+' / '+ED.AG,'ANNAPRASHANA-007-P3C01':Q('ANNAPRASHANA-007-P3C01'),'ANNAPRASHANA-007-P3C03':Q('ANNAPRASHANA-007-P3C03')},
   exposed_by='ANNAPRASHANA-017 correction (pass7d): with "after a year" removed, VVS (up to a year, per the gloss) and Narada (when the year is complete) read differently'),
 dict(id='P7D-C03',status='UNRESOLVED',title='Jatakarma during another impurity: Dharmasindhu Marathi translation says birth impurity ("सपिंडाचें सोयर"); the 1907 Sanskrit says "अन्यसपिंडाशौचमध्ये" (impurity unspecified)',
   record_ids=['JATAKARMA-004-P3C03'],readings={'TransLiteral Marathi':ED.J3,'Khemraj 1907 Sanskrit p.144':ED.S3},exposed_by='JATAKARMA-004 settlement (pass7d)')]
for c in NEW:c['note']='Readings kept verbatim; no winner, union or intersection imposed.'
NOTES=[dict(id='P7D-N01',title='Cradling day list: MC 5.15 and Muhurta Ganapati 14.52 give the same set (32/12/16/18/10); the record claim that they differ is withdrawn',record_ids=['CRADLING-001-P3C01','CRADLING-002']),
 dict(id='P7D-N02',title='GRIHA_PRAVESH_AFTER_TRAVEL-002 (now under travel) overlaps TRAVEL-019 (same MC 11.80–81); not merged, IDs kept',record_ids=['GRIHA_PRAVESH_AFTER_TRAVEL-002','TRAVEL-019']),
 dict(id='P7D-N03',title='Surgery: 4th/9th/14th prescribed in Raman p.167 and KP p.162; no surgery record in the corpus avoids them, so no new conflict inside the activity',record_ids=['SURGERY_MEDICAL-005','SURGERY_MEDICAL-001-P3C05'])]
# architecture
man=json.loads((P/'sources/pass7d/architecture_manifest_at_start.json').read_text())
if errors:print(json.dumps(errors,ensure_ascii=False,indent=1));raise SystemExit('FAILED; nothing written')
W=lambda f,o:(P/f).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
W('rules.json',d);W('precedence_pass7.json',prec);W('conflicts_pass7.json',cf)
W('conflicts_pass7d.json',dict(revision='pass7d',timestamp=STAMP,conflicts=NEW,notes=NOTES,prior_registers_unchanged_except='conflicts_pass7.json P7-C09 title wording (history kept)'))
json.dump(dict(STAMP=STAMP,changed=changed,log=log,art=art,new=NEW,notes=NOTES),open(P/'pass7d_work/apply_data.json','w'),ensure_ascii=False,indent=1)
print('changed',len(changed),changed);print('field changes',len(log));print('artifact wording changes',len(art))
