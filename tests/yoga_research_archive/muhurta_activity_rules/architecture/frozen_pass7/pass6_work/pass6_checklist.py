"""Pass6 text checklist: pass5 entries with pass6 status/notes, plus new entries. Status vocabulary unchanged."""
import copy,sys
import pass5_checklist as C5
STATUSES=dict(C5.STATUSES)
STATUSES['not_reviewed']='not attempted (out of time/scope); no claim about content'
STATUSES['full_text_obtained_not_reviewed']='complete e-text/scan obtained locally but NOT swept for timing'
T={t['text']:dict(copy.deepcopy(t),pass5_status=t['status']) for t in C5.TEXTS}
def up(name,status,note,match=None,url=None):
    t=T[name];t['status']=status;t['pass6_note']=note
    if match is not None:t['match']=match
    if url:t['url']=url
up('Kauthuma Grhyasutra','full_text_reviewed_for_timing','Pass6: simanta section (kauthgs_9) read: 4th month, nandimukha previous day, dawn.',['Kauthuma'])
up('Brahma Purana','full_text_reviewed_for_timing','Pass6 keyword sweep (grihapravesha/sixth day/simanta/return): only narrative 200.2 (Pradyumna, 6th day) recorded as narrative.',['Brahma Purana'])
up('Srauta Sutras','full_text_reviewed_for_timing','Pass6 keyword sweep (Asvalayana, Sankhayana etc. on GRETIL): no house-entry, sixth-day, simanta or return-entry timing found; no records (bounded keyword sweep).')
up('Brahmanas','full_text_reviewed_for_timing','Pass6 keyword sweep: Gopatha 1.2.23 only lists simantonnayana among samskaras; no timing; no records.')
up('Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS)','full_text_reviewed_for_timing','Pass6 keyword sweep: Yajnavalkya 1.11 and Visnu 27.3 (simanta month; ViS reading W), Manu 2.132/2.217 and Gautama 6.2 (greeting on return), Visnu 19.8/19.18 (house entry after funeral, not recorded).',['Yajnavalkya','Visnu Smrti','Manusmrti','Gautama'])
up('Muhurta Chintamani with Pramitakshara','passage_only','Pass6: MC root ch.13 (Wikisource raw) and Pramitakshara on 13.2 (DLI pdf 236, rows 0–6 of 10) read; rest of the commentary not swept (OCR unusable; image-only).',['Muhurta Chintamani'])
up('Jyotisha Ratnamala (Sripati) with Vivarana','full_text_obtained_not_reviewed','Pass6: still not swept — Kashi lithograph OCR unusable and no page index; image-only review not done. Its house-entry verse is quoted in Jyotirnibandha p.176 v.1 (Shripati) and recorded there as quoted_authority.')
up('Yogayatra (ed. Jha)','full_text_reviewed_for_timing','Pass6: YY 16.9–16.15 (king entering house after expedition) read; 7 records.',['Yogayatra'])
up('Tikanikayatra (Varahamihira)','full_text_reviewed_for_timing','Pass6: TY 9.23 entry omens recorded; keyword sweep otherwise.',['Tikanikayatra'])
up('Brhatsamhita (Varahamihira)','full_text_reviewed_for_timing','Pass6: 97.16 (house building/entry lagna) and 85.50/55 (entry omens) recorded; keyword sweep otherwise.',['Brhat Samhita'])
up('Other Puranas (Bhagavata, Brahmanda, Kurma, Linga, Markandeya, Matsya, Narasimha, Skanda Reva/1–31, Vamana, Visnu, Visnudharmottara 2, Siva)','full_text_reviewed_for_timing','Pass6 keyword sweep: Visnu Purana 5.27.3 (narrative 6th day) and Markandeya 51.105–107 (lying-in room) recorded; the "Markandeya" sixth-night verse quoted by Samskara Ganapati/Viramitrodaya was NOT found in GRETIL Markandeya 1–93.',['Visnu Purana','Markandeya'])
up('Atharvaveda Parisistas','full_text_reviewed_for_timing','Pass6 keyword sweep: 1.10.9 (dwell in houses under Revati) recorded; 18.3.10 elephant-stable entry skipped.',['Atharvaveda Parisistas'])
up('Vedanga Jyotisa (Lagadha), Rgvidhana, Kausika-paddhati (Kesava)','full_text_reviewed_for_timing','Pass6: Kausika-paddhati house-entry sequence (5,7{43}) recorded; Vedanga Jyotisa / Rgvidhana no hits.',['Kausika-paddhati'])
up('Vishvakarma Prakasha','passage_only','Pass6: ch.10 vv.1–45 (TransLiteral typed) read; 40 records.',['Vishvakarma'])
up('Samarangana Sutradhara','full_text_obtained_not_reviewed','Pass6: obtained (IA GOS 25/32 scans, OCR). Keyword sweep found no grihapravesha-timing chapter (ch.16 vanapravesha = timber collection); not read further.',[],'https://archive.org/details/samaranganasutradharaofmaharajadhirajabhojapart1gos2532_746_a')
up('Muhurta Martanda','full_text_obtained_not_reviewed','Pass6: obtained (IA muhurta-martanda_202112 with Hindi "Martandapriya"; also 1904 Khemraj ed. gxdx-…, Gangavishnu ed. crzy-…). Only the modern Hindi note on three entry types was seen (p.198); root verses not transcribed; no records.',[],'https://archive.org/details/muhurta-martanda_202112')
up('Jyotirnibandha','passage_only','Pass6: obtained (Anandashrama 85 scan); grihapravesha section pp.176–177 read from page images; 24 records. Simanta section (OCR hits) not yet read.',['Jyotirnibandha'],'https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H')
up('Vidyamadhaviya','not_reviewed_inaccessible','Pass6: archive.org title search (Latin and Devanagari) 0 hits; Google Books/DLI not reached in this pass.')
up('Vasistha Samhita / Brihaspati Samhita (jyotisha)','passage_only','Pass6: Vriddha-Vasishtha Samhita obtained (IA zvcn-…, Lakshmi Venkateshwar Press); ch.38 and ch.12.23–24 read from images; 23 records. Brihaspati Samhita (jyotisha): no IA hit by title (only a Kashmir ms bundle).',['Vasishtha Samhita'],'https://archive.org/details/zvcn-vasishtha-samhita-vasishtha')
up('Viramitrodaya Samskara Prakasha','passage_only','Pass6: obtained (IA viramitrodaya, file _02); simanta timing pp.173–175 read from images (15 records); jatakarma/janmada pp.201–202 seen in OCR only (same text as Samskara Ganapati quotes).',['Viramitrodaya'],'https://archive.org/details/viramitrodaya')
up('Hemadri Caturvargacintamani','full_text_obtained_not_reviewed','Pass6: obtained (65 IA items incl. Kalanirnaya, Chaukhambha 1985 with missing pages); Kalanirnaya OCR keyword sweep no hits for the priority rites; not read further.',[],'https://archive.org/details/mxdx-chaturvarga-chintamani-parisheshakhanda-kalanirnay')
up('Muhurta Darpana','full_text_obtained_not_reviewed','Pass6: obtained only in Kannada-script edition (K. Nagaraja Rao, Bangalore 2003) and a ms scan (CGV-PSS-0151-0381); OCR unusable; not read.',[],'https://archive.org/details/huqe-muhurta-darpana-mattu-muhurta-dipika-editor-k-naga')
up('Kane, History of Dharmasastra','full_text_obtained_not_reviewed','Pass6: vol.2 pt.1 (BORI 1941) obtained; secondary work — used only as a locator, no records.',[],'https://archive.org/details/history-of-dharmashastra-vol-2-part-1-ancient-and-medival-law-by-pandurang-vaman')
up('SBE 29/30 (Oldenberg, Grhya-sutras)','full_text_obtained_not_reviewed','Pass6: obtained (grihyasutrasrule01olde / 02olde); translation of texts already read in Sanskrit; secondary, no records.',[],'https://archive.org/details/grihyasutrasrule01olde')
up('A Dictionary of the Vedic Rituals (Sen)','not_reviewed_inaccessible','Pass6: Sen\'s dictionary not found on IA; only a different Hindi work (WG148, Illustrated Dictionary of Vedic Rituals, 2015) obtained — secondary, no records.')
up('Naishadhiyacharita with commentary (Mallinatha/Narayana)','full_text_obtained_not_reviewed','Pass6: obtained (84 IA items, e.g. Narayana\'s Prakasha commentary); not swept — only cancelled vivah-rite questions pointed to it.',[],'https://archive.org/details/adai-naishadhiya-charita-commentary-prakasa-of-narayana')
up('Samskara Kaustubha (Anantadeva, NSP 1916)','passage_only','Pass6: pdf 144 (folio 61, janmada/Shashthi puja) read from full-resolution image; 5 records.',['Samskara Kaustubha'])
up('Samskara Ganapati (Pandit Sri Rama Krsna 1938)','passage_only','Pass6: pdf 506–507 (jatasutaka, sixth-night rites) read; 11 records.',['Samskara Ganapati'])
up('Shighrabodha','passage_only','Pass6: edition identified — Haridas Sanskrit Series 51, Sarala comm. by Anoopa Misra, Chowkhamba (Jaya Krishna Das Haridas Gupta), Benares, Vidya Vilas Press, 1936.',['Shighrabodha'])
up('Muhurta Prakasha (Chaturthi Lal)','passage_only','Pass6: edition identified — Chaturthilal (Chauthamal) Sharma with own Chaturthilali Hindi tika, Khemraj Shrikrishnadass (Shri Venkateshwar Press, Mumbai); scan = Feb 2016 (Samvat 2072) edition.',['Muhurta Prakasha'])
TEXTS=list(T.values())
