### Changed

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
