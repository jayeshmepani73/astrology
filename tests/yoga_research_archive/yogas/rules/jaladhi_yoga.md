# Jaladhi Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P3, P4.1, P5, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| pd_bhava_conjunctive | TRUE | FALSE | D-16 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | House 4 with benefic occupation/aspect, lord in good house, brilliant, own/exalted | T0 | PD 6.44 "भावैः सौम्ययुतेक्षितैस्तदधिपैः सुस्थानगैर्भास्वरैः स्वोच्चस्वर्क्षगतैः" (D-16) |
| 2 | Conjunctive default | T0 | no वा in Sanskrit |
| 3 | "or" reading | T2 | Sastri translation |
| 4 | Good house = not 6/8/12 | T0 | q08(c) |
| 5 | Brilliant = not combust | T1 | P5 orbs |

## 4. Pseudocode

```
FUNCTION EVALUATE_JALADHI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JALADHI.MISSING") END IF
    h = 4; L = LORD(h)                                                                 # PD 6.44
    s = EXISTS benefic (Jupiter, Venus, Mercury; Moon per P3) occupying h OR ASPECTS(benefic, h)
    g = H(L) NOT IN [6,8,12]                                        # good house (q08c)
    br = NOT COMBUST(L)                                             # भास्वर (P5)
    d = OWN(L) OR EXALTED(L)
    f = s AND g AND br AND d                                        # conjunctive (no वा): pd_bhava_conjunctive TRUE
    IF config.pd_bhava_conjunctive = FALSE THEN f = s AND (g OR (br AND d)) END IF    # Sastri "or"
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "JALADHI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [s,g,br,d], "JALADHI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| JALADHI.MISSING | any required input missing | both | INPUT_MISSING |
| JALADHI.F | rule true | both | FORMED |
| JALADHI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | lord of H4 own sign in a good house, Jupiter aspects H4, lord ≥ orb from Sun | all four | FORMED | FORMED |
| T2 | combust lord | same with lord inside its combustion orb | conjunctive N; "or" F via g | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → JALADHI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
