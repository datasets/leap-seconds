Clocks have added 27 leap seconds since 1972 to keep atomic time in step with the slightly irregular rotation of the Earth, but none since the last day of 2016: ten years without one, the longest gap so far. Atomic time (TAI) is now 37 seconds ahead of the world's civil time (UTC). This dataset lists every change in that difference since 1972, from the leap second list kept in the IANA time zone database.

## What stands out

- **Leap seconds came often at first, then slowed**: nine in the 1970s, six in the 1980s, seven in the 1990s, two in the 2000s and three in the 2010s, as the Earth's days stopped lengthening, and lately shortened.
- **Every leap second has been added**, never removed, and all fell at the end of June (11) or December (16).
- **There may never be another.** The IERS has announced none for 2026, and in 2022 the General Conference on Weights and Measures decided to let UTC drift further from Earth time from 2035 at the latest, which in effect ends leap seconds.

## Data

- `data/leap-seconds.csv`: one row per change, from 1 January 1972 (when TAI minus UTC was set at 10 seconds) to 1 January 2017: the date the new difference applies, the UTC day that ended with the extra second (23:59:60), the step, the new difference in seconds and the NTP timestamp from the source.

A leap second keeps UTC within 0.9 seconds of UT1, the time scale set by the Earth's rotation. The IERS Earth Orientation Center in Paris decides them and announces them about six months ahead in its Bulletin C; the IANA file used here is updated to match and states how long it is valid.

## Source and licence

IANA Time Zone Database, [leap-seconds.list](https://data.iana.org/time-zones/tzdb/leap-seconds.list), updated through [IERS Bulletin C](https://hpiers.obspm.fr/iers/bul/bulc/bulletinc.dat). The file states: "This file is in the public domain."

## Upkeep

Updated weekly. A GitHub Actions job fetches the list every Monday, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. A new row appears only if the IERS announces a leap second.
