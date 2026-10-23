# Pitra Dosha  (batch F)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P6, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| lon_mandi | JP mode | INPUT_MISSING |
| D9 Sun | BPHS v20 | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| pitra_dosha_mode | "jp_13_34" (only verse using the word pitR^idoSha) | "bphs_pitrishapa" (T0), "db" (T3, needs allow_unsourced_rules) | q30 M13 |
| allow_unsourced_rules | FALSE | TRUE | db mode only |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | 9th joined by a malefic, L5 with Saturn, Mandi in a trine → pitri-dosha (loss of children) | T0 | JP e-text jAtakapArijAtaH.itx l.3640-3641, v.34 in the section "pa~nchamaShaShThabhAvaphalAdhyAyaH" (ch.13, e-text l.3554) |
| 2 | Pitri-shapa rules vv.20-26 | T0 | BPHS par8190 l.278-291 (purvajanma-shapa chapter; chapter number unconfirmed) |
| 3 | BPHS v.20 "pArshvayoH" = malefics in the houses either side of the 5th; v.26 kAraka = Sun | T1 | Interp. |
| 4 | Engine DB rule (Sun with Rahu/Saturn, 9th afflicted) | T3 (no source) | engine DB |
| 5 | Cancellations | no source | none stated; WITH = WITHOUT |

## 4. Pseudocode

```
FUNCTION EVALUATE_PITRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, lon_mandi] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "PITRA.MISSING") END IF
    m = config.pitra_dosha_mode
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
    RETURN RESULT("NOT_FORMED", FALSE, m, "PITRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PITRA.MISSING | any required input missing | both | INPUT_MISSING |
| PITRA.P0 | db mode without allow_unsourced_rules | both | NOT_EVALUABLE_NO_SOURCE |
| PITRA.F | selected rule true | both | FORMED |
| PITRA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | JP | Lagna Ar; Sa Sg (H9, malefic); L5 Sun Sg with Saturn; Mandi Le (H5) | all three | FORMED | FORMED |
| T2 | no Mandi in trine | same, Mandi Ge (H3) | N | NOT_FORMED | NOT_FORMED |
| T3 | BPHS v24 | bphs_pitrishapa; Lagna Ar; L10 Saturn in Le (H5); Ma Ar, Sa Le | v24 | FORMED | FORMED |
| T4 | db default off | pitra_dosha_mode db, allow FALSE | P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T-MISS | missing input | lagna_lon missing | P8 → PITRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- JP chapter: q30 guessed "8.34"; the e-text puts v.34 in ch.13 (pañcama-ṣaṣṭha bhāva), so the key is jp_13_34. Sastri numbering not checked.
- BPHS chapter number unconfirmed.
- Engine always evaluates the DB rule (q30 M13).
