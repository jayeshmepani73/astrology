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
