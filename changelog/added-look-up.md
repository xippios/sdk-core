- `PackagedCodes.look_up(param, value, fetch)`, awaited in place of `check`, admits a code that
  upstream added after the source packaged its list: it reads the list through the source's
  wrapper once, keeps it a day with the declaration, and refuses a code that this list lacks too,
  saying what the call sent. A task that `names_codes` decorates then names the code in
  `meta.names`, in its request and in its records, and no note says that it has no name. `check`
  answers as before where no look-up of the call read a list, and the testing plugin forgets each
  kept list around every offline test. (ADR-0074, §4, §5,
  https://github.com/xippios/sdk-core/issues/686)
