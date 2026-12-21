### Changed

- Labels and definitions are checked against the 2026.03 submission template and its
  description:
  - The three `HT-FT` temperature methods are hydraulic test formation temperatures, measured
    during a hydraulic test such as a drill-stem test or an aquifer test. They were labelled as
    high-temperature fluid temperatures.
  - The heat-flow method `numerical` is labelled "Other numerical computations", the template's
    term since version 2025.06, and covers any numerical computation not listed.
    "Numerical inversion" stays as an alternative label.
  - The AAPG correction is defined as Kehle's (1972) depth-dependent correction from the AAPG
    Geothermal Survey of North America.
  - `unrecognized` means the authors did not identify whether the effect is present.
  - `random` in the conductivity strategies no longer asks for the number of samples in the
    comments. The template moved the count to its own field.
  - The clustered drilling and probing methods say that each site is named in the comments.
  - Every term the template uses is a label of its concept, so a value copied from the template
    is recognised. "unspecified" is not added as a hidden label, because the label
    "Unspecified" already matches it.
  - A definition says only what a concept means. Instructions to contributors, such as
    "Specify the method in the comments", are scope notes (`skos:scopeNote`) on 15 concepts.
