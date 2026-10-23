# kalanidhi yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_kalanidhi (audit_A row 15, 0009)
- **Primitives used:** H, JOINED, GRAHA_ASPECTS, LORD (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon_jupiter | formation | INPUT_MISSING |
| lon_mercury | formation | INPUT_MISSING |
| lon_venus | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| kalanidhi_link | "jp" (Me and Ve join/aspect Jupiter OR Jupiter in a sign of Me/Ve) | "yuti" only; "drishti" only; "jp": joined/aspected by Me and Ve OR Jupiter in a sign of Me/Ve (JP 7.158) | BPHS 36.31 "kṣetre tayor vā" — red-team A-1 Overturned → T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter in 2nd or 5th | T0 | BPHS 36.31-32 (audit_A row 15) |
| 2 | joined or aspected by both Mercury and Venus | T0/T4 | BPHS 36.31-32; Sanskrit yuti/drishti unverified |
| 3 | ALT or in the sign of Me/Ve | T0 | JP 7.158 (progress_A_pass1) |
| 4 | Sign branch: Jupiter in a sign of Mercury or Venus | T0 | BPHS 36.31 "kṣetre tayor vā" (redteam/A.md A-1) |
| 5 | Sign branch also in | T0 | JP 7.158 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KALANIDHI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_mercury) OR NOT PRESENT(lon_venus) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KALANIDHI.P0") END IF
    IF H(Jupiter) NOT IN [2, 5] THEN RETURN RESULT("NOT_FORMED", FALSE, H(Jupiter), "KALANIDHI.P1") END IF
    SET link_me TO LINK(Mercury, Jupiter, config.kalanidhi_link)
    SET link_ve TO LINK(Venus, Jupiter, config.kalanidhi_link)
    IF link_me AND link_ve THEN RETURN RESULT("FORMED", TRUE, "linked by Me and Ve", "KALANIDHI.P2") END IF
    IF config.kalanidhi_link = "jp" AND LORD(SIGN(lon_jupiter)) IN [Mercury, Venus] THEN RETURN RESULT("FORMED", TRUE, "Jupiter in Me/Ve sign", "KALANIDHI.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (link_me, link_ve), "KALANIDHI.P4")
END FUNCTION
# LINK(a, b, "yuti") = JOINED(a, b); "drishti" = GRAHA_ASPECTS(a, b); "yuti_or_drishti" and "jp" = either.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KALANIDHI.P0 | missing | both | INPUT_MISSING |
| KALANIDHI.P1 | Jupiter not 2/5 | both | NOT_FORMED |
| KALANIDHI.P2 | both linked | both | FORMED |
| KALANIDHI.P3 | jp & sign | both | FORMED |
| KALANIDHI.P4 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries; Jupiter 30 Taurus (2nd); Mercury 35 Taurus; Venus 40 Taurus | both joined | FORMED P2 | same |
| T2 | jp alt | Jupiter 30 Taurus, Mercury 100, Venus 100 (Cancer; neither aspects Taurus) | default → P4; jp → Taurus lord Venus → P3 | NOT_FORMED P4 (default) | same |
| T3 | 0°/360 Lagna | Lagna 359.99 Pisces; Jupiter 0.0 Aries | H=2 | proceeds to link test | same |
| T-MISS | missing input | lon_jupiter missing | P8 → KALANIDHI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (red-team A-1): sign branch "kṣetre tayor vā" restored as OR (default "jp"); yuti/drishti branch retained.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
- Engine names: kalanidhi_sign_branch + kalanidhi_link "yuti_or_drishti" (same behaviour); engine options "strict", "ckn" have no cited verse — not added (mismatches #5).
