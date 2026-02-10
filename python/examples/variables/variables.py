#Global Variables
a = 10
b = 5

def addition():
  c = 6 #local Variables
  result = a + b + c
  print("a =",a,"b =",b,"c =",c)
  print("addition of a,b,c = ", result)
def sub():
  sub = a - b
  print("subtraction of a,b =", sub)
addition()
sub()
