"""Build the list of leap seconds since 1972 from the IANA time zone database's leap-seconds.list
(https://data.iana.org/time-zones/tzdb/leap-seconds.list), which IANA keeps in step with the IERS Bulletin C.

Each data line gives an NTP timestamp (seconds since 1 January 1900) at which TAI minus UTC changes, and the new
value. The first line (1 January 1972, 10 s) is the starting offset, not a leap second. Writes data/leap-seconds.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import datetime
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://data.iana.org/time-zones/tzdb/leap-seconds.list"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
NTP_EPOCH = datetime.datetime(1900, 1, 1)


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8")
    assert "This file is in the public domain." in text
    out, prev = [], None
    for line in text.splitlines():
        m = re.match(r"^(\d+)\s+(\d+)\s*#\s*(.+)$", line)
        if not m:
            continue
        ntp, offset = int(m.group(1)), int(m.group(2))
        when = NTP_EPOCH + datetime.timedelta(seconds=ntp)
        assert when.time() == datetime.time(0) and when.strftime("%-d %b %Y") == m.group(3).strip(), line
        step = offset - prev if prev is not None else 0
        assert prev is None or step in (1, -1), line
        out.append([when.date().isoformat(), (when.date() - datetime.timedelta(days=1)).isoformat() if prev is not None else "",
                    step if prev is not None else "", offset, ntp])
        prev = offset
    assert out[0][0] == "1972-01-01" and out[0][3] == 10 and len(out) >= 28, out[:1]
    expires = re.search(r"File expires on (.+)", text)
    with open(ROOT / "data" / "leap-seconds.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["effective_date", "leap_second_day", "leap_second", "tai_minus_utc", "ntp_timestamp"])
        w.writerows(out)
    print(f"{len(out) - 1} leap seconds, last {out[-1][0]}, TAI-UTC {out[-1][3]} s; file expires {expires.group(1).strip() if expires else '?'}")


if __name__ == "__main__":
    main()
