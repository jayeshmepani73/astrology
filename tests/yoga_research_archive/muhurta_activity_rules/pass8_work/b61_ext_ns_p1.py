"""B61: extended priority-1 dispositions, Narada Samhita (Khemraj 1906 page images; NP 1.56 = same Narada jyotisha text used as parallel)."""
import add8,json,lib8
NS='sources/pass8/ns/transcriptions_pass8_ns.txt';NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt';MC='sources/pass6/typed/mc_raw.txt';TR='sources/pass8/mc/transcriptions_pass8_mc.txt'
G={x['record']:x for x in json.load(open(lib8.W/'gap_p1.json'))}
def c(rid,new,q,lc,src,status,**k):
    d=dict(record_id=rid,field='pass8_gap_disposition',old_value=None,new_value=new,evidence_quote=q,evidence_local_copy=lc,evidence_source=src,gap_category=G[rid]['category'],status_after=status);d.update(k);return d
SRC='Narada Samhita, Khemraj 1906, '
ABH=('29.146: Abhijit is the muhūrta when the Sun is at midday ("madhyaṃdinagate bhānau muhūrto \'bhijid-āhvayaḥ"). Its span is one muhūrta. NS 29 does not define the length of a muhūrta; the same Nārada text in NP 1.56.226 gives 1/15 of the day, and Abhijit (Vidhātṛ) is the 8th day muhūrta (NP 1.56.224). '
     '29.144 also names an Abhijit *lagna*: the 4th sign from the Sun\'s rising sign; godhūlika is the 7th (Hindi: "sūryake udayalagnase cauthā lagna"). Keep both. No godhūli span in NS 29.')
ASTA=('No orb in the NS pages seen. The bālya/vṛddha days are attributed to Nārada in the Pīyūṣadhārā on MC 5.27 (Venus 10/3 days a child after rising in the west/east, 5/15 days old; Jupiter 15). The same verse is NP 1.56.419. '
      'This was not checked on an NS page (W for NS itself). Asta itself is an astronomical input.')
COR=[
c('VIVAH-015',ABH,'मध्यंदिनगते भानौ मुहूर्तोऽभिजिदाह्वयः',NS,SRC+'29.146, PDF 191 (TRANSCRIBED)','partially_resolved: Abhijit = midday muhūrta (1/15 day per NP 1.56.226, W for NS); Abhijit-lagna also defined',
  context_quote='सूर्यके उदयलग्नसे चौथा लग्न अभिजित संज्ञकहै',second_evidence_quote='ahnaḥ pañcadaśo bhāgastathā rātripramāṇataḥ',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.226'),
c('VIVAH-033','Resolved by reading: Prācya and Kaliṅga are regions where godhūli is preferred, and Abhijit is preferred everywhere. This is a regional user input, not something to compute from the calendar. Do not map it to modern N/S presets.',
  'प्राच्यानां च कलिंगानां मुख्यं गोधूलिकं स्मृतम्',NS,SRC+'29.145 (TRANSCRIBED)','resolved_by_reading: regional input'),
c('VIVAH-034',ABH,'मध्यंदिनगते भानौ मुहूर्तोऽभिजिदाह्वयः',NS,SRC+'29.146 (TRANSCRIBED)','partially_resolved: as VIVAH-015'),
c('SIMANTONNAYANA-039','The root reading is supported by two parallels. The same Nārada verse in NP 1.56.322 reads "ariktāparvadivase kujajīvārkavāsare" as a positive locative. MC 5.8 (sīmanta) prescribes Thursday, Sunday and Tuesday positively ("जीवार्कारदिने"). So the root gives the allowed weekdays: Tuesday, Thursday, Sunday. The Hindi ṭīkā, which rejects them, stands alone (see -040).',
  'अरिक्तापर्वदिवसे कुजजीवार्कवासरे',NS,SRC+'18.2, PDF 131 (TRANSCRIBED)','resolved_by_parallel: positive weekday reading (Tue/Thu/Sun)',
  second_evidence_quote='ariktāparvadivase kujajīvārkavāsare',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.322 (same Narada text)'),
c('SIMANTONNAYANA-040','The Hindi ṭīkā puts Tuesday, Thursday and Sunday in the list to avoid (PDF 131). That goes against the root and both parallels (see -039). Keep it as a commentary-layer conflict; do not execute it.',
  'रिक्ता, अमावस्या, पूर्णिमा, मंगल, बृहस्पति, रवि, तीक्ष्ण, मिश्र, उग्र इन संज्ञाओंवाले नक्षत्र, इन सबोंको वर्जकर',NS,SRC+'18.2 Hindi (TRANSCRIBED)','confirmed_conflict: commentary layer against root and parallels'),
c('JATAKARMA-014','The length of sūtaka is not stated in NS 19 or in the parallel NP 1.56.325–326 ("tasmiñjanmamuhūrte \'pi sūtakāntepi vā śiśoḥ"). It is a dharmaśāstra input (it depends on varṇa and custom). Not resolved in this work.',
  'tasmiñjanmamuhūrte \'pi sūtakāntepi vā śiśoḥ',NP,'NP 1.56 (Narada parallel to NS 19.1)','unresolved_same_work: sūtaka length external'),
c('NAMKARANA-019','As JATAKARMA-014. The parallel says "according to family custom" ("tatkulocitam"), so the day is a family/custom input.',
  'sūtakānte nāmakarma vidheyaṃ tatkulocitam',NP,'NP 1.56 (Narada parallel to NS 20.1)','unresolved_same_work: sūtaka length and family custom external'),
c('NAMKARANA-020',ASTA,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 quoting Narada, Joshi ed. PDF 313 (TRANSCRIBED)','partially_resolved: bālya/vṛddha days by Nārada attribution (W for NS page); asta orb astronomical'),
c('MUNDAN_CHUDAKARANA-031',ASTA,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 (TRANSCRIBED)','partially_resolved: as NAMKARANA-020'),
c('UPANAYANA-037',ASTA,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 (TRANSCRIBED)','partially_resolved: as NAMKARANA-020'),
c('UPANAYANA-041',ABH+' 29.144 names the two windows for marriage; Abhijit\'s span is from 29.146.','मध्यंदिनगते भानौ मुहूर्तोऽभिजिदाह्वयः',NS,SRC+'29.146 (TRANSCRIBED)','partially_resolved: as VIVAH-015'),
c('SAMAVARTANA-005',ASTA,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 (TRANSCRIBED)','partially_resolved: as NAMKARANA-020'),
c('BHOOMI_PUJAN_SHILANYAS-013','Page image read at 260 dpi (PDF 209). The NS print has "vyarkāra-vāra-lagneṣu cāpe cāṣṭama-varjite / naidhane śuddhi-saṃyukte". The Hindi takes "cāpe" as "Sagittarius lagna not in the 8th". The same Nārada verse in NP 1.56.577 reads "vyarkāra-cara-lagneṣu pāpe cāṣṭama-varjite" (Sun and Mars days and movable lagnas excluded; malefics not in the 8th). That suggests "cāpe" in the print is a misprint for "pāpe" (W). Clauses that are sure: no Sunday or Tuesday (and no Sun- or Mars-ruled lagna in NS), and the 8th house pure ("naidhane śuddhi-saṃyukte"). The Moon is not mentioned in 31.42 (the Moon clause is in 31.44; see -015). Formalization is still architecture.',
  'व्यर्कारवारलग्नेषु चापे चाष्टमवर्जिते',NS,SRC+'31.42, PDF 209 (TRANSCRIBED)','partially_resolved: clauses read; "cāpe/pāpe" variant W (NP 1.56.577 reads pāpe)',
  context_quote='नैधने शुद्धिसंयुक्ते शुभलग्ने शुभांशके',second_evidence_quote='vyarkāracaralagneṣu pāpe cāṣṭamavarjite',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.577'),
c('BHOOMI_PUJAN_SHILANYAS-015','Page image at 260 dpi. Root: benefics in the 2nd (sva), kendras and trikoṇas; malefics in the 3rd, 11th and 6th; "lagnāt ṣaṣṭhāya-candreṇa", the Moon in the 6th or 11th from the lagna. The Hindi agrees: "candramā 6 tathā 11". The letter ṣ/p in ṣaṣṭhāya is read from the print (W). The NP 1.56.579–580 parallel reads "lagnāṃśāṣṭāricandreṇa", a different reading; keep it as a variant.',
  'स्वकेंद्रस्थैस्त्रिकोणस्थैः शुभैस्त्र्यायारिगैः परैः',NS,SRC+'31.44, PDF 209 (TRANSCRIBED)','partially_resolved: Moon clause = 6th/11th from lagna (NS root + Hindi); NP variant kept',
  context_quote='शुभग्रह धनस्थान तथा केंद्रमें होवे अथवा ९।५ घरमें हो और पापग्रह ३।११।६ घरमें हो, चंद्रमा ६ तथा ११ होवे',second_evidence_quote='lagnāṃśāṣṭāricandreṇa daivajñārcanapūrvakam',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.580'),
c('IDOL_PRATISHTHA-042',ASTA,'यदाह नारदः—पश्चात्प्रागुदितः शुक्रो दशत्रिदिवसं शिशुः',TR,'Piyushadhara on MC 5.27 (TRANSCRIBED)','partially_resolved: as NAMKARANA-020'),
]
NFX=[('IDOL_PRATISHTHA-051','30.7: "benefic aspect" is not defined in the NS pages that were available. This is a jyotiṣa background term (see MC GARBHADHANA-005-P3C03).'),
     ('IDOL_PRATISHTHA-053','30.8–9: the page image (PDF 196, printed 186) has a hand over the left half of the page in the scan itself, so the verse cannot be read. The cancellation domain is still unverified.')]
for rid,n in NFX:
    COR.append(dict(record_id=rid,field='pass8_gap_disposition',old_value=None,new_value=n,evidence_quote=None,evidence_local_copy=None,evidence_source=SRC+'PDF 196 (sources/pass8/ns/nsh196.png)',gap_category=G[rid]['category'],status_after='unresolved_same_work: scan obstructed / term undefined'))
meta=dict(source_work='Narada Samhita (Jyotisha) (extended priority-1 dispositions)',source_class='muhurta_text',text_type='printed edition page images + parallel e-text',edition='Khemraj Press 1906 with Bhashatika; NP 1.56 GRETIL as Narada parallel',url='https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress',witness='page image',source_set='extended_list')
assert len(COR)==17
add8.add('B61_ext_ns_p1',meta,cors=COR)
