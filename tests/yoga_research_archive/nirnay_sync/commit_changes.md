# astrology commits synced into nirnay (branch feat/astrology-port-base)

Python reference: astrology at 733e3fd. Port base before this sync: dc50701.

| astrology commit | content | nirnay result |
|---|---|---|
| 037dcdd | yoga JSON descriptions only | no Dart target (yoga JSON catalog not ported); listed as not yet ported |
| f6c1d28, 5b6a05b, 733e3fd | knowledge data, node graha drishti options, Dwadashottari applicability; doshas (Mangal schemes and cancellations, Pitra modes with Mandi); Sayanaadi Moon check; yogas/engine.py option-driven rules | 91ec1e9, 7647003, 236d619 |
| 74d031e, e5ab288, 2314539 | rectification and output data only | not ported (no engine code) |

## nirnay commits

- 91ec1e9: knowledge data, node graha drishti options, Dwadashottari applicability.
- 7647003: doshas engine (Mangal schemes and cancellations, Pitra modes with Mandi), Sayanaadi Moon check.
- 236d619: `lib/astrology/yogas/engine.dart` synced with yogas/engine.py at 733e3fd (option-driven Mahapurusha, Lakshmi..Kalpadruma, Neechabhanga, Nabhasa Akriti/Ashraya/Dala with precedence options, BPHS 36 / PD 6 helpers, 16-key context with `yoga_options`). Checks Python removed are kept in `lib/astrology/yogas/engine_retired.dart` (part file, not dispatched). Generator and parity test rewritten with six `yoga_options` variants; goldens regenerated (base, layer6, layer8, text, yoga_engine).
- d345f62: PORTING_TRACKER.md updated (yogas/engine.py status and not-yet-ported line ranges; jaimini/yogas.py set to not started).

## Tests

- `flutter test test/astrology`: 85 tests, all passing.
- `test/astrology/yoga_engine_parity_test.dart`: 8 tests over 504 charts (500 generated + 4 crafted), every chart under one of six option sets.

## Not yet ported (yogas/engine.py at 733e3fd)

- `verify_chart` result loop (561-637) and `check_library` dispatcher (638-1116).
- `_gh_*` helpers except `_gh_arudha_sign` (88-250).
- Checks at 3580-4821 and 4982-8523, including `_check_parajata` (6358-6400).
- Yoga JSON descriptions from 037dcdd.
- Elsewhere: jaimini/yogas.py (no Dart file), tajika, dasha/engine.py, medical, chart_generation, main, exporters.

## Python/Dart notes

- Shankha (shankha_school="phaladeepika") returns a lord `pair` taken from a Python set, so its order follows string hash order. Dart sorts the pair; the parity test leaves `pair` out of that comparison.
- `_bd_strong(None, ...)`: Python stores `None` as a key in `ctx["_bd_strength_basis"]`; Dart uses a `Map<String?, Object?>` so a null lord behaves the same.
- `_bd_aspects_sign` with a None target raises TypeError in Python; Dart throws PyTypeError with the same message.
- Rarely formed shapes (Matsya, Yava, Chakra, Vibhuka, Nauka, Koota, Chatra, Chapa, Ardhachandra, Samudra, Danda) do not form in any golden chart under the 733e3fd defaults, so only their not-formed path is checked against Python.
