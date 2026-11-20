"""B66: recheck of the 189 extended non-gating records, same method as B57 (quote re-verified in a local copy; timing words reviewed by hand)."""
import add8,json,sys,lib8
sys.path.insert(0,'pass8_work')
G=json.load(open('extraction_gaps_pass8.json'));R=json.load(open('rules.json'))
idx={r['id']:(a,r) for a,v in R.items() for r in v['rules']}
core=[t['text'] for t in G['primary_text_matrix']]
cw=lambda w: w in core or any(w in c for c in core) or w in ('Baudhayana Grhyasutra','Visnu Smrti','Samskara Ratnamala (Bhatta Gopinatha Dikshita)')
rs=[g for g in G['records'] if g['category']=='non_gating' and not cw(g['work'])]
assert len(rs)==189
YJ='sources/pass5/gretil_txt/sa_yAjJavalkyasmRti.txt';KP='sources/kalaprakashika_ocr.txt'
FIXLC={'SAGAI_VAGDANA-004':'sources/pass6/typed/mc_raw.txt','SAGAI_VAGDANA-005':'sources/pass6/typed/mc_raw.txt',
 'JATAKARMA-015':'sources/pass7/ia_texts/in.ernet.dli.2015.485552__djvu.txt',
 'CHHATHI_SHASHTHI_PUJA-002':'sources/pass2/brahmavaivarta_2_43.txt','CHHATHI_SHASHTHI_PUJA-003':'sources/pass2/brahmavaivarta_2_43.txt',
 'NAMKARANA-015':'sources/pass2/brhadaranyaka.txt','ANNAPRASHANA-008-P3C01':'sources/z130710001733_body.txt','ANNAPRASHANA-008-P3C02':'sources/z130710001733_body.txt',
 'CONTRACTS-012':YJ,'CONTRACTS-013':YJ,'CONTRACTS-015':YJ,'CONTRACTS-016':YJ,'CONTRACTS-014':'sources/pass2/yajnavalkya.txt',
 'UPAKARMA-023':KP,'UPAKARMA-024':KP,'UPAKARMA-032':KP}
RELOC_NOTE={'JATAKARMA-015':' Quote located in the Vidyāmādhavīya vol. II djvu text, where the Nārada verse is quoted; the NS page itself was not re-read.'}
S={
 'VIVAH-009':'Kept non-resolving: MC 6.100 waives star/tithi/karaṇa/lagna checks for godhūli, while 6.102 adds restrictions; both kept. The godhūli span is now read in B59; formalizing the waiver is architecture.',
 'VIVAH-110':'Kept non-gating: a report of a practice (marriage in the dark fortnight or an inauspicious day), as an exception, not a selection rule.',
 'GARBHADHANA-006':'Kept non-gating: "trirātrānta" is an offset counted from the start of the rite (after three nights), not a calendar selection.',
 'CHHATHI_SHASHTHI_PUJA-003':'Kept non-resolving (scope): the monthly bright-sixth festival is a separate observance; do not transfer it to the neonatal sixth-day rite.',
 'CHHATHI_SHASHTHI_PUJA-033':'Kept non-gating: "this night" is the rite\'s own night (relative to birth), not a calendar selection.',
 'VIDYARAMBHA-001-P3C03':'Kept non-gating: this sub-claim is the Gaṇeśa/Viṣṇu/Vāṇī worship; the tithi, weekday and star clauses of the same verse are the sibling sub-claims.',
 'UPAVESHANA-001-P3C02':'Kept non-gating: this sub-claim is the Varāha/Earth worship; the tithi, month and star clauses of the same verse are the sibling sub-claims.',
 'GRIHA_PRAVESH_NEW-004-P3C01':'Kept non-resolving: the pūrṇā-tithi rule depends on the door-facing input (east), and "fulla" is not a defined class here. Door orientation is a user input (architecture).',
 'GRIHA_PRAVESH_OLD-056':'Kept non-resolving: the star depends on the door direction (door-orientation input; architecture).',
 'GRIHA_PRAVESH_NEW-100':'Kept non-resolving: night entry with Moon strength / day entry with Sun strength is a conditional quoted by the commentary; "strength" is not defined in the passage.',
 'GRIHA_PRAVESH_NEW-101':'Kept non-resolving: "amṛtasiddhi" tithi-vāra-nakṣatra yogas are named but not listed in the passage.',
 'GRIHA_PRAVESH_OLD-032':'Kept non-resolving: generic benefic/malefic house placement; no lagna class.',
 'GRIHA_PRAVESH_AFTER_TRAVEL-036':'Kept non-resolving: generic benefic/malefic house placement; no lagna class.',
 'GRIHA_PRAVESH_AFTER_TRAVEL-043':'Kept non-resolving: "sulagne" names no lagna.',
 'GRIHA_PRAVESH_AFTER_TRAVEL-077':'Kept non-gating: "on the entry day, in a good lagna" refers back to the entry rule; only the vāstu worship is new.',
 'GRIHA_PRAVESH_NEW-083':'Kept non-gating: entry sequence with the water-pot (no time word; "ayan" hit was in praveśayanti).',
 'TRAVEL-089':'Kept non-resolving: Rāmāyaṇa narrative. Note: the quote itself places the Vijaya muhūrta at midday (compare NS 29.146 Abhijit, B61).',
 'SOWING-004-P3C03':'Kept non-resolving: "saumyodaye" (benefic rising) without a lagna class; weekday clause is the sibling sub-claim.',
 'HARVEST-003-P3C03':'Kept non-resolving: as SOWING-004-P3C03.',
 'CONTRACTS-014':'Kept non-gating: calendar recording (year, month, fortnight, day written in the deed), not selection.',
 'IDOL_PRATISHTHA-020':'Kept non-gating: adhivāsa duration (three nights or one).',
}
RECLASS={'PROPERTY_PURCHASE-001-P3C02':'Re-check finds this computable given planet positions: the weekday lord (planet) must be in the rising sign at the moment of the transaction. It was classed non-resolving; flagged for the Rule Architect to reclassify (needs planetary longitudes, an astronomical input).'}
cors=[];cnt={}
for g in rs:
    rid=g['record'];a,r=idx[rid];lc=FIXLC.get(rid,r.get('local_copy'));q=r.get('quote') or ''
    nr=g['role']=='NON_RESOLVING_EVIDENCE';base='confirmed_'+('non_resolving' if nr else 'non_gating')
    ok=bool(q) and bool(lc) and lib8.found(q,lc)
    if rid in RECLASS:
        note,st=RECLASS[rid],'reclass_candidate: computable with astronomical input'
    elif ok:
        why=(g.get('dsl_note') or g.get('why_not_executed') or '');why=('; '.join(why) if isinstance(why,list) else str(why))[:160]
        if nr: dflt="Kept non-resolving on the record's stated reason (%s). Quote re-verified in the local copy; no pass-8 evidence changes it."%why
        else: dflt="Kept non-gating (%s, factor %s): quote re-verified in the local copy; a keyword scan of the quote found no timing word; record's reason: %s."%(g['role'],g['factor'],why)
        note=S.get(rid,dflt)
        if rid in FIXLC: note+=' Local copy re-located: %s.'%lc+RELOC_NOTE.get(rid,'')
        st=base
    else:
        why='the record has no quote' if not q else 'no local copy holds the quote (searched all of sources/)'
        note=S.get(rid,'Classification kept on the record\'s own text (%s role, factor %s).'%(g['role'],g['factor']))+' Not re-verified: %s.'%why
        st=base+'_not_reverified';q=None;lc=None
    if not ok and rid in RECLASS: q=None;lc=None
    cnt[st]=cnt.get(st,0)+1
    cors.append(dict(record_id=rid,field='pass8_nongating_recheck',old_value=None,new_value=note,evidence_quote=q if q else None,evidence_local_copy=lc,evidence_source=r.get('citation'),gap_category='non_gating',status_after=st))
print(cnt)
add8.add('B66_ext_nongating_recheck',dict(source_work='(recheck of existing records, extended set)',source_class='custom',text_type='recheck',edition='various (see each correction)',url='',witness='various',source_set='extended_list',core_29_text=None),[],cors=cors)
