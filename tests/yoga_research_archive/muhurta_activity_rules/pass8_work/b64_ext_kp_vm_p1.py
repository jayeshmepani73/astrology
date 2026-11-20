"""B64: extended priority-1 dispositions, Kalaprakasika (N. P. Subramonia Iyer translation OCR) and Vidyamadhaviya (pass-7 page transcriptions)."""
import add8,json,lib8
KP='sources/kalaprakashika_ocr.txt';K7='sources/pass7c/transcriptions_pass7c.txt';VM='sources/pass7/scan_checks/transcriptions_pass7.txt'
NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt';MC='sources/pass6/typed/mc_raw.txt';TR='sources/pass8/mc/transcriptions_pass8_mc.txt'
G={x['record']:x for x in json.load(open(lib8.W/'gap_p1.json'))}
def c(rid,new,q,lc,src,status,**k):
    d=dict(record_id=rid,field='pass8_gap_disposition',old_value=None,new_value=new,evidence_quote=q,evidence_local_copy=lc,evidence_source=src,gap_category=G[rid]['category'],status_after=status);d.update(k);return d
KS='Kalaprakasika, N. P. Subramonia Iyer transl., OCR, '
GUL=('Same work. KP (ch. on doshas, near printed p.175–176, OCR) defines Gulika: the portion of the day governed by Saturn. The day is split into 8 equal periods; the weekday lord rules the 1st (and the 8th), the other six go to the remaining weekday lords "in their order". '
     'So the Saturn period is the 7th for Sunday, 6th Monday, 5th Tuesday, 4th Wednesday, 3rd Thursday, 2nd Friday, 1st Saturday (Interp., derived from the stated order). KP says "twelve hours… 8 periods of an hour and a half", i.e. 1/8 of the daytime (Interp.: daytime from sunrise to sunset, W). '
     'The debt passage says "the location of Gulika in the rising sign": the sign rising during that period (Interp.; whether the start or end of the period fixes the Gulika point is not stated, W). Night periods are not given here.')
COR=[
c('DEBT_REPAYMENT-002-P3C01',GUL,'The interval in a day^overned by Saturn is known as Gulika',KP,KS+'Gulika definition, near printed p.176','partially_resolved: Gulika period defined in same work; Gulika-point convention (start/end) W',
  context_quote='The lord of the day, in question, governs the first and the last periods'),
c('DEBT_REPAYMENT-002-P3C02',GUL+' Viṣṭi is the karaṇa (standard); the conjunction is Viṣṭi AND Gulika AND the paired weekday/tithi.','The interval in a day^overned by Saturn is known as Gulika',KP,KS+'Gulika definition, near printed p.176','partially_resolved: as -P3C01',
  context_quote='Vishti Karana ruled by Gulika. on Sunday, Tuesday'),
c('DEBT_REPAYMENT-006','Same work, different chapter (Vedic study, near printed p.66–67). KP defines Pradhosham by tithi: Caturthī lasting till 9 ghaṭikās into the night, or Saptamī lasting till midnight; some writers add Trayodaśī lasting to the end of the first quarter of the night. That chapter is about suspending Veda study; using the same definition for the debt rule is Interp. (W). The debt passage itself gives no span.',
  'If Chathurthi lasts till nine Ghatikas in',KP,KS+'Pradhosham definition, near printed p.66','partially_resolved: tithi-based Pradhosham defined in same work (other chapter; applicability W)',
  context_quote='Sapthami.continuing till midnight, forms Pradhosham'),
c('UPAKARMA-013','Same work, near printed p.45–46: the Veda lords are Jupiter (Ṛg), Venus (Yajus), Mars (Sāma), Mercury (Atharva). So the test is on the one planet that rules the performer\'s Veda. The moudhya (combustion) orb itself is not stated; it stays an astronomical input.',
  'the Lord of the Rigveda; Venus, of the',KP,KS+'near printed p.46 (with p.58 rule)','partially_resolved: Veda lord mapping resolved; asta orb astronomical input',
  context_quote='when the Lord of your Veda happens to be'),
c('UPAKARMA-021','Same work uses "a day ruled by two asterisms" as a class elsewhere too (karṇavedha: "A day ruled by two asterisms or by two Thithis is bad"). Reading: a civil day on which both Uttarāṣāḍhā and Śravaṇa run (one ends and the next begins between sunrises). The work gives no reference span (sunrise-to-sunrise is Interp.). Formalizing a day-span test is architecture.',
  'formed on a day ruled by the two asterisms, Utharashada',KP,KS+'Upakarma, near printed p.59','not_research_blocked: architecture (day-span nakṣatra test); meaning read',
  context_quote='A day ruled by two asterisms or by two Thithis is'),
c('DIKSHA-004','The printed page itself (near printed p.61–62) praises Māgha in the month list ("Magha tends to intellectual growth") and then names Māgha among the Pithur-Masa in which no mantra should be started. Both are in the same chapter. No reading resolves it.',
  'Magha tends to intellectual growth',KP,KS+'Initiation in a Manthra, ch. X','confirmed_conflict: same page praises and prohibits Māgha',
  context_quote='ofAshada, Badhrapadha, Margasira and Magha which are'),
c('DIKSHA-003-P3C01','The OCR is damaged ("<J hathurthi") but readable: avoid Caturthī, Aṣṭamī and Amāvāsyā. The pass-7c transcription agrees.',
  'Ashtami and New-Moon ; reject Tuesday.',K7,KS+'ch. X near printed p.62 (transcription pass7c)','resolved_by_reading: tithis 4, 8, 30 avoided',
  second_evidence_quote='Moon ; reject Tuesday.',second_evidence_local_copy=KP,second_evidence_source='KP OCR ch. X'),
c('DIKSHA-003-P3C02','Readable in OCR and transcription: Tuesday is rejected.','Ashtami and New-Moon ; reject Tuesday.',K7,KS+'ch. X (transcription pass7c)','resolved_by_reading: Tuesday rejected'),
c('SAGAI_VAGDANA-049','The quoted Saptarṣi verse only says the performance lagna must be auspicious. The commentary on the same page then gives the Saptarṣi star lists for kanyā-varaṇa (avoid Dhaniṣṭhā/Śravaṇa/Aśvinī; Pūrvāṣāḍhā, Ārdrā and the three Pūrvas praised), but no lagna class. Unresolved in the same work.',
  'प्रयोगलग्नं शुभं कार्यम्',VM,'Vidyamadhaviya vol.II n189 (pass-7 transcription)','unresolved_same_work: lagna class not stated',
  context_quote='सप्तर्षिमतेन कन्यावरणे वसुविष्ण्वश्विभानि त्याज्यर्क्षाणि'),
c('SAGAI_VAGDANA-050','The verse VM quotes from Nārada is the Nārada jyotiṣa verse. NP 1.56.440 (same Nārada text) defines pañcāṅga-śuddhi as purity of tithi, vāra, nakṣatra, yoga and karaṇa; the limb lists come from NP 1.56 (see SAGAI_VAGDANA-013..015).',
  'पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते',VM,'Vidyamadhaviya vol.II n189','resolved_by_parallel: pañcāṅga-śuddhi defined in NP 1.56.440 (same Nārada text)',
  second_evidence_quote='pañcāṅgamasya śuddhistu pañcāṅgaśuddhirīritā',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.440'),
c('SAGAI_VAGDANA-051','As -050. Tārā: NP 1.56.285–286 (count from the birth star; 1st, 3rd, 5th, 7th not good). Moon: NP 1.56.272. Pakṣa weighting 1.56.287.',
  'पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते',VM,'Vidyamadhaviya vol.II n189','resolved_by_parallel: tārā/Moon strength from NP 1.56.272, 285–287',
  second_evidence_quote='janmatripañcasaptākhyāstārā neṣṭa phalapradāḥ',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.286'),
c('TRAVEL-099','VM gives the rule (viṣṭi "in order" always avoided, "out of order" auspicious) but does not say what the order is. Candidate (cross-work, W): MC 1.44 says viṣṭi of the tithi\'s latter half by day, or its first half by night, is auspicious; that may be the "akrama" case, but no source here equates the two.',
  'अक्रमेणागता विष्टिः सर्वत्र शुभदा मता',VM,'Vidyamadhaviya vol.III n83','unresolved_same_work: krama undefined; MC 1.44 candidate W',
  second_evidence_quote='विष्टिस्तिथ्यपरार्धजा शुभकरी रात्रौ तु पूर्वार्धजा',second_evidence_local_copy=MC,second_evidence_source='MC 1.44 (candidate only)'),
c('TRAVEL-100','Same page defines rāśi-candra: the direction where the Moon stands by its sign, counted clockwise ("savya-mārgeṇa"). VM does not list sign→direction here. NP 1.56.627 gives the signs from Aries in the directions in order, repeating (Interp.: Ar E, Ta S, Ge W, Cn N, and so on). Left/front is relative to the direction of travel.',
  'दिशि यस्यां स्थितश्चन्द्रो सव्यमार्गेण राशिगः',VM,'Vidyamadhaviya vol.III n92','partially_resolved: term defined in VM; sign→direction from NP 1.56.627 (W)',
  second_evidence_quote='digrāśayastu kramaśo meṣādyāśca punaḥ punaḥ',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.627'),
c('TRAVEL-101','VM commentary: Gulika is the "kāla" where Saturn\'s portion is; it rules a half-prahara and moves clockwise round the earth-circle of directions. VM does not give the starting direction per weekday. KP (B64 DEBT_REPAYMENT-002) gives the half-prahara order by weekday (Interp. link, W). Direction start: unresolved.',
  'सोऽर्धप्रहरविभोक्ता विज्ञेयो भूमिचक्रतः सव्यम्',VM,'Vidyamadhaviya vol.III n92','partially_resolved: Gulika = Saturn\'s half-prahara moving clockwise; direction start unresolved',
  second_evidence_quote='The interval in a day^overned by Saturn is known as Gulika',second_evidence_local_copy=KP,second_evidence_source='Kalaprakasika (cross-work, W)'),
c('TRAVEL-103','VM quotes the rule (viṣṭi in front or on the left avoided) but gives no viṣṭi direction table. MC 1.45 places viṣṭi in a loka by the Moon\'s sign, not in a direction. Unresolved.',
  'सम्मुखी वामगा वर्ज्या यात्रायां समरे तथा',VM,'Vidyamadhaviya vol.III n94','unresolved_same_work: viṣṭi direction table not found'),
]
meta=dict(source_work='Kalaprakasika; Vidyamadhaviya (extended priority-1 dispositions)',source_class='muhurta_text',text_type='printed translation OCR + page transcriptions',edition='KP transl. N. P. Subramonia Iyer (OCR); Vidyamadhaviya DLI scans (pass-7 transcriptions)',url='local copies',witness='OCR / transcription',source_set='extended_list')
assert len(COR)==15
add8.add('B64_ext_kp_vm_p1',meta,cors=COR)
