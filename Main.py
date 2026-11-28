import csv
import re
import datetime as dt

with open(r"Schedule 2026-2027.csv", "r") as f:
    data = csv.reader(f)
    # reader is not addressable like a list, it doesn't load the entire csv into memory. It'll go line by line using next() or using a for loop
    next(data) # skip first line
    header = next(data) # second line will have the headers
    # this for loop will start at line 3, since we used next to skip the first 2

    line = next(data)

    pattern = (r"(\d+)/(\d+)-(\d+)/(\d+) (\d{4})")
    match = re.search(pattern,line[0])

    startDate = dt.date(int(match.group(5)), int(match.group(1)), int(match.group(2)))
    endDate = dt.date(int(match.group(5)), int(match.group(3)), int(match.group(4)))

    # startDate = f"{match.group(1)}-{match.group(2)}-{match.group(5)}"
    # endDate = f"{match.group(3)}-{match.group(4)}-{match.group(5)}"

    print(f"{startDate} - {endDate}")

    # for line in data:

    #     for i, col in enumerate(line):
    #         if "Olavarry" in col:
    #             print(line[0], col, header[i])
    #             # in some cases like Fret, they only work a single day or a small range of days within the week.
    #             # this is shown as <name> <startday>-<endDay> or <name> <day>
    #             # we'll have to trust this format is consistent



