"""Pass5 batch5: Vedic Samhita, Itihasa and Kavya timing passages (narrative/descriptive evidence, not prescriptive
election rules unless the text states a rule). Typed GRETIL witnesses, VQ."""
GR='https://gretil.sub.uni-goettingen.de/gretil/'
SRC={
 'RV':dict(source_work='Rgveda Samhita',source_class='shruti',text_type='vedic_samhita_mantra',edition='GRETIL e-text of Th. Aufrecht ed. (2nd ed. 1877), labels RV_m,sss.vv',url=GR+'corpustei/transformations/html/sa_Rgveda-edAufrecht.htm',witness='rv_gretil',local_copy='sources/pass5/gretil_txt/sa_Rgveda-edAufrecht.txt'),
 'AV':dict(source_work='Atharvaveda Samhita (Saunaka)',source_class='shruti',text_type='vedic_samhita_mantra',edition='GRETIL 1_sanskr archive file avs___u.htm (Saunaka recension, unaccented; based on C. Orlandi transliteration, Pisa 1991, collated with Roth–Whitney 1856; input Petr/Vavrousek, rev. A. Griffiths 2009, per file header); labels AVŚ_k,s.v',url=GR+'1_sanskr/1_veda/1_sam/avs___u.htm',witness='avs_gretil',local_copy='sources/pass5/gretil_zip/1_sanskr/1_veda/1_sam/avs___u.htm'),
 'RAM':dict(source_work='Valmiki Ramayana',source_class='purana',text_type='itihasa_narrative',edition='GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv',url=GR+'corpustei/transformations/html/sa_rAmAyaNa.htm',witness='ramayana_gretil',local_copy='sources/pass5/gretil_txt/sa_rAmAyaNa.txt'),
 'MBH':dict(source_work='Mahabharata',source_class='purana',text_type='itihasa_narrative',edition='GRETIL/BORI electronic text 1999 (Tokunaga et al., rev. J. Smith) of the Critical Edition; star-passages (*/@ numbers) are NOT constituted text',url=GR+'1_sanskr/2_epic/mbh/mbh_01_u.htm',witness='mbh_bori_gretil',local_copy='sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_01_u.htm'),
 'KS':dict(source_work='Kumarasambhava (Kalidasa)',source_class='custom',text_type='kavya_narrative_not_prescriptive',edition='GRETIL e-text sa_kAlidAsa-kumArasaMbhava, labels Ks_c.v',url=GR+'corpustei/transformations/html/sa_kAlidAsa-kumArasaMbhava.htm',witness='kumarasambhava_gretil',local_copy='sources/pass5/sa_kAlidAsa-kumArasaMbhava.txt'),
}
N={'source_activity_pair_support':'narrative_attestation_not_rule'}
EV=[
 ('R1','vivah','nakshatra','Surya\'s wedding: the cows (bridal gift) are driven in the Aghas (= Magha), she is carried (to the husband\'s home) in the Arjunis (= Phalgunis; equation Interp. via AV 14.1.13). Mantra narrative.','RV','RV_10,085.13',"aghāsu hanyante gāvo 'rjunyoḥ pary uhyate",N),
 ('R2','vivah','nakshatra','Atharvaveda parallel: cows driven in Magha, (the bride) carried away in the Phalgunis.','AV','AVŚ_14,1.13','maghāsu hanyante gāvaḥ phalgunīṣu vy uhyate',N),
 ('R3','vivah','nakshatra','Vasishtha/Vishvamitra advise: today is Magha; on the third day, under Uttara Phalguni, perform the marriage rite.','RAM','R_1,070.024','phalgunyām uttare rājaṃs tasmin vaivāhikaṃ kuru',N),
 ('R4','vivah','nakshatra','Janaka: the wise praise marriage under the Uttara Phalgunis, whose deity is Bhaga (Prajapati).','RAM','R_1,071.012','vaivāhikaṃ praśaṃsanti bhago yatra prajāpatiḥ',N),
 ('R5','travel','time_of_day','Rama: departure (prayana) in this very muhurta — the Vijaya muhurta has come, the Sun is at midday.','RAM','R_6,004.003','yukto muhūrto vijayaḥ prāpto madhyaṃ divākaraḥ',N),
 ('R6','travel','nakshatra','Today is Uttara Phalguni; tomorrow (the Moon) joins Hasta — let us set out.','RAM','R_6,004.004','uttarā phalgunī hy adya śvas tu hastena yokṣyate',N),
 ('R7','vivah','nakshatra','Vyasa to Yudhishthira: today is an auspicious day; the Moon joins Pushya; take Krishna\'s (Draupadi\'s) hand today first. CONFLICTS with NP 1.56.200–201 (Pushya excluded from marriage) — narrative vs rule, kept.','MBH','1.190.5','adya pauṣyaṃ yogam upaiti candramāḥ',N),
 ('R8','bride_entry','other_doshas','Star-passage (insertion @107 after 1.199.22, not constituted text): Kunti with the bride to be taken to Pandu\'s residence on an auspicious karana, muhurta, nakshatra and tithi.','MBH','1.199.22@107_0012','karaṇena muhūrtena nakṣatreṇa tithau śubhe',N),
 ('R9','vivah','paksha','Himavat began Parvati\'s marriage rites in the waxing of the Moon (lord of plants), on a tithi endowed with jamitra-guna.','KS','Ks_7.1','athauṣadhīnām adhipasya vṛddhau tithau ca jāmitraguṇānvitāyām',N),
 ('R10','vivah','nakshatra','In the Maitra muhurta, when the Moon had joined the Uttara Phalgunis, the kinswomen dressed her.','KS','Ks_7.6','maitre muhūrte śaśalāñchanena yogaṃ gatāsūttaraphalgunīṣu',N),
]
EDGES=[]
