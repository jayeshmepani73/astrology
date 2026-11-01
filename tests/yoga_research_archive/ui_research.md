# Nirnay UI research (round pt188u, item 11)

Research only. Nothing below is implemented yet; the mock-ups are static
HTML renders (`/workspace/research/mockups/*.png`, sources in `html/`).

## Sources looked at
- Drik Panchang (Android): grid calendar, Dainika Panchang, muhurta tables
  with a countdown for the running window, D1–D60 kundali, Ashta Kuta
  matching. Strength: clear hierarchy, the important limb first.
  https://play.google.com/store/apps/details?id=com.drikp.core
- AstroSage: broadest Vedic feature set; critics note it is busy and hard to
  navigate, and that search / goal-first entry would help.
  https://makeanapplike.com/article/mobile-apps/best-astrology-app-ui-ux-designs
- Co-Star: "day at a glance" snapshot, scannable sections, generous spacing;
  critiques: small text, ambiguous icons hurt discoverability.
  https://ixd.prattsi.org/2022/02/design-critique-co-star-iphone-app-2/
- Material 3 cards: one topic per card, clear hierarchy, cards as entry
  points to detail. https://m3.material.io/components/cards/guidelines
- NN/g progressive disclosure: beyond 2 disclosure levels usability drops.
  https://www.nngroup.com/articles/progressive-disclosure/
- NN/g / Visa DS accordions: don't hide critical info, don't nest.
  https://www.nngroup.com/articles/accordions-on-desktop/

## What the user asked for (pt188u) and what follows from it
| Complaint | Principle | Applied / proposed |
|---|---|---|
| Too many cards per row, text cut | M3 cards, legibility | 1–3 per row, wrap text (done, item 9) |
| Nested accordions | NN/g ≤ 2 levels | AccordionLevel cap (done, item 10) |
| Duplicates in Muhurta | one home per fact | removed (done, item 8); proposal: goal-first Muhurta |
| Slow app | perceived performance | progressive Today + cache per key (done, items 3/3b) |
| Stepper / clickable houses | parity with web UI | done (items 5/6) |

## Expert-designer view
1. Every tab opens with a **hero answer** (Today: what runs now; Kundli:
   lagna/moon/running dasha; Match: score + verdict; Muhurta: best window).
2. **One home per fact**: hora/choghadiya/rahu kaal live on Today;
   Muhurta links there instead of repeating.
3. **Two levels max**: overview card → detail page/sheet. Long lists open a
   page, not a third accordion.
4. **Type scale**: values 15–22 sp bold, labels 11–12 sp; never ellipsize a
   value; tested at 360/412 dp and text ×2.
5. **Colour = meaning only**: green good, red avoid, amber accent; nothing
   decorative.

## End-user view
- "Is now a good time?" must be answerable in one glance on Today.
- "When should I do X?" → Muhurta should start from the activity, not from
  14 technical tabs (Prashna, Svara… move under "More techniques").
- Kundli: people ask questions (career, marriage, health) — question chips
  that route to the sections that answer them.
- Errors must read as "couldn't compute, retry" plus a detail toggle, never
  a stack trace.

## Mock-ups
| Screen | File |
|---|---|
| Today | mockups/01_today.png |
| Muhurta (goal-first) | mockups/02_muhurta.png |
| Kundli hub | mockups/03_kundli_hub.png |
| Chart + stepper + tuner + house sheet | mockups/04_chart.png |
| Dasha | mockups/05_dasha.png |
| Match | mockups/06_match.png |

## Open questions for the owner (before any rebuild)
- Goal-first Muhurta needs an activity → rules mapping; the engine already
  has electional rules, but which activities to list?
- Should the Today day-timeline band be added (new widget, no new engine
  data)?
- Question chips on Kundli: pick the initial set.
