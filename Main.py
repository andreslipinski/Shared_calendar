import csv
import re
import datetime as dt

output = open("Output.csv", "w", newline='')
writer = csv.writer(output)
writer.writerow(["Subject", "Start Date", "End Date", "All Day Event"])

with open(r"Schedule 2026-2027 update.csv", "r") as input:
    data = csv.reader(input)
    # reader is not addressable like a list, it doesn't load the entire csv into memory. It'll go line by line using next() or using a for loop
    next(data) # skip first line
    header = next(data) # second line will have the headers

    totals = dict.fromkeys(header, 0)

    # this for loop will start at line 3, since we used next to skip the first 2
    for line in data:
        if line[0] == "":
            continue

        pattern = (r"(\d+)/(\d+)-(\d+)/(\d+)(?:\s+|/)(\d{4})")
        match = re.search(pattern,line[0])

        if match is None:
            print(f"Fail - Original string: {line}")
            continue

        startDate = dt.date(int(match.group(5)), int(match.group(1)), int(match.group(2)))
        endDate = dt.date(int(match.group(5)), int(match.group(3)), int(match.group(4)))

        # when the year rolls over, the week starting on december and ending in January will have the wrong year
        # (Steven puts in only one year, and in this case is the new year)
        if endDate.month < startDate.month:
            startDate = startDate.replace(year= startDate.year - 1)

        for i, col in enumerate(line):
            if "Olavarry" not in col:
                continue

            # print(line[0], col, header[i])

            # in some cases like Fret, they only work a single day or a subset of days within the week.
            # this is shown as <name> <startday>-<endDay> or <name> <day>
            # we'll have to trust this format is consistent
            pattern1 = r"(Olavarry)( +)(\d+)(;|$|\s)()" # this matches only "Olavarry ##", expecting end of the line, ";", or whitespace at the end
            pattern2 = r"(Olavarry)( +)(\d+)(-)(\d+)" # this matches only "Olavarry ##-##"
                            
            match = re.findall(pattern1, col) + re.findall(pattern2, col)

            if len(match) == 0:
                # google calendar wants the end date to be one day after the actual event
                endDate += dt.timedelta(days=1)
                writer.writerow([header[i], startDate, endDate, "True"])
                totals[header[i]] += (endDate - startDate).days
                continue

            for item in match:
            
                if item[2] != "":
                    newStart = int(item[2])
                    if startDate.day > newStart:
                        newStartDate = endDate.replace(day=newStart)
                    else:
                        newStartDate = startDate.replace(day=newStart)

                if item[4] != "":
                    newEnd = int(item[4])
                    if endDate.day < newEnd:
                        newEndDate = startDate.replace(day=newEnd)
                    else:
                        newEndDate = endDate.replace(day=newEnd)
                else:
                    newEndDate = newStartDate

                newEndDate += dt.timedelta(days=1)                    
                writer.writerow([header[i], newStartDate, newEndDate, "True"])
                totals[header[i]] += (newEndDate - newStartDate).days

output.close()

print(totals)
print(f"Total shifts = {sum(totals.values())}")

with open("Summary.csv", "w", newline='') as output:
    writer = csv.writer(output)
    writer.writerow(["Team", "Shifts"])

    for key in list(totals.keys())[1:]:
        writer.writerow([key, totals[key]])

    writer.writerow([])
    writer.writerow(["Total shifts", sum(totals.values())])



