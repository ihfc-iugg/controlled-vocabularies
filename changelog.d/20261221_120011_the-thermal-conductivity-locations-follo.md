### Changed

- The thermal conductivity locations follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/54. The vocabulary's address is now
  `thermal-conductivity-location`, and its scope note naming a template field is removed.
  "Literature or unspecified" is split in two: `literature`, labelled "Literature", for values
  taken from published literature, with "Literature or unspecified" and "Literature/unspecified"
  kept as alternative labels, and a new `unspecified` for data whose location is not known, for
  previously published data only. Every definition is rewritten, and the examples for `actual` and
  `other` are in `skos:example`.
