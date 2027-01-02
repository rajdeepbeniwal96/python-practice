print("===Conditions in Python===")

#Format 1 :- IF-ELIF-ELSE

print()
print("Finding your class based on your balance in bank account.")

balance = float(input("Enter your bank balance: "))


if balance < 100:
    print("You are in lower low class")
elif balance < 1000:
    print("You are in higher low class.")
elif balance < 10000:
    print("You are in lower middle class.")
elif balance < 100000:
    print("You are in higher middle class.")
elif balance < 1000000:
    print("You are in lower upper class.")
elif balance < 10000000:
    print("You are in higher upper class.")
else:
    print("You are lying.")


#NESTED IF-ELIF-ELSE

age = int(input("Enter your age: "))

if(age>=18):
    if(age>=70):
        print("You are too old, go to sleep.")
    else:
        print("Good Luck for your driving.")
elif(age>=16 and age<18):
    print("Congratulations!! You will get to drive soon.")

else:
    print("Watch TV!")


#Format 2 :- Single line IF / Ternary operator

print()
print("What is 1+2?")
result = int(input("Enter your answer: "))

#Way 1
print("Correct answer!") if result == 3 else print("Wrong answer!") 

#Way 2
ans = "Correct answer!" if result == 3 else "Wrong answer!" 
print(ans)

#Format 3 :- Clever IF / Ternary operator

print()
age = int(input("Enter your age: "))
vote = ("Not again, all good for u","TV is on, go there.") [age<18]
print(vote)

