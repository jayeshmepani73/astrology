# Chamara  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| chamara_two_benefics | "together" | "across" | D-1 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L1 exalted in kendra aspected by Jupiter, OR two benefics in 1/9/10/7 | T0 | BPHS 36.11 "लग्नेशे तुङ्गगे केन्द्रे गुरुदृष्टे … शुभद्वये विलग्ने वा नवमे दशमे मदे" |
| 2 | Together vs across | T1 | D-1 |
| 3 | tunga = exaltation only | T0 | q22 |

## 4. Pseudocode

```
FUNCTION EVALUATE_CHAMARA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHAMARA.MISSING") END IF
    a = EXALTED(LORD(1)) AND H(LORD(1)) IN [1,4,7,10] AND ASPECTS(Jupiter, H(LORD(1)))          # BPHS 36.11 (tunga = exaltation, q22)
    b = EXISTS h IN [1,7,9,10] with ≥2 benefics (Jupiter, Venus, Mercury, Moon per P3) in h
    IF config.chamara_two_benefics = "across" THEN b = COUNT benefics in [1,7,9,10] >= 2 END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "CHAMARA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "CHAMARA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| CHAMARA.MISSING | any required input missing | both | INPUT_MISSING |
| CHAMARA.F | rule true | both | FORMED |
| CHAMARA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | branch b | Lagna Ar; Ju, Ve Sg (H9) | two in H9 | FORMED | FORMED |
| T2 | across | Ju H9, Ve H10 | default N; across F | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → CHAMARA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
