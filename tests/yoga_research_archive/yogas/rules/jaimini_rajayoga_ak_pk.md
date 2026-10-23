# jaimini rajayoga (ak-pk)  (batch C)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_jaimini_karaka_pair
- **Primitives used:** RASHI_DRISHTI (P4.2), chara karakas (P7, G-PRIM-2) (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| AK, PK identities and longitudes | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| karaka_scheme | 7 | 8 ("kechit"), 7_rahu_on_tie | BPHS 32.1-2 "saptaiva" (par3140 l.67-70); 32.16 MK = PK — T0 (q30 M7) |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | AK and PK conjunct or in Jaimini aspect | T0 | BPHS 39.3-4 (audit_C §18–22) |
| 2 | karaka scheme 7/8 | no source | G-PRIM-2 |

## 4. Pseudocode

```
FUNCTION EVALUATE_AK_PK(chart, config, mode)
    IF NOT PRESENT(AK) OR NOT PRESENT(PK) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AK_PK.P0") END IF
    IF SIGN(lon_AK) = SIGN(lon_PK) THEN RETURN RESULT("FORMED", TRUE, "conjunction", "AK_PK.P1") END IF
    IF RASHI_ASPECTS(SIGN(lon_AK), SIGN(lon_PK)) THEN RETURN RESULT("FORMED", TRUE, "rashi drishti", "AK_PK.P1b") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "AK_PK.P2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| AK_PK.P0 | missing | both | INPUT_MISSING |
| AK_PK.P1 | conjunct | both | FORMED |
| AK_PK.P1b | rashi aspect | both | FORMED |
| AK_PK.P2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T2 | 0°/360 | AK at 359.9 Pisces, PK at 0.0 Aries | different signs; Pisces(dual) aspects only dual → no | NOT_FORMED | same |
| T3 | aspect | AK Aries, PK Leo | movable→fixed non-adjacent | FORMED P1b | same |
| T-MISS | missing | PK unknown | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0): 7 karakas default (BPHS 32.1 own wording); 8 and 7_rahu_on_tie options. q18 verification: BPHS 32.13-16 gives the 7-karaka variant (Mother karaka = Putra karaka); no conflict.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
