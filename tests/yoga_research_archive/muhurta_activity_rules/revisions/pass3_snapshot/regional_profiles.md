# Regional presets — pass3

Four partial selectable documentation presets. Every asserted element has a source or custom classification. Unverified blackouts and window precedence remain null. No universal North/South/Gujarati/Marathi practice is claimed.

## REGION-001 North

```json
{
  "id": "REGION-001",
  "region": "North",
  "calendar_mode_as_documented": "purnimanta_option",
  "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
  "source_class": "custom",
  "text_type": "modern_calendar_option_note",
  "quote_kind": "Interp.",
  "change_status": "changed_pass3",
  "revision": "pass3",
  "note": "Drik FAQ names North states; no universal North ceremonial blackout profile.",
  "limitation": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
  "activity_variant_refs": [],
  "supersedes": "REGION-001@pass2",
  "completeness": "PARTIAL_NOT_A_COMPLETE_REGIONAL_MUHURTA_PROFILE",
  "unknown_is_permission": false,
  "auto_select_on_geography": false,
  "elements": [
    {
      "key": "lunar_calendar_option",
      "value": "purnimanta_option",
      "source_class": "custom",
      "text_type": "modern_calendar_option_note",
      "citation": "Drik Panchang FAQ8, re-opened pass3",
      "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
      "quote_kind": "Interp.",
      "qualification": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
      "scope": "Documented website option, not universal calendar practice or a rite-specific rule"
    }
  ],
  "window_selection": {
    "available_profile_ids": [
      "WINDOW-001",
      "WINDOW-002",
      "WINDOW-003",
      "WINDOW-004",
      "WINDOW-005",
      "WINDOW-006",
      "WINDOW-007",
      "WINDOW-008",
      "WINDOW-009",
      "WINDOW-010",
      "WINDOW-011",
      "WINDOW-012",
      "WINDOW-013",
      "WINDOW-014",
      "WINDOW-015",
      "WINDOW-016",
      "WINDOW-017",
      "WINDOW-018"
    ],
    "enabled_profile_ids": null,
    "precedence": null,
    "status": "UNVERIFIED per regional lineage; availability is not selection"
  },
  "unresolved_factors": [
    "kharmas",
    "holashtak_local_scope",
    "pitru_paksha",
    "chaturmas_per_activity",
    "panchaka_school",
    "bhadra_precedence",
    "hora_precedence",
    "choghadiya_precedence",
    "dur_muhurta_school",
    "varjyam_witness_selection"
  ]
}
```

## REGION-002 South

```json
{
  "id": "REGION-002",
  "region": "South",
  "calendar_mode_as_documented": "amanta_option_in_selected_states",
  "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
  "source_class": "custom",
  "text_type": "modern_calendar_option_note",
  "quote_kind": "Interp.",
  "change_status": "changed_pass3",
  "revision": "pass3",
  "note": "Drik names Andhra/Karnataka etc; Tamil solar/custom profile not inferred.",
  "limitation": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
  "activity_variant_refs": [
    "VIVAH-010",
    "VIVAH-010-P3C04",
    "VIVAH-010-P3C05"
  ],
  "supersedes": "REGION-002@pass2",
  "completeness": "PARTIAL_NOT_A_COMPLETE_REGIONAL_MUHURTA_PROFILE",
  "unknown_is_permission": false,
  "auto_select_on_geography": false,
  "elements": [
    {
      "key": "lunar_calendar_option",
      "value": "amanta_option_in_selected_states",
      "source_class": "custom",
      "text_type": "modern_calendar_option_note",
      "citation": "Drik Panchang FAQ8, re-opened pass3",
      "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
      "quote_kind": "Interp.",
      "qualification": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
      "scope": "Documented website option, not universal calendar practice or a rite-specific rule"
    },
    {
      "key": "marriage_month_subtraditions",
      "value": "Tamil Ashadha before solar Cancer differs from Andhra/Karnataka objection",
      "source_class": "jyotisha",
      "text_type": "modern_compilation",
      "rule_ids": [
        "VIVAH-010",
        "VIVAH-010-P3C04",
        "VIVAH-010-P3C05"
      ],
      "citation": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102",
      "url": "https://archive.org/details/in.ernet.dli.2015.128092",
      "quote_kind": "Interp.",
      "scope": "Raman’s documented subtraditions, NOT all South India; inspect parent and split children for exact context"
    },
    {
      "key": "rahu_kala_importance",
      "value": "Modern Drik note says South gives Rahu Kala utmost importance",
      "source_class": "custom",
      "text_type": "modern_regional_panchanga_practice_note",
      "url": "https://www.drikpanchang.com/muhurat/choghadiya.html",
      "citation": "Drik Choghadiya notes",
      "quote_kind": "Interp.",
      "scope": "Documented modern practice only; no claim of universal classical precedence"
    }
  ],
  "window_selection": {
    "available_profile_ids": [
      "WINDOW-001",
      "WINDOW-002",
      "WINDOW-003",
      "WINDOW-004",
      "WINDOW-005",
      "WINDOW-006",
      "WINDOW-007",
      "WINDOW-008",
      "WINDOW-009",
      "WINDOW-010",
      "WINDOW-011",
      "WINDOW-012",
      "WINDOW-013",
      "WINDOW-014",
      "WINDOW-015",
      "WINDOW-016",
      "WINDOW-017",
      "WINDOW-018"
    ],
    "enabled_profile_ids": null,
    "precedence": null,
    "status": "UNVERIFIED per regional lineage; availability is not selection"
  },
  "unresolved_factors": [
    "kharmas",
    "holashtak_local_scope",
    "pitru_paksha",
    "chaturmas_per_activity",
    "panchaka_school",
    "bhadra_precedence",
    "hora_precedence",
    "choghadiya_precedence",
    "dur_muhurta_school",
    "varjyam_witness_selection"
  ]
}
```

## REGION-003 Gujarati

```json
{
  "id": "REGION-003",
  "region": "Gujarati",
  "calendar_mode_as_documented": "amanta_option",
  "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
  "source_class": "custom",
  "text_type": "modern_calendar_option_note",
  "quote_kind": "Interp.",
  "change_status": "changed_pass3",
  "revision": "pass3",
  "note": "Gujarat option is not every ancient Gurjara/Saurashtra rule.",
  "limitation": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
  "activity_variant_refs": [
    "CHHATHI_SHASHTHI_PUJA-017",
    "NAMKARANA-018",
    "SIMANTONNAYANA-031",
    "SIMANTONNAYANA-032",
    "SIMANTONNAYANA-033",
    "VIDYARAMBHA-010"
  ],
  "supersedes": "REGION-003@pass2",
  "completeness": "PARTIAL_NOT_A_COMPLETE_REGIONAL_MUHURTA_PROFILE",
  "unknown_is_permission": false,
  "auto_select_on_geography": false,
  "elements": [
    {
      "key": "lunar_calendar_option",
      "value": "amanta_option",
      "source_class": "custom",
      "text_type": "modern_calendar_option_note",
      "citation": "Drik Panchang FAQ8, re-opened pass3",
      "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
      "quote_kind": "Interp.",
      "qualification": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
      "scope": "Documented website option, not universal calendar practice or a rite-specific rule"
    },
    {
      "key": "custom_SIMANTONNAYANA-031",
      "value": "Gujarati encyclopedia documents sixth/eighth pregnancy month OR community/family custom. Does not make seventh-month folk celebration identical to every Vedic simanta.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "SIMANTONNAYANA-031"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Simantonnayana subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    },
    {
      "key": "custom_SIMANTONNAYANA-032",
      "value": "Gujarati encyclopedia says male nakshatra for simanta; exact list not supplied in this subentry.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "SIMANTONNAYANA-032"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Simantonnayana subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    },
    {
      "key": "custom_SIMANTONNAYANA-033",
      "value": "Gujarati encyclopedia describes first-pregnancy, once-only woman’s rite; custom/textual account, not universal consensus.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "SIMANTONNAYANA-033"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Simantonnayana subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    },
    {
      "key": "custom_CHHATHI_SHASHTHI_PUJA-017",
      "value": "Gujarati encyclopedia documents Shashthi worship on sixth day after birth.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "CHHATHI_SHASHTHI_PUJA-017"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Chhathi subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    },
    {
      "key": "custom_NAMKARANA-018",
      "value": "Gujarati encyclopedia gives twelfth day OR customary appropriate time.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "NAMKARANA-018"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Namakarana subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    },
    {
      "key": "custom_VIDYARAMBHA-010",
      "value": "Gujarati encyclopedia allows first learning from Devaprabodhini to Devashayani Ekadashi; endpoints not converted to Gregorian/month defaults.",
      "source_class": "custom",
      "text_type": "regional_encyclopedic_custom_documentation",
      "rule_ids": [
        "VIDYARAMBHA-010"
      ],
      "citation": "Gujarati Vishwakosh, Samskara Vidyarambha subentry",
      "url": "https://gujarativishwakosh.org/સંસ્કાર/",
      "quote_kind": "VQ",
      "scope": "Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory"
    }
  ],
  "window_selection": {
    "available_profile_ids": [
      "WINDOW-001",
      "WINDOW-002",
      "WINDOW-003",
      "WINDOW-004",
      "WINDOW-005",
      "WINDOW-006",
      "WINDOW-007",
      "WINDOW-008",
      "WINDOW-009",
      "WINDOW-010",
      "WINDOW-011",
      "WINDOW-012",
      "WINDOW-013",
      "WINDOW-014",
      "WINDOW-015",
      "WINDOW-016",
      "WINDOW-017",
      "WINDOW-018"
    ],
    "enabled_profile_ids": null,
    "precedence": null,
    "status": "UNVERIFIED per regional lineage; availability is not selection"
  },
  "unresolved_factors": [
    "kharmas",
    "holashtak_local_scope",
    "pitru_paksha",
    "chaturmas_per_activity",
    "panchaka_school",
    "bhadra_precedence",
    "hora_precedence",
    "choghadiya_precedence",
    "dur_muhurta_school",
    "varjyam_witness_selection"
  ]
}
```

## REGION-004 Marathi

```json
{
  "id": "REGION-004",
  "region": "Marathi",
  "calendar_mode_as_documented": "amanta_option",
  "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
  "source_class": "custom",
  "text_type": "modern_calendar_option_note",
  "quote_kind": "Interp.",
  "change_status": "changed_pass3",
  "revision": "pass3",
  "note": "Maharashtra option; no claim Maharashtra is Purnimanta.",
  "limitation": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
  "activity_variant_refs": [
    "SIMANTONNAYANA-034"
  ],
  "supersedes": "REGION-004@pass2",
  "completeness": "PARTIAL_NOT_A_COMPLETE_REGIONAL_MUHURTA_PROFILE",
  "unknown_is_permission": false,
  "auto_select_on_geography": false,
  "elements": [
    {
      "key": "lunar_calendar_option",
      "value": "amanta_option",
      "source_class": "custom",
      "text_type": "modern_calendar_option_note",
      "citation": "Drik Panchang FAQ8, re-opened pass3",
      "url": "https://www.drikpanchang.com/faq/faq-ans8.html",
      "quote_kind": "Interp.",
      "qualification": "FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.",
      "scope": "Documented website option, not universal calendar practice or a rite-specific rule"
    },
    {
      "key": "dohale_jevan",
      "value": "Marathi press documents Dohale Jevan in seventh pregnancy month. This is a described celebration custom, NOT primary-sutra simanta rule or clinical assertion.",
      "source_class": "custom",
      "text_type": "regional_press_custom_documentation",
      "rule_ids": [
        "SIMANTONNAYANA-034"
      ],
      "citation": "Saam TV: Dohale Jevan History Dohale Jevan custom timing paragraph",
      "url": "https://saamtv.esakal.com/lifestyle/dohale-jevan-traditional-ritual-for-pregnant-women-celebrated-in-7-month-of-pregnancy-impoartance-history-msc01",
      "quote_kind": "Interp.",
      "scope": "Press documentation of custom only; dohale/godh bharai is not silently identical to the Vedic simanta rite; no medical validation"
    }
  ],
  "window_selection": {
    "available_profile_ids": [
      "WINDOW-001",
      "WINDOW-002",
      "WINDOW-003",
      "WINDOW-004",
      "WINDOW-005",
      "WINDOW-006",
      "WINDOW-007",
      "WINDOW-008",
      "WINDOW-009",
      "WINDOW-010",
      "WINDOW-011",
      "WINDOW-012",
      "WINDOW-013",
      "WINDOW-014",
      "WINDOW-015",
      "WINDOW-016",
      "WINDOW-017",
      "WINDOW-018"
    ],
    "enabled_profile_ids": null,
    "precedence": null,
    "status": "UNVERIFIED per regional lineage; availability is not selection"
  },
  "unresolved_factors": [
    "kharmas",
    "holashtak_local_scope",
    "pitru_paksha",
    "chaturmas_per_activity",
    "panchaka_school",
    "bhadra_precedence",
    "hora_precedence",
    "choghadiya_precedence",
    "dur_muhurta_school",
    "varjyam_witness_selection"
  ]
}
```
