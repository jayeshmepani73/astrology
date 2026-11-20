"""B81: Kalaprakasika (tr. N.P. Subramonia Iyer), chs. III-XII (child rites, tonsure, alphabet, upanayana, Veda study, samavartana)."""
import add8,kpq
B='B81_kalaprakasika_samskaras';W='Kalaprakasika';LC=kpq.LC
META=dict(source_work=W,source_class='muhurta_nibandha',text_type='muhurta treatise, English translation',edition='Kalaprakasika, tr. N. P. Subramonia Iyer (1917), archive.org scan; local pdftotext layer (OCR errors kept verbatim)',url='https://archive.org/',witness='pdf text layer',source_set='extended_list')
def r(a,f,q,pol,interp,tag='direct_activity',basis=None,**k):
    pg,ch,ln=kpq.where(q);assert pg,q
    cv='ch. %s, printed p%d / PDF p%d'%(ch,pg,pg+30)
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the chapter',citation='Kalaprakasika '+cv+' (text line %d)'%ln,cv=cv,polarity=pol,interp=interp,commentary_layer='English translation (Subramonia Iyer)');d.update(k);return d
C='contextual_activity'
R=[
 r('jewellery_wearing','tara_bala','To adorn a child with jewels, choose a day ruled','prescribe','KP III: adorn a child with jewels on the day of the 5th star from its birth star.',tag=C,basis='first adorning of a child with jewels',context_quote='by the 5th asterism from its Janma-Nakshatra'),
 r('cradling','event_relative_day','To cradle a child the best time· is the 1oth. 12th. 16th','prescribe','KP III: cradle the child on the 10th, 12th, 16th or 32nd day after birth (OCR "1oth" = 10th).',context_quote='or the 32nd day after its birth.'),
 r('nishkramana','event_relative_day','In the 3rd month, the, child should be taken out ol','prescribe','KP III: take the child out to see the Sun in the 3rd month, the Moon and the cow in the 4th; Upa-niṣkramaṇa in the same month.',context_quote='month, the child should be made to see the brilliant Moon'),
 r('annaprashana','event_relative_day','Start feeding the son in the 6th manth, failing which','prescribe','KP III: rice feeding for a son in the 6th (else 8th, 10th or 12th) solar month; a daughter in the 7th, 9th or 11th (odd months).',context_quote='in the 8th. roth or 12th solar month. In the case of a'),
 r('annaprashana','tithi','these Thithis should be totally avoided for this function.','prohibit','KP III: avoid the 6th, 8th, 9th, 4th and 14th tithis.',context_quote="Shashti, Asbtami,'Navami, Chathurthi, Chathurdasi-"),
 r('annaprashana','tara_bala','and 19th asterisms from the asterism, at birth, are','prescribe','KP III: the 2nd, 4th, 6th, 8th, 10th, 11th, 13th, 15th, 17th and 19th stars from the birth star are favourable; never the birth star itself.',context_quote='The child should not be fed (for the first time) on a'),
 r('annaprashana','guru_shukra_asta','Jupiter and Venus be " Asthangatha" at the time.','exempt','KP III: the month is what matters most, so Jupiter or Venus being combust does not matter for rice feeding.',context_quote='to feed a child is the month ; and so it does not matter if'),
 r('karnavedha','event_relative_day','This function should be performed on the 12th or the','prescribe','KP IV: ear-boring on the 12th or 16th day, or in the 6th, 7th, 8th or 10th month.',context_quote='or the 1oth month.'),
 r('karnavedha','tithi','Dhasami, Ekadesi, Dwadesi arid Thrayodasi are favoura-','prescribe','KP IV: tithis 2, 3, 5, 6, 7, 10, 11, 12 and 13; a day touched by two stars or two tithis is bad.'),
 r('karnavedha','time_of_day','The forenoon is the best time ; noon is pretty favour-','prescribe','KP IV: forenoon is best, noon fair; afternoon, evening and twilight are inauspicious.'),
 r('karnavedha','lagna','Pisces are considered the best signs. Aries and Capri-','prescribe','KP IV: Taurus, Gemini, Cancer, Virgo, Libra, Sagittarius and Pisces are best; Aries and Capricorn middling; Leo, Scorpio and Aquarius are to be avoided.'),
 r('mundan_chudakarana','age','formed in the 3rd, 5t,h Gr 7th year frGrn.date of its birth or','prescribe','KP V: cūḍā in the 3rd (best), 5th or 7th year from birth or conception.'),
 r('mundan_chudakarana','other_doshas','The ceremony should not.be performed when the mother','prohibit','KP V: not while the mother is pregnant, unless the child is over five.',context_quote='of the child is pregnant'),
 r('mundan_chudakarana','ayana','ceremony when the Sun is in northern course; the other','prescribe','KP V: tonsure in the northern course of the Sun.'),
 r('mundan_chudakarana','guru_shukra_asta','Jupiter and Venus are not in combustion','prescribe','KP V: when Jupiter and Venus are not combust.'),
 r('mundan_chudakarana','nakshatra','The asterisms Rohini, Utharapalguni, Swathi Uthara-','prescribe','KP V: best are Aśvinī, Mṛgaśiras, Punarvasu, Puṣya, Hasta, Citrā, Śravaṇa, Dhaniṣṭhā and Revatī; Rohiṇī, Uttaraphalgunī, Svāti, Uttarāṣāḍhā, Śatabhiṣaj and Uttarabhādrapadā are fair; the rest are to be avoided.'),
 r('mundan_chudakarana','tithi','Panchami, Sapthami, Dhasami, Ekadasi, and Thrayodasi.','prescribe','KP V: tithis 2, 3, 5, 7, 10, 11 and 13; avoid 1, 4, 6, 8, 9, 14, the full moon and the new moon.'),
 r('mundan_chudakarana','time_of_day','Not even a whisper of shaving','prohibit','KP V: avoid night-time for tonsure and shaving.'),
 r('shaving','event_relative_day','After tonsure, the first shaving should be on the 2nd,','prescribe','KP V: after tonsure, the first shave on the 2nd, 6th, 8th or 9th day; avoid the 3rd, 4th, 5th, 7th and 22nd days and Chandrāṣṭama.'),
 r('vidyarambha','age','This should be done in the fifth year ot the','prescribe','KP VI: begin learning the alphabet in the 5th year, before upanayana.',context_quote='The study of the alphabet should be started before'),
 r('vidyarambha','ayana','and during the northern course of the Sun ; only,','prescribe','KP VI: in the northern course of the Sun, avoiding the month with the Sun in Aquarius.'),
 r('vidyarambha','tithi','Prathamai, Chathurthi, Shashti, Ashtami, Navami.','prohibit','KP VI: the bright fortnight and the first five tithis of the dark one; avoid 1, 4, 6, 8, 9, 14, the full moon and the new moon.'),
 r('vidyarambha','time_of_day','Forenoon is commendable, and the noon far more so;','prescribe','KP VI: forenoon good, noon better; afternoon, twilight and night excluded.'),
 r('upanayana','age','Upanayanam should be performed in the 5th or in the','prescribe','KP VII: the 5th or 8th year from conception or birth; Kṣatriya 11th, Vaiśya 12th; upper limits 16, 20 and 24.',context_quote='the age-limit for' if False else 'Kshathriyas and Vaisyas may have this function in'),
 r('upanayana','masa','For Brahmanas, Chythra and Vysakha months,','prescribe','KP VII: Brāhmaṇas in Caitra or Vaiśākha (Sun in Aries or Taurus); Kṣatriyas in Jyeṣṭha or Āṣāḍha; Vaiśyas in Āśvayuja or Kārttika.'),
 r('upanayana','ayana','The best season is when the Sun is in his northern','prescribe','KP VII: the northern course of the Sun, between Capricorn and Gemini; "the rest of the year will not do".'),
 r('upanayana','apavada','the function should not be stopped even if','exempt','KP VII: since the time is ordained by the Vedas, an unfavourable Jupiter does not stop upanayana (propitiate him instead).',context_quote='Jupiter h,. located in an unfavourable sign.'),
 r('vedarambha','nakshatra','To start the much-esteemed study of the Vedas,','prescribe','KP XI: Veda study in Mṛgaśiras, Ārdrā, Punarvasu, Puṣya, Hasta, Citrā, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā and Śatabhiṣaj.'),
 r('vedarambha','tithi','Prathamai, Chathurthi, Ashtami, Navami, Dhwa-','prohibit','KP XI: avoid the 1st, 4th, 8th, 9th and 12th tithis, the full moon and the new moon; the 7th and 13th are neutral.'),
 r('vedarambha','lagna','Common signs are auspicious ; Movable signs are','prescribe','KP XI: common signs auspicious, movable neutral, fixed excluded; nothing in the 8th house.'),
 r('vedarambha','other_doshas','Pradhosham is fatal to the study of the Vedas.','prohibit','KP XI: pradoṣa (the 4th, 7th or 13th tithi running into the night) is fatal to Veda study.'),
 r('samavartana','nakshatra','The following asterisms are geod for the Snaana','prescribe','KP XII: the samāvartana bath in Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Hasta, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā or Revatī (Svāti by some).'),
 r('samavartana','tithi','Avoid Rikthai, Prathamai, Ashtami, Full-Mo6n and','prohibit','KP XII: avoid riktā, the 1st, the 8th, the full moon and the new moon; the bath comes just before marriage.'),
 r('samavartana','vara','Sunday, Monday, Wednesday, Thursday and Friday','prescribe','KP XII: Sunday, Monday, Wednesday, Thursday and Friday for the bath; Saturday and Tuesday are unfavourable.',context_quote='are auspicious for the Snaana'),
]
add8.add(B,META,R)
