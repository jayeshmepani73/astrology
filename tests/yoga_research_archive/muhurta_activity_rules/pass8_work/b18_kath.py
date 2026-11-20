import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Kathaka Grhyasutra (Laugaksi)','sources/pass5/titus/kathaka_gs.txt','Kathaka Grhyasutra (Laugaksi)')
def r(a,f,c,tag,basis,interp,pol,part,**k):
    l=c.replace('.',',');return g.r(a,f,c,tag,basis,interp,pol,part=part,cv='KGS %s (TITUS; LGS_%s per TITUS apparatus)'%(c,l),**k)
X=[r('upakarma','nakshatra','9.1',D,'"upākaroti" named','KGS 9.1: in the rains under Shravana he begins the texts.','require','varṣāsu śravaṇenādʰyāyān upākaroti'),
r('upakarma','ritu','9.1',D,'as above','KGS 9.1: rainy season.','require','varṣāsu śravaṇenādʰyāyān upākaroti'),
r('upakarma','day_count','9.10',C,'term end','KGS 9.10: after 4½ or 5½ months he ends the term.','other','ardʰapañcamān māsān adʰītya pañcārdʰaṣaṣṭʰān votsṛjata'.replace('ṛ','r̥')),
r('vedarambha','tithi','9.11',C,'non-study days of the study term','KGS 9.11: no study on amāvāsyā, nor on the "winged" night (pakṣiṇī).','avoid',"tasyānadʰyāyo 'māvasyāṃ pakṣiṇīṃ nādʰīte"),
r('sagai_vagdana','paksha','15.2',C,'"brahmadeyāyāḥ pradānavidʰiṃ" (rite of giving the bride, 15.1)','KGS 15.1–2: the giving of the bride (brāhma form) in the bright fortnight on an auspicious day or on a parvan.','require','śuddʰapakṣasya puṇyāhe parvaṇi vodagagrān darbʰān',context_quote='atʰa brahmadeyāyāḥ pradānavidʰiṃ vakṣyāmaḥ'),
r('vivah','event_relative_day','21.1',D,'"kanyāṃ vivāhayiṣyan"','KGS 21.1: on the night before the second night on which he will marry (W), after midnight, the bride\'s bath-and-offering rite.','require','yām eva dvitīyāṃ rātriṃ kanyāṃ vivāhayiṣyan syāt tasyāṃ rātryām atīte niśākāle',pass8_note='W: meaning of "dvitīyāṃ rātriṃ"'),
r('pumsavana','masa','32.2',D,'32.1 "atʰa puṃsavanam"','KGS 32.2: when most of the pregnancy months have passed (W), three sthālīpākas.','require','bʰūyiṣṭʰagateṣu garbʰamāseṣu',context_quote='atʰa puṃsavanam',pass8_note='W: "bhūyiṣṭhagateṣu garbhamāseṣu" reading as late pregnancy is mine'),
r('namkarana','event_relative_day','34.1',D,'"nāma dʰīyate" named','KGS 34.1: when a son is born a name is given (and 36.3, on the tenth, that same name is given).','require','putre jāte nāma dʰīyate',context_quote='tad eva nāma dʰīyate'),
r('namkarana','event_relative_day','36.1',D,'36.3 "tad eva nāma dʰīyate"','KGS 36.1–3: on the tenth (day) a sthālīpāka is offered and the same name is given.','require','daśamyāṃ tasminn evāgnau'),
r('jatakarma','day_count','35.2',D,'birth-rite offerings (śaṇḍa-marka, 35.1)','KGS 35.2: thus he offers morning and evening for ten days.','require','evaṃ sāyaṃprātar daśāhaṃ juhuyāt'),
r('nishkramana','age','37.1',D,'"darśanam ādityasya" (showing the sun)','KGS 37.1: in the third fortnight the showing of the sun.','require',"tr̥tīye 'rdʰamāse darśanam ādityasya"),
r('nishkramana','time_of_day','37.2',D,'as above','KGS 37.2: on an auspicious day or a parvan, after the sun has risen.','require','puṇyāhe parvaṇi vodite tv āditye'),
r('annaprashana','event_relative_day','39.1',D,'"annaprāśanaṃ" named','KGS 39.1: (sixth month) or when the teeth have come (TITUS: LGS omits this clause).','permit',"ṣaṣṭʰe māse 'nnaprāśanaṃ danteṣu vā jāteṣu",pass8_variant='LGS_39,1 om. "danteṣu vā jāteṣu" per TITUS apparatus'),
r('mundan_chudakarana','age','40.1',D,'"cūḍāḥ kārayate" named','KGS 40.1: when most of the third year has passed.','require','tr̥tīyasya varṣasya bʰūyiṣṭʰagate cūḍāḥ kārayate'),
r('upanayana','age','41.1',D,'"upāyanam" named','KGS 41.1–3: Brahmin in the seventh year, Rajanya ninth, Vaishya eleventh.','require','saptame varṣe brāhmaṇasyopāyanam'),
r('upanayana','age','41.4',D,'limit','KGS 41.4: no transgression up to 16 / 22 / 24.','avoid','ā ṣoḍaśād brāhmaṇasyānatikrama ā dvāviṃśād rājanyasyā caturviṃśād vaiśyasya'),
r('keshanta','age','44.1',D,'"godānam" named','KGS 44.1: godāna in the sixteenth year, or when (Veda study) is finished.','require','ṣoḍaśe varṣe godānam agnau vā samāpte')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','chhathi_shashthi_puja','vidyarambha','travel','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','samavartana']]
add8.add('B18_kathaka',g.M,X,nf=NF)
