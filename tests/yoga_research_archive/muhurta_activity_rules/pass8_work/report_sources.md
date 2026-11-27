**Obtained and used this pass (beyond the pass-5/7 corpus):**
- **Saṃskāra Ratnamālā, ASS 39 (1899):**
  - Part 1 archive.org item `samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u`: page images and hOCR search text.
  - Part 2 item `…part2anandasram391_625_j`: page images, djvu text and hOCR.
  - Second Part 1 copy `samskararatnamal01bhat`, used for pp.806–807, which are missing from the main scan.
  - Page-image ↔ printed-page offsets:
    - Part 1: n = p+3 near p.170–480; n = p+7 from about p.560 to the end.
    - Part 2: n = p−784.
  - Images are saved in `sources/pass8/rm/`. Short excerpts are in `sources/pass8/rm/transcriptions_pass8_rm.txt` (the local_copy for all Ratnamālā records).
- **Epics and Purāṇa:** GRETIL Mahābhārata, Rāmāyaṇa and Brahma Purāṇa (pass-5 copies).
- **AV Pariśiṣṭas:** GRETIL `sa_atharvavedapariziSTas.txt`.

**Located but not yet worked (they exist on archive.org; the earlier "not obtained" status is superseded):**
- Saṃskāra Kaustubha (Anantadeva, NSP 1916), now WORKED in B41–B47 (images and excerpts in `sources/pass8/sk/`): `samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916`.
- Saṃskāra Gaṇapati (Rāmakṛṣṇa, Chowkhamba 1938), now WORKED in B48–B53 (page images and excerpts in `sources/pass8/sg/`, local_copy `transcriptions_pass8_sg.txt`): `kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar`; DLI copies `in.ernet.dli.2015.485512` and `in.ernet.dli.2015.352278` not used.

**Not obtained or not swept:**
- **Śrauta Sūtras and Brāhmaṇas, now swept (B56, B58):** TITUS typed texts fetched 2026-11-20 to `sources/pass8/vedic/` (crawl.py; titus_fetch_log.json): Āpastamba, Baudhāyana, Hiraṇyakeśi, Mānava, Kātyāyana and Vaitāna ŚS; Aitareya, Śatapatha (Mādhyandina), Pañcaviṃśa, Mantra, Daivata, Vaṃśa and Gopatha Brāhmaṇas. Plus the local Taittirīya Br. (TITUS), Kauṣītaki and Gopatha Br., Āśvalāyana and Śāṅkhāyana ŚS (GRETIL). Sweep scripts: `pass8_work/titus_ref.py`, `vedic_narrow.py`, `vedic_ref_sweep.py`. Not fetched: Jaiminīya Br.; Lāṭyāyana, Drāhyāyaṇa, Jaiminīya, Vārāha, Vādhūla, Bhāradvāja and Vaikhānasa ŚS.
- **Naiṣadhīyacarita, now worked (B55):** sa.wikisource cantos 1–22 via `action=raw` (`sources/pass8/naish/naish_c01–22.txt`, `naish_cantos.json`); NSP 1933 edition with Nārāyaṇa's Prakāśa, archive.org `uvuh_naishadhiya-charita-by-shri-harsha-naishadhiya-prakasha-by-narayana-edited-by-si` (hOCR search text + images n565, n582, n592, n614, n648). Mallinātha's Jīvātu (Chowkhamba 1954 items, Jivananda 1898 cantos 1–11) located on archive.org but not used. The old `naishadha_rgfb.txt` OCR was used only to locate the 15.8 commentary.
- Yama smṛti: a GRETIL copy exists at `sources/pass5/gretil_txt/sa_yamasmRti-s.txt` (earlier "not obtained" is superseded); not swept this pass.
- Ratnamālā Part 1: vāgdāna now worked from the image (p.529, n536, B54); the sāgnika pravāsa section (pp.792–803) was read in OCR only (procedure, no timing).
- Pass-8 additions this turn (all under `sources/pass8/`): Muhūrta Mārtaṇḍa with Mārtaṇḍa-vallabha, IA djvu text `mm/mm_djvu.txt` (archive.org `crzy-muhurta-martanda-with-martanda-vallabha-commentary`, fetched 2026-11-20 17:19 IST); Muhūrta Gaṇapati 1885 IA djvu text `mg/mg_djvu.txt` (unusable OCR); Joshi-edition Pīyūṣadhārā page images PDF 149, 160, 293 transcribed into `mc/transcriptions_pass8_mc.txt`.

### B70–B72
- NS Khemraj 1906: PDF pages 87 and 241 were also range-fetched (sources/pass3/Narada_source_pdfpage{87,241}.pdf). Images read: PDF 66, 67, 81, 85, 87, 154, 195, 241.
- Agni Purāṇa: GRETIL `sources/pass5/gretil_txt/sa_agnipurANa.txt`, ch.121 (ap_121.009–053).
- Working map: `pass8_work/work_name_map.json` (worknorm.py), not part of rules.json.

### B73–B78
- Agni Purāṇa, GRETIL `sa_agnipurANa.txt`, whole text searched (B73).
- Vivāhapaṭala: `sources/pass5/sa_varAhamihira-vivAhapaTala.txt`.
- Ṭikanikayātrā: `sources/pass5/gretil_txt/sa_varAhamihira-tikanikayAtra.txt`.
- Yogayātrā (ed. Jha): `sources/pass5/gretil_txt/sa_varAhamihira-yogayAtrA-edjha.txt`.
- Bṛhadyātrā (ed. Pingree): `sources/pass5/sa_varAhamihira-yogayAtrA-edpingree.txt`.
- Kauthuma GS: `sources/pass5/gretil_txt/sa_kauthumagRhyasUtra.txt`.
- Each of these was swept over its full text with `pass8_work/kw59.py`.
- Kauśika-paddhati (Keśava): `sources/pass5/gretil_txt/sa_kezava-kauzikapaddhati.txt`.
- Bṛhatsaṃhitā (GRETIL, Tripathi ed. with Kern variants): `sources/pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt`.
- Kālaprakāśikā: `sources/kalaprakashika_pdf_text.txt` (pdftotext layer of `sources/kalaprakashika.pdf`; the printed page is the bare number at the top of each page, and PDF page = printed + 30, checked against PDF p60). The `pass8_work/kpq.py` helper locates each quote, asserts that it occurs only once, and gives its page, chapter and line.
- Muhūrta Mārtaṇḍa: `sources/pass8/mm/mm_djvu.txt`. This is the djvu OCR of archive.org crzy-muhurta-martanda-with-martanda-vallabha-commentary and is poor. Quotes are verbatim OCR strings, all W. The Devanagari stems are in `pass8_work/dkw.py`, because `lib8.translit` does not read Devanagari.
- Muhūrta Gaṇapati page images: https://archive.org/download/MuhurtaGanapati1885NavalKishorePress/page/n<N>_w1000.jpg. Leaf nN = printed p.N+1. The images are cached in `sources/pass8/mg/pages/` and `sources/pass8/mg/leaves/`, and the tesseract san+hin OCR of every leaf is in `sources/pass8/mg/leaves/n*.txt` (made by `sources/pass8/mg/fetch_ocr.sh`).
- Vidyāmādhavīya djvu OCR texts: `sources/pass7/ia_texts/in.ernet.dli.2015.325850__djvu.txt` (vol. I), `in.ernet.dli.2015.485552__djvu.txt` (vol. II) and `in.ernet.dli.2015.485553__djvu.txt` (vol. III).
- Muhūrta Prakāśa: `sources/pass8/mp/mp_djvu.txt` (IA djvu OCR of muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal). The djvu texts for Śīghrabodha, Jyotirnibandha and Vasiṣṭha Saṃhitā are downloaded to `sources/pass8/sb/sb_djvu.txt`, `sources/pass8/jn/jn_djvu.txt` and `sources/pass8/vs/vs_djvu.txt` for the next batches.
- Vasiṣṭha Saṃhitā: `sources/pass8/vs/vs_djvu.txt` (IA djvu OCR; good, laid out by chapter). Quotes are verbatim OCR strings, all W. MG B94 transcriptions are appended to `sources/pass8/mg/transcriptions_mg_pass8.txt`.
- Jyotirnibandha (Śivarāja, Ānandāśrama ed.): `sources/pass8/jn/jn_djvu.txt` (IA djvu OCR; the archive.org item id was not recorded at download, W). The saṃskāra section is at OCR lines 6977–7860, and the vivāha-prakaraṇa starts at line 7952.
- Śīghrabodha: `sources/pass8/sb/sb_djvu.txt` (IA djvu OCR, Chowkhamba ed. with Saralā ṭīkā; the archive.org item id was not recorded at download, W).
- Smṛtis / Dharmasūtras (B101): 13 GRETIL e-texts under `sources/pass5/gretil_txt/` (Manu, Yājñavalkya, Nārada, Viṣṇu, Kātyāyana, Parāśara, Āṅgirasa, Yama; Āpastamba, Gautama, Baudhāyana, Vasiṣṭha, Vaikhānasa DhS). Quotes are verbatim (VQ).
- Gṛhya Sūtras (B102): the local copies listed in `pass8_work/gmap.py` (TITUS under `sources/pass5/titus/`, GRETIL under `sources/pass5/`). Quotes are VQ; TITUS aspirate superscripts are normalised to h for matching.
- Brāhmaṇas (B103): `sources/pass8/vedic/{aitareya,daivata,gopatha,mantra,pancavimsa,satapatha,vamsa}_br.txt`, `sources/pass5/titus/taittiriya_br.txt`, GRETIL Kauṣītaki Brāhmaṇa. Ṛgveda (B104a): GRETIL Aufrecht ed.; Atharvaveda (B104b): GRETIL avs___u.htm.
- Śrauta Sūtras (B105): `sources/pass8/vedic/{apastamba,baudhayana,hiranyakesi,katyayana,manava,vaitana}_ss.txt`, GRETIL Āśvalāyana and Śāṅkhāyana ŚS. Sūtra numbers not checked against printed editions (W).
- Kāvya (B106): GRETIL Kumārasambhava; Wikisource Naiṣadhīya cantos `sources/pass8/naish/naish_c01–22.txt` (mūla only).
- Epics / Brahma Purāṇa (B107): GRETIL Rāmāyaṇa, Mahābhārata (18 parvan htm files), Brahma Purāṇa 1–246.
- Saṃskāra nibandhas (B108): archive.org OCR search texts `sources/pass8/sg/sg_search.txt`, `sources/pass8/sk/sk_search.txt`, `sources/pass8/rm/p1_search.txt` and `p2_djvu.txt`; quotes are VQ against the OCR (OCR-level, W).
- Viṣṇu and Garuḍa Purāṇa (B109a–c): GRETIL `sa_viSNupurANa.txt`, `sa_garuDapurANa.txt`. Bṛhadāraṇyaka (B109d): GRETIL Kāṇva mūla `sources/pass2/brhadaranyaka.txt`.
- Sweep tool: `pass8_work/xg.py` (B103 on). From B105 rerun on, in .txt files it strips only short one-line <...> tags, because a full tag strip ate text in OCR files with stray angle brackets. B105 and B106b were rerun with this fix; the only new hits were mantra text in <...>.
- Nirṇayasindhu (B110): archive.org `xqwn_nirnaya-sindhu-by-shri-kamalakara-bhatta-mumbai-1901-nirnaya-sagara-press` djvu OCR → `sources/pass8/nis/nis1901_djvu.txt` (full text; DLI 313781 vol. 1 covers paricchedas 1–2 only and was not used). OCR-level, W.
- Dharmasindhu (B111): archive.org `in.ernet.dli.2015.513461` djvu OCR (NSP ed.) → `sources/pass8/dhs/dhs_djvu.txt` (full; OCR runs words together). OCR-level, W.
- Viśvakarma Prakāśa ch.10 (B112): TransLiteral typed text, śl. 1–60 (`sources/pass5/vishvakarma_sanskrit_*.txt`) plus śl. 61–80 and 81–105 fetched in pass 8 (`sources/pass8/vkp/vk_61_80.txt`, `vk_81_105.txt`).
- Vīramitrodaya Saṃskāra-prakāśa (B113): `sources/pass6/ia_texts/viramitrodaya__viramitrodaya_02_djvu.txt` (Chowkhamba ed., archive.org OCR). OCR-level, W.
- Caturvarga-cintāmaṇi Kālanirṇaya (B114): Bibliotheca Indica vol. 3 pt. 2 (Yajñeśvara Smṛtiratna, Kāmākhyānātha Tarkaratna), archive.org `chaturvargachintamanihemadriyajneshvarasmrtiratnakamakhyanathatarkaratnavol3part2kalaasiatic_20_44_O` djvu OCR → `sources/pass8/cvc/cvc_kala_djvu.txt`. The earlier local eGangotri 1985 scan has no Devanagari OCR layer. OCR-level, W.
- Baudhāyanīya Brahmakarmasamuccaya (B115): Gokarṇa, Śrī Medhā Dakṣiṇāmūrti Saṃskṛta Vidyāpīṭha ed., archive.org `goyj_atha-bodhayaniya-brahmakarmasamucchaya-gokarnam-shri-medha-dakshina-murti-samskruta-vidyapeeth` djvu OCR → `sources/pass8/bks/bks_djvu.txt` (full volume). OCR-level, W.
- Matsya, Mārkaṇḍeya, Brahmavaivarta and Devībhāgavata Purāṇas and Kāmika Āgama (B116–B120): Sanskrit Wikisource typed texts, raw wikitext of every subpage fetched through the MediaWiki API on 2026-11-27 (`pass8_work/wsdl.py`) → `sources/pass8/ws/ws_matsya.txt` (adhy. 1–291, complete), `ws_markandeya.txt` (adhy. 1–134 as divided on Wikisource), `ws_bvp.txt` (4 khaṇḍas, 30+67+46+133 adhy.), `ws_dbp.txt` (skandhas 1–12, 318 adhy., plus Māhātmya), `ws_kamika_purva.txt` (Pūrvabhāga, 75 paṭalas, ends "पूर्वकामिकं समाप्तम्"; split from `ws_kamika.txt`, which also holds the Uttarabhāga). The print editions behind these e-texts are not stated (U). No portion of the six works was inaccessible.
