### Added

- A collection for each column of the submission template that shares a vocabulary with
  other columns, so each column's accepted values can change on their own:
  - in the correction flags, one for each of the nine flag columns, from `in-situ`
    (`corr_IS_flag`) and `instrumental` (`corr_T_flag`) to `heat-refraction` (`corr_HR_flag`)
  - in the temperature methods, `top` and `bottom`. The bottom of the interval does not
    accept `surface`.
