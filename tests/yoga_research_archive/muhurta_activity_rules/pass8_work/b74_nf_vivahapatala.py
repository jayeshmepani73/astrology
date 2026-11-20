"""B74: Vivahapatala (Varahamihira), a marriage-only text: full-text sweep for its 58 open activities; all nothing-found."""
import add8,nfb
W='Vivahapatala (Varahamihira)';LC='sources/pass5/sa_varAhamihira-vivAhapaTala.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='electional_treatise (marriage)',edition='GRETIL e-text (M. Sugita) of D. Lamsal ed., Vivahapatalam (VS 2035), with Utpala readings [U.]',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
NOTES={'griha_pravesh_new':'VP_86 names "gamane praveśe" only in a polemic against ill-trained astrologers who find faults at marriage, journeys and entries; no rule.',
 'griha_pravesh_old':'VP_86 polemic only (see griha_pravesh_new).','travel':'VP_86 polemic only; "pravāsāḥ" in a verse on planetary results for the bride is a predicted result, not a time.',
 'diksha':'"dīkṣā" is a predicted result of planets (horoscopic), not a time for initiation.','idol_pratishtha':'"pratiṣṭhām" is the establishment of the family line (vaṃśa), not an idol.',
 'sagai_vagdana':'VP_8 gives a good tithi/day/star for giving the girl (kanyādāna, part of the marriage, already under vivah); no betrothal rule.',
 'jewellery_wearing':'ornaments appear in the description of the women who take the bride to the river (VP_10) and in a list of pleasures; no time.'}
DEF='hits are word noise (e.g. "vṛddhi", "phala", "yāna" inside other words) or marriage-result verses; none gives a time for this activity. The text treats marriage only.'
NF=nfb.build(W,META['edition'],LC,nfb.open_acts(W),NOTES,DEF,'Vivahapatala')
add8.add('B74_nf_vivahapatala',META,nf=NF)
