"""B116: extended list — Matsya Purāṇa, complete (291 adhyāyas), Sanskrit Wikisource typed text (raw wikitext fetched pass 8 via the MediaWiki API to sources/pass8/ws/ws_matsya.txt). Print edition behind the e-text not stated on the pages (U); verse numbers as in the e-text."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/ws/ws_matsya.txt';G='Matsya Purana'
D='direct_activity';C='contextual_activity';X='cross_reference_interp'
def r(v,a,f,q,interp,pol='prescribe',tag=D,**kw):
    d=ocrrec.mk(LC,'MtP',a,f,q,tag,'Matsya Purāṇa '+v.split('.')[0],'MtP: '+interp,pol,ocr=False,**kw)
    d['cv']=v;d['citation']='Matsya Purāṇa %s (Sanskrit Wikisource e-text)'%v;return d
K='प्रासादेष्वेवमेवं स्यात् कूपवापीषु चैव हि'
R=[r('264.3','idol_pratishtha','masa','माघे वा सर्वदेवानां प्रतिष्ठा शुभदा भवेत्','installation of all gods is auspicious in Caitra, Phālguna, Jyeṣṭha, Mādhava (Vaiśākha) or Māgha.',context_quote='चैत्रे वा फाल्गुने वापि ज्येष्ठे वा माधवे तथा।'),
 r('264.4','idol_pratishtha','paksha','प्राप्य पक्षं शुभं शुक्लमतीते दक्षिणायने।','in the auspicious bright fortnight, when dakṣiṇāyana is over.'),
 r('264.4','idol_pratishtha','ayana','प्राप्य पक्षं शुभं शुक्लमतीते दक्षिणायने।','when dakṣiṇāyana is over (i.e. in uttarāyaṇa).'),
 r('264.4–5','idol_pratishtha','tithi','आसु प्रतिष्ठा विधिवत् कृत्वा बहुफला लभेत्','the 5th, 2nd, 3rd, 7th, 10th, full moon and (best) the 13th.',context_quote='पञ्चमी च द्वितीया च तृतीया सप्तमी तथा'),
 r('264.6–7','idol_pratishtha','nakshatra','अनुराधा तथा स्वाती प्रतिष्ठादिषु शस्यते','the two Āṣāḍhās, Mūla, the two Uttarās, Jyeṣṭhā, Śravaṇa, Rohiṇī, Pūrvabhādrapadā, Hasta, Aśvinī, Revatī, Puṣya, Mṛgaśiras, Anurādhā and Svāti are praised.',context_quote='आषाढे द्वे तथा मूलमुत्तराद्वयमेव च।'),
 r('264.8','idol_pratishtha','lagna','एभिर्निरीक्षितं लग्नं नक्षत्रञ्च प्रशस्यते','a lagna and nakṣatra aspected by Mercury, Jupiter and Venus are praised.'),
 r('264.9','idol_pratishtha','tara_bala','ग्रहताराबलं लब्ध्वा ग्रहपूजां विधाय च।','having obtained planetary and star strength and worshipped the planets, and avoiding portents.'),
 r('264.10','idol_pratishtha','yoga','शुभयोगे शुभस्थाने क्रूरग्रहविवर्जिते।','in an auspicious yoga, in a lagna/nakṣatra free of malefics.'),
 r('264.11','idol_pratishtha','other_doshas','अयने विषुवे तद्वत् षड़शीतिमुखे तथा।','installation is (also) done at the ayana and viṣuva saṃkrāntis and at the ṣaḍaśīti-mukha.'),
 r('264.12','idol_pratishtha','muhurta','मुहूर्ते स्थापनं कुर्यात् पुनर्बाह्ये विचक्षणः','laying (the image) down in the Prājāpatya muhūrta, raising in the Śveta, and installing in the Brāhma muhūrta.',context_quote='प्राजापत्ये तु शयनं श्वेते तूत्थापनं तथा।'),
 r('253.2–5','bhoomi_pujan_shilanyas','masa','यथा कालं शुभं ज्ञात्वा सदा भवनमारभेत्','(gṛhārambha) month results for beginning a house: Caitra illness, Vaiśākha cattle and gems, Jyeṣṭha death, … Māgha fire, Phālguna gold and sons.',tag=C,context_quote='चैत्रे व्याधिमवाप्नोति यो गृहं कारयेन्नरः।'),
 r('253.6','bhoomi_pujan_shilanyas','nakshatra','स्वाती हस्तोऽनुराधा च गृहारम्भे प्रशस्यते','for beginning a house: Aśvinī, Rohiṇī, Mūla, the three Uttarās, Mṛgaśiras, Svāti, Hasta, Anurādhā.',tag=C,context_quote='अश्विनी रोहिणीमूलं उत्तरात्रयमैन्दवम्।'),
 r('253.7','bhoomi_pujan_shilanyas','vara','आदित्यभौमवर्ज्यास्तु सर्वे वाराः शुभावाहाः।','all weekdays except Sunday and Tuesday are good (for beginning a house).',tag=C),
 r('253.7–8','bhoomi_pujan_shilanyas','yoga','वर्ज्यं व्याघात शूले च व्यतीपातातिगण्डयोः','vyāghāta, śūla, vyatīpāta, atigaṇḍa, viṣkambha, gaṇḍa, parigha and vajra are avoided.','prohibit',tag=C),
 r('253.8–9','bhoomi_pujan_shilanyas','muhurta','तथा वैराजसावित्रे मुहूर्ते गृहमारभेत्।','begin the house in the Śveta, Maitra, Māhendra, Gāndharva, Abhijit, Rauhiṇa, Vairāja or Sāvitra muhūrta.',tag=C),
 r('253.10','well_digging','nakshatra',K,'the same (house-beginning) rules hold for temples and for wells and step-wells.',tag=X,context_quote='स्वाती हस्तोऽनुराधा च गृहारम्भे प्रशस्यते'),
 r('253.10','well_digging','vara',K,'the same weekday rule holds for wells and step-wells.',tag=X,context_quote='आदित्यभौमवर्ज्यास्तु सर्वे वाराः शुभावाहाः।'),
 r('253.10','well_digging','yoga',K,'the same yoga exclusions hold for wells and step-wells.','prohibit',tag=X,context_quote='वर्ज्यं व्याघात शूले च व्यतीपातातिगण्डयोः'),
 r('253.10','well_digging','masa',K,'the same month results hold for wells and step-wells.',tag=X,context_quote='यथा कालं शुभं ज्ञात्वा सदा भवनमारभेत्'),
 r('58.5','well_digging','paksha','प्राप्य पक्षं शुभं शुक्लमतीते चोत्तरायणे।','the rite for tanks, wells and step-wells in the auspicious bright fortnight, on a meritorious day declared by brāhmaṇas (dedication rite, not digging; the e-text reads "अतीते चोत्तरायणे").',tag=C),
 r('59.2','tree_planting','paksha','तडागविधिवत् सर्वमासाद्य जगदीश्वर!।','the dedication of trees and gardens follows the tank rite in everything (so the 58.5 timing applies by reference).',tag=X,context_quote='प्राप्य पक्षं शुभं शुक्लमतीते चोत्तरायणे।'),
 r('240.5','travel','masa','चैत्र्यां वा मार्गशीर्ष्यां वा यात्रां यायान्नराधिपः।','a king marches on the Caitra or Mārgaśīrṣa full moon (or whenever the enemy is in distress).',tag=C),
 r('240.16','travel','nakshatra','ऋक्षेषु षट्सु शुद्धेषु ग्रहेष्वनुगुणेषु च।','march when six nakṣatras are clean, the planets favourable and the time of the query auspicious.',tag=C),
 r('240.15','travel','other_doshas','निमित्ते शकुने धन्ये जाते शत्रुपुरं व्रजेत्','march on the enemy city when omens and auguries are good.',tag=C)]
NOTE={'*':'No time stated for this activity in the Matsya Purāṇa (keyword sweep of all 291 adhyāyas; the kāla chapters 58–59, 240, 253 and 264 read in full).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B116_ext_matsya','Matsya Purāṇa, Sanskrit Wikisource typed text, adhyāyas 1–291 (complete), raw wikitext fetched 2026-11-27',done=acts,notes=NOTE,ss='extended_list')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B116_ext_matsya',dict(source_work=G,source_class='purana',text_type='purana',edition='Matsya Purāṇa, Sanskrit Wikisource typed text (adhy. 1–291); print edition behind the e-text U',url='https://sa.wikisource.org/wiki/मत्स्यपुराणम्',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
