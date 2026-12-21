### Changed

- The thermal conductivity pressure and temperature functions follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/56. The vocabulary's name is
  `thermal-conductivity-pt-function`, so its address and every concept address move with it. Its
  definition says the functions correct measured thermal conductivity to in-situ pressure,
  temperature or both, and the scope note naming a template field is gone. Every function is
  defined in one pattern, with what it was derived for kept as a scope note. `other` asks for a
  short description of the correction in the data template's comment field, and `unspecified` is
  for previously published data only.
