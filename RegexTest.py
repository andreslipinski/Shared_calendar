import re

testStr = r"Olavarry 1; Olavarry 3; Olavarry 5-8"
pattern1 = r"(Olavarry)( +)(\d+)(;|$|\s)()" # this matches only "Olavarry ##", expecting end of the line, ";", or whitespace at the end
pattern2 = r"(Olavarry)( +)(\d+)(-)(\d+)" # this matches only "Olavarry ##-##"

res = re.findall(pattern1, testStr) + re.findall(pattern2, testStr)
print(res)

testStr = r"Doe 1; Doe 3; Doe 5-8"
res = re.findall(pattern1, testStr) + re.findall(pattern2, testStr)
print(res)
print(len(res))

testStr = r"Olavarry"
res = re.findall(pattern1, testStr) + re.findall(pattern2, testStr)
print(res)
print(len(res))

# date is expected as (m)m/(d)d-(m)m/(d)d yyyyy, but if there is more than one space or a forward slash the regex won't match
# I added a non-capture group before the year to catch this. The non-capture group does not appear on match.groups(), so it
# wont' affect the indexing I used before.
pattern3 = (r"(\d+)/(\d+)-(\d+)/(\d+)(?:\s+|/)(\d{4})")
testStr = r"8/24-8/30 2026 IM Boards 25,27"
match = re.search(pattern3, testStr)
print(match.groups())

testStr = r"8/24-8/30/2026"
match = re.search(pattern3, testStr)
print(match.groups())

testStr = r"8/24-8/30  2026"
match = re.search(pattern3, testStr)
print(match.groups())


