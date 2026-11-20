"""B84: Kalaprakasika chs. XXV-XXVIII (foundation, house, grahapravesam, coronation, riding, animals, installing a deity)."""
import add8,kpq
B='B84_kalaprakasika_house_king_deity';W='Kalaprakasika';LC=kpq.LC
META=dict(source_work=W,source_class='muhurta_nibandha',text_type='muhurta treatise, English translation',edition='Kalaprakasika, tr. N. P. Subramonia Iyer (1917), archive.org scan; local pdftotext layer (OCR errors kept verbatim)',url='https://archive.org/',witness='pdf text layer',source_set='extended_list')
def r(a,f,q,pol,interp,tag='direct_activity',basis=None,**k):
    pg,ch,ln=kpq.where(q);assert pg,q
    cv='ch. %s, printed p%d / PDF p%d'%(ch,pg,pg+30)
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the chapter',citation='Kalaprakasika '+cv+' (text line %d)'%ln,cv=cv,polarity=pol,interp=interp,commentary_layer='English translation (Subramonia Iyer)');d.update(k);return d
C='contextual_activity'
R=[
 r('bhoomi_pujan_shilanyas','nakshatra','The following    asterisms are the best.-Rohini,','prescribe','KP XXV: lay a foundation in Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Uttaraphalgunī, Citrā, Svāti, Anurādhā, Mūla, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā or Revatī; star pairs are given for each cardinal side, and further stars for kitchens, halls and so on.',context_quote='To lay the foundation for the construction of a build-'),
 r('bhoomi_pujan_shilanyas','masa','prosperous months to lay the foundation of the kitchen, the','prescribe','KP XXV: Jyeṣṭha, Bhādrapada, Mārgaśīrṣa and Phālguna for the foundation of a kitchen, cowshed or rice-mill (Interp.: specific buildings only).',tag=C,basis='foundation of kitchen or cowshed'),
 r('bhoomi_pujan_shilanyas','tithi','All odd Thithis except Navami are good. Ofthe even','prescribe','KP XXV: odd tithis except the 9th; of the even ones, the 2nd, 6th and 10th.'),
 r('bhoomi_pujan_shilanyas','vara','Learned astrologers recommend Monday, Wednesday,','prescribe','KP XXV: Monday, Wednesday, Thursday, Friday and Saturday for laying the foundation.'),
 r('bhoomi_pujan_shilanyas','lagna','Fixed signs are the best ; Common signs occupied by','prescribe','KP XXV: fixed signs best; common signs only with benefics in them.'),
 r('bhoomi_pujan_shilanyas','guru_shukra_asta','The construction of, and entry ittto, a house should not','prohibit','KP XXV: do not begin building or entering a house while the owner\'s wife is pregnant or Jupiter and Venus are combust.',context_quote='and when Jupiter and Venus are combust.'),
 r('bhoomi_pujan_shilanyas','tara_bala','cultural Work, Education, Coronation-all these should be','prescribe','KP XXV: foundation-laying, ornamentation, agriculture, education and coronation under the birth star or the 10th from it.',context_quote='Laying the foundation stone, Ornamentation, Agri-'),
 r('royal_coronation','tara_bala','cultural Work, Education, Coronation-all these should be','prescribe','KP XXV: coronation (with foundation-laying etc.) under the birth star or the 10th from it.'),
 r('griha_pravesh_new','guru_shukra_asta','The construction of, and entry ittto, a house should not','prohibit','KP XXV: no house entry while Jupiter and Venus are combust or the wife is pregnant.'),
 r('griha_pravesh_new','paksha','performed in Sukla Paksha and within the first to Thithis','prescribe','KP XXVI: gṛhapraveśa in the bright fortnight or the first ten tithis of the dark, in the forenoon or at noon ("to" = 10, OCR). The text does not separate new and old houses.'),
 r('griha_pravesh_new','nakshatra','The best asterisms are:-;-Rohini, Mrigasirsha, Punar-','prescribe','KP XXVI: Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Śatabhiṣaj, Uttarabhādrapadā and Revatī.'),
 r('griha_pravesh_new','tithi','The best Thithis are:-Prathamai of the dark fortnight,','prescribe','KP XXVI: dark 1st; the 2nd, 3rd, 5th, 7th and 10th; bright 11th and 13th.'),
 r('griha_pravesh_new','vara','and Venus, the respective lords of these days. Saturday','prescribe','KP XXVI: Monday, Wednesday, Thursday and Friday; Saturday neutral; avoid the rest.'),
 r('griha_pravesh_new','lagna','The rising sign at the moment should be a Fixed one.','prescribe','KP XXVI: a fixed lagna; common middling; movable only with a Taurus navāṃśa.'),
 r('griha_pravesh_new','other_doshas','It is inauspicious to celebrate this function when Venus','prohibit','KP XXVI: not with Venus in front of you or on your left, unless she is in her own, friendly or exaltation sign; the time must also suit the wife.'),
 r('griha_pravesh_old','paksha','performed in Sukla Paksha and within the first to Thithis','prescribe','KP XXVI: the one set of gṛhapraveśa rules (bright fortnight, forenoon or noon) does not distinguish new from old houses, so it is entered here too (Interp.).',tag=C,basis='Grahapravesam (house type not specified)'),
 r('griha_pravesh_old','nakshatra','The best asterisms are:-;-Rohini, Mrigasirsha, Punar-','prescribe','KP XXVI: gṛhapraveśa stars (house type not specified).',tag=C,basis='Grahapravesam (house type not specified)'),
 r('royal_coronation','paksha','Choose the bright half of the lunar month and a day,','prescribe','KP XXVII: crowning in the bright fortnight, with Vedic benedictions in the forenoon.',context_quote='therein, bereft of all adverse qualities. In the forenoon'),
 r('royal_coronation','nakshatra','The best asterisms for coronation are :-Aswini,','prescribe','KP XXVII: Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā and Revatī.'),
 r('royal_coronation','tithi','All odd Thithis of the bright half of the lunar month','prescribe','KP XXVII: odd bright tithis except the 9th; of the even ones, the 2nd and 10th.'),
 r('royal_coronation','lagna','All Rasis tsigns) except Libra, Scerpio, Virgo and','prescribe','KP XXVII: all signs except Libra, Scorpio, Virgo and Capricorn; nothing in the 8th house.'),
 r('vehicle_purchase','nakshatra','To seat oneself on horseback or any other convey-','prescribe','KP XXVII: first riding of a horse or other conveyance in Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Maghā, Uttaraphalgunī, Hasta, Citrā, Svāti, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā and Revatī; tithis except 1, 6, 11 and the full moon; not Sunday or Tuesday. Riding, not buying (Interp., W).',tag=C,basis='mounting a conveyance'),
 r('cattle_trade','nakshatra','To buy a Horse_:_T0 buy or break in a horse any of','prescribe','KP XXVII: buy or break in a horse in Aśvinī, Kṛttikā, Mṛgaśiras, Punarvasu, Puṣya, Uttarabhādrapadā, Hasta, Svāti, Viśākhā, Anurādhā or Dhaniṣṭhā.',tag=C,basis='buying livestock (horses)'),
 r('cattle_trade','nakshatra','To buy, tame or make use of an elephant the pros-','prescribe','KP XXVII: buy, tame or use an elephant in Aśvinī, Mṛgaśiras, Punarvasu, Puṣya, Maghā, ...; elephants, horses and cows are to be bought on auspicious days under a benefic lagna.',tag=C,basis='buying livestock (elephants)'),
 r('idol_pratishtha','ayana','the first half of the ye11r-wh~n the Sun is in his northern','prescribe','KP XXVIII: install a deity in the northern course of the Sun, in the bright fortnight, with Jupiter and Venus visible.'),
 r('idol_pratishtha','masa','course. Avoid the month of Magha, The wise man should','prohibit','KP XXVIII: avoid Māgha.'),
 r('idol_pratishtha','nakshatra','The following asterisms are excellent:- Rohini,','prescribe','KP XXVIII: Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Svāti, Uttarāṣāḍhā and Uttarabhādrapadā are excellent; Aśvinī, Citrā, Anurādhā, Mūla, Śravaṇa and Dhaniṣṭhā middling.'),
 r('idol_pratishtha','tithi','All odd Thithis except Navami are auspicious. Of','prescribe','KP XXVIII: odd tithis except the 9th; the 2nd, 6th and 10th.'),
 r('idol_pratishtha','lagna','Choose Fixed signs. To install a female Deity, a','prescribe','KP XXVIII: fixed signs; a common sign for a goddess; never movable signs.'),
 r('idol_pratishtha','other_doshas','Avoid the ceremony at the following periods :-The','prohibit','KP XXVIII: avoid the end of an ayana, year, tithi or star; vedha stars; Vyatīpāta; eclipses; śūnya months, days and signs; ṣaḍaśītimukha; halo days; days when the Sun is not seen.'),
]
add8.add(B,META,R)
