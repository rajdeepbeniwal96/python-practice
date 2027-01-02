str = "===Strings in Python==="
print(str)

print()
str1 = "There are many ways to create strings in Python.\nYou can use single quotes, double quotes, or triple quotes."
print(str1)

print()
ex1 = '''This is an example of a multi-line string.
You can use triple quotes to create strings that span multiple lines.'''
print(ex1)

print()
ex2 = """You can also use triple double quotes 
for multi-line strings."""
print(ex2)

print()
ex3 = "You can use escape characters like \\n for new lines, \\t for tabs, and \\' or \\\" for quotes."
print(ex3)

print()
str2 = '''Basic Operations on strings:

1. Concatenation: You can concatenate strings using the + operator.

Example:
str1 = "Why"
str2 = "not"
str3 = "Hello"
str4 = "World"
result = str1 + " " + str2 + " " + str3 + " " + str4 + "?"
print(result)  # Output: Why not Hello World?

2. Repetition: You can repeat strings using the * operator.
Example:
str1 = "Hello"
result = str1 * 3
print(result)  # Output: HelloHelloHello

3. Indexing: You can access individual characters in a string using indexing.
Example:
str1 = "Hello World!!"
print(str1[5])   # Output: 
print(str1[-1])  # Output: !
print(str1[0])   # Output: H

4. Slicing: You can extract substrings from a string using slicing.
Example:

str1 = "Hello World!!"

#Positive Indexing

print(str1[:5])    # Output: Hello
print(str1[6:])    # Output: World!!
print(str1[0:5])   # Output: Hello
print(str1[6:12])   # Output: World!!

#Negative Indexing

print(str1[-6:])   # Output: World!!
print(str1[:-7])   # Output: Hello      '''

print(str2)

print()
str3 = """String Functions: 

1. len(): Returns the lenght of the string.
Example:
str1 = "String1"

print(len(str1))  # Output: 7

2. str.endswith(): Return true if condition mets otherwise false
Example: 
str1 = "This is an example of string function."

print(str1.endswith("function"))  # Output: False

3. str.capitalize(): Capitalize the first letter of the string.
Example:

str1 = "hello"
print(str1.capitalize()) # Output: Hello
print(str1)              # Output: hello

This doesn't modify original string

4. str.replace(_,_): This replace the old term wiht the new one
Example:

str1 = "Go to hell"
print(str1.replace("hell","heaven"))  # Output: Go to heaven

Single alpahbet can pe replaced

5. str.find(): Return the 1st index of the first occurance
Example:

str1 = "Knock Knock !!"
print(str1.find("Knock")) # Output: 0

If the word in not present in the string we will get -1.

6. str.count(): Returns the occurance
Example: 

str1 = "Knock Knock !!"
print(str1.count("Knock"))  # Output: 2
"""


