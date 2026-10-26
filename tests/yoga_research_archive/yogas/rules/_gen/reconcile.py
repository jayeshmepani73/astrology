"""Apply reconcile/mismatches.md + q20 (e-text), q29, q12b, q18 verifications (2026-10-23 IST)."""

from recheck import ev, find, opt, pre

CHANGES = []


def log(y, msg):
    CHANGES.append((y["name"], y["batch"], msg))


def note(y, s):
    y["gaps"] = [g for g in y["gaps"] if not g.startswith("none beyond")] + [s]


PD = "yoga_sources/phaladeepika/SANSKRITDOCS_phaladIpika.itx"
NB_PSEUDO = """FUNCTION EVALUATE_NEECHABHANGA(chart, config, mode)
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
# Output flag debility_cancelled(p) = COUNT(fired) > 0, consumed by other yogas only in WITH mode (q20, nb_lifts_debility_gates)."""


def apply(batch_a, batch_b, batch_c, batch_d, batch_e, batch_f, batch_g):
    # 12-13 Neechabhanga
    y = find(batch_c, "neechabhanga")
    y["status"] = "DEFINED (T0)"
    y["pseudo"] = NB_PSEUDO
    y["options"] = [o for o in y["options"] if o[0] != "nb_kendra_reference"]
    opt(
        y,
        "pd727_reference",
        '"lagna" (T1: PD 7.27 gives no reference point)',
        '"lagna_or_moon" (by analogy with 7.26/7.29), "mutual" (Sastri English, T2)',
        "PD 7.27 e-text l.709-710 has no parasparam/anyonyam (q20 verification)",
    )
    opt(
        y,
        "include_pd_7_30",
        "FALSE",
        "TRUE (lords of debilitation and exaltation signs, both or one, in kendra; reference unstated → lagna)",
        "PD 7.30 e-text l.717-718 — T0 verse, T1 reference",
    )
    opt(
        y,
        "include_jp_7_14",
        "FALSE",
        "TRUE (navamsa lord of the debilitated planet in kona/kendra, or movable lagna; with the bhava lord clause)",
        "JP 7.14 Sastri = e-text jAtakapArijAtaH.itx l.1579-1580 (7.24) — T0",
    )
    y["evidence"] = [
        (
            "Applies to grahas Sun..Saturn with dignity Debilitated; nodes excluded",
            "T0 (absence)",
            "audit_C §2",
        ),
        (
            "R1 debilitation-sign lord OR exaltation-sign lord in kendra from Moon or Lagna",
            "T0",
            "PD 7.26 (e-text l.707-708), 7.29 (l.713-716); JP 7.13 = e-text 7.23 (l.1577-1578, same verse as PD 7.26)",
        ),
        (
            "R2 both lords in kendra (chakravarti); reference unstated → Lagna",
            "T0 verse / T1 reference",
            'PD 7.27 e-text l.709-710 "tadrAshyadhipas taduchchapaH kendre" — no "mutually" (q20)',
        ),
        ('"Mutual kendra" reading', "T2", "Sastri English translation only (option)"),
        ("PD 7.30 both-or-one variant", "T0", "PD 7.30 e-text l.717-718 (option)"),
        ("JP 7.14 navamsa-lord variant", "T0", "JP e-text l.1579-1580 (option)"),
        (
            "R4 p aspected by its sign lord (option)",
            "T2",
            "PD 7.28 — extension (red-team C-2)",
        ),
        ("strength+: p not in 6/8/12", "T0", 'PD 7.28 second half "susthAna"'),
        ("OPT a/b", "T2", "translator note on PD 7.26"),
        ("Formation, both modes", "T1", "q20"),
        ("BPHS / Saravali", "no source", "q20 OCR search"),
    ]
    y["paths"] = [
        ("NB.P0", "missing", "both", "INPUT_MISSING"),
        ("NB.P1", "no debilitated graha", "both", "NOT_FORMED"),
        (
            "NB.P3",
            "≥1 rule fires for some graha",
            "both",
            "FORMED (per-graha rule list; R2 = chakravarti grade)",
        ),
        ("NB.P4", "none fires", "both", "NOT_FORMED"),
    ]
    y["tests"] = [
        (
            "T1",
            "R1 + R2",
            "Lagna Ar; Sun 190 Li (debilitated); dl Venus 280 Cp (H10); xl Mars 100 Cn (H4)",
            "R1 (Venus kendra); R2 both in kendra from Lagna",
            "FORMED P3 [Sun: R1,R2]",
            "same",
        ),
        (
            "T2",
            "R1 via Moon only",
            "Lagna Ar; Sun 190 Li; Venus 70 Ge (H3); Mars 40 Ta (H2); Moon 160 Vi",
            "Venus is 10th from Moon → R1; R2 (lagna) fails",
            "FORMED P3 [R1]",
            "same",
        ),
        (
            "T3",
            "pd727_reference = mutual",
            "Lagna Ar; Sun 190 Li; Venus 70 Ge (H3), Mars 340 Pi (H12); Moon 10 Ar",
            "Ge→Pi = 10 (mutual kendra) but neither in kendra from Lagna/Moon → default R1 no, R2 no; mutual → R2",
            "NOT_FORMED P4 (default) / FORMED P3 (mutual)",
            "same",
        ),
        (
            "T4",
            "0° boundary",
            "Saturn 0.0 Ar (debilitated); Mars 95 Cn (H4); Venus 200 Li (H7)",
            "SIGN(0.0)=0; R1, R2",
            "FORMED P3",
            "same",
        ),
        (
            "T5",
            "node",
            'Rahu in "debilitation" sign',
            "nodes excluded",
            "NOT_FORMED P1",
            "same",
        ),
        (
            "T6",
            "cusp",
            "Sun 179.9999 Vi vs 180.0 Li",
            "only 180.0 debilitated",
            "P1 vs rules",
            "same",
        ),
        (
            "T-MISS",
            "missing",
            "lagna_lon missing",
            "P0",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ]
    y["gaps"] = [
        'JP 7.14 option: the second half ("tadbhAvape charagR^ihAMshasamanvite") is modelled loosely; refine if enabled.',
        "Retrograde-debilitated = strong — no source (nb_retro_counts option).",
        'Engine: no retrograde option; pd727_reference default "lagna" matches code (mismatches #12).',
    ]
    y["note"] = (
        "DEFINED from PD 7.26-30. A formation, evaluated identically WITH and WITHOUT (q20). Debility-lifting for OTHER yogas is a WITH-mode flag."
    )
    log(
        y,
        'status NO SOURCE → DEFINED (T0) from PD 7.26-30; R2 (PD 7.27) both lords in kendra from Lagna by default (no "mutual" in e-text), mutual/lagna_or_moon options; PD 7.30 and JP 7.14 options added (mismatches #12-13, q20)',
    )
    # 15 Vibhuka
    if not any(x["name"] == "Vibhuka Pravrajya Yoga" for x in batch_e):
        batch_e.append(
            dict(
                name="Vibhuka Pravrajya Yoga",
                batch="E",
                status="",
                method="see inventory.md",
                prims=[],
                note=None,
                inputs=[],
                options=[],
                evidence=[],
                pseudo="",
                paths=[],
                tests=[],
                gaps=[],
            )
        )
    y = find(batch_e, "Vibhuka Pravrajya Yoga")
    y["status"] = "DEFINED (T1)"
    y["pseudo"] = """FUNCTION EVALUATE_VIBHUKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIBHUKA.MISSING") END IF
    occupied = set of H(p) for p IN 7 grahas                         # nodes excluded as for all Nabhasa (batch B)
    IF occupied = [7,10] THEN RETURN RESULT("FORMED", TRUE, "Gada form 7-10 (Yavana name Vibhuka)", "VIBHUKA.F") END IF     # BJ 12.6 notes
    IF config.akriti_reading = "subset" AND occupied IS SUBSET OF [7,10] THEN RETURN RESULT("FORMED", TRUE, "subset (alt)", "VIBHUKA.S") END IF
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "VIBHUKA.N")
END FUNCTION
# Not a Pravrajya yoga. The Pravrajya orders use the BJ 15.1 names (Saturn = Nirgrantha, Venus = Caraka); see the other Pravrajya files."""
    y["evidence"] = [
        (
            "Gada (all grahas in two successive kendras) — variant 7th and 10th",
            "T0",
            "BPHS 35.9; BJ 12.6",
        ),
        (
            'Yavanas name the 7-10 variant "Vibhuka"',
            "T1",
            "BJ 12.6 notes, Sastri 2nd ed. l.16590-16597; Chidambaram Iyer l.8417-8423; JP Sastri l.26999; Raman 300 l.9295-9306 (q29)",
        ),
        ("Every listed house occupied (equality reading)", "T1", "audit_B decision 2"),
        (
            '"Vibhuka Pravrajya" with a planet (Saturn/Venus)',
            "no source",
            "label conflation in engine DB; no text links Vibhuka to Pravrajya (q29)",
        ),
    ]
    y["options"] = [
        ("akriti_reading", '"equality"', '"subset"', "audit_B decision 2 — T1")
    ]
    y["paths"] = [
        ("VIBHUKA.MISSING", "missing", "both", "INPUT_MISSING"),
        ("VIBHUKA.F", "grahas exactly in 7 and 10", "both", "FORMED"),
        ("VIBHUKA.S", "subset option", "both", "FORMED (alt)"),
        ("VIBHUKA.N", "else", "both", "NOT_FORMED"),
    ]
    y["tests"] = [
        (
            "T1",
            "formed",
            "Lagna Ar; Su, Me, Ve, Sa in Li (H7); Mo, Ma, Ju in Cp (H10)",
            "occupied = [7,10]",
            "FORMED",
            "FORMED",
        ),
        (
            "T2",
            "one outside",
            "same but Mercury in Sc (H8)",
            "N",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T3",
            "only H10",
            "all in Cp",
            "equality N; subset S",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T-MISS",
            "missing",
            "lagna_lon missing",
            "MISSING",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ]
    y["inputs"] = [
        ("lagna_lon", "houses", "INPUT_MISSING"),
        ("lon of the 7 grahas", "occupancy", "INPUT_MISSING"),
    ]
    y["prims"] = ["P1", "P8"]
    y["gaps"] = [
        "Bhattotpala Vivriti Sanskrit for the Yavana names not in the library (q29).",
        'Engine (q29): Pravrajya dispatch and _check_vibhuka_pravrajya removed from audit_E and the DB entry dropped; audit_B adds _check_vibhuka (Gada 7-10, dispatch "vibhuka"/"vibhuka yoga") and replaces the DB entry with Nabhasa "Vibhuka". vibhuka_planet retired.',
    ]
    y["note"] = (
        'Vibhuka is a Gada form (BJ 12.6 notes), not a Pravrajya. File name kept for lookup; engine name is now "Vibhuka" (Nabhasa, audit_B).'
    )
    log(
        y,
        "Vibhuka re-defined as Gada sub-variant (7th+10th) per BJ 12.6 notes; vibhuka_planet Saturn/Venus option retired (q29, mismatches #15)",
    )
    g = find(batch_b, "gada")
    g["gaps"] = [x for x in g["gaps"] if not x.startswith("Yavana four-way")] + [
        "Yavana split: 7-10 variant = Vibhuka, engine _check_vibhuka in audit_B, rule in vibhuka_pravrajya_yoga.md (q29); others not separate DB names."
    ]
    ev(
        g,
        (
            "Yavana names Gada/Sankha/Vibhuka/Dhvaja",
            "T1",
            "BJ 12.6 notes (Sastri l.16590-16597)",
        ),
    )
    log(g, "Yavana name evidence upgraded to BJ 12.6 notes (q29)")
    # 19 Vimsati-dina
    y = find(batch_e, "Vimsati-Dina Mrityu Yoga")
    y["status"] = "DEFINED (T0)"
    y["pseudo"] = """FUNCTION EVALUATE_VIMSATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIMSATI.MISSING") END IF     # 0.0 is PRESENT
    mh = [6,8] IF config.vimsati_moon_houses = "sanskrit" ELSE [6,9]
    IF H(Rahu)=1 AND H(Moon) IN mh THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F1") END IF     # Garga Hora 1.6 "aShTaShaShThe"
    IF H(Rahu)=4 AND H(Moon) IN [1,4,7,10] THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F2") END IF   # Garga Hora 1.7
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIMSATI.N")
END FUNCTION"""
    y["evidence"] = [
        (
            "Rahu in lagna, Moon in 8th or 6th → death within 20 nights",
            "T0",
            'Garga Hora 1.6, Pathak ed. l.316-328 ("janmamUrtau yadA rAhur aShTaShaShThe cha chandramAH")',
        ),
        (
            "Rahu in 4th, Moon in a kendra → same",
            "T0",
            "Garga Hora 1.7, Pathak l.331-339",
        ),
        (
            "English edition: Moon in 6th/9th (vv.8-9)",
            "T2",
            "Sage Gargacharya Garga Hora l.393-400 — conflicts with Sanskrit; option",
        ),
        (
            "Saravali 10.81: Sun in a trine from the Moon → lives 20 days",
            "T0 alt",
            "Saravali 10.81 — option; whether the Moon's own sign counts is interpretation",
        ),
        (
            "Manasagari: Rahu in 4th, Moon in 6th or 8th",
            "T2",
            "Manasagari Hindi tika l.10159 — option",
        ),
        (
            '"bhaya" = danger, reported as an arishta flag, not a death prediction',
            "T1",
            "Pathak reading of GH 1.6-7",
        ),
        (
            "Arishta cancellations",
            "no source",
            "none stated in GH 1.6-7; WITH = WITHOUT",
        ),
    ]
    y["options"] = [
        (
            "vimsati_moon_houses (engine VIMSATI_GARGA_MOON_HOUSES)",
            '"sanskrit" [6,8]',
            '"english" [6,9]',
            "q29 — T0 vs T2",
        ),
        (
            "vimsati_saravali_10_81 (engine VIMSATI_SARAVALI_10_81)",
            "FALSE",
            "TRUE: also flag Sun 5th/9th from Moon",
            "Saravali 10.81",
        ),
        (
            "vimsati_saravali_trine_includes_1",
            "FALSE",
            "TRUE: Sun in the Moon's sign counts",
            "Interp.",
        ),
        (
            "vimsati_manasagari (engine VIMSATI_MANASAGARI)",
            "FALSE",
            "TRUE: also Rahu 4th AND Moon 6th/8th",
            "Manasagari",
        ),
    ]
    y["paths"] = [
        ("VIMSATI.MISSING", "missing (0.0° is present)", "both", "INPUT_MISSING"),
        ("VIMSATI.F1", "Rahu H1, Moon in mh", "both", "FORMED"),
        ("VIMSATI.F2", "Rahu H4, Moon kendra", "both", "FORMED"),
        ("VIMSATI.N", "else", "both", "NOT_FORMED"),
    ]
    y["tests"] = [
        (
            "T1",
            "F1",
            "Lagna Ar; Ra 10; Mo 215 (Sc=H8)",
            "Sanskrit 8th",
            "FORMED",
            "FORMED",
        ),
        (
            "T2",
            "9th",
            "Ra 10; Mo 250 (Sg=H9)",
            "default N; english F1",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T3",
            "0° Rahu",
            "Lagna Ar 0.0; Ra 0.0; Mo 160 (H6)",
            "0.0 present → F1",
            "FORMED",
            "FORMED",
        ),
        ("T4", "F2", "Ra 100 (Cn=H4); Mo 280 (Cp=H10)", "F2", "FORMED", "FORMED"),
        (
            "T-MISS",
            "missing",
            "lon_rahu missing",
            "MISSING",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ]
    y["gaps"] = [
        "SOURCE NOTE: Garga Hora read from an OCR scan of the Pathak edition; not verified against a typed text.",
        "Engine fixed (q29, audit_A/B/G _check_vimsati_dina_mrityu): default 6/8, 0.0° handled as present, options above.",
    ]
    log(
        y,
        "NO SOURCE → DEFINED (T0) from Garga Hora 1.6-7 (Pathak Sanskrit); Moon houses default 6/8, English 6/9 option; 0° test added (q29, mismatches #19)",
    )
    # 10 Tajika orbs → T1 interpretation
    for y in batch_f:
        for i, o in enumerate(y["options"]):
            if o[0] == "tajika_orb_mode":
                y["options"][i] = (
                    "tajika_orb_mode",
                    '"swifter_own", inclusive — the faster planet\'s own orb',
                    '"either_own" (max of the two orbs), "moiety" (modern, T3), "tilaka12"',
                    "T1 interpretation: TN comm. 2.5-6 + HR 3.3/3.4 formulas (q12b); TYS 6.20-22 example leans to either_own",
                )
                ev(
                    y,
                    (
                        "Ithasala orb = faster planet's own orb",
                        "T1 (interpretation)",
                        "TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule",
                    ),
                )
                y["status"] = y["status"].replace(
                    "DEFINED (T0)", "DEFINED (T0; orb T1)"
                )
                log(
                    y,
                    "orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10)",
                )
    # 1-3 Amala
    y = find(batch_a, "amala")
    ev(
        y,
        (
            "Waning (kshina) Moon is a malefic",
            "T0",
            "BPHS 3.11 — supports paksha test for the Moon (mismatches #1)",
        ),
    )
    opt(
        y,
        "amala_include_nodes",
        "FALSE (SEVEN_GRAHAS)",
        "TRUE (nodes in the 10th break exclusivity; engine PLANETS_LIST)",
        "undetermined, no verse — T3",
    )
    note(
        y,
        "Engine: Moon benefic only if waxing; nodes counted; Mercury unconditionally benefic (BPHS 3.11 supports the rule); no reference/combiner options (mismatches #1-3).",
    )
    log(
        y,
        "BPHS 3.11 Moon evidence + amala_include_nodes option; engine divergences noted (#1-3)",
    )
    # 5 Kalanidhi
    y = find(batch_a, "kalanidhi yoga")
    ev(y, ("Sign branch also in", "T0", "JP 7.158"))
    note(
        y,
        'Engine names: kalanidhi_sign_branch + kalanidhi_link "yuti_or_drishti" (same behaviour); engine options "strict", "ckn" have no cited verse — not added (mismatches #5).',
    )
    log(y, "JP 7.158 added; engine option-name divergence noted (#5)")
    # 6-7 Kemadruma
    y = find(batch_a, "kemadruma yoga")
    ev(
        y,
        (
            'PD 6.5 cancellations attributed to "some"',
            "T1",
            "PD 6.5 — default ON in WITH mode kept (WITH/WITHOUT both reported)",
        ),
    )
    for k, alt, b in (
        (
            "kema_aspect_on_moon_cancels",
            "TRUE",
            "Saravali 13.2 (engine citation; not re-verified, T4)",
        ),
        (
            "kema_aspected_by_all_cancels",
            "TRUE",
            "Manasagari 4.13.1 (engine citation; not re-verified, T4)",
        ),
        (
            "kema_all_four_kendras_cancels",
            "TRUE",
            "JB 13.14 (engine citation; not re-verified, T4)",
        ),
        ("kema_jb_13_15", "TRUE", "JB 13.15 (engine citation; not re-verified, T4)"),
        ("kema_mode", '"jaimini"', "JU 1.2.119 (engine citation; not re-verified, T4)"),
    ):
        opt(y, k, "FALSE" if k != "kema_mode" else '"parashari"', alt, b)
    note(
        y,
        "Engine: all bhanga options default FALSE and single evaluation (no WITH/WITHOUT) — mismatches #6.",
    )
    log(
        y,
        "engine-only bhanga options added as labelled T4 options (citations unverified); PD 6.5 tier note (#6-7)",
    )
    # 16 Harihara
    y = find(batch_d, "Harihara Brahma Yoga")
    ev(y, ("Three separate yogas", "T2", "BPHS 36.35-36 (Santhanam, engine citation)"))
    note(
        y,
        'Engine: "any" only, no "all" option; raman and jataka_parijata share one branch (mismatches #16).',
    )
    log(y, "BPHS 36.35-36 citation added; engine notes (#16)")
    # 17 Shashta
    y = (
        find(batch_e, "Shashta-Varsha Mrityu Yoga")
        if any(x["name"] == "Shashta-Varsha Mrityu Yoga" for x in batch_e)
        else next(x for x in batch_e if "Shashta" in x["name"])
    )
    note(
        y,
        'Engine default still saravali_10_8 ("db_garga" branch name; alias saravali_10_7) — mismatches #17.',
    )
    log(y, "engine default divergence noted (#17)")
    # 18 Mangal
    y = find(batch_f, "Mangal Dosha")
    ev(
        y,
        (
            "Houses 1,4,7,8,12 (Scheme A) default",
            "T0",
            "anonymous verse quoted in Piyushadhara on Muhurta Chintamani 6.7; Raman p98-100",
        ),
    )
    note(
        y,
        "Engine union {1,2,4,7,8,12} from Lagna OR Moon and always-on exception list have no source (mismatches #18).".replace(
            "{", "["
        ).replace("}", "]"),
    )
    log(y, "Scheme A 1,4,7,8,12 default confirmed; engine union noted (#18)")
    # 20-22
    for nm, s in (
        (
            "Deva Mani Yoga",
            "Engine still dispatches it; .get(l11,0) bug (mismatches #20).",
        ),
        ("Jayamangala Yoga", "Engine still dispatches it (mismatches #20)."),
        (
            "Maheshwara Yoga",
            "Engine returns False always; no allow_unsourced option (mismatches #21).",
        ),
        ("Pitra Dosha", "doshas/engine.py always evaluates it (mismatches #22)."),
    ):
        for Bt in (batch_d, batch_e, batch_f, batch_g):
            for x in Bt:
                if x["name"] == nm:
                    note(x, s)
                    log(x, s)
    # 23 Srinatha hygiene
    y = find(batch_d, "Srinatha Yoga")
    note(
        y, "Engine has two def _check_srinatha; Python keeps the last (mismatches #23)."
    )
    log(y, "engine duplicate-def noted (#23)")


# ---------------- q30 (2026-10-23 IST) ----------------
def apply_q30(batch_a, batch_b, batch_c, batch_d, batch_e, batch_f, batch_g):
    Q = "q30"
    # M4 Kemadruma
    y = find(batch_a, "kemadruma yoga")
    y["status"] = "DEFINED (T0) with cancellations (bhanga) T0; engine-only options T1"
    opt(
        y,
        "kema_kendra_from_moon_cancels",
        "TRUE in WITH mode",
        "FALSE",
        'PD 6.5 e-text l.427-430 "kathitaH" (own voice, not "some"); BJ 13.3 — T0',
    )
    opt(
        y,
        "kema_moon_in_kendra_cancels",
        "TRUE in WITH mode",
        "FALSE",
        'BJ 13.3 GRETIL l.671 "kendre shItakare … kemadrumo neShyate"; PD 6.5 — T0',
    )
    opt(
        y,
        "kema_jp80_bhanga",
        "TRUE in WITH mode",
        "FALSE",
        "JP 7.80 e-text l.1764-1765 (typed; was T2 via vedicpupil) — T0",
    )
    opt(
        y,
        "kema_navamsa_kendra",
        "FALSE",
        "TRUE (planets in kendra navamsas cancel)",
        'BJ 13.3 "kechit … na te" (rejected by Varahamihira) — T0 negative',
    )
    y["options"] = [
        (
            o[0],
            o[1],
            o[2],
            o[3].replace(
                "(engine citation; not re-verified, T4)",
                "(engine citation, OCR only; not re-verified — T1)",
            ),
        )
        for o in y["options"]
    ]
    y["options"] = [
        o if o[0] != "kema_kendra_from_moon_cancels" else (o[0], o[1], "FALSE", o[3])
        for o in y["options"]
    ]
    y["evidence"] = [
        r
        for r in y["evidence"]
        if not r[0].startswith("PD 6.5 cancellations attributed")
    ]
    y["pseudo"] = y["pseudo"].replace('"B4_PD6_5"', '"B4_BJ13.3_PD6.5"')
    y["paths"] = [
        tuple(
            c.replace("B4_PD6_5", "B4_BJ13.3_PD6.5").replace(
                "(option)", "(default ON in WITH)"
            )
            for c in p
        )
        for p in y["paths"]
    ]
    ev(
        y,
        (
            "Moon in kendra or joined by a planet → no Kemadruma",
            "T0",
            "BJ 13.3 (GRETIL l.670-671), quoted JP l.1772-1774",
        ),
    )
    ev(
        y,
        ("Planet in kendra from Moon → no Kemadruma", "T0", "PD 6.5 e-text l.429-430"),
    )
    ev(y, ("Jupiter-aspect bhangas", "T0", "JP 7.80 e-text l.1764-1765"))
    y["gaps"] = [g for g in y["gaps"] if "mismatches #6" not in g] + [
        'Engine labels these cancellations "non-Arsha, default False"; BJ 13.3 and PD 6.5 state them in their own voice (q30 M4) — code should flip defaults and add WITH/WITHOUT.'
    ]
    log(
        y,
        'cancellations ON in WITH mode re-tiered T0 (BJ 13.3, PD 6.5 own voice, JP 7.80 typed); "some" note removed; kema_navamsa_kendra FALSE added; engine-only options T4 → T1 (q30 M4-M5)',
    )
    # M1-M3 Amala
    y = find(batch_a, "amala")
    y["options"] = [o for o in y["options"] if o[0] not in ("amala_include_nodes",)]
    opt(
        y,
        "amala_moon_as_benefic",
        "FALSE (Moon by paksha, P3; waning Moon is krura)",
        "TRUE (Moon always benefic) — no source, T3",
        "BPHS 3.11; PD l.192; JP 2.9; BJ 2.5 — T0",
    )
    opt(
        y,
        "amala_occupants",
        '"grahas_plus_nodes" (Rahu/Ketu in the 10th break exclusivity)',
        '"seven_grahas" (BJ 2.5 papa list omits nodes — T1)',
        'BPHS 36.5 "kevalaiH shubhaiH" + BPHS 3.11 "rAhuketavaH krUrAH" — T0',
    )
    opt(
        y,
        "amala_reference",
        '"lagna_or_moon"',
        '"lagna", "moon"',
        'JP 7.119 "lagnAdvA chandralagnAdvA"; BPHS 36.5 "tathA" — T0 (default), options T2',
    )
    opt(
        y,
        "amala_reference_combiner",
        '"or"',
        '"and" (both lagna and moon)',
        'JP 7.119 explicit vA — T0 default; "and" red-team A-3, T2',
    )
    y["pseudo"] = y["pseudo"].replace(
        "SET occ TO ALL p IN SEVEN_GRAHAS WITH",
        'SET occ TO ALL p IN (SEVEN_GRAHAS + ([Rahu, Ketu] IF config.amala_occupants = "grahas_plus_nodes")) WITH',
    )
    assert "amala_occupants" in y["pseudo"]
    y["inputs"] = y["inputs"] + [
        (
            "lon_rahu, lon_ketu",
            "occupancy when amala_occupants = grahas_plus_nodes",
            "INPUT_MISSING",
        )
    ]
    y["evidence"] = [r for r in y["evidence"] if "mismatches #1" not in r[2]] + [
        (
            "Waning Moon is a malefic",
            "T0",
            "BPHS 3.11 (par0110 l.139-140); PD l.192; JP 2.9 (l.234); BJ 2.5 (GRETIL l.124)",
        ),
        (
            'Rahu and Ketu are krura, so a node in the 10th breaks "kevala"',
            "T0",
            "BPHS 3.11 + 36.5 (par3140 l.547-548)",
        ),
        (
            "Mercury malefic when joined with a malefic",
            "T0",
            'BPHS 3.11 "krUraH krUrayuto budhaH"',
        ),
        (
            "JP: any benefic in the 10th (nodes irrelevant)",
            "T0",
            "JP 7.118-119 (l.1857-1859)",
        ),
    ]
    y["tests"] = y["tests"] + [
        (
            "T-NODE",
            "node in 10th",
            "Lagna Ar; Ju Cp (H10); Ra Cp; Moon elsewhere with no benefic in its 10th",
            "default grahas_plus_nodes → Rahu breaks; seven_grahas → FORMED",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T-KSHINA",
            "waning Moon in 10th",
            "Lagna Ar; Ve + waning Moon in Cp",
            "default: Moon krura → breaks",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
    ]
    y["gaps"] = [g for g in y["gaps"] if "mismatches #1-3" not in g] + [
        "Engine: Moon and nodes handled as in this rule (q30 M1-M2); engine Mercury is static benefic (should follow BPHS 3.11); engine lacks reference/combiner options.",
        "No PD or Saravali Amala definition verse found (q30).",
    ]
    log(
        y,
        "Moon by paksha default (amala_moon_as_benefic FALSE); amala_occupants default grahas_plus_nodes (BPHS 36.5 + 3.11), seven_grahas alt; reference/combiner options re-cited to JP 7.119 (q30 M1-M3)",
    )
    # M8 Neechabhanga
    y = find(batch_c, "neechabhanga")
    opt(
        y,
        "pd727_reference",
        '"lagna_or_moon" (Interp.: reference stated by neighbouring PD 7.26/7.29)',
        '"lagna" (q20 conservative reading), "mutual" (Sastri English, T2)',
        "PD 7.27 e-text l.709-710 states no reference — Interp. (q30 M8, supersedes q20)",
    )
    opt(
        y,
        "include_pd_7_30",
        "FALSE",
        "TRUE (both or one lord in kendra; reference = pd727_reference)",
        "PD 7.30 e-text l.717-718 — T0 verse; reference Interp.",
    )
    opt(
        y,
        "include_jp_7_14",
        "FALSE",
        "TRUE (navamsa-lord variant)",
        "JP 7.14 in Sastri numbering = e-text jAtakapArijAtaH.itx 7.24 (l.1579-1580) — T0",
    )
    opt(y, "nb_retro_counts", "FALSE", "TRUE", "no bhanga verse — T3")
    pre(
        y,
        '(IN_KENDRA_REF(dl, "lagna") OR IN_KENDRA_REF(xl, "lagna"))',
        "(IN_KENDRA_REF(dl, config.pd727_reference) OR IN_KENDRA_REF(xl, config.pd727_reference))",
    )
    pre(y, "# JP 7.14 (e-text 7.24)", "# JP 7.14 (Sastri) = e-text 7.24")
    y["evidence"] = [
        (
            (
                "R2 both lords in kendra (chakravarti); reference unstated → Lagna or Moon",
                "T0 verse / Interp. reference",
                'PD 7.27 e-text l.709-710 — no "mutual", no reference point; default from PD 7.26/7.29 (q30 M8)',
            )
            if r[0].startswith("R2")
            else r
        )
        for r in y["evidence"]
    ]
    y["evidence"] = [
        (
            r[0],
            r[1],
            r[2].replace(
                "JP e-text l.1579-1580 (option)",
                "JP 7.14 (Sastri numbering) = e-text 7.24, l.1579-1580 (option)",
            ),
        )
        for r in y["evidence"]
    ]
    y["tests"] = [
        (
            t
            if t[0] != "T1"
            else (
                "T1",
                "R1 + R2",
                "Lagna Ar; Sun 190 Li (debilitated); dl Venus 280 Cp (H10); xl Mars 100 Cn (H4); Moon 10 Ar",
                "R1; R2 both in kendra from Lagna",
                "FORMED P3 [Sun: R1,R2]",
                "same",
            )
        )
        for t in y["tests"]
    ]
    y["tests"] = [
        (
            t
            if t[0] != "T3"
            else (
                "T3",
                "mutual only",
                "Lagna Ar; Sun 190 Li; Venus 70 Ge (H3), Mars 340 Pi (H12); Moon 10 Ar",
                "Ge→Pi = 10 (mutual kendra); neither lord in kendra from Lagna or Moon → R1 no, R2 no; pd727_reference = mutual → R2",
                "NOT_FORMED P4 (default) / FORMED P3 (mutual)",
                "same",
            )
        )
        for t in y["tests"]
    ]
    y["tests"].insert(
        2,
        (
            "T2b",
            "R2 from Moon only",
            "Lagna Ar; Sun 190 Li; Moon 160 Vi; Venus 70 Ge (10th from Vi); Mars 250 Sg (4th from Vi)",
            "both lords in kendra from Moon, not from Lagna → default R2 fires; pd727_reference = lagna → R1 only",
            "FORMED P3 [R1,R2]",
            "same",
        ),
    )
    y["gaps"] = [g for g in y["gaps"] if not g.startswith("Engine: no retrograde")] + [
        'Engine pd727_reference default "lagna" now differs from the rule default lagna_or_moon (q30 M8).'
    ]
    y["note"] = y["note"] + " JP 7.13/7.14 in Sastri numbering = e-text 7.23/7.24."
    log(
        y,
        "pd727_reference default lagna → lagna_or_moon (Interp., q30 M8); PD 7.30 uses the same reference; JP 7.14 = e-text 7.24 noted; nb_retro_counts T3; test T2b added",
    )
    # M6 Tajika
    for y in batch_f:
        for i, o in enumerate(y["options"]):
            if o[0] == "tajika_orb_mode":
                y["options"][i] = (
                    o[0],
                    o[1],
                    '"either_own" (max of the two orbs; TYS 6.20-22 example), "slower_own" (TBh 4.13 per red-team; not verified in library), "moiety" (modern, T3), "tilaka12"',
                    "Interp. (T1): no typed Tajika e-text settles it (q30 M6)",
                )
                ev(
                    y,
                    (
                        "Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap",
                        "T1",
                        "HR quoting TYS 6.20-22 (q12b) — supports either_own",
                    ),
                )
                log(
                    y,
                    "orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6)",
                )
    # M9 Vibhuka
    y = find(batch_e, "Vibhuka Pravrajya Yoga")
    ev(
        y,
        (
            'Pravrajya planet names: Venus = Cakradhara, Saturn = Nirgranthika; no "Vibhuka"',
            "T0",
            "BPHS 79.2-3 (par7180 l.387-389); BJ 15.1; JP 15.15",
        ),
    )
    opt(
        y,
        "vibhuka_db_alias",
        '"gada_7_10"',
        '"pravrajya_strongest" (DB alias to Pravrajya of the strongest planet, no fixed planet — Interp.)',
        "q30 M9",
    )
    log(y, "BPHS 79.2-3 negative evidence and vibhuka_db_alias option added (q30 M9)")
    # M10 Shashta
    y = find(batch_e, "Shashta-Varsha Mrityu Yoga")
    pre(
        y,
        "H(Jupiter) IN [2,6,8]                                 # Garga Hora 1.7",
        'H(Jupiter) IN config.shashta_garga_houses                # Garga Hora 1.7 (English) = 1.5 (Pathak) "ShaShThAShTama dvitIyakaH"',
    )
    pre(
        y,
        "AND H(Venus) IN [6,8,12]   # Saravali 10.8 (literal: impossible)",
        'AND H(Venus) IN [6,8,12]   # Saravali 10.8 engine = 10.9 (1907 ed.); literal "all benefics" incl. Mercury: impossible',
    )
    y["options"] = [
        (
            "shashta_mode",
            '"garga_1_7"',
            '"saravali_10_8" (literal never fires), "jp_4_44", "any"',
            "GH 1.7 = Pathak 1.5 — T0, only satisfiable verified verse (q30 M10)",
        ),
        (
            "shashta_garga_houses",
            '[2,6,8] (Sanskrit "dvitIyakaH")',
            "[6,8,12] (Pathak Hindi)",
            "GH Pathak l.308-309 vs l.313-315 — T0 vs T2",
        ),
        (
            "saravali_benefics",
            '"all" (literal)',
            '"capable" (Jupiter, plus Moon by paksha — emendation, Interp.)',
            "q30 M10",
        ),
    ]
    y["evidence"] = y["evidence"] + [
        (
            "Jupiter in a Mars sign in 2/6/8 → death in 6th year",
            "T0",
            "Garga Hora Pathak 1.5 (l.308-309, OCR); English 1.7 (l.380-382, PDF p.7)",
        ),
        (
            "Saravali verse number",
            "T1",
            "10.9 in Nirnaya Sagar 1907 (l.1722-1723); Santhanam numbering not checked",
        ),
    ]
    y["gaps"] = [g for g in y["gaps"] if "mismatches #17" not in g] + [
        "Engine default still saravali_10_8; code must change to garga_1_7 (q30 M10).",
        "Saravali renaming 10.8 → 10.9 pending a Santhanam numbering check.",
    ]
    log(
        y,
        'default garga_1_7 with houses [2,6,8] (Sanskrit), [6,8,12] alt; saravali_benefics "capable" option; Saravali = 10.9 in 1907 ed. (q30 M10)',
    )
    # M11 Vimsati
    y = find(batch_e, "Vimsati-Dina Mrityu Yoga")
    y["options"] = y["options"] + [
        (
            "vimsati_extra_sources",
            "none",
            '"saravali_10_81", "manasagari" (different rules; not encoded)',
            "q29/q30 M11 — not drafted",
        )
    ]
    y["gaps"] = y["gaps"] + [
        'Engine docstring cites "BPHS" — wrong; BPHS has no 20-day rule (q30 M11).'
    ]
    log(
        y,
        "source confirmed (GH 1.6-7, OCR T0); extra-source options listed; BPHS docstring error noted (q30 M11)",
    )
    # M12 Deva Mani / Jayamangala
    for nm, code in (("Deva Mani Yoga", "DEVAMANI"), ("Jayamangala Yoga", "JAYAM")):
        y = find(batch_g, nm)
        y["status"] = "NO SOURCE (T3; not evaluated)"
        y["pseudo"] = (
            f'FUNCTION EVALUATE_{code}(chart, config, mode)\n    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "no natal verse found", "{code}.P0")\nEND FUNCTION'
        )
        y["evidence"] = [
            (
                "Natal rule",
                "no source",
                "all typed and OCR library texts searched for devamaNi / jayama~Ngala (q30 M12); web: none",
            ),
            (
                "Horse-marking (Asva Shastra) origin",
                "T3 (unverified)",
                "audit_G #25-26; not confirmed in Brihat Samhita GRETIL (q30)",
            ),
        ]
        y["paths"] = [(f"{code}.P0", "always", "both", "NOT_EVALUABLE_NO_SOURCE")]
        y["tests"] = [
            (
                "T1",
                "any chart",
                "any",
                "P0",
                "NOT_EVALUABLE_NO_SOURCE",
                "NOT_EVALUABLE_NO_SOURCE",
            )
        ]
        y["gaps"] = [
            "No natal verse; engine still fires it — code should stop (q30 M12)."
        ]
        log(
            y,
            "NOT APPLICABLE → NOT_EVALUABLE_NO_SOURCE, never evaluated; horse-marking reason re-tiered T3 unverified (q30 M12)",
        )
    # M13 Pitra Dosha
    i = next(k for k, x in enumerate(batch_f) if x["name"] == "Pitra Dosha")
    from common import G7, LAG, NOD
    from common import Y as MK

    batch_f[i] = MK(
        "Pitra Dosha",
        "F",
        "DEFINED (T0)",
        "PITRA",
        "lagna_lon, lon of 7 grahas, lon_mandi",
        """    m = config.pitra_dosha_mode
    IF m = "jp_13_34" THEN
        IF NOT PRESENT(lon_mandi) THEN RETURN RESULT("INPUT_MISSING", FALSE, "Mandi", "PITRA.MISSING") END IF
        f = (EXISTS malefic p with H(p)=9) AND JOINED(LORD(5), Saturn) AND H(Mandi) IN [1,5,9]       # JP e-text l.3640-3641 "pitR^idoShAt sutakShayaH"
    ELSE IF m = "bphs_pitrishapa" THEN
        f = ANY of BPHS shapa vv.20-26 (par8190 l.278-291), each conjunctive:
            v20: H(Sun)=5 AND SIGN(Sun)=Libra AND D9SIGN(Sun) IN [Capricorn,Aquarius] AND malefics in H4 and H6
            v21: LORD(5)=Sun AND H(Sun) IN [1,5,9] AND joined malefic AND malefics in 2nd and 12th from Sun AND aspected by malefic
            v22: SIGN(Jupiter)=Leo AND JOINED(LORD(5), Sun) AND malefics in H5 and H1
            v23: H(LORD(1))=5 AND NOT STRONG(LORD(1)) AND JOINED(LORD(5), Sun) AND malefics in H5 and H1
            v24: (H(LORD(10))=5 OR H(LORD(5))=10) AND malefics in H5 and H1
            v25: LORD(10)=Mars AND JOINED(Mars, LORD(5)) AND malefics in H1, H5, H10
            v26: H(LORD(10)) IN [6,8,12] AND SIGN(Sun) owned by a malefic AND LORD(5), LORD(1) joined malefics
    ELSE IF m = "db" AND config.allow_unsourced_rules THEN
        f = JOINED(Sun, Rahu) OR JOINED(Sun, Saturn) OR malefic in H9                                 # engine DB, T3
    ELSE RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "db mode needs allow_unsourced_rules", "PITRA.P0") END IF
    IF f THEN RETURN RESULT("FORMED", TRUE, m, "PITRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, m, "PITRA.N")""",
        [
            (
                "9th joined by a malefic, L5 with Saturn, Mandi in a trine → pitri-dosha (loss of children)",
                "T0",
                'JP e-text jAtakapArijAtaH.itx l.3640-3641, v.34 in the section "pa~nchamaShaShThabhAvaphalAdhyAyaH" (ch.13, e-text l.3554)',
            ),
            (
                "Pitri-shapa rules vv.20-26",
                "T0",
                "BPHS par8190 l.278-291 (purvajanma-shapa chapter; chapter number unconfirmed)",
            ),
            (
                'BPHS v.20 "pArshvayoH" = malefics in the houses either side of the 5th; v.26 kAraka = Sun',
                "T1",
                "Interp.",
            ),
            (
                "Engine DB rule (Sun with Rahu/Saturn, 9th afflicted)",
                "T3 (no source)",
                "engine DB",
            ),
            ("Cancellations", "no source", "none stated; WITH = WITHOUT"),
        ],
        [
            (
                "PITRA.P0",
                "db mode without allow_unsourced_rules",
                "both",
                "NOT_EVALUABLE_NO_SOURCE",
            ),
            ("PITRA.F", "selected rule true", "both", "FORMED"),
            ("PITRA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "JP",
                "Lagna Ar; Sa Sg (H9, malefic); L5 Sun Sg with Saturn; Mandi Le (H5)",
                "all three",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "no Mandi in trine",
                "same, Mandi Ge (H3)",
                "N",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T3",
                "BPHS v24",
                "bphs_pitrishapa; Lagna Ar; L10 Saturn in Le (H5); Ma Ar, Sa Le",
                "v24",
                "FORMED",
                "FORMED",
            ),
            (
                "T4",
                "db default off",
                "pitra_dosha_mode db, allow FALSE",
                "P0",
                "NOT_EVALUABLE_NO_SOURCE",
                "NOT_EVALUABLE_NO_SOURCE",
            ),
        ],
        inputs=[
            LAG,
            G7,
            NOD,
            ("lon_mandi", "JP mode", "INPUT_MISSING"),
            ("D9 Sun", "BPHS v20", "INPUT_MISSING"),
        ],
        options=[
            (
                "pitra_dosha_mode",
                '"jp_13_34" (only verse using the word pitR^idoSha)',
                '"bphs_pitrishapa" (T0), "db" (T3, needs allow_unsourced_rules)',
                "q30 M13",
            ),
            ("allow_unsourced_rules", "FALSE", "TRUE", "db mode only"),
        ],
        gaps=[
            'JP chapter: q30 guessed "8.34"; the e-text puts v.34 in ch.13 (pañcama-ṣaṣṭha bhāva), so the key is jp_13_34. Sastri numbering not checked.',
            "BPHS chapter number unconfirmed.",
            "Engine always evaluates the DB rule (q30 M13).",
        ],
        prims=["P1", "P3", "P6", "P8"],
    )
    log(
        batch_f[i],
        "NO SOURCE → DEFINED (T0): default JP pitri-dosha verse (e-text l.3640-41, ch.13 v.34); BPHS pitri-shapa vv.20-26 option; DB rule behind allow_unsourced_rules (q30 M13)",
    )
    # M7 karaka note citation
    for nm in ["jaimini rajayoga (ak-pk)", "jaimini rajayoga"]:
        y = find(batch_c, nm)
        opt(
            y,
            "karaka_scheme",
            "7",
            '8 ("kechit"), 7_rahu_on_tie',
            'BPHS 32.1-2 "saptaiva" (par3140 l.67-70); 32.16 MK = PK — T0 (q30 M7)',
        )
        log(y, "karaka citation: 7-karaka variant is BPHS 32.16, not 32.3-4 (q30 M7)")
