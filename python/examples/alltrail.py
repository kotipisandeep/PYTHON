import re
pattern = r"This"
Firstname = "Kotipi"
Lastname = "Sandeep Reddy"
Sentence = "This is writen by sandeep to learn python"

def concatnation():
   fullname = Firstname +" "+ Lastname
   return fullname
def length():
    lenght = len(Sentence)
    return lenght
def uppercase():
   uppercase = Sentence.upper()
   return uppercase
def research():
   result = re.search(pattern, Sentence)
   if result:
      return "pattern found"
   else:
      return "pattern notfound"

print("FullName is:",concatnation())
print("lenght of sentance is:",length())
print("Sentance in Uppercase:",uppercase())
print("Search using RE:", research())
