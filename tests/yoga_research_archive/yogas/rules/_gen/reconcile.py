"""Apply reconcile/mismatches.md + q20 (e-text), q29, q12b, q18 verifications (2026-10-23 IST)."""
from recheck import find, opt, ev, pre
CHANGES=[]
def log(y,msg): CHANGES.append((y['name'],y['batch'],msg))
def note(y,s): y['gaps']=[g for g in y['gaps'] if not g.startswith('none beyond')]+[s]
PD='yoga_sources/phaladeepika/SANSKRITDOCS_phaladIpika.itx'
NB_PSEUDO='''FUNCTION EVALUATE_NEECHABHANGA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "NB.P0") END IF
    SET deb TO ALL p IN SEVEN_GRAHAS WITH DEBILITATED(p)
    IF COUNT(deb) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no debilitated graha", "NB.P1") END IF
    # q20: a raja yoga FORMATION (each verse ends "rAjA / chakravartI bhavet") → identical in WITH and WITHOUT
    SET out TO EMPTY
    FOR EACH p IN deb
        SET dl TO LORD(SIGN(lon_p))                       # lord of the debilitation sign
        SET xl TO LORD(EXALTATION_SIGN(p))                # lord of p's exaltation sign
        SET fired TO EMPTY
        IF IN_KENDRA_REF(dl, "lagna_or_moon") OR IN_KENDRA_REF(xl, "lagna_or_moon") THEN APPEND "R1" TO fired END IF      # PD 7.26, 7.29 "chandralagnAd ... kendravartI"
        IF IN_KENDRA_REF(dl, config.pd727_reference) AND IN_KENDRA_REF(xl, config.pd727_reference) THEN APPEND "R2" TO fired END IF   # PD 7.27 both lords "kendre" (chakravarti grade)
        IF config.include_pd_7_30 AND (IN_KENDRA_REF(dl, "lagna") OR IN_KENDRA_REF(xl, "lagna")) THEN APPEND "R1_PD730" TO fired END IF  # PD 7.30 "dvAv eka eva vA"
        IF config.include_jp_7_14 AND (H(LORD(D9SIGN(p))) IN [1,5,9,4,7,10] OR SIGN(lagna) IN movable) THEN APPEND "JP714" TO fired END IF  # JP 7.14 (e-text 7.24): navamsa lord in kona/kendra, or movable lagna
        IF config.nb_include_r4 AND dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF              # PD 7.28 extension (red-team C-2)
        IF config.nb_include_exalted_here_variant AND IN_KENDRA_REF(PLANET_EXALTED_IN(SIGN(lon_p)), "lagna_or_moon") THEN APPEND "OPT_A" TO fired END IF
        IF config.nb_include_self_in_kendra AND IN_KENDRA_REF(p, "lagna_or_moon") THEN APPEND "OPT_B" TO fired END IF
        SET strength_plus TO "R4" IN fired AND H(p) NOT IN DUSTHANA                                                 # PD 7.28 second half
        APPEND (p, fired, strength_plus) TO out
    END FOR
    IF EXISTS entry IN out WITH COUNT(entry.fired) > 0 THEN RETURN RESULT("FORMED", TRUE, out, "NB.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, out, "NB.P4")
END FUNCTION
# IN_KENDRA_REF(x, "lagna") = H(x) IN KENDRA; "moon" = HOUSE_FROM(SIGN(lon_moon), SIGN(lon_x)) IN KENDRA; "lagna_or_moon" = either;
# "mutual" = HOUSE_FROM(SIGN(lon_dl), SIGN(lon_xl)) IN KENDRA (Sastri's English only).
# Output flag debility_cancelled(p) = COUNT(fired) > 0, consumed by other yogas only in WITH mode (q20, nb_lifts_debility_gates).'''
def apply(A,B,C,D,E,F,G):
    # 12-13 Neechabhanga
    y=find(C,'neechabhanga'); y['status']='DEFINED (T0)'
    y['pseudo']=NB_PSEUDO
    y['options']=[o for o in y['options'] if o[0]!='nb_kendra_reference']
    opt(y,'pd727_reference','"lagna" (T1: PD 7.27 gives no reference point)','"lagna_or_moon" (by analogy with 7.26/7.29), "mutual" (Sastri English, T2)','PD 7.27 e-text l.709-710 has no parasparam/anyonyam (q20 verification)')
    opt(y,'include_pd_7_30','FALSE','TRUE (lords of debilitation and exaltation signs, both or one, in kendra; reference unstated → lagna)','PD 7.30 e-text l.717-718 — T0 verse, T1 reference')
    opt(y,'include_jp_7_14','FALSE','TRUE (navamsa lord of the debilitated planet in kona/kendra, or movable lagna; with the bhava lord clause)','JP 7.14 Sastri = e-text jAtakapArijAtaH.itx l.1579-1580 (7.24) — T0')
    y['evidence']=[('Applies to grahas Sun..Saturn with dignity Debilitated; nodes excluded','T0 (absence)','audit_C §2'),
      ('R1 debilitation-sign lord OR exaltation-sign lord in kendra from Moon or Lagna','T0','PD 7.26 (e-text l.707-708), 7.29 (l.713-716); JP 7.13 = e-text 7.23 (l.1577-1578, same verse as PD 7.26)'),
      ('R2 both lords in kendra (chakravarti); reference unstated → Lagna','T0 verse / T1 reference','PD 7.27 e-text l.709-710 "tadrAshyadhipas taduchchapaH kendre" — no "mutually" (q20)'),
      ('"Mutual kendra" reading','T2','Sastri English translation only (option)'),
      ('PD 7.30 both-or-one variant','T0','PD 7.30 e-text l.717-718 (option)'),
      ('JP 7.14 navamsa-lord variant','T0','JP e-text l.1579-1580 (option)'),
      ('R4 p aspected by its sign lord (option)','T2','PD 7.28 — extension (red-team C-2)'),('strength+: p not in 6/8/12','T0','PD 7.28 second half "susthAna"'),
      ('OPT a/b','T2','translator note on PD 7.26'),('Formation, both modes','T1','q20'),('BPHS / Saravali','no source','q20 OCR search')]
    y['paths']=[('NB.P0','missing','both','INPUT_MISSING'),('NB.P1','no debilitated graha','both','NOT_FORMED'),('NB.P3','≥1 rule fires for some graha','both','FORMED (per-graha rule list; R2 = chakravarti grade)'),('NB.P4','none fires','both','NOT_FORMED')]
    y['tests']=[('T1','R1 + R2','Lagna Ar; Sun 190 Li (debilitated); dl Venus 280 Cp (H10); xl Mars 100 Cn (H4)','R1 (Venus kendra); R2 both in kendra from Lagna','FORMED P3 [Sun: R1,R2]','same'),
      ('T2','R1 via Moon only','Lagna Ar; Sun 190 Li; Venus 70 Ge (H3); Mars 40 Ta (H2); Moon 160 Vi','Venus is 10th from Moon → R1; R2 (lagna) fails','FORMED P3 [R1]','same'),
      ('T3','pd727_reference = mutual','Lagna Ar; Sun 190 Li; Venus 70 Ge (H3), Mars 340 Pi (H12); Moon 10 Ar','Ge→Pi = 10 (mutual kendra) but neither in kendra from Lagna/Moon → default R1 no, R2 no; mutual → R2','NOT_FORMED P4 (default) / FORMED P3 (mutual)','same'),
      ('T4','0° boundary','Saturn 0.0 Ar (debilitated); Mars 95 Cn (H4); Venus 200 Li (H7)','SIGN(0.0)=0; R1, R2','FORMED P3','same'),
      ('T5','node','Rahu in "debilitation" sign','nodes excluded','NOT_FORMED P1','same'),
      ('T6','cusp','Sun 179.9999 Vi vs 180.0 Li','only 180.0 debilitated','P1 vs rules','same'),
      ('T-MISS','missing','lagna_lon missing','P0','INPUT_MISSING','INPUT_MISSING')]
    y['gaps']=['JP 7.14 option: the second half ("tadbhAvape charagR^ihAMshasamanvite") is modelled loosely; refine if enabled.','Retrograde-debilitated = strong — no source (nb_retro_counts option).','Engine: no retrograde option; pd727_reference default "lagna" matches code (mismatches #12).']
    y['note']='DEFINED from PD 7.26-30. A formation, evaluated identically WITH and WITHOUT (q20). Debility-lifting for OTHER yogas is a WITH-mode flag.'
    log(y,'status NO SOURCE → DEFINED (T0) from PD 7.26-30; R2 (PD 7.27) both lords in kendra from Lagna by default (no "mutual" in e-text), mutual/lagna_or_moon options; PD 7.30 and JP 7.14 options added (mismatches #12-13, q20)')
    # 15 Vibhuka
    y=find(E,'Vibhuka Pravrajya Yoga'); y['status']='DEFINED (T1)'
    y['pseudo']='''FUNCTION EVALUATE_VIBHUKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIBHUKA.MISSING") END IF
    occupied = set of H(p) for p IN 7 grahas                         # nodes excluded as for all Nabhasa (batch B)
    IF occupied = [7,10] THEN RETURN RESULT("FORMED", TRUE, "Gada form 7-10 (Yavana name Vibhuka)", "VIBHUKA.F") END IF     # BJ 12.6 notes
    IF config.akriti_reading = "subset" AND occupied IS SUBSET OF [7,10] THEN RETURN RESULT("FORMED", TRUE, "subset (alt)", "VIBHUKA.S") END IF
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "VIBHUKA.N")
END FUNCTION
# Not a Pravrajya yoga. The Pravrajya orders use the BJ 15.1 names (Saturn = Nirgrantha, Venus = Caraka); see the other Pravrajya files.'''
    y['evidence']=[('Gada (all grahas in two successive kendras) — variant 7th and 10th','T0','BPHS 35.9; BJ 12.6'),
      ('Yavanas name the 7-10 variant "Vibhuka"','T1','BJ 12.6 notes, Sastri 2nd ed. l.16590-16597; Chidambaram Iyer l.8417-8423; JP Sastri l.26999; Raman 300 l.9295-9306 (q29)'),
      ('Every listed house occupied (equality reading)','T1','audit_B decision 2'),
      ('"Vibhuka Pravrajya" with a planet (Saturn/Venus)','no source','label conflation in engine DB; no text links Vibhuka to Pravrajya (q29)')]
    y['options']=[('akriti_reading','"equality"','"subset"','audit_B decision 2 — T1')]
    y['paths']=[('VIBHUKA.MISSING','missing','both','INPUT_MISSING'),('VIBHUKA.F','grahas exactly in 7 and 10','both','FORMED'),('VIBHUKA.S','subset option','both','FORMED (alt)'),('VIBHUKA.N','else','both','NOT_FORMED')]
    y['tests']=[('T1','formed','Lagna Ar; Su, Me, Ve, Sa in Li (H7); Mo, Ma, Ju in Cp (H10)','occupied = [7,10]','FORMED','FORMED'),('T2','one outside','same but Mercury in Sc (H8)','N','NOT_FORMED','NOT_FORMED'),('T3','only H10','all in Cp','equality N; subset S','NOT_FORMED','NOT_FORMED'),('T-MISS','missing','lagna_lon missing','MISSING','INPUT_MISSING','INPUT_MISSING')]
    y['inputs']=[('lagna_lon','houses','INPUT_MISSING'),('lon of the 7 grahas','occupancy','INPUT_MISSING')]; y['prims']=['P1','P8']
    y['gaps']=['Bhattotpala Vivriti Sanskrit for the Yavana names not in the library (q29).','Engine routes Vibhuka to _pravrajya(ctx, "Venus"); rule retires vibhuka_planet (mismatches #15).']
    y['note']='Vibhuka is a Gada form (BJ 12.6 notes), not a Pravrajya. DB name kept for lookup.'
    log(y,'Vibhuka re-defined as Gada sub-variant (7th+10th) per BJ 12.6 notes; vibhuka_planet Saturn/Venus option retired (q29, mismatches #15)')
    g=find(B,'gada'); g['gaps']=[x for x in g['gaps'] if not x.startswith('Yavana four-way')]+['Yavana split: 7-10 variant modelled as "Vibhuka Pravrajya Yoga" file (q29); others not separate DB names.']
    ev(g,('Yavana names Gada/Sankha/Vibhuka/Dhvaja','T1','BJ 12.6 notes (Sastri l.16590-16597)')); log(g,'Yavana name evidence upgraded to BJ 12.6 notes (q29)')
    # 19 Vimsati-dina
    y=find(E,'Vimsati-Dina Mrityu Yoga'); y['status']='DEFINED (T0)'
    y['pseudo']='''FUNCTION EVALUATE_VIMSATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIMSATI.MISSING") END IF     # 0.0 is PRESENT
    mh = [6,8] IF config.vimsati_moon_houses = "sanskrit" ELSE [6,9]
    IF H(Rahu)=1 AND H(Moon) IN mh THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F1") END IF     # Garga Hora 1.6 "aShTaShaShThe"
    IF H(Rahu)=4 AND H(Moon) IN [1,4,7,10] THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F2") END IF   # Garga Hora 1.7
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIMSATI.N")
END FUNCTION'''
    y['evidence']=[('Rahu in lagna, Moon in 8th or 6th → death within 20 nights','T0','Garga Hora 1.6, Pathak ed. l.316-328 ("janmamUrtau yadA rAhur aShTaShaShThe cha chandramAH")'),
      ('Rahu in 4th, Moon in a kendra → same','T0','Garga Hora 1.7, Pathak l.331-339'),
      ('English edition: Moon in 6th/9th (vv.8-9)','T2','Sage Gargacharya Garga Hora l.393-400 — conflicts with Sanskrit; option'),
      ('Arishta cancellations','no source','none stated in GH 1.6-7; WITH = WITHOUT')]
    y['options']=[('vimsati_moon_houses','"sanskrit" [6,8]','"english" [6,9] (engine DB)','q29 — T0 vs T2')]
    y['paths']=[('VIMSATI.MISSING','missing (0.0° is present)','both','INPUT_MISSING'),('VIMSATI.F1','Rahu H1, Moon in mh','both','FORMED'),('VIMSATI.F2','Rahu H4, Moon kendra','both','FORMED'),('VIMSATI.N','else','both','NOT_FORMED')]
    y['tests']=[('T1','F1','Lagna Ar; Ra 10; Mo 215 (Sc=H8)','Sanskrit 8th','FORMED','FORMED'),('T2','9th','Ra 10; Mo 250 (Sg=H9)','default N; english F1','NOT_FORMED','NOT_FORMED'),('T3','0° Rahu','Lagna Ar 0.0; Ra 0.0; Mo 160 (H6)','0.0 present → F1','FORMED','FORMED'),('T4','F2','Ra 100 (Cn=H4); Mo 280 (Cp=H10)','F2','FORMED','FORMED'),('T-MISS','missing','lon_rahu missing','MISSING','INPUT_MISSING','INPUT_MISSING')]
    y['gaps']=['Engine treats 0.0° as missing ("if not rahu or not moon") — code bug (mismatches #19).','Engine DB uses 6/9 (English edition); Sanskrit is 6/8.']
    log(y,'NO SOURCE → DEFINED (T0) from Garga Hora 1.6-7 (Pathak Sanskrit); Moon houses default 6/8, English 6/9 option; 0° test added (q29, mismatches #19)')
    # 10 Tajika orbs → T1 interpretation
    for y in F:
        for i,o in enumerate(y['options']):
            if o[0]=='tajika_orb_mode':
                y['options'][i]=('tajika_orb_mode','"swifter_own", inclusive — the faster planet\'s own orb','"either_own" (max of the two orbs), "moiety" (modern, T3), "tilaka12"','T1 interpretation: TN comm. 2.5-6 + HR 3.3/3.4 formulas (q12b); TYS 6.20-22 example leans to either_own')
                ev(y,('Ithasala orb = faster planet\'s own orb','T1 (interpretation)','TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule'))
                y['status']=y['status'].replace('DEFINED (T0)','DEFINED (T0; orb T1)'); log(y,'orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10)')
    # 1-3 Amala
    y=find(A,'amala')
    ev(y,('Waning (kshina) Moon is a malefic','T0','BPHS 3.11 — supports paksha test for the Moon (mismatches #1)'))
    opt(y,'amala_include_nodes','FALSE (SEVEN_GRAHAS)','TRUE (nodes in the 10th break exclusivity; engine PLANETS_LIST)','undetermined, no verse — T3')
    note(y,'Engine: Moon benefic only if waxing; nodes counted; Mercury unconditionally benefic (BPHS 3.11 supports the rule); no reference/combiner options (mismatches #1-3).'); log(y,'BPHS 3.11 Moon evidence + amala_include_nodes option; engine divergences noted (#1-3)')
    # 5 Kalanidhi
    y=find(A,'kalanidhi yoga'); ev(y,('Sign branch also in','T0','JP 7.158')); note(y,'Engine names: kalanidhi_sign_branch + kalanidhi_link "yuti_or_drishti" (same behaviour); engine options "strict", "ckn" have no cited verse — not added (mismatches #5).'); log(y,'JP 7.158 added; engine option-name divergence noted (#5)')
    # 6-7 Kemadruma
    y=find(A,'kemadruma yoga')
    ev(y,('PD 6.5 cancellations attributed to "some"','T1','PD 6.5 — default ON in WITH mode kept (WITH/WITHOUT both reported)'))
    for k,alt,b in (('kema_aspect_on_moon_cancels','TRUE','Saravali 13.2 (engine citation; not re-verified, T4)'),('kema_aspected_by_all_cancels','TRUE','Manasagari 4.13.1 (engine citation; not re-verified, T4)'),('kema_all_four_kendras_cancels','TRUE','JB 13.14 (engine citation; not re-verified, T4)'),('kema_jb_13_15','TRUE','JB 13.15 (engine citation; not re-verified, T4)'),('kema_mode','"jaimini"','JU 1.2.119 (engine citation; not re-verified, T4)')):
        opt(y,k,'FALSE' if k!='kema_mode' else '"parashari"',alt,b)
    note(y,'Engine: all bhanga options default FALSE and single evaluation (no WITH/WITHOUT) — mismatches #6.'); log(y,'engine-only bhanga options added as labelled T4 options (citations unverified); PD 6.5 tier note (#6-7)')
    # 16 Harihara
    y=find(D,'Harihara Brahma Yoga'); ev(y,('Three separate yogas','T2','BPHS 36.35-36 (Santhanam, engine citation)')); note(y,'Engine: "any" only, no "all" option; raman and jataka_parijata share one branch (mismatches #16).'); log(y,'BPHS 36.35-36 citation added; engine notes (#16)')
    # 17 Shashta
    y=find(E,'Shashta-Varsha Mrityu Yoga') if any(x['name']=='Shashta-Varsha Mrityu Yoga' for x in E) else next(x for x in E if 'Shashta' in x['name'])
    note(y,'Engine default still saravali_10_8 ("db_garga" branch name; alias saravali_10_7) — mismatches #17.'); log(y,'engine default divergence noted (#17)')
    # 18 Mangal
    y=find(F,'Mangal Dosha'); ev(y,('Houses 1,4,7,8,12 (Scheme A) default','T0','anonymous verse quoted in Piyushadhara on Muhurta Chintamani 6.7; Raman p98-100'))
    note(y,'Engine union {1,2,4,7,8,12} from Lagna OR Moon and always-on exception list have no source (mismatches #18).'.replace('{','[').replace('}',']')); log(y,'Scheme A 1,4,7,8,12 default confirmed; engine union noted (#18)')
    # 20-22
    for nm,s in (('Deva Mani Yoga','Engine still dispatches it; .get(l11,0) bug (mismatches #20).'),('Jayamangala Yoga','Engine still dispatches it (mismatches #20).'),('Maheshwara Yoga','Engine returns False always; no allow_unsourced option (mismatches #21).'),('Pitra Dosha','doshas/engine.py always evaluates it (mismatches #22).')):
        for Bt in (D,E,F,G):
            for x in Bt:
                if x['name']==nm: note(x,s); log(x,s)
    # 23 Srinatha hygiene
    y=find(D,'Srinatha Yoga'); note(y,'Engine has two def _check_srinatha; Python keeps the last (mismatches #23).'); log(y,'engine duplicate-def noted (#23)')
