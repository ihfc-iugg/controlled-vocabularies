### Changed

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
