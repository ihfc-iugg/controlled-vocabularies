### Changed

- The thermal conductivity methods follow their review in
  https://github.com/ihfc-iugg/controlled-vocabularies/issues/55. The vocabulary's address is now
  `thermal-conductivity-method`, and its scope note naming a template field is removed. Every
  concept has a new label and definition, and the labels it had before are kept as alternative
  labels, so "Lab - point source" is now "Point source" and "Probe - pulse technique" is "Pulse
  technique (probe)". Examples of instruments and techniques, such as the needle probe and the
  divided bar, move out of the definitions into `skos:example`. `laboratory-other` asks for a
  description of the method in the data template's comment field, and `unspecified` is for
  previously published data only. Concept identifiers are unchanged.
