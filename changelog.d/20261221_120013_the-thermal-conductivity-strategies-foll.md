### Changed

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
