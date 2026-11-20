Resume from `pass8_work/ledger.json`. The last batch is **B47**, and the next is **B48: Saṃskāra Gaṇapati**. In order:

1. **Core-29, priority 2, still open:**
   - **Saṃskāra Gaṇapati (13 pairs).** The archive.org item `kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar` is now on the box: hOCR search text, page index and page_numbers are in `sources/pass8/sg/`, but no images have been fetched yet. The table of contents (leaves 10–60) gives printed pages for the kāla subsections, read from OCR only (W):
     - garbhādhāna muhūrta: tithis p.225, nakṣatras p.421(?);
     - niṣkramaṇa and upaveśana: p.572;
     - cūḍā: tithis p.610, nakṣatras p.611;
     - upanayana: tithis p.627, varjya nakṣatras p.652;
     - vivāha: tithis, vāras and nakṣatras p.732, kāla p.736;
     - vadhūpraveśa kāla: in the vivāha part.
     Leaf ≈ printed page +63 (near leaf 100–300) to +73 (near leaf 500–900). Verify each image against its printed page number. The yātrā hits are at leaves 589–593.
   - **Naiṣadhīya (14):** the OCR is poor.
   - **Śrauta Sūtras (14) and Brāhmaṇas (14):** sweep, or record as nothing-found.
2. **Core-29, Ratnamālā leftovers:** vāgdāna (~pp.520–530) and sāgnika pravāsa (pp.791–803).
3. **Priority 3, the 406 not-formalized records:** this is an architecture issue (section 7), and no research is needed.
4. **Priority 4, the 258 non-gating records (69 core):** the recheck has not started.
5. **Extended sweep (source_set="extended_list"):** only B01 (Muhūrta Cintāmaṇi ch.1, 48 records) is done. The 140 extended priority-1 records are untouched. Next are MC ch.2–13, Nārada Purāṇa, Nārada Saṃhitā and Agni 121, then the Gṛhya/Dharma/Smṛti, Nibandha and Purāṇa sections, then the Vāstu works.
6. After each batch, re-run `python3 pass8_work/make_reports.py`.
