"""B65: extended priority-1 dispositions, remaining works: Muhurta Martanda (Martanda-vallabha commentary, IA djvu OCR), Muhurta Ganapati, Nirnayasindhu, unidentified travel compilation (Hindi tika), Muhurta Prakasha, Hemadri."""
import add8,json,lib8
MMO='sources/pass8/mm/mm_djvu.txt';P7='sources/pass7/scan_checks/transcriptions_pass7.txt';P5='sources/pass5/scan_checks/transcriptions_pass5.txt'
NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt';TR='sources/pass8/mc/transcriptions_pass8_mc.txt'
TC='sources/z130617044118_body.txt';NSD='sources/z130730235453_body.txt';NSA='sources/z130731000107_body.txt';NSB='sources/z130731000349_body.txt';NSS='sources/z130726003514_body.txt'
G={x['record']:x for x in json.load(open(lib8.W/'gap_p1.json'))}
def c(rid,new,q,lc,src,status,**k):
    d=dict(record_id=rid,field='pass8_gap_disposition',old_value=None,new_value=new,evidence_quote=q,evidence_local_copy=lc,evidence_source=src,gap_category=G[rid]['category'],status_after=status);d.update(k);return d
MMS='Muhurta Martanda with Martanda-vallabha comm., Gangavishnu Shrikrishnadass print, IA djvu OCR, '
ASTA=('No orb in this work. The bālya/vṛddha days are attributed to Nārada in the Pīyūṣadhārā on MC 5.27 (Venus 10/3 days a child after rising in the west/east, 5/15 days old; Jupiter 15). Asta itself is an astronomical input.')
MGN=' The Muhūrta Gaṇapati djvu text from IA (downloaded to sources/pass8/mg/) is unusable OCR, and the page images were not re-read in pass 8.'
COR=[
c('SIMANTONNAYANA-128','The commentary on 3.4 (OCR, damaged) glosses "ādyaḥ pakṣaḥ" as the bright fortnight, not the dark ("śuklapakṣa eva yojyaḥ na kṛṣṇaḥ"; OCR reads "शुकृपक्षरवयोज्यः नळूष्ण"). The reading is clear enough in sense but the OCR is broken (W until the page image is read).',
  'शुकृपक्षरवयोज्यः नळूष्ण',MMO,MMS+'comm. on 3.4 (OCR)','resolved_by_commentary: ādya pakṣa = śukla (OCR, W)',context_quote='आद्यः पक्ष'),
c('SIMANTONNAYANA-125','The commentary glosses "sat" in "satsu vyaya-suta-gṛhayoḥ" as "pāpagraha-rahitayoḥ": the 12th and 5th houses are to be FREE of malefics, not occupied by benefics (OCR "सताः पापग्रहरहि तयोः"). This changes the reading of the record text (Interp. from OCR, W).',
  'सताः पापग्रहरहि तयोः',MMO,MMS+'comm. on 3.4 (OCR)','resolved_by_commentary: 12th and 5th free of malefics (OCR, W)',context_quote='व्ययस्ुतभवनयोः सतोरित्यर्थः'),
c('SIMANTONNAYANA-127','The commentary says the lagna meant is the one already stated for a male conception ("yat puṃgarbhāya lagnam uktam", then "ijyārkendu…" OCR-damaged), applied to both puṃsavana and sīmanta. The referenced lagna rule was not re-read here (W).',
  'यत्पुंगभायलरनवछसुक्तम्‌',MMO,MMS+'comm. on 3.4 (OCR)','partially_resolved: refers back to the puṃ-lagna rule; referent not re-read (W)'),
c('VIVAH-187','Scope read: the exception applies only after an adverse event (pratikūla, e.g. a death in the family) within a month, with śānti and a cow gift, the vāgdāna being redone. This needs an occasion input; nothing to compute from the calendar.',
  'प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात्',P7,'Muhurta Martanda 4.51 comm. (pass-7 transcription)','not_research_blocked: architecture (occasion input)'),
c('SIMANTONNAYANA-147','The same verse states its own lagna conditions: Jupiter in a kendra or trikoṇa; malefics outside the kendras, trikoṇas, 12th and 8th; month-lord strong; Moon aspected by benefics. These are the lagna-śuddhi for this rite in Hemādri\'s quoted verse; there is no further class to look up. Formalization is architecture.',
  'क्रूरैः केन्द्र-त्रिकोण-व्यय-निधनबहिर्गर्भपुष्टिं करोति',P7,'Hemadri CC Kalanirnaya n769 (pass-7 transcription)','resolved_same_work: conditions enumerated in the verse'),
c('SAGAI_VAGDANA-044','MP 5.147 quotes the same Nārada verse ("pañcāṅgaśuddhidivase candratārābalānvite"). Tārā strength is defined in the same Nārada text, NP 1.56.285–287.',
  'चन्द्रताराबलान्विते',P5,'Muhurta Prakasha 5.147 (pass-5 transcription)','resolved_by_parallel: NP 1.56.285–287',
  second_evidence_quote='janmatripañcasaptākhyāstārā neṣṭa phalapradāḥ',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.286'),
c('SAGAI_VAGDANA-045','As -044. Moon strength: NP 1.56.272 (7th, 1st, 11th, 6th, 10th, 3rd from the birth sign).',
  'चन्द्रताराबलान्विते',P5,'Muhurta Prakasha 5.147','resolved_by_parallel: NP 1.56.272',
  second_evidence_quote='śubho janmarkṣataścandro dyūnāṅgāyārisvatriṣu',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.272'),
c('TRAVEL-008-P3C01','The local copy (Hindi ṭīkā alongside the verses) settles the reading: "रिपोर्ज यार्थिनां" is ripor-jayārthinām, "those who seek to conquer an enemy" (ṭīkā: "शत्रुको जीतनेवालोंको दहनी योगिनी श्रेष्ठ है"). The yoginī direction list (vv27–29) matches the record.',
  'शत्रुको जीतनेवालोंको दहनी योगिनी श्रेष्ठ है',TC,'Unidentified travel compilation, Hindi tika on v34','resolved_by_commentary: reading ripor-jayārthinām',
  context_quote='प्रतिपन्नवमी १।९ पूर्वे ईशान्यां दर्शका ३० ष्टमी ८'),
c('TRAVEL-008-P3C02','As -P3C01. The ṭīkā confirms that for wealth, pilgrimage and business travel the yoginī on the left is best; v30 gives left = happiness, behind = wish fulfilled, right = loss of wealth, in front = death.',
  'धन तीर्थ व्यवहार करनेवालोंको यात्रामें बांईं योगिनी श्रेष्ठ कही है',TC,'Unidentified travel compilation, Hindi tika on v34','resolved_by_commentary',
  context_quote='योगिनी सुखदा वामे पृष्ठे वांछितदायिनी'),
c('TRAVEL-008-P3C03','As -P3C01: the right-hand yoginī is good only for enemy conquest. The ṭīkā also criticizes using the right-hand yoginī for wealth travel. Scope confirmed: not for ordinary travel.',
  'शत्रुको जीतनेवालोंको दहनी योगिनी श्रेष्ठ है',TC,'Unidentified travel compilation, Hindi tika on v34','resolved_by_commentary: scope confirmed (enemy conquest only)'),
c('DEBT_REPAYMENT-001','Reading of Śrīdhara\'s verse: the "ca" particles separate three alternative clauses: (1) a Jupiter/Saturn day, aṃśa or lagna; (2) riktā tithis, and Saturday at Kulika rising; (3) the 2nd pada of Anurādhā (Maitra), the Maitra muhūrta, and the rising sign. This grouping is Interp. (W); the print has no punctuation. Kalaprakāśikā has a similar Anurādhā/Maitra rule (cross-work).',
  'रिक्तासुमंददिवसेकुलिकोदयेच',NSD,'Nirnayasindhu III purvardha, Rnamoksha (Shridhara)','partially_resolved: three-clause reading Interp. (W); punctuation collation still open',
  context_quote='मैत्रद्वितीयपदमैत्रमुहूर्तयुक्तेराश्युद्गमेचऋणमोक्षमुशंतिसंतः'),
c('BATH_AFTER_ILLNESS-001-P3C03','The Sanskrit root, which governs, reads "bahule ca pakṣe" (bahula = the dark fortnight). The Marathi "Shukla" is a translation-layer variant. The parallel MC 2.40 has the same riktā/movable-lagna rule but no pakṣa.',
  'चरेविलग्नेरविभौमवारेरिक्तेतिथौस्याद्बहुलेचपक्षे',NSA,'Nirnayasindhu III purvardha, Arogya-snana (Shripati)','resolved_by_reading: root bahula (dark fortnight); Marathi variant kept as conflict note'),
c('BHOOMI_PUJAN_SHILANYAS-006','The scope comes from the source itself (Pauṣa/Āṣāḍha prohibition applies to the principal house). Confirmed as the source\'s own scope note.',
  'पौषाषाढनिषेधस्तुप्रधानगृहपरः',NSB,'Nirnayasindhu III purvardha, Kaladarsha','confirmed_scope: source\'s own scope'),
c('SAMAVARTANA-003-P3C01','"Śubha horā" at midday is not defined in the Nirṇayasindhu passage. Candidate (W): the horā of a benefic planet (planetary hour). Not resolved in this work.',
  'स्नानंमध्याह्नकालेतुहोरायांकारयेच्छुभं',NSS,'Nirnayasindhu III purvardha, Samavartana (Vasishtha)','unresolved_same_work: horā sense; planetary-hour candidate W'),
c('UPANAYANA-032','No new reading. The tension between MG 14.96/98 and 14.106 on the dark fortnight stays.'+MGN,None,None,'Muhurta Ganapati 14.106 (not re-read)','confirmed_conflict: no new reading in pass 8'),
c('GRIHA_PRAVESH_NEW-034',ASTA+MGN,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 (TRANSCRIBED), cross-work','partially_resolved: bālya/vṛddha days cross-work; asta orb astronomical input'),
c('GRIHA_PRAVESH_NEW-038','The natal referent in "vijanurbhāṣṭame\'ṅgake" stays unverified.'+MGN,None,None,'Muhurta Ganapati 22.12 (not re-read)','unresolved_same_work: OCR unusable; page not re-read'),
c('BOAT_BUILDING-004','The good lagna class is not stated in the record. The Nirṇayasindhu parallel (Caṇḍeśvara) for boat building gives stars and Thursday/Friday, but no lagna.'+MGN,
  'चंडेश्वरः पौष्णाश्विनी',NSD,'Nirnayasindhu III purvardha, Nauḥ (Candeshvara), parallel','unresolved_same_work: lagna class not stated; parallel has none'),
]
meta=dict(source_work='Muhurta Martanda; Muhurta Ganapati; Nirnayasindhu; travel compilation; Muhurta Prakasha; Hemadri (extended priority-1 dispositions)',source_class='muhurta_text',text_type='OCR / page transcriptions / e-text',edition='see evidence_source per item',url='local copies; MM djvu https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary',witness='OCR / transcription',source_set='extended_list')
assert len(COR)==18
add8.add('B65_ext_rest_p1',meta,cors=COR)
