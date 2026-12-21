### Changed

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
