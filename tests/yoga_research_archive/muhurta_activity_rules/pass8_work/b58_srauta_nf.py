import add8,sys
sys.path.insert(0,'pass8_work')
from vedic_narrow import NK
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
CT='Srauta Sutras'
TEXTS='Āpastamba ŚS (TITUS apss, 11830 sentences), Baudhāyana ŚS with Pravarādhyāya (TITUS baudhss, 14258), Hiraṇyakeśi ŚS (TITUS hirss, 7168 sūtras), Mānava ŚS incl. kalpa 8 and 11 (TITUS manss, 6688), Kātyāyana ŚS (TITUS katyss, 5862), Vaitāna ŚS (TITUS vaits, 967) — fetched 2026-11-20 to sources/pass8/vedic/ — and Āśvalāyana ŚS with pravara pariśiṣṭa and Śāṅkhāyana ŚS (GRETIL, sources/pass5/gretil_txt/)'
NOTE={'vivah':'Hits are the pravara lists (marriage barred between the same pravara/gotra groups: ĀśvŚS pariśiṣṭa 1–9, BaudhŚS Pravarādhyāya, MānŚS 11.8) and the sattra for people under suspicion "talpe udake vivāhe vā" (ĀpŚS 23.1.15, HirŚS 18.1.20, MānŚS 9.5.1.10, KātyŚS 24.1.23); compatibility or expiation, no timing. MānŚS 8.4.3 names the birth-fire as the fire for the later marriage (which fire, not when).',
 'travel':'Hits are the agnihotrin\'s pravāsa procedure (addressing the fires before leaving: ĀpŚS 6.24.1, 6.28.1; BaudhŚS 3.13; HirŚS 6.7.22; MānŚS 1.6.3.2; ĀśvŚS 2.5.1; ŚāṅkhŚS 2.14) and the caru before going to battle (ĀpŚS 19.19.1, BaudhŚS 13.9, HirŚS 22.2.24); procedure only, no day, star or hour.',
 'griha_pravesh_after_travel':'Hits: on return the fires are addressed (MānŚS 6.2.6.26 "pravāsād etya"); procedure only.',
 'griha_pravesh_new':'Hits are vāstoṣpatīya oblations before moving with the household (ĀpŚS 6.28.1; BaudhŚS 14.19) — procedure, no timing.',
 'griha_pravesh_old':'Same hits as for new-house entry; nothing on re-entering an old house.',
 'namkarana':'Hits are karma-nāmadheya / Vedic-name sūtras and the birth-fire passage MānŚS 8.4.3 ("tasmin nāma kuryāt" — which fire, not when); no timing.',
 'mundan_chudakarana':'MānŚS 8.4.3 (cūḍā in the birth-fire) and 8.20.3 (purity if a child dies before cūḍākaraṇa); no timing for the rite itself.',
 'upanayana':'MānŚS 8.4.3 ("tasminn evopanayet", the birth-fire) and many "mauñja" (muñja-grass) hits; no timing.',
 'chhathi_shashthi_puja':'BaudhŚS 13.8 / 23.1 and MānŚS 8.4.1 concern the iṣṭi and fire on a son\'s birth ("putre jāte"; Baudhāyana: when the ten-day impurity is over); no sixth-day rite.',
 'simantonnayana':'Only the mantra "yat sīmantaṃ kaṅkataḥ" (BaudhŚS 18.19, HirŚS 23.4.49); not the rite.'}
SEARCH='%s; swept with keyword regexes per activity (%%s) and with every nakṣatra name + an optative/activity verb; hits with a timing word (nakṣatra/tithi/muhūrta/pakṣa/ayana/season/time of day) within ±3 units printed and read'%TEXTS
nf=[dict(activity=a,work='Srauta Sutras',source_set='core_29',core_29_text=CT,edition='TITUS and GRETIL typed e-texts (see searched)',local_copy='sources/pass8/vedic/',searched=SEARCH%NK[a],result='no timing rule or timing attestation for this activity',
 note=NOTE.get(a,'No hit for this rite.')+' Not swept: Lāṭyāyana, Drāhyāyaṇa, Jaiminīya, Vārāha, Vādhūla, Bhāradvāja and Vaikhānasa ŚS (no typed copy fetched this pass).') for a in MAIN]
add8.add('B58_srauta_sutras_nf',dict(source_work='Srauta Sutras',edition='TITUS and GRETIL typed e-texts',source_set='core_29',core_29_text=CT),[],nf=nf)
