# kendra/kona rajayoga  (batch C)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_kendra_kona_rajayoga (live line 4749; C03, C17)
- **Primitives used:** LORD_OF_HOUSE, KENDRA, TRIKONA, DUSTHANA, JOINED, MUTUAL_ASPECT, H (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| evil_houses | {6,8,12} | {3,6,8,11,12} | BPHS 34.15 (Santhanam OCR l.24005) — T1 (resolved) |
| kk_use_placement | FALSE | TRUE (trikona lord in kendra or vice versa) | red-team C-5 Unverified in vedicpupil Sanskrit; Santhanam English 34.11-12 (OCR l.23964-23966) does include it — T4→ default textually-closest Sanskrit (FALSE), T2 option |
| kk_lagna_lord_exempt | TRUE | FALSE | audit_C §3 "L1 exempt" — T1 |
| kk_mt_override | FALSE | TRUE (Santhanam note: if the kendra/trikona sign is the lord's moolatrikona the evil lordship is suppressed) | Santhanam note on 34.15 — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Yogakaraka: one planet owns a kendra and a trikona (not only L1), not owning 6/8/12 | T0 | BPHS 34.13; 34.15 (audit_C §3) |
| 2 | kl and tl joined / full mutual aspect / exchange / placement | T0 | BPHS 34.11-12 |
| 3 | exclusion: either owns an evil house (L1 exempt) | T0 rule / T4 scope | BPHS 34.15 |
| 4 | extra readings 39.33-34, 39.37 | T0 (recorded, not separate gates) | audit_C §3 |
| 5 | graha drishti incl. special | T3 | P4.1 |
| 6 | Evil-lord exclusion | T0 | BPHS 34.15 (Santhanam OCR l.24005-24012; red-team C-4) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KENDRA_KONA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KK.P0") END IF
    SET KL TO SET OF LORD_OF_HOUSE(h) FOR h IN [1, 4, 7, 10]
    SET TL TO SET OF LORD_OF_HOUSE(h) FOR h IN [1, 5, 9]
    SET evil(x) TO EXISTS h IN config.evil_houses WITH LORD_OF_HOUSE(h) = x AND NOT (config.kk_lagna_lord_exempt AND x = LORD_OF_HOUSE(1))
    SET hits TO EMPTY
    # Priority 1: yogakaraka
    FOR EACH x IN KL INTERSECT TL
        IF x owns a kendra other than 1 OR a trikona other than 1 (i.e. not solely via house 1) AND NOT evil(x) THEN APPEND ("YOGAKARAKA", x) TO hits END IF
    END FOR
    # Priority 2: pairs
    FOR EACH kl IN KL, tl IN TL WITH kl <> tl
        IF evil(kl) OR evil(tl) THEN CONTINUE END IF                    # exclusion (formation, both modes)
        IF JOINED(kl, tl) THEN APPEND ("JOINED", kl, tl) TO hits
        ELSE IF MUTUAL_ASPECT(kl, tl) THEN APPEND ("ASPECT", kl, tl) TO hits
        ELSE IF EXCHANGE(kl, tl) THEN APPEND ("EXCHANGE", kl, tl) TO hits
        ELSE IF config.kk_use_placement AND (H(tl) IN KENDRA OR H(kl) IN TRIKONA) THEN APPEND ("PLACEMENT", kl, tl) TO hits
        END IF
    END FOR
    IF COUNT(hits) > 0 THEN RETURN RESULT("FORMED", TRUE, hits, "KK.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "KK.P2")
END FUNCTION
# BPHS 34.15 exclusion is part of the definition → both modes. No cancellation clause: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KK.P0 | missing | both | INPUT_MISSING |
| KK.P1 | yogakaraka or any qualifying pair | both | FORMED (list) |
| KK.P2 | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | yogakaraka | Lagna Taurus → Saturn owns 9 and 10 | Saturn not evil (owns 9,10) → YOGAKARAKA | FORMED | same |
| T2 | 34.15 exclusion | Lagna Aries: Jupiter owns 9 and 12; Saturn owns 10, 11 | pair (Saturn, Jupiter): Jupiter evil(12) → skip; with evil_houses alt also Saturn(11) | depends on other pairs | same |
| T3 | placement | Lagna Aries; Sun (L5) in Cancer (4th) | tl in kendra → PLACEMENT | FORMED | same |
| T4 | 0°/360 | Lagna 0.0 vs 359.9999 | all lordships rotate | recompute | same |
| T-MISS | missing input | lagna_lon missing | P8 → KK.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0/T1): BPHS 34.15 (Santhanam OCR l.24005-24012) — "evil house" = 6/8/12 by default (Santhanam note on Moola-trikona override added as option kk_mt_override); 3/11 is option.
- L1 counts as both kendra and trikona lord; whether L1 alone pairs with itself — excluded (kl≠tl).
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
