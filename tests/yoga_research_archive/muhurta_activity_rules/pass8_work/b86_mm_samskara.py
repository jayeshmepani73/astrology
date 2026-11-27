"""B86: Muhurta Martanda (Narayana) with Martandavallabha, samskara prakarana: records from the IA djvu OCR (OCR-level, not image-checked: all W)."""
import add8
B='B86_mm_samskara';W='Muhurta Martanda (Narayana)';LC='sources/pass8/mm/mm_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='muhurta treatise with Sanskrit commentary (Martandavallabha)',edition='Muhurta Martanda with Martandavallabha, Gangavishnu Shrikrishnadass (Bombay); archive.org crzy-muhurta-martanda-with-martanda-vallabha-commentary, djvu OCR text',url='https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary',witness='djvu OCR (poor); quotes are verbatim OCR strings',source_set='extended_list')
def L(q):
    for i,l in enumerate(open(LC).read().split('\n')):
        if q[:12] in l:return i+1
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the root verse or commentary',citation='Muhurta Martanda %s (djvu OCR line %s)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).',commentary_layer='Martandavallabha (Narayana)');d.update(k);return d
C='contextual_activity';S='saṃskāra-prakaraṇa '
R=[
 r('garbhadhana','day_count','प्राचानिंजञांचतुष्कं',S+'v.1 comm.','prohibit','MM saṃskāra v.1 (garbhādhāna) with comm.: within the ṛtu (from the first sight of menses; Manu: 16 nights) the first four nights are left out.',context_quote='ऋतौरजोद्शनाद्नादारभ्य'),
 r('garbhadhana','nakshatra','तथामूलमघांत्येत्यक्षा',S+'v.1 comm.','prohibit','MM v.1 comm.: Mūla, Maghā and Revatī (antya) are to be avoided for garbhādhāna.'),
 r('jatakarma','event_relative_day','खूतौप्रसूतौजातायांजातं',S+'v.3 comm.','prescribe','MM v.3 comm.: jātakarma at birth (when the child is born).',context_quote='जातिकर्मचिद्ध्यात्‌'),
 r('jatakarma','apavada','विषयेसूतकांतरदोपोनास्तीति',S+'v.3 comm.','exempt','MM v.3 comm.: if another impurity (sūtaka) overlaps, it does not block jātakarma.'),
 r('namkarana','event_relative_day','अयमर्थः ब्राह्मणोद्वाद्‌क्ादिचिसे',S+'v.3 comm.','prescribe','MM v.3 comm.: naming on the 12th day for a brāhmaṇa, the 16th for a kṣatriya, the 20th for a vaiśya and the 22nd for a śūdra (Bṛhaspati quoted).',context_quote='क्षञियः षोडशे वैश्योविंशातिमिते'),
 r('cradling','event_relative_day','प्रसूतेः सकाशात्‌द्वाद्ञ्ञादिषसेपालक',S+'v.4 comm.','prescribe','MM v.4 comm. (pālakārohaṇa): the child is put in the cradle on the 12th day from birth; if that is missed, in fixed or other stars; Bṛhaspati gives the 10th, 12th or 22nd day.'),
 r('upaveshana','event_relative_day','रिक्तादिवाजिते जन्मतः पंचमेमासे',S+'v.4 comm.','prescribe','MM v.4 comm. (bhūmy-upaveśana): seat the child on the ground in the 5th month from birth, on a day that is not riktā.'),
 r('upaveshana','nakshatra','पुष्यः धुवानिपूर्वाक्तपनि',S+'v.4 comm.','prescribe','MM v.4 comm.: in Mṛgaśiras, Aśvinī, Puṣya, the fixed stars and Jyeṣṭhā (OCR list, W).',context_quote='भभ्युपवेशनसाह'),
 r('nishkramana','event_relative_day','तुर्येचतुथेमास्यस्याभक',S+'v.4 comm.','prescribe','MM v.4: niṣkramaṇa in the 4th month.'),
 r('karnavedha','age','अथकर्णवेधोवर्षे तृतीयेपचमेवा पुष्येन्दुहरि',S+'v.5 comm.','prescribe','MM v.5 comm. (gṛhya-pariśiṣṭa quoted): ear-boring in the 3rd or 5th year, in Puṣya, Mṛgaśiras (indu) or Śravaṇa (hari).'),
 r('annaprashana','event_relative_day','जन्मतः षष्ठेमासे अष्टमेवास्रासे',S+'v.6 comm.','prescribe','MM v.6: annaprāśana in the 6th or 8th month for a boy; the 5th or 7th for a girl.',context_quote='सप्तमेवामासे अचानंप्राक्तम्‌'),
 r('annaprashana','tithi','अत्र नंदाहरिवसुरजनीरिक्तका',S+'v.6 comm.','prohibit','MM v.6 comm.: the sages leave out the nandā tithis (1, 6, 11), the 12th (hari), the 8th (vasu), the new moon and the riktā tithis; some also the birth star.'),
 r('mundan_chudakarana','masa','चोलंचूडाकरणंमाघा दिपंचछुसासेजु','caula section comm. (verse no. not read)','prescribe','MM (caula) (caula): cūḍā in the five months from Māgha (Nārada quoted).'),
 r('mundan_chudakarana','age','चूडांकरणंतुतीयेवाप्रातिहतेषोडचावषस्य','caula section comm. (verse no. not read)','prescribe','MM (caula) comm. (Kātyāyana quoted): cūḍākaraṇa in the 3rd year, or by family custom; keśānta in the 16th.'),
 r('mundan_chudakarana','guru_shukra_asta','अस्तादिकंचूडादिछुवजनीयमित्या',S+'v.7 comm.','prohibit','MM v.7 comm.: the combustion (asta) of Jupiter or Venus is to be avoided for cūḍā and the rites after it (not for those before annaprāśana).'),
 r('shaving','nakshatra','क्षौरंचौलोक्तभादोगदितमथरविक्षेत्रगंगाध्वरा-','kṣaura section root (verse no. not read)','prescribe','MM: ordinary shaving under the stars etc. stated for caula.'),
 r('shaving','apavada','ग्न्याधानेपित्रोषिनाशेद्विजनृपकथनेसवदाक्षौरमिष्टम','kṣaura section root (verse no. not read)','exempt','MM: for agnyādhāna, a parent\'s death, or at the word of brāhmaṇas or the king, shaving is always allowed (cf. BS 97.14).'),
 r('vidyarambha','age','मित्रादिभिनेक्षचेः जन्सतः पंचमेवर्षे','akṣarārambha section comm. (verse no. not read)','prescribe','MM (akṣarārambha): begin letters in the 5th year from birth, in Anurādhā and the other listed stars.'),
 r('vidyarambha','ayana','संज्ञेअयने अघटे','akṣarārambha section comm. (verse no. not read)','prescribe','MM comm.: in the northern course (saumya ayana), with the Sun not in Aquarius (aghaṭa).'),
 r('upanayana','nakshatra','नक्षज्षपंचकंप्राज्ैनआशंवतबं','upanayana-prakaraṇa, vratabandha comm. (verse no. not read)','prohibit','MM comm. (quoted): Maghā, Bharaṇī, Jyeṣṭhā(?), Citrā and Kṛttikā (OCR "स्ठाचिञासाचैवक्का्तिका"), five stars the wise do not use for vratabandha.',context_quote='मघाचभरणाज'),
 r('upanayana','other_doshas','गुरुसितकुज वित्संज्ञकाः ऋमात्वेद्‌','upanayana-prakaraṇa, vratabandha comm. (verse no. not read)','prescribe','MM: the Veda lord (Jupiter for Ṛg, Venus for Yajus, Mars for Sāma, Mercury for Atharva) must be strong at upanayana.'),
 r('vedarambha','guru_shukra_asta','चाथोशाखेशमादयेत्रतमपिनिगमारंभमायोंनङुर्यात्‌',S+'v.7','prohibit','MM v.7: when the lord of one\'s śākhā (the Veda lord) is set (asta), do not do vrata or the start of Veda study (nigamārambha).'),
 r('vedarambha','sequence','ड्यांऊध्येमॉज्युक्तकाले विद्याप्रारभ्यते','upanayana-prakaraṇa, vidyārambha comm. (verse no. not read)','prescribe','MM comm.: after the mauñjī (upanayana), at the time stated for it, Veda study (vidyā = veda-sāra per comm.) is begun after worshipping Gaṇeśa, Gir and Sarasvatī.',context_quote='विद्यांवेदसारमेत्‌'),
 r('keshanta','age','कांत! बोडछोचवपैन्नराह्मणस्यविंधीयते','keśānta section after upanayana-prakaraṇa v.17, comm.','prescribe','MM (after the upanayana-prakaraṇa) comm. (quoted): keśānta in the 16th year for a brāhmaṇa, later (+2 years each) for kṣatriya and vaiśya; done like caula.',context_quote='चोचर्षेचौलवत्स्यादित्यायाआहुः'),
 r('samavartana','muhurta','त्रतोक्तेकालेमोजीविमोध्वसाहु;','keśānta section after upanayana-prakaraṇa v.17','prescribe','MM (after the upanayana-prakaraṇa): mauñjī-vimokṣa (release from the girdle, i.e. samāvartana, Interp.) at the time stated for the vrata (upanayana); Jupiter strength to be checked.',tag=C,basis='mauñjī-vimokṣa'),
]
add8.add(B,META,R)
