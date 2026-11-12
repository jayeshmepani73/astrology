"""Pass7 text checklist: pass6 entries with pass7 status/notes. Status vocabulary unchanged."""
import copy,sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent/'pass6_work'))
import pass6_checklist as C6
STATUSES=dict(C6.STATUSES)
T={t['text']:dict(copy.deepcopy(t),pass6_status=t['status']) for t in C6.TEXTS}
def up(name,status,note,match=None,url=None):
    t=T[name];t['status']=status;t['pass7_note']=note
    if match is not None:t['match']=match
    if url:t['url']=url
up('Muhurta Martanda','passage_only','Pass7: root + Martandavallabha read from page images (IA 202112): simanta 3.4 (p.24), vivaha 4.51 comm. (pp.142-144), griha-pravesha 6.20 (p.197), yatra 7.12-7.13 (pp.216-218). 1904 Khemraj (gxdx) and Gangavishnu (crzy) scans used as OCR concordance only. 29 records.',['Muhurta Martanda'])
up('Muhurta Chintamani with Pramitakshara','passage_only','Pass7: Pramitakshara on 13.2 rows 7-9 (DLI pdf 236) read from image: no asta consideration for old-house entry; uttarayana months for all three entries, dakshinayana months for jirna; Narada Margashirsha/Kartika. 7 records. Rest of commentary still not swept.',['Pramitakshara'])
up('Vidyamadhaviya','passage_only','Pass7: obtained (DLI 2015.485552 vol II, 2015.485553 vol III, with Muhurtadipika; also 325850/486662). Read from page images: simanta (II n35-36), kanya-varana (II n189-190), griha-pravesha (II n297, n302), yatra (III n83, n92-94). 34 records. Other chapters not swept.',['Vidyamadhaviya'],'https://archive.org/details/in.ernet.dli.2015.485552')
up('Vasistha Samhita / Brihaspati Samhita (jyotisha)','passage_only','Pass7: Brihaspati Samhita (jyotisha) retried: GRETIL has only the vyavahara Brihaspati smriti; no IA/DLI hit for the jyotisha samhita. Still not obtained. Brihaspati as quoted by Hemadri recorded under Hemadri.')
up('Hemadri Caturvargacintamani','passage_only','Pass7: Kalanirnaya simanta-kala passage (DLI 2015.405504, n768-769, p.715) read from a low-resolution scan (656 px, read at 2x): 16 records (quoted Shaunaka, Gobhila, Shankha, Jyotihshastra, Harita, Vishnu, Satyavrata, Brihaspati, Baijavapa, Soma). OCR counts on 405504 and the vol III pt II item found no griha-pravesha/vagdana/sixth-day timing; the eGangotri Kalanirnaya (mxdx) OCR holds only watermarks; dana/vrata/prayashcitta volumes not relevant.',['Hemadri'],'https://archive.org/details/in.ernet.dli.2015.405504')
up('Kane, History of Dharmasastra','full_text_obtained_not_reviewed','Pass7: used as a locator: Sankhayana via Smrticandrika (found in Hemadri), SGS 1.6 (vagdana, added), SRM vagdana (already in corpus); Vyasa 1.18 not obtained; no Shashthi passage. Secondary; no records.')
up('SBE 29/30 (Oldenberg, Grhya-sutras)','full_text_obtained_not_reviewed','Pass7: used only to check the translation of SGS 1.6.4; secondary, no records.')
up('A Dictionary of the Vedic Rituals (Sen)','full_text_obtained_not_reviewed','Pass7: obtained (IA a-dictionary-of-the-vedic-rituals-chitrabhanu-sen, OCR). Secondary; its entries point to AGS/ApGS/PGS/KaGS/GGS already in the corpus; no records.',[],'https://archive.org/details/a-dictionary-of-the-vedic-rituals-chitrabhanu-sen')
up('Naishadhiyacharita with commentary (Mallinatha/Narayana)','full_text_reviewed_for_timing','Pass7: OCR keyword sweep (NSP 1952 ed., IA rgfb): only a narrative attestation (Bhima has astrologers fix the marriage lagna/navamsha); no rule; no records (bounded keyword sweep).')
up('Sankhayana Grhyasutra',T['Sankhayana Grhyasutra']['status'],'Pass7: SGS 1.6.2-1.6.5 (vagdana procedure/direction) chased from Kane and added; 3 records.',['Sankhayana Grhyasutra'])
TEXTS=list(T.values())
