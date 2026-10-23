# vimala yoga  (batch C)
- **Status:** DEFINED (T0/T2); was a stub that never fired
- **Engine method / dispatch (audit):** _check_viparita_named (C01, C15, C19)
- **Primitives used:** LORD_OF_HOUSE, H, DUSTHANA, IS_MALEFIC, JOINED, GRAHA_ASPECTS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| viparita_require_malefic_on_bhava | FALSE | TRUE: the 12th bhava also joined/aspected by a malefic (PD 6.57 as read by some translators) | audit_C §1 ALT-1, C15 — T4 |
| viparita_mode | "pd": L12 in 6/8/12 | "uk": UK 4.22 — L8 in 6/12, L6 in 8/12, L12 in 6/8, linked by exchange/conjunction/aspect with no link to any other lord; own house excluded | audit_C §1 ALT-2, C19 — T2 (secondary quote) |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Lord of 12 in 6/8/12 | T0/T2 | PD 6.57; Raman 1947 #109-111 (audit_C §1) |
| 2 | ALT bhava joined/aspected by malefic | T4 | PD 6.57 translator reading (audit_C) |
| 3 | ALT UK 4.22 linked dusthana lords, no other link, own house excluded | T2 | Uttara Kalamrita 4.22 secondary quote (audit_C) |
| 4 | BPHS under these names | no source | audit_C §1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIMALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIMALA.P0") END IF
    SET L TO LORD_OF_HOUSE(12)
    IF config.viparita_mode = "uk" THEN
        SET allowed TO DUSTHANA MINUS [12]                      # L8 → 6/12, L6 → 8/12, L12 → 6/8
        IF H(L) NOT IN allowed THEN RETURN RESULT("NOT_FORMED", FALSE, H(L), "VIMALA.U1") END IF
        SET partners TO ALL dusthana lords D <> L WITH (EXCHANGE(L, D) OR JOINED(L, D) OR GRAHA_ASPECTS(L, D) OR GRAHA_ASPECTS(D, L))
        IF COUNT(partners) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no dusthana-lord link", "VIMALA.U2") END IF
        IF EXISTS other lord X NOT a dusthana lord WITH (JOINED(L, X) OR GRAHA_ASPECTS(X, L) OR EXCHANGE(L, X)) THEN RETURN RESULT("NOT_FORMED", FALSE, "linked to other lord", "VIMALA.U3") END IF
        RETURN RESULT("FORMED", TRUE, partners, "VIMALA.U4")
    END IF
    IF H(L) NOT IN [6, 8, 12] THEN RETURN RESULT("NOT_FORMED", FALSE, H(L), "VIMALA.P1") END IF
    IF config.viparita_require_malefic_on_bhava THEN
        IF NOT EXISTS q WITH IS_MALEFIC(q) AND (H(q) = 12 OR GRAHA_ASPECTS_HOUSE(q, 12)) THEN RETURN RESULT("NOT_FORMED", FALSE, "bhava not afflicted", "VIMALA.P2") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, H(L), "VIMALA.P3")
END FUNCTION
# Note: in "pd" mode L12 in its own house 12 qualifies (it is a dusthana). UK excludes own house. No cancellation verse: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIMALA.P0 | missing | both | INPUT_MISSING |
| VIMALA.P1 | pd: L12 not in 6/8/12 | both | NOT_FORMED |
| VIMALA.P2 | malefic option fails | both | NOT_FORMED |
| VIMALA.P3 | pd pass | both | FORMED |
| VIMALA.U1 | uk: wrong house | both | NOT_FORMED |
| VIMALA.U2 | uk: no partner link | both | NOT_FORMED |
| VIMALA.U3 | uk: other-lord link | both | NOT_FORMED |
| VIMALA.U4 | uk pass | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries; L12 = Jupiter (Pisces) placed in house 8 (Scorpio) | H(L) in dusthana | FORMED P3 | same |
| T2 | own house | L in its own house 12 | pd: FORMED; uk: U1 (own excluded) | FORMED P3 (pd) | same |
| T3 | 0°/360 | Lagna 359.9999 Pisces vs 0.0 Aries | lordships rotate entirely | recompute | same |
| T4 | retro/combust | L retrograde and combust | no node | unchanged | same |
| T-MISS | missing input | lagna_lon missing | P8 → VIMALA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Malefic-on-bhava reading (T4) and UK mode — owner.
- Lagna-lord-is-also-dusthana-lord (e.g. Mars for Aries owns 8) not addressed by any text in input set — no source.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
