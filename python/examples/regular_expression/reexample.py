import re

text = "The quick brown fox"
pattern = r"The"

search = re.search(pattern, text)
if search:
    print("Pattern found:", search.group())
else:
    print("Pattern not found")
	
match = re.match(pattern, text)
if match:
    print("Match found:", match.group())
else:
    print("Not Found")
text = "apple,banana,orange,grape"
pattern = r","

split_result = re.split(pattern, text)
print("Split result:", split_result)
