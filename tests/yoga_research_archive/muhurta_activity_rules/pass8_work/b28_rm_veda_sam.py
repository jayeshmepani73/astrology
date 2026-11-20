import add8
from b26_rm_upan import m,lc,D,C,G
def r(a,f,q,p,auth,tag,sec,interp,pol,**kw):
    n=p+3
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=lc,source_activity_pair_support=tag,basis=sec+(' — '+auth+' quoted' if auth else ''),citation='Samskara Ratnamala (Bhatta Gopinatha Dikshita) %s, printed p.%d'%(sec,p),cv='p.%d (n%d)'%(p,n),polarity=pol,interp=interp,scan_image='sources/pass8/rm/rm_n%d.jpg'%n);d.update(kw)
    if auth:d['quoted_authority']=auth
    return d
VA='Vedādhyayana-muhūrta';SA='Samāvartana-kāla'
X=[
r('vidyarambha','masa','उत्तरायणगे सूर्ये कुम्भमासं विवर्जयेत् । विद्यारम्भे व्रतोद्देशे क्षौरे चैव विशेषतः',308,'Saṃgraha',D,VA,'SRM p.308: in uttarāyaṇa avoid the Kumbha (solar) month for vidyārambha, upanayana and tonsure.','avoid'),
r('vidyarambha','tithi','विद्यारम्भो व्रतं क्षौरं न भवेत्तु गलग्रहे',308,'Smṛtisāra',D,VA,'SRM p.308: no vidyārambha, vrata or tonsure on galagraha days (defined in the upanayana section, p.174).','avoid'),
r('vidyarambha','vara','वारे दिनेशभृगुसुज्ञबृहस्पतीनां विद्वानसौ भवति',308,'Mārkaṇḍeya',D,VA,'SRM p.308 (Mārkaṇḍeya, on vidyārambha): on Sunday, Friday, Wednesday or Thursday he becomes learned; Vasiṣṭha p.309: Sunday forenoon, Monday afternoon.','prefer'),
r('vidyarambha','time_of_day','रविवारे तु पूर्वाह्णे विद्यारम्भो विधीयते । चन्द्रवारेऽपराह्णे तु विद्या गुर्वी विधीयते',309,'Vasiṣṭha',D,VA,'SRM p.309 (Vasiṣṭha): on Sunday vidyārambha in the forenoon; on Monday in the afternoon.','prefer'),
r('vidyarambha','nakshatra','हस्तादित्रितये तथा निरृतिभे पूर्वान्त्यभेष्वश्विभे मित्रर्क्षे च मृगादिपञ्चसु शुभः प्रारम्भ आद्यः स्मृतः',309,'Maheśvara',D,VA,'SRM p.309 (Maheśvara, with gloss): first beginning of learning is good under Hasta, Citrā, Svāti, Mūla, the three Pūrvās, Revatī, Aśvinī, Anurādhā, the five from Mṛgaśiras; also Śravaṇa-Dhaniṣṭhā-Śatabhiṣaj, on Jupiter/Venus days, avoiding anadhyāya days, with benefics in kendras.','prefer'),
r('vidyarambha','tithi','अनध्यायाः प्रदोषाश्च षष्ठी रिक्तास्तथैव च । वर्जनीयाः प्रयत्नेन विद्यारम्भे तु सर्वदा',309,'(unnamed)',D,VA,'SRM p.309: always avoid anadhyāyas, pradoṣa (evenings of certain tithis), the 6th and the riktā tithis for vidyārambha.','avoid'),
r('vedarambha','tithi','अनध्यायाः प्रदोषाश्च षष्ठी रिक्तास्तथैव च । वर्जनीयाः प्रयत्नेन विद्यारम्भे तु सर्वदा',309,'(unnamed)',C,VA,'SRM p.309 (section on starting Veda study): avoid anadhyāya, pradoṣa, ṣaṣṭhī, riktā for the start of study.','avoid'),
r('vidyarambha','exemption','भैषज्ये वाहनारोहे आसने शयनेऽशने । विद्यारम्भे बीजवापे क्षुतं हानिकरं नहि',310,'Pratāpamārtaṇḍa / Jyotirnibandha',D,VA,'SRM p.310: a sneeze is not harmful at medicine, mounting a vehicle, sitting, lying, eating, vidyārambha, sowing (omen exemption).','permit'),
r('sowing','exemption','भैषज्ये वाहनारोहे आसने शयनेऽशने । विद्यारम्भे बीजवापे क्षुतं हानिकरं नहि',310,'Pratāpamārtaṇḍa / Jyotirnibandha',D,VA,'SRM p.310: a sneeze is not harmful at sowing (bījavāpa).','permit'),
r('starting_medicine','exemption','भैषज्ये वाहनारोहे आसने शयनेऽशने । विद्यारम्भे बीजवापे क्षुतं हानिकरं नहि',310,'Pratāpamārtaṇḍa / Jyotirnibandha',D,VA,'SRM p.310: a sneeze is not harmful at (taking) medicine.','permit'),
r('samavartana','nakshatra','उदगयन आपूर्यमाणपक्षे रोहिण्यां मृगशिरसि तिष्य उत्तरयोः फल्गुन्योर्हस्ते चित्रायां विशाखयोरित्येतेषु स्नायात्',370,'Gṛhya (sūtra quoted as "gṛhya", with Mātṛdatta)',D,SA,'SRM p.370: the snāna in uttarāyaṇa, in the bright fortnight, under Rohiṇī, Mṛgaśiras, Tiṣya, Uttaraphalgunī, Hasta, Citrā, Viśākhā; Mātṛdatta: if unavailable, other puṇya nakṣatras.','require'),
r('samavartana','nakshatra','रोहिण्यां तिष्य उत्तरयोः फल्गुन्योर्हस्ते चित्रायामैन्द्रे विशाखयोर्वा स्नायात्',371,'Baudhāyana sūtra',D,SA,'SRM p.371 (Baudhāyana): snāna under Rohiṇī, Tiṣya, Uttaraphalgunī, Hasta, Citrā, Jyeṣṭhā (aindra) or Viśākhā.','require'),
r('samavartana','tithi','रिक्तां पर्व तथाऽष्टमीं प्रतिपदं मेषं च कीटं हरिं हित्वा शुद्धियुतेऽष्टमेऽह्नि विमले कुर्यात्समावर्तनम्',371,'Śrīdhara (in Pārijāta)',D,SA,'SRM p.371 (Śrīdhara): avoiding riktā, parva, aṣṭamī, pratipad and the lagnas Meṣa, Vṛścika, Siṃha; with the 8th house clean and the day unblemished (Jupiter/Venus not combust), perform samāvartana — preferred nakṣatras Puṣya, Punarvasu, Revatī, Mṛgaśiras, Hasta, Anurādhā, Uttarās, Rohiṇī, Śravaṇa (same verse).','avoid'),
]
add8.add('B28_ratnamala_vedadhyayana_samavartana',m,X)
