print("===Operators in Python===")

print()

num1,num2 = 2,3
print("Numbers are: ", num1, " and ", num2)

print()
print("1. Arithmetic Operators")
print()

print("Addition (+)        : ", num1, "+", num2, "=", num1+num2)
print("Subtraction (-)     : ", num1, "-", num2, "=", num1-num2)
print("Multiplication (*)  : ", num1, "*", num2, "=", num1*num2)
print("Division (/)        : ", num1, "/", num2, "=", num1/num2)
print("Modulus (%)         : ", num1, "%", num2, "=", num1%num2)
print("Exponentiation (**) : ", num1, "**", num2, "=", num1**num2)
print("Floor Division (//) : ", num1, "//", num2, "=", num1//num2)

print()
print("2. Comparison Operators/Relational Operators")
print()

print("Equal (==)          : ", num1, "==", num2, "=", num1==num2)
print("Not Equal (!=)      : ", num1, "!=", num2, "=", num1!=num2)
print("Greater Than (>)    : ", num1, ">", num2, "=", num1>num2)
print("Less Than (<)       : ", num1, "<", num2, "=", num1<num2)
print("Greater Than or Equal (>=) : ", num1, ">=", num2, "=", num1>=num2)
print("Less Than or Equal (<=)    : ", num1, "<=", num2, "=", num1<=num2)

print()
print("3. Assignment Operators")
print()

num3 = 5
print("Initial value of num3: ", num3)

num3 += 2
print("After num3 += 2: ", num3)

num3 -= 1
print("After num3 -= 1: ", num3)

num3 *= 3
print("After num3 *= 3: ", num3)

num3 /= 2
print("After num3 /= 2: ", num3)

num3 %= 2
print("After num3 %= 2: ", num3)

num3 **= 2
print("After num3 **= 2: ", num3)

num3 //= 1
print("After num3 //= 1: ", num3)

print()
print("4. Logical Operators")
print()

print("AND (and)    : ", num1, "and", num2, "=", True and False)
print("OR (or)      : ", num1, "or", num2, "=", True or False)
print("NOT (not)    : ", "not", num1, "=", not True)

