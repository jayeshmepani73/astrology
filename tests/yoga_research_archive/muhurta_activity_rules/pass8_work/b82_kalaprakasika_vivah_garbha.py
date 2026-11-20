"""B82: Kalaprakasika chs. XIII-XVII (marriage, nisheka, pumsavana, simanta)."""
import add8,kpq
B='B82_kalaprakasika_vivah_garbha';W='Kalaprakasika';LC=kpq.LC
META=dict(source_work=W,source_class='muhurta_nibandha',text_type='muhurta treatise, English translation',edition='Kalaprakasika, tr. N. P. Subramonia Iyer (1917), archive.org scan; local pdftotext layer (OCR errors kept verbatim)',url='https://archive.org/',witness='pdf text layer',source_set='extended_list')
def r(a,f,q,pol,interp,tag='direct_activity',basis=None,**k):
    pg,ch,ln=kpq.where(q);assert pg,q
    cv='ch. %s, printed p%d / PDF p%d'%(ch,pg,pg+30)
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the chapter',citation='Kalaprakasika '+cv+' (text line %d)'%ln,cv=cv,polarity=pol,interp=interp,commentary_layer='English translation (Subramonia Iyer)');d.update(k);return d
C='contextual_activity'
R=[
 r('vivah','other_doshas','There are ten 11 Considerations " necessary to the','prescribe','KP XIII: the ten porutthams (dina, gaṇa, mahendra, strī-dīrgha, yoni, rāśi, rāśyadhipati, vaśya, rajju, vedha) decide whether a match is suitable.',basis='suitability of a match before marriage'),
 r('vivah','ayana','is excellent; Dakshinayana (the second half when the Sun','prescribe','KP XIV: uttarāyaṇa is excellent, dakṣiṇāyana middling.'),
 r('vivah','age','6th or 7th year of the bride when Jupiter is well-placed in','prescribe','KP XIV: marry the bride in her 5th, 6th or 7th year, with Jupiter well placed (the text\'s own rule; reported, not endorsed).'),
 r('vivah','nakshatra','The following asterisms are the best·; they favour the','prescribe','KP XIV: Rohiṇī, Mṛgaśiras, Maghā, Uttaraphalgunī, Hasta, Svāti, Anurādhā, Mūla, Uttarāṣāḍhā, Uttarabhādrapadā and Revatī.'),
 r('vivah','tithi','Thithis after Ashtami of Krishna Pak','prohibit','KP XIV: tithis 2, 3, 5, 7, 10, 11 and 13 are best; all tithis after the dark 8th are inauspicious.'),
 r('vivah','lagna','The best signs are Gemini, Virgo and Libra. Aries,','prescribe','KP XIV: Gemini, Virgo and Libra are best; avoid Aries, Capricorn, Scorpio and Pisces.'),
 r('vivah','vara','ed. Choose Monday, Wednesday, Thursday or Friday and','prescribe','KP XIV: Monday, Wednesday, Thursday and Friday; avoid Saturday, Sunday and Tuesday.'),
 r('vivah','guru_shukra_asta','Marriage within 8 days after the re-appearance of','prohibit','KP XIV: not within 8 days after Jupiter rises again or 15 days before he sets, nor within a week after Venus rises or just before she sets.',context_quote='Marriage within a wtek after the re-appearance(Udha-'),
 r('garbhadhana','nakshatra','The best asterisms are Rohini, Utharapalguni, Hastha,','prescribe','KP XVI (Niṣeka): Rohiṇī, Uttaraphalgunī, Hasta, Svāti, Anurādhā, Mūla, Uttarāṣāḍhā, Śravaṇa, Śatabhiṣaj, Uttarabhādrapadā and Revatī are best.'),
 r('garbhadhana','tithi','All Thi this except Chathurthi, Ashtami. N avami,','prescribe','KP XVI: all tithis except 4, 8, 9, 14, the full moon and the new moon; the 12th is also inauspicious.'),
 r('garbhadhana','tara_bala','(Thri -J enma) therefrom    should be strictly avoided.','prohibit','KP XVI: avoid the birth star and the 10th and 19th stars from it.'),
 r('garbhadhana','day_count','the first four days of the menses should be avoided.','prohibit','KP XVI: the ṛtu is 16 days; avoid the first four; even days for a son.'),
 r('garbhadhana','lagna','The beneficent signs are Taurus, Gemini, Cancer,','prescribe','KP XVI: Taurus, Gemini, Cancer, Leo, Virgo, Libra and Pisces.'),
 r('pumsavana','event_relative_day','family way, in the 3rd month, preferably, when symp-','prescribe','KP XVII: puṃsavana in the 3rd month of pregnancy, or the 4th, 6th or 8th in Puṣya or Śravaṇa.',context_quote='also be celebrated in the 4th, 6th or 8th month under'),
 r('pumsavana','tithi',"All Thithis except' Chathurthi, Shashti, Ashtami,",'prescribe','KP XVII: all tithis except 4, 6, 8, 9, 12, 14, the full moon and the new moon.'),
 r('pumsavana','lagna','All signs, except    Gemini, Cancer and Virgo, are','prescribe','KP XVII: all signs except Gemini, Cancer and Virgo (Virgo strictly avoided).'),
 r('pumsavana','sequence','Seemantham in which case the delineations for the latter','prescribe','KP XVII: these rules apply only when puṃsavana is done separately; usually it is joined to sīmanta and follows its rules.'),
 r('simantonnayana','event_relative_day','mantham. This must take place in the 4th, 6th or 8th','prescribe','KP XVII: sīmanta in the 4th, 6th or 8th solar month; the 5th or 7th for followers of Baudhāyana and Kauṣītaki; Śaṅkha: any time before delivery; first conception only.',context_quote='Followers of Bhodhayana and Kowsheethaka may'),
 r('simantonnayana','nakshatra','The following asterisms are excellent :-H.ohini,','prescribe','KP XVII: Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Uttaraphalgunī, Uttarāṣāḍhā, Uttarabhādrapadā, Hasta, Śravaṇa and Revatī.'),
 r('simantonnayana','tithi','Avoid Chathurthi, Shashti, Ashtami,Navami.Chathur-','prohibit','KP XVII: avoid the 4th, 6th, 8th, 9th and 14th tithis and the new moon.'),
 r('simantonnayana','tara_bala','5th, 7th, 1oth, 1gth, 22nd and 27th asterisms, from the','prohibit','KP XVII: avoid the 3rd, 5th, 7th, 10th, 19th, 22nd and 27th stars from the birth star, and Chandrāṣṭama.'),
 r('simantonnayana','guru_shukra_asta','Venus produce no evil, if combust, at the.time of the','exempt','KP XVII: since the month comes first, a combust Jupiter or Venus does no harm; adhimāsa is to be avoided.'),
]
add8.add(B,META,R)
