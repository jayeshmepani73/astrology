# Daridra Yoga  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P3, P4.1, P6, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| d9 lagna, d9 sign of Moon | 42.10, 42.11 | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| daridra_42_5_ripu | "sixth" | "enemy_sign" | audit_E §3 — T1 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Clauses 42.2-42.11, 42.16, 42.17 (OR) | T0 | BPHS 42.2-17 (audit_E_trees §3) |
| 2 | CONTACT = joined or graha-aspected | T1 | P4.1 |
| 3 | 42.5 ripu = 6th house | T1 | audit_E §3; ALT enemy sign |
| 4 | No bhanga | T0 | ch.42 silent |
| 5 | 42.12-15 dasha statements not nodes | T1 | audit_E |

## 4. Pseudocode

```
FUNCTION EVALUATE_DARIDRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas, d9 lagna, d9 Moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DARIDRA.MISSING") END IF
    M = [LORD(2), LORD(7)]                                       # marakas, BPHS 42
    c = []
    c.add("42.2" IF H(LORD(1))=12 AND H(LORD(12))=1 AND CONTACT(LORD(1) OR LORD(12), M))
    c.add("42.3" IF H(LORD(1))=6 AND H(LORD(6))=1 AND CONTACT(LORD(1) OR LORD(6), M))
    c.add("42.4" IF H(Ketu)=1 AND H(Moon)=1 AND H(LORD(1))=8 AND CONTACT(LORD(1), M))
    ripu = 6 IF config.daridra_42_5_ripu = "sixth" ELSE enemy-sign test (P6)
    c.add("42.5" IF H(LORD(1)) IN [6,8,12] AND JOINED_MALEFIC(LORD(1)) AND (L2 in ripu OR DEBILITATED(LORD(2))))
    c.add("42.6" IF JOINED(LORD(1), any of LORD(6),LORD(8),LORD(12)) AND (MALEFIC_ASPECT(LORD(1)) OR JOINED(LORD(1),Saturn) OR NOT BENEFIC_ASPECT(LORD(1))))
    c.add("42.7" IF H(LORD(5))=6 AND H(LORD(9))=12 AND ASPECTED_BY(LORD(5) OR LORD(9), M))
    c.add("42.8" IF exists malefic p NOT IN [LORD(9),LORD(10)] with H(p)=1 AND CONTACT(p, M))
    c.add("42.9" IF exists trika lord T in sign S AND H(LORD(S)) IN [6,8,12] AND MALEFIC_CONTACT(S))
    c.add("42.10" IF JOINED(LORD(D9SIGN(Moon)), M) OR H(LORD(D9SIGN(Moon))) IN [2,7])
    c.add("42.11" IF H(LORD(1)) IN [6,8,12] AND H(LORD(D9LAGNA)) IN [6,8,12] AND CONTACT(LORD(1) OR LORD(D9LAGNA), M))
    c.add("42.16" IF H(Mars)=2 AND H(Saturn)=2 AND NOT ASPECTS(Mercury, 2))
    c.add("42.17" IF H(Sun)=2 AND ASPECTS(Saturn, H(Sun)))
    IF c NOT EMPTY THEN RETURN RESULT("FORMED", TRUE, c, "DARIDRA.F") END IF      # no bhanga verse in ch.42
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DARIDRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DARIDRA.MISSING | any required input missing | both | INPUT_MISSING |
| DARIDRA.F | any clause true (clauses listed) | both | FORMED |
| DARIDRA.N | no clause true | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 42.17 | Lagna Ar 5; Su 40 (Ta=H2), Sa 250 (Sg=H9; Saturn aspects 3rd/7th/10th → H11, H3, H6)… | Saturn from H9 aspects H11/H3/H6, not H2 → 42.17 false; place Sa 220 (Sc=H8): 7th = H2 → TRUE | FORMED (Sa 220) | FORMED |
| T2 | 42.16 negated | Lagna Ar; Ma 35, Sa 50 (Ta H2); Me 230 (Sc H8, 7th aspect = H2) | Mercury aspects H2 → 42.16 false; no other clause | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → DARIDRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
