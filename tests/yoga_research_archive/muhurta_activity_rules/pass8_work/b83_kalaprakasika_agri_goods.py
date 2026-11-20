"""B83: Kalaprakasika chs. XIX-XXIV (agriculture, harvest, grain, treasure, land and cattle, new grains, clothes, ornaments)."""
import add8,kpq
B='B83_kalaprakasika_agri_goods';W='Kalaprakasika';LC=kpq.LC
META=dict(source_work=W,source_class='muhurta_nibandha',text_type='muhurta treatise, English translation',edition='Kalaprakasika, tr. N. P. Subramonia Iyer (1917), archive.org scan; local pdftotext layer (OCR errors kept verbatim)',url='https://archive.org/',witness='pdf text layer',source_set='extended_list')
def r(a,f,q,pol,interp,tag='direct_activity',basis=None,**k):
    pg,ch,ln=kpq.where(q);assert pg,q
    cv='ch. %s, printed p%d / PDF p%d'%(ch,pg,pg+30)
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the chapter',citation='Kalaprakasika '+cv+' (text line %d)'%ln,cv=cv,polarity=pol,interp=interp,commentary_layer='English translation (Subramonia Iyer)');d.update(k);return d
C='contextual_activity'
R=[
 r('ploughing','nakshatra','The beneficent asterisms ar.e:-Rohini, Punarvasu,','prescribe','KP XIX (tillage): Rohiṇī, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Anurādhā, Mūla, Uttarāṣāḍhā, Uttarabhādrapadā; others allowed by some.'),
 r('ploughing','other_doshas','For commencing tillage choose the 3rd, 4th, 5th,','prescribe','KP XIX: count from the Sun\'s star: the 3rd-7th, 11th-15th, 19th, 20th and 24th-26th stars; the first six afflict the bullocks and the 13th-18th the owner.'),
 r('ploughing','tithi','To start ploughing on Navami causes damage to','prohibit','KP XIX: all tithis except 4, 6, 8, 9, 12, 14, the full moon and the new moon; ploughing on the 9th harms the crop.'),
 r('ploughing','paksha','Choose the bright fortnight (Sakla~Paksha) and avoid','prescribe','KP XIX: the bright fortnight, not the dark.'),
 r('ploughing','lagna','The fortunate signs are:- Taurus, Gemini, Cancer','prescribe','KP XIX: Taurus, Gemini, Cancer, Capricorn and Pisces; avoid Aries, Leo, Scorpio and Aquarius.'),
 r('sowing','nakshatra','most fruitful asterisms are:-Rohini, Pushya, Magha,','prescribe','KP XIX (sowing): Rohiṇī, Puṣya, Maghā, Uttaraphalgunī, Hasta, Svāti, Viśākhā, Anurādhā, Mūla, Uttarāṣāḍhā, Śravaṇa, Śatabhiṣaj, Uttarabhādrapadā and Revatī; separate lists for roots and for flowers and fruit.'),
 r('sowing','tithi','All Thithis except Prathamai,Dhwithiyai. Chathurthi,','prescribe','KP XIX: all tithis except 1, 2, 4, 6, 7, 9, 11 and 14, and all karaṇas except Viṣṭi, Catuṣpada, Nāga and Kiṃstughna.'),
 r('sowing','other_doshas','To determine the day for sowing a Field.-Note in the','prescribe','KP XIX: count from the star held by Venus: the 7th to 18th stars favour growth.'),
 r('tree_planting','vara','should be planted on Thursday when the rising sign, at','prescribe','KP XIX: seedlings of long-lived fruit trees on a Thursday with Jupiter in the lagna; palms on Wednesday; flower trees on Friday.',tag=C,basis='planting seedlings of trees',context_quote='seedlings of long-lived fruit trees'),
 r('harvest','nakshatra','To start reaping the crop, the most favourable','prescribe','KP XX: begin reaping in Bharaṇī, Rohiṇī, Mṛgaśiras, Ārdrā, Puṣya, Maghā, Uttaraphalgunī, Hasta, Viśākhā, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā or Revatī.'),
 r('harvest','tithi','OfThithis, avoid Chathurthi, Ashtami, Navami, Eka-','prohibit','KP XX: avoid the 4th, 8th, 9th, 11th, 12th and 14th tithis and the new moon, the fixed karaṇas and Viṣṭi.'),
 r('harvest','lagna','To Commen~e Harvest: Choose sign Pisces under the','prescribe','KP XX: Pisces with Bharaṇī, Scorpio with Śravaṇa, or Cancer with Viśākhā.'),
 r('harvest','tara_bala','Avoid Jenma-Nakshathra and the toth and the 19th','prohibit','KP XX: avoid the birth star and the 10th and 19th stars from it.'),
 r('harvest','time_of_day','Begin no work of this kind after nightfall.','prohibit','KP XX: no gathering of fruit (or harvest work) after nightfall.',tag=C,basis='gathering fruits (harvest work)'),
 r('grain_storage','masa','time during the year excepting the months of Sravana and','prohibit','KP XX: grain may be gathered in at any time of the year except Śrāvaṇa and Bhādrapada.',basis='in-gathering (storing) of crops'),
 r('grain_storage','vara','Monday, Thursday, Friday and Saturday are the best','prescribe','KP XX: Monday, Thursday, Friday and Saturday for gathering in grain; avoid Tuesday and Sunday.'),
 r('grain_storage','lagna','No collection of grain should be com-','prohibit','KP XX: fixed signs are best; never begin under a movable rising sign.'),
 r('grain_storage','nakshatra','The best asterisms for expenditure of corn are:-','prescribe','KP XX: stars for drawing on the grain store (Aśvinī, Mṛgaśiras, Punarvasu, Puṣya, etc.); Bharaṇī, Kṛttikā, Rohiṇī and others are forbidden.',tag=C,basis='expenditure from the grain store'),
 r('new_job','vara','To take on Servants etc· -To employ servants and to','prescribe','KP XXI: hire servants on a Thursday with Jupiter in the lagna. This is from the employer\'s side, so it fits new_job only by Interp. (W).',tag=C,basis='employing servants'),
 r('loans','nakshatra','Loan on Pledge- Things given or pledged and money','prohibit','KP XXI: things pledged and money lent at interest under the Sādhāraṇa, Vajra (ugra) or Tīkṣṇa stars do not come back.'),
 r('loans','nakshatra','Loan or Gift of Gold--He who parts with his gold, at a','prohibit','KP XXI: do not lend or give gold under Kṛttikā, Maghā, Mūla, Śatabhiṣaj, Uttaraphalgunī, Punarvasu or the birth star.'),
 r('cattle_trade','nakshatra','To buy or sell a Cow -To buy or sell','prescribe','KP XXI: buy or sell cows in Aśvinī, Punarvasu, Puṣya, Hasta, Svāti, Viśākhā, Jyeṣṭhā, Dhaniṣṭhā or Revatī.'),
 r('cattle_trade','nakshatra','are good, only for buying cattle; not for selling','prescribe','KP XXI: Kṛttikā, Ārdrā, Maghā, Āśleṣā, Svāti and Anurādhā are good for buying cattle only, not for selling.'),
 r('cattle_trade','vara','To Buy Land and Cattle-Monday, Tuesday, Wednesday','prescribe','KP XXI: buy land and cattle on Monday, Tuesday, Wednesday or Saturday, with the day lord in the lagna.'),
 r('business_shop_opening','nakshatra','The following asterisms cause good results in all','prescribe','KP XXI: stars good for "all transactions, buying, selling etc."; signs Taurus, Gemini, Leo, Libra and Scorpio; all tithis except 4, 6, 8, 9, 12 and 14.',tag=C,basis='buying and selling (transactions)'),
 r('legal_matters','lagna','To gain possession of any land your right to which is','prescribe','KP XXI: to win contested land, take a handful of its earth when Cancer rises in the 4th quarter of Bharaṇī, Ārdrā, Viśākhā or Hasta. A disputed claim, not a lawsuit as such (Interp., W).',tag=C,basis='contested land claim'),
 r('new_grain_eating','nakshatra','fruitful for this purp&se :-Aswini, Rohini, Mrigasirsha,','prescribe','KP XXII: the meal of new grain in Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Maghā, Uttaraphalgunī, Hasta, Citrā, Svāti, Viśākhā, Anurādhā, Mūla, Uttarāṣāḍhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Uttarabhādrapadā and Revatī.'),
 r('new_grain_eating','karana','Moon days produce good. Avoid Vishti Karana.','prohibit','KP XXII: tithis except 4, 6, 8, 9, 12, 14, the full moon and the new moon; avoid Viṣṭi.'),
 r('new_grain_eating','lagna','The following signs should be chasen:-Taurus, Can-','prescribe','KP XXII: Taurus, Cancer, Leo, Virgo, Libra, Sagittarius, Capricorn, Aquarius; Pisces is best according to Devaratha.'),
 r('new_grain_eating','masa','year. The months of Ashada, Margasira and Magha are','prohibit','KP XXII: held every year; only Āṣāḍha, Mārgaśīrṣa and Māgha are inauspicious.'),
 r('new_clothes','tithi','Chathurthi, Navami, Chathurdhasi and New-Moon days should be strictly avoided.','prohibit','KP XXIII: tithis 2, 3, 5, 7, 10, 11 and 13 are best; avoid 4, 9, 14 and the new moon.'),
 r('new_clothes','nakshatra','In this way each of the twenty seven asterisms exercises','prescribe','KP XXIII: Aśvinī, Rohiṇī, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Citrā, Svāti, Viśākhā, Anurādhā, Uttarāṣāḍhā, Dhaniṣṭhā, Uttarabhādrapadā and Revatī; results are given star by star.'),
 r('new_clothes','vara','Sunday and Monday have middling','prescribe','KP XXIII: Wednesday, Thursday and Friday are good, Sunday and Monday middling; avoid Tuesday and Saturday.'),
 r('new_clothes','lagna','All signs except Aries, Leo, Scorpio, Sagittarius,','prescribe','KP XXIII: all signs except Aries, Leo, Scorpio, Sagittarius, Aquarius and Pisces.'),
 r('jewellery_wearing','nakshatra','The following are fruitful asterisms for putting on a','prescribe','KP XXIV: stars for putting on a new gold jewel (Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Maghā, ...).'),
 r('jewellery_wearing','tithi','The best.Thithis arc:-Prathamai, Shashti, Panchami,','prescribe','KP XXIV: the 1st, 5th, 6th, 10th and 11th tithis and the full moon; the others are to be avoided.'),
 r('jewellery_wearing','yoga','The days ruled by fortunate Yogas (Siddha Yoga','prescribe','KP XXIV: days of Siddha or Amṛta yoga.'),
 r('jewellery_manufacture','vara','Choose a Saturday governed by asterism Rohini','prescribe','KP XXIV: make a gold jewel on a Saturday in Rohiṇī during the amṛta-ghaṭikā, and wear it at the same conjunction.'),
 r('jewellery_manufacture','lagna','For making and storing silver wares, the','prescribe','KP XXI: make and store silverware when Venus rises on a Saturday, with the Moon in Rohiṇī.'),
 r('vehicle_purchase','other_doshas','vehicle, choose the time when the quadrant or trine occu-','prescribe','KP XXIV: to use a new vehicle (like a new cloth or jewel), Venus should be in a kendra or trine in her own, exaltation or friendly sign; 119 also sends a car (and umbrella, throne, etc.) to the new-clothes rules. "Using", not buying (Interp., W).',tag=C,basis='first use of a new vehicle'),
]
add8.add(B,META,R)
