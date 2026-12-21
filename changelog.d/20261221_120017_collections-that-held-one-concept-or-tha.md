### Changed

- Collections that held one concept, or that grouped concepts only the way the quality
  scoring does, are gone. In the conductivity conditions `ambient` and `in-situ` replace
  `actual`, `recorded`, `replicated` and `corrected`. In the conductivity sources `measured`
  and `estimated` replace `computation` and `in-situ`, and `well-log` is estimated, because
  the conductivity is derived from the logs rather than measured. The conductivity methods
  lose `other`, which held only `unspecified`. The correction flags' `generic`, `insitu`
  and `temperature` give way to one collection per flag column.
