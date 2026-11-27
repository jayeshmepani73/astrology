"""B114: extended list — Caturvarga-cintāmaṇi (Hemādri), Pariśeṣa-khaṇḍa, Kāla-nirṇaya, Bibliotheca Indica (Asiatic Society) ed. Yajñeśvara Smṛtiratna & Kāmākhyānātha Tarkaratna, vol.3 pt.2; archive.org OCR, fetched pass 8 to sources/pass8/cvc/.
The earlier local copy (eGangotri 1985 'Missing Pages' scan) has no Devanagari OCR, so it was replaced for this sweep."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/cvc/cvc_kala_djvu.txt';G='Chaturvarga Chintamani (Hemadri), Kalanirnaya portion';AB='CVC Kālanirṇaya (Bibl. Indica, archive.org OCR)'
D='direct_activity';C='contextual_activity'
S='mala-māsa kāryākārya-nirṇaya'
def r(a,f,q,interp,pol='prohibit',tag=D,**kw):return ocrrec.mk(LC,AB,a,f,q,tag,'Kālanirṇaya, '+S,'CVC: '+interp,pol,**kw)
Q1='च्रन्धाधेयं प्रतिष्ठाञ्च यश्च-टान-अतानि च';Q1b='वेदत-टृषोतखगे-चुखाकर ए-मेखलाः';Q1c='माङ्गखममिषेकञ्च मखमासे विवष्णंयेत्‌'
L1='citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa'
Q2='बाले वा यदिवा द्धे शक्रे वाखसुपागते।';Q2c='मशमास दवेतानि वन्नेयेहेवद शंन'
L2='the same acts are avoided, as in mala-māsa, when Venus is young, old or set'
Q3='राजामिषेकं कराग्यघ्च ग छुख्ाद्धालदिते';Q3c='चुडां मौक्ञोवन्धनद्च अन्धाधेधं माणवं'
L3='citing the Kāṭhaka-gṛhya: cūḍā, mauñjī-bandhana, agnyādheya and the royal consecration are not done in mala-māsa'
R=[r('yajna_havan','adhika_masa',Q1,L1+'.'),
 r('idol_pratishtha','adhika_masa',Q1,L1+'.'),
 r('mundan_chudakarana','adhika_masa',Q1b,L1+'.',context_quote=Q1c),
 r('upanayana','adhika_masa',Q1b,L1+' (mekhalā = upanayana).',context_quote=Q1c),
 r('vedarambha','adhika_masa',Q1b,L1+' (vedavrata).',tag=C,context_quote=Q1c),
 r('royal_coronation','adhika_masa',Q1c,L1+' (abhiṣeka).'),
 r('vivah','adhika_masa',Q1c,L1+' (māṅgalya: auspicious rites).',tag=C),
 r('yajna_havan','guru_shukra_asta',Q2,L2+'.',context_quote=Q2c),
 r('idol_pratishtha','guru_shukra_asta',Q2,L2+'.',context_quote=Q2c),
 r('mundan_chudakarana','guru_shukra_asta',Q2,L2+'.',context_quote=Q2c),
 r('upanayana','guru_shukra_asta',Q2,L2+'.',context_quote=Q2c),
 r('royal_coronation','guru_shukra_asta',Q2,L2+'.',context_quote=Q2c),
 r('royal_coronation','adhika_masa',Q3,L3+'.',context_quote=Q3c),
 r('well_digging','adhika_masa','वापौ-कूप-तडामादिप्रतिष्टां थश्चकमं च','the dedication (pratiṣṭhā) of step-wells, wells, tanks etc., yajña, great gifts and vratas are not done in mala-māsa (dedication, not digging).',tag=C,context_quote='न ङ्ु्याकाखमासे तु महादान-त्रतानि च'),
 r('vivah','adhika_masa','म याजं न विवादश्च म च वास्युनिवेश्रनम्‌','in the month without saṃkrānti: no sacrifice (OCR "याजं"), no marriage, no vāstu-niveśana, no installation of gods, temples, villages or houses.'),
 r('griha_pravesh_new','adhika_masa','म याजं न विवादश्च म च वास्युनिवेश्रनम्‌','in the month without saṃkrānti: no vāstu-niveśana (settling a new dwelling).',tag=C)]
NOTE={'*':'No time stated for this activity in the Kālanirṇaya; it treats tithi, māsa and vrata timing, and its kāryākārya list for mala-māsa (OCR lines about 2989–3949) was read (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B114_ext_caturvarga','Caturvarga-cintāmaṇi, Pariśeṣa-khaṇḍa, Kāla-nirṇaya, Bibliotheca Indica ed. (Yajñeśvara Smṛtiratna, Kāmākhyānātha Tarkaratna), vol.3 pt.2; archive.org OCR (full volume, 32,298 lines)',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'mala-māsa kāryākārya section read in full in OCR; the rest of the volume keyword-scanned only (W)' for a in xg.nfb.open_acts(G,'x')},extra=' OCR garbled in places (W).')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B114_ext_caturvarga',dict(source_work=G,source_class='nibandha',text_type='dharma_nibandha',edition='Caturvarga-cintāmaṇi, Kāla-nirṇaya, Bibliotheca Indica vol.3 pt.2; archive.org OCR (quotes VQ against the OCR, W)',url='https://archive.org/details/chaturvargachintamanihemadriyajneshvarasmrtiratnakamakhyanathatarkaratnavol3part2kalaasiatic_20_44_O',witness='archive.org OCR',source_set='extended_list',core_29_text=None),R,nf=nf)
