# Changelog

## Unreleased

### Added

- `astrology.matchmaking`: marriage-compatibility engine covering Ashtakoota
  (36 gunas), Dashakoota (Kalaprakasika, ten agreements), Kuja dosha matching and
  the Prasna Marga XXI report.
  - Every match is evaluated twice, with all cancellations (pariharas) applied
    and with none applied; both results are returned side by side with
    `verdict_differs` per system, and every cancellation that fired is listed
    with its tier and source.
  - Points are exact rationals (`fractions.Fraction`); half points from Tara,
    Vashya and Graha Maitri are never rounded. Raw, adjusted and restored
    Ashtakoota totals are all reported.
  - Defaults: Graha Maitri uses the Daivajnamanohara verse values
    (5/4/3/1/0.5/0); the Yoni table is symmetric using the higher value
    (Ashva/Mesha 3, Ashva/Sarpa 2, Mahisha/Gaja 2); all cancellations apply
    wherever possible.
  - Every regional variant is a configuration option (55 options: varna and
    vashya schemes, 3/4/5-nadi regions, bhakoot sub-variants and pariharas,
    threshold schemes, Dashakoota stree-deergha and friendship tables, Kuja
    house schemes and reference points, Prasna Marga authorities). Unknown
    options or values raise `ValueError`.
  - `person_from_chart` builds the inputs from sidereal longitudes (Moon
    nakshatra and pada computed exactly; Mars houses from Lagna, Moon and
    Venus).
