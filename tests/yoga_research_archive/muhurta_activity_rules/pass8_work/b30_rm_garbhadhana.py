import add8
from b28_rm_veda_sam import r,m,D,C
m=dict(m,edition='Anandasrama Sanskrit Series 39, Part 1 (1899); Garbhadhana-prakarana, Garbhadhana-kala printed pp.680-681 (n687-n688) and Garbhadhana-prayoga p.694 (n701); archive.org page images (offset in this section n = printed page + 7)')
K='Garbhādhāna-kāla';P='Garbhādhāna-prayoga'
def g(*a,**kw):
    p=a[3];n=p+7
    return r(*a,cv='p.%d (n%d)'%(p,n),scan_image='sources/pass8/rm/rm_n%d.jpg'%n,**kw)
A='garbhadhana'
X=[
g(A,'event_relative_day','ऋतुः स्वाभाविकः स्त्रीणां रात्रयः षोडश स्मृताः । चतुर्भिरितरैः सार्धमहोभिः सह गर्हितैः',680,'Manu',D,K,'SRM p.680 (Manu): the natural season is sixteen nights from the onset of menses, the first four being censured.','require'),
g(A,'day_count','युग्मासु पुत्रा जायन्ते स्त्रियोऽयुग्मासु रात्रिषु । तस्माद्युग्मासु पुत्रार्थी संविशेदार्तवे स्त्रियम्',680,'Manu',D,K,'SRM p.680 (Manu): even nights give sons and odd nights daughters, so one wanting a son should approach on the even nights.','prefer'),
g(A,'time_of_day','नाऽऽर्तवेऽपि दिवा व्रजेत्',680,'Śaṅkha-Likhita',D,K,'SRM p.680 (Śaṅkha-Likhita): not by day, even in the season.','avoid'),
g(A,'tithi','षोडशर्तुर्निशाः स्त्रीणां तस्मिन्युग्मासु संविशेत् । ब्रह्मचर्ये च पर्वाण्याद्याश्चतस्रो विवर्जयेत्',680,'Yājñavalkya',D,K,'SRM p.680-681 (Yājñavalkya): sixteen nights; approach on the even ones; avoid the parvan days and the first four. Vijñāneśvara (p.681): the plural "parvāṇi" also covers aṣṭamī and caturdaśī.','avoid'),
g(A,'event_relative_day','दिवा जन्मदिने चैव न कुर्यान्मैथुनं व्रती । श्राद्धं दत्त्वा च भुक्त्वा च श्रेयोर्थी न च पर्वसु',681,'Śivarahasya (via Hemādri)',D,K,'SRM p.681 (Śivarahasya, via Hemādri): not by day, not on one\'s birthday, not after giving or eating at a śrāddha, not on parvan days. The text says this applies outside the season and that darśa etc. are excluded in any case.','avoid'),
g(A,'tithi','षष्ठ्यष्टमीचतुर्थीचतुर्दश्येकादशीपूर्णिमामावास्याव्यतिरिक्तायां',694,'',D,P,'SRM p.694 (prayoga): within the 4th to 13th nights (excluding the 11th and 13th), on a tithi other than 6, 8, 4, 14, 11, pūrṇimā or amāvāsyā, also avoiding kṣaya tithis and śrāddha days.','avoid',context_quote='चतुर्थ्यादित्रयोदश्यन्तास्वेकादशीत्रयोदशीरहितासु रात्रिषु मध्ये'),
g(A,'vara','रविभौमशनैश्चरव्यतिरिक्ते यस्मिन्कस्मिंश्चिद्वासरे',694,'',D,P,'SRM p.694: on any weekday other than Sunday, Tuesday or Saturday.','avoid'),
g(A,'nakshatra','श्रवणरोहिणीहस्तानूराधास्वातीरेवत्युत्तराशततारकाख्येषु',694,'',D,P,'SRM p.694: in Śravaṇa, Rohiṇī, Hasta, Anurādhā, Svāti, Revatī, the three Uttarās or Śatatārakā (Śatabhiṣaj); the text also lists fallback nakṣatras (Puṣya, Dhaniṣṭhā, Mṛgaśiras, Aśvinī, Citrā, Punarvasu) when no janma-nakṣatra or utpāta fault applies (W: fallback clause read from the scan only, not quoted).','prefer'),
g(A,'lagna','मेषवृश्चिककमकरकुम्भव्यतिरिक्ते लग्ने च गर्भाधानं कुर्यात्',694,'',D,P,'SRM p.694: in a lagna other than Aries, Scorpio, Capricorn or Aquarius, with the Moon well placed. (Printed "मेषवृश्चिककमकरकुम्भ" = meṣa-vṛścika-makara-kumbha; Interp.)','avoid'),
g(A,'exemption','नात्र गुरुशुक्रास्तमलमासादिनिषेधः',694,'',D,P,'SRM p.694: the bans for Jupiter/Venus combustion, malamāsa etc. do not apply to garbhādhāna. RULE ARCHITECT: an explicit exemption from the general asta/adhika gates.','permit'),
g(A,'day_count','तत्र युग्मासु पुत्रार्थी । अयुग्मासु कन्यार्थी',694,'',D,P,'SRM p.694: even nights for a son, odd nights for a daughter.','prefer'),
]
add8.add('B30_ratnamala_garbhadhana',m,X)
