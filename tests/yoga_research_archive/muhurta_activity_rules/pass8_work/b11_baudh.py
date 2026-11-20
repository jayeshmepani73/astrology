import add8,lib8
from gsb import *
from gs_sweep_kw import KW
g=GB();q=g.q
def r(a,f,c,*x,**k):
    k.setdefault('cv',c);return g.r(a,f,c,*x,**k)
M=dict(g.M);M['source_work']='Baudhayana Grhyasutra'
M['edition']=(M.get('edition') or '')+'; pass8 section labels GS/GPS/GSS assigned from the TITUS colophons'
X=[r('pumsavana','nakshatra','GS 1.9.1',D,'"puṃsavanam" named','BGS 1.9.1: pumsavana when the pregnancy is known, under Tishya (Pushya).','require'),
r('pumsavana','event_relative_day','GS 1.9.1',D,'"puṃsavanam" named','BGS 1.9.1: when the pregnancy has become known ("vijñāte garbʰe").','require'),
r('simantonnayana','tithi','GS 1.11.2',C,'Viṣṇubali, the eighth-month pregnancy rite following the sīmantonnayana chapter (1.10)','BGS 1.11.2: the Viṣṇu bali in the eighth month, in the bright fortnight, on the seventh or twelfth, or on Rohini or Shravana (śroṇā).','require',pass8_note='Viṣṇubali is a separate pregnancy rite; tagged contextual for simantonnayana'),
r('simantonnayana','nakshatra','GS 1.11.2',C,'Viṣṇubali (eighth month)','BGS 1.11.2: on Rohini or Shravana.','permit'),
r('vivah','event_relative_day','GS 1.7.9',D,'post-marriage vow','BGS 1.7.9–12: if he wishes a learned son, after the Arundhatī-viewing three nights without salt, sleeping on the ground, continent; for an anūcāna son twelve nights.','require',context_quote=q('GS 1.7.12')),
r('garbhadhana','event_relative_day','GS 1.7.37',C,'consummation rite','BGS 1.7.37: on the fourth (day), when she has bathed, at night.','require',part='caturtʰyāṃ snātāyāṃ niśāyām'),
r('garbhadhana','event_relative_day','GS 1.7.45',C,'"r̥tugamanam" named in 1.7.46','BGS 1.7.45–46: from the fourth to the sixteenth (night) he approaches on each later even night; the teachers say season-approach is best for offspring.','prefer',context_quote=q('GS 1.7.46')),
r('jatakarma','event_relative_day','GS 2.1.2',D,'2.1.1 "atʰa prahutaḥ" (birth rite)','BGS 2.1.2: he addresses the newborn boy.','require'),
r('namkarana','event_relative_day','GS 2.1.23',D,'"nāmakaraṇam" named','BGS 2.1.22–23: rising on the tenth; naming on the tenth or twelfth.','require',context_quote=q('GS 2.1.22')),
r('nishkramana','age','GS 2.2.1',D,'"upaniṣkramaṇam" named','BGS 2.2.1: going out in the fourth month.','require'),
r('annaprashana','age','GS 2.3.1',D,'"annaprāśanam" named','BGS 2.3.1: first feeding in the sixth month.','require'),
r('mundan_chudakarana','age','GS 2.4.1',D,'"cūḍākarma" named','BGS 2.4.1: chudakarma in the (first) year, or in three years.','require'),
r('upanayana','age','GS 2.5.2',D,'"upanayīta" named','BGS 2.5.2: Brahmin in the eighth year from conception, Rajanya eleventh, Vaishya twelfth.','require'),
r('upanayana','age','GS 2.5.3',D,'upanayana limit','BGS 2.5.3–4: (the time) does not lapse up to the sixteenth for a Brahmin; likewise 22 and 24 for the others.','avoid',context_quote=q('GS 2.5.4')),
r('upanayana','age','GS 2.5.5',D,'kāmya ages','BGS 2.5.5: optional ages from the seventh (brahmavarcas) to the sixteenth (all wishes), each with its aim.','permit'),
r('upanayana','ritu','GS 2.5.6',D,'"upanayīta" named','BGS 2.5.6: Brahmin in spring, Rajanya in summer, Vaishya in autumn, rathakāra in the rains; or all in spring.','require'),
r('samavartana','event_relative_day','GS 2.6.1',D,'"samāvartanam" named','BGS 2.6.1: samāvartana is the bath after studying the Veda (mantra and brāhmaṇa, 2.6.2–3).','require'),
r('karnavedha','age','GPS 1.12.1',D,'"karṇavedʰaḥ" named','BGPS 1.12.1: ear-piercing in the seventh or eighth month.','require',quoted_authority='Baudhayana Grhyaparibhasasutra (TITUS Baudhayana grhya corpus, section by colophon)')]
M2=dict(g.M);M2['source_work']='Baudhayana Grhyasesasutra';M2['edition']=M['edition']
Y=[r('vidyarambha','tithi','GSS 3.6.1',D,'3.6.6 "vidyārambʰaṃ kurute" inside the Sarasvatīkalpa','BGŚS 3.6.1, 3.6.6: the Sarasvatī rite, ending in the beginning of learning, in the bright fortnight on the thirteenth, or under the two Uttara-Phalgunis, or on an auspicious nakshatra.','require',part='śuklapakṣe trayodaśyāṃ vottarayoḥ pʰalgunyorvā puṇye nakṣatre',context_quote='kumāramupaveśya vidyārambʰaṃ kurute'),
r('vidyarambha','paksha','GSS 3.6.1',D,'as above','BGŚS 3.6.1: bright fortnight.','require',part='śuklapakṣe trayodaśyāṃ'),
r('vidyarambha','nakshatra','GSS 3.6.1',D,'as above','BGŚS 3.6.1: or Uttara-Phalguni, or an auspicious ("puṇya", undefined) nakshatra.','permit',part="vottarayoḥ pʰalgunyorvā puṇye nakṣatre")]
for x in X+Y:
    if x.get('context_quote'):assert lib8.found(x['context_quote'],g.lc),x['context_quote']
COR=[dict(record_id='VIVAH-104',field='pass8_definition_evidence',old_value=None,
  new_value='Same-work season–month names (BGS 2.10.3, 2.10.7): grīṣma begins with "śukraśca śuciśca", śiśira with "tapaśca tapasyaśca"; so "śuci" = second month of grīṣma, "tapas, tapasya" = the two śiśira months. The text does not equate these with Caitra-type lunar names (2.10.8 only calls the adhimāsa offerings "caitrika").',
  evidence_quote='atʰa śiśirādau tapaśca tapasyaśca iti hutvā',evidence_local_copy=g.lc,evidence_source='Baudhayana Grhyasutra 2.10.7 (TITUS), with 2.10.3 "atʰa grīṣmādau śukraśca śuciśca"',gap_category='partial',definition_scope='same_work',status_after='partially_resolved: season known, lunar-month mapping still needs a source')]
NF=[g.nf(a,KW[a]) for a in ['chhathi_shashthi_puja','griha_pravesh_old','travel']]
add8.add('B11a_baudhayana_gs',M,X,cors=COR)
add8.add('B11b_baudhayana_gss',M2,Y,nf=NF)
