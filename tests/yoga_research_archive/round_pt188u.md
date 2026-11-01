# Round pt188u: device bugs and UX (findings log)

## 1. Kundli generate: "object is unsendable ... _AsyncCompleter ... KundliController"
- Root cause: `EngineWorker.run` took a closure. Dart closures created inside an
  instance method share the method's context, which held `this`
  (KundliController, with Completers/ChangeNotifier listeners). Sending such a
  closure to another isolate fails. `_startDeferred`'s closure
  `() => _deferredRun(job)` captured the context. In-process tests never
  crossed an isolate boundary with that closure, so they missed it.
- Fix (227d78a): `EngineWorker.run(fn, arg)` takes a top-level/static function
  and sendable data. All call sites converted (kundli primary/deferred/
  snapshot, electional, matchmaking, panchang).
- Test: test/engine_worker_test.dart runs KundliController.generate, deferred
  marriage and dosha, and matchmaking through the real isolate. It also checks
  that today's panchang is byte-identical before and after.
- Consequence: item 4. Doshas and Relationship said "Not generated" because
  the deferred step (Master_Marriage_Analysis, Dosha_Analysis) never ran on
  device.

## 2. Matchmaking "ERFA TDB-TT iteration returned a non-finite offset" (Mercury, JD 2453633.267488426)
- Reproduction:
  - x64, through the app path (evaluateMatch on the worker): OK.
  - Direct calc_ut through the linux-arm64 libjme.so under qemu-aarch64
    (Dart arm64 VM): OK, finite.
  - The linux-arm64 build differs from x64 in the last bits of speeds
    (not bit-reproducible across those builds), but it gives no non-finite
    value.
- An Android emulator was not usable here: KVM is present, but the guest
  never booted under nested virtualisation. No arm64 Android runtime
  (bionic) was available to run the shipped Android libjme.so (clang
  18 NDK, emutls).
- Engine source, as shipped (jpl-ephemeris ab153fd, "Prepare JME 2.0.0
  release"):
  - The error comes from internal_tt_to_tdb_split. internal_dtdb wraps the
    pure ERFA eraDtdb series behind a 16-entry thread-local memo; on
    Android the thread-local storage is emulated (emutls).
  - The first evaluation was finite; only the iterated evaluation, at
    TT + dtr, returned non-finite. A pure series cannot do that for
    finite inputs.
  - So the value came from memory state (the memo or corrupted memory),
    not from the date. It is not a delta-T problem: a non-finite TT input
    would have failed the earlier "normalized two-part date" check.
- Dart side (test3):
  - The UI isolate still made native calls: boot ran `configureEngine`,
    and the today fallback ran `getTodayPanchangFallback`, while the worker
    isolate used the engine.
  - The engine reports `jme_jpl_is_thread_safe() == 0`, and the kernel
    handle, models and sidereal mode are process-global.
  - Fixed (227d78a): the UI isolate makes no native engine calls. Boot
    opens the engine with an 'init' task on the worker, and the fallback is
    a worker task.
- Status:
  - The root cause is not proven on the device. The concurrency path is
    closed.
  - integration_test/device_test.dart runs the exact match on a phone:
    `flutter test integration_test/device_test.dart -d <phone>`.
  - If it still fails with all engine calls on one isolate, the defect is
    in the Android arm64 libjme build (emutls memo or codegen). That would
    need an engine fix and a new jpl_moshier_ephemeris_dart release.

## Item 3 — progressive Today (commit fa190bc)
- New worker task `todayCore` (PanchangService.getTodayPanchangCore): same as `today` minus the
  yearly festival/vrat rule scans and the eclipse search. The keys that depend on them
  (festivals, vrats, is_festival, is_vrat, is_eclipse, Shannavati_Shraddha, Mahadiksha_Guidance)
  are left out and listed under `pending_sections`; every other value is identical
  (test/today_core_test.dart compares the JSON).
- main.dart: when there is no cached day payload, it shows core first and removes the splash, then
  the full `today` replaces it and is written to the disk cache (today_v2). The home screen shows a
  "Checking festivals, vrats and eclipses" placeholder while those sections are pending.
- Box timings (cold worker): todayCore 2245 ms, full today 16577 ms afterwards. Before: about 19 s until the first content.

## Item 3b — compute Today once per key
Root cause of "recomputed on every open": the full today payload was never written to disk.
`ViewCacheStore.writeJson` used plain `jsonEncode`, and the payload contains DateTime values
(classical_karmakala start/end) and a function value (electional_engine.dart:535 stores the
`nakshatraIndex` function under `nakshatra_index` instead of `nakshatra`). The write threw, main.dart's
catch then computed and showed the *fallback* payload, and the next launch found no cache.
Fix: the cache encoder writes DateTime as ISO-8601 (every reader accepts both) and drops function values.
Engine bug at electional_engine.dart:535 is reported, not changed (it feeds Chandra_Vaasa pada
vaasa via `_asInt(..., 0)` → index 0; fixing it changes panchang output, needs owner approval).
Also:
- A cache hit returns at once with no recompute; recompute only on key change or pull to refresh.
- Key = panchang day + exact lat/lon + timezone + month/year type. The panchang day comes from a
  per-date sunrise boundary (task `anchorBoundary`, cached in `day_boundary_v1`), so a warm
  launch makes no engine call (test/today_cache_test.dart checks this, and checks the boundary
  against `panchangAnchorDate` at the boundary microsecond and either side of it).
- ViewCacheStore is scoped by place and calendar settings, so month, festival, vrat and eclipse caches
  no longer show another location's data. The warmup skips cached months/years.
- Note: "now"-dependent fields in the payload (Ishtkaal, current moon phase) are as of the first
  compute of the day.

## Items 4-11 (summary)
- 5/6 ff1f2c1: stepper, birth-time tuner (charts read back from the temp dir; first version returned nothing because charts are written to files, not `exported`), house sheet.
- 8 1fd0e76: Muhurta tab drops Hora, Choghadiya, Rahu/Gulika/Yamaganda, Abhijit (Today "Right now"), Kala Nirnaya tab (Month day sheet + almanac), Vastu Shadvarga tab folded into Vastu.
- 9 f17236f: CardRows 1-3 per row by width and text scale; no ellipsis on tiles/hub/home tiles.
- 10 2ba7051: AccordionLevel / LeveledExpansion, max 2 levels everywhere.
- Full suite: 328 passed, 175 skipped, 0 failed. Parity 156 golden files identical (+ allowed Dosha_Analysis extra).
- APK v2.0.0-test4 at 2ba7051, sha256 5d017637614caa2526b88933ec059ddd113dcad98552b0b653a2b55d4218ecdc.
- 11: ui_research.md + mockups; stopped before rebuild.
