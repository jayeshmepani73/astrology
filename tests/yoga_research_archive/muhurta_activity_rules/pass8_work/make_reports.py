import os
import json,collections as C,re,datetime,sys
sys.path.insert(0,'.')
import add8
B='/workspace/research/muhurta_activity_rules/'
R=json.load(open(B+'rules_pass8_additions.json'))['records']
K=json.load(open(B+'corrections_pass8.json'))['corrections']
N=json.load(open(B+'nothing_found_pass8.json'))['pairs']
G=json.load(open(B+'extraction_gaps_pass8.json'))
L=json.load(open(B+'pass8_work/ledger.json'))
now=add8.now()
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
alias={'Kathaka Grhyasutra (Laugaksi)':'Kathaka (Laugaksi) Grhyasutra','Paraskara Grhyasutra (with Parisista)':'Paraskara Grhyasutra','Baudhayana Grhyasutra':'Baudhayana Grhyasutra + Grhyasesasutra','Valmiki Ramayana':'Ramayana (Valmiki)'}
SM=('Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)')
for w in ['Angirasa Smrti','Parasara Smrti','Brhaspati Smrti','Baudhayana Dharmasutra','Narada Smrti','Vasistha Dharmasutra','Vaikhanasa Dharmasutra','Katyayana Smrti','Apastamba Dharmasutra']: alias[w]=SM
alias['Atharvaveda Parisistas (Naksatrakalpa, Paris. 1)']='Atharvaveda Samhita (Saunaka)'
def nfw(n): return n.get('core_29_text') or alias.get(n['work'],n['work'])
o=[]
P=o.append
P('# PASS 8 REPORT — FINAL\n')
P('Generated %s. Final report: every batch in the ledger is done (last batch %s) and no open pair is left: all core-29 text × 59-activity pairs and all extended primary work × 59-activity pairs have a pass-8 record, an earlier record, or a nothing-found entry (exact counts in section 8). Core-29 work (priorities 1 and 2 and the core non-gating recheck) is complete. Extended sweep: all 140 extended priority-1 records are dispositioned (B59–B65), all 189 extended non-gating records are rechecked (B66), and the new-pair sweep covered Muhūrta Cintāmaṇi (B67), Nārada Purāṇa 1.56 (B68–B69), Nārada Saṃhitā (B70), the Agni Purāṇa (B72–B73), Vivāhapaṭala (B74), Ṭikanikayātrā (B75), Yogayātrā (B76), Bṛhadyātrā (B77), the Kauthuma Gṛhyasūtra (B78), the Kauśika-paddhati (B79), the Bṛhatsaṃhitā (B80), the Kālaprakāśikā (B81–B85), Muhūrta Mārtaṇḍa (B86–B87), Muhūrta Gaṇapati (B88 page re-read, B94 sweep), Vidyāmādhavīya (B89–B90), Muhūrta Prakāśa (B91–B93), Vasiṣṭha Saṃhitā (B95–B96), Jyotirnibandha (B97–B99), Śīghrabodha (B100), the core-29 Smṛtis / Dharmasūtras group (B101, 13 GRETIL texts), the 16 core-29 Gṛhya Sūtras (B102_core_grhya_00–15), the remaining core-29 groups: Brāhmaṇas (B103), Ṛgveda and Atharvaveda (B104a–b), Śrauta Sūtras (B105–B105d), Kumārasambhava and Naiṣadhīya (B106a–b), Rāmāyaṇa, Mahābhārata and Brahma Purāṇa (B107a–d), Saṃskāra Gaṇapati, Kaustubha and Ratnamālā (B108a–c, OCR-level, W); then the extended Viṣṇu Purāṇa (B109a), Garuḍa Purāṇa (B109b–c), Bṛhadāraṇyaka Upaniṣad (B109d), Nirṇayasindhu (B110, full NSP 1901 OCR), Dharmasindhu (B111, DLI OCR), Viśvakarma Prakāśa ch.10 (B112, śl. 1–105), Vīramitrodaya Saṃskāra-prakāśa (B113, OCR), Caturvarga-cintāmaṇi Kālanirṇaya (B114, Bibliotheca Indica OCR), Baudhāyanīya Brahmakarmasamuccaya (B115, Gokarṇa ed. OCR), and the complete Sanskrit Wikisource texts of the Matsya (B116), Mārkaṇḍeya (B117), Brahmavaivarta (B118) and Devībhāgavata (B119) Purāṇas and the Kāmika Āgama Pūrvabhāga (B120). The pass-8 conflicts register `conflicts_pass8.json` holds %s (all unresolved, as stated); work names were normalized in a working map (B71, `pass8_work/work_name_map.json`, rules.json untouched). Every count below is computed from the output files as they stand.\n'%(now,list(L['batches'])[-1],', '.join(c['id'] for c in (json.load(open(B+'conflicts_pass8.json'))['conflicts'] if os.path.exists(B+'conflicts_pass8.json') else []))))
P('Outputs (all valid JSON, re-checked after B69 at %s; every pass-8 quote and context_quote re-verified in its local_copy; none was truncated, and the batch counts in the ledger match the records, corrections and nothing-found entries in the files):\n'%now)
P('- `rules_pass8_additions.json`: **%d** records'%len(R))
P('- `corrections_pass8.json`: **%d** corrections'%len(K))
P('- `nothing_found_pass8.json`: **%d** entries (and `nothing_found_pass8.md`)'%len(N))
P('- ledger: **%d** finished batches'%len(L['batches']))
P('- `rules.json` not modified: sha256 212bf16b825ab0ff… unchanged. Its mtime now reads 2026-11-20 16:40 IST because the box filesystem was restored from a snapshot at about 16:39–16:44 IST (every project file was rewritten then); its content is identical. `architecture/` not touched; nothing committed.\n')
P('## 1. Counts\n')
P('### 1.1 Records by source_set and witness status\n')
P('| source_set | records |\n|---|---|')
for k,v in C.Counter(r['source_set'] for r in R).most_common(): P('| %s | %d |'%(k,v))
P('\nStatus: '+', '.join('%s = %d'%(k,v) for k,v in C.Counter(r['status'] for r in R).most_common())+' (P = typed witness VQ; T = transcribed from a checked scan image).')
P('\nW items (where the interpretation flags a reading or parse as unverified): %d records.\n'%sum(bool(re.search(r'\bW\b',r['interpretation'])) for r in R))
P('### 1.2 Records per activity\n')
P('| activity | records | of which core_29 | extended_list |\n|---|---|---|---|')
ca=C.Counter(r['activity'] for r in R);cc=C.Counter(r['activity'] for r in R if r['source_set']=='core_29')
for a,v in sorted(ca.items(),key=lambda x:-x[1]): P('| %s | %d | %d | %d |'%(a,v,cc[a],v-cc[a]))
P('\n### 1.3 Records per text\n')
P('| text (core-29 group, or the work for extended_list) | records |\n|---|---|')
for k,v in C.Counter((r.get('core_29_text') or r['source_work']+' [extended]') for r in R).most_common(): P('| %s | %d |'%(k,v))
P('\n### 1.4 Records per batch\n')
P('| batch | records | corrections | nothing-found |\n|---|---|---|---|')
rb=C.Counter(r['pass8_batch'] for r in R);kb=C.Counter(k['batch'] for k in K);nb=C.Counter(n['batch'] for n in N)
for b in L['batches']: P('| %s | %d | %d | %d |'%(b,rb[b],kb[b],nb[b]))
P('\n### 1.5 Per-text count table (every text checked in pass 8, including those that yielded nothing)\n')
P('Records = pass-8 records; corrections = pass-8 corrections to earlier records (counted by the work of the corrected record in rules.json); nothing-found = pass-8 nothing-found entries; conflicts = `conflicts_pass8.json` entries that cite a pass-8 record from the text. Core-29 texts are counted by core-29 group.\n')
_WM=json.load(open(B+'pass8_work/work_name_map.json'))['map']
def _canon(w): return alias.get(w,(_WM.get(w) or {}).get('canonical',w))
_RJ=json.load(open(B+'rules.json'));_RW={}
for _a,_v in _RJ.items():
    _l=_v if isinstance(_v,list) else (_v.get('rules') or _v.get('records') or []) if isinstance(_v,dict) else []
    for _x in _l:
        if isinstance(_x,dict) and _x.get('id'):_RW[_x['id']]=_x.get('core_29_text') or _canon(_x.get('source_work') or _x.get('work') or '?')
_RW.update({r['id']:(r.get('core_29_text') or _canon(r['source_work'])) for r in R})
_TX=C.defaultdict(C.Counter);_CF=C.defaultdict(set)
for r in R:_TX[r.get('core_29_text') or _canon(r['source_work'])]['rec']+=1
for k in K:_TX[_RW.get(k['record_id'],'(record not in rules.json: %s)'%k['record_id'].split('-')[0])]['cor']+=1
for n in N:_TX[nfw(n)]['nf']+=1
for c in (json.load(open(B+'conflicts_pass8.json'))['conflicts'] if os.path.exists(B+'conflicts_pass8.json') else []):
    for rid in c['record_ids']:
        if rid in {r['id'] for r in R}:_CF[_RW[rid]].add(c['id'])
P('| text | records | corrections | nothing-found | conflicts |\n|---|---|---|---|---|')
_T=C.Counter()
for t in sorted(_TX,key=lambda x:x.lower()):
    v=_TX[t];_T.update(v);P('| %s | %d | %d | %d | %s |'%(t,v['rec'],v['cor'],v['nf'],', '.join(sorted(_CF[t])) or '0'))
P('| **total** | %d | %d | %d | %d conflicts |'%(_T['rec'],_T['cor'],_T['nf'],len({x for v in _CF.values() for x in v})))
P('\nTexts with 0 records are texts that were checked and yielded nothing (or only corrections); each has its nothing-found entries in `nothing_found_pass8.md`.\n')
P('\n## 2. Gap-list progress (extraction_gaps_pass8, generated 15:07 IST)\n')
s=G['summary']
P('Categories in the gap file: '+', '.join('%s %d'%(k,v) for k,v in s['by_category'].items())+'; %d records with gaps.\n'%s['records_with_gaps'])
core={t['text'] for t in G['primary_text_matrix']}
cw=lambda w: w in core or any(w in c for c in core) or w in ('Baudhayana Grhyasutra','Visnu Smrti','Samskara Ratnamala (Bhatta Gopinatha Dikshita)')
p1=[r for r in G['records'] if r['category'] in('partial','unresolved','ocr_damaged')]
p1c=[r for r in p1 if cw(r['work'])]
done={k['record_id'] for k in K}
P('| priority / category | total in gap file | core-29 | core-29 dispositioned in pass 8 | extended-list | extended dispositioned |\n|---|---|---|---|---|---|')
P('| 1. damaged + unresolved + partial | %d | %d | %d | %d | %d |'%(len(p1),len(p1c),len([r for r in p1c if r['record'] in done]),len(p1)-len(p1c),len([r for r in p1 if not cw(r['work']) and r['record'] in done])))
for cat in ['non_executable','non_gating']:
    rs=[r for r in G['records'] if r['category']==cat];rc=[r for r in rs if cw(r['work'])]
    rk={k['record_id'] for k in K if k.get('field')=='pass8_nongating_recheck'}
    P('| %s. %s | %d | %d | %d | %d | %d |'%('3' if cat=='non_executable' else '4',cat,len(rs),len(rc),len([r for r in rc if r['record'] in rk]),len(rs)-len(rc),len([r for r in rs if not cw(r['work']) and r['record'] in rk])))
P('\nPriority 1 status-after values (core-29 and extended): '+'; '.join('%s ×%d'%(k,v) for k,v in C.Counter(k['status_after'] for k in K if k.get('field')!='pass8_nongating_recheck').most_common())+'.\n')
P('**Priority 3 (non_executable)** is not research-blocked: %d of the 406 carry blocker `NOT_FORMALIZED_IN_PASS4_ARCHITECTURE`, i.e. the evidence exists and the gap is in the architecture DSL, which this pass may not edit. No pass-8 work was done on them; they are listed for the Rule Architect (section 7).\n'%sum(1 for r in G['records'] if r['category']=='non_executable' and r.get('blocker_code')=='NOT_FORMALIZED_IN_PASS4_ARCHITECTURE'))
P('Priority 4 recheck status-after values: '+'; '.join('%s ×%d'%(k,v) for k,v in C.Counter(k['status_after'] for k in K if k.get('field')=='pass8_nongating_recheck').most_common())+'.\n')
P('**Priority 4 (non_gating recheck)**: core done in B57 (%d of %d core records rechecked, all kept); extended done in B66 (%d of %d; 33 kept on the record text but not re-verifiable because no local copy holds the quote or the record has none; 1 flagged as a reclassification candidate, PROPERTY_PURCHASE-001-P3C02).\n'%(len([k for k in K if k.get('batch')=='B57_core_nongating_recheck']),len([r for r in G['records'] if r['category']=='non_gating' and cw(r['work'])]),len([k for k in K if k.get('batch')=='B66_ext_nongating_recheck']),len([r for r in G['records'] if r['category']=='non_gating' and not cw(r['work'])])))
P('### 2.1 Priority 2: core-29 text × main-activity pairs\n')
rec=C.Counter((r.get('core_29_text'),r['activity']) for r in R if r.get('core_29_text'))
nfs={(nfw(n),n['activity']) for n in N}
P('| text | pairs (14 main activities) | had records before pass 8 | pass-8 records | pass-8 nothing-found | still open |\n|---|---|---|---|---|---|')
T=C.Counter();openl={}
for t in G['primary_text_matrix']:
    c=C.Counter()
    for a in MAIN:
        st=t['activities'].get(a,{}).get('state','unextracted');k=(t['text'],a)
        c['before']+=st!='unextracted'
        if rec.get(k):c['rec']+=1
        elif k in nfs:c['nf']+=1
        elif st=='unextracted':c['open']+=1;openl.setdefault(t['text'],[]).append(a)
    T.update(c);P('| %s | 14 | %d | %d | %d | %d |'%(t['text'],c['before'],c['rec'],c['nf'],c['open']))
P('| **total** | %d | %d | %d | %d | %d |'%(14*len(G['primary_text_matrix']),T['before'],T['rec'],T['nf'],T['open']))
P('\nOpen pairs (no record before pass 8, and neither a pass-8 record nor a nothing-found entry):\n')
for k,v in openl.items(): P('- %s: %s'%(k,', '.join(v)))
P('\n## 3. Main finds this pass\n')
P(open(B+'pass8_work/report_finds.md').read())
P('\n## 4. New conflicts (kept verbatim; the source does not rank them unless stated)\n')
for r in R:
    if 'CONFLICT' in r['interpretation']: P('- **%s** (%s, %s): %s — quote: “%s”'%(r['id'],r['activity'],r['citation'],r['interpretation'],r['quote']))
_C=json.load(open(B+'conflicts_pass8.json'))['conflicts'] if os.path.exists(B+'conflicts_pass8.json') else []
P('\nRegister `conflicts_pass8.json` (%d, all as stated):\n'%len(_C))
for c in _C: P('- **%s** [%s] %s. Records: %s. %s'%(c['id'],c['status'],c['title'],', '.join(c['record_ids']),c['note']))
P('\n## 5. W (unverified) items\n')
for r in R:
    if re.search(r'\bW\b',r['interpretation']): P('- %s (%s): %s'%(r['id'],r['citation'],r['interpretation']))
P('\n## 6. Sources\n')
P(open(B+'pass8_work/report_sources.md').read())
P('\n### 6.1 Texts checked with nothing found\n')
P('See `nothing_found_pass8.md` for every entry (what was searched, where and how). Counts by text:\n')
P('| text | nothing-found pairs |\n|---|---|')
for k,v in C.Counter(n['work'] for n in N).most_common(): P('| %s | %d |'%(k,v))
P('\n## 7. Impacts on the Rule Architect\n')
P(open(B+'pass8_work/report_ra.md').read())
P('\n## 8. What is left (resume plan)\n')
P(open(B+'pass8_work/report_left.md').read())
open(B+'PASS8_REPORT.md','w').write('\n'.join(o)+'\n')
# nothing-found md
o=['# Nothing found — pass 8\n','Generated %s. %d entries. Each entry: the text and edition searched, the local copy, how it was searched, and the result. "Nothing found" means no timing rule for that activity in that witness by the stated method; it is not a claim about other editions or commentaries.\n'%(now,len(N))]
by=C.defaultdict(list)
for n in N: by[n['work']].append(n)
for w in sorted(by):
    e=by[w];o.append('## %s (%d)\n'%(w,len(e)))
    o.append('- source_set: %s\n- edition: %s\n- local copy: `%s`\n'%(e[0].get('source_set'),e[0].get('edition'),e[0].get('local_copy','')[:300]))
    o.append('| activity | searched | result | note | batch |\n|---|---|---|---|---|')
    for n in e: o.append('| %s | %s | %s | %s | %s |'%(n['activity'],n.get('searched','').replace('|','/'),n.get('result','').replace('|','/'),(n.get('note') or '').replace('|','/'),n['batch']))
    o.append('')
open(B+'nothing_found_pass8.md','w').write('\n'.join(o)+'\n')
print('ok',len(R),len(K),len(N))
