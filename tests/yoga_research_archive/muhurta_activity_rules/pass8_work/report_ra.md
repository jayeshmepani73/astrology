1. **Type of entry is a required input for griha_pravesh.** SRM p.567 sets different day/night rules for three kinds of entry: bride entry, a new house, and a repaired old house. SRM p.809 applies the entry rite to both a new house and return from travel. The DSL needs `entry_type ∈ {new, old_repaired, after_travel, bride}`, and day/night must be gated per type.
2. **Exemptions that switch off general gates** must be supported per activity, scoped to the source, and must not be generalised:
   - garbhādhāna: no asta or malamāsa gate (SRM p.694);
   - nāmakaraṇa inside its prescribed window: no asta, malamāsa, tithi or nakṣatra quality gate (SRM p.850);
   - Bṛhaspati (p.851): fixed-time acts are not barred by combustion or retrogression;
   - Māṇḍavya (p.569): no combustion bar for daily travel, an old house, rites up to annaprāśana, or bride entry;
   - adhika-māsa permitted for sīmanta, puṃsavana and jātakarma (p.833).
3. **Window precedence:**
   - SRM p.850 and Nārada (p.851): quality checks apply only after the primary window has been missed.
   - SRM p.179: the own-śākhā rule is primary and others are for emergencies.
   
   Both need a "primary window vs fallback" construct.
4. **Pratikūla, a family-death embargo (SRM pp.480–482):** the period depends on the relation (father 1 year, mother ½, wife 3 months, brother or son 1½ months, other sapiṇḍa 1 month). The sources conflict: one month with a śānti, three seasons, or no marriage. It also covers praveśa, nirgama, muṇḍana and maṇḍana (Medhātithi), and Kātyāyana p.900 adds a three-season bar on tonsure after a family festivity. This needs a family-event input that the current schema does not have.
5. **Pakṣacchidra ghaṭī-level exclusions** (sīmanta p.821, Vasiṣṭha vs Kaśyapa) need sub-tithi spans.
6. **Varṇa-dependent rules:** Bṛhaspati's weekdays for cūḍā (p.899), the nāmakaraṇa day by varṇa (p.850) and Nārada's day/night rule for sīmanta (p.822). The DSL needs `varna` as an input, or these must stay non-executable.
7. **Lagna and navāṃśa sets** for karṇavedha, sīmanta, cūḍā, garbhādhāna and puṃsavana need lagna computation, which is not in the pass-4 DSL; 373 of the 406 not-formalized records are blocked for the same reason (`NOT_FORMALIZED_IN_PASS4_ARCHITECTURE`).
8. **Puṇya-nakṣatra:** the gṛhya "puṇye nakṣatre" still has no single definition. The candidates are Baudhāyana Paribhāṣā 1.2.14 with TB 1.5.2.7 (devanakṣatras Kṛttikā–Viśākhā, B21), the Sudarśana and Mātṛdatta glosses, and the Ratnamālā lists given activity by activity. Keep the lists per work and do not merge them.
9. **More inputs from Saṃskāra Gaṇapati:** varṇa (season, day counts, time of day), birth order (first-born not in Jyeṣṭha/Mārgaśīrṣa), the child's sex (annaprāśana months), and śākhā/Veda (weekdays for upanayana). A brāhmaṇa's upanayana in Caitra/Pisces is exempt from asta. Re-initiation is a consequence rule (an upanayana at a barred time must be repeated), not a gate.
10. **Cross-event constraint:** Jyotirnibandha (Gaṇapati n399): house entry and a marriage should not fall in the same year. This needs a household event history input.
11. **Venus direction for travel** (pratiśukra, with Lalla's exemptions) needs the Venus position against the travel direction.
12. **Vedic general rules (TB 1.5.2.1, 1.5.2.7–9):** "whatever one is about to do" under the deva-nakṣatras (Kṛttikā–Viśākhā) and at dawn while the nakṣatra is visible. These are general-scope records (`general_scope_only=true`) for all 14 main activities; the Rule Architect should treat them as defaults below any activity-specific rule, not as gates on their own. TB 1.5.2.3 (marriage under Niṣṭyā/Svāti) carries a stated side-effect ("she does not come back"), so it is a wish-bound choice, not a plain permission.
13. **Interval after upanayana (ŚB 11.5.4.6–12):** the Sāvitrī teaching can follow the initiation after a year, 6 months, 24/12/6/3 days, or at once for a brāhmaṇa — an event-relative window anchored to the upanayana itself.
14. **Kāvya narratives (Naiṣadhīya 15.8, Kumārasambhava 7.1/7.6):** they attest practice (lagna/navāṃśa chosen by astrologers, jāmitra, guru–śukra asta) through the commentary layer. Keep them as narrative_attestation_not_rule; never let them gate.
