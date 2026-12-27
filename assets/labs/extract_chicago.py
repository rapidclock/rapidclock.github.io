"""Build the weather labs' CSV from the local NOAA GHCN-Daily station file."""
import calendar
import sys
from pathlib import Path

rows = ["date,tmin_tenths_c"]
for line in Path(sys.argv[1]).read_text(encoding="ascii").splitlines():
    if line[:11] != "USW00094846" or line[17:21] != "TMIN":
        continue
    year, month = int(line[11:15]), int(line[15:17])
    if not 2018 <= year <= 2023:
        continue
    for day in range(1, calendar.monthrange(year, month)[1] + 1):
        start = 21 + 8 * (day - 1)
        cell = line[start:start + 8]
        value = int(cell[:5])
        if cell[6] != " " or value == -9999:
            raise ValueError(f"Check quality or missing data at {year}-{month}-{day}")
        rows.append(f"{year}{month:02}{day:02},{value}")
if len(rows) != 2192:
    sys.exit("Expected 2,191 daily observations in 2018–23.")
sys.stdout.write("\n".join(rows) + "\n")
