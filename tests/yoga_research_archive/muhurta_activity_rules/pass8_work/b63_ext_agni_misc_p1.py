"""B63: extended priority-1 dispositions, Agni Purana (GRETIL), Vishvakarma Prakasha ch.10 (typed), Kamika Agama (no local copy)."""
import add8,json,lib8
AG='sources/pass5/gretil_txt/sa_agnipurANa.txt';VK='sources/pass5/vishvakarma_sanskrit_21_40.txt';MC='sources/pass6/typed/mc_raw.txt';NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt'
G={x['record']:x for x in json.load(open(lib8.W/'gap_p1.json'))}
def c(rid,new,q,lc,src,status,**k):
    d=dict(record_id=rid,field='pass8_gap_disposition',old_value=None,new_value=new,evidence_quote=q,evidence_local_copy=lc,evidence_source=src,gap_category=G[rid]['category'],status_after=status);d.update(k);return d
AS=('Agni Purāṇa 121 and 154 give no asta orb and no bālya/vṛddha day counts. 121.40 names bāla and vṛddha Venus but does not give their length. Candidates from other works (W, not Agni): MC 5.27 and NP 1.56.419 (Venus 10/3 and 5/15 days, Jupiter 15). The asta interval itself is an astronomical input.')
COR=[
c('VIVAH-153',AS,'jīve bhṛgau cāstamite mriyate ca pumān striyā',AG,'Agni Purana 121.4cd','unresolved_same_work; cross-work candidates W'),
c('VIVAH-167',AS,"na śukrajīve 'stamite na śaśāṅke grahārdite",AG,'Agni Purana 154.14ab','unresolved_same_work; cross-work candidates W'),
c('GRIHA_PRAVESH_NEW-070',AS+' Whether "gṛhakarma" covers house entry is still Interp.',"bāle vṛddhe 'stage śukre gṛhakarma vivarjayet",AG,'Agni Purana 121.40ab','unresolved_same_work; cross-work candidates W'),
c('IDOL_PRATISHTHA-023',AS+' (Agni 95.2; no local copy of ch.95 was checked in pass 8.)',"bāle vṛddhe 'stage śukre gṛhakarma vivarjayet",AG,'Agni Purana 121.40ab (Agni has no orb anywhere in ch.121)','unresolved_same_work; cross-work candidates W'),
c('VIVAH-161','Agni 121 gives no span for sandhyā. The same "tri-nāḍī" definition appears word for word in NP 1.56.265 and MC 3.7 (3 nāḍīs from the half-risen or half-set disc), but in the saṅkrānti context and in other works (W).',
  'sandhyākālaḥ śubhāvahaḥ',AG,'Agni Purana 121.7cd','unresolved_same_work; cross-work candidate W',
  second_evidence_quote='saṃdhyā trināḍī pramitārkabiṃborddhodayāstataḥ',second_evidence_local_copy=NP,second_evidence_source='NP 1.56.265'),
c('VIVAH-163','No variant is reported for 121.8 in the GRETIL apparatus; the notes on this page cover 121.9 and 121.12. The reading "tule na mithune" stays unresolved. Do not compute.','tule na mithune śasto vivāhaḥ parikīrtitaḥ',AG,'Agni Purana 121.8cd','unresolved: reading (no variant reported)'),
c('VIVAH-164','Reading settled by the apparatus: the GRETIL note on 121.9 reports "viddhamṛkṣaṃ vivarjayet" in six MSS (kha, ga, gha, ṅa, cha, ja), so the e-text "biddha" is a spelling of viddha. Agni 121 does not define viddha (vedha). Candidates from other works (W): MC 6.58 and 6.110 ("krūra-viddha" stars), NP 1.56.438.',
  'viddhamṛkṣaṃ vivarjayet iti kha.. , ga.. , gha.. , ṅa.. , cha.. , ja.. ca',AG,'Agni Purana 121.9, GRETIL apparatus note 1','partially_resolved: reading = viddha; definition external (W)'),
c('VIVAH-170','Agni 154 does not list the "mānuṣa" signs, and the GRETIL text of ch.154 has no definition nearby. Unresolved; it needs a horā source.','mānuṣākhyas tathā lagno mānuṣākhyāṃśakaḥ śubhaḥ',AG,'Agni Purana 154.16ab','unresolved_same_work'),
c('TRAVEL-084','Still unverified. The GRETIL apparatus on this page gives the variants "yāmyasarpaviśākhāsu" (gha, ja) and "pūrveṣu cānale" (ga, gha, ṅa). The MSS differ in the star list itself, which supports the earlier doubt. Do not compute.',
  'yāmyasarpaviśākhāsu iti gha.. , ja.. ca',AG,'Agni Purana 121.43, GRETIL apparatus','unresolved: reading (MS variants recorded)'),
c('GRIHA_PRAVESH_NEW-080','Research complete for the verse. 10.31–32 list the stars to avoid for all three kinds of entry: those joined by, pierced by or just left by a malefic; struck by the three kinds of portent; struck by lattā; spoiled by krānti-sāmya; or spoiled by an eclipse. 10.33 adds the star still being "enjoyed" by the Moon. Eclipse-star history is an architecture input (a record of past eclipses); no window length is given.',
  'लत्तया निहतं यच्च क्रान्तिसाम्येन दूषितम',VK,'Vishvakarma Prakasha 10.32 (with 10.31, 10.33)','not_research_blocked: architecture (eclipse-history input)'),
c('TRAVEL-092','"nityayāna" is not defined in 10.28. The verse names everyday travel alongside an old house, first feeding, putting on new clothes, the bride\'s entry and auspicious rites, all exempt from Jupiter/Venus combustion (mauḍhya). Scope Interp.: routine journeys rather than a yātrā proper. Unresolved.',
  'नित्ययाने गृहे जीर्णे प्राशने परिधानके',VK,'Vishvakarma Prakasha 10.28','unresolved_same_work: scope term'),
c('IDOL_PRATISHTHA-036','No local copy of the Kāmika Āgama, so it could not be checked in pass 8. Cross-work candidate only (W): MC 2.22 sorts the stars into andha, manda, madhya and svakṣa ("good-eyed": Svāti, Punarvasu, Śravaṇa, Kṛttikā, Uttarabhādrapadā, Mūla, Pūrvaphalgunī). That list is for lost property, so mapping it to "two-eyed" stars for eye-opening is not established.',
  'स्वक्षं स्वात्यदितिश्रवोदहनभाहिर्बु',MC,'MC 2.22 (cross-work candidate)','unresolved_same_work (no witness); cross-work candidate W'),
]
meta=dict(source_work='Agni Purana / Vishvakarma Prakasha / Kamika Agama (extended priority-1 dispositions)',source_class='purana_vastu_agama',text_type='typed e-text',edition='GRETIL Agnipurana; Vishvakarma Prakasha typed ch.10',url='http://gretil.sub.uni-goettingen.de/',witness='typed witness',source_set='extended_list')
assert len(COR)==12
add8.add('B63_ext_agni_misc_p1',meta,cors=COR)
