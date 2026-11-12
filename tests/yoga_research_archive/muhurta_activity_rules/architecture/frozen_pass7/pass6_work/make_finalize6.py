"""Generates finalize_pass6.py from finalize_pass5.py (successor script) with pass6 lists."""
import re
from pathlib import Path
P=Path(__file__).resolve().parent.parent
s=(P/'finalize_pass5.py').read_text()
s=s.replace('sources/pass4/','@@SP4@@').replace('sources/pass5/','@@SP5@@')
k="if r.get('pass4_scope'):lines+=['- Scope contract (pass4):\\n```json\\n'+json.dumps(r['pass4_scope'],ensure_ascii=False,indent=2)+'\\n```']"
assert k in s;s=s.replace(k,'@@P4SCOPE@@')
s=s.replace('import pass5_update as U','import pass6_update as U').replace("'ev_batch'+batch","'ev6_batch'+batch")
s=s.replace('pass5','pass6').replace('Pass5','Pass6').replace('PASS5','PASS6').replace('pass4','pass5').replace('Pass4','Pass5').replace('p4→p5','p5→p6').replace('P5-C','P6-C')
s=s.replace('@@P4SCOPE@@',k+"\n        if r.get('pass5_scope'):lines+=['- Scope contract (pass5):\\n```json\\n'+json.dumps(r['pass5_scope'],ensure_ascii=False,indent=2)+'\\n```']")
s=s.replace('@@SP4@@','sources/pass4/').replace('@@SP5@@','sources/pass5/')
old="for mf in ['sources/pass4/architecture_read_only_manifest.json','sources/pass5/architecture_read_only_manifest.json']:"
assert old in s;s=s.replace(old,old[:-2]+",'sources/pass6/architecture_read_only_manifest.json']:")
def block(s,start,end,new):
    a=s.index(start);b=s.index(end);return s[:a]+new+s[b:]
s=block(s,'STATED=[','stated=[',(P/'pass6_work/f6_stated.py').read_text())
s=block(s,'CF=[','cf=[',(P/'pass6_work/f6_cf.py').read_text())
s=block(s,"rep=['# Pass6 report'","text('PASS6_REPORT.md'",(P/'pass6_work/f6_rep.py').read_text())
s=re.sub(r"'## Pass6 sources','[^']*'","'## Pass6 sources','Vishvakarma Prakasha ch.10, Muhurta Chintamani ch.13 (Wikisource) + Pramitakshara on 13.2 (scan), Yogayatra, Brhatsamhita, Tikanikayatra, AV Parisista, Kauthuma GS, Yajnavalkya, Visnu Smrti, Manu, Gautama, Kausika-paddhati, Brahma/Visnu/Markandeya Puranas, Grhya simanta/return passages, and page-image-checked Samskara Ganapati, Samskara Kaustubha, Jyotirnibandha, Viramitrodaya Samskara Prakasha, Vriddha-Vasishtha Samhita. See source_editions_pass6.md and text_checklist_pass6.md.'",s)
(P/'finalize_pass6.py').write_text(s)
s=(P/'finalize_pass6.py').read_text()
R_=[("previous_status=old,new_status=st,status=st,","previous_status=old,new_status=st,status=st,pass5_status=old,pass6_status=st,"),
("['blocker_id','activity','level','factor','classification','previous_status','new_status',","['blocker_id','activity','level','factor','classification','pass5_status','pass6_status',"),
("'Previous: '+x['previous_status']+' → New: **'","'Pass5: '+x['previous_status']+' → Pass6: **'"),
("'|Text|Group|Status|Pass6 records|","'|Text|Group|Pass5 status|Pass6 status|Pass6 records|"),
("cm.append('|'+t['text']+'|'+t['group']+'|'+t['status']+'|'+str(n)+'|'+t['note'].replace('|','/')+'|'","cm.append('|'+t['text']+'|'+t['group']+'|'+t.get('pass5_status','new')+'|'+t['status']+'|'+str(n)+'|'+(t.get('pass6_note') or t['note']).replace('|','/')+'|'"),
]
for a,b in R_:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace("'|---|---|---|---:|---|---|']","'|---|---|---|---|---:|---|---|']",1)
(P/'finalize_pass6.py').write_text(s)
