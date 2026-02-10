import re

text = "The quick brown fox"
pattern = r"The"

match = re.match(pattern, text)
if match:
    print("Match found:", match.group()) #This wiil search the starting letter of the sentance.
else:
    print("No match")
