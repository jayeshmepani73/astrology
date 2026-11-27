"""B71 helper: normalize work names (working map only; rules.json untouched) and count open (activity, work) pairs exactly."""
import json,re,collections,sys
sys.path.insert(0,'pass8_work');import lib8
R=lib8.load('rules.json');A=lib8.load('rules_pass8_additions.json')['records'];N=lib8.load('nothing_found_pass8.json')['pairs']
CORE=lib8.load('pass8_work/core29.json')
ACTS=sorted(R)
# ordered (regex, canonical, class) rules; class: core | extended_primary | modern_secondary | editorial
RULES=[
 (r'^(Narada|Parasara|Angirasa|Katyayana|Brhaspati|Yama) Smrti|^(Apastamba|Vasistha|Vaikhanasa|Gautama|Baudhayana) ?Dharmasutra|^Manusmrti|^Yajnavalkya ?(Smrti|smrti)','Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)','core'),
 (r'^Nirnayasindhu','Nirnayasindhu (Kamalakara)','extended_primary'),
 (r'^Srauta Sutras','Srauta Sutras','core'),
 (r'Brahmana( \(|$)','Brahmanas','core'),
 (r'^Naishadhiyacharita','Naishadhiyacharita with commentary (Mallinatha/Narayana)','core'),
 (r'^Apastamba Grhyasutra','Apastamba Grhyasutra','core'),
 (r'^Asvalayana Grhyasutra','Asvalayana Grhyasutra','core'),
 (r'^Sankhayana Grhyasutra','Sankhayana Grhyasutra','core'),
 (r'^Brahmakarmasamuccaya|^Baudhayaniya Brahmakarmasamuccaya','Baudhayaniya Brahmakarmasamuccaya','extended_primary'),
 (r'^Brahmavaivartapurana','Brahmavaivarta Purana','extended_primary'),
 (r'^BrhadaranyakaUpanisad','Brhadaranyaka Upanisad','extended_primary'),
 (r'^Devibhagavatapurana','Devibhagavata Purana','extended_primary'),
 (r'^Brhat Samhita','Brhat Samhita (Varahamihira)','extended_primary'),
 (r'^Jyotirnibandha','Jyotirnibandha (Shivaraja)','extended_primary'),
 (r'^Kalaprakasika','Kalaprakasika','extended_primary'),
 (r'^Muhurta Chintamani','Muhurta Chintamani','extended_primary'),
 (r'^Muhurta Martanda','Muhurta Martanda (Narayana)','extended_primary'),
 (r'^Naradasamhita blog witness','Narada Samhita (Jyotisha)','extended_primary'),
 (r'^VrddhaVasisthaSamhita|^Vasishtha Samhita','Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)','extended_primary'),
 (r'^Vis[hn]u Purana|^Visnu Purana','Vishnu Purana','extended_primary'),
 (r'^Drik|^Muhurtha \(B\.V\.Raman\)|^Saam TV|^Gujarati Vishwakosh|^Shri BhumaNiketan','MODERN','modern_secondary'),
 (r'^Editorial|^Unidentified','EDITORIAL','editorial'),
]
CORE_NAMES={v:k for k,vs in CORE.items() for v in vs}
CORE_NAMES.update({k:k for k in CORE})  # canonical group names (used by B101/B102 group-level entries) are core too
def canon(w):
    if w in CORE_NAMES:return CORE_NAMES[w],'core'
    for rx,c,cl in RULES:
        if re.search(rx,w):
            if c=='MODERN' or c=='EDITORIAL':return w,cl
            return (CORE_NAMES.get(c,c),cl)
    return w,'extended_primary'
def pairs():
    raw=collections.defaultdict(set);src=collections.defaultdict(collections.Counter)
    for a in R:
        for r in R[a]['rules']:
            if r.get('record_type')=='source_bundle':continue
            w=r.get('source_work') or r.get('work')
            if w:raw[w].add(a);src[w]['rules']+=1
    for r in A:raw[r['source_work']].add(r['activity']);src[r['source_work']]['add']+=1
    for n in N:raw[n['work']].add(n['activity']);src[n['work']]['nf']+=1
    return raw,src
if __name__=='__main__':
    raw,src=pairs();M={};CW=collections.defaultdict(set);W=collections.defaultdict(set);Wsrc=collections.defaultdict(collections.Counter)
    for w in raw:
        c,cl=canon(w);M[w]=dict(canonical=c,cls=cl)
        if cl=='extended_primary':W[c]|=raw[w];Wsrc[c].update(src[w])
        if cl=='core':CW[c]|=raw[w]
    naive=sum(59-len(raw[w]) for w in raw if canon(w)[1]=='extended_primary' or w not in CORE_NAMES)
    per={c:dict(covered=len(W[c]),open=59-len(W[c]),open_activities=sorted(set(ACTS)-W[c]),counts=dict(Wsrc[c])) for c in sorted(W)}
    tot=sum(v['open'] for v in per.values())
    for c in CORE:CW.setdefault(c,set())
    cper={c:dict(covered=len(CW[c]),open=59-len(CW[c]),open_activities=sorted(set(ACTS)-CW[c])) for c in sorted(CW)}
    ctot=sum(v['open'] for v in cper.values())
    out=dict(note='Working map only (pass 8, B71). rules.json is not changed. Classes: core = maps to a core-29 text; extended_primary = primary-source extended work; modern_secondary/editorial = not swept for new pairs.',generated=lib8.now(),activities=len(ACTS),raw_names=len(raw),map=M,extended_primary_works=per,open_pairs_extended_primary=tot,core29_groups=cper,open_pairs_core29_all_activities=ctot)
    lib8.save('pass8_work/work_name_map.json',out)
    print('core groups',len(cper),'core open',ctot,'raw names',len(raw),'extended primary works',len(W),'open pairs',tot)
    for c,v in sorted(per.items(),key=lambda x:x[1]['open']):print(v['covered'],v['open'],'|',c)
