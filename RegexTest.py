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
