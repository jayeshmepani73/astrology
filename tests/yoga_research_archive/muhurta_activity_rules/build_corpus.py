from pathlib import Path
import json,datetime
P=Path('/workspace/research/muhurta_activity_rules')
MC='https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः'
BS='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm'
R='https://archive.org/details/in.ernet.dli.2015.128092'
K='https://archive.org/details/Kalaprakashika'
DP='https://www.drikpanchang.com/'
def tl(k):return 'https://www.transliteral.org/pages/'+k+'/view'
activities={}
F=['tithi','paksha','vara','nakshatra','tara_bala','chandra_bala','yoga','karana','lagna','lagna_shuddhi','masa','ayana','ritu','guru_shukra_asta','adhika_masa','kharmas','holashtak','pitru_paksha','chaturmas','panchaka','bhadra','hora','choghadiya','abhijit','rahu_kala','yamaganda','gulika','dur_muhurta','varjyam','dwi_tri_pushkara','ganda_moola','eclipses','other_doshas','apavada','regional','chandra_vasa']
def a(id,title,scope=''):
 activities[id]={'title':title,'scope':scope,'rules':[]};return id
def add(id,f,text,cite,url=MC,q='',status='P'):
 activities[id]['rules'].append(dict(factor=f,interpretation=text,citation=cite,url=url,quote=q,status=status))
def mc(id,f,text,ref,q=''):add(id,f,text,'MC '+ref,MC,q)
def ns(id,f,text,key,attrib='',q=''):add(id,f,text,'Nirnayasindhu III purvardha, '+attrib,tl(key),q)
def ds(id,f,text,key,title,q=''):add(id,f,text,'Dharmasindhu, '+title,tl(key),q)
def ram(id,f,text,ref):add(id,f,text,'Raman, Muhurtha, 1948 first-edition witness, '+ref,R,status='O')
def kp(id,f,text,ref):add(id,f,text,'Kalaprakasika, N. P. Subramonia Iyer translation, '+ref,K,status='O')

a('sagai_vagdana','Sagai / vagdana / kanya-varana','Modern engagement is not automatically identical to kanya-varana or vara-varana. Separate stages; no rule transfer without explicit mapping.')
mc('sagai_vagdana','nakshatra','Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars. Vara-varana separately: dhruva stars, Krittika and three Purvas.','6.10–11','विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः')
mc('sagai_vagdana','vara','Verse 6.11 says an auspicious day; no numeric weekday whitelist supplied here.','6.11')

a('vivah','Vivaha / marriage','Election for the ceremony; matching/kuta is a separate dependency, not a substitute for election.')
mc('vivah','nakshatra','Without vedha: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras and Swati. Do not globally reject Mula/Magha as gandamula.','6.55–58','निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः')
mc('vivah','tithi','Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.','6.55')
mc('vivah','lagna_shuddhi','No planet in seventh from lagna or Moon (jamitra); Mars eighth and Venus sixth disfavoured; Moon/lagna lord not sixth/eighth. Exact planet-placement prescriptions and exceptions must remain separate, not compressed to one empty-house rule.','6.67,86–88')
mc('vivah','other_doshas','Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.','6.43–51,56–71,81–88,108–110')
mc('vivah','varjyam','Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.','6.49–51')
mc('vivah','apavada','Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.','6.68,88–91')
mc('vivah','abhijit','Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.','6.52–55')
mc('vivah','regional','Upagraha in Kuru/Bahlika; pata-star in Kalinga/Vanga; lata in Saurashtra/Shalva; vedha all countries.','6.63,69')
mc('vivah','apavada','Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.','6.100–102','नास्यामृक्षं न तिथिकरणं नैव लग्नस्य चिन्ता')
ram('vivah','masa','Good Magha, Phalguna, Vaishakha, Jyeshtha; ordinary Kartika/Margashirsha. Some allow Pausha with Sun Capricorn and Chaitra with Sun Aries. Tamil Ashadha before Sun Cancer differs from Andhra/Karnataka objection.','IX pp.100–102')
ram('vivah','tithi','Reject Krishna 11 through amavasya, rikta, 8,12,6; best Shukla 2,3,5,7,10,11,13.','IX pp.101–102')
ram('vivah','vara','Mon/Wed/Thu/Fri best; Sun/Sat middling; Tue rejected.','IX pp.101–102')
ram('vivah','yoga','OCR lists Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Shula, Vishkambha, Atiganda, Vyaghata, Parigha; Dhruva reading requires scan verification, do not silently replace with Vaidhriti.','IX p.102')
add('vivah','abhijit','Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.','Drik, About Abhijit Muhurat',DP+'muhurat/daily/abhijit-muhurat.html',q='Abhijit Muhurat is also not suitable for Manglik activities like marriage and Upanayana ceremonies.')
add('vivah','abhijit','Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.','Naradasamhita blog witness 27.144–148','https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html',q='चतुर्थमभिजिल्लग्नमुदयर्क्षात्तु सप्तमम् ।। गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम् ॥ १४४ ॥',status='W')

a('simantonnayana','Simantonnayana / godh bharai','Godh bharai is a modern regional label; identity with Vedic simanta must be a setting, not presumed.')
mc('simantonnayana','masa','Sixth or eighth pregnancy month. Month-lord strong; male sign/navamsha.','5.8–10','सीमन्तोऽष्टमषष्ठमासि')
mc('simantonnayana','vara','Guru, Ravi, Bhauma (Thu/Sun/Tue), unlike Raman.','5.8')
mc('simantonnayana','nakshatra','Mrigashira, Pushya, Mula, Shravana, Punarvasu, Hasta; verse also adds dhruva and Revati in later clause.','5.8')
mc('simantonnayana','tithi','Reject rikta, amavasya, 12,6,8 (arka=12 in numeric context); retain Sanskrit for specialist collation.','5.8')
mc('simantonnayana','chandra_bala','Use woman’s Moon strength for marriage and pregnancy samskara; other works husband’s strength.','5.9','स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोः')
mc('simantonnayana','lagna_shuddhi','Benefics kendra/trikona, malefics 3/6/11.','5.8')
ram('simantonnayana','masa','Fifth or seventh month, first conception; if missed, before delivery (attributed to Shankha).','VII pp.57–58')
ram('simantonnayana','guru_shukra_asta','Month predominates, so combustion can be ignored.','VII p.58')
ram('simantonnayana','vara','Reject Sun/Tue/Sat; Mon/Wed/Thu/Fri good.','VII p.57')
ds('simantonnayana','masa','Fourth, eighth, sixth, fifth or ninth month; terminal time birth; if not performed before delivery, rite with son in hand allowed.','z80512015839','Simantakala')
ds('simantonnayana','apavada','Uses pumsavana factors; some extend Krishna to tenth. In difficulty allow 6,8,12,14,full moon; first 8/14/10 ghatis respectively excluded for 6/8/12. Fallback Rohini, Revati, three Uttaras; text recommends middle padas.','z80512015839','Simantakala')

a('pumsavana','Pumsavana','Historical ritual timing only. No biological/medical claim that rituals change fetal sex is endorsed.')
mc('pumsavana','masa','Third pregnancy month; previous simanta factors imported by explicit cross-reference.','5.10','पूर्वोदितैः पुंसवनं विधेयं मासे तृतीये')
mc('pumsavana','nakshatra','Explicit previous-rule cross-reference to MC 5.8, not a modern universal list.','5.8–10')
ds('pumsavana','masa','Marathi Dharmasindhu witness: when pregnancy evident, second/fourth/sixth/eighth months, or along with simanta; every pregnancy.','z80512015706','Pumsavana')
ds('pumsavana','paksha','Shukla fifth through Krishna fifth, excluding 4/9/14 and full moon.','z80512015706','Pumsavana')
ds('pumsavana','vara','Sun/Tue/Thu; some books also Mon/Wed/Fri.','z80512015706','Pumsavana')
ds('pumsavana','nakshatra','Pushya, Shravana, Hasta, Punarvasu, Mrigashira, Abhijit, Mula, Anuradha, Ashvini; priority Pushya, then Shravana, then Hasta.','z80512015706','Pumsavana')
ram('pumsavana','lagna','All except Gemini, Cancer, Virgo.','VII p.56')
ram('pumsavana','lagna_shuddhi','Eighth empty; benefics kendra/trikona; Moon lagna or twelfth and Venus aspecting lagna favoured.','VII pp.56–57')

a('garbhadhana','Garbhadhana / nisheka','Separate first ritual/first union from later union; historical sex-prediction claims are not medical guidance.')
mc('garbhadhana','nakshatra','Three Uttaras, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha good; Chitra/Punarvasu/Pushya/Ashvini middling.','5.5–7','गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत्')
mc('garbhadhana','tithi','Avoid bhadra,6,parva,rikta, sandhya, first four menstrual nights.','5.5–7')
mc('garbhadhana','vara','Reject Tue/Sun/Sat.','5.6')
mc('garbhadhana','eclipses','Eclipse days, vyatipata, vaidhriti, first half parigha, parents’ shraddha day, day-time, gandanta and birth/eighth star exclusions.','5.5–6')
mc('garbhadhana','lagna_shuddhi','Benefics kendra/trikona, malefics 3/6/11; male-planet-aspected lagna, Moon odd navamsha, even night.','5.7')

a('jatakarma','Jatakarma','Event-triggered birth rite is not an elective birth-delivery or Caesarean timing rule.')
mc('jatakarma','masa','Jatakarma and related rites on 11th/12th day in this compressed passage; precise scope of adi must be checked in commentary.','5.11','तज्जातकर्मादि शिशोर्विधेयं')
mc('jatakarma','tithi','Parva and rikta excluded in 5.11; auspicious day and mridu/dhruva/kshipra stars.','5.11')
ns('jatakarma','apavada','Birth-time rite and ritual-impurity handling must be separated from postponed rite. This section contains birth-triggered purification and delayed performance conditions; not a blanket auspicious-day scheduler.','z130624051529','Jatakarma')
ds('jatakarma','apavada','If father under Jyotishtoma diksha, defer until avabhrtha; some defer under death impurity until it ends; immediate purification for birth impurity.','z80512021020','Jatakarma-samskara-vidhi')

a('chhathi_shashthi_puja','Chhathi / Shashthi puja','U: no verified neonatal sixth-day election rule located. Do not substitute Skanda-Shashthi monthly vrata or Navaratri sixth-day worship. Preserve birth-day-relative ritual date separately from lunar tithi.')

a('namkarana','Namakarana')
ds('namkarana','masa','Main time: Brahmana 12th or 11th day (some 10th); Kshatriya/Vaishya 13th/16th; Shudra 22nd day or month. Secondary times month/100 days/year stated. These are historical source categories, not recommended discrimination.','z80517015359','Namakarana')
ds('namkarana','apavada','At main prescribed time auspicious tithi/nakshatra/chandrabala need not be checked; after it, check. Yet vaidhriti/vyatipata/sankranti/eclipse/amavasya/bhadra prohibited even at main time. Adhika and Guru/Shukra asta no defect. Afternoon/night prohibited.','z80517015359','Namakarana','मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.')
ds('namkarana','vara','Mon/Wed/Thu/Fri for postponed performance.','z80517015359','Namakarana')
ds('namkarana','nakshatra','Ashvini, three Uttaras, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati.','z80517015359','Namakarana')
ds('namkarana','lagna','Taurus/Leo/Scorpio recommended.','z80517015359','Namakarana')
ram('namkarana','masa','10th,12th,16th day; otherwise auspicious day.','VIII pp.58–59')

a('nishkramana','Nishkramana / first outing')
mc('nishkramana','masa','Fourth month or twelfth day; use travel times by explicit cross-reference.','5.15','निष्क्रमणं चतुर्थमासे गमोक्तसमयेऽर्कमितेऽह्नि वा स्यात्')
ns('nishkramana','masa','Jyotirnibandha quoting Yama: third/fourth month; Sun sight in third, Moon in fourth. Madanaratna permits at annaprashana.','z130710000944','Nishkramana, Yama / Vyasa / Madanaratna')
ns('nishkramana','nakshatra','Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira; favourable tara and Moon.','z130710000944','Vyasa')
ns('nishkramana','vara','Wed/Thu/Fri; no rikta; lagna benefic-aspected. Sanskrit sign string includes mrgari; Marathi rendering only Virgo/Aquarius/Libra/Leo; exact sign parsing U.','z130710000944','Vyasa')

a('annaprashana','Annaprashana / first solid food','Historical ritual timing. Infant feeding and safe food choices follow paediatric guidance; source ritual recipes are not recommendations.')
mc('annaprashana','masa','Boys even months beginning sixth; girls odd months beginning fifth.','5.17–18','षष्ठात्समे मास्यथ हि मृगदृशां पञ्चमादोजमासे')
mc('annaprashana','tithi','Exclude rikta,nanda,8,amavasya,dvadashi.','5.17')
mc('annaprashana','vara','Exclude Sat/Tue/Sun.','5.17')
mc('annaprashana','nakshatra','Dhruva,mridu,laghu,chara. Some reject Anuradha/Shatabhisha/Swati/birth-star; this is explicitly some authors, not consensus.','5.17–18')
mc('annaprashana','lagna','Avoid birth-lagna’s eighth (including amsha), Pisces/Aries/Scorpio.','5.17')
mc('annaprashana','lagna_shuddhi','Tenth empty; benefics kendra/trikona/third, malefics 3/6/11; Moon not 1/6/8.','5.18')
ns('annaprashana','masa','Narada in Parijata: solar sixth, or eighth/ninth/tenth/twelfth or completed year. Laugakshi permits after teeth; Shankha half-year/year. Jyotirnibandha: boys sixth/eighth, girls fifth/seventh.','z130710001733','Annaprashana')
ns('annaprashana','tara_bala','Vasishtha quoted: birth-star favourable for annaprashana, upanayana, coronation; unfavourable marriage/simanta/travel. Direct conflict with MC some-authors restriction.','z130710001733','Vasishtha','बालान्नभुक्तौव्रतबंधनेचराजाभिषेकेखलुजन्मधिष्ण्यं शुभं')
ram('annaprashana','guru_shukra_asta','Month is most important; combustion ignored.','VIII p.60')

a('mundan_chudakarana','Mundan / chudakarana / chaula')
mc('mundan_chudakarana','masa','Odd years from third; avoid Chaitra; uttarayana.','5.29')
mc('mundan_chudakarana','vara','Wed/Mon/Fri/Thu; favourable matching lagna and amsha.','5.29')
mc('mundan_chudakarana','tithi','Avoid 8,12,rikta,pratipada,6,parva.','5.29')
mc('mundan_chudakarana','nakshatra','Mridu/chara/laghu with Jyeshtha, but not Anuradha; not birth star.','5.29')
mc('mundan_chudakarana','lagna_shuddhi','Avoid natal-lagna eighth; eighth empty; malefics 3/6/11.','5.29–30')
mc('mundan_chudakarana','apavada','Mother pregnancy beyond fifth month prohibits for young child; older than fifth year allowed; menstruating/puerperal mother prohibition. Taradosha can be mitigated by Moon strength under 5.32.','5.31–33')
ds('mundan_chudakarana','masa','From birth or conception: first/second/third/fifth year or with upanayana per family custom; Magha/Phalguna/Vaishakha/Jyeshtha; no birth month or adhika; eldest not Jyeshtha.','z80513225817','Atha chaulam')
ds('mundan_chudakarana','paksha','Shukla good; Krishna except last three tithis.','z80513225817','Atha chaulam')
ds('mundan_chudakarana','tithi','2,3,5,7,10,11,13 recommended.','z80513225817','Atha chaulam')

a('karnavedha','Karnavedha / ear piercing')
mc('karnavedha','masa','6th/7th/8th month or odd year; day 12/16 alternative. Avoid Chaitra/Pausha/avama, Hari-sleep, birth month, even year.','5.24')
mc('karnavedha','vara','Wed/Thu/Fri/Mon.','5.24')
mc('karnavedha','nakshatra','Shravana,Dhanishtha,Punarvasu,mridu,laghu; birth star excluded.','5.24')
mc('karnavedha','lagna_shuddhi','Eighth clear, benefics kendra/trikona/3/11, malefics3/6/11; Jupiter lagna especially good.','5.25')
add('karnavedha','nakshatra','GRETIL base at 99.6: Pushya,Mrigashira,Chitra,Shravana,Revati; variant parallel at Kern 98.17 has similar text. Do not duplicate as independent authorities.','BS 99.6 and apparatus at 97',BS,q='vedhyau ca karṇāv amarejyalagne puṣya^indu^citrā^hari^pauṣṇa^bheṣu//')

a('vidyarambha','Vidyarambha / aksharabhyasa / first alphabet')
mc('vidyarambha','masa','Fifth year, Sun north; worship Ganesh,Vishnu,Sarasvati,Lakshmi.','5.37')
mc('vidyarambha','nakshatra','Laghu,Shravana,Swati,Revati,Punarvasu,Ardra,Chitra,Anuradha.','5.37')
mc('vidyarambha','lagna','Auspicious non-movable lagna. Exact tithi cryptogram left U rather than guessed.','5.37')
ns('vidyarambha','masa','Nrsimha in Madanaratna: fifth year, uttarayana, exclude Kumbha month.','z130726001917','Vidyarambha')
ns('vidyarambha','tithi','Shridhara: exclude1,rikta,6,8; full Moon strength, fixed or dual sign, eighth clear. Avoid Tue/Sat weekday, sign and amsha. Dipika excludes rainy season and anadhyaya.','z130726001917','Shridhara / Dipika')

a('upanayana','Upanayana / maunji / vratabandha')
mc('upanayana','masa','Brahmana8th or5th, Kshatriya6th/11th, Vaishya8th/12th from conception or birth; twice stated age is secondary limit. Preserve historical social scope as source metadata.','5.39')
mc('upanayana','tithi','2,3,5,11,12,10; Krishna first third permitted; not afternoon.','5.40')
mc('upanayana','vara','Sun/Wed/Thu/Fri/Mon in 5.40. Saturday/night/afternoon/pradosha/anadhyaya prohibitions 5.48.','5.40,48')
mc('upanayana','nakshatra','Kshipra,dhruva,Ashlesha,chara,Mula,mridu,three Purvas,Ardra. Keep this broad MC list distinct from modern restricted lists.','5.40')
mc('upanayana','lagna_shuddhi','Benefics not6/8/12; malefics3/6/11; Venus/Moon not12; malefics not1/5/8; full Moon Taurus/Cancer lagna allowed. Jupiter dignity exception for 4/8/12 from natal Moon.','5.41–47')
mc('upanayana','tara_bala','Birth star/month/lagna expressly favourable for specified first-born Brahmana case; other categories not first-born in 5.45.','5.45')
mc('upanayana','apavada','Anadhyaya/utpata arising after brahmaudana preparation / commencement can continue after shanti.','5.56')
ram('upanayana','tithi','OCR pp64–65 has a different list including Shukla6/7 and Krishna1–3, rejects11/12; late-age14 exception. Must scan-collate before encoding.','VIII pp.64–65')

a('keshanta','Keshanta / first beard shaving')
mc('keshanta','masa','Sixteenth year; days prescribed for chaula explicitly imported.','5.60','केशान्तं षोडशे वर्षे चौलोक्तदिवसे शुभम्')
mc('keshanta','apavada','Cross-reference mundan_chudakarana only for choulokta-divasa, not all age/child-specific conditions.','5.60')

a('samavartana','Samavartana / graduation bath')
mc('samavartana','apavada','Upanayana-prescribed day and related factors explicitly imported.','5.60','व्रतोक्तदिवसादौ हि समावर्तनमिष्यते')
ns('samavartana','vara','Sureshvara: Tue/Sat, with upanayana stars and tara/chandra shuddhi. Direct tension with wholesale inheritance of upanayana weekday rules.','z130726003514','Samavartana, Sureshvara','भौमभानुजयोर्वारेनक्षत्रेचव्रतोदिते')
ns('samavartana','hora','Vasishtha: midday auspicious hora; failing that forenoon. Sudarshana bhashya permits dakshinayana when followed by dakshinayana marriage.','z130726003514','Vasishtha / Sudarshana')

for id,title in [('griha_pravesh_new','Griha-pravesha: new house'),('griha_pravesh_old','Griha-pravesha: old / repaired / emergency house'),('griha_pravesh_after_travel','Griha re-entry after travel')]:a(id,title,'Do not conflate new-house entry, old/emergency entry and return from travel.')
mc('griha_pravesh_new','masa','Jyeshtha,Magha,Phalguna,Vaishakha; uttarayana.','13.1')
mc('griha_pravesh_new','nakshatra','Mridu and dhruva; fixed rising sign in natal lagna/Moon upachaya.','13.1','स्याद्वेशनं द्वाःस्थमृदुध्रुवोऽडुभिर्जन्मर्क्षलग्नोपचयोदये स्थिरे')
mc('griha_pravesh_new','lagna_shuddhi','Fourth/eighth clear; no natal-star/eighth; avoid Sun/Tue,rikta,movable,amavasya,Chaitra.','13.3–4')
mc('griha_pravesh_new','tithi','Door-specific: fulla group east, nanda south,bhadra west,jaya north; broad prohibitions still recorded separately.','13.5')
ns('griha_pravesh_new','nakshatra','Ratnakosha quoted allows Pushya,Dhanishtha,Mrigashira,Shatabhisha,Rohini,three Uttaras; Vrddha Garga mridu+dhruva. Different quoted authorities in one source, not one union whitelist.','z130731000521','Griha-pravesha')
ns('griha_pravesh_new','vara','Vasishtha Wed/Thu/Fri auspicious; Sat stable but theft fear.','z130731000521','Vasishtha')
ram('griha_pravesh_new','lagna','Fixed best,dual ordinary,movable prohibited unless navamsha Taurus; eighth empty. Natal rashi/star/lagna praised.','XII pp.135–136')
add('griha_pravesh_new','guru_shukra_asta','Drik removes Guru/Shukra set/combust dates and leap lunar month; published windows need location and further lagna selection.','Drik 2026 griha-pravesha notes',DP+'shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026',q='All days during Leaped Lunar month are also removed during Panchangam Shuddhi.')
mc('griha_pravesh_old','masa','Old house or even new after fire/emergency: Margashirsha,Kartika,Shravana additionally good.','13.2')
mc('griha_pravesh_old','nakshatra','Shatabhisha,Pushya,Swati,Dhanishtha additional stars.','13.2')
mc('griha_pravesh_old','guru_shukra_asta','No necessary asta etc consideration in this scoped old/emergency clause, NOT blanket exemption for all new entries.','13.2','नावश्यमस्तादिविचारणाऽत्र')
mc('griha_pravesh_after_travel','nakshatra','Return-entry mridu/dhruva; next departure kshipra/chara. Chitra,Krittika,daruna/ugra have distinct feared results.','11.109','यात्रानिवृत्तौ शुभदं प्रवेशनं मृदुध्रुवैः क्षिप्रचरैः पुनर्गमः')
mc('griha_pravesh_after_travel','apavada','Same-day royal departure/entry: do not consider vara/star-shula,pratishukra,yogini; consider entry time rather than departure. Scope royal same-day case, not every journey.','11.80–82')

a('bhoomi_pujan_shilanyas','Bhumi-pujana / shilanyasa / building commencement','Earth worship, digging, foundation and full building start are distinct events; MC geharambha is direct for building commencement, not every modern bhoomi pujan.')
mc('bhoomi_pujan_shilanyas','nakshatra','Dhruva,mridu,Shatabhisha,Swati,Dhanishtha,Hasta,Pushya. Sutikagriha special Punarvasu.','12.15')
mc('bhoomi_pujan_shilanyas','lagna_shuddhi','Reject Sun/Tue,rikta,amavasya; lagna not movable; no panchaka; benefics exclude8/12, malefics3/6/11. Full exact compound in 12.18 merits commentary collation.','12.18','भौमार्करिक्तामाद्यूने चरोनेऽङ्गे विपञ्चके')
mc('bhoomi_pujan_shilanyas','masa','Door orientation conditioned by solar and lunar month, with alternative authors in12.16. Do NOT reduce these verses to month-only whitelist.','12.15–17')
mc('bhoomi_pujan_shilanyas','other_doshas','Rahu-mukha direction and digging side in12.19; vrsavastu chakra12.13–14. Diagram and index expansion U.','12.13–14,19')

a('vastu_shanti','Vastu-shanti / vastu-archana')
mc('vastu_shanti','nakshatra','Mridu,dhruva,kshipra,chara,Mula for vastu worship and bhutabali.','13.3','मृदु ध्रुवक्षिप्रचरेषु मूलभे वास्त्वर्चनं भूतबलिं च कारयेत्')
mc('vastu_shanti','lagna_shuddhi','Benefics1/2/3/4/5/7/9/10/11; malefics3/6/11 from verse’s kendra/trikona/aya/dhana/tri expression.','13.3')
ns('vastu_shanti','apavada','Matsya quoted: vastu-shamana before renovation,garden,house-entry,new-prasada,building transformation,door transformation. Separate ritual prerequisite, not new-day filter.','z130731000521','Matsya quote')

a('property_purchase','Property / land purchase','Separate negotiation, purchase, possession, registration, disputed possession; no automatic equation.')
kp('property_purchase','vara','To buy land and cattle: Mon/Tue/Wed/Sat; weekday lord lagna.','XXI p.112')
ram('property_purchase','vara','Mon/Wed/Thu/Sat; some ancient authors allow Tue but Raman rejects it.','XII p.137')
ram('property_purchase','nakshatra','Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,UPhalguni,Hasta,Swati,Anuradha,UAshadha,Shravana,Dhanishtha,Shatabhisha,UBhadrapada; avoid rikta.','XII p.137')
ram('property_purchase','lagna_shuddhi','Final negotiations fixed lagna,Jupiter kendra/trikona,Mars11 not1; lagna/seventh lords harmonious; no11th lord12.','XII p.137')

a('vehicle_purchase','Vehicle purchase / first driving','Modern cars/bikes: use explicit modern compilation; classical animal mounting is an analogy only.')
add('vehicle_purchase','nakshatra','Movable Punarvasu,Swati,Shravana,Dhanishtha,Shatabhisha best; sweet/small stars also first drive.','Drik vehicle purchase notes',DP+'shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026',q='Chara and Dwiswabhava Lagna are good for driving and buying a new vehicle.')
add('vehicle_purchase','lagna','Movable Aries/Cancer/Libra/Capricorn; dual Gemini/Virgo/Sagittarius/Pisces. Fortify auspicious lagna.','Drik vehicle purchase notes',DP+'shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026')
add('vehicle_purchase','rahu_kala','Avoid Rahu-kala overlap; reject windows shorter5min; windows starting after21:00 omitted by display policy, not a classical prohibition.','Drik vehicle purchase notes',DP+'shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026')
add('vehicle_purchase','pitru_paksha','Page explicitly rejects Pitru Paksha; no complete timeless date-rule inferred from generated calendar.','Drik 2026 vehicle calendar',DP+'shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026',q='No Auspicious Muhurat due to Pitru Paksha')

a('gold_jewellery_purchase','Gold / jewellery purchase','Acquisition, manufacture, storage and wearing are separate. Most classical jewellery verses concern wearing/manufacture, not buying.')
ram('gold_jewellery_purchase','lagna_shuddhi','Buying jewellery: Sun and Moon well placed/aspected; usual unfavourable tithis/stars omitted here rather than guessed.','X p.110–111')
mc('gold_jewellery_purchase','nakshatra','Generic BUYING stars MC2.16: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra. This is generic purchase, not a gold-specific auspicious-festival rule.','2.16','पौष्णाम्बुपाश्विनीवातश्रवश्चित्राः क्रये शुभाः')

a('business_shop_opening','Business / shop opening')
mc('business_shop_opening','nakshatra','Mitra(Anuradha),dhruva,kshipra; avoid rikta,Tue,Aquarius lagna. Moon/Venus lagna; malefics not8/12; benefics2/11/10.','2.17','विपणिर्मित्रध्रुवक्षिग्रभैः')
ram('business_shop_opening','apavada','Buying stock for business is separate: Thu,tenth tithi,Pushya; reject Tue; Mercury/second lord/second house strong; avoid Mercury-Mars affliction. Do not silently apply to opening.','X p.112')

a('new_job','Entering service / new job','Classical seva is joining service under a master, not every modern employment contract.')
mc('new_job','nakshatra','Kshipra or Anuradha.','2.26','क्षिप्रे मैत्रे वित्सितार्केज्यवारे')
mc('new_job','vara','Wed/Fri/Sun/Thu. Benefic lagna; Sun or Mars11; master-servant yoni and sign-lord friendship.','2.26')

a('contracts','Contracts / agreements','U: no verified universal private-contract signing election. Friendship, peace treaties, buying/selling, royal seals and loans are distinct activities; retain distinction.')
add('contracts','karana','BS kaulava promotes friendship/choice of friends, vanij commerce; these are thematic support, not proof of a contract-signature rule.','BS99.3–4',BS,q='samprīti^mitra^varaṇāni ca kaulave[k.kaulabe] syuḥ')

a('travel','Travel / yatra','Civil/mercantile, royal military, pilgrimage, return and same-day travel must remain separate. Chandra-vasa is not a synonym of chandra-bala.')
mc('travel','nakshatra','Ashvini,Punarvasu,Anuradha,Mrigashira,Pushya,Revati,Hasta,Shravana,Dhanishtha.','11.9')
mc('travel','tithi','Reject6,12,8,Shukla1,full/new Moon,rikta.','11.9')
mc('travel','other_doshas','Directional shula: east Jyeshtha and Mon/Sat; south Purvabhadrapada and Thu; west Rohini and Sun/Fri; north Uttaraphalguni and Tue/Wed.','11.10')
mc('travel','apavada','Anuradha,Hasta,Pushya,Ashvini support all directions; urgent parigha exception subject direction-lagna shuddhi11.37.','11.37–38')
mc('travel','abhijit','Dawn except east,godhuli except west,midnight except north,Abhijit except south.','11.54','उषःकालो विना पूर्वां गोधूलिः पश्चिमां विना')
mc('travel','lagna_shuddhi','Benefics kendra/trikona; malefics3/6/10/11; Moon not1/6/8/12; Saturn not10,Venus not7; lagna lord not7/6/8/12.','11.56')
mc('travel','regional','Definitions of departure attributed: Garga house-to-house,Bhrgu boundary-to-boundary,Bharadvaja arrow-distance,Vasishtha outside town; further distance variants in11.94. These are genuine rule disagreements, not unit conversions.','11.93–95')
add('travel','other_doshas','Yogini tithi directions in unidentified TransLiteral travel compilation:1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Left/behind favourable; right/front prohibited for civil travel, but right allowed enemy-conquest travel. Attribution to Jyotirnibandha is mediated quote, not direct verification.','Unidentified travel compilation vv27–34',tl('z130617044118'),q='रिपोर्ज यार्थिनां याने योगिनी दक्षिणे शुभा । व्यवहारार्थिनां याने वामे शस्ता समीरिता ॥३४॥',status='W')

for id,title in [('surgery_medical','Surgery / medical procedure'),('starting_medicine','Starting medicine / treatment')]:a(id,title,'Historical astrology only, not medical advice. Never delay urgent treatment, medicines, surgery or emergency care for muhurta; clinician and patient safety override ritual timing.')
kp('surgery_medical','vara','Tue/Sat,Mars strong,eighth empty; Ardra/Jyeshtha/Ashlesha/Mula with rikta4/9/14; Aries/Cancer/Virgo/Taurus lagna.','XXXI p.162')
ram('surgery_medical','paksha','Waxing Moon preferred; exact full Moon avoided; do not operate body-part ruled by transiting Moon sign, natal Moon sign avoided. Historical claims, not validated surgical advice.','XV p.167')
ram('surgery_medical','lagna_shuddhi','Empty eighth,strong Mars,fortify body-part house,avoid Mars-Saturn mutual aspects.','XV pp.167–168')
mc('starting_medicine','nakshatra','Laghu,mridu,chara,Mula; dual lagna; benefic weekdays and Sunday;12/7/8 clear; not birth star.','2.15','भैषज्यं सल्लघुमृदुचरे मूलभे द्व्यङ्गलग्ने')
ns('starting_medicine','nakshatra','Candeshvara: Mula,Anuradha,Mrigashira,Pushya,Punarvasu,Revati,Ashvini,Shravana,Jyeshtha,Hasta,Chitra,Swati. Thu/Fri/Mon.','z130731000107','Bheshaja, Candeshvara')
kp('starting_medicine','nakshatra','General treatment: Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,three Uttaras,Hasta,Chitra,Swati,Anuradha,Shravana,Dhanishtha,Shatabhisha,Revati. Separate disease-specific prescriptions follow.','XXXI pp.160–162')

for id,title in [('sowing','Sowing / bijopti'),('harvest','Harvest / dhanyaccheda'),('well_digging','Well / reservoir digging')]:a(id,title)
mc('sowing','nakshatra','MC2.29 refers back to ploughing stars and names Shravana,Shatabhisha,Punarvasu,Vishakha; Tue excluded. The exact additive scope of eteshu requires commentary collation; do not implement a subtractive list. Underlying ploughing includes Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra.','2.28–29')
mc('sowing','other_doshas','Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.','2.29')
add('sowing','karana','Gara explicitly supports agriculture and seed sowing.','BS99.4',BS,q='kṛṣi^bīja^gṛha^āśraya^jāni gare')
mc('harvest','nakshatra','List encoded in2.31 includes tikshna,PBhadrapada,Hasta,Krittika,Dhanishtha,Shravana,Mrigashira,Swati,Magha,three Uttaras,Purvashadha,Bharani,Chitra,Pushya; preserve original for collation. Fixed lagna; no Sat/Tue/rikta.','2.31')
mc('harvest','lagna','Fixed rising sign; distinct threshing/storage rules2.32–33 are not harvest synonyms.','2.31–33')
mc('well_digging','nakshatra','Anuradha,Hasta,dhruva,Dhanishtha,Shatabhisha,Magha,Purvashadha,Revati,Pushya,Mrigashira (compacted Sanskrit list; commentary collation desirable).','2.25')
mc('well_digging','lagna_shuddhi','Weak malefics,Jupiter lagna,Mercury/Venus10,Moon watery amsha. Digging separate from consecrating reservoir MC2.61.','2.25')

for id,title in [('idol_pratishtha','Idol / deity pratishtha'),('yajna_havan','Yajna / havan / homa'),('diksha','Diksha / mantra initiation'),('loans','Loans: lending / borrowing'),('legal_matters','Legal matters / filing suit')]:a(id,title)
mc('idol_pratishtha','ayana','Uttarayana; Jupiter/Moon/Venus visible; Shukla; mridu/kshipra/chara/dhruva or deity’s own star/tithi/time.','2.61','जलाशयारामसुरप्रतिष्ठा सौम्यायने जीवशशाङ्कशुक्रे दृश्ये')
mc('idol_pratishtha','tithi','Exclude rikta and Tue; malefics/Moon3/11,benefics not2/12/8.','2.62')
mc('idol_pratishtha','lagna','Sun idol Leo,Vishnu Aquarius/Virgo/Gemini,Shiva Gemini,Devi dual,minor deities movable,all fixed; planet-installation Pushya,other entities Revati,Jina Shravana. The text compact mapping needs commentary check for punctuation/scope.','2.62–63')
mc('yajna_havan','other_doshas','Homa-ahuti: count Sun-star to Moon-star in triplets with planetary sequence Sun,Mercury,Venus,Saturn,Moon,Mars,Jupiter,Rahu,Ketu; malefic group adverse. Agnivasa: (tithi+weekday+1)/4; remainder3/0 earth good,1/2 other realms adverse. Weekday indexing needs commentator confirmation.','2.35–36')
mc('yajna_havan','apavada','Naimittika shanti/pushti in2.34 distinguished from elective auspicious works; do not impose every asta rule on obligatory daily agnihotra.','2.34–36')
mc('yajna_havan','ayana','Initial agnyadhana: Sun north; mixed,dhruva,Revati,Mrigashira,Jyeshtha,Pushya stars; no rikta; Moon/Mars/Jupiter/Venus not fallen/combust/defeated/enemy. Not identical to every havan.','9.1–3')
kp('diksha','masa','Month effects: Chaitra suffering,Vaishakha gems,Jyeshtha fatal,Ashadha kin harm,Shravana status,Bhadrapada child loss,Ashvina wellbeing,Kartika mind-growth,Margashirsha evil,Pausha intellect ruin,Magha intellect growth,Phalguna loved; later SAME chapter rejects Ashadha/Bhadrapada/Margashirsha/Magha as pitru-masa. Magha internal tension retained.','X pp.61–62')
kp('diksha','nakshatra','Rohini,Ardra,Punarvasu,Pushya,Magha,three Uttaras,Hasta,Chitra,Swati,Anuradha,Jyeshtha,Mula,Shravana,Dhanishtha,Revati; birth/10th/19th stars and sankranti beneficial.','X pp.61–62')
kp('diksha','tithi','Reject4/8/amavasya,Tuesday; movable best,dual neutral,fixed useless;eighth empty; mantra-siddha chakra and deity-specific exceptions.','X pp.61–64')
mc('loans','nakshatra','Lending/investing: Swati,Punarvasu,mridu,Vishakha,Pushya,karna-traya,Ashvini. Karna-traya tentatively Shravana,Dhanishtha,Shatabhisha, pending commentary. Movable lagna;5/8/9 clear. This is NOT the similar-looking fever verse2.45.','2.27')
mc('loans','vara','Borrowing not Tue,sankranti,vrddhi-yoga,Hasta,Sunday; Wednesday do not give money. Scope borrow vs give retained.','2.27','न च बुधे देयं कदाचिद्धनम्')
ram('loans','nakshatra','Lending avoid Krittika,Magha,Mula,Shatabhisha,UPhalguni,Punarvasu,birth-star; borrowing avoid Krittika,Mula,Punarvasu,Dhanishtha,birth-star. Potential tension with MC2.27 karna-traya expansion; this expansion is not yet verified.','X p.111')
ram('loans','vara','Lending Tue/Fri bad; Saturday amavasya never lend; Moon Scorpio bad for lender.','X p.111')
ram('legal_matters','nakshatra','Filing suit: Ashvini,Rohini,Mrigashira,Pushya,UPhalguni,Hasta,Chitra,Anuradha,Dhanishtha,Revati; no Tue/Sat.','XVII p.176')
ram('legal_matters','lagna_shuddhi','Jupiter trikona; no malefic sixth; lagna/sixth lords far apart; Aries lagna or navamsha; benefics kendras imply peace. Do not override legal deadlines.','XVII p.176')

# Additional activities explicitly listed in classical witnesses.
for id,title in [('cradling','Cradling / dolarohana'),('upaveshana','Upaveshana / first sitting'),('tree_planting','Tree / creeper planting'),('ploughing','First ploughing'),('grain_storage','Grain storage'),('new_grain_eating','Eating new harvest grain / navanna'),('new_clothes','Wearing new clothes'),('jewellery_wearing','Wearing jewellery'),('jewellery_manufacture','Making jewellery'),('cattle_trade','Buying / selling cattle'),('debt_repayment','Debt repayment / rnamoksha'),('shaving','Routine shaving / nails'),('medicine_preparation','Preparing medicine'),('bath_after_illness','Bath after recovery'),('bride_entry','Bride’s first entry'),('dviragamana','Bride’s second coming / dviragamana'),('royal_coronation','Royal coronation / rajabhisheka'),('vedarambha','Vedic study / vedarambha'),('upakarma','Upakarma / annual Vedic renewal'),('boat_building','Boat building / launching'),('coin_minting','Coin / royal seal establishment')]:a(id,title)
mc('cradling','masa','Cradle raising on12/16/6/10 days, auspicious day,mridu/laghu/dhruva. Solar-star cradle chakra separate.','5.14–15')
mc('upaveshana','masa','Fifth month; worship Earth/Varaha; Mars favourable,non-rikta. Dhruva,Mrigashira,Jyeshtha,Anuradha,laghu.','5.21')
mc('tree_planting','nakshatra','Vishakha,Mula,mridu,dhruva,Shatabhisha,kshipra.','2.13')
mc('ploughing','nakshatra','Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra; avoid Sun/Sat; weak malefics,well-grown Moon in watery navamsha,Jupiter lagna.','2.28')
mc('ploughing','lagna','Not Leo/Aquarius; verse repeats Cancer/Aries/Capricorn/Aquarius as loss-signs; no rikta/6. Keep textual repeat not silently repair.','2.28')
mc('grain_storage','nakshatra','Exclude mixed,ugra,Ardra,Ashlesha,Jyeshtha; avoid Cancer/Aries/Libra lagna; auspicious day. Separate grain growth stars dhruva,Pushya,Vishakha,Jyeshtha,Ashvini,chara.','2.33')
mc('new_grain_eating','nakshatra','Chara/kshipra/mridu,good lagna; avoid nanda,visha-ghati,Chaitra/Pausha,Sat/Tue.','2.37')
mc('new_clothes','nakshatra','Revati,dhruva,Ashvini,Hasta,Pushya,Punarvasu plus compact panchaka/vasava expression in2.10 (exact expansion U); red garment Mars day special; avoid rikta/Sat/Mon/Tue generally.','2.10')
mc('new_clothes','apavada','At marriage, Brahmana’s instruction or king’s affectionate gift, clothes may be worn on otherwise rejected star/day.','2.12','निन्द्येऽपि धिष्ण्ये वारादौ वस्त्रं धार्यं')
mc('jewellery_wearing','apavada','MC2.10 includes coral,teeth,conch,gold with clothes; wearing not purchase.','2.10')
mc('jewellery_manufacture','nakshatra','Tri-pushkara,chara,kshipra,dhruva for making ornaments; gems exclude tikshna/ugra; Sunday/Tuesday with Aries/Scorpio/Leo lagna; pearl ornaments additional chara/dhruva/mridu/kshipra.','2.19')
mc('cattle_trade','nakshatra','Kshipra,Revati,Krittika,Jyeshtha,Mrigashira,Punarvasu,Shatabhisha,Dhanishtha for cattle buying/selling; 2.16 prohibits sale in buying-star and vice versa. Keep scoped cattle exception separate.','2.13–17')
ns('debt_repayment','vara','Shridhara: Guru/Shani days/signs/amshas,rikta,on Saturday kulika rising; Anuradha second pada and Maitra muhurta. Exact AND/OR logical grouping requires punctuation collation, do not assume all simultaneous.','z130730235453','Rnamoksha','रिक्तासुमंददिवसेकुलिकोदयेच')
kp('debt_repayment','gulika','Gulika lagna Tue/Sat/Sun with9/14/4 respectively auspicious, but Vishti+Gulika on same weekday/tithi groups in following paragraph adverse. Internal conjunction-sensitive tension; do not globally ban gulika for repayment.','XXXII p.165')
mc('shaving','tithi','Chaula weekdays/stars cross-reference; avoid vyatipata,11,12,9th day,sandhya,rikta,parva,night; context restrictions after bathing/oiling/eating and departure.','5.34–36')
add('shaving','apavada','Royal order,brahmana consent,marriage,death impurity,release from bonds,sacrificial initiation permit all stars.','BS97.14',BS,q='sarveṣu śastaṃ kṣurakarma bheṣu//')
kp('medicine_preparation','tithi','6/8/4/14/9 good;2/12 reject;some1/6/11;movable best,fixed avoid,dual neutral;6/7/8 empty;fixed karanas and nitya-yogas good,Vishti reject.','XXXI p.163')
ram('medicine_preparation','lagna','OCR says Chara OR Dwiswabhava then says common signs invariably rejected. Internal contradiction must be scanned, not repaired by assumption.','XV p.168')
ns('bath_after_illness','nakshatra','Shripati rejects dhruva,Ashlesha,Punarvasu,Swati,Magha,Revati and Mon/Fri. Next Sanskrit says bahula-paksha; Marathi says Shukla. Preserve Sanskrit/translation conflict.','z130731000107','Arogya-snana')
mc('bride_entry','masa','Within16 days: even days and5/7/9; later odd year/month/day,after5th year unrestricted. Exact16-day boundary from coded astidina should be commentary-collated.','7.1')
mc('bride_entry','nakshatra','Dhruva,kshipra,mridu,Shravana,Dhanishtha,Mula,Magha,Swati; no rikta/Tue/Sun; some also Wed.','7.2')
mc('dviragamana','masa','Odd year; Sun Aquarius/Scorpio/Aries;Sun/Jupiter shuddhi;benefic weekday;Gemini/Pisces/Virgo/Libra/Taurus lagna;kshipra/dhruva/chara/Mrigashira/mridu.','8.1')
mc('dviragamana','other_doshas','Facing/right Venus prohibited for child,pregnant,newly married; city-entry,emergency,marriage,first deity/pilgrimage,royal harassment,bride-entry exemptions and lineage exemptions.','8.2–4')
mc('royal_coronation','ayana','Uttarayana; Jupiter/Moon/Venus risen/strong;Mars/Sun/lagna,dasha,natal lords strong; noChaitra/rikta/Tue/night/adhika.','10.1–4')
mc('royal_coronation','nakshatra','Jyeshtha,Shravana,kshipra,mridu,dhruva;shirsodaya or natal-upachaya rising;malefics3/6/11,benefics kendra/trikona/11/2/3.','10.2')
mc('vedarambha','nakshatra','Veda-specific lists in5.57 (not one universal study list); broader study5.38; exact cryptogram expansions U.','5.38,54–57')
kp('upakarma','masa','Dedicated chapter IX pp57–60, adhika/mala month and Shravana/Bhadrapada full Moon distinctions. Located and downloaded, not yet extracted losslessly.','IX pp.57–60')
mc('boat_building','nakshatra','Exclusion expression yamya-traya-vishakhendra-sarpa-pitryesha is NOT fully expanded; exact yamya-traya parsing U. Thu/Fri/Sun and good lagna; see NS Candeshvara for explicit different list.','2.38')
ns('boat_building','nakshatra','Candeshvara list in Rnamoksha section: Revati,Ashvini,Shatabhisha,Anuradha,Chitra,Mrigashira,Hasta,Dhanishtha,Krittika;Thu/Fri.','z130730235453','Candeshvara, nauka')
mc('coin_minting','nakshatra','Dhruva,mridu,chara,kshipra;weekday cryptogram vindusaure is U pending commentary (do not add Tuesday);fulla/jaya tithi;not Guru/Shukra asta;benefics lagna.','2.20')
ns('coin_minting','vara','NS says noSat/Mon. MC weekday cryptogram is unresolved here; NO verified conflict is claimed.','z130730235453','Rajamudra')

# Additional checked typed witnesses; no independent attribution beyond the quoting work.
ns('pumsavana','masa','Jatukarnya in Prayogaparijata: second/third or with simanta; Brhaspati: third except grsti (previously delivered woman), for whom4/6/8; Yama first/second. Preserve distinctions rather than choose one month.','z130624051105','Pumsavana, named quotations','द्वितीयेवातृतीयेवामासिपुंसवनंभवेत्‍')
ns('pumsavana','vara','Jyotirnibandha quoting Vasishtha: Sunday/Tuesday/Thursday beneficial, Monday/Wednesday/Friday/Saturday adverse. Not an independently verified Vasishtha-samhita verse.','z130624051105','Vasishtha via Jyotirnibandha','स्त्रीपुत्रलाभोरविभौमजीवैः')
ns('idol_pratishtha','masa','Matsya allows Chaitra,Phalguna,Jyeshtha,Vaishakha,Magha; Narada excludes Chaitra. Hemadri restricts Magha approval to non-Vishnu installation, citing Vishnudharma. Preserve quotation context.','z130727004730','Murtipratishtha, Matsya/Narada/Hemadri','नारदस्तुचैत्रंनिषेधति')
ns('idol_pratishtha','apavada','Vaikhanasa via Madhaviya permits also dakshinayana for Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini. These are deity-scoped exceptions to generic uttarayana.','z130727004730','Vaikhanasa via Madhaviya','मातृभैरववाराहनरसिंहत्रिविक्रमाः')
ns('idol_pratishtha','tithi','Matsya:1,2,3,5,6,7,8,10,11,12,13,full Moon favourable with specified fruits;4 destructive except Yama/Vinayaka;9 destructive except Bhadrakali;14/amavasya adverse. Keep deity exceptions.','z130727004730','Matsya quoted')
ns('tree_planting','nakshatra','Candeshvara: Punarvasu,Mrigashira,Magha,Pushya,Vishakha,Revati,Mula,three Uttaras,Ashvini,Shatabhisha. Differs from MC generic mridu/dhruva expansion.','z130727004628','Vrksaropana')
# Short manually checked scan excerpts; status T is restricted to the inspected page.
add('property_purchase','vara','Tuesday is explicitly included in this scanned translation.','Kalaprakasika XXI printed112 / PDF142',K,q='',status='T')
activities['property_purchase']['rules'][-1]['transcribed']='To Buy Land and Cattle—Monday, Tuesday, Wednesday and Saturday are good.'
add('diksha','masa','The printed translation itself both praises and prohibits Magha in one page; this is not merely OCR noise.','Kalaprakasika X printed61 / PDF91',K,status='T')
activities['diksha']['rules'][-1]['transcribed']='Magha tends to intellectual growth'
activities['diksha']['rules'][-1]['transcribed_2']='No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha which are known as Pithur-Masa.'

ns('bhoomi_pujan_shilanyas','masa','Jyotirnibandha quoting Badarayana explicitly prescribes sutrarambha,shilanyasa,stambharambha in Vaishakha,Phalguna,Pausha,Shravana,Margashirsha. Narada quoted gives Margashirsha,Phalguna,Vaishakha,Magha,Shravana,Kartika for building. Kaladarsha interprets Vaishakha/Shravana/Kartika as SOLAR Taurus/Leo/Scorpio; do not conflate lunar months.','z130731000349','Grharambha, named quotations','सूत्रारंभः शिलान्यासः स्तंभारंभः प्रशस्यते')
ns('bhoomi_pujan_shilanyas','apavada','Pausha/Ashadha prohibitions scoped to principal house; allowed road-house/mathas. Kumbha month allowed buildings except granary; kitchen/dining have separate months. This is the source’s own scope interpretation, not corpus reconciliation.','z130731000349','Kaladarsha / Karanatantra')
ns('well_digging','nakshatra','Varaha quoted: Hasta,Shatabhisha,Revati,Shravana,Magha,Anuradha,three Uttaras,Rohini,Pushya; alternate commencement list adds Mrigashira/Dhanishtha. Mon/Wed/Thu/Fri,non-rikta/non-chidra,Taurus/Capricorn/Cancer/Aquarius/Pisces,eighth clear.','z130727004009','Kshudrakala, Varaha')
ns('well_digging','apavada','Reservoir CONSECRATION distinct: Bhavishya via Hemadri says full of water,especially Kartika,some after uttarayana,and no fixed time because WATER is the cause. Dipika prescribes Magha-six-month Shukla excluding Vishnu sleep. Do not reconcile the water-event and seasonal rules.','z130727004009','Bhavishya / Dipika','नकालनियमस्तत्रसलिलंतत्रकारणम्‍')
ns('yajna_havan','apavada','Kriyasara quoted: do not examine ahuti/agni chakra for nitya,naimittika,Durga and (Marathi explanatory scope) samskara homas. Explicit cancellation target is this chakra, not every muhurta factor.','z130730235803','Kriyasara','नित्येनैमित्तिकेदुर्गाहोमादौनविचारयेत्')
for _id in ['sowing','harvest']:
 ns(_id,'nakshatra','Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.','z130730234637','Krshi, Rajamartanda')
ns('grain_storage','nakshatra','Candeshvara: Hasta,Chitra,Punarvasu,Swati,Revati,Shravana,Dhanishtha,Shatabhisha;Thu/Wed/Fri;fixed lagna.','z130730234637','Candeshvara')

# Add required factor audit for every file, not guessed defaults.
for id,x in activities.items():
 used={r['factor'] for r in x['rules']}
 title=x['title']; rows=[]
 text=f'# {title}\n\nStatus: research tranche, not a complete or production-ready rule set.\n\n{x["scope"]}\n\n'
 text+='## Attested activity-specific records\n\nT = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.\n\n'
 for n,r in enumerate(x['rules'],1):
  r['id']=id.upper()+'-'+str(n).zfill(3)
  text+=f'### {r["id"]} — {r["factor"]} [{r["status"]}]\n\nInterp. {r["interpretation"]}\n\nSource: [{r["citation"]}]({r["url"]}). Edition/witness limitations: see corpus.md source register.\n\n'
  if r['quote']:text+='VQ: “'+r['quote']+'”\n\n'
  if r.get('transcribed'):text+='TRANSCRIBED (scan visually checked): “'+r['transcribed']+'”\n\n'
  if r.get('transcribed_2'):text+='TRANSCRIBED (same page): “'+r['transcribed_2']+'”\n\n'
 text+='## Complete requested-factor audit\n\nA = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.\n\n| Factor | Coverage |\n|---|---|\n'
 for f in F:
  rs=[r for r in x['rules'] if r['factor']==f]
  st='A: '+', '.join(r['id'] for r in rs) if rs else 'U; see shared-rule register for scoped candidates only'
  if rs and all(r['status'] not in ['P','T'] for r in rs):st='O: '+', '.join(r['id'] for r in rs)
  text+=f'| {f} | {st} |\n'
 text+='\n## Explicit gaps / implementation guardrails\n\n- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.\n- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.\n- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.\n- No North/South/Gujarati default is inferred from language or geography alone.\n'
 (P/(id+'.md')).write_text(text)
(P/'rules.json').write_text(json.dumps(activities,ensure_ascii=False,indent=2))
(P/'activity_factor_matrix.tsv').write_text('activity\t'+'\t'.join(F)+'\n'+'\n'.join(id+'\t'+'\t'.join(('A' if any(r['factor']==f and r['status'] in ['P','T'] for r in x['rules']) else 'O') if any(r['factor']==f for r in x['rules']) else 'U' for f in F) for id,x in activities.items())+'\n')
print(len(activities),'activities',sum(len(x['rules']) for x in activities.values()),'records')
