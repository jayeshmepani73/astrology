# Vimsati-Dina Mrityu Yoga  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| vimsati_moon_houses | "sanskrit" [6,8] | "english" [6,9] (engine DB) | q29 — T0 vs T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Rahu in lagna, Moon in 8th or 6th → death within 20 nights | T0 | Garga Hora 1.6, Pathak ed. l.316-328 ("janmamUrtau yadA rAhur aShTaShaShThe cha chandramAH") |
| 2 | Rahu in 4th, Moon in a kendra → same | T0 | Garga Hora 1.7, Pathak l.331-339 |
| 3 | English edition: Moon in 6th/9th (vv.8-9) | T2 | Sage Gargacharya Garga Hora l.393-400 — conflicts with Sanskrit; option |
| 4 | Arishta cancellations | no source | none stated in GH 1.6-7; WITH = WITHOUT |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIMSATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIMSATI.MISSING") END IF     # 0.0 is PRESENT
    mh = [6,8] IF config.vimsati_moon_houses = "sanskrit" ELSE [6,9]
    IF H(Rahu)=1 AND H(Moon) IN mh THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F1") END IF     # Garga Hora 1.6 "aShTaShaShThe"
    IF H(Rahu)=4 AND H(Moon) IN [1,4,7,10] THEN RETURN RESULT("FORMED", TRUE, "danger ≤ 20 nights", "VIMSATI.F2") END IF   # Garga Hora 1.7
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIMSATI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIMSATI.MISSING | missing (0.0° is present) | both | INPUT_MISSING |
| VIMSATI.F1 | Rahu H1, Moon in mh | both | FORMED |
| VIMSATI.F2 | Rahu H4, Moon kendra | both | FORMED |
| VIMSATI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | F1 | Lagna Ar; Ra 10; Mo 215 (Sc=H8) | Sanskrit 8th | FORMED | FORMED |
| T2 | 9th | Ra 10; Mo 250 (Sg=H9) | default N; english F1 | NOT_FORMED | NOT_FORMED |
| T3 | 0° Rahu | Lagna Ar 0.0; Ra 0.0; Mo 160 (H6) | 0.0 present → F1 | FORMED | FORMED |
| T4 | F2 | Ra 100 (Cn=H4); Mo 280 (Cp=H10) | F2 | FORMED | FORMED |
| T-MISS | missing | lon_rahu missing | MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Engine treats 0.0° as missing ("if not rahu or not moon") — code bug (mismatches #19).
- Engine DB uses 6/9 (English edition); Sanskrit is 6/8.
