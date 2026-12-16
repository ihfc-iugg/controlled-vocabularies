# Changelog

All notable changes to the vocabularies are recorded here. Versions are calendar versions,
`<year>.<release>`.

## [Unreleased]

### Changed

- Addresses start with `https://w3id.org/ihfc-iugg/vocabularies/`, a permanent address
  that does not depend on where the vocabularies are hosted
  (`https://w3id.org/ihfc-iugg/vocabularies/heat-flow-method/bullard`).
- Each vocabulary's `rdfs:seeAlso` points at the repository's new address,
  `https://github.com/ihfc-iugg/controlled-vocabularies`.
- Identifiers are written one way in every vocabulary: lowercase words joined by hyphens,
  acronyms in capitals and the symbols `p` for pressure and `T` for temperature in their
  usual case. `well_log` is now `well-log`, `hornerPlot` is `horner-plot`, `HT_FTpert` is
  `HT-FT-perturbed`, `consideredPT` is `considered-pT` and `BirchClark1940` is
  `T-birch-clark-1940`. The codes in `skos:notation` are unchanged. Each identifier the 2026.03
  submission template needs is listed beside the template's term for it in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/38.
- Every vocabulary's name is singular, in its label and in its address, as the CGI vocabularies
  it builds on do. `conductivity-conditions` is `conductivity-condition`, `conductivity-methods`
  is `conductivity-method`, `conductivity-sources` is `conductivity-source`, `exploration-methods`
  is `exploration-method`, `geographic-environments` is `geographic-environment`,
  `heat-flow-corrections` is `heat-flow-correction`, `heat-flow-probes` is `heat-flow-probe` and
  `temperature-corrections` is `temperature-correction`. Labels follow, so "Temperature methods"
  is "Temperature method" and "Correction flags" is "Correction flag". Concept addresses move
  with their vocabulary. Agreed in https://github.com/ihfc-iugg/controlled-vocabularies/issues/68.
- The heat-flow methods follow their review in https://github.com/ihfc-iugg/controlled-vocabularies/issues/63.
  `bootstrap` is now `bootstrapping`, labelled "Bootstrapping method" with "Boot-strapping method"
  as an alternative label. The definition of `other` reads "Any other heat-flow method not listed in
  this vocabulary", and its scope note says to give details in the data template's comment field.
- The temperature correction methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/65. `uncorrected` is now
  `not-corrected` and `AAPG` is `aapg-correction`, with the old identifiers kept as hidden labels.
  Every definition is rewritten, and each correction method cites the publication that describes
  it. The vocabulary's scope note says different corrections can apply at different depths of a
  heat-flow interval, `other` asks for the correction's authors or DOI in the data template's
  comment field, and `unspecified` is for previously published data only.
- The thermal conductivity pressure and temperature functions follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/56. The vocabulary's name is
  `thermal-conductivity-pt-function`, so its address and every concept address move with it. Its
  definition says the functions correct measured thermal conductivity to in-situ pressure,
  temperature or both, and the scope note naming a template field is gone. Every function is
  defined in one pattern, with what it was derived for kept as a scope note. `other` asks for a
  short description of the correction in the data template's comment field, and `unspecified` is
  for previously published data only.
- The thermal conductivity saturation states follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/57. The vocabulary's address is
  now `thermal-conductivity-saturation` instead of `conductivity-saturation`, and concept
  addresses move with it. Its definition reads "Saturation state of the rock or sediment for
  which thermal conductivity was determined", and its scope note no longer names a template
  field. Every concept's definition and the `saturated` collection's definition are rewritten,
  `other` asks for a short description of the saturation state in the data template's comment
  field, and `unspecified` is for previously published data only.
- The exploration methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/60. `probing-offshore` and
  `probing-onshore` become one concept, `probing`, since where a measurement was made is recorded
  by the geographic environment. `drilling-clustering` is now `drilling-clustered`,
  `probing-clustering` is `probing-clustered` and `tunneling` is `tunnelling`, with the old
  identifiers and labels kept as hidden labels. "Indirect (GTM, BSR, CPD, etc.)" is now "Indirect
  estimation", and the earlier probing and indirect labels stay as alternative labels. The
  vocabulary's definition, and those of `drilling` and `indirect`, say "subsurface rock or
  sediment" instead of "rock", since a probe reaches sediment. The vocabulary's scope note no
  longer names a template field, `drilling-clustered`, `probing-clustered` and `other` say what
  to give in the data template's comment field, and `unspecified` is for previously published
  data only.
- The thermal conductivity sources follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/58. Each source names what the
  thermal conductivity was obtained from, not how. The vocabulary's address is now
  `thermal-conductivity-source`, and its scope note naming a template field is removed.
  `cutting-samples` is now `drill-cuttings`, `in-situ-probe` is `in-situ`, `well-log` is
  `well-logs`, `core-log` is `core-samples-and-well-logs` and `assumed-from-literature` is
  `published-values`. Their old labels are kept as alternative labels and their old identifiers
  as hidden labels. Every definition is rewritten, `other` asks for the source in the data
  template's comment field, and `unspecified` is for previously published data only.
  `mineral-computation` is removed, because estimating conductivity from mineral composition is a
  method, not a source.
- The thermal conductivity methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/55. The vocabulary's address is now
  `thermal-conductivity-method`, and its scope note naming a template field is removed. Every
  concept has a new label and definition, and the labels it had before are kept as alternative
  labels, so "Lab - point source" is now "Point source" and "Probe - pulse technique" is "Pulse
  technique (probe)". Examples of instruments and techniques, such as the needle probe and the
  divided bar, move out of the definitions into `skos:example`. `laboratory-other` asks for a
  description of the method in the data template's comment field, and `unspecified` is for
  previously published data only. Concept identifiers are unchanged.
- The thermal conductivity locations follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/54. The vocabulary's address is now
  `thermal-conductivity-location`, and its scope note naming a template field is removed.
  "Literature or unspecified" is split in two: `literature`, labelled "Literature", for values
  taken from published literature, with "Literature or unspecified" and "Literature/unspecified"
  kept as alternative labels, and a new `unspecified` for data whose location is not known, for
  previously published data only. Every definition is rewritten, and the examples for `actual` and
  `other` are in `skos:example`.
- The temperature methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/66. Each method is one concept,
  no longer split into equilibrium, perturbed and corrected variants, so the vocabulary has 17
  concepts instead of 26. Identifiers are spelled out (`temperature-log`,
  `distributed-temperature-sensing`, `bottom-hole-temperature`, `surface-temperature`, ...) and
  each concept has one notation (`LOG`, `DTS`, `BHT`, `SUR`, ...). The former codes, identifiers
  and labels (`LOGeq`, `cBHT`, `log-equilibrium`, "Temperature log, perturbed") are hidden labels
  on the concept they merged into. The `equilibrium`, `perturbed` and `corrected` collections are
  gone. Definitions follow the review, `other` asks for a short description in the data
  template's comment field, `unspecified` is for previously published data only, and the
  vocabulary's scope note says different methods can determine the temperatures at the top and
  the bottom of a heat-flow interval.
- The thermal conductivity strategies follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/59. The vocabulary is now
  `thermal-conductivity-strategy`, labelled "Thermal conductivity averaging methodology" with
  "Thermal conductivity strategy" as an alternative label. `random` is now `sampling`,
  `characterize` is `formation-characterization`, `well-log` is `well-log-interpretation` and
  `computation` is `probe-computation`, with the old identifiers kept as hidden labels. Every
  definition is rewritten around a representative thermal conductivity. The vocabulary's scope
  note says the strategy does not depend on where the conductivity values come from, `other` asks
  for the strategy in the data template's comment field, and `unspecified` is for previously
  published data only.
- The thermal conductivity measurement conditions follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/53. The vocabulary is now
  `thermal-conductivity-measurement-condition`, matching the other thermal conductivity
  vocabularies, and concept addresses move with it. Every concept's definition is rewritten to
  say how thermal conductivity was measured, and the vocabulary no longer has a scope note naming
  a template field.
- The geographic environments follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/62. `onshore-lake-river` is now
  `onshore-inland-water`, labelled "Onshore (inland water)", and `offshore-marine` is
  `offshore-oceanic`, labelled "Offshore (oceanic)". The old labels are kept as alternative labels
  and the old identifiers as hidden labels. "Offshore (oceanic)" is defined by oceanic crust.
  `unspecified` is removed. The vocabulary's scope note says it describes the setting of the
  site, not the method used to determine heat flow.
- Some identifiers now say what the concept is:
  - `onshore-marine` is `onshore-lake-river`, for lakes and rivers on land.
  - `outrigger-ewing` is `outrigger-ewing-corer` and `outrigger-lister` is
    `outrigger-lister-corer`, the probes used with a corer. A plain name is a probe used
    without one, so `outrigger-autonomous-no-corer` is `outrigger-autonomous` and
    `outrigger-autonomous-with-corer` is `outrigger-autonomous-corer`.
  - `not-corrected` and `notCorrected` are `uncorrected`, `not-recognized` is
    `unrecognized` and `present-not-significant` is `present-insignificant`.
  - The pressure and temperature functions start with `T`, `p` or `pT`, so one author's
    functions for each are told apart, and `ZothHaenal1988` and `Radcliff1960` are spelt as
    the authors' names are (`T-zoth-haenel-1988`, `pT-ratcliffe-1960`).
- Collections that held one concept, or that grouped concepts only the way the quality
  scoring does, are gone. In the conductivity conditions `ambient` and `in-situ` replace
  `actual`, `recorded`, `replicated` and `corrected`. In the conductivity sources `measured`
  and `estimated` replace `computation` and `in-situ`, and `well-log` is estimated, because
  the conductivity is derived from the logs rather than measured. The conductivity methods
  lose `other`, which held only `unspecified`. The correction flags' `generic`, `insitu`
  and `temperature` give way to one collection per flag column.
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

### Added

- A thermal state vocabulary, `thermal-state`, recording whether the borehole or sediment was
  at `equilibrium`, `perturbed` or in an `unknown` state when its temperatures were measured.
  Agreed in https://github.com/ihfc-iugg/controlled-vocabularies/issues/73.
- `outrigger-ewing` in the heat-flow probes: the Ewing outrigger probe used without a corer,
  which the 2026.03 submission template lists.
- Two collections in the exploration methods: `excavation` (drilling, drilling and
  clustering, mining and tunnelling) and `probe-sensing` (onshore, offshore and clustered
  probing).
- A collection for each column of the submission template that shares a vocabulary with
  other columns, so each column's accepted values can change on their own:
  - in the correction flags, one for each of the nine flag columns, from `in-situ`
    (`corr_IS_flag`) and `instrumental` (`corr_T_flag`) to `heat-refraction` (`corr_HR_flag`)
  - in the temperature methods, `top` and `bottom`. The bottom of the interval does not
    accept `surface`.
- Collections that group concepts by what they are:
  - temperature methods: `continuous-log`, `point-measurement` and `estimated` for the kind
    of measurement, and `equilibrium`, `perturbed` and `corrected` for the thermal state of
    the borehole
  - conductivity sources: `measured` and `estimated`
  - conductivity conditions: `ambient` and `in-situ`
  - conductivity saturation: `saturated`
- A documentation site, with a page for every vocabulary, concept and collection, and its
  RDF in every format beside it.
- `CONTRIBUTORS.md`, listing everyone who has contributed to the vocabularies with their
  affiliation and ORCID iD.
- A release archive, `vocabularies-full.zip`, with every vocabulary in every format,
  the README, contributors, changelog and licence.

### Removed

- `DST` and `DST-corrected` in the temperature methods. The template replaced drill-stem
  tests with the hydraulic test formation temperatures (`HT-FT-equilibrium`,
  `HT-FT-perturbed`, `HT-FT-corrected`) in version 2025.06.

## [2026.1] - 2026-10-27

### Changed

- The vocabularies now match the ones the Global Heat Flow Database portal uses, and the files
  in `vocabularies/` are edited directly. The Python code that generated them is gone.
- Addresses start with `https://portal.heatflow.world/vocabularies/`, where the portal serves
  the vocabularies, and use a slash before the identifier
  (`https://portal.heatflow.world/vocabularies/heat-flow-method/bullard`). Several vocabularies take
  the names the portal uses (`heat-flow-probes`, `geographic-environments`,
  `conductivity-sources`, `conductivity-methods`, `conductivity-conditions`,
  `heat-flow-corrections`, `exploration-methods`, `temperature-corrections`).
- Every vocabulary has an English label and a `dcterms:description`. The descriptions taken
  from the portal were corrected for grammar and checked against the concepts they cover.
- Every vocabulary names its creator (the International Heat Flow Commission), its publisher
  (GFZ Helmholtz Centre for Geosciences), its licence, its language, the publications its values
  come from, the data publication it belongs to
  (https://doi.org/10.5880/fidgeo.2026.065), and the Global Heat Flow Database fields that use it.
- Every concept now names its vocabulary (`skos:inScheme`), and every vocabulary lists its top
  concepts.
- The onshore geographic environments and the correction flags each named a concept that
  does not exist. They now name `onshore_marine` and `not_recognized`.

### Added

- Definitions for every concept in the thermal conductivity vocabularies, citations and DOIs for the published pressure and temperature corrections, and the missing members of their collections.
- Definitions, codes, readable labels and links between corrected and uncorrected measurements for every concept in the temperature method and temperature correction vocabularies, and the drill stem test values the 2023 structure lists.
- Definitions, alternative labels and corrected labels for every concept in the heat-flow method, probe type, geographic environment, exploration method, exploration purpose and correction flag vocabularies.
- Each release carries every vocabulary in Turtle, RDF/XML, JSON-LD and N-Triples, each as its
  own file with its own download link.
- Checks that run on every pull request.

### Removed

- The transfer mechanism vocabulary, which the portal no longer uses.
- Empty definitions. 149 concepts have no definition yet.
