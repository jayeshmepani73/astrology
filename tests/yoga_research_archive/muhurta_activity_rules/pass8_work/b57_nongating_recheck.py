import add8,json,sys,re,lib8
sys.path.insert(0,'pass8_work')
G=json.load(open('extraction_gaps_pass8.json'));R=json.load(open('rules.json'))
idx={r['id']:(a,r) for a,v in R.items() for r in v['rules']}
core=[t['text'] for t in G['primary_text_matrix']]
cw=lambda w: w in core or any(w in c for c in core) or w in ('Baudhayana Grhyasutra','Visnu Smrti','Samskara Ratnamala (Bhatta Gopinatha Dikshita)')
rs=[g for g in G['records'] if g['category']=='non_gating' and cw(g['work'])]
assert len(rs)==69
FIXLC={'NAMKARANA-009':'sources/pass2/ashvalayana.txt','NAMKARANA-011':'sources/pass2/apastamba.txt','TRAVEL-009':'sources/pass2/apastamba.txt','NEW_GRAIN_EATING-002':'sources/pass2/apastamba.txt'}
S={
 'SAGAI_VAGDANA-028':'Still non-resolving: the Kaśyapa verse (SRM p.529) asks only for "pañcāṅgaśuddhi"; no impure yogas are listed. The same verse\'s nakṣatra/tithi/vāra/candra-bala clauses were added as SAGAI_VAGDANA-P8-008…011 (B54).',
 'SAGAI_VAGDANA-029':'Still non-resolving: "pañcāṅgaśuddhi" only; no karaṇa list in the verse (SRM p.529). See B54 for the clauses that are stated.',
 'SAGAI_VAGDANA-038':'Still non-resolving: "an auspicious muhūrta indicated by an astrologer" (SRM p.530) names no muhūrta or clock-time.',
 'VIVAH-018':'Kept non-resolving: "kalyāṇe nakṣatre" (AGS 1.4.1) gives no star list. The udagayana and āpūryamāṇa-pakṣa clauses of the same sūtra are separate conditions.',
 'MUNDAN_CHUDAKARANA-012':'Kept non-resolving: "kalyāṇe nakṣatre" (AGS 1.4.1), no star list.',
 'UPANAYANA-012':'Kept non-resolving: "kalyāṇe nakṣatre" (AGS 1.4.1), no star list.',
 'KESHANTA-005':'Kept non-resolving: "kalyāṇe nakṣatre" (AGS 1.4.1), no star list.',
 'VIVAH-178':'Kept non-resolving: mantra narrative of Sūryā\'s wedding (RV 10.85.13); not a rule.',
 'VIVAH-179':'Kept non-resolving: mantra narrative (AV 14.1.13), parallel of RV 10.85.13; not a rule.',
 'VIVAH-182':'Kept non-resolving: epic narrative (Puṣya on the day of Draupadī\'s wedding); not a rule.',
 'VIVAH-183':'Kept non-resolving: kāvya narrative (Ks 7.1, waxing Moon, jāmitra-guṇa tithi); not a rule.',
 'VIVAH-184':'Kept non-resolving: kāvya narrative (Ks 7.6, Maitra muhūrta, Moon in Uttaraphalgunī); not a rule. Compare the Naiṣadhīya parallel added in B55.',
 'BRIDE_ENTRY-013':'Kept non-resolving: star-passage (not constituted text) asking for an auspicious karaṇa, muhūrta, nakṣatra and tithi without naming any.',
 'CHHATHI_SHASHTHI_PUJA-034':'Kept non-resolving: Brahma Purāṇa narrative (sixth day after birth), not a rule.',
 'SIMANTONNAYANA-105':'Kept non-gating: "uditeṣu nakṣatreṣu" (ĀpGS 14.8) times the release of silence at the close of the rite, not the start of sīmantonnayana.',
 'GRIHA_PRAVESH_NEW-043':'Kept non-gating (sequence of entry). The time condition of the same rite (ŚGS 3.4.7 "bṛhato aparāhṇe") is already GRIHA_PRAVESH_NEW-042.',
 'GRIHA_PRAVESH_NEW-044':'Kept non-gating: KauṣGS parallel of the entry sequence; no time stated in the quoted sūtra.',
 'GRIHA_PRAVESH_NEW-047':'Kept non-resolving: the back-reference "yathā purastād vyākhyātam" (ManGS 2.11.16) points to ManGS 1.14.6 (Rohiṇī, Mūla or a puṇya star), which is already BRIDE_ENTRY-007. Whether the star clause is imported remains Interp.',
 'GRIHA_PRAVESH_AFTER_TRAVEL-055':'Kept non-resolving: GGS 2.8.21 is a procedure on return; the tithi/nakṣatra worship in 2.8.20 belongs to the child\'s monthly rite, not to the return.',
 'NAMKARANA-011':'Kept non-gating: "nakṣatranāma ca nirdiśati" (ĀpGS 15.2) is a naming practice (a name from the birth star), not a timing condition. Local copy re-located: sources/pass2/apastamba.txt.',
 'NAMKARANA-009':'Kept non-gating: name assigned within the birth-rite sequence (AGS 1.15.4). Local copy re-located: sources/pass2/ashvalayana.txt.',
 'TRAVEL-009':'Kept non-gating: direction of first movement (east or north) after mounting the chariot (ĀpGS 22.14–15). Local copy re-located: sources/pass2/apastamba.txt (not in the TITUS ĀpGS copy in this spelling).',
 'NEW_GRAIN_EATING-002':'Kept non-gating: āgrayaṇa sequence (ĀpGS 19.6–7). Local copy re-located: sources/pass2/apastamba.txt.',
}
cors=[]
for g in rs:
    a,r=idx[g['record']];lc=FIXLC.get(g['record'],r.get('local_copy'));q=r['quote']
    assert lib8.found(q,lc),g['record']
    note=S.get(g['record'],'Kept %s: the quote was re-verified in the local copy and states a %s instruction with no timing term (no nakṣatra, tithi, muhūrta, pakṣa, ayana, season or time of day); nothing to make it gating.'%('non-resolving' if g['role']=='NON_RESOLVING_EVIDENCE' else 'non-gating',g['factor']))
    cors.append(dict(record_id=g['record'],field='pass8_nongating_recheck',old_value=None,new_value=note,evidence_quote=q,evidence_local_copy=lc,evidence_source=r.get('citation'),gap_category='non_gating',status_after='confirmed_'+('non_resolving' if g['role']=='NON_RESOLVING_EVIDENCE' else 'non_gating')))
add8.add('B57_core_nongating_recheck',dict(source_work='(recheck of existing records)',source_class='custom',text_type='recheck',edition='various (see each correction)',url='',witness='various',source_set='core_29',core_29_text=None),[],cors=cors)
