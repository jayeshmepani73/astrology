from lib7c import *
from d1_vivah import vvs
# --- VVS 25.1 pumsavana (vol.2 pdf 33 = printed 19)
B25='VVS chapter/section heading names the activity ("अथ पुंसवन सीमन्ताध्यायः" / "पुंसवन संस्कार विधान") and verse 25.1 itself names it ("कुर्यात्पुंसवनं")'
E25='कुर्यात्पुंसवनं प्रसिद्धविषये गर्भे तृतीयेऽथवा।'
vvs('PUMSAVANA-017',D,'कुर्यात्पुंसवनं प्रसिद्धविषये गर्भे तृतीयेऽथवा। मासि',33,19,'25.1',B25,ev=E25)
vvs('PUMSAVANA-018',D,'तुषारकिरणे पुष्येऽथ वा वैष्णवे',33,19,'25.1',B25,ev=E25,note='वैष्णव = Shravana')
vvs('PUMSAVANA-019',D,'हित्वा कर्कटकं नृयुगममबला',33,19,'25.1',B25,ev=E25,note='printed ligature "नृयुगम" read as नृयुग्मम् (Gemini); अबला = Virgo')
vvs('PUMSAVANA-020',D,'नृयुगममबलामन्येऽप्यरिक्ते तिथौ',33,19,'25.1',B25,ev=E25)
vvs('PUMSAVANA-021',D,'शुद्धे नैधनधाम्नि',33,19,'25.1',B25,ev=E25)
vvs('PUMSAVANA-022',D,'शुक्रशशभृद्विन्मंत्रिणां वासरे।।१।।',33,19,'25.1',B25,ev=E25,note='Venus, Moon, Mercury, Jupiter = Fri/Mon/Wed/Thu, as in the record')
# --- VVS 27.1 annaprashana (vol.2 pdf 41 = printed 27)
B27='VVS section heading names the activity ("अन्नप्राशन का समय") and verse 27.1 names it ("नवान्नसंप्राशनम्")'
vvs('ANNAPRASHANA-017',D,'युग्मेषु मासेषु च षष्ठमासात्संवत्सरे वा नियतं शिशूनाम्।',41,27,'27.1',B27,ev='नवान्नसंप्राशनमिष्टमेतत्',
    conflict='RULE: the record reads the second alternative as "after a year"; the verse has "संवत्सरे वा" ("or in the year") and Raina\'s Hindi gloss on the same page reads "वर्ष पर्यन्त" ("up to a year"). Neither says "after" a year. Rule not changed.')
vvs('ANNAPRASHANA-018',D,'च कन्यकानां नवान्नसंप्राशनमिष्टमेतत्।।१।।',41,27,'27.1',B27,ev='अन्नप्राशन का समय',note='the preceding word ("अयुग्ममासेषु", odd months) is printed in an unclear ligature and not quoted; the Hindi gloss on the page reads "कन्याओं का विषम मासों में"')
# --- VVS 27.5 list (already transcribed, vol.2 pdf 42)
VV5='चौलान्नभुक्तौ व्रतबंधने च राजाभिषेके खलु जन्मधिष्ण्यम्।'
for i in 'ANNAPRASHANA-019 MUNDAN_CHUDAKARANA-020 UPANAYANA-024 ROYAL_CORONATION-003'.split():
    vvs(i,C,VV5,42,28,'27.5','verse names the activity in a list of four rites: "चौलान्नभुक्तौ व्रतबंधने च राजाभिषेके"')
# --- VVS vol.1 pdf 231 Kashyapa quotation
dec('CONTRACTS-020',C,q='सन्धि विग्रह वादित्रयविषादाश्चाग्निभे शुभाः।',lc=TR,kind='TRANSCRIBED',
    loc='Vriddha Vasishtha Samhita (Raina vol.1), printed p.203, quoting Kashyapa-samhita 14.5–10 (sources/pass2/vasishtha1.pdf pdf 231, page image)',
    basis='quoted verse names सन्धि (alliance/treaty) in a list of acts for Krittika (अग्निभे)',ev='सन्धि विग्रह',
    note='सन्धि is treaty/alliance; mapping to "contracts" is the record\'s own and is limited as its interpretation says')
# --- Kalaprakasika
def kp(ids,tag,q,pdf,pr,basis,ev,**k):
    dec(ids,tag,q=q,lc=TR,kind='TRANSCRIBED',loc='Kalaprakasika, tr. N. P. Subramonia Iyer, printed p.%s (sources/kalaprakashika.pdf pdf %s, page image)'%(pr,pdf),basis=basis,ev=ev,**k)
kp('UPAKARMA-001',D,'Yajur-Vedis should perform Upakarma on the Full-Moon day, succeeding the New-Moon of the month of Ashada',87,57,'chapter heading names the activity: "UPAKARMA." (Chapter IX)','UPAKARMA.',
   note='record is a source index for Chapter IX (printed 57–60); only the chapter opening on p.57 was re-read in pass7c')
BD='chapter heading names the activity: "INITIATION IN A MANTHRA." (Chapter X, printed p.61)';ED='INITIATION IN A MANTHRA.'
kp('DIKSHA-001',D,'The effects of learning a Manthra vary according to the month in which the initiation takes place.',91,61,BD,ED,note='the month-by-month list follows on p.61; spellings in the print, e.g. "Pushya" (= Pausha month)')
kp('DIKSHA-004',D,'No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha which are known as Pithur-Masa.',91,61,BD,ED,
   note='same page also has "Magha tends to intellectual growth", confirming the record\'s note that the print both praises and forbids Magha')
kp('DIKSHA-002-P3C01',D,'The most fruitful asterisms for starting to learn a Manthra are:—Rohini, Ardhra, Punarvasu, Pushya, Magha, Utharapalguni, Hastha, Chithra, Swathi, Anuradha, Jyeshta, Mula, Utharashada. Sravana, Sravishta, Utharabadhrapadha and Revathi.',91,61,BD,ED)
kp('DIKSHA-002-P3C02 DIKSHA-002-P3C03',D,"and the 10th and 19th asterisms therefrom, the Sankaranthi day, i.e., the day of the Sun's transit from one sign into another, are beneficial, as also Wednesday.",92,62,BD+'; p.62 continues Chapter X',ED,note='the sentence opens with "The asterism of the individual at birth (Jenma-Nakshathra)"')
kp('DIKSHA-003-P3C01 DIKSHA-003-P3C02',D,'Ashtami and New-Moon ; reject Tuesday.',91,61,BD,ED,note='sentence begins "Avoid the Thithis,— Chathurthi," (first letter of Chathurthi damaged in the scan)')
kp('DIKSHA-003-P3C03',D,'Movable signs are good ; Common signs are neutral ; Fixed signs are useless for this function.',91,61,BD,ED,note='print says movable "good", the record says "best"; order of preference is the same')
kp('DIKSHA-003-P3C04',D,'The 8th house from the rising sign at the time of initiation should be vacant.',91,61,BD,ED)
kp('DIKSHA-003-P3C05',D,'Before starting to learn a Manthra the devotee should make use of the following diagram in order to understand whether the Manthra that he is to recite will produce the desired result',92,62,BD+'; p.62 continues Chapter X',ED)
kp('DIKSHA-003-P3C06',D,'the test of the squares may be dispensed with.',94,64,BD+'; p.64 continues Chapter X ("Exception:—In the case of the Manthras for Narasimha …")',ED)
BL='sentence names the activity with one other item ("To Buy Land and Cattle")'
kp('PROPERTY_PURCHASE-005 PROPERTY_PURCHASE-001-P3C01',C,'To Buy Land and Cattle—Monday, Tuesday, Wednesday and Saturday are good.',142,112,BL,'To Buy Land and Cattle')
kp('PROPERTY_PURCHASE-001-P3C02',C,'The lord of the day, in question, should occupy the rising sign at the moment of the transaction.',142,112,BL+'; this sentence continues the same paragraph','To Buy Land and Cattle')
kp('STARTING_MEDICINE-003',D,'Medical treatment should begin under the following asterisms:—Aswini, Rohini; Mrigasirsha, Punarvasu, Pushya, Utharapalguni, Utharashada, Utharabadhrapadha Hastha, Chithra, Swathi, Anuradha, Sravana, Sravishta, Sathabis and Revathi.',190,160,'chapter heading names the activity: "TO TAKE TREATMENT" (Chapter XXXI)','TO TAKE TREATMENT')
QS='operations with surgical instruments should commence on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied, and when the ruling asterism is Ardhra, Jyeshta, Aslesha or Mula, coinciding with Chathurthi, Navami, or Chathurdhasi. Aries, Cancer, Virgo, Taurus—any of these signs should be chosen.'
for i in 'SURGERY_MEDICAL-001-P3C01 SURGERY_MEDICAL-001-P3C02 SURGERY_MEDICAL-001-P3C03 SURGERY_MEDICAL-001-P3C04 SURGERY_MEDICAL-001-P3C06'.split():
    kp(i,D,QS,192,162,'sentence names the activity: "operations with surgical instruments" (paragraph "Surgical and, other Treatments")','operations with surgical instruments')
kp('SURGERY_MEDICAL-001-P3C05',D,QS,192,162,'sentence names the activity: "operations with surgical instruments"','operations with surgical instruments',
   note='KP prescribes ("coinciding with") Chathurthi/Navami/Chathurdhasi for surgery; the record\'s "Rikta 4/9/14" does not state polarity (same as Raman, SURGERY-005)')
QM='Shashti; Ashtami, Chathurthi, Chathurdhasi, Navami are good Thithis ; Dhwithiyai and Dhwadhasi should be avoided ; Prathamai, Shashti and Ekadhasi are also commended by some writers as good.'
BM='section heading names the activity: "TO PREPARE MEDICINES."';EM='TO PREPARE MEDICINES.'
kp('MEDICINE_PREPARATION-001-P3C01 MEDICINE_PREPARATION-001-P3C02 MEDICINE_PREPARATION-001-P3C03',D,QM,193,163,BM,EM)
kp('MEDICINE_PREPARATION-001-P3C04',D,'Movable signs are the best; fixed signs should be avoided; Common signs are neutral.',193,163,BM,EM)
kp('MEDICINE_PREPARATION-001-P3C05',D,'The 6th, 7th, and 8th houses, from the rising sign, should be vacant',193,163,BM,EM)
kp('MEDICINE_PREPARATION-001-P3C06 MEDICINE_PREPARATION-001-P3C07',D,'All Sthira Karanas and Nithya-Yogas are good.',193,163,BM,EM)
kp('MEDICINE_PREPARATION-001-P3C08',D,'Vishti should be rejected.',193,163,BM,EM)
BP='chapter heading names the activity: "TO PAY UP DEBTS." (printed p.165)';EP='TO PAY UP DEBTS.'
kp('DEBT_REPAYMENT-002-P3C01',D,'on a Tuesday, Saturday or Sunday, coinciding with Navami, Chathurdhasi and Chathurthi respectively.',195,165,BP,EP,note='sentence opens "Mark the location of Gulika in the rising sign (at the time of discharging debt)"')
kp('DEBT_REPAYMENT-002-P3C02',D,'Vishti Karana ruled by Gulika on Sunday, Tuesday or Saturday, coinciding with Chathurthi, Navami or Chathurdhasi is a very unfortunate time for starting to liquidate a debt.',195,165,'sentence names the activity: "to liquidate a debt"',EP)
# --- Muhurta Martanda commentary pdf 132
def mm(ids,tag,q,basis,ev,**k):
    dec(ids,tag,q=q,lc=TR,kind='TRANSCRIBED',loc='Muhurta Martanda, commentary on miscellaneous v14, printed p.128 (sources/pass2/martanda_text.pdf pdf 132, page image)',basis=basis,ev=ev,**k)
mm('LOANS-005',D,'चरैः क्षिप्रैश्चरेलग्ने','quoted half-verse continues "… द्रव्यप्रयोगो मुनिभिः स्मृतः" (lending money at interest); the commentary context is "कुसीदव्यवहारेण"','द्रव्यप्रयोगो मुनिभिः स्मृतः')
mm('LOANS-006',D,'ऋणंभौमेनकुर्वीतनदेयंबुधवासरे','verse names the activity: "ऋणं … न कुर्वीत" (do not take a loan on Tuesday)','ऋणंभौमेनकुर्वीत',note='same line: "न देयं बुधवासरे" (do not give/lend on Wednesday)')
mm('DEBT_REPAYMENT-003',D,'क्षिप्रैर्ऋणच्छेदः कुजेहितः','verse names the activity: "ऋणच्छेदः" (cutting off a debt) is good on Tuesday (कुजे)','ऋणछेदं कुजे कुर्यात्',note='also, a few lines later: "ऋणछेदं कुजे कुर्यात्"')
# --- remain unresolved
unres('CONTRACTS-001','activity_not_named: BS 99.3–4 (GRETIL, VQ "samprīti^mitra^varaṇāni ca kaulave … syuḥ"; "vaṇiji … vaṇig^yutayaḥ") name friendship/choice of friends and commerce, not contracts; record already says thematic only')
unres('CONTRACTS-010','no_source_passage: editorial disambiguation record; there is no single cited page to quote from')
unres('VEHICLE_PURCHASE-002-P3C01 VEHICLE_PURCHASE-002-P3C02 VEHICLE_PURCHASE-003-P3C02 VEHICLE_PURCHASE-003-P3C03','source_not_in_sources: Drik Panchang vehicle-purchase notes have no local copy in sources/')
