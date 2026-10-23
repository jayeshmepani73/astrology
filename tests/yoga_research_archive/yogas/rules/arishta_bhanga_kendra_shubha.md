# Arishta Bhanga (Kendra-Shubha)  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P14, STRONG(q09), P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| shadbala virupas per graha | STRONG (q09) | INPUT_MISSING when strength_mode = "shadbala" |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| strength_mode | "shadbala" (BPHS 27.32-33 minimums; q09) | "positional" (own/MT/exalted, or kendra; not combust) — T2 | q09 — T0 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |
| arishta_bhanga_10_5 | TRUE | FALSE | BPHS 10.5 |
| arishta_10_9_nodes | FALSE | TRUE (provably impossible) | audit_E pass 5 |
| arishta_hora_sara / arishta_sc_11 / arishta_moon_bhanga | FALSE | TRUE | T0 alternates |
| arishta_bhanga_mode | "bphs_10" | "db_garga" | T3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Mercury/Jupiter/Venus in kendra | T0 | BPHS 10.2 |
| 2 | Strong Jupiter in lagna | T0 | BPHS 10.3 |
| 3 | Strong L1 in kendra | T0 | BPHS 10.4 |
| 4 | Paksha/day-night clause | T0 (day = Sun in H7-12, T1) | BPHS 10.5; P3; P14 |
| 5 | Jupiter with/aspecting Mars | T0 | BPHS 10.7 |
| 6 | Hemmed malefic | T0 (hemmed = both adjacent signs, T1) | BPHS 10.9 |
| 7 | Option sets | T0 | HS 5.49-51; SC 11; JB 16; Saravali 11-12 |

## 4. Pseudocode

```
FUNCTION EVALUATE_ABHANGA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas, shadbala, sun/moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ABHANGA.MISSING") END IF
    r = []
    r.add("10.2" IF EXISTS p IN [Mercury,Jupiter,Venus] with H(p) IN [1,4,7,10])
    r.add("10.3" IF H(Jupiter)=1 AND STRONG(Jupiter))
    r.add("10.4" IF H(LORD(1)) IN [1,4,7,10] AND STRONG(LORD(1)))
    r.add("10.5" IF config.arishta_bhanga_10_5 AND ((PAKSHA=Shukla AND NOT DAY AND BENEFIC_ASPECT(1)) OR (PAKSHA=Krishna AND DAY)))   # P3, P14
    r.add("10.7" IF JOINED(Jupiter,Mars) OR ASPECTS(Jupiter, H(Mars)))
    r.add("10.9" IF EXISTS malefic m (nodes per arishta_10_9_nodes) with benefics in both adjacent signs)
    + options: arishta_hora_sara (HS 5.49-51), arishta_sc_11 (SC 11.1/11.5/11.11), arishta_moon_bhanga (JB 16, Sar 11/12)
    IF r NOT EMPTY THEN RETURN RESULT("FORMED", TRUE, r, "ABHANGA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "ABHANGA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ABHANGA.MISSING | any required input missing | both | INPUT_MISSING |
| ABHANGA.F | any clause | both (this yoga IS a cancellation layer) | FORMED |
| ABHANGA.N | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 10.2 | Lagna Ar; Ve 95 (Cn=H4) | 10.2 | FORMED | FORMED |
| T2 | none | Me/Ju/Ve in H2,H3,H11; L1 weak; Jupiter not on Mars; paksha clause false | none | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → ABHANGA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
