import csv
import re
import datetime as dt

with open(r"Schedule 2026-2027.csv", "r") as f:
    data = csv.reader(f)
    # reader is not addressable like a list, it doesn't load the entire csv into memory. It'll go line by line using next() or using a for loop
    next(data) # skip first line
    header = next(data) # second line will have the headers

    # this for loop will start at line 3, since we used next to skip the first 2
    for line in data:
        pattern = (r"(\d+)/(\d+)-(\d+)/(\d+) (\d{4})")
        match = re.search(pattern,line[0])

        if match is None:
            print(f"Fail - Original string: {line}")
            continue

        startDate = dt.date(int(match.group(5)), int(match.group(1)), int(match.group(2)))
        endDate = dt.date(int(match.group(5)), int(match.group(3)), int(match.group(4)))

        # print(f"{startDate} - {endDate}")

        for i, col in enumerate(line):
            if "Olavarry" in col:
                print(line[0], col, header[i])

                # in some cases like Fret, they only work a single day or a small range of days within the week.
                # this is shown as <name> <startday>-<endDay> or <name> <day>
                # we'll have to trust this format is consistent
                pattern = r"(Olavarry)( +)?(\d+)?(-)?(\d+)?"
                                
                match = re.search(pattern, col)

                if match.group(3) is not None:
                    newStart = int(match.group(3))
                    if startDate.day > newStart:
                        startDate = endDate.replace(day=newStart)
                    else:
                        startDate = startDate.replace(day=newStart)

                if match.group(5) is not None:
                    newEnd = int(match.group(5))
                    if endDate.day < newEnd:
                        endDate = startDate.replace(day=newEnd)
                    else:
                        endDate = endDate.replace(day=newEnd)

                print(startDate, endDate)





