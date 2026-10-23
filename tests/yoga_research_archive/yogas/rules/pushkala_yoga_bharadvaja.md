# Pushkala Yoga (Bharadvaja)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P4.1, P6, STRONG(q09), P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| shadbala virupas per graha | STRONG (q09) | INPUT_MISSING when strength_mode = "shadbala" |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| pushkala_reading | "phaladeepika" | "hora_sara", "raman", "raman_optional" | audit_G |
| pushkala_aspector | "any" (kaścid balavān) | "benefic" (Sastri tr.) | T0/T2 |
| strength_mode | "shadbala" (BPHS 27.32-33 minimums; q09) | "positional" (own/MT/exalted, or kendra; not combust) — T2 | q09 — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Moon-sign lord (janmesha) with lagna lord, in kendra or adhimitra sign, strong planet aspects lagna | T0 | PD 6.19 "janmeśe sahite vilagnapatinā … kaścid balavān" (G-8) |
| 2 | Strong | T0 | q09 |
| 3 | ALTs | T0/T2 | Hora Sara 21.12 (Santhanam); Raman 300 #26 (l.5020) |
| 4 | Bharadvaja Hora | no source | not found |

## 4. Pseudocode

```
FUNCTION EVALUATE_PUSHKALA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "PUSHKALA.MISSING") END IF
    D = LORD_OF_SIGN(SIGN(Moon)); LL = LORD(1)
    IF config.pushkala_reading = "phaladeepika" THEN
        f = JOINED(D,LL) AND (H(D) IN [1,4,7,10] OR SIGN(D) is a GreatFriend (compound) sign for D) AND EXISTS STRONG p (benefic only IF pushkala_aspector="benefic") with ASPECTS(p,1)   # PD 6.19
    ELSE IF "hora_sara": f = JOINED(D,LL) AND H(D) IN kendra AND sign own/friendly AND ASPECTS(D,1) AND STRONG(D)      # HS 21.12
    ELSE IF "raman": f = JOINED(D,LL) AND (kendra OR adhimitra) AND ASPECTS(D,1) AND EXISTS STRONG p with H(p)=1     # Raman #26; raman_optional drops last
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "PUSHKALA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PUSHKALA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PUSHKALA.MISSING | any required input missing | both | INPUT_MISSING |
| PUSHKALA.F | reading true | both | FORMED |
| PUSHKALA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Mo Ta → D = Venus; Ve and Ma in Cn (H4); strong Jupiter in Li aspects H1 | all | FORMED | FORMED |
| T2 | old reading | Mo with LL, but D elsewhere | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → PUSHKALA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
