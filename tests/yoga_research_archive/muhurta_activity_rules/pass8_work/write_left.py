"""Regenerate pass8_work/report_left.md from ledger + work_name_map.json (run worknorm.py first)."""
import json
m=json.load(open('pass8_work/work_name_map.json'));L=json.load(open('pass8_work/ledger.json'))
e=m['extended_primary_works'];c=m['core29_groups'];last=list(L['batches'])[-1]
rows=sorted(((v['open'],k) for k,v in e.items() if v['open']),reverse=True);zero=sorted(k for k,v in e.items() if not v['open'])
o=[]
o.append("Resume from `pass8_work/ledger.json`. The last batch is **%s**, a clean boundary; the next batch is **%s**. Done and left:\n"%(last,L['next_batch']))
o+=["1. **Core-29, priority 1 and 2: DONE.** All 406 core-29 text × main-activity pairs have a record or a nothing-found entry (0 open).",
"2. **Core non-gating recheck (69 records): DONE** in B57.",
"3. **Priority 3, the 406 not-formalized records:** an architecture issue (section 7); no research needed.",
"4. **Extended sweep (source_set=\"extended_list\"):**",
"   - the **140 extended priority-1 records: DONE** (B59–B65); the **189 extended non-gating records: DONE** (B66);",
"   - **work-name normalization: DONE (B71)** in `pass8_work/work_name_map.json` (built by `pass8_work/worknorm.py`; rules.json unchanged): 168 raw names → 29 core-29 groups, 33 extended primary works, 11 modern/secondary and 2 editorial names (not swept);",
"   - **new-pair sweep: PARTLY DONE.** Works at 0 open pairs: %s."%'; '.join(zero),
"   - **Exact open pairs now** (59 activities in rules.json; open = no record and no NF entry for the work): extended primary works **%d** in %d works; core-29 texts × all 59 activities **%d**; total **%d**."%(m['open_pairs_extended_primary'],len(rows),m['open_pairs_core29_all_activities'],m['open_pairs_extended_primary']+m['open_pairs_core29_all_activities']),
"     - per extended work: "+"; ".join("%s %d"%(k,v) for v,k in rows)+".",
"     - per core-29 group: "+"; ".join("%s %d"%(k.split(' (')[0],v['open']) for k,v in sorted(c.items()))+".",
"   - **Left, in this order:** core-29 (the Smṛtis / Dharmasūtras group, B101, and the 16 Gṛhya Sūtras, B102, are done): the Brāhmaṇas group (B103_core_brahmana, next; sweep with `pass8_work/csweep.py`), then the Saṃhitās (Ṛgveda, Atharvaveda), Śrauta Sūtras, Epics (Mahābhārata, Rāmāyaṇa), Kāvyas (Kumārasambhava, Naiṣadhīya), the Saṃskāra Nibandhas (Saṃskāra Gaṇapati, Kaustubha, Ratnamālā) and the Brahma Purāṇa; then the extended Nibandhas (Nirṇayasindhu, Dharmasindhu, Caturvarga-cintāmaṇi, Vīramitrodaya, Brahmakarmasamuccaya), Purāṇa sections (Garuḍa, Viṣṇu, Matsya, Mārkaṇḍeya, Brahmavaivarta, Devībhāgavata), Bṛhadāraṇyaka, and Vāstu works (Viśvakarma Prakāśa, Kāmika Āgama).",
"   - Method for whole-text sweeps (B74 on): `pass8_work/kw59.py` keyword regexes per activity, `pass8_work/xsweep.py` to list hits, `pass8_work/nfb.py` to build NF entries; for very noisy texts only the hits that also hold a time term (kw59.TIME) are read, and the NF `searched` field says so.",
"   - **Muhūrta Gaṇapati page images: NOT YET TRIED** (archive.org MuhurtaGanapati1885NavalKishorePress, 328 MB PDF; range-fetch like `pass8_work/ns_fetch_pages.py`; re-read the 4 MG records).",
"5. After each batch: `python3 pass8_work/make_reports.py`, then `python3 pass8_work/worknorm.py` and `python3 pass8_work/write_left.py`.\n"]
open('pass8_work/report_left.md','w').write("\n".join(o)+"\n")
