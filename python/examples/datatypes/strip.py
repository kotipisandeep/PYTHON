text = "   Some spaces around##   "
stripped_text1 = text.lstrip()
stripped_text2 = text.rstrip()
stripped_text3 = text.strip()
stripped_text4 = text.strip("#")

print("LStrip:", stripped_text1)
print("RStrip:", stripped_text2)
print("Strip :", stripped_text3)
print("Strip #:", stripped_text4)
