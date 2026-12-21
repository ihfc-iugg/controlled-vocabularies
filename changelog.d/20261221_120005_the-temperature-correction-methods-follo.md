### Changed

- The temperature correction methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/65. `uncorrected` is now
  `not-corrected` and `AAPG` is `aapg-correction`, with the old identifiers kept as hidden labels.
  Every definition is rewritten, and each correction method cites the publication that describes
  it. The vocabulary's scope note says different corrections can apply at different depths of a
  heat-flow interval, `other` asks for the correction's authors or DOI in the data template's
  comment field, and `unspecified` is for previously published data only.
