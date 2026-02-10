import sys

def add(num1, num2):
    add = num1 + num2
    return add
def sub(num1, num2):
    sub = num1 - num2
    return sub
def mul(num1, num2):
    mul = num1 * num2
    return mul

num1 = float(sys.argv[1])  # First value which we pass in command
operation = sys.argv[2] # Second value which we pass in command
num2 = float(sys.argv[3]) # Third value which we pass in command

if operation == "add":
    output = add(num1, num2)
    print(output)
