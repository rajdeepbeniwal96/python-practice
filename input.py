#This is a code for taking input from user and printing it on the console.
print("===Input in Python===")

print()
print("Input values are stored in variables and printed on the console.")
print()

name = input("Enter your name: ")
info = input("Tell me something about yourself: ")
yob =  int(input("Enter your year of birth: "))
balance = float(input("Enter your bank balance: "))
print("So you are", name, "from year", yob, "having bank balance of", balance, "and you said", info, "about yourself.")

input("Enter anything: ")
print("Above value is not stored in any variable")